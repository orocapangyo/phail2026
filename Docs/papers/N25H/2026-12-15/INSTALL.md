# N25H test environment and reproduction record

OPG · 15 December 2026 · Simulation submission 2f6eadb812998399

This document records the environment used by OPG. The files published here support numerical checks. Running the controller requires separately authorised policy code, trained parameters, external layers, a simulator and licensed assets. See [external components](THIRD_PARTY.md).

## Reconstructed image

The team used CPython 3.13.13 and zlib 1.3.1 to reconstruct the two added layers and both configuration files. Each matched the archived bytes. The [reconstruction report](evidence/rebuild.json) records 47 inherited layers totalling 40,340,061,364 compressed bytes and a 49-layer manifest with SHA-256 digest 53e5c2a57ad262caa4ceaa87f9dcf229da029b26302dfe2f68b158c6b7fcccb8.

An independent Docker build produced a different image ID. The team compared the startup configuration, the inherited filesystem layers and the hashes of seven runtime files. Eight reconstruction checks and 72 policy tests passed in the local verification process.

## Local evaluation

| Component | Configuration tested |
|---|---|
| Hardware | Two NVIDIA RTX A5000 GPUs, with one GPU for the policy and one for simulation. The policy container used 14 CPU cores and a 38 GiB memory limit. |
| Simulator | [RoboLab 0.3.3](https://github.com/NVlabs/RoboLab/tree/dc3383888b7279b4256312268a35a5f9046c44d3), Isaac Sim 6.0.1 and Isaac Lab 3.0.0b2.post1 |
| Client | [Positronic revision fcec6e58](https://github.com/Positronic-Robotics/positronic/tree/fcec6e5812cd93a2d0ed568edece887486e42ea7), 15 Hz targets, 15 s inference timeout, charged inference time |
| Conditions | Public default layouts and instructions, seed 0, three previously successful tasks, native fractional subtask scores |

The [paired results](evidence/README.md) distinguish a local rebuilt image from the archived image under the same conditions. The official score comes from 210 tasks. To check it, sum the N25H column in the [paired task table](paper/tables/tasks.csv) and divide by 2.1. The result is 75.9508% when rounded to four decimal places.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).
