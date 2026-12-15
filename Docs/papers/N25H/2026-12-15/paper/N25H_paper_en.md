# Controller Selection Stability and Task Outcomes in Demonstration-Based Robot Manipulation

OPG   ·   Physical AI Competition 2026   ·   Stage 2   ·   15 December 2026   ·   Research draft

### Abstract

Can a robot reproduce an outcome by selecting a familiar demonstration? We compared two policies submitted by team OPG on 210 paired simulation tasks. N25H selects a trajectory controller from language, three RGB views and proprioception, then corrects its joint targets during execution. Its official score rose from 71.2087% for N13T to 75.9508%. The 28 tasks targeted before submission gained 17 raw points. The remaining 182 lost 7.0417 points, absorbing 41.4% of the gain.

We replayed 420 initial observations through both selectors. On five targeted tasks the policies selected different controllers but produced identical first action chunks. In paired runs on public layouts, four of these five diverged later. In one bottle transfer, N25H issued 727 identical commands at matching relative times in two runs. During that interval the first bottle rose by 20.57 cm in one run and 3.04 cm in the other.

Adding a uniform offset of ±3 to 8-bit RGB channels preserved 96.3% of the initial auxiliary selections. At ±4 that rate fell to 46.5%. Widening one correction range restored retention to 90.9% at ±4 in an exploratory replay. Whether this change improves task completion remains untested. The two submissions reused prior team experience, with one official run per task and policy. These data do not establish a causal gain on unseen tasks.

Keywords   ·   manipulation, imitation learning, controller selection, trajectory tracking, simulation

### What the comparison measures

The unit of comparison changes with the question. We use paired tasks for score changes, first observations for controller decisions and overlapping command sequences for object motion. Tracking all three makes it possible to locate where two apparently similar runs begin to differ.

Research manuscript from team records. The official scores reported here cover simulation only. The analysis has not undergone external peer review.

## 1  Introduction

N25H issued exactly the same 727 joint and gripper commands while moving two bottles of barbecue sauce into a bin in a public layout and in an official evaluation. Relative command times also agreed up to 51.20 s after the first recorded robot state. The first bottle rose by 20.57 cm on the public layout and by only 3.04 cm in the official run. Both bottles reached the bin on the public layout. Only one did so in the official run.

A demonstration-based policy must first find a suitable motion. It must then decide how long to follow it as new observations arrive. We ask how much of a score change came from the targeted tasks, how often a change in controller coincided with a change in the first or later commands, and how sensitive selection was to small perturbations of the input images.

## 2  Related work

### 2.1  Retrieving and executing demonstrations

Johns [[1](https://arxiv.org/abs/2105.06411)] estimated an end-effector pose for the start of interaction. VINN [[2](https://www.roboticsproceedings.org/rss18/p010.html)] predicted actions by finding neighbors in a learned visual representation. DOME [[3](https://arxiv.org/abs/2204.02863)] combined object segmentation and visual servoing to approach the start pose of a demonstration. The decomposition into retrieval, alignment and replay by Di Palo and Johns [[4](https://arxiv.org/abs/2312.12345)] is especially close to our setting.

**Table 1. Where demonstrations enter the policy**

| Study | Use of a demonstration | Corresponding step in N25H |
| :--- | :--- | :--- |
| VINN [[2](https://www.roboticsproceedings.org/rss18/p010.html)] | Estimate an action from visual neighbors. | Select a controller and track progress within its trajectory. |
| Retrieval and replay [[4](https://arxiv.org/abs/2312.12345)] | Retrieve a motion and align the interaction pose. | Require a similar start state and monitor errors during execution. |
| DINOBot [[5](https://arxiv.org/abs/2402.13181)] | Retrieve with DINO features and align pixel correspondences. | Compare pooled RGB images and joint states without estimating an object pose. |
| Dreczkowski et al. [[6](https://arxiv.org/abs/2511.10110)] | Separate alignment and interaction to reuse demonstrations across tasks. | Measure execution and score changes on a fixed task set. |

FISH [[7](https://www.roboticsproceedings.org/rss19/p009.html)] learns a residual policy through interaction. FlowRetrieval [[8](https://proceedings.mlr.press/v270/lin25a.html)] selects training data using optical flow. ACT [[9](https://arxiv.org/abs/2304.13705)] predicts sequences of actions. N25H stores the difference between a joint target and its reference state, then adjusts the next chunk according to the observed tracking error.

### 2.2  Measurements to keep separate

SIMPLER [[10](https://proceedings.mlr.press/v270/li25c.html)] paired simulated and physical outcomes after reducing visual and control discrepancies. LIBERO-Plus [[11](https://arxiv.org/abs/2510.13626)] tested changes to lighting and camera viewpoints, among other factors. Higham et al. [[12](https://arxiv.org/abs/2610.01351)] found that similar success rates can conceal differences between trajectories. We separate input perturbations at selection time from observations of object motion during execution.

## 3  A manipulation policy built from demonstrations

### 3.1  Controller library and selection order

N25H stores 128,917 motion steps in 187 extension controllers covering 118 tasks. Each controller comes from one demonstration. Several demonstrations may cover one task. We collected 157 from earlier OPG submissions and 30 from public environments and local runs. N13T had 173 controllers covering 105 tasks. The two libraries share 159 controller names, which need not imply identical parameters.

![Figure 1. N25H consults the M2 library only on the MolmoAct2 route. The session’s base policy supplies actions if no controller matches or tracking has ended.](figures/en/01_policy.png)

Figure 1. N25H consults the M2 library only on the MolmoAct2 route. The session’s base policy supplies actions if no controller matches or tracking has ended.

Inputs comprise an instruction, RGB images from two external cameras and a wrist camera, seven joint angles and the gripper state. We remove articles and “please”, apply signed hashing to words and adjacent word pairs, and normalize the resulting 512-vector. Candidate thresholds are a language dot product above 0.975, a maximum joint difference below 0.028 rad and a gripper difference below 0.09. Task IDs join evaluation records offline.

The common path compares 9 × 16 RGB means and 36 × 64 regions. Some standard tasks use contours. Some lab tasks check per-camera exposure and object features. The three base routes use MolmoAct2, MolmoBot and π₀.₅ [[17](https://arxiv.org/abs/2605.02881)][[18](https://arxiv.org/abs/2603.16861)][[19](https://arxiv.org/abs/2504.16054)].

Both policies have 133 controllers on the common path. The RoboLab standard group grew from 23 to 30 and the lab group from 17 to 24. N25H gives priority to the earlier visual test in the lab branch.

### 3.2  Fitting and tracking a local controller

We align demonstrated states and targets in simulation time. For each joint we store the difference between the target and the preceding reference state. We fit the local feedback gain from this residual and the corresponding change in joint angle. At inference, we find a nearby point in the trajectory and apply a bounded correction to its targets.

For each demonstration and joint, let r be the sum of products of residuals and observed angle increments divided by the sum of squared residuals plus 0.0001. The controller sets K to 0.11(1−r) clipped to [0.025, 0.105]. This procedure estimates per-demonstration tracking coefficients. The base models remain fixed.

After the first response the tracker searches up to three steps on either side of the current position c. Let Qⱼ be mean absolute joint error, Gⱼ the absolute gripper difference and Vⱼ the mean absolute difference of visual summaries across the three cameras. The tracker selects the valid index j minimizing

> J(j) = Qⱼ + 0.025 Gⱼ + 0.001 Vⱼ + 0.007 |j − c|　(1)

Let e be the reference angle minus the observed angle at the chosen index, ū the reference command and k the zero-based index within the chunk. The corrected joint target is given below. The clip function restricts a value to the stated interval and [x]₊ denotes max(x, 0).

> uₖ = ūₖ + exp(−0.29k) · clip(K sign(e) [|e| − 0.006]₊, −0.009, 0.009)　(2)

A chunk contains at most 30 actions. Large joint deviations or repeated visual misalignment can terminate tracking. A maximum joint error above 0.22 rad triggers immediate termination. Chunk boundaries and gripper errors provide additional checks. Equations (1) and (2) describe the shared tracker.

Corrections apply to seven joint targets until the stored chunk boundary. The gripper follows its recorded target. Errors up to 0.006 rad receive no correction. Once tracking ends, the same session does not select the auxiliary controller again.

## 4  Evaluation data and comparisons

### 4.1  Tasks and scores

Stage 2 averages the MolmoSpaces [[15](https://arxiv.org/abs/2602.11337)] and RoboLab [[16](https://arxiv.org/abs/2604.09860)] scores [[20](https://competition.phail.ai/rules)]. Each environment has 50 standard and 55 lab tasks. Standard RoboLab awards partial credit for subtasks. The other three groups have binary outcomes. The equal group sizes across environments make the total percentage equal to 100 times the raw sum divided by 210.

We matched the two submissions by environment, split and task ID. Order and time limits agreed. Each official policy–task pair ran once. We report paired differences without estimating repeatability or a causal effect.

### 4.2  Defining the targeted tasks before submission

Before submitting N25H, we compared the two candidate policies using initial observations from N3, N9C and N13T. All three comparisons yielded the same 28 tasks with a different controller selection. Passing control directly to a base model counted as one possible choice. We call the other 182 tasks the retained group. This grouping does not require identical observations or trajectories in the two official runs.

The targeted group contained 22 tasks with zero credit and six with partial credit under N13T. All 142 tasks with full credit were in the retained group. Selecting low-scoring tasks for intervention allows apparent recovery through regression to the mean. We report both groups separately because model selection and repeated benchmark use can bias observed changes [[13](https://www.jmlr.org/papers/v11/cawley10a.html)][[14](https://arxiv.org/abs/2606.04233)].

### 4.3  Overlap with demonstrations

The rules allow teams to train on data from their own evaluations [[20](https://competition.phail.ai/rules)]. We matched task IDs within each split against the N25H extension library and the selected M2 demonstrations. The 61 selected M2 demonstrations cover 26 tasks. Sixteen also appear among the 118 extension tasks, giving a union of 128.

**Table 2. Official raw scores grouped by coverage in the two libraries**

| Task ID in a library | Tasks | N13T | N25H | Change |
| :--- | ---: | ---: | ---: | ---: |
| Present | 128 | 95.8333 | 110.8333 | +15.0000 |
| Absent | 82 | 53.7050 | 48.6633 | −5.0417 |
| All tasks | 210 | 149.5383 | 159.4967 | +9.9583 |

Even if an ID was absent from both libraries, the underlying base models might have seen the task. Earlier OPG evaluations also exposed outcomes. The remaining 82 tasks do not constitute an independent test set.

### 4.4  Replaying the same observation through two selectors

We recovered the first camera frames for every task from each submission, then encoded and decoded them once at JPEG quality 90, matching the transport codec. We fixed the instruction, images and robot state while recomputing the selector and first auxiliary response. Two sources and two policies on 210 tasks gave 840 evaluations of the auxiliary path. The assigned base route agreed for every task. When no auxiliary response was produced we recorded the handoff and did not run the base model.

We tracked controller identity separately from action values. Each command contains eight targets. We compared chunk lengths and SHA-256 digests of the target arrays serialized as little-endian 64-bit floats. The presence or absence of an auxiliary reply agreed with the execution logs for all 420 matched observations.

## 5  Results

### 5.1  Gains on targeted tasks and losses elsewhere

N25H scored 159.4967 out of 210. The increase of 9.9583 raw points corresponds to 4.7421 percentage points. Gains across 24 tasks totaled 19.9583 points, losses across 12 totaled 10 points and 174 scores stayed unchanged. Standard RoboLab accounted for 7.9583 points of the net gain.

**Table 3. Official submissions paired across 210 tasks**

| Split | Tasks | N13T | N25H | Change | Up / tied / down |
| :--- | ---: | ---: | ---: | ---: | ---: |
| MolmoSpaces standard | 50 | 50 | 49 | −1 | 0 / 49 / 1 |
| MolmoSpaces lab | 55 | 40 | 42 | +2 | 3 / 51 / 1 |
| RoboLab standard | 50 | 29.5383 | 37.4967 | +7.9583 | 15 / 30 / 5 |
| RoboLab lab | 55 | 30 | 31 | +1 | 6 / 44 / 5 |
| All tasks | 210 | 149.5383 | 159.4967 | +9.9583 | 24 / 174 / 12 |

![Figure 2. Accounting for the change in raw points. The intermediate levels add observed differences by group. No separate model received those intermediate scores.](figures/en/02_points.png)

Figure 2. Accounting for the change in raw points. The intermediate levels add observed differences by group. No separate model received those intermediate scores.

The 28 targeted tasks rose from 3.1667 to 20.1667 points. Twenty improved, seven tied and one regressed. Of the 17.5 points gained on improving tasks, 11.5 fell within the range already achieved by N9C on those same tasks. Some gains therefore recovered earlier performance.

In the retained group, 11 tasks lost 9.5 points while four gained 2.4583. The net loss of 7.0417 points offset 41.4% of the target gain. RoboLab lab provides a concrete example. Its ten targeted tasks gained five points and the remaining 45 lost four, leaving a net increase of one point.

### 5.2  Changing the policy while holding observations fixed

We first compared the policies on 210 initial observations from N13T and repeated the comparison on 210 from N25H. With either source, 99 of the 182 retained tasks had the same auxiliary controller and the same first action chunk for both policies. Both policies handed the other 83 tasks to a base model. Our replay cannot establish whether the resulting base-model actions matched.

**Table 4. First responses on the 28 targeted tasks by observation source**

| Response type | N13T inputs | N25H inputs |
| :--- | ---: | ---: |
| Only one policy produced an auxiliary response | 13 | 12 |
| Both responded with different first chunks | 10 | 11 |
| Both responded with identical first chunks | 5 | 5 |
| Total | 28 | 28 |

When we fixed N25H and changed only the observation source, eight retained tasks switched controller choice. Their net loss was one point. The other 174 lost 6.0417 points. A different first selection under a different observation can explain only a small part of the aggregate loss.

### 5.3  Five tasks with different controllers and identical first chunks

The same five targeted tasks had matching first chunks for both observation sources. Their combined official score rose from 0.5 to 4.5. To examine later actions we compared the two policies on the public default layouts, where paired execution logs were available.

**Table 5. Initial agreement in command values and relative timestamps on public layouts**

| Task | Chunk | Prefix | End (s) | Total A | Total B |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Transfer sauce bottles | 22 | 360 | 25.07 | 1,089 | 727 |
| Discard snacks | 17 | 84 | 5.93 | 1,474 | 978 |
| Move green limes | 17 | 29 | 2.07 | 471 | 471 |
| Fruit into wooden bowl | 27 | 233 | 16.27 | 233 | 233 |
| Move wooden spatula | 26 | 335 | 23.40 | 506 | 554 |

A denotes N13T and B denotes N25H. Chunk is the number of commands in the first replay response. Prefix is the number of consecutive matching commands from the start of the paired public runs. End is the time of their last match.

Later commands diverged on four tasks. On the wooden-bowl task all 233 commands matched. Both policies succeeded on this public layout, although their official scores were zero and one respectively.

### 5.4  Object motion during identical commands

We compared the 16 targeted standard RoboLab tasks once per policy on the public default layout. We reused four earlier N13T trials and ran the remaining 12. Results for all 16 N25H trials were available only after submission. Every task in this comparison had previously received less than full official credit under N13T. This is a selected diagnostic sample.

**Table 6. Sum of raw scores on 16 targeted standard RoboLab tasks**

| Evaluation | N13T | N25H | Change |
| :--- | ---: | ---: | ---: |
| Public default layout | 8.8333 | 16.0000 | +7.1667 |
| Official evaluation | 3.1667 | 13.1667 | +10.0000 |

In official evaluation, N25H completed 12 tasks. It received two-thirds credit on the three-fruit task and half credit on the sauce bottles. Moving the mouse and packing two cans both scored zero. We compared N25H across layouts in two of these runs.

![Figure 3. Object heights relative to the start of each run. Only periods with identical joint and gripper targets and relative command times are shown. The vertical lines mark the first sampled 3D separation above 1 cm.](figures/en/03_contact.png)

Figure 3. Object heights relative to the start of each run. Only periods with identical joint and gripper targets and relative command times are shown. The vertical lines mark the first sampled 3D separation above 1 cm.

In the sauce task, all 727 public commands and timestamps matched the start of the official sequence. Through 51.20 s the first bottle rose by at most 20.57 cm on the public layout and 3.04 cm in the official run. The latter continued to 1,132 commands. In the packing task, the first 453 commands agreed through 31.60 s. The two recorded positions of the tomato soup can already differed by more than 1 cm at 17.73 s.

Time zero is the first recorded robot state. Object poses were used only for post-run analysis. Matching initial object poses in these two cases does not isolate contact dynamics, tracking error or compute latency.

### 5.5  Image offsets and controller selection

N25H issued auxiliary commands on 127 observations from each submission, or 254 of the 420 initial observations. The other 166 passed directly to the base policy. Keeping the instruction and robot state fixed, we added the same integer δ to every 8-bit RGB channel in all three images and clipped values to [0, 255]. A three-level change means three pixel units. It cannot be interpreted as a percentage change in physical illumination.

For each positive magnitude d, we pooled +d and −d over the 254 observations with an initial auxiliary choice. These 508 decisions share tasks and source observations. Each comparison uses paired observations from the same task. Every retained controller also produced the same first action chunk.

![Figure 4. Fraction of original auxiliary choices retained at each tested offset. Zero uses 254 reference observations. We defined the wider correction range after official evaluation.](figures/en/04_sensitivity.png)

Figure 4. Fraction of original auxiliary choices retained at each tested offset. Zero uses 254 reference observations. We defined the wider correction range after official evaluation.

**Table 7. Selection outcomes for the submitted policy**

| RGB offset | Retained | Other auxiliary | Base policy | Retention |
| :--- | ---: | ---: | ---: | ---: |
| ±1 | 494 | 13 | 1 | 97.2% |
| ±2 | 491 | 14 | 3 | 96.7% |
| ±3 | 489 | 15 | 4 | 96.3% |
| ±4 | 236 | 12 | 260 | 46.5% |
| ±6 | 210 | 1 | 297 | 41.3% |
| ±8 | 206 | 0 | 302 | 40.6% |
| ±12 | 81 | 0 | 427 | 15.9% |

Moving from ±3 to ±4 reduced the retained count by 253. Handoffs to the base policy rose from four to 260. Swapping the two external camera inputs without changing pixel values preserved all 254 initial auxiliary choices.

### 5.6  An exploratory change to the correction range

Why did retention fall so sharply between adjacent input levels? The common visual check requires mean absolute error of at most 3.2 and a maximum of 6.5 across cameras. Before this check, the policy estimates a shared offset from the two exterior views. The submitted version applies a correction only for an estimated magnitude of two or three, subject to additional channel and wrist-view consistency tests.

We evaluated three settings on the saved frames. We disabled the common correction, retained the submitted setting or widened the admissible range to 2–6. The last condition was chosen after observing the drop. All other checks were fixed. The three settings agreed on all 420 original inputs.

**Table 8. Number of original choices retained out of 508 comparisons per column**

| Allowed magnitude | ±2 | ±3 | ±4 | ±6 | ±8 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Disabled | 485 | 479 | 235 | 210 | 206 |
| Submitted, 2 or 3 | 491 | 489 | 236 | 210 | 206 |
| Exploratory, 2–6 | 491 | 489 | 462 | 451 | 206 |

At ±4 the wider range preserved all 236 choices retained by the submitted policy and recovered 226 more, yielding 462 out of 508. At ±8 both variants preserved 206. For ±3 and ±4 we also added the offset before the JPEG round trip. Retained counts matched the post-JPEG experiment for all three settings.

**Table 9. Retention at ±4 by the original controller group**

| Original controller group | Pairs | Submitted | Wider range |
| :--- | ---: | ---: | ---: |
| Common visual check | 256 | 19 | 245 |
| Lab-specific check | 92 | 92 | 92 |
| Standard RoboLab | 120 | 120 | 120 |
| M2 controller | 40 | 5 | 5 |
| Total | 508 | 236 | 462 |

All 226 additional retained choices came from the common visual path. This result locates the change in this test. Widening the correction could also make a genuinely different scene look familiar. A new evaluation would need distractor objects, changed layouts and complete rollouts to count false matches and measure final scores. The wider setting has no official score.

## 6  Discussion

### 6.1  Interpreting the score change

N25H lost full credit on nine of the 142 tasks completed by N13T. Even among 113 tasks completed on all three earlier submissions, N3, N9C and N13T, five regressed. A forecast that holds every earlier success fixed will miss those losses. Choosing the highest-scoring available comparator may also induce selection bias.

All 28 targeted tasks appear in the N25H extension library. Earlier experience on the same task, demonstration choice, visual tests and execution conditions varied together. The comparison cannot attribute points to the number of demonstrations or to an individual controller. The groups in Table 2 differ in task composition and difficulty.

The N25H server also contains a separate recovery rule for returning to a yellow block when instructed to place it in a cup. The first-response experiment did not exercise this later behavior. Its contribution to the official score remains unknown.

### 6.2  Controls for a follow-up study

A matched design should fix both targeted tasks and prior successes, randomize policy order and repeat each layout. A second comparison should separate demonstration and evaluation data by task, object and layout, and include a base policy with retrieval disabled. A held-out brightness test should measure false admissions and final scores jointly.

To explain diverging object paths, a follow-up should record gripper contact, lift height, pose during transit and placement after release. Current records do not separate compute latency from physical contact differences. All official results analyzed here are simulated.

## 7  Conclusion

N25H improved the overall score by 4.7421 percentage points. Losses elsewhere offset 7.0417 of the 17 points gained on targeted tasks. Two policies could choose different controllers but send the same first commands. A single policy could send the same sequence while an object moved differently. A useful evaluation therefore records selection, execution and the object’s progress toward the goal separately.

### Data and reproducibility

The official submission IDs are 70a7c67ca793977 (N13T) and 2f6eadb812998399 (N25H). The supplement contains paired scores, replay outcomes, synthetic-input counts and tabulated results. Original demonstrations and model assets are stored separately. This team report has not undergone external peer review.

## References

Titles link to the versions consulted. Preprints are identified by their arXiv numbers.

[1] Johns (2021). [Coarse-to-Fine Imitation Learning: Robot Manipulation from a Single Demonstration](https://arxiv.org/abs/2105.06411). *arXiv:2105.06411*.

[2] Pari et al. (2022). [The Surprising Effectiveness of Representation Learning for Visual Imitation](https://www.roboticsproceedings.org/rss18/p010.html). *Robotics: Science and Systems XVIII*.

[3] Valassakis et al. (2022). [Demonstrate Once, Imitate Immediately (DOME): Learning Visual Servoing for One-Shot Imitation Learning](https://arxiv.org/abs/2204.02863). *arXiv:2204.02863*.

[4] Di Palo & Johns (2024). [On the Effectiveness of Retrieval, Alignment, and Replay in Manipulation](https://arxiv.org/abs/2312.12345). *IEEE Robotics and Automation Letters 9(3), 2032–2039*.

[5] Di Palo & Johns (2024). [DINOBot: Robot Manipulation via Retrieval and Alignment with Vision Foundation Models](https://arxiv.org/abs/2402.13181). *IEEE ICRA, 2798–2805*.

[6] Dreczkowski et al. (2025). [Learning a Thousand Tasks in a Day](https://arxiv.org/abs/2511.10110). *Science Robotics 10(108), eadv7594*.

[7] Haldar et al. (2023). [Teach a Robot to FISH: Versatile Imitation from One Minute of Demonstrations](https://www.roboticsproceedings.org/rss19/p009.html). *Robotics: Science and Systems XIX*.

[8] Lin et al. (2025). [FlowRetrieval: Flow-Guided Data Retrieval for Few-Shot Imitation Learning](https://proceedings.mlr.press/v270/lin25a.html). *Proc. 8th CoRL, PMLR 270, 4084–4099*.

[9] Zhao et al. (2023). [Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705). *arXiv:2304.13705*.

[10] Li et al. (2025). [Evaluating Real-World Robot Manipulation Policies in Simulation](https://proceedings.mlr.press/v270/li25c.html). *Proc. 8th CoRL, PMLR 270, 3705–3728*.

[11] Fei et al. (2025). [LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models](https://arxiv.org/abs/2510.13626). *arXiv:2510.13626*.

[12] Higham et al. (2026). [Is Success All You Need? Investigating the Impact of Input Perturbations on VLA Behaviour in Tabletop Manipulation Tasks](https://arxiv.org/abs/2610.01351). *arXiv:2610.01351*.

[13] Cawley & Talbot (2010). [On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation](https://www.jmlr.org/papers/v11/cawley10a.html). *Journal of Machine Learning Research 11(70), 2079–2107*.

[14] Jiang et al. (2026). [What Are We Actually Benchmarking in Robot Manipulation?](https://arxiv.org/abs/2606.04233). *arXiv:2606.04233*.

[15] Kim et al. (2026). [MolmoSpaces: A Large-Scale Open Ecosystem for Robot Navigation and Manipulation](https://arxiv.org/abs/2602.11337). *arXiv:2602.11337*.

[16] Yang et al. (2026). [RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies](https://arxiv.org/abs/2604.09860). *arXiv:2604.09860*.

[17] Fang et al. (2026). [MolmoAct2: Action Reasoning Models for Real-world Deployment](https://arxiv.org/abs/2605.02881). *arXiv:2605.02881*.

[18] Deshpande et al. (2026). [MolmoB0T: Large-Scale Simulation Enables Zero-Shot Manipulation](https://arxiv.org/abs/2603.16861). *arXiv:2603.16861*.

[19] Physical Intelligence et al. (2025). [π₀.₅: a Vision-Language-Action Model with Open-World Generalization](https://arxiv.org/abs/2504.16054). *arXiv:2504.16054*.

[20] Nebius & Positronic Robotics (2026). [Physical AI Competition — Rules](https://competition.phail.ai/rules). *Stage 2, accessed 14 December 2026*.


### Acknowledgements

Positronic Robotics provided the official robot data and evaluations. This study analyzes simulation results and includes separate local comparisons run by OPG.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).
