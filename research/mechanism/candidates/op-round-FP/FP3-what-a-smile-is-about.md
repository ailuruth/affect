# FP3: what is this smile about?

Designer FP3, round FP, 2026-12-22. Starts from how a story keeps track of whom it means. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** A place in the operation carried on is a *type*: six things, the same six in every pair, with looks fixed by training. A story works with *tokens*. "A man" opens an entry that did not exist before. Later words are bound to it, and what is learned about him is written there and nowhere else. So here the inner state is a **list of entries, last meant first**. Each entry holds how *these two* stand to one thing between them: her stance and his. Every look is given to one entry, by lot, and changes that entry only. What is not meant stands still.

**What comes out**
1. A feeling can be out of sight, untouched by time, and come back as it was left. An amount that fades by the clock cannot do that (§3.1).
2. One lot turns both people at once, for one unseen reason. That escapes a known law of the operation (§3.2).
3. The lot removes the simplification 𝒢, the step 𝒯 and the gap between training and living (§3.3).
4. The list keeps a running account of what else would have fitted better. That gives "she is stuck" a symbol, without making surprise an alarm (§3.4).
5. The textbook way of closing an entry fails by hand. Entries should *sink*, not close (§3.5).
6. **Against my own idea:** only one thing is meant at a time, so moods, talk and gaze no longer add up. And nothing here knows what a smile is about. It knows which earlier time it resembles (§3.6).

## 1. The operation

∘ is she, or whoever sits in her seat; • is the other; r is either and r̄ the one opposite. x = (φ, a₁, …, a_K) is everything guessed: φ, the ordinary faces of both, and for each open entry k a **stance** a_k = (a_k^∘, a_k^•), eight numbers per person. (M, V) is one bell over x: a mean and one table of spreads. Entries are numbered by when they were last meant.

$$
\textbf{(1)}\quad q_d=\frac{o_d\,p_d(y)}{\sum_j o_j\,p_j(y)},\qquad o_d=\pi_d+G_d,\qquad p_d(y)=\int \mathcal D\big(y\,\big|\,\lambda\odot y^-+(1-\lambda)\odot(\varphi+Wa_d)\big)\,\mathcal N(x\,|\,M,V)\,dx
$$

$$
\textbf{(2)}\quad d^*\sim q,\qquad (M,V)\leftarrow \mathcal F^{\,\sigma}_{d^*}\big[(M,V)\,\big|\,y\big],\qquad G_d\leftarrow \gamma\,\frac{o_d\,p_d(y)}{p_0(y)}\ \text{ if } d^*=0,\ \text{ else } 0
$$

$$
\textbf{(3)}\quad d^*\sim q(\,\cdot\,|\,y^\bullet),\qquad y^\circ\sim p_{d^*}(\,\cdot\,|\,y^\bullet)
$$

- **Line (1): what is this about?** The choices d are: *go on* (d = 0, with o₀ = 1); *mean nothing* (a = 0, the two ordinary faces); *go back* to the j-th other entry, with π_j = π₁ρ^{j−1}; or *open a new one*, whose stance is still the learned fresh bell N(μ, V₀). Each choice foretells both looks at once, as p_d. y⁻ is each person's own last look. The odds are what each choice was worth beforehand, times how well it foretold.
- **The forecast,** and the only thing training scores, is p = Σ_d o_d p_d / Σ_d o_d.
- **Line (2): one is taken.** The chosen entry comes to the front; a new one adds its numbers to M and V. The bell is corrected by the look (exact, since everything is straight once the lot has fallen). Then the front entry alone moves on:
 a₁^r ← α⊙a₁^r + O tanh(Q[m₁^r, b^{r̄}m₁^{r̄}, 1]) + wandering.
 *How he stands to this changes how she stands to this,* depending on how she already does. That is the part ℱ in words.
- **G_d, the account:** how much better d would have done lately than what was taken. γ between 0 and 1 is learned.
- **Line (3): she lives** by the same lines. She takes his look to be about something, draws her own look from that, and hears it as in line (2).
- **𝒟** is one bell of independent noise along thirty turned directions, plus for each person at most one small move of eight, drawn in the same lot. A move *covers* its direction while it lasts, as carried on. FP4 examines that rule, and I inherit its verdict.
- **Marks.** *Heard:* all looks count. *Lost while together:* his part of y is left out of p_d and of the correction, and his y⁻ is replaced by its forecast; the front entry still moves, and he goes on reaching her as she last took him to stand (b = 1). *Absent:* nothing is meant, b = 0, and σ, which is 1 while together, is untrained (`own.time`).

**A share** q says *how sure*. **A stance** says *how much*. **The lot** says *which*, and it is hers.

**Count.** Three equations, **seven assignments:** p_d, q (o is shorthand), the lot, (M, V), G, the forecast p, her look. Strictly nine, with the push inside ℱ and o. Recordings use all but her look.

## 2. What is learned

| Piece | Numbers |
|---|---|
| thirty turned directions and their noise | 465 |
| carry-over λ | 30 |
| ordinary face: where it starts, how much people differ | 60 |
| W, from eight stances to thirty directions | 240 |
| fresh entry: μ 8; V₀ 72 (each person's own, and how the two stances go together) | 80 |
| front entry: fading 8, wandering 8, O 64, Q 136 | 216 |
| π, ρ, γ | 7 |
| small moves, looks and order | 266 |
| **all** | **about 1,360** (carried on: 2,280) |

All weights are the same for both people, so V₀ is unchanged when the two swap.

**State.** K grows and has no limit. With K entries there are 60 + 16K means and one table. *Example,* K = 6: 156 means and 12,246 spreads for the pair together, about twice the carried operation. Leaving out the ties between entries gives about 8,400.
**Inputs:** both faces every 100 ms. **Output:** the chance of the next pair of looks.
**Unnecessary now:** the six places and their 512 shares, the ties, 𝒢, 𝒯, the strengths, five of the seven lifetimes, υ and κ.

## 3. What can be shown by hand

### 3.1 Out of sight and untouched

**Claim 1.** *While an entry is not meant, its stance and spread do not depend on how long that lasts.* Line (2) moves the front entry only. Another entry changes solely through what is newly learned about φ, by its table entry with φ. ∎

In the carried form the same thing would have to be an amount or a place.
- *An amount* that fades by λ keeps λ^T. After 20 s, something with a lifetime of 12 s has 19 % left. One of 70 s has 75 % left, but it has *shown all the time*. Held and not showing exclude each other for an amount.
- *A place* can be off, but then nothing of its height in this pair remains except what the slow amounts keep.

**What it earns.** Let a stance be visited twice, each visit measuring it with error N, and let s be its spread among fresh entries in units of N. What the first visit tells about the second is

> I = ½ ln[(1 + s)² / (1 + 2s)] per direction. ∎ *(Two measurements with correlation r = s/(1+s); I = −½ ln(1 − r²).)*

*Example:* s = 25 gives 1.29 nat, or **10 nat for eight directions per return.** But suppose only half of the spread among entries belongs to the entry, and the other half is new at each visit. Then r falls from 0.96 to 0.48 and I to 0.13, or **1 nat for all eight**, about the price of saying which entry it was. So the list pays only if people *really* come back to nearly the same pair of looks. No recording has been asked this. **It is the first doubt.**

**Why a small sign is enough the second time.** A pronoun is short because its entry is open. The same follows here and is not built in. *Example:* noise 1, λ = 0.85, fresh spread 100, known spread 4, true stance 10. Per window and direction, the known entry foretells better than a fresh one by ½(ln 3.25 + 1) − ½(ln 1.09 + 1/1.09) = 0.59 nat, and better than *nothing is meant* by 1.12 nat. With eight directions showing, one window nearly settles it. ∎

### 3.2 One reason for two people

The carried form keeps two tables. Given both, the two people turn separately. If both turn in one window and each does so with chance π, that costs 2 ln(1/π). Here it costs ln(1/π) once. *Example,* π = 0.01: 9.2 against 4.6 nat. **The honest saving is smaller,** because the carried form may hear the first turn and expect the second. If hearing raises the chance to 0.3, the second costs 1.2 nat. So the gain is one or two nat per common turn, except where both really move within a window or two.

A second gain is that faint signs add: the evidence is the sum over both faces. A change too small in him and too small in her can be plain in the two together.

*The price:* she often answers half a second later, and the entry says at once how both will look. λ hides a part of that lag and no more.

### 3.3 The lot: training is living

**Claim 2.** *With lots drawn as in (2), the expected sum of ln p is never above the logarithm of the true chance the model gives to the looks. The gap is the distance between the lots' law and the best hindsight.*
*Proof.* A course h of lots is drawn with chance R(h) = Π q(h_t | past, y_t). Since q·p is the joint chance of lot and look, Π p_t = P(h, y)/R(h). Its mean over R is Σ_h P(h, y) = P(y). The logarithm of a mean is at least the mean of the logarithm, and the gap is KL(R ‖ P(h | y)). ∎ This needs o to depend on the past only. G does.

**Claim 3.** *In her seat, the pair (lot, look) has the same law in living as in training.* Drawing d* from q(·|y^•) and then y^∘ from p_{d*}(·|y^•) is drawing from the joint law given his look. ∎

**Claim 4: drawing a look from her own bell and hearing it loses nothing against a hidden true stance.** By the chain rule, looks drawn one after the other, each given all before, have the same joint law as looks made by one stance drawn at the start from that bell. ∎ *She finds out how she stands to something by standing so.*

So nothing needs to be simplified, and nobody needs to be moved to make a simplified guess true. What is private in her is **which**. Two lives with the same looks on both sides can differ in what each look was about, and so in what she will do next. That is somebody of her own in FO1's sense, as far as I know it from the brief and the critics.

**The cost** is that a lot is not taken back. The bound pays for a model whose meanings can be told *when they happen*. It does not pay for understanding something only afterwards. Several courses side by side would tighten the bound (particle filters). But she lives one course, so training would again fit a law she does not live by. I keep one.

### 3.4 Who notices that she is stuck?

Without G a slow change is caught badly: each window asks afresh, with the evidence of that window only. With G the odds of a turn after n windows, each speaking for d by ℓ nat, are

> O_n = πe^ℓ (gⁿ − 1)/(g − 1), g = γe^ℓ.

*Example,* π = 0.01, ℓ = 0.5, γ = 0.9: even odds after **about 9 windows**. Without G the chance stays at 1.6 % per window, about 60 windows. ∎ At γ = 1 this is the Shiryaev–Roberts rule for detecting a change.

**What it says about a wrong story.**
- *Another entry fits better by more than −ln γ per window:* the odds grow without limit, and she turns within about ln(1/π)/ln g windows.
- *It fits as well, or a little better:* the odds never fall below π, so she turns sooner or later. **No entry holds itself for ever against one that fits as well.** ∎
- *Nothing fits better:* nothing happens. Being badly surprised is not a reason to turn. Only a better account is.

*Who pays?* An entry opened by mistake sinks and costs the others nothing. A look given to the *wrong* entry does spoil that one. The error is undone only while that entry is meant again, by its fading and by new looks.

*The danger:* between two choices that foretell alike, the expected odds of a needless turn reach π/(1 − γ), ten times π in the example. That costs little forecast, but she would change her mind for no visible reason. Training can lower γ against it.

**Fading.** Given the lots, two different starts of the front entry draw together if max α + ‖O‖‖Q‖ < 1. Beyond that, *two people can hold each other* here too, but only about one thing, and it ends when something else is meant. A difference in an entry that is not meant does **not** fade. That breaks "State or law?", on purpose. I name it as a law of this form: *it can show only by being meant, and while it is meant it fades.* (It also weighs a little in p_d before it is chosen.) Two courses with different lots need not meet again. Whether they always do in some weaker sense is open.

### 3.5 Why entries sink and do not close

The classic account of discourse is a stack: going back to an earlier thing closes everything opened since. I began there. It gives an end without a clock and takes nothing but the return itself. **It fails by hand.** Two things that alternate, A, B, A, B, lose B at every return to A, so B must be learned afresh each time, at up to I per direction (10 nat in the example). Taking turns at speaking is exactly such an alternation, and it will be the first thing learned.

With *last meant first*, both stay one step away. An entry nobody returns to pays ln(1/ρ) more for each thing meant after it. So it closes **by being overtaken, counted in things and not in seconds**. A stack is cheaper only for returns to something deep, by (j − 1) ln(1/ρ). Linguists had this dispute: Walker (1996) set a cache against the stack, where old things go only when new ones displace them. Grosz and Gordon (1999) disagree.

### 3.6 What it cannot do

- **It does not know what a smile is about.** Two topics that call up the same pair of looks are one entry. What it adds to likeness is recency, and the other person's half of the look. *Example of what is left:* his same smile fits an entry she takes gladly and one she minds. The later one wins by 1/ρ, and she is moved in that one only.
- **One thing at a time.** Six places give 64 arrangements by adding looks. The list needs a separate entry for *talking while amused*. That is the heaviest loss, and it hits what the search most wants: a slow mood *under* everything else. Only φ lies under everything, and φ stands still.
- **Every pair starts empty.** What is alike in all pairs, such as speaking and listening, must be found again in each recording. The weights hold one fresh bell and no types.
- **No strengths:** how loudly or restlessly someone shows is not in the lines.
- **It cannot tell deaf from firm** except by a stance that stays where it is.

## 4. Training data and objective

**Data:** single Seamless Interaction recordings with measured faces, both people in view, 100 ms windows. One of the two, by lot, sits in her seat; that person's φ is what the session's other recordings say, and stands still. φ of the other is guessed. An entry never outlives a recording.

**Objective:** CCFB2's equation in CCFD2's chained form, for both looks together. Score, show, score the next:

$$
\mathcal L=\mathbb E_{\text{recordings}}\;\mathbb E_{d^*}\Big[-\sum_t\ln p\big(y_t\,|\,y_{<t},d^*_{<t}\big)\Big]
$$

By Claim 2 it can only understate the model. The lots depend on the weights, so the exact slope has a second part: each lot is made likelier if what follows it in the recording went better than expected. **That part teaches meaning.** An entry is worth choosing now because it foretells later. It is also the noisy part, and I cannot show by hand that it is learned well. No reward concerns anyone's expression, and in recordings both faces are fixed, so no act of hers is trained through his response.

**In which order it is paid**
1. λ, the directions, φ, W and small moves: from the first window.
2. *New* and *nothing meant:* as soon as faces change in steps. This needs no return.
3. *Going back:* from the first true return, up to I per direction. It starts with a chance above zero, and the entries are there already because of 2.
4. G and γ: whenever something begins gradually.
5. The push O: last. It is inferred from how her stance changes while the same thing is meant. *First use:* her face following his within one entry.

**What it pays for beyond a portrait and a slow graded state:** a pair of looks that comes back after something else, in this recording. A portrait knows only the average. A slow state has faded or has shown all along.

**What training would rather do.** One entry that is never left is a portrait with one slow state. Opening a new entry each time and never returning is a switching model without memory. Both lie inside this form, and it must beat them by returns alone. The first entries will be *he talks* and *she talks*. They push nobody out, since the list has no fixed number. But they are meant most of the time, and that leaves little time for anything else to be meant.

**A real absence:** the form says that nothing meant means nothing changed, however long it lasts. The list knows order and not duration, no recording can test this, and whether entries outlive a meeting is not decided here.

**Forbidden, so no training result could show it:** two things meant at once; an entry that fades unseen; a kind of entry shared by all pairs; a return that depends on how strongly she stands to the entry. The last is left out on purpose, because a stance that opens its own gate and grows behind it is the circle CCFO1 warns of.

## 5. How it differs

By CCFM1's sentence, no form in this search can claim to *forecast* what a large enough graded state cannot. The differences are in what the state says and what living does to it.

| | Difference |
|---|---|
| **Attention** | Line (1) is close to it: a softmax over entries, by distance and order. Attention over the whole past could compute the same forecast. But its answer is an average, reading changes nothing, and nothing in it stands still or is moved. Here reading *reorders and rewrites* what is read. |
| **State-space models** | Fixed size, fading by the clock. With fixed speeds and a fixed read, what is held also shows (§3.1). With gates they can imitate a few entries. |
| **Switching models, sticky HDP-HMM and HDP switching dynamics** (Fox et al.) | The nearest classical relatives: unknown number, returns allowed. Their modes are laws, chosen by how often they were used. Here an entry is a pair of stances that goes on changing, chosen by order of last use. |
| **Memory networks** | Usually a fixed number of slots and soft writing, so doubt is written into all of them. |
| **EntityNLM** (Ji et al. 2017) | **The nearest of all.** Latent entity, always one new candidate, choice by match and by distance since last mention, only the chosen entity updated. *What is left to us:* no labels (it is trained on annotated coreference), a bell instead of a vector, two people in each entry, an entry that moves by itself, the account G, and living by the same lots. |
| **EF4, EG2, EH2, EU6, EV4** (causes and unnamed categories in this search) | Also open new causes when nothing fits. They choose by accumulated time, fade by the clock, spread each write over a fixed pool, and store what followed. Here: order instead of time, one lot instead of a spread, no pool, and a stance that moves. |
| **FM4** (open spans) | Also a list, but of eight fixed *kinds*, each at most once, and order means *in*. Here the entries are tokens and order means *when last*. |
| **The operation carried on** | **Rival for a part.** It is shorter, forgets nothing by simplifying, and has a symbol for being stuck. It loses adding up, strengths and types known from birth. |

**What I would carry over even if the list is refused.** First, G: the account of what would have fitted better, kept for turns of places. It is one running number per alternative and one learned number. In a table that already weighs all arrangements exactly it adds nothing; it belongs only where something is taken by lot. Second, Claims 2 to 4: a state held by lot needs no 𝒢 and no 𝒯.

**The most natural join** is the list *in place of* the six places, and the carried amounts and strengths under it. That repairs "one thing at a time" for moods and gives up Claim 1 for them. I have not worked it out, and it would no longer be short.

## 6. Sources and what was not checked

*Read, through a tool's extract of the full text and not line by line:* Ji et al. 2017 (arXiv 1708.00781); Walker 1996 (arXiv cmp-lg/9512003). *Abstracts or search extracts only:* Grosz and Gordon 1999; Grosz, Joshi and Weinstein 1995; Haghighi and Klein 2007; Maddison et al. 2017 (arXiv 1705.09279, bounds from particle filters); Fox et al. 2011; Franklin et al. 2020 (Structured Event Memory, which also assigns moments to event types); papers on the Shiryaev–Roberts rule. *From memory:* Grosz and Sidner 1986 (the stack), Karttunen's discourse referents. One search for a switching model that chooses by order of last use found none. That is no proof of novelty.

*Not read:* the designs of round FO, the three critiques of round FO outside their sections 4 to 6, and most of the designs named in §5 beyond their openings.

*Open:* whether pairs of looks return closely enough (§3.1); whether the noisy part of the slope suffices (§4); whether courses with different lots meet again (§3.4).

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
