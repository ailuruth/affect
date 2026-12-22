# FQ1: the operation by lot

Designer FQ1, round FQ, 2026-12-22. Starts from CCFP1 §4d and its ideas 1 and 2, FP3 §3.3 and FP4 §3.1. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order. "Carried" is the operation of the FQ brief.

**The answer in short**
1. **The lot always forgets, loudness included.** It turns every lock into a wait. The wait can be hours (§3.1, §3.2).
2. **One course alone should not replace the carried operation.** Of a faint sign it hears only the share 2(r + f) that the table hears, with r and f the chances per window of turning on and off. For things that stay a minute that is 1/150. It understands at once or hardly at all (§3.3).
3. **One rival story cures most of this.** Keep the likeliest story. Of all others keep one, drawn by its share, and let it inherit the weight of all of them. 𝒢, 𝒯 and the ties still go, and each story has its own heights and its own spread (§3.4).
4. **She need not lose her inside.** CCFP1 says that with the lot her private amounts go. They can stay for exactly the part that never shows, the strengths, without 𝒯. So a strength of hers still leans before it shows (§3.5).
5. **New in her:** how she *takes him* is private too. Two evenings with the same looks can differ in what she took him to be in.
6. **Verdict:** not the lot, but the lot with one rival. I propose it as a rival to 𝒢, 𝒯 and the ties. Main doubt: one seat for a rival may be too few (§3.6).

---

## 1. The operation

The guess about a person is a short list of **stories**. A story k is one arrangement of places s_k, one bell (m_k, S_k) over the amounts, and a weight w_k:

> c^r = Σ_k w_k · [s_k ; 𝒩(m_k, S_k)], with k = 1 … K. **K = 1 is the lot. K = 2 is the lot with one rival, and is what I propose.**

$$
\textbf{(1)}\quad \Lambda^r_{\zeta}[s,s']=\sum_{k}w^{\bar r}_k\,e^{\,\ell_{ss'}+L_{ss'}\cdot e^r_{sk}(\zeta)},\qquad e^r_{sk}(v)=(1+\Gamma v)\odot n_s\odot\Big(\tanh Q\big[\,b^{\bar r}m^{\bar r}_{k},\;b^{\bar r}W_{k},\;1\,\big]-\delta\odot\tanh Q\big[0,0,1\big]\Big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathcal S_K f^r,\qquad f^r=\frac1{p^r}\,D(y^r\,|\,s,u)^{a^r}\Big(e^{\Delta t\Lambda^r_\zeta}\ast\mathcal N\big(\lambda\odot u+O\,\bar e^r_s(\zeta+Hu),\;(1-\lambda^2)\odot(\kappa_s w)^2+\upsilon^2_{ss'}\big)\Big)^{\sigma}c^r
$$

$$
\textbf{(3)}\quad (s,\zeta)^\circ\sim\big(e^{\Delta t\Lambda^\circ_\zeta}\ast\mathcal N\big)^{\sigma}(\cdot\,|\,s^\circ,\zeta^\circ),\qquad y^\circ\sim\int D\big(\cdot\,|\,s^\circ,(x,\zeta^\circ)\big)\,\mathcal N\big(x\,|\,m^\circ_x,S^\circ_x\big)\,dx
$$

- **𝒮_K, the lot.** After time has passed and the look has been weighed, f holds one candidate for each story and each arrangement it could have turned into. Each candidate is one bell. For K = 1 one candidate is drawn by its share. For K = 2 the likeliest is kept with its own weight, and *one* of the others is drawn by its share and gets the weight of them all. If no candidate has half the weight, two are drawn, each candidate with a chance of twice its share, and each gets one half.
- **p**, the average weight, is the forecast and the only thing training scores. It is computed from all candidates, before the lot.
- **Line (3).** Her true places s° and her true strengths ζ° move by the law of line (2). x is all of her that is face: ordinary face and thirty directions. She holds no hidden x. Her look is drawn from the bell of *her own* story, and she hears it. **In her, 𝒮 never drops the story she is in.**
- **D** as carried, with one rule lifted: each small move lets a learned share ϱ of the amounts beneath it through, from none (it covers) to all (it adds). υ now opens a height only when a thing turns (§3.2).
- **Marks.** *Heard:* a = b = σ = 1. *He is lost while together, in her life:* a• = 0, b• = 1, b∘ = 0. *Not measured in a recording:* a = 0, b = 1. *Absent:* a = b = 0 for both, σ untrained (`own.time`). In her seat *today* and *this person* are known and stand still.

**In plain words.** *She takes him to be in something. If there is a second way to take him, she keeps that one beside it, with its own idea of his face, until one of the two has won. A third way must take the second one's seat, by lot.*

**Count.** Three equations, seven assignments (e, Λ, f, p, c, her state, her look), as carried. Whoever counts place, bell and weight apart has nine, and should then count shares, means, ties and spread apart in the carried form too. Primitives: 𝒮 in place of 𝒢 and 𝒯.

## 2. What is learned

As in the brief, less the three numbers that open what is covered, plus seven for the shares ϱ: **about 2,125.** In: both people's looks, thirty numbers per 100 ms. Out: the chance of each next look, and in life her state and her look.

**Running, per person.** A story has one arrangement, one weight, 226 means and 976 spreads (as carried: within a direction, and among the strengths). At K = 1 that is about 1,200, at K = 2 **about 2,410** (carried: 2,230). In her also one place and 16 strengths; carried, she has 226 private amounts.

---

## 3. What can be shown by hand

### 3.1 It always forgets

**One peak, loudness included.** CCFP1 feared that "loud and little" against "quiet and much" has two peaks. It does not. D multiplies the *fixed looks of what is on* by loudness, never an amount. Once the arrangement is given, the look is straight in all amounts together, and so are the pushes.

What is not straight is the chance of a turn: it is e^{v·ζ}, and the chance of staying is about exp(−εe^{v·ζ}). The logarithm of the first is straight in ζ, and that of the second curves downwards. So every factor has one peak. By FP4's Claim 2 an amount taken by itself then never becomes less sure through a look. Two courses with equal lots draw together by at least λ. ∎ **CCFO2's strength that holds itself (τSv² > 4) cannot occur within a story,** since there the move is either on or off.

> **Claim 1.** *Let the looks be given and bounded. Let every amount that differs have λ < 1. Suppose that with equal lots the two courses of the pair draw together (the condition G∘G•ρ∘ρ• < 1 of CCFP1). Then two courses that start differently merge in law, with certainty.*

*Proof.*
1. In every window each arrangement can be reached from each other one. Looks and amounts are bounded, and no bell is narrower than the scatter. So there is a smallest chance ε₀ > 0 that both courses draw the same arrangement.
2. While the lots agree, the bells draw together like Cqⁿ. The two lots can then be drawn so that they differ in the n-th window with chance at most C′qⁿ, and never with chance one.
3. The chance of never parting again is at least the product of these agreements. It is above zero, because Σqⁿ is finite. If they part, start again from 1. ∎

The argument holds for every K. It is FP5's proof for the table in her life, now also for given looks and with moving bells. *Limits:* *today* and *this person* in him are estimates of a fact and forget like 1/n, so they are not covered. The spreads that a story drops between strengths and face leave FO3's open point (§3.2 there) as it was.

**Why the carried form cannot have this.** 𝒢 is a fixed rule with a mean that moves, and such a rule can have two resting places. The lot has two *likely* places and a chance to leave each. **A lock becomes a wait.** The two silent pairs of FO3 become a finite chain and let go too.

**The three tests.**
- *Both looks given:* Claim 1.
- *He does not answer:* the same, but her readings of him are now lots. "Equal readings" is no longer given from the start and must first come about, which it does by Claim 1.
- *He answers:* two smiles can still hold each other as carried (GG′ > 1). The lot neither helps nor harms there.

### 3.2 How long is the wait?

Take FO3's endless blink: "his level is p too high and he is always blinking", while he sits still. A blink goes on with chance 0.6. Let d = p/√V be the drop in forecast widths, with V over *all* his lifetimes.

*K = 1.* The truth costs d²/2 at once, and the next window begins afresh. The lot finds it with chance 0.67·e^{−d²/2} per window.

*K = 2.* The rival pays d²/2 once. After that the quick amounts carry the drop, and it gains ln(1/0.6) = 0.5 nat in every window. It is even after (d²/2 + 0.4)/0.5 windows. In its first window the rival competes with a new one of the same kind and survives with chance 0.62, later more easily. Whoever replaces it inherits the weight, so the account is never lost.

| d | carried, adding move | one course | one rival |
|---|---|---|---|
| 3 | can lock | 13 s | 1 s |
| 4 | can lock | 7 minutes | 1.7 s |
| 5 | can lock | **11 hours** | **2.6 s** |

∎ *(Rough. If no quick lifetime took over the drop, the rival would have to pay again and again, and one seat would not save it.)*

FP4 §3.3 named the first cure for such locks as "an account of its own for each rival story, never merged. It costs a second guess." This is that second guess, paid for by the table and the ties.

**What becomes unnecessary.** The opening under a cover and the rule "three cover, four add" existed only because of locks: partial covering made the worst ones. If locks are waits of seconds, each movement may learn how much it covers. *(Argued from the table above, not proved for partial covering.)*

**For slow things** the wait is one stay times √V·e^{p²/2V}, with υ² inside V. Here the exact guess is in doubt for minutes too, and rightly so (FP4 §3.7).

### 3.3 What one course costs

**Claim 2: the price of a lot is what one would have found out later.** Let P be the chain of lots and looks. Then the lots' law R and the best hindsight differ by

> KL(P(lots | all looks) ‖ R) = Σ_t I(lot_t ; later looks | everything up to t).

*Proof.* Both laws are products over t. One factor is P(lot_t | earlier lots, all looks), the other P(lot_t | earlier lots, looks up to t). The mean logarithm of their ratio is that information. ∎ The loss itself contains the distance the other way round (FP3, Claim 2). For small doubts the two agree; for wrong lots the loss is larger. *In words: what announces itself at once is free. What shows only later is dear.*

**Claim 3: one course is nearly deaf to faint signs.** One thing turns on with chance r and off with chance f per window, both small. It is at rest, with h the share of "on". A look speaks for "on" by a small x nat. The table then moves its share by h(1 − h)x. The lot moves its chance of being "on" by

> hf·x + (1 − h)r·x = **2(r + f) · h(1 − h)x.**

*Proof.* If "on" was held, leaving has the chance f(1 − x). If "off" was held, entering has the chance r(1 + x). At rest hf = (1 − h)r = h(1 − h)(r + f). ∎

- *Example:* stays and gaps of a minute, r = f = 1/600. The lot hears **1/150** of what the table hears.
- *It is worse than a number.* r and f are chances *per window*. Halve the window and the lot hears half as much. In the limit of fine time it hears no gradual sign at all, only jumps. **So with one course the 100 ms become part of the law of the mind.** For the table and for the rival they do not.
- *A steady sign* of 0.5 nat per window for a thing with r = 1/600: the lot takes about 1/(r·e^{0.5}) = 360 windows, 36 s. A guess that adds up takes ln(600)/0.5, or 1.3 s.

**How often is she truly in doubt?** At the beginning of something that lifts the look by d widths at once, the odds are bell-shaped with mean d²/2 − ln(1/r) and variance d². The chance that the lot misses is about Φ(−mean/√(d² + 2.9)):

| Something begins by a jump of | once in 5 s (r = 1/50) | once in a minute (r = 1/600) |
|---|---|---|
| 3 widths | 43 % | 71 % |
| 4 | 17 % | 36 % |
| 5 | 5 % | 12 % |
| 6 | 1 % | 3 % |

∎ *(Rough.)* It is wrong as often the other way: if the learned law is right, the lot is "on" exactly as often as he is.

With some 50 turns at talk per recording (FP6's guess) one course would be wrong 2 or 3 times at five widths and 9 times at four. At one to two nat each (CCFP1), that is **some 3 to 20 nat per recording.** I do not know d for real faces.

**What is missed becomes his face.** The lot said "nothing began", so the rise goes into the amounts, and the one course that knew better is gone. This hits people who show little, and more finally than FO2's fault: a quiet smile is not underrated but *never heard as a smile*.

### 3.4 What one rival gives back

- **It adds up.** Let R be the weight of all that is not the leading story. If the rivals foretell alike, then R ← e^x·R + (new turns), which is what the table does. The lot decides only *which history* of the rival survives, not how much it counts.
- **The lot is fair.** Every candidate keeps, on average, exactly its share. So *a best guess does not grow surer by itself.* With one course it does so in each single life, and is right only on average.
- **Two heights of one amount** can now stand side by side: "his face is brighter now" and "he is smiling, and his face is as before". The carried ties say this too, but only between places, never between two histories of the same place.
- **Each story has its own spread.** That removes FO2's real fault of the first minutes, "she takes her doubt for a comparison": in the story in which he smiles all the time, his loudness is never learned from a contrast that was not there. The first item of the reserve, a tie for the spread, becomes unnecessary.

**What stays lost: several doubts at once.** The table with ties holds n independent doubts and is nearly right for them (FO2, Claims 1 and 2). Two stories hold one. While she wonders about a mood, every doubtful beginning of speech asks for the same seat. If the mood has the weight 0.3 and the new doubt 0.2, the mood's story goes with chance 0.4, and its weight passes to a story about something else.

### 3.5 What is private in her

**Why 𝒯 was needed.** 𝒢 merges histories, so whoever had one of them must be moved. In a list of stories nobody is merged. One thing still has to be shown: that a lot does not contradict her.

> **Claim 4.** *Suppose that, given everything shown and drawn, she is in story k with chance w_k, and her ζ° then has the bell of that story. Then 𝒮 can be drawn so that her own story always survives and the same holds afterwards. Her looks have exactly the law p∘.* *(One bell for those who stay is assumed; see below.)*

*Proof.* Given the look, her story J has the candidates' shares w.
- *K = 1:* let the lot be J. It has the right law.
- *K = 2, leading share w₁ ≥ ½:* if J ≠ 1, let the rival be J. If J = 1, draw the rival by shares from the rest. In both cases the rival has the law w_i/(1 − w₁), so seeing the pair says nothing beyond the weights.
- *No share above ½:* the pair {i, j} must come up in equal parts from J = i and J = j. That asks for a symmetric table of chances with empty diagonal and row sums w_i. It exists because no w_i exceeds the sum of the others. ∎

*In words: the lot about her is not thrown. It is how she is.*

> **Claim 5.** *Only her strengths need a hidden true value, and no spread between strengths and face need be kept for it.*

*Proof.* Let ζ° have the law 𝒩(m_ζ, S_ζ) given what was shown, and let the face x be held by nobody. The look is drawn given ζ°, with x averaged over its bell, pushes included. So the look has the law p, and ζ° given the look has the ζ-part of the corrected bell. If the guess now drops its spreads between ζ and x, that ζ-part does not change. The next look is again drawn as the guess foretells it. ∎

If x too had a hidden true value, every dropped spread would be a contradiction, and 𝒯 would be back. **So the honest line is: she hides exactly what never shows by itself.** *How her face stands she finds out by showing it. How open, how loud and how restless she is, she has before anyone can see it.*

**One remainder.** Whoever turned keeps a bell, whoever stayed does not (FO1, Claim 3).

> *No law avoids this. If a bell weighted by the chance A(ζ) and the same bell weighted by 1 − A(ζ) are both bells, then A does not depend on ζ.* *Proof.* A = e^{q₁} and 1 − A = e^{q₂} with q₁, q₂ at most quadratic. Differentiating the sum gives e^{q₁−q₂} = −q₂′/q₁′, an exponential equal to a quotient of polynomials. That is possible only if both are constant. ∎

So a strength that decides turns always costs one small simplification. FO1's size for it is εη³/6 widths per window, at most a few hundredths over a stay. Left uncorrected, it makes a gap of about 0.002 nat between her and the scored law *(rough, ε = 1/600, η = ½, 70 s)*. **I leave it uncorrected and say so.** CCFP3's choice for the list, "nothing private, or 𝒢 and 𝒯 back", has this third way.

**Can a strength of hers lean before it shows? Yes, in two ways.** His last two minutes have moved ζ° through the deep ears, which can be computed from what was shown and drawn. And ζ° itself lies somewhere in its bell, which nobody can compute. Both stand in her speeds in line (3) before her face moves.

**What she loses:** the unshown remainder of her *face*, which FO1 puts at 2 to 22 seconds.

**What she gains, unasked: a private reading of him.** Her list about him is drawn too, and it feeds her ears. In two evenings with the same looks she may have taken him to be smiling in one and speaking in the other, and be warmed only in the first. As carried, the guess about him follows from the looks alone. It is the first half of FQ2's question: a misunderstanding of hers can exist. His reading of her stays his own and is no part of the lines.

**Is something being drawn for him?** No look of his ever is. What is drawn is how she takes him, and only her state depends on it. One case comes close. *While he is lost,* no look corrects the lots, and she lets him begin and stop things by chance. On average this is what the table says, but in one evening she is moved by a turn she made up. It ends as he fades and when he is seen again. I name it as a fault without a repair.

### 3.6 The weakest point: the seat

1. **Several doubts** share it (§3.4).
2. **Twins.** After a doubt is settled, both stories may stand in the same arrangement with nearly the same bells. The twin has much weight and says nothing new, and it keeps real rivals out. Then K = 2 works like K = 1. *Repair:* two stories in the same arrangement whose bells have come close draw a lot between them, and one takes both weights. Claims 1 and 4 allow it. It needs a measure of "close", which is **one number set by form**, because no slope reaches it.
3. **More seats** repair both at 1,200 running numbers each. K is a size.

## 4. Training data and objective

**Data:** single Seamless Interaction recordings, 100 ms windows, both people in view, one by lot in her seat with *today* and *this person* from the session's other recordings. **Objective:** CCFB2's equation in CCFD2's chained form, averaged over the lots, and nothing else:

$$
\mathcal L=\mathbb E_{\text{recordings}}\,\mathbb E_{\text{lots}}\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\text{lots}_{<j},\,\eta_E\big)\Big]
$$

By FP3's Claim 2 this never flatters the model. That proof needs only fair lots, so it covers K = 2.

**The slope has two parts.** The first runs through all candidates in p and is there from birth. The second makes a lot likelier if the later looks went better, and it is noisy. With one course every doubtful lot carries it in full. With a rival a lot falls only among the lesser stories, so it changes later forecasts by little as long as their weight R is small. *(Argued.)*

**What would training rather do?** By Claim 2 it moves whatever speaks late out of the places and into the amounts, where signs add up exactly. With one course this is a flight: places keep only what begins with a jump. With a rival the pull is weak. FH1 §3.3 gives the general warning: a score from few courses is too low where courses differ much, so it favours a world with less doubt than there is.

**Order:** directions, quick lifetimes and small moves; speech and gaze as places; near pushes; strengths by how often and how loudly; deep ears; Γ, L and n for rare things. Line (3) is paid by nothing.

**Beyond a portrait and a slow graded state** it is paid for what the carried form is paid for, and in addition for beginnings that are doubtful and settle within seconds. FM5 could forecast this as well. Our reasons for the form are that forgetting can be shown and that she has an inside without 𝒯.

**A real absence, in one sentence:** strengths fade, lots go on falling at her own untrained clock, and nothing here teaches how fast.

**Removal (Principle 5).** *Take the rival away:* slow beginnings are heard after half a minute or never, and quiet smiles become faces. *Draw ζ° afresh in every window:* no watcher notices, and nothing in her leads her face for longer than a tenth of a second. *Give both evenings the same lots about him:* the same looks move her the same again.

**What no training result could show, because this forbids it**

| Forbidden | Kind |
|---|---|
| that three or more readings stay open at once | size, K |
| that a look long past settles which story was true, once that story has lost its seat | form |
| that her face holds back something of its own | form, by Claim 5 |
| that how she takes him changes his true state | law, on purpose |

## 5. How it differs

- **Attention** keeps the evening and can understand it afterwards. Here a story that lost its seat is gone.
- **State-space models.** Within a story this is a linear one. A gated one can carry a story, but it has no lot, so the same looks always lead it to the same reading.
- **Memory networks** store what was. Here two readings of now are stored.
- **The operation carried on.** *K = 1:* another basic step and a worse listener. *K = 2:* a **rival** to 𝒢, 𝒯 and the ties. Lines (1) and (2) otherwise stay. *Lost:* many doubts at once, the unshown face. *Won:* certain fading, a way out in seconds, one spread per story, a private reading of him.
- **FP3.** I take its lot and not its list. The rival replaces its account G, which had no heights of its own.
- **FJ1** gave her "one reading at a time" as a place of hers beside an honest table. Here the reading *is* the guess.

**Close relatives, plainly. As a kind this is old.** Exact bells inside drawn courses are *Rao-Blackwellised particle filters*. Fair thinning of the courses follows [Fearnhead and Clifford 2003](https://rss.onlinelibrary.wiley.com/doi/abs/10.1111/1467-9868.00421), whose rule 𝒮₂ is, as I remember it. Training on the filter's own score is the [filtering variational objective](https://arxiv.org/abs/1705.09279), and for switching linear systems there are [deep Rao-Blackwellised particle filters](https://proceedings.neurips.cc/paper_files/paper/2020/file/afb0b97df87090596ae7c503f60bb23f-Paper.pdf). That a mind may hold *one* course was proposed for animals by [Daw and Courville](https://nyuscholars.nyu.edu/en/publications/the-pigeon-as-particle-filter): single animals learn abruptly, and only the average looks gradual. *Possibly new, each small:* Claim 3 with its dependence on the window; a self whose own truth is the outcome of the lot (Claim 4); hiding exactly what never shows (Claim 5). Five searches are weak evidence.

## 6. Verdict

**Should the lot replace the operation?** *One course: no.* It is the shortest form and it forgets for certain. But it hears gradual things 150 times too weakly, depends on the length of the window, and books quiet people's smiles as their faces.

**With one rival: worth carrying beside the present form.** It gives up the ability to hold many doubts, which no one has shown to be needed, for certain fading and a self without 𝒯. If the critics find that several things are usually in doubt at once, the table wins and this falls.

**Worth taking even if it is refused:** Claim 5. In the carried form too, hiding only the strengths would shrink 𝒯 to them.

**In plain words.** *She takes him in one way, sometimes with a second way in mind. She can be wrong about him, and nobody can see from the outside how she took him. If the second way fits better for a second or two, she changes her mind. How open she is just now she has before her face tells it. The rest of her face she learns by making it.*

**Open**
1. How many things are in doubt at once in real faces, and how large the jumps d are.
2. Whether twins can be handled without a number set by form.
3. Claim 1 with the dropped spreads, and with *today* in him.
4. Partial covering without locks.

## Sources and what was read

**In full:** the common instructions, the FQ brief, problem-core-operation.md, Report 167, CCFP1, FP3, FP4, FP6. **Nearly in full:** FP5, FO1, FO2 (ends cut). **In part:** sections 4 to 7 of CCFP2 and CCFP3, FO3 §3, FJ1 to its section 4, Report 166, brief.md (to the foundations section), CCFB2 §1.3, CCFD2 §2.0, seamless-interaction.md (first part), single lines of FH1 and CCFH1. **Not read:** CCFJ1 to CCFJ3 beyond single lines, FM5, all other earlier rounds, the other files of this round. An early round used particle states (EU5); I saw single lines only.

**On the web:** five searches, abstracts and extracts only. One attempt to open Daw and Courville's paper gave no readable text. No paper was read. **From memory:** the detail of Fearnhead and Clifford's rule, the approximation of a logistic by a bell curve in §3.3.

**Taken over unchecked:** the total of 2,120, the 0.6 for a blink, FO1's sizes, FP6's 50 turns, CCFP1's one to two nat. **Rough:** the table of waits, the table of misses, 3 to 20 nat, 0.002 nat.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
