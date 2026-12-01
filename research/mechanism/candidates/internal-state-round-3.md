# Internal-state candidates, round 3: IS-5 (2026-12-01)

**Supersedes IS-4.** It answers critique-internal-state-round-2-math.md and -rules.md, and the obligations in internal-state-obligations.md.

**Method change.** Every derivation that a numerical check could falsify has been checked before being claimed. The scripts are in analysis/is5-checks/ (numpy, synthetic; they are checks, not evidence about people).

**Withdrawn from IS-4:**
- the "shared-residual" update, which subtracted the prediction twice;
- the episodic tilt sign, still wrong in round 2;
- the multi-head fixed point;
- "E[â | a] = a";
- "attention = intake" without modelling the agent's own speech;
- the two-sided (aversive-surplus) bond drive;
- the temperature bound without the horizon factor;
- the reflex firing on rising intake.

---

## 1. One functional (Principle 10)

The agent's **policy π is a latent of its generative model**, with prior p(π) ∝ E(π) · exp(−G(π)/τ):
- E is the habit prior;
- G(π) = E_{p_θ,π}[Σ_{τ=0}^{T_h−1} γ^τ D(δ_{t+τ})] is the expected discounted drive over a horizon T_h.

**One functional.** Perception, learning and choice are all the minimisation of **one** variational free energy over all latents, including π:

  F_t = E_q[log q(ℓ_t, π) − log p_θ(o_t, ℓ_t, π | history)].

The optimal q(π) is then ∝ E(π) exp(−G(π)/τ − (expected surprise under π)). That is the standard active-inference result: choice is inference about one's own policy, not a second objective.

**Retrieval is part of F as well.** The episodic patterns' biases (§2) are log-prior terms over **which past episode the present resembles**. Retrieval is inference over that discrete latent.

**What stays outside F, stated:**
- **The innate parts:** the need dynamics' form and parameters, the reflexes, the dither scale.
- **The nightly merge of episodes.** It is a capacity-limited approximation of the episodic prior (a compression step). It approximates the same F, and is stated as an approximation.
- **The population-trained heads** (the onset hazard over a move codebook, A′'s retained part). Their *day-1 parameters* come from Seamless likelihood. After day 1 they are parameters of p_θ like any other, refined by F on lived data. Their day-1 fit is a prior, not a second objective.

---

## 2. The generative model (changes from IS-4 in bold)

**Latents:** needs δ, situation s, own posture c, his posture c^p, his affiliative cause a, person code m_j, **presence π^p_t ∈ {0, 1}**, **a live-partner indicator λ_j ∈ {0, 1} (contingency)**, and the episodic index j*_t.

### Needs

δ_{i,t+1} = clip(δ_{i,t} + λ_i Δ − κ_i ι_{i,t} Δ, **0**, δ_max).

- **Floor at 0, and a one-sided drive** D_i(δ) = δ^{p}/p with **p ≥ 2**.
- **Surplus is worthless, not aversive.** Round 2's aversive surplus would have pushed a sated agent against his spontaneous warmth, and the operator's wording is that the pull **fades**. Lee, Chen and Tye's aversive surplus concerns long-run quantity of contact, and is not modelled.

### Bond intake: a likelihood term, with three gates that each come from the model

  ι_{b,t} = π^p_t · P(λ_j = 1 | history) · (⟨w_b, â_t⟩ − θ_dz)₊.

- **Presence π^p.** No face and no voice means no intake. So the need **builds during absence**, fixing round 2's â → ā_j relaxation.
- **Contingency P(λ_j = 1).** Two hypotheses about him compete in the model:
  - **live:** his affiliative cause responds to the agent's own communicative acts at 1–4 s latency, a_{t+1} = ρ a_t + Γ y_{t−ℓ} + noise;
  - **replay:** Γ = 0.

  The posterior over λ_j is computed online. This is Gergely and Watson's contingency detection, inside the model.
  - **Checked** (analysis/is5-checks/bcd.py (d)): 5 simulated minutes give log Bayes factor 31.9 for a responsive partner and 0.1 for a replay.
  - So **replayed warmth does not satiate**, and the double-video paradigm becomes a living test (L3).
- **Dead zone θ_dz,** set at 2 posterior standard deviations of ⟨w_b, â⟩. This removes the rectified-noise floor (the math critique's ≈0.4σ per tick).

### The affiliative cause a is anchored on the agent's own body (rules critique fix 1)

- **Face and voice.** His posture's loading on a is **tied to the agent's own satiety display**: B = T_j(e_sat) at initialisation, and B is learned within a KL ball around it. e_sat is chosen inside the readable subspace of the avatar (§6, P4). So "affiliative" means "**what my own body shows when my bond need is relieved**, seen in him". That is the simulation account (SIMS; Wood et al.), and it is not a free latent that could become "talking and facing the camera".
- **Attention and words are emissions of a, learned by living,** and are explained away like posture:
  - **gaze** ~ p(gaze | a, s, **own_speaking_t**, **own_gaze_t**): listeners look at speakers, so the agent's own speech is a covariate and his gaze during it is not evidence of a;
  - **words:** e64 ~ p(e64 | a, s, m_j), with the agent's previous utterance in s. Words answering the agent's question are predicted by s, not by a.

### His posture, with the self-caused return

c^p_t = Σ_{τ ≤ τ_H} H_τ c_{t−τ} + B a_t + A s^{(−p)}_t + ε_t.

- **s^{(−p)} is the situation read with his posture removed from the keys.** So his own past warmth cannot be absorbed by A·s (math critique fix 3).
- **H has low-dimensional structure:** a per-channel scalar kernel over τ ∈ {1…20} ticks.

### The situation memory, in gradient form

M_t^{(h)} = α_h M_{t−1}^{(h)} + β_h (v_t − Σ_{h′} M_{t−1}^{(h′)} k^{(h′)}_{t−h_v}) k^{(h)T}_{t−h_v}.

This is one SGD step on the summed prediction's squared error, with decay. It replaces IS-4's double subtraction.
- **Head-specific keys.** k^{(h)} = normalise(P_h W_k [·]), with d_k^{(h)} ≈ β_h/(1−α_h) · 0.2. **Checked** (a2.py): a fast head (α = 0.9) on 32-d keys cannot learn (read error 0.93–1.0) and adds noise to the sum (0.49 against 0.24 for the slow head alone at β = 0.3). Fast heads therefore get narrow keys: a working memory of a few salient directions. Slow heads get full keys.
- **Stability condition:** Σ_h β_h < 2 (worst case for repeated keys).
- **The values are the full lived consequence:** [Δδ ; Δc^p ; Δe64 ; ι̂], n_v ≈ 130.
- **Novelty.** Each head also keeps a diagonal precision P^{(h)} (a running E[kkᵀ] with the same decay). The novelty intake is ι_novelty = ½ Σ_h log det(P^{(h)}_t + kkᵀ) − log det P^{(h)}_t: the information a key adds. It is large for unfamiliar situations and shrinks with familiarity (habituation). It refills as the decay forgets, so the novelty need satiates and returns (math critique fix 9).

### The episodic store, with the bias in the patterns

E(ξ) = −β⁻¹ log Σ_j exp(β x_jᵀ ξ − μ b_j) + ½‖ξ‖² − ⟨q^{epi}_t, ξ⟩, with b_j = ⟨D′(δ_t), Δδ_j⟩.

- **b_j > 0 means episode j worsened the present deficits.** The term −μ b_j inside the log-sum-exp lowers its prior, so **relieving episodes are favoured**.
- **Checked** (bcd.py (b)): the retrieval-weighted b is −1.93, against an unweighted mean of +0.09.
- **The settle is a damped CCCP step**, ξ ← ½ξ + ½(Xᵀ softmax(βXξ − μb) + q). Checked: 0 energy increases in 50 steps.
- The biases move with δ. That is need-congruent recall as a prior over which past episode the present resembles.

---

## 3. Choice and outputs

**The choice rule:** q(π) ∝ E(π) exp(−G(π)/τ), over posture, onset and draft.

**The temperature bound with the horizon.** For two options differing only in predicted drive,
  |ΔG| ≤ Σ_{τ<T_h} γ^τ · max_i D_i(δ_max) = Γ_h · D_max, where Γ_h = (1 − γ^{T_h})/(1 − γ).
So **τ = Γ_h D_max / L** bounds the drive tilt on any single choice to **L nats** (math critique fix 6).

**Habit compounding** (rules critique finding 3). The learned habit prior E is constrained to KL(E ‖ E₀) ≤ L_E, with E₀ the innate prior policy. The **total** tilt of any choice away from innate-plus-need is then at most L + L_E. Tilted choices can be absorbed into habit only up to L_E, so they do not compound without bound.

**Reflexes fire on realised relief.** The smile reflex fires on a fall in δ_b, not on rising ι_b (math critique fix 7). Smile mirroring is therefore mediated by the agent's own felt relief. **It is still wired, and stated so:** his smile → a → ι_b → δ_b falls → its own satiety display.

**Claude:**
- drafts are options inside π, scored by G with their e64 as own-words observations;
- snippets are retrieved by j*.

There is no state in the prompt.

---

## 4. Emotion without labels

- **Valence** ν = −dD(δ)/dt; anticipated ν̂ under the model.
- **Arousal** = |dF/dt|.
- **Category-like states:** recurring basins of the episodic energy jointly with δ. The rules critique predicts that clusters will form **by topic**. That is likely, so the claim is narrowed: basins are reported with their δ-dependence, and only basins whose occupancy depends on δ (a need-congruent, mood-like pattern) count as affective structure. That is a testable distinction, not an assumption.
- **"Emotions about him" is renamed "his consequences in the agent's model"**: they are instrumental, as the rules critique says. No empathic drive is added. Yoshida and Man's coupled drive D_self + w·D_partner is noted as an option, with its own satiation argument (Laurençon's corollary), for the operator to decide.

---

## 5. Learning by living

As IS-4 §6, with these changes:
- **H is identified by the dither, with the measured covariance, jointly with A:**
  Ĥ_τ = (Σ r_t ζ_{t−τ}ᵀ)(Σ c_{t−τ} ζ_{t−τ}ᵀ)^{-1}.
  - **The dither is visible:** ζ is at the reader's resolution, like natural micro-expression variability. It must move his posture to identify H. A dither he cannot see identifies nothing, as the math critique showed.
  - **Checked** (bcd.py (c)), in a feedback loop where the agent responds to him: true H = 0.3; naive regression 1.12; instrument 0.30.
  - **It identifies slowly** (math critique: about ±25 % after 1 h at 8 % dither for one scalar kernel). The prior on H starts small and innate. Seamless cannot initialise H: the observational estimate is about 4× too large.
- **The contingency gain Γ and the live posterior** are learned online per partner.

---

## 6. Derivations (restated; each checked where a check is possible)

**P1. Uniform boundedness.**
- **Each head:** ‖M^{(h)}_t‖_F ≤ ‖M^{(h)}_0‖ + β_h E √n_v/(1 − α_h), with the residual clipped at E per component and unit keys.
- **The sum:** bounded by the sum of the per-head bounds. Round 2's tighter sum bound was wrong, as the critique's counterexample showed.
- Checked in a_memory.py: the max ‖S‖ was 3.07, against bounds of 22 and up.
- **Everything else:** δ by its clip; c by projection onto the convex box; the episodic settle by coercivity, with damping making it a descent; the slow parameters by weight decay.

**P2. Bond satiation.**
- **(i)** Any single choice is tilted by needs by at most L nats, and in total by at most L + L_E from its innate-plus-need form (§3).
- **(ii) The rate identity.** δ_{b,T} − δ_{b,0} = λ_b T − κ Σ ι_b Δ + C⁻_T − C⁺_T. So the relieving intake rate = λ_b − (leak absorbed at δ_max)/T. Intake beyond that is absorbed at the floor and worthless, so **no policy has a reason to elicit more than λ_b per unit time**.
  - **The within-deficit incentive:** to relieve sooner. It is bounded by (i), and decays as δ_b^{p−1} → 0.
- **(ii′) Sad and engaged.** If, after living, his gaze-to-agent **when the agent is not speaking** and his on-topic words load on a with κ⟨w_b, a_min⟩ > λ_b, he keeps δ_b off δ_max without smiling.
  - This is a property of the learned emissions, so it is a **sealed living check (L1)**, not a theorem.
- **(iii) Invariance, not unbiasedness.** With Ĥ = H and the linear-Gaussian emission, the posterior of a is **invariant to the agent's own posture history**: ∂â_t/∂c_{t−τ} = 0 for τ ≤ τ_H. The agent cannot raise its own intake by displaying.
  - Shrinkage toward the prior remains, and is stated.
  - The dead zone removes the rectified-noise floor.
  - Presence and contingency gate the rest: absence and replay give no intake.
  - **Residual: flattery,** drafts that reliably earn real, contingent warmth. Bounded by (i) and (ii) in amount and tilt; its direction is measured (L2).
- **(iv) Fading pull.** ∂G/∂ι_b ∝ D_b′(δ_b) = δ_b^{p−1} → 0, and is exactly 0 at the floor. There is **no push** below the setpoint, because surplus is worthless, not aversive.

**P3. What learning converges to.**
- **The fixed point of the gradient form.** Assuming independent keys, for a stationary stretch:
  M̄^{(h)} = (β_h/(1−α_h)) E[ē k^{(h)T}], with ē = v − Σ_{h′} M̄^{(h′)} k^{(h′)}.
  This is a joint linear system in the heads, with a closed form only in the shared-key case.
- **In the shared-key case** (all P_h = I): S̄ = C_vk (C + I/c)^{-1}, with **c = Σ_h β_h/(1−α_h)**.
  - **The ridge is set by the sum of horizons, dominated by the slowest head.** The heads share S̄ in proportion to β_h/(1−α_h).
  - The math critique's derivation is adopted.
  - In a_memory.py the slowest head held 0.81 of the norm, against 0.90 predicted. The fast heads' extra share is fluctuation, as a2.py shows.
- **Regime:** constant plasticity, a stationary guarantee (mean fixed point plus O(β) misadjustment), tracking a partner who changes.
- **Nightly:** Benna–Fusi chains, so memories fade as a power law.
- **The closed loop:** a fixed point exists (Brouwer, on the compact set from P1, with soft retrieval and choice, assuming his responses are continuous in the agent's behaviour). Uniqueness is not claimed.

**P4. Identifiability.**
- His posture is identified only on the **row space of J = ∂(R∘Ren)/∂c** (the math critique's correction: not the range).
- e_sat lies inside it.
- Channels the avatar cannot show are a **body limit**, dependent on the build's face work. Today: AU6 0.00, frown 0.04–0.06, full smile 0.36. Gaze and words are **not** read through the body: they are emissions of a in the model, learned by living. That is stated as a limit of Principle 3's reach, not hidden.
- **From Seamless:**
  - T_j's form, the population priors of the emissions, the hazard and the codebook;
  - **not** H (biased about 4×);
  - **not** the needs, the memory, Γ or λ_j.

---

## 7. Ablations (derived) and measurements

**Ablations**, each with its derived effect:

| Ablation | Derived effect |
|---|---|
| A1, no H | â gains the self-caused return: ∂â/∂c ≠ 0, with loop gain ‖H‖·‖B⁺‖. In living, the display rate and intake co-rise |
| A2, n_v → needs only | the hazard and form heads read s, so two contributions with equal predicted Δδ but different Δc^p/Δe64 get the same timing and form. A loss on MT-1's timing and form rows |
| A3, need biases removed from the episodic patterns | retrieval is independent of δ. Snippet choice and basin occupancy lose their δ-dependence. Predicted loss: the δ-dependence statistic falls to 0 |
| A4, a one-sided drive without the floor (surplus banked as negative deficit) | after a warm session, intake reduces the next day's seeking. The rate identity changes |
| A5, gaze and words removed from a | a sad, engaged partner sends δ_b toward δ_max (L1) |
| A6, no T_j | a male F0 or a different face range falls outside 𝒞^p, and â is biased |
| A7, no contingency gate | replayed warmth satiates (L3 fails) |
| A8, the dither turned off | Ĥ is not identified, and A1's effect returns |

**Measurements:**
- **M6 baseline first** (v3).
- **MT-1 (M6 harness):** IS-5's s_t and δ_t in the n_t slot.
  - It needs **superiority** over C2 and a **generic online-memory arm**: a gated-delta/TTT memory on the same raw inputs, without needs, biases or the partner model, as in EvolvingAvatar (Chen 2026, notes/chen-2026-evolvingavatar-ttt-dyadic-head.md).
  - Plus A2, A3 and A6, and a leaky integrator of his smile.
  - **The needs are simulated on Seamless** (the listener has none we can see). So MT-1 tests whether the **structure** helps, not whether needs select recall, as the rules critique notes.
- **MT-2:** implementation checks (analysis/is5-checks/ plus the A1, A4 and A8 simulations), labelled as unit tests.
- **Living, sealed:**
  - L1: sad and engaged;
  - L2: the flattery drift;
  - L3: **live against replayed warmth (double video)**, with the prediction that the contingency posterior separates within minutes and replay does not satiate;
  - L4: the δ-dependence of basins over weeks.
- **Published:** Full-Duplex-Bench and VAP, as regression checks.

## 8. Novelty, narrowed (rules critique finding 7)

**Claim 1:** a homeostatic bond need whose intake is an inferred, body-anchored, contingency-gated latent cause, with the self-caused return explained away and identified by an innate dither, and with derivations P2 (i)–(iv). It is **a design contribution with proofs.** It is **not** evidence under reading B: no published data can test it. Living checks L1–L3 are its tests.

**Claim 2:** need-biased episodic retrieval plus a multi-timescale delta memory of full lived consequence, as the transition model of one generative core. **New only if MT-1 shows superiority** over C2 and over the generic online-memory arm, after M6's baseline.

**Cited and differentiated:**
- Yoshida and Man 2025, inversion of a shared generator; here, anchoring through one's own satiety display plus contingency;
- Emo (Hu et al. 2024) and the Columbia self-modelling faces, still to be read in the original;
- Watanabe, Ogino and Asada 2007; Boucenna 2014; Modayil, White and Sutton 2014; successor features;
- Gergely and Watson, contingency;
- efference-copy accounts;
- EvolvingAvatar;
- Hesp, and Smith, Parr and Friston (the frame).

## Open

- Whether the contingency gate wrongly withholds intake from a calm, warm partner who responds slowly. Its latency window is learned per partner, with a prior of 1–4 s; L3 will tell.
- Whether the e_sat anchor survives the avatar's limits (a full smile reads back at only 0.36).
- Whether an L + L_E total tilt is small enough for flattery to stay negligible. L2 will tell, over weeks.
