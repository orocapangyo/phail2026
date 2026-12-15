# OPG N25H

**Physical AI Competition 2026 · Stage 2 simulation · 75.9508%**

How much of a change in a robot's score comes from the choice of a demonstration? We compared N13T and N25H on 210 paired tasks. A small set of targeted changes contributed 17 raw points, while the remaining tasks lost 7.0417. The same initial choice can lead to different commands later in a trajectory. Even identical commands can coincide with different object motion.

[Read the method](WRITEUP.md) · [Build and run](INSTALL.md) · [Reproduction evidence](evidence/README.md) · [English paper](paper/N25H_paper_en.pdf) · [한국어 논문](paper/N25H_paper_ko.pdf)

![Score changes by task group](paper/figures/en/02_points.png)

## Start here

- **Recalculate the paper** with `python3 -B paper/analysis/verify.py`. All required numerical summaries are included. No network or GPU is needed.
- **Rebuild the submitted manifest** with `python3.13 -B rebuild.py`. This reads about 18.6 MB of digest-pinned external material on the first run. Check the [terms for external inputs](THIRD_PARTY.md) first.
- **Run the policy** by following the [installation guide](INSTALL.md). The Docker base supplies three fixed workers and their runtime. A separate setup can score a public RoboLab simulation on a local machine.

| What to inspect | Location |
|---|---|
| Submission ID `2f6eadb812998399`, base digest and layer identities | [Build lock](build.lock.json) |
| Extension selection, contact correction and handoff | [Policy](src/policy/extension.py) and [server](src/policy/h3_server.py) |
| Controller fitting, tracking and synthetic example | [Fitter](src/fit.py), [tracker](src/parent/learned.py) and [demo](demo_fit.py) |
| Evaluation and executed commands | [Launcher](run_local.py), [scoring client](score_local.py) and [comparison](compare_runs.py) |
| Inputs for the charts and numerical tests | [Paper materials](paper/README.en.md) and [tables](paper/tables/) |

## Limits and credit

The submission used earlier demonstrations from familiar tasks. The official score comes from a single run per policy and task. The three public-layout checks validate local execution. We make no claim about physical robot performance, a new leaderboard score or generalisation to unseen layouts.

See [LICENSE](LICENSE), [NOTICE](NOTICE) and [third-party conditions](THIRD_PARTY.md). Code, text and data have different rights. The deployment inputs and original observations are held separately. This is a simulation research package.

Positronic Robotics provided the official robot data and evaluations. OPG ran the local comparisons.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).
