# FL6: the whole on one page

Designer FL6, round FL, 2026-12-22. Builds on FK1, FK6 and the three critiques of round FK. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

## 1. The operation, on one page

Two people face each other. Ten times a second the operation asks of each: *what do they hold now, and how will they look next?* It does the same for both. **∘** is she, **•** is he, r is either, r̄ the one opposite.

$$
\textbf{(1)}\quad \Lambda^r[s,\hat p s]=e^{\,\ell_{p s_p}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{p s_p}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\frac{1}{p^r}\;c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r},\qquad z^\bullet\leftarrow z^\bullet+\nabla_{z^\bullet}\ln p^\bullet
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

**What a person holds.** Nine things, each on or off: s = (s₁, …, s₉). Nobody names them; training decides what they are. *When all are off, the person's face is at rest.* p̂s is s with thing p turned over. She knows her own s∘. Of anyone seen from outside there is only a guess: **c** gives each of the 512 arrangements its share, and the shares sum to one.

**Line (1): how readily does each thing turn over now?** It has an ordinary speed ℓ. Fourteen channels raise or lower it. Eight carry what the other has just shown (ξ, the last 0.8 s, read by Q). Six carry a constant 1. L says how much this turn listens to each channel. Three things say how much gets through: how strongly this person is moved (g), what else they hold (n), what they take the other to hold (ν).

**Line (2): what is he like now, and what is he like?** Let the guess drift by Λ. Weigh each arrangement by how well it foretold the look y that came. Divide by p so that the shares sum to one. **p is the forecast of that look, and the only thing training scores.** Then his own numbers z (resting face b, loudness l, usual unrest, g) move a little, each towards what would have made his look less surprising.

**Line (3): she lives.** Her own things turn at her own speeds, and her look follows.

**D: how does someone in arrangement s look next?** Three things are behind a look:
- a centre C_s = b + P(l ⊙ a_s), where a_s = Σ_{p on} μ^p ⊙ Π_{q≠p} m^q_{s_q}. Each thing that is on adds its look μ, and the others may muffle it (m);
- one kind of small move, such as a blink;
- a drift.

From one window to the next the kind follows a table T, but with the fixed chance 1 − ρ\*² it is drawn afresh, with odds set by a_s and the person's unrest. Each direction k of the drift keeps the share κ_k ≤ ρ\*. This gives J_s, the chance of two looks in a row, and M_s, the chance of one. **D_s(y | y₋) = J_s(y₋, y)/M_s(y₋).** So *nothing about a look lasts much beyond a second unless one of the nine holds it* (proof: FK1).

**Three cases.** *Heard:* a = 1, σ = 1. *Lost while together,* or not measured: a = 0, and his resting face stands in ξ. Then p = 1, and z stays by itself. *Absent:* a = 0 for both, and σ is untrained (`own.time`).

**In living** only c, s∘ and z^• change. Everything else was learned from recordings and stands still.

*That is all of it.*

**Honest count.** Three equations, **six assignments:** Λ, c, p, z^•, her place, her look. Recordings use the first four. D is a table written in place. Whoever counts its inside adds three (a_s, J_s, M_s) and gets nine. This was so in round FK too. z, as before, bundles each number with its evidence.

## 2. What is learned, counted again

Sizes as in CCFI2: 30 measured numbers, 32 entries in ξ, eight kinds; fourteen channels.

| | FL brief | Here |
|---|---|---|
| ℓ; L; Q | 18; 252; 256 | the same |
| n and ν (one free number for each half and channel; the bare one has none) | 234 | 234 |
| looks μ | 144 | **72** |
| m | 72 | 72 |
| P | 240 | 240 |
| D: kinds 328, T 56, G 900, κ 30 | 1,314 | 1,314 |
| starting shares | 9 | 9 |
| **what every count included** | **about 2,540** | **about 2,470** |
| starts of z: 30 for b, 53 of evidence | 83, never counted | 83 |
| **ψ** | **never counted; about 6,000** | **4** |
| **all** | **about 8,600** | **about 2,550** |

*ψ by hand (example):* it reads two summaries of 32 and eighteen single shares, 82 numbers. It writes 53 values and 53 pieces of evidence. With one middle layer of 32 that is 83·32 + 33·106 = 6,154. A purely linear map is no way out: it needs 8,798 and cannot multiply a look by an expectation. **The largest learned piece of the operation was missing from our counts.** Every one since CCFI2 says "ψ left out".

**State:** 512 shares per person; her nine places; 53 numbers about him with their evidence; the last 0.8 s of looks.

**The step in z.** Each number is a value with its evidence. The derivative, divided by the evidence, moves the value. The evidence grows by w times the derivative squared. w is one learned number for each of the four sorts.

## 3. What was removed, and what cannot be

### 3.1 ψ goes: the forecast already says how he should be corrected

**Claim 1.** *If z^• is right, the average step is zero, for all four sorts of number. This holds although the table's own dependence on z is not followed back.*
*Proof.* Hold the table before this window fixed. Then p(y) = Σ_s c̃(s)D_s(y), with c̃ the drifted table, is a chance over y that sums to one for every z. So the average of ∇ln p over y is Σ_y ∇p(y) = ∇1 = 0. If z is right, y is drawn from this very p. ∎

- *It holds while he simply sits there.* Share that flows between arrangements is already in c̃.
- *It shuts a leak.* CCFD3 showed that a ψ may average "his look × her look" and so book mere likeness as influence. Here likeness that the forecast already contains writes nothing. *It is no proof of cause:* something unseen that strikes both still writes a false g (FI2, in reserve).
- *Resting face, loudness and unrest* no longer read her side directly. For them the derivative is Σ_s c(s)·∇ln D_s, with c after the look. Only g needs both sides. **So the answer to "which inputs of ψ can go?" is: for three sorts her two, for g none.**
- *The seat gets a definition.* "What the other recordings of the session say" now means: the numbers under which those recordings are least surprising, from the learned start. No second device computes them.

**What it costs**

**(a) His g is learned more slowly.** A step sees only what one window reveals of a turn. Let a thing turn with chance q per window, and let its look differ from what was expected by d scatter widths. Seen in one window, a turn yields

> the share q·(e^{d²} − 1) of what it would tell if it were plain at once, at most 1. ∎

*(The derivative is dq·(D₁/D₀ − 1), with mean square dq²(e^{d²} − 1). A plain turn gives dq²/q.)* A smile five widths high enters slowly, d = 0.2·5 = 1. At q = 0.005 the share is **0.9 %.** If what moved him went on for K windows before, the pull towards the right g grows about (1 + K)-fold, since the table already leans that way. The share then grows with the square, at K = 8 to most of it (rough).
So short pushes teach almost nothing about how strongly he is moved, and lasting ones teach well. *Example:* a channel earns e nat per recording, and people's g spreads by 0.3. Leaving g at 0 instead of 1 costs e, so the evidence is about 2e. One then needs 1/(2e·0.09·share) recordings: at e = 50 and 0.9 %, thirteen, about an hour together. At e = 5 it is nine hours. *That is slow for an evening and quick for a year.* In training the seat is not affected, since its numbers are fitted over whole recordings.
*To have it at once,* the table's derivative with respect to g would have to be carried along. That is a seventh assignment and 14 · 512 running numbers. I do not take it.

**(b) A faint mood is sooner taken for his face.** Face and table race for the same shift δ. The face rests on N = 25 looks, the mood starts at a share of 0.2. After m looks the table has gathered δ²(25·ln(1 + m/25) − m/2), at most 4.8δ². An honest weighing would reach 12.5δ². So the mood wins from δ ≈ 0.54 on instead of 0.33 (rough). ∎ ψ has no way to be sure of this either: it is not told how well he is known. In her nothing changes, since her face is not written.

**(c) One sort no longer tells about another.** A ψ could learn that loud people are also restless. Here each number starts alone.

**Is this "derived" instead of learned?** The rule of 2026-12-21 is against behavioural laws made by hand. This line says nothing about people. Whatever it does comes from the trained Λ and D.

### 3.2 "Off shows nothing": 72 numbers go, and the resting face gets a meaning

**Claim 2.** *Today the score hardly settles what b is.* Take a half whose look in one direction nobody muffles. Add ε to both its places there and take P(l ⊙ ε) out of b. D is the same for every arrangement. ∎ Only the learned start of b, and that l differs between people, speak against it. Yet b stands in ξ whenever he is lost. So what she feels when he drops out of view was fixed by almost nothing. With μ = 0 at *off*, b is the face at which nothing is held.

**Claim 3: the price.** *Two halves, one direction, looks measured from rest: A with the first on, B with the second, C with both. Everything can be said except this: A and B on one side of rest and C on the other.*
*Proof.* C = μ¹m²(on) + μ²m¹(on), A = μ¹m²(off), B = μ²m¹(off), every m between 0 and 1, the larger of each two being 1.
- *A, B ≥ 0.* If C ≤ A + B, let both m(off) be 1 and choose C = αA + βB. If C is larger, let both m(on) be 1 and choose μ¹ ≥ A, μ² ≥ B with sum C. C < 0 would need a negative μ, which contradicts A or B unless one of them is 0.
- *A > 0 > B.* If B ≤ C ≤ A, as before. If C > A, let μ¹ = C, m²(off) = A/C, m²(on) = 1, m¹(on) = 0. C < B is the mirror image. ∎

FK6's limit stays: an m below one also muffles third halves in that direction. What is lost is small: *two things that each raise a brow and together lower it below rest.* A third half can still say it.

### 3.3 Asked, and kept

| Piece | What goes with it | Verdict |
|---|---|---|
| **T** (56 numbers) | Order among small moves. 2 nat per blink if they have no direction (CCFK3), 4.8 for each step if there is only "again or afresh" (CCFK1) | **keep**; the best-paid numbers here |
| **κ for each direction** (464 with the freer G) | See §3.4. One κ costs up to 0.05 nat per direction and window, and *it falsifies how sure she is* | **keep.** Middle way: two paces, 238 fewer |
| **L** beside n and ν | n and ν only let through or hold back. *Which* thing turns, which way and how strongly stands in L alone | **keep** |
| **shared channels:** give each half one ear for looks and one quiet ear | The channel index goes. By count 666 instead of 760. But one half could no longer be shut out by one thing *and* held by another, for both conditions would sit on one ear | not worth it for 94 numbers |
| **l** beside m | Let D expect loudness 1 where he has λ. His smile then counts as (λ − ½)Δ² nat for "smiling". ∎ *Whoever shows less than half is heard as not smiling.* m cannot replace this without spending a half on a lifelong trait | **keep** for him. In her it is a constant |
| **c∘**, the table about herself | In recordings it is what is trained. In living it says how she looks to him, since he cannot see her place. Only his speeds read it | **keep.** Without it the lines get *longer*, because one person would need an exception |
| **the bare channel** (18, and one number per person) | A home for "he is quicker than others". Without it this goes into n: FK2's example then teaches a tie that exists in nobody (0.025 against 0.012) | **keep;** cheapest guard of the ties. It holds *one* pattern of liveliness only |
| **ℓ**, folded into the bare channel as e^{gℓ} | People would have to differ most in what they do most rarely | keep |
| **a** in z's part of line (2) | nothing: without a heard look p = 1 and its derivative is 0 | **gone** |

*What I learned from this:* an exception costs a reader more than a number. The symmetry between the two people is the cheapest thing in the operation.

### 3.4 What I understand least: how sure she is

ρ\* was chosen to say *what must be held.* **It also decides how much each look counts,** and no file has said so.

**Claim 4.** *A direction really keeps κ per window, and D takes it to keep κ′, with its scatter fitted. Then evidence for a lasting shift there is counted*

> **F = (1 − κ′)²(1 + κ) / ((1 − 2κκ′ + κ′²)(1 − κ))**

*times.*
*Proof.* Let the spread be 1 and the shift d. D's surprise y − κ′y₋ has variance v = 1 − 2κκ′ + κ′² and moves by (1 − κ′)d. So the log odds grow on average by (1 − κ′)²d²/2v per window. Honestly it is (1 − κ)²d²/(2(1 − κ²)) = (1 − κ)d²/(2(1 + κ)). Divide. ∎ (F = 1 at κ′ = κ.)

| truth keeps | falls to a tenth in | counted, κ′ = 0.8 |
|---|---|---|
| 0.8 | 1 s | 1 |
| 0.9 | 2.2 s | **3.8** times |
| 0.95 | 4.5 s | **13** times |
| 0.98 | 11 s | **55** times |

*Example:* a head wanders with 0.9, and a mood shows partly in the same direction. She holds the mood at 20 : 1 where 2.2 : 1 is honest. This is the other side of the rule that nothing lasts unheld: *what lasts a little too long is taken for something held, and too surely.* If one κ of 0.6 served all directions, a slow one (0.8) would count 3.6 times and a quick one (0.3) 0.3 times. That is why κ stays split.

*Would training mend it?* Hardly. A scatter wide enough for honest odds costs ½(ln F + 1/F − 1) = 0.30 nat per window and direction at F = 3.8. A half that takes a step out of the wandering helps, and there are only nine. Her *own* life is not touched, since she knows her place, but through ν she acts on what she is too sure of about him. *What I cannot say* is how much real faces wander between one and ten seconds. The same wandering also makes b look firmer than it is. There w can temper it, on average.
*A repair without a rule:* read c with this in mind, and do not take ρ\* smaller than one must. At κ′ = 0.87 the factor for 0.9 is 1.7.

## 4. Training data and objective

**Data:** single Seamless Interaction recordings, both people in full view, in windows of 100 ms. One of the two, by lot, sits in her seat, with all numbers given by the session's other recordings. If there are none, nobody sits, and that recording does not teach speeds. The other starts from his other days.

**Objective,** CCFB2's equation in CCFD2's chained form, with nothing rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(c,z)^r,\ \eta_E\big)\Big]
$$

η_E is what the prompt or role does to people in general. It is given in training and is no part of the operation. The same holds for the starting shares, except that she and her picture of him must begin somewhere, once.

**Why training would lead there.** D is paid from the first window; then halves that show, by the square; then what looks do; then n, ν and m, first on halves that show. Removing ψ helps this order: there is no network that must first learn to read people before their numbers mean anything. The starts and w are paid from the first recording, whenever the partner is loud or quiet. *What training would rather do:* start the evidence for g so high that a whole recording hardly moves it. That would show in the learned start and can be read there.

**What it pays for beyond a portrait and a slow graded state:** the same look does something else a minute later because of what is held. This is unchanged by my cuts.

**Removal (Principle 5).** *Hold z^• at its start:* he stays a stranger, and a quiet man's smiles are heard as none. *Let "off" show something:* the forecast stays, but losing sight of him moves her by an arbitrary face.

**A real absence, in one sentence:** his numbers wait, her halves and her guess about him run on, and nothing here teaches how fast.

## 5. What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that a better way to read a person exists than following the forecast | **form.** The price of removing ψ, §3.1 (b) and (c) |
| that *off* has a look of its own | **naming,** except for Claim 3's one case, which is size |
| that slow wandering is just wandering | **form,** from ρ\*; §3.4 |
| that his numbers forget | as before, in reserve |
| that two men taken for the same, with the same looks, move her differently | law, as before |

**Chosen by us and not learned:** the window, the 0.8 s of ξ, ρ\*, the floor of the scatter, and the sizes (nine things, eight and six channels, eight directions, eight kinds).

## 6. How it differs

- **Attention** looks back at stored moments. Here nothing is stored but a guess, a place and sums. It can copy what this cannot. It has no share for each arrangement, and nothing in it stays until something turns it.
- **State-space models** hold amounts that fade. A gated one can imitate a half, without an honest doubt.
- **Memory networks** store what was. z^• is the nearest thing, 53 numbers that correct themselves.
- **Nearest earlier design:** the FL brief's own. This says the same about people, less Claim 3's case, and reads him by a fixed rule.

**Close relatives, plainly.** The step in z is not new. *Score-driven models* (Creal, Koopman and Lucas) move a number by the derivative of the log forecast. *Recursive maximum likelihood* for hidden Markov models (LeGland and Mevel) does it with the table's derivative carried along, which is my refused seventh assignment. *Learning at test time* (Sun and others 2024) also lets a state move by a gradient step while it is used. There the loss is a separate task; here it is the forecast itself. Possibly new, after three searches: the share q(e^{d²} − 1), Claim 3, and F as the price of limiting a carry-over. F is simple enough to be known in the study of serially dependent data.

## 7. Verdict

**Take:** ∇ln p in place of ψ (the line gets shorter, about 6,000 uncounted numbers go), and "off shows nothing" (72 go). **Keep** everything else that was asked about. I found no third cut that did not cost more than it saved. The operation is close to its smallest form.

**Main doubt.** Whether following the forecast reads him well enough on a first evening. How strongly he is moved comes slowly, and a faint mood is taken for his face.

**Open**
1. How far his g really lags. The factor (1 + K)² is rough. That the step also pulls the *right way* I can show only where a push does not change its sign within the second a turn takes to show.
2. How much faces wander between one and ten seconds, on which F hangs.
3. b and l explain the same look. Their evidence should be kept together (FG6). I have not worked out how the step does this for many directions.

## Sources and what was read

**In full:** the common instructions, problem-core-operation.md, the FL brief, Report 162, FK1, FK6, the three critiques of round FK. **In part:** brief.md (Goal, Principles, the start of the foundations section), FK2 (to §6), FK5 (§§3.1 to 3.4), CCFB2 §1.3, CCFD2 §2.0, FF5 §3.5, single lines on ψ in rounds FB to FJ. **Not read:** FK3 and FK4 themselves, all other earlier files, the other files of this round.

**On the web, search extracts only; no paper was opened:** [Creal, Koopman and Lucas](https://repub.eur.nl/pub/34950); [recursive maximum likelihood in hidden Markov models](https://typeset.io/pdf/recursive-estimation-in-hidden-markov-models-21gc4pgzm8.pdf); [Sun and others 2024](https://arxiv.org/abs/2407.04620).

**Taken over unchecked:** FK1's proof of the limit (checked by CCFK1 and CCFK2), the 0.025 and 0.012 of FK2, the 2 and 4.8 nat for blinks.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
