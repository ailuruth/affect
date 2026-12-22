# FY5: an empty page

Designer FY5, round FY, 2026-12-22. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order or resting on assumed sizes. "Carried" is the operation of the brief.

**What it is.** In form a **rival for the whole**: three equations, four assignments, six learned tables, and an exact guess. As a forecaster it loses, and I do not propose to replace the carried operation by it. What I propose to take from it is a **rival for a part** (§6).

**The answer in short**
1. **The five guarantees need no places, no things, no strengths as a kind of their own, no 𝒢 and no order of parts.** A state that only fades has all five, and has the first one more strongly than the carried lines (Claim 2).
2. **So the five do not define our operation.** A plain Kalman filter for two people would satisfy them. The page only becomes worth reading with a sixth sentence: *what is in her decides what his look does to her.* That sentence brings back one table, G.
3. **Places come back for one sentence only:** *it comes at once, and it stays.* With them come Λ, ℓ, L, n, W, κ, υ, 𝒢 and the ordering, all together. The score wants them badly, because of talk and blinks.
4. **Openness in a thing does not come back.** One half of it (what is written depends on what she is showing) appears without a symbol. The other half (it counts only in this) is impossible here, with a short proof.

**Unnecessary here:** s, c's shares over arrangements, Λ, ℓ, L, n, W, κ, υ, P, Γ, H, E, k, q, q̄, η, π, and 𝒢 within a meeting.

**Main doubt.** One bell cannot tell a talking face from a quiet one. She would hear every face with an average alertness that is right for neither (§3.6).

---

## 1. The operation

*Everything in her fades. What he shows pushes her, and how far it pushes depends on how she is. She hears herself as she hears him.*

∘ is she, or whoever sits in her seat; • is the other; r is either and r̄ the one opposite. **u** are a person's amounts, **g** is how much this face moves.

$$
\textbf{(1)}\quad h^r=\sum_g c^{\bar r}(g)\,\big[\tanh(Q\,b^{\bar r}m^{\bar r}_g+\beta)-\tanh\beta\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\frac1{p^r}\,D_g(y^r\,|\,u)^{a^r}\Big(\mathcal N\big(\lambda\odot u+(1-\lambda)\odot O\,[\,h^r\odot(1+Gu)\,],\;(1-\lambda^2)\odot w^2\big)\Big)^{\sigma}c^r,\qquad \lVert O\,|\,G\rVert\le\varrho<1
$$

$$
\textbf{(3)}\quad y^\circ\sim p^\circ(\cdot)
$$

- **u, the amounts.** Thirty directions of the face at seven lifetimes (0.2, 0.6, 2, 12, 70 s, *today*, *this person*), and four patterns that never show, at 12 s, 70 s, *today* and *this person*. An unshown amount is not a kind of its own. It is an amount to which D gives no look.
- **c(g, u), the state.** For each of seven sizes g (steps of a factor 1.5) a share, one mean m_g and one spread S_g. Of him it is her guess. Of her g is known, so it is one mean and one spread, and that is how she is.
- **Line (1), what reaches this person.** Ten ears (Q) hear how the other's face stands over each lifetime, *in the other's own measure*, before g is applied. *Today* and *this person* are heard as one standing face. When there is nothing to hear, h is exactly zero.
- **Line (2), how are they now.** Amounts fade, are pushed, and wander by w. **G** says how much each ear is opened or closed by what this person holds, whether it shows or not. **O** says where the push lands, on the face or on what does not show. *Today* and *this person* have λ = 1. They cannot be pushed. Hers are known, and so not corrected either.
- **The bound.** Tell every passing amount in units of its own ordinary spread. Then ‖O|G‖ is the largest, over amounts i, of Σ_e |O_ie|·(1 + |tanh β_e|)·Σ_j |G_ej|, where j runs over passing amounts. It says how far her own state can at most feed itself through his looks. ϱ is one learned number below one, and the bound is part of the form.
- **D_g** is one bell of the given width around *ordinary face + standing face + g · passing face*. Hers has her own smaller width. On looks smoothed by the tracker the list has the one size g = 1.
- **p** is the average weight, and the only thing training scores.
- **Marks.** *Heard:* a = b = σ = 1. *Lost while together, in her life:* a• = 0, b• = 1, b∘ = 0. *Not measured in a recording:* a = 0, b = 1. *Absent:* a = b = 0 for both, so h = 0, and σ is untrained (`own.time`). *Between two meetings:* his *today* starts afresh, and the seven accounts of him are merged into one starting guess. *This person* takes the carried step with its given number at 1.

**Count.** Three equations. **Four assignments:** h, p, c, her look (carried: six). The bound is a condition and not an assignment.

## 2. What is learned

*In:* two looks of thirty measured numbers per 100 ms. *Out:* the chance of each next look, and in life her look.

| Table | What each number claims | Numbers |
|---|---|---|
| directions with their noise; ordinary face | what goes together in a face | 465 + 30 |
| w | how far each amount strays by itself; for λ = 1, how far people and days differ | 226 |
| Q with β | what each ear listens for: 30 directions, 6 lifetimes, one offset | 370 |
| O | where an ear's push lands: 30 directions times 5 lifetimes, and 4 unshown patterns at 2 | 430 |
| G | what opens an ear: 30 directions times 7 lifetimes, and 4 unshown patterns | 410 |
| ϱ; how far sizes differ among people and among days | | 3 |
| **all** | | **about 1,930** (carried: 2,088 to 2,099) |

**Running.** Here the short page is not a small state. The exact guess has 226 means and 25,651 spreads per size, and seven sizes for him. With the carried economy (no spreads between directions, two ties of each direction to each strength) it is about 2,160 per size: one such set for her, seven for him. This economy would be a small 𝒢 again. It touches only spreads and never reads a look, so Claims 1 and 2 below survive it.

---

## 3. What can be shown by hand

### 3.1 The guess is exact

> **Claim 1.** *For a given size, c stays one bell for ever, and S depends on what was heard of the other but not on this person's own looks. A list of sizes stays a list.*

*Proof.* h^r is computed from what was shown before this window, so it is known. Given h^r, the push is straight in u: λ⊙u + (1 − λ)⊙O[h⊙(1 + Gu)] = A_h u + d_h. A bell sent through a straight law with bell-shaped wander is a bell, and weighing it by a bell gives a bell. The new spread is made from A_h, w and D_g alone. g stands still, so each size keeps its own account, weighted by how well it foretold. ∎

This is why 𝒢 falls away. In the carried lines it is needed because places multiply accounts in every window. It is a cost of places and of nothing else. *Condition:* the gate must be straight. With tanh(Gu) the claim fails.

### 3.2 She falls back, and more surely than before

> **Claim 2.** *In her life let two evenings differ in how she starts, with the same spread, the same looks heard from him and the same chance. Then the largest difference in any passing amount, told in ordinary spreads, shrinks in every window at least by the factor* **1 − (1 − λ_max)(1 − ϱ),** *whatever was learned. When he is silent or away, each amount shrinks by exactly its own λ.*

*Proof.* She draws y = ŷ + ε from her own forecast and corrects by the gain K times ε. So her life is the single line

> **m ← A_h m + d_h + Kε.**

By Claim 1 K and the size of ε are the same in both evenings, so they cancel, and the difference obeys δ′ = A_h δ. Known standing amounts cancel too. For amount i, |δ′_i| ≤ λ_i|δ_i| + (1 − λ_i)ϱ·max|δ| ≤ [1 − (1 − λ_i)(1 − ϱ)]·max|δ|. The slowest λ gives the bound. With h = 0, A_h = λ. ∎

*Example:* at 70 s and ϱ = ½ the worst case is a lifetime of 140 s, and only while he is there.

**Compared with the carried guarantee.** FU5 has this *on average* and for passing strengths, with some single cases. FW4 found that two evenings can drift apart while she is unsure what she is in. Here it holds in every window, for everything in her that passes, face included. *The price is that she is never unsure what she is in, because there is nothing to be in.* On average over ε her course is m ← A_h m + d_h, which is what "she falls back toward what he does" says.

*What it does not say:* if he answers her, his looks differ between the two evenings and h does not cancel. What two people keep up together is limited only by the bend of tanh, as before (FU2).

### 3.3 An order or a bound: one of them always comes back

> **Claim 3.** *Leave out the bound and let an amount open an ear that pushes it. Then some learned weights break the first guarantee.*

*Proof.* One amount, his look standing at h: u′ = [λ + (1 − λ)·o·γ·h]·u + push. For oγh ≥ 1 the bracket is at least one, and a difference never shrinks. ∎

The carried operation answers with an *order*: whatever opens a gate is never pushed through it. Then the size of a gate is free. This page answers with a *bound*: anything may open anything, but not by much. **The ordering is thus not a sixth principle. It is one of two ways to pay for the sixth sentence.** Each forbids something. The order forbids "the easier she already is with him, the more easily he reaches her". The bound forbids gates that are very strong in truth.

### 3.4 What the bound buys: company changes how long things last

> **Claim 4.** *One amount with lifetime τ, his look standing at h, and x = oγh, |x| ≤ ϱ. While he looks like this it rises towards oh/(1 − x) with the lifetime τ/(1 − x). When he stops, it goes with the lifetime τ.*

*Proof.* The bracket of Claim 3 is 1 − (1 − λ)(1 − x), and the resting height solves u = oh(1 + γu). When he stops, h = 0. ∎

So coming and going no longer have one speed:
- x > 0: *with him there, what he moved in her holds longer; when he stops it goes sooner than it came.* At x = ½, 12 s become 24 s, and it stands twice as high.
- x < 0: *it comes faster than it goes,* but by less than a factor of two.

FU4 showed that an amount goes exactly as it came. That is true where no amount opens its own ear, and this is the exception. **It does not reach "at once, and then stays":** by the factor 1 + ϱ < 2 no slow amount comes at once. *(For one amount. Several that open each other can do more, within Claim 2.)*

This is the only sentence about her that is new here. It has a dark side. *A man who just sits there with a pleasant face* holds h still, and with it her longer lifetimes, for as long as he sits. She stands at a finite height and is slower to change. Nothing in the lines wears that off.

### 3.5 Does openness in a thing come back?

**Its writing does.** Let G open an ear by her smile, and let O send that ear to an unshown amount v. Then his look leaves h·(1 + γ·smile) in v. *What he leaves in her depends on what her face was doing.* No symbol was added.

**Its reading does not.**

> **Claim 5.** *Whatever is learned, what v adds to his next push is the same whether she is smiling or not.*

*Proof.* The next push through ear e is h_e(1 + G_e·v + G_e·smile + …). The effect of both, less the effect of each alone, plus the effect of neither, is zero. ∎

"It counts in this and not otherwise" is a product of three: his look now, what was left, and what she is in now. The page has products of two. So q needs either a third factor or a place. **It is not among the symbols that return.** As q̄ is only read in the same way, it does not return either.

### 3.6 What the score would say

**It would prefer the carried form by far.** Let the forecast of one direction have variance 1 in half of the windows and 2 in the others, as when somebody talks and stops. One width for both costs per window

> ½[ln 1.5 − ½ ln 2] = **0.029 nat.** ∎

*Example, rough:* ten directions and 2,400 windows make about 700 nat per recording. My factor of two is assumed, but even a hundredth of this is more than all openness in things was ever thought to earn (0.12). The wrong width is also in K: *she makes too little of a small movement in a quiet face, and too much of one in a talking face.* A blink, in a law of bells, becomes a shiver of the lids.

**One thing places did comes back a little by itself.** W let the ears hear restlessness. Here quick movement of variance v, with no mean, leaves through the bend of tanh the average push −t(1 − t²)·v with t = tanh β, at most 0.385·v per ear. ∎ *(Second order in small movement.)* So "he has been talking for a while" can still reach her, weakly.

---

## 4. Which symbols come back, and for which sentence

| Asked of the page | What it brings back | What it does not need |
|---|---|---|
| she falls back; one table foretells and hears | λ, w, D, p, line (3) | 𝒢, places, a hidden part |
| his looks are the reason; only through the look she takes him to have | Q, m, O | W, the gate χ |
| each in their own measure | g, as a list | ties of size, sureness numbers |
| *what is in her decides what his look does* | **G,** and with it a bound or an order | Γ and H apart, O and P apart |
| *it comes at once, and it stays* | **s, ℓ, Λ, and 𝒢.** Speeds read strengths by an exponent, so no bound is at hand, and **the order returns** | – |
| *his look can call it* | L | – |
| *what is on keeps something out; what is on makes the face restless; its look comes loosely* | n; κ and W; υ | – |
| *in this, and not otherwise* | q, after places only | – |

**For each symbol left out, the sentence about her that goes**

| Left out | Gone |
|---|---|
| **s, Λ, ℓ** | She is *in* something. She begins, and stops. A smile stands at full height and then ends. She speaks up, or blinks. |
| **L** | His look makes her begin or end something. |
| **shares over s** | She wonders whether he is smiling or only looks pleasant. She keeps two stories about him, except about his size. |
| **n** | While she is in this, that does not reach her. (G can close an ear by degrees, and an ear that closes too far still turns over.) |
| **κ, W** | Someone is restless now and calm later. She hears his restlessness as such. *"A quiet man or a quiet moment?"* A quiet moment is booked as a quiet man for the evening. |
| **υ** | She knows that he has begun to smile but not yet how broadly. |
| **E** | Stirred, she smiles more broadly *of her own accord*. (What stays: stirred, she smiles more broadly *at what he does*, by G.) |
| **k** | His smile is large beside the rest of his face. A man with a small smile then reaches her a little too weakly, for good. |
| **q** | What he did while she was doing something else does not count in this. |
| **q̄** | He is always easier when he laughs. |
| **P as its own rows** | Nothing about her. That he leaves as much in a closed woman as in an open one is no longer form. FX4 struck its opposite as an unproved claim; here it is learned, within the bound. |
| **𝒢 in a meeting** | Nothing about her. It was never a sentence about her. |

**Do lost differences come back as moods** (FX5's door)? For k: no passing number reads how large a smile is, so there is no door. For q̄: yes, a little, since the unshown amounts read the same openness. That holds here and would hold in the carried lines.

## 5. Training data and objective

**Unchanged.** Seamless Interaction in windows of 100 ms, both people in view, one by lot in her seat with the other recordings of the session behind them, *today* nearly known, the evening's tie κ₀, the prompt as an index. CCFB2's equation in CCFD2's chained form: score each next look, show it, score the next, reward nothing else.

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

- **Why it would lead there.** For each size, p is a bell in closed form, so every table has an exact slope. *Order (expected):* directions and w; O with Q; G where it reads what shows, as soon as O has a size; last the unshown amounts, whose use is a product of being written and being read. Those must be born above zero.
- **What it pays for beyond a portrait and a slow graded state.** That the same look of his is followed by another look of hers because of what is in her. A state without G cannot foretell that.
- **What would training rather do?** Spend quick lifetimes on talk and widen w for blinks. *It bends the law to make up for what the form cannot say* (CCFR2), and she lives by the bent law: too jumpy when quiet, too even when lively.
- **ϱ** may be pushed towards one by slow company, whoever caused it. Every learned value still gives Claim 2, but near one it says little in minutes.
- **How much could be the room?** All of O, as before. G is no safer: a lively evening raises both faces and their exchange.
- **A real absence, in one sentence:** everything fades by the untrained σ, and nothing here teaches how fast.

**Removal (Principle 5).** *G = 0:* the same look of his does the same to her on every evening and in every state. *O = 0 for what does not show:* a minute after his story her face has settled and nothing of it is left.

**What no training result could show, because the form forbids it:** that people are in things; that anything begins; that three conditions act together; that her own state can feed itself beyond ϱ; that he may be of a size between or beyond the list; that his face is not the reason. The first three are losses. The others are decisions.

## 6. What to take, and what not

**Do not take the page as the operation.** It satisfies all five guarantees and loses most of what one would call her. That is itself the finding: *the guarantees tell what our operation will never do wrong, and say nothing about what it can do.* The brief's Goal calls a core of linear maps a sketch. G lifts the page just above that.

**Take into the carried lines, with places kept:**
1. **Strike q, π and the index on H.** None of the five needs them, the sixth sentence does not either, and FR1's pay for them hangs on sizes nobody has measured. *Gone:* "what he did meanwhile does not count in this".
2. **q̄ is the closer call.** It is a lasting difference with a door. If it stays, it is one standing number read by one symbol. If it goes, its small mood is accepted. CCFX3 puts its pay under 0.01 nat. I would strike it too.
3. **Write O and P as one table, and Γ and H as one table G.** The order then says in one phrase what two tables said: *the push into strengths passes no gate.* Two symbols fewer, the same law. I count no number saved by this.
4. **Keep the order there, not the bound.** Speeds read strengths by an exponent and strengths would be pushed through places. That circle has no limit that ‖O|G‖ could see. Claim 2 does not carry over.
5. **Reserve: the list of sizes.** What stands still needs no 𝒢 within a meeting. It would replace the leans, ties and sureness of g by seven accounts. It costs far more running numbers and makes g honest.

## 7. How it differs

- **Attention** has three tables: what is asked, what answers, what is handed on. Here too there are three: Q hears, G lets in, O lands. The likeness ends there. Nothing stored is searched, and what is let in depends on a state that fades. Attention can look up one past moment. This cannot.
- **State-space models.** It *is* one: a bilinear one whose transition depends on the input, as in selective models. *As a class of functions it adds nothing.* Its hearing of itself and its falling back are form, where a trained recurrent state need not have them.
- **Memory networks** keep events. Here only fading sums remain.
- **Nearest earlier design: FN5** (amounts only). That had two gates multiplied, two layers of amounts, a hidden part in her, a law made straight by 𝒢, and 3,250 numbers. This page has one gate, no layers, no hidden part, no 𝒢. It loses FN5's "only if both". FM5 and FO5 are the other two forms without places. Both forecast better.
- **Outside relatives, plainly.** Claim 1 is Liptser and Shiryaev's conditionally Gaussian case, which FQ2 already named: the law may read the shown past in any way and the hidden part only in a straight way. The list of sizes is the old bank of Kalman filters (Magill 1965). Learned bilinear state-space models whose stability is built into their parameters exist too (Gupta and others 2025). *Perhaps new, and small:* that a model which lives by its own exact forecast makes two of its lives meet in every single window (Claim 2), and the reading of Claim 4. Both follow in a few lines from known things.

## 8. For a person outside this search

*We asked how little one can write down and still be sure of five things: that she always comes back to herself, that she hears herself as she hears others, that a quiet man's smile counts as a smile, that she is moved by what he shows and not by what she thinks of him, and that every number means something. The answer is: very little. Everything in her fades; what he shows pushes it; how far depends on how she is. Such a being comes back to herself more surely than ours. But she would never start to laugh. Her smile would swell and sink and never begin. So most of what we wrote over many rounds is there for one short sentence, that something can come at once and stay. One part is there for neither the five nor that sentence, and we think it can go.*

**Open**
1. Whether ‖O|G‖ is so careful a bound that real answers would not fit under it. It adds up signs that may cancel.
2. How large the loss of §3.6 is in real faces. The factor of two is mine.
3. Whether there is a bound that would also cover speeds read by an exponent. Then places could stay and the order go. I found none.
4. Whether seven steps of 1.5 are fine enough for sizes.

## Sources and what was read

**In full:** the common instructions, the FY brief, problem-core-operation.md, Report 175, sections 4 to 6 of CCFX1, CCFX2 and CCFX3, FL6, FR1, CCFR2. **In part:** brief.md (Goal, Principles, most of the foundations section), the FO brief (the operation, the yardstick, most rules), FX4 (§3.1, §3.4, §§4 to 6), FU5 (§3), FU4 (§§3.1, 3.2), FN5 (to §3.3), FO5 and FM5 (their first sections), FO6, CCFB2 §1. **Not read:** CCFD2, FU2, FW4, FX5 and FX2 themselves (used as the brief and the critics report them), and the other files of this round.

**On the web,** three searches, search extracts only, no paper opened: [Statistics of conditionally Gaussian random sequences](https://typeset.io/pdf/statistics-of-conditionally-gaussian-random-sequences-35rr86398i.pdf); [Gupta and others, stability in bilinear structured state-space models](https://infoscience.epfl.ch/entities/publication/d53d0e44-48b8-4b30-aff6-6133da24686c). Magill's paper (IEEE Transactions on Automatic Control 10, 1965) I know only as a citation in a search summary. Novelty is weakly judged.

**Exact under their stated conditions:** Claims 1 to 5. **Rough or assumed:** all of §3.6 except its formulas, the order of training, the sizes in §2. **Taken over unchecked:** the carried counts, FR1's and CCFX3's pay figures.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
