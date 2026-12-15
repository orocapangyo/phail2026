# Controller Selection Stability and Task Outcomes in Demonstration-Based Robot Manipulation

OPG · Physical AI Competition 2026 · Stage 2 · 15 December 2026 · Research draft

[English PDF](N25H_paper_en.pdf) · [Word](N25H_paper_en.docx) · [Markdown](N25H_paper_en.md) · [Korean edition](README.md) · [References](references.bib) · [Test environment](../INSTALL.md)

The paired score rose by 4.7421 percentage points. A gain of 17 raw task points on 28 targeted tasks was partly offset by a loss of 7.0417 on the other 182. The original controller choice survived 236 of 508 paired sign and observation comparisons at a uniform RGB shift of magnitude four. Widening the allowed correction range retained 462 choices in the exploratory replay. The unofficial setting still requires a task-level evaluation.

## Check the paper offline

Sum each policy’s 210 task scores, divide by 210 and multiply by 100 to recover the reported percentage.

[Task-level data](tables/tasks.csv) identify a task by suite and zero-based position. A and B refer to the N13T and N25H observations. [Group scores](tables/groups.csv) and [summary statistics](tables/summary.json) support Tables 2–4. [Public comparisons](tables/paired_public.csv), [public and official runs](tables/public_official.csv) and [pose summaries](tables/pose_traces.csv) support Tables 5–6 and Figure 3. In the public versus official comparison A is the public run. Heights use centimetres and separations use millimetres.

[Joint outcomes](tables/decisions.csv) count the observations producing each combination of three selector decisions. [Sensitivity](tables/sensitivity.csv) aggregates the 420 initial observations across 20 conditions. Retention is conditional on an initial auxiliary selection. Each nonzero offset magnitude combines both signs. [An additional breakdown](tables/baseline.csv) separates tasks by their earlier credit. It was computed after submission.

To rerun the original selector experiment one would also need the camera streams, model inputs and original runtime. These are excluded from the paper materials.

The English research draft was prepared with assistance from OpenAI Codex for writing, translation, computational checks and plotting code. Author review remains pending.

Positronic Robotics provided the official robot data and evaluations. The submitted runs discussed here were simulations.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).
