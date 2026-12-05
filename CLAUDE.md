# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository overview

This is a **documentation-only** repository for the Physical AI Competition 2026 (PhAIL), co-hosted by Nebius × Positronic Robotics. There is no source code, build system, or test suite — only Markdown files written in Korean.

| File | Contents |
|---|---|
| `README.md` | Full competition overview: schedule, prizes, scoring rules, submission requirements, resource limits, and the 6-step participation guide |
| `Docs/FAQ.md` | Korean-language FAQ compiled from the official site, Rules, and Get started pages (last synced 2026-11-28) |
| `Docs/JOURNAL.md` | Team research journal (oldest date first; new dates go just before the record template) |
| `Docs/STRATEGY.md`, `Docs/SETUP.md`, `Docs/MODELS.md`, `Docs/POSITRONIC.md` | Strategy, GPU server setup, model notes, positronic notes |

## Competition context

- Participants submit an **amd64 Docker image** that implements the [Positronic policy API](https://github.com/Positronic-Robotics/positronic) on port 8000.
- Scoring runs on Nebius GPUs (NVIDIA RTX PRO 6000 MIG slice, 24 GB, Blackwell `sm_120`) — requires PyTorch with CUDA 12.8+ (cu128) builds.
- **Stage 1** (MolmoSpaces only) ended 2026-11-15. **Stage 2** (MolmoSpaces + RoboLab average) is active until the **final deadline: 2026-12-13 23:59 UTC**.
- Three submissions per day (resets 00:00 UTC; raised to two on 2026-11-29 and to three on 2026-12-04). The final submission that matters is the last Stage 2 submission with a score before the deadline — not the highest-scoring one.
- Inference must complete in **≤15 s per call**; exceeding it once terminates the entire submission with no score.

## Key CLI commands (from the positronic tool, not in this repo)

```bash
# Local test without spending a submission attempt
bash docker/test_policy_image.sh docker.io/<you>/<image>:v1

# Local eval with strict_v1 scoring (matches leaderboard)
positronic eval run --eval=molmo.franka_pick_mini_strict \
  --policy=.remote --policy.address.host=localhost --policy.address.port=8000

# Submit (digest-pinned)
positronic eval run --policy-image=docker.io/<you>/<image>@sha256:<digest> \
  --transaction-key="<unique key>"

# Check status
positronic eval status --id=<submission id>
positronic eval list
```

These commands require `positronic` installed via `uv tool install --managed-python --python 3.13 'positronic @ git+https://github.com/Positronic-Robotics/positronic'`.
