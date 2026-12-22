# FJ3: signs that wear down

Designer FJ3, round FJ, 2026-12-22. Field: how signs change with use between two people. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** A sign does not wear down because it is used. It wears down because it is *understood*. In a drawing game (Garrod and others 2007), the degree of interaction shapes how signs change, and people who took no part have trouble reading them. In repeated descriptions, gestures become smaller and less precise. So a look should be read as what somebody shows of their state *given what the other can already know of it*. The operation already holds that quantity: it is the person's own table c. I let the size of what a place shows read the table. That takes 20 shared numbers and one number per person. It adds no line and no assignment.

**What comes out**
- **A small look can come to speak for a strong condition,** where today it always speaks for a weak one (§3.1).
- **Silence keeps what was understood,** and a sign returns to full size when understanding is lost. Neither is written in (§3.2).
- **Her doubt stays exact,** although D now reads a share (§3.3).
- **It is a different thing from loudness l and from g** (§3.4).
- **It is only half of the row.** Signs that mean something *only to these two* need something else. I say what, and why it should wait (§3.6).

## 1. The operation

$$
\textbf{(1)}\quad \Lambda^r[s,s']=e^{\,\ell_{ki}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{ki}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-,\,c^r)^{\,a^r}\Big),\qquad z^r\leftarrow z^r+a^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}(\cdot\,|\,y^\circ_-,\,c^\circ)
$$

**The one change** is the c^r inside D. The centre is still C_s = b + P(l ⊙ a_s[1…8]), but now

> a_s[1…8] = Σ_p **(1 − f ω^p_{s_p} c^r_p(s_p))** · μ^p_{s_p} ⊙ Π_{q≠p} m^q_{s_q}.

c^r_p(i) is the share that r's own table gives to "part p is at i", summed over the other parts. It is taken *before* the newest look, from the window before. **ω** has one number for each of the 20 places, and **f** is one number in z.

**In words.** Each held place shows at full size while nobody could know it is held. The surer the other can be, the more its size changes, by up to fω. Above zero, what is known is shown less. Below zero, it is shown more. At zero this is the brief's operation, number for number. The ninth number (how restless) is left alone.

**Count.** Three equations and six assignments, as before: Λ, c, its divisor p, z, place, look. All right-hand sides read the window before, so no moved table has to be named. Whoever counts C_s has seven, but then also has seven in the brief.

**The marks.** *Heard* (a = 1): D weighs the look. *Skipped, in recordings only:* a = 0. The partner did see those looks, so for a second or two the table knows less than the partner. *Lost while together, in living:* a = 0 and the look reaches nobody. *Absent:* the same, her table does not hear her own acts either, and σ is untrained (`own.time`).

**A share means *how sure*,** a place *which*, and ω and f say *how much*.

## 2. What is learned

- **State:** 625 shares per person, z with one more number f and its evidence, and her place.
- **Inputs and output:** unchanged.
- **New shared weights:** ω, 20 numbers, and the start and starting evidence of f. The product fω is kept between −1 and 1, so a sign can vanish but not turn into its opposite.
- **At birth** ω is 0 and f is 1. The slope for ω exists as soon as a place leans and shows (§4).
- **In living** f is written for him only. Hers keeps its start. Her signs still wear within a meeting, because her table comes to know her. *The law by which she is moved and shows does not change.*

## 3. What can be shown by hand

Setting: one part and one direction, looks of unit width, and w = fω. c is the share of the place in question.

### 3.1 A small look can speak for a strong condition

**Claim.** In the brief's operation, along one direction and for l > 0, a smaller look never favours the stronger of two places more than a larger look does, *and the look at which the evidence tips is the same whatever is already known.* Here that tipping point moves with what is known.

*Proof.* Two equal-width bells at A > B tip at (A + B)/2. In the brief A and B are constants of the person. Here each carries its own factor 1 − wc. ∎

*Example.* A strong place shows 1 and a weak one 0.8. Let w = 0.7, with the strong one held at 0.95 and the weak one at 0.05. The centres become 0.335 and 0.77. A look of 0.35 favoured the weak place by 0.11 nat. It now favours the *strong* one by 0.09. **The same small look means more, because of what has been understood between them.** If she is not yet sure, it means what it means in anybody.

### 3.2 Silence keeps it, and misunderstanding brings the sign back

Take "held", showing Δ, against "quiet", showing 0. One independent still look speaks against "held" by ½Δ²(1 − wc)², where the brief has ½Δ². *Example:* at w = 0.7 and c = 0.95 that is about a ninth. Somebody who has made it plain need not keep saying it.

**Where a lasting sign comes to rest.** While s is held, looks raise the log-odds by ½Δ²(1 − wc)²ρ per window. Here ρ = (1 − κ)/(1 + κ) discounts for looks that merely carry on. The chance of leaving at rate λ lowers them by λΔt/(1 − c). They balance where

> (1 − c)(1 − wc)² = 2λΔt/(ρΔ²).

*For 0 ≤ w ≤ 1 the left side falls steadily in c, from 1 to 0. If the right side is below 1 there is exactly one such c, and it is approached from both sides.* ∎ (Average drift only. Chance in the looks and returns from other places are left out.)

*Example,* λ = 0.05 per second, κ = 0.8, w = 0.7:

| plainness Δ | sureness at rest | size at rest |
|---|---|---|
| 1 | 0.68 | 0.53 |
| 2 | 0.86 | 0.40 |
| 3 | 0.92 | 0.36 |

So the sign shrinks *to about what is still enough*, and plainer signs shrink further. If something shakes the other's opinion, c falls and the size rises at once. Nobody had to write a rule for making oneself clear.

**The price: an end is harder to see.** If he has gone quiet, the evidence for it is the same ½Δ²(1 − wc)² per independent look, weakest when she is surest. Between two opposite places, +μ and −μ, this does not happen. Their distance is μ(1 − wc) + μ(1 − w(1 − c)) = **μ(2 − w), whatever she believes.** ∎ So a *turn* is noticed equally fast by the sure and the unsure, and a *fading* is not. This is a law of the form when w > 0. It resembles a known human fault: Savitsky and others (2011) report that people overestimate how well they and those close to them understand each other.

### 3.3 Doubt stays exact

The standing rule bars a share from the exponent of a *rate*, and here a share stands inside a bell. Three points answer that.

1. **Exactness. Claim:** if people show by this D, the table is still the exact Bayes answer to what was shown. *Proof.* c^r is a function of looks already shown. Given them, C_s is a known number for each s. Line (2) is then Bayes' rule with a known likelihood. ∎ It follows that c does not grow surer on average by its own doing: under its own forecast, the expected new share equals the moved old one.
2. **Whose law changes when the model looks away?** In *recordings*, during a skip, the model's c lags what the partner knew, so it foretells too large a sign. *Example:* if c falls from 0.95 to 0.80, the error is 0.15·w·Δ, or 0.1 at w = 0.7 and Δ = 1. *Remedy:* a skipped question does not train ω or f, just as it does not train what looks do. In *living* the gap closes. The one who reads him is she, and c^• is what *she* knows. If a look of his was lost to her, he is indeed not yet understood.
3. **What is false if w is wrong.** If he does not in fact shrink what is known, she takes stillness for agreement. Then she really is too sure. Exactness is only as good as ω and f.

### 3.4 What parts it from l, from g, from time, and from a habit

| Rival | What it says | Where it differs |
|---|---|---|
| **l,** loudness | every showing, first or tenth, is larger or smaller | l alone leaves the *ratio* of a later showing to the first, in one stay, at one |
| **g** | how fast he moves | g never enters D |
| **time:** faces simply settle | size falls with the age of the stay | below |
| **a filter that subtracts one's recent average** | size falls with what was *shown* | a sign that was *foreseen*, from the other's look or from other parts, is smaller already the first time |

**Against time. Claim.** Let the first look of a stay happen to come out larger by e than its centre. Then the next centre is smaller by about wΔ²c(1 − c)·e, beyond what κ carries over. *Proof.* The look adds Δe to the log-odds, the share moves by c(1 − c)Δe, and the centre by −wΔ times that. ∎ *Example:* w = 0.5, Δ = 1, c = 0.7: −0.1e. So *a first showing that came out faint is made up for by the next.* Mere settling does not predict this. A habit with a longer memory predicts the opposite sign. It can be asked again at every stay within one person, so it passes the "second time" rule.

**The brief's operation can imitate the average course** by spending places: "just begun" and "settled", with different μ. That costs two of five places for each worn sign. It counts time and not understanding, unless the places also split by what the other knows. ω costs one number per sign and no place.

### 3.5 What acquaintance adds

Two things, both modest:
- **f:** how far *this* person relies on being understood. It is learned from his own later showings against his first ones.
- **A sharper eye.** By the table in §3.2, signs wear further where they are plainer *to the one who reads*. Knowing his resting face and loudness should make them plainer.

**The second does not work in the present operation.** FI4 and CCFI1 showed that she becomes sure of a stranger as fast as of an old friend. So by this form a stranger's sign wears down as fast as a friend's. The difference between "between strangers" and "between us" appears only once her doubt about a stranger is honest (FJ6). *Much of what we call a private shorthand may be plain honest doubt about everyone else.*

### 3.6 Signs that mean something only to them

This design does not give them. ω and f change *how large* a sign is, l adds a size (or a turn) per direction, and *which directions belong to which place* stays shared by everyone. That is form.

**The smallest thing that would** is a shift of the places themselves, for this person: μ_s + B_s in C_s, with B in z, starting at zero. It is written by what a look left unexplained, times the guess a moment later (ψ sees the last 0.8 s, so what *follows* a look can name it). No assignment is added, but 160 running numbers per person are.

- *Would it pay?* Perhaps well. *Example:* an entry that varies between people by 0.14 of the noise width, and a place held for a fifth of a recording, hence about 53 independent looks: ½ ln(1 + 53·0.02) ≈ 0.36 nat for each entry. With places perfectly known that would be up to 58 nat per recording. This is a ceiling, and most of it would be *how this person shows*, not something made between two.
- *Why wait?* It is FI4's fault twenty times over. The opinion names the look, and the look then confirms the opinion. FF5 §3.4 adds that ordinary signs must outweigh private ones, or whole conditions trade names. No recording would show the exchange.
- *"Only to us" can hardly be told from "only to him".* That needs people seen with several partners. In living she sees him only with herself, and need not tell.

So: B goes into reserve, behind the part that never moves.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people in 100 ms windows, each in turn as r. z runs on through a pair's other recordings in an order drawn anew each time. The table starts fresh.

**Objective.** CCFB2's equation in CCFD2's chained form, with nothing added: the negative logarithm of the chance of each next look, given what was shown before. It is asked nearly always in full view. About one question in twenty is a skip, which does not train ω and f.

**Why training would find it.** The slope for ω at zero is the mean of (what the look left unexplained) × (−c_p l ⊙ μ). It differs from zero as soon as a place leans, shows, and is shown differently when known. So it is paid **by the square, from the first step after the places open**, and needs nothing inferred first.

**How much.** Loudness absorbs the average size, so only the *variation* of c along a stay pays: ½w²Δ²·Var(c)·ρ per window. *Example:* w = 0.5, Δ = 1, Var(c) = 0.03 and ρ = 1/9 give about 1 nat per recording for one always-active part. Over 43,000 recordings this is far more than 20 numbers need.
**In one life** it is thin. One such recording fixes a person's w only to about ±0.35, and nine to ±0.12. If people differ by 0.2, f earns about one nat per person over nine recordings, some 1,300 in all, for two learned numbers. It pays, but only just helps her know *him* in the first hours.

**What it pays for beyond a portrait and a slow graded state.** A portrait has one size per person. A slow state could subtract what was recently shown. Neither says that a sign is smaller because it was already *expected*.

**What training would do first.** Three simpler findings may take ω:
1. **Faces settle by themselves after an onset.** Being known rises with time as well, so ω would book part of this. The sign in §3.4 is the only guard I have, and it is small. *A positive ω alone proves nothing about understanding.*
2. **Speaking.** A mouth goes on moving however well it is known that he speaks. That is why ω has a number for each place: one shared number would be taken by the loudest part.
3. **Nothing.** If the partner knows much more than the model sees, above all from words, the model's c is a poor copy of what the partner knows, and ω comes out too near zero.

**A real absence, in one sentence.** Nothing here teaches it. The form lets her table about herself loosen while her acts go unheard, so alone she would show at fuller size, which may well be wrong of people.

**Removal (Principle 5).** *ω at zero:* she takes a friend's stillness as a sign that it is over, and goes on showing at full size what he has long understood. *f at its start:* only his personal degree of this is lost.

## 5. What could no training result ever show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that a sign shrinks for what *this partner* missed, when an onlooker would have caught it | **law,** the old one: he is read as an onlooker would read |
| that signs wear with the mere *number* of uses over months | **law.** Wear here is always wear of what is known now; only f lasts |
| that a worn sign turns into another sign, or into its opposite | **law** (§3.6) |
| that size depends on sureness in a bent way | size: a straight line |
| that a worn sign also gets *quicker* or less precise, as gestures do | **law.** The ninth number could take the same factor |
| that living changes how much *she* shortens for him | the standing rule |

Nothing rewards being understood, showing less, or any response of his. The sign of ω is free. No situation is named.

## 6. How it differs

- **Attention** can compare a new look with all earlier ones, and so imitate the effect. It has no quantity "what can be known of me now" that both *shows* and *hears*, and no claim like §3.3.
- **State-space models** have an output map that depends on the state and at most the input. Here the output of the hidden place depends on *an observer's doubt about that place*. A large gated network could learn it.
- **Memory networks** store pairs of sign and meaning. Nothing is stored here except one number.
- **FF5** gives him a dictionary: l and b, the same at every moment. It is one-sided, because it says how he shows and not that he shows *to someone who already knows something*. The surprises that CCFF1 and CCFF2 set aside are not used here. CCFF1's repair, that carry-over acts on the deviation from C_s, is kept, and C_s now moves with c.
- **FE6** keeps private tellings per kind of look, paid by the fourth power (CCFE2). ω is paid by the square, since it reads something already held.

**Close relatives, plainly**
- *Information theory* has the principle in pure form: with feedback, a sender should send what the receiver is still missing (Schalkwijk and Kailath; Shayevitz and Feder's posterior matching). There the rule is derived as optimal for one message. Here its strength and sign are learned per place, and the "message" is a state that keeps changing.
- *Models of language use* let a speaker weigh what a listener would infer. Hawkins and others explain shortening and partner-specific meanings by a hierarchy of learned meanings, one level per partner. That is nearer to B in §3.6 than to ω.

**What may be new,** and it is one small step: in a trained two-person state, the same table that says how sure the other can be sets how large the sign is. One search for hidden Markov models whose output reads the observer's belief, fitted to people, found nothing close. That is weak evidence.

## 7. Verdict

**Recommended:** ω, 20 numbers, no new symbol in the count. f is cheap, and the first to drop. B waits.

**The main doubt.** In five minutes of recorded faces, "it is known by now" and "it has simply gone on for a while" run almost together. The form can be learned for the second reason and then be *read* as the first. In living this would matter: she would let her sign fade when time has passed, although he has not understood.

**Open.** (a) Whether the faint-first test survives real habits of the face, which push the other way. (b) How fω behaves when m has already closed a part: the size is then small and w unpaid. (c) Whether faces shorten as gestures do. My search found studies of gestures and none of faces. (d) The kinds of small move read a_s, so a worn place also changes their odds. I did not work this out.

## Sources and what was read

**In the repository, in full:** the common instructions, the FJ brief, problem-core-operation.md, Report 160, FI6, FF5, CCFI1, CCFI2, CCFI3. **In part:** brief.md (Goal, Principles, much of the foundations section), CCFF1 (FF5's section and from its §4a on), FE6 (nearly all), FI4 (its opening to §3.1), CCFE2, CCFD2 and CCFG2 (their §2.0), CCFB2 §1.3, seamless-interaction.md (most). CCFF2 and CCFF3 only where they name FF5. **Not read:** everything else, and the other files of this round. A word search found partner-specific conventions in older rounds (CO2, CQ2, CR1), for words and not looks. I did not open those files.

**On the web, only search extracts; no paper was opened, and two attempts were refused:** [Garrod, Fay, Lee, Oberlander and MacLeod 2007](https://eprints.gla.ac.uk/29854); [Hawkins and others, "From partners to populations"](https://arxiv.org/abs/2104.05857); [Savitsky and others 2011](https://www.eurekalert.org/news-releases/582002); [reduction in gesture during repeated references](https://research.tilburguniversity.edu/en/publications/reduction-in-gesture-during-the-production-of-repeated-references/), where the extracts also report one study with no reliable effect on form; [Shayevitz and Feder](https://arxiv.org/pdf/0909.4828). The rule attributed to Schalkwijk and Kailath, and models of speakers who weigh listeners, are from memory.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
