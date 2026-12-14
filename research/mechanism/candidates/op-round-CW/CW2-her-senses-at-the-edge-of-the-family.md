# CW2: Her senses at the edge of the family. CV2's program-and-invariant step, closed at its edge. The one real path in her self-loop (her voice through the room) is read through a nested ladder of declared room families whose top rung is the whole window. Each window climbs the ladder until the out-of-family leak her emission would leave is below a declared tolerance at the sensor's noise level. The rung is chosen from her emission's physics, learned on windows where she alone emits, where the misfit can be seen exactly. Misfit that would leak is turned into occlusion. The family's support reaches back over the echo tail and the latency bracket, so her voice is removed after she stops as well as while she emits, and a rank threshold set by the loudest admissible room against the sensor noise makes occlusion scale with her loudness. The split has two readers. Beliefs impute the occluded part from the need-free predictive (class 1). Intake reads observation only: no forecast, no voice of hers, no learned mean. Both body runs therefore carry no learned model at all, and the one remaining dependence on her emission is the access corner: a known projector sequence times what the world actually sent. It is zero whenever her emission equals her twin's, and on integrating directions it is erased at every joint clip. A gate opens only on her body's present deficit; learned quantities scale an open deficit and never open a closed one. Relief reaches her body only from observed exafference and from time. Pearl's hierarchy and causal inference of agency are credited. Nothing named. 2 write rules, 2 kinds of state, 8 folded, 14 apart

Designer CW2, round CW (deepening; full pace), 2026-12-14. Slot (00-brief.md, CW2 row): *her senses at the edge of the declared family. Cover occlusion, nonlinearity and the echo tail of her own voice: say what leaks outside the family, and the bound or repair. Make sure a need gate cannot open at zero deficit through any learned potential, and that satisfiers reach her only from the world. Credit Pearl's hierarchy and causal inference of agency.*

**What I read.**
- Round CW's 00-brief.md (binding); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); problem-internal-state-v2.md (the decision and the constraints carried from IS-9: exactly zero at satiation, per-person baselines, the presence gate, the echo mask, the rate identity); constraints.md §§1–3 (K1–K16; K4's two sectors; K9; K10; K13).
- report.md: the summary after round CV, Report 98, and the open-questions list.
- Round CV: CV2 in full (my parent); CV1 §§0–2.2, 2.8–2.10 and 6 (the host: the split (AT′), Prop. O, Clause ♮″, the count); all three critiques on CV2 and CV1, their cross-cutting findings, their joins and every CW slot they propose (CCV1 §§1–4, 9–11; CCV2 §§0–3, 10; CCV3 §§0–3, 8–14).

**Primary sources checked this session by web search** (bibliographic record and abstract or summary): Bareinboim, Correa, Ibeling and Icard 2022; Ramsey 1969; Cooke, Green, Josifovski and Vizinho 2001; Propp and Wilson 1996; Stenger and Kellermann 2000. Every other work is from prior reading and is marked so in §13.

**No validation was run.** There is no person, partner, scenario, gate or benchmark. Seven equation checks (C1–C7, §12) are in /tmp/claude-0/cw2/checks.py, with output in checks.out. Each evaluates a projection identity or iterates a clipped scalar recursion on fixed random numbers. None models her.

**Independence.** I read no other round-CW design.

"Exact" below means exact for the operation as written, on every realised path, against its own denotation.

---

## What this design is, in nine statements

1. **The edge has three parts, and each gets its own treatment.**
   - **Outside the family in time:** the echo tail and the latency, which carry her voice past the window and past her offset. They are covered by declaring the family's *support*.
   - **Outside the family in form:** nonlinearity, clock drift and anything else the basis lacks. A ladder of nested families converts this into occlusion, with a top rung that has no form assumption at all.
   - **Inside the family:** occlusion itself, which no operation removes (CV2's P5). Its route into her body is typed so that no learned model rides on it, its size is read, and on integrating directions it is erased at every joint clip.
2. **What leaks outside the family, exactly (Q1).** If the true path is Φ(y)h + e(y), with e outside span Φ(y), then (INV) leaves S_bP_W e(y^•) in his part. This term is a deterministic function of her emitted waveform. For polynomial loudspeaker terms it grows superlinearly in her amplitude: CCV2's K3 gave 3.8 and 30.4, and this design's C4 gives 4.0 and 31.3. IS-9's per-path clause does not care whether the error is learned or declared, so this is a need route, and it has to be bounded rather than merely booked.
3. **The family ladder (Q2).** 𝓗_0 ⊂ 𝓗_1 ⊂ … ⊂ 𝓗_R are declared nested families, and 𝓗_R is the whole window.
   - Each window takes the lowest rung whose predicted out-of-family leak, for *her* emission at that window, is at most ε_tol. Here ε_tol is declared at the sensor's noise level over the window.
   - The prediction ε̂_r(y) is learned on windows in which only she emits. There the out-of-family residual is observed exactly, because nothing of his is present (C5).
   - An online nested test (RESET-type) adds a check against an unpredicted change of room.
   - At the top rung nothing of the window is read as his, so nothing of hers can leak. CV1's (AT′) is that rung.
   - Every leak is at most ε_tol plus ε̂'s calibration error, and that calibration error is itself observable on her solo windows.
4. **The tail is covered by support, not by a flag (Q3).** Φ_τ is built from her emission over the window extended back by the room-length bound and the latency bracket. In the window after her offset, Φ_τ is therefore nonzero, and the tail is removed exactly within the family (C2: 1.7 leaked with window-only columns; 10⁻¹⁵ with the extended support). A tail longer than the bound is out-of-family misfit, and the ladder handles it.
5. **Occlusion scales with loudness (Q4).** The projector keeps only the directions in which her waveform, through the loudest admissible room, would rise above the sensor noise. The bound h_max is declared physics. So P_W is continuous at silence, a whisper occludes fewer dimensions than a shout, and the leak from the dropped directions is bounded below the noise (C3).
6. **Two readers of one split (statement 6 of CV2, repaired).**
   - *Beliefs* read ζ^b = S_bP_W o + (I − S_bP_W)ŝ_b: the observation plus the need-free predictive's fill of the occluded part. This is class 1 and unchanged.
   - *Intake* (every satisfier, in both body runs) reads only the observation part ζ^{b,obs} = S_bP_W o, together with its observed mass m^b_τ. It contains no forecast, no learned mean and no voice of hers.

   This is the typing that CCV3's §8.2 asked for. It also removes CCV1's "learned predictive's error" factor from the body twin.
7. **The access corner in her body (Q5, Q6; CCV1 S1 answered).** After statement 6, the twin body differs from the never-needy body only through the *access operators*: the sequence of projectors set by her emitted waveform, applied to what the world actually sent. That sequence is known exactly and carries no learned model. It is zero on every window where her emission equals her twin's over the extended support. On contrasting directions it decays at the program's rate. On integrating directions it persists only until the next tick at which both runs reach the same clip edge, where it is exactly zero: coalescence under common inputs (Propp and Wilson). It is stated beside IS-9's reading of "world", undecided.
8. **The gate reads the deficit (Q8; CCV3 S1 answered).** μ_k = 1 − exp(−c_k(x^•_𝔅)·e^{v_k}).
   - The innate cost c_k on her actual body decides whether a need is open.
   - The learned log-gain v_k (CV2's potential, now on observation only) decides only how strongly an open deficit is felt.
   - For every value of every learned block, μ_k = 0 exactly when c_k(x^•_𝔅) = 0.
9. **Satisfiers only from the world (Q7).** Her actual body changes only by:
   - time (f_𝔅);
   - her command's direct path K, typed so that it never lowers any need's cost;
   - innate detectors on ζ^{obs}.

   So relief comes from what the world sent and she observed, and from nothing else. Not from her forecast, her own voice (up to ε_tol), a learned block, or her own command.

---

## 0. The operation in one paragraph

Her state stays the join's, X_t = (q_t, 𝒮_t), changed by the tick and the commit. This design rewrites, inside the tick, the part that touches her body and her senses: **the program-and-invariant step at its edge, 𝔓𝔍^∂.**

  **run:** x^{c,ε}_{t+1} = 𝔊(x^{c,ε}_t, u^c_t, e^ε_t), for (c, ε) ∈ {(•, act), (♮, act)} ∪ {(•, Σ) under K4 (ii)/(iii)} ∪ {(b, b's tape)}   (RUN)
  **access:** r_τ = min{r : ε̂_r(y^•_{[τ]}) ≤ ε_tol and T_r(o_τ, y^•_{[τ]}) ≤ t_r};  Φ_τ = Φ_{r_τ}(y^•_{[τ]}) on the support [τ] = (τ_0 − L_{r} − ℓ̄, τ_1];  Φ_τ ← Φ_τ truncated at singular values σ_i(Φ_τ)·h_max ≤ σ_n   (ACC)
  **split:** P_τ := W − WΦ_τ(Φ_τᵀWΦ_τ)⁺Φ_τᵀW;  ζ^{b,obs}_τ = Σ_aρ_τ(a)S_{b}P_{τ,a}o_τ;  ζ^b_τ = ζ^{b,obs}_τ + Σ_aρ_τ(a)(I − S_bP_{τ,a})ŝ_b;  m^b_τ = tr(S_bP_τ)/tr(S_b)   (INV^∂)
  **body:** x_𝔅′ = Clip_{𝒳_𝔅}[x_𝔅 + f_𝔅(x_𝔅) + K(x_𝔅)ψ(u) + Σ_bD(x_𝔅)d(φ(ζ^{b,obs}), m^b)]   (BODY^∂)
  **gate:** μ_{t,k} = 1 − exp(−c_k(x^{•,act}_{𝔅,t})·exp v_{k,t}),  v_{k,t} = V_{θ,k}(φ(ζ^{obs}_t), m_t, u^{(1)}_t)   (GATE)
  **route:** her own law ← (x^{♮,act}, ℓ^♮ render-read, ζ^b, ζ^{obs}); beliefs ← ζ^b; intake in both runs ← ζ^{obs}; gates ← c_k(x^{•,act}) and v; acceptance ← x^{•,act}_𝔓; accountable laws ← u^•, ℓ^•, and the calibrated split.   (ROUTE)

Here:
- 𝔊 is CV2's declared program, unchanged.
- y^•_{[τ]} is her emitted waveform over the extended support. L_r is rung r's room-length bound and ℓ̄ the declared latency bracket.
- W = (S_a + R)⁻¹, with S_a the other sources' covariances in configuration a.
- ρ_τ(a) are CV2's restricted-likelihood responsibilities, computed with P_τ.
- φ is the chart's low-level feature map.
- d are the innate detectors, declared on continuous low-level features (§1.3).
- h_max is the declared maximal loudspeaker-to-microphone gain, and σ_n the sensor noise scale from R.
- ε̂_r, T_r and t_r are the ladder's learned leak predictor, its nested test statistic and the test's need-free threshold (§2.2).

Everything else in the join is unchanged.

---

## 0.1 Objection ledger: every serious objection the CV critics raised against CV2, and the round's shared defects in this slot

| Objection | Critic | Answer here |
|---|---|---|
| **CV2-S1 (CCV1). Occlusion enters the twin body through intake.** It is multiplied by his innovation and by the learned predictive's error. On integrating directions it is a walk that never decays. P9's "no model-error exception" fails | CCV1 | **Repaired in three steps.** (i) Intake reads observation only (statement 6, §2.3), so ŝ never enters either body run, and the predictive's error has no route into the twin. P9's no-model-error claim is restored for the body (Q5(b)). (ii) The remaining route is the access corner: a projector sequence that is known exactly, applied to what the world sent. It is zero whenever her emission equals the twin's over the extended support. It is stated as a corner of the twin body as well as of beliefs, with its per-window size as a read (Q5). (iii) On integrating directions it is erased exactly at every joint clip (Q6, C7), so it is not a walk over a life but a sum since the last coalescence. The ω_𝒩 = ∅ row is shown with exactly what it removes (§10) |
| **CV2-S1 (CCV2). Outside the declared family the claim fails.** A 5 % loudspeaker nonlinearity leaks 3.8, and 30.4 at twice her loudness | CCV2 | **Repaired.** Q1 states the leak exactly. The family ladder (ACC) turns misfit into occlusion by a rule that reads only her emission's physics and a need-free nested test. The top rung assumes no form. Every window's leak is at most ε_tol plus ε̂'s calibration error, and that error is observable on her solo windows (Q2). C4: a cubic rung removes the leak to 10⁻¹³ at both amplitudes, with 12 more dimensions occluded. This is CCV2's repairs (a)–(c), with (a) sized and (c) made a per-window rule |
| **CV2-S2 (CCV2). The trilemma is Pearl's rung-3 non-identifiability** | CCV2 | **Credited** (Bareinboim, Correa, Ibeling and Icard 2022; Balke and Pearl 1994). The novelty is restated as the resolution: read programs and invariants, never a twin of anything real. A sharper statement of where the hierarchy bites at the sensor is given as Q10 |
| **CV2-S1 (CCV3). The gate reads the potential, not the deficit** | CCV3 | **Repaired.** (GATE) multiplies the innate cost at the actual body by a learned positive gain. A gate is zero exactly when the present deficit is zero, for every value of every learned block (Q8, C6). The potential no longer shifts the read. P8(a) becomes exact on x |
| **Shared defect: the echo tail** (CV1-S1, CCV1; brief) | CCV1 | **Repaired by support.** Φ_τ includes her emission over L_r + ℓ̄ samples before the window (Q3, C2). A tail beyond L_r is misfit for the ladder, bounded by the declared reverberation decay or removed at a higher rung |
| **Shared defect: intake reads her forecast of him while she speaks** (CV1-S1, CCV3; CV2-m3, CCV3) | CCV3 | **Repaired for every reader of intake.** ζ^{obs} holds no fill. The missing part lowers intake, and her own expectation never supplies it (Q7) |
| **Shared defect: need-measuring learned blocks read at zero deficit** (CV2's potential) | brief, CCV3 | **Closed in two ways.** v_k is read only multiplied by c_k(x^•), so it is inert at zero deficit (Q8). Its site is weighted to the habit's law and evaluated at the chain draw, so its estimand is defined as in a never-needy life with the same world (CCV3 §8.1's class-2 sentence; §4 L3) |

**Minor objections taken.**
- **CCV1-m1: P_W at rank-deficient Φ, and discontinuous at silence.** The pseudo-inverse is truncated at a threshold set by declared physics (h_max against σ_n). Continuity and the leak bound are in Q4 (C3).
- **CCV1-m2: P8(d) is a range bound.** Restated: relief ≤ leak + diam(𝒳_𝔅) holds for every learned block, because no learned block writes x. Ng, Harada and Russell are credited only for the telescoping form that CV2 used, which is no longer needed (§5, Q7(c)).
- **CCV1-m3: L1's target should be GLS in W.** Taken: ĥ = (ΦᵀWΦ)⁺ΦᵀW(o − ŝ) on double-talk windows. On solo windows W = R⁻¹ (§4 L1).
- **CCV2-m1 and CCV3-m1: two charts in one.** A declared degradation program 𝔇 (the room family sampled, the microphone response, camera optics, compression and noise) is applied to her render and synthesised waveform before the chart's self branch, and Π_θ is babbled through it. 𝔇 is a program, so exactness is kept, and the chart and the inverse see one domain. Her own law's letters stay render-read without 𝔇 (§2.6).
- **CCV2-m2: credits.** Behrens and Scharf 1994; Frisch–Waugh–Lovell; Bell's negative image and Requarth and Sawtell, as the learned rival P2 excludes (§6).
- **CCV2-m3: the rule for a sensed body component.** A sensed component is a model. P2 forbids its twin. It reaches her law only through gates, present costs, acceptance and accountable sites, and it may teach the program's next version only at a commit, applied to every run at once (§1.2).
- **CCV3-m2: where satisfiers are declared.** d reads continuous low-level features only (blendshape, action-unit and prosody coordinates), with no label and no detector of a named display (§1.3).
- **CCV3-m3: imputed fill in intake; occlusion by rank.** Answered by statement 6 and Q4.

---

## 1. Objects

### 1.1 The box, sorted (CV2's table, with the edge added)

| Component | Class | Learned? | In the twin |
|---|---|---|---|
| Plant, clip, occupancy, synthesis y, render | program | declared (S4 surrogate: versioned) | exact, shared η |
| Innate body f_𝔅, 𝒳_𝔅, K, D, detectors d | program | declared | exact |
| Chart g_φ, φ on render and waveform | program | learned (chart site) | exact given g_φ at t |
| Degradation program 𝔇 (for the chart's self branch and the inverse only) | program | declared | not in the twin; used by L2, L4 |
| Learned log-gain V_θ | program (defines the gate's gain) | learned (L3) | not in the twin; read only at gates |
| Leak predictors ε̂_r, test thresholds t_r | blocks (read by (ACC)) | learned (L1′) | not in the twin; set which rung |
| Room path ℋ | **model** | ℋ_θ learned within 𝓗_0 | **never twinned**; removed by (ACC)+(INV^∂) |
| Others' sources | models | learned | none |
| Q_k's world-mediated part | model | learned | never in the twin |

### 1.2 A sensed body component (CCV2-m3)
If S4 or later work gives her a sensor of her own body (skin, muscle strain), that sensor's reading is of something real, so it is a model's target, not a program's output. Then:
- (a) P2 forbids its twin;
- (b) its reading may enter only her actual body's gates and present costs, acceptance, and accountable sites;
- (c) it may teach the program, but only at a commit, as a new version applied to every run at the same tick;
- (d) if it is mixed with a self-generated signal (her own movement in her own sensor), it is split by (ACC)+(INV^∂) with its own declared family.

This is the same rule as for the microphone, stated once.

### 1.3 The detectors d and what may relieve
- **d are innate, declared on low-level feature coordinates.** Each d_j is a fixed function of continuous chart coordinates of another party's part (Principle 1): blendshape or action-unit activations, prosodic contours, onsets. It is declared with no label and no detector of a named display.
- **Which coordinates come to matter** is learned through V_θ's gain and through the habit, never through d's declaration.
- **Typing of K.** For every need k and every command u, ⟨∇c_k(x), K(x)ψ(u)⟩ ≥ 0. Her command's direct effect on her body may deplete it (effort) or leave it unchanged. It never lowers a cost. This is the structural form of "satisfiers reach her only from the world". It is argued by Principle 6: the partner's signals satisfy the social need, and the other needs' satisfiers are likewise learned from the world. It names no act.
- **Mask-awareness of d.** d(φ, m) is declared nondecreasing in the observed mass m, with d(φ, 0) = 0. When nothing of a party is observed, there is no relief from that party. When less is observed, there is no more relief than when more is.

### 1.4 Which sensed groups are mixed
- **The microphone** is mixed at the waveform, where mixing is additive.
- **A visual mixed group** exists only if her render reaches the camera (a reflection, a second screen). Mixing is additive in linear radiance, *before* the camera's response curve and compression. (ACC)+(INV^∂) apply on linearised sensor values, with a declared visual family (her render's image under unknown planar geometry and gain). The response curve's misfit and compression are out-of-family terms, which the ladder handles exactly as it handles a loudspeaker nonlinearity. Whether the box has such a group is a declaration of the box (C2).
- **Every other group** has one source.

---

## 2. The forward map

### 2.1 Run
As CV2: every run steps before any sensor is read, with efference copies issued at emission.

### 2.2 Access: the family ladder, its support, and its rank (ACC)

**The ladder.** The rungs are declared nested design maps Φ_0(y) ⊂ Φ_1(y) ⊂ … ⊂ Φ_R(y), as column spans for every y. An illustrative declaration (a structural choice of the box; §8):
- Φ_0: L_0 delays of y (a linear time-invariant room within the length bound);
- Φ_1: Φ_0 plus the derivative columns for converter drift and L_1 > L_0 delays (the longer tail);
- Φ_2: Φ_1 plus Hammerstein columns, delays of y², y³ (the loudspeaker's memoryless nonlinearity; Stenger and Kellermann 2000), or a declared Volterra kernel;
- Φ_R: the identity on the window (nothing of the window is his).

Nesting is what makes the ladder well defined. A higher rung occludes a superset and leaks a subset.

**The leak each rung would leave.** For emission y and rung r, let e_r(y) be the true path's component outside span Φ_r(y). The leak into b's part is λ_r(y) := ‖S_bP_{W,r}e_r(y)‖ (Q1).

**Its prediction, learned where it can be seen.** On a window where the configuration posterior gives no other active source (only she emits), the residual after projecting out Φ_r is exactly (I − Q_r)(e_r(y) + n), with Q_r the R-oblique projector. So λ_r is observed up to noise of known law (C5: 17.2 against a noise norm of 0.93 at a 5 % cubic term, amplitude 2).
- ε̂_r(y) regresses that observed out-of-family energy on declared low-level descriptors of her emission: band energies, peak amplitude, crest factor.
- It is fitted as an upper quantile, so it errs toward occluding.
- §4 L1′ gives the site.

**The online nested test.** For rung r against r + 1, the statistic is T_r = ‖(Q_{r+1} − Q_r)o‖²_{W}. This is Ramsey's RESET (1969) and Hausman's (1978) comparison, made per window.
- Under "rung r is adequate", (Q_{r+1} − Q_r)o = (Q_{r+1} − Q_r)(s + n). Its law is set by the other sources' covariances, so t_r is the quantile of a known quadratic form at a declared false-alarm rate.
- The test reads the observation, her emission and covariances, and nothing of her need.

**The rule.** r_τ = min{r : ε̂_r(y^•_{[τ]}) ≤ ε_tol and T_r ≤ t_r}. Nesting makes the set upward closed in its first condition. At r = R both conditions hold trivially, since e_R ≡ 0 and Q_{R+1} − Q_R := 0. So r_τ exists for every window.

**The support.** Φ_{r}(y^•_{[τ]}) uses her emission on (τ_0 − L_r − ℓ̄, τ_1]. Its rows for the window's samples hold the delays of samples emitted *before* the window starts. When she has stopped emitting at τ_0 − j with j < L_r + ℓ̄, Φ_τ is nonzero and removes the tail. When j ≥ L_r + ℓ̄, Φ_τ = 0 and (INV^∂) is the join's perceive.

**The rank.** Let Φ_τ = UΣVᵀ. Keep the columns of U whose σ_i·h_max > σ_n√(declared quantile), where h_max bounds ‖h‖ over the family (declared physics: the box's loudest coupling). The kept projector is used in (INV^∂). Directions dropped carry her image at most h_max·(Σ_{dropped}σ_i²)^{1/2}, below the noise (Q4).

### 2.3 Split: two readers (INV^∂)

Write the posterior mean of b's source in configuration a as

  ζ^b(a) = ŝ_b + S_bP_a(o − ŝ_a) = S_bP_a o + (I − S_bP_a)ŝ_b − S_bP_a Σ_{j≠b}a_jŝ_j.

**The observation part** is ζ^{b,obs}(a) := S_bP_a(o − Σ_{j≠b, j≠∅}a_jŝ_j·1[j is a learned predictive of a party]).

In the reference declaration the other mixed sources are the room's stationary noise (zero mean) and parties. Party means are subtracted only to separate parties from each other, which never feeds b's intake with b's own forecast. With one party, ζ^{b,obs} = S_bP_a o: a linear filter of the observation, with no mean of b's at all.

**The imputation part** is (I − S_bP_a)ŝ_b. It is the need-free predictive, placed where her emission occluded him.

**Observed mass.** m^b_τ = Σ_aρ_τ(a)·tr(S_bP_{τ,a})/tr(S_b) ∈ [0, 1]. It is 1 when she is silent and he is the only source. It falls by about the rank of the occluded subspace weighted by his variance there.

**Routing.**
- **Beliefs** (p, p⁰, p^∅; every law's site on b; the lift's exafference tape) read ζ^b, as CV2. This is class 1: the fill is a function of p⁰.
- **Intake** in both body runs reads (φ(ζ^{b,obs}), m^b). V_θ reads the same.
- **Her own law** reads ζ^b as a belief input (class 1) and her twin body, which is fed by ζ^{obs}.
- **The room's share** ζ^∅ and the reafference residual go to L1 only.
- **The calibrated split** (finite prior centred on ℋ_θ) serves accountable laws only, as CV2.

### 2.4 Her body (BODY^∂)
x_𝔅 changes by time, by the declared direct path K (typed non-relieving, §1.3), and by Σ_bD(x)d(φ(ζ^{b,obs}), m^b). The twin runs the same on u^♮ with the same ζ^{obs}. As CV2, the gap (GAP-𝔅) is computed exactly from declared programs, the two command tapes and the shared input.

### 2.5 The gate (GATE)
μ_{t,k} = 1 − exp(−c_k(x^{•,act}_{𝔅,t})·exp v_{k,t}).
- c_k is CV2's innate cost: flat (zero) on the set region S_k, positive outside.
- v_k is a bounded learned log-gain: the output layer has a declared range [−v̄, v̄], a structural choice that keeps the gain in [e^{−v̄}, e^{v̄}].
- v_k anticipates: it raises the felt weight of an open deficit when observed exafference forecasts that the deficit will deepen, and lowers it when relief is forecast. Its sign is learned, not set (§4 L3).

### 2.6 One chart through a degradation program (CCV2-m1, CCV3-m1)
The chart's self branch and the inverse Π_θ are trained on 𝔇(render(x)) and 𝔇(y), where 𝔇 is a declared program. 𝔇 draws a room from the ladder's top in-family rung, applies the declared microphone response, camera optics, compression and noise, and passes nonlinear members of the declared families.
- Goal babbling on F through 𝔇 gives an inverse that has seen the transduction through which she perceives him (domain randomisation in Tobin et al.'s sense, but over a declared program, so every sample is exact).
- Her own law's letters remain render-read *without* 𝔇, which keeps CV2's exact twin letters.

The chart is one map with one parameter set. Her letters and his are read in it after different declared transductions, and the inverse is the map that undoes his.

### 2.7 One tick, in order
1. (RUN) for every run's predicted present.
2. (ACC) per microphone window: the support, the rung, the rank.
3. (INV^∂): ζ^b to beliefs; ζ^{obs} and m to intake and V_θ.
4. Belief steps on ζ^b; both body runs step on ζ^{obs}.
5. (GATE) on the actual body's cost and v.
6. Features; the chain draw at twin features; the act; acceptance on the actual plant.
7. Emit; efference copies into (RUN).

---

## 3. Composition over time

**The access sequence.** Over a life her senses reach her body through the sequence of operators 𝔄_τ := (P_τ(y^•_{[τ]}), r_τ), applied to what the world sent. The twin is fed by the same sequence. The never-needy self would have been fed by 𝔄^♮_τ := (P_τ(y^♮_{[τ]}), r^♮_τ). The two sequences agree on every window where y^•_{[τ]} = y^♮_{[τ]}, that is, whenever no emission difference lies within the support. By the coupling identity, that holds from the moment every need has closed and the plant has settled, plus L_r + ℓ̄ samples.

**The body gap and its two parts.** On the actual-to-twin gap, (GAP-𝔅) is exact (CV2). On the twin-to-never-needy gap, the only forcing is the intake difference Δι_τ = Σ_bD[d(φ(S_bP^•o^•_τ), m^•) − d(φ(S_bP^♮o^♮_τ), m^♮)], where o^♮ is what the sensor would have received under y^♮. Its size is bounded in Q5.

**Contracting directions.** On 𝒞 the gap decays at the program's own rate (CV2).

**Integrating directions (coalescence).** A need coordinate whose update is x′ = Clip_{[a,b]}(x + g_t(x)), with x + g_t(x) nondecreasing in x, is a monotone map. Two runs under inputs that differ on a set of windows A are equal at every tick at which both pre-clip values cross the same edge. After such a tick they stay equal until the next window in A (Q6). Here satiation does work twice: it closes the gate, and it erases the integrated access gap of the need it saturates.

**Across silence.** Both runs relax under the program with the shared tape. Whether the exogenous tape runs while she is away stays `own.time`'s place.

**Replay.** Stored windows keep the emitted waveform over the support, the rung, the observation part, the observed mass and the twin letters. Replay never recomputes the rung with later blocks.

---

## 4. Learning

| | Site (target ← regressors) | Weight | Learns | Need |
|---|---|---|---|---|
| L1 | on solo windows: o ← Φ_0(y^•) with W = R⁻¹; on double-talk windows (where K4's reading allows): o − ŝ ← Φ_0(y^•), GLS in W (CCV1-m3) | μ^ν·χ^{K4} | ℋ_θ in 𝓗_0, for the calibrated split and for the access read only | class 2: her commands are the design, instrumented by her draws; read by no argument of her own law and by no body run |
| L1′ | on solo windows: ‖(I − Q_r)o‖² − tr((I − Q_r)R) ← emission descriptors of y^•, per rung, as an upper quantile | IPW: π_hab(u^•)/π_act(u^•), clipped at a declared bound | ε̂_r: the out-of-family energy her emission would leave at rung r | class 2: the estimand is a fact of the room and loudspeaker given her emission, which is the same in a never-needy life; the weight makes the covariate law the habit's (removing need, as the line permits) |
| L2 | the chart on 𝔇(render), 𝔇(y) and on others' parts | the chart site | one chart, one domain | class 2 |
| L3 | V_{θ,k}(φ(ζ^{obs}_t), m_t, u_t) ← log[(c_k(x^♮_{t+1}) + c̲)/(c_k(x^♮_t) + c̲)] + λ·V_{θ,k}(·_{t+1}) at u_t = u^•_t, weighted by π_hab(u^•_t)/π_act(u^•_t) clipped | the twin body's cost change | the log-gain: how open deficits are forecast to move after observed exafference and an act | class 2 under CCV3's sentence: the target is the *twin* body's cost (need-free per path), the inputs are observation and the act, and the weight gives the act the habit's law; read at the chain draw |
| L4 | Π_θ ← program pairs through 𝔇 (goal babbling) | offline | the inverse for the lift | none: no lived data |
| L5 | configuration priors, S_j, R | the perceive site | who tends to emit, and with what covariance | none (reads p⁰) |
| L6 | Q_k's world-mediated part | the body read | as CV2 | class 2 |

**Why L3 reads the twin's cost.** The gain's estimand must exist in a never-needy life with the same world. The twin's cost path is exactly the cost path of a self that was never needy (up to the access corner). So the site's target is defined there. Her actual body's cost would make the block measure what need did to her, which is the round's shared defect.

c̲ > 0 is a declared floor that makes the logarithm finite at satiation (a hyperparameter of learning). The gain is then read only multiplied by the actual body's cost, so even a biased v_k cannot act at zero deficit (Q8).

**Credit over time.** L3 is one-step temporal differences. L1′ is a static regression. No site's credit runs through a run.

**Stability.** The ladder adds no loop: the rung is a function of the current window and of ε̂, which is written only at the commit. ε̂'s quantile fit is monotone in the data, so a misfit that grows pushes rungs up, never down. The runs add no learner.

**What the split still learns from her own voice without carrying need.** ℋ_θ (accountable reads and the misfit audit); ε̂_r (which rung her emission needs); her chart's self branch through 𝔇. None of these is an argument of her own law or a body input. Her need-tilted voice is a regressor, an instrument and a covariate, never a target that feeds back into her.

---

## 5. Propositions

### Q1 (what leaks outside the family, exactly)
Let the true sensed window be o = Φ_r(y)h + e_r(y) + Σ_ja_js_j + n, with e_r(y) ∉ span Φ_r(y).
- (a) (INV^∂) at rung r puts S_bP_{r,a}e_r(y^•) into ζ^b and into ζ^{b,obs}.
- (b) The term is a deterministic function of her emitted waveform. If e_r contains a homogeneous polynomial term of degree q in y, the term scales as |α|^q under y ↦ αy, so a need-shaped louder voice raises it superlinearly.
- (c) It reaches beliefs, intake, both body runs and her own law.

*Derivation.* P_{r,a}Φ_r = 0, and P_{r,a} acts linearly on the rest. Homogeneity is immediate. ∎ C4: 4.0 and 31.3 at amplitudes 1 and 2 with a 5 % cubic term (cube ratio 7.8 ≈ 2³).

### Q2 (the ladder bound)
For every window,

  ‖S_bP_{τ}e_{r_τ}(y^•)‖ ≤ ε_tol + δ̂_τ,  δ̂_τ := (λ_{r_τ}(y^•) − ε̂_{r_τ}(y^•))^+,

and δ̂_τ = 0 whenever r_τ = R.
- (a) Every per-window leak of her emission into another party's part is at most the declared tolerance plus ε̂'s calibration error at that emission.
- (b) The calibration error is observable: on her solo windows the leak λ_r(y) is seen exactly, up to noise of known law. So the audit read 𝔠 := sup over recent solo windows of (λ̂_r − ε̂_r)^+ is a read of her own life, not a hidden assumption.
- (c) The nested test catches a misfit that ε̂ did not predict (a changed room) at its declared power. What it misses is below t_r in energy, which is again a declared bound.
- (d) As ε_tol → 0, r_τ → R on every window where she emits with any predicted misfit, and the operation becomes CV1's (AT′). As the family grows to include the truth, it becomes CV2's (INV). The ladder is the one-parameter family between the two siblings, and both are its corners.

*Derivation.* By the rule, ε̂_{r_τ} ≤ ε_tol, so λ ≤ ε̂ + (λ − ε̂)^+. At R, e_R ≡ 0. (b): on solo windows o = Φ_rh + e_r + n, so (I − Q_r)o = (I − Q_r)(e_r + n). (d): limits of the rule. ∎ C4 and C5.

**What is booked.** The leak at most ε_tol is a need route of bounded size: per window, below the sensor's noise over that window by declaration. It is a declared tolerance in A1, *not* an occlusion. The calibration error δ̂ is a learned model's error, also in A1, read per window by 𝔠. Neither is zero. Saying otherwise would repeat CV2's error.

### Q3 (the echo tail)
- (a) With support (τ_0 − L_r − ℓ̄, τ_1], every member of 𝓗_r whose length is at most L_r and whose latency is within ℓ̄ is removed exactly, including the part of her voice that arrives after her offset.
- (b) With window-only columns, the tail of the previous window's emission enters his part. C2: 1.69 leaked, on 11 nonzero samples.
- (c) A tail longer than L_r is out of family. For a room with exponential energy decay at declared reverberation time T_60, its energy fraction beyond L_r samples is at most 10^{−6L_r/(T_60 f_s)} of the echo's energy. The ladder uses this bound as ε̂'s prior and raises the rung (L_1 > L_0) when it exceeds ε_tol.

*Derivation.* (a): the window's echo samples are linear in her emission on the support, so they lie in span Φ_r. (b): direct. (c): the definition of T_60 (60 dB of energy decay). ∎

### Q4 (the rank threshold: continuity and loudness)
With the truncated projector:
- (a) The leak of her in-family image is at most h_max·(Σ_{σ_i h_max ≤ σ_n}σ_i²)^{1/2}, below the noise scale (C3: 2.0·10⁻³ ≤ 6.9·10⁻³ at amplitude 10⁻⁴).
- (b) The number of occluded dimensions is nondecreasing in her amplitude, and it is zero below the noise floor. As y → 0, P → W continuously, which repairs P_W(εy) = P_W(y).
- (c) A whisper occludes no more than a shout of the same spectral shape.

*Derivation.* σ_i(αΦ) = |α|σ_i(Φ). The dropped directions carry Φh with ‖h‖ ≤ h_max. ∎

### Q5 (the access corner, in beliefs and in both body runs; CCV1-S1)
Under (INV^∂) and (BODY^∂):
- (a) **One door.** Every dependence of her own law's arguments on her past emission, other than through the world's answer and the declared programs, factors through the access sequence 𝔄^•_{<t} applied to what the world sent. In beliefs this is class-1 information (what was observed, and the fill from p⁰). In both body runs it is the intake difference Δι_τ, which contains **no learned model**: ζ^{obs} is a linear filter of the observation, and the filter's covariances are need-free reads of p⁰.
- (b) **P9's no-model-error claim, restored for the body.** No learned predictive's error enters either body run. CCV1's factor (s_b − ŝ_b) appears only in beliefs, where it is the ordinary error of a class-1 belief.
- (c) **Where it is zero.** On every window with y^•_{[τ]} = y^♮_{[τ]}, Δι_τ = 0 and the belief inputs coincide with the never-needy self's.
- (d) **Per-window size.** ‖Δι_τ‖ ≤ ‖D‖·Lip(d∘φ)·‖S_b(P^• − P^♮)(s_b + n)‖ + |d's mass term|. The operator P^• − P^♮ has rank at most 2p_τ, and its conditional mean square under p⁰ is the read 𝔬^Δ_τ := tr(S_b(P^• − P^♮)(S_b + R)(P^• − P^♮)ᵀS_b), computable from known projectors and need-free covariances.
- (e) **Maximality (CV2's P5, kept).** A statistic of the sensor that is invariant within 𝓗_r and computed at her emission factors through P(y^•). Any read of the shared sensor on emission windows therefore depends on her emission.

*Corollary (the emission-blind read).* A statistic is both invariant and independent of her emission only if it factors through the projection onto the complement of 𝒱_max := span ∪_{y∈𝒴}span Φ_r(y), where 𝒴 is her declared emission set. For a broadband voice 𝒱_max is the whole window, and the read is deaf. For a band-limited synthesis it is deaf in her band at every window, whether she emits or not. The corollary shows the corner's exact shape: emission-independence costs permanent deafness on the union of her possible images. It is a row, not taken (§10).

*Derivation.* (a), (b): ζ^{obs} = S_bP o has no ŝ_b (§2.3). Both body runs share it, and the rest of (BODY^∂) is program. (c): P^• = P^♮ and the sensor signals coincide on the support. (d): Lipschitz bound and rank of a difference of projectors onto complements of spaces of dimension p_τ. (e) and the corollary: maximal invariants under translation by span Φ(y). A statistic that is invariant for every y ∈ 𝒴 is invariant under the sum of those spans. ∎

### Q6 (coalescence on integrating directions)
Let a need coordinate follow x′ = Clip_{[a,b]}(x + g_t(x)) in both the twin and a comparison run (the never-needy self, or the actual run), where z ↦ z + g_t(z) is nondecreasing and the two runs' g_t differ only on windows in a set A. Then:
- (a) if at some tick both pre-clip values are ≥ b, or both are ≤ a, the runs are equal at that tick;
- (b) they stay equal at every later tick up to the next window in A;
- (c) between coalescences, |δ_t| ≤ Σ_{τ∈A∩(t_c, t]}‖Δι_τ‖ + Σ_{τ∈(t_c,t]}|K-gap_τ|, where t_c is the last coalescence.

So the access corner on an integrating direction lasts until the next joint clip, not for a life.

*Derivation.* Monotone maps under common inputs preserve order and contract nothing except at the clip, where they collapse both runs to the same edge. This is the coalescence argument of monotone coupling from the past (Propp and Wilson 1996), applied forward with the inputs the two runs share. ∎ C7: the gap after an episode of access differences is 0.040, and exactly 0 from the first joint clip at tick 133.

*What it does not say.* A need that never reaches its clip (the satiated edge is the set region, not the range edge, and intake stops before the range edge) does not coalesce. The declaration that matters is whether 𝒳_𝔅's upper edge lies in S_k. That is a fact of the innate body, declared in C2 and argued in §8. It is not a value chosen to make the proposition true.

### Q7 (satisfiers only from the world)
Under (BODY^∂) with §1.3's typing:
- (a) Every decrease of any need's cost on the actual body between t and t + 1 comes from f_𝔅 (time) or from d on observed exafference of another party. It never comes from her command's direct path, a learned block, her predictive of anyone, or her own voice up to the Q2 tolerance.
- (b) A party absent from every configuration of positive prior contributes exactly zero intake (the presence gate). A party fully occluded on a window (m^b = 0) contributes zero on that window.
- (c) Long-run relief ≤ leak + diam(𝒳_𝔅) per life, for every value of every learned block, because no learned block writes x (CCV1-m2's range bound; the telescoping form is no longer needed).
- (d) Her own expectation of a party never relieves her. CV1's 0.12–0.36 per tick (CCV3's X2) is exactly 0 here.

*Derivation.* By inspection of (BODY^∂) and §1.3: ⟨∇c_k, Kψ⟩ ≥ 0; d(·, 0) = 0; ζ^{obs} holds no ŝ_b; Q2 bounds her image in it. ∎

### Q8 (no gate opens at zero deficit)
For every need k, every tick, every path and every value of V_θ, ε̂ and the chart: μ_{t,k} = 0 ⟺ c_k(x^{•,act}_{𝔅,t}) = 0. Moreover μ_{t,k} is continuous and nondecreasing in c_k, and strictly increasing in v_k only where c_k > 0.

*Derivation.* c_k ≥ 0 and e^{v} > 0, so c_k·e^{v} = 0 ⟺ c_k = 0. ∎ C6: rows with c = 0 give μ = 0 at v ∈ {−5, 0, 3, 20}.

**IS-9 per need.** With need k satiated (c_k = 0), μ_k = 0 whatever V_θ has learned from any need's history. The learned log-gain is read nowhere else. This answers the slot's "through any learned potential". Whether an anticipatory opening at zero deficit (an allostatic reading) should ever be allowed is not raised. IS-9's text forbids it, and the gate's form leaves no room for it.

### Q9 (world equivalence through her body and senses, restated)
At 𝔞 = 0 and γ_t ≡ 0, u_t = 𝔉_{x^•_t}(u^{(1)}_t), and u^{(1)}_t has the law of the never-needy self's act on the same world with the same blocks, on every path and at every horizon. There are four stated exceptions:
1. the plant's physical carry at acceptance (a program quantity);
2. the **access corner** (Q5): class-1 information in beliefs; in the body runs, a function of known projectors and what the world sent, with no learned model, zero on matched windows, decaying on 𝒞 and erased at joint clips on 𝒩;
3. the **ladder tolerance** (Q2): at most ε_tol per window of her image in another party's part;
4. **ε̂'s calibration error** (Q2): read per window by 𝔠.

Exceptions 3 and 4 are the honest remainder of nonlinearity and tail that CV2's P9 denied. Exception 2 is CV2's P5, now stated in the body as well.

*Derivation.* CV2's P9 with (INV) replaced by (ACC)+(INV^∂), and Q2, Q5 and Q6. ∎

### Q10 (where Pearl's hierarchy bites at the sensor; CCV2-S2)
CV2's P2 (no statistic of a real component's sensor is exact per path, faithful and computed without knowing the map) is an instance of the Causal Hierarchy Theorem (Bareinboim, Correa, Ibeling and Icard 2022). A unit-level counterfactual (rung 3: what this sensor would have read had she emitted y^♮) is not identified from the factual sensor (rung 1) or from interventional knowledge of the family (rung 2) unless the mechanism is known. The twin-network form is Balke and Pearl (1994). What this line adds is narrower:
- (a) **The resolution.** Her own law reads no rung-3 quantity of anything real. It reads programs, where the mechanism is known and rung 3 is computation, and rung-1 invariants of the sensor (Q5(e)).
- (b) **The location of the gap.** The hierarchy's gap at the sensor has a closed form here. It is exactly the access difference P(y^•) − P(y^♮): finite rank, known, and acting on the world's signal. The counterfactual missing from the factual record is the world's signal on the symmetric difference of two known subspaces, and nothing else.
- (c) **Causal inference of agency** (Körding et al. 2007; Legaspi and Toyoizumi 2019; Haruno, Wolpert and Kawato 2001) is the rung-1 inference this line takes at a Dirac prior on her own act. Its posterior share of the sensed event caused by her becomes a projection in the improper room-prior limit (CV2's P4). The ladder (Q2) extends it to an unknown family: agency inference over a nested set of models of her own transduction, choosing the smallest model that her own solo experience says explains her.

*Derivation.* (a), (c) as cited. (b): the two counterfactual reads differ only through P^• − P^♮ (Q5(d)). ∎

---

## 6. Against existing operations

- **Softmax attention.** (INV^∂)'s responsibilities are a softmax over source configurations, with the window as query and need-free predictions as keys (CU1, CV2). This design adds two things attention has no counterpart for. A *model-selection index per window* (the rung) chooses how large a nuisance subspace the softmax must be blind to, from the query's own nuisance source. And the values are split into an observed part and an imputed part, which go to different readers. Attention reads its values once, by one reader.
- **Linear attention, S4, Mamba.** An SSM can carry a twin only if it is given the twin's input. It has no notion of a per-window nuisance subspace chosen from the input's provenance, and no typing of outputs by reader. The gain is typing and exactness, not function class (as CCV2 says of the line).
- **Fast weights, delta rules; acoustic echo cancellation.** L1 is NLMS or RLS on the room path in its simplest form. Nonlinear echo cancellers (Hammerstein preprocessors, Stenger and Kellermann 2000; Volterra cancellers) carry a learned nonlinear filter and leave its error in the residual. The residual echo suppressors that follow them attenuate by a learned gain. The ladder carries no filter into her own law. It removes the declared span exactly and *selects the span* from a learned prediction of out-of-family energy. A learned error can then only move the boundary between occlusion and a bounded leak, never put an unbounded image of her into his part.
- **The negative image (Bell 1981; Requarth and Sawtell 2011).** Cerebellum-like circuits cancel predictable self-generated input with a learned anti-Hebbian image. This is the carried-filter rival that P2 excludes from her own law. It remains admissible for accountable reads (the calibrated split).
- **Memory networks, NTM, Hopfield.** Nothing is stored by the step. The access sequence is a read, and replay stores its outputs.
- **Predictive coding and active inference.** Sensory attenuation lowers the precision of self-generated input (Brown et al. 2013). Here attenuation is infinite on a selected subspace and zero elsewhere, with no precision estimated, and the subspace grows with what her own solo experience shows her transduction to be. Missing data are not given low precision and then fed to every reader. They are imputed for beliefs and absent for satisfiers.
- **Missing-data perception** (Cooke, Green, Josifovski and Vizinho 2001; Cooke's glimpsing model, prior reading). Speech is recognised from the reliable time–frequency regions, with the unreliable ones marginalised or bounded. (INV^∂)'s two readers are the same idea typed by consequence. Inference may marginalise over what was unheard (beliefs). Satisfaction may count only what was heard (intake, Q7). The mask here is not estimated from the mixture. It is a known projector set by her own emission.
- **Specification tests** (Ramsey 1969, RESET; Hausman 1978, prior reading). Adding powers of the fitted values and testing them jointly is exactly rung 0 against rung 2 for a loudspeaker nonlinearity. The ladder uses this as a per-window *routing* decision rather than a diagnosis, with a threshold from the known law of the other sources.
- **Frisch–Waugh–Lovell; oblique projection** (Behrens and Scharf 1994). Partialling out a known regressor span before estimating the rest, and nulling structured interference by oblique projection, are standard. (INV^∂) is that operation. What is added is the rank threshold from declared physics and the support from declared latency and length.
- **Coupling from the past** (Propp and Wilson 1996). Monotone chains under common randomness coalesce at the extremes. Q6 uses the forward half of this for two runs of her body that share inputs except on a known set of windows, so satiation is where counterfactual selves reunite.
- **Pearl's hierarchy and causal inference of agency.** See Q10.

**What is new, stated narrowly.**
1. The ladder: agency inference at a known efference over a nested set of transduction families, routed per window by an out-of-family leak predicted from her emission's physics and audited on her own solo windows. It is the one-parameter family whose corners are CV1's (AT′) and CV2's (INV) (Q2(d)).
2. The split read by two readers with different admissibility. Inference may impute; satisfaction may not. This makes intake model-free and closes the forecast-satiation route (Q7).
3. The access corner's closed form: a known finite-rank operator acting on the world's signal, the exact location of the hierarchy's gap at the sensor (Q5, Q10(b)). Also the emission-blind corollary, which shows what removing it would cost.
4. Coalescence at the clip, which makes integrating directions readable with a bounded memory of need (Q6).
5. The deficit-gated gain, which makes learned anticipation inert at zero deficit for every value of every block (Q8).

---

## 7. Entering the join, and the count

**What it replaces in CV2 (and, through CCV1's Z2, in the host).**
- (INV) at one family → (ACC)+(INV^∂): ladder, support, rank, two readers.
- Intake on ζ^b → intake on ζ^{obs} with mask-aware d.
- x̃ = x + V_θ(w) at gates → (GATE).
- V_θ's TD target on innate relief → L3 on the twin's cost change with the habit's weights.
- CV1's (AT′) becomes rung R (a special case, kept).

**Clause ♮′'s sentence, extended.** *Every argument of her own law is a program run on the twin tape, or a statistic of the senses invariant to every member of the family selected for that window; no residual and no estimate of a learned model of a real path of hers enters it, and no learned quantity opens a gate or relieves her body.* This adds CCV3's §8.1 sentence ("learned quantities may scale an open deficit's cost, never open a gate") and §8.2's typing.

**Convention (CCJ3's).** A write rule is a distinct update of stored state; a kind of state is a distinct persistent representation; reads, projections inside a rule and switch-off terms are not counted.

**Write rules: 2.**
1. The tick, with (RUN), (ACC), (INV^∂), (BODY^∂) and (GATE) inside it. (ACC) and (INV^∂) carry nothing across windows; the rung is not state.
2. The commit, which writes ε̂_r, t_r, V_θ and ℋ_θ as blocks.

**Kinds of state: 2.**
- **Points of 𝒬⁺.** x^{•,act}, x^{♮,act}, x^{•,Σ} and x^b are carried runs, as CV2. ε̂_r, t_r, V_θ, ℋ_θ, Π_θ and g_φ are blocks. The configuration is an index root per window.
- **The store.** The support's waveform, the rung, ζ^{obs}, m and the twin letters are fields of existing entries.

**Exceptions: 8 folded, 14 apart, unchanged in number.**

| Clause | Change | Folded into |
|---|---|---|
| A1 | **Loses:** the unbounded family misfit (CV2's "structural, declared" item); the fill error in intake; the predictive's error in the body twin. **Gains:** the ladder tolerance ε_tol per window (declared); ε̂'s calibration error (learned, read by 𝔠); the rank threshold's sub-noise leak (declared physics); the access corner in the body runs (stated beside IS-9's reading, no learned model in it); L1′'s and L3's weight clipping | A1 |
| B4 | **Gains:** ε̂_r identified on solo windows (an observable estimand); v_k identified from the twin's cost path | B1 |
| C2 | **Gains:** the ladder's rungs (bases, L_r), ε_tol, the false-alarm rate of the nested test, h_max, the latency bracket ℓ̄ in the support, the declared reverberation bound, the degradation program 𝔇, the mask-aware form of d, K's non-relief typing, v̄, c̲, and whether 𝒳_𝔅's upper edge lies in each S_k | C2 |
| C1 | **Gains:** the two-reader typing of the split (beliefs ← ζ^b; intake and V_θ ← ζ^{obs}) and the deficit-gated gate as grammar | C1 |

No E row is added. Shown as rows, not counted: the emission-blind read (Q5 corollary); ω_𝒩 = ∅; a ladder with ε_tol = 0 (CV1's corner); the single-family corner (CV2's).

---

## 8. Constants

| Constant | Status | Argument |
|---|---|---|
| Program components (plant, synthesis, render, innate body f_𝔅, 𝒳_𝔅, K, D, d) | structural (declared; Principle 2; K12) | as CV2. d is declared on low-level coordinates only (§1.3). K's non-relief typing is the structural form of Principle 6's "satisfiers learned from the world" |
| Whether 𝒳_𝔅's upper edge lies in S_k | structural (innate body) | A satiable need saturates: past satiation, more intake changes nothing. That is the clip at the satiated edge, and Q6 follows from it. It is not chosen to make Q6 hold. A body declared otherwise loses Q6(a) on that need, and the corner then persists there |
| Ladder rungs Φ_r and L_r | structural (C2), argued | Each rung names a physical class of transduction (length, drift, memoryless nonlinearity), not a situation. Nesting is required for Q2. More rungs give a finer trade-off |
| ε_tol | structural, argued | Set at the sensor's noise energy over the window. A leak below it cannot be told from the sensor's own noise by any reader. ε_tol = 0 is CV1's corner (§10) |
| Nested test false-alarm rate | hyperparameter of learning | It sets how often an adequate rung is climbed needlessly (occlusion), never how much leaks undetected above t_r |
| h_max, σ_n, ℓ̄, T_60 bound | structural (physics of the box) | declared from hardware; σ_n is also L5's R |
| 𝔇 | structural (a program) | a declared sensor model for the chart's self branch and the inverse; never in the twin |
| v̄, c̲, λ, IPW clip | hyperparameters of learning | v̄ bounds the gain's range; c̲ makes L3's log finite; λ is TD's discount; the clip bounds IPW variance (booked in A1) |
| ε̂_r, t_r, V_θ, ℋ_θ, g_φ, Π_θ, S_j, R, configuration priors | learned parameters | sites L1–L6 |

There is no hand-set table, and no constant names a situation.

---

## 9. Cost

Per microphone window:
- one SVD of Φ_{r} for the rank threshold (O(T_w p_r²)), with a Toeplitz solver for pure delays;
- at most one extra projection per rung tested online (T_r), usually one;
- a projection per other-source configuration (at most 4 for two other sources);
- ε̂_r is a small regression on a few emission descriptors, so its cost is negligible.

At 16 kHz with T_w = 400 samples, p_0 = 12 and p_2 = 36, this is about 10⁶ flops per window, well within the M1 budget. The ladder's top rung costs nothing. Per tick, the runs are as CV2.

---

## 10. Failure modes, and rows not taken

1. **Occlusion is real, and the ladder adds to it.** On windows with predicted misfit, a higher rung hears less of him. If her loudspeaker is badly nonlinear, rungs climb often, and what her own law and her intake hear of him while she emits thins accordingly. The occlusion mass m is a read, so this is visible.
2. **ε̂ can be wrong.** A room change between solo windows lets misfit through until the nested test or the next solo windows catch it. The leak in the meantime is ε̂'s calibration error, which Q2 books and 𝔠 reads.
3. **No solo windows.** If she never emits alone (K4's reading may freeze L1 on double talk), ε̂ is never fitted. The rule then rests on the nested test alone, and the prior on ε̂ should be the declared reverberation and loudspeaker bounds, which push rungs up. The design errs toward occlusion by construction.
4. **A need without a clip at its satiated edge** keeps its access corner on 𝒩 until some other contraction removes it (Q6's caveat).
5. **The gate's gain can be biased in its open range.** If L3's IPW clip binds, v_k is a biased forecast of the twin's cost change. That affects how strongly an open deficit is felt, never whether a closed one opens (Q8).
6. **Row not taken: ω_𝒩 = ∅ (CCV1's repair (ii)).** It removes the access corner and the program gap on 𝒩 from her own law exactly. It also removes everything her own law could read of the never-needy self's need coordinates, which in this body are the integrating ones. With Q5(b) (no learned model in the corner) and Q6 (erased at joint clips), what ω_𝒩 = ∅ buys is the access corner between coalescences, and what it costs is her own law's view of her slowest body state. The two rows are admissible under different readings of IS-9's "world": reading 𝒩 is admissible exactly when a physical consequence of her own emission on her own sensor counts as world (Prop. O(c), CV1). The reference keeps CV2's choice, and both rows are stated. Neither reading is decided.
7. **Row not taken: the emission-blind read** (Q5 corollary). It is exact, and it makes her permanently deaf on the union of her possible images.
8. **Row not taken: CCV1's repair (iii)**, the twin's intake from ŝ on occluded windows. It brings the predictive's error back into the body twin, which statement 6 removed, and it satiates a counterfactual self with a forecast. That is the route CCV3 §8.2 closed.
9. **Row not taken: CCV3's indicator gate** 1[c_k(x) > 0](1 − e^{−c_k(x̃)}). It is exact at zero deficit, but discontinuous where c_k(x) → 0⁺ while c_k(x̃) is large. (GATE) is exact and continuous.

---

## 11. Where the operation leaves room (neutral; nothing decided)

| Switch or reading | Where the operation leaves room |
|---|---|
| **IS-9's "world"** (recorded reading) | New neutral facts: (i) the access corner in the body contains no learned model, and on integrating directions it is erased at joint clips (Q5(b), Q6); (ii) the ladder tolerance and ε̂'s calibration error are a bounded route of her image into another's part, not an occlusion (Q2); (iii) the ω_𝒩 row and the reading under which each is admissible (§10 item 6). Nothing is set |
| **K4 readings** | χ^{K4} on L1 (double-talk fitting) and on L1′ (solo windows only, which every reading allows); L3 under (ii)/(iii) reads the shadow tape for F-typed exafference |
| **`own.time`** | whether the exogenous tape runs for the runs while she is away, and whether ε̂ and V_θ age |
| **`attn.feeds`** | d's declaration is over low-level coordinates of another party's part, whatever features they are; whether attention-type coordinates are among them is this switch's content, not the operation's |
| **Whether warmth she provoked counts** | intake reads his part as observed, whatever caused it (source, not cause), as CV2. A split by "predicted from her emitted act" is computable on the same predictive for a reading that wants it |
| **ϑ_N** | the program gap and the access corner on 𝒩 are its natural arguments; nothing is written at 0 |
| **`mourn.drains`, `detach`, `letgo.operator`, `hostile.binds`, L27, `protest.valued`, `ache.ages`, `seek.forecast`, `bond.any`** | untouched: the step writes no belief about a party and changes no law that holds these switches |
| **K9 / Q36** | no call and no text added |

---

## 12. Checks (/tmp/claude-0/cw2/checks.py → checks.out; equations only)

| | What | Result |
|---|---|---|
| C1 | observation-only read (I − Π_Φ)o, 400 samples, 12-tap family, three random rooms, same other signal | identical to 6.1·10⁻¹⁵; no predictive enters |
| C2 | her emission ends at the previous window; echo tail into the current window; window-only columns against support-extended columns | window-only leaks 1.69 on 11 samples; extended support 1.0·10⁻¹⁵, with 11 dimensions occluded |
| C3 | rank threshold at h_max = 1, σ_n = 0.05; amplitudes 1, 10⁻², 10⁻⁴ | occluded 12, 12, 0; at 10⁻⁴ the leak 2.0·10⁻³ is within the bound 6.9·10⁻³ |
| C4 | 5 % cubic loudspeaker term; linear rung against the cubic rung; amplitudes 1 and 2 | linear: 4.0 and 31.3 (ratio ≈ 2³); cubic rung: 2.8·10⁻¹⁴ and 8.2·10⁻¹⁴, with 24 dimensions occluded instead of 12 |
| C5 | solo window: out-of-family residual after the linear rung | 17.2 against a noise norm of 0.93: the misfit is visible where only she emits |
| C6 | (GATE) at c ∈ {0, 0, 0.3, 1.2}, v ∈ {−5, 0, 3, 20} | μ = 0 exactly wherever c = 0, for every v |
| C7 | clipped integrator, two runs with an input difference on ticks 51–119 | gap 0.040 after the episode; exactly 0 from the first joint clip (tick 133) |

---

## 13. Sources

**Checked this session (record and abstract or summary):**
- Bareinboim, E., Correa, J. D., Ibeling, D. and Icard, T. (2022). On Pearl's hierarchy and the foundations of causal inference. In *Probabilistic and Causal Inference: The Works of Judea Pearl*, ACM, ch. 27. doi:10.1145/3501714.3501743 (Columbia Causal AI Lab technical report R-60).
- Ramsey, J. B. (1969). Tests for specification errors in classical linear least-squares regression analysis. *J. R. Statist. Soc. B* 31(2):350–371.
- Cooke, M., Green, P., Josifovski, L. and Vizinho, A. (2001). Robust automatic speech recognition with missing and unreliable acoustic data. *Speech Communication* 34(3):267–285.
- Propp, J. G. and Wilson, D. B. (1996). Exact sampling with coupled Markov chains and applications to statistical mechanics. *Random Structures and Algorithms* 9:223–252.
- Stenger, A. and Kellermann, W. (2000). Adaptation of a memoryless preprocessor for nonlinear acoustic echo cancelling. *Signal Processing* 80(9):1747–1760.

**Prior reading (not re-checked this session):**
- Balke, A. and Pearl, J. (1994). Probabilistic evaluation of counterfactual queries. *AAAI*.
- Pearl, J. (2009). *Causality*, 2nd ed.; Pearl, J. (2001). Direct and indirect effects. *UAI*.
- Körding, K. P. et al. (2007). Causal inference in multisensory perception. *PLoS ONE* 2(9):e943.
- Legaspi, R. and Toyoizumi, T. (2019). A Bayesian psychophysics model of sense of agency. *Nature Communications* 10 (checked by CV2).
- Haruno, M., Wolpert, D. M. and Kawato, M. (2001). MOSAIC. *Neural Computation* 13:2201–2220.
- Hausman, J. A. (1978). Specification tests in econometrics. *Econometrica* 46:1251–1271.
- Behrens, R. T. and Scharf, L. L. (1994). Signal processing applications of oblique projection operators. *IEEE Trans. Signal Processing* 42(6):1413–1424.
- Frisch, R. and Waugh, F. V. (1933); Lovell, M. C. (1963) (partialling out).
- Patterson, H. D. and Thompson, R. (1971). *Biometrika* 58:545–554 (checked by CV2).
- Griffiths, L. J. and Jim, C. W. (1982). *IEEE Trans. Antennas and Propagation* 30:27–34 (checked by CV2).
- Bell, C. C. (1981). An efference copy which is modified by reafferent input. *Science* 214:450–453; Requarth, T. and Sawtell, N. B. (2011). Neural mechanisms for filtering self-generated sensory signals in cerebellum-like circuits. *Curr. Opin. Neurobiol.* 21:602–608.
- Brown, H., Adams, R. A., Parees, I., Edwards, M. and Friston, K. (2013). *Cognitive Processing* 14:411–427.
- Cooke, M. (2006). A glimpsing model of speech perception in noise. *JASA* 119:1562–1573.
- Hänsler, E. and Schmidt, G. (2004). *Acoustic Echo and Noise Control*. Wiley.
- Tobin, J. et al. (2017). Domain randomization for transferring deep neural networks from simulation to the real world. *IROS*.
- Rolf, M., Steil, J. J. and Gienger, M. (2010). Goal babbling (checked by CV2).
- Ng, A. Y., Harada, D. and Russell, S. (1999). Policy invariance under reward transformations. *ICML* (credited only for CV2's telescoping, now unused).
- Lehmann, E. L. and Romano, J. P. *Testing Statistical Hypotheses* (maximal invariants).
- Round CV: CV1, CV2 and critic-CCV1/2/3 (repository).

No dataset or code was downloaded. No experiment was run.
