# FD5: the table that the moment writes

Designer FD5, round FD, 2026-12-22. Builds on FC2 (the movement) and FC1 (numbers for the pair), through the joins of CCFC2 and CCFC3.

**The idea.** Each moment writes one small table for each pool, and what she holds is passed through it. Telling and changing are two halves of that one table: *how large its rows are* is what the moment tells, and *how each row is shared out* is what it changes.

**What comes out**
- **Telling and changing are not a convention.** Any two different splits part ways at some held state. The split can be learned only when she already leans (§3.1).
- **Once both people may tell, a new fault appears in living.** Her own act would count as news about *him*, though it only repeats her guess. The repair is a mark that no recording can teach (§3.2).
- **A correction to CCFC2 and FC2.** No table of this kind can exchange two things in one go. An act whose effect turns round needs *places of passage*, and time (§3.3).
- **Keeping and forgetting can both be promised with telling included,** for any cutting of time (§3.4).

**A share here means *how sure*.** The one exception is named in §3.5.

## 1. The operation

For each person r, with r̄ the other. k → i is "from k to i", inside one pool. Right-hand sides use the values from the step before.

$$
\textbf{(1) rates}\quad \Lambda^r[k,i]=\exp\big(L_{ki}\cdot\chi^r\big),\qquad \chi^r=\big(\omega^r,\ \xi^r,\ c^r,\ a^r\odot Q^{\top}[\omega^{\bar r};\xi^{\bar r};c^{\bar r}]\big),\qquad a^r=z^r_{1:8}\,/\,z^r_{9:16}
$$

$$
\textbf{(2) state}\quad c^r\leftarrow\mathrm{norm}\Big(c^r\,e^{\Delta t\,[\,\sigma_{\omega^r}\Lambda^r+\mathrm{diag}(E\,\xi^r+g^r F_{\omega^r}\,\xi^{\bar r})\,]}\Big),\qquad z^r\leftarrow z^r+v\,\Delta t\,\psi\big(\xi^r,\,c^r,\,Q^{\top}[\omega^{\bar r};\xi^{\bar r};c^{\bar r}]\big)
$$

$$
\textbf{(3) read}\quad p\big(Y^r\big)=D\big(c^r,\ \eta^r\big)
$$

The diagonal of Λ makes each of its rows sum to zero. norm rescales each pool to sum 1. **Six assignments:** Λ, χ, a, c, z, read. **Seven** if the diagonal counts, as CCFC3 counts it.

**The marks**

| | ω (one mark per person) | ξ | σ: does change run? |
|---|---|---|---|
| r is seen | *seen* | what r shows | 1 |
| r is hidden | *hidden* | 0 | 1 |
| r is absent | *absent* | 0 | untrained (`own.time`) |

v is 1 only while both are seen. g is 1 in every recording; in living it is 1 for her row and 0 for his (§3.2). When he is away his row is absent, and hers is still *seen*, because she is there to herself. Whether her row then moves is also `own.time`.

**In words.** Her row flows from quantity to quantity, at rates set by what she shows, what she holds, and what he shows and holds. At the same time, what both of them show is weighed in. How strongly he counts goes through eight channels, each scaled by a number that belongs to these two people.

### The two joins compared

| Part | CCFC2 | CCFC3 | Here, and why |
|---|---|---|---|
| Who may tell | both, two tables | both, one table | **Both.** His face has its own table for *she is seen* and *she is hidden*. When both are seen, his laugh after hers adds little, and one table would count it twice |
| When telling acts | after the change | after the change | **At the same time.** This costs nothing, and the promises of §3.4 then hold for any cutting of time |
| The pair's numbers scale | what he shows and holds | a push from what he holds | **What he shows and holds.** In CCFC3's version two pairs could never differ in what an *act* does |
| Mirrored channels | no | yes | **Left out.** A negative number already reverses a channel. The mirror only helps reading |
| Evidence for the pair | one weight for all eight | the same | **One weight per channel.** One weight says that whoever is well known in one respect is well known in all. An untried channel now keeps its starting value. No assignment is added |
| His mark | absent | in χ | **Inside the channels.** A channel can then read a plain constant, so these two can also differ in how long things last with her there |
| Own row in the rates | yes | yes | **Kept, from zero.** It is no longer needed as a makeshift, so if it grows this means more (§3.5) |

## 2. What is learned

- **State.** c: per person four pools of five shares. z: per person sixteen numbers, eight sums and their eight weights.
- **Input.** ξ^r: 32 numbers summing up r's last 0.8 s of face, head and voice. ω: three marks.
- **L:** for each of the 20 ordered pairs in each of the 4 pools, one weight vector over χ (3 marks, 32 features, 20 shares, 8 channels). **Q:** 55 × 8.
- **E:** 20 × 32. **F:** two tables of 20 × 32. Neither has a constant or a mark: *where nothing is seen, nothing is told* (§3.1).
- **ψ:** a small map to sixteen numbers. The last eight are positive weights. Each of the first eight is its weight times a bounded reading, so a stays in a known range for life.
- **D,** the read. **η,** what is already known (§4). All weights are shared by both rows and all pairs (Principle 3). Only c and z belong to anyone.
- **At birth.** L's constants are spread, so stays run from about a second to some minutes. L's other columns are zero, and Q is not. z starts at a learned value, near one per channel. So the average pair is learned at once, and what is special to a pair follows.

## 3. What can be shown by hand

Within a step, write Λ for the rates, τ_k for what is told in favour of k, and p for the shares of one pool. Line (2) is the flow

> p_i′ = Σ_k p_k Λ[k,i] + p_i (τ_i − Σ_k p_k τ_k).  (★)

### 3.1 What keeps telling and changing apart

**Claim.** If two pairs (Λ, τ) and (Λ̃, τ̃) move *every* p alike, then Λ = Λ̃, and τ = τ̃ up to a constant that norm removes.

*Proof.* At certainty about k, the second term of (★) is zero, and p′ is row k of the table. So the rows agree. Then the second terms agree everywhere. Between any two quantities they are p(1 − p)(τ_i − τ_k), so the differences of τ agree. ∎

**In words: change shows where she is sure, telling where she is not.** Telling can never move someone who is certain.

Conversely, *any* table with non-negative entries off its diagonal is exactly one such pair: its row sums tell, the rest changes. So letting both people tell, together with a free diagonal, adds no second device. It completes the table.

**When is this learned?** Take two quantities, and an act that either tells with strength f or raises the one rate that helps the first quantity. Choose that rate, f/2, so that both do the same at the even split. At share p:

> telling moves p by f·p(1 − p), changing by f(1 − p)/2. The gap is f(1 − p)(p − ½).

It is zero at the even split, and so zero at birth. It is largest where she was fairly sure of the *opposite*: at p = 0.1 the act changes her 0.45f or tells 0.09f, a factor of five. So the split comes late, from moments in which an act goes against what is held. Where these are rare, it stays an accident of birth.

**Why silence must tell nothing.** The read is free, so a trained state could be rescaled, c̃ ∝ c·γ, with a read that undoes it. In the new shares every pure change would seem to tell something, by row sums Σ_i Λ[k,i]γ_i/γ_k. But in silence line (2) allows no telling, so these sums must be the same for all k: Λγ = κγ with γ > 0. Since Λ1 = 0 and all rates are positive, Perron's theorem leaves only constant γ. ∎ So the missing constant in E and F fixes the meaning of both words. I show this for rescaling only. A renaming that *mixes* quantities is not excluded.

**What the split does not mean.** It is a split of what can be foretold, not of cause. If something in the room will upset her and he winces first, his wince is learned as a change. η from the same prompt removes part of this.

### 3.2 Whose act is news?

In a recording, his act tells about her because *he saw her*, and the state did not. In living this still holds for her row: from his face she can learn how she is. **It fails for his row.** Her act towards him was drawn from her own state, which already holds her guess about him.

**Claim.** Given her whole state, her act tells nothing about his condition. *Proof.* It is drawn from that state and chance alone, so its probability is the same whatever his condition is. The factor it contributes is the same for every quantity. ∎

**What happens if it is counted anyway.** She thinks at 70% that he is low. A comforting look has probability 0.9 if he is low and 0.3 if not. She draws it with probability 0.72, then hears it as a stranger's evidence, and holds 87.5%. With the other look, 25%. The average is still 0.72 · 0.875 + 0.28 · 0.25 = 0.70. *In general* the average never moves, E[p′] = p, while the spread only grows. So she ends up certain about him, by her own dice.

On her own row the very same arithmetic is right. There is no truth to miss: she *becomes* what she draws (FC2 §5). **On her row this is deciding. On his row it is imagining him.** Hence g. It names no situation, only who made the act. It is **form**: in recordings both people always act on more than the state holds, so nothing there could ever show it. Her act may still *change* him, through L.

This is a known fault in networks of estimators, called data incest. I found no use of it for a being that hears itself.

### 3.3 Acts whose effect turns round with what is held

CCFC2 asks for one act that takes 1 to 2 and 2 to 1.

**Two quantities can never do it.** (★) is then one smooth equation for one number, and two courses under the same input cannot cross. Whoever leaned more towards 1 before leans more towards 1 after, for any string of acts, told or changed.

**Nor can more quantities, directly.** Whatever moves her must forget something:

> det(table over a time T) = exp(−∫ Σ_k R_k dt), R_k the rate of leaving k (no telling).

*Proof.* The determinant of a matrix exponential is the exponential of its trace, and determinants multiply. ∎ The left side is the factor by which the *volume* of her possible states shrinks. If 1 is emptied down to ε, then ∫R₁ ≥ ln(1/ε), so the volume shrinks to ε at most. An exact exchange would keep the volume. So it is out of reach, however long the string of acts. FC2's table (its §3.5) says that an explained change which depends on what was held keeps memory. That holds only in part: 1 → 2 and 3 → 4 keep 1 apart from 3, but lose 1 against 2.

**It can be done through places of passage.** Let the act move 1 → 3 and 2 → 4 quickly, and let 3 → 2 and 4 → 1 run slowly by themselves. *Example:* an act of one second at rate 6, settling at 0.1 per second. The act takes across all but e^{−6}, about 0.2%. At most about a tenth settles while it lasts. Half a minute later 95% has settled. So

> **an act that turns round what is held first unsettles, and then settles on the other side.**

Two conditions and two places of passage use four of five quantities. Nobody has to name them. But such acts can follow each other only as fast as the settling allows, and acts that come faster blur. That is a testable consequence of the form.

**What a slow graded state cannot do.** Let each of its numbers follow y ← αy + u, with α ≥ 0 and u chosen by the input alone. Then each number keeps the order of two pasts for ever. After n turning acts the right answer has changed sides n times. To give it, the state must keep the start *and* count the acts without fading, and its read must turn as often as the string is long. The table needs neither.

**The gentler case needs no passage.** "Opens her when warm, closes her when hurt" can be 1 → 2 and 3 → 4 in one pool. Or it can use two pools: the act raises the rates of opening *and* of closing, and what the other pool holds decides which is larger. Here a slow state with a read that multiplies pools also does well.

### 3.4 What can be promised

**Keeping.** Let B be the largest difference |τ_i − τ_k|, and R̄_k the highest rate of leaving k over all inputs, all states and all values of a allowed. Then

> ln p_k falls by at most ∫ (R̄_k + B(1 − p_k)) dt.

*Proof.* In (★), drop the inflow. The telling term is at least −B(1 − p_k)p_k. ∎ *Telling hardly touches what is nearly certain; only change does.*

**Forgetting.** Compare two pasts p and q under the same table, *with any telling*. Let h be the difference between the largest and the smallest of ln(p_i/q_i). Then

> h′ ≤ −2μh, with μ = min over pairs i ≠ k of √(Λ[k,i]Λ[i,k]).

*Proof.* Put r_i = p_i/q_i. Telling multiplies p_i and q_i alike and cancels, and so does the diagonal. What is left is (ln r_i)′ = Σ_{k≠i} Λ[k,i](q_k/q_i)(r_k/r_i − 1). At the largest, i, every term is ≤ 0; at the smallest, j, every term is ≥ 0. Keep one of each: h′ ≤ −Λ[j,i](q_j/q_i)(1 − e^{−h}) − Λ[i,j](q_i/q_j)(e^{h} − 1). The q's cancel in the product, so the sum is at least twice its square root: h′ ≤ −4√(Λ[j,i]Λ[i,j]) sinh(h/2) ≤ −2μh. ∎

This is the known rate of Atar and Zeitouni for the filter of a hidden Markov chain. It answers CCFC2, whose bound had no telling in it. If one direction is nearly shut, μ is nearly zero and nothing is promised.

**Both hold for any cutting of time,** because telling and changing run together in line (2). The same is true of CCFC3's certificate. In a region where the rivals of a leader j share at most s, telling adds at most B·s(1 − s) to their growth throughout the step. So its test with that room added needs no "short steps".

**Forgetting needs that she does not listen to herself too much.** The proof takes the same table for both pasts. If the rates read the shares, the tables differ. Without telling this can still be bounded. Let δ_P be half the summed difference in pool P, and κ_P = Σ_i min_{k≠i}Λ[k,i]. Let ℓ_PQ be the largest effect of pool Q on the rates of P: max over k of Σ_i Λ[k,i]·(largest minus smallest of L_ki's weights on Q). Then

> δ_P′ ≤ −κ_P δ_P + Σ_Q ℓ_PQ δ_Q.

*Proof.* (p − q)′ = (p − q)Λ + q(Λ − Λ̃). A part of all jumps, of rate κ_P, goes to the same places from everywhere. The second part is at most Σ_k q_k Σ_{i≠k}|Λ − Λ̃|. ∎ If positive weights d exist with Σ_Q ℓ_PQ d_Q < κ_P d_P for every pool, all pasts meet. Here κ and ℓ are taken at their worst. The pools of both rows count.

**So the trained weights say which of three things she is:** one who surely forgets (this test passes), one who surely holds under a given input (CCFC3's certificate passes for two different leaders), or one where the answer is open. The first two exclude each other.

**What cannot be promised:** "never". An exact standstill needs σ = 0.

### 3.5 If she listens to herself after all

FC2 and CCFC2 showed that a best guess never makes itself surer. So L's columns for the same pool should stay near zero. In FB1 they would grow anyway, as a makeshift for the right fading (CCFC2 §1.3). Here the right fading is built in. So if they do grow, a makeshift is a less likely reason, and two others remain: a share has come to mean *how much*, or one small pool stands for many parts that support each other (CCFC1's repair to FC2). The columns stay free, since forbidding them would hide that answer.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, both people every 100 ms, single recordings. Each person in turn takes her place. z comes from the *other* recordings of the same session, and goes on growing in the scored one while both are seen.

**Objective.** CCFB2's, unchanged:

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\big[-\log p\big(Y^{r}_{t,h}\mid \Phi_h(s_t;\,x_{\setminus H})^{r},\ \eta_E\big)\big]
$$

s = (c, z), and x is what both people show. The read is not told h. Mostly one person is hidden, sometimes both. The very next moment is one of the questions, because §3.2's "deciding" needs it. η holds who both people are and what the same prompt does to others.

**Why training would reach each part, in the order I expect**
1. **E and D,** from the ordinary forecast.
2. **F for *hidden*,** from the first questions that hide one person. It is the easiest way to know how she is.
3. **L's constants,** from how sure one may be at different distances. Too low is confidently wrong, too high throws away what is known.
4. **L on the partner's channels.** At even shares, F and L learn the same thing (§3.1). They part only as she leans.
5. **a,** once L on the channels has moved. Two questions, one per direction, so "she is moved more than he" becomes two learned facts about the pair.
6. **Passages,** last, and only if turning acts are common.

**What it pays for beyond others**
- *A portrait:* what he shows while she is hidden moves the forecast. A portrait stands still.
- *A frozen state:* the same.
- *A slow graded state:* two things. Clear leads must fade faster than faint ones (FC2's 2λ sinh y), at any strength of evidence. And strings of turning acts (§3.3). The first is sure but small. The second is large but perhaps rare.

**The simpler solution, plainly.** F may do most of the work: *how he looks now tells how she is now,* smoothed over some seconds. L's channels then stay near zero and a stays at its start. The model would be a good reader of faces that says nothing about how two people *change* each other. *The best defence* is in the question: score her half a minute and more after his last visible act. A sign fades with her own rates, while a change that he brought about starts a new stay. The final answer still belongs to the data. The size of L on the channels, times the spread of a, reads it off.

**These two, or that day?** Most pairs meet in one session only. 195 pairs of actors meet in several, all in acted scenes. Only there can the two be told apart.

**In living,** c and z move and the shared weights do not. His z is learned from him. Hers is not: her acts come from her own law, so on average they hold no surprise, and her numbers wander by chance and settle (CCFC3's S1). A forecast cannot teach her own half. That needs something at stake, which is not part of this round.

**A real absence, in one sentence.** Nothing here teaches it: σ for *absent* and L's columns for that mark are never trained, so whether anything wears off while he is away is the operator's `own.time`, and at zero everything stands exactly as it was.

**Removal (Principle 5).** Set every row of the table alike, so that change no longer depends on what was held: after a string of his acts, she no longer ends where her start would have led. Set a to its start: only what is special to this pair goes. Set g to 1 for his row: she grows certain about him in proportion to what *she* does.

## 5. What could no training result ever show, because this forbids it?

- **That her own act tells her something about him** (g). Form, with a proof, as long as her acts really come from her state.
- **That one person's face is easier to read than another's.** E and F are shared. A pair's difference in *telling* will be booked as a difference in *changing*. Capacity: a second set of pair numbers would free it, and I left it out for length.
- **That she can keep something to herself and lose nothing by it.** What she does not show gets no telling from E and fades at her rates (CCFC3). Low rates can still keep it.
- **That his unseen state tells.** Only what is shown tells. What he holds can only change.
- **A swift exchange with nothing in between** (§3.3). A law of any state that moves in continuous time.
- **Doubt shared between pools:** "all here or all there, I do not know which". FD1 asks this.
- **That late time together counts more than early time.** Forced, since no order was released. So z also stiffens over a life, though now channel by channel.
- **That one evening settles something.** It counts as much as ψ's weight lets it, beside the sum of all others. FD3 asks this.

Free, and fixed in FC2 or in one of the two joins: his behaviour as a sign of her condition, a different sign when she is seen and when she is not, differences between pairs in how long things last, and evidence of a different age for each channel.

## 6. How it differs

- **Attention** weighs stored moments, and is recomputed from them each time. Here nothing is stored. The table is applied to what is held, and what it does depends on the row, not on a match.
- **State-space models.** With L's share columns at zero, the unnormalised state is linear with an input-chosen matrix. So this *is* a positive, normalised state-space model with dense tables of five. The common ones are diagonal with fading, order-keeping numbers, and §3.3 shows what these miss. A dense one can imitate this, but without the split into telling and changing.
- **Memory networks** address slots. The sixteen numbers of z have fixed places and are never looked up.
- **A large enough gated network** can represent all of it. What is gained is that rates, signs and the pair's numbers can be read, and that §3.4 holds from the weights alone.
- **FC2,** the nearest: two assignments more. Added are the pair, telling by both, the marks per person, and telling and changing in one table.
- **The two joins:** as many assignments as CCFC2's and one fewer than CCFC3's (counted alike).

**Close relatives, plainly.** The movement is the filter of an **input-output hidden Markov model** (Bengio and Frasconi), in the continuous-time form of **Wonham's filter**. A table that both tells and changes is **Jaeger's observable operator**, here with non-negative entries. The impossibility and the passages of §3.3 are known in physics: **Wolpert, Kolchinsky and Owen** show that many functions on states cannot be done by such a process, even approximately, unless it has hidden states and hidden time steps. The determinant as a clock is **Goodman's** (1970). Hidden Markov models with random effects on their transitions exist, and so do coupled ones. A search did not find both together with a partner's acts, but I did not search deeply.

**What may be new,** in small steps: reading the split off the table and showing at which moments it can be learned; the mark for whose act is news, with *deciding* against *imagining*; places of passage as what a turning act needs from an inner state; and one evidence weight per channel of a pair.

## 7. Open

1. Do people's acts turn round with what is held often enough to be learned from minutes? If not, this is a good face reader with a well-behaved fade.
2. How often are the recorded people sure of the opposite when an act comes? That decides whether telling and changing part at all.
3. Forgetting with telling *and* with rates that read the shares, together, is not bounded here.
4. If a share comes to mean *how much* (§3.5), telling is no longer evidence, and §3.1 loses its reading though not its algebra. That is FD6's ground.
5. When pools read each other, each keeps only its own doubt. How much false firmness this brings is still unknown (FC2's question).

## Sources and what was read

**In the repository, in full:** the common instructions, the FD brief, problem-core-operation.md, Report 154, FC1, FC2, CCFC2 and CCFC3. **In part:** brief.md (my extract ended within the foundations section), CCFC1 (the middle, from its ruling on FC1, to the end), FB1 (its opening, §2 and the start of §3), CCFB2 (its section on the objective and on FB1), research/seamless-interaction.md (lines on sessions, partners and lengths). **Not read:** FC3 to FC6 except through the critics; the other FD files.

**On the web, no paper in full.** Through a page summary of part of the text: [Baxendale, Chigansky and Liptser, on the Wonham filter](https://ar5iv.labs.arxiv.org/html/math/0205230), which quotes the rate of [Atar and Zeitouni 1997](https://www.numdam.org/item/AIHPB_1997__33_6_697_0). As a summary of the abstract: [Wolpert, Kolchinsky and Owen, "A space-time tradeoff for implementing a function with master equation dynamics"](https://arxiv.org/abs/1708.08494). Search extracts only: [Jaeger on observable operator models](https://www.ai.rug.nl/minds/uploads/oom_neco00.pdf); Goodman 1970, through [Johansen 1973](https://www.math.ku.dk/bibliotek/arkivet/preprints-fra-ims/1973/preprint_1973_-_no_10_johansen__s_ren_-_the_imbedding_problem_for_markov_chains.pdf); [Krishnamurthy and Hoiles on data incest](https://arxiv.org/abs/1501.00994); mixed and coupled hidden Markov models. Bengio and Frasconi: only as FC2 reports them. From memory: Perron's theorem, the determinant of a matrix exponential. Author names of papers seen only as extracts are partly from memory.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
