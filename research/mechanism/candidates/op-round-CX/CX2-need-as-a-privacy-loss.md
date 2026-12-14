# CX2: Need as a privacy loss. Every route by which a deficit reaches what she does is an exponential tilt of a need-free law. A tilt's privacy loss is computed exactly from the log-partition the tilt already computes. The losses add over routes, ticks and Claude calls, with the world as an adaptive analyst. Everything downstream of a draw is post-processing and costs nothing more. What is left are the hidden marks need writes into her beliefs, and those are carried as shifts in each block's own information metric, which shared evidence and forgetting shrink.

- **The secret** is one bit per need: whether need k's routes run in her or not. Two lives are compared: hers, and the never-needy self run on the same world kernel and the same innate program.
- **The per-tick loss** of a tilt with natural parameter η over a base law with log-partition A is D_α = [A(αη) − αA(η)]/(α − 1). It is exactly 0 at η = 0, and η = 0 whenever the deficit is 0. This is IS-9 as a privacy statement, per tick and per path of the past.
- **The ledger** Λ_T(α) = Σ_t ρ_t(α) bounds the Rényi divergence between her whole emitted life and the never-needy life, and so between the laws of any reader of that record at any time. This holds under either reading of her voiced words, through closed loops with the world, and under kernels that change from tick to tick.
- **The realised loss** L_T = Σ_t ℓ_t is the log-likelihood ratio of her life under "need on" against "need off", exact per path. Its increment is identically zero at every tick with no open deficit.
- **Hidden marks** (deterministic need-writes into class-1 beliefs) are the one route the ledger does not cover by composition. They are carried as shifts in information metrics. Shared evidence contracts them (about 1/information-since), forgetting kernels never grow them, held blocks keep them, and fed directions accumulate them.

The count: 0 write rules added and 0 kinds of state added. The join stays at 2 and 2. The ledger is reads over quantities the tick already computes (tilt normalisers and need-removing weights), plus running sums kept as fed, never-read fields of existing entries under Clause NT. It replaces CW6's Prop. LK on the act side, and it replaces W‴'s list of corners for every statement made in law. It does not replace the join's per-path counterfactual statements.

Designer CX2, round CX (a widening round; full pace), 2026-12-14. Slot (00-brief.md, CX2 row): *need's mark as a privacy loss. One composable budget for how much a present or past deficit can show in her state, acts and learners, through every path and over a life. Exact zero at zero deficit as a privacy statement; composition across rules, blocks and Claude calls.*

**Read (binding).**
- Round CX's 00-brief.md, problem-core-operation.md, and brief.md (Goal, Long-term goal, Principles).
- problem-internal-state-v2.md (the IS-9 constraints carried) and constraints.md §1–3 with the 2026-12-01 annotations. K2 already asks for a divergence-type bound on routes that are not face channels, composed over turns. K3 asks that shadow properties be single-step. K9 bounds Claude's influence to selection.
- report.md: the summary after round CW, Report 99, and the open-questions list.
- Round CW: CW1 §§0–0.1 (the host); CW6 §§0, 2.6–2.12 and 4 (the certificate, Prop. LK, Clause LW and the two readings); critic-CCW1.md §§1–3 and 9–11; critic-CCW3.md §§8–10 and 14; critic-CCW2.md's CX slot table.

**Independence.** I read no other round-CX design.

**Primary sources.** Web searches this session, for the abstract or record only (nothing downloaded):
- Altschuler and Talwar, arXiv 2205.13710 (NeurIPS 2022);
- Feldman and Zrnic, arXiv 2008.11193 (NeurIPS 2021);
- Cesar and Rogers, arXiv 2004.07223, with the later tight form of the bounded-range-to-zCDP bound (FORC 2026);
- Le Ny and Pappas, *Differentially Private Filtering*, IEEE TAC 59(2), 2014 (arXiv 1207.4305).

Everything else is cited from prior reading (§15).

**No validation was run.** Short equation checks are in /tmp/claude-0/cx2/ (checks.py → checks.out; c8b.py → c8b.out). Each evaluates an identity or an inequality on random numbers or on a two-symbol enumeration. None models her, a partner or a situation.

---

## 0. The operation in one paragraph

Her state is the join's X_t = (q_t, 𝒮_t), changed by the join's two rules. This design adds no write. It adds a reading of what the join already is.
- **Every need-dependent step is a tilt.** Every place where a deficit reaches a draw is a reweighting of a need-free base law by exp⟨η, T⟩. Such places are the act at the gate, a per-need draw, which alternative is resolved, the selection among Claude's drafts, an onset decision, and the precision of a calibrated channel in a block's update. The natural parameter η is a sum of the join's gate monomials, η = Σ_τ G_τ(μ)θ_τ, so η = 0 whenever every gate it contains is 0.
- **The tilt's privacy loss is its log-partition's Bregman gap.** The tilt already computes A(η) to normalise. Its realised loss at the drawn outcome y is ℓ = ⟨η, T(y)⟩ − A(η). Its Rényi loss of order α is [A(αη) − αA(η)]/(α − 1).
- **These add.** They add across routes within a tick, across ticks, and across Claude calls, because the world (him, the room, Claude's fresh drafts) sees only what she emits and answers it adaptively. That is the analyst in adaptive composition.
- **Downstream is free.** Anything computed from the record and her innate program is post-processing and adds no loss. This covers occlusion, the family's edge, the body and plant carry, Claude's context chain, need-shaped exposure in learners' data, and takeovers caused by the record.
- **The one remainder** is the hidden mark: a deterministic difference that need wrote into a class-1 belief and that the record does not carry. It is booked as a shift vector in each block's information metric, and it obeys the certificate's recursion with that metric.

**The one-line forms.**

  tilt: P^η_t(dy) = P^0_t(dy)·exp(⟨η_t, T_t(y)⟩ − A_t(η_t)),  η_t = Σ_τ G_τ(μ_t)θ_τ,  G_τ(μ) = Π_m μ_m^{R_τm};   (TILT)
  realised loss: ℓ_t = ⟨η_t, T_t(y_t)⟩ − A_t(η_t);  L_T = Σ_{t≤T} Σ_routes ℓ_t;   (LLR)
  Rényi loss: ρ_t(α) = [A_t(αη_t) − αA_t(η_t)]/(α − 1) ≈ (α/2)·η_tᵀ Cov_{P^0_t}(T_t) η_t;   (RD)
  ledger: Λ_T(α) = Σ_{t≤T} Σ_routes ρ_t(α);  per need k: Λ^k_T with η^{(k)}_t := η_t − η_t|_{μ_k=0};   (LED)
  mark: s_{t+1} ≤ N^I_t s_t + δ_t,  s_b = ‖m^•_b − m^0_b‖ in block b's information metric;   (MARK)
  reader bound: D_α(law of R in her life ‖ law in the never-needy life) ≤ Λ_T(α) for every reader R of the record.   (PP)

**The line every need effect obeys, read as privacy.** The join's line says that need never biases an expectation, and that it changes only three things: a channel's precision, which alternatives are resolved or sampled (with expectations corrected exactly), and the act at the gate. In this design's terms:
- the second and third are tilts of draws, so their losses are computed exactly by (RD);
- the first is a tempered likelihood, which is also a tilt (§2(f)). When the act never reads it except through a gate, its only lasting effect is a hidden mark (§5).

---

## 1. Objects and shapes

| Object | Shape or space | Where it lives in the join |
|---|---|---|
| μ_t ∈ [0, 1)^K | gate vector, μ_k = 1 − exp(−c_k(x_𝔅)e^{v_k}) (CW2's (GATE)) | read from her body program at each tick |
| Route r at tick t | a draw y ~ P^{η}_{t,r} on a space 𝒴_r: act space, K drafts, resolution branches, onset {0,1}, a block's parameter space | the tick's steps 5 and 10, and the speech call |
| Base law P^0_{t,r} | the need-free law of that draw (the chain draw's habit law, the need-free selection, the untilted posterior) | already computed: the tilt is defined relative to it |
| Statistic T_{t,r}: 𝒴_r → ℝ^{d_r} | the forecast costs Q_k(y) at the act; the draft scores; log-likelihood at a site | already computed |
| A_{t,r}(η) | log E_{P^0}[exp⟨η, T⟩], a scalar | already computed: it is the normaliser |
| ℓ_{t,r} | a real number per draw | one subtraction |
| ρ_{t,r}(α) | real, on an order grid α ∈ 𝔄 (for example {1, 2, 4, 8, ∞}) | one extra normaliser evaluation per order: A(αη) |
| Λ_T(α), Λ^k_T(α), L_T, L^k_T | nonnegative running sums, K + 1 per order, plus the realised sums | fed, never-read fields of the index root (Clause NT) |
| s_t ∈ ℝ^{|𝒱|}_{≥0} | one shift per block | a field of each block entry; the recursion uses CW6's comparison matrix in information metrics |

Shapes check: η_{t,r} has dimension d_r, the number of tilting statistics of route r. At the act this is the number of open-need forecasts. A_{t,r} is convex and finite on the cone of η reachable from gates in [0, 1). Where the base law has bounded T (a finite space: drafts, branches, onsets), this is automatic. Where T is unbounded (a Gaussian act law tilted by a linear Q), A is quadratic and finite everywhere.

---

## 2. Every need route is a tilt (Prop. E)

**Prop. E.** In the join, each route by which a deficit reaches a draw has the form (TILT), with η_t = 0 whenever the gates in its monomials are 0.
- **(a) The act at the gate.** The act law is the chain draw's need-free law, reweighted by Σ_k μ_{t,k}Q_k (CW1 statement 9; (ACT) in the host). Here T = (Q_1, …, Q_K) and η = μ_t. It is McSherry and Talwar's exponential mechanism with utility −Q_k and base measure the habit law.
- **(b) The per-need draws and the resolution of alternatives.** Each is a selection among branches with probabilities reweighted by gated terms, with expectations corrected by the inverse weight. These are tilts over a finite set.
- **(c) Claude's drafts.** At a call the selection among the K drafts is a need-tilted choice over K items. If the need-free selection is uniform, D_α(selection ‖ need-free) ≤ log K at every order (check C4). This is K9's "at most log K nats per resampled block", read as a Rényi bound at every order, not only as mutual information. Under Clause LW, labelled pieces are injected under G_L(μ), which is again a monomial tilt.
- **(d) Onsets.** An onset decision is a Bernoulli draw with a tilted log-odds. On the coupled tape it is a threshold on a shared uniform, and in law it is the tilted Bernoulli.
- **(e) Labelled pieces and Möbius components (CW6 Clause LW).** A piece read at G_L(μ) = Π_{j∈L}μ_j contributes θ_L G_L(μ) to η. Its tilt vanishes when any need in L is closed.
- **(f) Precision of a calibrated channel.** Need may raise a channel's precision in a block's update. The block's posterior under site weight w is the posterior under w^♮ multiplied by ℓ_site(θ)^{w − w^♮} and renormalised. That is a tilt over the parameter space, with T = log ℓ_site and η = w − w^♮. The block does not draw from it. The tilt is a deterministic write into a law, which is why §5 treats it separately.

*Derivation.* Each item is the join's own definition, read with the base law named. (f) is the generalised-Bayes power posterior: p_w(θ) ∝ p(θ)ℓ(θ)^w, so p_w = p_{w^♮}·exp((w − w^♮)log ℓ − A). ∎

**What Prop. E requires of the join.** Every need-dependent quantity reaches an output only as the natural parameter of a tilt of a full-support need-free law, and never as a deterministic value read by something that emits. The join's line already states this (need reaches "no quantity the act reads except the present μ^γ"). The ledger is finite *because* the join is typed this way. A route that broke the typing would show up as an infinite loss, so the ledger doubles as a check of the typing (§8.2).

---

## 3. The per-tick loss and exact zero (Props RD and Z)

**Prop. RD (the exact loss of a tilt).** For the tilt (TILT):
- **(a)** D_α(P^η ‖ P^0) = [A(αη) − αA(η)]/(α − 1) for every α > 1. KL is the limit at α → 1: KL = ⟨η, ∇A(η)⟩ − A(η), the Bregman gap of A between η and 0. D_∞ = sup_y ℓ(y) ≤ ⟨η, T⟩'s oscillation.
- **(b)** To second order, D_α ≈ (α/2)ηᵀ Cov_{P^0}(T) η. A tilt is ρ-zCDP with ρ = ½ηᵀ Cov(T) η exactly when T is Gaussian under P^0, and approximately otherwise.
- **(c)** If T has oscillation ε/‖η‖ (bounded range), the tilt is ε-bounded-range and so (ε²/8)-zCDP (Cesar and Rogers). That is tighter than the (ε²/2) of ε-DP.

*Derivation.* ∫(p_η)^α p_0^{1−α} = ∫p_0 exp(α⟨η, T⟩ − αA(η)) = exp(A(αη) − αA(η)). Take the log and divide by α − 1. A Taylor expansion of A at 0 with A(0) = 0 gives (b). ∎ *Checks:* C1 confirms the identity to 3·10⁻¹³ over 2 000 random tilts; C2 confirms the second-order form; C3 found 0 violations of the ε²/8 bound in 8 000 cases.

**Prop. Z (exact zero at zero deficit, as a privacy statement).**
- **(a) Every need, per tick, per path of the past.** If c_k(x_{𝔅,t}) = 0 for every k, then μ_t = 0, so η_{t,r} = 0 on every route. Then ℓ_{t,r} ≡ 0 for every outcome, and ρ_{t,r}(α) = 0 for every α. Given the history, her draw at t has the same law as the never-needy self's draw on that history. This is (0, 0)-indistinguishability per tick, event-level in Dwork, Naor, Pitassi and Rothblum's sense.
- **(b) Per need.** If c_k = 0, the individual natural parameter η^{(k)}_t = η_t − η_t|_{μ_k=0} vanishes, because every monomial containing μ_k is 0. Need k's individual increment is then exactly 0 while other needs stay open. This is Feldman and Zrnic's individual accounting, with the needs as the individuals.
- **(c) The life.** L_T and Λ_T increase only on ticks with some open deficit. For every-need satiation from tick t₀ on, Λ_T = Λ_{t₀} for all T ≥ t₀. Need's mark on the record stops growing, and its per-tick increment is exactly zero.
- **(d) Nothing is taken back.** Λ_T never decreases. What her past need-shaped draws showed stays in the record. That is the privacy form of the line's class-1 information ("which calls exist and which label they carry") and of IS-9's world consequences. Whether a past deficit still shows in her *state* is a separate quantity (§5). The two are not confused.

*Derivation.* (a), (b): (TILT) with η = 0 is the identity reweighting. (c), (d): sums of nonnegative terms. ∎

**What "exact" means here.** Prop. Z is exact per path of the history and in law for the present draw. It is the join's Prop. W‴ with the coupled tape marginalised for one tick. The join's per-path statement (that on the shared tape the very same uniform gives the very same act) is a coupling of these two equal laws. For a single tick the two statements are equivalent. Over many ticks they differ, and that is where the readings come in (§4.3).

---

## 4. Composition: one ledger over routes, ticks and calls

### 4.1 The world as an adaptive analyst (Prop. C)

Let the record h_t be everything she draws (acts, onsets, selections, resolutions, commands to her plant) and everything she senses, up to tick t. Assume the following.
- **(W1)** The world's kernel for its next input, given the record, is the same in both lives. He, the room and Claude answer what she emitted, and never read whether her need routes are on.
- **(W2)** Her innate program, including the body run and the gates' read of it, is the same in both lives. Only the routes differ.

Then the gate μ_t is a function of the record and the program. So ρ_t(α) is predictable (𝓕_{t−}-measurable), which is what fully adaptive composition needs.

**Prop. C.**
- **(a) Realised loss.** L_T = log dP^•(h_T)/dP^0(h_T). The never-needy law is the same program with routes off, under the same world kernel, and the world's factors cancel. So L_T is the sum of her draws' ℓ's, exactly, per path.
- **(b) Expected loss.** KL(P^•_{0:T} ‖ P^0_{0:T}) = E^•[Σ_t KL_t(h_{t−})] (chain rule), with KL_t the Bregman gap of the tick's tilts.
- **(c) Rényi.** If Σ_t ρ_t(α) ≤ B on every path (a deterministic budget), then D_α(P^•_{0:T} ‖ P^0_{0:T}) ≤ B. This is Feldman and Zrnic's Rényi composition with adaptively chosen parameters. Without a deterministic B, Λ_T is an odometer: the realised loss is bounded by Λ_T plus a time-uniform deviation term with high probability (Rogers, Roth, Ullman and Vadhan; Whitehouse, Ramdas, Rogers and Wu).
- **(d) Within a tick.** Routes drawn in sequence within one tick compose the same way, each conditioned on the earlier draws of the tick. Routes drawn independently add.

*Derivation.* (a): factorise P(h_T) into her draws' kernels and the world's kernels; the world's cancel by (W1). (b): the chain rule of KL. (c): Feldman and Zrnic's filter theorem (Mironov's composition with predictable parameters). ∎ *Check C8:* three ticks of two-symbol draws, with a world that answers her draw and a gate closed at the middle tick. Enumerated exactly, the joint D_2 is 0.2944. The sum of per-tick suprema over the two open ticks is 0.3008 (c8b), and the closed tick adds 0.

**What K8 asked for, given.** K8 says her face reaches the record "indirectly through the agent's own words, its timing and his replies", and asks that every such loop be counted. Under (W1), no loop needs counting. The world's answers are the analyst's adaptive choices, and each of her draws is charged once, at the draw.

### 4.2 Post-processing: what downstream costs (Prop. PP)

**Prop. PP.** Let R be any reader that is the same function of the record and the innate program in both lives. Its output law satisfies D_α(R^• ‖ R^0) ≤ D_α(P^•_{0:T} ‖ P^0_{0:T}), which is bounded by Prop. C. This holds for any reader, at any time, along any path. Every one of the following is such a reader, and so costs nothing beyond the draws that fed it.

| The join's corner (W‴, CCW1/CCW3) | Why it is post-processing of the record |
|---|---|
| Occlusion: what she heard of him depends on her emission | Her emission is a draw in the record. The never-needy self conditioned on the same emission hears exactly the same |
| The family's edge and its envelope | Selected on solo windows, whose occurrence and content are in the record |
| Plant carry at acceptance | The plant is a program of her commands, and her commands are draws |
| Her body run | A program of her acts and intake, both in the record |
| Claude's context chain under the strict reading (S) | The context is composed from her voiced record by the approved fixed rule. The drafts use fresh randomness that is the same in law in both lives. Only the selection is a tilt, and it is charged |
| Need-shaped exposure in learners' data (Z3) | Which windows a learner sees is in the record. Class-2 learners are need-free functions of it |
| CW5's takeover reset, when the takeover is caused by record evidence | A function of the record. When the takeover is caused by *gated site weights*, the reset is a hidden mark (§5) |

So every corner of W‴ has a law-level bound, and it is the same bound: Λ_T. The corners stay distinct only for per-path counterfactual statements (§8.2).

### 4.3 The readings of her voiced words (Prop. RD′; neutral)

CW6 states two readings. Under (P) her past voiced words are world. Under (S) they are hers.
- The conditional reference in Prop. C, the never-needy self given the actual record, is the (P) twin. Every per-tick loss is computed against it.
- The joint law P^0_{0:T} is the never-needy self in its own life, with its own words. That is the (S) twin's law.
- Prop. C(b)–(c) says the sum of (P)-computed per-tick losses equals (in KL) or bounds (in Rényi) the divergence of the (S)-level joint laws.

So **the ledger holds under both readings, as one number.** The reading decides how a per-path difference is attributed (the join's Clause LW), not how much need shows in law. This is offered as a fact beside the recorded reading. It decides nothing.

### 4.4 Composition across the two rules, blocks and calls

- **Rule 1 (the tick).** Each draw contributes its ℓ, and the tick contributes their sum.
- **Rule 2 (the commit).** The commit's structural edits are chosen by priced evidence on need-free sites. As a function of the record they are post-processing. If a commit randomises among proposals, its draw is a tilt only if a gate enters its price, and the line forbids that. So the commit contributes 0.
- **Blocks.** Every block's update is either a function of the record (class 2: 0) or a tilted write (class 1: a hidden mark, §5).
- **Claude calls.** Each call contributes the selection tilt, capped at log K. Calls compose additively with the ticks.

---

## 5. Hidden marks: what a past deficit leaves in her state (Props HM and AMP)

**Where marks come from.** A class-1 belief whose update used a need-raised precision (Prop. E(f)) is a deterministic function of the record *and* of the need routes. In the never-needy life on the same record, the same block holds a different law. The record does not carry this difference, so Prop. PP does not bound it. These are the only need-writes into her state that the record does not carry. They are, in order of the line:
- (i) channel precision in class-1 beliefs;
- (ii) resolution choices whose corrected expectations still leave the posterior's spread need-dependent;
- (iii) ℛ♯ branch weights moved by gated sites: CW5 S1's takeover, where gated evidence flipped a branch that the need-free sites alone would not flip.

**The mark as a shift.** The carried family is conditional-Gaussian, so each block's law is N(m_b, P_b⁻¹). Book the mark as
- the mean shift s_b = ‖m^•_b − m^0_b‖_{P_b} in the block's own information metric, and
- the precision ratio π_b = ‖P^{•½}_b(P^0_b)^{−1}P^{•½}_b − I‖.

Then D_α between the two block laws is ½αs_b² plus a term in π_b that is second order. For a Gaussian mean shift, ρ = ½s².

**Prop. HM (the write).** A tilted write with Δw at a site adds to s_b at most |Δw|·‖∇_θ log ℓ_site‖ in the block's posterior metric. Its Rényi size is the tilt's (RD) with T = log ℓ_site, evaluated under the block's posterior. It is computed from the block's own moments, and nothing new is stored. *Derivation:* Prop. E(f) and (RD); for a Gaussian site, the mean shift is the Kalman gain's difference times the residual. ∎

**Prop. AMP (amplification by shared evidence and by forgetting).**
- **(a) Shared evidence contracts the shift.** If both lives update a block with the same Gaussian evidence (any later need-free site), the mean difference maps as d′ = Σ′Σ⁻¹d. Then ‖d′‖²_{P′} = dᵀΣ⁻¹Σ′Σ⁻¹d ≤ λ_max(Σ^{−½}Σ′Σ^{−½})·‖d‖²_P ≤ ‖d‖²_P. Check C5: the worst ratio over 2 000 random cases was 0.99987, never above 1.
- **(b) Decay with information since.** For a scalar block whose precision was raised once by need, KL after J further units of shared information decays like 1/J. Check C6: J·KL settles at about 0.005. So a past deficit's mark on a block fades in information age, the axis on which ℛ♯ already runs.
- **(c) Forgetting never grows a mark.** ℛ♯'s injection, and any broadening of a block's law, is a Markov kernel applied to both laws. By the data-processing inequality, D_α cannot rise. This is privacy amplification by iteration (Feldman, Mironov, Talwar and Thakurta), with noise injection and contraction acting on laws rather than samples. A reset to a fresh branch that is common to both lives erases the mark on that branch.
- **(d) Held and fed.** A block that receives no new information (CW6's held type) keeps its shift exactly: there is no amplification. A fed direction accumulates shifts linearly. A clipped coordinate whose two runs coalesce at a joint clip (CW2's Q6) has zero shift from then on.
- **(e) The network and moving kernels.** With CW6's comparison matrix written in the blocks' current information metrics, N^I_t = [‖P_{v,t+1}^{½}J_{vw,t}P_{w,t}^{−½}‖], the shifts satisfy (MARK): s_{t+1} ≤ N^I_t s_t + δ_t entrywise, with δ_t the new writes from Prop. HM. Suppose one positive r satisfies N^I_t r ≤ κr with κ < 1 on the excited part, for every reactivation pattern the join can visit (CW6's Prop. WK gives this with κ ≤ 1). Then max_v s_{v,t}/r_v ≤ sup_t max_v δ_{v,t}/r_v / (1 − κ) for life, *whatever sequence of kernels occurs*. Where only κ = 1 is certified, the bound is the sum of the δ's. That is the fed accumulation, stated, not hidden.

*Derivation.* (a): Σ′ = (Σ⁻¹ + HᵀR⁻¹H)⁻¹ ⪯ Σ, and the shared data term cancels in d. (b): expand the Gaussian KL with p_i + J and the means' difference of order 1/J. (c): Markov kernels contract every f-divergence. (d): N^I's unit rows. (e): the induction s_t ≤ Σ_{u<t}(Π N^I)δ_u, bounded in the r-weighted max norm by the geometric series. ∎

**What this adds to CW6 S1.** CCW1 found that Prop. LK's lifetime bound used one spectral projector of one J, so it fails when the tilt moves. (MARK)(e) needs no fixed J. It uses only a common r in the moving information metrics, and the per-tick metric change is part of each entry. Where no strict κ exists, the bound is honest accumulation. The general switched case (products of N^I over a switching graph, the joint spectral radius) is CX3's slot. This design needs only the max-separable storage that WK already checks.

**What the act reads of a mark.** At zero deficit, the join's act reads twin quantities and the present μ. A class-1 mark can reach the act only through the gated forecasts Q_k, and at μ = 0 these are multiplied by 0. So at every-need satiation **a hidden mark reaches no draw**. It shows in her state, and in what her gated readers would compute once a need reopens. Its size at reopening is the (MARK) shift, which by then shared evidence has contracted. This is the privacy form of "need shows in her state, not in her acts, once satiated".

---

## 6. What the ledger means (Props GDP and IW)

**Prop. GDP (testability).** When the tilts are Gaussian mean shifts with per-tick shift norms m_t (in the draw's own noise metric), the life is μ-GDP with μ = (Σ_t m_t²)^{½} (Dong, Roth and Su). Consider any test that sees everything she emits and must decide "need routes on" against "off". At type-I error a, its power is at most Φ(μ − Φ⁻¹(1 − a)). Equivalently, its power is at most that of telling N(0, 1) from N(μ, 1) apart. Many small non-Gaussian tilts compose to this form by Dong, Roth and Su's central limit theorem, with μ² ≈ Σ_t 2KL_t. This is the plainest reading of "how much her need shows": the best observer's power, given as one number for a life and per need.

**Prop. IW (the price of removing need from data).** The join removes need from data by reweighting. CW3's write-copy sites are reweighted to the habit's law (CCW3 S1), and CCW3 §8.2's "weights that remove need" do the same. The weights are exp(−ℓ). Importance weights from her law to the never-needy law have effective sample fraction 1/E^•[w²] = exp(−D_2(P^0 ‖ P^•)) (check C7: equal to 6 digits).
- **(a)** Over a window of n ticks, D_2 composes, so the fraction falls as exp(−Σ_t ρ^{(0‖•)}_t(2)).
- **(b)** So reweighting over long windows costs exponentially in the ledger at order 2. This puts a number on K3's demand that shadow properties be single-step, and on the information cost of CX1's non-ignorable case. Reweighting is cheap where Λ(2) is small and is essentially lost where it is large. The cost is a read, not a choice.

---

## 7. A leak bound beyond the voices she has made (Prop. SENS)

CW2's leak bound is audited only where her solo voice has been (CCW1 S1 on CW2). Two different secrets are involved, and the ledger separates them.
- **Need's mark through her voice** (IS-9). Her voice is a draw, and whatever it does in intake is post-processing of the record (Prop. PP). So need's mark through any voice, including voices beyond every solo descriptor, is already inside Λ_T. In law, no audit of support is needed.
- **Her own voice in intake** (Principle 6's echo mask). Here the secret is her emission y itself, and the reader is intake. DP's answer is a sensitivity bound that holds for every input rather than an audit over seen inputs. Intake reads the data share after the projection, a Gaussian channel in the sensor noise σ². Its sensitivity to her emission is Δ = sup_{y∈𝒴_innate}‖S_bP_W g(y)‖, where g is the out-of-family response.

**Prop. SENS.** If Δ is bounded over the innate output range 𝒴_innate (which Principle 3 bounds by the face's and voice's physical limits), then each window's intake is (α, αΔ²/2σ²)-RDP with respect to her emission. Over n emission windows this composes to αnΔ²/2σ². The bound holds for every voice she *could* make, not only those she has made.

What it requires:
- a declared bound on g over 𝒴_innate. This is physics (loudspeaker and room nonlinearity up to her maximal output), declared like the family's order, and not learned from her solo windows;
- the sensor noise σ², which is a read.

What it does not supply: Δ itself. DP turns the question "has she been heard there?" into "what is the worst the room can do at her loudest?". That is a structural declaration, argued in §12, and its honesty rests on the physics.

*Derivation.* The Gaussian mechanism (Mironov), with sensitivity taken over the declared range. ∎

---

## 8. What this operation can do that the join cannot, and the reverse

### 8.1 What the ledger adds
1. **One number for every route over a life.** The join lists corners (occlusion, the edge, the body and plant carry, Claude's context chain under (S), need-driven takeovers), each with its own bound or none. The ledger bounds all of them in law with one composable quantity Λ_T(α), per need and for every need together (Props C, PP).
2. **Closed loops through the world without counting them** (Prop. C, (W1)). K8's indirect loops are the analyst's adaptivity.
3. **Kernels that move.** The act-side ledger is a sum of per-tick quantities, valid for any sequence of kernels. The state-side recursion (MARK) needs a common r only, not a fixed J.
4. **Neutral on the reading.** The (P)-computed per-tick losses bound the (S)-level joint divergence (§4.3).
5. **An exact per-path quantity.** L_T is the log-likelihood ratio of her life. Its increment is 0 at every tick with no open deficit (Prop. Z).
6. **A price for need-removing weights** (Prop. IW), which links the line's reweighting repairs to K3 and to CX1.
7. **A leak bound beyond the audited support**, for need in law, and for her own voice by a sensitivity declaration (Prop. SENS).
8. **Testability semantics** (Prop. GDP): how well anyone could tell, from her whole life, that need ran in her.

### 8.2 What the join does that the ledger cannot
1. **Per-path counterfactuals.** The join's coupled tape says *which* word would have been different, and Clause LW's Möbius label says *which needs* made it so. The ledger speaks of laws and log-ratios. Group privacy over sets of needs gives the loss of switching a set, not the exact support of a joint effect.
2. **Deterministic routes.** A deterministic need-dependent value read by something that emits has infinite loss. The join's typing makes such routes zero, and the ledger is finite only because of that typing. The ledger cannot replace the typing; it can only detect a breach of it, as an infinite or very large loss.
3. **Bias.** Privacy is not ignorability. DP says need-shaped exposure costs nothing beyond what was drawn. It cannot say whether a learner fitted on that exposure is biased. That is CX1's question, and the join's site-weight typing answers it.
4. **Stability.** The state-side bound needs the certificate's contraction (WK, SC). The ledger reads the certificate; it does not supply it.
5. **Regulation.** The ledger routes nothing. Clause LW's pieces stay the join's.

---

## 9. Entering the join: the count

| Item | Kind | Counted as |
|---|---|---|
| ℓ_{t,r} | one subtraction per draw, from A(η) that the tilt already computes | a read |
| ρ_{t,r}(α) | one extra normaliser A(αη) per order | a read |
| Λ_T, Λ^k_T, L_T, L^k_T | running sums, (K + 1)·|𝔄| + K + 1 scalars | fed fields of the existing index root. Nothing reads them (Clause NT); in CW6's typing they are fed directions with no read-back |
| s_b, π_b | one or two scalars per block | fields of existing block entries; read only by the certificate |
| (MARK)'s N^I_t | CW6's comparison matrix with X_v := P_v | the certificate's existing read, with its metric choice fixed |
| Prop. E's typing sentence | *every need-dependent quantity reaches an output only as the natural parameter of a tilt of a full-support need-free law* | the line's existing sentence, restated. It is folded into C1 with no new clause |

**Count: 2 write rules, 2 kinds of state.** Exceptions: 8 folded, 14 apart, unchanged. The ledger is one more read beside CW6's certificate, and like it, it is never a target.

**What it replaces.**
- CW6's Prop. LK on the act side is replaced by Λ_T. On the state side, LK is restated as (MARK) in information metrics, where distances become divergences and moving kernels need only a common r.
- For every statement made in law, it replaces W‴'s list of corners (occlusion, the edge, the carry, and under (S) the context chain). The list stays for per-path statements.

**What it does not do.** It is not a filter. A Rényi filter would stop need's routes once a budget is spent (Feldman and Zrnic's individual filter drops a person from further analysis). In her that would be a gate factor that ends need's reach over a life. It would decide where `ache.ages`, `mourn.drains` and `detach` sit, so it is listed as a row beside them (§13) and is not adopted.

---

## 10. Against existing operations, in the original

- **Softmax attention.** A softmax read is a tilt over keys: p(j) ∝ exp(⟨q, k_j⟩). With a need-dependent query, the read's privacy loss with respect to need is exactly the Bregman gap of log-sum-exp between the two queries. So *need-conditioned attention*, which the brief names as a direction, is an exponential mechanism, and this ledger prices it exactly. What attention lacks is a zero: a query is never "off", so its loss is never zero unless the query is constant. The gate's monomials supply that zero.
- **Linear attention, S4, Mamba.** These have no normaliser and no draw, and a need-dependent selectivity (Mamba's input-dependent step) is a deterministic route. Its loss is infinite unless noise is added. These operations can carry a need's mark but cannot account for it in law. They need the join's typing first.
- **Fast weights and delta-rule memories.** Each write is deterministic, and the mark of a write persists until it is overwritten. Decay factors contract distances, but without noise or a draw there is no divergence to amplify. (MARK) is what such a memory would need, in an information metric.
- **Memory networks and NTM.** Content addressing by softmax is a tilt (priced as above), and the write is deterministic (a hidden mark).
- **Modern Hopfield networks.** The update is softmax attention (Ramsauer et al.), so the same applies.
- **Predictive coding and active inference.** Precision weighting is a tempered likelihood, a tilt (Prop. E(f)). Policy selection by softmax(−G) is an exponential mechanism whose utility is expected free energy. Prior preferences enter G, so their mark on behaviour is that softmax's Bregman gap, and it is never zero unless the preferences are flat. Active inference has no satiation zero. The join's gate gives one, and this design states it as (0, 0)-indistinguishability.
- **Closer prior work.**
  - *Differentially private filtering* (Le Ny and Pappas, 2014) treats an input signal to a dynamical system as the private data and bounds sensitivity through system norms. Here the private object is not an input signal. It is a set of routes inside the system, compared with the same system with the routes off. The noise is her own draws, not added noise.
  - *Pufferfish privacy* (Kifer and Machanavajjhala) allows custom secrets and discriminative pairs. Here the pair is (routes on, routes off) for each need.
  - *Privacy of a posterior sample* (Dimitrakakis et al.; Wang, Fienberg and Smola) and *policy privacy* (Venkitasubramaniam; Prakash et al., inverse-RL-based analysis) protect data or rewards. This design protects a homeostatic need against everything the agent does, with exact zero at satiation.
  - *Privacy amplification by iteration* and *Altschuler and Talwar*: noisy contractive iterations on a bounded domain have losses that stop growing. Prop. AMP is the law-level counterpart for a Bayesian filter's state. Their bounded-domain result suggests that clipped integrating body coordinates would have a convergent loss if her body program had innate noise. Whether it does is a question for the program's declaration, and is not assumed here.

**What is new here** is not any one theorem. The new things are: the observation that the join's every need route is already an exponential mechanism with an exact log-partition loss; the reading of IS-9 as per-tick (0, 0)-indistinguishability; adaptive composition with the world as analyst, which makes every downstream corner free; and (MARK) as the certificate written in information metrics.

---

## 11. Expressivity, inductive bias, learning, cost, failure modes

- **Expressivity.** The ledger restricts nothing that her state can represent. Any behaviour the join can learn has a ledger value. What the ledger *rules in* is behaviour where need shows a great deal while it is open (a large Λ increment) and none at all once it closes. A soft, always-on preference could not do that.
- **Inductive bias.** Need is treated as a private bit whose release is metered at draws. This fits an internal state in which need changes what she samples, not what she believes the world to be. That is the line's own bias, made measurable.
- **Learning.** The ledger learns nothing and sets nothing. The join's learners are unchanged. The order grid 𝔄 and the reporting window are hyperparameters of the read.
- **Cost.**
  - One extra log-partition evaluation per draw per order: for K drafts, O(K|𝔄|); for a Gaussian tilt, closed form.
  - K + 1 running sums per order.
  - One or two scalars per block, plus the certificate's existing solves.
- **Failure modes.**
  1. *A typing breach.* A need-dependent deterministic read by an emitter gives an infinite loss. The ledger flags it, and the repair is the join's typing.
  2. *A non-full-support base law.* If the need-free law gives zero probability to an outcome the tilted law can draw (a hard mask that need lifts), the loss is infinite. The repair is that tilts never lift a mask. This follows from the exponential form.
  3. *(W1) fails.* If any world component reads her internals, it is not an analyst. Claude reads only the record (Principle 4), which keeps (W1).
  4. *Odometer slack.* Without a deterministic budget, Λ bounds the realised loss only with high probability.
  5. *Non-Gaussian blocks.* Prop. AMP(a) is exact for the Gaussian family. For ℛ♯'s mixtures, the branch weights carry their own (discrete) shift, booked by (RD) on the branch variable. A takeover by gated sites is a large mark, and it is reported.
  6. *Large hidden marks with κ = 1.* On fed directions the bound grows linearly, and this is reported, not hidden.

---

## 12. Constants

| Constant | Status | Argument |
|---|---|---|
| θ_τ (the tilt's coefficients), Q_k, the habit law, the gates' v_k | learned or declared in the join | unchanged |
| The order grid 𝔄 | hyperparameter of the read | Orders 1 (KL), 2 (reweighting cost), and ∞ for bounded routes are the meaningful ones |
| The odometer's confidence level | hyperparameter of the read | reported, never used |
| The information metric X_v := P_v in (MARK) | structural | It is the only metric in which a mean shift is a divergence. It is also a valid choice of CW6's X_v |
| The innate-range sensitivity bound Δ (Prop. SENS) | structural (declared physics) | DP needs a worst case over inputs. The innate output range is the only range bounded without data |
| The secret pair (routes on, routes off) per need | structural | It is IS-9's own comparison. A different pair (another need level) would make the "exact zero" a statement about a level, not about satiation |

There is no hand-set table and nothing named.

---

## 13. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where the ledger leaves room |
|---|---|
| IS-9's reading of "world" ((P) or (S)) | Λ_T bounds the (S)-level joint divergence from (P)-computed losses (§4.3). The reading decides attribution, not the law-level bound |
| `ache.ages`, `mourn.drains`, `detach`, `letgo.operator` | A Rényi filter on Λ^k would cap need k's reach over a life. That is a row, not adopted. Whether a past need's mark on her state fades is Prop. AMP: it fades with shared evidence and is kept on held blocks. The switches sit on whether such blocks get evidence |
| `own.time` | Without sites, a held block keeps its mark (AMP(d)). Whether elapsed time injects forgetting (a Markov kernel that cannot raise the mark) is where this switch sits |
| K9 / Q36 | No new fixed text and no new call. The ledger reads the selection Claude's drafts already undergo, capped at log K |
| `attn.feeds`, the echo mask | Prop. SENS concerns her own voice in intake only; what of his counts as a satisfier stays the switch's content |
| `hostile.binds`, `bond.any`, `protest.valued`, L27, `seek.forecast` | No place moves. L27 and `seek.forecast` concern scoring acts by their effect on him. The ledger never scores, and a ledger used as a score would be a target, which Clause NT forbids |
| The prior pull on means | Open. A pull would contract held marks (AMP), turning held directions into excited ones |

---

## 14. Ablation predictions derived from the equations (Principle 5; none run)

- **Remove every need route.** Then L_T ≡ 0 and Λ_T ≡ 0 on every path. The GDP μ is 0, and no test beats chance.
- **Keep the gate, but replace it with a form that is not exactly zero at zero deficit** (for example a softplus floor). Then Λ_T grows at every tick, including satiated ones, linearly in time at the floor's squared size. Prop. Z fails, and the GDP μ grows like √T over a satiated life.
- **Replace a tilted route with a deterministic need-dependent read by an emitter.** Then Λ = ∞ on that route. The ledger reports the breach.
- **Remove forgetting injection on class-1 blocks.** Hidden marks then contract only by evidence (AMP(a)), not by (c), so marks on rarely informed blocks last longer.
- **Widen reweighting windows** for need-free refits. The effective sample fraction then falls as exp(−Λ(2)) over the window (Prop. IW).

---

## 15. Checks (/tmp/claude-0/cx2/; equations only, none models her)

| Id | What | Result |
|---|---|---|
| C1 | (RD)(a) on 2 000 random finite tilts at random orders | max abs error 3.35·10⁻¹³ |
| C2 | Second-order form at α = 3 | D_3 1.510·10⁻⁶ against 1.509·10⁻⁶ at η = 10⁻³; 0 at η = 0 |
| C3 | Bounded-range tilts: D_α ≤ αε²/8 | 0 violations in 8 000 |
| C4 | D_α(P ‖ Unif_K) ≤ log K at orders 1.01–50 | 0 violations in 8 000 |
| C5 | Gaussian shift ratio under shared evidence, moving metric | max 0.999869 (never > 1) |
| C6 | Scalar precision-tilt mark against J further units of shared information | J·KL: 0.050, 0.026, 0.008, 0.005, 0.005 |
| C7 | ESS fraction against exp(−D_2) | 0.352515 both |
| C8 / C8b | Three-tick exact enumeration, world answering her draw, gate closed at tick 1 | joint D_2 0.2944 ≤ 0.3008 composed; the closed tick adds 0 |

---

## 16. Sources

Checked by web search this session (abstract or record only):
- J. M. Altschuler and K. Talwar, *Privacy of Noisy Stochastic Gradient Descent: More Iterations without More Privacy Loss*, NeurIPS 2022, arXiv 2205.13710.
- V. Feldman and T. Zrnic, *Individual Privacy Accounting via a Rényi Filter*, NeurIPS 2021, arXiv 2008.11193.
- M. Cesar and R. Rogers, *Bounding, Concentrating, and Truncating: Unifying Privacy Loss Composition for Data Analytics*, arXiv 2004.07223 (bounded range implies ε²/8-zCDP; the exact constant is in a FORC 2026 paper).
- J. Le Ny and G. J. Pappas, *Differentially Private Filtering*, IEEE TAC 59(2):341–354, 2014.

From prior reading:
- C. Dwork, F. McSherry, K. Nissim and A. Smith (2006).
- C. Dwork, M. Naor, T. Pitassi and G. Rothblum (2010), continual observation.
- F. McSherry and K. Talwar (2007), the exponential mechanism.
- I. Mironov (2017), Rényi DP, including the weak triangle inequality.
- M. Bun and T. Steinke (2016), zCDP.
- C. Dwork and G. Rothblum (2016), concentrated DP.
- J. Dong, A. Roth and W. Su (2022), Gaussian DP.
- P. Kairouz, S. Oh and P. Viswanath (2015).
- L. Wasserman and S. Zhou (2010).
- R. Rogers, A. Roth, J. Ullman and S. Vadhan (2016), odometers and filters.
- J. Whitehouse, A. Ramdas, R. Rogers and Z. S. Wu (2023), fully adaptive composition.
- V. Feldman, I. Mironov, K. Talwar and A. Thakurta (2018), amplification by iteration.
- D. Kifer and A. Machanavajjhala (2014), Pufferfish.
- C. Dimitrakakis et al. (2014, 2017); Y.-X. Wang, S. Fienberg and A. Smola (2015).
- P. Venkitasubramaniam (2013); K. Prakash et al. (2022).
- H. Ramsauer et al. (2021).
- D. Rubin (1976) is cited only to separate privacy from ignorability.
- Round-CW designs and critiques, as read above.
