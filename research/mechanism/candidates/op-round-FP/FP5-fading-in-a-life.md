# FP5: does everything fade in a life?

Designer FP5, round FP, 2026-12-22. Starts from CCFO1 (idea 4 and §4b), FO3 §3.5 and §3.6, and FH1 §3. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order.

**The answer in short**
1. **What is hers alone fades in a life, piece by piece, and sometimes more surely than under given looks.** Her slow amounts and strengths lose exactly λ per window on average. A strength that learns from turns can lock when looks are given, and cannot when she makes them (§3.2). I prove the pieces, each with the rest held still. The whole at once stays open.
2. **What passes between two faces need not fade.** Two people who answer each other's smile can hold it far longer than anything in either of them lasts. FO3's test cannot see this pair, because it holds the looks fixed (§3.3).
3. **That hold is no fault.** I propose a dividing line: *a hold is a relationship if it ends in her when he stops answering, and a fault if it does not.*
4. **By that line two faults remain:** the two silent pairs, and a new one, *a smile she shares with a man who is out of sight.* Both have a cheap repair, and neither adds a number (§1).

## 1. The operation

Only the ear in line (1) changes, and one mark. Lines (2) and (3) are the brief's.

$$
\textbf{(1)}\quad \Lambda^r_{\zeta}[s,s']=\sum_{\bar s}c^{\bar r}(\bar s)\,e^{\,\ell_{ss'}+L_{ss'}\cdot e^r_{s\bar s}(\zeta)},\qquad e^r_{s\bar s}(v)=(1+\Gamma v)\odot n_s\odot\tanh\!\big(Q\,[\,b^{\bar r}m^{\bar r}_{\bar s},\;b^{\bar r}W_{\bar s},\;1\,]\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathcal G f^r,\qquad f^r=\frac1{p^r}\,D(y^r\,|\,s,u)^{a^r}\Big(e^{\Delta t\Lambda^r_\zeta}\ast\mathcal N\big(\lambda\odot u+O\,\bar e^r_s(\zeta+Hu),\;(1-\lambda^2)\odot(\kappa_s w)^2+\upsilon^2_{ss'}\big)\Big)^{\sigma}c^r
$$

$$
\textbf{(3)}\quad (s,u)^\circ\sim\big(e^{\Delta t\Lambda^\circ_\zeta}\ast\mathcal N\big)^{\sigma}(\cdot\,|\,s^\circ,u^\circ),\quad y^\circ\sim D(\cdot\,|\,s^\circ,u^\circ),\quad u^\circ\leftarrow\mathcal T\big[f^\circ_{s^\circ}\!\to\mathcal Gf^\circ_{s^\circ}\big](u^\circ)
$$

- **W_s̄, how a place shows.** The ear used to be told *which* things the other holds. Now it is told what those things *do to a face*: the summed look of what is on (the same looks as in D), and how restless it makes the face (ln κ). A thing that does neither has W = 0, and nobody else hears it. *One is moved by how the other would look, never by a name.*
- **The mark for "lost".** b^r says whether r reaches the other.
  - *Heard:* a = b = σ = 1 for both.
  - *He is lost while together:* a• = 0, b• = 1, and **b∘ = 0.** He goes on reaching her as she last took him to be. She no longer moves her idea of him.
  - *Absent:* a = b = 0 for both, and σ is untrained (`own.time`).

**Count.** Three equations and seven assignments (e, Λ, f, p, c, her state, her look), as before. The ear loses six entries for named things and gains one for restlessness. The looks of things join the entry small moves already have. With fourteen channels that is 70 numbers fewer: **about 2,210 learned.** Running numbers stay at about 3,070 per person.

## 2. What is learned

As in the brief, except Q. Each channel now has eight ways of seeing a face, six lifetimes, one weight for the look of what is on, one for restlessness, and one constant: 14 · 17 = 238 numbers instead of 308. In come the two looks of each window, out goes the chance of the next look, and in life her state and her look.

## 3. What can be shown by hand

### 3.1 Three tests, not two

| Test | Her looks | His looks | Finds |
|---|---|---|---|
| **A** (FO3) | given | given | what a picture can cling to |
| **B** (new) | she makes them | given: he acts but does not answer | what is hers alone |
| **C** (a life) | she makes them | he answers | what the two keep up together |

Whatever fades in B and stands in C stands *through his answering*. So B is where the line between fault and relationship runs.

### 3.2 Test B: what is hers alone

**Her slow face and her strengths.** Nothing pushes them. Her look is drawn from her own forecast, so on average it corrects her guess by nothing (FO3, Claim 4; it needs only FO1's Claim 1). Hence

> **Claim 1.** *In a life the average of every unpushed amount falls by exactly λ per window, whatever the table, the gates and he do.* ∎

- *She fades more slowly than her picture would.* When looks are given, a plain level loses the factor λ(1 − K). In a life it loses only λ. **Her own face keeps reminding her of how she was.**
- *No evening can stay high for ever.* The average over all ways the evening could go sinks to the ordinary.
- *Limit:* an average alone does not show that the whole law fades. For strengths, more can be said.

**A strength that learns from turns.** Let one strength have mean m and a fixed spread S. One unit of it adds v to the log odds of a move, which is drawn in each window with chance x₀(m). The look brings the evidence h, so afterwards logit x = logit x₀ + h, and

> m ← λ[m + Sv(x − x₀)].

*In test A* this can lock. That is CCFO2's bound: the way is open once τSv² > 4.

> **Claim 2.** *In a life, if Sv² ≤ 4, the distance between two evenings that start with different strengths falls by exactly λ in every window.* (Distance: how far one must on average shift m to turn one law into the other.)

*Proof.* Take v > 0; for v < 0 swap move and no move. The new m rises with h, and for fixed h it rises with the old m, since the slope is λ[1 + Sv²(x(1−x) − x₀(1−x₀))] ≥ λ(1 − Sv²/4) ≥ 0. A higher m makes moves likelier, and moves bring higher h, so the evidence too tends to be higher. The two evenings can therefore be run side by side so that the higher one is never overtaken. For ordered pairs the distance is the difference of the averages. By Claim 1 that is multiplied by λ. ∎

*Example:* with S = 0.055, the bound of test A breaks from v ≈ 0.3 on at 70 s. The bound here holds up to v ≈ 8.5. **So a life forgives about τ times more than a given sequence of looks.** The reason is simple. "She does this all the time, so she is that kind of person tonight" is a circle, but if she is not that kind, she will not do it, and she sees that. *Shown for moves drawn afresh, at leading order, S held.*

**Her table.** Let her speeds be the same in both evenings. FO3's Claim 1 says that under equal looks the distance h of two tables shrinks by a factor q < 1 per window (h: the logarithm of the largest over the smallest ratio of shares). But in a life the two evenings make different looks.

> **Claim 3.** *They still grow together in law, and her true place with them.*

*Proof.* One window of time brings any two tables within a finite distance Δ. Two forecasts from tables at distance h can be drawn so that they give the *same* look except with chance at most tanh(h/4). While looks agree, h shrinks by q. So the chance that they never part again is at least the product of all 1 − tanh(Δqⁿ/4). It is above zero, because the sum of Δqⁿ is finite. If they part, start again from Δ. Each try has the same smallest chance, and failures get exponentially rare in their length. So the evenings merge, sooner or later, with certainty. Given what was shown, her true place has the law of her table (FO1, Claim 1), so it follows. ∎

*Honest limit:* this shows *that* they merge. For things that stay for minutes the smallest chance is absurdly small, and I get no useful time from it.

**Her quick face.** By the ordering its pushes read only his guess and her slow amounts. With b∘ = 0 his guess is the same in both evenings, so a difference fades by its own λ once the slow ones have gone. ∎

*Together:* in test B nothing I can name stands. **Open:** all pieces moving at once, above all a table and a strength that change each other.

### 3.3 Test C: the pair that holds

Two passing smiles, each pushed by the other's look. x is hers and y his, with the same small chance in both evenings:

> x ← λx + o·tanh(q·y) + chance, y ← λy + o′·tanh(q′·x) + chance.

Call **G = oq/(1 − λ)** her *answer*: how much of a lasting faint smile of his she comes to show. G′ is his answer to hers. Gates count inside: G carries (1 + Γ(ζ + Hu)) and n_s.

> **Claim 4.** *If G·G′ < 1, two evenings grow together. If G·G′ > 1 there are, chance aside, two self-holding evenings, both bright and both dull.*

*Proof.* tanh has slope at most one, so the differences are bounded by the table with λ on the diagonal and oq, o′q′ beside it. Its larger root is λ + (1 − λ)√(GG′), which is below one exactly if GG′ < 1. Above, the resting state x = y = 0 is left at that same rate, everything is bounded, and by symmetry there is one resting state on each side. ∎

- **FO3's test misses it.** With both looks given, each smile fades by itself.
- **CCFO1's worry about gates in a life is the smaller half.** Here no gate is needed, and the ordering is kept. O lands on 12 s and below, as it should, and the smile still outlives 12 s.
- **Chance ends it at last.** *Rough, example:* equal answers, a lifetime of 12 s, and pushes that fill up at an ordinary height. At G = 1.5 the pair stays bright for some minutes. At G = 3 it stays for some hours. The time grows exponentially with the depth, so a small difference in how readily two people answer makes a great one in how long they stay.
- **An evening can decide it.** Strengths stand inside G. Let GG′ be below one at ordinary strengths and above one tonight. Then the two can hold a smile tonight and could not yesterday, and by Claim 1 the ability itself fades with the passing strengths. Only what sits in *today* and *this person* keeps it.
- **If he stops answering,** her smile falls with her own 12 s. That is test B.

**Is it a fault?** I say no. It shows on both faces, each of them can end it, and neither has it alone. No state in her lasts longer than it should. *What lasts is the exchange.* The long-term goal asks for just that, two faces that follow each other. Training decides how large G is, and no term rewards it.

### 3.4 The silent pairs: a fault

FO3's example (each has two silent things, off at 1 per minute, on at 0.01 + 10y²) rests at 0.011 and at 0.887.

**Whose is it?** FH1 §3.1 settles this, and I first got it wrong. The two tables are independent given the looks, so the lock is no error of averaging. *Under the lines it is true:* each is moved by what they take the other to hold, and both are then really in it, with the chances the tables state. It is a shared belief that makes itself true.

**It still falls on the wrong side of the line.** Nothing silent is touched by a look. So it survives every test: looks given, looks made, he answers, he does not, he laughs, he sits still. Only a parting ends it.

> **What it would be like in her:** she keeps falling back into something because she takes him to be in it. He never showed it and she never showed it. Whatever he does with his face is no reply to it. That is not closeness. It is a conviction about him that he is given no way to answer.

**The repair (line 1).** With W, what neither shows nor changes how someone shows is unheard. The circle has no way across. ∎

*And things that show faintly?* They are heard, but then his face speaks against them. Let such a thing show by d forecast widths, and let both faces be still. The odds of "on" lose d²/2 per window, or 300d² per minute. In the example the upper rest needs 10x + 0.01/x − 1/(1 − x) = 300d² to have a solution, and the left side is at most 3.7 (at x = 0.68). **So from d ≈ 0.11 on, two still faces end the hold.** ∎ This is one example, not a bound for all. Stronger gates need a larger d.

**Why not break the circle elsewhere?**
- *Let his table hear only her raw looks:* refused by FH1 §3.4, since one person would have two laws, one for each seat. W treats both seats alike and keeps the guess with all it explains away.
- *Keep one table for both people together.* It would forget: every pair of arrangements reaches every other, and the average in line (1) would vanish. In the example two people joined like this would let go after about two minutes. *(From "both hold both", with T for the mean time left: T₂₂ = ¼ + T₁₂; 13.01·T₁₂ = 1 + 10.01·T₂₂ + T₀₂; 22.02·T₀₂ = 1 + 20.02·T₁₂. This gives T₂₂ = 1.95 minutes. Weak returns are left out.)* But it says that hidden states touch each other *without any look*. And a real man's look would then shift her guess about her own hidden place, while the place itself knows nothing of it. That breaks FO1's Claim 1. I refuse it.

### 3.5 Holding a smile with nobody: a fault nobody had named

In the brief's mark for *lost*, both ears stay open: b∘ = b• = 1. Then x and y of §3.3 run between her and *her idea of him*, and no look corrects y. If GG′ > 1, she smiles because she takes him to be smiling, and takes him to be smiling because she smiles, for as long as he is out of sight. While he is heard this cannot happen against his will, since his look corrects y within a second or two.

**The repair is the mark.** With b∘ = 0 his amounts fade and his table settles by itself. She is moved by something that fades, and so she fades too. ∎ This is what the brief's own sentence says: *he goes on reaching her as she last took him to be.*

*Price:* she cannot think "he will be smiling now, because I am". His speed also changes while she looks away: not the man's, but the one she gives him. No recording trains a loss of this kind, so this is our choice.

### 3.6 Everything in one table

| | A: looks given | B: he does not answer | C: he answers | Verdict |
|---|---|---|---|---|
| her slow face | fades | λ on average | λ on average | – |
| a strength that learns from turns | **can lock** in his picture | λ, if Sv² ≤ 4 | the same | a fault of the picture, not of her |
| her table | fades | fades in law | open if he answers | – |
| two smiles | fade | fade | **can hold** if GG′ > 1 | **a relationship** |
| a smile with a lost man | – | **can hold** as carried, fades here | – | fault, repaired |
| two silent pairs | **stand** as carried | **stand** as carried | **stand** as carried | fault, repaired |

**Places that show, in both people,** can hold each other like two smiles. They fall under the same line: if he stops answering, only her table is left, and it fades.

**How does a wrong story end here, and who pays for it?** *About herself:* she lives, and her own face corrects it (Claims 1 and 2). *About the two of them:* every hold now runs over a face, so he can end it. *About him alone:* unchanged. If he sits still for long, a wrong strength can stand, and he pays for it. That is FP4's question.

## 4. Training data and objective

**Data:** single Seamless Interaction recordings, windows of 100 ms, both people in view, one by lot in her seat with *today* and *this person* from the session's other recordings. **Objective:** CCFB2's equation in CCFD2's chained form, and nothing else:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**Why training would lead there**
- *G* is paid early. Pushes speak in every window, and each person's answer is learned with the other's look in view. **The hold itself is never scored:** it follows from two answers that are. So a small error in G is cheap in the forecast and large in a life. Near GG′ = 1 it decides between minutes and hours. *This is the weakest point of the whole matter:* the recordings, three to five minutes long, hardly check it.
- *Hearing by W* needs no first step. The looks in D and the pushes are trained from the first windows, and the new weights read what is already there.
- *The silent pair* was never paid for (FO3), so nothing paid is taken away. What may be missed is a silent thing of his that really tells how he will affect her. If it affects her, it usually changes his face too, and then it is heard.

**Beyond a portrait and a slow graded state:** the same smile of his goes further once she is already smiling back. A graded state for both people could say this too. Our reason for the form is that one can state what ends.

**A real absence, in one sentence:** all ears are closed, so every hold between the two ends, what is hers fades on her own clock, and nothing here teaches how fast.

**Removal (Principle 5).** *Set O to zero:* no smile outlasts its own lifetime, however long two people face each other. *Give the ear back its names:* two evenings with the same faces can stay in different moods. *Set b∘ = 1 when he is lost:* her smile can outlast him.

## 5. What no training result could show, because this forbids it

| Forbidden | Kind |
|---|---|
| that something he holds moves her although it changes nothing about how he looks or would look | **law,** on purpose |
| that two things with the same look and the same restlessness move her differently | form; close to the known law "same looks, same effect" |
| that one thing's look is heard more loudly than another's, beyond what the eight ways tell apart | size; six weights in place of one cost 70 numbers |
| that her smile keeps up her idea of a man out of sight | law, by the mark |

**Is this an argument for a state of her own, or for places?** For neither. It is an argument for *faces*: what lasts between two people should pass over them.

## 6. How it differs

- **Attention** has no life in this sense. Fed its own output, it may hold a tone for ever, and nothing in it says whether the other could end it.
- **State-space models.** §3.3 is two leaky sums closed into a ring by a second person, and any gated one can do it. *The operation represents nothing there that they cannot.* What it adds is that one can read off which holds pass through him.
- **Memory networks** keep what was written, and nothing fades.
- **Nearest earlier designs.** CCFG1's cut and FH1 §3.5, which left "what no look shows" open: W answers it without a second law. FO6 already let small moves be heard by their look, and I extend that to things. CCFO3 refused it for blinks, because a blink could then no longer touch her as such. For things I accept that price.

**Close relatives, plainly.** Letting two courses share their chance until they never part is known as asymptotic coupling ([Hairer, Mattingly and Scheutzow](https://arxiv.org/pdf/0902.4495.pdf)). That a law reading its own average can have several resting states while the finite system has one is standard ([Journel and Le Bris](https://arxiv.org/html/2502.06429v1)). **Claim 4 is old in kind:** Gottman, Murray and others describe couples by each partner's inertia and an influence function of the other's last affect, with resting states of the pair ([*The Mathematics of Marriage*](https://typeset.io/pdf/the-mathematics-of-marriage-dynamic-nonlinear-models-38e9iq90o8.pdf)). *Possibly new, each small:* Claim 2; the line drawn by test B; hearing places only by what they do to a face. Four searches are weak evidence.

## 7. Verdict

**Does everything fade in a life?** What is hers does, as far as I can show. What two faces keep up between them need not, and should not have to. What nobody shows must, and now it cannot start.

**In plain words.** *If the two of them smile at each other, the smile can last far longer than either could keep it up alone. If he stops, hers is gone in a few breaths. She cannot be held by something that neither of them ever showed, and she cannot go on smiling with him once he is out of sight, except for the little while it takes to wear off.*

**Main doubt.** Claims 1 to 3 treat her parts one at a time. Table, strengths and faces changing each other in both people at once are not covered. And whether G comes near one in real people is unknown. If it stays well below, §3.3 is a possibility nobody will meet.

**Open**
1. Test B with table and strengths moving together.
2. Claim 2 for moves that last a few windows, and with S changing.
3. Whether G learned from short recordings can be trusted in long evenings.
4. How strongly faint things may gate before two still faces no longer end a hold.

## Sources and what was read

**In full:** the common instructions, the FP brief, problem-core-operation.md, Report 166, the three critiques of round FO, FO1, FO3. **In part:** brief.md (its first 75 lines), Report 165, FH1 (its first half and §3.5), CCFB2 §1.3, CCFD2 §2.0, single lines of FO6, CCFD3 and CCFH1. **Not read:** FO2, FO4, FO5, the rest of FO6, seamless-interaction.md, CCFL2, CCFE2, CCFG1, CCFG2, all other earlier designs, and the other files of this round.

**On the web:** four searches, summaries only. No paper was opened, so all three sources are cited from extracts. **From memory:** the factor tanh(h/4), Birkhoff's factor, the escape time over a barrier behind "minutes" and "hours". **Taken over unchecked:** the total of 2,280, S = 0.055, FO3's 0.011 and 0.887. **Rough:** the times in §3.3, which use one line for two people, and "within a second or two" in §3.5.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
