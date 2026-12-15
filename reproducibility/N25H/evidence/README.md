# What was reproduced

15 December 2026 · local simulation only

The [reconstruction report](rebuild.json) records the digest of the submitted manifest. We compared both generated layer archives and both generated configuration files byte for byte against the archived M2 and N25H inputs. The marker for the complete image is the 49-layer manifest. The package contains no copy of the 47 inherited blobs.

An anonymous registry metadata check matched the advertised digest and length of each of those 47 blobs. The fresh builder read 18,598,498 bytes of inputs. The separate Docker build reused previously available base layers. We ran 72 policy unit tests in the resulting runtime. A clean installation of the local evaluation client also passed the tests.

## Three public layouts

| RoboLab standard task | Rebuilt local | Submitted image, local | Official N25H | Identical executed targets | Largest time difference |
|---|---:|---:|---:|---:|---:|
| #41 Move orange or lime | 1.000 | 1.000 | 1.000 | 233 / 233 | 66.667 ms |
| #3 Move sauce bottles | 1.000 | 1.000 | 0.500 | 727 / 727 | 0 ms |
| #24 Mouse on keyboard | 1.000 | 1.000 | 0.000 | 569 / 569 | 0 ms |

We fixed the three task IDs before this comparison. Each is a case with a prior successful local trial. These checks are deliberately selected and cannot estimate the full benchmark score.

The [first clean Docker build](local-score.json) and [archived submitted image](original-image.json) each ran once per task. Runs used the public default scenes, observed environment seed 0, the default instruction, the charged-time option and the native RoboLab subtask scorer. Each episode terminated with a score. The positive control used a freshly installed client. See [the original public versus official task pairs](../paper/tables/public_official.csv) for the hosted scores.

[Command comparison](paired-commands.json) uses the emitted joints and target gripper positions in the episode files. Values were compared as eight float64 columns. The SHA-256 values use contiguous little-endian data. All 1,529 command vectors and all intervals after the first command matched. For task 41, the first joint command arrived 133.333 ms after the first recorded state on the rebuild and 200.000 ms on the archived image. This explains why the timing prefix from the first state is zero even though the interval prefix is 233.

The number of inference calls can differ when a final response is queued near episode termination. It is distinct from the count of actions applied in simulation. In the two fruit runs, 12 and 11 calls both resulted in 233 executed commands. Comparing the [recorded streams](../compare_runs.py) avoids counting the unused tail of a response.

A separate [end-to-end check](launcher.json) used the public launcher on a second no-cache build and a fresh client installation. The fruit task scored 1.000. It used the existing licensed simulator and asset installation on the same workstation.

The paper's bottle example compares a public scene with an official evaluation. The table above compares two local runs with a fixed public layout. Both comparisons concern the same task and answer different questions.

Positronic Robotics provided the official robot data and evaluations. OPG performed the local checks.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).
