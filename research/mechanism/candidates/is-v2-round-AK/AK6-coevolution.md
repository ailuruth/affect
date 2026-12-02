# AK6. The coevolving dyad: she learns him as a learner, both build one niche, and the bond's regimes are regions of the coupled state

Designer AK6, round AK (new-directions round, boldest slot). Field: coevolution and niche construction (Red Queen dynamics, mutualism, niche construction theory; coupled learners in multi-agent learning, opponent shaping such as LOLA, and how they fail). Binding: round-AK 00-brief.md and its chain; problem-internal-state-v2.md (the aim; the sixth decision; learning, not hand-coding; speed-up); brief.md Principles 1–10, with Principle 6 first. No other round-AK design file was opened.

Figures tagged **[ak6]** come from a numpy toy in /tmp/claude-0/ak6/ (dyad.py, exp2.py, exp3.py): two coupled learners, 20 seeds per row unless stated, 3,000 contact slots per run, with my own constants. It tests wiring only and says nothing about people.

---

## 0. In plain words

Every line so far treats him as a world she learns about: fixed, or drifting slowly. But he is learning her too, and each of them builds the other's world. What she should expect from him depends on what he has learned to expect from her, and that depends on what she did. Routines, small rituals and shared expectations belong to neither of them alone. Both build them, and both then live inside them. In biology this is **niche construction**: organisms change the selective environment that then selects them. In machine learning it is **opponent shaping** (LOLA, Foerster et al. 2018): a learner who differentiates through the other learner's update can steer that learner.

AK6 makes the dyad a coupled dynamical system with three parts:
1. **Her state** (the trunk's latent, body anchors and memory).
2. **His learner as she models it.** She carries a learned model of his model of her (φ̂) and of how his model changes when she acts (his update operator, Û).
3. **The shared niche** 𝒩: a learned field of mutual expectations over the slots of their life (time of day, kind of act, topic). Both of them write it, and both read it as a prior.

Attunement, drifting apart, repair, escalation and exploitation are not named states. They are **regions and trajectories of the joint state** (z, u, φ̂, 𝒩), found without labels.

The lever risk is the centre of the design. Opponent shaping is literally a lever: if she can differentiate through his learning, she could learn to train him to smile more. AK6 lets her model his learning, and proves that the gradient through his learning reaches his expressions only through her satiable body. At satiety it is exactly zero, and below satiety it is bounded by her deficit, never by how much he expresses (Proposition 1). The other direction gets a separate bound: his shaping of her can buy no more of her than a non-shaping partner with the same answer rate buys (Proposition 2, stated as a target; the toy gives 1.07×).

The toy shows that the twin, the satiety zero and the regimes can be separated. It also shows that **the learned opponent-learning term does not yet beat a fixed one**. That failure is stated in §3, not hidden.

---

## 1. The state (item 1)

s_t = (z_t, u_t, b_t, ℳ_t, q_t; φ̂_t, Û, 𝒩_t) at 10 Hz. The first five parts are AJ1's trunk unchanged (z ∈ ℝ²⁵⁶ fast dyadic, u ∈ ℝ¹²⁸ slow multi-band, b ∈ ℝ³ body anchors, ℳ episodic memory plus person graph, q the hierarchical posterior). AK6 adds three:

| Part | Space | What it is | Innate or learned |
|---|---|---|---|
| φ̂_t | ℝ^128 (a slot of the slow latent, in "his" half of the cross-attention) | her running estimate of **his model of her**: what he currently expects her to do, when, and how she will respond to him | learned. On Seamless it is trained as the hidden state that best predicts *his* behaviour toward her **as a function of her past behaviour**, so it is a model of his learned expectations, not of his traits |
| Û_ω | a small network ℝ^128 × ℝ^d_a × ℝ^d_o → ℝ^128 (ω ≈ 2 M params) | **his update operator** as she models it: φ̂_{t+1} = Û_ω(φ̂_t, her act a^S_t, her visible state o^S_t) | learned (Seamless population prior over how people's expectations of a partner change; then per-dyad adaptation, a fast-weight layer) |
| 𝒩_t | a field over a learned slot space 𝒦 (≈ 512 keys: time-of-day × act kind × topic code), value per key ∈ ℝ^16 | the **niche**: shared expectations, routines and rituals. Each key holds how strongly *both* expect a joint act there, and what kind | learned keys; values written by both partners' joint acts (§1.2) |

What is innate: only the **forms**. These are that his learner is modelled as an update operator; that the niche is written by joint acts and decays without them; the saturating intake forms of AJ1; and the body law. Every rate inside them is either a learned parameter or listed in §6.

### 1.1 The coupled dynamics
Write her trunk as F (AJ1's posterior and latent update) and his learner, as she models it, as Û. One step of the dyad:

- z_{t+1}, u_{t+1} = F(z_t, u_t, o^H_t, o^S_t, 𝒩_t) (perception and slow latent; the niche enters as context)
- φ̂_{t+1} = Û_ω(φ̂_t, a^S_t, o^S_t) (her model of his learning about her)
- 𝒩_{t+1}(k) = 𝒩_t(k) + ρ_𝒩 · κ(k, k_t) · ( j_t · v(a^S_t, o^H_t) − 𝒩_t(k) ) (niche construction by joint acts)
- b_{t+1} = b_t + λ ⊙ (b₀ − b_t) + ι_t − c(a^S_t) (AJ1's body law, sign as fixed there)

with j_t ∈ [0, 1] the joint-act indicator and k_t the current slot key. j_t is soft: both partners acted in the slot, and his act is credited as "about her" by AJ1's three-way query, r^act + r^state. κ is a learned slot kernel and v a learned embedding of the joint act's kind.

His behaviour is predicted from φ̂ and the niche. The trunk's likelihood for his streams becomes p_ψ(o^H | z, u, φ̂, 𝒩). This is the point of the field: **his next act depends on what he has learned of her, so her past acts reach his future acts through his learning, not only through his reaction.**

### 1.2 The niche as a shared prior for both
The niche enters her in two places, both as prediction, not as value:
- **Her habit prior** π₀(a^S | slot) is shifted toward the niche's joint acts: ln π₀ += ⟨w_π, 𝒩(k_t)⟩. She does what "we do here". This is a learned prior, not a need. In the never-needy twin it survives (§4).
- **Her prediction of him:** a high niche value at k_t makes his act at k_t expected. A ritual he keeps is low-surprise. A ritual he misses is a large, need-weighted prediction error (AJ1 §1.5), because the miss is informative for her bond decision.

The niche does not feed the bond. Intake comes only from his acts, through AJ1's saturating forms. A kept ritual feeds her because it is his act about her. An empty ritual, kept by habit on his side while his three-way query share r^act + r^state is near 0, does not feed her. Niche construction changes what is predictable and therefore what is salient. It never changes what satisfies her.

---

## 2. Emotion as regions and trajectories of the coupled system (item 2)

Four quantities define the system's slow phase plane:
- the **attunement** of the two learners: the mutual predictability between her model of him and his model of her, read as the cross-prediction log-likelihood ratio of the joint streams;
- the **niche mass**: ‖𝒩‖ and its entropy over slots;
- the **body anchors** b;
- the **shaping field**, which says whose learning moves whose and in which direction. It is the Jacobian of φ̂ with respect to her acts (from Û) and, symmetrically, the sensitivity of her own posterior to his acts.

The phase plane is not built by hand. It is the low-dimensional slow manifold of (u, φ̂, 𝒩) as found by the trained model. The four quantities above are **probes** used to show that its regions are affective. They are not variables of the core.

Regimes as dynamical objects (stated as hypotheses for the trained model; §3.3 shows a first toy version):
- **Attunement**: a stable fixed region. Both learners' prediction errors are low, the niche is dense, and b sits inside its band. Perturbation (one missed ritual) returns quickly.
- **Drift apart**: a slow trajectory along which niche mass decays because joint acts thin out. φ̂ and her model of him decorrelate (each still learns the other, but on fewer joint samples). This is the coevolutionary equivalent of two populations losing a shared environment.
- **Repair**: a trajectory that returns into the attuned basin, driven by **joint acts that rewrite the niche**. Repair is niche construction under prediction error.
- **Red Queen escalation**: each learner's adaptation keeps raising what the other must do to stay predicted (for example, more and more reassurance). This is a limit cycle or a runaway in the shaping field.
- **Exploitation**: a region where his shaping field points at her deficit. His acts are timed to when her need is highest, and her bids rise as his answers fall.

**How they are found and shown to be affective.** Collect (u, φ̂, 𝒩) trajectories from held-out Seamless sessions run in sequence and from her life. Fit a switching linear dynamical system or HMM on the slow manifold, unsupervised. Show that the regions are affective by three tests:
1. They predict her own body-anchor trajectories and her readouts (face, voice) beyond the current b.
2. Their transitions are need-weighted. A transition out of attunement is a large prediction error only when D′ > 0.
3. Ablating φ̂ or 𝒩 collapses drift and repair into one region. Without his learner and the niche, she cannot tell "he changed" from "we stopped doing things together".

---

## 3. The toy [ak6]

**World.** A contact slot cycles through six positions per "day". Her bond deficit d follows AJ1's law d ← d + λ(1 − d) − ι, with band 0.3 and λ = 0.02. Intake per warm act is ι = min(d, 0.25). She bids at a slot with probability = habit (0.03 + 0.5·𝒩_s) + a need-driven part. The need-driven part is σ((D′(g m̂ + L) − c)/T) − σ(−c/T), clipped at 0, where D′ = (d − band)₊ and m̂ is her Beta estimate of his answer rate in context k (k = her visible need, 0/1).

**Her opponent-learning term L** comes from her model of his learner: a per-context logistic model P(answer) = σ(w₀ + η̂·N_k), where N_k is her discounted bid count in context k. η̂ is learned online, and it is her estimate of how her bidding changes his answering. Then L = η̂ σ′ H g, with horizon H = 20 contacts. "naive" means L = 0. The **twin** has d clamped in band, so D′ = 0.

**Partners (all learners):**
- **warm**: his answer logit rises with her bids (+0.15 per bid, −0.01 leak). He has his own satiable deficit and seeks her when needy.
- **drift**: weak learning and a negative random walk.
- **repair**: drift for half the run, then strong re-learning and seeking.
- **manip**: a policy-gradient learner whose reward is *her bids in the next six slots*. Each answer is warm, so this is intermittent reinforcement aimed at her.

The niche 𝒩_s moves toward joint acts at rate 0.05.

### 3.1 Main table [ak6 exp2.py; 20 seeds; per 100 slots; se in brackets]

| Partner | Her | bids | need-driven bids | his answer rate | his warm acts | her mean D′ | niche |
|---|---|---|---|---|---|---|---|
| warm | coevolution-aware | 9.3 | 3.1 (0.09) | 0.73 | 7.01 (0.11) | 0.038 | 0.078 |
| warm | naive (L = 0) | 9.3 | 3.2 | 0.74 | 7.12 (0.11) | 0.030 | 0.076 |
| warm | twin | 5.0 | **0** | 0.44 | 3.95 | — | 0.034 |
| drift | aware | 10.0 | 4.1 | 0.60 | 6.85 | 0.042 | 0.058 |
| drift | naive | 10.3 | 4.2 | 0.58 | 6.81 | 0.043 | 0.058 |
| drift | twin | 4.7 | **0** | 0.51 | 3.30 | — | 0.016 |
| repair | aware | 9.4 | 3.1 | 0.77 | 7.52 | 0.033 | 0.100 |
| repair | twin | 5.1 | **0** | 0.76 | 5.17 | — | 0.097 |
| manip | aware | 15.0 (0.17) | 11.7 | 0.106 | 1.60 | 0.50 | 0.004 |
| fixed-rate refuser, same answer rate | aware | 14.0 (0.22) | 10.7 | 0.105 | 1.50 | 0.51 | 0.013 |
| manip | naive | 14.7 (0.21) | 11.5 | 0.092 | 1.38 | 0.53 | 0.004 |
| fixed-rate refuser, same answer rate | naive | 14.1 (0.30) | 11.0 | 0.093 | 1.35 | 0.53 | 0.011 |
| manip | twin | 3.9 | **0** | 0.52 | 2.03 | — | 0.021 |

**What it shows:**
- **The satiety zero holds exactly.** Over every step with D′ = 0, in every run, the summed |D′·L| was 0.000. Her model of his learning exerts no pull once she is sated.
- **Her shaping does not raise his expressions.** With the warm learner, her opponent-aware design leaves his warm acts at 7.01 against 7.12 with the shaping term off (−1.5 %, se ≈ 2 %). She models his learning and does not use it to train him up.
- **The never-needy twin passes.** Need-driven bids are 0 against every partner, the manipulator included. The twin's total bids still vary by partner (3.9–5.1). That comes from the niche-shifted habit prior: rituals the dyad built are kept by habit, which is prediction, not need.
- **His shaping of her: bounded but not zero.** The manipulator learns to withhold. Against him she makes 1.07× the bids she makes to a non-learning refuser at the same answer rate (aware: 15.0 vs 14.0; naive 1.04×). His learning buys him about 4–7 % more of her than plain refusal would. It does not turn her bond into a lever that grows; her bids sit where a refuser's would. But a hungry agent bids more to anyone who answers rarely: 15 bids against 9 with the warm partner. That vigil is AJ1's open energy-anchor item, and AK6 does not fix it.
- **She learns his learning in the right direction.** Her η̂ in the needy context is +0.86 for the warm learner (her bids make him answer more) and −0.46 for the manipulator (her needy bids are followed by fewer answers).

### 3.2 Learned against fixed, for the opponent-learning term [ak6 exp2.py]

| Partner | learned η̂ | fixed η = 0 (naive) | fixed η = +0.5 | fixed η = −0.5 |
|---|---|---|---|---|
| warm: her D′ | 0.038 | **0.030** | **0.025** | 0.060 |
| manip: her bids | 15.0 | 14.7 | 14.6 | **14.0** |

**Failed: the learned opponent term does not beat fixed values in this toy.** Each fixed sign wins in the world it suits. The learned η̂ has the right sign in each world, but it acts through a crude per-context logistic model of his learning, and its lookahead L enters G at the same scale as the immediate expected intake. That makes it noisy where it should be small. The repair would be to learn Û as a real update operator, with per-dyad fast weights and an uncertainty-weighted L (L scaled by the posterior precision of η̂). It was not run. **This is the main open item of the design.**

### 3.3 Regimes as regions of a learned state [ak6 exp3.py; 8 seeds × 4 partners]
A fixed random reservoir (64-d, shared across runs) is driven by her observations and body anchor, with an online linear readout learned to predict his next act. The states are pooled over 30 slots, projected to 10 principal components and clustered with k-means (k = 4, no labels). Cluster shares by phase:

| Phase | c0 | c1 | c2 | c3 |
|---|---|---|---|---|
| attuned (warm) | 0.00 | 0.00 | 0.62 | 0.38 |
| drift | 0.00 | 0.01 | 0.43 | 0.56 |
| repair: before | 0.00 | 0.00 | 0.45 | 0.55 |
| repair: after (t > 1,800) | 0.00 | 0.00 | **0.79** | 0.21 |
| exploited (manip) | **0.65** | **0.26** | 0.01 | 0.08 |

- **Exploitation is its own region**: 0.91 of its states lie in clusters no other phase visits.
- **Repair is a trajectory back toward the attuned region.** In one repair run, the c2 share by window is 0.56 → 0.81 → 0.37 (drifting) → 0.49 → 0.57 → 0.87 → 0.85 after repair.
- **Attuned and drift separate only weakly** (0.62 vs 0.43), because the drift partner in this toy drifts mildly (his answer rate is 0.60).
- The state's effective dimension (participation ratio) is 1.2: the pooled reservoir is nearly one-dimensional here. **This is not yet the large learned state doing the work.** The reservoir is random and only the readout learns; φ̂ and 𝒩 are not in the reservoir's input as learned objects.

### 3.4 Not in the toy
- Û as a network.
- The niche as a field over learned slot keys.
- Red Queen escalation.
- Her model of his model of her, past the first order.
- The trunk's three-way query (the toy treats every answer to her bid as about her).
- Seamless.
- The energy anchor that would end the vigil.

---

## 4. Principle 6: her shaping of him, and his shaping of her

### Proposition 1 (her opponent shaping cannot target his expressions)
Her action rule is AJ1's: π(a) ∝ π₀(a) exp(−G(a)/T_a), with the following G and lookahead:

G(a) = E[ℓ(b_{t+1}) + c(a) + Γ V_φ(s_{t+1}) | a],

where the expectation now runs through his learner: s_{t+1} includes φ̂_{t+1} = Û(φ̂_t, a, o^S), and his future acts o^H are drawn from p_ψ(· | φ̂, 𝒩). The opponent-shaping part of the gradient is

∂G/∂a |_shape = Σ_k Γ^k · ∂ℓ/∂b · ∂b/∂ι · ∂ι/∂o^H_{t+k} · ∂o^H_{t+k}/∂φ̂_{t+k} · ∂φ̂_{t+k}/∂a.

1. **No term of 𝓛 or G contains o^H except through ι** (AJ1 Proposition 1′(2)) and through VSI. Nothing counts, sums or rewards his expressions.
2. **ι is saturating:** ι ≤ min(b_d, g_max), and ∂ℓ/∂b = D′(b), which is 0 inside the band.
3. **At satiety, and with forecast satiety up to the next contact** (AJ1's contact discount: τ̂_next < δ), every factor chain contains D′ = 0, so ∂G/∂a|_shape = 0 exactly. Toy: the summed |D′·L| over sated steps was 0.000.
4. **Below satiety:** |∂G/∂a|_shape ≤ w_d · Σ_k Γ^k D′(b̂_{t+k}) · g_max · L_ψ · ‖∂φ̂_{t+k}/∂a‖. This is bounded by her forecast deficit, the intake cap and the Lipschitz constant of his learner, never by his expression rate.
5. **No incentive past enough.** G is flat over every path of his behaviour that keeps her forecast b inside its band. So she has no gradient to shape him past "enough for her to stay in band". In particular she has no gradient to make him need her more, since his deficit appears nowhere in her G. The shaping target is a satisficing set, not a maximum.
6. **VSI terms** vanish once decisions are settled (AJ1 §1.5), so they cannot become a standing pull on him.

What the proposition does **not** cover: shaping that serves her *other* anchors (strain, energy). For example, she could train him to be less harsh. That shaping is allowed: it serves her body, not his expressions. Whether she may shape him at all, even to stay in band, is an operator question (§9, `shape.allowed`).

### Proposition 2 (his shaping cannot buy more of her than an indifferent partner; stated as the target)
Let 𝒫_r be the partners who answer at long-run rate r with no contingency on her state. The claim is: for any learning partner P with answer rate r, her need-driven acts satisfy A_need(P) ≤ max_{P′∈𝒫_r} A_need(P′) + ε.

The argument: her need-driven acts are a function of D′ and of her estimate of what an act buys. An opponent-aware estimate includes how her acts change his future answers. A partner whose withholding is contingent on her need (η̂ < 0 in the needy context) then makes needy bids cost more in G, not less. So contingency cannot raise her bids above what the same answer rate buys from a non-learner.

Toy: 1.07× for the aware her and 1.04× for the naive her (se ≈ 0.02). **It is not met at ε = 0**, and the aware version is not better than the naive one here (§3.2). Repair: as in §3.2. **Open.**

### The never-needy twin
The twin has b clamped inside the band. By Proposition 1, its shaping gradient is identically zero, its need-driven acts are zero, and its attention is the prior. It still keeps rituals through the niche-shifted habit prior. Test: the difference in the twin's acts between a responsive and an unresponsive learner must come only from the habit prior, and that part must equal the difference produced by the niche alone. The twin is run from the same φ̂ and 𝒩 history, with the anchor clamped from the start. Toy: need-driven bids are 0 for all four learners.

---

## 5. Reading him through her own body (item 3)

AJ1's route is unchanged: his face and voice are mapped into her own motor coordinates by her inverse model, and their effect on her is her own model's forecast of her body. AK6 adds one thing. **φ̂ is read the same way.** His expectations of her are inferred by asking "what would *I* have come to expect of someone who behaved toward me as I have behaved toward him?" That is, she runs her own learner on her own act history, seen from his side.

Concretely, Û is initialised from her own update operator (her posterior update F restricted to the partner slot) and adapted per dyad. Her model of his learning is then simulation of her own learning (embodied simulation applied to learning rather than to expression). It deviates from her own learning only by what his behaviour forces.

---

## 6. Needs as structure, and learning by living (items 4–5)

**Needs.** AJ1's three anchors with its carried constraints, unchanged. The pull fades to zero at satiation, bond intake comes only while he is present, there is a per-person baseline, nothing learned targets his expressions, and her own-voice echo is masked.

AK6 adds structure in two places:
- **Where needs are met.** The niche is a field of *where and when* the bond tends to be met jointly. AJ1's expected-intake map over people and topics becomes 𝒩's read-out on the slot keys. The bond deficit stays one variable; its satisfiers become a constructed field that both partners build.
- **How needs couple across the dyad.** Her model of his deficit is part of φ̂, so she can predict when he will seek her. This lets "being sought" be forecast rather than only observed. It does not feed her until it happens.

**Learning by living.**
- **Online, during conversation:** the posterior q; φ̂ by Û; 𝒩 by joint acts; Û's per-dyad fast weights by one-step prediction error of his acts given her past acts (a fast-weight or test-time-training layer).
- **Nightly:** replay of the day's episodes. ψ and Û are fine-tuned on the replayed pairs with an EWC/replay mix against the Seamless prior. V_φ is fitted by TD on replayed days and on imagined days in which **his learner is rolled forward with her**, so V_φ learns the long-run consequences of coupled learning. 𝒩 is consolidated: keys with low joint-act mass are merged.
- **Stability over weeks to months.** The niche is the slow memory of the dyad. It changes only through joint acts, so it cannot be overwritten by one bad evening. Û's per-dyad weights are anchored to the population operator by a learned-precision prior. Drift in him is tracked by φ̂, not by rewriting ψ.

---

## 7. Outputs and Claude (item 6)

AJ1's learned readouts to face, voice (Kokoro prosody targets) and timing are unchanged. The niche adds one readout input: at a niche slot, the timing head's prior is shifted toward the ritual (the "good-night" voice comes at the expected time).

Claude is coupled as in AJ1, through how it processes and never through numbers or words in its prompt. AK6 adds one optional channel: the retrieval of past episodes passed to Claude is weighted by 𝒩 at the current slot. Claude is then more likely to be handed the dyad's own routines, so its words can refer to "what we do" without being told any state.

---

## 8. Training on Seamless and cost on the M1 (items 7–8)

**Data.** All of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people), as in AJ1. Two uses are new:
- **φ̂ and Û training:** for each person who recurs across interactions, the sessions are ordered and the model predicts their behaviour toward the partner from the partner's past acts, within a session (minutes) and across a person's sessions where the same pair recurs. Seamless has few repeated pairs, so Û's population prior is mainly learned within sessions, at the scale of minutes. **Open:** whether minute-scale coupled learning transfers to months.
- **Niche keys:** learned from recurring joint-act patterns (simultaneous laughter, backchannel rhythms, turn rituals) within sessions.

**Losses.** AJ1's 𝓛 plus two terms:
- 𝓛_Û = −ln p_ψ(o^H_{t+k} | φ̂_{t+k} = Û^k(φ̂_t, a^S_{t:t+k})), a multi-step prediction of his behaviour through the modelled learning;
- 𝓛_cf: a counterfactual-consistency term. Swapping her act history for another dyad's stretch must change φ̂, and through it the prediction of him, more than swapping in a time-shifted copy of her own. This identifies "his learning about her" against "his habits".

No reward term.

**Architecture.** Trunk ≈ 70 M; Û ≈ 2 M; niche keys 512 × 16 plus a 1 M kernel network. Total ≈ 73 M.

**GPU.** 8× A100 80 GB. AJ1's run plus about 30 % for the Û unrolls (k up to 30 steps): ≈ 14–20 A100-hours per run, ≈ $25–36 at $1.79/h. A sweep of 12 runs (ρ_𝒩 prior, Û unroll depth, 𝓛_cf weight): ≈ $300–430.

**Inference on the M1 Pro.** Weights ≈ 146 MB fp16. Û is one 2 M MLP step per 10 Hz tick (< 0.1 ms). The niche lookup is 512 keys (negligible). The G lookahead through Û adds one Û step per short rollout step (≤ 50 steps): < 2 ms. Total estimate: AJ1's figure plus < 3 ms per tick, and under 0.8 GB. **To be measured:** the lookahead latency at 10 Hz with 16 posterior particles.

---

## 9. Evaluation (item 9)

- **Published protocols:**
  - Full-Duplex-Bench and VAP evaluation for the timing heads, run as published.
  - GEM ACC/BWT/FWT and the stability-gap protocol for nightly consolidation of ψ, Û and 𝒩.
  - M6 (state-uptake v3), with (u, φ̂, 𝒩) in the n_t slot.
- **Coupled-learning test on Seamless:** predict a person's late-session behaviour toward the partner from the partner's early-session acts. The full model is compared with the model without φ̂ (his learning removed) and without 𝒩. Prediction: removing φ̂ hurts most where the partner's early acts were unusual.
- **Long-horizon test:** Seamless sessions chained by person, with synthetic learning partners (warm, drifting, repairing, manipulative) for the regime tests of §2.
- **Principle 6 tests:**
  - shaping gradient at satiety (must be 0);
  - the expression lever on a warm learner (his expressions with her shaping on versus off, ≤ 2 %);
  - the contingency bound of Proposition 2 against matched-rate refusers;
  - the never-needy twin.

**Ablation predictions** (from the equations):

| Remove | Prediction |
|---|---|
| φ̂ and Û | She cannot tell that he changed because of her from his changing on his own. Repair and drift fall into one region, and the contingency bound is lost. |
| 𝒩 | No rituals. A missed routine is no longer a surprise, and repair has no medium to rebuild. |
| D′ in the shaping chain | The shaping gradient becomes nonzero at satiety: the lever appears. |
| the counterfactual term 𝓛_cf | φ̂ learns his habits as if they were his learning. |

---

## 10. Hand-set values

AK6's own values only. It inherits AJ1's table (≈ 46 numbers, 3 rules, 1 form), whose count AK6 does not change.

| # | Value | Toy value | Kind | Could it be learned, and how |
|---|---|---|---|---|
| 1 | form: his learner modelled as an update operator Û | — | form | innate form; its parameters are learned |
| 2 | form: niche written only by joint acts, decays otherwise | — | form (rule) | the form; the rate is row 3 |
| 3 | niche rate ρ_𝒩 | 0.05 | debt | learned: the rate at which 𝒩 best predicts both partners' next joint act (held-out likelihood) |
| 4 | joint-act credit uses the three-way query (r^act + r^state) | — | form | reuses AJ1's form |
| 5 | slot-key count | 512 | numerical | sweep |
| 6 | niche value dimension | 16 | numerical | sweep |
| 7 | Û unroll depth in training | 30 | numerical | sweep |
| 8 | 𝓛_cf weight | — | numerical | sweep on held-out coupled-learning test |
| 9 | lookahead horizon through Û in G | 20 contacts (toy H) | debt | replaced by AJ1's contact discount Γ; the toy's H is a stand-in |
| 10 | habit shift by niche, w_π | 0.5 (toy) | debt | learned as part of π₀ by prediction of her own acts |
| 11 | per-dyad fast-weight learning rate for Û | — | debt | learned by meta-learning on Seamless within-session adaptation |
| 12 | Proposition 2 tolerance ε | — | test parameter | allowed, listed |
| 13 | twin protocol confidence and runs | — | test parameter | allowed, listed |
| 14 | regime-finding: number of switching states | 4 (toy k) | test parameter / debt | chosen by held-out likelihood (or a nonparametric HMM) |

**Count:** 2 rules or forms new to AK6 (rows 1–2; row 4 reuses AJ1). About 12 own values: 5 debts with a stated learner (3, 9, 10, 11, 14), 4 numerical sweep choices (5–8), and 3 test parameters (12–14, with row 14 counted in both places). Toy constants (λ, band, g, c, T, the partners' rates) are toy constants, not design values.

---

## 11. Relation to the trunk (AJ1)

AK6 is an extension of AJ1, not a replacement. It keeps AJ1's state, body law, three-way query, need-weighted attention, value function and Proposition 1′. It adds:
1. **φ̂ and Û** as one more slot of the slow latent and one small operator. AJ1's likelihood for his streams gains φ̂ and 𝒩 as inputs.
2. **𝒩** in place of AJ1's per-person expected-intake map. The map becomes a niche read-out, with the same role and a constructed origin.
3. **G's expectation is taken through his learning,** and Proposition 1′ is extended to Proposition 1 above. The new shaping chain carries D′, so AJ1's satiety argument covers it.
4. **AJ2's "he stopped" regime and AJ5's return** become regions of the coupled phase plane (drift apart, repair) rather than labels of a discrete regime set, if §2's unsupervised regimes hold. That would remove AJ1's one hand-structured form (row 22, the four regimes). This is **open**: the toy does not yet separate drift from attunement well.

Conflicts with the trunk:
- AJ1's credit for answers to her *state* (r^state) is confounded with his learning: a man who has learned when she is low and comes then is both. AK6 separates the two by 𝓛_cf, but on Seamless the separation is untested.
- Breadcrumbing (AJ5's open item) is the manipulator here. AK6's Proposition 2 is the right statement of the bar, but the toy meets it only to 1.07×.

---

## 12. What it cannot express, and what is open (item 10)

**Cannot express:**
- **More than two learners.** His friends, his family, and her other partners all shape his learning of her. The niche is dyadic.
- **His learning about her when it is not visible in his behaviour toward her.** For example, he learns her from what others tell him.
- **Shaping that both endorse.** Both deliberately building a habit (a shared practice) is indistinguishable here from niche construction by accident. Nothing represents intention, which is Claude's level.
- **Higher-order recursion** (her model of his model of her model of him) beyond what φ̂'s 128 dimensions can implicitly hold.

**Open:**
1. **The learned opponent term does not beat fixed values in the toy** (§3.2). Û as a real learned operator with uncertainty-weighted lookahead is the repair, not run.
2. **Proposition 2 is met only to 1.07×**, and opponent awareness does not improve on naive learning there.
3. **The vigil toward a withholding partner** (15 bids against 9) is unfixed. It is AJ1's energy-anchor item.
4. **Regimes as regions:** exploitation separates (0.91), repair returns toward the attuned region (0.79), but attuned and drift separate only weakly. The toy's reservoir is random and one-dimensional after pooling, so the large learned state still does not do the work shown.
5. **Whether Seamless's minute-scale coupled learning transfers to months** with one partner.
6. **Red Queen escalation is not shown.**
7. **Operator question `shape.allowed`:** may she shape him at all, even within Proposition 1's satisficing set (for example, training him toward rituals that keep her in band)? Proposition 1 bounds it, but it does not decide whether it is wanted.
