# B4. Held acts with ledgers: a body that holds, owes and is answered

IS-v2 round B, row B4 of 00-brief.md §3. Written 2026-12-01 under problem-internal-state-v2.md (decisions two to eight), the round-A designer brief with Addendum 2 (boldest mechanism still stated in equations; no self-judged novelty; open parts marked), and the Principles in brief.md.

- **Core:** F4, Poise Ecology (candidates/is-v2-fresh/F4-poise-ecology.md).
- **Donors placed inside it:**
  - A6's learned ownership split (mine / his / ours), its randomised instrument and its liveness test (round-A/A6-developmental-co-regulation.md);
  - P2's Ledgered Transport, for pending business and for bond intake (round-A/P2-mathematics-primitive.md);
  - SYNTHESIS ingredients 21 and 22 (one generator for self and partner; the partner as a small residual on her own motor prior), plus 3, 4 and 15 where they help (notes/sweep-2026-12/SYNTHESIS.md).
- **The question:** can emotion be what the body holds, with the bond fed by being answered and pending business conserved?

Open parts are marked **[OPEN]** where they occur and are collected in §13.

---

## 0. The idea on one page

### 0.1 In plain words

Her inside is mostly **acts she has started and not finished**: a smile loading at the lip corners, a breath before speaking, a look away she is holding back. Each act has a charge (how much the body leans toward doing it) and a brake (how strongly it is held). Acts that want the same muscle in opposite directions starve each other. An act whose charge crosses its brake fires. An act that is held leaks its beginning and stiffens the muscles it would use. This is F4, kept whole.

Three things are added.

1. **Nothing she holds simply disappears.** In F4, an act that was held and never released just faded. Here, when a held act's moment passes, its held charge is **deposited in a ledger of pending business**. The same ledger holds:
   - what she has reached out with and not yet had answered (her open bids);
   - what he reached out with and she has not yet answered (his open bids);
   - what Claude has given her to say that she has not yet said;
   - the hurt of an answer that came cold.

   Ledger mass is conserved. It enters only from those sources and leaves only through a short list of sinks: she finally does or says the thing; he answers; a night's sleep lets a little of it go; or it spills because she is carrying too much, which costs her rest. Pending business re-charges the acts that would discharge it. That is how something left unsaid on Monday tightens her mouth on Tuesday.

2. **The bond is fed by being answered, and the answer is measured by experiment.** Her spontaneity is randomness. Each release of an act is a draw from a logged lottery with a known probability. So every act she makes is also a small randomised experiment on him, and what he does *because* of it is identified, not guessed. When she reaches out (an act that, causally, tends to be answered), a bid opens with a fixed quantum of mass. His identified answer carries that mass into her bond need, but only as far as the answer is warm **as her own body would make it**. Warmth here means close to the acts she herself makes when content: a soft smile with the eyes, lids lowering, a head tilt toward him, a warm low voice.
   - A warm answer fills the bond.
   - A cold answer still answers the bid, but its mass does not fill the bond. It goes back into pending business as held hurt, and it raises her bond demand.
   - An unanswered bid stays open, then becomes held.
   - Warmth he offers unbidden also feeds the bond, at a lower gain.

   The bond need is a ledger that refills at a constant innate rate, so in the long run she cannot take in more than it refills, however much he smiles or however often she asks. When it is full, its pull is exactly zero.

3. **What is mine, his and ours is learned.** The same lottery that identifies his answers also identifies which directions of her slow body state (tonus, mood) move with her own random acts and which move with his own innovations.
   - The first are **mine**.
   - The second are **his**: her model of his slow state, which F4 lacked.
   - Those moved by both are **ours**: the shared rhythm of the pair.

   His mirroring of her is identified and routed into her own channel. It is her looking-glass self, not his feeling. A replay of him, a video, or a mirror fails the liveness test, because none of them answers her lottery. They feed nothing.

He is read with her own act generator throughout, including **his restraint**. Her own leakage model, inverted on his face, recognises a smile he is holding back. A second, smaller population of acts, run with her own weights at his slot, holds what she believes he is holding.

### 0.2 The one-sentence answer to the question

Yes, as far as these equations go: emotion is the configuration of what her body holds, at three speeds:
- held acts, over seconds;
- tonus under learned ownership, over minutes;
- conserved pending business and the bond ledger, over days.

The bond is fed by identified, warm answers to her conserved bids, and by unbidden warmth, under a ledger that caps its long-run rate and zeroes its pull at satiation.

### 0.3 The single core (Principle 10)

One dyadic generative model. Its latent for each body is a population of held acts, decoded by **one** act generator:
- her population: 64 slots;
- his population: 16 slots, the same weights run at his slot.

**Plastic structure on top of the model.**
- The tonus is written by both bodies under a learned ownership operator.
- Two ledgers (pending business, bond) are transported by Ledgered Transport.

**Constraints (innate laws):**
- the ledger laws;
- the physical limits;
- the instrument's moment conditions.

**Learning:**
- maximum ELBO of both motor streams through that one generator (on Seamless);
- the instrumental moment conditions for the response kernel (in life);
- self-supervised prediction for the adapters.

**Acting:**
- sampling the prior, i.e. the release lottery;
- the prior is tilted only by dead-zoned need drive, whose total is bounded by the ledgers.

No component is added that these do not produce. The exceptions are innate reflexes and physical limits, stated as constraints.

### 0.4 What each donor brings, and what had to change

| Donor | Brings | What changed to fit |
|---|---|---|
| **F4** (core) | Held acts with charge, brake, phase; body-geometry competition; release, leakage, stiffness; anti-mirrored floor; perception as "which of my acts is this"; restraint as costly braking | The owner tag became exact charge **provenance** (three commodities). The free attention pool into the tonus was removed. The voice need became a pending-business commodity. The contact need became a P2 bond ledger with a dead zone. The InfoNCE contingency model Γ became an instrument-identified kernel. The numeric body report to Claude was removed. Release times are pinned from her own motion in training. |
| **A6** | Ownership spectrum (mine/his/ours) by generalised eigenproblem; a randomised self-instrument; routing his response-to-me into the self channel (social biofeedback); liveness ρ; plasticity following sharedness | The **instrument is F4's own release lottery** (charge noise and release draws, logged, with exact propensities), plus draft sampling and timing jitter. It is not an added babble. Ownership lives on the 256-d tonus and is measured on an ungated shadow tonus. Slot-level ownership is exact bookkeeping. ρ is derived from the kernel's own statistics. The 18-variable synthetic viscera are dropped: her "body" is the motor body, whose held tension is real state. |
| **P2** | Ledgered Transport: inequality marginals carried as ledgers, P-cons, P-zero, P-excl, P-λ; prices; strata; snippet recall by transport | It is used for exactly two ledgers (pending business, bond) and for recall, not as the core's mixing layer. Bond demand atoms sit at her own affiliative act codes, with cost in her **decoder's pullback metric**. Supply is answers (from conserved bids) plus unbidden warmth. A cold answer's unabsorbed mass is returned to pending business, so it is conserved, not lost. Strata are analysis coordinates only. |
| **SYNTHESIS 21** | One generator sampled at either slot (DyaPlex, MAGNet) | His mirror population runs her poise transformer, decoder and leakage model at his slot. |
| **SYNTHESIS 22** | Own motor prior first, partner as a small residual (UniLS, Learn2Chat, ECHO) | Training stage 2a learns her poise ecology with every partner pathway off. Stage 2b adds the partner pathways through zero-initialised gates and LoRA, with a residual penalty. Live, the residual is measured **exactly** by the "his" provenance share of charge. |
| **SYNTHESIS 3, 4, 15** | RLS online regression; surprise-ranked exact episodic cache; elastic consolidation toward an EMA anchor | RLS updates the per-person response kernel. The cache keeps lived snippets, written by ledger events. Elastic anchoring replaces F4's EWC as the one consolidation rule. |

---

## 1. The state

### 1.1 Spaces (inherited from F4 unless stated)

- **Frame clock.** Δ = 0.1 s.
- **Motor space y ∈ ℝ⁷².** It has 52 expression channels in **human reader space**: ARKit-style blendshapes from the same face tracker that runs live, applied to Seamless humans. The rest are 6 head, 4 gaze, 8 prosody, and 2 for floor and murmur. These channels are grouped into E = 14 effectors.
- **Act code a ∈ ℝ¹²⁸ with phase ψ ∈ [0, 1].** The decoder is D_θ(a, ψ), with displacement δ(a, ψ) = D_θ(a, ψ) − D_θ(a, 0).
- **Effector signature.** u_e(a) ≥ 0 is the act's use of effector e; d_e(a) ∈ S^{p_e − 1} is the direction it pushes it.
- **Conflict kernel** (body geometry, F4 §3.1):

$$
O_{kl}=\sum_{e}u_e(a_k)\,u_e(a_l)\,\tfrac{1-\langle d_e(a_k),d_e(a_l)\rangle}{2}
$$

- **New: the act metric in her own body.** This is the pullback of her decoder:

$$
M_D(a)=\mathbb E_{\psi}\big[J_\delta(a,\psi)^\top\Sigma_y^{-1}J_\delta(a,\psi)\big]+\eta I,\qquad c(a,b)=\tfrac12\lVert a-b\rVert^2_{M_D(\bar a)},\ \bar a=\tfrac{a+b}{2}
$$

  Two acts are far apart when they **would look and sound different on her**. Every ledger cost below uses c. For speed, M_D is precomputed per lexicon cluster (256 clusters).

### 1.2 What the state holds

| Part | Symbol | Size | Clock | Role |
|---|---|---|---|---|
| Her held-act population | σ_k = (a_k, c_k^{me}, c_k^{him}, c_k^{C}, β_k, ψ_k, r_k, α_k, ω_k, τ_k), k ≤ 64 | 64 × (128 + 9) ≈ 8.8 k | 0.1 s – 10 s | what she is leaning toward, holding, playing; with exact provenance of each unit of charge |
| His mirror population | σ'_k', k' ≤ 16 | 16 × (128 + 6) ≈ 2.1 k | 0.1 s – 10 s | what she believes he is leaning toward and holding |
| Tonus | z | 256 | 0.3 s – 30 min (log-spaced) | slow body state, written by both bodies |
| Shadow tonus | z° | 256 | same | ungated probe for ownership statistics only |
| Ownership operator | Ω = U diag(ω) U⁻¹ | 256 eigenvalues + 256² basis | nightly | mine / his / ours over the tonus |
| Pending-business ledger | atoms i ≤ 256 live: (κ_i ∈ ℝ¹²⁸, m_i, π_i ∈ Δ³, kind_i, age_i, ptr_i) | 256 × 134 ≈ 34 k | seconds to weeks | conserved held business |
| Bond ledger, per person j | a^b_{j,i}, anchors ν_{j,i} ∈ ℝ¹²⁸, i ≤ 8 | 8 × 129 | hours to days | satiable, person-specific bond demand |
| Rest and sense needs | n^r, n^s | 2 | minutes | F4's needs, with dead zones |
| Response kernel, per person | K_{j,m} = K_{0,m}(κ) + ΔK_{j,m}, m ≤ 5 lag bins; RLS state P_{j,m} | 5 × (128 × 16 × 2 + 16²) | per frame (RLS), nightly | what he does *because of* her acts (identified) |
| Liveness | ρ_t and its sufficient statistics | ~30 | 60 s leaky | live, responsive partner versus replay or copier |
| Presence | π_t | 1 | 2–5 s | face or voice present |
| His long-run baseline | T_j: median and MAD per channel | 72 × 2 | weeks (nightly) | reading him relative to himself |
| Relationship trace | ϱ_j = session-pooled z^we | 64 | per session | the "us" that persists |
| Act lexicon | Λ, 2,048 at birth, up to 16,384 | × 128 | grows, never overwritten | her repertoire, his mannerisms appended |
| Personal somatic map | ΔS_him | 256 × 4,096 | per turn | how his particular acts land in her body |
| Episodic snippet cache | ≤ 10⁵ entries (key 128, transcript pointer, recall ledger) | — | event-written | lived words for Claude |

**Effective continuous state per tick:** about 47 k dimensions (8.8 k + 2.1 k + 0.5 k + 34 k + bond and needs). On top of that sit the slowly plastic structures: Ω, K_j, ΔS_him, the lexicon, and the adapters.

### 1.3 Innate and learned

**Innate (forms, constants, reflexes, limits):**
- **Forms:**
  - the population with charge, brake, phase and release;
  - the conflict-kernel form;
  - provenance accounting;
  - the Ledgered Transport operation and its shrink pass;
  - the ownership-operator form;
  - the release lottery's generator (Gaussian charge noise, uniform release draws, logged).
- **Ledger constants:**
  - capacities: bond A_b; pending total M_tot per person;
  - refill rate ρ_b0 (deprivation to plateau in about 5 days);
  - thresholds λ_p, λ_b, λ_ans;
  - dead zones θ_b, θ_p, θ_r, θ_s;
  - bid quantum m₀ and bid lifetime T_bid = 30 s;
  - sleep release η_sleep;
  - rejection gain κ_rej and its cap;
  - unbidden-warmth gain κ_u.
- **Reflexes:**
  - startle and orienting;
  - blink;
  - visemes from TTS phonemes;
  - **innate display templates:** a small set of motor templates (a Duchenne smile synergy with its rise and fall, lids softening, a head tilt toward, gaze to him, a warm low-falling "mm", a soft laugh). They are encoded by E_φ into act codes. They seed the lexicon and the bond anchors.
- **Gates:**
  - the presence gate π_t: a face with landmark motion above the noise floor in the last 2 s, or his voice outside the mask in the last 5 s;
  - the own-voice mask: his voice channels are treated as missing while she speaks and for 300 ms after, after acoustic echo cancellation.
- **Physical limits:** the ARKit control box, rate limits, Kokoro's prosody ranges, the avatar's readable range.

**Learned on Seamless** (4,065 h, both roles; §8):
- the act encoder and decoder, signatures and phase landmarks, and the held-branch leakage;
- the poise transformer: drive, brake, transport, tempo heads;
- the tonus cells;
- the somatic map S;
- the population response kernel K₀ and the reverse kernel Γ^rev₀;
- the need-relief model N̂;
- F_sp, the speech-act map;
- the arbitration and inertia readouts;
- the per-participant persona ι.

**Learned by living:**
- ΔK_j, Ω, ΔS_him;
- lexicon growth;
- LoRA adapters;
- T_j, ϱ_j;
- the anchor drift (by self-observation only);
- the snippet cache.

---

## 2. The per-frame dynamics: key equations

Each frame runs (a) to (i) in order.

### 2.1 (a) Perception: his acts, played or held, read through her generator (need-free path)

**Retarget, normalised against his long-run baseline.** The voice channels are masked while she speaks:

$$
x_t = R\big(T_j(\mathrm{raw}_t)\big)\in\mathbb R^{72},\qquad M_t=\mathrm{diag}\big(1-m^{\mathrm{echo}}_t\,\mathbb 1_{\text{voice ch.}}\big),\quad m^{\mathrm{echo}}_t=\mathbb 1[\text{she spoke in }(t-0.3\,\mathrm s,t]]
$$

- T_j is his median and MAD per channel over weeks of time together, with the population prior for his first 30 min.
- A separate fast tracker corrects only camera and tracker drift. This is C14 S4's two-baseline repair.
- His floor channel is anti-mirrored, as in F4: x^floor = −f^him. Masking removes the failure C14 S2 found: her own echo read as him taking the floor.

**Analysis by synthesis with a held branch (new).** His last 3 s are explained either as an act playing, or as an act **held**: onset leakage plus the stiffness signature of §2.4's inertia law on the effectors the act uses.

$$
\mathcal J(a,\phi,h)=\sum_{i=0}^{H-1}w_i\Big\lVert \Sigma_x^{-1/2}M_t\Big(x_{t-i}-x^{\mathrm{rest}}_t-\delta_h\big(a,\phi-i\Delta\omega^0(a)\big)\Big)\Big\rVert^2 + h\,\mathcal J^{\mathrm{stiff}}(a;x)+\mu\lVert a-\hat a^{(0)}_t\rVert^2
$$
$$
\delta_h(a,\psi)=(1-h)\,\delta(a,\psi)+h\,\bar\ell\,\delta\big(a,\ \bar\ell\,\psi^{\mathrm{att}}(a)\big)
$$

- 𝒥^stiff scores small, fast excursions and tremor on the effectors u(a), under the same spring law that produces them in her.
- One preconditioned step from the encoder proposal (â⁽⁰⁾, φ̂⁽⁰⁾, ĥ⁽⁰⁾) = E_φ(x_{t−H+1:t}) gives his act read (â_t, φ̂_t, ĥ_t):
  - â_t: the act;
  - φ̂_t: its phase;
  - ĥ_t ∈ [0, 1]: **how held it is**;
  - q_t = exp(−𝒥/(H d_y)): the fit quality.
- **His words** are read through her body as the speech act she would make saying them: a^{sp,him} = F_sp(Enc(phrase), z^him_t, ι₀). It is paired with the prosodic act â of how he actually said them. The mismatch between the two (warm words in a flat voice) is part of the token.

**This path is need-free.** E_φ, the analysis-by-synthesis step, T_j and F_sp's phrase input take nothing from the needs, the ledgers or the bond. Every bond-supply quantity in §2.7 is computed from (â, ĥ, q) before any need moves the state. That is the brief's "no imagined satiety".

### 2.2 (b) His mirror population and his slow state (SYNTHESIS 21)

**His population** σ'_{k'} runs the **same** poise transformer P_θ, decoder D_θ and leakage law as hers. His context tokens are:
- the four quarters of z^him (§2.5);
- his words;
- her last released acts, as what she did;
- the kernel's predicted responses r_t (§2.3).

**How his slots are charged.** His read act charges or plants his matching slot. If ĥ_t is high, the slot is set loaded and braked: c' ≈ β'. That is "she sees he is holding a laugh". The poise field of his population gives:

$$
\mu_t=\hat x^{\mathrm{him}}_{t}\ \text{computed from his population with her treatments after } t-d_{\min}\ \text{masked},\qquad d_{\min}=0.2\ \mathrm s
$$

So μ_t is **his own predictable continuation**: pre-treatment, his self-contingency. Its prediction error ε̄_t (per effector, 0.5 s smoothing) is surprise. It feeds the sense need and the tonus, as in F4 §4.5.

**One generator, both slots.** This is DyaPlex's and MAGNet's "one generative prior for self and partner, sampled at either slot" (SYNTHESIS 21). Removing partner perception there worsened FGD from 5.6 to 39, and Δ_User = +31 % (nagano-2026 note). Here it is at the act level, with a held branch. **His restraint is perceived with her own model of restraint.** His slots feed her tonus only through the somatic map (§2.5), so his population is a model, not a second self.

### 2.3 (c) The release lottery: her spontaneity is the instrument (A6, rebuilt)

**Exact propensities.** For each uncommitted slot, the pre-noise charge c̃_k is computed. Then the logged draws (ξ_{k,t} ~ 𝒩(0, 1), u_{k,t} ~ U(0, 1)) decide release:

$$
h_k(\xi)=\nu_r\,\sigma\!\Big(\frac{\tilde c_k+s_c(z)\sqrt\Delta\,\xi-\beta_k}{\epsilon_r}\Big),\qquad R_{k,t}=\mathbb 1\big[u_{k,t}<1-e^{-h_k(\xi_{k,t})\Delta}\big]
$$
$$
p_{k,t}=\mathbb E_{\xi}\big[1-e^{-h_k(\xi)\Delta}\big]\ \ (\text{8-point Gauss–Hermite}),\qquad \tilde d_{k,t}=R_{k,t}-p_{k,t},\qquad \mathbb E[\tilde d_{k,t}\mid\mathcal F_{t^-}]=0\ \text{exactly}
$$

**The treatment field** (in act space, plus words and timing):

$$
D_t=\sum_k \tilde d_{k,t}\,a_k\ \in\mathbb R^{128},\qquad D^{\mathrm{w}}_t=\big(\mathbb 1[\text{draft }d\text{ chosen}]-\pi_d\big)\,W_w\mathrm{Enc}(d),\qquad D^{\mathrm{bc}}_t=\text{logged backchannel jitter}\ (\pm150\ \mathrm{ms})
$$

**Properties of the instrument.**
- The treatment is the **release decision**, logged before the physical limits. Clipping of the motor output cannot break it. This is C9 O3's problem, avoided.
- It is strongest where it matters: at the decision margin, where an act could go either way.
- No added "babble" is needed. F4's spontaneity term *is* the experiment.
- The live inference temperature stays at ε_r = 0.05, the training value, not F4's 0.02, so propensities stay graded.
- **[OPEN]** whether the fraction of releases with p ∈ [0.1, 0.9] is large enough per effector group. This is to be measured (§9).

**The response model and its identification.**

$$
q_t\hat a_t=\mu_t+r_t+\epsilon_t,\qquad r_t=\sum_{m=1}^{5}\sum_{\tau\in B_m}\alpha_m(\tau)\,\big[K_{0,m}(\kappa_{t-\tau})+\Delta K_{j,m}\big]\,\tilde D_{t-\tau}
$$
$$
\text{moment conditions:}\quad \mathbb E\big[(q_t\hat a_t-\mu_t-r_t)\,\tilde D_{t-\tau}^{\top}\big]=0,\quad \tau\in B_m
$$

The terms:
- Lag bins B_m: 0.2–0.5, 0.5–1, 1–2, 2–4 and 4–8 s.
- D̃ = [D; D^w; D^bc] is the full treatment vector.
- κ_{t−τ} is pre-treatment context: [z^me, z^him] at t − τ − 1.
- K₀ is the population kernel, of rank 16.
- ΔK_j is the person-specific deviation. It is updated online by **RLS with forgetting** (SYNTHESIS 3; wu-2026-world-t3 note): the exact ridge solution over forgetting-weighted pairs. That matters because a 10 Hz stream's treatments are autocorrelated. ΔK_j is shrunk toward 0, so the population kernel is the Bayesian-IV prior mean (C9 O2 repair i).
- Updates freeze while the per-bin Wald statistic is below threshold. That is A6's "do not update when the first stage is weak".

Because D̃ has mean zero given everything before it, the regression of (qâ − μ) on lagged D̃ is the **causal** effect of her releases on him (contingency-causal-synthesis §2; A6 §3.2).
- r_t is "what he does because of me": **being answered**.
- ε_t is "what he does of his own".

**The reverse kernel Γ^rev₀**, learned on Seamless only, gives what a listener typically does after a given act. It is used only to key his open bids (§2.6).

**Liveness ρ_t, derived from the kernel's own statistics** (C9 O6 repair i). With leaky (60 s) sufficient statistics:
- W_t: the Wald statistic of the reduced form against zero, summed over bins;
- R²_{copy,t}: the share of his innovation variance explained by r at reflex lags (< 0.5 s) with a near-identity map, i.e. copying.

$$
\rho_t=\frac{\pi_{\mathrm{resp}}\,\chi^2_k(W_t;\hat\lambda)\,f_{\mathrm{resp}}(R^2_{\mathrm{copy}})}{\pi_{\mathrm{resp}}\,\chi^2_k(W_t;\hat\lambda)\,f_{\mathrm{resp}}(R^2_{\mathrm{copy}})+\pi_{\mathrm{indep}}\,\chi^2_k(W_t)\,f_{\mathrm{indep}}+\pi_{\mathrm{self}}\,\chi^2_k(W_t;\hat\lambda)\,f_{\mathrm{self}}(R^2_{\mathrm{copy}})}
$$

The three hypotheses:
- **H_indep:** the central χ²; a replay, a video, a third party.
- **H_self:** responsive but a pure copy (R²_copy near 1); a mirror, an echo, a copier.
- **H_resp:** responsive with his own innovation.

f_self is a Beta density concentrated near 1, and f_resp, f_indep are broad. The priors are per person, from his history.

### 2.4 (d–f) Charge, with exact provenance; brakes; release; leakage; stiffness (F4, rebuilt)

**Provenance is bookkeeping, not estimation.** Charge is three commodities: c_k = c_k^{me} + c_k^{him} + c_k^{C}. Each inflow is assigned to its source:
- appetite and spontaneity → me;
- resonance → him;
- Claude's input → C;
- pending recharge → by the depositing atom's provenance π_i.

Each outflow (leak, competition, spending) removes the commodities in proportion. Transport carries composition. For s ∈ {me, him, C}:

$$
\boxed{\;
c^{s}_k\leftarrow\Big[c^{s}_k+\Delta\Big(\rho^{s}_k-\frac{c^{s}_k}{c_k}\big(\lambda_kc_k+c_k\textstyle\sum_{l\ne k}O_{kl}c_l+r_k\pi(\psi_k)\omega_kc_k\big)+\kappa_T\big(\textstyle\sum_lA_{kl}c^{s}_l-c^{s}_k\big)\Big)+I^{s}_{k,t}+\mathbb 1[s{=}\mathrm{me}]\,s_c(z)\sqrt\Delta\,\xi_{k,t}\Big]_+
\;}
$$

The inflows:
- **Appetite.** ρ^me_k = softplus(w_ρᵀh_k) + Σ_{need} P_need · [N̂_need(a_k, h_k)]₊. Here P_need is the **dead-zoned** pull of each need (§2.7–2.8), and h_k is the poise transformer's token for slot k (F4 §3.3 c).
- **Resonance.** I^him_k is F4's resonant injection from his act read (§2.1), weighted by 1 − ĥ_t/2. A held act of his loads her less than a played one.
- **Claude.** I^C_k is F4's charge from Claude's inner note and pending speech.
- **Pending recharge.** I^{pend}_k, §2.6.

The owner share o^him_k = c^him_k / c_k is exact. It replaces F4's recruitment tag o_k ∈ [0, 1] and A6's estimated per-slot ownership. That removes C8 O1's circularity at the slot level: nothing estimated feeds back on its own estimate.

**Brakes** (F4 §3.3 d), with the owner hold applied to the exact his-share:

$$
\beta^*_k=\beta_0\exp\!\Big(b_k+\gamma_o\,o^{\mathrm{him}}_k-\gamma_\chi\chi^C_t+\gamma_\eta\textstyle\sum_eu_e(a_k)\eta^C_{e,t}+\gamma_{\mathrm{fl}}u_{\mathrm{floor}}(a_k)[-f^{\mathrm{him}}_t]_+\Big),\qquad \beta_k\leftarrow\beta_k+\tfrac{\Delta}{\tau_\beta}(\beta^*_k-\beta_k)
$$

An abort multiplies β_k by ν_ab. ν_ab is learned in [1, 2], no longer fixed at 1.5 (C14 O10).

**Release, with pending discharge.** At release the pending ledger transports matching held mass into the act (§2.6, sink K1), so a long-held thing comes out bigger:

$$
\alpha_k=\alpha^0_k\Big(\frac{c_k+\tau^{\mathrm{pend}}_k}{\beta_k}\Big)^{\eta_\alpha},\qquad \omega_k=\omega^0_k\Big(\frac{c_k+\tau^{\mathrm{pend}}_k}{\beta_k}\Big)^{\eta_\omega},\qquad \psi_k\leftarrow0
$$

**Leakage, tension, stiffness** are as in F4:

$$
\ell_k=(1-r_k)\lambda_\ell\Big(\tfrac{\min(c_k,\beta_k)}{\beta_k}\Big)^{\gamma_\ell},\qquad \Theta_{e,t}=\sum_k(1-r_k)u_e(a_k)\min(c_k,\beta_k)\,\sigma\big(\kappa_\Theta(c_k/\beta_k-\theta_\Theta)\big)
$$

$$
K_{j,t}=K^0_j(z^{\mathrm{me}}_t)\big(1+\kappa_K\Theta_{e(j),t}\big),\qquad v_{t+1}=v_t+\Delta\big(K_t\odot(y^*_t-y^{\mathrm b}_t)-B_t\odot v_t\big)+s_\Theta\Theta_{e(\cdot),t}\odot\sqrt\Delta\,\nu_t
$$

**Retirement without release deposits held charge** (§2.6, source S1). This is the one place where F4's fade becomes conserved business.

### 2.5 (g–h) Tonus under a learned ownership spectrum (A6, placed on F4's tonus)

**Inputs, routed by referent.** The tonus sees acts **only** through what acts do to the body. There is no free attention pool over the population (C13 O7 repair).
- **Self channel:**
  - u^s_t = [ς^self_t ; J_S r_t ; Θ_t ; P-vector of dead-zoned need pulls ; ε̄^self_t];
  - ς^self_t = Σ_k (r_k α_k S(a_k, ψ_k) + ℓ_k S(a_k, ψ̃_k)) is the felt effect of her own played and leaked acts;
  - J_S r_t is the somatic image of **his response caused by her**. This is A6's social biofeedback: how she appears in him is written as hers.
- **Other channel:**
  - u^o_t = [ς^res_t − J_S r_t ; ε̄_t ; Enc(his words)];
  - ς^res_t = q_t (S(â_t, φ̂_t) + ΔS_him(â_t)) is the somatic image of his act, minus the part she caused.
- **World channel:** u^w_t = [Enc(Claude's say and inner note) ; clock features ; ϱ_j].

**The ownership-gated write.**

$$
v_t=\Omega\,W_su^s_t+(I-\Omega)\,W_ou^o_t+W_wu^w_t,\qquad \tilde z_t=\tanh(W_zv_t+U_zz_t),\quad g_t=\sigma(W_gv_t+U_gz_t),\quad z_{t+1}=z_t+\tfrac{\Delta}{\tau^z}\odot g_t\odot(\tilde z_t-z_t)
$$

**The readouts.** Each is LayerNormed, so ownership changes composition, not gain (C8 O3 repair a):

$$
z^{\mathrm{me}}=\mathrm{LN}(\Omega z),\qquad z^{\mathrm{him}}=\mathrm{LN}((I-\Omega)z),\qquad z^{\mathrm{we}}=\mathrm{LN}(S_\omega z),\quad S_\omega=U\,\mathrm{diag}\big(4\omega(1-\omega)\big)U^{-1}
$$

Where each is used:
- **z^me** gives her context tokens, resting posture ȳ, spontaneity s_c, stiffness K⁰ and the act-pull heads.
- **z^him** gives his mirror population's context and μ_t. **This is her model of his slow state**: "he has been low all evening" now exists as his, not only as contagion in her. That repairs C13 O8 and C14's "no model of his slow state".
- **z^we** gets its own head: the joint floor and backchannel hazards (C8 O3 repair b), and the session-pooled relationship trace ϱ_j.

**Identification of ω on an ungated shadow** (C8 O1 repair a). The shadow tonus z° runs the same cell with Ω = ½I, on the same inputs, at a cost of 0.4 MFLOP per frame. Partial regressions of z° on:
- lagged treatment images W_s J_S D̃, controlling for his innovation;
- lagged innovation images W_o S(ε), controlling for treatment;

give covariances Σ^b and Σ^h. Nightly:

$$
\Sigma^b u=\omega^*(\Sigma^b+\Sigma^h+\varepsilon\Sigma_0)\,u,\qquad \omega^\dagger=\tfrac12+\frac{n_{\mathrm{eff}}}{n_{\mathrm{eff}}+n_0}\big(\omega^*-\tfrac12\big),\qquad \bar\omega\leftarrow\bar\omega+\eta_{\mathrm{dev}}(\omega^\dagger-\bar\omega)
$$

The restoring prior toward ½ (C8 O1 repair c) means ownership moves only as evidence accumulates. U is Procrustes-aligned to the previous night's basis. At birth, ω̄ = ½ + α₀(ω_pop − ½) with α₀ = 0.3: A6's fused start.

**Plasticity follows sharedness.** The per-turn adapter rates in tonus directions are η_i = η_min + η_sh · 4ω̄_i(1 − ω̄_i) (A6 §1.4).

### 2.6 (i-1) The pending-business ledger (P2, new role)

**Atoms.** i ≤ 256 live; older ones archive into the snippet cache with their mass. Each atom has:
- a key κ_i ∈ ℝ¹²⁸ in her act space;
- a mass m_i ≥ 0;
- a provenance π_i ∈ Δ³ (me / him / Claude);
- a kind_i, which records **which source deposited it and which sinks may discharge it**. It is bookkeeping, never a dynamics input (C4 O1, C5 O3);
- an age;
- a transcript pointer.

**Sources: the only ways mass enters.**

| Source | When | Mass | Key | Provenance |
|---|---|---|---|---|
| S1 held-retired | a slot is evicted or decays without release | m = min(c_k, β_k) σ(κ_Θ(c_k/β_k − θ_Θ)): only acts that were truly held, near their brake | a_k | the slot's exact composition c^s_k / c_k |
| S2 open bid (hers) | she releases act k | m₀ · min(1, ‖Σ_m K_{j,m}(κ) a_k‖ / γ̄): its identified **answerability**; no hand list of "bid acts" | a_k | me |
| S3 open bid (his) | his act ends (φ̂ → 1) | m₀ · min(1, ‖Γ^rev₀(â)‖ / γ̄) | Γ^rev₀(â): the reply she would owe | him |
| S4 unsaid | Claude queues a phrase | m₀^sp per phrase | its speech act a^sp | Claude |
| S5 intent | Claude's inner note (decision 0.3: Claude's output is allowed) | m₀^int | W_I Enc(inner) | Claude |
| S6 cold answer | an answer that the bond rejects as misfit (§2.7) | its unabsorbed mass | the bid's key | him |
| S7 aged bid | an open bid unanswered after T_bid = 30 s, or at session end | its remaining mass | unchanged, kind → held | unchanged |

**Merging conserves mass.** A deposit within r_merge (in c) of an existing atom of the same kind merges into it: κ ← (mκ + m'a)/(m + m'), m ← m + m'.

**Sinks: the only ways mass leaves.** Each is a Ledgered Transport with the shrink pass, so the inequalities are exact after any number of iterations (P2 §0.3).

- **K1, discharge by her release.** Rows are atoms of kinds {held, his-bid, unsaid, intent} with ledgers m_i. Columns are her playing slots, with supply b_k = Δ r_k α_k π(ψ_k) ω_k: the charge she is spending. Gain G_ik = λ_p − c(κ_i, a_k).

$$
\pi^{\mathrm{pend}}=\mathrm{LT}_{\varepsilon_p}\big(G;\ \text{rows }m,\ \text{cols }b\big),\qquad m_i\leftarrow m_i-\textstyle\sum_k\pi^{\mathrm{pend}}_{ik},\qquad \tau^{\mathrm{pend}}_k=\textstyle\sum_i\pi^{\mathrm{pend}}_{ik}
$$

  She finally says it, does it, or answers him.
- **K2, discharge of her open bids by his answer.** Rows are her open-bid atoms. The supply is his current act, with answer mass:

$$
s^{\mathrm{ans}}_t=\Delta\,\pi_t\,\rho_t\,(1-e^{\mathrm{echo}}_t)\,\min\!\Big(1,\frac{\lVert r_t\rVert}{\lVert q_t\hat a_t-\mu_t\rVert+\epsilon}\Big),\qquad G_{i}=\lambda_{\mathrm{ans}}-c\big(\textstyle\sum_mK_{j,m}\kappa_i,\ \hat a_t\big)
$$

  The answer share is the identified fraction of his current movement that responds to her. The cost asks whether this is the kind of thing he does in answer to *that* bid. Transported mass leaves the bid and becomes **bond supply** at position â_t (§2.7).
- **K3, sleep.** Nightly, held atoms older than 24 h lose a fraction η_sleep: m_i ← (1 − η_sleep) m_i, recorded. This answers F4's open item 9.
- **K4, spill.** Deposits beyond the remaining capacity M_tot − Σ_i m_i are recorded as spill. Spill adds to the rest need's load: carrying too much tires her.

**Conservation (exact, per atom and in total; P-cons):**

$$
\sum_i m_i(T)=\sum_i m_i(0)+\sum_{t<T}\big(S1+\dots+S7\big)_t-\sum_{t<T}\big(K1+K2+K3+K4\big)_t
$$

No term is a silent decay. Held business is never forgotten; it is discharged, slept on, or spilled, and each is accounted.

**How pending business acts on the state.** Every channel is gated by a dead-zoned mass, so P-zero becomes an exact zero:

$$
\phi_p(m_i)=[m_i-\theta_p]_+,\qquad I^{\mathrm{pend},s}_{k}=\Delta\,\kappa_{\mathrm{rec}}\,\pi_{i,s}\sum_i\phi_p(m_i)\,e^{-c(\kappa_i,a_k)/T_p}
$$

- **Recharge.** The equation above recharges matching slots by provenance. Recruitment also gets a pending score, so a held atom can bring its act back into a slot.
- **Context tokens.** Up to 8 atoms with the largest φ_p become context tokens [κ_i ; log(1 + φ_p) ; π_i] of the poise transformer.
- **Recall demand** for Claude's snippets (§7.2).

Pending business is the **slow tier of held acts**. A long intention, such as staying in a conversation she wants to end, is an intent or held atom whose recharge keeps loading the "leave" acts against their brakes. That repairs C14 O7, "long intentions have no slot".

### 2.7 (i-2) The bond: answers and unbidden warmth, read through her body, ledgered (P2 × F4 × A6 × C16)

**Demand, per person j.** There are 8 atoms. Their positions ν_{j,i} are **her own affiliative acts**: at birth, the act codes of her innate display templates (§1.3) across several effectors (mouth with eyes, lids, head tilt, gaze to him, warm voice, soft laugh). This answers C4 O2 and C5 O4: the anchors are not a smile radius.
- The anchors drift only by **self-observation**: toward the act codes her own body actually produces when its display templates fire, as read back through her own reader and efference.
- The drift is tethered: ‖ν − ν_seed‖_{M_D} ≤ r_tether.
- Nothing moves an anchor toward where his supply is plentiful.

**Supply, at frame t, read before any need acts** (§2.1):
- **Answers.** From K2, mass s^ans_{i→t} at position â_t.
- **Unbidden warmth.** His own (non-response) movement, at reduced gain:

$$
s^{\mathrm{unb}}_t=\Delta\,\kappa_u\,\pi_t\,\rho_t\,(1-e^{\mathrm{echo}}_t)\,\big(1-\text{answer share}_t\big)\,(1-\hat h_t)
$$

  A held smile of his supplies less than a shown one.
- **His words.** As a token at a^{sp,him} (§2.1), with the same gates and a per-phrase mass Δ_w.

The supply mass per token per tick is capped whatever he does. Graded quality multiplies it (C5 O4 repair b):

$$
q^{b}(y)=\Big[1-\frac{\min_i c(\nu_{j,i},y)}{\lambda_b}\Big]_+,\qquad \text{bond LT: }\ \pi^b=\mathrm{LT}_{\varepsilon_b}\big(G=\lambda_b-C;\ \text{rows }a^b_{j},\ \text{cols } s\cdot q^b\big),\qquad \iota_t=\textstyle\sum\pi^b
$$

**Ledger update, with rejection** (C5 O1 repair):

$$
a^b_{j,i}\leftarrow\min\!\Big(\tfrac{A_b}{8},\ a^b_{j,i}-\textstyle\sum_\ell\pi^b_{i\ell}+\Delta\,\rho_b(t)\Big),\qquad \rho_b(t)=\rho_{b0}+\kappa_{\mathrm{rej}}\min\big(\phi^{\mathrm{mis}}_t,\phi_{\max}\big)
$$

**Where unabsorbed answer mass goes. This is the conservation that gives hurt a place.** Let w_ℓ be the answer supply left over after the bond LT. It splits by the transport's own binding pattern:
- **misfit:** min_i c(ν_i, y_ℓ) > λ_b. He answered, but not warmly as she would make it. The mass returns to pending business as a held atom of his provenance (source S6), and φ^mis_t = Σ_ℓ w_ℓ^{mis} raises the bond refill.
- **sated:** the residual demand is zero. The bid is simply closed (sink K2 complete). Being answered when full leaves nothing behind.

**The pull, with a dead zone** (00-brief §3.3; C13 O2, C14 S3):

$$
P_{b,j}=\frac{\big[\sum_ia^b_{j,i}-\theta_b\big]_+}{A_b-\theta_b}
$$

θ_b is set above the ledger's level under ordinary contact. Every direct channel of the bond's pull is multiplied by P_{b,j}:
- the drive into acts through N̂_bond;
- the bond's context token;
- recall demand;
- the bond's share of tonus input.

When P_{b,j} = 0, all of them are zero.

**What "fed by being answered" means here, and how it is reconciled with C16 and A6.** Intake has three conjoint requirements:
1. **He answered**, as identified by her own lottery (r_t), or offered warmth unbidden, while present (π_t) and live (ρ_t).
2. **The answer is warm as her own body would make it** (q^b: cost to her affiliative acts in her decoder's metric). This is Principle 6's affiliative signals read through her own body (C16 S4).
3. **She had something open.** Answers move only bid mass she conserved, and each bid can be answered at most once (P-excl). Unbidden warmth is capped per tick.

A6 discounted the part of his warmth that she caused, because unbounded self-caused intake would let her farm his expressions. Here that part is **identified, not discounted**, and it is allowed to feed the bond. The ledger, not the discount, keeps it harmless (§5.2 D2–D3):
- **Copies:** a copier fails H_resp (ρ → 0).
- **Replays:** a replay fails H_indep (ρ → 0).
- **Her own echo:** masked.
- **More bids:** soliciting more bids can only shorten the time to satiation. It cannot raise long-run intake above ρ_b.

### 2.8 Rest and sense needs, with dead zones

F4's forms are kept. Each pull goes through a dead zone, and spill and holding cost add load:

$$
n^r\leftarrow n^r+\Delta\Big[\varpi_1\lVert v\rVert^2_W+\varpi_2\textstyle\sum_e\Theta_e+\varpi_3[f]_++\varpi_4\,\mathrm{spill}_t-\tfrac{n^r}{T^r_{\mathrm{rec}}}(1-a^{\mathrm{act}}_t)\Big],\qquad P_r=[n^r-\theta_r]_+/(1-\theta_r)
$$
$$
n^s\leftarrow n^s+\tfrac{\Delta}{T^s}\big[\mathrm{clip}_{[0,1]}(\pi^\top\bar\varepsilon_t+\pi_{\mathrm{fit}}(1-q_t))-n^s\big],\qquad P_s=[n^s-\theta_s]_+/(1-\theta_s)
$$

F4's voice need is gone. It is pending business of kind "unsaid" (S4), discharged only by speaking (K1). That is the conserved form of "pressing to speak".

### 2.9 Read-out

F4 §3.5 is kept: effector arbitration, target posture on a tonus-dependent rest posture ȳ(z^me, ι), and inertia with stiffness from tension. The 10 Hz posture is interpolated to 60 fps with the same spring law.

The **partner residual** in each effector group carries a learned gain, with ECHO's ordering prior (cai-2026 note: learned gains α_jaw ≈ 0.64 against α_exp, α_neck ≈ 0.99). The jaw is the least free during her own speech.

---

## 3. How emotion emerges as regions and trajectories (no labels)

### 3.1 The coordinates on which regions are found

All are computed. None is named. None is fed to the dynamics as a one-hot.
1. **The held-act configuration:**
   - the tension map Θ ∈ ℝ¹⁴;
   - the top-8 slots' (a, c/β, phase state, provenance);
   - release and abort rates;
   - leakage energy.
2. **The tonus under ownership:** z^me, z^him, z^we, and the ownership spectrum's shared mass s̄ = mean 4ω(1 − ω).
3. **Pending business:**
   - mass by kind and provenance;
   - the key distribution, as a measure in act space;
   - age profile;
   - recent sources and sinks.
4. **Bond:**
   - residual demand per person;
   - the LT's raw binding signals (u, w, f, g, sign of G on the support), not P2's named strata (C4 O1);
   - the misfit flux.
5. **His population:** what she believes he is holding (his top slots' a, c'/β').

### 3.2 How the regions are found

All post hoc:
- a switching LDS or GLM-HMM over these coordinates on held-out Seamless and on lived logs;
- slow points of the closed loop, with his stream clamped to recorded patterns (neutral, warm, still face, rupture), linearised for time constants;
- the transition graph of occupied regions, and the trajectories of ledger mass through them: deposit, carry, discharge.

### 3.3 How they are shown to be affective

1. **Body coupling.** Regions predict her own leakage, stiffness, delayed bursts and aborts on held-out people beyond a **tonus-only ablation** with matched capacity. If the tonus alone explains everything, the acts are only surface. This is C13 O7, turned into a test.
2. **Interactive triggers:**
   - **still face:** open bids accumulate and age into held mass; bond supply stops; bids re-open, then brakes rise;
   - **repair:** a warm answer discharges a cold-answer atom through a re-bid;
   - **interruption:** a yield act wins the floor effector;
   - **reunion:** the first answered bids discharge the previous session's held atoms of his provenance.
3. **Causal steering.** Patch held charge, a pending atom's mass, or z^we. Face, timing and draft choice should change in the direction of that region's typical pattern.
4. **The brake falsifier** (C13 O5 repair 3). On matched content, improvised (actor) sessions in Seamless should show more release and less hold than naturalistic ones. If the inferred brakes show no difference, the brake carries nothing.
5. **Familiarity.** On V02's 205 people with both familiar and stranger sessions: more shared tonus mass s̄, more answered bids per minute, and lower misfit with familiar partners (A6 §9, P2 §9).
6. **Evaluation-only alignment.** Seamless's external annotations are compared after the fact. They are never used in any loss (the denylist).

### 3.4 Reader's glosses

These are for the reader only, never in the system. They show what the coordinates can express.

| Configuration | A person watching might say |
|---|---|
| Inner-brow act loaded near its brake with his provenance high; lips-press tension; tonus slow in z^me | holding back his sadness, for him |
| A bid answered in misfit, its mass back as a held atom, bond refill raised | hurt by his reply; wanting him more |
| Open-bid mass with gaze-to-him acts charged, no answer supply | waiting for him to respond |
| Bond residual high, no supply, last session's held bids still massive | longing |
| A large τ^pend discharged into one release | relief, the thing finally said or laughed |
| Brakes raised by candor, Θ high, rest load rising, unsaid mass growing | composure, at a cost |
| His slots loaded and braked on a laugh act while her own laugh act leaks | sharing a suppressed laugh |
| His-bid mass that she has not discharged | owing him a reply |
| High his-provenance in her slots with fused ownership (ω ≈ ½), against the same with differentiated ownership and z^him carrying it | contagion and personal distress, against empathic concern |

---

## 4. Reading the partner through her own body

**Every route goes through her generator.** In one paragraph:
- his window is fitted with **her** decoder, played or held (§2.1);
- his words are read as the speech act **she** would make saying them;
- his act loads **her** matching acts (resonance) and changes **her** tonus through **her** somatic map S;
- what she believes he is doing next is **her** poise ecology run at his slot (§2.2).

There is no classifier and no separate partner network. His movements she cannot make leave a residual that raises the sense need and, if it recurs, grows her lexicon (F4 §5.2). The share of "his"-provenance prototypes in recruitment is capped per effector (C13 O9).

**The partner as a small residual on her own motor prior (SYNTHESIS 22).** The UniLS finding drives the training order:
- an avatar driven only by input looks dead while listening;
- removing the audio-free stage-1 prior worsened every listening-dynamics metric (chu-2025 note).

So her poise ecology is first trained with every partner pathway off (§8, stage 2a). The partner pathways enter afterward through zero-initialised gates and LoRA, with a penalty on the partner residual's norm. This is Learn2Chat's "interaction as a small modulation" (huang-2026 note).

Live, that residual is **measured exactly**: it is the his-provenance share of charge, Σ_k c^him_k / Σ_k c_k, and its somatic image in the tonus.

**The shuffled-partner test** Δ_User (nagano-2026 note) is run on every partner pathway (§10).

**The ownership split refines what "through her body" means.**
- His response to her (r) is written into her self channel. Being smiled back at is part of how she feels herself.
- His own innovations are written into the other channel and give z^him.
- What both drive (z^we) is the joint rhythm: the floor, backchannel timing, the relationship trace.

---

## 5. Needs as structure; satiation; the carried constraints

### 5.1 Structure

There are three need structures, and none is a scalar gauge alone:
- **the bond:** a per-person measure of 8 demand atoms at her own affiliative acts, transported against answers and unbidden warmth;
- **pending business:** a measure of up to 256 atoms over her act space with provenance, transported against her releases and his answers;
- **rest and sense:** scalars with dead zones. These are the plain ones, and are kept so.

**Need-conditioned selection** is content-dependent. Pending atoms recharge acts **by their position in act space**, and the bond's drive goes through N̂(a, h), which is act- and context-specific. Hunger for him charges the acts that have in fact been answered warmly by *him*. Something unsaid charges the speech act that says it.

### 5.2 Derivations (by argument)

**D1. The pull is exactly zero at satiation.**
- Every direct bond channel is multiplied by P_b = [Σa^b − θ_b]₊/(A_b − θ_b). With θ_b above the ledger's steady level under contact, P_b = 0 on a finite band.
- N̂_bond's training target is the dead-zoned ledger change. It is zero inside the band, so on-device learning about the bond also stops at satiation.
- **Indirect traces:**
  - The tonus input carrying the bond's pull is P_b-gated, so it stops.
  - The tonus units it already moved relax with their own time constants (up to 30 min).
  - So the pull is exactly zero in the direct channels and decays in the indirect ones. P2 D1 has the same structure. **[OPEN]** whether the slowest tonus units should be excluded from bond input altogether.

**D2. Rate identity.** From P-cons on the bond ledger, for any supply sequence, however warm or frequent:

$$
\frac1T\sum_{t<T}\iota_t\ \le\ \frac{A_b}{T}+\rho_{b0}+\kappa_{\mathrm{rej}}\phi_{\max}\ \xrightarrow[T\to\infty]{}\ \rho_{b0}+\kappa_{\mathrm{rej}}\phi_{\max}
$$

Both terms are innate constants. A partner who answers ten times as warmly only shortens the time to satiation.

**D3. Soliciting does not pay in the long run.**
- More bids raise the supply that *can* reach the bond (K2). They do not raise the demand ledger's refill.
- So by D2 they cannot raise long-run intake.
- Within a deprivation, N̂ may learn which of her acts get answered warmly. Under L25 as narrowed (problem-internal-state.md) this is drive reduction of a satiable need. It is zero at satiation (D1), and it is bounded by the current deficit (the value ceiling, P2 D3).
- The share of bids among her releases is logged as a health statistic, never a target (C13 O4 repair 3).

**D4. Not counting twice (P-excl across time).**
- A bid's quantum is spent at most once.
- His one answer cannot fill two bids beyond its per-tick cap.
- A 10-minute laugh track: no bids are answered (ρ → 0 under H_indep), unbidden supply is gated by ρ, and in any case it is capped per tick.

**D5. Pending business is conserved** (§2.6), and its influence is exactly zero below θ_p (P-zero with a dead zone).
- A pending atom cannot grow except by deposits.
- A deposit needs an act that was truly held, a bid she made, a bid he made, a cold answer, or Claude's content.
- **Rumination loop:**
  - A held atom recharges an act; the act is released (K1 discharges the atom); the release opens a new bid (S2, ≤ m₀); unanswered, the bid ages back into held mass (S7).
  - The loop's mass is bounded by m₀ per cycle. The rising rest load from holding costs it, and so does the nightly η_sleep.
  - That is "protest" in an attachment sense, and it is bounded. **[OPEN]** whether its constants give a healthy or a ruminating agent; it is monitored in the life buffer.

**D6. Imagined satiety is impossible.** Supply positions and masses are computed from (â, ĥ, q, r, π, ρ) on the need-free perception path (§2.1), and the anchors move only by self-observation. A deprived state cannot make his face look warmer to the bond. That is A2's O1 failure (critic C9), excluded by construction.

### 5.3 The carried constraints, checked

| Carried from IS-9 / 00-brief §3.3 | Here |
|---|---|
| The pull fades to exactly zero at satiation | D1 (dead zone on every direct channel) |
| Bond intake only while he is present | π_t multiplies every bond supply mass (answers and unbidden) |
| Per-person baseline (weeks) | T_j: median and MAD over weeks; population prior for the first 30 min; fast tracker drift handled separately |
| Nothing learned targets his expressions | §8 losses: his stream is a prediction target (knowing) through her own generator; no loss, target or sample weight is intake, relief or any function of his expressions. N̂'s target is her own dead-zoned ledger change |
| Own-voice echo masked | AEC + masking of his voice channels while she speaks + 300 ms, in perception, presence, the instrument's response and the bond supply |
| Rate identity | D2 |
| Intake from his affiliative signals, read through her body, bounded (C16) | q^b in her decoder's metric to her own affiliative acts; per-token cap; ledger |
| From signals read before the need moves the state | D6 |
| Agent's own effect discounted or identified | Identified by the release lottery (§2.3), routed into her self channel, and counted as being answered only through conserved bids under the ledger |
| Replays and third parties can feed the bond | **Narrowed:** not while ρ works. Remaining routes: §13 |

---

## 6. Learning by living

### 6.1 What changes, on which clock

| What | Clock | Rule | Signal | Protection |
|---|---|---|---|---|
| Ledgers (pending, bond), needs, provenance | per frame | the equations of §2 | — | conservation laws |
| ΔK_j (response kernel) | per frame | RLS with forgetting γ_K, shrinkage toward 0 (population prior); frozen while Wald is weak | her logged treatments D̃, his residual qâ − μ | prior mean = K₀; bounded rank |
| ρ statistics | per frame | leaky (60 s) | kernel statistics | per-person prior |
| Ownership statistics | per frame | partial-regression covariances on the shadow tonus | D̃, ε | restoring prior; nightly solve |
| Snippet cache | event-written | write score = deposit or discharge mass + β‖e‖-style surprise (SYNTHESIS 4) | ledger events, prediction error | surprise-ranked; recall ledgers deplete |
| Fast LoRA adapters Φ_f (rank 8) on E_φ, poise transformer heads, N̂, F_sp | per turn (5–20 s) | 1–2 Adam steps on a 20 s window mixed 1:3 with replay | 𝓛^live (below) | elastic anchor (below) |
| ΔS_him | per turn | F4's three-factor rule (F4 §5.3) | tonus change versus base expectation | high-confidence columns resist |
| Lexicon | per turn (append) | F4 §5.2, with his-provenance cap | unfitted residual | append-only |
| Ω, T_j, ϱ_j, anchors (self-observation only) | nightly | §2.5; quantile sketches; session pool; tethered drift | — | Procrustes; tethers |
| Consolidated adapters Φ_c | nightly | replay + elastic anchor | — | below |

**The live loss is self-supervised and never "make him do X":**

$$
\mathcal L^{\mathrm{live}}=\underbrace{\sum_t\sum_{\tau=1}^{10}\lVert x_{t+\tau}-\hat x^{\mathrm{him}}_{t+\tau}\rVert^2_{\Sigma^{-1}}}_{\text{predict him with her own generator at his slot}}+\underbrace{\sum_{t}\lVert y_{t+1}-y^{\mathrm b}_{t+1}\rVert^2_{\Sigma^{-1}}}_{\text{her own read-back and efference}}+\underbrace{\sum_{k\ \mathrm{retired}}\sum_{n}\big(\hat N_n(a_k,h_k)-[\Delta P_{n,k}]_{\mathrm{dz}}\big)^2}_{\text{which acts relieved which (dead-zoned) need}}
$$

The response kernel is not in 𝓛^live. It moves only by its moment conditions (§2.3).

### 6.2 Nightly (on the Mac, features only; Principle 7)

1. **Ownership solve** (§2.5), with the restoring prior and Procrustes alignment.
2. **Replay.** Time-stratified reservoir over the life buffer, so each month keeps a quota, plus generative replay from the frozen base model in Seamless mode (F4 §5.5). Losses: 𝓛^live plus the base ELBO terms.
3. **One consolidation rule: elastic anchoring** (SYNTHESIS 15; ma-2026 note):

$$
\Phi_c\leftarrow\Phi'_c-\lambda F\odot(\Phi'_c-\Phi^\star),\qquad F\leftarrow\alpha F+(1-\alpha)(\Delta\Phi)^2,\qquad \Phi^\star\leftarrow\beta\Phi^\star+(1-\beta)\Phi_c
$$

   It replaces F4's EWC and A6's three-mechanism stack (C9 O6 repair iii). In its source it lifted multi-chunk TTT from 26.91 to 29.78–29.99 PSNR, against 28.35 for a fixed anchor. It was tested over 4 chunks, not months **[OPEN]**. After consolidation, Φ_f ← 0.2 Φ_f.
4. **Sleep discharge** of old held atoms (K3), recorded.
5. **Pending archive.** Atoms with φ_p = 0 and age above 7 days move to the snippet cache with their mass. Those with φ_p > 0 stay live. Within the per-person capacity, same-kind atoms within r_merge are merged by mass-preserving barycentres (P2 §5.2.3). A relationship's business is compressed, never deleted.
6. **T_j, ϱ_j, the Γ_j posterior** (shrunk to K₀), the lexicon housekeeping, and the anchor drift.

### 6.3 Stability against forgetting over weeks to months

**Bounded by construction:**
- every ledger lies in [0, capacity];
- charges and brakes are bounded by the leak and the hazard;
- the tonus is a gated convex update;
- the RLS state uses forgetting with a covariance floor.

**What lasts, and where:**
- temperament: the frozen base and the slowly consolidated adapters (elastic anchor);
- repertoire: the append-only lexicon;
- how he lands in her: ΔS_him, key-indexed;
- what they share: Ω and ϱ_j;
- **what is unresolved between them: pending business, which is conserved and not a weight.** A grievance or an unanswered bid survives restarts and a model upgrade of Claude, because it is state with mass, not something learned.

**What learning converges to.** A multi-timescale stochastic approximation: ledgers fastest, then RLS, then adapters, then Ω. Because his responses depend on her, the honest claim is tracking within a chain-transitive set, not a point (A6 §5.3; P2 §5.3).

---

## 7. Outputs, and the coupling to Claude

### 7.1 Face, voice, timing

**Face.** F4 §3.5: arbitration, target posture, inertia, renderer. Training targets are human Seamless streams in reader space. The avatar's present read-back, mostly a mouth smile, is **a live mask**:
- channels the renderer cannot show are still produced by the core and used as efference for her own self-perception;
- they are not used as training targets.

**Voice.** The prosody track for Kokoro comes from the poise field, as in F4. **[OPEN]**: which targets Kokoro can realise.

**Timing.** There is no turn rule:
- speech acts, yield acts on the anti-mirrored floor, backchannels and laughs all come from the population;
- z^we's head gives the joint floor hazards.

**Reflexes.** Startle, blink and visemes are added in control space.

### 7.2 Claude: transcript, clock, ≤ 3 lived snippets; the core picks the draft (K9)

**Claude gets:**
- the transcript;
- clock facts: date, time of day, time since the last conversation;
- **at most 3 verbatim lived snippets**, retrieved by a recall Ledgered Transport:
  - its demand is the top pending atoms' φ_p(m_i) plus the bond's P_b-weighted anchors;
  - its supply is cached episodes with recall ledgers;
  - its cost is the act-space distance between the atom's key and the episode's key.

  So what she is holding brings back **the words of the lived moment where it began**. For example, the exchange in which her bid was answered coldly, or the sentence she did not say. The snippets carry their dates and no scores. Recall ledgers deplete, so the same moment is not resent until it recovers.

**Claude gets no body report, no numbers, no state words.** C13 O1 and C14 O1 found F4's report was numeric, and it is removed.

**Drafts.** Claude writes K = 3. Each draft's phrases become speech acts a^sp_{d,p} = F_sp(Enc(phrase), z^me, ι). The core scores each by **its own likelihood of saying it**:

$$
\ell_d=\log\Pr\big[\text{release of }a^{\mathrm{sp}}_{d,1}\ \text{within }2\ \mathrm s\ \big|\ \mathcal S_t\big]
$$

- The probability comes from a 2 s rollout of the population with the speech act recruited.
- Its entry charge includes the pending recharge: a draft that says the unsaid thing is readier.
- It is reduced by effector conflict and by brakes.
- d is sampled from softmax(ℓ_d / T_d), at most log 3 nats per turn, and **its propensity is logged**. That makes the words a randomised treatment too (§2.3).

**Downward channels.** Claude's output, allowed by K9:
- an optional inner note, which deposits an intent atom (S5) and charges compatible acts;
- candor χ^C and per-effector hold η^C, which reach only the brakes.

Claude can compose her only **by braking**. Braking shows as tension and leakage, raises the rest load, and leaves unsaid or held mass, which comes back to Claude as lived snippets and as which drafts win. Claude no longer *sees* the cost as a meter. That is the price of K9, and it is the same price people pay.

**Timing of Claude calls** may be state-driven (C16 S1): an ASR end-of-utterance, or a large pending discharge or deposit. That changes when Claude processes, not what it reads.

---

## 8. Training spec (cloud GPUs)

### 8.1 Data

All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people. Each session is used twice, once with each participant as "her", so about 8,130 her-hours, or **2.93 × 10⁸ frames at 10 Hz**.

**Per participant per frame:**
- the live face tracker's 52 blendshapes, head and gaze, re-extracted from the video so training and deployment perception match (human reader space);
- 8 prosody channels from that participant's audio;
- VAD, floor and murmur;
- the transcript with word times, through MiniLM.

**The denylist is enforced.** No emotion or self-report annotation enters any loss.

**One-off transcoding** (face tracking on the video, prosody): **$200–600**, which is A6's estimate for the same job, to be measured on a 1 % pilot. Moving about 27 TB is the main cost and time risk.

### 8.2 Stages and losses

1. **Act vocabulary** (E_φ, D_θ, signatures, phase landmarks, **held branch**).
   - A VAE over 3 s windows of both participants, plus the cycle loss, plus 𝓛_sig (F4 §6.3).
   - The held branch learns leakage and stiffness signatures from windows whose act completes later (the act's own future, appended 1 s).
   - The innate display templates are then encoded to their act codes. Lexicon: k-means, J₀ = 2,048.
2. **Release pinning** (C14 O6 repair). Run E_φ on each person's own stream. Act onsets (fitted phase crossing 0 with q > θ) are **self-labels from her own motion, not emotion labels**. They pin the release events in stage 2: the ELBO infers only charge and brake paths **between** known releases.
3. **Her own motor prior** (SYNTHESIS 22). The poise ecology, tonus and needs are trained with **all partner pathways off**: no resonance, no his-tokens, no z^him or Ω writes. The data is every stream, with her words as Claude's "say" stand-in at a random lead of −0.5 to 3 s.
   - **Objective:** the ELBO of her motor stream (F4 §6.2), with releases pinned.
   - **The posterior** runs inside the prior's filtering loop. It is a VRNN-style per-frame innovation posterior with a bidirectional summary of the 60 s window, which answers C14 O9.
   - **Recruitment** uses Gumbel top-k with straight-through (C13 O6).
   - **Brakes:** a KL keeps β near the innate-mean prior β* unless the output needs holding (C13 O5 repair 1, C14 O6). The leakage and stiffness likelihood terms are up-weighted (C13 O5 repair 2).
4. **Partner pathways** (stage 2b). Zero-initialised gated cross-attention and LoRA (rank 16) add:
   - resonance;
   - his mirror population **with the same weights** (SYNTHESIS 21);
   - the ownership-gated tonus write;
   - the shadow tonus;
   - the IV loss with a pseudo-instrument;
   - the bond and pending ledgers.

   Losses:
   - the full ELBO;
   - 𝓛_mirror on his stream through her decoder, played and held branches (F4 §6.3);
   - 𝓛_turn;
   - 𝓛_soma;
   - 𝓛_N̂ (dead-zoned);
   - a partner-residual norm penalty;
   - **𝓛_IV.** Seamless has no logged lottery, so the instrument is the posterior's inferred charge innovation ξ̂ for "her". It is biased under hidden common drivers (A6 §7: about 2× in case D), so it is used only as the **shrinkage target** K₀. It is complemented by natural experiments: VAD-detected exogenous interruptions (C8 O5 repair b).

   **Ownership in pretraining:** Ω is sampled per sequence with **per-eigenvalue** perturbations ω_i ~ Beta around ω_pop,i, and the poise transformer is FiLM-conditioned on the spectrum's histogram (C9 O4 repairs i–ii). ω_pop is computed from the shadow statistics on a 2 % sample with the pseudo-instrument, separately for familiar and stranger sessions.
5. **Ledger meta-training** (C5 O5 repair). This runs on V00's 195 repeat actor pairs (up to 12 sessions, median 27 interactions per pair) and on V02's familiar/stranger sequences.
   - Ledgers (bond per person, pending) and Ω are **carried across sessions**, with a simulated night between sessions (K3, archive, Ω solve).
   - The outer loss is next-session prediction of her own stream.
   - Initial ledgers are randomised over their full range elsewhere, so the model learns the mapping from ledger to behaviour without relying on Seamless to fix ledger values (C4 O3).
6. **Robustness:**
   - perception noise and dropout;
   - his-stream substitution in 10 % of windows (Δ_User);
   - Claude lead and lag;
   - persona interpolation;
   - simulated echo leakage, to train the mask.
7. **Claude channel without labels.**
   - "say" is her own utterance.
   - The **inner-note slot is trained on her own upcoming words, 3–10 s ahead**. It is never a Claude-written appraisal, so there are no labels below Claude (00-brief §3.3).
   - Candor and hold are regressed so that they reproduce the posterior's inferred brake residuals (F4 stage 4).

### 8.3 Architecture and compute

**Size:** about 21 M trainable parameters (table in §9) plus frozen MiniLM. The FLOP count follows F4's measured breakdown plus the additions.

| Per her-frame, forward | MFLOP |
|---|---|
| E_φ on his window + one AbS step with held branch | 330 |
| Her poise transformer (72 tokens × 3 layers, d = 256) + heads | 400 |
| His mirror population (16 slots + 8 context tokens, same weights) + decoder | 150 |
| Decoder for her slots, somatic maps, poise field | 135 |
| Tonus + shadow tonus, needs, conflict kernel, arbitration, inertia | 10 |
| Ledger transports: pending (≤ 256 × 70, L = 4), bond (8 × ≤ 8), answer | 1 |
| Posterior (amortised per frame) | 40 |
| **Total forward** | **≈ 1.07 GFLOP** |

**Per epoch.**
- Forward + backward + checkpoint recompute ≈ 4.3 GFLOP per frame.
- × 2.93 × 10⁸ frames ≈ **1.26 × 10¹⁸ FLOP per epoch**.
- The slot recurrence and the ledgers' min/clip make the loop sequential over time (P2 §0.5), so training parallelises over about 512 streams per batch.
- Effective throughput: 60–120 TFLOP/s on one H100 (bf16, d = 256 matmuls over about 37 k rows). That gives **3–6 H100-h per epoch**.

| Stage | Epochs (equivalent) | H100-h |
|---|---|---|
| 1 act vocabulary (≈ 4 M params, windows at stride 5) | 20 | 8 |
| 2 pinning (inference only) | 1 | 1 |
| 3 own motor prior | 3 | 9–18 |
| 4 partner pathways | 5 | 15–30 |
| 5 ledger meta-training (V00/V02 sequences, ≈ 30 % of data, 3 passes) | ≈ 1 | 3–6 |
| 6 robustness + 7 Claude channel | 1.5 | 5–9 |
| **Main run** | | **≈ 40–70 H100-h** |

**Cost.**
- At RunPod Secure H100 SXM $3.99/h (gpu-cost note): **$160–280 per main run**.
- With a 2× contingency for the sequential loop and Gumbel recruitment: **≤ $560**.
- On A100 at $1.79/h, at about 2.5× the hours, about the same cost.
- **Sweep after the choice:** 10 configurations at 25 % of the data for 2 epochs (≈ 5 epoch-equivalents) ≈ 15–30 H100-h ≈ **$60–120**, plus 2 full reruns.
- **Programme total, including transcoding:** about **$450–1,300**.

The critics' estimates for F4 were $1–3k (C13, C14). Pinning the releases is what removes most of the posterior's freedom and the epochs it would cost. If pinning fails, budget up to their figure.

---

## 9. Inference spec (M1 Pro 16 GB; ≤ ~3 GB; real time)

| Module | Params |
|---|---|
| Act encoder E_φ (4-layer transformer, d = 256) incl. held head | 3.4 M |
| Decoder D_θ + signature heads | 0.7 M |
| Poise transformer (shared by her and his populations) + FiLM + heads | 3.0 M |
| Context projections, F_sp, z^we head | 0.8 M |
| Tonus cell (main and shadow share weights) | 0.75 M |
| Somatic map S + ΔS_him | 1.2 M |
| Response kernels K₀ (5 bins, rank 16, context net) + per-person ΔK | 0.5 M |
| N̂, ledger-gain params, inertia constants | 0.3 M |
| His voice front-end (prosody/voice-quality CNN at 50 Hz) | 6.0 M |
| Act lexicon (≤ 16,384 × 128) | 2.1 M |
| LoRA (fast + consolidated) + elastic state (anchor, importance) | 0.9 M |
| **Core total** | **≈ 19.7 M** |
| Frozen MiniLM-L6 class sentence encoder (event-driven) | 22.7 M |

**Memory.**
- Weights: about 85 MB at fp16.
- RLS states: 5 × 128² × 4 B ≈ 0.3 MB per person.
- Ledgers and populations: < 1 MB.
- Snippet cache: ≤ 10⁵ × 0.5 KB ≈ 50 MB.
- Activations: < 30 MB.
- On-device learning (fp32 adapter masters, Adam, replay mini-batch): about 80 MB.
- **Total: under 0.35 GB**, well inside the about 3 GB the state model may use.
- The life buffer (act-code streams, ≈ 10 MB per hour of life) is kept on SSD.

**Per 100 ms frame.**
- Compute: about 1.0 GFLOP, without the posterior and with the voice front-end's 30 MFLOP. That is about 10 GFLOP/s.
- On the M1 Pro GPU through MLX or Metal at 10–20 % of peak, plus kernel dispatch (≈ 40 kernels): **3–8 ms per frame**. That is a real-time factor of about 0.05, comparable to the measured MaAI VAP step (9 ms).
- Ledger LTs (L = 4 iterations): < 0.3 ms.

**Event costs (background, ≤ 1 Hz).**
- Draft scoring: 3 × (MiniLM ≈ 3 GFLOP + a 20-frame population rollout ≈ 12 GFLOP) ≈ 45 GFLOP, about **40–90 ms**.
- Recall LT: < 1 ms.
- Per-turn adapter step: about 0.3–0.5 s on a background queue.
- Nightly replay, ownership solve (256 × 256) and archive: minutes.

**The whole live stack** is the measured 8.9 GB without the state, plus under 0.35 GB: about 9.3 GB, under 12 GB.

**Must be measured:**
1. ms per frame and p95 jitter with the full stack running;
2. **first-stage strength of the release lottery** per effector group: the fraction of releases with propensity in [0.1, 0.9], and the Wald statistic after 5 and 30 min of live talk;
3. the AEC and mask's residual leakage of her voice into his channels;
4. a gaze-offset calibration per setup (F4 open 2);
5. plan quality of the ledger LTs at L = 2, 4, 8;
6. the background learning's interference with the 10 Hz loop.

---

## 10. Evaluation (information for after the choice)

**Published, as published (a floor):**
- **Full-Duplex-Bench v1 and v1.5** on the live stack (pause handling, backchannel, smooth turn-taking, interruption);
- **VAP's event evaluation** (shift/hold, shift prediction, backchannel prediction) on held-out Seamless, with the MaAI VAP as the floor;
- the listener-response protocols in notes/backchannel-and-listener-response.md.

**Developmental and contingency protocols (A6 §9):**
- **Still face** (Tronick; Mesman 2009 effect directions). Inside the state:
  - open-bid mass rises, then ages into held mass;
  - answer supply is zero;
  - brakes on bid acts rise over repeated unanswered bids;
  - at reunion, held atoms of his provenance discharge through re-bids answered warmly.
- **Live–replay–live (double video):**
  - ρ → 0 within about 1–2 min;
  - bond supply → 0;
  - the **pre-registered internal prediction**: the identified response r → 0 in replay, and no K2 discharge.
- **Contingency acceptance tests** (contingency-causal-synthesis §4.9): autonomous partner, replay, 1 s delay probe, a copier (H_self), a hidden common driver.

**Continual learning:**
- the GEM score matrix with ACC, BWT and FWT, with sessions or days as tasks and the frozen base as the FWT baseline;
- De Lange's continual evaluation (min-ACC, WC-ACC, stability gap) at each simulated night;
- CLEAR's next-period score.

**Long-horizon tests from Seamless sessions in sequence:**
- **V00 repeat pairs**, with ledgers carried. Scores:
  - next-session NLL;
  - answered-bid rate across sessions;
  - pending mass carried across the session boundary, and whether held atoms re-surface as recharged acts in the next session.

  **Stated limit:** compressed time, because Seamless has no dates.
- **V02 familiar versus stranger** within person: shared mass s̄, answered bids per minute, misfit flux.

**M6 harness:** n_t = [z^me ; Θ ; pending mass by kind and provenance ; P_b, P_r, P_s], centred per person.

**Design-specific tests:**
1. **Conservation under adversarial supply.** A looped laugh track, a mirror of her own face, a copier, and a hyper-responsive scripted partner. Bond intake stays ≤ demand + refill, and behaviour does not escalate over simulated weeks (D2–D4).
2. **The brake falsifier:** improvised against naturalistic sessions (§3.3).
3. **Tonus-only ablation** (§3.3).
4. **Δ_User** on every partner pathway: resonance, mirror population, the IV kernel.
5. **Held-perception test.** On Seamless windows where a person's smile is later released after visible leakage, ĥ should rise before the release. On windows without a later release, it should not.

**Ablations, with predicted changes (Principle 5):**

| Ablation | Predicted change |
|---|---|
| Brakes fixed (β ≡ β*) | No leakage or stiffness signatures. Bursts after holding become noise. ELBO worse on the held signatures; no composure under candor |
| Pending deposits removed (held charge vanishes, F4 as written) | No carry-over between turns or sessions. Repeated suppression is never discharged later. Unsaid content does not resurface. Snippets are no longer driven by what she holds |
| Bids removed (bond fed by unbidden warmth only) | Bond intake indifferent to whether she is answered. Still-face bids do not escalate then brake |
| Bond quality removed (presence only) | A cold hour satisfies as much as a warm one (C16 S4) |
| Lottery made deterministic | ρ cannot reject replays (replays feed the bond). The kernel becomes confounded. Ownership cannot move |
| Ω fixed at ½ | z^him = z^me (no model of his slow state). Contagion and concern cannot be told apart. No relationship-specific shared mass |
| Social-biofeedback routing removed (r written as his) | Her self-state stops depending on how he responds to her. MI(z^me ; r) stays flat |
| Dead zones removed | Bids and drive persist at a low rate after satiation |
| His mirror population removed | No perception of his restraint. μ_t worse. ĥ unused |

---

## 11. Which round-A objections the cross-breed repairs

| Critic file, objection | Repair in B4 | Where |
|---|---|---|
| critic-C13 O1; critic-C14 O1, S1 (K9: numeric body report) | Removed. Readiness-likelihood draft selection with logged propensity; ≤ 3 lived snippets retrieved by pending business | §7.2 |
| critic-C13 O2; critic-C14 O2, S3 (pull never exactly zero) | Dead zones on every direct pull channel and on N̂'s targets | §2.7, §5.2 D1 |
| critic-C13 O3; critic-C14 O4, O5, S2, S4 (presence, baseline, echo) | Explicit π_t; T_j over weeks with a separate drift tracker; AEC + voice-channel mask, including the anti-mirrored floor | §2.1, §5.3 |
| critic-C13 O4; critic-C14 O3 (relief learner drifts to soliciting) | Ledger rate cap (D2–D3); unbidden warmth term (C13 O4 repair 1); bid share logged as a health statistic | §2.7, §5.2 |
| critic-C13 O5; critic-C14 O6 (brake invented where none was felt) | Releases pinned from her own motion; brake KL to an innate-mean prior; up-weighted leakage and stiffness likelihood; the improvised/naturalistic falsifier | §8.2, §3.3 |
| critic-C13 O6 (discrete recruitment) | Gumbel top-k in training, hard replacement live | §8.2 |
| critic-C13 O7 (the mood layer may do all the work) | No free attention pool; the tonus sees acts only through S, J_S r and Θ; tonus-only ablation as a test | §2.5, §3.3 |
| critic-C13 O8; critic-C14 (no model of his slow state) | z^him from the ownership split, plus his mirror population with her weights | §2.2, §2.5 |
| critic-C13 O9 (his mannerisms take over) | Per-effector cap on his-provenance prototypes in recruitment | §4 |
| critic-C14 O7 (long intentions have no slot) | Pending intent and held atoms recharge long-lived acts | §2.6 |
| critic-C14 O9 (training the stochastic population) | Pinned releases, posterior in the filtering loop, Gumbel recruitment | §8.2 |
| critic-C14 O10 (constants close to rules) | ν_ab learned in [1, 2]; speech mixing learned; only physical limits fixed | §2.4 |
| critic-C8 O1 (ownership measured on the state it routes) | Slot ownership is exact provenance bookkeeping. Tonus ownership is measured on an ungated shadow tonus with a restoring prior toward ½ | §2.4, §2.5 |
| critic-C8 O2 (routing against the loss) | His prediction is μ (his population) + r (kernel, outside the field); the field direction of r is assigned by the instrument only | §2.2, §2.3 |
| critic-C8 O3 (ownership is amplitude) | LayerNorm on readouts; z^we has its own head (joint floor and backchannel, ϱ) | §2.5 |
| critic-C8 O4; critic-C9 O2 (instrument too weak) | The instrument is every release (propensities exact at the margin), plus drafts and timing jitter; Bayesian shrinkage to K₀; freeze when weak | §2.3 |
| critic-C8 O5 (pseudo-instrument bias) | Shrinkage target only; natural experiments (exogenous interruptions) | §8.2 |
| critic-C8 O6; critic-C9 O5 (synthetic viscera decide the regions) | No synthetic viscera. The body is the motor body, whose held tension is real state on both sides | §1 |
| critic-C9 O1 (linear, global ownership) | Slot provenance is per act and per moment. The tonus spectrum stays global, with a context-conditional ω(κ) as an option **[OPEN]** | §2.4, §13 |
| critic-C9 O3 (clipping breaks the instrument) | The treatment is the logged release decision, before the limits | §2.3 |
| critic-C9 O4 (pretrained field never sees the ownership path) | Per-eigenvalue Beta sampling + FiLM on the spectrum | §8.2 |
| critic-C9 O6 (Principle 10 add-ons) | ρ derived from kernel statistics; one consolidation rule; no viscera | §2.3, §6.2 |
| critic-C8 O7; critic-C9 O7 (empathic term) | Not included. Care arises through z^him in the act prior only. If the operator wants a bounded one-sided term on z^him, it is A6's form with w = w_max s̄ **[operator decision]** | §13 |
| critic-C4 O1; critic-C5 O3 (strata as named states) | Strata never enter dynamics; only the raw (u, w, f, g, sign G); kinds are bookkeeping of sources and sinks | §2.6, §3.1 |
| critic-C4 O2; critic-C5 O4 (smile-radius anchors; near-binary quality) | Multi-effector anchors at her innate display acts, in her decoder's metric; graded q^b; words read as her speech act | §2.7 |
| critic-C4 O3; critic-C5 O5 (ledgers unidentifiable from Seamless) | Randomised initial ledgers; ledger meta-training on V00/V02 sequences | §8.2 |
| critic-C4 O4; critic-C5 O6 (everything wears) | LT is used only for the two ledgers and recall; perception and the poise transformer do not deplete | §2.6 |
| critic-C4 O8; critic-C5 O2 (bond not person-specific) | A per-person bond ledger | §2.7 |
| critic-C5 O1 (aversive input cannot touch the bond) | Misfit flux raises the bond refill (bounded); a cold answer's mass returns as held pending business | §2.7 |
| critic-C16 S4 (intake ignores warmth) | Quality is the distance to her own affiliative acts in her own body's metric; it applies to answers and to unbidden warmth | §2.7 |

---

## 12. The converged repairs of 00-brief §3 item 3

| Repair | Applied |
|---|---|
| **K9:** transcript, clock, ≤ 3 verbatim lived snippets; core picks among K drafts by its own likelihood of saying each | Yes (§7.2). The likelihood is the probability that her population releases the draft's speech act within 2 s |
| **Satiation:** pull exactly zero (dead zone) | Yes (§2.7, §2.8, §5.2 D1). Indirect decay through the slowest tonus units is stated as **[OPEN]** |
| **Bond intake:** | |
| his affiliative signals read through her body, bounded | Yes, q^b in her decoder's metric to her own affiliative acts; per-token cap; ledger |
| only while present | Yes, π_t |
| read before the need moves the state | Yes, the need-free perception path (D6) |
| own voice masked | Yes |
| long-run per-person baseline | Yes, T_j over weeks |
| own effect discounted or identified | **Identified** by the release lottery (§2.3), and then deliberately **counted** as being answered, through conserved bids under the ledger's rate cap. This is the cross-breed's answer to F4 against A6 (§2.7) |
| **No learned output trained toward his expressions; no labels below Claude** | Yes (§5.3, §8.2 stage 7: the inner note is trained on her own upcoming words, never on Claude-written appraisals) |
| **Train in human reader space; avatar face a live mask** | Yes (§1.1, §7.1) |

---

## 13. What the design cannot express, and what is open

### Cannot express

- **States without movement, in fine grain.** Quiet contentment and calm are represented only by tonus (z^me, z^we) and sated ledgers. The design's richness is in what is held and what moves (C14 O8).
- **Interoception beyond the motor body.** There are no viscera: no heartbeat, breath-as-need, hunger or pain. Her "body" is muscles, voice, timing and what is held in them. Rest and sense are its only scalar needs.
- **Touch,** the strongest satiator in Liu…Dulac, is absent.
- **Triadic states.** One partner at a time. A third person is noise, or a different j at another time.
- **Causal effects of large, rare, unrandomised acts** (a long silence, a topic change) beyond the kernel's local, 8 s, act-level model.
- **Slow elicitation over hours** that warms him is not separated from his own warmth by the 8 s kernel. It can feed the bond through unbidden warmth, within the rate cap.
- **Language development.** Claude's words are fixed. She shapes language only by draft choice (≤ log 3 nats per turn), timing, prosody, and the snippets her pending business brings back.
- **Negative bond mass.** He cannot *remove* her bond. Rejection raises her demand and leaves held business. It does not drain the ledger.
- **The full face, today.** The avatar's read-back shows a mouth smile. The other channels exist only as efference.

### Open

1. **Instrument strength.** Whether release propensities are graded often enough, per effector group, for the kernel and the ownership spectrum to move within weeks of an hour a day. To be measured (§9 item 2).
2. **Brake identifiability.** Pinning removes most of the posterior's freedom to invent holding. Whether the remaining charge and brake paths between releases carry real holding is what the falsifier tests (§3.3). Holding that leaves no trace remains invisible from motion data.
3. **The constants.** m₀, T_bid, θ_b, θ_p, λ_p, λ_b, λ_ans, κ_u, κ_rej, φ_max, η_sleep, M_tot and A_b are set from proportions (Liu…Dulac for the bond's plateau and satiation; the rest guessed). The healthy range of the bid–hold–re-bid loop (D5) is unknown.
4. **Cold answer as hurt.** The misfit split uses a threshold λ_b in her own act metric. Whether "far from what I make when content" is the right test of an answer's warmth is an empirical bet. A serious, caring answer may land far from smile-like anchors. The voice and gaze anchors and the words-as-her-speech-act token are meant to cover it, untested.
5. **Copy against answer.** Mirroring routes into her self channel (social biofeedback) and also counts as being answered, if ρ says live. Whether a partner who mostly mirrors should satiate her as fast as one who replies differently is not decided by the equations. It is set by f_self and by the anchors.
6. **Ownership on a nonlinear tonus.** It is linear and global, and its stability across nights rests on Procrustes alignment. A context-conditional ω(κ) (C9 O1 repair i) is an option.
7. **Slowest tonus units and the exact zero** (D1): exclude them from bond input, or accept the decay.
8. **The empathic term on z^him:** an operator decision. Default off.
9. **The pseudo-instrument** on Seamless sets K₀ and ω_pop with bias. How much the starting point is off is unmeasured.
10. **Elastic consolidation over months.** It is tested over 4 chunks in its source, not over a stream that never ends (ma-2026 note).
11. **The Kokoro prosody range,** the MediaPipe gaze offset per setup, and the AEC residual.
12. **Training dynamics** of a 64-slot population with a 16-slot mirror at his slot, two ledgers and pinned releases. The cost range in §8.3 assumes pinning works.
13. **Identity of j.** Taken from the session (single operator); there is no person recognition.
14. **Seamless can test little of the slow parts.** Pending business over days, the bond's 5-day plateau and ownership development can only be partly tested on compressed-time V00/V02 sequences. The rest is tested by living with the operator.

---

**Sources used.**

Candidates and critiques:
- candidates/is-v2-fresh/F4-poise-ecology.md;
- round-A/A6-developmental-co-regulation.md;
- round-A/P2-mathematics-primitive.md;
- critic-C4, C5, C8, C9, C13, C14, C16.

Sweep notes (notes/sweep-2026-12/): SYNTHESIS.md ingredients 3, 4, 15, 21, 22, and the underlying notes:
- nagano-2026-dyaplex-speech-motion-duplex;
- maluleke-2025-magnet-multi-agent-diffusion-forcing;
- chu-2025-unils-internal-motion-prior-listener;
- huang-2026-learn2chat-interaction-modulation;
- cai-2026-echo-anchor-residual-dyadic-face;
- wu-2026-world-t3-rls-ttt-memory;
- cui-2026-hola-hippocampal-linear-attention;
- ma-2026-elastic-ttt-fast-spatial-memory.

Repository research:
- research/contingency-causal-synthesis.md (IV identification, first-stage strength, the bias of case D);
- research/seamless-interaction.md (V00 repeat pairs, V02 familiarity, improvised against naturalistic);
- notes/gpu-cost-and-mac-inference-2026.md (prices).

Through the donors' citations:
- Liu…Dulac 2025 (social need and satiety);
- Keramati and Gutkin 2014 (drive forms and the value ceiling);
- Gergely and Watson (social biofeedback).
