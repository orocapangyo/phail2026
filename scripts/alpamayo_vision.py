"""Frozen official Alpamayo SigLIP2 vision tower and projector for three current RGB frames."""

from pathlib import Path
import json
import numpy as np
from safetensors import safe_open
import torch
import torch.nn.functional as F
from torchvision.transforms.functional import resize, InterpolationMode
from transformers.models.cosmos3_edge.configuration_cosmos3_edge import Cosmos3EdgeConfig
from transformers.models.cosmos3_edge.image_processing_cosmos3_edge import Cosmos3EdgeImageProcessor
from transformers.models.cosmos3_edge.modeling_cosmos3_edge import (
    Cosmos3EdgeVisionModel,
    Cosmos3EdgePatchMerger,
)
from alpamayo2_edge.helper import _normalize_patches

CAMERAS = ("exterior", "exterior_2", "wrist")
HEIGHT, WIDTH = 224, 384
OUT_SHAPE = (3, 4, 2048)


class VisionEncoder:
    def __init__(self, checkpoint, device="cpu"):
        checkpoint = Path(checkpoint)
        self.device = torch.device(device)
        config = Cosmos3EdgeConfig(**json.loads((checkpoint / "config.json").read_text())["vlm_config"])
        config.vision_config._attn_implementation = "sdpa"
        processor = json.loads((checkpoint / "processor_config.json").read_text())["image_processor"]
        self.processor = Cosmos3EdgeImageProcessor(**processor)
        with torch.device("meta"):
            self.visual = Cosmos3EdgeVisionModel(config.vision_config)
            self.projector = Cosmos3EdgePatchMerger(config)
        weights = json.loads((checkpoint / "model.safetensors.index.json").read_text())["weight_map"]
        self.tensor_counts = {}
        for prefix, module in [("vlm.model.visual.", self.visual), ("vlm.model.projector.", self.projector)]:
            selected = {key: filename for key, filename in weights.items() if key.startswith(prefix)}
            state = {}
            for filename in set(selected.values()):
                with safe_open(checkpoint / filename, framework="pt", device="cpu") as archive:
                    for key, shard in selected.items():
                        if shard == filename:
                            state[key[len(prefix) :]] = archive.get_tensor(key)
            module.load_state_dict(state, strict=True, assign=True)
            module.requires_grad_(False).eval().to(device=self.device)
            self.tensor_counts[prefix] = len(state)

    @torch.inference_mode()
    def encode_rgb(self, rgb):
        if len(rgb) != len(CAMERAS):
            raise ValueError(f"Expected one current RGB frame for each of {CAMERAS}")
        images = []
        for frame in rgb:
            frame = np.asarray(frame)
            if frame.dtype != np.uint8 or frame.ndim != 3 or frame.shape[2] != 3:
                raise ValueError(f"Expected HWC uint8 RGB; got {frame.shape}/{frame.dtype}")
            chw = torch.from_numpy(np.ascontiguousarray(frame)).permute(2, 0, 1)
            images.append(
                resize(chw, [HEIGHT, WIDTH], interpolation=InterpolationMode.BICUBIC, antialias=True)
            )
        packed = self.processor(
            images=images, do_resize=False, do_rescale=False, do_normalize=False, return_tensors="pt"
        )
        patches = _normalize_patches(packed["pixel_values"], self.processor).to(self.device)
        grid = packed["image_grid_thw"].to(self.device)
        features = self.visual(patches, grid_thw=grid, return_dict=True).last_hidden_state
        projected = self.projector(features)
        step = self.processor.patch_size * self.processor.merge_size
        h, w = HEIGHT // step, WIDTH // step
        tokens = projected.reshape(len(CAMERAS), h, w, OUT_SHAPE[-1]).permute(0, 3, 1, 2)
        # Preserve four spatial regions per view for the robot action head.
        pooled = F.adaptive_avg_pool2d(tokens.float(), (2, 2)).permute(0, 2, 3, 1)
        result = pooled.reshape(OUT_SHAPE).to(dtype=torch.float16, device="cpu").numpy()
        if not np.isfinite(result).all():
            raise RuntimeError("Nonfinite frozen vision feature")
        return result
