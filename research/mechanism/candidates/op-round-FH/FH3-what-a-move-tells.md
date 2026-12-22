# FH3: What a move tells about its cause

Designer FH3, round FH, 2026-12-22. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The answer in short**
- **The lines stay as they are.** The table M that says how a hidden part hurries another is already the ear by which the other's moves tell of it. No new part is needed.
- **One number says how much can be read:** the evidence that arrives while the hidden part stays put (§3.2). *Example:* if it turns the odds of the next move by 3, it must outlast about 16 moves of the part that tells. In a recording that is about a minute. Quicker hidden things cannot be read this way by anyone.
- **Not moving tells most when he is invited to move.** His look works as a magnifier for her silence (§3.1).
- **Two kinds of telling.** *Where* someone goes is hard to mistake for a slow person. *How soon* is easy to mistake, for slowness and for words that ξ does not hold (§3.4).
- **She can read that he is torn, from the hesitation.** One hesitation can suggest it. About six are needed to tell it from mere slowness (§3.5). She cannot read later that he *was* torn.
- **A law nobody had listed:** a known reason never makes a move tell less about a hidden one (§3.3). People do discount in this way. One more place per case lifts the law.
- **The main doubt:** if only one part tells, a pool with two versions of its places does the same job. A hidden part earns its place only if at least two others hear it.

## 1. The operation

Unchanged from the brief:

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

**Count:** six assignments (u, Λ, c, z, read, s), five trained. **Added:** nothing. **Removed:** nothing. **Length:** the same.

## 2. What is learned

- **State:** for each person a table of 625 shares, saying *how sure*, and the pair numbers z. For her also one place per part.
- **Inputs:** what both show in 100 ms windows with the "seen" entry, the marks h and σ, the scene η.
- **Outputs:** the chances of the next look, and her next place.
- **Parameters that matter here:** M (for each ordered pair of places in a part, five positive factors for each of seven voices), ℓ (five by five per part), and L (the same for each of eight channels).
- **Marks.** *Seen:* moves are heard through D, so they can tell. *Hidden:* D is 1, no move is heard, and a hidden part fades at its own pace. Only F tells then. F cannot be taken out in favour of M, because the partner answers looks which the model was not given. *Absent:* σ is untrained.

## 3. What can be shown by hand

Let part p show plainly, now at place k. Let q be another part of the same person, which never shows. Write Λ_i(q) for the speed of p from k to i, and R(q) for the sum of these speeds over i.

### 3.1 Staying and going

**Claim 1.** *While p stays, the share of q falls at the speed R(q) minus the average R. When p goes to i, the share of q is multiplied by Λ_i(q) and rescaled.*

*Proof.* In c·e^{ΔtΛ}, the arrangement (k, q) loses R(q) of its share and (i, q) gains Λ_i(q) of it. D then keeps only the arrangements in which p is where it was seen. ∎ Changes of q itself are added by the same line.

Because speeds are products, two things follow at once.

- **A move's evidence does not depend on what else pushed.** The base speed, his look and all known parts stand in every Λ_i(q) alike and cancel. What is left is a ratio of two entries of M.
- **A stay's evidence grows with what else pushed.** If his look multiplies the speeds by f, one second of staying tells as much as f seconds without it.

*Example.* A part would answer at 0.05 per second if q is open and at 0.005 if q is closed. Two seconds of silence shift the log odds by 0.09. If his smile hurries the answer tenfold, the same two seconds shift them by 0.9. A smile left unanswered tells ten times more than an ordinary silence. Nothing in the lines says this about smiles. It holds for whatever L has learned to hurry.

### 3.2 How much can be read

Let q have two places at even odds and change at rate μ either way, so that it stays T = 1/μ on average. Let p move λ times per second, always with two ways out. Let q turn the choice: the first way has chance (1+a)/2 in one case and (1−a)/2 in the other. So the odds differ by a factor R = (1+a)/(1−a) from even. Let m be the *lean*, the share of one place minus the other, and y the average of m².

**Claim 2.** *With ρ = a²·λT/4, at rest: ρ(1−y)² ≤ y ≤ ρ/(1+ρ).*

*Proof.* A move by the first way takes m to (m+a)/(1+am), and by the second to (m−a)/(1−am). The average of m does not change, so m² gains the mean square of the jump: λa²(1−m²)²/(1−a²m²) per second. Changes of q make m fade at 2μ, so m² loses 4μm². At rest these are equal, hence y = ρ·⟨(1−m²)²/(1−a²m²)⟩. The bracket is at most 1−m², which gives the upper bound. It is at least (1−m²)², whose average is at least (1−y)², which gives the lower. ∎

*Three remarks.*
- **The upper bound holds however badly p shows,** because hearing the moves less well can only lower y.
- **Parts that hear the same q add up:** ρ is a sum over all moves of all parts that q hurries. So a hidden part heard by three others is read as well as one that stays three times as long.
- **If q changes the haste and not the way,** the same gain a²λ stands. The denominator is then 1+am in place of 1−a²m², and the bounds are looser.

**ρ = 1 is a fair mark for "readable".** Then y lies between 0.38 and 0.50, and a bet on the likelier place is right between 69 and 85 times in a hundred. It needs λT = 4/a² moves in one stay:

| R, how much q turns the odds | 2 | 3 | 5 | 10 |
|---|---|---|---|---|
| moves of p needed in one stay | 36 | 16 | 9 | 6 |
| stay needed at one move in 5 s (*example*) | 180 s | 80 s | 45 s | 30 s |
| the same with three parts telling | 60 s | 27 s | 15 s | 10 s |

So within one recording she can read what lasts about as long as a mood of the moment. She cannot read a passing thought. **A hidden part that stays for the whole recording** costs the forecast at most ln 2 = 0.69 nat more than being told its place at the start. That is the usual bound for a mixture of two. ∎

### 3.3 Going gives credit, staying shares it out

Let two hidden parts q₁ and q₂ both act on one way of p, with no tie between them so far.

**Claim 3.** *With products, a move leaves them without a tie, and a stay ties them. With sums it is the other way round.*

*Proof.* Going multiplies their shares by M(q₁)·M(q₂), one factor for each. Staying for t multiplies them by e^{−tλM(q₁)M(q₂)}, which does not split. If speeds were sums, staying would give e^{−tA(q₁)}·e^{−tB(q₂)}, which splits, and going would give A(q₁)+B(q₂), which does not. ∎

**What this says about people.** Suppose he laughs right after her joke. In these lines the laugh tells exactly as much about his hidden good mood as a laugh out of nothing would. *A known sufficient reason takes nothing away.* What is taken away comes only through the wait: after a joke a laugh was due sooner, so the short silence before it was worth more.

That is a **law about people by form.** The field calls the missing step *discounting* (Kelley): if one sufficient cause is known, another is less likely. Morris and Larrick argue that how much one should discount depends on how the causes combine.

**It can be lifted without a new line.** Sums live *between ways*, and two places may look alike. *Example.* Let the look open the way to place i at speed 1, and the hidden part the way to place i′ at 0.3 or 0.1. If i and i′ show the same face, "he smiled" now tells by (1+0.3)/(1+0.1) = 1.18, and without her look by 3. ∎ This is discounting, and what he does *next* can still tell i from i′. The price is one place for each such case. Whether training spends it is open.

### 3.4 When it is a mistake

**A pushing thing the model does not see.** The main one is words. ξ holds how something was said, not what. Let words hurry all of p's ways by an unseen factor f.

- *If q acts on the way,* f cancels and nothing is misread. A push towards one way misleads her on average only once it exceeds R itself.
- *If q acts on the haste,* let p leave at λ(1+a) or λ(1−a). The log odds of "hasty" change per second by (true speed)·ln R − 2aλ. ∎ They rise once the true speed exceeds 2aλ/ln R. *Example,* R = 3: that is 0.91λ. So the slow case is taken for the hasty one as soon as words hurry him by **1.8**.

**A slow person.** By the same formula, someone who is hasty just now, but whose whole pace is below **0.61** of the usual, is read as being in the slow case. In one recording the two are not merely hard to part. If q stays put throughout, "slow person" and "ordinary person in a slow condition" give every course of p the same chance. ∎ This is the old question of *unobserved heterogeneity against state*. Three things part them:
1. **Ways.** Pace changes no choice of way.
2. **Breadth.** Pace slows all his parts. A hidden part slows only those that hear it, and by its own amounts.
3. **Return.** A condition ends and a pace does not. That needs a stay well inside the recording, or his numbers from other recordings.

Pace has a home already: his g on the channel of the "seen" entry (FG1). As CCFG3 notes, it then holds only while she is in view.

**Her influence.** What her look does stands in L and is allowed for exactly, *if L is right for him*. If he is moved more by looks than g says, the surplus is first read as a hidden part. After many looks ψ can put it right in g, since only a surplus that comes *with her looks* belongs there.

**What living does with a mistake.** Her own places are moved by what she takes him to hold. So she would treat a man in a hurry as if he were in a certain condition. The repair is not a line. Trained on recordings where words push unseen, M learns smaller factors for haste, because larger ones would be punished. And whoever reads a trained model should split each voice of M into *way* and *haste* and trust the first.

### 3.5 Torn

Take FG4's example. Ordinary speeds are 1, 1 and ½ to places 1, 2 and 3. Pull P opens the way to 1 by e² and closes that to 2 by e⁴. Pull Q does the reverse. The speeds of leaving are 2.50 with no pull, 7.91 with one, 0.77 with both. Neither pull shows. Let each be present with chance 0.1, independently, and let both stand while he waits.

| After he has stayed | 0 | 1 s | 2.5 s | 3 s |
|---|---|---|---|---|
| chance that he is torn | 0.01 | 0.065 | 0.5 | 0.69 |

*(Weights 0.01·e^{−0.77t}, 0.81·e^{−2.5t} and 0.18·e^{−7.91t}.)* The table says more than that. By Claim 3 the wait ties the pulls: *both or neither, hardly one alone.*

**Then he moves.** After 3 s:
- to 3, the third thing: still **0.69**. Its speed is ½ in every case, so the act itself tells nothing. CCFG3 found this without a known wait.
- to 1: the torn share falls to **0.23**. He seems to have been merely slow to start.

So *the hesitation tells, and a plain choice at the end takes most of it back.*

**Torn or just slow?** Something that merely slows all ways to a total of 0.77 gives the same waits. Only the choices part them. Torn, the next is 3 with chance 0.65. Slow, with 0.20. One such move is worth on average 0.65·ln 3.24 + 0.35·ln 0.44 = 0.48 nat. To reach twenty to one takes ln 20 / 0.48, or about **six** hesitations while the same conflict stands.

**Is torn, not was torn.** The table holds where his parts are *now*. While both pulls stand, she knows it. Once one lets go, nothing keeps that he had been torn, unless another of his parts was changed by it. This is form: the operation has no memory of courses, only of what they left.

## 4. Training data and objective

**Data.** Seamless Interaction, both people, single recordings, never joined. Each person takes her seat in turn.

**Objective.** CCFB2's equation in CCFD2's chained form, unchanged. It must be the chained form: a move tells only after it has been shown. Questions that hide the asked person teach nothing here. Nothing rewards finding a cause, and nothing makes her look in order to find out.

**What it pays.** A lean m improves the forecast of the next move by at least a²m²/2 nat, against a reader who stays at even odds.
*Proof.* The chance of the first way is (1+am)/2, and ln 2 − H((1+x)/2) ≥ x²/2. ∎

*Example,* 48 moves of p per recording, lower bounds from Claim 2, one telling part:

| R | stay of q | y at least | nat per recording |
|---|---|---|---|
| 3 | 80 s | 0.38 | 2.3 |
| 3 | 20 s | 0.17 | 1.0 |
| 2 | 80 s | 0.25 | 0.67 |
| 1.2 | 80 s | 0.031 | 0.006 |

By CCFG2's second tool even the last row pays for some ten numbers (about 270 nats in 43,000 recordings), though that count is generous.

**In which order.** For small a the pay goes as a⁴, so a hidden part starts on a flat pass, as CCFG2 says (step 7). The way round is to learn M *where the cause is plain and use it where it is not.* M is one table for both. A part that shows only at times fits best. While it shows, its factors are paid by the square, from birth. When it goes quiet, the same factors read it from the moves of the others. **First use: what the voice shows in speech, read from the face in silence.** A part that never shows has no such start.

**What is left once the last look, the resting face and the scene are used?** How the next move leans because of the last several. The last look shows where he is, not how long he waited or which ways he passed by.

**Simpler solutions, from near to far**
1. **Two versions of a place.** If only one part tells, a pool with two looks in two versions (four places) holds the same chain *exactly*, and q is not needed. ∎ *So one hidden part is paid for as a part of its own only when two or more others hear it.* This is the leader with followers of CCFG2, with a leader who need not show.
2. **A slow trace.** For faint effects the rule of §3.2 is linear: m fades at 2μ and gains ±a at each move. An ordinary fading count of moves does the same. ∎ The table is better only where evidence is strong, where it must saturate, where silence under invitation counts, or where ties matter.
3. **A portrait.** It has the person's average leaning, but not when it turns.

**A real absence, in one sentence.** What moves told him of her, or her of him, fades at the learned pace of each part times σ, and σ is not taught here (`own.time`).

**Removal (Principle 5).** Let own parts read averages again. Forecasts with all parts plain stay the same. But an unanswered look no longer changes what is expected ten seconds later, and a long hesitation says nothing about what comes next.

## 5. What could no training result ever show, because this forbids it?

| Forbidden | Kind |
|---|---|
| a known reason makes a move tell less about a hidden one, within one way | **law;** lifted by a second place that looks the same |
| a hidden part shows *only* in how he answers her looks, and not in how he moves by himself | **law;** look and place multiply. FF6's T would lift it |
| he answers words, and she knows that it was the words | input: ξ does not hold what was said |
| his pace when she is out of view | **law** (CCFG3) |
| something is understood only afterwards ("he was torn then") | form |
| hidden things that change faster than others can tell | not the form but Claim 2: no reader could |

The second row weighs most. "He did not smile back, so something is wrong" can be said here only to the extent that the same thing also makes him smile less unprompted. If one addition is ever wanted for this theme, it is T and not a new device for causes.

## 6. How it differs

- **Attention** can weigh past moves, but it sees no silence unless each empty moment is a token, and it holds no doubt that two causes share.
- **State-space models.** A linear one equals this for faint effects (§4). It cannot make a stay count more *because* something invited a move, unless it is gated by the input.
- **Memory networks** store what happened. Here a non-event counts, and nothing needs to be stored for it.
- **A large gated network** can imitate all of it. It would have to learn the ear apart from the law of motion. Here one table is both.
- **Close relatives, plainly.** Claim 1 is textbook filtering from jumps. Denève's *Bayesian spiking neurons* track the log odds of a hidden two-state cause from spikes in this way, with leak. Partly seen *continuous-time Bayesian networks* (Fan, Xu and Shelton) are the general case. Claim 3 is known in epidemiology, where a common effect ties two causes except when they multiply.
- **Earlier designs.** CCFG2's first tool gave the order w⁴ and climbing. Claim 2 says how far it climbs. FG4 held that a conflict cannot be read back. CCFG3 showed that the wait tells. §3.5 adds the timing, the rival "just slow", and "is, not was".

**On people.** Bavard and others (2024) let observers learn a stranger's social preference from decision times alone. They did so above chance (correlation 0.41 with the truth, against 0.84 from the choices), and seeing times beside choices added nothing. That fits "the way tells more surely than the haste". The task was points on a screen, not faces.

**What may be new,** in small steps: invitation as a magnifier for silence; the bounds of Claim 2; that this form cannot discount within one way, and how one more place lets it; and that a hidden part needs two listeners to be worth having.

## 7. Verdict and open points

**No change to the operation.** Two readings to add for a trained model: ρ for each hidden part, and each voice of M split into way and haste. If ρ is far below one for every part that hardly shows, own ties are idle, and the product of four separate guesses would have been enough.

1. Do people's faces and voices have hidden parts heard by two others, at R of 2 or more, that last a minute? **This is the main doubt.** I know of no figure.
2. Claim 2 assumes two places, even odds, and a p that always has the same two ways. With more places I have only the general rule of Claim 1.
3. The mistakes of §3.4 are average drifts. How often a short run misleads is not worked out.
4. Whether training would spend places on discounting, or on two versions, rather than a part on a common cause.

## Sources

**In the repository, in full:** the common instructions, the FH brief, problem-core-operation.md, Report 158, FG1, FG3, FG4 and the three critiques of round FG. **In part:** brief.md (Goal, Principles, part of the foundations section), CCFB2 (§1), CCFD2 and CCFE2 (§2.0), FG6 (§§1 to 3.2), seamless-interaction.md (first part). **Not read:** FG2 and FG5 except through the critics, CCFD2's remaining sections, all earlier designs, the other files of this round.

**On the web.** Through a page summary of about the first half: [Bavard and others 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11189591/). Only as search extracts or abstracts: [Denève 2008](https://dl.acm.org/doi/abs/10.1162/neco.2008.20.1.91); [Fan, Xu and Shelton 2010](https://jmlr.org/papers/volume11/fan10a/fan10a.pdf); [case-only studies and common effects](https://www.biorxiv.org/content/10.1101/124560v2.full) and [collider bias in studies of survivors](https://journals.plos.org/plosgenetics/article?id=10.1371%2Fjournal.pgen.1010596); Morris and Larrick 1995 (*Psychological Review* 102), through later papers that describe it; [true and spurious duration dependence, Elbers and Ridder 1982](https://www.academia.edu/74290316/True_and_spurious_duration_dependence_The_identifiability_of_the_proportional_hazard_model), title and mentions only. **From memory:** Kelley's principle in detail, the mixture bound, filtering from jumps. One search per topic, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
