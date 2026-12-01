# Critic CN2, round N: mathematics, ML and the Mac, novelty and principles

**Written:** 2026-12-01, by an independent critic who designed and critiqued nothing earlier in this competition.

**Reviews:** N1-epistemic, N2-interoceptive, N3-circadian and N4-solitude. I did not open critic-CN1.md or any other critique of these designs.

**Procedure:** the sixth decision's replacement procedure (round-A/00-critic-brief.md), applied to each design in order:
1. strongest form;
2. objections, each with a repair, marked FATAL only if no repair keeps the core;
3. novelty;
4. cost, as a note.

Scores are neither averaged nor ranked.

**What binds:**
- round N's brief and the chain it points to;
- the pre-§7 fixes with the shared answer set (round-E/pre-s7-fixes.md and its addendum);
- brief.md Principles 1–10;
- the round-K findings that round N's brief makes binding;
- prices from notes/gpu-cost-and-mac-inference-2026.md (A100 80 GB at $1.79/h, RunPod Secure).

**My checks:**
- Scripts are numpy/scipy in fp64, in /tmp/claude-0/cn2/, outside the repository.
- Files: n1.py, n1ac.py, n2live.py, n3.py, n3b.py and n4.py.
- I also re-ran N1's own c7_hurt.py and c10_twin.py from copies.
- Each check tests the mathematics as stated, on toy streams. None of them is evidence about people.
- Each result is tagged **[CN2 ran]**.

---

## Cross-cutting findings (they apply to more than one design)

### X1. All four send strangers' words as her past

**What the designs do.** All four fill empty snippet slots from a fixed pool of Seamless transcript spans and place them exactly like lived snippets, with no framing:
- N1 §6.2;
- N2 §6.4;
- N3 §7.2 (R4);
- N4 §8.2.

Under K9 Claude reads snippets as "earlier conversation". So on her first call she is given remembered exchanges with him that are strangers' words. My brief states the rule literally: never strangers' words as her past.

**N1 is the worst case.** Its 64 pool spans stay in the store for her whole life and "compete under the same score". A stranger's sentence can therefore surface as her memory in month six, and not only on day one.

**Repair, which keeps every core:** fill the first call's slots from **her own first moments**.
- The episodic store writes from the first second.
- By the first Claude call (his first phrase end) at least one lived span exists.
- Split it at clause or phrase boundaries into three spans. Where there is truly only one, repeat the latest span.
- The count stays three and every word is lived.

**Fallback, if the operator prefers:** three operator-approved constant spans written as hers, listed with the fixed prompt text for his approval.

**This is not FATAL for any design.** Snippet filling is peripheral to every core.

### X2. Answers as a gate at s_ans = 0

**The tension.** Under the pre-§7 convention, at s_ans = 0 "no answer counts". Two designs still let his answers decide whether contact intake flows at all:
- N1 (live_j is set by "any act or any answer" within 60 s);
- N2 (G^resp opens on an identified answer).

The intake is binary, not graded. This is CK3's own repair, so it is lineage and not a new fault.

**What it means in practice.** At s_ans = 0, a partner who answers once a minute against one who never answers makes a 100 % difference to intake. The operator should know this before answering §7(a).

**Repair:** take liveness and the gate from his **unbid** activity and from jitter tracking only, as N4 does with α_j and N3 with L_j. Offer the answer-opened gate as a separately named setting.

### X3. "Bitwise identical" claims

Every design states a bitwise twin or invariance test. I re-ran N1's (below). Each is true by construction only if the code has no deficit path into any carried tensor, and the designs show that by tables.

One stated result, N4's Proposition O, is **not** bitwise as written: see N4 O1.

---

## N1. The Certified Gap

### N1 (1) Strongest form

**The core.** Every memory bank of hers holds two learners on the same evidence:
- an exact ridge solution, held as decayed sufficient statistics split into two interleaved folds;
- a slow delta-rule writer W whose averaged copy W̄ is the only thing read.

**The certified gap.** The read is Γ^c = [½(L(W̄) − L^cv)]₊: the slow learner's in-sample loss minus the two-fold cross-validated loss of the exact one.
- It is an exact identity: in-sample gap = 2Γ^× + O, where O is the measured optimism.
- So every error splits into three parts:
  - what her features cannot carry (L*);
  - what is knowable and not yet known (Γ^c);
  - what the evidence cannot yet vouch for (thinness θ).

**What follows from the read.**
- Interest, confusion, boredom, the aha and its retraction become the felt shape of one certified quantity and its flows (π^c, β^c, alignment, escrow).
- The information need is fed only by certified closure, so its supply is bounded: lifetime intake ≤ initial certified gap + certified build (P3).

**What it makes possible that nothing else in this round does:**
- a curiosity drive with a **noisy-TV closure that is a theorem about the evidence**, not about the learner;
- a per-query answer to "how much would learning here teach that the evidence vouches for".

That is a read no attention head, TTT layer or ensemble gives with an exact decomposition. The best fill for the gap the designer left is temporally blocked folds (O1).

### N1 (2) Objections with repairs

**O1. Interleaving by parity certifies autocorrelated noise. This is the main mathematical finding.**

*The design's argument (§0.3):* parity folds protect against drift.

*The failure:* they also put near-duplicate neighbours into opposite folds. Then the cross-validated loss is optimistic, so Γ^× > 0 on pure noise that is merely smooth in time: a lava lamp, a slow TV picture, smooth prosody that carries no information. This is the Granger–Newbold spurious-regression problem leaking through cross-validation.

*Test, with smooth keys and noise that is independent of the keys (n1ac.py; d_k 16, d_v 8, τ̄ = 1000, η = 0.02, 8 seeds, 3,000 updates) [CN2 ran]:*

| Per-update autocorrelation ρ | Parity folds: positive Γ^c reads (W̄) | W = 0 positive | Sampled intake | Blocks of 100 updates: positive |
|---|---|---|---|---|
| 0 (iid) | 0/712 | 0/8 | 0 | 0/712 |
| 0.9 | **712/712** | **8/8** | **13.4** | 0/712 |
| 0.98 | **712/712** | **8/8** | **47.7** | 0/712 |

- §11 of N1 names the risk ("real streams have dependence … G2 tests it"), but treats it as a measurement question.
- It is decisive at ordinary 5 Hz feature autocorrelation: face and prosody features have correlation times of seconds, that is 5–25 updates.
- The stated 0/400 and the intake of 0.01 hold for iid streams only.

*Repair, which keeps the core (h-block cross-validation; Burman, Chow and Nolan 1994; Racine 2000):*
- assign folds by alternating blocks of B updates, with B ≥ 3 × the bank's estimated correlation time, plus a buffer of one correlation time dropped at each block boundary;
- slow copies keep parity across slow updates, which are already decorrelated.

*What the repair costs:* blocks see slightly different nonstationarity, so the certificate becomes conservative under drift faster than B. B ≈ 50 updates (10 s) against τ̄ = 1000 is a small price. G2 should report the false-positive rate on Seamless as a function of B.

**Not FATAL:** the identity, the flows and the supply bound survive unchanged.

**O2. The gap is conditional on the keys, and the keys are learned.**
- A backbone trained end-to-end can make k_t carry more of v_t's past, and so manufacture certifiable structure from what was noise. The certificate is a property of (k, v), not of the world.
- *Repair:*
  - freeze the bank key and value maps during living, except in nightly growth;
  - count a feature spawn's certified gap only on evidence after the spawn, which N1 already half does.

**O3. Live gate at s_ans = 0.** See X2. *Repair* as there.

**O4. Strangers' words as her past.** The permanent 64-span pool. See X1. *Repair:* remove the pool and use her own first spans.

**O5. Labels and rules.**
- None found below Claude.
- The insight escrow (α_max = 1, T_v = 25) is an innate *form*, not a behaviour rule.
- The hurt rule is sized by investment × depth (C7) and has no deficit in it.

**O6. Expressiveness.** Epistemic feelings are richly covered. Mood that is not about knowing (sadness at loss, warmth) runs only through the backbone and the bond. That is a scope limit, not a flaw.

### N1 (3) Novelty

**Borrowed parts:**
- compression or learning progress (Schmidhuber 1991/2010; Oudeyer's IAC 2007);
- noisy-TV robustness by disagreement or ensembles (Burda et al. 2018; Pathak et al. 2019);
- cross-validation and prequential loss (Stone; Dawid);
- fast-weight and TTT layers with the delta rule (Schlag et al. 2021; Yang et al. 2024 DeltaNet; Sun et al. 2024).

**New, at the level of attention:**
- a read that, per query, returns **certified learnable residual**, with an exact decomposition and a telescoping supply bound;
- discrete insight steps with a prequential escrow verdict.

This is more than a renaming of learning progress. The certificate is on the evidence, so W = 0 is safe and the bound is exact. **Useful on its own:** yes, as an exploration bonus for any linear fast-weight memory.

### N1 (4) Cost (note)

- **Stated:** $150–225 per run (85–125 A100-h), or $450–675 with 3× contingency.
- **Assessment:** plausible. Blocked folds (O1) cost nothing extra.
- **On the Mac:** 96 bank copies × about 0.5 Mflop per read at 5 Hz is about 50 Mflop per read, a few ms in fp64 on one core. The 40M backbone fits comfortably within 3 GB.

### N1 checks

| Stated | My check | Result |
|---|---|---|
| 0/400 positive on noise; noise intake 0.01 | iid noise, my own implementation: W̄ 0/3,980, W = 0 0/400, intake about 10⁻⁴ | **holds for iid only**; fails at ρ ≥ 0.9 (O1) |
| structured intake stops once learned | gap 66 at 500 updates, 0 from about 2,000; cumulative intake flat at 10.7 after | holds |
| bitwise twin (C7, C10) | re-ran the designer's scripts: N1 rule 0 difference; Kn3 rule 146; efference copy 0, displayed body 8.9·10³; ten rebuffs 1.00 → 1.01 against 0.66 | holds (toy) |

---

## N2. The Clocked Body, deeper

### N2 (1) Strongest form

**The core.** Her latent is a complex-diagonal SSM.
- Each mode's decay and rotation run in **body time**: heart beats, breaths or wall seconds.
- Writes run in wall time.
- In systole, writes carry added noise with the matched gain, a genuine loss of d′.

**Five consequences** fall out of the clocking:
- arousal shortens memory but not reaction;
- arousal costs evidence per beat;
- a held breath holds the moment;
- waiting feels longer when aroused;
- heart and breath can come apart (autonomic dissociation).

**Two bodies:**
- she reads his rhythms with copies of her plant;
- a phase-coherence tensor at three scales is a perceived stream;
- a slow linear model says when a pair co-regulates (diffusive coupling) and when it co-dysregulates (reactive loop gain above the product of the recovery rates).

**Liveness** is a valid test martingale on her own seeded act jitter. A recording cannot react to a draw it has not seen, so by Ville's inequality P(false pass) ≤ 1 % under any model of him.

**What it makes possible:**
- timing phenomena as consequences of one clocking law, not separate rules;
- a liveness test whose validity needs no correct model of him.

### N2 (2) Objections with repairs

**O1. Strict liveness is graded, so replays are fed.**

*The design:* strict mode sets L_j = min(1, S⁺/ln 100), so intake scales with S whenever S > 0. Ville bounds the probability of crossing ln 100. It says nothing about the time S spends between 0 and ln 100.

*Test with the design's parameters (n2live.py: response 0.5, lag 0.25 ± 0.3 s, background 0.125/s, slope 0.6, σ_δ 0.4 s, 240 acts, 300 runs) [CN2 ran]:*

| Partner | Crossed ln 100 | Mean strict L_j over 20 min | Known-partner prior revoked within 240 acts | Median acts to revocation |
|---|---|---|---|---|
| live | 99.3 % | 0.81 | 0.3 % | not reached |
| replay entrained to her plan times (not her jitter) | 0.7 % | **0.016** | 98 % | 64 (about 5 min) |
| independent replay | 0.3 % | **0.029** | 72 % | 167 (about 14 min) |

What this shows:
- The ≤ 1 % false pass **holds** as stated.
- Strict mode still feeds a replay **2–3 % of full contact intake**. That leak is small, but it is not zero.
- Under the known-partner prior, a replay is fed fully for a median of 5–14 minutes, and 28 % of independent replays are never revoked within 20 minutes.

*Repair:*
- make strict mode absorbing and binary: L_j = 𝟙[sup S ≥ ln 100];
- give the known-partner prior an expiry: it lapses after T₀ = 3 minutes unless strict has passed;
- report revocation times in O6.

**O2. The self-clocking loop breaks the parallel scan, so the training cost is optimistic.**

*Why:* z sets (s̃, p̃, u_b), these set the clocks, and the clocks set Δs, which multiplies z's own decay. That is a nonlinear recurrence.
- Teacher forcing breaks the loop only where heart and breath are measured: breath from audio and thorax, heart only where rPPG passes.
- The scheduled sampling over the last 30 % of steps makes it sequential again.

*Repair:* chunk-lagged clocking. Compute Δs for a chunk of 64 frames (about 2 s) from the previous chunk's z, and run the parallel scan inside the chunk. That costs one chunk of lag on the clocking route only.

*Without the repair:* MFU near 1 %, so the main run is about 100 A100-h, about $180. See the cost note.

**O3. The d′ loss is put in by hand, not derived.**
- 0.707 against 1.000 is exactly 1/√(1 + ρπ) at ρπ = 1. My arithmetic agrees, and the check is correct.
- But it is a consequence of choosing to inject noise, not a finding. The systole literature is mixed: some threat-related enhancement, some attenuation (Garfinkel; Critchley) [mem].
- *Repair:*
  - make ρ_m a bounded learned parameter per mode family, signed through a gain on a prior, so that evidence from Seamless (with rPPG) can set it toward 0;
  - keep the innate value as a switch (h) temperament setting.

**O4. Answer-opened responsiveness gate at s_ans = 0.** See X2.

**O5. Strangers' words as her past.** The Seamless snippet pool. See X1.

**O6. Her heart is simulated.**
- In training, her autonomic heads are taught only where rPPG passes (O2/O3).
- Elsewhere, f_c follows learned readouts with no target, so D5 (felt duration in heart units) could be learned on breath alone.
- *Repair:* state D2 and D5 as conditional on O3 passing. Otherwise clock the heart modes from the breath-coupled RSA model only, which keeps the form.

**Principles.** Clean apart from O1 and X1–X2.
- No labels.
- The breath and sigh reflexes act on the body, not on choices.
- Exact zero is stated per path, with the AEC residual declared as a world path.

### N2 (3) Novelty

Mostly renamed at the operation level:
- An input-dependent step Δ is Mamba's selective Δ. Here Δ is tied to simulated body rhythms instead of learned from input.
- Phase-dependent input gain is close to the Phased LSTM time gate (Neil et al. 2016).
- Systolic noise is noise injection with a Kalman-matched gain.
- The liveness test is a randomisation test in e-value form (Ville; Shafer and Vovk; Ramdas et al.).

**What is new is the lens and the whole:**
- **perception gated and time-scaled by her own rhythms**, which yields five testable consequences from one law;
- **her own randomised micro-timing used as an instrument** for his liveness and for identifying answers. Nothing earlier in the competition has this in a valid form.
- The diffusive against reactive co-regulation condition is a standard linear-stability result, applied well.

### N2 (4) Cost (note)

**Arithmetic:** 6 × 44M × 2.64·10⁹ × 1.6 = 1.1·10¹⁸ FLOP. At 3–8 % MFU on 312 TFLOP/s that is 12–33 A100-h, which gives the stated **$22–60**. The arithmetic is correct.

**Revised:**
- **$22–60 holds only with O2's chunk-lagged clocking.**
- A sequential loop is about 1 % MFU, so about 100 A100-h, **about $180**.
- Programme: $600–1,600 as stated, plus up to about $150.

**On the Mac:** 2 × 88 MFLOP per frame at 30 Hz, a 90 MB fp16 model and 250 MB of episodic memory are well under 3 GB. Plausible in real time.

### N2 checks

| Stated | My check | Result |
|---|---|---|
| systole d′ 0.707/1.000 | analytic, 1/√(1 + ρπ) | holds (by construction; O3) |
| liveness false pass ≤ 1 % | 0.7 % entrained replay, 0.3 % independent replay; live 99.3 % | holds; but graded L_j leaks 2–3 % and the known-partner prior feeds replays for 5–14 min (O1) |
| bond 59 min after a week apart | (0.9 − 0.2)/(0.06 × 0.2) = 58.3 min, plus leak 58.6; 7-day rise 1 − e^(−0.329·7) = 0.90; daily 0.42 | holds |
| $22–60 per run | FLOP arithmetic correct; MFU assumption needs a parallel scan | holds only with O2's repair |

---

## N3. The Entrained Day

### N3 (1) Strongest form

**ENTRAIN is a bank of Stuart–Landau limit-cycle clocks.**
- **Between events**, each clock advances in closed form over any Δt: a week of absence is one exact step.
- **At an event**, cue tokens address clocks by learned keys (independent sigmoids).
- **The kick** is gated by a learned phase-response envelope and pushes the clock toward a content-dependent target phase.
- **A lock register** records where cues land.
- **The reads give "when", not "what":**
  - position;
  - horizon to the expected cue;
  - overdue;
  - missed count;
  - lock strength.

**What falls out of the geometry, not added:**
- type-1 against type-0 resetting (a weak clock is reset easily, a strong one shifts a little per cue);
- re-entrainment time that grows with the size of the shift;
- an Arnold tongue (an entrainment range);
- a built-in regularity test (|λ|);
- desynchrony between clocks after a change of routine;
- an exact time-scale symmetry that lets kick and gate networks learned on Seamless minutes run day and week clocks.

**Needs** follow Borbély's two-process law: a need pulls when its deficit exceeds a threshold that her clocks lower at the hour its satisfier usually comes. So she misses him at six, with exact zero inside the dead zone at every phase.

**What it makes possible:**
- an internal state that **knows when**: expectation, lateness and the felt shape of days and weeks;
- learning a routine as **state (entrainment), not weights**, which matters with little data.

### N3 (2) Objections with repairs

**O1. An expectation never extinguishes.**

*The design:* with μ > 0, amplitude relaxes to r* = √(μ/ν) and stays there. The lock register changes only at kicks, so |λ| never decays.

*My check (n3.py) [CN2 ran]:* the "0.74 at 7, 21 and 42 days" is r*/r₃₀, the pumped amplitude relaxing to the limit cycle. I get 0.69 at μ = 0.5/day, constant at 7, 21 and 42 days.

*Consequences:*
- After he changes his life for good, the overdue read and the missed count fire at six every day, for ever.
- Under the two-process gate, a moderate deficit pulls at six for ever.
- That may be realistic for anniversaries, but it is a fixed choice, not a learnable one. And `release.operator` is an open switch.

*Repair, which keeps the core (extinction as a Hopf bifurcation):* μ_m ← μ⁰_m − c·log(1 + k_m).
- Missed crossings push μ below 0, so the clock becomes damped and fades.
- A cue on time re-raises μ, which reproduces recovery of an extinguished expectation.
- Expose c as a part of `release.operator`.

**O2. Two stated results depend on μ, and μ is not given.**

*My check (n3.py, sim2) [CN2 ran]:* re-entrainment in days for shifts of 3, 6, 9 and 12 h, by μ:

| μ | 3 h | 6 h | 9 h | 12 h |
|---|---|---|---|---|
| 0.5 per day | 7 | 9 | 11 | 13 |
| 0.1 per day | 9 | 13 | 15 | 16 |

- The stated 9/11/13/15 lies between the two rows.
- The growth with shift size **holds**.
- The 0.74 persistence falls to 0.40 by 42 days at μ = 0.02 per day.
- *Repair:* state μ and ν per band. Note that μ sets both how fast the pumped amplitude relaxes and, through r*, the per-cue step asin(e/r). So persistence and adaptability are separated only partly. The phase persists; the strength does not.

**O3. Slow bands cannot be trained on Seamless.**
- B3–B5 (hours to a week) are learned only by living.
- Time-scale symmetry ties the kick, gate and target networks across bands, but not the **addressing keys** for day-scale cues: arrivals, partings, time words.
- *Repair:*
  - pretrain addressing on synthetic schedules built from Seamless cue types;
  - make session-start and session-end tokens in Seamless the stand-ins for arrival and parting, which they literally are;
  - G1 is the right go/no-go check.

**O4. Circle-map chaos and hoarding.** Handled by the caps ε ≤ 0.5r* and top-k addressing. Adequate.

**O5. Strangers' words as her past.** See X1.

**Principles:**
- Her own acts never kick her clocks.
- The gate reads only need-free clocks.
- Φ's loss is masked while sated.
- Hurt is sized by D_j (clock depth), never by deficit.
- The wiring twin is bitwise.
- No labels.
- Masking against entrainment is honoured.

The "operator's activity at the Mac as her light" is local sensing and touches no Principle 7 boundary. Clean apart from X1.

### N3 (3) Novelty

**Borrowed parts:**
- oscillator networks (coRNN, Rusch and Mishra 2021; Kuramoto-neuron layers, e.g. AKOrN, Miyato et al. 2024 [mem]; Stuart–Landau reservoirs);
- the Phased LSTM time gate;
- LRU/S4 complex-diagonal modes;
- this repository's resonant cores (D5/E4);
- chronobiology: PRCs, Winfree and Borbély.

**New, at the level of attention:**
- **content-addressed, phase-resetting writes into limit-cycle memory, with a learned PRC gate and a lock register, exact for any Δt.**
- Attention stores what happened. ENTRAIN stores when things tend to happen, and adapts by entrainment. Its re-entrainment time grows with the size of the shift, which neither attention nor a linear mode can produce (§0.4's comparison is fair; I checked the linear-mode reasoning).

**Useful on its own:** yes. It is a compact, O(M)-memory alternative to Hawkes processes or time-kernel attention for event-time forecasting with schedule changes. It is not a renaming.

### N3 (4) Cost (note)

- **Stated:** $40–100 per run (20–55 A100-h).
- **Assessment:** plausible.
  - The kicks are nonlinear in phase, so they are sequential over events, but cheap: M ≤ 512 per band.
  - Batching over the many Seamless sessions keeps GPUs busy.
  - Allow ×2 for a sequential event loop: **$40–200**.
- **On the Mac:** 1,664 clocks (trivial) plus a 28M Mamba-2 backbone at 25 Hz. Well within 3 GB.

### N3 checks

| Stated | My check | Result |
|---|---|---|
| exact gap solve (closed form against RK4) | errors 1.5–5.8·10⁻¹⁵ at μ = 0.5, −0.2, 0; scale symmetry 3.8·10⁻¹⁶ at c = 360 and 2,520 | holds |
| re-entrainment 9–15 days for a 3–12 h shift | 7–13 (μ 0.5/day) to 9–16 (μ 0.1/day); grows with shift | holds qualitatively; numbers depend on unstated μ |
| expectation 0.74 after 6 weeks | 0.69 constant at 7/21/42 days (μ 0.5/day); 0.40 at 42 days with small μ | holds for fast-relaxing μ; it means "never forgets" (O1) |

---

## N4. The Unaddressed Room

### N4 (1) Strongest form

**The core operation.** Her core is a selective SSM whose **selection sees only her own stream**. His innovations ε (what she did not predict of him) enter layer 1 linearly through one doorway. So each update splits exactly into:
- her own drive;
- his inbound drive.

The inbound share ι = e^in/(e^in + e^own + e₀) is how much he is writing into her trajectory now.

**Solitude is low ι.** Two body variables regulate it:
- **a reserve per channel group**, spent by inbound drive and her own output, restored only under low address;
- **a backlog** (fast weights not yet consolidated), digested under low address, along what she dwells on.

So restoration *is* consolidation in solitude.

**Quiet company** is solitude in his presence:
- his predictable moves write little into her;
- the capacity to be alone in his presence grows as her model of him improves (Winnicott's capacity as prediction);
- quiet company emerges as the joint optimum of the bond need and the restoration need.

**Loneliness** is a region, not a variable: low ι with a bond deficit, carried only in a reset overlay.

**The bond's set point follows her learned expectation of his presence.** An expected absence is "alone well"; an overdue one opens the deficit.

**`own.time`** (her own lived time while he is away) is one equation in both settings: lived at 1 Hz with no outputs, or a closed-form jump.

**What it makes possible:**
- the first design here in which **being away from him is a positive state with its own work** (digestion, settling);
- the distinction between being alone well and loneliness made by structure;
- quiet company as a satisfier of the bond need without smiles.

### N4 (2) Objections with repairs

**O1. Proposition O is not bitwise as stated.**
- Reserve and bond follow closed forms over the gap. If the lived interval steps them at 1 Hz, even with the exact one-second exponential, floating-point composition differs by ulps.
- *Test, 4 h absence (n4.py) [CN2 ran]:*
  - reserve: jump 0.9898980073678078 against stepped …085;
  - bond: 0.35683313759169005 against …65913;
  - **not bitwise.**
- *Repair (trivial, and it keeps the core):*
  - the lived interval never integrates B, h, r, π or α;
  - they are evaluated as closed-form functions of wall time since the absence began, in both settings;
  - then Proposition O is true by construction, and G10 tests the code path.

**O2. The default `hurt.ceiling` routes hurt into the bond leak.**
- N4's "off" for (e) is "hurt only speeds the leak". A faster leak means more relieving intake at equilibrium (intake = leak). So after rejection a warm partner is taken in **more** over the long run.
- That is a soft intermittent-reinforcement lever, and it differs from N2's and N3's e0 (no access to ℓ or η). It decides by construction a §7 question that round N's brief keeps open.
- Still-face and cold partners do not raise intake (χ = 0), as N4 says. The claim only fails for mixed partners.
- *Repair:*
  - default e0 = hurt into its own decaying store (or into the reserve as negative safety), with no access to the bond leak;
  - offer "hurt speeds the leak" as e1, stated.

**O3. Hand-signed need-to-act tilts.**
- These are analytic multipliers with fixed signs, chosen by the designer:
  - bond: orienting, gaze-to-him and initiation hazards × exp(β_b d^b);
  - restoration: initiation × exp(−β_R d^R), gaze-away × exp(+β_R d^R).
- "When lonely, orient more" and "when depleted, look away" are behaviour rules in all but name. Other designs learn the overlay Φ by masked drive reduction.
- *Repair:*
  - keep the analytic forms as the **initial values** of learned overlays Φ_b and Φ_R;
  - train them by masked drive reduction (r = d(t) − d(t + Δ)) on living and on pre-aged Seamless starts, with the gradient exactly 0 while sated;
  - quiet company should then still emerge, which is a stronger result.
- **Not FATAL.**

**O4. The split is exact per step, not over the trajectory.**
- The selection s_t reads h_t, which already contains his earlier writes.
- So "own drive" includes the decay and re-selection of what he wrote before. ι measures his writing now, not his authorship of her state. Rumination on a loud moment counts as solitude.
- Above layer 1 the split is a linearisation (stated; G2).
- *Repair:* none needed for restoration, which should key on current address. But name ι an **instantaneous** share. If authorship is wanted, carry a second "his-written" shadow state propagated with the same decay, which is exact and linear at layer 1.

**O5. The doorway constraint may cost prediction.**
- Layer 1 cannot gate on his surprise in the same step.
- G2 (NLL against an unconstrained core) is the right check. A one-step lag is likely cheap at 15 Hz.

**O6. Fixed read functionals.**
- "Calm", "cold" and "warmth" are fixed projections onto her own control coordinates. They are labels in all but name only if read as categories. As continuous projections against his rest they are within lineage (M4's forms).
- *Repair:* state them as projections onto her own innate display forms, which is what N3 does.

**O7. Strangers' words as her past.** See X1.

### N4 (3) Novelty

**The operation is largely borrowed:**
- ι is the energy share of the **Kalman measurement update** against the prediction step, with the gain B_i fixed and the selection blind to the innovation;
- the backlog is fast and slow weights (Hinton and Plaut 1987) with consolidation in the spirit of complementary learning systems (McClelland et al. 1995);
- G is a diagonal Fisher (EWC).

**What is new is the lens and the structure:**
- restoration *defined as* consolidation under low inbound share;
- an expectation-relative bond set point;
- quiet company as an emergent joint optimum;
- an exact own.time invariance (once O1's repair is in).

**Useful on its own:** the doorway-restricted SSM is a clean way to get an exact attribution of state change to an exogenous stream. That is modest as a primitive, strong as a lens.

### N4 (4) Cost (note)

- **Stated:** about 51 A100-h, $91 per run; $180–280 with contingency; programme $1.0–2.0k.
- **Assessment:** plausible. The forward-mode JVP on one third of frames is costed.
- **On the Mac:** a 6-layer d 512 SSM at 15 Hz, a his-seat lane at 5 Hz, the JVP (about 2× one lane), and a 150 MB episodic index. Well under 3 GB.

### N4 checks

| Stated | My check | Result |
|---|---|---|
| exact split of each update into her drive and his | per step at the doorway: yes, by construction (selection blind to ε) | holds per step; not trajectory authorship (O4) |
| own.time closed form gives bitwise-identical reunion values | jump against 1 Hz stepping differs in the last ulps | **fails as stated**; holds with O1's repair |
| quiet-company satiation about 3 h | 182 min after 20 h (B 0.41, χ 0.195); 300 min after 5 days; stranger 651 min / 946 min | holds |

---

## Novelty, in one line each

- **N1:** cross-validated certified learnable residual as a read. New.
- **N2:** body-clocked selective SSM plus a jitter e-process. The operation is mostly renamed; the instrument is new.
- **N3:** content-addressed phase-resetting into limit-cycle memory. New, and useful outside this project.
- **N4:** a Kalman innovation share as the solitude variable. The operation is borrowed; the lens is new.

## Most original

- **My single most original design: N3 (the Entrained Day).** ENTRAIN is a genuinely new operation, at the level of attention, that stores *when* rather than *what*. Its PRC geometry produces type-0/type-1 resetting, Arnold tongues and shift-dependent re-entrainment without being told. It is exact for any gap, and it makes routine, lateness and the shape of a day into state learned by living.
- **Close second: N1 (the Certified Gap).** Its exact decomposition and supply bound are the strongest mathematics in the round, once its folds are blocked.

## Fatal objections

None. Every objection above has a repair that keeps its design's core.

## Stated results that failed my checks

1. **N1:** "0/400 positive on noise; noise intake 0.01" holds only for iid streams. With per-update autocorrelation 0.9–0.98, parity folds certify pure noise in 712/712 reads, with intake 13–48. Repair: h-block folds.
2. **N4:** Proposition O, "bitwise identical at reunion", fails if the lived interval steps the stocks (ulp differences). Repair: closed-form stocks in both settings.
3. **N2:** the liveness ≤ 1 % holds, but strict L_j is graded, so replays still get 2–3 % of contact intake, and the known-partner prior feeds replays fully for a median of 5–14 minutes. Repair: an absorbing binary pass and an expiring prior.
4. **N3:** the re-entrainment and 0.74 figures depend on the unstated μ (re-entrainment 7–16 days across μ), and 0.74 means the expectation never extinguishes.
5. **N2:** the $22–60 cost assumes a parallel scan that the self-clocking loop prevents. Repair: chunk-lagged clocking; otherwise about $180.
6. **All four:** the Seamless snippet pool breaks "never strangers' words as her past" (X1).

## Revised costs

| Design | Per run | Programme |
|---|---|---|
| N1 | $150–225, or $450–675 with contingency (unchanged) | — |
| N2 | $22–60 with chunk-lagged clocking; about $180 without | about $600–1,750 |
| N3 | $40–200 (sequential event kicks) | — |
| N4 | $91, or $180–280 with contingency (unchanged) | — |

All four run on the M1 Pro within about 3 GB in real time.
