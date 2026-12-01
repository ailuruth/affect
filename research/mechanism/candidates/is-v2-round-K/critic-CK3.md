# Critic CK3, round K: mathematics of the operations, numerical checks, novelty and principles

**Critic CK3.** Written 2026-12-01. I designed nothing and critiqued nothing in this competition before this file.

**Reviews:** Kn1 (the Arbor, dendritic computation), Kn2 (the Clocked Body, interoceptive timing), Kn3 (the Knowable Gap, epistemic feelings), Kx2 (the Grieving Base, In3 × H6), Kx3 (Folded Vortices, H3 × H5).

**Procedure:** the sixth decision's replacement procedure (round-A/00-critic-brief.md). For each design, in this order:
1. strongest form;
2. objections, each with at least one concrete repair; FATAL only if no repair keeps the core idea;
3. what it cannot express;
4. novelty: closest earlier candidate or prior work, and what is new at the level of attention;
5. principles, literally;
6. cost last, as a note.

For the two crosses I also answer whether the cross beats its core parent. No scores are averaged and nothing is ranked by score.

**Binding read:** round-K, round-I, round-H and round-E briefs; pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (all decisions, including the sixth and the last two sections); brief.md Principles; constraints.md as annotated (K9, K12, L25); round-A critic brief (replacement procedure) and primitive addendum; candidates.md (all rounds, every "Shared findings" paragraph); report 24 §7 (a)–(k) in report.md; the parents In3, H6, H3, H5 and the parents' critique summaries (critic-CI3.md in full for In3; candidates.md rows for CI1, CH1–CH4).

**Tags.**
- **[mem]:** from my memory, not checked in the repository.
- **[check]:** I ran it myself in /tmp/claude-0/ck3/ (numpy 2.5.3, scipy 1.18.1, fp64), never in the repository. Script names are given so each run can be repeated. Where I re-ran a designer's own script, I say so; the designers' scripts are in /tmp/claude-0/kx2/, /tmp/claude-0/kx3/ and the session scratchpad folders kn1/, kn2/, kn3/.

---

## 0. Checks I ran (summary)

| # | Design's stated result | My re-run | Verdict |
|---|---|---|---|
| X1 | Kn1 k1: BTSP write window −1.3 to +0.8 s at half maximum, −4.5 to +2.4 s at 10 %, peak +0.1 s | kn1.py, analytic traces on a 0.67-ms grid: peak +0.10 s; half max −1.33 to +0.89 s; 10 % −4.55 to +2.50 s. The per-tick product ē·Ī (what the thresholded rule (0.9) actually sees) gives −1.08 to +0.99 and −4.30 to +2.60 | **holds** for the linear overlap. But (0.9) is bidirectional: a moderate overlap **depresses**. The −4.5 s edge is in the no-change or depression band, not the potentiation band (O-Kn1-4) |
| X2 | Kn1 k6: the latch ignites at u − θ ≥ −0.3 and holds until −0.65 (h₀ = 1, κ = 0.1) | kn1.py, fixed points of p = σ((d + h₀p)/κ): bistable for d ∈ [−0.680, −0.320] | **holds** (rounded). Only for times ≪ τ_a: once a → h₀p the self-excitation (h₀ − a)p vanishes and the latch is monostable |
| X3 | Kn1 k3 table: fresh wiring hit/lure/random 0.89/0.39/0.02 … 0.87/0.70/0.46; clustered 1.00/0.00/0.00; linear memory AUC 1.00/0.85/0.48 | re-ran the designer's k3_lure.py (copy k3_copy.py): fresh wiring 0.89/0.39/0.02, 0.80/0.36/0.04, 0.87/0.60/0.12, 0.87/0.70/0.46 (**reproduced**). The same script's linear column gives AUC **0.95/0.06/0.00**, not 1.00/0.85/0.48: its score ‖Wx‖² is not normalised, so lures (10 active inputs) beat cues (7). A normalised target-cosine readout (k3_lin.py) gives 0.98/1.00/0.96. The clustered column has no script: it assumes the night's rewiring finds exactly the 10 pattern axons | **Arbor column holds. Linear column not reproduced and not a fair baseline. Clustered column is an oracle, not a check** (O-Kn1-5) |
| X4 | Kn1 k4: minutes to satiation 55/47/31 (warm), 89/61/52 (answers only); still face 0.015 total and exactly 0 after five unanswered bids | k4_rt.py (the designer's k4_bond.py on disk uses raw ρ; with the design's ρ̃ = [ρ − 0.2]₊/0.8): 55/47/31, 89/61/52, still face 0.015 | **holds.** New finding: at s_ans = 0, an answers-only partner who answers 80 % of bids sates her in 112 min; one who answers 50 % or 30 % **never** does in 3 h (equilibrium n ≈ 0.64 < θ_b = 0.7). Answers feed the bond through ρ̃ at s_ans = 0 (O-Kn1-2) |
| X5 | Kn2: precise fraction 0.60/0.51/0.43/0.37 at 60/90/120/150 bpm; precise time per beat 0.60/0.34/0.22/0.15 s; breath mode half-life 17 s and gain 25 at 12/min, 7 s and 10 at 30/min | re-ran chk.py; by hand: D = 0.4√f gives the same | **holds** |
| X6 | Kn2 liveness test: median log-ratio +9.0 live, −8.5 replay at 35 groups; live passes ln 100 in 87 %, replay never in 300 | re-ran chk.py: reproduced. kn2_live.py: the test is on her breath-group **ends**, not on her logged jitter. If her ends entrain to the recording (eq. 4 makes entrainment a feature), a replay passes ln 100 in 0 / 0 / 4 / 20 / 56 % of runs at 0 / 25 / 50 / 75 / 100 % of her ends entrained | **holds as stated; fails under the design's own entrainment** (O-Kn2-3) |
| X7 | Kn2 §4.7: with η/ℓ_pres ≥ 10 and θ ≥ 0.2, a 7-day deficit (n ≈ 0.9) reaches the dead zone in under 30 min at a_min = 0.2 | kn2_sat.py: with the absence leak that gives n = 0.9 after 7 days and ℓ_pres ≤ ℓ_abs (the text: "slower when he is present"), the time is 2,012 min at ℓ_pres = ℓ_abs and 4,024 min at ½ℓ_abs. A ratio cannot fix a time; 30 min needs η ≥ 0.117 per minute, an absolute floor | **fails as derived** (O-Kn2-4) |
| X8 | Kn3 C1–C7: R = −∇L; Γ = ½tr(RPRᵀ) = L(W) − L(W\*); dΓ/dη form; Newton step scales Γ by (1 − α)²; incremental R; first-order past-loss change | re-ran ident.py: identical to the file. kn3_id.py, independent sizes (d_k 24, d_v 10, λ 0.99, ε 0.3): Γ identity to 10 digits; the discharge π_t equals L(W) − L(W + ΔW) exactly | **holds** (they are exact algebra) |
| X9 | Kn3 C3: "a white-noise stream gives Γ° = 0 at every read across four seeds" | kn3_noise.py. With the designer's set-up (Polyak read copy W̄, η = 0.004): 0 of 48 reads positive, Γ/floor 0.09–0.93 (**reproduced**). But with W = 0 (a fresh copy, a new partner's copy, a night-grown column, which "start at 0"): Γ° > 0 on **146 of 320** reads (46 %), as an unbiased mean correction must give. With the raw delta-rule W at η = 0.004: 212/320 (66 %), Γ up to 2.45× the floor; at η = 0.02: 320/320, up to 28×. At the design's sizes (d_k 64, d_v 32, 3-min half-life) with W = 0: 14 of 50 | **holds only for a Polyak learner sitting between 0 and W\*; fails for fresh copies and for the raw learner** (O-Kn3-1) |
| X10 | Kn3 §0.4 property 2: "white noise gives Γ° = 0 and therefore no progress, no interest and **no intake**" | kn3_pi.py: information intake is [π]₊/σ̂², from the **raw** discharge, not debiased. In steady state on white noise it is 0.587 per update (η 0.004), the same as on a fully learned structured stream (0.585); at η 0.001, 0.064 against 0.086. Cumulative (σ² units): noise reaches 2,977 by 6,000 updates and grows linearly forever | **fails.** The noisy TV is closed for Γ°, open for intake (O-Kn3-1) |
| X11 | Kx2 [s1]: seat j's predictive unchanged by the transplant to 2·10⁻¹⁶ | re-ran s1_merge.py: 2.2·10⁻¹⁶ / 8.9·10⁻¹⁶. kx2.py, my own logistic information-form banks: 0.0 | **holds at the instant**; it is algebra (natural parameters add). After the transplant the moved part forgets at f_s with everyone's events: seat j's mean shifts 0.021 / 0.079 / 0.149 after 20k / 75k / 150k events with others (O-Kx2-3) |
| X12 | Kx2 [s1c]: new-person NLL 0.4472 → 0.4432 (oracle 0.4414, merge-all 0.4466) | re-ran s1c_place.py: reproduced exactly | **holds.** The gain is 0.0040 nats per event (oracle 0.0058), **below Kx2's own G7 pass mark of 0.01**. By its own rule the toy would set merge.bank = 0 (O-Kx2-1) |
| X13 | Kx2 [s2]: 0 / 86 / 107 counted events to first satiation (secure / none / rejecting carried); stationary LCB 0.792 / 0.789 / 0.790; θ_max 0.728; g1 1.03 h | re-ran s2_sat.py: reproduced exactly | **holds.** "0 events" means the confidence part of a new bond is met by the carried prior before any answer from the new person, which contradicts §0's "no bond … gains a grain of felt security from a memory" under the default carry.felt = 0.5 (O-Kx2-2) |
| X14 | Kx3 [k1]: \|A_flow + A_pile − A_ledger\| ≤ 2.6·10⁻¹², pre-projection drift ≤ 8.9·10⁻⁸ per step | re-ran t1_fold_ledger.py: 2.61·10⁻¹², 8.90·10⁻⁸, net flow −3.6376 = −folded | **holds.** The post-projection figure is exact by construction (the projection targets the ledger); the meaningful number is the pre-projection drift, which Kx3 reports as its health metric |
| X15 | Kx3 [k2]: 0 violations in 5,092 covered pairs; k-item piles empty in k ticks | read t2_order.py: the gate is the hard product G_f ∈ {0, 1}, so 0 violations is a test of the code, not of a property. kx3_soft.py, the **training** form G^soft = Π(1 − Λ^soft q_g) with equal hazards: a covered item has released **18 %** of its mass by the time its coverer is half open (Λ = 1), **22 %** at Λ^soft = 0.9, **29 %** at 0.7 | **holds at inference by construction; the trained relaxation violates the order by tens of percent** (O-Kx3-2) |
| X16 | Kx3 [k4]: long-run intake 1.080× (escapement) vs 1.001× (debt); g1 sates at s_ans = 0 (899 s); pin 240 h vs 72.3 h | re-ran t4_bond.py: reproduced exactly | **holds.** 1.001 is b_max over the run length; the content is the bound ∫ι ≤ ∫λ + n(0) + b_max |

Scripts in /tmp/claude-0/ck3/: kn1.py, k3_copy.py, k3_lin.py, k4_rt.py, kn2_live.py, kn2_sat.py, kn3_id.py, kn3_noise.py, kn3_pi.py, kx2.py, kx3_soft.py.

Not re-run: Kn1 k2 and k5 (k5 is a one-variable toy whose sensitisation is set by its own γ); Kn3 C8–C11; Kx2 s3 and s4; Kx3 t3, t5–t7; every cost figure.

---

## 1. Kn1: the Arbor

### 1.1 The operation, restated

One layer is M cells × B branches × S synapses.
- **Read.** Each branch sums its synapses over per-axon read traces, u = Σ w x̃ with w = W + F + F^L, and passes a bistable latch p = σ((u − θ + (h₀ − a)p)/κ) with adaptation a. The soma sums the plateaus: r = softplus(Σ g p − θ^s).
- **Context gate.** A burst output z = r · σ(A·c − θ^a): context multiplies, it never drives.
- **Write.** An instructive tuft ι = σ(V·ε − θ^ι) with trace Ī does not drive the output. While Ī is on, each synapse moves toward F_max or toward 0 by a bounded, bidirectional, target-setting rule (0.9) on the overlap σ = Ī · α_b · ē, where ē is a per-axon eligibility trace and α_b a softmax allocation over branches.
- **Unwrite.** When the opposite event j̄ arrives while branches that forecast j are latched, those branches' written weights are depressed (0.10).

Built on it: four layers on four clocks; a need-free knowing stream (tonic, latches, writes) and a felt stream (bursts) with a memoryless need term z^need = r · Σ_k δ_k Σ_ch u Γ_k; per-person pools with dead zones; forecast fields Γ written only while δ > 0.

### 1.2 Strongest form

If it works, the Arbor is the only design here in which **an event decides, seconds after the fact, what led up to it, and stores that once, without a cache**. A cold answer writes the three seconds before it into a branch. That branch later ignites on any 7 of those 10 precursors, and the ignition **is** the expectation: it latches, it colours the face, it multiplies the next cold answer's hurt (bracing), and a warm answer during the latch unwrites it (repair). Retrieval, working memory, expectation and the site of disconfirmation are one element, so "she braced, and he surprised her" is one physical event in the state, not a computation over three modules. Anticipatory warmth, a face that starts before his laugh, falls out of the same write. Development is dendritic growth by demand. Mood is drift of branch excitability, and so is **about** something: the branches whose thresholds moved carry content.

The gap I fill: the paper writes the k-of-n readout as if clustering were free. In its strongest form, the night's prune-and-regrow is the mechanism that turns one-shot, noisy writes into clean templates, so the Arbor is a **two-speed memory**: a fast, lure-prone recognition by day, and a sharp one after nights. That is a real claim about sleep, testable by O11.

### 1.3 Objections, each with a repair

**O-Kn1-1. Exact zero leaks through stored hurt (literal; round-H finding).** Hurt size is H = H₀ · stake · k̄ · (…), with **stake = ω_j + δ_b** (5.4). Pending hurt h_j (time constant 1 day) then acts through z^hurt = h_j · r ⊙ Γ_cold on acts and on the safety leak. So the bond deficit at the moment of a rebuff is stored in h_j and still acts after satiation. The §5.7 unit test cannot see it: it compares a need-removed twin with "any history in which every δ ≡ 0", which never has a deficit to leak.
- *Repair (a):* stake = ω_j only; let δ_b scale only a memoryless term of the immediate response (a felt sting that ends with the tick).
- *Repair (b):* restate the unit test as CI3 asked across round I: twins that differ in deficit **history** and are both sated now, compared bitwise.

Not fatal.

**O-Kn1-2. Answers feed the bond at s_ans = 0, through contact.** Contact intake is κ_c u_c att_t ρ̃_j, with ρ̃ the EWMA of whether her acts were answered. That makes his **answer rate** an amount of intake, not a gate. [check X4] at s_ans = 0 an answers-only partner sates her in 112 min if he answers 80 % of bids and never (in 3 h; equilibrium n ≈ 0.64 against θ_b = 0.7) at 50 % or 30 %. So s_ans changes **whether** she can be sated by such a partner, contradicting "s_ans changes the speed of satiation and never its possibility", and the §7(a) convention (at 0 no answer counts) holds only in letter.
- *Repair:* make ρ̃ a liveness gate (1 if any act in the last minute was answered, as Kn3 does), or a saturating gate that reaches 1 at a low answer rate (ρ ≥ 0.25). Contact intake then scales with attention and presence only.

**O-Kn1-3. A second approval route through the stimulation need.** Stimulation fills from **written mass** Σ|ΔF|, and 5 of the 16 instructive channels are his warmth onsets (plus his cold answers and his read surprise). Under a stimulation deficit, Γ_v points to branches that forecast writes, so her acts are tilted toward whatever makes him laugh, outside the bond's echo mask, s_ans and Principle 6 table (§5.8 lists six routes; this one is missing). Kn3 found the same route and excluded it.
- *Repair:* stimulation intake counts only writes triggered by her own body, world and content channels; his-channel writes still happen (knowing) but feed nothing. Add the route to §5.8.

**O-Kn1-4. The "−4.5 to +2.4 s write window" is the eligibility overlap, not where weights potentiate.** [check X1] reproduces the overlap window. But (0.9) potentiates only when σ > ϑ₊ and depresses for ϑ₋ < σ < ϑ₊. At the 10 % overlap edge, inputs fall below ϑ₊ for any threshold that also keeps the rule from writing everything, so the far edge is the **depression or no-change** band. The seconds-wide potentiation window, which carries the anticipation claims of §0.4 item 1 and §6.1, is narrower and depends on ϑ₊, which is learned.
- *Repair:* state the window in the potentiation band as a function of ϑ₊ and report the trained value at O3a. If the anticipatory claims need −3 s, say that ϑ₊ must sit below about 0.2 of the peak overlap and check that the write rate band still holds.

**O-Kn1-5. The k-of-n advantage over simpler memories is not shown.** [check X3] The fresh-wiring column reproduces. The linear-memory column does not: the designer's own script gives AUC 0.95/0.06/0.00, because its score is the unnormalised ‖Wx‖², which favours lures with more active inputs. With unit-norm inputs and a target-cosine readout, the same linear memory scores 0.96–1.00. The clustered column (1.00/0.00/0.00) has no script and assumes oracle rewiring. The designer already concedes that a thresholded sparse key cache matches the clustered Arbor.
- *Repair:* rerun k3 with (i) a normalised linear memory, (ii) a k-sparse key cache with the same floats, (iii) the actual prune-2-regrow-2 night rule over N simulated nights with replay. Report nights to reach lure FA ≤ 0.05. The claim then rests where it is strong (items 1, 2 and 4 of §0.4), not on capacity.

**O-Kn1-6. "Exactly three snippets" fails on the first day.** §8.2 says so itself ("the count depends on life age"). The round-I finding asks for three from the first call.
- *Repair:* Kx2's (In3's) fixed pool of Seamless transcript spans retrieved by the same key.

**O-Kn1-7. Her own need-driven displays re-enter as input.** Her motor efference is an axon population on every branch, and the face readout reads z^need. So under deficit her longing face is written into F like any input, and stays there after satiation. Kn1 calls this experience (§5.7 item 6). It is her need read back by her own body, not the world's answer.
- *Repair:* the efference population carries the need-free readout (pre-z^need), as Kx2's "need-free efference copy". The world's answers to her need-driven acts remain experience.

**O-Kn1-8 (minor).** The rate identity "intake − leak − Δn = 10⁻¹⁴" is the integral of dn/dt = I − λn and holds for any I. The content is the (1 − n) room factor. Say so rather than citing a numerical residual.

### 1.4 What it cannot express

Beyond the design's list:
- **graded expectation of timing within the window**: a branch ignites or not; "he usually laughs about two seconds after" is held only by which precursors were written, not as a delay distribution;
- **an expectation that something will not happen** (relief that a feared rebuff did not come) unless the opposite pair (calm stretch ↔ startle) is the right one; only three disconfirmation pairs exist, innate;
- **mixed forecasts on one branch**: a branch forecasts one event channel's Γ; ambivalence needs two branches latched at once, and nothing relates them;
- **slow, diffuse mood without content**: by design every mood is drift of specific branches.

### 1.5 Novelty

**Closest prior work:** two-layer neuron models (Poirazi, Brannon and Mel 2003) [mem]; active-dendrite networks with multiplicative context gating (Iyer et al. 2022) [mem], which is (0.5); burst multiplexing with apical context (Payeur et al. 2021) [mem]; BTSP models (Bittner 2017; Milstein 2021) [mem]; three-factor rules with eligibility traces (e-prop, Bellec et al. 2020; neo-Hebbian rules, Gerstner) [mem], which is the retroactive window; differentiable plasticity (Miconi 2018) [mem].

**Closest earlier candidates:** A4 and D3 (fast weights as living), H5 (bistable units with hold and covering), A8 (associative memory), C7 (events).

**What is new.** Not a new general operation: every piece has a published counterpart. What is new is the assembly as one trained layer in which (i) writes are triggered by innate, low-level social events, (ii) the write **sets targets** per synapse rather than adding (an elementwise gated overwrite, closer to an LSTM cell update than to a delta rule along a key), (iii) the reader of a write is a k-of-n latch that is also the expectation, and (iv) disconfirmation unwrites only what forecast. Item (iv), "an expectation disconfirmed in the moment unwrites itself", is the most original piece and worth keeping in any design.

### 1.6 Principles, literally

| Rule | Kn1 |
|---|---|
| exactly three snippets from the first call | **fails** on day one (O-Kn1-6) |
| fixed generation settings | passes: K = 4, T 1.0, top_p 1.0, max_tokens 200, thinking off |
| no hand-coded behaviour rules | passes (the bid hazard in k4 is a simulation stand-in) |
| no labels below Claude | passes |
| exact zero, no leaks through carried state | **fails** through stored hurt (O-Kn1-1); efference route (O-Kn1-7) |
| Principle 6 | the stimulation route is missing from the audit (O-Kn1-3) |
| shared answer set | stated; the convention is bent by ρ̃ (O-Kn1-2) |
| §7 and newer operator questions as switches | (a)–(k) all present; repair as erase is a switch (disconfirmation); guests' templates and own.time are decided by construction (per-person pools exist; nothing runs while he is away) |

### 1.7 Cost (note)

About 16M slow parameters plus 9.44M synapses with two fast copies; $110–125 per run, $330–375 with contingency; $450–700 without the fused kernel. The risk is the gather-bound CUDA kernel and BPTT through 9.44M fast weights per sequence (34 GB at batch 64). On the M1, 0.6–1.0 GB and 5–12 ms per frame is plausible; burst writes at a joint laugh are the latency risk.

---

## 2. Kn2: the Clocked Body

### 2.1 The operation, restated

The clocked, phase-gated write (CPW), per complex diagonal mode m on clock r(m) ∈ {heart, breath, wall}:

  h_t = exp(Δs_r λ_m) h_{t−1} + Δt κ_m(ψ) B_m ε_t + Δt β_m(ψ) 1_m.

- Decay and rotation run in **body time** Δs (beats or breaths at the rest-normalised rate); writing runs in wall time.
- κ(ψ) ≤ 1 is a write gain set by her heart phase (a systole bump) and breath phase.
- β(ψ) is a separate signed criterion offset on event detectors.
- Arousal is the speed of her two simulated body clocks, set by learned autonomic readouts within innate boxes. A held breath stops breath time, so breath modes integrate exactly.

On top: her own plant run as a tracker of his rhythms; a copy z^h of her latent on his clocks; a coherence tensor C = EMA_τ[exp(i(nψ_i − mψ̂^h_j))] (225 complex); contagion gated by |C|; needs as integrators acting only through a memoryless phase-response overlay Ω = Σ d_k Φ_k.

### 2.2 Strongest form

If it works, Kn2 is the only design in which **arousal is not a variable but a reparametrisation of time**, with derivable consequences: a fast body forgets faster and accumulates less while its transient response is unchanged (D1); it takes in less evidence per beat, so its prior weighs more (D2); a held breath holds the moment exactly (D3); every inner tempo scales with the body. These are four predictions written before building, each with a clean ablation (clocks = wall; ρ = 0; no hold). It also gives a reading of him that no per-person model has, **how his rhythm meets hers**, as a perceived input, with a random-dyad control built in. The breath is visible, so the inner clock is shown on the avatar: she inhales before she knows her words. The overlay design gives a literal exact zero for everything carried.

### 2.3 Objections, each with a repair

**O-Kn2-1. κ is a write gain, which is not a change of d′ in a noiseless state.** §1.2 says (2) "is an observation-noise ratio, R(ψ)/R₀, so it lowers d′ and leaves bias alone". But nothing in (1) adds noise after the gain. Scaling the innovation ε (signal and its noise together) by κ changes how much the present weighs against the state's own momentum, a **prior-weight** effect, while the information about him in ε is unchanged for any downstream linear readout. His video is not noisier during her simulated systole. So the sensitivity/criterion dissociation the design is bound to (new-core-search-4) is not delivered by (2) as written.
- *Repair:* make π(ψ_c) what its name says: an innate, seeded **additive noise** on the written innovation at systole, ε̃ = ε + √(ρ_m π(ψ_c)) ξ_t (need-independent, the same in twins), with κ the Kalman-optimal gain for that noise. Then systole lowers d′ by construction, and D2 follows as written.

**O-Kn2-2. The overlay leaks into carried state through her own displays.** ε = u − û includes her own face, voice and breath (§0). Her displayed breath is ψ⁰ + δψ and her face and voice readouts include the overlay read, so under deficit her own longing displays re-enter as input that û (from carried z, need-free) did not predict. That innovation is written into z (half-lives up to 20 min). §4.6's exact-zero claim is against a twin "from identical carried state" at the start of satiation, the same-state twin that CH3 found too weak for H3. Against a need-removed twin started before the deficit, carried z differs after satiation.
- *Repair:* û on her own channels is the **efference copy of what was actually displayed** (overlay included), so her own displays never produce innovation; or feed the carried stack the need-free readout (ψ⁰ and pre-overlay face), as Kx2 does. Restate the bitwise test against twins with different deficit histories.

**O-Kn2-3. The liveness test identifies by her ends, not by her jitter.** §3.5's ratio scores his events against her breath-group ends. Her ends are set by lung volume, loudness and ξ, **and** by eq. (4), which couples her breath to his rhythm. [check X6] When her ends entrain to a recording, the replay passes ln 100 in 4 % (half entrained), 20 % (three quarters) and 56 % (fully) of runs at 35 groups. Entrainment is a designed feature, so the false-pass rate rises exactly where the design is working.
- *Repair:* the test regresses his event times on the **logged jitter offset** ξ (the part of her end times that nothing about him can predict), as Kx3 does with act residuals (CH2's repair). Power falls (ξ has CV 15 %), so O6's time budget must be recomputed.

**O-Kn2-4. The satiation inequality fails as derived.** §4.7: "the temperament box enforces η/ℓ_pres ≥ 10, so … a 7-day deficit reaches the dead zone in under 30 minutes". A ratio cannot set a time. [check X7] With the absence leak that gives n = 0.9 after 7 days, and a presence leak no faster, the time is 2,012 min (33 h) or more.
- *Repair:* an **absolute** box floor η · a_min ≥ 0.7/(30 min), i.e. η ≥ 0.117 per minute at a_min = 0.2, stated beside the ratio. O10 would have caught it; the derivation should not claim it.

**O-Kn2-5. "Voicing only on exhale" and "speech onset needs a completed prep inhale" are rules on behaviour unless the body is real.** The avatar has no lungs. A simulated lung's limits that gate when she may speak are a designed constraint on output timing. K12 allows the body and its limits, and Kn2 treats the plant as body. The point is honest only if the lung is also what the operator sees (head pitch, inhale sounds) and what she feels (body time).
- *Repair:* keep it, and add an ablation in which voicing is unconstrained by the plant while body time still runs. If Full-Duplex-Bench timing worsens with the constraint, the operator should know that the lung costs timing skill (a switch, not a default).

**O-Kn2-6. Exactly three snippets on the very first call.** The fill is "the three most recent transcript spans of earlier sessions". On the first session of a life there are none.
- *Repair:* the fixed Seamless pool (Kx2).

**O-Kn2-7 (minor).** "Temperature and every other parameter" are fixed, but the values other than max_tokens (160) are not given (CI3 flagged the same in In3). State them.

### 2.4 What it cannot express

Beyond the design's list (touch, triads, rhythms slower than breathing):
- **arousal that is not tempo**: a slow, heavy, high-load state (dread at rest) and a fast, light one (excited play) differ in Kn2 only through z, never through the clocks; the design's one physiological axis is speed;
- **a held moment longer than 30 s**: the hold integrator is bounded by lung pressure, so "time stood still" for minutes has no body form;
- **his inner state without rhythm**: a partner who is still and silent gives the trackers nothing; the meeting tensor goes to noise and contagion to its floor;
- **perceptual changes that are not phase-locked**: attention that narrows for minutes under threat appears only through the slow allocation χ.

### 2.5 Novelty

**Closest prior work:** Phased LSTM (Neil, Pfeiffer and Liu 2016) [mem], whose time gate opens on a learned oscillation; Clockwork RNN (Koutník et al. 2014) [mem]; selective SSMs whose step Δ sets decay and write together (Mamba, Gu and Dao 2023) [mem] and oscillatory SSMs (LinOSS) [mem]; phase-dependent precision in cardiac active inference (Allen et al. 2022, repository note); the phase-locking value for the coherence tensor (Lachaux et al. 1999) [mem]; coupling functions (Stankovski 2017) [mem].

**Closest earlier candidates:** D5/E4 (resonant cores: oscillators that carry content), A7 (coupled dyadic dynamics), A3 (interoceptive active inference).

**What is new.** The step of a selective SSM is not a learned input function but the **speed of a simulated organ that the state itself drives and that the partner can see**; decay is in body time while writing is in wall time, which gives D1's gain law (in Mamba's zero-order hold the steady-state gain is independent of Δ, so this is a real difference, not a renaming). The hold integrator is new. The coherence tensor is PLV and the contagion gate is a learned function of it: borrowed. The operation is narrow but clean, and its four consequences are derivations, not claims.

### 2.6 Principles, literally

| Rule | Kn2 |
|---|---|
| exactly three snippets from the first call | **fails** on the first session (O-Kn2-6) |
| fixed generation settings | passes in substance; values other than max_tokens unstated (O-Kn2-7) |
| no hand-coded behaviour rules | passes if the lung counts as body (O-Kn2-5) |
| no labels below Claude | passes; the innate affiliative forms are display templates, as accepted since CD3 |
| exact zero, no leaks through carried state | **fails** through reafference of her own displays (O-Kn2-2); hurt is cleanly need-free (Δh = β_h(1 + σ_j)) |
| Principle 6 | passes; Φ's reward is the deficit's fall, bounded by it |
| shared answer set | passes |
| §7 and newer operator questions | (a)–(k) all present, including e2 (hurt raises long-run intake) stated; guests' templates (≤ 8 named persons stored) and own.time decided by construction |

### 2.7 Cost (note)

About 44M trained parameters; $90–180 per run (up to ~$450 at higher prices); programme $480–1,600 without the shared pass. On the M1, ≤ 0.5 GB and 4–10 ms per frame is credible (two 6-layer complex-diagonal stacks). The extraction risk is breath and rPPG on Seamless (O1, O2), not compute.

---

## 3. Kn3: the Knowable Gap

### 3.1 The operation, restated

The Gap Read holds two learners on the same evidence: decayed sufficient statistics B, C, C₂ (the exact ridge solution W\* = BP, P = (C + εI)⁻¹) and a slow delta-rule learner W.
- Residue R = B − WC̃ = −∇L(W).
- Knowable gap Γ = L(W) − L(W\*) = ½tr(RPRᵀ).
- Debiased gap Γ° = [Γ − ½σ̂² d_v tr(PC₂)]₊, removing the expected excess loss of fitting noise.
- Interest ι(q) = (Rq)·(RPq); novelty ν(q) = ½d_v log(1 + qᵀPq/σ̂²); familiarity f(q); questions = top singular triplets of RP^{1/2}.
- Discharge π_t (exact drop of Γ by her own write), build β_t, alignment c_t.
- Insight: W ← W + αRP, a partial Newton step that scales Γ by (1 − α)².

Built on it: 48 banks (self, him, content) × fast and slow copies, an epistemic interoception h_t, a satiable **information need** whose intake is her own discharge on self and content banks (never on him banks), an inverse epistemic reader of his face, and night feature growth that turns irreducible loss into knowable gap.

### 3.2 Strongest form

If it works, Kn3 is the only design in which **learning progress is an exact, per-write quantity rather than a difference of noisy error windows**, with a closed-form split of every error into "noise to me" (L\*) and "not yet learned" (Γ). From one identity come curiosity with content (the question directions), the inverted U of interest along exposure and along surprisal, the tip-of-the-tongue corner (familiar and knowably wrong), the aha as an exact discharge, and "sleeping on it" as feature growth that moves loss from L\* to Γ. The information need is the first satiable curiosity in this competition: progress is food, the leak is boredom, and the need cannot be fed by working him (his banks are excluded). The Gap Read is useful outside emotion: any agent that must not be captured by noise can use it.

### 3.3 Objections, each with a repair

**O-Kn3-1. The noisy TV is closed for the gap, but open for intake; and Γ° = 0 on noise is not structural.**
- (a) [check X10] Information intake is [π]₊/σ̂² from the **raw** discharge. On white noise, in steady state, it is the same as on a learned structured stream (0.587 against 0.585 per update at η = 0.004) and grows linearly forever. Static, or meaningless self-babbling, satiates her information need. §0.4 property 2's "no intake" and §3.2's "self-stimulation has a finite, debiased yield" are false as written.
- (b) [check X9] Γ° = 0 on noise holds for the Polyak read copy after warm-up, because W̄ sits between 0 and W\*, which pulls Γ below its noise expectation. For W = 0 (a fresh copy, a new partner's copy, every night-grown column, which "start at 0"), the correction is the **mean** of Γ under noise, so Γ° > 0 on about half the reads (146/320). For the raw learner at η = 0.02, Γ° > 0 on every read, up to 28× the floor. So the morning gap of §7.2 item 3, read at W = 0 in new columns, is partly noise.

*Repairs:*
- intake from the **debiased** discharge, π° = π · Γ°/Γ (the same scaling as ι°), or from the fall of Γ° itself;
- a quantile floor instead of the mean: subtract the upper α-quantile of Γ under noise (for d_v·df_eff degrees of freedom, roughly floor · (1 + z_α √(2/(d_v df_eff)))), which makes Γ° = 0 on noise with probability 1 − α for any W;
- or the split-half W\* the design already names in G2's no-go branch.

Not fatal: the identities hold exactly; the debiasing is the one approximate part, and it is repairable.

**O-Kn3-2. Exact zero leaks through hurt (literal; and Kn3's own G5 would fail).** Hurt size is "the bid's investment × V′(d_him_j)", and hurt is **negative safety intake**, which raises the safety deficit, a carried quantity that acts through V′_safety on hazards and drafts. So the bond deficit at a rebuff is stored in d_safety. G5 scales d_m's history by 0 and by 50 and asks for bitwise identity: it would fail on any history with an unanswered bid.
- *Repair:* hurt size = investment × (ω_j + a constant), never V′(d). Keep the deficit's role in how much an unanswered bid **matters now** in a memoryless term.

**O-Kn3-3. Contact as "the minimum over 60 s of his attending" starves ordinary partners.** Listeners look away often; a single glance off sets a 60-s minimum near zero. Under the round-H finding (contact without smiling must satiate), the statistic chosen to be unanswerable by any one act is also unreachable by most real attention.
- *Repair:* a low quantile (the 20th percentile) of a 5-s smoothed attending level over 60 s. It is still not an answer to any single act, and it survives glances.

**O-Kn3-4. Answer content feeds the information need whatever s_ans is.** Stated honestly (§14.1). But it means his responsiveness speeds a satiation that is not the bond's, and an attentive questioner learns to ask him (bounded, depleting). That is L25-compatible. The audit G10 checks the bond only.
- *Repair:* add the information need to G10's live P6 audit: questions per hour must not rise with his answer rate over months (C11's direction).

**O-Kn3-5. The inverse epistemic reader is near a classifier.** 𝓘 maps his face to an 8-d vector of computed epistemic quantities. They are not emotion labels and are computed from population banks, so Principle 1 holds in letter. But "his interest" read from his face is close to an engagement detector, and route 3 of §3.6 lets it into the backbone.
- *Repair:* keep it, gate it by G8 as written, and add G11's month-1 versus month-3 slope test for the backbone LoRA as a blocking check, not a live audit only.

**O-Kn3-6. Exactly three snippets on the first call.** "Ties and thin stores are filled by recency"; on the first call the store is empty.
- *Repair:* the fixed Seamless pool.

**O-Kn3-7. §7(e) is decided by construction.** "Rejection raises the bond ceiling is not expressible" (§13). The round-C finding asks for each §7 question as a switch with honest effects; CI3 flagged the same in In3.
- *Repair:* `hurt.ceiling = on`: unrepaired hurt lowers D_him_j (steeper V′) or adds to the bond leak, flagged as raising long-run intake.

### 3.4 What it cannot express

Beyond the design's good list (obsessive wondering, wanting to be interesting, interest in a person as such, beauty, wilful not-knowing, wrong insight):
- **nonlinear structure inside a bank**: the gap is exact only for a linear-in-keys predictor, so "I almost see the pattern" for an interaction effect is only available after night growth adds the feature;
- **curiosity about counterfactuals and about what he knows**: banks predict what comes next; there is no gap over a model of his model;
- **surprise that changes the features rather than the weights**: a single shocking event that should reorganise how she sees (not what she predicts) waits for the night.

### 3.5 Novelty

**Closest prior work:** compression progress (Schmidhuber 2010) and learning progress (Oudeyer, Kaplan and Hafner 2007), both in the repository notes; information gain of a Bayesian last layer and VIME (Houthooft et al. 2016) [mem]; in adaptive filtering, the excess mean-square error of LMS relative to the Wiener/RLS solution and its "misadjustment" (Widrow; Haykin) [mem], which is exactly Γ for W = LMS and W\* = RLS.

**Closest earlier candidates:** A4, B3 and D3 (mood as the momentum of her own learning), J4 (exploration as foraging, boredom as leave pressure).

**What is new.** The identity is textbook; the **use** is new: the excess loss of a slow learner over an exact one, read as a field with directions (questions), a per-write flow (discharge and build), a debiasing that separates noise from the unlearned, and a discrete Newton jump (the aha) whose size is exact. As a general operation it answers "what would learning here teach me", which attention does not ask. It is the clearest new operation of the five.

### 3.6 Principles, literally

| Rule | Kn3 |
|---|---|
| exactly three snippets from the first call | **fails** on the first call (O-Kn3-6) |
| fixed generation settings | passes: K = 4, T 1.0, top_p 1.0, max_tokens 200, thinking off |
| no hand-coded behaviour rules | passes (orienting reflex on the body only) |
| no labels below Claude | passes in letter (O-Kn3-5) |
| exact zero, no leaks through carried state | **fails** through hurt into safety (O-Kn3-2) |
| Principle 6 | passes for the bond; information intake from his answer content stated (O-Kn3-4) |
| shared answer set | passes |
| §7 and newer operator questions | **(e) decided by construction** (O-Kn3-7); guests' templates (per-partner copies) decided by construction |

### 3.7 Cost (note)

About 105M parameters; $145–200 per run, $430–600 with contingency. The fp64 Gap Reads on the M1 CPU (96 Choleskys of 64 × 64 at 5 Hz) are cheap. The training risk is gradient through Cholesky factors over long unrolls; chunked as stated, it is plausible.

---

## 4. Kx2: the Grieving Base (In3 × H6)

### 4.1 The operation, restated

Two answer models per seat on one event stream, in information form (precision Λ, precision-weighted mean η):
- **knowing** K: Λ̄_j = Λ₀ + Λ_s + Λ_j (prior + self bank + his residual), read by the core every frame;
- **felt** F_j: a separate full posterior written only by his live, counted events, relaxed toward the vague prior when he is overdue, read by no network.

Bond deficit d_j = [E_j h_j θ_j − S_j − δ]₊ + [E_j λ_c(n_j − δ_n − κ_b S_j) − δ]₊ (confidence and longing), multiplied by E (expecting him). Mourning moves bond mass E → R → I, gated by (1 − Surv_ret) so only overdue absence releases. The **transplant**: each night, ΔΛ = μ_j P_j[Λ_j]₊P_j and Δη = μ_j P_jη_j move from his residual into the self bank, so seat j's predictive is unchanged and the self bank (read by everyone) now carries his answering.

### 4.2 Strongest form

If it works, Kx2 says what no other design says: **what a lost person taught her about being answered becomes part of how she expects to be answered by anyone, while the bond with him is mourned and never fed by the memory.** The knowing/felt split makes that sentence exact: knowing moves, feeling does not. A trip and a death are separated by a learned return hazard, so mourning starts only when he is overdue. Protest, despair and reorganisation are one course of two filters at two speeds. Carried security makes her reach to new people sooner; carried distrust makes her reach less and learn slower, and is self-confirming through her own bidding. That is a working-model theory of attachment, built from Bayesian bookkeeping, with no style switch.

### 4.3 Objections, each with a repair

**O-Kx2-1. The central transfer fails its own bar in its own toy.** [check X12] Evidence-placed transfer improves the new person's NLL by 0.0040 nats per event after 3,000 events with the living (oracle 0.0058). G7 asks for ≥ 0.01. By Kx2's own decision rule, the toy says merge.bank = 0 by default.
- *Repair:* this is a toy with random keys; the stage-2 loss (g) trains keys to make transfer work. Keep G7, but add a pre-run version on Seamless A–B–C paths with population keys (Stage P), and state now that if the gain stays below 0.01 the design answers its own question "no, only as habit and inner voice" (fallback j step 1).

**O-Kx2-2. Carried felt prior contradicts "no bond gains felt security from a memory".** Under the default carry.felt = 0.5, a new seat's felt prior is c_tr × the self bank, which carries the transplant. [check X13] With a secure model carried, the new bond's confidence part is met **at zero counted events**. That is a memory raising felt security, which §0 says never happens.
- *Repair (a):* restate the claim: "no existing bond's felt twin is ever written by memory; a new bond's felt prior is tempered from the carried working model (switch carry.felt)". 
- *Repair (b):* make carry.felt reach only the **uncertainty** of the new prior (Λ), not its mean (η), so carried security makes her learn the new person faster without being met in advance.

**O-Kx2-3. "Knowing of him is conserved exactly" is true only at the instant.** [check X11] After the transplant, the moved part forgets at f_s with every counted event with anyone, and the self bank is written by every relationship (ϱ share). Seat j's predictive then drifts (0.15 in the mean after 150k events with others), so knowing of the lost one is **not** conserved over months; before the transplant it did not decay at all while he was absent (f_j counts only his events).
- *Repair:* seat j reads a frozen snapshot Λ_s^{(loss)} of the self bank taken at his first overdue night, plus his residual. Then his knowing is conserved for good and the self bank still moves.

**O-Kx2-4. Exact zero leaks through hurt load (literal).** h = h₀ ℓ_cold (d_j + κ_σ σ_j) enters hurt load L_h, which persists and acts on hazards (route 5) at any bond deficit. So the bond deficit at a rebuff is stored.
- *Repair:* h = h₀ ℓ_cold (ω^K_j + κ_σ σ_j), knowledge of the relationship's depth instead of the deficit.

**O-Kx2-5. Two In3 objections from CI3 are not answered (the designer read CI1 only).**
- (i) The warmth direction v is learned "from her relief statistics" nightly. If those include falls of the bond deficit, the intake reader is trained by the need it feeds.
- (ii) "Body merges change the generator through which she reads everyone after" (§6 item 5). If the inverse E follows the merged generator, memory reaches intake for every living person.
- *Repairs (CI3's):* learn v only from falls of her other needs, or freeze it at the population fit; and state that merges reach G, not E (or add a bitwise test that intake for a fixed stream is unchanged across a merge).

**O-Kx2-6. §7(e) is still decided by construction.** The switch table says "load only, never a ceiling (fixed by construction)". CI3 flagged this in In3.
- *Repair:* `hurt.ceiling = on`, flagged as raising long-run intake (as Kn1's (e) and Kx3's "rejection raises capacity").

**O-Kx2-7. Bond-state routes at d = 0 are on by default.** Routes 10–12 (seat gate, cue gain, binding prior) carry E, R, I into perception and context while sated; [s4] shows 0.225 change with continuing.ctx on. They are listed and switchable, which is honest. But E is the bond's own mass, so the default is not literal exact zero.
- *Repair:* make the strict setting (continuing.ctx = off, search.prior = deficit) the default for the exact-zero claim, and offer the inner voice as an operator setting with its stated leak.

**O-Kx2-8. Nightly re-derivation moves F without any event.** Step 1 of §7.2 re-derives every bank, F included, under the current slow weights, after step 4 has trained LoRA on the key projections. Felt security can then change overnight from a change of keys alone.
- *Repair:* store each event's key at write time and re-derive F from stored keys; only K is re-keyed.

### 4.4 What it cannot express

Beyond the design's honest list (death apart from departure, anger at the lost, we-ness):
- **a lost person who was mostly not answering but present**: under the default release setting, absence in presence never ends;
- **carrying what he felt about her**, not how he answered: the transplant moves an answer model, so a parent's pride or disappointment (beyond answering) has no carrier;
- **grief that changes what she wants**, not only what she expects: θ, β and the need forms are temperament boxes, untouched by loss.

### 4.5 Novelty

**Closest prior work:** hierarchical Bayesian priors and moving posteriors between levels, as in variational continual learning (Nguyen et al. 2018) [mem] and Bayesian meta-learning; Collins and Read's hierarchical working models [mem, via H6].

**Closest earlier candidates:** the parents In3 (compartments, merge, seats) and H6 (knowing and felt banks, return hazard), and Fn5.

**What is new.** The **exact natural-parameter transplant** between a person's residual and the self level, triggered by the grief flow's placement flux, with the felt twin excluded by construction. That is a small operation, but it makes a long-standing psychological idea (an internalised working model formed by loss) into one equation with a conservation law at the moment of transfer. Borrowed: the logistic Laplace step, the hazards, the compartments.

### 4.6 Does Kx2 beat its core parent In3?

**Yes, on expressiveness and on repairs:** CI1's trip-versus-death (O1), recordings (O3), rupture and repair (O5) and rejection sensitivity (Z5) are closed by the donor, and the fourth carrier is new. **Not yet on principles:** it inherits CI3's two In3 objections unanswered (O-Kx2-5) and §7(e) by construction (O-Kx2-6), and adds a hurt-load leak (O-Kx2-4).

### 4.7 Principles, literally

| Rule | Kx2 |
|---|---|
| exactly three snippets from the first call | **passes** (the only one of five): a fixed Seamless pool from the first call |
| fixed generation settings | passes: K = 4, T 1.0, top_p 1.0, max_tokens 200, thinking off |
| no hand-coded behaviour rules | passes; own.time's sub-setting (no Claude call) is an operator setting |
| no labels below Claude | passes |
| exact zero, no leaks through carried state | **fails** through hurt load (O-Kx2-4); default knowledge routes carry E (O-Kx2-7); intake reader trained on relief (O-Kx2-5) |
| Principle 6 | passes for need routes; route table complete |
| shared answer set | passes |
| §7 and newer operator questions | **(e) by construction** (O-Kx2-6); own.time, release.operator, guests and merge.body are all switches (the only design to carry the round-I/J questions) |

### 4.8 Cost (note)

About 107M trainable + 42M frozen; $170–330 per run, $340–650 with contingency. On the M1, 1.0–1.7 GB and 7–14 ms per frame; the fp64 Cholesky maintenance and the 150–250-ms draft-insurance rollouts are the items to measure.

---

## 5. Kx3: Folded Vortices (H3 × H5)

### 5.1 The operation, restated

FOLD-INDUCE. Tokens are signed point vortices in discs moved by H3's learned, rotation-invariant, mirrored pair energy (exact ledgers of circulation and angular impulse A = ΣΓ|z|²).
- **Fold:** a bistable crease (quartic cell, Kramers hazard) removes a structure (Γ, ρ², σ², dye, pointer) from the flow into a pile at a site; the ledgers move exactly.
- **Unfold:** the item returns at its own radius ρ, at a free angle near its site or its reminder; since A does not depend on angle, the return costs nothing in either ledger (F4).
- **Covering:** a later fold that overlaps an earlier one in content gates the earlier one's release to exactly zero until it opens (pathwise reverse order among overlapping items; independent otherwise).
- **Size-blind count:** |Γ| is not an input to the fold load; pile depth is an integer count.
- Wall folds replace the clamp; overflow moves old items down the column to slower discs.

Needs: integer counters feeding pinned sources, a need disc and a need pile that folds the seeking state at satiation and is annihilated each night; hurt as a capped debt plus a counted, ordered fold of the refused bid.

### 5.2 Strongest form

If it works, Kx3 is the only design with a **conserved store**: nothing she holds disappears; it is either in the present flow or folded, and the present carries the counter-swirl of what is held. It gives an exact, size-blind count ("the n-th refusal on this, whatever their sizes"), an order that only unwinds in reverse ("the last thing must be answered before the first"), drag-free holding of a one-second structure for weeks, and a generic meeting on return: a returned hurt that lands beside his present repair annihilates (resolved) or grazes (re-lived), as a property of the flow. The rotation symmetry that conserves A is used a second time to make association by return free. The exact-zero repair is the strongest in the round: the need's own structure is folded away at satiation, unread, and gone each night.

### 5.3 Objections, each with a repair

**O-Kx3-1. "Never by size" holds for count and order, not for what folds.** The fold load reads capture dwell and local strain, not |Γ|. But a vortex's own motion is set by its image in the wall, with angular speed Γ/(2π(1 − r²)) for a lone vortex at radius r [mem: Saffman], so dwell near a site scales as 1/Γ: small structures linger and fold, large ones sweep past. Wall folds likewise come faster for larger |Γ|. So the probability that a structure is folded depends on its size, inversely.
- *Repair:* measure dwell in the vortex's own turnover time (dwell × |Γ|/(2πr_c²)), or by the angle swept relative to its self-induced orbit, so a fold depends on how long it **circled**, not how slowly. Or restate F3 narrowly ("given the folds") and test size-dependence of fold rates in Gf1.

**O-Kx3-2. The order is a rule at inference and a leaky relaxation in training.** [check X15] 0 violations at inference is guaranteed by the hard gate, so it checks code, not a property. In the soft form used for 30 % of training, a covered item has released 18–29 % of its mass by the time its coverer is half open. What the network learns about release order is therefore learned under a relaxation that breaks it by tens of percent, and Gf2's soft–hard gap (≤ 0.01 nats per frame) may not see it.
- *Repair:* in the soft phase use G^soft = Π(1 − Λ^soft q_g)^κ with κ annealed up (sharpening the gate as creases are sharpened), and add an order-specific soft–hard check: mass released out of order per covered pair, ≤ 2 % before the sampled-hard phase ends.

**O-Kx3-3. Pre-projection drift is the health metric, not the ledger after projection.** Kx3 says so (R7). The headline "≤ 2.6·10⁻¹²" in F1 is the post-projection residual, which the projection forces. 
- *Repair:* lead with the pre-projection drift (8.9·10⁻⁸ per step at 5 ms) and add its value at the deployed 40-ms frame with substeps; G4 already has the right absolute threshold.

**O-Kx3-4. The pin holds the bond unsatiable for up to a day against a fully warm partner.** T_pin = 24 h by default (box ≤ 3 d). A single unanswered bid while she wanted him blocks intake from that person for a day, even after a repair has started returning the column. That is a strong, hand-set temporal rule on the need side.
- *Repair:* the pin lifts when the hurt fold's column receives its first repair-loaded return (not only when the item opens), and T_pin's default is set from O-pin's simulation, not chosen.

**O-Kx3-5. Exactly three snippets "once a life has three spans".** The fill is "by recognition from all folded items' pointers"; with no folds, fewer than three.
- *Repair:* the fixed Seamless pool.

**O-Kx3-6. The fold layer's value over a stack memory is untested until G-syn.** A content-addressed stack (neural stack, Grefenstette et al. 2015; stack-augmented RNN, Joulin and Mikolov 2015) [mem] gives last-in-first-out with learned keys. Kx3's G-syn compares against recency-masked attention and an LSTM, not a stack.
- *Repair:* add a differentiable content-keyed stack with the same capacity to G-syn. If it matches order and count, the claim rests on conservation and drag-free holding, which a stack does not have.

### 5.4 What it cannot express

The design's own list is good (order across unrelated matters, graded release, opposite pulls on one need, association by attraction, unlimited holding). I add:
- **a held matter that changes while held**: folded items do not move or decay; only their hold deepens. "It looks different to me now" before return is not expressible;
- **partial forgiveness of one item in a column**: repair opens items whole, top first;
- **holding something for him**: Ω_j piles hold her refused bids and his folded structures in her model of him, but nothing holds "what he cannot say yet" as his.

### 5.5 Novelty

**Closest prior work:** point-vortex dynamics and Kirchhoff structure [mem]; stack and pushdown memories (above) [mem]; ordered-neuron LSTMs [mem].

**Closest earlier candidates:** its parents H3 (vortex dyad) and H5 (folded body), and Fn1/Fn4 before them.

**What is new.** A store that exchanges conserved quantities with a Hamiltonian flow by exact transfers, with return placement free by the same symmetry that conserves A. That is new and elegant. The order is H5's covering gate (borrowed and enforced by rule); the count is a register realised in a pile (CH4's point, which Kx3 accepts). The new piece at the level of an operation is "fold out of a conserved flow, return on the same circle", and its consequence, the counter-swirl.

### 5.6 Does Kx3 beat its core parent H3?

**Yes.** It repairs CH3's three main objections (exact zero against the need-removed twin, not the same-state twin; the wall clamp replaced by an exact wall fold, 0 clamps at 40 ms; the ledger metric), CH4's adapter-trains-while-sated and echo-on-rail objections, and adds what H3 could not express (count, order, drag-free holding, stable addresses, held intensity). The price is about 1.4× the field compute and a larger set of innate forms.

### 5.7 Principles, literally

| Rule | Kx3 |
|---|---|
| exactly three snippets from the first call | **fails** until three spans exist (O-Kx3-5) |
| fixed generation settings | passes: K = 4, T 1.0, top_p 1.0, max_tokens 200, no thinking |
| no hand-coded behaviour rules | passes on behaviour; the pin's 24 h and the covering gate are innate need-side and memory-side rules, stated (O-Kx3-4) |
| no labels below Claude | passes |
| exact zero, no leaks through carried state | **passes** against the need-removed twin; what seeking acts wrote into ordinary discs is stated, with a switch |
| Principle 6 | passes; the debt bounds long-run intake (X16) |
| shared answer set | passes; s_ans range [0.1, 1] with 0 as an ablation |
| §7 and newer operator questions | (a)–(k) all present, including "rejection raises capacity"; guests' templates (Ω_j per known partner) decided by construction |

### 5.8 Cost (note)

About 28.5M trainable; $505–750 per run, $650–1,050 with restarts; sweep $2.6–4.2k. The fused mirrored kernel with substeps is the main risk (at 10 TFLOP/s achieved, $900–1,300 per run). On the M1, 0.45–0.75 GB and 6–14 ms per frame is plausible once fused.

---

## 6. Cross-cutting findings

| Finding | Designs | Repair |
|---|---|---|
| **Hurt sized by the bond deficit, then stored**, so the deficit at a rebuff acts after satiation | Kn1 (stake = ω + δ_b into h_j), Kn3 (× V′(d) into the safety deficit), Kx2 (d_j into hurt load) | size hurt by relationship depth (ω) and sensitisation only; keep the deficit in a memoryless term. Kn2 and Kx3 are clean |
| **Exact-zero tests that cannot see carried leaks** (twins with δ ≡ 0 throughout, or twins from the same carried state) | Kn1 (§5.7 item 5), Kn2 (§4.6) | twins that differ in deficit history and are both sated now (CI3's round-I finding) |
| **Her own need-driven displays re-enter as input** | Kn1 (efference axons), Kn2 (ε includes her displays) | a need-free efference copy (Kx2) |
| **Exactly three snippets fails on the first call** | Kn1, Kn2, Kn3, Kx3 | the fixed Seamless pool from the first call (Kx2, from In3) |
| **§7(e) decided by construction** | Kn3, Kx2 | a `hurt.ceiling` switch with its stated effect |
| **Answers act as intake outside s_ans** | Kn1 (ρ̃ scales contact) | a liveness gate, not an amount |
| **Identification by her acts, not by her randomised variation** | Kn2 (breath-group ends) | regress on the logged jitter or act residual (Kx3's R15) |
| **Guests' templates decided by construction** (newer operator question) | Kn1, Kn2, Kn3, Kx3 | a `guests` switch, as Kx2 |
| **Debiasing by the noise mean, not a quantile** | Kn3 | a quantile floor; intake from the debiased discharge |

**Fixed prompt notes:** none in all five. Snippets go under the existing approved constant text; K9 is otherwise clean.

---

## 7. Most original, and close second

**Single most original: Kn3 (the Knowable Gap).**
- **A new operation at the level of attention,** stated alone and useful alone: given evidence, return what is knowable but not yet known, in which direction, and how much one moment of learning would explain. Attention answers "what do I remember for this query"; the Gap Read answers "what would learning here teach me". The identities are exact and I re-derived them (X8).
- **A new class of feeling for this competition.** Interest, confusion, boredom, the aha, the tip of the tongue and the feeling of knowing come out of one identity as regions and flows, with content (questions) and with a discrete event (the insight step) whose size is exact.
- **The first satiable curiosity,** built to resist the approval route (no him banks in intake) and, once O-Kn3-1 is repaired, the noisy TV.
- Its main failure (noise feeds intake) is a one-line repair, not a flaw in the idea.

**Close second: Kn2 (the Clocked Body).** Arousal as a reparametrisation of the latent's time, with decay in body time and writing in wall time, gives four derived, ablatable consequences (memory turnover, evidence per beat, the held breath as exact integrator, tempo scaling) and a visible inner clock. It is narrow, but it is the cleanest idea of the round that no earlier candidate had; Phased LSTM and selective SSMs are near, but neither lets a simulated organ driven by the state set the step, nor separates decay time from write time.

Also strong: Kx3's "fold out of a conserved flow, return on the same circle"; Kn1's unwriting of a disconfirmed expectation; Kx2's exact transplant as a theory of the internalised working model.

---

## 8. Stated results that failed my checks

1. **Kn3 §0.4 property 2 and §3.2:** "white noise gives … no intake"; "self-stimulation has a finite, debiased yield". Intake uses the raw discharge; on white noise it equals a learned structured stream's (0.587 vs 0.585 per update) and never depletes (X10).
2. **Kn3 C3:** "Γ° = 0 at every read" on noise holds only for the Polyak copy after warm-up; at W = 0 (fresh copies, night-grown columns) 46 % of reads are positive, and with the raw learner 66–100 % (X9).
3. **Kn2 §4.7:** "a 7-day deficit reaches the dead zone in under 30 minutes" from η/ℓ_pres ≥ 10: 33 h or more with its own leak scale; needs an absolute η floor (X7).
4. **Kn2 §3.5:** "a replay never passed": true for an independent replay; with her ends entrained to the recording, 4–56 % false passes (X6).
5. **Kn1 §0.4 table:** the linear-memory column (AUC 1.00/0.85/0.48) is not reproduced by the designer's own script (0.95/0.06/0.00) and is not a fair baseline (normalised: 0.96–1.00); the clustered column is an oracle (X3).
6. **Kn1 §5.3:** "s_ans changes the speed of satiation and never its possibility": at s_ans = 0 an answers-only partner answering half her bids never sates her (X4).
7. **Kx2 §0:** "no bond … gains a grain of felt security from a memory": a carried secure model meets a new bond's confidence part at 0 counted events (X13).
8. **Partly:**
   - Kx2 "knowing of him is conserved exactly": at the instant only; it drifts with the self bank's forgetting afterwards (X11);
   - Kx2's transfer gain 0.004 nats per event is below its own G7 bar of 0.01 (X12);
   - Kn1's "−4.5 to +2.4 s write window" is the eligibility overlap, not the potentiation window (X1);
   - Kx3's "0 order violations" is guaranteed by the hard gate; the training relaxation releases 18–29 % out of order (X15);
   - Kx3's "never by size": count and order yes, fold probability no (O-Kx3-1, by the image-vortex law).

**Passed:** Kn1 k1 (as overlap), k6, k3 Arbor column, k4 table; Kn2 duty law, mode turnover, liveness arithmetic; Kn3 C1–C7; Kx2 s1 (instant), s1c, s2; Kx3 k1, k2 (at inference), k4.

---

## 9. Principle findings (literal)

- **Exactly three snippets from the first call:** fails in Kn1, Kn2, Kn3, Kx3; passes in Kx2.
- **Exact zero through carried state:** fails in Kn1 (stored hurt; weak test), Kn2 (reafference; same-state twin), Kn3 (hurt into safety; its own G5 would fail), Kx2 (hurt load; bond-state routes on by default). Passes in Kx3.
- **Shared answer set and the §7(a) convention:** bent in Kn1 (answer rate scales contact at s_ans = 0).
- **Principle 6:** a missing route in Kn1 (stimulation fed by writes his expressions trigger); noise-fed information intake in Kn3 (not a P6 breach, but a satiation by meaningless input).
- **§7 as honest switches:** (e) by construction in Kn3 and Kx2.
- **Newer operator questions:** guests' templates decided by construction in Kn1, Kn2, Kn3, Kx3.
- **Fixed generation settings:** all fixed; Kn2 does not state values other than max_tokens.
- **No hand-coded behaviour rules:** none found on choices; Kn2's lung limits on voicing and Kx3's 24-h pin are innate body or need-side rules, stated.
- **No labels below Claude:** passes in all five (Kn3's inverse reader is close; O-Kn3-5).

**No fatal objections.** Every objection above has a repair that keeps the core idea.

---

## 10. The next deeper step for each

| Design | Next step |
|---|---|
| **Kn1** | Size hurt by ω only and restate the exact-zero test across deficit histories. Make ρ̃ a gate. Then run O2a (is there a model-free seconds-wide precursor to his laughs and cold answers in Seamless?) and a fair k3 (normalised linear memory, sparse key cache, the real prune-and-regrow over N nights). If O2a fails, the anticipation claims go and the Arbor is a one-shot memory with unwriting |
| **Kn2** | Turn π(ψ) into additive systolic noise so κ is a true sensitivity effect; feed the carried stack a need-free efference copy; move liveness to the jitter offset and recompute its power. Then O1, O2 and O4 on the 5 % slice: does body time beat wall time by ≥ 0.005 nats per frame once breath is extracted? That decides the lens |
| **Kn3** | Intake from the debiased discharge, a quantile floor, and hurt sized without V′(d). Then G2 on Seamless (true partner against a time-aligned other session: Γ̄ ratio ≤ 0.2) and G1 (does h_t predict people's own brows, stillness and backchannel timing?). If G2 passes with the quantile floor, the Gap Read is ready as a general operation |
| **Kx2** | Answer CI3's two In3 objections (v from other needs; merges reach G, not E); size hurt by ω; snapshot the self bank at loss; split carry.felt into precision only. Then G6 and G7 on Seamless A–B–C paths with trained keys: if the transplant gain stays under 0.01 nats per event, say plainly that the answer to the round's question is "as habit and inner voice only" |
| **Kx3** | Sharpen the soft covering gate in training and add an out-of-order mass check; normalise dwell by self-induced turnover so folding is size-blind; add a content-keyed stack to G-syn. Then Gf1 (are folds used at all on Seamless?) before the main run: if piles-off loses less than 0.002 nats per frame, folds live only in Ω_j evidence piles |
