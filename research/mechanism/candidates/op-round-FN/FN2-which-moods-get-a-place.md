# FN2: which moods still get a place, and where the lifetimes should end

Designer FN2, round FN, 2026-12-22. Starts from CCFM2 §2.0 and §4b, CCFM3 §4b, FL1. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The answer in short**

1. **A place never forecasts worse than an amount when something really turns between two fixed heights.** The border at 100 units of evidence (CCFM2, tool 1) came from two rough formulas. The exact ones are in §3.1. But the lead is small: about 1 nat per turn at 100 units.
2. **The gap between ten seconds and today does not protect moods.** A ten-second lifetime already takes 60 to 80 % of what the look of a 90-second mood would earn for a place (§3.2).
3. **The gap also does harm.** It sends slow wandering back to the places, and it makes her far too sure of moods that are not there (§3.3). So it is a fault. I close it.
4. **What then earns a place is what a mood does, and no longer how it looks** (§3.4). In P an amount only shows. Only a place can change what his smile does. So a mood that merely shows becomes an amount, and a mood that matters stays a place. This reverses FL1's rule "a mood is held for its look or not at all".
5. **A border in time cannot be learned,** because it slides until the gap is closed. A border in *height against wandering* and in *use* can be learned (§3.5).
6. **If every mood became an amount in P,** she would show moods that change nothing in her (§3.6).

**Main doubt:** half of answer 4 is made by the form. We decide that amounts do not gate. If FN4 finds an honest gate for amounts, few moods will still need a place.

---

## 1. The operation

This is version P with one change: the lifetimes run through without a gap, from 0.2 s to 200 s, then *today*, then *this person*.

$$
\textbf{(1)}\quad \Lambda^r[s,\hat p s]=e^{\,\ell_{p s_p}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{p s_p}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\frac{1}{p^r}\;c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r},\qquad z^r\leftarrow\lambda^{\sigma}\odot z^r+S^r\,\nabla_{z^r}\ln p^r
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

- **Amounts, z.** Sixteen directions of the face, each at nine lifetimes, and loudness, restlessness and g. S is their spread: *how sure* she is of them. It belongs to z. It grows by a learned amount in every window and shrinks with every look heard.
- **Places, s.** Nine halves. c is *how sure* she is of each arrangement.
- **A look** shows the sum of all amounts, what is held, and one small move.
- **The division of work:** *amounts show. Places show and decide.* No symbol in line (1) reads an amount of the face. The past reaches line (1) only through ξ (0.8 s), g and the places.

**Six assignments:** Λ, c, p, z with S, her place, her look. (Seven if S counts apart.) Recordings use the first four.

**Marks.** *Heard:* a = 1. *Lost while together,* or not measured: a = 0 and ξ = 0. Then p = 1, its slope is zero, quick amounts fade, slow ones stay and S grows. *Absent:* the same, neither table hears the other, and σ is untrained (`own.time`).

**Her side.** She draws her place and her look and hears the look. By CCFM2's proof she therefore lives by exactly the law that was scored. In her seat *today* and *this person* stand still.

**Bolder version, in reserve: amounts that may let go at once.** The kind of small move may also act on amounts. For one kind, λ is near zero at some lifetimes ("let go"). For another, S grows widely at some lifetimes ("throw in"). No line is added, but the guess then has to be melted into one bell after each window. About 94 more numbers. What it changes is in §3.4.

## 2. What is learned

**In** come the two faces, 30 measured numbers each per window. **Out** goes the forecast p of the next look.

| *Example sizes* | |
|---|---|
| ℓ, L, Q, n and ν | 760 |
| μ, m, P | 384 |
| kinds of small move, T | 384 |
| C and the scatter of a look | 510 |
| spreads: 16 directions at seven lifetimes; days; people | 144 |
| ordinary face; starts and spreads of loudness, restlessness, g; starting shares | 74 |
| **all** | **about 2,260** (P: 2,210; present: 2,560) |

**Running state per person:** 512 shares, 167 amounts, about 740 spreads if directions are kept apart (P: 119 and 360).

**Form, not learned:** the nine lifetimes themselves. How much each direction does at each lifetime *is* learned, and an unused lifetime goes silent.

## 3. What can be shown by hand

*Setting.* Something is on or off, equally often, and turns with chance q per independent look. It shifts the look by δ scatter widths. Its mean stay is T = 1/q looks, and one stay gathers **x = δ²T**. Rest and height are known. One independent look comes about every 0.9 s (CCFM1's and FM1's figure for a carry-over of 0.8). Evidence per look is small. Then the forecast loses, compared with somebody who knows the truth, half the mean squared error of its running guess (Duncan's identity; Weissman's version covers wrong models).

### 3.1 The exact price of following something that turns

**With an amount of the best possible lifetime.** The true level has spread δ²/4 and its memory fades at the rate 2q. The settled doubt P solves P² + 4qP = qδ², so P = 2q(√(1 + x/4) − 1). The price is P/2 per look:

> **amount: √(1 + x/4) − 1 nat per turn.** ∎

**With a place.** The share c moves by q(1 − 2c) with a jostle of size δc(1 − c). Its settled density is proportional to [c(1−c)]⁻² exp(−(2/x)/(c(1−c))). Write c by its log odds v. Then 1/(c(1−c)) = 2(1 + cosh v), and the density in v is proportional to (1 + cosh v)·e^{−(4/x) cosh v}. Averaging c(1−c) gives two Bessel functions:

> **place: (x/4) · K₀(4/x) / [K₀(4/x) + K₁(4/x)] nat per turn.** ∎

For large x this is ln(x/2) − 0.58. Tool 1 had ln(x/2) + 1, which is 1.6 too much.

| evidence per stay x | amount pays | place pays | **place leads by, per turn** |
|---|---|---|---|
| 6 | 0.60 | 0.59 | 0.01 |
| 25 | 1.69 | 1.53 | 0.16 |
| 40 | 2.32 | 1.98 | 0.34 |
| 100 | 4.10 | 2.95 | **1.15** |
| 1,000 | 14.8 | 5.5 | 9.3 |

**The place can never lose here.** If the thing really turns, the place *is* the true law, and no forecast beats the true law on average. ∎ Tool 1's row "x = 33: amount cheaper" is therefore not possible. What remains true is that below about x = 40 the lead is too small to matter.

**For faint things the lead vanishes very fast.** Both prices expand as x/8 − x²/128 + x³/1024. They part only in the next term, and the lead is **x⁴/16,384** per turn. ∎ This confirms CCFM1's remark that at even odds the difference starts at δ⁸. If the thing is rarer than not, it starts at δ⁶.

*Limits.* Plain poses (2.9 widths) tell too much in one look for these formulas. Counted look by look, the amount pays about 8 per turn and the place at most ln 33 + 1 = 4.5. So the lead is 3 to 4.

**And if amounts may let go at once?** Give an amount the same turning speeds, but let it draw its height anew at each arrival, from a bell as wide as the true height.

> **Then the place leads by at most ½ ln(1 + x) per arrival, that is ¼ ln(1 + x) per turn.** ∎

*Proof.* Suppose the turning times were told. The price of not knowing the height is then ½ ln(1 + evidence of that stay), and its average is at most ½ ln(1 + x), because the logarithm is concave. If the times are not told, the two laws are only harder to tell apart. ∎ (This leaves out what is lost by melting the guess into one bell.)

So the look alone never gives a place more than **1.2 nat per turn at x = 100 and 1.7 at x = 1,000.** If heights vary from one time to the next, it gives less. A place is a *known height*, and that is worth little.

### 3.2 What a ten-second lifetime already takes

This was CCFM2's main open point. Now the longest free lifetime is τ. Let b = T/τ be how many such lifetimes fit into one stay. With any strength k (per stay) the amount pays

> **k²/(4(k+b)) + (x/8)·(b² + 2(k+b)) / ((k+b)(k+b+2)) nat per turn.** ∎

*(The error is what comes through of the scatter, plus what is left of the true level after the filter. At b = 2, the matched case, the best k gives §3.1's price.)* Training picks the best k. *Example:* a mood that stays 90 s, beside a rung of 10 s, so b = 9.

| x | δ | place leads with **no** lasting amount | beside the **10 s** rung (P) | beside **all** rungs (here) |
|---|---|---|---|---|
| 6 | 0.25 | 0.19 | 0.06 | 0.01 |
| 25 | 0.5 | 1.6 | **0.43** | 0.16 |
| 100 | 1 | 9.6 | **1.9** | 1.15 |

*Per turn.* The ten-second rung takes 67, 73 and 80 % of what the look would earn. For very faint things there is a short formula:

> **the rung takes the share 8b/(2 + b)².** ∎

*(By FM1's ¼δ⁴Σ(…)² only the course of memory counts. The share is the squared overlap of e^{−2t} and e^{−bt}. Adding still shorter rungs does not help: the slope for a rung b′ > b has the sign of (b − 2)(b − b′), which is negative.)*

| mood stays | 40 s | 90 s | 3 min | 5 min |
|---|---|---|---|---|
| share taken by the 10 s rung | 89 % | 60 % | 36 % | 23 % |

**So the gap keeps some pay for moods, but not much.** Over a recording with three turns it is worth 0.8 nat at x = 25 and 2.3 at x = 100.

### 3.3 What the gap costs

**(a) Slow wandering bids for places again.** The rival's best argument was that wandering no longer needs a half. With a gap that holds only below ten seconds. If a direction wanders plainly with a lifetime of 60 s, the gap costs 25 nat per recording (CCFM2; I recomputed 24.6). This loss is proportional to the square of the level. A half that cuts a bell at its middle explains 2/π of that square. So **it can earn up to 16 nat, before its turns are paid,** for a mere cut through wandering. The mood it competes with gains 1 to 6 from its look.

**(b) She becomes too sure.** FL6's Claim 4 says how many times too strongly a lasting shift is counted if a direction really keeps κ per window and the form allows only κ′. With κ′ = 0.99 (10 s):

| the direction really wanders with | κ | evidence for a mood is counted |
|---|---|---|
| 20 s | 0.995 | 4 times |
| 60 s | 0.9983 | **34 times** ∎ |

So a gap does not say "what lasts a minute is a mood". It says "what lasts a minute is *taken* for a mood, and with false sureness". With all rungs, wandering has its own lifetime and the factor is near one.

**(c) A half found in the gap proves nothing.** For faint things, half and amount forecast alike (§3.1). If the form forbids the amount, training uses the half, whatever people are like.

**Verdict on the gap:** it buys moods one or two nats and sells them to wandering for up to sixteen, and it falsifies her doubt. *It is a fault.* This holds if faces do wander over 10 to 200 s. If they do not, those spreads go to zero, and the full ladder costs 48 idle numbers.

### 3.4 What earns a place now

A mood can also be paid through line (1), because it changes how readily something turns. FL1 put that at **5 to 11 nat** per recording for a half-plain mood whose place is known (its assumptions: 40 smiles at a factor of three, or 300 turns at 1.5). The place is not known, though. To leading order the pay shrinks by the share of the mood that the guess knows, 1 − 4E[c(1−c)], which §3.1 gives exactly.

*Example,* one recording, three turns, 90 s stays:

| x | known share | **what it does** | its look, no lasting amount | its look, P | its look, here |
|---|---|---|---|---|---|
| 6 | 0.24 | 1.2 to 2.7 | 0.6 | 0.2 | 0.03 |
| 25 | 0.51 | **2.6 to 5.6** | 4.8 | 1.3 | 0.5 |
| 100 | 0.76 | **3.8 to 8.4** | 29 | 5.8 | 3.4 |

Without lasting amounts the look pays most, and FL1's rule holds. **Once amounts may last, what a mood does pays as much as its look or more.** No rung can take this pay, since in this form no amount gates anything.

**Does it have a slope from birth?** CCFM2 expected that with a full ladder silent places "would not open", because their first use on the face is gone. For places that show, this is too dark. Let a young place have a small look ε and a small gate η.
- *Its look alone* now earns nothing at second order, since the amounts have it. It also costs nothing, since their spread shrinks to match.
- *Look and gate together* do earn. The guess about the place moves by ε times past looks, and the forecast of a turn moves by η times that guess. So the forecast gains a term ε·η·(past looks × his smile × her turn). If the mood really gates in people, that threefold tie is present in the data, and the gain is linear in it. ∎

That is second order in the two small numbers: "paid by the square", once L is open. So the place opens **as a pair, showing and gating.** It must keep showing a little, or nobody knows where it stands. The order is still later than in P. First come the amounts, then L, then such pairs.

**The kinds of mood, one by one**

| | Second-best home | What a place earns | Verdict |
|---|---|---|---|
| **Plain** (x ≥ 100: speaking, glances, held poses) | amount; with letting go, a very good one | known height: 1 to 4 nat per turn, at most about 1.5 beside letting go | a place, mostly for what speech and gaze do |
| **Half-plain, only shows** | amount | under 1 nat per recording | **an amount.** Nothing is lost |
| **Half-plain, does something** | none in this form | 3 to 8 nat | **a place** |
| **Silent** | none | no more than what it does, less what is unknown. Fourth power at birth, with a gap or without | open. *The ladder's end does not matter for it* |
| **Either-or, faint** | amounts, since only covariance shows and one direction can be the contrast | nothing | amounts |
| **Either-or, plain** | two amounts | one turn's price per changeover, about 3 nat at x = 100 (rough): the end of one tells the start of the other | a pair of places tied by L |

**Who competes for nine halves?** Plain poses no longer need two or three each. Their grades are amounts, so further cuts earn almost nothing. One half per pose still leads by 3 to 4 nat per turn, some 25 to 30 with eight turns. After speaking, gaze and smiling six halves are left. Moods enter if there are fewer than about six such poses. *With letting go* a pose earns at most 11, and stands level with a mood that does something. **So what makes room for moods is letting go, and not the gap.** I keep it in reserve only because I cannot say by hand how much the melting costs after a sudden change of middling size.

### 3.5 Can the border be learned?

**As a time: no.** Make the longest free lifetime learned. By §3.2 the share it earns, 8b/(2+b)², grows until b = 2, that is until τ is half the mood's mean stay. So its slope always points out of the gap. ∎ A border at ten seconds stands only if we hold it there.

**As height against wandering: yes, in every direction.** Amount and place race for the same shift δ. All arrangements share one z. While the place is still unlikely, the amount takes the share na²/(1 + na²) of the shift after n looks, where a is its spread. The place gathers ½δ²(1 − na²)/(1 + na²) per look, which sums to at most (ln 2 − ½)δ²/a² = 0.19δ²/a². ∎ (CCFM2's formula, checked.) From a starting share of 0.2 a mood must gather ln 4, hence

> **a mood is recognised against wandering if it stands out by δ > 2.7a.**

a is the learned spread of the slow rungs in that direction. Where people's faces hardly wander, faint moods are seen. Where they wander a lot, only strong ones. That is a sensible border, and training draws it. The 2.7 itself comes from sharing one z, which is FN3's question.

*While he simply sits there:* if the place has won, the residual is zero and the amounts stop moving. If it has not won after about 1/a² looks, the mood slides into the amounts. Then he is taken to look that way, and it reaches her no longer. This known law stays.

**As use: yes.** What does something goes to a place. But this border exists only because amounts gate nothing.

**The upper end.** Two lifetimes longer than a recording look alike in it. So nothing between 200 s and *today* can be taught. A mood of an hour has no trained home, neither as an amount nor as a place, whose slow speed is known only from rare ends. *This gap is real, and no design trained on these recordings closes it.*

### 3.6 What becomes of her if every mood is an amount

In this form:
1. **It changes nothing in her.** An evening's lowness shows on her face, and his smile does to her what it always does. No symbol in line (1) reads it. This is the largest loss.
2. **It is always already fading.** It is kept up only by her hearing herself show it. If she stopped hearing herself, it would be gone after about one lifetime. A place would go on.
3. **She never turns.** There is no moment at which she became low, and no place she returns to.
4. **Nothing of it is hers before it shows.** Whoever saw her looks could compute it (FM5 §3.4). With a place, the part 4E[c(1−c)] is still open to an onlooker: by §3.1 it is 24 % at x = 100, 49 % at 25 and 76 % at 6. *This speaks for a state of her own, not for places as such.* A private amount would do it too.

What she would *gain* is degree: a little low, more so, less so.

**Would FM5 say it as well?** In what she shows, yes. A graded state with products has "the same smile does something else now". Our reason for the place is that the gate is held honestly when he is lost (losing sight adds doubt only), and that in her the state turns first and the face follows. That is a choice of form and not a finding.

## 4. Training data and objective

**Data:** single Seamless Interaction recordings, both people in full view, in windows of 100 ms. One of the two, by lot, sits in her seat. That person's *today* and *this person* are what line (2) reaches on the session's other recordings, and they stand still. The other starts from their other days. A role is given as known.

**Objective:** CCFB2's equation in CCFD2's chained form, nothing else rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**Why training would lead there.**
1. Spreads and C, from the first window, all lifetimes together.
2. Kinds of small move; halves for speech, gaze and plain poses.
3. L, by the square.
4. Halves that show *and* gate (§3.4). This is where moods get their places.
5. Known height as such, late: it is paid by third and fourth moments only.

**What training would rather do.** Leave moods to the amounts and never find the gate, if people's moods do little to their turns. The recordings would then say so, and the halves would hold speech and poses. The full ladder does not hide this result. The gap would, because it fills halves with wandering.

**Beyond a portrait and a slow graded state** it pays for one thing: the same look does something else a minute later because of what is held. The amounts here *are* the slow graded state, so whatever a mood place still earns is earned beyond it. That makes the claim cleaner than before.

**Who ended the stay?** This does not help. A mood that a scene holds is learned as lasting too long, as in the brief.

**A real absence, in one sentence:** who he is waits, her places run on, and how fast everything between a few minutes and a day fades is left to the form and the operator.

### What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that a level which merely fades changes what a look does | **form, the most serious.** It draws half of my border |
| whether a *faint* mood that only shows fades or turns | no design trained on looks can show it (§3.1) |
| that he moves her amounts directly | form; FN4's question |
| anything special between 200 s and a day | the recordings |
| "either his face or this mood", kept apart for long | form: one z for all arrangements; FN3 |
| rhythm; two people turning together for one unseen reason | form, as before |

*Can it tell deaf from firm?* Yes for places: L and n are apart from ℓ. For amounts the question does not arise, since they do not listen.

## 5. How it differs

- **Attention** weighs stored moments anew at each step. Nothing is stored here, and nothing in attention stays until it turns.
- **State-space models:** z is one, with a ladder of lifetimes. By §3.1 such a model captures nearly all of a faint thing that turns. It cannot let what is held change what an input does unless it is gated, and then it can.
- **Memory networks** store what was. *Today* and *this person* are the nearest thing.
- **Nearest earlier designs:** P (CCFM2), with a gap; its Q, where amounts also gate and are pushed; FM1, which has no places. This stands between P and Q: Q's ladder with P's division of work. **It is not a new operation.** New is where the border runs and why.

**Relatives, plainly.** The filter for a two-valued signal is Wonham's (1965). Its settled density is textbook material, and I expect the Bessel form to be known, though one search did not find it. That the error of a filter is the price of its forecast is Duncan's identity, and Weissman extended it to wrong models. Ting and Hero report for the same kind of signal that linear estimates do as well as the best ones when the signal is weak, which is §3.1's faint end. Diebold and Inoue (2001) show that rare switching is easily confused with long memory. That is our question about moods, asked in economics. Refinetti, Ingrosso and Goldt (2023) and Bardone and Goldt (2024) find that networks learn covariances first and higher moments later, which fits the order in §4. *I have not seen stated:* the share 8b/(2+b)² that a too-short memory takes from a longer switching thing, the bound ¼ ln(1 + x) on what a known height is worth, and the use of both to say which held things deserve a place. One search each is weak evidence.

## 6. Verdict

- **On the rival:** close P's gap. The change is smaller than any other in this round, about 50 numbers, and it removes a choice that was ours. P's sentence "a look that lasts beyond ten seconds has something behind it" goes with it.
- **On places:** they are no longer a way to *last*. They are the way to *matter*. A half that neither gates nor listens should be read as an amount in disguise.
- **On the condition for all this:** if FN4 gives amounts an honest gate, a visible mood that does something also becomes an amount. Places then keep what is silent, what needs two things together (a quarter to two thirds of such a condition, by CCFM2's tool 2), and the small lead of a known height. Whether that is worth nine halves I doubt.

**Open**
1. Whether moods in people do as much as FL1 assumed. All of §3.4 hangs on its 5 to 11 nat.
2. How much faces wander between 10 and 200 s.
3. How fast the pair "show and gate" opens. I show a slope, not its size.
4. What the melting costs if amounts may let go.
5. My x assumes known rest and height. Where they must be learned as well, everything is somewhat worse for both sides.

## Sources and what was read

**In full:** the common instructions, brief.md, problem-core-operation.md, the FN brief, Report 164, CCFM2, CCFM3, FM1, FM5, FL1. **In part:** CCFM1 (sections 1 to 6; the text between its sections 3 and 4 as printed), FL6 (all but possibly its last lines), CCFL2 (opening, §2.0, part of §2), CCFE2 §2.0, CCFD2 §2.0, CCFB2 §1.3, the first part of seamless-interaction.md. **Not read:** FM2, FM3, FM4, FM6, the other files of this round, all other earlier files. **Word search only:** "Bessel" and "Wonham" in all rounds; the hits with "Bessel" are about other questions, and those with "Wonham" I did not open.

**On the web, four searches, extracts only; no paper was opened:** [Weissman and others, pointwise relations between information and estimation](https://arxiv.org/pdf/1110.6654) (for Duncan's identity and the version for wrong models); [Ting and Hero](https://web.eecs.umich.edu/~fessler/papers/lists/files/jour/06/web/ting-06-nos.pdf); [Yao 1985](https://apps.dtic.mil/sti/pdfs/ADA125430.pdf), who treats the two-valued signal in noise and may contain the form in §3.1; [Diebold and Inoue 2001](https://nber.org/papers/t0264); [Refinetti, Ingrosso and Goldt 2023](https://arxiv.org/abs/2211.11567); [Bardone and Goldt 2024](https://arxiv.org/html/2404.08602v2). From memory: Wonham 1965, Kalman, the values and expansions of K₀ and K₁.

**Taken over unchecked:** FL1's 5 to 11 nat with its turns and factors; one independent look per 0.9 s; CCFM2's count of P. **Rough:** the pay of poses, the 16 nat (an upper limit before turns), the 3 nat for a changeover, "fewer than about six poses", the 94 numbers for letting go.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
