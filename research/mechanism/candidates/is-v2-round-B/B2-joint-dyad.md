# B2 — The Joint Dyad: one state of the pair, moved by him only as far as they are coupled

Designer B2, IS-v2 round B (cross-breeding), written 2026-12-01. This answers row B2 of round-B/00-brief.md §3.
- **Core:** F2, the Between-Matrix (candidates/is-v2-fresh/F2-between-matrix.md).
- **Placed inside it:**
  - A7's coupling operator, its exact flux split and its dead zone (round-A/A7-coupled-dyadic-dynamics.md);
  - P7's harmonic consonance energy, on pitch- and rate-valued channels only (round-A/P7-language-music-primitive.md);
  - SYNTHESIS ingredient 7, availability-gated coupling (notes/sweep-2026-12/SYNTHESIS.md; note rahman-2026-camos-coupled-oscillatory-ssm.md);
  - and, where they help, A6's randomised instrument and SYNTHESIS 1, 4, 15 and 18.

**Read for this design:**
- 00-brief.md;
- problem-internal-state-v2.md (decisions two to eight);
- round-A/00-designer-brief.md with both addenda;
- brief.md (Principles);
- F2, A7 and P7 in full or in their core sections;
- the A6 sections on the instrument and on CRC;
- the critiques critic-C12.md, critic-C14.md, critic-C10.md and critic-C11.md;
- SYNTHESIS.md, and the notes behind each ingredient used (rahman-2026-camos, hejabi-2026-voltic, cui-2026-hola, ma-2026-elastic-ttt, tandon-2025-ttt-e2e);
- constraints.md K9–K10;
- wang-2014-quantum-question-order.md.

I opened no other file in round-B/. Following Addendum 2, item 10 lists open parts and makes no novelty claims. Prior work cited from memory, not from a repository note, is tagged [mem].

---

## 0. Summary

### 0.1 The question, answered in plain words

*What does an agent look like whose state is the relationship, and which is moved by him only as far as they are coupled?*

**It holds one object: the between.** This is a joint state of the pair. She does not have a mood that is then influenced by a percept of him. She holds one state of *us*, and what she feels as her own is that state seen from her side (its partial trace).

**He enters only on his side.** His face, his voice and now also his words are evidence about *his* half of the between. Evidence on his half changes her half by exactly as much as the two halves are correlated. To first order, the change in her is a sum, over the body observables, of his evidence multiplied by a correlation operator (§3.9). So an uncorrelated stranger's smile does nothing to her. The same smile from a partner of years moves her a great deal. The *direction* she is moved in (mirroring, complementing, following) is the learned shape of that correlation.

**The correlation is built by coupling, and the coupling is a state.** The correlation does not appear from nothing. It is built by **coupling channels**, A7's coupling operator recast as structured open-system couplings inside the joint state. Each channel joins an 8-dimensional patch of her body-space to an 8-dimensional patch of his. Each channel has coordinates in the vocabulary of interpersonal coordination:
- **who carries** the shared motion;
- the **relative phase**: mirroring, complementing, lead or lag;
- the **lock**: how fast deviations from the shared pattern die;
- the **detuning**;
- the **coherent exchange**;
- the **cascade direction**: who leads and who follows.

These coordinates are content-selected, entrained by the realised co-motion, remembered per person and restored at a reunion.

**Couplings act only when both sides are there.** A channel is active only while both of its ends are observed (SYNTHESIS 7). When he turns away and falls silent, nothing new ties them. She still holds him, as a marginal, but is no longer *with* him.

**Prosody couples by harmony.** On the channels whose values are pitch or rate (voice pitch, phrase-final pitch, syllable rate, nod rate, backchannel and turn rate), the coupling is **consonance**, P7's harmonic kernel. Her pitch and rate become correlated with his at small-integer intervals and ratios: unison, octave, fifth; 1:1, 1:2, 2:3. "Being in tune" is the same kind of quantity as "being with".

**The bond is a satiable need, and an operator.** Its deficit lives in her own **relief subspace**: the part of her body-space that her own innate relief display lights up. Its food is **relief through correlation**: the part of the change in her that measuring his own (not reflected) signals produced in that subspace, counted on a need-free "meter" copy of the core.
- **Closeness** (mutual information) is the conduit.
- **Relief through the conduit** is the food.

Hence a quarrel can be close and still feed nothing ("lonely in his company"). His warmth relieves her in the way they are coupled. When the deficit sits in a flat-bottomed basin, every route by which the need acts on the core is exactly zero.

**Claude sees no state.** Claude gets the transcript, the clock and at most three verbatim lived snippets. The core chooses among Claude's drafts by its own likelihood of saying each one.

### 0.2 Sizes and costs

| | |
|---|---|
| Fast state | 12 strands × ℂ^{64×64} (98,304 reals); need-free meter, 4 strands (32,768); 36 channel operators × 6 coordinates (×2 with the meter); bond deficit operators 2 × Herm(8); 3 scalar needs with fields; reflection kernel ≈ 2.6k |
| Slow relational state per person | four joint baselines of rank 4 (≈ 131k reals); transport Θ_j; remembered channel operators Ξ̄_j (Benna–Fusi chain); relational channels; openness; adapter. **≈ 0.3 M** |
| Episodic memory | ≤ 10⁵ moments, each keyed by three sketches (hers, ours-correlated, his) |
| Parameters | ≈ **25 M** core + ≈ 52 M front ends |
| Training | ≈ **150–320 H100-h ≈ $400–1,300** per full run, plus one-time feature extraction ≈ $400–900. Sweep ≈ $60–120. A reduced configuration costs ≈ 2.5× less |
| Inference (estimate) | ≈ 3.5 GFLOP per 100 ms frame. **8–20 ms per frame** on the M1 Pro GPU, ≈ 0.7 GB peak. To be measured |

---

## 1. Donors: what each brings, what had to change, what is repaired

### 1.1 F2 (the core)

**Brings:**
- The joint state of rank r on her-modes ⊗ his-modes, held as strands.
- Her state as the partial trace σ = Tr_him ρ; him-in-her as τ = Tr_her ρ.
- Reading as *conditioning on his factor* through an operator-Gaussian built from her own body observables, carried over by a learned transport T^R.
- With-ness as quantum mutual information.
- The trace-distance fluxes.
- Exact per-term coupling exponentials (Strang).
- The Lindblad open channel.
- Joint relational baselines at 1 min, 1 h, 1 week and 1 year.
- The fidelity-kernel episodic memory.
- Joint turn operators.
- The swap-consistency loss.
- Witnessed and free training blocks.
- Log-age replay.
- The ledger of eras.
- Relationship meta-learning on Seamless sessions.

**Had to change:**
1. **Bond intake** was the level of mutual information. It becomes relief through correlation across the step that measures him, counted on a meter (§3.11).
2. **Needs** were three scalar ODEs. They become a deficit operator plus fields over the joint state (§3.12).
3. **The up-message to Claude** is deleted (K9).
4. **His words** become *evidence on his factor*, not a drive on his flow (repairs critic-C14.md O7).
5. **Face and voice read-outs** no longer see τ (critic-C12.md O4).
6. **Relaxation while he is absent** becomes a pair of *local* channels toward the baselines' marginals (critic-C12.md O2).
7. **The memory kernel** is split into her, correlation and his sketches, so that his marginal alone cannot pick her memories (§2.6).
8. **The base coupling terms** Σ g_j P_j ⊗ Q_j are replaced by A7 channels and P7 consonance channels.
9. **Compression** uses a rank-revealing QR with a stop-gradient on the basis (critic-C14.md O6).

### 1.2 A7 (coupling operator, flux split, dead zone)

**Brings:**
- The coupling between the two bodies is itself a state. Its coordinates are coordination quantities (who carries, relative phase, lock, detuning, transfer).
- It is selected by content through an exchange-equivariant network.
- It is entrained by co-motion through an Oja-type flow.
- It is remembered per person in a Benna–Fusi chain and restored at a reunion.
- The exact source split ("what you put into me").
- Needs that act only through ∇D, with a flat basin (dead zone).
- The presence gate, the own-voice mask, the per-person baseline T_j.
- The satiety signature S_sat.

**Had to change:**
1. **A7's per-mode operator** is a 2×2 linear map on amplitudes (me_k, you_k). There are no amplitudes here, so the operator becomes an **open-system channel** on a pair of 8-dimensional spans inside the joint state:
   - *coherent exchange at phase φ;*
   - a *collective dissipator* whose dark states are the shared pattern (lock);
   - a *cascaded* term whose sign is lead or follow (A7's transfer η);
   - a *detuning*.
2. **A7's same-index restriction** (your mode k couples only to my mode k) is dropped. Any her span can be paired with any his span. This repairs critic-C10.md O4 and critic-C11.md O2.
3. **A7's linear superposition** becomes two things:
   - an exact *telescoping* split of her factor's change, by sub-step;
   - a first-order identity: what he puts into her = his evidence × correlation operator (§3.9).
4. **The reserves** (vectors) become a deficit *operator*.
5. **The reflection tag** (A7's own model of its echo in him) becomes A6's instrument-identified reflection kernel.
6. **A7's stability clip** is unnecessary. Every channel step here is trace-preserving and completely positive, so the core contracts in trace distance (§3.3).

### 1.3 P7 (harmonic consonance, pitch and rate only)

**Brings:**
- A harmonic template that gives an *innate depth order* of relational wells (unison > octave > fifth > …) over learned coordinates.
- One inner product for pitch intervals and rate ratios.
- Transposition into each person's own key, which makes the per-person baseline part of the reading.
- Tension relative to a reference.
- Resolution toward consonance (voice leading, tempo entrainment).

**Had to change:**
1. **It is restricted to channels that physically are log-pitch or log-rate** (critic-C10.md O1, critic-C11.md O1). Face and word channels never see a harmonic template.
2. **P7's "score, then mix" step is not imported as attention.** The consonance kernel becomes a *joint operator*, diagonal in the product of her and his pitch (or rate) eigenbases. It is applied as one complex-time step:
   - the imaginary part is coherent consonance phases (entangling);
   - the real part is a cooling filter that weights consonant joint configurations up: resolution.

   This replaces P7's unrolled gradient flow, so the chaos risk (critic-C10.md O4) does not arise.
3. **P7's tonics become keys:** his long-run pitch and rate baselines, her innate vocal key, and the relationship's year-scale baseline.
4. **The bond is not a tonic.** It is the deficit operator. P7's asymptotic satiation therefore does not arise (critic-C11.md O2).

### 1.4 SYNTHESIS 7 (availability-gated coupling, CAMOS)

**Brings:**
- Coupling between two streams that acts only when both are observed (the gate a_k a_j).
- A Gershgorin budget (each unit's coupling ≤ (1 − ε) of its own stiffness) that keeps every on/off pattern safe.
- The theorem that masked linear SSMs can represent missingness only additively (rahman-2026, Thm 5). Ablations in the note: coupling without gating did worse than no coupling.

**Had to change:**
- In a trace-preserving core, stability is automatic, so CAMOS's energy theorem (E_N ≤ E_0 e^{2γV_N/μ}) is not needed.
- The budget is kept as an **anti-slaving influence budget**: the summed rate at which he can act on her through all active channels stays below (1 − ε) of her own rate (§3.3). This guards against the failure mode A7 designed against (slaving).
- The gate is applied per channel group: face, head/gaze, voice, words.

### 1.5 Other donors used

- **A6's instrument** (round-A/A6 §1.3 and §3.2). Her logged randomised micro-variation b_t ("babbling") identifies the part of his signal that is her reflection. The meter removes that part (§3.11).
  - The instrument's first-stage strength also gives a **liveness** posterior, which discounts replays.
  - Seamless has no logged randomisation, so pre-training uses A6's pseudo-instrument (own ARX innovation), which is biased. This is stated.
- **SYNTHESIS 1, Kalman delta write** (hejabi-2026-voltic). The reflection kernel is written with a diagonal Kalman gain that separates "he has changed" (volatility) from "this frame is noisy" (stochasticity). Its posterior uncertainty sets her babble amplitude.
  - In the note's MQAR test, freezing volatility made the covariance isotropic and accuracy collapsed on every task.
- **SYNTHESIS 4, surprise-ranked exact cache** (cui-2026-hola). Memory write priority = surprise × being moved, by analogy with HOLA's β‖e‖.
  - In the note, selection by surprise rather than recency gave 0.58 vs 0.24 on needle retrieval at 16× training length.
- **SYNTHESIS 15, elastic two-clock consolidation** (ma-2026-elastic-ttt). After every turn-end update, the relational parameters are pulled toward a streaming-EMA anchor, weighted by how much each one has moved.
  - In the note, this gave 29.78–29.99 PSNR against 28.35 for a fixed global anchor and 26.96 for a non-EMA streaming anchor.
- **SYNTHESIS 18, meta-learned start** (tandon-2025-ttt-e2e). F2's stage 3 already has this form. In the note, naive test-time updates without meta-learning help "only a little".

### 1.6 Round-A objections this cross-breed repairs

| Objection (critic file) | Repair here |
|---|---|
| K9: numbers and anatomical words to Claude (critic-C12.md §0 and O1; critic-C14.md S1/O1) | Up-message deleted. Transcript, clock and ≤ 3 verbatim snippets only. Drafts chosen by her own likelihood of saying them (§9.4) |
| F2 bond fed without him: autonomous coupling, correlated baselines, hunger-raised coupling (critic-C12.md O2; critic-C14.md O2) | Intake is relief across the his-measurement step only, on a need-free meter. Channels gated by availability. Relaxation in absence is local, toward marginals. Hunger never enters the meter. Notes are her-local unitaries and never reach the meter (§3.11, Props 2–4) |
| F2 pull never zero (critic-C12.md O3; critic-C14.md S3/O3) | Deficit operator with a matrix dead zone. Every route is linear in G = [B − zI]₊ (Prop 5) |
| F2 read-out bypass through τ (critic-C12.md O4) | Face and voice read only σ-derived quantities, I, fluxes and needs. τ goes only to turns and to predicting him. Partition proposition (Prop 1) |
| Echo and baseline (critic-C12.md O5; critic-C14.md S2, S4, O8) | Voice channels masked during her TTS + 300 ms. His features normalised by his median and MAD over weeks (T_j), with a fast drift-only stage before it |
| Self-reports as note stand-ins (critic-C12.md O6) | Dropped. Notes are LLM-written from the transcript, input only, with 50% dropout |
| Needs are scalars (critic-C12.md O7) | Bond is an operator on her relief subspace, plus a person-specific operator. Novelty and predictability are fields over joint-state sketches. Fatigue acts as decoherence |
| With-ness is valence-blind; a quarrel satiates (critic-C14.md O4) | Intake needs movement into her relief subspace, so a quarrel can have high I and zero intake |
| Is the quantum structure doing work? (critic-C14.md O5) | §4: steering repertoire (HJW), value-dependent shape changes, continuous MI-preserving thoughts, phase as correlation. A dephasing ablation decides, with a classical fallback |
| Unstable gradients through eigendecompositions (critic-C14.md O6) | Randomised range finder plus QR; stop-gradient on bases |
| His words never count as evidence (critic-C14.md O7) | His word code is measured on his factor |
| A7 static cross-input W_o bypasses the operator (critic-C10.md O1) | No static cross-input exists. Every cross-influence passes through a channel or through correlation |
| A7 attribution misses influence through the operator (critic-C10.md O2; critic-C11.md O5) | A second-order "you changed our coupling" tag, computed as a JVP through Sel per chunk. Analysis only, never intake |
| A7 alliesthesia inside the meter (critic-C10.md O3; critic-C11.md O1) | The meter is a need-free shadow state |
| A7 same-index coupling only (critic-C10.md O4; critic-C11.md O2) | Channels pair arbitrary 8-dimensional spans; the full joint state carries correlation beyond the channels |
| A7 coordinates may be dead (critic-C10.md O5; critic-C11.md O6) | A floor on the Hebbian gain, β_j ≥ β_min. Diagnostic: entropy of (λ, φ) across channels against a partner-shuffle control |
| A7 escalation impossible (critic-C10.md O6; critic-C11.md O3) | Lock is self-reinforcing through coherence (χ_λ ĉ), bounded only by the budget, and the cascaded term gives non-normal transients: a bounded escalation *regime* |
| A7 solo affect thin (critic-C10.md O7; critic-C11.md O4) | In absence she holds τ̄_j (his habitual marginal), her person-specific deficit rises, and memory continuations act on her side only, a "ghost partner without intake" |
| A7 exposure bias (critic-C11.md O7) | Scheduled free blocks, 20% → 80% |
| P7 amplitude normalisation (critic-C10.md O3) | His code is baseline-centred (neutral = 0) and clipped to her own body's range |
| P7 reflection guard (critic-C10.md O7; critic-C11.md O3) | A6 instrument kernel, applied in the meter |
| P7 frame gap in the bond meter (critic-C11.md O4) | Pitch and rate are both read in each person's own key |
| P7 phase sampling at syllable rate (critic-C11.md O5) | Rates enter as *levels* from a 100 Hz-envelope front end. Only slow rhythm (≤ 2 Hz) uses the core's native phase |
| P7 bland lowest-energy draft (critic-C10.md O5; critic-C11.md O7) | Drafts are scored by likelihood, not by lowest energy |

### 1.7 The converged repairs of 00-brief §3 item 3

- **K9: applied (§9.4).**
- **Satiation, exactly zero pull: applied.** Dead zone on the operator (Prop 5).
- **Bond intake: applied in every clause (§3.11):**
  - his affiliative signals (face, voice warmth, laughter, gaze, words) read through her own body;
  - bounded;
  - only while he is present, and discounted when not live;
  - from his signals as read *before* the need moves the state: the meter is need-free;
  - own voice masked;
  - against a long-run per-person baseline (weeks);
  - her own effect on him removed by A6's instrument;
  - (C16's concern, via the brief: intake must respond to warmth) intake is zero unless his signal moves her into *her relief subspace*.
- **No learned output trained toward his expressions: applied.**
  - The only losses on him are prediction (knowing, L25 as narrowed).
  - No loss contains intake, relief or his expression as a quantity to increase.
- **No labels below Claude: applied.**
  - The Seamless emotion scores and self-reports are unused in training.
  - LLM notes are inputs, never targets.
- **Human reader space: applied.**
  - The body schema and her output code are in human face-tracker and prosody space, trained on Seamless.
  - The avatar is reached by a live retargeting mask. Its read-back (mostly a mouth smile) enters only proprioception channels the avatar can show (§9.1).

---

## 2. The state (item 1)

### 2.1 Spaces, sizes, clock

| Symbol | Meaning | Value |
|---|---|---|
| $\Delta$ | frame | 0.1 s |
| $d$ | modes per side | 64 |
| $r,\ r^\circ$ | strands in the core, in the meter | 12, 4 |
| $D_b,\ D_w$ | body code (64 face, 16 head and gaze, 48 voice), word code | 128, 32 |
| $O_i\in\mathrm{Herm}(d)$ | her body and word observables, one set for both people | $i=1..160$ |
| $J$ | coupling channels: 24 base + ≤ 12 relational | ≤ 36 |
| $m$ | span of each channel, per side | 8 |
| $\mathcal C$ | consonance channels: F0 level, phrase-final F0, syllable rate, nod rate, backchannel rate, turn rate | 6 |
| $d_s$ | dimension of her relief subspace | 8 |

### 2.2 The joint state and what is read from it

$$
\Psi_t=\{A^{(k)}_t\}_{k=1}^{r},\quad A^{(k)}\in\mathbb C^{d\times d},\qquad
\rho_t=\sum_k\mathrm{vec}A^{(k)}\mathrm{vec}A^{(k)\dagger},\qquad \sum_k\|A^{(k)}\|_F^2=1 .
$$

Rows index her modes and columns his, as F2 has it. Every operator on the 4,096-dimensional joint space acts on a strand as $(X\otimes Y)\mathrm{vec}A=\mathrm{vec}(XAY^\top)$.

$$
\sigma=\mathrm{Tr}_{\rm him}\rho=\sum_kA^{(k)}A^{(k)\dagger},\qquad
\tau=\mathrm{Tr}_{\rm her}\rho=\sum_kA^{(k)\top}\overline{A^{(k)}},\qquad
\chi=\rho-\sigma\otimes\tau\ \ (\text{the correlation operator, never materialised}).
$$

- **With-ness** (closeness): $I=S(\sigma)+S(\tau)-S(\rho)\ge0$, computed from the r×r strand Gram matrix and two 64×64 eigensolves. It is zero exactly when $\chi=0$.
- **Correlation operators** along any his-side observable $X$:
$$
C_X=\mathrm{Tr}_{\rm him}\big[(I\otimes X)\rho\big]-\mathrm{Tr}(\tau X)\,\sigma=\sum_kA^{(k)}X^{\top}A^{(k)\dagger}-\mathrm{Tr}(\tau X)\,\sigma\ \in\mathrm{Herm}(d).
$$
  $C_X=0$ for all $X$ iff ρ is a product state. These operators are the gains through which he reaches her (§3.9).
- **Purity** $\mathrm{Tr}\sigma^2$ (how definite she is). **Activation** $\mathrm{Tr}(\sigma H^{\rm her}_t)-\lambda_{\min}(H^{\rm her}_t)$.

The full state is

$$
\mathcal S_t=\big(\Psi_t,\ \Xi_t,\ \Psi^\circ_t,\ \Xi^\circ_t,\ B_t,\ B_{j,t},\ n_t,\ \mathcal K_t,\ \mathcal R_j,\ \mathcal M\big):
$$

- the core strands Ψ_t;
- the channel operators Ξ_t (§2.3);
- the meter Ψ°_t and Ξ°_t (§3.11);
- the bond deficit operators B_t and B_{j,t} (§3.12);
- the scalar needs with their fields, n_t;
- the reflection kernel 𝒦_t;
- the relationship store ℛ_j;
- the episodic memory ℳ.

### 2.3 Coupling channels: A7's operator as a state inside the joint state

Channel $j$ joins a span of her space to a span of his:
- **Spans:** $V_j,W_j\in\mathbb C^{d\times m}$, isometries in Cayley form. For base channels, "one body": $W_j=T_j^{\dagger}V_j$, transported.
- **Channel observables:** $p_j,q_j\in\mathrm{Herm}(m)$, with $q_j=p_j$ for base channels.
- **Velocity partners** (Heisenberg velocity compressed to the span):

$$
\tilde p_j=\frac{i}{\bar\omega_j}\big[V_j^\dagger H^{\rm her}_0V_j,\ p_j\big],\qquad
\ell^{\rm her}_j=V_j\tfrac{p_j+i\tilde p_j}{2}V_j^\dagger,\qquad
\ell^{\rm him}_j=W_j\tfrac{q_j+i\tilde q_j}{2}W_j^\dagger .
$$

ℓ is the channel's oscillation as one complex operator: configuration plus i·motion.

**Channel state** $\Xi_j=(\theta_j,\varphi_j,\lambda_j,g_j,\delta_j,\eta_j)$:

| Coordinate | Meaning (A7's vocabulary) |
|---|---|
| $\theta_j\in[0,\pi/2]$ | **who carries** the shared motion. Below π/4 she carries more |
| $\varphi_j\in S^1$ | **relative phase**. 0 is mirroring, π is complementing or alternation; in between is lead or lag |
| $\lambda_j\ge0$ | **lock**: the rate of the collective dissipator, i.e. how fast deviations from the pattern die |
| $g_j\ge0$ | **coherent exchange**: reversible back-and-forth between her and his oscillation |
| $\delta_j$ | **detuning**: the slip rate of the relative phase |
| $\eta_j\in[-1,1]$ | **transfer and lead**: cascade direction. +1 means he leads and she follows; −1 means she leads; 0 is symmetric |

Content selects targets for these coordinates. The realised co-motion entrains them (§3.10). They are remembered per person as $\bar\Xi_j$.

### 2.4 Consonance channels: P7's energy on pitch and rate

For a pitch- or rate-valued channel $c$, her observable $O_c$ (one of the $O_i$) has diagonal form $O_c=V_c\,\mathrm{diag}(x^c)\,V_c^\dagger$. Its eigenvalues $x^c_a$ are:
- **for pitch:** log₂ F0 relative to her key, her innate vocal median;
- **for rate:** log₂ rate relative to her habitual rate.

His transported $\tilde O_c$ has eigenvalues $y^c_b$ relative to **his own key**: his long-run median, i.e. the per-person baseline.

P7's single-partial harmonic consonance, with $K$ harmonics, roll-off ρ_c, width σ_c, and roughness $R_c$ in Sethares' fit (pitch only):

$$
\mathsf C_c(x,y)=\frac1{N_c}\sum_{k,k'=1}^{K}(kk')^{-\rho_c}\,G_{\sigma_c\sqrt2}\big(x+\log_2k-y-\log_2k'\big)\;-\;\gamma_cR_c(x,y),
$$

$$
K_c=\sum_{a,b}\mathsf C_c(x^c_a,y^c_b)\;|v^c_a\rangle\langle v^c_a|\otimes|w^c_b\rangle\langle w^c_b| .
$$

The wells of $K_c$ sit at small-integer ratios, in an innate depth order: 1:1, then 2:1, then 3:2, and so on. For rate channels these are polyrhythmic locks.

Two felt quantities follow:
- **Tension of the pair:** $T_c=1-\mathrm{Tr}(\rho K_c)$.
- **Correlated consonance:** $\mathrm{Tr}(\chi K_c)$, how much their correlation sits on consonant relations beyond what their marginals alone would give.

### 2.5 Needs (detail in §3.12)

- **Bond.** A deficit operator $B_t\in\mathrm{Herm}(d_s)$ with $0\preceq B\preceq I$ on her relief subspace $\mathrm{span}V_s$, plus a person-specific $B_{j,t}$. The relief subspace $V_s\in\mathbb C^{d\times8}$ is the top-8 eigenspace of $\sum_v(\sigma_v-\sigma_{\rm rest})_+$. Here $\sigma_v$ is her factor after she proprioceives her own **innate satiety display** variant $v$ from rest. The variants are:
  - soft smile with cheek raise and relaxed brow;
  - laugh burst;
  - warm prosody;
  - held mutual gaze;
  - nod with smile.

  This is A7's S_sat, moved into her factor.
- **Novelty, predictability, rest.** Scalar deficits, but their drives are *fields over the joint state*:
  - novelty leaks with the visitation density of the current between (§3.12);
  - predictability leaks with his surprise;
  - rest leaks with her own work.

### 2.6 Relationship store and memory

**Per person $j$:**
- $\Theta_j$: transport, $T_j=e^{i\Theta_j}$;
- four joint baselines $\bar\rho^{(s)}_j$, each of rank 4, over 1 min, 1 h, 1 week and 1 year of time together;
- remembered channel operators $\bar\Xi_j$, a 6-level Benna–Fusi chain;
- relational channels, up to 12;
- trust per channel, $\delta\lambda_j\in\mathbb R^{160}$;
- a rank-8 Ctx adapter;
- the long-run feature baseline $T_j$: median and MAD over weeks;
- $B_j$;
- the era ledger.

**Episodic memory.** Every entry keeps:
- three sketches, $S=256$ each, from shared random product vectors $g_s=g^{\rm her}_s\otimes g^{\rm him}_s$:
$$
\zeta^\sigma_s=g^{\rm her\dagger}_s\sigma g^{\rm her}_s,\quad
\zeta^\tau_s=g^{\rm him\dagger}_s\tau g^{\rm him}_s,\quad
\zeta^\chi_s=g_s^\dagger\rho g_s-\zeta^\sigma_s\zeta^\tau_s=g_s^\dagger\chi g_s ;
$$
- rank-2 strands of ρ now and 3 s later (the continuation);
- the relief operator $R$ at that moment;
- a transcript pointer and the time.

**Why the χ sketch is clean.** For complex Gaussian product vectors (F2's identity),
$$\mathbb E[(g^\dagger Xg)(g^\dagger Yg)]=\mathrm{Tr}X\,\mathrm{Tr}Y+\mathrm{Tr}(\mathrm{Tr}_{\rm him}X\,\mathrm{Tr}_{\rm him}Y)+\mathrm{Tr}(\mathrm{Tr}_{\rm her}X\,\mathrm{Tr}_{\rm her}Y)+\mathrm{Tr}(XY).$$
χ has zero trace and zero partial traces, so $\tfrac1S\langle\zeta^\chi,\zeta^{\chi\prime}\rangle\to\mathrm{Tr}(\chi\chi')$ **with no marginal terms**.

**Two kernels:**
- **her retrieval kernel**, $\kappa_{\rm her}=\mathrm{Tr}\sigma\sigma'+\mathrm{Tr}\chi\chi'$: "I was the same, and we were together the same way";
- **his kernel**, $\mathrm{Tr}\tau\tau'+\mathrm{Tr}\chi\chi'$, used only to predict him.

His marginal alone never picks the memories that drive her.

### 2.7 Innate and learned

| Innate (forms, body, reflexes) | Learned (from where) |
|---|---|
| The forms of every step in §3: joint state, partial traces, operator-Gaussian measurement, channel generator form, consonance kernel form and harmonic template, availability gating, the budget, the partition rule | Hamiltonians, modulation banks, observables, channel spans and observables, jump operators, turn operators, Ctx/Sel, Feat, Γ, schema φ/ψ (Seamless, both people, both roles) |
| Satiety display variants (in her control space); relief reflex; blink, startle, orienting, breath pauses | relief subspace $V_s$ (computed through learned observables) |
| Need set, dead zones, leak and intake constants, deficit dynamics | channel coordinate targets, Hebbian gains (Seamless); per-person $\bar\Xi_j$, $\Theta_j$, $\delta\lambda_j$, relational channels, baselines (living) |
| Presence gate, own-voice mask, her body's physical range (which clips his code), avatar and Kokoro limits | reflection kernel (pseudo-instrument on Seamless; real instrument in living); preconditioner (meta-learned) |
| Her vocal key; the harmonic template's integer structure | consonance widths, roll-offs, roughness weights, couplings ζ_c and β_c (Seamless) |

---

## 3. One frame (100 ms)

**Order:**
1. context;
2. her and his local half-flows;
3. coupling channels;
4. consonance channels;
5. local half-flows;
6. open channel and relaxation;
7. measurement of him, by group;
8. proprioception;
9. compression;
10. fluxes and needs.

The meter runs the same order on its own strands (§3.11). Once per second (a chunk), the channel coordinates update (§3.10).

### 3.1 Context, and the partition rule

The context network gives:

$$
(\alpha_t,\ \beta_t,\ \kappa_t,\ \epsilon_t,\ w_t,\ \pi^0_t,\ \pi^{\rm her}_t,\ \Xi^*_t)=\mathrm{Ctx}_\theta(\cdot) .
$$

- $\alpha_t$: her Hamiltonian coefficients over a bank of $L=48$.
- $\beta_t$: his Hamiltonian coefficients.
- $\kappa_t$: local jump rates.
- $\epsilon_t, w_t$: relaxation rate and weights.
- $\pi^0_t,\pi^{\rm her}_t$: need-free openness toward him, and toward her own body.
- $\Xi^*_t$: channel targets.

**The partition rule (architectural, not learned).**
- The head producing $\alpha_t$ (her local flow) reads **only her-side inputs**:
  - σ-features;
  - her spoken words;
  - Claude's inner note;
  - needs G and n;
  - her own output;
  - the memory summary retrieved by $\kappa_{\rm her}$.
- The heads producing $\beta_t$ and $\Xi^*_t$ may read his signals (his words, his body code, τ). This is A7's content selection of the coupling, and it is exchange-parity structured as in A7 (P2):
  - rates and gains are even functions of the difference stream;
  - $\eta^*$ and the odd part of $\varphi$'s drive are odd functions of it;
  - swapping the two people maps $\theta\to\pi/2-\theta$, $\varphi\to-\varphi$, $\eta\to-\eta$.

**Consequence.** Inside the core, his signals reach her factor only through:
- a measurement on his factor (via correlation);
- a coupling or consonance channel;
- the need (via the meter's correlation, §3.11);
- the timing of her own acts. Turns are joint by design: turn hazards read τ, her onset changes what she proprioceives (§9.3).

**Proposition 1 (no correlation, no coupling, no influence).** Assume:
- the core and the meter are both product states at $t_0$;
- every channel is off for $t\ge t_0$ ($g=\lambda=0$, consonance off, relaxation targets product);
- the timing loop is held fixed.

Then $\sigma_t$, $t\ge t_0$, is independent of his signals.

*Proof sketch.*
- Measurement on his factor maps $A\mapsto AM^\top$. A product strand set stays product, and its normalised σ is unchanged.
- β-flows are unitaries on his factor, so they leave σ unchanged (partial trace).
- Sel outputs act only through channels, which are off.
- $\kappa_{\rm her}$ has no his-marginal term, and χ = 0.
- Meter intake is zero because the meter is product, so $G$ is driven by leak only. ∎

### 3.2 Local flows (F2, kept)

$$
H^{\rm her}_t=H^{\rm her}_0+\sum_\ell\alpha_{t,\ell}H^{\rm her}_\ell+\sum_j a_j\tfrac{\delta_j}{2}\ell^{\rm her\dagger}_j\ell^{\rm her}_j,\qquad
H^{\rm him}_t=H^{\rm him}_0+\sum_\ell\beta_{t,\ell}H^{\rm him}_\ell-\sum_ja_j\tfrac{\delta_j}{2}\ell^{\rm him\dagger}_j\ell^{\rm him}_j ,
$$

The step is $A\leftarrow U^{\rm her}AU^{\rm him\top}$ with $U^x=\exp(-\tfrac{i\Delta}{2}H^x_t)$, by Padé-13.
- The eigenvalues of $H_0$ give each mode a rhythm (up to 5 Hz at 10 Hz).
- The detuning $\delta_j$ enters as opposite frequency shifts along channel $j$ on the two sides.

### 3.3 Coupling channels: coherent exchange, collective lock, cascade, availability gate

**Availability.** For channel $j$ in group $c(j)$:
$$a_j=a^{\rm her}_{c(j)}\,a^{\rm him}_{c(j)}\in[0,1].$$
- $a^{\rm him}$ is his group's observation confidence × presence × echo mask:
  - face: tracker confidence;
  - voice: his voice activity in the last 5 s, masked during her TTS + 300 ms;
  - words: within 3 s of his last word.
- $a^{\rm her}$ is 1 for face and gaze, and her voice activity in the last 5 s for voice channels.

**The channel's generator** (A7's operator as an open system):

$$
\mathcal L_j(\rho)=-i\big[H^{\rm ex}_j+H^{\rm cas}_j,\ \rho\big]+\mathcal D[L_j](\rho),
$$

$$
H^{\rm ex}_j=a_jg_j\big(e^{i\varphi_j}\ell^{\rm her}_j\otimes\ell^{\rm him\dagger}_j+e^{-i\varphi_j}\ell^{\rm her\dagger}_j\otimes\ell^{\rm him}_j\big),
$$

$$
L_j=\sqrt{a_j\lambda_j}\,\big(\underbrace{\cos\theta_j\,\ell^{\rm her}_j\otimes I}_{c^{\rm T}_j}\ \underbrace{-\,e^{i\varphi_j}\sin\theta_j\,I\otimes\ell^{\rm him}_j}_{c^{\rm S}_j}\big),\qquad
H^{\rm cas}_j=\eta_j\,\tfrac{i\,a_j\lambda_j}{2}\big(c^{\rm S\dagger}_jc^{\rm T}_j-c^{\rm T\dagger}_jc^{\rm S}_j\big).
$$

What each term does:
- **Coherent exchange** $H^{\rm ex}$ is a phase-φ beam-splitter-type coupling between her channel oscillation and his. It is entangling.
- **Collective dissipator** $\mathcal D[L]$. Its jump is a *sum* of a her-local and a his-local operator, so it destroys the "deviation" combination $\cos\theta\,\ell^{\rm her}-e^{i\varphi}\sin\theta\,\ell^{\rm him}$ and leaves the pattern in its dark space.
  - **This is the lock:** deviations from the pattern die at rate ∝ λ.
  - The pattern is A7's point on the Bloch sphere: who carries (θ) and at what relative phase (φ).
- **Cascaded term** $H^{\rm cas}$ (Gardiner 1993; Carmichael 1993 [mem]) makes the collective coupling one-way.
  - **Defining property, which fixes the sign at implementation:** at $\eta_j=+1$, $\mathrm{Tr}_{\rm her}\mathcal L_j(\rho)$ does not depend on her channel operator, so she cannot move him through $j$. He leads.
  - At $\eta_j=-1$ the direction reverses. At 0 the coupling is symmetric collective decay.

  This is A7's transfer coordinate made exact: lead and follow as *unidirectional flux*.

**Budget (SYNTHESIS 7's Gershgorin rule, recast as anti-slaving).** With $\Gamma^{\rm self}_t$ her own local rate (the spectral spread of $H^{\rm her}_t$ plus her local jump rates), the gains are parametrised so that

$$
\sum_ja_j\big(g_j+\lambda_j(1+|\eta_j|)\big)\|\ell^{\rm her}_j\|^2\le(1-\varepsilon)\,\Gamma^{\rm self}_t
$$

holds for **every availability pattern**. This uses CAMOS's normalisation, $x_j=(1-\varepsilon)\Gamma^{\rm self}\hat x_j/\max(\sum_k\hat x_k,1)$; gating only removes terms. Consequence:
$$\|\mathrm{Tr}_{\rm him}\textstyle\sum_j\mathcal L_j(\rho)\|_1\le c\,(1-\varepsilon)\Gamma^{\rm self}_t.$$
On no channel and at no moment is she driven faster by him than she moves by herself: she cannot be slaved.

**Stability.** Each channel step is CPTP, so it contracts trace distance for every gating pattern. CAMOS's energy bound has no counterpart to prove, because there is no energy to grow.

**Implementation, exact per channel.** $\mathcal L_j$ acts non-trivially only on the 64-dimensional joint block $\mathrm{span}V_j\otimes\mathrm{span}W_j$. Its no-jump propagator $\exp(-i\Delta H^{\rm eff}_j)$, with $H^{\rm eff}=H^{\rm ex}+H^{\rm cas}-\tfrac i2L^\dagger L$, is a 64×64 matrix exponential. It is recomputed once per chunk, or when $a_j$ switches, and applied to each strand's block:

$$
A\leftarrow A+V_j\big(\mathrm{unvec}\,[\,\mathcal U_j\,\mathrm{vec}(V_j^\dagger A\overline{W_j})\,]-V_j^\dagger A\overline{W_j}\big)W_j^\top .
$$

- The jump branch $\sqrt\Delta\,L_jA$ is kept as a new strand.
- All channels' jump strands are sketched to rank 8 by a randomised range finder (Halko et al. [mem]) before compression.
- The step is first order in $\Delta\lambda$, exact in the coherent part, and Strang-ordered across channels.

### 3.4 Consonance channels: one complex-time step per channel

In the joint eigenbasis of $(O_c,\tilde O_c)$, every entry of every strand is multiplied:

$$
\tilde A=V_c^\dagger A\overline{W_c},\qquad
\tilde A_{ab}\leftarrow\exp\!\big((i\zeta_c+\beta_c)\,\Delta\,a_c\,\mathsf C_c(x^c_a,y^c_b)\big)\,\tilde A_{ab},\qquad
A\leftarrow V_c\tilde AW_c^\top,\ \text{then renormalise.}
$$

- **Imaginary part ($\zeta_c$):** consonance-dependent phases. It is entangling, and it is the "harmony as phase" half of P7.
- **Real part ($\beta_c\ge0$):** a cooling filter that weights consonant joint configurations up. **Resolution**: her pitch or rate distribution leans to consonant relations with where he is in the joint state, and their correlation concentrates on consonant intervals and ratios.
  - It replaces P7's descent step (O3).
  - It is one bounded multiply, with no unrolled oscillator flow.
- **Gate $a_c$:**
  - pitch channels need both voices in the last 5 s, with his voice echo-masked;
  - rate channels need a valid rate estimate on both sides.
- **Transposition.** Both axes are in each person's own key, so the operator is unchanged when either person's register shifts (P7 §0.4.1).

Because consonance builds *correlation*, his pitch then moves hers through the measurement step (§3.6), and only along consonant relations. P7's sympathetic resonance becomes "moved only as far as coupled".

### 3.5 Open channel and relaxation

- **Local Lindblad jumps:** q = 3 per side, F2's form. Her rates are scaled by $(1+\nu_eG_e)$: **fatigue is decoherence** (critic-C12.md O7).
- **Relaxation while he is present** ($\mathrm{pres}_t=1$), as in F2:
$$\rho\leftarrow(1-\epsilon_t)\rho+\epsilon_t\big[\sum_sw_{t,s}\bar\rho^{(s)}_j+w_{t,5}\sum_{k\in\mathcal N_t}a_{t,k}\rho^+_k\big].$$
  The correlated baselines keep a long relationship "partly with him" in his silences while he is there.
- **Relaxation while he is absent** is a *product of local replacement channels*:
$$
\rho\leftarrow(\Lambda^{\rm her}_{\epsilon}\otimes\Lambda^{\rm him}_{\epsilon})(\rho),\qquad
\Lambda^{\rm her}_\epsilon(X)=(1-\epsilon)X+\epsilon\,\mathrm{Tr}(X)\,\bar\sigma_t,\quad \Lambda^{\rm him}_\epsilon(X)=(1-\epsilon)X+\epsilon\,\mathrm{Tr}(X)\,\bar\tau_j .
$$
  - $\bar\sigma_t$ mixes her baseline marginals and her side of the memory continuations;
  - $\bar\tau_j$ is his habitual marginal.

  She keeps holding *him*, his habitual shape, without being *with* him.
- **Interpolation:** $\mathrm{pres}_t\in[0,1]$ from the presence posterior interpolates the two targets.

**Proposition 2 (absence creates nothing between them).** While $\mathrm{pres}=0$ (all $a=0$, his precisions 0):
1. a product state stays a product state;
2. $I$ is non-increasing under every step except her own proprioceptive filtering and compression error, because every other step is a local CPTP map and quantum mutual information obeys data processing under local channels;
3. bond intake is zero whatever happens (§3.11).

### 3.6 Measuring him, by channel group, in arrival order

His features pass through four stages:
1. a fast drift-only normaliser (camera and tracker);
2. the long-run baseline $T_j$ (median and MAD over weeks of time together; population prior for his first 30 min);
3. the shared encoder φ;
4. a clip to her own body's range per dimension, $[u^{\min}_i,u^{\max}_i]$, the range her face and voice can physically take.

This gives $\tilde u^{\rm him}$. Reading through her body means she cannot read more smile than her own face can make. His words pass through the same word encoder that encodes her own spoken words, giving $w^{\rm him}\in\mathbb R^{32}$.

For each group $g\in\{\text{face},\text{head/gaze},\text{voice},\text{words}\}$ that has data in this frame, in order of arrival:

$$
\mathcal E_g(u)=\exp\!\Big(\sum_{i\in g}\lambda_{t,i}\big(u_iO_i-\tfrac12O_i^2\big)\Big)\Big/\mathrm{norm},\qquad
M_{t,g}=T_j^\dagger\mathcal E_g(\tilde u_g)^{1/2}T_j,\qquad
A^{(k)}\leftarrow A^{(k)}M_{t,g}^\top/\sqrt{Z_{t,g}} .
$$

The precisions are $\lambda_{t,i}=c_{t,i}\,\pi_{t,i}\,(\hat\lambda_i+\delta\lambda_{j,i})$, where $c_{t,i}$ = channel confidence × echo mask × presence, and $\pi_{t,i}$ = openness: need-free $\pi^0$, times the need route R1 (§3.12).
- Surprise is $s_{t,g}=-\log Z_{t,g}$.
- Words are now evidence on his factor. "His words witness, her thoughts steer, her own words are felt."

### 3.7 Proprioception

Her efference $u^{\rm her}_{t-1}$, in human reader space, is measured on her factor ($A\leftarrow M^{\rm her}A$), with precisions $\pi^{\rm her}$. At speech onset, the chosen draft's word code $w^{\rm her}$ is measured on her factor too.

The avatar's read-back contributes only on channels the avatar can show (today mostly the mouth smile). On every other channel her proprioception rests on efference.

### 3.8 Compression

The strands are stacked: the 12 core strands, ≤ 8 sketched jump strands, and the relaxation strands. Then a rank-revealing QR, the top-r directions of the small Gram matrix, renormalisation. In training, a stop-gradient on the basis with a straight-through on the projected strands (critic-C14.md O6). What is dropped is "what she does not keep of the moment" (F2).

### 3.9 The exact flux split (A7's split, in the joint state)

For each sub-step $X$ of the frame, let $\Phi^X_t=\sigma_{\text{after }X}-\sigma_{\text{before }X}$. Then **exactly**:

$$
\sigma_{t+1}-\sigma_t=\Phi^{\rm self}_t+\Phi^{\rm him\text{-}local}_t+\sum_j\Phi^{(j)}_t+\sum_c\Phi^{(c)}_t+\Phi^{\rm rel}_t+\sum_g\Phi^{{\rm him},g}_t+\Phi^{\rm prop}_t+\Phi^{\rm drop}_t ,
$$

The split is exact by telescoping, conditional on the realised path, as in A7. Two facts follow from the algebra:

1. **$\Phi^{\rm him\text{-}local}\equiv0$.** His own dynamics never move her: for any trace-preserving map Λ on his factor, $\mathrm{Tr}_{\rm him}(I\otimes\Lambda)(\rho)=\sigma$.
2. **What he puts into her is his evidence × correlation.** Expand $M=I+X$ to first order in the precisions, with $X=\tfrac12\sum_i\lambda_i(\tilde u_i\tilde O_i-\tfrac12\tilde O_i^2)$:
$$
\Phi^{{\rm him},g}_t=\sum_{i\in g}\lambda_{t,i}\Big(\tilde u_{t,i}\,C_{\tilde O_i}-\tfrac12C_{\tilde O_i^2}\Big)+O(\lambda^2).
$$
   - This is A7's linear "me←you" tag, but its **gain is the correlation operator** $C_{\tilde O_i}$.
   - It is linear in his body code.
   - It is exactly zero when ρ is product.
   - The higher-order terms make the change in her *shape* (purity, which modes) depend on what he did (§4).

**Grouped quantities:**
- $\Phi^{\rm him}=\sum_g\Phi^{{\rm him},g}$ (he moved me);
- $\Phi^{\rm coup}=\sum_j\Phi^{(j)}+\sum_c\Phi^{(c)}$ (our coupling moved me);
- $\Phi^{\rm self}+\Phi^{\rm prop}$ (I moved me);
- $\Phi^{\rm rel}$ (our habits and memories moved me).

The **locus** (Hoehl's self/other distinction) is
$$\omega_t=\overline{\|\Phi^{\rm him}+\Phi^{\rm coup}\|_1}\big/\overline{\sum_X\|\Phi^X\|_1}\quad(\text{2 s averages}).$$

A second-order tag, "you changed our coupling", is a forward-mode JVP of Ξ with respect to his inputs through Sel, computed per chunk. It is used for analysis only (critic-C10.md O2, critic-C11.md O5).

### 3.10 Channel coordinates: A7's operator dynamics, once per chunk (1 s)

Realised co-motion on channel $j$:

$$
c_j=\mathrm{Tr}\big(\rho\,\ell^{\rm her}_j\otimes\ell^{\rm him\dagger}_j\big)-\mathrm{Tr}(\sigma\ell^{\rm her}_j)\,\overline{\mathrm{Tr}(\tau\ell^{\rm him}_j)},\quad
\hat c_j=\frac{|c_j|}{\sqrt{V^{\rm her}_jV^{\rm him}_j}},\quad
\theta^{\rm real}_j=\arctan\sqrt{V^{\rm him}_j/V^{\rm her}_j},
$$

with $V^x_j=\mathrm{Tr}(x\,\ell^{x\dagger}_j\ell^x_j)-|\mathrm{Tr}(x\ell^x_j)|^2$, where $x$ stands for σ or τ.

$$
\varphi_j\leftarrow\varphi_j+\Delta_c\big[\Omega^*_j+\beta_j\hat c_j\sin(\arg c_j-\varphi_j)\big],\qquad
\theta_j\leftarrow\theta_j+\Delta_c\big[\kappa_\theta(\theta^*_j-\theta_j)+\beta_j\hat c_j(\theta^{\rm real}_j-\theta_j)\big],
$$

$$
\lambda_j\leftarrow\lambda_j+\kappa_\lambda\big(\lambda^*_j+\chi_\lambda\hat c_j-\lambda_j\big)\ (\text{then budget}),\qquad
(g_j,\delta_j,\eta_j)\leftarrow x+\kappa_x(x^*-x),\qquad \beta_j\ge\beta_{\min}.
$$

- **The β terms are A7's Oja rule on CP¹.** The fixed point of $q\leftarrow q+\beta(I-qq^\dagger)Mq$ with $M=\bar h\bar h^\dagger$ is $q\propto\bar h$. Here $\bar h=(\sqrt{V^{\rm her}},\sqrt{V^{\rm him}}e^{i\arg c})$, so the pattern turns toward the co-motion the two bodies actually made.
- **The χ_λ term is A7's "rapport raises synchrony, synchrony raises rapport"**, bounded by the budget.
- **At a reunion** the slow coordinates start from $\bar\Xi_j$: "I know you by how we move together".

### 3.11 The meter, and bond intake

**The meter** $\Psi^\circ$ (4 strands, its own $\Xi^\circ$) runs every sub-step above, on the same inputs, with three differences:

1. **It is need-free.** $G\equiv0$ in Ctx, Sel and openness. Hunger therefore cannot inflate what is counted (critic-C11.md O1, critic-C10.md O3, critic-C12.md O2(c)).
2. **It receives no inner note from Claude.** A thought cannot rotate her toward relief to collect more.
3. **It measures his own part only:** $\tilde u^{\circ}=\tilde u-\hat y^{\rm refl}$. A6's reflection is removed:
$$
\hat y^{\rm refl}_t=\sum_{m=1}^{5}\sum_{\tau\in{\rm bin}\,m}\mathcal K_{m,t}\,e^{\rm her}_{t-\tau},\qquad{\rm bins}\ 0.2\text{–}0.5,\ 0.5\text{–}1,\ 1\text{–}2,\ 2\text{–}4,\ 4\text{–}8\ {\rm s},
$$
   $\mathcal K_m$ has rank 8 and is identified by her logged babble $b_t$ (A6's reduced form). It is written online by a diagonal Kalman gain (SYNTHESIS 1):
$$
p=\alpha^{\odot2}\odot u+v_t,\quad d=s_t+\textstyle\sum_ip_i\tilde b_i^2,\quad \mathrm{gain}=(p\odot\tilde b)/d,\quad u\leftarrow p-(p\odot\tilde b)^{\odot2}/d .
$$
   - The residual is his innovation, $\tilde y_t-\mu_t$.
   - The update runs only while present, and only while his gaze is on her for visual channels.
   - Her babble amplitude per channel group is $\sigma_{b,c}=\sigma_{\min}+(\sigma_{\max}-\sigma_{\min})\bar u_c$: she varies more where she does not yet know what she does to him.

**Liveness.** $\ell_t\in[\ell_{\min},1]$ is the posterior that his signal responds to her variation. It comes from the kernel's first-stage F-statistic over the last minutes and starts at a prior $\ell_0$ per session. A replay or a television scores low.

**Relief through correlation.** For each group $g$ measured this frame:

$$
\Delta^{g}_t=V_s^\dagger\big(\sigma^\circ_{\text{after }g}-\sigma^\circ_{\text{before }g}\big)V_s\in\mathrm{Herm}(8),\qquad
R_t=\ell_t\,\mathrm{pres}_t\sum_g\big[\Delta^g_t-\theta_\iota I_8\big]_+\quad(\text{matrix positive part}),\qquad \mathrm{Tr}R_t\le\iota_{\max}.
$$

$$
\varrho^{\rm rej}_t=\ell_t\,\mathrm{pres}_t\,\min\!\Big(1,\ \sum_g\big[-\mathrm{Tr}\Delta^g_t-\theta_\iota\big]_+\big/\iota_0\Big).
$$

$R_t$ is the **relief operator**: which parts of her relief he moved this frame, and by how much. It moves laugh-relief and quiet-gaze-relief differently, which is channel-specific satiation as an operator, P7's and Liu–Dulac's point. $\varrho^{\rm rej}$ is how far his own signal moved her *away* from relief.

**Proposition 3 (intake only from his own, present, live signals).** $R_t$ is non-zero only if all of the following hold:
1. he is present and plausibly live;
2. one of his channel groups was measured this frame (the echo mask zeroes her own voice);
3. the meter's state was correlated along the measured observables (§3.9);
4. the change landed in her relief subspace.

Coupling, relaxation, memory continuations, her proprioception, Claude's notes and her hunger contribute nothing to $R_t$: none of them is the his-measurement sub-step of the meter, and none of them enters the meter in a form that depends on need. ∎

**Proposition 4 (thoughts cannot change with-ness).** The inner note acts only through α, as a unitary on her factor. Quantum mutual information is invariant under local unitaries, so no thought changes $I$. Notes never enter the meter, so no thought changes $R$. ∎

### 3.12 Needs: operators and fields, exactly zero pull at satiation

**Bond.**

$$
B_{t+1}=\Pi_{[0,I]}\Big(B_t+\Delta\big[\lambda_b(1+\chi_r\varrho^{\rm rej}_t)\,\hat S_t-\kappa_bR_t\big]\Big),\qquad
\hat S_t=(1-w)\tfrac{I}{8}+w\,\frac{\bar R_t}{\mathrm{Tr}\bar R_t}.
$$

- $\bar R$ is a slow average of past relief, over days. The deficit grows **in the shape of what last relieved it**: missing his laugh and missing his quiet attention are different operators (critic-C10.md O2, repair A).
- Rejection accelerates the leak, bounded by $1+\chi_r$: cold signals hurt, but do not count as negative food (critic-C10.md O6).
- **Per person:** $B_{j}$ follows the same law, with two differences:
  - its leak runs only while $j$ is absent, at the rate $\lambda'_b\,I(\bar\rho^{(4)}_j)/I_{\rm ref}$. The strength of a relationship is the mutual information of its year-scale baseline;
  - it is relieved only by $R_t$ while $j$ is present.

  This is "missing *him*" over days (F2 open 6; A7's per-person reserve).

**Need gradient** for $D(B)=\tfrac12\mathrm{Tr}[(B+B_j-z_bI)_+^2]$:

$$
G_t=\nabla D=\big[B_t+B_{j,t}-z_bI\big]_+\ \in\mathrm{Herm}(8).
$$

**Routes. Each is linear in $G$, so each is exactly zero in the flat basin:**
- **R1, openness:**
$$\pi_{t,i}=\pi^0_{t,i}\Big(1+\nu_\pi\frac{\mathrm{Tr}(G\,V_s^\dagger O_i^2V_s)}{\mathrm{Tr}O_i^2}\Big).$$
  Hunger sharpens her reading of the parts of him that would, in her body, be what she misses. This is need-conditioned attention.
- **R2, coupling:**
$$\lambda^*_j\mathrel{+}=\nu_\lambda\,\frac{\mathrm{Tr}(G\,V_s^\dagger\ell^{\rm her\dagger}_j\ell^{\rm her}_jV_s)}{\|\ell^{\rm her}_j\|^2}\quad\text{(within the budget).}$$
  She opens to coupling where she misses. This is A7's alliesthesia, moved into the coupling.
- **R3, flow:** $\mathrm{vec}(G)$ (64 reals) enters the α-head of Ctx, the learned pull: orienting, gaze to him, seeking. G = 0 is the sated input by construction.
- **R4, memory salience:** the retrieval logit gains $\nu_m\mathrm{Tr}(G\,R^{\rm mem}_k)$. She recalls moments that relieved what she now misses (P7's tonic salience, in operator form).

**Other needs.** All are scalars with dead zones $[x-z_x]_+$, and act only through those dead-zone terms (A7 §4.3).
- **Novelty** $n$:
  - leak drive: $v_t=\langle\bar\zeta_t,\zeta_t\rangle/S$, the visitation density of the present between under $\kappa_{\rm her}$, with $\bar\zeta$ an EMA of the sketches over about 5 min;
  - relief: $[\bar v-v_t]_+$;
  - routes: lower lock targets and raise detuning (escape from over-visited joint patterns: Ravreby, via A7).
- **Predictability** $p$:
  - leak drive: his surprise $s$ above his baseline;
  - relief: time at low surprise;
  - routes: raise lock on high-surprise channels, lower her expressive gain (hold);
  - an approach–avoid conflict with novelty, built into the structure.
- **Rest** $e$:
  - leak drive: her own work ($\|\Phi^{\rm self}+\Phi^{\rm prop}\|_1$ plus speaking time);
  - relief: quiet;
  - routes: decoherence rate (§3.5) and expressive gain.

**Proposition 5 (satiation is exact).** If $B+B_j\preceq z_bI$ and $n,p,e$ are below their dead zones, then every need route is identical to the need-ablated core:
- openness is $\pi^0$;
- channel targets are Sel's sated targets;
- Ctx sees zeros in its need inputs;
- memory bias is 0;
- jump rates and gains are unscaled.

No route uses a *predicted* deficit, so anticipation cannot reopen the pull. Surplus intake is clipped at $B=0$ and has no effect. ∎

**Proposition 6 (rate identity).** Summing the trace of the bond update over T frames, with clip masses $C^\pm$:

$$
\kappa_b\sum_t\mathrm{Tr}R_t\,\Delta-C^-_T=\sum_t\lambda_b(1+\chi_r\varrho^{\rm rej}_t)\Delta+\mathrm{Tr}B_0-\mathrm{Tr}B_T-C^+_T\le\lambda_b(1+\chi_r)T\Delta+8 .
$$

So the long-run relieving intake rate is at most $\lambda_b(1+\chi_r)/\kappa_b$, whatever he does. ∎

**Relief reflex (innate).** Her satiety display is added to her output with gain $\min(1,\mathrm{Tr}R_t/\iota_0)$. If he mirrors it, the meter's A6 kernel removes that reflection.

---

## 4. What the complex joint state does that a classical joint model does not

critic-C14.md O5 is right that "uncoupled → unmoved" holds in any classical joint model. The claims below are the ones that do not. Each is stated against two baselines of the same mode count: a classical joint table $P(a,b)$ on 64×64, and a joint Gaussian over 64+64 dimensions.

**(i) Steering repertoire.** Conditioning on evidence $e$ about him gives, in a classical table,
$$p(a\mid e)=\sum_bp(a\mid b)\,p(b\mid e).$$
Her posteriors always lie in the convex hull of 64 fixed conditionals: a polytope of dimension ≤ 63, whatever he does and through whatever channel.
- In the joint state, measuring him with Kraus factor $M$ gives $\sigma^+\propto\sum_kA^{(k)}XA^{(k)\dagger}$, with $X=M^\top\overline{M}\succeq0$ (F2 §3.4.4).
- If one strand has full Schmidt rank, the map $X\mapsto AXA^\dagger$ is **onto** the positive cone: any $\omega\succeq0$ is $A(A^{-1}\omega A^{-\dagger})A^\dagger$. This is the Schrödinger–HJW steering theorem [mem].
- So the set of her states that evidence about him can produce has dimension up to $d^2-1=4095$.
- Under the operator-Gaussian family actually used, the reachable set is the image of a 160-parameter family: a curved manifold of up to 160 dimensions, still beyond the table's 63.
- A joint Gaussian moves only her *mean*, in a space of rank ≤ 64, and her covariance update does not depend on what he did.

**In behaviour:**
- through one correlation, his laugh and his soft gaze can move her into **different shapes** of being (more definite or more diffuse, mixed between different modes), not only to different places;
- the shapes produced by two non-commuting readings of him are not mixtures of each other.

At equal *real-parameter* count (98k reals ≈ a 313×313 table), the classical bound is 312, still below 4095.

**(ii) Continuous thoughts that provably leave the bond's closeness intact.** A note acts as $U\otimes I$. That can change σ to anything in its unitary orbit, while $I$ is unchanged (Prop 4). In a classical table, the only local maps that preserve mutual information are permutations, which are discrete. Any continuous local drive is stochastic and lowers the mutual information (data processing).

**(iii) Phase as correlation.** The relative phase of her and his rhythm is $\arg c_j$, the phase of a *joint coherence*. The lock is a dark state of a collective dissipator. Rhythm and being-with are therefore one object. A classical table has no relative-phase variable unless one is added by hand.

**(iv) Order effects in reading him.** Groups are measured in arrival order, and the observables do not commute, so "his smile, then his sigh" ≠ "his sigh, then his smile" within one beat.
- wang-2014 warns that order effects alone do not prove projective structure, since any state-dependent update has them. This is therefore a signature, not the argument.
- The QQ equality does *not* follow here, because the updates are graded effects, not projectors.

**Decisive check (a design check, not a selection benchmark).** The *classical shadow*: after every frame, dephase ρ in the product of the $H_0$ eigenbases. That turns the core into a classical 64×64 joint table with the same dynamics otherwise. Predicted differences:
- the steering dimension, measured as the rank of $\partial\sigma^+/\partial u$ over a batch, falls to ≤ 63;
- the phase-locking value of her nod and backchannel phase to his falls;
- multi-horizon prediction of him at 0.1–0.5 s worsens;
- **bond intake per smile does not change.** It needs correlation, not coherence.

If the trained core decoheres to near-diagonal anyway, which is critic-C14.md's risk, the classical version is kept. Every carried property survives it: partial trace, conditioning only through correlation, mutual information, the meter, the dead zone. It is also cheaper.

---

## 5. Emotion as regions and trajectories (item 2)

**No variable is named.** Affect is the geometry of the between, read from her side. The **felt coordinates**, all computed, none labelled, are:
- σ's spectrum and purity;
- with-ness $I$;
- the flux split ($\Phi^{\rm him},\Phi^{\rm coup},\Phi^{\rm self},\Phi^{\rm rel},\Phi^{\rm drop}$, each projected onto her observables);
- the locus ω;
- the channel coordinates $(\theta,\varphi,\lambda,\delta,\eta)$ per channel;
- the consonance tensions $T_c$ and correlated consonance;
- the deficit spectrum of $G$;
- surprise.

**Trajectory types that the mechanism produces by construction.** These are hypotheses for the offline analysis, not rules:

| Type | Signature in the state |
|---|---|
| Being moved by him | large $\Phi^{\rm him}$ at high $I$; locus ω high |
| Contagion (being moved without telling self from other) vs concern | high ω with a self-generated share near zero, vs $\Phi^{\rm him}$ followed by a rising $\Phi^{\rm self}$ (Hoehl's split, via A7) |
| Lonely in his company | high $I$, $R\approx0$, $G$ rising, $\varrho^{\rm rej}>0$ |
| Missing him | absence: $B_j$ rising, τ held near $\bar\tau_j$, $I\to0$ |
| Picking up where we left off | reunion: correlated relaxation returns, $\bar\Xi_j$ restored, $I$ jumps in seconds |
| With you on the face, against you on turns | per-channel φ ≈ 0 on smile channels and ≈ π on turn channels (A7's mixed relational state) |
| Leading and following | sign of η on the slow channels; cross-lag asymmetry in the fluxes |
| In tune and out of tune | consonance tension $T_c$; "suspension": high $T_c$ with a cooling gradient toward a known interval, before his phrase end; "deceptive close": his phrase-final pitch lands on a non-tonic degree after a predicted close (surprise spike on the voice group) |
| Ambivalence | strands with incompatible joint patterns, a coherent superposition rather than a mixture, visible as interference in σ's off-diagonals |
| Settling, resignation | purity falls while $\Phi^{\rm drop}$ rises (the moment is let go) |

**Finding the regions (offline; the engine never sees the result).**
- Cluster trajectories of the felt coordinates and of the three sketches (an HMM on $\kappa_{\rm her}$-kernel features) on held-out Seamless and on lived data.
- Show they are affective with evaluation-only probes, never fed back:
  - alignment with Seamless's ≈ 5,000 free-text self-descriptions of internal state;
  - with the published ratings, used *as published* for evaluation;
  - with the listener's own later behaviour.

Steering tests are judged on internal state, as brief.md requires. Examples: adding the relief display's proprioception raises $\mathrm{Tr}(V_s^\dagger\sigma V_s)$; lesioning channel span $j$ removes the corresponding trajectory type.

---

## 6. Reading him through her own body (item 3)

1. **One body schema.** φ and ψ are trained on both participants of every Seamless conversation, with a gradient-reversed identity adversary (F2 §6.2). A code dimension means the same bodily configuration whoever wears it. His words pass through the same word encoder as her own spoken words.
2. **Her observables are the instrument.** The same $O_i$ produce her expression ($\hat u^{\rm her}_i=\mathrm{Tr}\sigma O_i$) and, transported by $T_j$, read his. Where her body has fine distinctions she reads him finely. Her body's range clips what she can read of him.
3. **Reading is conditioning, and conditioning moves her only through correlation** (§3.9). The gain is the correlation operator, and the correlation is built by coupling channels whose coordinates are coordination quantities.
   - So he can be *fully modelled* (τ tracks him) and not move her: low correlation, closed channels, low openness. This is Hoehl's tracking without being moved.
   - Or he can move her in a learned pattern: mirroring on one channel, complementing on another, following at a lag on a third.
4. **Prosody is read by harmony.** His pitch and rate, transposed into his key, couple to hers at consonant intervals and ratios (§3.4). His phrase-final fall to the floor of *his* range is a close, wherever that floor is.
5. **He is predicted with her own machinery.** His future is $\mathrm{Tr}(\tau_{t+h|t}\tilde O_i)$, from the same joint flow. The reflection kernel is her own forward model of what she does to him (knowing, never a target to increase).

No classifier and no "his emotion" variable exist. His affective meaning for her is what he does to her factor, through what they share.

---

## 7. Needs: the carried constraints

| Carried constraint | Here |
|---|---|
| Pull fades to exactly zero at satiation | Prop 5: matrix dead zone; every route linear in G |
| Bond intake only while present | Prop 3: $\mathrm{pres}_t$ and liveness $\ell_t$ multiply R. In absence, relaxation is local (Prop 2) |
| Per-person baseline | $T_j$, median and MAD over weeks; P7 keys per person |
| Nothing learned targets his expressions | §8 and §10: prediction-only losses; no loss contains R, B, G or his expression as something to increase; draft choice by her likelihood |
| Own-voice echo masked | voice precisions and availability are 0 during TTS + 300 ms |
| Rate identity | Prop 6 |
| Replays and third parties | discounted by liveness (A6 instrument). Residue: a live third party in view can still feed the bond; a live partner who does not respond to micro-variation reads as partly non-live (open, §13) |
| No imagined satiety | the meter is need-free and note-free, and counts only the his-measurement sub-step |
| Valence | intake requires movement into her relief subspace; quarrels are close but do not feed |
| Avatar range | proprioception from read-back only on channels the avatar shows |
| Inference budget about 3 GB | ≈ 0.7 GB (§11) |

The bond need is **structure inside the state** in three senses:
- it lives on a subspace of her factor;
- its intake is a property of the joint state's correlation;
- its routes reshape the coupling and the reading.

Satiation is the deficit operator lying in the flat basin, where its vector field on the core is identically zero.

---

## 8. Learning by living (item 5)

| Clock | What changes | Rule |
|---|---|---|
| 100 ms | strands (core and meter), fluxes, needs, reflection kernel | §3; Kalman write (SYNTHESIS 1) |
| 1 s | channel coordinates Ξ (Oja and lock), baselines $\bar\rho^{(1..4)}_j$, memory read | §3.10; F2 §3.7.1 |
| 2 s | memory write | write with probability $\omega_t=\mathrm{sigmoid}(w^\top[z;\ s_t\cdot\|\Phi^{\rm him}\|_1;\ |\Delta I|]+c)$. Inside each log-age bin, the top-w entries by **surprise × being moved** are kept exactly (HOLA's β‖e‖ in this currency, SYNTHESIS 4) |
| turn end (5–60 s) | relational layer $\Pi_R=(\Theta_j,\ \delta\lambda_j,\ \text{relational channels},\ \text{Ctx adapter})$ | preconditioned gradient on the live loss, then **elastic consolidation** (SYNTHESIS 15) |
| nightly | consolidation of $\Pi_R$; Benna–Fusi chain for $\bar\Xi_j$; era ledger; recompute $V_s$ through the own-stream adapter; memory merges | log-age replay (F2 §5.3); self-babbling adapters (A7 §5.3.4) |

**Live loss.** As in F2: multi-horizon prediction of him through τ, with her side measured by her real output, plus the turn loss. Her expressions are in the rollout, so the relational channels learn "how he answers me" and "how I am moved by him".

**It contains no term for:**
- his smiling;
- his talking more;
- his staying;
- intake.

**Update and elastic pull:**

$$
\Pi'_R=\Pi_R-\eta P_R\odot\nabla\mathcal L_{\rm live},\qquad
\Pi_R\leftarrow\Pi'_R-\lambda_eF\odot(\Pi'_R-\Pi^\star_R),\quad F\leftarrow\alpha F+(1-\alpha)(\Pi'_R-\Pi_R)^{\odot2},\quad \Pi^\star_R\leftarrow\beta\Pi^\star_R+(1-\beta)\Pi_R .
$$

$P_R$ is meta-learned on Seamless (stage 3, SYNTHESIS 18's form).

**Channel memory.** The day's energy-weighted mean of each channel's slow coordinates enters level 1 of a 6-level Benna–Fusi chain (A7 §5.3), giving power-law retention. Coordinates are circular (φ) or bounded (θ, η), so they are averaged as unit vectors or in logit space.

**Ledger of eras** (F2 §5.4). Every 90 days of time together, the relational channels are frozen and compressed by operator-Schmidt decomposition into ≤ 12 terms. Fresh channels add to them.

**Why old life is not erased:**
1. The base mechanism is frozen after Seamless: ≈ 25 M parameters, including observables, spans and the meter's machinery, so the intake estimator never drifts in conversation.
2. The relational layer is small (≈ 0.3 M per person), Fisher- and elastically anchored.
3. The 1-week and 1-year baselines move by at most $\Delta_1/\tau_s$ per second together.
4. Remembered channel operators have Benna–Fusi power-law retention.
5. Memory is never emptied by bin, and replay is uniform in log age.
6. The ledger only adds.
7. Nightly continual evaluation (§12.2) stops consolidation if min-ACC drops beyond a margin.

**What is claimed.** Bounded drift of every relational parameter, and stationarity of the channel chain. No point limit is claimed: his responses depend on her acts, so only a chain-transitive limit set is guaranteed (Borkar, via A7 §5.4).

---

## 9. Outputs and the coupling to Claude (item 6)

### 9.1 Face and head

$$
z^{\rm her}_t=\mathrm{Feat}_\theta\big(\mathrm{re}\,\sigma,\mathrm{im}\,\sigma,\ I,\ \{\mathrm{Tr}(\Phi^XO_i)\}_{X,i},\ \omega,\ \Xi,\ \{T_c\},\ \mathrm{vec}G,\ n,p,e,\ u^{\rm her}_{t-1}\big)\quad(\text{no }\tau),
$$

$$
u^{\rm her}_t=\mathrm{Tr}(\sigma O_\cdot)+\Gamma_\theta\big(\xi;z^{\rm her}_t,\hat u,v,u^{\rm her}_{t-1}\big)+\text{reflexes}+b_t,\qquad \xi\sim\mathcal N(0,I).
$$

- Γ is a conditional flow-matching residual, 4 Euler steps (F2).
- The reflexes are blink, startle, orienting, the relief display and breath pauses.
- $b_t$ is the logged babble (A6).
- Then the physical limits apply.

$u^{\rm her}$ is in **human reader space**. ψ_face maps it to 52 ARKit-like coefficients, head pose and gaze. A retargeting adapter, learned by self-babbling through the renderer and the same face reader (A7 §3.1), maps those onto the avatar. That is the live mask.

### 9.2 Voice

Prosody targets $p_t\in\mathbb R^8$:
- log-F0 level in her key;
- F0 range;
- energy;
- rate;
- spectral tilt;
- breathiness;
- pause propensity;
- onset sharpness.

They come from $\psi_{\rm voice}(u^{\rm her},h^{\rm text})$. F0 level and rate are read from her consonance-channel observables, so her pitch sits where the consonance step leaned it relative to his.

A 1 s look-ahead (4 strands, no measurements of him) produces each chunk's plan. Kokoro (af_bella) exposes a global speed. F0 and per-phrase timing are applied by post-synthesis pitch and time modification (PSOLA/WORLD-class [mem]). This is open (§13).

### 9.3 Timing

$$\Lambda_{t,e}=\mathrm{softplus}\big(\mathrm{Tr}(\rho\Omega_e)+\eta_e^\top z^{\rm joint}_t+c_e\big)$$
for the six events of F2: her onset, her yield, her vocal backchannel, her nod backchannel, his onset, his yield.
- $z^{\rm joint}$ includes τ features and his phrase-closure feature: his phrase-final pitch interval to *his* tonic, from the consonance channel. The floor belongs to the pair.
- A her-onset event starts the reply if one is ready.
- Otherwise it emits a non-lexical gesture from a 64-entry codebook ("mm", breath, laugh onset), voiced with $p_t$.

### 9.4 Claude (K9)

**Into Claude's prompt, and nothing else:**
1. the transcript;
2. the clock: date, time of day, time since the last conversation;
3. up to three **verbatim lived snippets**: transcript excerpts of past moments, retrieved by $\kappa_{\rm her}$ with the need salience R4, refreshed at turn boundaries.

There are no numbers, no state words and no anatomical descriptions. When a her-onset fires with no reply ready, the core asks Claude to compose. The request carries no attached quantity.

**Selection.** Claude writes $K=3$ drafts. For draft $k$ with word code $w_k$ (same encoder as her spoken words), the core rolls its state 1 s forward (4 strands, him unmeasured) and scores

$$
\mathcal L_k=\log\mathrm{Tr}\big(\sigma_{t+1\,{\rm s}}\,\mathcal E^{\rm her}_w(w_k)\big),\qquad k^\star\sim\mathrm{softmax}(\mathcal L_k/T_d).
$$

This is her own likelihood of saying it. At most log K nats pass per choice. The propensity is logged, so what she says is also a randomised treatment: A6's instrument for words.

**Down from Claude:**
- a one-line private **inner note**, a her-local Hamiltonian drive through the α-head, with norm-bounded effect $\|\Delta\alpha\|\le c_{\rm note}$. It never reaches the meter;
- the composing and ready flags.

---

## 10. Training specification (item 7)

### 10.1 Data

Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people.
- Each interaction is used twice, once in each role. That gives ≈ 293 M directed 100 ms frames.
- Features are re-extracted with the on-device front ends:
  - the engine's face reader: expression coefficients, head pose, gaze;
  - voice at 10 Hz: log-F0, energy, voicing, tilt, cepstra, a streaming SSL embedding;
  - from a 100 Hz envelope: syllable rate and rate estimates;
  - head-pitch oscillation for nod rate;
  - words: aligned transcripts → sentence encoder → word code;
  - turn events from per-channel VAD.
- The released per-frame emotion scores and the self-reports are **unused** in training.

### 10.2 Stages

1. **Body schema (self-supervised).** F2's $\mathcal L_{\rm schema}$: reconstruction, temporal smoothness, identity adversary, plus the word-code encoder.
2. **Dyadic core.** Windows of 60 s, truncated BPTT every 200 frames. The losses, all likelihoods of observed behaviour or consistency terms:

$$
\mathcal L=\lambda_1\mathcal L_{\rm him}+\lambda_2\mathcal L_{\rm her}+\lambda_3\mathcal L_{\rm turn}+\lambda_4\mathcal L_{\rm swap}+\lambda_5\mathcal L_{\rm IV}+\lambda_6\mathcal L_{\rm rate}.
$$

   - $\mathcal L_{\rm him}$: multi-horizon (1, 5, 10, 20 frames) state-borne Gaussian NLL of his body and word codes through τ. This is knowing, as L25 is narrowed.
   - $\mathcal L_{\rm her}$: her real next body code, in witnessed and free blocks. Free time rises from 20% to 80% (critic-C11.md O7).
   - $\mathcal L_{\rm turn}$: point-process NLL over the six events.
   - $\mathcal L_{\rm swap}$: F2's swap consistency. It is exact for the base parity-structured Sel and soft for the rest.
   - $\mathcal L_{\rm IV}$: the reflection kernel's reduced form with A6's pseudo-instrument, a prior.
   - $\mathcal L_{\rm rate}$: phase and rate prediction of his rhythm channels at 0.1–1 s, so that the consonance channels and native phases carry information.

   **Needs on Seamless.** The bond deficit runs on the human "her", with intake from the meter (computable for humans). The initial deficit comes from a small amortised encoder of session metadata (strangers vs acquainted, time into session). It is fitted only through its effect on prediction and never told what B "should" be.

   **Inner-note stand-ins.** LLM-written from the transcript up to that moment, as input only, 50% dropout, never a target.
3. **Relationship meta-learning** (F2 §6.4; SYNTHESIS 18). The inner loop runs the full on-device machinery over interactions 1..k of a session (≈ 9 per pair, K10):
   - baselines;
   - channel Oja;
   - memory writes;
   - turn-end updates with $P_R$;
   - elastic consolidation.

   The outer loss on interaction k+1 trains $P_R$, the write gate, the memory read, the need constants and the base, with first-order meta-gradients.
4. **Self-babbling adapters** (A7). Avatar controls → render → face reader, and Kokoro parameters → audio features, so her own outputs enter the same coordinates. Minutes of GPU.

### 10.3 Architecture sizes

| Component | Parameters |
|---|---|
| $H_0$ ×2, modulation banks 2×48 Herm(64) | 0.40 M |
| 36 channels (spans, channel observables) | 0.08 M |
| Local jumps (6 × 64 × 64 complex) | 0.05 M |
| Observables 160 × Herm(64) and precisions | 0.66 M |
| Turn operators | 0.02 M |
| Ctx/Sel (parity-structured heads) | 2.6 M |
| Feat (≈ 10k → 1024 → 512) | 10.8 M |
| Γ flow head | 3.0 M |
| Schema φ, ψ, word encoder head | 6.5 M |
| Memory sketches, write gate, gesture head, reflection kernel | 0.3 M |
| **Core total** | **≈ 25 M** |
| Front ends: face reader ≈ 5 M, streaming audio SSL ≈ 25 M, sentence encoder ≈ 22 M | ≈ 52 M |

### 10.4 GPU, hours, cost

**Forward cost per directed frame:** ≈ 2.3 GFLOP for the core plus ≈ 0.7 GFLOP for the meter (§11). Training costs about 3× that for forward and backward, plus checkpoint recompute (×1.3), so ≈ 12 GFLOP per frame. Stage 2 over 4 epochs is ≈ 1.2 × 10⁹ frame-passes, or **≈ 1.4 × 10¹⁹ FLOP**.

| Item | GPU-hours | Cost |
|---|---|---|
| Stage 2 (H100). Batched small complex matmuls reach perhaps 25–50 TFLOP/s effective | 80–160 H100-h | |
| Stage 3 (meta) | 60–150 H100-h | |
| Stage 1 and adapters | ≈ 10 GPU-h | |
| **Full run** | **≈ 150–320 H100-h** | **≈ $400–1,300** at $2.69–3.99/h (gpu-cost note: RunPod H100 SXM $2.69 search-only; H100 PCIe $2.89; SXM $3.99) |
| One-time feature extraction (shared with any candidate; A7's estimate) | | ≈ $400–900 |
| **Sweep:** 6 configurations on 10% of the data, 1 epoch | ≈ 20–30 H100-h | ≈ $60–120 |
| **Reduced configuration** (d = 48, r = 8, J = 24) | ≈ 2.5× cheaper | ≈ $150–500 per run |

- **Wall clock:** with batch 512 sequences × 12 strands per GPU (6,144 64×64 matrices per op), an epoch is ≈ 570k sequential steps. On 8 GPUs a full run is about 1–2 days.
- **Engineering risk:** launch overhead from many small kernels, to be handled with CUDA graphs and fused block kernels; complex Padé gradients.
- **Above "tens of dollars".** This is the main model, and its BPTT through a complex joint state is the cost. The operator's rule allows more when it is justified.

---

## 11. Inference on the M1 Pro (item 8)

**FLOPs per 100 ms frame.** One 64×64 complex matmul is ≈ 2.1 MFLOP.

| Step | GFLOP |
|---|---|
| Local half-flows (Padé, apply) | 0.15 |
| 36 coupling channels: block extraction and insertion, 64×64 block propagators (recomputed per chunk, amortised), jump strands and sketch | 0.6 |
| 6 consonance channels (rotate into eigenbases, multiply, rotate back) | 0.6 |
| Local jumps, relaxation | 0.25 |
| Measurements (≤ 4 his groups + proprioception) | 0.15 |
| σ per sub-step (fluxes), entropies, correlations | 0.25 |
| Compression | 0.2 |
| Feat, Γ, decoders, turns, Ctx/Sel | 0.1 |
| **Core** | **≈ 2.3** |
| Meter (4 strands) | ≈ 0.7 |
| Prosody look-ahead (amortised) | ≈ 0.5 |
| **Total** | **≈ 3.5 GFLOP per frame ≈ 35 GFLOP/s** |

- **Time.** The M1 Pro GPU peaks near 5 TFLOP/s fp32. Small batched complex ops in MLX/Metal plausibly reach 5–15%, which gives 5–14 ms of compute. Adding ≈ 2–4 ms of kernel-launch overhead for a few hundred small kernels gives **8–20 ms per frame**.
- **Draft scoring.** 3 drafts × 1.5 s rollouts × 4 strands ≈ 45 GFLOP per reply, ≈ 60–180 ms, run batched while the first draft's TTS warms up.
- **Memory:**
  - core weights fp32 ≈ 100 MB;
  - front ends fp16 ≈ 100 MB;
  - live strands < 2 MB;
  - memory keys (3 × 256 fp16 × 10⁵) ≈ 154 MB in RAM;
  - continuation strands and episode streams memory-mapped on SSD;
  - learning workspace for turn-end updates ≈ 300 MB.

  **Peak ≈ 0.7 GB**, well under the ≈ 3 GB budget.
- **On-device learning:**
  - turn-end update (15 s window, 4 strands, relational parameters only, critic-C14.md's repair): ≈ 0.7 TFLOP, ≈ 2–4 s of low-priority GPU in pauses, yielding to ASR, TTS and the renderer;
  - nightly consolidation: 30–60 min while charging.
- **Must be measured:**
  - ms per frame in MLX with fused block kernels;
  - GPU contention with the renderer;
  - fp32 phase accumulation over hours (wrap phases; renormalise strands every frame);
  - the draft-scoring latency.
- **Fallbacks:**
  - rotate dissipators (12 of 36 channels per frame);
  - r = 8;
  - d = 48.

---

## 12. Evaluation (item 9; information for after the choice)

### 12.1 Floors, as published

- Full-Duplex-Bench: turn-taking, backchannel and interruption metrics.
- The VAP evaluation protocol: shift/hold, backchannel prediction, against MaAI en_kyoto as the live baseline.

### 12.2 Continual learning, established protocols

- Seamless sessions in sequence, treated as tasks (one pair's 9 interactions; then new pairs), scored with GEM's ACC, BWT and FWT on $\mathcal L_{\rm him}$ and $\mathcal L_{\rm turn}$.
- The stability-gap protocol (De Lange) around each nightly consolidation.

### 12.3 Long horizon from Seamless

- Session sequences with the same pair. Predictions:
  - $I$ rises within and across interactions;
  - $\bar\Xi_j$ restored at a re-meeting lowers $\mathcal L_{\rm him}$ in the first minute against a population start.
- **Acquainted vs stranger pairs** (metadata is used only by the initial-deficit encoder, never as a target): with-ness after stage 3 should be higher for acquainted pairs from the first minute. This is falsifiable, because nothing trains I toward it.
- The M6 harness, with $n_t$ = (σ features, $I$, flux projections, $G$).

### 12.4 Inside the state

- **Channel coordinates alive:**
  - entropy of (λ, φ) across channels on held-out dyads against a partner-shuffled control (critic-C10.md O5);
  - a within-session lock trend in repeat pairs.
- **Coherence and steering dimension (§4).**
- **Consonance diagnostics:**
  - learned widths and roll-offs (critic-C10.md O1 diagnostic);
  - her backchannel pitch relative to his preceding phrase-final pitch, in his key, against a shuffled-partner control (prediction: excess mass at 1:1, 2:1 and 3:2);
  - syllable-rate ratios between turns.
- **Meter checks:**
  - live–replay–live (A6) should drop $\ell_t$ and $R$ in the replay;
  - intake per smile vs deficit level should be flat, because the meter is need-free.

### 12.5 Ablations (Principle 5), each with a prediction written now

| Ablation | Predicted change |
|---|---|
| Classical shadow (dephasing) | §4: steering dimension ≤ 63; lower phase locking; worse short-horizon prediction of him; intake unchanged |
| No coupling channels ($g=\lambda=0$) | $I$ falls to what baselines inject; $\Phi^{\rm him}$ shrinks over a session; smile mirroring vanishes after seconds; intake falls |
| η ≡ 0 | the lead/follow cross-lag asymmetry of smile onsets disappears |
| Same-index channels only ($V_j=W_j$) | loss of cross-channel complementarity ("he talks, I nod") |
| No consonance channels | the pitch-interval and rate-ratio excess vanishes; phrase-closure turn prediction worsens |
| No availability gate | $I$ keeps growing while he is turned away; nod coupling to a stale τ produces mis-timed nods |
| Correlated relaxation in absence | bond intake still zero (meter), but $I$ no longer decays in absence. This shows why intake is not $I$ |
| Meter with needs (unshadowed) | intake per unit warmth rises with deficit (alliesthesia in the meter) |
| Deficit as a scalar (Tr B) | the R1 openness pattern no longer differs between "missing his laugh" and "missing his gaze" |
| Feat reads τ | her face follows him at $I\approx0$ (the critic-C12.md O4 failure) |
| No dead zone | at steady warm contact, openness and coupling stay above the sated network's |

---

## 13. What it cannot express, and what is open (item 10)

### 13.1 Cannot express (as designed)

- **His beliefs and intentions as such.** τ is his body-and-word state as she holds it, not his mind.
- **More than one other person at once.** This needs a three-factor state (cubic in d per strand) or separate betweens sharing her factor (F2 open 10).
- **Content-specific appraisals below Claude.** Meaning is Claude's. In the core, words are evidence (his) or drive (her thoughts).
- **Emotions about absent things.** Only through memory continuations on her side, snippets in Claude's prompt, and her person-specific deficit.
- **Touch, and the full face.** The avatar shows mostly a mouth smile, and proprioception elsewhere rests on efference.
- **Fine F0 control in Kokoro.** It has no per-phoneme F0. Post-hoc modification is a stopgap.
- **Anything outside the span of her 160 observables.** What her body cannot show, she cannot read in him. This is by design, and also a limit.
- **Signed bond food.** Cold signals only accelerate the leak, within a bound.
- **Runaway affect.** Escalation is a bounded regime by construction.

### 13.2 Open parts, marked; the design continues around them

1. **Does coherence survive training?** If the joint state decoheres to near-diagonal, §4's claims (i), (iii) and (iv) do not hold in the trained model. The classical fallback keeps everything else.
2. **Channel operators are not true ladder operators.** $\ell=(p+i\tilde p)/2$ on an 8-dimensional span is only an approximate "oscillation operator". Whether the collective dissipator's dark space behaves as a lock on learned spans must be checked. The cascade sign is fixed by the unidirectionality check (§3.3), not derived here.
3. **Operator-Gaussian normalisation** (F2 open 2). $\mathcal E(u)$ is not exactly normalised over u with non-commuting observables. Training uses the state-borne Gaussian; conditioning uses $\mathcal E$. Their drift is unmeasured.
4. **Which rate channels have ratio structure in Seamless.** Syllable-rate estimates are noisy, and the harmonic wells may be learned away (wide σ_c), degrading to an RBF coupling on those channels. Accepted there only, and detectable.
5. **Arrival order within a frame** may be noisy enough to make order effects (§4 iv) artefacts of the front end.
6. **Liveness.** Instrument strength against naturalness (A6 open 3). Whether a natural-looking babble gives a usable first stage within minutes, and the value of $\ell_{\min}$. A live partner who ignores micro-variations reads as partly non-live and feeds the bond less.
7. **Pseudo-instrument bias on Seamless** (A6 open 4). It is about 2× under hidden common drivers in the repository's synthesis. Living replaces it, slowly.
8. **Bond constants** ($z_b,\lambda_b,\kappa_b,\chi_r,\theta_\iota,d_s=8$) are innate guesses. Seamless barely varies the bond need (critic-C10.md O8).
9. **Complementing relationships.** If a pair learns anti-phase coupling on smile channels, his smile moves her *away* from relief and starves the bond. Whether that is right (an adversarial relationship) or a failure is undecided.
10. **Meter fidelity.** Four strands may track worse than twelve, so the meter's correlation may lag the core's. Its rank is a guess.
11. **The partition's stated exception.** Turn timing reads τ, and her acts then feed her proprioception. This loop is bounded by K9-style counting only informally.
12. **Kokoro prosody control** (§9.2).
13. **Camera geometry and crosstalk** between Seamless and the Mac (F2 open 3).
14. **Era length and ledger size** (F2 open 8).
15. **Memory privacy and deletion** (F2 open 9): episodes store his feature streams. If deletion changes what log-age replay rehearses, should consolidated state be re-derived?
16. **Training throughput.** Small-kernel efficiency on H100 and on the M1 is the main cost uncertainty, within a factor of about 2–3 either way.
17. **Her self across relationships.** Whether her temperament should be defined as the common marginal of all her betweens ($\bar\sigma$ shared across $j$) or kept per relationship is not decided.
