# Physical AI Competition 2026 (PhAIL)

[N25H source code](reproducibility/N25H/) · [Method](reproducibility/N25H/WRITEUP.md) · [Build and run](reproducibility/N25H/INSTALL.md) · [Reproduction results](reproducibility/N25H/evidence/README.md) · [Latest research draft (PDF)](Docs/papers/N25H/IEEE_Access/N25H_IEEE_Access_draft.pdf) · [Official competition site](https://competition.phail.ai)

Nebius and Positronic Robotics co-host the Physical AI Competition. Teams package robot control policies as Docker images. The organizers run the policies in simulation and publish scores on a leaderboard. Up to 10 teams advance to the final round, where their policies control a **physical Franka robot arm** using the same Docker images. Performance on the robot determines the winners.

- The competition runs from **October to December 2026**.
- The prize pool totals **$25,000 in credits**, split between $20,000 in Nebius GPU credits and $5,000 in Positronic evaluation credits. There are no cash prizes.
- Teams pay no evaluation fees. The organizers run all submissions on Nebius GPUs.

This overview draws on the competition website, the official setup guide, and the rules as of November 28, 2026. The schedule includes the [December 8 changes](https://competition.phail.ai/updates#final-entries-credits-limit) and the [December 14 finale announcement](https://competition.phail.ai/updates#final-entries-closed). See the [rules](https://competition.phail.ai/rules) and [announcements](https://competition.phail.ai/updates) for the latest information.

## Reproduce Team OPG's N25H submission

N25H scored **75.9508%** on 210 Stage 2 simulation tasks. The [source package](reproducibility/N25H/) contains the policy, controller fitting code, tests, Docker build recipe and scoring client for submission `2f6eadb812998399`. The [Apache License 2.0](reproducibility/N25H/LICENSE) applies to original OPG code in that directory. See the [notice](reproducibility/N25H/NOTICE) and [terms for external inputs](reproducibility/N25H/THIRD_PARTY.md) for the scope of the license.

From the repository root on Linux amd64, use CPython 3.13 to verify the package and regenerate the submitted image manifest. The first build reads about 18.6 MB from the public registry without a team login. It requires no GPU.

```sh
cd reproducibility/N25H
sha256sum --check --quiet SHA256SUMS
python3.13 -B -m unittest -q test_rebuild
python3.13 -B rebuild.py
sha256sum .work/build/manifest.json
```

The [build lock](reproducibility/N25H/build.lock.json) pins the external base image and both parameter sources. The builder checks each file before use.

| Artifact | SHA-256 |
|---|---|
| Submitted manifest | `53e5c2a57ad262caa4ceaa87f9dcf229da029b26302dfe2f68b158c6b7fcccb8` |
| `skills.npz` | `671cd74c8baa0faa2cc34de84ad8954536dca6d8351c97b50c9e8237d628a8fa` |
| `extensions.npz` | `ef2ddfdd8be50ef6fd801aff841a3a96ecad800f26fee15be5f61b5ecfb330f2` |

For a runnable image, follow the [Docker and simulation instructions](reproducibility/N25H/INSTALL.md). A fresh Docker build can have a different local image ID. The [verification procedure](reproducibility/N25H/evidence/README.md) checks the base layers, startup configuration and deployed files separately.

## Schedule

| Date in 2026 | Event |
|---|---|
| October 18 | Team registration opens. |
| October 26 | The simulation round opens for submissions. |
| November 15, 23:59 UTC | Stage 1 closes. The results determine which teams compete for the mid-season prize. |
| November 16 | Stage 2 begins with the addition of RoboLab. |
| November 25 | Stage 2 switches to `competition.sim_stage_2_v5` and adopts the `strict_v1` success criteria. |
| **December 13, 23:59 UTC** | **Final entries close.** Later submissions cannot qualify for the final round. |
| December 15–17 | Up to ten teams compete on a physical Franka robot arm. |
| December 18 | The organizers [announce the finale winners](https://competition.phail.ai/updates#final-entries-closed). |
| December 20, 23:59 UTC | [Open-source write-up prize](https://competition.phail.ai/rules) publication deadline, seven days after entries closed. |

## Prizes

| Award | Nebius GPU credits | Positronic evaluation credits | Total |
|---|---:|---:|---:|
| First place | $10,000 | $2,000 | $12,000 |
| Second place | $5,000 | $1,000 | $6,000 |
| Third place | $2,500 | $500 | $3,000 |
| Mid-season winner (Stage 1) | $1,500 | $1,000 | $2,500 |
| Best open-source write-up | $1,000 | $500 | $1,500 |
| **Total** | **$20,000** | **$5,000** | **$25,000** |

- The final round on the physical robot determines **first, second, and third place**.
- For the **mid-season prize**, the organizers select at least five teams from the top of the Stage 1 leaderboard. They rerun each team's best submission on undisclosed tasks with more episodes. The team with the highest Total in that evaluation wins.
- Any team with a scored submission can enter the **best open-source write-up** competition. Within seven days of the final entry deadline, publish the code under an OSI-approved license and describe the method in a public write-up. The judges assess reproducibility, clarity, and usefulness to other teams. If the judges score two entries equally, the higher leaderboard Total breaks the tie.

## How the competition works

### Simulation scoring

| Simulator | First used | Tasks | Score |
|---|---|---|---|
| **MolmoSpaces** (Allen AI) | Stage 1 | A simulated Franka arm picks up and moves objects in household scenes. | Fraction of successful episodes. |
| **RoboLab** | Stage 2 | A simulated Franka arm performs manipulation tasks. | Mean episode score. Success earns 1 point. An unfinished standard task earns partial credit for the fraction completed. An unfinished lab task earns 0. |

- **Stage 1 Total** = MolmoSpaces score
- **Stage 2 Total** = (MolmoSpaces score + RoboLab score) / 2

The leaderboard originally showed each team's highest Total. Starting December 8, it showed the Total of each team's **last scored Stage 2 submission** sent before the deadline. The earlier submission wins a tie.

The simulation clock **keeps running during inference**, so a slower policy has less time to finish the task.

### MolmoSpaces success criteria (`strict_v1`)

For a standard task to succeed, the relevant conditions must hold at every simulation step for **one continuous second**.

- To **pick up an object**, the robot must keep it at least 3 cm above its starting height while maintaining contact. No other object may support half or more of its weight.
- To **place an object on or in a receptacle**, the robot must release the object with its center above the receptacle. The receptacle must support at least half of the object's weight.
- To **place an object next to another object**, the robot must release it and the placement must pass the MolmoSpaces check.
- To **open a door or drawer**, the robot must move it to at least 30% of its full opening range.
- To **close a door or drawer**, the robot must leave it at least 95% closed.

Lab tasks use their own checks. A lab task succeeds on the first step that passes its check.

### Final round on the physical robot

1. Each team's final entry is the **last scored Stage 2 submission** it sent before the deadline. It counts even if the score arrives after the deadline or an earlier entry scored higher. A failed submission leaves the previous scored entry in place.
2. After the deadline, the organizers rerun final entries on undisclosed tasks with more episodes.
3. Up to 10 teams qualify based on their Total in this evaluation. They must beat the strongest baseline. If fewer than three teams do so, the next teams in the ranking fill the remaining places up to three.
4. The DROID setup at Positronic's lab uses a Franka Research 3 arm, a Robotiq gripper, and three ZED cameras. Two cameras are external and one is on the wrist.
5. The final score is the **fraction of runs in which the robot finishes the task within two minutes**. The higher Total in the final simulation evaluation breaks ties.
6. The organizers record every run and publish the scores and videos.

## Submission requirements

- Submit one **amd64 Docker image** from a public or private registry. For a private registry, provide read-only credentials.
- The server must implement the [Positronic policy API](https://github.com/Positronic-Robotics/positronic) and listen on `0.0.0.0:8000`.
- Configure `ENTRYPOINT` or `CMD` to start the server without arguments. The platform supplies only the `AUTH_TOKEN` environment variable.
- Package all weights, dependencies, and tokenizers in the image. The server has **no external network access** during warmup or evaluation.
- Pin the image by digest when you submit it with `positronic eval run`.

### Policy inputs and outputs

Each call includes images from one wrist camera and two shoulder cameras. The order of the two shoulder views is randomized for each run. The policy also receives the end-effector pose, joint angles and velocities, gripper state, and a natural-language task description.

The policy returns a target pose or target joint angles for the arm, plus a gripper target. It can return one action or a sequence of actions called a chunk.

### Resource and time limits

| Resource | Limit |
|---|---|
| GPU | One `1g.24gb` MIG slice of an NVIDIA RTX PRO 6000 provides 24,192 MiB of memory and one quarter of the GPU's compute capacity. Blackwell uses compute capability 12.0 (`sm_120`). Use a PyTorch build for CUDA 12.8 (`cu128`) or later. BF16 or lower precision is recommended. |
| CPU | 14 cores. The platform throttles excess CPU usage and allows the run to continue. |
| RAM | 150 GiB with no swap. Exceeding the limit fails the submission and consumes an attempt. |
| Image size | Up to 50 GB compressed, 55 GB unpacked, and 3.3 million files. |
| Network | No external access, including during warmup. |
| Warmup | 30 minutes from the time the image is on the host until the first successful readiness check. |
| Inference | **15 seconds per call**, starting just before the simulator sends the observation. A single timeout ends the entire submission without a score. |
| Session startup | 20 minutes in total per simulator. |
| Logs | The platform retains the last 4 MiB. |
| Concurrent episodes | Up to 12 per replica. One submission can span multiple replicas, and submissions of the same image can share a replica. |

## How to enter in six steps

See [Get started](https://competition.phail.ai/start.html) and the [Positronic competition guide](https://github.com/Positronic-Robotics/positronic/blob/main/docs/nebius-competition.md) for the full instructions.

You need an amd64 Linux build machine, Git, uv 0.8.5 or later, Docker, and push access to a container registry such as Docker Hub. Replace the angle-bracketed placeholders with your own values before running the commands.

```bash
# 1. Install Positronic with Python 3.13. The installation uses about 2.5 GB.
uv tool install --managed-python --python 3.13 'positronic @ git+https://github.com/Positronic-Robotics/positronic'

# 2. Register the team and open the sign-in link within five minutes.
#    The CLI saves the API key on this computer.
positronic account register --alias="<team name>"

# 3. Review which details will be public, then enter the competition.
competition-enter
competition-enter --yes

# 4. Build and push the example π0.5 DROID image.
git clone https://github.com/Positronic-Robotics/positronic
cd positronic
docker login
docker buildx build --platform linux/amd64 --provenance=false --sbom=false \
  -f docker/Dockerfile.serve-pi05-droid -t docker.io/<you>/<image>:v1 --push .

# 5. Test locally with networking disabled. This uses no submission attempts.
#    Add --gpu if a GPU is available.
bash docker/test_policy_image.sh docker.io/<you>/<image>:v1

# 6. Look up the digest, submit the image by digest, and check its status.
docker buildx imagetools inspect docker.io/<you>/<image>:v1
positronic eval run --policy-image=docker.io/<you>/<image>@sha256:<digest> \
  --transaction-key="<a name for this attempt>"
positronic eval status --id=<submission id>
positronic eval list
```

- Before the team's first submission, accept the terms with `competition-enter --accept-terms=<version>`.
- Reuse a `--transaction-key` only when retrying the same submission. Use a new key for a different image or evaluation.
- List available evaluations with `positronic eval catalog` and select one with `--eval=<name>`. An evaluation outside the leaderboard still consumes an attempt.

### Example images for a 24 GB GPU

| Model | Image |
|---|---|
| π0.5 DROID | `positro/pi05-droid` |
| GR00T N1.7 DROID | `positro/gr00t-n17-droid` |
| MolmoAct2 DROID | `positro/molmoact2-droid` |

FLUX 3 Action DROID and Cosmos3-Nano DROID each require about 35 GB of GPU memory, which exceeds the competition allocation.

### Local evaluation

- `molmo.franka_pick_mini` runs 20 public practice episodes. Its older success criteria can yield higher scores than the leaderboard.
- `molmo.franka_pick_mini_strict` runs 20 episodes and `molmo.franka_pick_mini_strict_smoke` runs five. Both use the leaderboard's `strict_v1` criteria. For these evaluations, install Positronic from GitHub. The PyPI release available when this guide was written did not include them.

Run the following example from the root of this repository with the policy server listening on port 8000.

```bash
"$HOME/.local/share/uv/tools/positronic/bin/python" scripts/local_eval.py --eval=molmo.franka_pick_mini_strict --policy=.remote \
  --policy.address.host=localhost --policy.address.port=8000 \
  --output_dir=~/evals/molmo_strict
```

The [December 2 local evaluation notes](Docs/2026-12-02-simulator-updates.md) cover time limits, simulator versions, tests across replicas, and how to compare scores.

### Build and training environment

- In the Positronic repository, `docker/nebius_vm.sh create` provisions a Nebius VM with an L40S GPU (48 GB), 32 GB of RAM, and a 200 GB disk. Run `docker/nebius_vm.sh delete` when you finish. The VM incurs charges while it is running.
- Fine-tuning GR00T with a batch size of 64 requires about 50 GB of GPU memory. An 80 GB H100 is recommended.

## Submission rules

On November 28, each team could submit once per day. By December 8, the limit had increased to **four submissions per team per day**. The counter resets at 00:00 UTC. Failed submissions count toward the limit. The organizers restore an attempt only if the platform caused the failure.

A submission starts as `pending` and then moves to `running`. The running phase includes `provisioning`, `evaluating`, and `persisting`. The final status is `finished`, `errored`, or `cancelled`.

- Image or policy failures consume an attempt. The corresponding `reason_code` values are `image_unpullable`, `image_too_large`, `policy_setup_crash`, `policy_inference_crash`, `policy_oom`, `latency_budget_exceeded`, and `wall_clock_exceeded`.
- Platform failures use `provision_wedged`, `runner_unresponsive`, `internal_error`, or `quota_exceeded`.

### Fair play

- Each participant may belong to one team and use one account. Submitting through multiple accounts disqualifies the entire team.
- A team may have up to three members who share one account and API key. The account holder receives any prize.
- Teams may merge up to seven days before the final entry deadline if the combined team has at most three members.
- Do not share code or models privately with other teams. You may release them publicly if you have the right to do so.
- Do not access or tamper with the simulator, the scoring infrastructure, or other teams' data.
- You may train on materials you have the right to use, including public models and datasets, your own robot data, public simulator data, and scripted policies. If you use competition evaluation data for training, use only your own team's runs.
- Positronic and Nebius employees may participate but cannot qualify for the final round or win prizes.

## Physical robot tests, November 10–13

These tests did not count toward the competition standings. The organizers tested submissions from the top 10 teams as of November 10 on a real Franka arm. Each policy ran three episodes on each of 10 tasks, with a four-minute limit per episode. The organizers also tested the policies on 12 RoboLab tasks and published the results on the competition website.

In the simulator validation study, physical tests showed a clear performance difference in 14 pairs of policies. The simulator agreed in **13 of those 14 pairs**.

## Resources

### Team OPG research

[**Separating Controller Selection, Command Agreement, and Task Outcomes in Simulated Robot Manipulation**](Docs/papers/N25H/IEEE_Access/N25H_IEEE_Access_draft.pdf)

The December 16 research draft compares two policies on 210 competition tasks and reports 568 additional local simulations. In 36 pairs with matching initial images, a wider brightness correction doubled the number of first responses from the auxiliary controller from 8 to 16. Both policies completed 28 of the 36 trials.

- [Research draft (PDF)](Docs/papers/N25H/IEEE_Access/N25H_IEEE_Access_draft.pdf) · [Word](Docs/papers/N25H/IEEE_Access/N25H_IEEE_Access_draft.docx) · [Numerical checks and figure scripts (S1)](Docs/papers/N25H/IEEE_Access/Supplementary_File_S1.zip) · [Study notes in Korean](Docs/papers/N25H/IEEE_Access/PILOT.ko.md)
- [December 15 technical report](Docs/papers/N25H/2026-12-15/paper/N25H_paper_en.md) · [English draft (PDF)](Docs/papers/N25H/2026-12-15/paper/N25H_paper_en.pdf) · [Korean draft (PDF)](Docs/papers/N25H/2026-12-15/paper/N25H_paper_ko.pdf) · [Data guide](Docs/papers/N25H/2026-12-15/paper/README.en.md)
- [Research archive](Docs/papers/N25H/) · [Original Korean draft, December 14 (PDF)](Docs/papers/N25H/N25H_paper_ko.pdf)
- [Research journal in English](Docs/JOURNAL.md) · [Original Korean journal](Docs/JOURNAL.ko.md)

### Project documentation in Korean

- [Frequently asked questions](Docs/FAQ.md)
- [Positronic platform overview](Docs/POSITRONIC.md)
- [Model comparison](Docs/MODELS.md)
- [Team OPG strategy](Docs/STRATEGY.md)
- [GPU server setup](Docs/SETUP.md)

### Official resources

- [Competition home](https://competition.phail.ai) · [Get started](https://competition.phail.ai/start.html) · [Rules](https://competition.phail.ai/rules) · [Updates](https://competition.phail.ai/updates) · [Terms](https://competition.phail.ai/terms.html)
- [Positronic API documentation](https://platform.positronic.ro/docs) · [Positronic on GitHub](https://github.com/Positronic-Robotics/positronic)
- [Discord](https://discord.gg/PXvBy4NBgv) · [competition@phail.ai](mailto:competition@phail.ai)
