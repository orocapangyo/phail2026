# What changes when a robot selects a different demonstration?

OPG · Physical AI Competition 2026 · Stage 2 · Submitted policy N25H

The largest gain came from 28 tasks that we targeted before the last submission. They gained 17 raw points. The other 182 lost a net 7.0417. Nine previously complete tasks alone cost 8.3333 points. A forecast that carried every prior success forward would have missed those losses.

| Official simulation results | N13T | N25H | Change |
|---|---:|---:|---:|
| Total over 210 tasks, % | 71.2087 | 75.9508 | +4.7421 percentage points |
| Targeted, 28 tasks | 3.1667 | 20.1667 | +17.0000 raw |
| Retained, 182 tasks | 146.3717 | 139.3300 | −7.0417 raw |
| All 210 tasks | 149.5383 | 159.4967 | +9.9583 raw |

The rows are rounded separately. The total divides the unrounded sum by 210 and multiplies by 100. We paired entries by environment, split and position. Each policy had one official run per task. N13T was a prior high-scoring entry. Both selection of the comparator and exposure to the evaluation tasks limit generalisation.

## How to build a controller

1. Collect one successful demonstration in the permitted simulator. Log state, target and camera data against simulation time. The state has seven joint angles and one gripper value. Keep the instruction and three start images in a fixed order. Preserve the difference between a requested target and a measured state.
2. Check that action indices strictly increase and that the state stream is sampled at approximately 15 Hz. At action gaps, start a new segment and cap action chunks at 30. The [fitter](src/fit.py) aligns reference states with targets. It stores the joint residual, the bounded gripper target, the chunk endpoint and a visual profile for every third step. [A synthetic example](demo_fit.py) executes this path using a fixture contained in the source.
3. For each joint, sum the product of its command residual and observed position increment. Divide by the sum of squared residuals plus 0.0001. Call the result r. Set the feedback gain to 0.11 × (1 − r), clipped to the interval from 0.025 to 0.105. This is a per-demonstration fit. The underlying large policies stay fixed.
4. Keep the start state, 512-component instruction vector and three 9 × 16 RGB summaries. Store partial views of the reference sequence at lower resolution for online tracking. Test the start decision on earlier inputs to identify regressions. [Image fitting](src/camera_fitting.py) and [motion checks](src/robot_fit.py) expose the relevant filters.

The N25H extension holds 187 controllers for 118 task IDs and 128,917 motion steps. Of the demonstrations, 157 came from earlier OPG submissions and 30 from local runs. The common, standard-specific and lab-specific paths contain 133, 30 and 24 controllers. The deployed M2 file contains 61 additional controllers, reached only on the MolmoAct2 route. Some task IDs occur in both libraries. The union is 128 of 210 tasks. The [competition rules](https://competition.phail.ai/rules) permit a team's own prior evaluation data. This study measures changes on a familiar suite.

The release rebuilds inference using two fitted parameter files. The original scene records and the full historical search that selected individual demonstrations are outside the package. Reproducing the learned library from raw data would require those records.

## How the deployed policy acts

- At the first observation, [the server](src/policy/h3_server.py) selects a base route using its inherited stack. The extension gets the opportunity to provide an action chunk. If the extension misses on the MolmoAct2 route, M2 can also be queried. The other workers are MolmoBot and π₀.₅. The [queue](src/parent/skill_queue.py) maintains controller state per session.
- On the [common path](src/parent/learned.py), lowercase and tokenise the instruction, drop articles and “please”, and hash words and adjacent word pairs with a signed CRC32 mapping. Normalise the vector. Require similarity above 0.975, maximum joint difference below 0.028 rad and gripper difference below 0.09. Use task IDs only to join evaluation records offline.
- Compare the camera means with both exterior orders. The common visual gate accepts mean absolute error up to 3.2 and worst-view error up to 6.5. When candidates look similar, a duration penalty favours shorter routes. [The extension](src/policy/extension.py) also uses local regions, contours and separate lighting checks. A consistent exposure shift of two or three intensity levels may be corrected for matching.
- At each following observation, search up to three steps on either side of the expected index. Minimise the mean absolute joint error plus 0.025 times gripper error, 0.001 times visual error and 0.007 times distance from the expected index. For joint error e, remove a 0.006 rad dead band, multiply the signed remainder by the fitted gain and limit the correction to ±0.009 rad. Decay it by exp(−0.29 k) within a chunk, starting at k = 0.
- End tracking when the trajectory finishes, the instruction changes, inputs become unusable or tracking drifts beyond its limits. The session can then continue on its base route. A separate recovery rule for a yellow block was present in the submitted server. Its contribution was not isolated.

![Selection and tracking loop](paper/figures/en/01_policy.png)

## Three diagnostics another team can reuse

**Separate selection from execution.** Replay both selectors on the same initial observation and compare the full first action chunk. On five targeted tasks, the two policies selected different controllers yet returned the same first chunk. On public layouts the later commands diverged on four of those tasks. Run comparisons beyond the first response.

**Measure the object during the shared command prefix.** In one public and one official N25H run, the first 727 joint and gripper targets and relative command times matched. The initial bottle rose by up to 20.57 cm in one and 3.04 cm in the other. Compare object trajectories and contacts where available before assigning the failure to controller selection or timing. The logs do not establish a unique cause.

**Count incorrect switches and handoffs separately.** Perturb the original RGB channels immediately before selection. For an offset magnitude of four, 236 of 508 decisions retained the original auxiliary choice. Expanding the accepted exposure correction from 2–3 to 2–6 recovered 226 choices. All additional retentions came from the common branch. Widening the gate could also accept distractors. We did not submit that variant or measure its closed-loop success. Test it on new layouts and negative examples before adoption.

## Evidence and credit

The [paper](paper/N25H_paper_en.pdf) provides the design, controls and limitations. The [data and code guide](paper/README.en.md) explains the 420 input observations and 8,400 replay conditions. See the [baseline breakdown](paper/tables/baseline.csv), [local reproduction record](evidence/README.md) and [installation steps](INSTALL.md).

Positronic Robotics supplied the official robot data and evaluations. All N13T and N25H results in this comparison were obtained in simulation. OPG ran the separate public-layout checks.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).

