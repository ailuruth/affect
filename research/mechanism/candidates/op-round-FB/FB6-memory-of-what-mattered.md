# FB6: memory of what mattered: the change she underwent is what is written

Designer FB6, round FB, 2026-12-22. Builds on FA4 (immune memory) and FA5 (the reaction network with an energy).

**The idea.** FA4 asked how a bounded memory can keep a rare moment, and answered with a gate on novelty, (1 − recognised)^α. It keeps what is rare, not what matters, as FA4 itself said. Here no gate is used at all. The thing written is the **change in what she holds**, attached to what was present when it happened. A moment that moved nothing writes nothing, because its written value is zero. So "mattered" is not a flag or a weight. It is the size of what is written.

## 1. The operation

Her held state c is FA5's: 8 pools of 5 positive quantities, each pool summing to 1. The new state is a matrix M. clr is the centred log of each pool (log c minus its pool mean). L(m, ξ) is FA5's generator: rates k_ij(ξ) e^{(m_i − m_j)/2} between neighbours. 𝒩(X) = X / max(1, ‖X‖_F) is a projection onto the unit ball.

$$
\textbf{(1) hold}\qquad \bar k_t=e^{-\Delta t_t/\tau}\,\bar k_{t-1}+\big(1-e^{-\Delta t_t/\tau}\big)W\xi_t,\quad r_t=M_{t-1}\bar k_t,\quad c_t=\Big(I+\Delta t_t\,L\big(B\xi_t+G^{\top}G(c_{t-1}-\tfrac15)+\rho\odot r_t,\ \xi_t\big)\Big)^{-1}c_{t-1}
$$

$$
\textbf{(2) write}\qquad M_t=\mathcal N\Big(M_{t-1}+\eta\,a_t\,\big(\operatorname{clr}c_t-\operatorname{clr}c_{t-1}\big)\,\bar k_t^{\top}\Big)
$$

$$
\textbf{(3) read}\qquad \big(\mu_t(\tau'),\sigma^2_t(\tau')\big)=D\Big(\mathrm{VIB}\big[\,c_t;\ r_t;\ \xi_t\,\big],\ o_t,\ \varphi(\tau')\Big)
$$

**Count.** Line (1) holds four assignments (the key trace k̄, the read r, the attraction inside L, the step for c), line (2) one, line (3) one: **six**, seven if FA5's attraction is counted apart from its generator. Against FA5 the additions are the trace, the read and the write: three.

**In words.**
- **Hold.** A short trace k̄ keeps what was present over the last few seconds. The memory says what moments like these did to her before (r). That enters her attraction beside the push from the present and her own pull, with a learned gain ρ of either sign. Then she converts by FA5's step.
- **Write.** What changed in her during the step, in log-proportions, is added under the present trace. Nothing else is written. The total size of the memory is bounded; above the bound everything shrinks by the same factor.
- **Read.** The forecaster sees what she holds, what the memory says, and the last 0.8 s.

## 2. What is learned

- **State:** c, 40 numbers (32 free), as in FA5. M, a 40 × 16 matrix (640 numbers, rank at most 16). k̄, 16 numbers.
- **Inputs:** ξ_t, 64 numbers (32 per person), FA5's learned summary of each person's last 0.8 s, exactly 0 for someone not there. a_t is given, not learned: 1 if he is there (seen or hidden), 0 in a real absence. o_t is given: seen, hidden but there, or absent, with time since the last observation (FA5's κ).
- **Parameters:** the key map W (16 × 64, no constant, so nothing seen gives no key); the trace time τ > 0; the write size η; the gain ρ (40 numbers, **any sign**); and all of FA5 (B, G, the speeds, the read D with its bottleneck).
- **Output:** mean and variance of both people's features at horizons τ′.
- **Gauges, not choices:** the bound of 𝒩 is 1 because only η relative to it matters; η > 0 because only the products ηρ and the read's use of r matter.

## 3. What the form gives, by hand

**A. The memory is the iterated integral of what was present against how she moved.** Below the bound, M_t = M_0 + η Σ_s a_s (Δ clr c_s) k̄_sᵀ, which in continuous time is η∫ k̄ ⊗ d(clr c): the second-level cross term of the path signature of (key, state). Two consequences follow at once.
- *Telescoping.* Over a stretch with a constant trace k̄, the write is exactly η (clr c_end − clr c_start) k̄ᵀ. Whatever she went through in between, only where it left her counts. A moment that moved her and let her go within the same context writes nothing net. Jitter cancels exactly, not just on average. ∎
- *Pace does not count.* Reparametrising time leaves ∫ k̄ ⊗ dc unchanged for a fixed key path. A slow change and a fast change between the same states are written alike. (The trace runs on the clock, so this holds exactly only for changes slower than τ.)

**B. Forgetting runs on later mattering, not on time or routine.** At the bound, ‖M_{t−1}‖ = 1, and a write W = η a Δclr k̄ᵀ gives ‖M + W‖² = 1 + 2⟨M, W⟩ + ‖W‖².
- A write *unrelated* to what is held (⟨M, W⟩ = 0) shrinks old content by (1 + ‖W‖²)^{−1/2} ≥ 1 − ‖W‖²/2: second order.
- A write *along* existing content strengthens that content and shrinks the rest at first order.
- A write *against* existing content (the same kind of moment moving her back) removes it directly and shrinks nothing else.
- An absence (a = 0) and any stretch in which she does not move write nothing and cost nothing.

So a kept trace of something is lost only by later things that changed her, and mostly by later things of the same kind. ∎ This is FA4's result A ("forgetting runs on growth, not on time") moved from input coverage to her change.

**C. The weight of a moment is her susceptibility, not the moment's rarity.** Take one direction v of clr c near a held state, with stiffness a (the rate at which she returns) and steady response χ to a push (χ = b/a; in FA5 near the even split χ = 1/(1 − λ/5) along a pattern of strength λ). A moment with unit key and push p along v lasts T, and the trace is short against T. She starts at rest, rises to z₁ = χ(1 − e^{−aT}) p, then returns as z₁e^{−as} while the trace fades as e^{−s/τ}. The return is written with weight ∫₀^∞ e^{−s/τ}(−a z₁ e^{−as}) ds = −z₁ aτ/(1 + aτ). The net write along v is

> η · χ(1 − e^{−aT}) / (1 + aτ) · p.

- *Deep in a held condition* (a large): weight ≈ ηb/(a²τ) · p. It falls with the **square** of her stiffness.
- *Near a pass* (a → 0): weight → ηbT · p, set by how long the moment lasted.
- *Across a pass,* she does not come back. The write is the whole jump between conditions, of order one, from a push that may be arbitrarily small, since at a saddle-node any excess crosses. ∎

So the same moment, equally surprising and equally rare, is written weakly when she was firmly held and fully when it tipped her. The ratio between those two writes has no upper bound.

**D. When this adds nothing to surprise-gated memory.** Suppose her state were updated linearly in the forecast error with a fixed gain, Δx_t = K e_t (a Kalman filter or a linear state-space model). Then M = ηK Σ_s e_s k̄_sᵀ. That is a memory writing the innovation under its key, followed by a fixed matrix. With an input-chosen gain K(ξ_t) it is a surprise memory with an input gate. **In both cases "mattered" is surprise through a fixed or input-chosen lens, and adds nothing.** ∎ It differs only where the gain depends on *what she holds*. In FA5 the gain is the inverse curvature of the energy at her present state, and by C it varies without bound near a pass. So FB6 earns its place only on top of a multistable state. On a linear state it should be dropped. This is the honest answer to the brief's second question.

**E. One sign decides record, habituation or sensitisation.** Let a kind of moment with unit key and push u along v return n times, with her back at rest in between. Write μ_n = vᵀM k for what the memory holds about it, ρ_v for the gain along v, and w for the factor in C. Below the bound, by C,

> μ_{n+1} = (1 + ηwρ_v) μ_n + ηw u.

- **ρ_v = 0:** μ grows by ηwu each time. It is a record of total impact, until the bound.
- **ρ_v < 0, with 0 < ηw|ρ_v| < 2:** μ → u/|ρ_v| geometrically. The total push u + ρ_v μ goes to **zero**. The moment stops moving her, and so stops being written. If the key later comes without its push, the read pushes her by −u, the other way. That push is written too, and μ decays by the factor (1 − ηw|ρ_v|) per occurrence.
- **ρ_v > 0:** μ grows geometrically. Each return moves her more, and at the bound this content displaces the rest at first order (B).

At ρ_v < 0 the write value is proportional to u − |ρ_v|μ: the push she had *not* already been given. That is a delta rule, a surprise gate, but on **her change** and weighted by her susceptibility. So surprise-gated memory of the state is one region of this form, and pure "mattered" is another. Training chooses between them. ∎ Nothing in the lines names any of these regimes. They are three regions of one learned vector. The correspondence with FA4: its α > 0 (write less what is already covered) is ρ < 0 here, and CCFA3's freed sign α < 0 is ρ > 0.

**F. FA5's guarantees per step survive.** Within a step, r_t does not depend on c_t. It enters the attraction exactly like Bξ, so R2 (every step lowers F, with the read frozen) is unchanged. In an absence, M is fixed (a = 0) and the read fades with the trace. Once the trace has died, the absence is exactly FA5's case, and R3 holds from then on.

**G. What c alone cannot do.** Suppose two kinds of moment moved her in opposite directions, and she then returned to the same held state. c is now identical after both histories, so any operation reading only c answers the next moment of either kind identically. With M, its two keys read opposite pushes. This needs at least two kinds whose keys are not parallel. The effective dimension is the rank of M, up to 16 against c's 32 free numbers. The ablation is: set r to zero, or η = 0, and a returning kind of moment should no longer be met by her earlier change.

## 4. Training data and objective

**Data.** Seamless Interaction, both people, 100 ms windows, **inside single recordings** of three to five minutes. Recordings are not chained into an order, because none was released. a_t = 1 throughout a recording. Hidden stretches (a = 1, nothing seen) are marked as such in o_t.

**Objective.** CCFA2's window forecast, L = E[−log p(Y_{t,h} | Φ_h(s_t), η_id)], beside the ordinary 2–30 s forecast. Here s = (c, M, k̄), Φ_h is the operation's own step over a hidden stretch h, and η_id is who the two people are, learned from another session where one exists. Because this operation reads by cue, the first second of Y's window is shown in a share of cases (CCFA2's repair for FA4), equally for every design. Nothing scores an expression of his. If her forecast later drives her face, its gradient must not reach her acts through his response.

**What it pays for beyond a portrait.** η_id already gives how these two are in general. M can pay only for **what moved her in this recording, by kind of moment**, when such a kind returns and its earlier effect predicts its later one, whether stronger, weaker or reversed (E). A portrait cannot hold that, because it does not depend on what happened earlier in the recording. If no kind of moment returns within a few minutes with a predictable effect, M earns nothing, and that is the true answer.

**Why gradients reach it from birth.** Start with η > 0, so that M is written from the first frames at which c moves (FA5's c moves with input at birth strength 2.5). Then r ≠ 0, the decoder's use of r is paid at first order, and ρ, η and W get first-order gradients. Start ρ small with random signs, so no regime of E is chosen at birth. The path from a write to a later read is multiplied by the shrink factors in B, so what is still held can still be taught.

**What training may prefer instead.**
- **A second way of holding.** If the key has a component k₀ that is constant over a recording (the two people's steady look), A gives M ≈ η(clr c_t − clr c_0)k₀ᵀ. The read then pushes her towards where she has drifted, which adds a strength of about 5ρη|k₀|² to FA5's λ. That is cheaper than learning G, and it turns M into one item. *Repair:* let W read only the deviation of ξ from its own recent mean (one more assignment), or report 5ρη|k₀|² from trained weights as the diagnostic.
- **Rarely returning content.** As with FA4's α, ρ is taught by what returns within minutes and then applied to what returns rarely. That is unavoidable on these data.
- **η → 0** if nothing returns. That is a finding, not a fault.

**What is left to the form for a real absence (one sentence).** Across a real absence M is kept exactly and its read fades with the trace; nothing in these recordings can teach whether what mattered should fade with time apart, so the form says it does not, and whether her c moves meanwhile stays FA5's and the operator's `own.time`.

## 5. What could no training result show, because the form forbids it

- **Nothing seen gives no key** (W has no constant). This forbids empty time itself being a context. It is form, since hidden time is marked in o_t and absence in a_t.
- **No write in a real absence** (a_t). This forbids changes while apart being credited to the parting. These data cannot teach that either way.
- **One shared bound** (the Frobenius ball). This forbids protecting one item while the rest turn over. It is form: her memory has one capacity.
- **Values in log-proportions.** These are the units of attraction, so what is read back as a push reproduces the stored change at rest when χ = 1. The cost is that relative changes of tiny quantities count as much as large ones. A tiny quantity doubling writes as much as a large one doubling. This is a law of weighting, and I see no shorter repair than writing Δc instead and giving up the unit match.
- **One exponential trace.** This forbids crediting a change to moments by any lag shape other than an exponential with one learned time. It is form, and it replaces FA4's fixed five seconds (CCFA3's objection).
- **ρ any sign, τ and η learned.** These are freed.

**Objections to the parents, answered here.**
- FA4's "keeps what is rare, not what matters": replaced by C.
- FA4's "an empty stretch grows a 'nothing' recogniser": no key, no write.
- FA4's "fixed h decides what a consequence is": the learned trace replaces it.
- FA4's fixed sign: freed, as ρ.
- CCFA3's "coverage on the moment and what followed": what followed *in her* is the value.
- FA5's floor and random push: not needed by anything here. If CCFA3's repair lets the speeds reach zero, a frozen pool simply writes nothing.

## 6. How it differs

- **Attention.** Below the bound, r_t = η Σ_s a_s (k̄_sᵀ k̄_t) Δclr c_s: **unnormalised linear attention over past moments whose values are her own changes**. Softmax attention over the full stored past of (ξ, c) can compute anything this can, so this earns its place only where the past must fit a fixed size. What is new is the choice of value and its consequence C.
- **State-space models** (S4, Mamba) write functions of the input, through input-chosen gates. Here the write is the change of a second, nonlinear recurrent state. A two-layer stack, with the second layer fed the first layer's state changes, could do the same. That is not new expressive power. The bias is the point: D shows that on a linear first layer it collapses to surprise.
- **Memory networks** (NTM, DNC), **Titans** (surprise as the gradient of an associative loss, with decay) and **DeltaNet.** All can learn a gate equal to |Δc|. Titans' write strength is surprise about the input; DeltaNet's value is the residual of the input. Here there is no gate and no residual of the input. The delta-rule-like behaviour appears only as the ρ < 0 region of E, and on her state.
- **The closest known rule: differential Hebbian learning** (Kosko 1986; Klopf's drive-reinforcement; Porr and Wörgötter's ISO learning, 2003). There a weight changes by a filtered trace of the input times the *rate of change* of the output. **Line (2) is that rule, in matrix form and with a norm bound.** I do not claim the write as new. New against it: the "output" is a held multistable state, so the write weight is that state's susceptibility (C); the read returns into the same state with a gain of free sign (E); and D states exactly when this adds nothing.
- **FA4.** It writes by the novelty of the *input*; this writes by the change of *her*. Both forget only through later writing (B against FA4's A). FA4 keeps many recognisers with abundance and sharpening; this keeps a rank-16 linear map, with no sharpening and no birth of slots. FA4's α is ρ here, through E.
- **FA5.** The lines are unchanged, with one more input term. FA5 alone keeps a condition but "no single event that did not tip a condition" (its own limit). FB6 keeps, per kind of moment, the events that moved her, tipping or not, weighted by how much they moved her.

**Plainly:** no new expressive power. The contribution is a form in which "mattered" is only the change, with one theorem saying when that differs from surprise (on a multistable state, without bound near a pass) and when it does not (any fixed or input-chosen gain).

## 7. Open

1. Do kinds of moment return within one recording often enough, with predictable effects, to pay for M at all?
2. C and E are linear, single-direction results about one moment at a time. Overlapping keys, and moments that come before she has returned to rest, are not worked out.
3. Whether training uses M as a second way of holding (§4) rather than as a memory of kinds.
4. Whether log-proportion values let tiny quantities dominate what is written.

## Sources

**Checked by web search on 2026-12-22, abstracts and search excerpts only:** Kosko 1986, "Differential Hebbian learning"; Klopf 1986/1988, drive-reinforcement (via Kosko and Porr and Wörgötter); Porr and Wörgötter 2003, ISO learning, and Kolodziejski, Porr and Wörgötter 2008 (comparison with temporal-difference rules); Behrouz, Zhong and Mirrokni, "Titans: learning to memorize at test time", arXiv:2501.00663.

**From memory, not checked:** path signatures (Lyons; Chevyrev and Kormilitzin's primer); DeltaNet and fast weights; NTM and DNC; Rescorla–Wagner; Kalman filtering. I did not search the literature on emotional or synaptic tagging of memory (McGaugh; Frey and Morris), which is the biological motivation nearest this design, nor event segmentation by prediction error. I did not reread EZ2 or the earlier designs beyond the FA files, and did not read research/seamless-interaction.md beyond its account in Report 152 and CCFA2.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
