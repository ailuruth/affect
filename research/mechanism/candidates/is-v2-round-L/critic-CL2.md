# Critic CL2, round L: L1 (braid), L2 (vortex), L4 (folded body)

Lens: mathematics, ML training, and the M1 real-time budget. Written 2026-12-01 under the sixth decision (strongest form; objections each with a repair; novelty; cost last; nothing averaged or ranked). I designed nothing in this round.

**Read:** round-L 00-brief.md; problem-internal-state-v2.md (the sixth decision and the last two sections); the REPLACEMENT PROCEDURE in round-A/00-critic-brief.md; round-E/pre-s7-fixes.md and its addendum; the round-H rows and shared findings in candidates.md and round-H-summary.md; the shared findings of rounds C–M in candidates.md. I read the three designs in full where they bear on my lens, and their parents and critiques through the round-H summary. I wrote my reviews before opening critic-CL1.md.

**Checks.** [cl2] marks a numpy 2.5.3 script I ran in /tmp/claude-0/cl2/ (l1form.py, l1form2.py, l1form3.py, l2l4.py). [alg] marks hand algebra. Everything else is the designer's figure, cited.

---

## L1, the Braided Dyad, fifth form (parent H1)

### 1. Strongest form

L1 is a recurrent state whose mixing law is the holonomy of a flat connection on the configuration space of moving strands: her channels and his channels, read in her body's coordinates. The braid of their paths decides where content goes. The new fact this round makes it a usable ML object. **The transport has its own conserved Hermitian form, H_μ**, so a closed braid is an isometry of content differences, and the gain of any braid word is at most √cond H_μ. That is a provable stability bound for a learned recurrent state. Most designs only monitor gain; L1 proves it, holding Σμ ≤ 0.9 per head.

The masses become a dial between three exact layers of order: windings (layer 1), the triple-order number J (layer 2), and routing by order (layer 3). Light crossing pairs route content by order; heavy pairs only rotate its phase. Gates written before the main run (G0′, G0″, G1) decide which rung the data pays for, and a ladder of exact sub-models (abelian, nilpotent-2, full) gives every rung a fair comparator inside one operation.

If it works, L1 alone can state, as a computed and checkable fact, "his kindness reached the memory of last time because she crossed that memory *after* the exchange with him." The memory then changes only by what the transport routes onto its ghost strands (reconsolidation by re-braiding). Exact zero is literal: the need is a memoryless head, her read-back enters through an efference copy, and need-indexed twins let wanting shape what is learned and recalled while staying exactly silent at satiation.

I fill one gap the designer left. The form need not be carried live (§0.2 (iii)). The gain bound is used as a nightly per-head certificate, and the U2 failure rule (lower the dial by 10 %) is exactly the control a training engineer wants.

### 2. Objections, each with a repair

**O1. The invariant form: reproduced. "Unique" holds on V₀ only (minor).** [cl2 l1form3.py] I rebuilt the pair-factor transport with palindromic steps (3,000 per loop) at the line configuration, with the adjacent full twists and Δ² as generators, and solved M*HM = H.
- Equal masses 0.3 (Σμ = 0.9): H restricted to V₀ has eigenvalues (0.149, 1), so it is definite, and √cond in the μ-weighted norm is **2.59**. L1 gives 1.6–2.6 for n = 3; this is the top of that range.
- Σμ = 0.6: 1.43. Masses (0.45, 0.35, 0.1): 2.07.
- With non-palindromic coarse steps (400 per loop) the solve is ill-conditioned and can return an indefinite form at Σμ = 0.9. U2 must use the palindromic factors and fine loops, as L1 says it does.
- Random 1,000-generator words keep the gain at or just under √cond (e.g. 1.42 against 1.43). At Σμ = 1 the gain runs past it (40 against 24, and 268 at equal masses 1/3), as stated.
- On the whole space ℂⁿ the null space is two-dimensional, not one: μμᵀ is always invariant, because μᵀG = μᵀ. It vanishes on V₀, so the form on content differences is unique up to scale, which is what the bound needs.
- **Repair:** state "unique on V₀". In U2, solve on V₀, so that the μμᵀ direction cannot mix into the numerical null vector.

**O2. Exact zero leaks through her own words (and her timing). Prop. L2 as stated covers only her face display.**
- The draft is chosen by log p(e(draft) | b_t), and b_t includes the need term. Her spoken words then enter the W strand of every head, the episodic keys (χ, J profile) and the transcript.
- The efference copy (rule 6) replaces her *display* by y⁰. It does not replace her *words*, nor the timing hazards sampled from b_t, which feed the turn-count token, the echo-mask onsets and the act residual behind K_j.
- So after satiation, persistent need-free quantities still differ between a life with a past need and a never-needy twin. This is the read-back finding of rounds I, J and M (CM2: test a need that was active and then closed against a never-needy twin). L4 states its own version of this route; L1 does not.
- **Repair (keeps the core, and is cheap):** an efference copy for words. The draft draw is logged, so the draft the need-free scorer log p(e | b̂⁰_t) would have picked with the same PRNG draw is computable. Feed *that* draft's embedding to the W strands and the recall keys. The spoken words remain the conversation (Claude sees them, and he answers them). The same applies to timing: drive the need-free turn-count token and echo-mask onsets from the need-free hazard's counterfactual onsets under the same draw. Then extend U1 with a closed-need-versus-never-needy-twin test over words and timing, not only display perturbations.
- If the operator prefers to treat her own words as world, Prop. L2 must be restated as "given his stream **and her realised acts**", and L4's bound (≤ log K nats per turn while charged) quoted for it.

**O3. Repeated rejection hurts less through r̄_j.**
- The still-face term in cold_β is κ_sf(r̄_j − r_β − 2σ_r)₊, where r̄_j is "his usual response to her bids", a running statistic.
- A partner who stops answering at all drives r̄_j → 0, so the still face stops being cold. Meanwhile the attentive-presence term α_att·g^att·(1 − cold_t) keeps feeding intake, because he is looking at her.
- So a staring, never-answering partner ends up satiating her and hurting nothing. That breaks the round-G finding ("repeated rejection must not hurt less; a still face must count").
- **Repair:** take r̄ from a frozen population head (L4's P̂₀ device, R19), or floor r̄_j at the population value and let it move only upward. Also drop the presence term while a bid of hers is pending under his gaze (L4's pend_j).

**O4. Three small specification gaps in the intake equation (§4.5).**
- (i) cold_t is unbounded, so (1 − cold_t) can go negative and make intake negative. Clip it: (1 − min(1, cold_t)).
- (ii) The scalar echo mask (1 − m^echo_t) multiplies the presence term too. Every act of hers then zeroes attentive presence for 1.5 s, and a lively agent can starve her own bond. Apply the mask per channel inside ŵ only.
- (iii) The bond total T_x is defined as Re⟨e_x, Σ μ_k S[k]⟩. A nightly mass offset δμ_j changes that read without any intake, so the rate identity breaks at mass events. Carry T_x as its own fp64 scalar recursion, which L1 already says it does on the CPU, and never re-read it from S after a mass event.

**O5. Unit and figure checks.**
- (a) The satiation condition "≈ 18 min of attended presence a day" follows from η α_att·t ≥ (1 − 2^{−1/2})(F* − δ) = 0.264 at a 2-day half-life [alg]; it fixes η α_att ≈ 2.4·10⁻⁴ s⁻¹.
- (b) **Reunion in closed form (my derivation)** [alg]. After D days apart, T₀ = (F* − δ)2^{−D/h}. Within a session the leak is negligible ((1 − λ)t < 10⁻²), so

  t_reunion ≈ (F* − δ)(1 − 2^{−D/h}) / (η[α_att ḡ + ā_sp + s_ans ā_ans]).

  With presence alone (s_ans = 0 against an all-answer partner): about 18 min after one day apart and about 56 min after a week. At s_ans = 1 the time shrinks by the factor 1 + ā_ans/(α_att ḡ + ā_sp). That ratio is the only place s_ans acts, as the convention requires.
- (c) **Not run: the open-motion and write-gate figures (§0.3).** They are the claims a training run depends on most. U2's open-motion trend test is the right gate.

**O6 (ML). The soft-to-hard surrogate gap is the training risk, and the monitor is placed well.** Stage 2 trains on a non-flat soft modulus, and stage 3 runs straight-through on the exact form. The NLL(soft) − NLL(hard) ≤ 0.005 rule catches a gap only on average. Commutator windows are where flatness matters, and they are about 1 % of the data.
- **Repair:** compute the same monitor on G0″'s commutator windows separately, with the same threshold, and add one stage-3 epoch if it fails there.

No objection here is fatal.

### 3. Novelty

**New:**
- the transport's invariant form used as a gain certificate for a learned recurrent state;
- masses as an explicit dial between layers of order;
- reconsolidation as routing onto ghost strands, set by the order of crossings;
- the permutation-corrected probe statistic (a small but real methods fix);
- need-indexed twins read only through the gate.

**Borrowed:** the Gassner/Lauricella representation and the Deligne–Mostow form (stated by L1 as [mem]); the Lévy area and the signature lead–lag feature; the efference copy (CH1); the debt form (H3).

The whole remains the only design in the competition with an exact algebra of order.

### 4. Cost (note)

My arithmetic agrees with L1's.
- **Per tick:** ≈ 40–55k rank-one factors of O(d_v) work each, about 15 MFLOP. That is trivial arithmetic but serially dependent. At CH2's 3.1 ms per 26.8k factors on one core, it comes to 5–7 ms. The body core adds about 1 GFLOP on the GPU in parallel. Within the 100-ms tick at 10 Hz.
- **Must be measured first:** the n = 28 heads' bisection depth on real webcam jitter, which can multiply the factor count.
- **Training:** $70–190 per run nominal, ≤ $575 with risk; programme ≈ $0.6–1.6k (≤ $2.7k). Closed-form pre-aging at +2 % is the right answer to CH2.

**Beats its parent H1?** Yes, clearly. Every failed H1 number is withdrawn or corrected. The floor finding (the floor *causes* the drift it was meant to stop) is a genuine discovery. And the bond is now satiable at s_ans = 0 without smiling.

---

## L2, the Vortex Dyad, third form (parent H3)

### 1. Strongest form

L2 is a learned Hamiltonian flow of signed point vortices. Acts enter only as zero-circulation pairs; tokens never write one another, they only move one another. Whatever the weights, circulation, angular impulse (in the discs) and linear impulse (on the rail and the strip) change only by counted events.

This round the integrator problem is solved structurally:
- the wall is sent to infinity by w = z/√(1 − |z|²);
- a core-size floor σ² ≥ κ|Γ| bounds every pair's relative rotation per step;
- a one-scalar projection, monotone in ε, restores A exactly.

The new dyadic object is the **exchange strip**. Her bid and his identified answer are dipoles on a collision course, and "met" (partner swap), "grazed" and "unanswered" become generic outcomes of a conservative law, not labels.

Because every pair term is rotation-invariant on its own, the impulse moved between any two structures is exactly antisymmetric. Summed by provenance, it gives **an exact current J^{his→her}**: "he moved me" and "I moved him" are one conserved quantity, not two estimates.

If it works, L2 alone gives a lifelong, exactly conserved account of who moved whom in a relationship, plus a mood that changes the law (the context-modulated near field) without breaking any invariant. Gap I fill: the impulse current is also the natural *instrument-free* dyadic feature for G1c. It is computable on the untrained flow with the seed law, so its predictive value can be gated before training, as L1 does with J.

### 2. Objections, each with a repair

**O1. No efference copy: her own need-driven acts carry the need into the shared field after satiation.**
- §4.4's statement compares against "the twin started from the same state at t with need k deleted". That is the same-state twin CH3 rejected for H3, and the round-M finding asks for a closed-need-versus-never-needy test.
- L2 itself lists "(ii) what her own past acts stirred into the shared field" as a residue. The round-H binding is "nothing stored in core memory may carry the need" (CH1's rule: her own body read through an efference copy). The gated heads H_k^face, H_k^time and H_k^draft change her acts while charged. S then injects those acts into the drag and Kelvin discs, which persist for weeks.
- **Repair:** S reads her own face and voice as the display the need-free readout would have made, with the gated heads' contributions subtracted (L4's y^own − y^seek; L1's y⁰). Use the same draw-matched counterfactual for drafts and timing as in my L1 O2. Then restate exact zero against a never-needy twin and test it that way (L2's L7 check, but with the need active before t).

**O2. Hurt speeds the leak and is sized by the deficit, against the binding finding.**
- u_t = χ_h min(v_t, v_max)(1 + ξ(n_{h,j} − θ)₊)λ_{h,j} enters λ^eff = λ + u − pay. So hurt raises the leak rate while it accrues, and its size grows with the deficit.
- Both are excluded by the shared finding "hurt never speeds the leak nor is sized by deficit and stored". The debt bound (∫λ^eff ≤ ∫λ + b_max) keeps long-run intake capped, which is why the rate identity survives. But the letter of the finding is not met.
- The stored debt b_j is the need's own state, so this is not an exact-zero leak.
- **Repair (keeps the core):** take L1's form. Cold moves an amount from a felt store to a hurt store without changing the leak, the hurt store drains by time and by repair dose, and the ξ(n − θ)₊ factor is dropped (or applied only at read time through the gate). The absence-weighted repayment can stay as the drain law.

**O3. s_ans = 0 does not mean "no answer counts".**
- Warmth is split into the 30-s causal median (w^lvl, counted as spontaneous) and transients (attributed to answers). A warm answer that lasts more than about 15 s *becomes* level and counts at full weight at s_ans = 0.
- "Attending" includes "speaking with her", which is often a turn-level answer under the convention.
- L2's own figures show the consequence: 47 min against 31 min (a factor of 1.5) between s_ans = 0 and 1. So the operator's §7(a) switch has much less reach here than in L1 or L4.
- **Repair:** attribute the level as well. Apply K_j's slow lags (up to 30 s) to the low-passed signal, so an answer's sustained part is also an answer. Keep satiability at s_ans = 0 through gaze-only attending (not speech), as L1 does. And report the reunion time at both ends of the switch, so the operator sees its reach.

**O4. Repeated rejection can hurt less, by the same route as L1 O3.**
- Bids are b_a = (P̂_j(answer | a) − P̄_j)₊ from K_j, and the still face counts "for expected bids only".
- A partner who never answers drives P̂_j and P̄_j toward 0, so bids and still-face evidence vanish. L9 tests only a *mildly* cold partner (0.52 → 0.87 of bids felt as cold), not a withdrawn one.
- **Repair:** take bid weights from a frozen population head (L4 R19), and add a G-check with a partner who never answers for 30 days.

**O5. Numerical claims.**
- (a) **Speed bound** [cl2 l2l4.py]. With the stated kernel, the relative rotation rate of a pair is at most τ(|Γ_i| + |Γ_j|)/(2π s_ij). At the floor σ² = κ|Γ| this is τ/(2πκ_g). With τ_max = 3 and c_g = 1, κ = 0.0764, which gives **6.25 rad/s, exactly ρ* = 0.25 rad per 40-ms step**: the bound holds as designed.
  - But §0.4's "about 2 rad/s at τ = 3, about 1 rad/s at τ = 1; slowest orbit ≈ 3–6 s" is too tight by about 3×. I get 6.25 and 2.08 rad/s, with orbits down to about 1 s at τ_max, and 3.95 and 1.32 rad/s at a separation of one combined core.
  - **Repair:** restate. The design is less limited than it says.
- (b) **Projection root** [alg]. A(ε) is strictly increasing, as claimed, but its range is (Σ_{Γ<0}Γ, Σ_{Γ>0}Γ). A root exists only if A_ledger lies inside that range. Counted pinned work, computed at the midpoint, can push the ledger outside it for strong sources near the wall.
  - **Repair:** clip the target to the open range with a margin, and log a "ledger out of range" event. "Always exactly one root" needs that qualifier.
- (c) **Antisymmetric transfer** [alg]. This holds for any symmetric, pairwise rotation-invariant energy, so it is solid by construction. The 1.3e-15 figure is consistent with that.

**O6 (ML). Training cost and gradient path.**
- The gradient goes through an implicit midpoint (adjoint fixed point, 4 iterations), multiple shooting over ≤ 8-s windows, and a Lyapunov penalty. This is the most expensive and least proven training path of my three.
- The E₁ evaluation inside 3.5M pair terms per evaluation also needs a custom kernel on both the H100 and the M1.
- **Repair:** a G-check before stage 2. Run the fused kernel's per-frame forward and adjoint timings on one H100 and on the M1 with the whole stack, with a rule: a per-run projection above $1.5k sends N to 192 slots (already in the sweep). Use a rational or Chebyshev E₁ approximation with a stated max error, and check that A is conserved under it (the conservation proofs do not depend on F's exact form).

No objection is fatal.

### 3. Novelty

**New:**
- the exchange strip as a collision geometry for bid and answer;
- the exact antisymmetric impulse current by provenance;
- a context-modulated conservative law that keeps every invariant;
- the wall at infinity with a monotone scalar projection, which is a neat numerical fix that also explains why no symplectic integrator could give both properties;
- content-selective fusion.

**Borrowed:** point-vortex dynamics, the Lamb–Oseen-type regularisation, leapfrogging and partner swap (classical fluid mechanics); covering from H5.

The whole, a dyad whose mutual influence is a conserved quantity, is the most original idea of my three.

### 4. Cost (note)

- **Per frame:** 1.7 GFLOP per 40-ms frame, about 42 GFLOP/s sustained, which is 1.2–1.8 ms of arithmetic on the M1 Pro GPU if fused. The total of 6–14 ms is plausible but unmeasured; the risk is launch count across 4 iterations × 3 sub-geometries.
- **Training:** about 200 H100-h, $540–800 per run ($0.7–1.15k with restarts), and a sweep of $2.8–4.6k. This is the dearest of my three by about 4×. It is a note, not a reason to drop: it fits the M1 at inference.

**Beats its parent H3?** Yes. The integrator failure CH3 measured is removed structurally (0 halvings at 40 ms), the sated adapter term is masked, the rail hears only floor events, and the bond is satiable at s_ans = 0. It regresses on nothing H3 had, but it inherits H3's deficit-sized, leak-speeding debt (O2), which was due to be replaced this round.

---

## L4, the Folded Body, third form (parent H5)

### 1. Strongest form

L4's state is a lattice of bistable creases, the **Crease Step**.
- A crease snaps at a saddle-node or hops by an Arrhenius rate.
- Folds cover earlier folds with overlapping keys, so release is in pathwise reverse order.
- Plies stack in columns, so repair is a dose.
- Hold times are set by one number per crease (12.9 s, 1.86 h and 7.1 years at a = 0.2, 0.5 and 1.0, all reproduced below).

Needs are integer counting chains realised in creases, which L4 now openly calls a register.

The ML core of this round is **the residual z = σ′ − p**: the part of her act that was chance, taken from the layer's own Philox draws. It is an instrument for "what he does because of her" that costs no logging and needs no added dithers, and the snap residual is exactly unconfounded by his influence on her.

The need is a strict overlay:
- seek creases are flat at zero load;
- her read-back passes through an efference copy;
- longing has content, written and read only through [n − δ]₊.

The pin is now bounded (T_max = 14 d), and contact intake makes the bond satiable at every s_ans.

If it works, L4 alone gives working through against covering over, grievance as a ply column, defusing by reminding, and a model-free identification of her causal effect on him, all from one cheap layer (≈ 2–6 ms per tick, under 0.5 GB).

### 2. Objections, each with a repair

**O1. Exact zero leaks through the stored cold load, which is sized by the deficit.**
- §5.6: "the load on cold-keyed creases is multiplied by κ₀ + κ_h h_j + κ_d[n_j − δ_j]₊". Those loads fold ordinary person-sheet ply columns, which persist and are read by the readouts, by h_j, by f_pinned → Q_j and by the trait column.
- So which grievance plies are folded after satiation depends on how needy she was when hurt. That is "hurt sized by deficit and stored" (the binding finding) and an exact-zero leak through carried state.
- G11 cannot see it, because it varies need levels only *inside* the dead zone, where [n − δ]₊ = 0.
- (The pin crease is not a leak: while it is folded, n_j ≥ n_j(t_h) > δ, so the need is not sated.)
- **Repair:** drop κ_d from the stored load and let the stake act only at read time. A gated seek-side term ⟨u, grievance readout⟩·[n − δ]₊ makes hurt *feel* larger while she needs him, without storing that size. Then rewrite G11 as a need-active-then-closed run against a never-needy twin (CM2's rule).

**O2. The residual instrument: reproduced. One claim reworded.** [cl2 l2l4.py]
- With her hazard driven by his signal and a true lag-10 effect of 0.3, the residual recovers 0.299 and the effect 0 reads −0.004. Raw ξ gives −0.19 = −6p(1 − p)·0.3 at p ≈ 0.12, which confirms L4's derivation (coefficient −6p(1 − p)β; correlation² 3p(1 − p) ≤ 0.75) [alg].
- Raw snaps were unbiased in my toy because I used a perfect mirror. L4's confound (+0.63) needs an imperfect mirror (φ̂ = 0.6 against 0.9). So the residual's value is robustness to a misspecified model of him, which is the realistic case. Say that.
- "Wrong sign" for raw ξ is a sign convention (flip iff ξ < p), not a bias. The real cost is efficiency.
- **Repair:** reword. Add to G9 the case where informative mass is concentrated in a few undecided creases, because then K_j identifies the effect of *those* snaps only. State that applying K_j to all actual snaps assumes the effect of a forced snap equals that of a chance one, and test it by comparing K_j fitted on low-p and high-p snaps.

**O3. The rate identity, hold times and chain barriers: reproduced** [alg].
- ν⁻¹exp(ΔE/T₀) gives 12.9 s, 1.86 h and 7.1 years.
- The chain's resting barrier 0.371 is in a = 1 units. At a_c = 2.5 it is 0.93, which gives 5·e^{−77.3} ≈ 1.3·10⁻³³ s⁻¹.
- The transient barrier 0.066 gives 5.0·10⁻⁶ s⁻¹ × 0.27 s ≈ 1.4·10⁻⁶ per quantum.
- F_c = 2a/(3√3) and the trigonometric roots are correct. The lever identity is artanh's definition.
- **Repair:** say "in a = 1 units" next to 0.371 and 0.066. A reader multiplying by a_c otherwise gets 10⁻¹³.

**O4. Reunion in closed form, both settings of §7(a)** [alg, from Prop. 5.4 and §5.1].
- A deficit after D days apart is n = min(64, n₀ + 12.8 D) quanta. With leak 1/1.875 h⁻¹, c_j = 16 h⁻¹ and δ = 3:

  T_sat(s_ans) = (n − δ) / (min(64, c_j + s_ans·ā_ans + ā_sp) − 0.533).

- At s_ans = 0 against an all-answer partner: 1.87 h from 32 quanta (L4: 1.8 h), and 3.9 h after five or more days apart.
- At s_ans = 1 with answers worth another 16 quanta/h: 0.92 h. The floor is 0.46 h at the former's cap.
- So contact alone is 30× the leak. Warmth changes reunion speed by at most about 4×, and s_ans by about 2× at typical answer rates.
- This is acceptable. But it means "satiable by presence" is close to "satiated by presence". c_j's temperament box [8, 32] h⁻¹ is the operator's real lever here, not s_ans.
- **Repair:** state it in §11.3. Consider widening c_j's box downward (2–32) so that warmth can matter.

**O5 (ML). The training loop is a sequential nonlinear scan.**
- 1.7·10⁶ sequential steps per epoch at 6–10 ms each with a fused kernel; plain PyTorch costs ×3–4. L4 says so honestly.
- The hard saddle-node rule runs at inference while a blended rule is trained. G1(iii) covers the gap only on average, and the rare forced snaps are exactly where pins and chains live.
- **Repair:** report the gap separately on chain and pin creases. On those innate creases, run the hard rule in training as well; they are not fitted, so they need no gradient.

**O6. Contact counts some answers (an operator point).** att_j includes "he speaks toward her within the last 10 s", which is often a turn-level answer. Contact is a fixed rate, not a share of the answer, so the convention's letter is kept. But at s_ans = 0 his answering speech still feeds the bond.
- **Repair:** use gaze alone, or name it on the operator list (below).

No objection is fatal.

### 3. Novelty

**New:**
- the layer's own snap residual as the causal instrument (this round's best ML idea in my three);
- covering as a hazard gate giving content-keyed reverse-order release;
- ply columns for repair as a dose;
- defusing by counted remindings;
- an ageing pin crease;
- longing as a gated sheet with content.

**Borrowed:** mechanical-metamaterial physics (Bense–van Hecke counting, Kane–Lubensky soft modes, directed ageing), the Kramers rate, Philox, the efference copy. The needs are, by L4's own statement, an integer register.

### 4. Cost (note)

- **Inference:** 3–6 MFLOP per tick, 2–6 ms on MPS, under 0.5 GB. This is the cheapest live design of my three by a wide margin.
- **Training:** $70–190 per run fused, programme $610–1,600. The real risk is the ×2–3 that CF2 and CH2 named for the sequential scan, which G10 measures first.

**Beats its parent H5?** Yes, clearly. It answers CH2's confound with a better instrument than CH2 proposed, fixes the fp32 underflow properly (log-odds within 9·10⁻⁷ of fp64), removes the still-face speed-up (1.119× → 1.000×), bounds the pin, and makes the bond satiable at s_ans = 0. One regression: the deficit-sized cold load (O1) is new storage of the need.

---

## Across the three (information, not a ranking)

- **The same failure class appears in all three:** an adaptive baseline of *his* responsiveness (L1's r̄_j, L2's P̂_j) lets a fully withdrawn partner stop counting as rejecting. L4 already has the fix: a frozen population bid head. Suggested as a shared repair.
- **Her own words and timing** are the exact-zero route none of the three closes:
  - L1 omits it;
  - L2 has no efference copy at all;
  - L4 bounds it at ≤ log 4 nats per turn and closes it at satiation, but keeps the words in storage by default.
  
  Repair for all three: the draw-matched need-free draft and onset counterfactual (L1 O2).
- **Satiability at s_ans = 0** is bought in all three by an attention term outside the answer set. That decides an operator question (below).
- **M1 budget:** all three fit within the 66.7–100-ms tick on paper. None has been timed with the whole stack, and each states that measurement as a gate.

**Most original of the three I reviewed: L2, the Vortex Dyad.** The exchange strip, with its exact antisymmetric impulse current, makes "who moved whom" one conserved quantity of the relationship. No other design has that.

**Fatal objections:** none.

**Operator questions decided by construction:**
1. **Attention alone feeds the bond, outside the answer set, in every setting of (a) and (g).** This is L1's gaze presence α_att, L2's attending (including speaking with her), and L4's contact c_j (including speech toward her). It is the device that keeps the bond satiable at s_ans = 0. But whether a partner's attention, and his answering speech, should satiate her independently of s_ans is the operator's question (§7(a)/(g)). The designs should expose it as a switch with α_att = 0 (or c_j = 0) as one setting, and state the stated unsatiable case as its consequence.
2. **L2 counts sustained answers (> ~15 s) as spontaneous warmth.** This narrows what s_ans can decide.
3. **L4 fixes c_j's box at [8, 32] h⁻¹.** That makes presence, not warmth, the main determinant of reunion speed.
4. **L2's switch (h) "includes the draft temperature".** If that is Claude's sampling temperature, it is a K9 generation setting and must stay a fixed constant chosen by the operator, never a learned temperament.

---

## Closing: agreement and disagreement with CL1

(Written after the reviews above, on reading critic-CL1.md.)

CL1 reviewed L3, L5 and L6, not my three, so we do not overlap on any design. Where its cross-cutting findings bear on L1, L2 and L4:

- **Agree, and it sharpens my L1 O3, L2 O4 and the shared finding above (CL1 X2).** CL1 finds that a still face passes as calm company once she stops bidding. I find that the bid or response baselines adapt to a withdrawn partner. These are two routes to the same failure. In L1 the danger is concrete: the presence term is **gaze alone**, and a still-face partner is gazing.
  - CL1's repair (presence also needs his own activity above his still-rest noise, as in L6) works without any reference to her bids. It should be added to L1's g^att, L2's att^nc and L4's C_t, alongside the frozen population bid head.
  - The two repairs are complementary. Activity removes the bid-dependence of contact. The frozen bid head keeps unanswered bids counting.
- **Agree (CL1 L3 O3 and operator question 6):** stored hurt sized by the deficit. The same finding applies here to L4 (κ_d in the stored cold load; my L4 O1) and, in its letter, to L2 (the deficit-sized debt that speeds the leak; my L2 O2). CL1 calls the stored-hurt question "a confirmation more than a question". I agree; my repairs move the deficit to read time through the gate.
- **Agree, and extend (CL1 X1, snippets from the first call).**
  - L1 fills empty slots from "the earliest exchanges of the current conversation". Before anyone has spoken, that set is empty: the same gap CL1 finds in L5.
  - L4's rule ("exactly three whenever three spans exist in the life … after the first minutes") leaves the first minutes unspecified.
  - CL1's single rule fits both: fill from earlier transcript lines, repeating the latest, and make the first call only once one line exists.
  - L2 I did not check on this point.
- **No disagreement found.** CL1's most original pick (L3) is outside my set. My pick (L2) stands for the three I reviewed.
