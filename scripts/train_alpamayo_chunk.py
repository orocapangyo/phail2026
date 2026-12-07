"""Continue a fitted Alpamayo action head on four successive robot commands per observation."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import torch
from torch import nn

from alpamayo_action_head import ActionHead, atomic_save, load_head, load_split, measured, verify_splits


def add_chunks(root, split):
    part = load_split(root, split)
    path = root / "data" / f"{split}.chunk4.npz"
    with np.load(path, allow_pickle=False) as archive:
        if archive["ids"].tolist() != [row["id"] for row in part["rows"]]:
            raise ValueError(f"Chunk and observation IDs differ in {split}")
        actual = torch.from_numpy(archive["targets"].astype(np.float32))
        valid = torch.from_numpy(archive["valid"].astype(bool))
    if actual.shape != (len(part["rows"]), 4, 8) or valid.shape != actual.shape[:2]:
        raise ValueError(f"Unexpected chunk dimensions in {split}")
    if not valid[:, 0].all() or not torch.equal(actual[:, 0], part["target"]):
        raise ValueError("First chunk command must match the original labels")
    if not torch.isfinite(actual[valid]).all():
        raise ValueError("Nonfinite recorded action")
    part["actions"] = actual.masked_fill(~valid.unsqueeze(-1), 0)
    part["valid"] = valid
    with path.open("rb") as handle:
        part["chunk_sha256"] = hashlib.file_digest(handle, "sha256").hexdigest()
    return part


def chunk_metrics(prediction, part, scale):
    valid = part["valid"]
    rows = [part["rows"][idx] for idx in valid.nonzero()[:, 0].tolist()]
    states = part["state"][:, None, :].expand_as(part["actions"])
    return measured(prediction[valid], part["actions"][valid], states[valid], rows, scale)


def signature(parts):
    return {
        split: [part[k] for k in ("row_sha256", "feature_sha256", "chunk_sha256")]
        for split, part in parts.items()
        if split in ("train", "val")
    }


def fit(args, parts, base):
    torch.manual_seed(args.seed)
    train, val = parts["train"], parts["val"]
    config = {**base["config"], "horizon": 4}
    head = ActionHead(**config)
    weights = dict(base["weights"])
    out_index = len(head.net) - 1
    for key in (f"net.{out_index}.weight", f"net.{out_index}.bias"):
        weights[key] = torch.cat([weights[key]] * 4, dim=0)
    head.load_state_dict(weights)
    inputs = head.encode(train["features"], train["state"])
    val_inputs = head.encode(val["features"], val["state"])
    targets = train["actions"].clone()
    targets[:, :, :7] -= train["state"][:, None, :7]
    all_joints = targets[train["valid"]][:, :7]
    head.delta_min.copy_(all_joints.amin(0))
    head.delta_max.copy_(all_joints.amax(0))
    labels = (targets - head.label_mean) / head.label_scale
    optimizer = torch.optim.AdamW(head.net.parameters(), lr=0.0003, weight_decay=0.001)
    dest = args.output / "vision_state"
    dest.mkdir(parents=True, exist_ok=True)
    if (dest / "best.pt").exists():
        raise FileExistsError(f"Use a fresh output directory for {dest}")
    best = float("inf")
    best_epoch = 0
    with (dest / "epochs.jsonl").open("x") as log:
        for epoch in range(1, 121):
            head.train()
            for ix in torch.randperm(len(inputs)).split(48):
                pred = head.net(inputs[ix]).reshape(-1, 4, 8)
                keep = train["valid"][ix]
                errors = nn.functional.smooth_l1_loss(pred[keep], labels[ix][keep], reduction="none")
                loss = (errors[:, :7].mean() + errors[:, 7].mean()) / 2
                optimizer.zero_grad()
                loss.backward()
                torch.nn.utils.clip_grad_norm_(head.parameters(), 2.0)
                optimizer.step()
            head.eval()
            with torch.no_grad():
                predicted = head.decode(head.net(val_inputs), val["state"])
                metric = chunk_metrics(predicted, val, head.label_scale)
            score = metric["episode_macro_normalized_error"]
            log.write(json.dumps({"epoch": epoch, **metric}) + "\n")
            log.flush()
            saved = dict(
                config=config,
                weights=head.state_dict(),
                epoch=epoch,
                instruction=base["instruction"],
                signature=signature(parts),
                seed=args.seed,
                source_model=args.source_hash,
            )
            if score < best:
                best, best_epoch = score, epoch
                atomic_save(saved, dest / "best.pt")
            atomic_save(
                {**saved, "optimizer": optimizer.state_dict(), "rng": torch.get_rng_state()}, dest / "last.pt"
            )
            if epoch - best_epoch >= 24:
                break
    with (dest / "best.pt").open("rb") as handle:
        checksum = hashlib.file_digest(handle, "sha256").hexdigest()
    tmp = args.output / "fit-complete.tmp"
    tmp.write_text(
        json.dumps({"vision_state": checksum, "source_head": args.source_hash, "epoch": best_epoch}, indent=2)
        + "\n"
    )
    tmp.replace(args.output / "fit-complete")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--evaluate-only", action="store_true")
    parser.add_argument("--seed", type=int, default=71326)
    args = parser.parse_args()
    torch.set_num_threads(2)
    parts = {name: add_chunks(args.experiment, name) for name in ("train", "val")}
    verify_splits(parts)
    base = torch.load(args.source, map_location="cpu", weights_only=True)
    with args.source.open("rb") as handle:
        args.source_hash = hashlib.file_digest(handle, "sha256").hexdigest()
    original_signature = {k: v[:2] for k, v in signature(parts).items()}
    if not base["config"]["use_vision"] or base["signature"] != original_signature:
        raise ValueError("The source head must match the original training data and use vision")
    if not args.evaluate_only:
        fit(args, parts, base)
        return
    path = args.output / "vision_state" / "best.pt"
    meta = torch.load(path, map_location="cpu", weights_only=True)
    if signature(parts) != meta["signature"] or meta["source_model"] != args.source_hash:
        raise ValueError("Evaluation data differs from fitted head")
    head = load_head(path)
    single = load_head(args.source)
    parts["test"] = add_chunks(args.experiment, "test")
    verify_splits(parts)
    report = {}
    with torch.inference_mode():
        for split, part in parts.items():
            pred = head(part["features"], part["state"])
            one = single(part["features"], part["state"])[:, None, :].expand_as(pred)
            report[split] = {
                "chunk": chunk_metrics(pred, part, head.label_scale),
                "repeat_single": chunk_metrics(one, part, head.label_scale),
                "first_step": measured(
                    pred[:, 0], part["target"], part["state"], part["rows"], head.label_scale
                ),
            }
    report["selected_epoch"] = meta["epoch"]
    (args.output / "metrics.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(json.dumps(report["test"], indent=2))


if __name__ == "__main__":
    main()
