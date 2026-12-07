"""Train and evaluate a single-task robot action head on frozen Alpamayo vision features."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import torch
from torch import nn


def standardize(values, floor):
    return values.mean(0), values.std(0, unbiased=False).clamp_min(floor)


class ActionHead(nn.Module):
    """Predict the next seven joint targets as a residual, and the absolute gripper target."""

    def __init__(self, areas, channels, components, hidden, use_vision, horizon=1):
        super().__init__()
        self.use_vision = use_vision
        self.horizon = horizon
        self.register_buffer("channel_mean", torch.zeros(channels))
        self.register_buffer("basis", torch.zeros(channels, components))
        dims = areas * components
        self.register_buffer("visual_mean", torch.zeros(dims))
        self.register_buffer("visual_scale", torch.ones(dims))
        self.register_buffer("state_mean", torch.zeros(8))
        self.register_buffer("state_scale", torch.ones(8))
        self.register_buffer("label_mean", torch.zeros(8))
        self.register_buffer("label_scale", torch.ones(8))
        self.register_buffer("delta_min", torch.zeros(7))
        self.register_buffer("delta_max", torch.zeros(7))
        self.net = nn.Sequential(
            nn.Linear(8 + (dims if use_vision else 0), hidden),
            nn.SiLU(),
            nn.Dropout(0.1),
            nn.Linear(hidden, hidden),
            nn.SiLU(),
            nn.Linear(hidden, 8 * horizon),
        )

    def visual_projection(self, features):
        return ((features.float() - self.channel_mean) @ self.basis).flatten(1)

    def encode(self, features, state):
        state = (state - self.state_mean) / self.state_scale
        if not self.use_vision:
            return state
        visual = (self.visual_projection(features) - self.visual_mean) / self.visual_scale
        return torch.cat([state, visual.clamp(-6, 6)], dim=1)

    def decode(self, normalized, state):
        action = normalized.reshape(len(state), self.horizon, 8) * self.label_scale + self.label_mean
        joints = state[:, None, :7] + action[..., :7].clamp(self.delta_min, self.delta_max)
        result = torch.cat([joints, action[..., 7:].clamp(0, 1)], dim=-1)
        return result[:, 0] if self.horizon == 1 else result

    def forward(self, features, state):
        return self.decode(self.net(self.encode(features, state)), state)


def tensor(rows, key):
    value = torch.tensor([row[key] for row in rows], dtype=torch.float32)
    if value.shape != (len(rows), 8) or not torch.isfinite(value).all():
        raise ValueError(f"Expected eight finite {key} values per row")
    return value


def load_split(root, split):
    data_path = root / "data" / f"{split}.jsonl"
    rows = [json.loads(line) for line in data_path.read_text().splitlines()]
    if not rows:
        raise ValueError(f"No rows in {data_path}")
    ids = [row["id"] for row in rows]
    feature_ids = json.loads((root / "vision" / f"{split}.ids.json").read_text())
    if len(set(ids)) != len(ids) or ids != feature_ids:
        raise ValueError(f"Missing, duplicate or out-of-order {split} features")
    feature_path = root / "vision" / f"{split}.npy"
    with feature_path.open("rb") as handle:
        feature_hash = hashlib.file_digest(handle, "sha256").hexdigest()
    result = json.loads((root / "vision" / f"{split}.result.json").read_text())
    if feature_hash != result["feature_sha256"]:
        raise ValueError(f"Feature hash mismatch for {split}")
    features = np.load(feature_path, mmap_mode="r")
    if len(features) != len(rows) or features.ndim != 4 or not np.isfinite(features).all():
        raise ValueError(f"Invalid feature tensors in {split}")
    return {
        "rows": rows,
        "features": torch.from_numpy(np.array(features)),
        "state": tensor(rows, "state"),
        "target": tensor(rows, "target"),
        "row_sha256": hashlib.sha256(data_path.read_bytes()).hexdigest(),
        "feature_sha256": feature_hash,
    }


def measured(actual, target, state, rows, scale):
    error = (actual - target).abs()
    episode_names = sorted({r["episode"] for r in rows})
    scores = []
    for episode in episode_names:
        idx = [i for i, row in enumerate(rows) if row["episode"] == episode]
        weighted = error[idx] / scale
        scores.append(float(0.5 * (weighted[:, :7].mean() + weighted[:, 7].mean())))
    changed = (state[:, 7] > 0.5) != (target[:, 7] > 0.5)
    grip_ok = (actual[:, 7] > 0.5) == (target[:, 7] > 0.5)
    return {
        "samples": len(rows),
        "episodes": len(episode_names),
        "joint_mae_rad": float(error[:, :7].mean()),
        "grip_mae": float(error[:, 7].mean()),
        "grip_class_accuracy": float(grip_ok.float().mean()),
        "grip_transition_samples": int(changed.sum()),
        "grip_transition_accuracy": float(grip_ok[changed].float().mean()) if changed.any() else None,
        "episode_macro_normalized_error": float(np.mean(scores)),
    }


def residuals(data):
    labels = data["target"].clone()
    labels[:, :7] -= data["state"][:, :7]
    return labels


@torch.no_grad()
def initialize(head, train, basis, center):
    head.basis.copy_(basis)
    head.channel_mean.copy_(center)
    visual = head.visual_projection(train["features"])
    mean, std = standardize(visual, 0.025)
    head.visual_mean.copy_(mean)
    head.visual_scale.copy_(std)
    mean, std = standardize(train["state"], 0.025)
    head.state_mean.copy_(mean)
    head.state_scale.copy_(std)
    labels = residuals(train)
    mean, std = standardize(labels, 0.015)
    std[-1].clamp_(min=0.10)
    head.label_mean.copy_(mean)
    head.label_scale.copy_(std)
    head.delta_min.copy_(labels[:, :7].amin(0))
    head.delta_max.copy_(labels[:, :7].amax(0))


def fit(args, name, train, val, basis, center):
    torch.manual_seed(args.seed)
    areas = int(np.prod(train["features"].shape[1:-1]))
    config = dict(
        areas=areas,
        channels=len(center),
        components=basis.shape[1],
        hidden=96,
        use_vision=name == "vision_state",
    )
    model = ActionHead(**config)
    initialize(model, train, basis, center)
    optimizer = torch.optim.AdamW(model.net.parameters(), lr=0.001, weight_decay=0.001)
    output = args.output / name
    output.mkdir(parents=True, exist_ok=True)
    signature = {s: [d["row_sha256"], d["feature_sha256"]] for s, d in [("train", train), ("val", val)]}
    best = float("inf")
    best_epoch = 0
    start = 1
    last_file = output / "last.pt"
    if args.resume:
        last = torch.load(last_file, map_location="cpu", weights_only=True)
        if last["signature"] != signature or last["config"] != config or last["seed"] != args.seed:
            raise ValueError("Resume data or training configuration differs")
        model.load_state_dict(last["weights"])
        optimizer.load_state_dict(last["optimizer"])
        torch.set_rng_state(last["rng"])
        start = last["epoch"] + 1
        best, best_epoch = last["best"], last["best_epoch"]
    elif last_file.exists() or (output / "best.pt").exists():
        raise FileExistsError(f"Use a fresh output directory or --resume for {output}")
    inputs = model.encode(train["features"], train["state"])
    labels = (residuals(train) - model.label_mean) / model.label_scale
    val_inputs = model.encode(val["features"], val["state"])
    with (output / "epochs.jsonl").open("a") as log:
        for epoch in range(start, args.epochs + 1):
            model.train()
            for ix in torch.randperm(len(labels)).split(48):
                predicted = model.net(inputs[ix])
                loss_items = nn.functional.smooth_l1_loss(predicted, labels[ix], reduction="none")
                loss = 0.5 * (loss_items[:, :7].mean() + loss_items[:, 7].mean())
                optimizer.zero_grad()
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), 2.0)
                optimizer.step()
            model.eval()
            with torch.no_grad():
                pred = model.decode(model.net(val_inputs), val["state"])
                metric = measured(pred, val["target"], val["state"], val["rows"], model.label_scale)
            score = metric["episode_macro_normalized_error"]
            log.write(json.dumps({"epoch": epoch, **metric}) + "\n")
            log.flush()
            base = {
                "config": config,
                "weights": model.state_dict(),
                "epoch": epoch,
                "signature": signature,
                "seed": args.seed,
                "instruction": train["rows"][0]["instruction"],
            }
            if score < best:
                best, best_epoch = score, epoch
                atomic_save(base, output / "best.pt")
            atomic_save(
                {
                    **base,
                    "optimizer": optimizer.state_dict(),
                    "rng": torch.get_rng_state(),
                    "best": best,
                    "best_epoch": best_epoch,
                },
                last_file,
            )
            if epoch - best_epoch >= args.patience:
                break
    return load_head(output / "best.pt"), best_epoch


def atomic_save(payload, path):
    temporary = path.with_suffix(".tmp")
    torch.save(payload, temporary)
    temporary.replace(path)


def load_head(path):
    saved = torch.load(path, map_location="cpu", weights_only=True)
    model = ActionHead(**saved["config"])
    model.load_state_dict(saved["weights"])
    return model.eval()


def verify_splits(parts):
    available = list(parts.values())
    for idx, data in enumerate(available):
        layouts = {r["layout"] for r in data["rows"]}
        for other in available[:idx]:
            if layouts & {r["layout"] for r in other["rows"]}:
                raise ValueError("A layout crosses split boundaries")
    instructions = {r["instruction"] for data in available for r in data["rows"]}
    if len(instructions) != 1:
        raise ValueError("This action head supports one instruction per checkpoint")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--epochs", type=int, default=140)
    parser.add_argument("--patience", type=int, default=24)
    parser.add_argument("--seed", type=int, default=71226)
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--resume", action="store_true")
    stage = parser.add_mutually_exclusive_group()
    stage.add_argument("--fit-only", action="store_true")
    stage.add_argument("--evaluate-only", action="store_true")
    args = parser.parse_args()
    if args.resume and args.evaluate_only:
        parser.error("--resume applies only to training")
    torch.set_num_threads(args.threads)
    torch.manual_seed(args.seed)
    parts = {name: load_split(args.experiment, name) for name in ("train", "val")}
    verify_splits(parts)
    train = parts["train"]
    if not args.evaluate_only:
        tiled = train["features"].reshape(-1, train["features"].shape[-1])
        selection = torch.randperm(len(tiled))[:4096]
        sampled = tiled[selection].float()
        center = sampled.mean(0)
        rank = min(32, len(sampled) - 1, sampled.shape[-1])
        _, _, basis = torch.pca_lowrank(sampled - center, q=rank, center=False, niter=2)
        for name in ("state_only", "vision_state"):
            _, epoch = fit(args, name, train, parts["val"], basis, center)
            print(f"{name}: validation selected epoch {epoch}", flush=True)
        receipt = {}
        for name in ("state_only", "vision_state"):
            with (args.output / name / "best.pt").open("rb") as f:
                receipt[name] = hashlib.file_digest(f, "sha256").hexdigest()
        tmp = args.output / "fit-complete.tmp"
        tmp.write_text(json.dumps(receipt, indent=2) + "\n")
        tmp.replace(args.output / "fit-complete")
        if args.fit_only:
            return

    parts["test"] = load_split(args.experiment, "test")
    verify_splits(parts)
    metrics = {}
    signature = {s: [parts[s]["row_sha256"], parts[s]["feature_sha256"]] for s in ("train", "val")}
    for name in ("state_only", "vision_state"):
        checkpoint = args.output / name / "best.pt"
        saved = torch.load(checkpoint, map_location="cpu", weights_only=True)
        if signature != saved["signature"]:
            raise ValueError("Checkpoint was fitted to different features or labels")
        model = load_head(checkpoint)
        metrics[name] = {"selected_epoch": saved["epoch"]}
        with torch.inference_mode():
            for split, data in parts.items():
                pred = model(data["features"], data["state"])
                metrics[name][split] = measured(
                    pred, data["target"], data["state"], data["rows"], model.label_scale
                )
    metrics["hold_current"] = {}
    for split, data in parts.items():
        metrics["hold_current"][split] = measured(
            data["state"], data["target"], data["state"], data["rows"], model.label_scale
        )
    test = parts["test"]
    with torch.inference_mode():
        perm = torch.randperm(len(test["rows"]), generator=torch.Generator().manual_seed(8742))
        pred = model(test["features"][perm], test["state"])
        metrics["vision_shuffled_test"] = measured(
            pred, test["target"], test["state"], test["rows"], model.label_scale
        )
    (args.output / "metrics.json").write_text(json.dumps(metrics, indent=2, allow_nan=False) + "\n")
    print(json.dumps({k: v.get("test", v) for k, v in metrics.items()}, indent=2))


if __name__ == "__main__":
    main()
