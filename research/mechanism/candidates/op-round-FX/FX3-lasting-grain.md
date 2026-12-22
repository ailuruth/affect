# FX3: a camera whose grain lasts

Designer FX3, round FX, 2026-12-22. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order. "Carried" is the operation of the FX brief.

**What fell**
1. **The way the given width is read.** As planned, it does not keep a lasting grain out of g. With the looks as prepared now, g is largely the camera's number (§3.1, §3.2).
2. **"How much this face moves at all."** On those looks this may not be said of a person.
3. **"In her life the same fault cancels."** It does not (§3.5).
4. **The doubt whether the smoothing was on.** Our extraction follows one face in video mode. In the tracker's code of our version, exactly that switches the smoothing on, and the thirty numbers come from the smoothed points (§3.4).

**What stood**
1. The three equations, g as a unit, and every proof about her state.
2. The fault is bounded: g never lies outside the span between the man's true size and the camera's (§3.1).
3. **One changed reading rule repairs it, without a symbol or a number:** read the width from the *slow* shimmer of the still corners and not from the shimmer between one window and the next (§3.6).

**The size asked for.** Yes, there is one. *Example:* a lasting grain half as high as the fresh one, living 0.6 s, holds four fifths of the votes on g. Then g does more harm than having none as soon as cameras differ by about a fifth. For a man who moves half as much as people do, 8 % is enough.

**Main doubt.** The repair costs sight when a grain truly lasts, beyond what smoothing does. A quiet man is then no longer misread, but hardly read at all. How much of our grain is of that kind, nobody has looked.

---

## 1. The operation

∘ is she, or whoever sits in her seat; • is the other; r is either and r̄ the one opposite.

$$
\textbf{(1)}\quad \Lambda^r_{\zeta}[s,s']=\sum_{\bar s}c^{\bar r}(\bar s)\,e^{\,\ell_{ss'}+L_{ss'}\cdot e^r_{s\bar s}(\zeta)},\qquad e^r_{s\bar s}(v)=n_s\odot\Big((1+\Gamma v)\odot h_{\bar s}+\chi\,b^{\bar r}\,\Gamma\bar\zeta^{\,\bar r}_{\bar s}\odot(h_{\bar s}-h_0)\Big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathcal G f^r,\qquad f^r=\frac1{p^r}\,D_{g^r}(y^r\,|\,s,u)^{a^r}\Big(e^{\Delta t\Lambda^r_\zeta}\ast\mathcal N\big(\lambda\odot u+(1-\lambda)\odot[\,O_s\,\bar e^r_s(\zeta+H_su)+P_s\,(1+\Gamma\zeta_L)\odot(\bar h^r-h_0)\,],\;(1-\lambda^2)\odot(\kappa_s w)^2+\upsilon^2_{ss'}\big)\Big)^{\sigma}c^r
$$

$$
\textbf{(3)}\quad y^\circ\sim p^\circ(\cdot)
$$

Unchanged, every symbol as in the brief. One phrase about D changes. *Before:* "of the width of measuring this person in this recording, given." *Now:*

> ***of a given width that covers the camera's shimmer at every tempo:*** *the height a shimmer that is new in every window would need, to be as strong at slow tempi as the shimmer that is really there.*

If the grain is new in every window, the two phrases mean the same number.

**Marks,** as carried. *Heard:* a = b = σ = 1. *Lost while together, in her life:* a• = 0, b• = 1, b∘ = 0. *Not measured in a recording:* a = 0, b = 1. *Absent:* a = b = 0 for both, σ untrained (`own.time`). With a = 0 nothing is learned about g and nothing of it fades. How quiet he is after a real absence is therefore form.

**Count.** Three equations; six assignments (e, Λ, f, p, c, her look); about 2,120 to 2,131 learned and 2,629 running numbers per person; one width per person and recording, given. All unchanged.

## 2. What is learned

As carried. *In:* two looks of thirty numbers per 100 ms. *Out:* the chance of each next look, and in life her own. For g, two learned spreads: how people differ and how days differ. The width is read beforehand and never trained.

---

## 3. What can be shown by hand

**Signs.** The unit is the *fresh* grain, new in each window, with variance 1. In direction k a usual man's passing movement has the spectrum M_k(ω) in his own measure. The camera adds a **lasting grain** N_k(ω) with height ρ and lifetime τ. ν says how strong this person's lasting grain is beside that of an average recording, as a variance. The true size is g₀, the fitted one ĝ.

The lines have only one place for something that lasts and wanders: w, *inside the unit*. Training therefore learns S = M + N there. β_k = N_k/S_k is the camera's share of it, and φ_k = ĝ²S_k/(1 + ĝ²S_k) is the share of a look that the lines take for him. ⟨ ⟩ is the average over tempi.

### 3.1 What g is then

> **Claim 1.** *The size that forecasts best is*
>
> **ĝ² = (1 − B)·g₀² + B·ν,  with  B = Σ_k⟨φ_k²β_k⟩ / Σ_k⟨φ_k²⟩.**
>
> *B is the camera's share of the votes. ĝ always lies between g₀ and √ν.*

*Proof.* Foretold is 1 + ĝ²S and seen is 1 + g₀²M + νN = 1 + S·q, with q = g₀²(1 − β) + νβ. The slope of the average score in ln ĝ is Σ⟨φ·(seen/foretold − 1)⟩ = Σ⟨φ²(q/ĝ² − 1)⟩. Set it to zero. ∎ *(Exact for steady, bell-shaped faces over long stretches, with φ taken at ĝ. FW1's Claim 4 is the case of one β and ν = 1.)*

**Direction by direction** the same line holds with one term: ĝ_k² = g₀²(1 − β_k) + νβ_k.

- *Where nobody moves,* β = 1. The direction says √ν, the same for the quiet and the lively man.
- *Where people move plainly,* β is small and it says g₀.
- *In between,* slow tempi say camera and quick tempi say man, or the other way round, depending on which of the two lives longer.

**In small differences,** with l = ln g₀ and c = ½ ln ν:

> **ln ĝ ≈ (1 − B)·l + B·c.**

So two things happen. Differences between people *shrink*, and the camera *enters*.

### 3.2 How many votes the camera has

For one lasting amount that keeps λ per window, with q = λ² and C = 1 + q + ρ²(1 − q), the vote is ⟨φ²⟩ = ρ⁴(1 − q)²·C/(C² − 4q)^{3/2} (FW1's averages). I take twenty-two still directions. In the eight moving ones a usual man has the 0.2 s amount of FW1's example, forecast variance 1.2. I added up tempi by hand for those eight, so the second figure is good to about 0.05.

| Lasting grain, height ρ and life τ | one still direction | B, eight moving directions alone | **B, all thirty** |
|---|---|---|---|
| ¼, 0.6 s | 0.010 | 0.25 | **0.49** |
| ½, 0.6 s | 0.048 | 0.54 | **0.81** |
| 1, 0.6 s | 0.133 | 0.78 | **0.93** |
| ½, 2 s | 0.034 | 0.48 | **0.76** |

*A lasting grain with only a sixteenth of the variance of the fresh one already holds half of the votes.* The reason is that a guess follows slow things well, and votes count what is followed.

*CCFW2 found seventeen to one, thus B = 0.94, for a grain that makes half of what is seen in the still corners. The table agrees (ρ = 1: 0.93), although our assumptions about the moving directions differ. Its fallback, taking the still corners out of the unit, is the third column. It helps and does not cure, because the moving directions of this example are themselves weak.*

### 3.3 When is g worse than nothing?

What reaches her ears is his movement divided by ĝ. In plain directions he is heard at **g₀/ĝ** of what is right. Without g (g = 1 for all) he is heard at g₀.

*Same camera for all (ν = 1), all thirty directions:*

| B | quiet man, g₀ = ½, is read as | and heard at (without g: 0.50) | lively man, g₀ = 2, heard at (without g: 2.0) |
|---|---|---|---|
| 0.49 | 0.79 | 0.64 | 1.26 |
| 0.81 | 0.93 | 0.54 | 1.60 |
| 0.93 | 0.97 | 0.51 | 1.82 |

**With one camera for everybody, g never harms.** It only fades away. Of FV2's cure for the quiet man almost nothing is left.

> **Claim 2.** *(a) For a man with g₀ < 1, g is worse than none exactly when* **ν > 1 + (1 − B)(1 − g₀²)/B.** *(b) Over many people, if true size spreads by σ_l and lasting grain by σ_c, both in logarithms and unrelated, g is worse than none on average when*
>
> **σ_c > σ_l·√(1 − B²)/B.**

*Proof.* (a) He is heard at g₀/ĝ. That is further from one than g₀, on the same side, exactly when ĝ > 1. Put in Claim 1. (b) The error of what she hears is l − ln ĝ = B(l − c) with g, and l without. Compare B²(σ_l² + σ_c²) with σ_l². ∎ *((b) to first order. B is held fixed.)*

| B | worse for the man with g₀ = ½ if his camera's lasting grain is higher by | worse on average if cameras spread by (people: 0.3) |
|---|---|---|
| 0.25 | 80 % | 1.2 |
| 0.49 | 33 % | 0.53 |
| 0.81 | **8 %** | **0.22** |
| 0.93 | 3 % | 0.12 |

A man of quite ordinary liveliness is harmed by every camera that differs, since for him having no g is already right. If all votes were the camera's, any difference at all would do harm.

**The score will not complain.** The best ĝ forecasts at least as well as g = 1, always. At B = 0.81 and cameras that spread by 0.22 the camera's part alone pays some two hundred nat per recording *(rough)*. *g is worst for her where it is paid best for the camera.* This is rule CCFU2 at its plainest: the score pays for a neighbour that is easier to see.

**Would training mend it with a weight for each direction?** Let g act on direction k with a learned power ω_k. The aim would be ω = 1 − β. But one number per person can follow only one of two causes, and it follows the larger: Σ⟨φ²β²⟩σ_c² against Σ⟨φ²(1 − β)²⟩σ_l². With twenty-two still corners that is usually the camera, and ω would settle at β. ∎ *(First order.)* So thirty learned numbers could make g a *better* camera. I do not take them.

### 3.4 What the tracker does

*What I could settle.* Our extraction code sets video mode and one face. In the tracker's code for the release we name (0.10.35), one face together with any mode except single pictures turns the smoothing on. The thirty numbers are computed from the smoothed points. The cut-off is 0.05 Hz + 80 times the point's speed, and the speed is divided by the size of the face. So FW1's guess about the unit is right. *(Read through a tool that quotes lines. Whether the packaged build equals this code I cannot see.)*

> **Claim 3.** *A steady smoothing that leaves a resting face where it is adds no slow shimmer. At the slowest tempi its grain is as strong as before, and at all others weaker.*

*Proof.* Such a filter lets the slowest tempo through whole. A running average lets every other tempo through at less than one. ∎ *(For a filter whose speed changes with the face: rough.)*

**So smoothing does not add a lasting grain. It takes the quick grain away.** What misleads is the *width*. Read from one window to the next, it finds almost no shimmer, because that part is gone. The slow part, which was always there and was once covered by the quick part, now stands uncovered and is booked as his movement. The units of §3.2 say the same from the other side: when the fresh grain shrinks, ρ grows.

**And the camera's part then depends on the man.** Head movement counts as speed for every point:

| Head moves by | life of the filter | grain left, as height |
|---|---|---|
| 0.3 % of a face per second | 0.55 s | 0.17 |
| 1 % | 0.19 s | 0.29 |
| 10 % | 0.02 s | 0.68 |

*(Rough: thirty pictures per second, the grain's own effect on the filter left out.)* So no single number per recording describes the smoothed grain from window to window. A width read while he nodded is wrong while he sits still. A grain that lives half a second or more needs a head that is almost at rest, and it is then cut to about a sixth. *This breaks both the carried reading rule and any repair that adds a second given number for "the lasting part" of a smoothed grain.*

**The smoothing also shrinks the man** (FW1 §3.5). As far as all his small movements shrink alike, ĝ takes that up, and his own measure restores it. A large smile is not shrunk. On a quiet man it is then heard as *too large*, by up to 1/0.56 to 1/0.36 with FW1's figures. No width cures that.

### 3.5 Her life with one webcam

FW1's comfort was that she lives with the same fault she was trained with. That holds for the *law* and not for *him*. One webcam means one ν, for good. By Claim 1 she hears him at g₀/ĝ evening after evening, and nothing he does corrects it, since each evening brings the same shimmer again. A webcam noisier than the recordings makes him seem livelier than he is, so his smiles reach her as smaller ones. Through what she takes him to answer, it also makes her open less.

*What still holds.* For one man under one webcam and light, ĝ changes in the same direction as his true size, only by less. "He is quieter than yesterday" keeps its sign. "He is a quiet man" does not.

### 3.6 The repair: cover the shimmer

> **Claim 4.** *Let D's given width be at least as strong as the whole grain at every tempo, in every recording. Then in a direction in which nobody moves the best wander is zero. Such a direction has no vote on g, whatever the camera and however recordings differ.*

*Proof.* Let the covering variance be W, the true grain L(ω) ≤ W, and the wander learned there S. The average score's slope in the size of S is ½⟨S·(L − W − S)/(W + S)²⟩, taken at that S (g = 1). It is negative for every S > 0. So S goes to zero, then φ = 0, and the vote φ² is zero. Averaging over recordings, each with its own W, keeps the sign. ∎ *(Steady, bell-shaped.)*

**How is W read?** By the carried rule in all but one respect: from the session's other recordings, per person, in directions that people in general hold still. Take averages over stretches of some ten seconds, and ask how much *these* scatter. Shimmer that is new in every window shrinks in such an average in a known way, and a lasting one shrinks less. W is the fresh shimmer that would have left the same scatter. The slowest tempi are the strongest for every fading or smoothed grain, so W covers the rest.

**What it costs in the two cases**

| | W, beside fresh grain = 1 | cost |
|---|---|---|
| grain new in every window | 1 | none; it is the carried rule |
| the same grain, smoothed by the tracker | about 1 again (Claim 3) | she is no blinder than with unsmoothed looks. Only what the smoothing itself lost stays lost |
| a grain that truly lasts, ½ high, 0.6 s | 1 + ¼·12 = 4 | twice as wide a bell |
| the same, 2 s | 1 + ¼·40 = 11 | more than three times as wide |

*Example, third row.* A usual man still tells his size in a minute (±0.13 from ±0.3). The man with g₀ = ½ tells 3.5 units per minute against 11 she starts with. After four minutes she has gone from ±0.3 to ±0.2, and leans toward "usual" *(rough)*. **She does not take him for lively. She does not know, and her doubt says so.** In her life the evenings add up. The carried rule would have made her sure and wrong within a minute. Faint smiles pay too: one of one old width now stands at half a width.

**What the cover does not repair.** Where a man's quick movement lies near the cover, W counts too much grain. Differences between people are then stretched a little instead of shrunk. At slow tempi this vanishes for a smoothed grain. How large it is on real faces I cannot say.

**One thing gained that nobody asked for.** CCFW3 found that a lasting grain sits in the wander w, so that she trembles in her *state* with other people's cameras, and that no width reaches it. The cover does reach it in the still corners: w is learned as zero there. Her own width in drawing may still be chosen smaller, as before.

**Is it the forbidden division?** No. No look is rescaled. The bell is only wider.

### 3.7 The other repairs

- **Looks without the smoothing.** The tracker allows it by its own setting: the same model, each picture on its own. *This is still the first choice,* because it alone also gives back the small movements. It means going through the videos once more, and the webcam must be read in the same way. The face is then found anew in each picture. That adds shimmer, most of it probably new each time. **It does not make the cover unnecessary.** A model that errs with the pose of the head or the light errs for as long as the pose lasts. I infer that; the notes only show that framing alone moves an eyelid number from 0.62 to 0.22. Such a grain is there with or without smoothing.
- **g only where people plainly move** (CCFW2's fallback). It costs no number and would even save 44 of FW3's 60 ties, with eight directions. It takes the camera from 0.81 to 0.54 in the example. With the cover the still corners are silent already. *Reserve:* if the cover proves too wide, or if the ties are to be cut.
- **A second set of amounts outside the unit, for the camera.** This is the exact answer. It needs thirty more running amounts and their doubts for each person, says nothing about anyone, and in the smoothed case would still need a level that follows his head. Refused as too long.
- **No g.** If neither unsmoothed looks nor the cover is accepted, *this is better than the carried rule* wherever cameras spread by more than Claim 2 allows. In the main example that is a fifth.

---

## 4. Training

**Data and objective: unchanged.** Seamless Interaction in 100 ms windows, both people in view, one by lot in her seat; CCFB2's equation in CCFD2's chained form. Each next look is scored, shown, and then the next. Nothing else is rewarded.

**Why training then leads to size.** With the cover, no amount in the still corners pays, so g is learned only where faces move. There it pays from the first step, as FV2 found, though less where the bell is wide. Who else wants the seat? Talk, as FW1 showed, and nothing here changes that. *Beyond a portrait and a slow graded state it pays for nothing.* It keeps a portrait of the camera out of the portrait of the man.

**The cover lowers the score.** A bell that is too wide at quick tempi forecasts worse than a freely learned one. So it must be *given and not trained*, or training would shrink it to what the smoothing left, and the fault would be back. That is a rule of ours against the score, and I name it as one. Its reason is that the score cannot tell a camera from a face, and g is there to be about the face.

| What no training result could show | Kind |
|---|---|
| that a still corner carries some very slow life of his own | form: the cover hides it, also when the shimmer is small |
| that the camera is worse on one part of the face | form, as carried |
| that lasting shimmer and a slow, faint man are two things | cannot be seen where both have the same lifetime and one recording is all there is |
| that the recordings' shimmer pays well as a "size" | shut out on purpose |

**A year away** teaches nothing here. What stands still stays as it was.

### Sentences about people

| Goes | Comes |
|---|---|
| "How much this face moves at all" | *"How much this face moves above the camera's shimmer"* |
| "With the camera's grain known, noise no longer passes for liveliness" (FW1), as long as the grain is read from window to window | *"With the slow shimmer covered, a camera can hide a quiet man but not make him lively"* |
| "Known within the first minute" (FV2), for quiet men | *"A usual man within about a minute. A quiet one may take evenings."* |
| "The full smile of a quiet man reaches her as a full smile" | the same, *"once she knows he is quiet. Until then as a smaller one."* On smoothed looks it may reach her as too large. |
| "He is a quiet man," on the looks as now prepared | not to be said |

## 5. How it differs

- **From attention, state-space models and memory networks:** in nothing. A state-space model with a free grain would learn exactly what §3.1 describes.
- **From statistics and navigation:** the cover is a known idea in another trade. In satellite navigation, a filter stays honest about its own error if the noise it assumes is at least as strong as the true one *at every tempo* (Langel, García Crespillo and Joerger). There it guards against false certainty about a position. Here it keeps the camera from being taken for a trait. That few general results exist for errors that carry over in time is also said of econometrics.
- **From earlier designs here:** FW1 named the lasting grain, CCFW1 and CCFW2 the outvoting. *Perhaps new, each small:* Claim 1 with two causes, Claim 2, that learned weights would serve the camera, that smoothing uncovers slow shimmer and does not make it, and the cover.

## 6. Verdict

**Keep the lines and keep g. Change how its given width is read: from the slow shimmer.** Prefer looks taken without the smoothing, and keep the cover also then. On the looks as now prepared and with the carried rule, g should not go in.

**What would refute this.** If the still corners' ten-second averages scatter no more than fresh shimmer would, the grain does not last, and the two rules are one. If they scatter ten times as much, the cover blinds her, and only better looks will do.

**In plain words.** *A camera shivers. We had planned to measure how much it shivers from one moment to the next. But the tool that reads the faces has already smoothed that quick shiver away, and what is left is a slow one that looks like a face with a little life in it. Every face then gets the same borrowed life, or a different one from each camera, and nobody can look still. So she should be told how strongly the camera shivers slowly, and take nothing below that for him. She will then sometimes have to say: I cannot see yet how much this man shows.*

**Open**
1. How strong the slow shimmer is in the prepared files, and how much of it goes with the pose of the head.
2. Whether there are some twenty directions that people in general hold still at slow tempi too. If they drift by themselves, the cover comes out too wide.
3. How far the cover stretches size where quick movement is weak (§3.6).
4. The adjusting filter is treated here as if its speed were steady.

## Sources and what was read

**In full or nearly:** the common instructions, the FX brief, Report 174, the 2026-12-13, 2026-12-21 and 2026-12-22 decisions, brief.md down to the foundations directions, FW1, FV2. **In part:** Reports 171 to 173, CCFW1 (sections 1, 2 on FW1 and FW2, 4a to 4d, 5, 6), CCFW2 (sections 1, 2 to FW3, 4a to 4d, 4j to 6), CCFW3 (section 2 on FW1 and FW2, 4b to 4d, 6), FW3 to its Claim 3, data-prep/seamless-spec.md (features and mismatches). **By word search only:** data-prep/README.md, and the two settings in our face extraction code. **Not read:** section 4e to 4i of the critiques, FU2, FU5, FT6, CCFB2 and CCFD2 themselves (used as others report them), and the other files of this round.

**Outside, through a reading tool that quoted lines, not read whole:** the tracker's code at release 0.10.35: [face landmarker graph](https://raw.githubusercontent.com/google-ai-edge/mediapipe/v0.10.35/mediapipe/tasks/cc/vision/face_landmarker/face_landmarker_graph.cc), [landmark graph](https://raw.githubusercontent.com/google-ai-edge/mediapipe/v0.10.35/mediapipe/tasks/cc/vision/face_landmarker/face_landmarks_detector_graph.cc), [mode setting](https://raw.githubusercontent.com/google-ai-edge/mediapipe/v0.10.35/mediapipe/tasks/cc/vision/face_landmarker/face_landmarker.cc), [filter](https://raw.githubusercontent.com/google-ai-edge/mediapipe/v0.10.35/mediapipe/util/filtering/one_euro_filter.cc), [scaling](https://raw.githubusercontent.com/google-ai-edge/mediapipe/v0.10.35/mediapipe/calculators/util/landmarks_smoothing_calculator_utils.cc). **Only as search extracts:** Langel, García Crespillo and Joerger on [bounds for errors correlated in time](https://www.aoe.vt.edu/content/dam/aoe_vt_edu/people/faculty/joerger/publications/Tight_Bounds_for_Uncertain_Time-Correlated_Errors_With_GaussMarkov_Structure_in_Kalman_Filtering.pdf); [measurement errors in dynamic models](https://www.cambridge.org/core/journals/econometric-theory/article/measurement-errors-in-dynamic-models/D19CF0F9AE9C2854EDD85F4B707BD2C9). A search for published figures on the shimmer of these thirty numbers found none.

**Exact under their stated conditions:** Claims 1, 2(a) and 4, and Claim 3 for a steady filter. **First order:** Claim 2(b), the learned powers. **Rough:** the vote shares of the moving directions, the head-movement table, all minutes and nat. **Assumed:** eight moving and twenty-two still directions, variance 1.2, a spread of 0.3, every height and lifetime of the grain. **Taken over unchecked:** the carried counts, FW1's shrinking figures.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
