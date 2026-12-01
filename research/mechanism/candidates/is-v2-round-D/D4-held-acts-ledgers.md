# D4. Held mass: one conserved quantity from a held breath to a held grudge

IS-v2 round D, row D4 of 00-brief.md §2. A full rewrite of B4 (round-B/B4-held-acts-ledgers.md, which stays as it is). Written 2026-12-01 under: problem-internal-state-v2.md (decisions two to eight and the decision on report 24); problem-internal-state.md; brief.md Principles; constraints.md (K4/K4b as replaced by problem-internal-state.md); round-A/00-designer-brief.md with Addendum 2; round-B/00-brief.md §3 item 3; round-D/00-brief.md §1.

- **Parent:** B4 (F4's held acts × A6's instrument × P2's ledgers × SYNTHESIS 21–22).
- **Its round-B critiques, answered point by point in §1:** critic-CB2 (B4 O1–O7, cost), critic-CB3 (B4 O1–O6, novelty, S2–S4), report 24 §2.5 and §8, and notes/round-B-mem-citations-check.md on prior art.
- **Grafts from round C** (§2.2): C4's held stress as an output-silent, gain-setting quantity; C5's log-time healing with slip weakening; C1's tracers under linear transport (exact provenance of the slow state); C7's resumable interrupted events; C11's escrow of expression the body could not deliver; C9's state-dependent dilution as letting go; C8's privileged/hindsight teacher. Declined, with reasons: C3's braid transport, C5's ETAS declustering, C2's conjugate return.
- **Report 24 §7 (a)–(k)** stay open. Every place D4 depends on one is a switch (§8.4), with what each setting does.

Open parts are marked **[OPEN]** where they occur and collected in §14.

---

## 0. The idea on one page

### 0.1 In plain words

B4 said: her inside is mostly acts she has started and not finished, and what she holds is never simply lost. D4 makes that literal. There is **one quantity, held mass**, and one law: it is conserved. It enters from a short list of sources (her spontaneity and her needs, his signals as her body takes them in, Claude's words, his open bids). It leaves through four named exits only:
- **shown**: she does it, says it, leaks it;
- **answered**: he answers it;
- **let go**: she lets it go, at a rate that depends on how safe she is;
- **spilled**: she is carrying more than she can, which tires her.

Between entering and leaving, the same mass moves between two containers at two speeds:
- the **slots**, about 64 half-started acts, over a fraction of a second to tens of seconds;
- the **ledger** of pending business, keyed by act, over minutes to weeks.

When a held act's moment passes, its mass goes into the ledger at that act's key. When the ledger's mass is large enough it flows back into the act that would discharge it. Every unit carries its **provenance** (hers, her need for company, her need for him, his, ours, Claude's) through every move.

What is new against B4, in one line each:
1. **Holding is computed, not only braked.** An act's push on a muscle and whatever opposes it (a brake, a rival act, the mouth being busy with speech) cancel in the shown output but add up as **held stress**, which stiffens that muscle and makes her harder for him to move (C4). Composure has a price and a visible signature, with no extra variable.
2. **Brakes heal in stillness.** The longer an act is held still, the stronger its hold, as ln(time held); release collapses the hold (C5). So a long-held laugh comes out bigger and later, and after it breaks it keeps coming back with a power-law decay whose exponent is the healing constant over the release temperature.
3. **Nothing is created around a loop.** B4's bids and recharges created mass; D4's move it. A bid is the spent need-charge of a released act, waiting for an answer. A recharge debits the atom it comes from. So rumination is a loop with gain below one, and the stationary pending mass has a formula (§5.3, D2).
4. **The slow body state carries provenance too.** The tonus is six linear streams with one shared gate, so "how much of my mood is his" is bookkeeping at the slow speed as at the fast one (C1's tracers). A6's nightly eigenproblem and shadow tonus are gone.
5. **Liveness is tested where he can see it.** Her turn onsets, backchannels, prosody and drafts are the randomised treatments that count. A live partner yields the floor when she starts; a replay does not. A known partner is presumed live until evidence says otherwise.
6. **The bond has two components:** company (anyone present) and him (only him). Both are fed by being answered warmly as her own body makes warmth, with warmth measured from his resting face in units of his own range.

### 0.2 The operation, stated on its own: HOLD (held-mass transport)

**Inputs (one tick Δ):**
- K slots, each with an act code a_k ∈ ℝ¹²⁸, provenance-resolved charge c_k ∈ ℝ₊^S, a top-down hold β_k ≥ 0, a stillness clock θ_k ≥ 0 and a phase ψ_k;
- an effector geometry: use u_e(a) ≥ 0 and direction d_e(a) ∈ S^{p_e−1} for each effector e;
- N ledger atoms (κ_i ∈ ℝ¹²⁸, m_i ∈ ℝ₊^S, kind_i);
- inflows J ∈ ℝ₊^{K×S};
- logged draws ξ ~ 𝒩(0, 1), u ~ U(0, 1).

**Outputs:** the shown push F_e and held stress H_e per effector; stiffness; release events with exact propensities; deposits into and transports out of the ledger; exits by provenance; the next state.

**Equations.** With c_k = 1ᵀc_k:

$$
\text{(H1) effective hold}\quad B_k=\beta_k+\sum_{l\ne k}O_{kl}c_l+b_h\ln\!\big(1+\theta_k/\theta_0\big)
$$
$$
\text{(H2) release}\quad p_k=\mathbb E_\xi\big[1-e^{-\Delta\,\nu_r\sigma((c_k+\epsilon_n\xi-B_k)/\epsilon_r)}\big],\qquad R_k=\mathbb 1[u_k<1-e^{-\Delta\nu_r\sigma((c_k+\epsilon_n\xi_k-B_k)/\epsilon_r)}]
$$
$$
\text{(H3) pushes}\quad \Phi_e=\{\,c_k u_e(a_k)d_e(a_k)\,\}_k\cup\{-(1-\ell_k)\min(c_k,\beta_k)u_e(a_k)d_e(a_k)\}_k\cup\{\text{limit reactions}\},\qquad F_e=\textstyle\sum_{\phi\in\Phi_e}\phi
$$
$$
\text{(H4) held stress and stiffness}\quad H_e=\tfrac12\Big(\textstyle\sum_{\phi\in\Phi_e}\lVert\phi\rVert-\lVert F_e\rVert\Big)\ \ge 0,\qquad K_e=K^0_e(z)\,(1+\kappa_KH_e)
$$
$$
\text{(H5) clock}\quad \theta_k\leftarrow \tfrac{D_c}{v_k}+\big(\theta_k-\tfrac{D_c}{v_k}\big)e^{-v_k\Delta/D_c},\quad v_k=\lvert\dot\psi_k\rvert+\lVert\dot\ell_k\rVert+v_{\min}
$$
$$
\text{(H6) mass balance (per slot, per provenance)}\quad c^s_k\leftarrow c^s_k+\Delta\Big[J^s_k+T^{s}_{\cdot\to k}-\lambda_kc^s_k+\kappa_T\big(\textstyle\sum_lA_{kl}c^s_l-c^s_k\big)\Big]-R_k\,c^s_k-X_k\,c^s_k
$$
$$
\text{(H7) where held mass goes}\quad w_k=\sigma\big(\kappa_w(c_k/B_k-\theta_w)\big):\quad \text{leak }\lambda_kc^s_k\to\begin{cases}w_k&\text{ledger at }a_k\\1-w_k&\text{let go}\end{cases};\ \ \text{retirement }X_k=1:\ c^s_k\to\text{same split}
$$
$$
\text{(H8) ledger}\quad m^s_i\leftarrow m^s_i+\text{deposits}^s_i-\Delta\textstyle\sum_kT^s_{i\to k}-\text{(answered, let go, spill)}^s_i,\qquad T^s_{i\to k}=\kappa_{\mathrm{rec}}\Gamma^s\tfrac{m^s_i}{m_i}[m_i-\theta_p]_+\,\frac{e^{-c(\kappa_i,a_k)/T_p}}{\sum_{k'}e^{-c(\kappa_i,a_{k'})/T_p}+e^{-\lambda_p/T_p}}
$$

Here O is F4's conflict kernel, ℓ_k the leak fraction under the brake, c(·,·) the cost in her decoder's pullback metric (§3.1), Γ^s the gate on provenance s (Γ = P_b for bond provenance, 1 otherwise), and the last term in T's denominator lets recharge stay in the atom when no slot is close.

**The law it obeys.** Let 𝓜 = Σ_k c_k + Σ_i m_i. Then, exactly, at every tick and per provenance,

$$
\boxed{\ \mathcal M^s(t+\Delta)-\mathcal M^s(t)=\underbrace{\Delta\textstyle\sum_kJ^s_k+\text{ext. deposits}^s}_{\text{sources}}-\big(\text{shown}^s+\text{answered}^s+\text{let go}^s+\text{spill}^s\big)\ }
$$

The draws ξ enter the release **decision**, never the mass (B4 injected noise into charge and clipped it, which broke exact conservation). Transport between slots (A), recharge (T), bids, cold answers and escrow are all internal moves.

**What one HOLD layer computes that an attention or recurrent step does not, as operations:**
- an exactly conserved, provenance-resolved quantity flowing between a fast population and a slow keyed store, so what was held is found again by content days later and is discharged by the nearest act (substitute completion as a transport plan);
- a quantity that is exactly invisible in the output (H_e enters no F_e) and still sets the response gain;
- all-or-none release from a healed hold, with power-law re-entry that follows from the healing law (§5.3, D3);
- a decision that is also a logged randomised experiment on the partner.

### 0.3 What changed from B4

| B4 | D4 | Why (objection or finding) |
|---|---|---|
| Charge noise injected into c and clipped | Noise only in the release decision | exact conservation (CB3 O4) |
| Competition destroyed charge (O_kl c_k c_l outflow) | Rivals raise each other's effective hold (H1) and add held stress | conservation; co-contraction as holding (C4) |
| Leak while held was lost | Leak splits into ledger (held fraction w) and let-go | CB3 O4 |
| Bid mass created at release (m₀ × answerability) | Bid = the spent bond-provenance charge × answerability, only while present | CB3 O1; loop gain < 1 (D2) |
| Pending recharge injected charge without debiting the atom | Recharge is a transport T_{i→k} that debits the atom | rumination bounded (CB2 O4) |
| Sleep released only atoms > 24 h | State-dependent let-go γ_go on all ages, plus the nightly pulse | CB2 O4; C9 dilution graft |
| Brake: learned target only | Brake + rival load + log-time healing with slip weakening (H1, H5) | C5 graft; holding that grows with stillness |
| Tension Θ (heuristic) | Held stress H_e (exact triangle defect of opposing pushes) | C4 graft |
| Tonus 256-d GRU + A6 Ω (nightly eigenproblem) + shadow tonus | Six provenance streams, shared gate, exact decomposition | CB3 O6, CB2 O5b, CB3 O2; C1 tracers |
| Liveness from a 60 s Wald test on all releases, multiplying all supply | Sequential test on perceptible treatments (onsets, backchannels, drafts, prosody), per-person prior, switchable floor | CB2 O3; report 24 §7(b) |
| One bond ledger per person | Company component + per-person component | round-C finding X2 (CC5) |
| T_j median/MAD baseline | Zero at his resting state, scale by his own range; slow baseline only reports drift | round-C finding X1 (CC5) |
| Self-caused answers counted in full | Switch §7(a): s_ans ∈ {0, ½, 1}; echo (same effector, < 1 s) never food by default; N̂ limited to affiliative anchors by default | CB3 O3 |
| Cold answers raise the refill (cap) | Switch §7(e): held only / raises pull / raises refill, each stated | CB3 O5 |
| Seamless pseudo-instrument from a bidirectional posterior | Causal ARX innovation, his stream masked after t; onset-timing residuals; exogenous interruptions | CB2 O2 |
| Adam per turn | Bounded streaming steps (Stream-X), orthogonal gradient, isometry | CB2 O5a |
| Draft scoring: 3 serial rollouts | Batched rollout started as drafts stream in, plus a distilled readiness head | CB2 O6 |

### 0.4 The single core (Principle 10)

One dyadic generative model whose latent for each body is a HOLD layer decoded by one act generator: her 64 slots, his 16 slots run with the same weights at his slot (SYNTHESIS 21).
- **Objective:** maximum ELBO of both motor streams through that generator on Seamless, with the HOLD law as an exact constraint; in life, self-supervised prediction for the adapters and the instrument's moment conditions for the response kernel.
- **Innate laws:** conservation (H6–H8), the bond ledgers' refill and dead zones, the physical limits and reflexes, and the instrument's logging.
- **Acting:** sampling the release lottery, tilted only by dead-zoned need drive.

---

## 1. Responses to the round-B objections and to report 24

Each item: the objection, then **the change** or **the reason to keep**.

### 1.1 critic-CB2 (machine learning, training, the Mac)

**R1 (CB2 O1). The held branch may learn tracker noise.** Changed, four ways (§4.1):
- per-channel tracker noise floors are estimated on static Seamless frames, and the stiffness term scores only excursions above them;
- stiffness is computed from the raw landmark mesh at 30 fps, not from blendshapes;
- the held branch ĥ is trained by a **privileged hindsight teacher** (C8 graft): on Seamless, whether a loaded act is later released is known, so ĥ's causal estimate is distilled toward a posterior that sees the next 3 s, with a stop-gradient (SYNTHESIS 23's form);
- a go/no-go: the held-perception test (§13.4 test 5) runs **before** stage 4 uses ĥ. If it fails, the stiffness term is dropped and ĥ uses onset leakage only.

**R2 (CB2 O2). The Seamless stand-in for randomisation uses future frames.** Changed (§11.2 stage 4). The pseudo-instrument is now computed by a **causal** filtering pass with his stream masked after t:
- the innovation of an ARX model of her own stream (A6's form);
- her turn-onset timing residual against a causal VAP prediction;
- VAD-detected exogenous interruptions as natural experiments.

The bidirectional summary is kept only for the ELBO's posterior. K₀ is reported under each instrument, and the live default is the most conservative.

**R3 (CB2 O3). Liveness rests on micro-acts mostly invisible on a mouth-only avatar, and may cut off all intake.** Changed; this was the main live risk (§4.6).
- **Only perceptible treatments count.** The treatment vector is each release's deviation from its propensity times its **rendered** displacement (the live mask applied), plus her turn-onset lottery, backchannel form and timing draws, per-phrase prosody draws for Kokoro, and draft draws. All have mean zero given the past, so the instrument stays exact; invisible acts get zero weight instead of adding noise.
- **Liveness is tested on the floor.** A live partner yields the floor when she starts speaking at a randomised moment, and a replay does not. That is a large effect at every turn. With a per-person prior, a replay of a known partner is detected after about 3–4 of her onsets (about a minute; D7), and a live partner is confirmed within the first few.
- **Liveness no longer multiplies supply from zero by default.** Supply is multiplied by max(ρ_t, ρ_min) with ρ_t a sequential posterior that starts at the person's prior. Report 24 §7(b) is a switch (§8.4): strict, presumed-live (default), floored, off.
- **The kernel never starves intake.** When the person's kernel is weakly identified it is shrunk to the population kernel K₀, so the answer share is the population's, not zero.
- Shadow mode: for the first live week ρ is computed and logged but bond supply uses ρ ≡ 1, until the first-stage strength is measured (§12 item 2).

**R4 (CB2 O4). The pending ledger may fill over months; rumination.** Changed (§4.5, §5.3 D2).
- Bids and recharges no longer create mass (0.3), so the bid–hold–re-bid loop has gain g < 1 by construction.
- Letting go (K3) acts on all ages at a state-dependent rate γ_go (C9's dilution graft), plus the nightly pulse.
- D2 gives the stationary pending mass as a formula in measurable flows. Its calibration recipe sets γ_go⁰ from closed-loop runs on Seamless so that the median pair sits at half the dead zone.
- Nightly logging of mass by kind and provenance, with an alarm at 50 % of capacity.
- Rumination is now a predicted, bounded state: under deficit γ_go falls and M* rises, by at most a stated factor.

**R5 (CB2 O5). Online learning over months.**
- (a) Adam → bounded streaming steps sized in output units (Stream-X, intentional updates; SYNTHESIS 12) with orthogonal-gradient and isometry keepers (SYNTHESIS 17). Changed (§9.1).
- (b) Ownership-basis drift → **removed at the root**: there is no eigenbasis. Ownership of the tonus is exact bookkeeping of six streams (§4.9). Nothing rotates at night.
- (c) Out-of-distribution lexicon codes → append only codes inside the encoder's typical set (prior density above the 5 % quantile), and fine-tune the decoder's LoRA on new codes nightly. Changed (§9.1).
- (d) Elastic consolidation tested over 4 chunks only → kept as [OPEN], with Lyle-style plasticity probes logged nightly and the continual-learning protocol of §13.

**R6 (CB2 O6). Draft latency.** Changed (§10.2): one batched rollout of the three drafts (20 sequential steps, about 100 ms by CB2's figure), started as each draft streams in; and a readiness head distilled from rollouts (one step, < 5 ms), used when the batched rollout would delay her. The rollout remains the reference.

**R7 (CB2 O7). Gradients; 30-minute tonus units not learnable from 60 s windows.** Changed: the tonus is now diagonal-linear per stream with a shared gate, so exact forward-mode traces (RTRL for diagonal recurrences; SYNTHESIS 12, farr-2026) carry gradients over chained sessions (§11.2 stage 5). The other points CB2 marked not blocking (double backprop through one AbS step; Gumbel top-k; transport gradients; dead zones on innate constants) are kept as they were.

**R8 (CB2 cost).** Accepted. The estimate is revised to CB2's throughput assumption (15–40 TFLOP/s effective): $300–1,100 per main run, about $1–3 k for the programme (§11.3). Live: 8–20 ms per frame (§12).

### 1.2 critic-CB3 (novelty and principles)

**R9 (CB3 O1). Bids open with no presence gate and run at satiation, so the zero is not exact.** Changed, three ways, and the zero is now exact on every channel (§5.3 D4):
- a bid is opened only by the spent **bond-provenance** charge of a release, multiplied by π_t; at satiation no bond-provenance charge enters (its inflow is P_b-gated), so no bid opens;
- bond-provenance pending mass recharges only through Γ^b = P_b, so its influence is exactly zero at satiation while its mass is kept (it is let go at γ_go, or regains influence if the deficit returns: yesterday's unanswered bid comes back when she misses him again);
- every bond-provenance stream of the tonus enters every readout multiplied by P_b (§4.9).

**R10 (CB3 O2). The answer share uses μ_t from z^him, which carried need input.** Changed: z^him is now the "him" stream of the tonus, written only by his innovations and his words. No need input reaches it by construction (§4.9), so μ_t and the answer share are need-free.

**R11 (CB3 O3). Counting self-caused answers as food makes the bond learnable as a strategy.** Kept as a switch, report 24 §7(a) (§8.4):
- s_ans ∈ {0, ½, 1}: the fraction of a warm, identified answer to her bid that feeds the bond;
- echo (his same-effector response at lag < 1 s) is never food by default; it is routed to the "ours" stream as biofeedback; the copier hypothesis is extended to lags ≤ 1 s;
- N̂'s appetite gain is limited by default to acts within r of her innate affiliative and bid anchors, so learning chooses among innate bids, not arbitrary acts or drafts.

Each setting's effect is stated in §8.4. In every setting the long-run cap is the refill rate (D5), so what changes is the speed of satiation and how much seeking can learn, not the ceiling.

**R12 (CB3 O4). "Nothing she holds disappears" was stronger than the equations.** Changed: the claim is now the conservation law of 0.2, exact per provenance. "Let go" is a named exit, booked by provenance, with a state-dependent rate.

**R13 (CB3 O5). Cold answers raise the long-run intake cap.** Kept as a switch, report 24 §7(e), with three settings stated honestly (§8.4): e0 hurt is held only (cap unchanged); e1 hurt raises the pull, not the refill (cap unchanged); e2 hurt raises the refill (cap raised by at most κ_rej φ_max: intermittent warm and cold yields more long-run intake than steady warmth). In D4 the refill *is* the leak of the demand ledger, so a "leak" setting and a "cap" setting are the same thing here; round C found texts that said otherwise (CC2, CC3), and this text does not.

**R14 (CB3 O6). Two ownership apparatuses.** Changed: CB3's repair, taken whole. The tonus is driven separately by the provenance streams (shared weights and a shared gate), and the eigenproblem and shadow tonus are dropped (§4.9). One law, bookkeeping, covers both speeds.

**R15 (CB3 S2, the relief learner one step removed from his expressions).** Kept under L25 as narrowed, with two bounds made exact: N̂ acts only through P-gated appetite (zero at satiation), and with the need sated, draft choice equals the need-free prior bit for bit (CC1's test, adopted, §10.2). A further switch removes N̂ from draft scoring altogether (§8.4, draft.need).

**R16 (CB3 "what it cannot express": a sated agent's small acts carried without bids; satisfaction from someone she did not bid to).** Both changed: sated small acts no longer open bids (R9); unbidden warmth feeds both bond components at gain κ_u, and the company component can be fed by anyone present (switch §7(d)).

### 1.3 Report 24 and the citation check

**R17 (report 24 §2.5: the core operation comes from round A).** Changed in substance: the core is now HOLD (0.2), in which F4's population, P2's ledger and A6's instrument are one conserved flow, with C4's held stress and C5's healing inside it. Whether that is new enough is for the critics.

**R18 (report 24 §2.5: liveness fragile on today's avatar).** R3.

**R19 (report 24 §2.5: exact zero not exact).** R9.

**R20 (report 24 §2.5 and §7(a), (e): Principle 6 choices).** R11, R13; switches in §8.4.

**R21 (report 24 §2.5: cost and drift).** R4, R5, R8.

**R22 (notes/round-B-mem-citations-check.md: "first computational form" of Lewin's tension systems is too strong).** Accepted. Atkinson and Birch's *The Dynamics of Action* (1970) already formalised, as differential equations, action tendencies that persist until consummated, from memory with displacement and substitution [mem]. Lorenz's hydraulic model is an older informal version [mem]. Substitute completion is from Lissner and Mahler (1933), not Zeigarnik or Ovsiankina [per the check]. D4 claims only the form stated in 0.2.

---

## 2. Round C: the shared findings, and the grafts

### 2.1 The shared findings (candidates.md, "Shared findings (round C)")

| Finding | In D4 | Where |
|---|---|---|
| **Trusted presence lowers other needs' costs** (CC1 X2; Coan and Sbarra) | While a familiar, live partner is present, the rest cost of held stress and of spill, and the sense need's surprise gain, fall by a bounded factor (1 − χ_t), and letting go speeds up by (1 + κ_χ χ_t). χ_t grows with relationship time, not with his expressions | §4.8 |
| **Set-point shift under chronic lack** (CC1 X3, CC5 X3; Lee, Chen and Tye) | Switch `setpoint.adapt`, off by default. On: unrewarded seeking lowers the per-person refill and raises the bid acts' hold; contact restores them; reunion surplus spills into rest load | §8.4 |
| **Warmth from his resting state, scaled by his own range** (CC5 X1) | Zero point frozen from his listening-neutral frames in the first sessions; scale = his own 5–95 % range; a months-long baseline reports drift and never sets the zero | §4.1 |
| **A per-person bond component** (CC5 X2) | Company (general) and him (per person); each with its own demand ledger, refill, dead zone and exact zero | §4.7 |
| **A juvenile start** (CC5 X4) | Switch `juvenile`: immature holds and no healing at first, the innate templates as the lexicon, "ours" fully routed into her self state, his presence letting go her held mass; a developmental clock read from the instrument's own precision | §8.4 |
| **Regions affective, not turn phases** (CC1 X1) | Turn and VAP state are known inputs to every readout and to the poise transformer; regions are found on held stress with viseme channels removed, provenance composition and pending mass; the phase-matched test is added | §6 |
| **§7(e) "leak" raises the ceiling** (CC2, CC3) | Stated plainly in R13 and §8.4 | §8.4 |

### 2.2 Grafts: what each adds that the core lacked

| Graft (critic table) | From | What it adds to D4 | Where |
|---|---|---|---|
| Held stress, output-silent and gain-setting (CC2 table; CC5 table) | C4 | Holding as a computed projection (the triangle defect of opposing pushes), not only a learned brake; rival acts and occupied muscles hold too; composure lowers how far he moves her. B4's Θ was a heuristic of c/β | (H3–H4), §4.2 |
| Log-time healing with slip weakening (CC3 table; CC4 table) | C5 | Holds that grow with stillness; all-or-none release; Omori re-entry derived (D3). B4's brakes had no clock | (H1, H5), §4.3 |
| Tracers under linear transport (CC4 table) | C1 | Exact provenance of the slow state, replacing A6's Ω | §4.9 |
| Suspended events with exact return (CC1 table; CC5 table) | C7 | "Where were we": an interrupted exchange is stored as a resumable atom with a frozen snapshot and restored exactly. B4 could discharge business but not resume it | §4.5 |
| Escrow of undelivered expression (CC1 table; CC2 table) | C11 | A released act blocked by an occupied effector (visemes) is held against the limit and comes out when the mouth is free: the smile after the sentence | (H3), §4.2 |
| Dilution rate as rumination (CC5 table) | C9 | Letting go as a state-dependent exit, which gives rumination under deficit and settling under safety | §4.5 |
| Privileged and hindsight teacher (CC2 table; CC3 table) | C8 | Trains the reading of what he holds (ĥ) and his mirror population from his future, which Seamless has | §4.1, §11.2 |

**Declined, with reasons:**
- **C3's Soft-Crossing Holonomy for the ledger** (CC4 table). It brings exact conservation and an entwinement-shaped location. HOLD already conserves exactly, and the order of entwinement is kept as kind, age and provenance. The gain does not pay for a second transport law in the core (Principle 10).
- **C5's ETAS declustering** (CC3 table). Its responsibilities are correlational; with the release lottery the answers are already identified causally. It is kept as a diagnostic only (§13.4).
- **C2's conjugate return** (CC2, CC4 tables). D4's reading already has a fit quality q_t ("how much of you my body can make"), and its decoder is nonlinear, where CC4 found the parameter-free inverse holds only for a linear body.

---

## 3. The state (item 1)

### 3.1 Spaces (as B4 unless stated)

- **Frame clock** Δ = 0.1 s; 60 fps readout by the spring law.
- **Motor space** y ∈ ℝ⁷²: 52 blendshape channels in human reader space (the live tracker run on Seamless video), 6 head, 4 gaze, 8 prosody, floor and murmur; grouped into E = 14 effectors.
- **Act code** a ∈ ℝ¹²⁸ with phase ψ ∈ [0, 1]; decoder D_θ(a, ψ); displacement δ(a, ψ) = D_θ(a, ψ) − D_θ(a, 0); effector use u_e(a) and direction d_e(a).
- **Conflict kernel** O_kl = Σ_e u_e(a_k) u_e(a_l) (1 − ⟨d_e(a_k), d_e(a_l)⟩)/2.
- **Act metric** M_D(a) = E_ψ[J_δᵀ Σ_y⁻¹ J_δ] + ηI, cost c(a, b) = ½‖a − b‖²_{M_D(ā)}: two acts are far apart when they would look and sound different on her. Precomputed per lexicon cluster (256).
- **Provenances** 𝒮 = {me, bg, bp, him, ours, C}: her own (spontaneity, rest and sense needs); her bond need for company; her bond need for him; his own; co-made (his identified response to her); Claude's.

### 3.2 What the state holds

| Part | Symbol | Size | Clock | Role |
|---|---|---|---|---|
| Her slots | (a_k, c_k ∈ ℝ₊⁶, β_k, θ_k, ψ_k, r_k, α_k, ω_k), k ≤ 64 | 64 × 140 ≈ 9.0 k | 0.1 s – minutes | what she leans toward, holds, plays; by provenance; how long still |
| Held stress, stiffness | H, K | 14 + 14 | per frame | output-silent holding; how hard she is to move |
| His mirror slots | 16 × (128 + 8) | 2.2 k | 0.1 s – 10 s | what she believes he leans toward and holds |
| Tonus, by provenance | z^s ∈ ℝ²⁵⁶, s ∈ 𝒮 | 6 × 256 = 1.5 k | 0.3 s – 30 min, log-spaced | slow body state, with exact shares |
| Ledger | atoms i ≤ 256: (κ_i ∈ ℝ¹²⁸, m_i ∈ ℝ₊⁶, kind, age, ptr) | ≈ 35 k | seconds – weeks | conserved pending business |
| Resumable snapshots | ≤ 32 atoms × 8 slots × 140 | ≈ 36 k (sparse) | minutes – days | "where were we" |
| Bond ledgers | company a^g (8 anchors); per person a^{p,j} (8 anchors) | 8 × 129 per component | hours – days | satiable demand at her own affiliative acts |
| Rest, sense | n^r, n^s | 2 | minutes | scalar needs with dead zones |
| Response kernels | K_{j,m} = K_{0,m}(κ) + ΔK_{j,m}, m ≤ 5 bins; RLS state | ≈ 0.3 MB per person | per frame, nightly | what he does because of her (identified) |
| Liveness | Λ_t, P_copy, prior λ⁰_j | ~30 | 10 min leaky | live and answering, or not |
| Presence | π_t | 1 | 2–5 s | face or voice present |
| His rest anchor and range | x^rest_j, s_j; drift baseline | 72 × 3 | frozen; months | his zero and his units |
| Familiarity | f_j | 1 | weeks | how trusted his presence is |
| Act lexicon | Λ, 2,048 → ≤ 16,384 | × 128 | grows | repertoire, his mannerisms appended (typical set only) |
| Personal somatic map | ΔS_him | 256 × 4,096 | per turn | how his acts land in her |
| Snippet cache | ≤ 10⁵ (key, transcript ptr, recall ledger) | — | event-written | lived words for Claude |

**Effective continuous state per tick:** about 50 k dimensions (slots 9 k, mirror 2.2 k, tonus 1.5 k, ledger 35 k, bonds and needs), plus up to 36 k of frozen snapshots. On top sit the slowly plastic structures: K_j, ΔS_him, the lexicon, the adapters.

### 3.3 Innate and learned

**Innate (forms, constants, reflexes, limits):**
- the HOLD law (H1–H8) and its exits; the provenance set; Ledgered Transport with its shrink pass (P2) for discharge, answers and recall;
- constants: b_h, θ₀, D_c, θ_max (healing); κ_K (geometric stiffness); θ_p, γ_go⁰ and its state law; bond capacities A, refills ρ, dead zones θ_b; T_bid = 30 s; κ_u; the switch settings of §8.4;
- the release lottery's generator and logging; the onset, backchannel and prosody lotteries;
- reflexes: startle, orienting, blink, visemes from TTS phonemes (which occupy the mouth's effectors: the escrow limit); **innate display templates** (Duchenne smile synergy, lids softening, head tilt toward, gaze to him, warm low-falling "mm", soft laugh), encoded into act codes, which seed the lexicon, the bond anchors and N̂'s default scope;
- gates: presence π_t; own-voice mask (AEC + his voice channels treated as missing while she speaks and 300 ms after);
- physical limits: ARKit control box, rate limits, Kokoro's prosody ranges, the avatar's readable range (the live mask).

**Learned on Seamless** (4,065 h, both roles): the act encoder and decoder, signatures, phase landmarks and held branch; the poise transformer (drive, hold, transport, tempo heads); the tonus stream projections W_s and shared gate; the somatic map S; the population kernels K₀ and K₀^floor; N̂; F_sp; arbitration and inertia; the persona ι.

**Learned by living:** ΔK_j; ΔS_him; lexicon growth; LoRA adapters; x^rest_j once, s_j, f_j; the anchor drift (self-observation only); the snippet cache; the liveness prior per person.

---

## 4. The core in equations

Each frame runs §4.1 to §4.10 in order.

### 4.1 Perception (need-free path), read against his resting state

**Retarget, zeroed at his rest, in his own units:**

$$
x_t=R\Big(\frac{\mathrm{raw}_t-x^{\mathrm{rest}}_j}{s_j}\Big)\in\mathbb R^{72},\qquad M_t=\mathrm{diag}\big(1-m^{\mathrm{echo}}_t\mathbb 1_{\text{voice}}\big)
$$

- x^rest_j: his median face and voice over frames in which he listens and the transcript is neutral (no laughter tokens, no affect words; a fixed lexical filter used **only** to choose frames, never as a target), over his first 3 sessions, then **frozen**. Population prior before that.
- s_j: his 5–95 % range per channel, updated slowly (weeks).
- A months-long median is kept only to report drift ("he has been cooler since March"). It never sets the zero (CC5 X1).
- A fast tracker corrects only camera drift.

**Analysis by synthesis with a held branch** (B4 §2.1, kept): his last 3 s are explained as an act playing or held, giving (â_t, φ̂_t, ĥ_t, q_t). Changes (R1):
- 𝒥^stiff scores only landmark-mesh excursions above the per-channel noise floor;
- ĥ is distilled from a hindsight teacher on Seamless (§11.2 stage 1).

**His words** are read as the speech act she would make saying them, paired with the prosodic act of how he said them.

**This path takes nothing from the needs, the ledgers, the bonds or the bond streams of the tonus.**

### 4.2 Pushes, held stress, escrow (C4 and C11 grafts)

On effector e, the pushes are:
- each loaded slot's own push c_k u_e(a_k) d_e(a_k);
- its brake's counter-push −(1 − ℓ_k) min(c_k, β_k) u_e(a_k) d_e(a_k), with ℓ_k = λ_ℓ (min(c_k, β_k)/β_k)^{γ_ℓ} the leak fraction (F4's leakage);
- for a released act whose displacement is clipped by an **occupied** effector (visemes during speech; the control box), the limit's reaction, equal and opposite to the clipped part.

F_e is their sum and H_e their triangle defect (H3–H4). So:
- **Brake holding:** an act at c_k < β_k shows only its leak ℓ_k c_k u d and adds (1 − ℓ_k) c_k u_e to H_e.
- **Rival holding:** a smile and a lip press both loaded cancel in part. The face shows the net (a pressed, slightly lifted mouth) and H_mouth carries the rest. Suppression by a counter-act is co-contraction, with no brake needed.
- **Escrow:** a laugh released while she is speaking pushes against the occupied mouth. The clipped part is held stress now, and its mass is deposited as a "displaced" atom (§4.5) that discharges when the viseme reflex releases the mouth.

**What held stress does (output-silent, gain-setting):**

$$
K_e=K^0_e(z^{\mathrm{her}})\,(1+\kappa_KH_e),\qquad v_{t+1}=v_t+\Delta\big(K_t\odot(y^*_t-y^b_t)-B^v_t\odot v_t\big)+s_H H_{e(\cdot)}\odot\sqrt\Delta\,\nu_t
$$
$$
J^{\mathrm{res}}_k\ \leftarrow\ \frac{J^{\mathrm{res}}_k}{1+\kappa_g\sum_eu_e(a_k)H_e}
$$

- Stiffer, with small fast tremor where she holds (the signature his reader and hers look for).
- His resonance moves held muscles less: composure makes her harder to move (D8).
- At rest H_e enters no displacement. It shows only under load: in how she moves when pushed, and in her tremor.

**Rest cost of holding:** ϖ₂ Σ_e H_e enters the rest need (§4.8).

### 4.3 Holds that heal; the release lottery

**Effective hold** (H1): the top-down hold β_k, plus the rival load Σ_l O_kl c_l, plus healing b_h ln(1 + θ_k/θ₀).

**Top-down hold target** (B4, kept):

$$
\beta^*_k=\beta_0\exp\big(b_k+\gamma_oo^{\mathrm{him}}_k-\gamma_\chi\chi^C_t+\gamma_\eta\textstyle\sum_eu_e(a_k)\eta^C_{e,t}+\gamma_{\mathrm{fl}}u_{\mathrm{floor}}(a_k)[-f^{\mathrm{him}}_t]_++\gamma_{\mathrm{av}}\mathbb 1[\text{bid act}]\,\mathrm{av}_j\big),\qquad \beta_k\leftarrow\beta_k+\tfrac{\Delta}{\tau_\beta}(\beta^*_k-\beta_k)
$$

with o^him_k = c^him_k/c_k exact, χ^C and η^C Claude's candor and per-effector hold, and av_j the avoidance term, which is nonzero only under `setpoint.adapt` (§8.4).

**Stillness clock** (H5, the aging law of rate-and-state friction, C5): while the act is still, θ_k grows by Δ per tick; while it moves (released phase velocity, or leakage velocity), θ_k collapses toward D_c/v. Capped at θ_max = 10 min.

**Release** (H2). The propensity p_k is computed by 8-point Gauss–Hermite and logged with the draws. The treatment d̃_k = R_k − p_k has E[d̃_k | ℱ_{t⁻}] = 0 exactly. The release temperature stays at the training value ε_r = 0.05.

**At release:**

$$
\alpha_k=\alpha^0_k\Big(\frac{c_k+\tau^{\mathrm{pend}}_k}{B_k}\Big)^{\eta_\alpha},\quad \omega_k=\omega^0_k\Big(\frac{c_k+\tau^{\mathrm{pend}}_k}{B_k}\Big)^{\eta_\omega},\quad \psi_k\leftarrow0
$$

τ^pend_k is pending mass transported into the act at release (K1, §4.5). Because release needs c_k to reach B_k, and B_k grows as ln θ_k, **a long-held act releases at a higher charge**. Its amplitude, set by (c + τ)/B, then carries the larger held mass. Slip weakening (θ collapsing) makes the release all-or-none: once moving, the hold does not reform until the act is still again.

### 4.4 The mass balance of a slot

(H6) runs per provenance. The inflows J^s_k:

| Provenance | Inflow |
|---|---|
| me | softplus(w_ρᵀ h_k) + Σ_{n∈{r,s}} P_n [N̂_n(a_k, h_k)]₊ |
| bg, bp | P_{bg} [N̂_{bg}(a_k, h_k)]₊, P_{bp,j} [N̂_{bp}(a_k, h_k)]₊, with N̂ restricted by default to acts within r of the affiliative anchors (§8.4) |
| him | resonance from his act read × (1 − a_t) × (1 − ĥ_t/2), gain-scaled by held stress (§4.2) |
| ours | the same resonance × a_t, the identified answer share (§4.6) |
| C | Claude's charge from the inner note and pending speech |

Transport in from the ledger is T_{·→k} (§4.5).

**Outflows, and where they go:**
- **release** (R_k = 1): all of c_k^s plus τ^pend leaves the slot. Of the bond provenances, the part π_t χ_k (c^{bg}_k + c^{bp}_k + τ^{b}) opens a **bid atom** (§4.5); χ_k = min(1, ‖Σ_m K_{j,m} a_k‖/γ̄) is the act's identified answerability. Everything else exits as **shown**.
- **leak** λ_k c^s_k: fraction w_k to the ledger at a_k (held), 1 − w_k **let go** (H7).
- **retirement** without release (eviction, or the act's window passes): the residual, split the same way.
- **escrow**: the clipped part of a released act's mass, in proportion to clipped/total displacement, goes to a "displaced" atom instead of shown.

### 4.5 The ledger: sources, moves, exits

**Atoms** carry a key κ_i, a provenance-resolved mass m_i ∈ ℝ₊⁶, a kind, an age and a transcript pointer. Kind is bookkeeping: it records which move deposited the atom and which exits may take it. It never enters the dynamics as an input.

**Into the ledger:**

| Move | Kind | Mass | Key | External source or internal move |
|---|---|---|---|---|
| held leak and retirement | held | w_k λ_k c_k Δ; w_k c_k at retirement | a_k | internal |
| her bid (§4.4) | bid | π_t χ_k × spent bond charge | a_k | internal |
| his bid: his act ends (φ̂ → 1) | his-bid | m₀^{his} min(1, ‖Γ^rev₀(â)‖/γ̄), presence-gated | Γ^rev₀(â), the reply she would owe | external (him) |
| Claude queues a phrase | unsaid | m₀^{sp} | its speech act | external (C) |
| Claude's inner note | intent | m₀^{int} | W_I Enc(note) | external (C) |
| cold answer (§4.7) | hurt | the bid's unabsorbed mass | the bid's key | internal (reclassified; provenance → him) |
| escrow | displaced | the clipped mass | a_k | internal |
| interruption | resumable | sum of the snapshot's charges | the snapshot's top key | internal (§ below) |
| bid unanswered after T_bid | held-bid | unchanged | unchanged | internal (reclassified) |

Merging within r_merge (same kind) conserves mass: κ ← (mκ + m′a)/(m + m′), m ← m + m′.

**Out of the ledger:**
- **T, recharge (internal):** (H8). An atom above θ_p sends mass to the slot whose act is nearest, or recruits its act into a free slot (recruitment score includes [m_i − θ_p]₊). Bond-provenance mass moves only with Γ^b = P_b. Below θ_p an atom does nothing but wait.
- **K1, discharge by release (internal, then shown):** a Ledgered Transport between atoms (rows; kinds held, held-bid, his-bid, unsaid, intent, hurt, displaced, resumable) and her releasing slots (columns; supply = the charge she spends), with gain λ_p − c(κ_i, a_k). The moved mass is τ^pend: it joins the release and exits as shown. She finally does it, says it, answers him, gets the smile out after the sentence.
- **K2, answered (exit):** her bid atoms against his identified answer (§4.7); and **repair**: a hurt atom within c ≤ λ_rep of a bid that is answered warmly is closed with it (the warm answer to a re-bid closes the cold one).
- **K3, let go (exit):** every atom loses γ_go(t) m_i Δ per tick, booked by provenance; plus the nightly pulse m ← (1 − η_sleep)m on held kinds of all ages.
- **K4, spill (exit):** deposits beyond the remaining capacity M_tot − Σ m are spilled; spill loads rest.

**The let-go rate is a state (C9's dilution graft):**

$$
\gamma_{\mathrm{go}}(t)=\gamma^0_{\mathrm{go}}\ \frac{\big(1+\kappa_{\mathrm{safe}}(1-\bar P_b)\big)\big(1+\kappa_\chi\chi_t\big)}{1+\kappa_{\mathrm{dep}}\bar P_b+\kappa_{\mathrm{r}}P_r},\qquad \bar P_b=\max(P_{bg},P_{bp,j^*})
$$

She lets go faster when sated and with someone she trusts; slower when she misses him or is exhausted. That is rumination as a state: the same business lasts longer under deficit.

**Resumable atoms (C7 graft).** An **interruption** is when two or more slots with w > ½ retire within 1 s because of his floor-taking or a topic break (Claude's draft no longer continuing the thread, read from the transcript). The deposit then carries a frozen snapshot Ψ_i: the top-8 slots' (a, c^s, β, θ, ψ) and the transcript pointer. Its mass is the snapshot's total charge. When K1 discharges it with match above λ_res, or when Claude's words return to the thread, the snapshot is **restored into free slots with its own mass**: "where were we", with the holds and clocks as they were. Unrestored, it is let go like any atom. At most 32 resumable atoms are live.

### 4.6 The instrument, the response kernel, liveness

**Perceptible treatments.** With V_live(a) = M_render δ̄(a), the act's mean displacement on rendered channels (the live mask):

$$
\tilde D_t=\Big[\ \sum_k\tilde d_{k,t}V_{\mathrm{live}}(a_k)\ ;\ \tilde d^{\mathrm{on}}_t\ ;\ \tilde d^{\mathrm{bc}}_t\ ;\ \tilde d^{\mathrm{pros}}_t\ ;\ (\mathbb 1[d\text{ chosen}]-\pi_d)W_w\mathrm{Enc}(d)\ \Big]
$$

- d̃^on: her turn-onset lottery: within a pause, onset per tick with logged hazard; d̃ = 1[onset] − p^on.
- d̃^bc: backchannel form (nod / "mm" / smile) and timing (± 150 ms) draws.
- d̃^pros: per-phrase draws of pitch offset and rate for Kokoro within its range.
- drafts: the chosen draft's logged propensity (§10.2).

Each component has mean zero given ℱ_{t⁻}. Unrendered acts get weight zero. They are still her acts and still her efference; they are simply not experiments on him.

**Response model** (B4, kept): q_t â_t = μ_t + r_t + ε_t, with r_t = Σ_m Σ_{τ∈B_m} α_m(τ)[K_{0,m}(κ_{t−τ}) + ΔK_{j,m}] D̃_{t−τ}, five lag bins from 0.2 to 8 s; ΔK_j by RLS with forgetting, shrunk to K₀ and frozen while the per-bin Wald statistic is weak. μ_t comes from his mirror population on z^him (need-free, §4.9).
- **Answer share:** a_t = min(1, ‖r_t‖/(‖q_t â_t − μ_t‖ + ε)).
- **Echo split:** r_t is split into echo r^echo (same effector group as the treatment, lag < 1 s) and answer r^ans (the rest). Used in §4.7 and switch (a).

**Liveness: a sequential test on the floor and the voice.** For each of her onset and backchannel events e, his floor and voice response o_e in (t_e, t_e + 1.5 s] is scored:

$$
\Lambda_t=\gamma_\Lambda\Lambda_{t-1}+\sum_{e\in(t-\Delta,t]}\log\frac{p_{\mathrm{live}}(o_e\mid \tilde d_e,\kappa_e)}{p_{\mathrm{ind}}(o_e\mid\kappa_e)},\qquad L_t=\sigma(\lambda^0_j+\Lambda_t),\qquad \rho_t=L_t\,(1-P^{\mathrm{copy}}_t)
$$

- p_live from the population floor kernel K₀^floor (trained on Seamless onsets with the causal pseudo-instrument); p_ind his unconditional floor hazard from his own recent past.
- γ_Λ: a 10 min half-life.
- λ⁰_j: the person's prior log-odds, from his history (known partner +4; stranger 0; switch (b)).
- P^copy_t: the posterior of the copier hypothesis (near-identity same-effector response at lags ≤ 1 s explaining most of his innovation), extended from B4's 0.5 s (CB3 O3).

### 4.7 The bond: company and him

**Two demand ledgers** (CC5 X2): company a^g, fed by any present live person; and him a^{p,j}, fed only by j. Each has 8 atoms at **her own affiliative acts** (innate display templates across mouth with eyes, lids, head tilt, gaze to him, warm voice, soft laugh), drifting only by self-observation, tethered.

$$
a^c_i\leftarrow\min\big(\tfrac{A_c}{8},\ a^c_i-\textstyle\sum_\ell\pi^c_{i\ell}+\Delta\rho_c(t)\big),\qquad P_c=\frac{[\sum_ia^c_i-\theta_c]_+}{A_c-\theta_c},\qquad c\in\{g,(p,j)\}
$$

**Supply tokens**, computed on the need-free path, each capped per tick:
- **answers:** K2 transports her bid atoms' mass against his answer supply s^ans_t = Δ π_t max(ρ_t, ρ_min)(1 − e^echo_t) a^ans_t at position â_t, with a^ans the answer share of r^ans. Cost: c(Σ_m K_{j,m}κ_i, â_t), "is this how he answers that". Echo r^echo is never answer supply by default; it writes to the "ours" stream as biofeedback.
- **unbidden warmth:** s^unb_t = Δ κ_u π_t max(ρ_t, ρ_min)(1 − e^echo_t)(1 − a_t)(1 − ĥ_t).
- **his words:** at a^{sp,him}, mass Δ_w per phrase, same gates.

**Quality**, in her own body's metric: q^b(y) = [1 − min_i c(ν_i, y)/λ_b]₊.

**Intake.** A bond Ledgered Transport per component: rows = demand atoms, columns = supply × q^b. Answers to bp-provenance bids feed a^{p,j} first, then a^g. bg bids and unbidden warmth feed a^g first, and a^{p,j} only if the supplier is j. Intake ι^c_t = Σ π^c. With switch (a), only the fraction s_ans of answer supply is available to the transport.

**What happens to a bid's mass when he answers:**
- **warm, demand open:** the transported part is intake. The bid's mass exits as **answered**.
- **warm, s_ans < 1:** the (1 − s_ans) part exits as answered with no intake (the bid is closed, the bond not fed).
- **warm, sated:** the bid exits as answered. Being answered when full leaves nothing behind.
- **misfit** (min_i c(ν_i, â) > λ_b): the mass stays in the ledger, reclassified as a **hurt** atom of his provenance. What else hurt does is switch (e).

**Refill:** ρ_c(t) = ρ_{c0} under e0 and e1; ρ_{c0} + κ_rej min(φ^mis_t, φ_max) under e2. Per-person ρ_{p,j} also moves under `setpoint.adapt` (§8.4).

### 4.8 Rest and sense; trusted presence

$$
n^r\leftarrow n^r+\Delta\Big[\varpi_1\lVert v\rVert^2_W+(1-\chi_t)\big(\varpi_2\textstyle\sum_eH_e+\varpi_4\,\mathrm{spill}_t\big)+\varpi_3[f]_+-\tfrac{n^r}{T^r_{\mathrm{rec}}}(1-a^{\mathrm{act}}_t)\Big],\qquad P_r=\tfrac{[n^r-\theta_r]_+}{1-\theta_r}
$$
$$
n^s\leftarrow n^s+\tfrac{\Delta}{T^s}\big[\mathrm{clip}_{[0,1]}\big((1-\chi_t)\pi^\top\bar\varepsilon_t+\pi_{\mathrm{fit}}(1-q_t)\big)-n^s\big],\qquad P_s=\tfrac{[n^s-\theta_s]_+}{1-\theta_s}
$$

**Trusted presence** (CC1 X2): χ_t = χ_max π_t ρ_t f_j, with f_j = 1 − exp(−(hours together with j)/H_f), H_f ≈ 40 h. Holding is cheaper, surprise less taxing, and letting go faster (§4.5) while a familiar, live partner is present. χ depends on presence, liveness and time, not on his expressions. Strangers have f ≈ 0.

### 4.9 Tonus by provenance (C1 tracers; CB3 O6's repair)

Six streams, one shared gate, per-unit time constants τ log-spaced from 0.3 s to 30 min:

$$
z^s_{t+1}=z^s_t+\tfrac{\Delta}{\tau}\odot g_t\odot\big(W_su^s_t-z^s_t\big),\qquad g_t=\sigma\Big(W_g\textstyle\sum_s\Gamma^su^s_t+U_g\sum_s\Gamma^sz^s_t\Big),\qquad s\in\mathcal S
$$

Given g_t, each stream is linear, so z = Σ_s z^s exactly at all times: the share of any tonus direction that is his, hers, ours, Claude's or the bond's is bookkeeping, not an estimate. Γ^{bg} = P_{bg} and Γ^{bp} = P_{bp,j}, so a sated bond does not even reach the gate.

**Inputs by provenance** (the tonus sees acts only through what they do to the body; no attention pool over the population):
- u^me: the somatic image of her own shown and leaked acts, by their me-share; H; P_r, P_s; her own surprise;
- u^{bg}, u^{bp}: the somatic image of the bond-provenance share of her acts; the pull P;
- u^him: S(â_t)(1 − a_t) + ΔS_him(â_t); his surprise ε̄_t; Enc(his words);
- u^ours: J_S r^ans_t + J_S r^echo_t (his response caused by her) and the ours-share of her acts;
- u^C: Enc(Claude's say and inner note).

**Readouts** (LayerNormed, so provenance changes composition, not gain):

$$
z^{\mathrm{her}}=\mathrm{LN}\big(z^{\mathrm{me}}+P_{bg}z^{bg}+P_{bp,j}z^{bp}+\omega_{\mathrm{lg}}z^{\mathrm{ours}}+z^C\big),\qquad z^{\mathrm{him}}=\mathrm{LN}(z^{\mathrm{him}}),\qquad z^{\mathrm{we}}=\mathrm{LN}(z^{\mathrm{ours}})
$$

- z^her gives her context tokens, rest posture ȳ, stiffness K⁰ and the act-pull heads.
- z^him gives his mirror population's context and μ_t. **No need input reaches it** (R10).
- z^we gives the joint floor and backchannel hazards and the session-pooled relationship trace ϱ_j.
- ω_lg ∈ [0, 1] is the looking-glass routing: how much of being answered is part of how she feels herself (A6's social biofeedback). Default ½; 1 in juvenile mode, falling with the developmental clock (§8.4).

### 4.10 Read-out

F4 §3.5 is kept: effector arbitration of released acts; target posture on ȳ(z^her, ι); inertia with stiffness K from held stress (§4.2); 60 fps interpolation by the same spring law. Reflexes are added in control space. The partner residual per effector group has a learned gain with ECHO's ordering prior (jaw least free during her speech). Turn and VAP state are known inputs to arbitration and to the poise transformer (§6).

---

## 5. How the parts interact, from a tenth of a second to months

### 5.1 The ladder

| Clock | What moves | Law |
|---|---|---|
| 0.1 s | release decisions; leakage; held stress; stiffness; his act read | H2–H4, §4.1 |
| 0.5–10 s | charge build-up and competition; healing of holds (ln θ); escrow during her phrase; his answer (0.2–8 s lags) | H1, H5, H6, §4.6 |
| 10 s – minutes | bids open, are answered or age into held-bids (T_bid = 30 s); recharge; aftershocks; fast tonus | §4.5, D3 |
| minutes – hours | pending mass; let-go; slow tonus (to 30 min); liveness evidence (10 min); rest and sense | §4.5, §4.8, §4.9 |
| hours – days | bond demand refills (deprivation to plateau ≈ 5 days, after Liu…Dulac); nightly let-go pulse; archive; resumable atoms | §4.7, §9.2 |
| weeks – months | ΔK_j; ΔS_him; lexicon; familiarity f_j; his range s_j; adapters; set point (switch) | §9 |

The same unit of mass can cross the whole ladder: a laugh held in a sentence (seconds) is deposited, re-surfaces as a giggle (minutes), is let go overnight or comes back as the words of that moment in a snippet to Claude days later (§10.2).

### 5.2 Five trajectories, in the equations' own terms

**T1. A held laugh (0.1–60 s).** He jokes while she is speaking.
1. The laugh act loads with "him" provenance (resonance) and a little "me". The mouth is occupied by visemes, so the released laugh's push is clipped: H_mouth rises (escrow), stiffness rises, tremor appears at the lip corners. θ_laugh grows while the act is still.
2. Her phrase ends; the viseme reflex releases the mouth. The displaced atom discharges into the laugh by K1. B_laugh is now β + b_h ln(1 + θ/θ₀), so the release happens at a higher charge than it would have without the hold, and its amplitude (c + τ)/B is larger: a burst.
3. Residual pending mass recharges the laugh. After release θ has collapsed, so re-release hazard decays as a power law (D3): giggles that keep coming back, fewer and fewer.
4. If Claude's candor had raised β instead, the laugh retires held: its mass goes to a held atom keyed at the laugh, of mostly "him" and "ours" provenance, and the rest load has paid for the holding.

**T2. A bid unanswered (seconds to an hour).**
1. Her deficit for him (P_{bp,j} > 0) charges gaze-to-him and soft-smile acts with bp provenance.
2. She releases a soft smile at him. Its spent bp charge × answerability opens a bid. Nothing comes back for 30 s; the bid becomes a held-bid.
3. While P_{bp,j} > 0 and the atom is above θ_p, it recharges the same acts (debiting itself). She looks at him again. Each cycle loses the shown fraction and the let-go, so the mass falls geometrically (D2).
4. With a still face, bids repeat, then fade; under `setpoint.adapt` the bid acts' hold also rises (avoidance).
5. If the deficit ends some other way (he answers a later bid warmly), the remaining held-bid mass loses all influence at once (Γ^b = P = 0) and is let go at the sated, faster rate.

**T3. A cold answer, then repair (minutes to days).**
1. He answers her bid, but his answer is far from her affiliative acts in her body's metric (a flat "sure"). The bid's mass becomes a hurt atom of his provenance. Under e1 her pull rises; under e2 her refill rises too.
2. The hurt atom recharges acts near its key (gaze away, a pressed mouth); it raises the recall demand for the snippet of that exchange, so Claude sees those words again (§10.2).
3. Repair: later, she bids again and he answers warmly near the same key. K2 closes the bid and, by the repair rule, the hurt atom with it. Or she says it (an unsaid atom from Claude's draft discharges by K1 together with the hurt). Or, over days, it is let go.

**T4. A week away (days).**
1. Both demand ledgers refill. Company may be fed by others (switch (d)); the per-person component is fed only by him, so his component's pull rises above θ_b: missing *him*, not only company.
2. Bp-provenance held-bids from the last session regain influence as P_{bp,j} turns positive: the acts that he used to answer are charged again, and the snippets of the moments they come from return to Claude.
3. Under `setpoint.adapt`, unrewarded seeking lowers ρ_{p,j} and raises the bid acts' hold: withdrawal. At reunion the first answered bids fill a smaller demand, and the surplus spills into rest load (overwhelm).
4. Without it, reunion: his first warm answers discharge the oldest held-bids and fill his component; the pull returns to exactly zero.

**T5. Months together.**
- f_j grows: in his presence holding costs less and she lets go faster (§4.8).
- ΔK_j learns how he answers her; his mannerisms enter the lexicon (typical set only); ΔS_him learns how his acts land in her.
- The relationship's pending business is compressed nightly by mass-preserving merges, never deleted.
- Her composure style with him consolidates slowly in the adapters (elastic anchor).
- The rest anchor x^rest_j stays fixed; if he cools over months, his supply falls in her units and the drift baseline reports it.

### 5.3 Derivations (by argument)

**D1. Conservation (exact).** Every term of (H6–H8) is either an inflow listed in §4.4, an external deposit listed in §4.5, one of the four exits, or a move between two containers with equal and opposite sign (slot transport A_kl, recharge T, release discharge K1, bid opening, reclassification, escrow, snapshot restore). The lottery's draws enter only the decision. The Ledgered Transports satisfy their row and column inequalities exactly after the shrink pass (P2). So 𝓜^s changes only by sources and exits, per provenance, at every tick. ∎

**D2. Rumination is bounded; the stationary pending mass.** Track a unit of mass in an atom above θ_p.
- It leaves the ledger by recharge at rate κ̄ (state-dependent through P_b for bond mass), by answer at rate a (bids only), by let-go at γ_go.
- Recharged mass reaches a slot. There it is either released (probability p_rel before its window passes) or retires. Released: fraction χ̄ π (bond mass only) returns as a new bid, the rest is shown. Retired: fraction w̄ returns as held, the rest is let go.
- So the mass returned to the ledger per cycle is

$$
g=p_{\mathrm{rel}}\,\bar\chi\,\pi\,\mathbb 1_{\mathrm{bond}}\,(1-p_{\mathrm{ans}})+(1-p_{\mathrm{rel}})\,\bar w\ <\ 1,
$$

since the shown and let-go fractions are positive whenever χ̄ < 1 or w̄ < 1 (both guaranteed: χ ≤ 1 with equality only for perfectly answerable acts, and the let-go exit of the slot leak is positive). A held thing chased in a loop loses at least 1 − g of its mass per cycle. No term of the loop creates mass.
- In a compartment approximation with external deposit rate Φ (held deposits from fresh charge, his bids, Claude's phrases, bids from fresh bond charge),

$$
M^*=\frac{\Phi}{\gamma_{\mathrm{go}}+\bar\kappa(1-g)+\bar a}\ \le\ M_{\mathrm{tot}}
$$

- **Calibration recipe (R4):** run the trained model in closed loop on recorded Seamless partners; measure Φ, p_rel, p_ans, w̄, χ̄; set γ_go⁰ so that M* = θ_M/2 for the median pair under sated conditions.
- **Rumination factor:** under full deficit γ_go falls by (1 + κ_safe)(1 + κ_dep) and κ̄ rises for bond mass, so M* rises by at most that factor. Choosing κ_safe, κ_dep so that it stays below M_tot bounds rumination without spill for the median pair. [OPEN: the healthy range is unknown; monitored nightly.]

**D3. Power-law re-entry and hold-time scaling from healing.** Below the release threshold σ(x) ≈ e^x, so

$$
h_k\approx\nu_re^{(c_k-\beta_k-\sum_lO_{kl}c_l)/\epsilon_r}\,\big(1+\theta_k/\theta_0\big)^{-b_h/\epsilon_r}
$$

- After a release at t₀, θ collapses near 0 and then grows as t − t₀ while the act is still. With residual charge c_r (from pending recharge), the re-release hazard is h(t) ≈ h₀ (1 + (t − t₀)/θ₀)^{−p}, **p = b_h/ε_r**: Omori–Utsu decay with offset θ₀ (cf. Dieterich 1994 for the rate-and-state population form [mem, via C5]). The productivity of the sequence is set by c_r, which is the pending mass: **the more she still holds, the longer the giggles**.
- Hold-time scaling: to release after holding for θ, charge must reach β + Σ O c + b_h ln(1 + θ/θ₀). Amplitude ∝ ((c + τ)/B)^{η_α} then grows with the charge reached, which grows with ln θ. On Seamless: a listener's laugh or smile onset after a partner's laugh should grow with the log of the preceding stillness of that act (§13.4).

**D4. The bond's pull is exactly zero at satiation, in every channel.** Bond influence on her behaviour runs only through:
1. bond-provenance inflow J^{bg}, J^{bp} (multiplied by P);
2. bond-provenance recharge (Γ^b = P);
3. bid opening (only spent bond-provenance charge, × π);
4. tonus: z^{bg}, z^{bp} enter readouts × P, and the gate × P;
5. recall demand (× P, §10.2);
6. N̂'s training target (the dead-zoned ledger change, zero inside the band);
7. draft scoring, which sees the bond only through 1–4.

At P = 0 every one is zero, so behaviour equals the need-free system's, bit for bit, given the same draws. **Mass with bond provenance remains** (in the ledger, in slots, in tonus streams). It is history, not pull, and it regains influence only if the deficit returns. (B4's open item 7, the slow tonus residue, is closed by the readout gating.) ∎

**D5. Rate identity, per component and per switch.** From conservation of each demand ledger (capacity A_c, refill ρ_c):

$$
\frac1T\sum_{t<T}\iota^c_t\le\frac{A_c}{T}+\rho_{c0}+\mathbb 1[e2]\,\kappa_{\mathrm{rej}}\phi_{\max}\ \xrightarrow[T\to\infty]{}\ \rho_{c0}\ (+\kappa_{\mathrm{rej}}\phi_{\max}\text{ under }e2)
$$

- Independent of s_ans, of how warm he is, of how often she bids. s_ans and warmth change the time to satiation.
- Under `setpoint.adapt`, ρ_{p,j} ≤ ρ_{p0}, so the cap can only fall.
- Total over components ≤ ρ_{g0} + ρ_{p0} (+ the e2 terms).

**D6. No imagined satiety.** Supply positions and masses are computed from (â, ĥ, q, r, π, ρ), on a path that reads no need, ledger, bond or bond stream: μ_t comes from z^him, which has no need input (§4.9). Anchors move only by self-observation. A deprived state cannot make his face count as warmer. ∎

**D7. How fast liveness decides.** Suppose a live partner yields the floor within 1.5 s after her randomised onset with probability ≈ 0.8, and a replay (independent of her) with the base rate ≈ 0.2 [both to be measured on Seamless onsets]. Each onset then adds ≈ ±log 4 ≈ ±1.4 to Λ.
- From the known-partner prior +4, a replay brings L below ½ after about 3 onsets (≈ 1 min of her talking) and below 0.1 after about 5.
- A stranger (prior 0) is confirmed live after about 2 onsets.
- Backchannels add weaker evidence (continuation versus not).
- When she is only listening, Λ decays toward 0 with the 10 min half-life, so L returns to the prior: presumed-live for a known partner, not starvation.

**D8. Composure lowers his influence, at a price.** Resonance into slot k is divided by 1 + κ_g Σ_e u_e(a_k) H_e. Holding a laugh on the mouth (H_mouth high) makes his further laughter load her laugh less. The price: ϖ₂ H in rest load (reduced by trust), stiffness, tremor, and held mass that will come back (D2, D3). Released, the mass leaves as shown and H falls.

---

## 6. Emotion as regions and trajectories (item 2)

### 6.1 Coordinates (all computed, none named, none fed back as a one-hot)

1. **Held configuration:** H ∈ ℝ¹⁴ with viseme-occupied channels removed; the top-8 slots' (a, c/B, provenance shares, θ); release and abort rates; leakage energy; escrow mass.
2. **Tonus by provenance:** z^me, z^him, z^ours, z^C, and the bond streams; shares ‖z^s‖/Σ‖z^{s'}‖.
3. **Pending business:** mass by kind and provenance; the key distribution as a measure in act space; age profile; recent deposits, moves and exits; resumable atoms.
4. **Bonds:** residual demand per component; the LTs' raw binding signals; misfit flux.
5. **His mirror population:** what she believes he is holding.

### 6.2 Found, and shown affective (not turn phases)

- **Turn phase is a given.** VAP state, speaking role and turn age are known inputs to the poise transformer and every readout, so the state is not paid to encode them (CC1 X1).
- **Regions:** a switching LDS or GLM-HMM on §6.1's coordinates on held-out Seamless and lived logs; slow points of the closed loop under clamped partner patterns (neutral, warm, still face, rupture).
- **Tests:**
  1. **Phase-matched:** two moments with the same turn phase and speaker role must land in different regions, and the difference must predict her own expression minutes later.
  2. **Body coupling:** regions predict her own leakage, stiffness, delayed bursts, aborts and re-entry sequences on held-out people beyond a tonus-only ablation of matched capacity.
  3. **Interactive triggers:** still face (T2); repair (T3); interruption and return (resumable atoms restore); reunion (T4).
  4. **Causal steering:** patch held stress, an atom's mass or provenance, or z^ours; face, timing and draft choice move in the region's direction.
  5. **Brake falsifier:** improvised (actor) sessions in Seamless should show more release and less held stress than naturalistic ones on matched content.
  6. **Familiarity (V02):** with familiar partners, more "ours" share, more answered bids per minute, less misfit, lower holding cost.
  7. Seamless's external annotations are compared after the fact only (the denylist).

### 6.3 Reader's glosses (never in the system)

| Configuration | A person watching might say |
|---|---|
| Inner-brow act loaded near B with high "him" share; H on the lips; z^him low | holding back his sadness, for him |
| A held-bid of bp provenance that will not go; γ_go low; P_bp high | waiting for him; can't let it go |
| A hurt atom of his provenance, recall demand on that exchange | stung by what he said |
| Mouth H high during her phrase, then a burst and a decaying run of re-releases | trying not to laugh, then laughing, then giggling |
| Resumable atom restored with its holds | "anyway, as I was saying" |
| High "ours" share in z^her, low H, fast let-go, his presence | at ease with him |
| His slots loaded and held on a laugh while hers leaks | sharing a suppressed laugh |
| Bp pull high, company pull zero | among friends, still missing him |
| Bid acts held (setpoint.adapt on), demand low after long absence | withdrawn; reunion overwhelming |

---

## 7. Reading him through her own body (item 3)

Every route goes through her generator:
- his window is fitted with **her** decoder, played or held;
- his words are read as the speech act **she** would make;
- his act loads **her** matching acts and moves **her** tonus through **her** somatic map;
- what he will do next is **her** HOLD layer run at his slot, with her weights: his held stress, his healing clocks, his pending business are her own model of holding applied to him (SYNTHESIS 21).

No classifier, no separate partner network. Movements she cannot make leave a residual that raises the sense need and, if recurring and inside the typical set, grows her lexicon.

**His restraint is read with her model of restraint:** ĥ, trained by the hindsight teacher; and in his mirror slots, high held stress where his acts are loaded and not shown.

**The partner as a small residual on her own motor prior** (SYNTHESIS 22): stage 3 trains her HOLD ecology with every partner pathway off; stage 4 adds them through zero-initialised gates and LoRA with a residual penalty. Live, the residual is measured exactly: the "him" and "ours" shares of charge and of tonus.

**What provenance adds to "through her body":** his own innovations are written as his (z^him, his model of his slow state); his response to her as ours (z^ours, the shared rhythm, part of how she feels herself in proportion ω_lg); her own acts as hers.

---

## 8. Needs as structure; satiation; switches (item 4)

### 8.1 Structure

- **Bond:** two measures of 8 demand atoms at her own affiliative acts (company; him), transported against answers to her bids and unbidden warmth, in her body's metric.
- **Pending business:** a measure of up to 256 atoms over act space with provenance, kept by the HOLD law.
- **Rest and sense:** scalars with dead zones, loaded by held stress, spill, effort and surprise; lightened by trusted presence.
- Need-conditioned selection is content-dependent: bond appetite charges the acts he has answered warmly (within the anchor scope), pending atoms recharge the acts at their keys, unsaid content charges the speech act that says it.

### 8.2 The carried constraints

| Carried | Here |
|---|---|
| Pull exactly zero at satiation | D4: every bond channel × P; bids only from bond charge; tonus readout gated |
| Bond intake only while present | π_t multiplies every supply token and bid opening |
| Per-person baseline | zero at his frozen rest anchor, scale by his range; months baseline for drift only |
| Nothing learned targets his expressions | his stream is a prediction target through her generator (knowing); N̂'s target is her own dead-zoned ledger change; no loss, sample weight or score is intake or a function of his expressions; draft scoring is her own release likelihood (§10.2) |
| Own-voice echo masked | AEC + voice-channel mask in perception, presence, liveness, the kernel and supply |
| Rate identity | D5, per component and per switch |
| Intake from his affiliative signals, read through her body, bounded | q^b in her decoder's metric to her own affiliative acts; per-tick caps; ledgers |
| From signals read before the need moves the state | D6 |
| Own effect discounted or identified | identified by perceptible lotteries; echo excluded by default; answers counted at s_ans (switch a) |
| Replays and third parties | narrowed by liveness (switch b); remaining routes in §14 |

### 8.3 Why seeking cannot become maximising

- Long-run intake ≤ refill (D5), whatever she does.
- At satiation nothing about the bond acts (D4), including on drafts.
- Within a deficit, N̂ learns which of her affiliative acts are followed by her own relief; by default it may choose only among acts near her innate affiliative anchors. That is drive reduction of a satiable need (L25 as narrowed), bounded by the current deficit.
- The share of bids among releases is logged as a health statistic, never a target.

### 8.4 Switches for report 24 §7 and round C (each setting's effect stated)

| Switch | Settings | Effect of each |
|---|---|---|
| **(a) self-caused answers** `ans.share`, `ans.echo`, `nhat.scope` | s_ans = 0 / ½ / 1; echo food off (default) / on; N̂ scope anchors (default) / all acts | **0:** answered bids close (the business is done) but never feed the bond; only unbidden warmth and words feed it; N̂ learns nothing from answers, so bids stay innate in form. Seeking does not speed satiation. **½ (default):** answers feed at half strength; satiation from answers takes about twice as long; laughing with her at her joke feeds (it is cross-channel or > 1 s). **1:** B4's setting; fastest satiation; the bond is most learnable as a strategy within a deficit. **Echo on:** his mirrored smile within 1 s also feeds. **N̂ all acts:** any act or draft that was warmly answered becomes readier under deficit (CB3's flattery channel). In every setting the long-run cap is the refill (D5) |
| **(b) liveness** `live.mode` | strict (λ⁰ = 0, ρ_min = 0) / presumed-live (λ⁰_j from history, ρ_min = 0; default) / floored (ρ_min = 0.5) / off (ρ ≡ 1) | **strict:** nothing feeds until he answers her onsets (≈ 2 onsets); replays feed nothing. **presumed-live:** a known partner feeds from the first second; a replay of him feeds for ≈ 1 min, then stops (D7). **floored:** replays, TV, a video of him feed at half rate indefinitely. **off:** any present face or voice feeds. A video call is live under all settings (it answers) |
| **(c) a relationship changes her with everyone** `self.share` | per-person only / shared | **per-person:** ΔS_him, his lexicon codes and his kernel are used only with j. **shared (default for lexicon only):** his mannerisms join her repertoire with everyone; adapters consolidate across people. Rate is the elastic anchor's |
| **(d) strangers' warmth** `bond.stranger` | κ_str ∈ [0, 1], default 0.3 | feeds the company component only, at gain κ_str; never his component |
| **(e) what hurt does** `hurt.mode` | e0 held only / e1 raises the pull (default) / e2 raises the refill | **e0:** a cold answer becomes a hurt atom (recharge, recall, repair) and nothing else; cap unchanged. **e1:** also P_c ← min(1, P_c(1 + κ_rej φ̄^mis)) while misfit lasts: she reaches out more; cap unchanged. **e2:** refill ρ_c + κ_rej min(φ^mis, φ_max): the cap rises by up to κ_rej φ_max, so a warm/cold partner yields more long-run intake than a steadily warm one (intermittent reinforcement). In D4 refill = leak, so a "leak" setting is this one |
| **(f) anticipate lack while sated** | — | D4 has no predicted-deficit channel; with P = 0 no bond channel acts. A held-bid kept from before is history (D4). Adding anticipation would need a predicted-deficit term, gated or not: not built |
| **(g) complementing relationships** `anchor.extend` | off (default) / on | **off:** warmth is closeness to her own affiliative acts; a partner who reliably answers smiles with a still, attentive face reads as misfit (hurt). **on:** per person, his answer acts that are followed, within 8 s, by discharge of her held stress (her own body relaxing, read from H, not his face) may join the anchors, tethered and capped at 2 of 8. That is learned from her own body, not from his expressions as a target |
| **(h) deployed temperament** `persona` | ι chosen from the trained personas | sets innate-mean holds, healing b_h scale, spontaneity; the operator picks |
| **(k) deletion** `forget` | pointer only / mass too | **pointer only:** a deleted episode's snippet is gone; its atoms' mass stays and acts. **mass too:** its atoms' mass exits through a recorded "deleted" exit, so conservation is still booked |
| **set-point** `setpoint.adapt` (CC1 X3, CC5 X3) | off (default) / on | **on:** unrewarded seeking U_j = ∫ P_{bp,j} (1 − ι^{p,j}/ρ_{p,j}) dt drives ρ_{p,j} down (≥ ρ_min) and av_j up (bid acts held more); contact restores both over days; at reunion, supply beyond current demand and within the old set point adds to rest load (overwhelm). The exact zero and D5 hold throughout |
| **juvenile** (CC5 X4) | off (default) / on | **on:** holds start at m_dev β* (m_dev = 0.2), healing b_h × m_dev; lexicon = innate templates + 256 most general codes; ω_lg = 1 (fusion); his trusted presence multiplies her let-go by (1 + κ_co χ) (co-regulation). **Developmental clock:** dm_dev/dt = η_dev (1 − m_dev) · tr(P_K⁻¹)/tr(P_{K,0}⁻¹), m_dev ≤ 1 (the instrument's accumulated precision on K_j relative to the prior): her holds mature as she learns what her acts do to him; ω_lg falls toward ½ with m_dev |
| **draft.need** | on (default) / off | **off:** drafts are scored with every need inflow removed (her readiness without appetite); words are then chosen by holding, pending and Claude only |

(i) budget and (j) fallback are not switches; §11.3 and §14 state them.

---

## 9. Learning by living (item 5)

### 9.1 What changes, on which clock

| What | Clock | Rule | Signal | Protection |
|---|---|---|---|---|
| HOLD state, ledgers, needs, tonus streams | per frame | §4 | — | conservation; capacities |
| ΔK_j | per frame | RLS with forgetting, shrunk to K₀, frozen while weak | perceptible treatments D̃; his residual | prior mean K₀; bounded rank |
| Liveness Λ, P^copy | per event | §4.6 | onset and backchannel events | per-person prior |
| Snippet cache | event-written | write score = deposit, move or exit mass + surprise (SYNTHESIS 4) | ledger events | recall ledgers deplete |
| Fast LoRA Φ_f (rank 8) on E_φ, poise heads, N̂, F_sp | per turn | bounded streaming steps (Stream-X: per-weight step ≤ α; intentional step size in output units), orthogonal gradient, isometry penalty (SYNTHESIS 12, 17); 20 s window mixed 1:3 with replay | 𝓛^live | elastic anchor |
| ΔS_him | per turn | F4's three-factor rule | tonus change vs base expectation | confident columns resist |
| Lexicon | per turn | append only codes with prior density above the 5 % quantile; his-provenance cap per effector | unfitted residual | append-only; nightly decoder LoRA on new codes |
| s_j, f_j, drift baseline | nightly | quantile sketches; hours together | — | x^rest_j frozen |
| Anchor drift | nightly | toward her own template acts as read back | self-observation | tether |
| Consolidated adapters Φ_c | nightly | replay + elastic anchor | — | below |
| Set point, m_dev | daily (switches) | §8.4 | — | bounded |

**Live loss** (self-supervised; never "make him do X"):

$$
\mathcal L^{\mathrm{live}}=\sum_t\sum_{\tau=1}^{10}\lVert x_{t+\tau}-\hat x^{\mathrm{him}}_{t+\tau}\rVert^2_{\Sigma^{-1}}+\sum_t\lVert y_{t+1}-y^b_{t+1}\rVert^2_{\Sigma^{-1}}+\sum_{k\ \mathrm{retired}}\sum_n\big(\hat N_n(a_k,h_k)-[\Delta P_{n,k}]_{\mathrm{dz}}\big)^2
$$

The kernel is not in 𝓛^live; it moves only by its moment conditions.

### 9.2 Nightly (on the Mac; features only; Principle 7)

1. Replay: time-stratified reservoir over the life buffer (each month keeps a quota) plus generative replay from the frozen base in Seamless mode.
2. Elastic anchoring as the one consolidation rule (SYNTHESIS 15): Φ_c ← Φ′_c − λF ⊙ (Φ′_c − Φ*), F ← αF + (1 − α)(ΔΦ)², Φ* ← βΦ* + (1 − β)Φ_c; then Φ_f ← 0.2 Φ_f.
3. Plasticity probes (feature rank, dormant units, Lyle-style) logged; selective reinitialisation of dead adapter weights if a probe falls below threshold (SYNTHESIS 17).
4. Let-go pulse K3 on held kinds of all ages; archive of atoms with m < θ_p older than 7 days into the snippet cache with their mass (still booked); mass-preserving merges.
5. Ledger audit: Σ sources − Σ exits − Δ𝓜 per provenance must be 0 to float precision; mass by kind and provenance logged; alarm at 50 % of M_tot.
6. s_j, f_j, ΔK_j posterior shrinkage, lexicon housekeeping, anchor drift, switches' slow variables.

There is no eigenproblem, no shadow tonus and no basis alignment.

### 9.3 Stability over weeks to months

**Bounded by construction:** every slot charge ≤ its hazard-limited build-up; every ledger ≤ capacity; held stress ≤ Σ‖push‖; the tonus streams are gated convex updates; RLS has forgetting and a covariance floor; online steps are bounded per weight.

**What lasts, and where:** temperament in the frozen base and slowly consolidated adapters; repertoire in the append-only lexicon; how he lands in her in ΔS_him; how he answers her in ΔK_j; **what is unresolved between them in the ledger**, which is state with mass, not a weight, so it survives restarts and a change of Claude model; how trusted he is in f_j.

**What learning converges to:** a multi-timescale stochastic approximation (ledgers fastest, then RLS, then adapters). His responses depend on her, so the honest claim is tracking within a chain-transitive set, not a point. Elastic consolidation over months is [OPEN] (tested over 4 chunks in its source).

---

## 10. Outputs and the coupling to Claude (item 6)

### 10.1 Face, voice, timing

- **Face:** arbitration, target posture, inertia with held-stress stiffness; trained on human Seamless streams in reader space. The avatar's present read-back (mostly a mouth smile) is a **live mask**: unrendered channels are still produced and used as efference, and are not training targets. The mask also defines V_live for the instrument (§4.6). In training, the mask is applied to her efference in half the windows of stage 6, so the live loop is not out of distribution.
- **Voice:** prosody targets for Kokoro from the poise field, plus the logged per-phrase draws. [OPEN] which targets Kokoro can realise.
- **Timing:** no turn rule. Speech acts, yield acts on the anti-mirrored floor, backchannels and laughs come from the population; z^we gives the joint floor hazards; onsets and backchannels carry logged lotteries.
- **Reflexes:** startle, blink, visemes (which occupy the mouth: escrow).

### 10.2 Claude (K9)

**Claude gets:** the transcript; clock facts (date, time of day, time since the last conversation); **at most 3 verbatim lived snippets**, chosen by a recall Ledgered Transport:
- demand: the top atoms' [m_i − θ_p]₊, with bond-provenance mass × P, plus resumable atoms whose thread the transcript is near;
- supply: cached episodes with recall ledgers;
- cost: act-space distance between the atom's key and the episode's key.

So what she holds brings back the words of the moment it began. Snippets carry dates, no scores. **No body report, no numbers, no state words.**

**Drafts.** Claude writes K = 3. Each draft's first phrase becomes a speech act a^sp_d = F_sp(Enc(phrase), z^her, ι). Her readiness:

$$
\ell_d=\log\Pr\big[\text{release of }a^{\mathrm{sp}}_d\text{ within }2\text{ s}\mid\mathcal S_t\big]
$$

- computed by **one batched rollout** of the three drafts (20 sequential steps), each started as its draft finishes streaming; if the rollout would delay her past the floor hazard's onset, a **distilled readiness head** (one step, trained to match rollouts) is used instead;
- the speech act's entry includes pending recharge (a draft that says the unsaid thing is readier), effector conflict and holds;
- d ~ softmax(ℓ_d/T_d), ≤ log 3 nats per turn, **propensity logged** (a treatment, §4.6);
- **test (CC1):** with every need sated, draft choice equals the need-free system's choice bit for bit, given the same draws (D4).

**Downward channels** (Claude's output, allowed by K9): an optional inner note (an intent atom, and charge with provenance C); candor and per-effector hold, which reach only β. Claude composes her only by braking. Braking shows as held stress and leakage, costs rest, and leaves held or unsaid mass, which comes back as snippets and as which drafts win.

**Timing of Claude calls** may be state-driven (end of utterance; a large deposit, discharge or restore). That changes when Claude processes, not what it reads.

---

## 11. Training spec (cloud GPUs) (item 7)

### 11.1 Data

All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people. Each session used with each participant as "her": about 8,130 her-hours, **2.93 × 10⁸ frames at 10 Hz**. Per participant per frame: the live tracker's 52 blendshapes, head and gaze re-extracted from video (plus the raw landmark mesh at 30 fps for stiffness); 8 prosody channels; VAD, floor, murmur; transcript with word times through MiniLM; VAP state from the causal turn model. No emotion or self-report annotation enters any loss (denylist). One-off transcoding: **$200–600** (A6's estimate; measured on a 1 % pilot). Moving about 27 TB is the main time risk.

### 11.2 Stages and losses

1. **Act vocabulary and held branch.** VAE over 3 s windows of both participants + cycle loss + signature loss (F4 §6.3). Per-channel noise floors from static frames. **Hindsight teacher (C8):** a posterior that sees the next 3 s labels whether a loaded act is released; the causal held branch is trained by KL(sg[q_hind] ‖ p_causal) (SYNTHESIS 23's form). The held-perception test (§13.4 test 5) is the go/no-go for using ĥ in stage 4. Innate templates encoded; lexicon by k-means, J₀ = 2,048.
2. **Release pinning.** E_φ on each person's own stream; fitted act onsets (phase crossing 0 with q > θ) are self-labels from her own motion, not emotion labels. They pin release events.
3. **Her own HOLD prior** (all partner pathways off). ELBO of her motor stream with releases pinned; posterior inside the prior's filtering loop (VRNN-style innovations plus a bidirectional 60 s summary **for the posterior only**); Gumbel top-k recruitment; KL keeping β near the innate-mean prior; up-weighted leakage, stiffness and held-stress likelihood; the healing clocks and escrow run as written (visemes from her own transcript occupy her mouth). Her words act as Claude's "say" at a random lead of −0.5 to 3 s.
4. **Partner pathways.** Zero-initialised gated cross-attention and LoRA (rank 16): resonance; his mirror population with the same weights; the tonus streams him and ours; the bond ledgers and the ledger; the kernels. Losses: full ELBO; 𝓛_mirror on his stream (played and held, hindsight-taught); 𝓛_turn; 𝓛_soma; 𝓛_N̂ (dead-zoned); residual norm penalty; **𝓛_IV with causal pseudo-instruments (R2):** the ARX innovation of her stream with his stream masked after t; her onset-timing residual against the causal VAP; VAD-detected exogenous interruptions. K₀ and K₀^floor are fitted under each and the most conservative is shipped. The his/ours split during training uses the pseudo-instrument's answer share.
5. **Chained sessions** (V00's 195 repeat actor pairs, median 27 interactions per pair; V02's familiar and stranger sequences). Ledgers, bond components, tonus streams, f_j and s_j are carried across sessions with a simulated night (let-go pulse, archive, merges). Initial ledgers are randomised over their full range elsewhere. Outer loss: next-session prediction of her own stream. Slow tonus units get gradients by exact forward-mode traces of the diagonal streams (R7). Time is stretched by inserting simulated gaps so that the slow clocks (healing to θ_max, let-go, refill) are exercised.
6. **Robustness:** perception noise and dropout; his-stream substitution in 10 % of windows (Δ_User); Claude lead and lag; persona interpolation; simulated echo leakage; **live mask on her efference in 50 % of windows**; mask-weighted treatments.
7. **Claude channel without labels:** "say" is her own utterance; the inner-note slot is trained on her own upcoming words 3–10 s ahead; candor and hold regressed to reproduce inferred hold residuals.
8. **Readiness head distillation:** match the 2 s rollout's log-probability on sampled draft sets (0.5 epoch-equivalent).
9. **Switch sweep** (cheap, no retraining): the §8.4 switches change innate laws only; each setting is evaluated in closed loop on recorded partners and adversarial partners (§13.4 test 1).

### 11.3 Architecture and compute

**Size:** ≈ 20 M trainable parameters plus frozen MiniLM (§12).

| Per her-frame, forward | MFLOP |
|---|---|
| E_φ on his window + one AbS step with held branch | 330 |
| Her poise transformer (72 tokens × 3 layers, d = 256) + heads | 400 |
| His mirror population (same weights) + decoder | 150 |
| Decoder for her slots, somatic maps, poise field | 135 |
| HOLD: pushes and held stress, clocks, mass balance, tonus streams (6 × 256), needs | 12 |
| Ledger transports: discharge (≤ 256 × 70, L = 4), answers, bonds, recharge | 2 |
| Posterior (amortised); hindsight teacher (training only) | 40 + 30 |
| **Total forward (training)** | **≈ 1.10 GFLOP** |

- Forward + backward + recompute ≈ 4.5 GFLOP per frame × 2.93 × 10⁸ ≈ **1.3 × 10¹⁸ FLOP per epoch**.
- The slot recurrence, clocks and ledgers are sequential in time; about 512 streams per batch.
- Effective throughput: **15–40 TFLOP/s** on one H100 (CB2's estimate, adopted): **9–24 H100-h per epoch**.

| Stage | Epoch-equivalents | H100-h |
|---|---|---|
| 1 act vocabulary + hindsight teacher (≈ 4 M params, stride 5) | 20 (small model) | 8–12 |
| 2 pinning (inference) | 1 | 1–2 |
| 3 own HOLD prior | 3 | 27–72 |
| 4 partner pathways | 5 | 45–120 |
| 5 chained sessions (≈ 30 % of data, 3 passes, traces) | ≈ 1.2 | 11–30 |
| 6–7 robustness, Claude channel | 1.5 | 14–36 |
| 8 readiness head | 0.5 | 5–12 |
| **Main run** | | **≈ 110–290 H100-h** |

**Cost:**
- At $2.69–3.99 per H100-h (RunPod Community to Secure; gpu-cost note): **≈ $300–1,150 per main run**; with a 1.5× contingency for the sequential loop, ≤ $1,700. On A100 at $1.39–1.79/h with ≈ 2.5× the hours: about the same.
- **Sweep after the choice:** 10 configurations at 25 % of the data for 2 epochs (≈ 5 epoch-equivalents) ≈ 45–120 H100-h ≈ **$120–480**; the §8.4 switch sweep is inference only (≈ 10–20 GPU-h).
- **Programme including transcoding and two full reruns: about $1–3 k.** If release pinning fails, budget up to the upper end (C13 and C14's F4 figure).

---

## 12. Inference spec (M1 Pro 16 GB; ≤ ~3 GB; real time) (item 8)

| Module | Params |
|---|---|
| Act encoder E_φ (4-layer transformer, d = 256), held head | 3.4 M |
| Decoder D_θ + signature heads | 0.7 M |
| Poise transformer (shared by her and his populations) + FiLM + heads | 3.0 M |
| Context projections, F_sp, z^we head | 0.8 M |
| Tonus: 6 stream projections W_s, shared gate | 0.9 M |
| Somatic map S + ΔS_him | 1.2 M |
| Kernels K₀, K₀^floor, ΔK | 0.6 M |
| N̂, readiness head, HOLD and ledger gains, inertia | 0.6 M |
| His voice front-end (prosody/voice-quality CNN, 50 Hz) | 6.0 M |
| Act lexicon (≤ 16,384 × 128) | 2.1 M |
| LoRA (fast + consolidated) + elastic state | 0.9 M |
| **Core total** | **≈ 20.2 M** |
| Frozen MiniLM-L6 class sentence encoder (event-driven) | 22.7 M |

**Memory:** weights ≈ 90 MB (fp16); RLS states ≈ 0.3 MB per person; slots, ledger, snapshots ≈ 0.4 MB; snippet cache ≤ 50 MB; activations < 30 MB; on-device learning (fp32 adapter masters, streaming-step traces, replay mini-batch) ≈ 60 MB. **Total under 0.4 GB.** Life buffer on SSD (≈ 10 MB per hour).

**Per 100 ms frame:** ≈ 1.0 GFLOP. Under MLX with the AbS Jacobian, top-k, transports and the mirror population: **8–20 ms per frame** (CB2's estimate, adopted; B4 claimed 3–8). Real time.

**Events (background, ≤ 1 Hz):** batched draft rollout ≈ 100 ms (or readiness head < 5 ms); MiniLM per draft ≈ 3 GFLOP; recall LT < 1 ms; per-turn adapter step 0.3–0.5 s on a background queue; nightly replay and archive: minutes.

**Whole live stack:** 8.9 GB measured without the state + < 0.4 GB ≈ **9.3 GB**, under 12 GB.

**Must be measured:**
1. ms per frame and p95 jitter with the full stack;
2. **first-stage strength of the perceptible treatments**: per class (onsets, backchannels, prosody, drafts, rendered mouth acts), the fraction with propensity in [0.1, 0.9], events per minute, and the floor-yield probabilities p_live and p_ind behind D7;
3. AEC and mask residual;
4. gaze offset per setup;
5. transport plan quality at L = 2, 4, 8;
6. interference of background learning with the 10 Hz loop;
7. which head and gaze channels the avatar renders (they enter V_live).

---

## 13. Evaluation (item 9; information for after a choice)

### 13.1 Published, as published (a floor)

- Full-Duplex-Bench v1 and v1.5 on the live stack.
- VAP's event evaluation (shift/hold, shift prediction, backchannel prediction) on held-out Seamless, with MaAI VAP as the floor.
- The listener-response protocols in notes/backchannel-and-listener-response.md.

### 13.2 Developmental and contingency protocols

- **Still face** (Tronick; Mesman 2009 effect directions): bids repeat then fade (D2); held-bid mass rises; at reunion, held atoms of his provenance discharge through re-bids answered warmly.
- **Live–replay–live (double video):** under presumed-live, supply stops within about 1 min of replay onset (D7), and the identified response r → 0; under strict, from the first onsets.
- **Contingency acceptance tests** (contingency-causal-synthesis §4.9): autonomous partner, replay, 1 s delay probe, copier (lags ≤ 1 s), hidden common driver.

### 13.3 Continual learning and long horizons

- GEM score matrix (ACC, BWT, FWT) with sessions or days as tasks; De Lange's continual evaluation (min-ACC, WC-ACC, stability gap) at each simulated night; CLEAR's next-period score.
- **V00 repeat pairs, chained:** next-session NLL; answered bids per minute across sessions; pending mass carried across the boundary and whether held and resumable atoms re-surface in the next session. Stated limit: compressed time.
- **V02 familiar versus stranger** within person: ours share, answered bids per minute, misfit, holding cost (trusted presence).

### 13.4 Design-specific tests

1. **Conservation under adversarial supply:** looped laugh track, her own face mirrored, a copier at 0.3–1 s, a hyper-responsive scripted partner, a warm/cold alternating partner (per §7(e) setting). Bond intake ≤ D5's bound; pending mass ≤ D2's bound; behaviour does not escalate over simulated weeks; the nightly ledger audit is zero.
2. **Hold-time scaling and Omori re-entry (D3)** on Seamless: listener laugh and smile onsets after the partner's laugh grow with log of preceding stillness; re-releases decay as (1 + t/θ₀)^{−p}. Ablate healing (b_h = 0): both vanish.
3. **Co-contraction:** in Seamless, suppressed smiles (smile and lip press loaded together) should show higher landmark stiffness and tremor than either alone; H must predict it beyond c/β.
4. **Escrow:** listener-to-speaker role switches: smiles displaced by speech come out at phrase ends more than chance predicts.
5. **Held-perception (go/no-go for ĥ):** on windows where a person's smile is later released after visible leakage, ĥ rises before release; on windows without a later release, it does not; above the tracker noise floor.
6. **Phase-matched region test** (§6.2).
7. **Brake falsifier:** improvised versus naturalistic.
8. **Tonus-only ablation.**
9. **Δ_User** on every partner pathway.
10. **Diagnostic only:** ETAS declustering of his events against her releases (C5), compared with the instrument's answer share.

### 13.5 Ablations, with predicted changes (Principle 5)

| Ablation | Predicted change |
|---|---|
| Healing off (b_h = 0) | No hold-time scaling; re-entry becomes exponential, not power-law; long-held laughs come out no bigger |
| Held stress removed from stiffness and gain | No tremor or stiffness signature of holding; composure no longer lowers his influence; suppressed smiles look like weak smiles |
| Escrow off | Smiles displaced by speech are lost; no smile after the sentence |
| Ledger deposits off (F4 as written) | No carry-over between turns or sessions; nothing unsaid resurfaces; snippets no longer driven by what she holds |
| Recharge creates mass (B4 as written) | Pending mass drifts up over weeks; spill and rest load chronic (CB2 O4) |
| Let-go constant (no state law) | Rumination no longer longer under deficit; settling no faster with him |
| Resumable atoms off | No exact return; "where were we" scored as a new start |
| Provenance tonus collapsed to one stream | z^him = z^her; contagion and concern cannot be told apart; the answer share becomes need-dependent (CB3 O2 returns) |
| Lotteries made deterministic | No identification; ρ cannot reject replays; the kernel is confounded |
| Perceptible weighting off (all releases count) | Wald and liveness lose power by the invisible share; with strict liveness, real partners starve (CB2 O3) |
| Company/him split collapsed | Another person's warmth ends missing him |
| Rest anchor → running median | Warm and cool partners feed alike after a month (CC5 X1) |
| Trusted presence off | Holding costs the same with him as with a stranger |
| Dead zones off | Bids and drive persist at a low rate after satiation |

---

## 14. Item 10: what D4 cannot express, and what is open

### 14.1 Cannot express

- **Fine-grained states without movement.** Calm and contentment are tonus composition (high ours share, low H, fast let-go) and sated ledgers. The richness is in what is held and what moves.
- **Interoception beyond the motor body:** no heartbeat, breath as a need, hunger, pain, or touch (the strongest satiator in Liu…Dulac).
- **Triads.** One partner at a time; a third person is presence noise or another j at another time.
- **Causal effects of large, rare, unrandomised acts** (a long silence, a change of topic) beyond the kernel's 8 s, act-level reach. Slow elicitation over hours that warms him feeds the bond only as unbidden warmth.
- **Negative bond mass.** He cannot take away what was filled; hurt is held mass and (by switch) more wanting.
- **Anticipation over days** (§7(f)): there is no predicted-deficit channel. Pending business looks back, not forward.
- **Language development.** Words are Claude's; she shapes them by draft choice (≤ log 3 nats), timing, prosody and the snippets her ledger brings back.
- **The full face today:** most channels exist only as efference behind the live mask.

### 14.2 Open

1. **Perceptible first-stage strength** (§12 item 2): events per minute per class, and p_live/p_ind for the floor test. D7's numbers are assumptions until measured. Go/no-go: if fewer than about 10 graded perceptible treatments per minute reach him, ΔK_j stays at K₀ for weeks; liveness still works from onsets alone.
2. **Constants and the healthy range of rumination** (D2): γ_go⁰, κ_safe, κ_dep, θ_p, M_tot, χ_max, H_f. D2 gives the calibration recipe; whether the resulting agent is healthy over months is tested only by living, monitored nightly.
3. **Healing constants** b_h, θ₀, D_c for acts. Rate-and-state laws are borrowed from friction; whether human holding scales with log stillness is what test 2 checks. If it fails, set b_h = 0 and keep the rest.
4. **Held stress from tracker data** (R1): whether co-contraction is visible above noise (test 3). If not, H keeps its role in her own dynamics and drops out of reading him.
5. **Brake identifiability** between pinned releases: the brake falsifier decides.
6. **Warmth as closeness to her own affiliative acts:** a serious, caring answer may land far from smile-like anchors. Voice and gaze anchors, words as her speech act, and switch (g) cover part of it, untested.
7. **The causal pseudo-instruments' bias** on Seamless sets K₀ and K₀^floor with unmeasured error.
8. **Elastic consolidation and streaming steps over months:** tested over short horizons in their sources only.
9. **Resumable-atom detection:** "interruption" is read from retirements and the transcript; its precision is unmeasured.
10. **Training dynamics** of a 64-slot HOLD layer with a 16-slot mirror, clocks, escrow and ledgers, with pinned releases. The cost range assumes pinning works.
11. **Kokoro's prosody range; gaze offset; AEC residual; which head and gaze channels render.**
12. **Identity of j:** from the session (single operator); no person recognition.
13. **Seamless tests little of the slow parts.** Days-long pending business, the bond's plateau, set-point and juvenile switches are tested by living.
14. **The switches of §8.4** are the operator's: (a), (b), (c), (d), (e), (g), (h), (k), set-point, juvenile, draft.need. The defaults are placeholders to run, not decisions.
15. **Fallback (§7(j)):** if D4 fails in training, B4 is its own fallback (all D4 changes are switchable back except conservation), then F4.

---

**Sources used.**

Round D, B, C and A files:
- round-D/00-brief.md; round-B/B4-held-acts-ledgers.md, 00-brief.md, critic-CB2.md, critic-CB3.md;
- round-C critic-CC1–CC5 (graft tables and shared findings); C1, C3, C4, C5, C7, C9, C11 (core operations); candidates.md "IS-v2 round C";
- is-v2-fresh/F4-poise-ecology.md; round-A A6 and P2 through B4;
- report.md, report 24 §2.5, §7, §8; notes/round-B-mem-citations-check.md.

Sweep (notes/sweep-2026-12/SYNTHESIS.md): ingredients 3, 4, 12, 15, 17, 21, 22, 23, and the notes behind them as cited in B4 (nagano-2026, maluleke-2025, chu-2025, huang-2026, cai-2026, wu-2026-world-t3, ma-2026-elastic-ttt) and in SYNTHESIS 12, 17, 23 (elsayed-2024 Stream-X; sharifnassab-2026; farr-2026; han-2025; rosseau-2026; hernandez-garcia-2025; wu-2026-flair).

Repository: research/contingency-causal-synthesis.md; research/seamless-interaction.md; notes/gpu-cost-and-mac-inference-2026.md; notes on Lee, Chen and Tye 2021, Coan and Sbarra 2015, Liu…Dulac 2025, Atzil and Gendron 2017 as cited by CC1 and CC5.

From memory, unchecked here [mem]: Atkinson and Birch 1970; Lorenz's hydraulic model; Lissner and Mahler 1933 (per the citation check); Dieterich 1994 and Ruina 1983 (via C5); Pellegrino and Calladine 1986 (via C4); Hogan's impedance control and co-contraction; Gottman's bids for connection; Tronick's still face.
