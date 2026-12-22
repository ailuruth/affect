# FO2: the first minutes with a stranger

Designer FO2, round FO, 2026-12-22. Starts from FN3, FN6 §3.4 and CCFN1's "still missing". Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence. "Rough" means to leading order.

**In short**
1. **The turn that settles a doubt is heard after all.** FN3 §3.3 says the odds stay where they were, FI4 §3.3 says much the same, and all three critics accepted it. Both left out a small term. The two accounts never foretell *quite* the same look, because each keeps receiving a little from the other. This small gap points the right way, and it lasts as long as the surprise does. Together they give about **two nat, whatever the size of the mood, its speed or the scatter** (§3.1).
2. **With n things in doubt at once, each gets 2/n nat.** The exact answer is ln((n + 1)/(n − 1)), whose first term is 2/n. So ties are worst with *one* doubt and nearly right with several (§3.2).
3. **What it costs is time.** She says "ah, it was a mood" exactly as fast as she changes her mind about his face. That takes ten seconds at best, and often a minute.
4. **The real fault of the first minutes lies in the one spread, and only through loudness.** While she wonders whether he is smiling, she counts her looks as if she had seen him *both* smiling and not. She becomes too sure of his day and his loudness, and she leans towards the likelier account (§3.3).
5. **Verdict:** no change to the lines. FN3's marks are not needed. A version at less than half their price is described and kept in reserve.

---

## 1. The operation

Unchanged from the brief:

$$
\textbf{(1)}\quad \Lambda^r_u[s,s']=\sum_{\bar s}c^{\bar r}(\bar s)\,e^{\,\ell_{ss'}+L_{ss'}\cdot e^r_{\bar s}},\qquad e^r_{\bar s}=(1+\varrho u)\odot n_s\odot\tanh\!\big(Q\,[\,b^{\bar r}m^{\bar r}_{\bar s},\;b^{\bar r}\bar s,\;1\,]\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathcal G\Big[\frac1{p^r}\,D(y^r\,|\,s,u)^{a^r}\Big(e^{\Delta t\Lambda^r_u}\ast\mathcal N\big(\lambda\odot u+O\,\bar e^r,\;(1-\lambda^2)\odot w^2\big)\Big)^{\sigma}c^r\Big]
$$

$$
\textbf{(3)}\quad (s,u)^\circ\leftarrow\mathcal T^\circ(s,u)^\circ,\qquad y^\circ\sim D(\,\cdot\,|\,s^\circ,u^\circ)
$$

This file is about **𝒢**: what the guess keeps after each look. It keeps the shares, one mean, one *tie* for each thing and each small move (m_s = m + Bs), and one spread S.

**The order inside line (2) matters.** Let time pass, weigh by the look, and *only then* merge.

**Marks.** *Heard:* a = b = σ = 1. *Lost while together:* a = 0, b = 1. Nothing is weighed, and an either-or loosens at the ordinary speeds of turning. *Absent:* a = b = 0 for both, and σ is untrained (`own.time`).

**Count.** Three equations and six assignments (nine if mean, spread and ties count apart). Recordings use the first four.

## 2. What is learned

Nothing new: about 2,990 learned numbers and about 4,650 running numbers per person, as in the brief. In: both people's looks. Out: a forecast of each next look, and in life her state and her look.

---

## 3. What can be shown by hand

**One setting throughout.** A thing p is on with share p, and off with share q = 1 − p. It turns on at speed α and off at speed β, per look. When on, it shifts the look by δ. His face today is an amount that stands still. Time is counted in *independent* looks of unit scatter, about one every 0.9 s. d is the tie: how far the two accounts' ideas of his face lie apart. *Example:* α = β = ε = 0.0075 (stays of two minutes), δ = 1.

### 3.1 "Ah, it was a mood"

He has looked low for a while. Either a mood is on, or this is his face. Now his look rises by δ.

FN3 argues that both accounts miss by δ, both raise his face, and so nothing is learned. But take one more step. In each look, *on* gets the share ε_on = αq/p of its content from *off*, and *off* gets ε_off = βp/q from *on*. This pulls their two faces together, and the looks pull them apart again. So the accounts foretell looks that differ by a small

> g = δ − d,  with K·g = (ε_on + ε_off)·d in balance,

where K is how much one look moves her idea of his face. *Off* foretells the higher look, because its newcomers bring along the brighter face of *on*. **That is where the third history, "on until just now", went. It did not vanish. It left a lean in the mean.**

Now the look rises. Each look speaks for *off* by (gap) × (common miss). At first the miss is δ. It lasts until his face has taken it over, and since each look moves the face by K times the miss, the misses add up to δ/K. The spread in balance is fed by mixing and drained by looks: K² = ε̄d², with ε̄ = αq + βp. Therefore

> **evidence that it was a mood = g·δ/K = (ε_on + ε_off)/ε̄ · δ/d.** ∎ (Rough: the shares are held while the miss lasts.)

**At even odds the first factor is exactly 2,** for any two speeds. It is never below 1, since αq² + βp² − pq(αq + βp) = αq³ + βp³ ≥ 0. At equal speeds it is p/q + q/p, or 4.25 at four to one. And δ/d is above 1. Scatter, height and speed have cancelled.

*Example.* K = 0.072, g = 0.17, d = 0.83, evidence 2.4 nat. An even doubt becomes **eleven to one** that the mood is over. As the odds move, the factor grows, and FN3 §3.2's drift towards the likelier side now helps too. If she had believed "mood" at four to one before, the evidence is large enough to turn that round. If his look *falls* instead, the same law says "now a mood has come".

**It holds for the whole ladder of lifetimes.** Quick amounts take the rise first, so the miss soon looks small. But if the rise stays, his standing face must take over all of it in the end. So the misses still add up to δ/K_f, with K_f the pull of a look on that one rung. The leak is restored by the same K_f, and its spread is fed and drained as before. Everything cancels again. ∎ In words:

> **The odds and her idea of his face move together: change in log odds = (ε_on + ε_off)/ε̄ · (change in face)/d.**

**When?** *Without wandering:* 1/K, about 14 looks or 13 s. *With wandering* of half a width at 12 s and at 70 s, a look says about 46 times less about what stands still, and K_f = d√(ε̄/46). That is about a minute and a half for δ = 1 and half a minute for δ = 3 (rough). A mood that returns sooner takes the evidence back. So small moods are heard **late**, and some **never**.

**When does it fail?**
- *Too early.* The lean needs time to form. If she has known him for n looks, with n below about 1/K, the evidence is only of order ε n². **In the first ten seconds a turn settles nothing** unless it is plain and sudden.
- *Plain and sudden* turns need none of this. The new account wins inside one window, before anything is merged, if δ²/2 > ln(1/ε), counted per window.
- *Where the amount wanders by itself* (mood against the 70 s rung), only the share r = ε̄d²/(ε̄d² + w²) of the evidence is left (CCFN1's r).
- *Chance does the same on a small scale.* By the same law, random movement of her idea of his face moves the odds: ±1 nat in half a minute, ±1.4 in a minute. This is CCFN2's jostle. A true turn gives 2.4 in the example, so it stands out but does not tower.

**What is corrected.** FN3's "the odds stay where they were" and FI4's "foreseen by nobody" hold only at zeroth order. The term they drop is small in each look but adds up to a fixed sum. FN3's account of J (which leans to the unlikelier side) leaves out the same term, and I have not redone it.

### 3.2 Several things in doubt at once

**Claim 1.** *Between turns, several doubts cost the ties nothing,* as long as loudness is known and the things do not muffle each other. This is FN3's Claim 1, whose proof never uses how many things are in doubt. *At turns they cost nothing either if the doubts are independent:* what flows into an account through thing p then depends only on whether p is on there. So every change is a sum over things, and ties hold sums exactly. ∎

**Claim 2.** *Let n like things, all at even odds and independent, be able to lift his look by δ. When it rises, each gets 2/n nat towards "off".*
*Proof.* Each thing's gap is as in §3.1, K·g_p = ε₂d with ε₂ = ε_on + ε_off. But all n feed the one spread: K² = nε̄d². So g_pδ/K = (2/n)·δ/d. ∎

*What would be right?* Exactly one of them went off, and nobody knows which. A given thing was the one with chance 1/n. Otherwise it is off with chance ½. So it is off with chance (n + 1)/(2n), and the exact log odds are

> **ln((n + 1)/(n − 1)) = 2/n + 2/(3n³) + …**

| n | exact | ties (δ/d taken as 1) |
|---|---|---|
| 1 | certain | 2 |
| 2 | 1.10 | 1.00 |
| 3 | 0.69 | 0.67 |

**So the blur is the right answer for many small doubts, and too timid for a single one.** That is why the first minutes are not the worst case for ties, as CCFN1 feared, at least for what adds up.

**What goes wrong is the either-or between things.** Suppose "A or B, but hardly neither or both": 45, 45, 5 and 5 %. Ties leak along the direction in which there is little doubt left. Here the tie along A + B leaks at 18ε per look, against 2ε for a single even doubt. The two rare accounts then foretell a look that is wrong by about half of δ. That costs them roughly 0.1 nat per look at δ = 1, for no reason he gave. ∎ (Rough.) *The error leans towards one cause:* not none, and not two.

### 3.3 The one spread, and how loudly he shows

This is the real fault. Loudness multiplies. If he smiles, the look is *face + loudness · Δ*. If he does not, it is *face*. So the two accounts learn different things from the same look.

**Claim 3.** *Let the share of "smiling" stand at c. After n looks the one spread of 𝒢 is the one that would be right if she had seen him smile in c·n looks and not smile in (1 − c)·n.*
*Proof.* In account s a look tells about (face, loudness) along h_s, with h_on = (1, Δ) and h_off = (1, 0). It takes S h_s h_sᵀS from the spread, to leading order. 𝒢 averages this over the accounts. So S⁻¹ grows per look by c·h_on h_onᵀ + (1 − c)·h_off h_offᵀ, which is what two kinds of look would give. ∎

In truth he did one or the other, and nothing tells face from loudness until he changes. **She takes her doubt for a comparison.** The false part is what is left after a single slope h̄ = c·h_on + (1 − c)·h_off:

> c(1 − c)Δ² per look, all of it about **loudness**, which makes the face look known as well. ∎

*Example.* c = ½, Δ = 3, loudness ±0.4, his day ±1 width. If he is in fact smiling, she may never know his day better than ±0.77 before he stops. After half a minute (33 looks) the spread says ±0.25. **She is three times too sure.**

**Which way does this lean?**
- *The means are not harmed.* "If he smiles, then half of it is probably his face" stays as it was at first. It only sets too early.
- *She learns too slowly from his change.* When he stops smiling, that one step would tell face from loudness. Now it must first outweigh about (1 − c)n looks that never told anything. **First impressions last about as long as the doubt did.**
- *The likelier account wins.* Each account now learns at 1/c, or 1/(1 − c), times its proper pace and so jostles. This costs it φ/(2n) at look n, with φ(k) = k²/(2k − 1) and k = 1/c or 1/(1 − c). *(The jostle e of a mean pulled by k/n settles at e = φ/n, and to first order the loss is e/2.)* The odds thus move by ½[φ(1/(1 − c)) − φ(1/c)] ln n. Near even, a lead grows as **n^{4/9}**: threefold between look 3 and look 33. ∎ (Rough.) In P a lead grows exponentially, so this is the same fault in a much milder form.
- *At the expense of the quiet.* A smile that starts at c = 0.2 loses about 2 nat in half a minute. Something held is usually the rarer account. So **a quiet man's smile is booked as his face,** until it ends. This is the reason behind FN6's 8 looks in place of 5, and it is worse here because his face is unknown too.

Nothing of this happens for what only adds up. There both slopes are equal.

### 3.4 What she believes, and when

*Example* values. Loudness and restlessness are taken from FN6 §3.5.

| | **ten seconds** | **a minute** | **five minutes** |
|---|---|---|---|
| How he looks now | known | known | known |
| How restless he is | hardly | ±0.22 | about ±0.1 |
| His face, or a mood? | both open. A turn settles it only if it is plain and sudden | still open, but the odds have strayed to 3 : 1 or 4 : 1 one way without a reason | he has probably turned once (92 %). By now she has heard it, if it was not small |
| How loudly he shows | what is usual | the first smile that *ended* has told her something. One that has not ended makes her too sure | several have come and gone: about ±0.15 |
| Is he so today, or always? | not to be told apart | the same | the same, and rightly so. Only another day tells |

**In words.** *At first she knows how he looks and not why. After a minute she has an opinion, and she holds it more firmly than she should. What corrects her is his changing, not her watching.* FI4 found this for its candidates, and here it needs none.

**One limit that stays.** While faint moods come and go undecided, his day is never known better than S = d√(ε̄R), where R is how much a standing thing is blurred per look. With the wandering of §3.1 that is ±0.7 widths, against ±1 for a stranger.

**In her.** *Today* and *this person* are known in her seat, so all this concerns only passing amounts. §3.1 does not help there. If her own table is undecided when a mood of hers ends, her amounts are carried along, her face hardly moves, and there is no jump to hear (FN3 §3.6). That is FO1's question.

### 3.5 Is there a cheaper repair?

**For the turn.** FN3 marks which thing turned last, and this needs a mark beside every arrangement. *Cheaper:* let the mark sit **where the small move sits.** That slot then holds none, one of seven small moves, or one of six "this has just turned". Coming or going need not be told apart, since s says which. A turn takes the slot with it, and the mark fades at one learned rate.

| | Shares | Extra running numbers | Extra learned numbers |
|---|---|---|---|
| None (§3.1 only) | 512 | 0 | 0 |
| **Mark in the small move's slot** | 896 | 384 + 6 · 226 ties = **1,740** | 7 |
| FN3's mark, one for each thing | 3,584 | 3,072 + 1,356 = 4,430 | 7 |

The mark needs its own tie, +d after going and −d after coming, so one column for each thing is enough. *I tried to do without this tie,* by letting the marked account borrow the tie of the place it came from. It fails: the borrowed tie is dragged along by the account that is wrong. The mark then gathers at most δ²/(8K), or 1.4 nat in the example, where 4.9 are needed. ∎ (Rough.)

*Its weakness:* a blink wipes the mark (about one time in five within a second), and speech wipes it always. *What it buys:* seconds instead of a minute, and certainty instead of eleven to one, for single doubts. *Who pays:* nobody, in effect. Without the mark a rise costs about δ²/(4K) = 3.5 nat of misses. The honest guess pays up to ln(1/ε) = 4.9 for the turn. The two forecast about equally well. **So I leave it in reserve.**

**For the spread.** Three ways:
- *Let the spread hear only the average slope h̄.* This takes away exactly the false part and costs nothing. But she then stays honestly unsure, and with one spread each account pays for what the other does not know. At c = 0.2 that is about 0.15 nat per look against the rarer one, without end. **Worse than the fault.**
- *Give the spread a tie as well:* S_s = S + Σ_{p on} T^p. Exact for one doubtful thing between turns. It costs about 530 running numbers for each thing (eight ways of the face at two lasting lifetimes and sixteen strengths), some 3,200 in all, and no learned one. *Two doubts:* with several things on, the sum may stop being a possible spread. And in her, only CCFN3's form of the proof (one bell for each arrangement) still covers it. **In reserve, first in line.**
- *Leave it.* The lean ends when he changes, and people change their smiles often. **My choice,** as long as nobody shows that quiet people are lost for good.

---

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings in windows of 100 ms, both people in full view. One of the two, by lot, sits in her seat with *today* and *this person* known. The other starts from other days, or from the learned start if there are none. That last case *is* the first minutes with a stranger, and the recordings hold many of them: 3,347 of 5,098 labelled sessions are between strangers.

**Objective.** CCFB2's equation in CCFD2's chained form, nothing else rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**Why training leads there.** The two nat need no training. They follow from the order "weigh, then merge" and from the learned C, looks of things and speeds, whatever these become. What training must supply is what the brief's operation is paid for anyway: things that turn (paid from the first plain poses), and spreads of *today* and loudness (paid by how people differ, so learned from some 1,300 people).

**What the first minutes themselves pay.** Early looks are the dearest, because the starting spreads are wide. So the learned start is well paid. *The false sureness of §3.3 is paid back late:* it costs only when he changes, and quick amounts then cover most of it. A trained operation would hardly notice it. It could even learn a wider starting spread for loudness to make up for it. I would count that as a good sign.

**What would training rather do?** Let the quick amounts follow every rise, and leave "why" open. The form then still gives the right lean, unasked. *That is an argument for the form, not something the score demands.* Beyond a portrait and a slow graded state it is paid for the same thing as before: a look does something else a minute later, because of what is held.

**A real absence, in one sentence:** how long an open question about him stays open while he is away is left to σ and the learned speeds, and nothing here teaches it.

**Removal (Principle 5).** *Take the ties away:* she decides between face and mood within a minute without a reason, and his turn then corrects nothing. *Merge before weighing:* plain, sudden turns lose their quick road, and only the slow lean is left. *Hold loudness at one:* §3.3's false sureness goes, and quiet people's smiles go with it.

### What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that one turn settles a single doubt at once and for certain, unless it is plain and sudden | form of 𝒢; the mark frees it |
| that watching a still face leaves his loudness as unknown as it was | form of 𝒢; a tie for the spread frees it |
| that two causes at once stay as likely as they were | form; larger sets of means free it only in part |
| that how sure she is of him is itself right | no score on looks shows it |
| that *today* and *this person* are told apart in one meeting | true of the world, not of the form |

*Two symbols for one thing?* No new symbol. *State or law?* All of this is state about him. *Would FM5 say it as well?* Its forecast, yes. It has no odds that could be right or wrong.

---

## 5. How it differs

- **Attention** could look back to the moment of the turn and read the evening again. That would settle it at once, at the price of keeping the evening. Here the past survives only as a lean of one mean against another.
- **State-space models.** With one bell they have no odds. With places this *is* one, of the switching kind. A large gated one can imitate the forecast.
- **Memory networks:** as attention.
- **Nearest earlier designs.** FN3 (same guess, other conclusion about the turn). FI4, whose five candidates for who he is would also hear the turn, at five times the shares.

**Close relatives, plainly.** The guess is a collapsed switching filter with mixing, close to Blom and Bar-Shalom's interacting filter. Bounds on how fast such filters notice a switch exist (Hwang, Balakrishnan and Tomlin). Marks are a short form of "time since the last change", as in Adams and MacKay. §3.3 has a well-known cousin in robotics: a robot that maps a room while moving gains *spurious information in a direction it cannot observe*, because its slopes are taken at different estimates (Huang, Mourikis and Roumeliotis). Their repair, one fixed slope, is like my average slope, which here does more harm than good. *Possibly new, each small:* the fixed sum of two nat; the match of 2/n with the exact answer; doubt taken for a comparison under a shared spread. Three short searches found none of them, which is weak evidence.

---

## 6. Verdict

**The first minutes do not overturn the change of operation.** Ties handle several doubts at once better than one, and the settling turn is heard, late but the right way. CCFN1's "still missing" is answered for everything that adds up. For loudness it is answered only in part: she becomes too sure too early, at the cost of quiet people.

**Take:** nothing new into the lines. Write into the words that line (2) weighs *before* it merges, because the quick road depends on it. **Reserve:** first the tie for the spread, then the mark in the small move's slot.

**Main doubt.** The two nat are derived in balance, with shares held and one direction. In the wandering case it takes a minute and a half to collect them, while chance moves the odds by more than one nat. So for small moods "she hears it" may mean only that she is right somewhat more often than wrong.

**Open**
1. §3.1 while the shares move quickly, or while the lean is still forming (the first quarter of a minute).
2. How §3.1 and §3.3 act together: a smile of unknown loudness that ends.
3. Doubts that depend on each other (§3.2, last part) for more than two things, and strong muffling.
4. Whether a spread with ties can be kept possible without a special rule.

## Sources and what was read

**In full:** the common instructions, the FO brief, brief.md, problem-core-operation.md, Report 165, FN1, FN3, FN6, CCFN2, CCFN3. **In part:** CCFN1 (from section 2 on), CCFM1 §4b, CCFB2 §1.3, CCFD2 §2.0, FI4 (§1, §2, §3.1 in part, §3.2 to §3.6), seamless-interaction.md (first part). **Not read:** FN2, FN4, FN5, all other earlier files, and FO6, which already lay in this round's folder.

**On the web, three searches, extracts only; no paper was opened:** [Huang, Mourikis and Roumeliotis 2008](https://intra.ece.ucr.edu/~mourikis/papers/HuangMourikisRoumeliotis2008.pdf); [Hwang and others on hybrid estimation](https://engineering.purdue.edu/~ihwang/papers/hybridEstimation.pdf) and [an earlier conference paper](https://www.mit.edu/~hamsa/pubs/CDC03_HBT.pdf); [lecture notes on multiple-model filters](https://webee.technion.ac.il/people/shimkin/Estimation09/ch9_multimodel.pdf); [Murphy](https://www.cs.ubc.ca/~murphyk/Papers/skf.pdf); [Adams and MacKay](https://arxiv.org/html/0710.3742).

**Taken over unchecked:** 0.9 s per independent look, FN6's table for restlessness and loudness (its five-minute values are my rough reading between its columns), FN6's 8 and 5 looks, 2,990 and 4,650. **Rough:** everything so marked, the times in §3.1, the 0.1 nat in §3.2, the 2 nat in §3.3 and the 0.15 nat in §3.5.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
