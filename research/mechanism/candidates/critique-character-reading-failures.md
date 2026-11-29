# Critique: character reading, concrete failures and argument checks (independent critic, 2026-11-29)

Design critiqued: research/mechanism/candidates/character-reading.md (drafted 2026-11-29), with its two sources sketch-operator.md and sketch-neuromodulation.md. I did not write them. The standard is Q19: concrete failures, not rigour. A proof gap is reported only where it hides a failure.

Binding context read: brief.md (Principles 1–10, Long-term goal); questions.md Q18, Q20, Q22, Q26, Q29 with its 2026-11-28 note (D104), Q36 and Report 23; conjecture-five-passes.md §0–§1 (the per-expression gain bound is a given downstream layer); design-cayley-ledger.md §0–§2.14 (types, rule 10, the shadow ledger §2.13, the T routes the shadow holds equal, R18′, R54), and r4 §2.10 and r5 E1 for the care-credit rules the build core still cites; lessons L1–L8 of dyadic-map-memory.md; pass 7's Proposition 1 (new-core-search-7-synthesis.md); D117, D118, D127, D129; research/build/m3-pilot.md; engine/dyads/reduce.py (which 17 action units are kept, float16 at 10 Hz).

Numbers marked (calc) come from a scratch numpy implementation of Ê as §2 of the design writes it (centre, symmetric whitening, rank-3 reduction by the top left singular vectors of Cov(Δw, [e, w, e⊗w]), ridge fit of the input-bilinear model, traces of words up to length 3, BᵀB, singular values). The streams are synthetic: a hidden 3-dimensional bilinear system, mixed into 17 channels, with 8 piecewise-constant events over 10 utterances per 60-s window. They check algebra, not faces. The scripts are `est.py`, `checks.py`, `checks2.py`, `checks3.py` and `checks4.py` in the session scratchpad (`/tmp/claude-0/-home-user-affect/d4aa9cec-60ea-5e0a-825a-9bb4b007f388/scratchpad/crit/`), not in the repository.

## Summary

- **Fatal to the estimator as written, not to the idea.** After symmetric whitening every direction has unit variance. The reduction step then ranks directions by how fast they decorrelate, so it picks tracker noise and drops his dynamics: (calc) the reduced 3-d coordinates explain 0.00 of the true latent at every noise level from 0.002 to 0.2 (finding 1). A predictive reduction fixes that (0.99–1.00), but then every change in a held expression becomes the dominant "mode" for 30 overlapping windows (finding 2).
- **Serious (copying claims and the type rules).** P2's zero level transfer fails at the sensor floor (finding 2). Theorem R holds only with the events held fixed. In the live loop, e depends on his channels through the turn-taking hazard and the draft choice, and the agent's own words now drive its display through B(z) and A_j(z), which the shadow cannot see (finding 5). z is a memory-integrated gain on every own display, which breaks L3 by construction. Its hour-scale effects and any transfer of reactivity lie outside what the ledger scans or measures (finding 8).
- **Serious (Principle 6).** Both destinations of the reading read his face directly. χ is, by definition, how his face answers the agent's words. Feeding it to the care term of J undoes the build core's imputation of his face in credit and its separation rule; L5 is met in letter only, and E1 breaks (finding 6). 𝓘 = ‖PE_his‖² rewards making his responses to the agent unpredictable (finding 7).
- **Serious (evidence).** T1 can pass with no affect in it: articulation locked to his own speaking indicator is destroyed by every listed surrogate, and partner swap rewards reading traits rather than state. T1 also tests a different Ψ from the one the agent runs (findings 11, 12).
- **Fixable or to restate.** Numerics and regularisation break "exact" (finding 3). The agent's own stream is singular by construction (finding 4). The 60-s budget leaves only "how fast he settles" (finding 9). P4 is wrong as stated, because χ omits the B-W-B invariants (finding 10). The route is peripheral rather than central (finding 13). U_b and N are undefined (finding 14). No situation-specific rule was found.

## Findings

### 1. The rank-3 reduction selects his tracker noise, not his dynamics (fatal to Ê as written; fixable)

**Scenario.** His 17 action units carry a few slow expressive modes, plus small channel-specific jitter: tracker noise, block-mean quantisation, float16 storage (D118). Step 1 whitens symmetrically, so every direction of the window, the jitter directions included, gets unit variance. In whitened coordinates, Cov(Δw_t, w_t) = R₁ − I, where R₁ is the lag-1 autocovariance. That block is ≈ −I on white jitter (lag-1 autocorrelation 0) and ≈ −(1 − ρ) ≈ −0.05 on a smooth expressive mode (ρ ≈ 0.95 at 10 Hz). So the top singular vectors of Cov(Δw, [e, w, e⊗w]) point into the jitter subspace. Because those singular values are nearly tied, the choice among them is also arbitrary.

(calc) Median R² of the true 3-d latent from the reduced coordinates z̃, over 20 systems: **0.00** at channel-noise SD 0.002, 0.01, 0.05 and 0.2; and **0.01** when the "noise" is smooth channel-specific idiosyncratic activity (AR 0.9). The leading singular values are 1.63, 1.53, 1.52, 1.50, 1.47, 1.44, … with no gap. The same streams reduced by the lag-1 predictive directions of the whitened stream (the top eigenvectors of the symmetrised R₁, also O-equivariant after whitening) give **0.99–1.00**, and so does unwhitened PCA (not invariant).

**Consequence.** As specified, χ is a character of near-tied noise directions. Ψ, T1–T5 and the "most informative copy-proof reading" claim all inherit this. The design's synthetic check (2×10⁻⁵) checked invariance, which holds whatever the reduction selects. It did not check informativeness.

**Fix.** Choose the reduction by predictability, not by the size of the increment: canonical correlation between the past (w_{≤t}, e_{≤t}) and w_{t+1}, as in stochastic subspace identification, or the predictive eigenvectors used above. Both are GL-equivariant after whitening, so P1 survives. They make finding 2 worse, though, and the two must be designed together.

### 2. Held levels do reach the route: the sensor floor, and level steps under any working reduction (serious; P2 overclaimed)

**Scenario A (floor).** Action-unit intensities are one-sided. With OpenFace-style intensities, and probably Seamless's `FAUValue` (its range is not documented; D117), a resting channel sits at its floor and small movements are half-wave rectified. When he holds a smile, LP, CR and DIM leave the floor, and their small fluctuations become visible and linear. The offset q is applied *before* the floor, so it is not the window-constant additive offset that centring removes. "Lip corner follows −f(t)" is not even representable on a one-sided channel.

(calc, predictive reduction so that χ reads dynamics) A held offset of +1.5 SD on 3 of 17 channels (a held smile), with a floor at 0: the median change in χ is **0.28** of the median distance between two *different* random systems under the same events. The same offset on all 17 channels gives 0.65. Without the floor, it is 8×10⁻¹² (Theorem R).

**Scenario B (steps).** He starts holding a smile 30 s into a window. With a hop of 2 s, the step is inside 30 consecutive windows. Under any reduction that finds slow structure (the fix for finding 1), the step is the slowest "mode": (calc) its R² in the reduced coordinates is **0.99**, and tr L₀ ("how fast he settles") moves by a median +0.79, as large as the median difference between two different systems (0.79). So every time he changes his held expression, he reads as highly inert for a minute. Inertia is exactly the dynamic signature the sources tie to low mood (Kuppens 2010). The design calls this a "one-window transient"; it is 30 windows long and as large as a change of person.

**Consequence.**
- P2's "transfer of held levels within a window is exactly zero, not capped" is false for the actual sensor. Channel identity is still invariant under permutation of channels, so this is not a channel copy. But his held expression level, and the time course of when he changes it, reach ẑ_his, N̂ and 𝓘.
- T4b's prediction ("a held lip-pull offset changes it by at most a one-window transient") should fail on real data. That makes it a good falsifier, but the claim has to be restated before sealing.

**Fix.**
- State P2 for the measured stream: channel-permutation invariance holds exactly, level invariance only up to floor and ceiling effects, and steps act for W/hop windows.
- Either detrend or high-pass each window inside Ê before whitening (a fixed linear filter commutes with P, so P1 survives), or reduce only on the event-driven part (partial out w's own autoregression and keep the directions predicted by e and e⊗w).
- Measure the level leak in T4b at the window that actually exists, W/hop = 30 windows.

### 3. "Exact for every parameter value" fails numerically wherever a real face needs regularisation (fixable; restate T0)

**Scenarios and (calc) results.**
- **A reserved face, or a held neutral one.** Several channels are flat for the whole window: no movement above the floor, or the face is lost and only valid frames are kept (D118).
  - The plain inverse fails (LinAlgError).
  - A pseudo-inverse with a relative threshold was invariant in one run and off by 0.25 in another (cond(P) = 10³). Its threshold is a decision on eigenvalues of Σ_W, which are not GL-invariant, so rank decisions near the threshold depend on P.
  - Ridge whitening (Σ + εI)^{-1/2} breaks invariance by 2.5–5.5×10⁻⁴ at ε = 10⁻⁶ and by 0.16–0.24 at ε = 10⁻³. T0's own tolerance is 10⁻⁴.
- **Jitter-only channels.** Five channels with jitter of 10⁻⁴ give cond(Σ_W) ≈ 10⁹–10¹¹. Whitening then amplifies those channels' quantisation to unit variance, which feeds finding 1.
- **Storage.** The recoding applied *before* float16 storage, which is what a different tracker or camera actually does, changes χ by 1.4×10⁻² to 0.25 relative (cond(P) = 10; two runs). At cond(P) = 10⁶ the estimator fails to converge in one run and is off by 1.4×10⁻² in another.

**Consequence.** Theorem R is exact in exact arithmetic on full-rank windows only. The design claims invariance "in coordinates that survive a camera or tracker change", but a tracker change is neither linear nor applied after quantisation. And the fallback "Σ_W singular ⇒ prior" fires precisely on the still face (finding 3b).

**3b. The still, sad face is read as the prior or as noise.** Whitening also removes tr Σ_W, "how much he moves", from χ altogether: tr(PΣPᵀ) ≠ tr Σ, so it cannot be in a GL-invariant χ. A person moving at 1 % of another's amplitude, with the same dynamic shape, gets an identical reading. A silently sad, low-movement face (the scenario the build core worries about most, Q24) is either singular (falls back to the prior) or dominated by whitened jitter. **T2's control "tr Σ_W" is not GL-invariant**, so T2 as written violates P1 and compares χ with a feature χ cannot contain.

**Fix.**
- Restate P1 as exact up to the conditioning of Σ_W, with a stated regulariser and its measured invariance error. Set T0's tolerance from that error.
- Give the route an explicit "not readable" state, rather than the prior, when the window's rank or conditioning fails. Count it, because a still face then reaches care as "unknown".
- Replace tr Σ_W in T2 with GL-invariant low-order features (tr L₀, ‖B‖_F, the reduction's top singular values).

### 4. The agent's own stream is singular by construction, so χ_self and Ψ's training set are undefined (serious; fixable)

**Scenario.**
- **Rank.** y = Dec(x) with x ∈ ℝ¹⁶ decoded to the agent's channels (17 action units plus head, gaze and laugh: more than 16). A linear or near-linear Dec gives Σ_W of rank ≤ 16 < q.
- **Structural zeros.** The own-display mask holds whole channels of the agent's face at 0: no anger, disgust or contempt toward him (Q22), and brow lowering and lid tightening open (Q31, Q38).
- **Ψ's second training set.** D127's "innate display" (Π₀'s newborn rows with envelopes) spans a handful of templates, not a bilinear family.

**Consequence.**
- χ_self = χ(y_shadow; e) needs the pseudo-inverse of finding 3, so Ψ is trained on characters computed under a different rank regime from the full-rank human windows it is applied to. With finding 1, the noise structure that selects the reduced directions differs between the two bodies by construction.
- P3 ("Ψ(χ(y_own(z))) = z") is either vacuous (undefined) or holds on characters of a rank-deficient stream that no human window resembles.

**Fix.**
- Compute Ê on the agent's own *mode* stream x, or on a fixed full-rank sensor model of its own face: the agent's own face read back through the same tracker, which is what S4 eventually supplies.
- State which training set Ψ uses at runtime: the offline listener fit, or the innate display.

### 5. Theorem R does not hold in the live loop: the events depend on his channels, and the agent's own words now drive its display unseen by the ledger (serious)

**Scenario.** The design's e includes who-is-speaking indicators and the agent's own words. In the build core:
- the turn-taking hazard and the turn-end predictor read both people's facial action units channel by channel (R54), so they decide *when the agent speaks*, which is e's who-is-speaking indicator;
- Π̃ and H_id on his calibrated face (channel-specific) feed C_F, which drives bids, drafts and the initiative rollout (r5 "Care"; current core §2.9), and so *what the agent says*, which is e's word projection.

So e_t = h(u_{<t}) with h not GL-invariant. Permuting his channels in a live session changes when and what the agent says, which changes χ(u; e), ẑ_his and z. T0 is run on recorded data with e fixed (open loop), so it cannot see this.

**And a new path from the agent's own words to its face.**
- In the build core, the agent's Ω text reaches it only through Λ_V(own) in g and g_o and P_name (rule 12′), plus the frozen T-only L_d and q̂ (rule 14).
- Here the agent's own words are in e, so they drive its display through B(z)e and the multiplicative A_j(z)e_j x. z is F-dependent (finding 6), so this is a gain set by his face on a route driven by the agent's own words.
- The shadow holds the draft choice and T values equal in both runs (§2.13: "the shadow still does not see T routes … the draft choice R18′"). The part of his face that reaches the agent's face through the words is therefore invisible to the ledger.
- This contradicts the design's §5, item 3b ("it passes through the shadow, where his stream is neutral").

Concrete chain: his broad smile → Π̃ reads high V → C_F and the draft scorer pick the playful draft (≤ 1.6 bits) → the agent's playful words enter e → B(z)e and A_j(z) give the agent's own smile at its own words. That is a his-smile → own-smile path with no ledger check.

**Consequence.** P1 and P2 are statements about χ at fixed e, not about "every quantity downstream" in the agent. The event circularity is not second order: it is the R18′ and R54 routes, now with a new F-gained exit to the face.

**Fix.**
- Drop the agent's own words, and the who-is-speaking indicator of its own turns, from the e that drives ρ_z at runtime. Keep them only in the e given to Ê, where they are needed to read him.
- Alternatively, count the B(z)e_own and A_j(z)e_own terms as a declared route under R18′ with a per-channel sup-gain bound, since the shadow cannot see them.
- State Theorem R as open-loop.

### 6. The care destination reopens the approval route that the build core closed (serious; Principle 6, pass 7 Proposition 1(b), L5, E1)

**Scenario.**
- χ is, by definition, the operators of his face's response to the shared events, and the shared events include the agent's words. So χ, and with it N̂ = N(ẑ_his), is by construction his *reaction to what the agent just did*, renewed every 2 s.
- In the build core, the care term of J is credited only from separated reports. His face (F) is imputed at the default act in the rollout, so that his reactions to the agent's acts never move credit (r4 §2.10). This design makes N(ẑ_his) "the build core's 𝒟_p". If that is meant literally, J's care term now reads his immediate face response to the agent's act:
  - the draft scorer trained by J,
  - the initiative choice (ΔĴ through the 𝓜 rollout),
  - and any rollout that predicts the care drive

  are all scored by his predicted face response. That is pass 7's Proposition 1(b): an own-body variable (the care drive) on a path u → o, with no do(u = u⁰) in credit.
- The design's §5, item 5 says drafts are scored only by the agent's own predicted body change. But the predicted change in the care drive *is* the predicted change in N(ẑ_his), so L5 is met in letter only. This is dyadic-map-memory finding 7 again ("scoring by care at the predicted place is scoring by his predicted state").

**What gets rewarded, concretely.** The most identifiable component of χ in real conversation is how strongly and quickly his face answers the agent's utterance ends: the B and L_j entries on the agent-word and agent-speaking dimensions. That is his attention to the agent. Laughter has a distinctive event-locked burst signature, so it is the dynamics class most distinguishable from flat listening. GL invariance does not make the reading valence-blind in practice, because valence and attention have dynamic signatures. Whichever of the agent's own states N calls "satisfied", the agent is rewarded for drafts and timings that move his response class there. If that class is "animated, quickly answering", Principle 6 ("no reward for the user's smiles, attention or time") is violated through dynamics. The design names this risk itself (weak point 5) but does not close it.

**Further breaks if N̂ replaces the build core's N̂:**
- **E1.** Relief and distress events, which drive the free display, are built only from T parts (r5 E1: "N̂_F, C_F and V_F never enter an event, the free display, a phrase target or ω"). A face-derived N̂ makes them F-driven. E1 was introduced after face-borne care reached the free display at LT 0.24 and BI 0.32–0.42.
- **Rule 11′ and L3.** The echo gate g and g_o read 𝒟_p(N_L). If they now read 𝒟_p(N(ẑ_his)), the gate on the smile–laugh echo reads a 60-s statistic of his LP and CR (GL-mixed, but still a function of them). His laughing dynamics then open the echo of his laughing. That is the gain feedback that rule 11′ and L3 forbid.

**Fix.** Keep the build core's credit discipline. In every rollout and in every J-trained part, impute his face at the default act. Let N(ẑ_his) be a present care *load* only (like C_F), never a predicted outcome or a credited change. Keep g, g_o and the relief and distress events on 𝒟_p(N_L). State which N̂ is meant. With that, the reading moves only the agent's present drives and nothing learns from it, which also shrinks its role (finding 13).

### 7. The information drive rewards unpredictable reactions to the agent, and offline it measures only how atypical the person is (serious; Principle 6, pass 7 Proposition 1(a))

**Scenario.**
- 𝓘 = ‖χ(u; e) − χ̄_his‖² reads u directly. Through u_I it enters z, and if it relieves the curiosity drive I, it enters J.
- Since χ is his response to the agent's words, pass 7's derived case applies exactly: "prediction-error curiosity … keeps exactly the parts of the partner that reveal the agent's own action, … and rewards their unpredictability". The selectable acts that raise 𝓘 are those that make his reaction to the agent unusual: provocation, non sequiturs, abrupt topic changes.
- **Noisy TV.** With 60-s windows the multiplicative traces are mostly estimator noise (finding 9), so ‖PE‖² has a large floor that the agent can modulate through its own turn structure. The number and spacing of its own utterances set how many distinct event values the window holds, and so the estimator's variance.
- **Offline.** τ ≈ 3 h of contact time against conversations of a few minutes (D117 pilot: 10 pairs in 0.98 h) means χ̄_his never leaves its initial value. Throughout Seamless testing, PE_his ≈ χ − prior: 𝓘 measures how atypical the person is, not surprise about him.

**Fix.** Close 𝓘 under do(u = u⁰) in action selection (pass 7 (c)), or define it on the agent's own body prediction error, with his face as context only (pass 7, direction 1). Initialise χ̄_his from the first minutes of the session rather than from the population, and say so. State what satiates 𝓘.

### 8. z is a memory-integrated, F-driven gain on every own display, and the ledger neither scans its time scale nor measures its kind of effect (serious)

**Scenario.**
- The core idea, "a mood is a way of answering", makes z the gain-setter of the agent's own display: A₀(z), A_j(z), B(z). z integrates ẑ_his (through care and Δb) with time constants up to 6 h, and χ̄_his (through 𝓘), a 3-h, cross-session per-person memory. L3: "Nothing memory-derived may reach … any gain, including through the body or the drives". That is broken by design.
- The shadow does see the F-derived part, because ẑ_his falls to the prior there. But the ledger:
  - (a) scans lags to 300 s, while z carries his afternoon into the evening;
  - (b) measures level slopes. A transfer of *reactivity* has no level slope. His fast, strongly answering face → ẑ_his → N → Δb → z → the decay rates A₀(z) of the agent's face is a tempo and reactivity route, which breaks the build core's claim T1 ("tempo does not reach the face", §3.4) without any toward slope for the ledger to hold.

The design's statement that "the ledger therefore sees everything this route causes" (sketch-operator §5) is false on both counts.

**Q18.** This is not a channel copy, because channel identity is absent. But U_b, the care weight and u_I each act on all channels' gains at once: a whole-face expressiveness and reactivity dial driven by him at hour scale. Q18 as answered rules out copy dials, not expressiveness dials, so the design passes Q18 in letter. It must still name and bound these quantities (Q18: "name and bound every such quantity") and say how a reactivity transfer is measured.

**Fix.**
- Add a dynamics metric to the shadow audit: the difference in the agent's own fitted character (factual minus shadow) regressed on his χ, at lags to the longest Γ.
- Or cap the time constants on which ẑ_his-driven input enters z at the ledger's scan (≤ 300 s).
- Rule L3 for χ̄_his explicitly.

### 9. A 60-s window with about 10 events cannot estimate eight multiplicative 3×3 operators: the character is "how fast he settles" plus noise (serious; decides T2 and T3 in advance)

**Count.** Per output there are 3 (z̃) + 24 (e⊗z̃) + 8 (e) + 1 = 36 regressors; with 3 outputs, **108 coefficients**. They come from 600 samples that are strongly serially correlated. The 6 word dimensions take about 10 distinct values (piecewise constant per utterance), and the two who-is-speaking indicators are close to constant within a speaker phase. So the L_j are identified from about 10 segments, each giving one effective operator L₀ + Σ_j e_j^{(s)} L_j (9 numbers), for 81 unknowns.

(calc, best case: the true latent observed exactly, so no reduction error, and modest process noise) Correlation between estimated and true GL-invariant traces across 60 systems:
- tr L₀: 0.85;
- tr L_j (j ≥ 1): 0.45;
- length-2 words with an L_j: 0.43;
- length-3 words: 0.33.

With 600 s and 100 utterances: 0.92 / 0.66 / 0.64 / 0.46. So the multiplicative part of the roughly 600 features is mostly estimator noise in a 60-s window, and the noise does not cancel between bodies unless the noise models match, which finding 4 rules out.

**Consequence.** Predict T3 ("L_{j≥1} = 0 drops the gain ≥ 30 %") to fail for budget reasons, whatever faces do, and T2 to show the low invariants carrying most of the gain. A null on either would then say nothing about the mechanism.

**Fix.** Pool operators over a session: the L_j are shared, L₀ per window, with hierarchical shrinkage. Or reduce m to 2–3 event dimensions. Or estimate the multiplicative part from event-locked averages over the session. Report a power calculation for T2 and T3 before sealing them.

### 10. P4 is wrong as stated: χ lacks the invariants that mix B with the operators (fixable; changes T3's reading)

For the tuple (L₀, …, L₈, B) under z̃ ↦ Rz̃ (R ∈ O(r)), the bilinear forms b_aᵀ W(L, Lᵀ) b_b are invariant for every word W, for example Bᵀ L₀ B and Bᵀ L₀ L_j B. They are not functions of the traces of words and BᵀB. They are the controllability content that InputDSA compares. So χ is incomplete for the estimated tuple even at unlimited ℓ, beyond the stated ℓ = 3 versus 6 caveat, and Corollary 2's "most informative copy-proof reading" is false. It also inverts T3's logic: χ does not contain InputDSA's additive invariants, so "no drop at L_j = 0" would not show that the mechanism is InputDSA plus inversion.

**Fix.** Add BᵀW B for words up to the length bound, and restate P4 as completeness for the estimated tuple (citing the vector-and-matrix version of the first fundamental theorem, which also rests on the unread Procesi).

### 11. Ψ: trained on one body, tested with another, applied to a third (serious)

**Three Ψs.**
1. The amortised encoder of the offline fit, trained on human *listener* faces (§6).
2. The runtime Ψ, "retrained on the agent's own innate display" (§6, D127).
3. T1's Ψ: "trained only on listener phases of training people", which is (1), applied to *speaker* phases.

So T1 tests a population human-listener inverse, not inversion through the agent's own body. The Ψ that P3 and P5 are about, (2), is never applied to a human face in any test.

**The domain shift is large and structured.**
- In speaker phases, his face is dominated by articulation: JawDrop correlates 0.27 with his own speech, InnerBrowRaiser 0.17, LipPuckerer 0.16 (m3-pilot §1). That articulation is locked to his speaking indicator and word onsets, which are in e.
- The agent's own body has no articulation in Dec(x) (visemes are added outside), no blinks or tracker noise, isotropic Gaussian σξ, and a different rank (finding 4).
- Finding 1 makes χ's reduction depend on exactly those noise properties. The PCA basis F = 64 is fitted on own characters, so human characters are projected onto the agent's own span and the rest is discarded.
- P3 holds only on the agent's own distribution; outside it, an MLP extrapolates freely.

**T5's dimensionality check is not protected.** A participation ratio ≥ 2 of ẑ_his across humans is easily produced by an MLP on off-manifold inputs.

**Fix.**
- Run T1 with the runtime Ψ (2) as well as with (1), and report both.
- Add to T5 the participation ratio of ẑ for phase-randomised and partner-swapped streams; the human value must exceed it.
- Report the Mahalanobis distance of human χ from the own-χ training cloud.

### 12. T1 can pass without reading anything affective (serious; sharper controls)

The leaks:
1. **Articulation.** His jaw and lip movement during his own speech is locked to his who-is-speaking indicator and word onsets in e. Partner swap (another face against his events), shuffled events and phase randomisation all destroy that alignment, so the real face beats every surrogate on articulation alone. Articulation energy and rate predict his next utterance's arousal-like reader output and his turn timing.
2. **Traits, not state.** Partner swap replaces him with another person, so any stable trait (expressive style, talkativeness) that predicts his words beats it. T1 would certify a person-identity reader.
3. **Events.** The target, the population reader on his next utterance, is autocorrelated with the reader outputs of his previous utterances, which are in e. (calc) Under a null face χ carries little of the window's event statistics with the working reduction (cross-validated R² 0.05–0.09 for speaking share and utterance count). But Ψ(χ) and the comparison encoder must still be conditioned on an e-only predictor.
4. **Latency.** His latency to the next turn follows from where the window ends relative to his speaking, which is in e.
5. **Power.** "≥ 60 % of held-out speakers at p < 0.01" with a few minutes per conversation gives about 3–5 independent windows and 10–30 target utterances per speaker. Per-speaker significance at 0.01 then needs very large effects. A null would be uninformative.

**Sharper controls (each with its own sealed prediction):**
- **e-only and own-history readers.** Predict the targets from e and his own previous reader outputs alone. Report T1's gain as conditional information over these.
- **Articulation-preserving surrogate.** Replace his stream by the part of it predicted from his own word timing and speaking indicator (a T-predicted face), or by his own face from another speaker phase of the same conversation, time-aligned to its word onsets. The gain must exceed χ of that surrogate.
- **Listener-phase T1.** Read him while the *other* person speaks (his face answering the other's words, no articulation), and predict his next turn.
- **Mouth-channel ablation.** Drop JawDrop, LipStretcher, LipPuckerer, LipFunneler, LipSuck, LipPressor and ChinRaiser. The gain must survive.
- **Self-swap.** Use his own face from a different window of the same conversation with the true e, which separates state from trait. Use pooled mixed-effects tests across speakers instead of per-speaker p-values.
- **Baselines.** DSA- or InputDSA-style invariants (poles of the whitened lag-1 operator, BᵀA^kB) as an additive baseline in T3, and GL-invariant low-order features in T2 (finding 3b).

T4's "engine in the listener's seat" is the right internal-state form (L7). Its "his face held neutral" lesion falls on the singular-window fallback (finding 3), so it tests the fallback, not the reading. Use a phase-randomised face as the lesion instead.

### 13. A peripheral perception route, not the centre (serious against the brief, not a bug)

Checked against what the brief means by "at the centre":
- **What reaches the state.** ẑ_his ∈ ℝ²⁴ enters the agent only through N (a need readout of a few coordinates) and the scalar ‖PE‖². The 24-dimensional reading in the agent's own coordinates is collapsed to a few numbers before it touches anything. No structure over people or relationships beyond the single vector χ̄_his is added.
- **The state.** z evolves by z_{k+1} = Γz_k + U_bΔb + U_eē + u_I𝓘: diagonal, linear and forgetting. The richness lives in ρ_z (multiplicative event responses), which is content-dependent, but it was fitted offline to population listeners and then frozen.
- **Face, voice and Claude.** z drives the face (ρ_z) and the draft score. In the default free variant it drives no voice ("no timing route"). Claude gets "nothing new" (§5, item 5).
- **Learning by living.** Only χ̄_his and nightly refits of Ψ. The mood dynamics themselves are the Seamless listeners', not learned by living.
- **"Own body".** The "own body" through which he is read is, after §6, a population model of human listeners' action units in a fixed channel correspondence. Reading through it is reading through a population face model with a GL-invariant front end.

The author's weak point 1 is correct. On the brief's terms, this is a reading component that could sit in front of any core, as the neuromodulation sketch's own verdict says ("may be worth keeping as a component").

### 14. Undefined pieces that would become hand rules if filled by hand (fixable)

- **N: ℝ²⁴ → need** is never defined. z is fitted offline without any body, and the agent's drives are innate. A map from z to need needs paired (z, b) data from the agent's own living. Until then N(ẑ_his) does not exist (day 1), and after that it is "the drive change that would put me in his mood". Say which, and how it is learned.
- **U_b** (body drive changes → z) is not in the offline fit list (§6: "A_j(z), B(z), S, K, Dec, Γ and U_e"), and no learning rule is given. Set by hand, it would be the class-level dial of finding 8 chosen by a person, which Q29 forbids.
- **Rules (Q29).** r, W, hop, ℓ, m, F, τ ≈ 3 h and the Γ range are general constants (architecture and multi-scale traces), not behaviour rules. The fallback "Σ_W singular ⇒ prior" is numerical, not situational, but finding 3 shows it acts as one (the still face). No situation-specific rule was found.

## Argument checks

**P1 (exact GL + offset invariance): gap, holds only in a narrow sense.**
- Step by step, in exact arithmetic on a full-rank window:
  - centring is exact;
  - symmetric whitening gives Q = (PΣPᵀ)^{-1/2}PΣ^{1/2} orthogonal (correct);
  - the reduction is O-equivariant up to R ∈ O(r) only if singular value r is strictly separated from r + 1 (finding 1: the leading values are near-tied, so the subspace is ill-defined, and χ is invariant but discontinuous);
  - the ridge penalty is Frobenius on coefficients of z̃, e⊗z̃, e and 1, so it is O(r)-invariant (correct);
  - traces of words, BᵀB and singular values are O-invariant (correct).
- **It fails:**
  - on singular or ill-conditioned windows, where any regulariser breaks exactness (2.5×10⁻⁴ to 0.24 relative, calc);
  - under tracker-side quantisation (1.4×10⁻² to 0.25);
  - at the floor and ceiling, where the offset is not additive;
  - in the closed loop, where e depends on his channels (finding 5).
- p > window samples arises only when most frames are invalid (the face is lost), and then the estimator is undefined.

**P2 (copy outside the route's function class): gap.**
- Channel-identity transfer through Ê at fixed e: holds.
- Level transfer within a window: wrong at the sensor floor (finding 2A). Steps act for 30 windows, at the size of a change of person (finding 2B).
- Through e in the live loop: channel-specific information enters via R54 and R18′, and exits to the face through B(z)e_own and A_j(z) unseen by the ledger (finding 5).
- Through care, body and the gates: depends on which N̂ is meant; with the literal reading, rule 11′, L3 and E1 break (finding 6).
- Through Ψ's or Dec's channel structure: no route, since channel identity is gone before Ψ.
- Through χ̄_his: no channel route, but L3 is broken in letter and the hour-scale effects are unscanned (finding 8).
- Class-level dial: not a copy dial; it is an unscanned expressiveness and reactivity dial (finding 8).
- Principle 6: open through care and 𝓘 (findings 6, 7).

**P3 (self-consistency): gap.** Undefined on the agent's own rank-deficient stream without a pseudo-inverse (finding 4). Where defined, it holds only on the own-body distribution, and no test applies the runtime Ψ to people (finding 11).

**P4 (completeness): wrong.** It misses the BᵀWB invariants even at unlimited ℓ (finding 10), and the ℓ = 3 incompleteness for r = 3 is admitted. "Most informative copy-proof reading" is also relative to an r = 3 bilinear model whose reduction, as written, keeps noise (finding 1).

**P5 (no correspondence, no calibration): holds at runtime, with two qualifications.** The offline body fit uses a channel correspondence (human action units as the agent's channels). "A reading exists after the first window" fails for still or reserved faces (finding 3b).

**P6 (time scales from structure): holds as a listing.** But the 2-s hop with 60-s windows makes the "reading" scale a 60-s smear of every step (finding 2B). χ̄_his's hours are not testable on Seamless (finding 7). The z time constants up to 6 h are exactly what the ledger cannot scan (finding 8).

## What would have to change for a hand-off

In order of necessity:
1. A predictive or event-driven reduction, with in-window detrending (findings 1, 2).
2. The agent's own words removed from the ρ_z drive, or counted (finding 5).
3. Credit with his face imputed in every rollout and J-trained part. N(ẑ_his) as a present load only; g, g_o and E1 kept on N_L (finding 6).
4. 𝓘 closed under do(u = u⁰) (finding 7).
5. A dynamics audit in the shadow at lags up to the longest Γ (finding 8).
6. A session-pooled estimator (finding 9).
7. BᵀWB in χ (finding 10).
8. T1 run with the runtime Ψ, and the controls of finding 12 sealed with it.

Even with all of these, finding 13 stands: the candidate is a copy-proof perception component for the build core, not a new core.
