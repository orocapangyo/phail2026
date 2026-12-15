# External materials and attribution

Review the terms for the exact inputs you plan to use. A registry download alone does not determine redistribution rights. This source archive includes no third-party model weights, Docker layers, raw trajectories or simulator assets. The code licence covers original OPG contributions only. Keep all upstream notices with any independently obtained materials.

## Inputs used by the deployment

| Component | Evidence and treatment |
|---|---|
| OPG source and Docker recipe | The [Apache 2.0 text](LICENSE) and [notice](NOTICE) are for original code in this directory. The container also calls code and loads assets from a separate prebuilt base. |
| Pinned base A | [Registry repository](https://hub.docker.com/r/robertchoi0631/molmoact2-droid-steps5) and [lock](build.lock.json). The base contains third-party components, prior team routing code and derived weights. No blanket redistribution licence is asserted for the image. Obtain it separately only where permitted. |
| OPG M2 and N25H parameter files | The reader may supply previously authorised files or retrieve the two pinned layers. They include compressed trajectory references and visual summaries. They are excluded from the code licence and from this archive. Review dataset and model rights before any redistribution. |
| Positronic | [Source and licence](https://github.com/Positronic-Robotics/positronic) under Apache 2.0. The base includes its own copy of the licence. The local scorer uses a separate, pinned client and simulation server. |
| MolmoBot | [Ai2 repository](https://github.com/allenai/MolmoBot) and [DROID model card](https://huggingface.co/allenai/MolmoBot-DROID) identify Apache 2.0. OPG deployment notes record conversion of the source tensors to bfloat16. The deployed checkpoint differs from the original download. |
| MolmoAct2 | [Ai2 project §7](https://github.com/allenai/molmoact2/blob/main/README.md) states Apache 2.0 for the model and refers to responsible use. The [DROID snapshot](https://huggingface.co/allenai/MolmoAct2-DROID/tree/d8c1abd8a27d8e859455bbe514df2bcc617db0fb) should be reviewed with that statement. A [metadata proposal](https://huggingface.co/allenai/MolmoAct2-DROID/discussions/1) is not itself a grant. Check incorporated components separately. |
| Qwen tokenizer | [Qwen3-4B-Instruct-2507 licence](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE) lists Apache 2.0. The snapshot identifier observed in the base was cdbee75f17c01a7cc42f958dc650907174af0554. |
| OpenPI and π₀.₅ | [OpenPI repository](https://github.com/Physical-Intelligence/openpi) has Apache 2.0 code. The [Positronic DROID integration](https://github.com/Positronic-Robotics/positronic/blob/bba4e91b340d3957661db6fe1e92693b61b49e40/positronic/vendors/openpi/server.py) references a separate joint-position checkpoint under gs://openpi-assets-simeval/pi05_droid_jointpos. Redistribution terms for these exact converted weights and the bundled PaliGemma tokenizer remain to be established. Check [Google’s terms](https://ai.google.dev/gemma/terms) for relevant components. |
| RoboLab and simulation dependencies | [RoboLab](https://github.com/NVlabs/RoboLab/tree/dc3383888b7279b4256312268a35a5f9046c44d3) and its third-party notices, Isaac Sim, Isaac Lab, drivers and runtime dependencies are installed independently. Review the applicable terms, including NVIDIA's simulator terms, before setup. |

The archive is a reproduction of a deployed inference method with fitted parameter inputs. Distribution of the original base or training set is outside its scope. The [competition terms](https://competition.phail.ai/terms), especially §§12–15, also govern the team's rights and responsibilities. Team ownership of contributions does not resolve terms of incorporated models or input data.

## Robot data and evaluation credit

Positronic Robotics provided the official robot data and evaluations discussed in this work. The results analysed here concern simulation. OPG ran the public-layout comparisons separately.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).
