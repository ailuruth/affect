# FM1: one question instead of four homes

Designer FM1, round FM, 2026-12-22. New field: tide and sea-level records. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**In short.** His face, his day, his mood and mere wandering become *amounts with different lifetimes*, and one guess is kept over all of them together. The resting face, his file, the limit ρ\*, the evidence counters and the table of 512 are then unnecessary, and three things that needed rules follow by themselves. The price: she no longer *is* anywhere. She has amounts, and what a look does to her cannot depend on two held things *together*. As an account of **him** this is a rival. As an account of **her** it is weaker than the present operation.

## 1. The operation

∘ is she, • is he, r is either, r̄ the one opposite. **u** holds a person's amounts: 16 directions, each at nine lifetimes. **m** is the best guess of u.

$$
\textbf{(1)}\quad K^r(u\,|\,u_-)=\sum_i\pi_i(f^r)\;\mathcal N\big(u;\ d_i\odot[\,\lambda\odot u_-+O\,(f^r\odot(1+\varrho\,u_-))\,],\ Q_i\big),\qquad f^r=\tanh(\theta\,\kappa\, m^{\bar r}+k)
$$

$$
\textbf{(2)}\quad c^r\leftarrow \mathcal G\Big[\ \frac{1}{p^r}\;\mathcal N(y^r;\,Cu,R)^{\,a^r}\int (K^r)^{\sigma}\,c^r\ \Big]
$$

$$
\textbf{(3)}\quad u^\circ\sim (K^\circ)^{\sigma}(\cdot\,|\,u^\circ),\qquad y^\circ\sim\mathcal N(Cu^\circ,R)
$$

**Line (1): what do the amounts do next?** Every amount fades at the pace of its lifetime (λ). Fourteen ears f hear what the other is taken to hold, κm, or a constant k. What an ear hears is multiplied by 1 + ϱu, by what this person holds, and lands through O on amounts of any lifetime. That is the ordinary course. In each window one of a few **kinds** i applies. The first is calm: a small scatter Q. The others are sudden. A kind may throw in something new (Q_i wide at some lifetimes) or let go of what is there (d_i near zero at some lifetimes). Nobody says which kind does what. How likely each is, π, may depend on what is heard.

**Line (2): what is there, and for how long?** Let the guess follow line (1), weigh it by the look that came, and divide by **p**, the forecast of that look. A look shows only the *sum* over lifetimes, Cu = C Σ_j u_j. 𝒢 keeps the mean and the spread. The spread is one full table over all amounts, so it can say "this smile is either brief or a mood; together they make what I see".

**Line (3): she lives.** She knows her own amounts. Her look is their sum.

**Marks.** *Heard:* a = 1, θ = 1, σ = 1. *Lost while together:* a = 0. Brief things in the guess fade and lasting ones stay, so what he is still taken to hold goes on reaching her. That differs from the present rule. *Absent:* a = θ = 0, and σ, the number of steps per window, is untrained (`own.time`).

**Count.** Three equations, **six assignments:** f, K, c (its mean m included), p, her amounts, her look. Recordings use the first four. Nothing is added between meetings. K and 𝒢 are named primitives.

### What the field gives, and where it stops

A tide gauge writes down one number. Waves, a surge, a warm year and a rising sea are all in it, and only their duration tells them apart. A slow swing cannot be told from a rise until the record is longer than the swing, which is why trends are taken from records of some fifty years or more. **Doubt about "how long" is settled by waiting and by nothing else.** Second, a surge depends on the water beneath it: the same wind raises shallow water more. That is the factor 1 + ϱu.

The field breaks at its own centre. The tide proper is known in advance from the moon, by its *period*. Nothing about a face is known that way. What carries over is surge, season and rise.

## 2. What is learned

**Lifetimes.** Seven rungs from 0.2 s to 200 s, each about three times the last; then *today* and *this person*, which stand still within a recording. The rungs are form. How much each direction does at each rung is learned, and an unused rung goes silent. Any wandering that fades without swinging is a sum of such fadings (Bernstein's theorem), so a ladder can approach it. Rhythm (nodding, speech) it cannot say.

**Learned numbers** (*example sizes:* 30 measured numbers, 16 directions, 144 amounts, 14 ears, calm and two sudden kinds):

| | |
|---|---|
| C, from directions to the face, the same at all lifetimes | 480 |
| scatter of a look | 30 |
| calm: a spread for each amount (for the two top rungs: how much people, and days, differ) | 144 |
| two sudden kinds: what stays, what is thrown in, how likely, how that hears f | 606 |
| κ, ϱ, O: each ear has one weighting over directions and one over lifetimes | 1,050 |
| k; the ordinary face | 14 + 16 |
| **all** | **about 2,340** (present: about 2,560) |

**State:** 144 amounts and a symmetric table of 10,440 spreads per person, against 512 shares. The learned part is smaller, the running state larger. **In** come the two faces, **out** goes a forecast of the next look.

Some directions may show nothing (their column of C near zero). They live only through ϱ and κ.

## 3. What holds by hand

### 3.1 The guess is honest, and she lives by the law she was trained with

**Claim 1.** *Apart from 𝒢, line (2) is exact, and the two people's guesses never have to be averaged over each other.*
*Proof.* f^r is computed from m^{r̄}, which is a function of looks already seen. Given those looks, f is a known number. Then, for each kind, u is a linear function of u₋ with Gaussian scatter, so a Gaussian guess goes to a mixture of as many Gaussians as there are kinds, and the look, also linear in u, keeps it so. K^r reads nothing hidden of r̄. So, given the looks, the two people's amounts stay independent if they start so. ∎

Two consequences. *Her life uses the K of the recordings*, with u∘ known. There is no gap between a law trained on guesses and a law lived in places. And *whose law changes when the model looks away?* Nobody's by approximation: K says that people are moved by how they **read** each other. That is a claim about people, fixed by form (§6).

What 𝒢 loses is two separate possibilities. "Either sad or tired" becomes "somewhere on the line between them".

### 3.2 The longer it has stood, the longer it is expected to stand

Something appears in one direction and stands at level L for a time t. Rungs much shorter than t would have fallen by now, so they are ruled out. Rungs much longer look alike so far and share L in proportion to their spreads q_τ. Take q_τ ∝ τ^{−α} on a fine ladder without an upper end, cut sharply at τ = t, and leave out the kind that lets go. The level foretold for a time s later is

> L·α ∫_t^∞ τ^{−α−1}e^{−s/τ}dτ ÷ t^{−α} = **L·α x^{−α}γ(α, x), with x = s/t** ∎

*(put v = s/τ; γ is the incomplete gamma function).* **Only s/t enters.** At α = 1: after one more t, 63 % is still expected; after three, 32 %, whether t was two seconds or two minutes. The sharp cut is a simplification. The true border is c·t, with c depending on how plain the thing is. A chance of letting go multiplies the result by its own even decay.

A part with a speed ℓ expects the same remaining time after a second as after a minute. The present operation can copy two or three lifetimes by spending as many parts on one look. Here every direction has seven at no cost.

*Do people last like this?* Unknown. If not, training puts the spread on one rung, and the claim shrinks to the present one.

### 3.3 Three rules that are no longer needed

**His file.** Doubt P about the person and a² about the day; the rest of what is seen is gone by next time. Of anything that moved the sum, each amount takes its share of the spread. So the person keeps **P/(P + a²)**, FL5's rule. ∎ Here it is line (2) and no extra step, and the same line shares out between mood and day, and between pause and mood.

**How much a look counts.** FL6 showed that a direction which keeps 0.9 per window and may keep only 0.8 makes her 3.8 times too sure. That came from the limit. Without a limit slow wandering has its own rung, and a lasting shift is counted against it. The error is then only what lies between two rungs and in a badly learned q.

**What pushes her: face, day or mood?** FL3 and CCFL3 had to decide by form from which face his look is counted. Here each ear has learned weights over lifetimes. If his permanent brow moves nobody, that weight goes to zero, and if it does move people, training can say so.

*While he simply sits there:* one smile slides slowly from short rungs to long ones, and the forecast hardly changes. A small part goes to "this person", less the better she knows him. Nothing has to be crossed, so a faint mood is not swallowed by his face all at once. *Example,* sad all evening by δ, P = 0.01, a² = 0.04, and as much again on the longest mood rung: once the evening's level is plain, a ninth goes to the person, and eight ninths stay where ears may hear them.

**How strongly he is moved.** The factor 1 + ϱu does the work of g. If the held amount sits on the *person* rung, it is how he is; on *today*, how he is today; on 60 s, a mood. Known by the same line (2), without a gradient step. So "what fills a whole session is no condition" no longer holds, and a home open in him is open in her too: her own *today* gates her reactions.

### 3.4 Everything fades

**Claim 2.** *Let every row a of |O||ϱ| sum to at most (1 − ε)(1 − λ_a), and every d lie between 0 and 1. Two courses of the same person under the same readings, kinds and scatter approach each other.*
*Proof.* The difference e obeys e ← d ⊙ (λ ⊙ e + O(f ⊙ ϱe)), and |f| < 1. In the largest entry, row a gives at most λ_a + (1 − ε)(1 − λ_a) = 1 − ε(1 − λ_a) times the old. ∎

Difference in state, not a second law. The two top rungs (λ = 1) stand still within a meeting, are not pushed, and fade only by the clock between meetings. *Price:* what a single look leaves on a **slow** rung can depend on what she holds only by a fraction 1 − λ_a. A run of looks can add up to more.

### 3.5 What becomes of sudden things

With a calm kind alone, every onset would be believed only gradually and every end mourned for a while. The other kinds repair this. One throw makes the spread wide at several rungs at once: *surprise makes her unsure for a while*, from the line itself. Letting go makes the forecast two-peaked: *still there, or back to what lies beneath.* A smile that ends uncovers the mood unchanged, since the mood is on another rung.

Letting go is not decoration. *Without it, and with f = 0, K is the same when u and u₋ both change sign.* Coming and going would obey one law, and a smile that stops would be expected back as firmly as a smile that starts is expected to stop. ∎

**What a throw costs.** Its size is not known, while a place has a known look. Let Δ be the height in scatter widths, M the number of independent looks in a stay, and the throw's spread V = Δ². The extra price is

> **½ ln(1 + MΔ²) nat for each arrival in each direction.** ∎

*(Learning a level drawn from N(0, V) through M looks costs ½ ln(1 + MV). For one fixed level Δ there is a further term, ½(Δ²/V − 1)·MV/(1 + MV), zero at V = Δ².)* The way back to rest costs nothing of the kind, by letting go.

*Example:* a pose of 2.9 widths held for 30 s gives M ≈ 300·0.2/1.8 = 33, so 2.8 nat. Eight turns are four arrivals, 11 nat of the 66 that CCFL2 leaves such a pose. A mood that comes twice, with M = 100 and Δ = 1, loses 5 of its 56 to 60. These hold if people really return to *exactly* the same level. If their smiles vary in height, the place pays instead.

**Faint things pay the same.** Let x be a hidden course with mean zero and x′ another of the same law, seen as δx through unit scatter. To leading order the score gains

> ½(E e^{δ²x·x′} − 1) ≈ **¼ δ⁴ Σ_{ij} (E x_i x_j)²**. ∎

Only the correlation in time enters. A thing that is on or off with even speeds and an amount that fades have the *same* one, e^{−|t|/τ}. So **as long as one stay does not make itself plain, no training on recordings can tell "she is in one of two places" from "she has an amount that fades".** The difference first appears in third moments, and costs of order δ⁶. A place is earned only where a single stay is plain by itself.

### 3.6 What it cannot do

1. **No "both".** With f given, the expected effect is affine in u: effect(A and B) − effect(A) − effect(B) + effect(neither) = 0. ∎ "His smile reaches her only if she is rested *and* sure of him" cannot be said. The present n and ν say it with one product. Freeing it (a tanh around ϱu) destroys Claim 1.
2. **No either-or in a held state.** Nothing excludes anything, and there is no place she comes back to. She cannot be said to *be* in a mood, only to have some of one.
3. **How loudly he shows.** That is a factor on everything, not an amount, and line (2) cannot learn it. So a quiet man's full smile is heard as a small one. The same holds for how restless he usually is. *Repair:* one number of size per person, moved by ∇ln p as in FL6. That would be the seventh assignment. I leave it out and count it as a loss.
4. **Small moves with an order** (blinks). T's 2 to 4.8 nat per blink are mostly lost. In plain forecasting this may be the largest loss.

## 4. Training data and objective

**Data:** single Seamless Interaction recordings, both people in full view, in windows of 100 ms. One of the two, by lot, sits in her seat. The seated person starts from the guess that line (2) itself reaches on the session's other recordings, for the rungs *today* and *this person*; shorter rungs start at their ordinary spread. No second device is needed, and since those rungs stand still, evidence from several recordings adds without an order. During the asked recording these two rungs stay fixed for the seat. The other person starts from other days. What a role does to people in general is given as known, as in the brief.

**Objective:** CCFB2's equation in CCFD2's chained form, with nothing else rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_j\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**What pays, and in which order.**
1. *C and the quick rungs,* from the first window. No part has to open first.
2. *The slow rungs.* Taken as variances they have a slope at birth. How a level is split between them is paid by every later look.
3. *The sudden kinds,* once the calm spread has become narrow. They must be born unequal.
4. *O,* by the square of what looks do.
5. *ϱ.* A gate on a rung that shows, or on a day known from other recordings, is paid by the square. A gate held by something that shows *nowhere* must be inferred from its own effects and is paid by the fourth power (CCFE2). Little is to be expected there.

**What it pays for beyond a portrait and a slow graded state.** This *is* a slow graded state, with a portrait as its top rung. Beyond both it is paid for one thing only: the same look does something else a minute later because of what is held. Doubt about *how long* is paid too, but a graded state without a table of spreads could imitate that forecast.

**What training would rather do:** give speech, gaze and head tilt most of the 16 directions. This crowds moods out less than in the present form, because a direction used for a head tilt still has free long rungs, and wandering needs no place of its own. But hidden directions compete with everything visible and will be few.

**A real absence, in one sentence:** every lifetime beyond a few minutes, and every fading while the two are apart, is set by the form or by the operator, and no recording teaches it.

**Removal (Principle 5).** *One rung only:* she treats a two-second and a two-minute smile alike once either has begun. *ϱ = 0:* the same look always does the same. *Calm kind only:* her face never changes suddenly, and she keeps expecting for a while what has stopped.

## 5. The three questions, side by side

| | Present operation | FM1 |
|---|---|---|
| **What lasts, and why?** | a part, until it turns. Face, day and file last because each has a rule | an amount, by its lifetime. One rule |
| **What is in doubt?** | which of 512 arrangements; the numbers about him separately, by counters | how much, *and for how long*, in one table. No two separate possibilities |
| **How does he reach her?** | through ways listening to his last 0.8 s and to a guess, multiplied by all that is held | through what he is taken to hold, by lifetime, times one weighted sum of what she holds; also by making sudden things likelier |
| **What would training learn better?** | known poses, conditions of two things, quiet people, blinks | slow wandering, levels that differ from time to time, what his face does as against his mood |

**What becomes unnecessary:** b, h, z, ρ\*, κ per direction, the kinds and T, μ, m, the file rule, the special start for ξ, the 512 shares. **What becomes impossible:** §3.6.

**Where in it is she?** In u∘, known to her. Her nature is the top rung of u∘ and stands still. Her today and her moods are the rungs below, and they decide how far a look gets through. "She is in a different state" means: a different sum. That is less than the present form claims, and by §3.5 recordings could contradict the stronger claim only where single stays are plain.

**Standing objections.** *Two symbols for one thing?* κ's weights over lifetimes and O's both speak of duration: κ says how long a look *of his* counts, O how long it stays *in her*. For slow things the two partly trade off, since her slow rungs also average. *Do its turns pay?* Only arrivals and lettings-go cost, at ln(N/f) + 1 plus the term in §3.5. *State or law?* Claim 2. *Is her own act news about him?* No. It moves his expected amounts through K•, and only his look corrects them.

## 6. What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that a look works only when two held things coincide | **form**, price of Claim 1; the most serious |
| that people are moved by what the other *shows*, unread, or by what the other truly holds | **form**; the reading is the filter's own |
| that his doubt has two separate peaks | **form**, from 𝒢 |
| that people differ in loudness and restlessness | **form**; repair in §3.6 |
| that things swing (rhythm) | **form**; the field's own tide, left out |
| that a held amount makes a sudden change likelier | **form**; π reads only f. The person's own *reading* could be added without breaking Claim 1 |
| that both turn together for one unseen reason | as at present |
| that two men taken for the same, with the same looks, move her differently | as at present |

**Chosen and not learned:** the window, the rungs and their two ends, the number of directions, ears and kinds, ε.

## 7. How it differs

- **Attention** looks back at stored moments and can copy one. Nothing is stored here. Its product of a query and a key has a relative in f ⊙ (1 + ϱu): what he shows against what she holds.
- **State-space models.** Given its gains, the mean m follows a gated linear recursion, as in a selective state-space model. The gains here come from the table of spreads, so how much a look counts depends on what has already been settled. **As a function of the looks this is nothing a large recurrent network could not imitate.** What the form adds is an exact meaning for the doubt and a law for *her* life that is the same as the one trained.
- **Memory networks** store what was. The top rung is the nearest thing: 16 amounts.
- **Closest relatives.** *Körding, Tenenbaum and Shadmehr (2007)* is this idea for the control of movement: one error, many timescales, and a learner that shares it out by its uncertainty. The ladder and the sharing are **not new.** *Markov-switching multifractals (Calvet and Fisher)* build a series from components that differ only in how often they are renewed. *Switching Kalman filters* already sum over kinds and collapse. *Processes that are Gaussian given what was seen* are classical. *KalMamba and Kalman Linear Attention* put Kalman filters inside learned sequence models.
- **What may be new:** the gate that is linear in the hidden and free in the read, so that two people can be kept apart exactly while each is moved by a reading of the other; "how strongly he is moved" as one more amount with a lifetime; and the use of ¼δ⁴ΣK² to say when places can be told from amounts. I did not search for the last in detection theory, where I expect it to be known.
- **Nearest earlier designs:** the ladder of paces (X1's S5, X2's I4), without doubt about duration; and FL5's file.

## 8. Verdict

**A rival for him, not a replacement for her.** On "is this his face, his day, his mood or wandering?" one line does what four rules did, and does it without a border. On what she *is*, it gives up conditions of several things and places she can be in. FM5's graded state should be read beside this one: FM1 is a graded state whose doubt is explicit.

**Can the two be joined?** Not cheaply. Keeping this guess for each of 512 arrangements would need 512 tables. The hopeful direction is few places and many lifetimes: let one of the kinds i *last*. I have not worked that out.

**Main doubt.** Whether the loss of "both" is the loss of the very thing the search is about. If much of what makes a person's state a state is that several things must come together, this operation sorts durations beautifully and says little about feeling.

**Open**
1. How long people's looks last: on one lifetime each, or on many. Section 3.2 hangs on it.
2. How much 𝒢 loses after sudden things of middling size.
3. Whether a throw and a letting-go are found from birth, or whether training stays with a wide calm scatter.
4. Whether 14 ears with separate weightings over direction and lifetime are enough.

## Sources and what was read

**In full:** the common instructions, brief.md, problem-core-operation.md, the FM brief, Report 163, FL6, section 4 of CCFL1. **In part:** sections 4 and 6 of CCFL2 and CCFL3, CCFL2 §2.0, CCFB2 §1.3, CCFD2 §2.0, CCFE2 §2.0, FL5 (lines on a² and the file), FI1 §3.1, the first half of research/seamless-interaction.md. **Word search only:** rounds CB to FL for ladders of lifetimes, change points and Kalman filters. **Not read:** FL1 to FL4, the other files of this round.

**On the web, search extracts only; no paper was opened:** [Körding, Tenenbaum and Shadmehr 2007](https://pmc.ncbi.nlm.nih.gov/articles/PMC2551734); [Calvet and Fisher](https://www.nber.org/papers/w9839.pdf); [Horsburgh and Wilson 2007](https://nora.nerc.ac.uk/id/eprint/2654/) on tide and surge (that low water gives the larger surge is from a later review in the same search, [Frontiers 2025](https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2025.1536339/pdf)); [Douglas](https://ntrs.nasa.gov/citations/19930015740) and [work citing him](https://repository.library.noaa.gov/view/noaa/53866) on the length of records; [KalMamba](https://arxiv.org/abs/2406.15131); [Kalman Linear Attention](https://arxiv.org/abs/2602.10743). From memory, not looked up: switching Kalman filters, processes Gaussian given what was seen, Bernstein's theorem.

**Taken over unchecked:** the 66 and 56 to 60 nat of CCFL2, the 2 to 4.8 nat for blinks, FL6's 3.8.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
