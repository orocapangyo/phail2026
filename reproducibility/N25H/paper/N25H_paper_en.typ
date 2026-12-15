#let sans = ("Liberation Sans","Noto Sans CJK KR","DejaVu Sans")
#let serif = ("Libertinus Serif","Noto Serif CJK KR","DejaVu Serif")
#let ink = rgb("#142f43")
#let main = rgb("#172831")
#let muted = rgb("#435a6b")
#let accent = rgb("#056a69")
#let rule = rgb("#c9d8dc")
#let hair = 0.5pt+rule
#set document(title: "Controller Selection Stability and Task Outcomes in Demonstration-Based Robot Manipulation",author:"OPG",keywords:("robot manipulation", "demonstration", "N25H"))
#set text(font:serif,lang:"en",size:10.4pt,fill:main)
#set par(justify:true,leading:0.69em,spacing:0.88em,linebreaks:"optimized")
#set page(paper:"a4",margin:(x:23.5mm,top:25.5mm,bottom:24mm),
 header-ascent:6mm,footer-descent:5.5mm,
 header:context [
   #set text(font:sans,size:8pt,fill:muted)
   #text(weight:"bold",fill:accent,tracking:0.7pt)[OPG] #h(4pt) #text[Robot manipulation] #h(1fr) #text[Physical AI Competition 2026   /   Stage 2]
   #v(3.2pt)
   #line(length:100%,stroke:0.7pt+ink)
 ],
 footer:context [
   #set text(font:sans,size:8pt,fill:muted)
   #line(length:100%,stroke:hair)
   #v(3pt)
   #text("Research draft    ·    15 December 2026") #h(1fr) #text(fill:ink,weight:"bold")[N25H] #h(11pt) #counter(page).display("1 / 1",both:true)
 ])
#let headline(body)=block(above:18pt,below:12pt)[#set text(font:sans,size:16pt,weight:"bold",fill:ink)
#set par(leading:0.55em,justify:false)
#body]
#let subhead(body)=block(above:16pt,below:10pt)[#set text(font:sans,size:12.3pt,weight:"bold",fill:accent)
#set par(justify:false)
#body]
#let foottext(body)=block(above:8pt,below:11pt)[#set text(font:sans,size:9.05pt,fill:muted)
#set par(justify:false,leading:7.4pt)
#body]
#let tblcap(body)=block(above:14pt,below:7.5pt)[#set text(font:sans,weight:"bold",size:9.5pt,fill:ink)
#set par(justify:false,leading:5pt)
#body]
#let titled(body)=block(above:0pt,below:16pt)[#set text(font:sans,weight:"bold",size:23.6pt,fill:ink,tracking:-0.2pt)
#set par(justify:false,leading:0.62em)
#body]
#let engtitle(body)=block(above:7pt,below:13pt)[#set text(font:("Libertinus Serif","Noto Serif CJK KR"),size:15.4pt,fill:accent,weight:"bold",lang:"en")
#set par(justify:false,leading:5.1pt)
#body]
#let byline(body)=block(above:13pt,below:19pt)[#set text(font:sans,size:9.4pt,fill:muted)
#body
#v(6pt)
#line(length:100%,stroke:0.85pt+accent)]
#let english(body)=block(above:6pt,below:6pt)[#set text(font:"Libertinus Serif",size:12pt,fill:main,lang:"en")
#set par(justify:true,leading:8pt)
#body]
#let tablex(cols,aligns,cells,emph,count,sz:9pt,inset-y:4.4pt)=block(breakable:false,above:0pt,below:13pt)[
#set text(font:sans,size:sz,fill:ink)
#set par(justify:false,leading:5.7pt)
#table(columns:cols,align:aligns,
 inset:(x:5pt,y:inset-y),stroke:(x,y)=>(bottom: if y==count or y==0 {0.72pt+accent}else{0.4pt+rule},top:if y==0{0.95pt+ink}else{none}),
 fill:(x,y)=>if y==0{rgb("#e5eff1")}else if y==count and emph{rgb("#eff6f6")}else{white},
 ..cells)]
#let figx(path,caption)=block(breakable:false,above:14pt,below:13pt)[
#align(center,image(path,width:100%))
#foottext(caption)]
#let refentry(n,url,authors,title,detail)=block(above:0pt,below:6.1pt)[
#set text(font:("Libertinus Serif", "Noto Serif CJK KR","DejaVu Serif"),lang:"en",size:10.85pt)
#set par(leading:5.4pt,justify:false)
#grid(columns:(24pt,1fr),[ #text(font:sans,weight:"bold",fill:accent,size:8.9pt)[#n] ],[
#text(weight:"bold",fill:ink,authors) #link(url)[#text(fill:accent,title)] #text(fill:muted,detail)])]


#set text(size:12.5pt)
#set par(leading:0.64em,spacing:0.86em)
#titled[#text("Controller Selection Stability and Task") #linebreak() #text("Outcomes in Demonstration-Based") #linebreak() #text("Robot Manipulation")]

#byline[#text("OPG   ·   Physical AI Competition 2026   ·   Stage 2   ·   15 December 2026")]

#subhead[#text("Abstract")]

#text("Can a robot reproduce an outcome by selecting a familiar demonstration? We compared two policies submitted by team OPG on 210 paired simulation tasks. N25H selects a trajectory controller from language, three RGB views and proprioception, then corrects its joint targets during execution. Its official score rose from 71.2087% for N13T to 75.9508%. The 28 tasks targeted before submission gained 17 raw points. The remaining 182 lost 7.0417 points, absorbing 41.4% of the gain.")

#text("We replayed 420 initial observations through both selectors. On five targeted tasks the policies selected different controllers but produced identical first action chunks. In paired runs on public layouts, four of these five diverged later. In one bottle transfer, N25H issued 727 identical commands at matching relative times in two runs. During that interval the first bottle rose by 20.57 cm in one run and 3.04 cm in the other.")

#text("Adding a uniform offset of ±3 to 8-bit RGB channels preserved 96.3% of the initial auxiliary selections. At ±4 that rate fell to 46.5%. Widening one correction range restored retention to 90.9% at ±4 in an exploratory replay. Whether this change improves task completion remains untested. The two submissions reused prior team experience, with one official run per task and policy. These data do not establish a causal gain on unseen tasks.")

#foottext[#text("Keywords   ·   manipulation, imitation learning, controller selection, trajectory tracking, simulation")]

#subhead[#text("What the comparison measures")]

#text("The unit of comparison changes with the question. We use paired tasks for score changes, first observations for controller decisions and overlapping command sequences for object motion. Tracking all three makes it possible to locate where two apparently similar runs begin to differ.")

#foottext[#text("Research manuscript from team records. The official scores reported here cover simulation only. The analysis has not undergone external peer review.")]

#pagebreak()

#set text(size:12.35pt)
#set par(leading:0.65em,spacing:0.91em)
#headline[#text("1  Introduction")]

#text("N25H issued exactly the same 727 joint and gripper commands while moving two bottles of barbecue sauce into a bin in a public layout and in an official evaluation. Relative command times also agreed up to 51.20 s after the first recorded robot state. The first bottle rose by 20.57 cm on the public layout and by only 3.04 cm in the official run. Both bottles reached the bin on the public layout. Only one did so in the official run.")

#text("A demonstration-based policy must first find a suitable motion. It must then decide how long to follow it as new observations arrive. We ask how much of a score change came from the targeted tasks, how often a change in controller coincided with a change in the first or later commands, and how sensitive selection was to small perturbations of the input images.")

#headline[#text("2  Related work")]

#subhead[#text("2.1  Retrieving and executing demonstrations")]

#text("Johns ")#link("https://arxiv.org/abs/2105.06411")[#text(fill:accent,weight:"bold",size:0.87em,"[1]")]#text(" estimated an end-effector pose for the start of interaction. VINN ")#link("https://www.roboticsproceedings.org/rss18/p010.html")[#text(fill:accent,weight:"bold",size:0.87em,"[2]")]#text(" predicted actions by finding neighbors in a learned visual representation. DOME ")#link("https://arxiv.org/abs/2204.02863")[#text(fill:accent,weight:"bold",size:0.87em,"[3]")]#text(" combined object segmentation and visual servoing to approach the start pose of a demonstration. The decomposition into retrieval, alignment and replay by Di Palo and Johns ")#link("https://arxiv.org/abs/2312.12345")[#text(fill:accent,weight:"bold",size:0.87em,"[4]")]#text(" is especially close to our setting.")

#tblcap[#text("Table 1. Where demonstrations enter the policy")]
#tablex((22.5%,35.5%,42%),(left+horizon,left+horizon,left+horizon),(
[#strong[#text("Study")]],
[#strong[#text("Use of a demonstration")]],
[#strong[#text("Corresponding step in N25H")]],
[#text("VINN ")#link("https://www.roboticsproceedings.org/rss18/p010.html")[#text(fill:accent,weight:"bold",size:0.87em,"[2]")]],
[#text("Estimate an action from visual neighbors.")],
[#text("Select a controller and track progress within its trajectory.")],
[#text("Retrieval and replay ")#link("https://arxiv.org/abs/2312.12345")[#text(fill:accent,weight:"bold",size:0.87em,"[4]")]],
[#text("Retrieve a motion and align the interaction pose.")],
[#text("Require a similar start state and monitor errors during execution.")],
[#text("DINOBot ")#link("https://arxiv.org/abs/2402.13181")[#text(fill:accent,weight:"bold",size:0.87em,"[5]")]],
[#text("Retrieve with DINO features and align pixel correspondences.")],
[#text("Compare pooled RGB images and joint states without estimating an object pose.")],
[#text("Dreczkowski et al. ")#link("https://arxiv.org/abs/2511.10110")[#text(fill:accent,weight:"bold",size:0.87em,"[6]")]],
[#text("Separate alignment and interaction to reuse demonstrations across tasks.")],
[#text("Measure execution and score changes on a fixed task set.")]
),false,4,sz:9.05pt,inset-y:6pt)

#text("FISH ")#link("https://www.roboticsproceedings.org/rss19/p009.html")[#text(fill:accent,weight:"bold",size:0.87em,"[7]")]#text(" learns a residual policy through interaction. FlowRetrieval ")#link("https://proceedings.mlr.press/v270/lin25a.html")[#text(fill:accent,weight:"bold",size:0.87em,"[8]")]#text(" selects training data using optical flow. ACT ")#link("https://arxiv.org/abs/2304.13705")[#text(fill:accent,weight:"bold",size:0.87em,"[9]")]#text(" predicts sequences of actions. N25H stores the difference between a joint target and its reference state, then adjusts the next chunk according to the observed tracking error.")

#pagebreak()

#set text(size:12.0pt)
#set par(leading:0.6em,spacing:0.8em)
#subhead[#text("2.2  Measurements to keep separate")]

#text("SIMPLER ")#link("https://proceedings.mlr.press/v270/li25c.html")[#text(fill:accent,weight:"bold",size:0.87em,"[10]")]#text(" paired simulated and physical outcomes after reducing visual and control discrepancies. LIBERO-Plus ")#link("https://arxiv.org/abs/2510.13626")[#text(fill:accent,weight:"bold",size:0.87em,"[11]")]#text(" tested changes to lighting and camera viewpoints, among other factors. Higham et al. ")#link("https://arxiv.org/abs/2610.01351")[#text(fill:accent,weight:"bold",size:0.87em,"[12]")]#text(" found that similar success rates can conceal differences between trajectories. We separate input perturbations at selection time from observations of object motion during execution.")

#headline[#text("3  A manipulation policy built from demonstrations")]

#subhead[#text("3.1  Controller library and selection order")]

#text("N25H stores 128,917 motion steps in 187 extension controllers covering 118 tasks. Each controller comes from one demonstration. Several demonstrations may cover one task. We collected 157 from earlier OPG submissions and 30 from public environments and local runs. N13T had 173 controllers covering 105 tasks. The two libraries share 159 controller names, which need not imply identical parameters.")

#figx("figures/en/01_policy.svg",[#text("Figure 1. N25H consults the M2 library only on the MolmoAct2 route. The session’s base policy supplies actions if no controller matches or tracking has ended.")])

#text("Inputs comprise an instruction, RGB images from two external cameras and a wrist camera, seven joint angles and the gripper state. We remove articles and “please”, apply signed hashing to words and adjacent word pairs, and normalize the resulting 512-vector. Candidate thresholds are a language dot product above 0.975, a maximum joint difference below 0.028 rad and a gripper difference below 0.09. Task IDs join evaluation records offline.")

#text("The common path compares 9 × 16 RGB means and 36 × 64 regions. Some standard tasks use contours. Some lab tasks check per-camera exposure and object features. The three base routes use MolmoAct2, MolmoBot and π₀.₅ ")#link("https://arxiv.org/abs/2605.02881")[#text(fill:accent,weight:"bold",size:0.87em,"[17]")]#link("https://arxiv.org/abs/2603.16861")[#text(fill:accent,weight:"bold",size:0.87em,"[18]")]#link("https://arxiv.org/abs/2504.16054")[#text(fill:accent,weight:"bold",size:0.87em,"[19]")]#text(".")

#text("Both policies have 133 controllers on the common path. The RoboLab standard group grew from 23 to 30 and the lab group from 17 to 24. N25H gives priority to the earlier visual test in the lab branch.")

#pagebreak()

#set text(size:11.9pt)
#set par(leading:0.61em,spacing:0.81em)
#subhead[#text("3.2  Fitting and tracking a local controller")]

#text("We align demonstrated states and targets in simulation time. For each joint we store the difference between the target and the preceding reference state. We fit the local feedback gain from this residual and the corresponding change in joint angle. At inference, we find a nearby point in the trajectory and apply a bounded correction to its targets.")

#text("For each demonstration and joint, let r be the sum of products of residuals and observed angle increments divided by the sum of squared residuals plus 0.0001. The controller sets K to 0.11(1−r) clipped to [0.025, 0.105]. This procedure estimates per-demonstration tracking coefficients. The base models remain fixed.")

#text("After the first response the tracker searches up to three steps on either side of the current position c. Let Qⱼ be mean absolute joint error, Gⱼ the absolute gripper difference and Vⱼ the mean absolute difference of visual summaries across the three cameras. The tracker selects the valid index j minimizing")

#block(above:11pt,below:11pt)[#grid(columns:(1fr,28pt),align:(center+horizon,right+horizon),[ $J(j) = Q_j + 0.025 G_j + 0.001 V_j + 0.007 abs(j - c)$ ],[(1)])]

#text("Let e be the reference angle minus the observed angle at the chosen index, ū the reference command and k the zero-based index within the chunk. The corrected joint target is given below. The clip function restricts a value to the stated interval and [x]₊ denotes max(x, 0).")

#block(above:11pt,below:11pt)[#grid(columns:(1fr,28pt),align:(center+horizon,right+horizon),[ $u_k = overline(u)_k + exp(-0.29 k) dot "clip"(K "sign"(e) [abs(e) - 0.006]_+, -0.009, 0.009)$ ],[(2)])]

#text("A chunk contains at most 30 actions. Large joint deviations or repeated visual misalignment can terminate tracking. A maximum joint error above 0.22 rad triggers immediate termination. Chunk boundaries and gripper errors provide additional checks. Equations (1) and (2) describe the shared tracker.")

#text("Corrections apply to seven joint targets until the stored chunk boundary. The gripper follows its recorded target. Errors up to 0.006 rad receive no correction. Once tracking ends, the same session does not select the auxiliary controller again.")

#headline[#text("4  Evaluation data and comparisons")]

#subhead[#text("4.1  Tasks and scores")]

#text("Stage 2 averages the MolmoSpaces ")#link("https://arxiv.org/abs/2602.11337")[#text(fill:accent,weight:"bold",size:0.87em,"[15]")]#text(" and RoboLab ")#link("https://arxiv.org/abs/2604.09860")[#text(fill:accent,weight:"bold",size:0.87em,"[16]")]#text(" scores ")#link("https://competition.phail.ai/rules")[#text(fill:accent,weight:"bold",size:0.87em,"[20]")]#text(". Each environment has 50 standard and 55 lab tasks. Standard RoboLab awards partial credit for subtasks. The other three groups have binary outcomes. The equal group sizes across environments make the total percentage equal to 100 times the raw sum divided by 210.")

#text("We matched the two submissions by environment, split and task ID. Order and time limits agreed. Each official policy–task pair ran once. We report paired differences without estimating repeatability or a causal effect.")

#pagebreak()

#set text(size:12.35pt)
#set par(leading:0.65em,spacing:0.91em)
#subhead[#text("4.2  Defining the targeted tasks before submission")]

#text("Before submitting N25H, we compared the two candidate policies using initial observations from N3, N9C and N13T. All three comparisons yielded the same 28 tasks with a different controller selection. Passing control directly to a base model counted as one possible choice. We call the other 182 tasks the retained group. This grouping does not require identical observations or trajectories in the two official runs.")

#text("The targeted group contained 22 tasks with zero credit and six with partial credit under N13T. All 142 tasks with full credit were in the retained group. Selecting low-scoring tasks for intervention allows apparent recovery through regression to the mean. We report both groups separately because model selection and repeated benchmark use can bias observed changes ")#link("https://www.jmlr.org/papers/v11/cawley10a.html")[#text(fill:accent,weight:"bold",size:0.87em,"[13]")]#link("https://arxiv.org/abs/2606.04233")[#text(fill:accent,weight:"bold",size:0.87em,"[14]")]#text(".")

#subhead[#text("4.3  Overlap with demonstrations")]

#text("The rules allow teams to train on data from their own evaluations ")#link("https://competition.phail.ai/rules")[#text(fill:accent,weight:"bold",size:0.87em,"[20]")]#text(". We matched task IDs within each split against the N25H extension library and the selected M2 demonstrations. The 61 selected M2 demonstrations cover 26 tasks. Sixteen also appear among the 118 extension tasks, giving a union of 128.")

#tblcap[#text("Table 2. Official raw scores grouped by coverage in the two libraries")]
#tablex((32%,11%,19%,19%,19%),(left+horizon,right+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("Task ID in a library")]],
[#strong[#text("Tasks")]],
[#strong[#text("N13T")]],
[#strong[#text("N25H")]],
[#strong[#text("Change")]],
[#text("Present")],
[#text("128")],
[#text("95.8333")],
[#text("110.8333")],
[#text("+15.0000")],
[#text("Absent")],
[#text("82")],
[#text("53.7050")],
[#text("48.6633")],
[#text("−5.0417")],
[#strong[#text("All tasks")]],
[#strong[#text("210")]],
[#strong[#text("149.5383")]],
[#strong[#text("159.4967")]],
[#strong[#text("+9.9583")]]
),true,3,sz:9.35pt,inset-y:6.0pt)

#foottext[#text("Even if an ID was absent from both libraries, the underlying base models might have seen the task. Earlier OPG evaluations also exposed outcomes. The remaining 82 tasks do not constitute an independent test set.")]

#subhead[#text("4.4  Replaying the same observation through two selectors")]

#text("We recovered the first camera frames for every task from each submission, then encoded and decoded them once at JPEG quality 90, matching the transport codec. We fixed the instruction, images and robot state while recomputing the selector and first auxiliary response. Two sources and two policies on 210 tasks gave 840 evaluations of the auxiliary path. The assigned base route agreed for every task. When no auxiliary response was produced we recorded the handoff and did not run the base model.")

#text("We tracked controller identity separately from action values. Each command contains eight targets. We compared chunk lengths and SHA-256 digests of the target arrays serialized as little-endian 64-bit floats. The presence or absence of an auxiliary reply agreed with the execution logs for all 420 matched observations.")

#pagebreak()

#set text(size:12.35pt)
#set par(leading:0.65em,spacing:0.91em)
#headline[#text("5  Results")]

#subhead[#text("5.1  Gains on targeted tasks and losses elsewhere")]

#text("N25H scored 159.4967 out of 210. The increase of 9.9583 raw points corresponds to 4.7421 percentage points. Gains across 24 tasks totaled 19.9583 points, losses across 12 totaled 10 points and 174 scores stayed unchanged. Standard RoboLab accounted for 7.9583 points of the net gain.")

#tblcap[#text("Table 3. Official submissions paired across 210 tasks")]
#tablex((27%,9%,13.5%,13.5%,15%,22%),(left+horizon,right+horizon,right+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("Split")]],
[#strong[#text("Tasks")]],
[#strong[#text("N13T")]],
[#strong[#text("N25H")]],
[#strong[#text("Change")]],
[#strong[#text("Up / tied / down")]],
[#text("MolmoSpaces standard")],
[#text("50")],
[#text("50")],
[#text("49")],
[#text("−1")],
[#text("0 / 49 / 1")],
[#text("MolmoSpaces lab")],
[#text("55")],
[#text("40")],
[#text("42")],
[#text("+2")],
[#text("3 / 51 / 1")],
[#text("RoboLab standard")],
[#text("50")],
[#text("29.5383")],
[#text("37.4967")],
[#text("+7.9583")],
[#text("15 / 30 / 5")],
[#text("RoboLab lab")],
[#text("55")],
[#text("30")],
[#text("31")],
[#text("+1")],
[#text("6 / 44 / 5")],
[#strong[#text("All tasks")]],
[#strong[#text("210")]],
[#strong[#text("149.5383")]],
[#strong[#text("159.4967")]],
[#strong[#text("+9.9583")]],
[#strong[#text("24 / 174 / 12")]]
),true,5,sz:9.35pt,inset-y:6.0pt)

#figx("figures/en/02_points.svg",[#text("Figure 2. Accounting for the change in raw points. The intermediate levels add observed differences by group. No separate model received those intermediate scores.")])

#text("The 28 targeted tasks rose from 3.1667 to 20.1667 points. Twenty improved, seven tied and one regressed. Of the 17.5 points gained on improving tasks, 11.5 fell within the range already achieved by N9C on those same tasks. Some gains therefore recovered earlier performance.")

#text("In the retained group, 11 tasks lost 9.5 points while four gained 2.4583. The net loss of 7.0417 points offset 41.4% of the target gain. RoboLab lab provides a concrete example. Its ten targeted tasks gained five points and the remaining 45 lost four, leaving a net increase of one point.")

#pagebreak()

#set text(size:11.9pt)
#set par(leading:0.61em,spacing:0.8em)
#subhead[#text("5.2  Changing the policy while holding observations fixed")]

#text("We first compared the policies on 210 initial observations from N13T and repeated the comparison on 210 from N25H. With either source, 99 of the 182 retained tasks had the same auxiliary controller and the same first action chunk for both policies. Both policies handed the other 83 tasks to a base model. Our replay cannot establish whether the resulting base-model actions matched.")

#tblcap[#text("Table 4. First responses on the 28 targeted tasks by observation source")]
#tablex((54%,23%,23%),(left+horizon,right+horizon,right+horizon),(
[#strong[#text("Response type")]],
[#strong[#text("N13T inputs")]],
[#strong[#text("N25H inputs")]],
[#text("Only one policy produced an auxiliary response")],
[#text("13")],
[#text("12")],
[#text("Both responded with different first chunks")],
[#text("10")],
[#text("11")],
[#text("Both responded with identical first chunks")],
[#text("5")],
[#text("5")],
[#strong[#text("Total")]],
[#strong[#text("28")]],
[#strong[#text("28")]]
),true,4,sz:9.35pt,inset-y:6.0pt)

#text("When we fixed N25H and changed only the observation source, eight retained tasks switched controller choice. Their net loss was one point. The other 174 lost 6.0417 points. A different first selection under a different observation can explain only a small part of the aggregate loss.")

#subhead[#text("5.3  Five tasks with different controllers and identical first chunks")]

#text("The same five targeted tasks had matching first chunks for both observation sources. Their combined official score rose from 0.5 to 4.5. To examine later actions we compared the two policies on the public default layouts, where paired execution logs were available.")

#tblcap[#text("Table 5. Initial agreement in command values and relative timestamps on public layouts")]
#tablex((31%,11%,13%,14.5%,15%,15.5%),(left+horizon,right+horizon,right+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("Task")]],
[#strong[#text("Chunk")]],
[#strong[#text("Prefix")]],
[#strong[#text("End (s)")]],
[#strong[#text("Total A")]],
[#strong[#text("Total B")]],
[#text("Transfer sauce bottles")],
[#text("22")],
[#text("360")],
[#text("25.07")],
[#text("1,089")],
[#text("727")],
[#text("Discard snacks")],
[#text("17")],
[#text("84")],
[#text("5.93")],
[#text("1,474")],
[#text("978")],
[#text("Move green limes")],
[#text("17")],
[#text("29")],
[#text("2.07")],
[#text("471")],
[#text("471")],
[#text("Fruit into wooden bowl")],
[#text("27")],
[#text("233")],
[#text("16.27")],
[#text("233")],
[#text("233")],
[#text("Move wooden spatula")],
[#text("26")],
[#text("335")],
[#text("23.40")],
[#text("506")],
[#text("554")]
),false,5,sz:9.35pt,inset-y:6.0pt)

#foottext[#text("A denotes N13T and B denotes N25H. Chunk is the number of commands in the first replay response. Prefix is the number of consecutive matching commands from the start of the paired public runs. End is the time of their last match.")]

#text("Later commands diverged on four tasks. On the wooden-bowl task all 233 commands matched. Both policies succeeded on this public layout, although their official scores were zero and one respectively.")

#pagebreak()

#set text(size:12.35pt)
#set par(leading:0.65em,spacing:0.91em)
#subhead[#text("5.4  Object motion during identical commands")]

#text("We compared the 16 targeted standard RoboLab tasks once per policy on the public default layout. We reused four earlier N13T trials and ran the remaining 12. Results for all 16 N25H trials were available only after submission. Every task in this comparison had previously received less than full official credit under N13T. This is a selected diagnostic sample.")

#tblcap[#text("Table 6. Sum of raw scores on 16 targeted standard RoboLab tasks")]
#tablex((38%,20%,20%,22%),(left+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("Evaluation")]],
[#strong[#text("N13T")]],
[#strong[#text("N25H")]],
[#strong[#text("Change")]],
[#text("Public default layout")],
[#text("8.8333")],
[#text("16.0000")],
[#text("+7.1667")],
[#text("Official evaluation")],
[#text("3.1667")],
[#text("13.1667")],
[#text("+10.0000")]
),false,2,sz:9.35pt,inset-y:6.0pt)

#text("In official evaluation, N25H completed 12 tasks. It received two-thirds credit on the three-fruit task and half credit on the sauce bottles. Moving the mouse and packing two cans both scored zero. We compared N25H across layouts in two of these runs.")

#figx("figures/en/03_contact.svg",[#text("Figure 3. Object heights relative to the start of each run. Only periods with identical joint and gripper targets and relative command times are shown. The vertical lines mark the first sampled 3D separation above 1 cm.")])

#text("In the sauce task, all 727 public commands and timestamps matched the start of the official sequence. Through 51.20 s the first bottle rose by at most 20.57 cm on the public layout and 3.04 cm in the official run. The latter continued to 1,132 commands. In the packing task, the first 453 commands agreed through 31.60 s. The two recorded positions of the tomato soup can already differed by more than 1 cm at 17.73 s.")

#foottext[#text("Time zero is the first recorded robot state. Object poses were used only for post-run analysis. Matching initial object poses in these two cases does not isolate contact dynamics, tracking error or compute latency.")]

#pagebreak()

#set text(size:12.35pt)
#set par(leading:0.65em,spacing:0.91em)
#subhead[#text("5.5  Image offsets and controller selection")]

#text("N25H issued auxiliary commands on 127 observations from each submission, or 254 of the 420 initial observations. The other 166 passed directly to the base policy. Keeping the instruction and robot state fixed, we added the same integer δ to every 8-bit RGB channel in all three images and clipped values to [0, 255]. A three-level change means three pixel units. It cannot be interpreted as a percentage change in physical illumination.")

#text("For each positive magnitude d, we pooled +d and −d over the 254 observations with an initial auxiliary choice. These 508 decisions share tasks and source observations. Each comparison uses paired observations from the same task. Every retained controller also produced the same first action chunk.")

#figx("figures/en/04_sensitivity.svg",[#text("Figure 4. Fraction of original auxiliary choices retained at each tested offset. Zero uses 254 reference observations. We defined the wider correction range after official evaluation.")])

#tblcap[#text("Table 7. Selection outcomes for the submitted policy")]
#tablex((19%,22%,20%,19%,20%),(left+horizon,right+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("RGB offset")]],
[#strong[#text("Retained")]],
[#strong[#text("Other auxiliary")]],
[#strong[#text("Base policy")]],
[#strong[#text("Retention")]],
[#text("±1")],
[#text("494")],
[#text("13")],
[#text("1")],
[#text("97.2%")],
[#text("±2")],
[#text("491")],
[#text("14")],
[#text("3")],
[#text("96.7%")],
[#text("±3")],
[#text("489")],
[#text("15")],
[#text("4")],
[#text("96.3%")],
[#text("±4")],
[#text("236")],
[#text("12")],
[#text("260")],
[#text("46.5%")],
[#text("±6")],
[#text("210")],
[#text("1")],
[#text("297")],
[#text("41.3%")],
[#text("±8")],
[#text("206")],
[#text("0")],
[#text("302")],
[#text("40.6%")],
[#text("±12")],
[#text("81")],
[#text("0")],
[#text("427")],
[#text("15.9%")]
),false,7,sz:9.35pt,inset-y:6.0pt)

#text("Moving from ±3 to ±4 reduced the retained count by 253. Handoffs to the base policy rose from four to 260. Swapping the two external camera inputs without changing pixel values preserved all 254 initial auxiliary choices.")

#pagebreak()

#set text(size:12.35pt)
#set par(leading:0.65em,spacing:0.91em)
#subhead[#text("5.6  An exploratory change to the correction range")]

#text("Why did retention fall so sharply between adjacent input levels? The common visual check requires mean absolute error of at most 3.2 and a maximum of 6.5 across cameras. Before this check, the policy estimates a shared offset from the two exterior views. The submitted version applies a correction only for an estimated magnitude of two or three, subject to additional channel and wrist-view consistency tests.")

#text("We evaluated three settings on the saved frames. We disabled the common correction, retained the submitted setting or widened the admissible range to 2–6. The last condition was chosen after observing the drop. All other checks were fixed. The three settings agreed on all 420 original inputs.")

#tblcap[#text("Table 8. Number of original choices retained out of 508 comparisons per column")]
#tablex((35%,13%,13%,13%,13%,13%),(left+horizon,right+horizon,right+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("Allowed magnitude")]],
[#strong[#text("±2")]],
[#strong[#text("±3")]],
[#strong[#text("±4")]],
[#strong[#text("±6")]],
[#strong[#text("±8")]],
[#text("Disabled")],
[#text("485")],
[#text("479")],
[#text("235")],
[#text("210")],
[#text("206")],
[#text("Submitted, 2 or 3")],
[#text("491")],
[#text("489")],
[#text("236")],
[#text("210")],
[#text("206")],
[#text("Exploratory, 2–6")],
[#text("491")],
[#text("489")],
[#text("462")],
[#text("451")],
[#text("206")]
),false,3,sz:9.35pt,inset-y:6.0pt)

#text("At ±4 the wider range preserved all 236 choices retained by the submitted policy and recovered 226 more, yielding 462 out of 508. At ±8 both variants preserved 206. For ±3 and ±4 we also added the offset before the JPEG round trip. Retained counts matched the post-JPEG experiment for all three settings.")

#tblcap[#text("Table 9. Retention at ±4 by the original controller group")]
#tablex((39.5%,16.5%,20%,24%),(left+horizon,right+horizon,right+horizon,right+horizon),(
[#strong[#text("Original controller group")]],
[#strong[#text("Pairs")]],
[#strong[#text("Submitted")]],
[#strong[#text("Wider range")]],
[#text("Common visual check")],
[#text("256")],
[#text("19")],
[#text("245")],
[#text("Lab-specific check")],
[#text("92")],
[#text("92")],
[#text("92")],
[#text("Standard RoboLab")],
[#text("120")],
[#text("120")],
[#text("120")],
[#text("M2 controller")],
[#text("40")],
[#text("5")],
[#text("5")],
[#strong[#text("Total")]],
[#strong[#text("508")]],
[#strong[#text("236")]],
[#strong[#text("462")]]
),true,5,sz:9.35pt,inset-y:6.0pt)

#text("All 226 additional retained choices came from the common visual path. This result locates the change in this test. Widening the correction could also make a genuinely different scene look familiar. A new evaluation would need distractor objects, changed layouts and complete rollouts to count false matches and measure final scores. The wider setting has no official score.")

#pagebreak()

#set text(size:12.35pt)
#set par(leading:0.65em,spacing:0.91em)
#headline[#text("6  Discussion")]

#subhead[#text("6.1  Interpreting the score change")]

#text("N25H lost full credit on nine of the 142 tasks completed by N13T. Even among 113 tasks completed on all three earlier submissions, N3, N9C and N13T, five regressed. A forecast that holds every earlier success fixed will miss those losses. Choosing the highest-scoring available comparator may also induce selection bias.")

#text("All 28 targeted tasks appear in the N25H extension library. Earlier experience on the same task, demonstration choice, visual tests and execution conditions varied together. The comparison cannot attribute points to the number of demonstrations or to an individual controller. The groups in Table 2 differ in task composition and difficulty.")

#text("The N25H server also contains a separate recovery rule for returning to a yellow block when instructed to place it in a cup. The first-response experiment did not exercise this later behavior. Its contribution to the official score remains unknown.")

#subhead[#text("6.2  Controls for a follow-up study")]

#text("A matched design should fix both targeted tasks and prior successes, randomize policy order and repeat each layout. A second comparison should separate demonstration and evaluation data by task, object and layout, and include a base policy with retrieval disabled. A held-out brightness test should measure false admissions and final scores jointly.")

#text("To explain diverging object paths, a follow-up should record gripper contact, lift height, pose during transit and placement after release. Current records do not separate compute latency from physical contact differences. All official results analyzed here are simulated.")

#headline[#text("7  Conclusion")]

#text("N25H improved the overall score by 4.7421 percentage points. Losses elsewhere offset 7.0417 of the 17 points gained on targeted tasks. Two policies could choose different controllers but send the same first commands. A single policy could send the same sequence while an object moved differently. A useful evaluation therefore records selection, execution and the object’s progress toward the goal separately.")

#subhead[#text("Data and reproducibility")]

#foottext[#text("The official submission IDs are 70a7c67ca793977 (N13T) and 2f6eadb812998399 (N25H). The supplement contains paired scores, replay outcomes, synthetic-input counts and verification code. Original demonstrations and model assets are stored separately. This team report has not undergone external peer review.")]

#pagebreak()

#set text(size:12.35pt)
#set par(leading:0.65em,spacing:0.91em)
#headline[#text("References")]

#foottext[#text("Titles link to the versions consulted. Preprints are identified by their arXiv numbers.")]

#refentry("[1]","https://arxiv.org/abs/2105.06411","Johns (2021).","Coarse-to-Fine Imitation Learning: Robot Manipulation from a Single Demonstration.","arXiv:2105.06411.")
#refentry("[2]","https://www.roboticsproceedings.org/rss18/p010.html","Pari et al. (2022).","The Surprising Effectiveness of Representation Learning for Visual Imitation.","Robotics: Science and Systems XVIII.")
#refentry("[3]","https://arxiv.org/abs/2204.02863","Valassakis et al. (2022).","Demonstrate Once, Imitate Immediately (DOME): Learning Visual Servoing for One-Shot Imitation Learning.","arXiv:2204.02863.")
#refentry("[4]","https://arxiv.org/abs/2312.12345","Di Palo & Johns (2024).","On the Effectiveness of Retrieval, Alignment, and Replay in Manipulation.","IEEE Robotics and Automation Letters 9(3), 2032–2039.")
#refentry("[5]","https://arxiv.org/abs/2402.13181","Di Palo & Johns (2024).","DINOBot: Robot Manipulation via Retrieval and Alignment with Vision Foundation Models.","IEEE ICRA, 2798–2805.")
#refentry("[6]","https://arxiv.org/abs/2511.10110","Dreczkowski et al. (2025).","Learning a Thousand Tasks in a Day.","Science Robotics 10(108), eadv7594.")
#refentry("[7]","https://www.roboticsproceedings.org/rss19/p009.html","Haldar et al. (2023).","Teach a Robot to FISH: Versatile Imitation from One Minute of Demonstrations.","Robotics: Science and Systems XIX.")
#refentry("[8]","https://proceedings.mlr.press/v270/lin25a.html","Lin et al. (2025).","FlowRetrieval: Flow-Guided Data Retrieval for Few-Shot Imitation Learning.","Proc. 8th CoRL, PMLR 270, 4084–4099.")
#refentry("[9]","https://arxiv.org/abs/2304.13705","Zhao et al. (2023).","Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware.","arXiv:2304.13705.")
#refentry("[10]","https://proceedings.mlr.press/v270/li25c.html","Li et al. (2025).","Evaluating Real-World Robot Manipulation Policies in Simulation.","Proc. 8th CoRL, PMLR 270, 3705–3728.")
#refentry("[11]","https://arxiv.org/abs/2510.13626","Fei et al. (2025).","LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models.","arXiv:2510.13626.")
#refentry("[12]","https://arxiv.org/abs/2610.01351","Higham et al. (2026).","Is Success All You Need? Investigating the Impact of Input Perturbations on VLA Behaviour in Tabletop Manipulation Tasks.","arXiv:2610.01351.")
#refentry("[13]","https://www.jmlr.org/papers/v11/cawley10a.html","Cawley & Talbot (2010).","On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation.","Journal of Machine Learning Research 11(70), 2079–2107.")
#refentry("[14]","https://arxiv.org/abs/2606.04233","Jiang et al. (2026).","What Are We Actually Benchmarking in Robot Manipulation?","arXiv:2606.04233.")
#refentry("[15]","https://arxiv.org/abs/2602.11337","Kim et al. (2026).","MolmoSpaces: A Large-Scale Open Ecosystem for Robot Navigation and Manipulation.","arXiv:2602.11337.")
#refentry("[16]","https://arxiv.org/abs/2604.09860","Yang et al. (2026).","RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies.","arXiv:2604.09860.")
#refentry("[17]","https://arxiv.org/abs/2605.02881","Fang et al. (2026).","MolmoAct2: Action Reasoning Models for Real-world Deployment.","arXiv:2605.02881.")
#refentry("[18]","https://arxiv.org/abs/2603.16861","Deshpande et al. (2026).","MolmoB0T: Large-Scale Simulation Enables Zero-Shot Manipulation.","arXiv:2603.16861.")
#refentry("[19]","https://arxiv.org/abs/2504.16054","Physical Intelligence et al. (2025).","π₀.₅: a Vision-Language-Action Model with Open-World Generalization.","arXiv:2504.16054.")
#refentry("[20]","https://competition.phail.ai/rules","Nebius & Positronic Robotics (2026).","Physical AI Competition — Rules.","Stage 2, accessed 14 December 2026.")

#subhead[#text("Acknowledgements")]

#foottext[#text("Positronic Robotics provided the official robot data and evaluations. This study analyzes simulation results and includes separate local comparisons run by OPG.")]

#foottext[#text("The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).")]
