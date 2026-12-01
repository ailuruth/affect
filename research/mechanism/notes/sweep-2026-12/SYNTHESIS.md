# Synthesis of the December 2026 literature sweep: 25 ingredients

Written 2026-12-01. This sweep produced 99 notes and seven screening files (`_screening-topic-1.md` … `_screening-topic-7.md`), all in this folder. Every arXiv id cited in the notes was checked against the arXiv API on 2026-12-01, and each id returns the title the note gives. The one note without an arXiv id is Masset 2025, cited by its Nature DOI.

**What this file is.** A list of operations, not a system. Each ingredient gives:
- the operation as an equation;
- what it does, in plain words;
- the notes it comes from;
- which goal it serves;
- what it costs at inference.

**Goals.**
- **S** = a rich internal state.
- **L** = learning by living (online, from one stream, without forgetting).
- **P** = reading the partner through its own body (the agent's own dynamics and generator used to model him).

Costs assume the internal state runs at about 10 Hz on one Apple-silicon Mac.

**Caveat that applies to everything below.** None of these papers runs on a live affective face-and-voice stream of one person over months. Every claim of fit to that setting is my extrapolation, and the notes mark which results were seen and which were not.

---

## A. Writing to a fast memory: what to store, and how strongly

### 1. Uncertainty-weighted associative write (a Kalman delta rule)
$$P_t=A_tU_{t-1}A_t^\top+\mathrm{diag}(v_t),\quad g_t=\frac{P_tk_t}{s_t+k_t^\top P_tk_t},\quad M_t=(I-g_tk_t^\top)A_tM_{t-1}+g_tx_t^\top,\quad U_t=P_t-g_tk_t^\top P_t$$
$M$ is a key→value memory; $k_t$ a key and $x_t$ a value; $A_t$ the per-channel decay; $v_t$ *volatility* (how much the association itself may have changed); $s_t$ *stochasticity* (how noisy this reading is); $U_t$ the memory's uncertainty.

**What it does.** The write is a Kalman update. The memory writes hard when it is unsure and the cue is clean. It writes softly when the cue is noisy or the memory is already confident.

**Why it matters.** It is the first primitive in the sweep that tells apart "he has changed" (high $v$, so write more) from "this frame is noisy" (high $s$, so write less). Gated DeltaNet and Kimi Delta Attention are the special case $P_t=\rho_tI$. The diagonal version (Voltic-D) keeps one variance per key channel. The variance is readable as confidence: the output variance is $q^\top Pq$.

**Sources:** hejabi-2026-voltic, dowling-2026-bayesian-layers-memory-by-design, kimi-team-2025-kimi-linear-kda (the special case), hu-2025-comba (the same write seen as closed-loop feedback, with output feedback $o_t=S_t(q_t-dk_t)$).

**Goal:** S, P.

**Cost:** $O(d_kd_v)$ per step plus $O(d_k)$ for the diagonal uncertainty. Recurrent, constant memory, no backprop at test time.

### 2. Precision as a state variable with built-in inertia
$$\lambda_t=\rho_t\lambda_{t-1}+\phi_t,\quad \rho_t=\frac{1}{\bar a^2+\bar p\lambda_{t-1}},\quad \phi_t=k_t^2\Lambda^v_t;\qquad \eta_t=\rho_t\bar a\,\eta_{t-1}+k_t\Lambda^v_tv_t,\quad \mu_t=\eta_t/\lambda_t$$
These are per-channel Kalman filters in information form:
- $\lambda$ is the precision, i.e. confidence;
- $\bar a$ and $\bar p$ are the decay and diffusion of an Ornstein–Uhlenbeck (OU) prior;
- $\Lambda^v_t$ is the precision the token claims for itself.

**What it does.** Confidence builds with consistent evidence. The forget gate $\rho_t\bar a$ shrinks as confidence grows, so the more certain the state, the slower it moves. This is inertia that comes from the filter's own algebra, not from a tuned time constant. Because the precision update is a Möbius map, it composes associatively and trains as a parallel scan.

**Sources:** shaj-2026-kalman-linear-attention. The same Möbius-scan trick is used in farsang-2026-riccati-ssm.

**Goal:** S. It ties to the repo's persistence and inertia findings (K11 in constraints.md).

**Cost:** $O(d)$ per step.

### 3. Locally optimal online regression (always-best map from own state to his response)
$$G_t=\gamma_tG_{t-1}+\beta_tv_tk_t^\top,\quad H_t=\gamma_tH_{t-1}+\beta_tk_tk_t^\top,\quad o_t=G_t(H_t+\Lambda)^{-1}q_t$$
The recursive-least-squares (RLS) form, used by World-T3:
$$g=\frac{P\phi}{w^{-1}+\phi^\top P\phi},\quad W\leftarrow W+(v-W\phi)g^\top,\quad P\leftarrow P-g\phi^\top P$$

**What it does.** Every step, the memory holds the *exact* ridge-regression fit of all forgetting-weighted pairs seen so far. A delta rule takes only one gradient step on the newest pair. The whitening by $(H+\Lambda)^{-1}$, or $P$, means correlated, repeated cues (a stream at 10 Hz is highly autocorrelated) do not count again and again.

**Why it matters.** It is a natural form for "given my state $k$, what does he do $v$", learned during one conversation.

**Sources:** von-oswald-2025-mesanet, wu-2026-world-t3-rls-ttt-memory.

**Goal:** P, L.

**Cost:** $O(d_k^2)$ state. A linear solve per step: MesaNet uses a few conjugate-gradient steps, RLS uses a rank-1 update. For $d_k\le64$ this is trivial at 10 Hz.

### 4. Surprise-ranked exact episodic cache beside the recurrent state
$$m_t=\beta_t\|e_t\|,\quad e_t=v_t-k_t^\top S_{t-1};\qquad o_t=q_t^\top S_t+\lambda_t\sum_{j\in\mathcal V_t}\mathrm{softmax}_j\big(\tilde q_t^\top\tilde k_j/\sqrt d\big)v_j$$
**What it does.** Next to the compressed state $S$, the agent keeps the exact $(k,v)$ of the $w$ items whose write changed the state most: write strength times error. It reads them with a sharpened softmax.

**Why it matters.** The moments that surprised the agent most stay recoverable word for word, while everything else is blended into the state. This is a hippocampal index on top of a neocortical summary, and $m_t$ is a ready-made candidate for what gets consolidated at night.

**Sources:** cui-2026-hola-hippocampal-linear-attention. A cousin is lin-2025-sparse-memory-finetuning (ingredient 14).

**Goal:** L, S.

**Cost:** $w=64$ slots per layer. One extra softmax over 64 entries per step.

### 5. Fixed slot table for discrete modes (length-independent)
$$h_t=\mathrm{rd}\big(\theta_{x_t}\,\mathrm{rd}(h_{t-1})\big),\qquad \mathrm{rd}(h)=\mathbf 1_{\arg\max_jh_j}$$
**What it does.** Each input selects a transition table among $d$ attractor slots, and the state snaps back to the nearest slot after every step.

**Why it matters.** The paper proves that any stable linear recurrence ($\rho<1$) at finite precision can only realise *definite* automata: it eventually forgets which discrete mode it is in. The restoring step is what lets a mode persist indefinitely. Example modes are relationship phase, whose turn it is, or "we are in a quarrel".

**Sources:** brandoit-2026-length-independent-state-tracking-nfsm.

**Goal:** S.

**Cost:** $O(d^2)$ per head per step with a small $d$.

---

## B. Shaping the internal state's own dynamics

### 6. Damped oscillator bank, with frequency and half-life set separately
$$x''=-Ax-Gx'+Bu,\qquad |\lambda_i|=\frac{1}{\sqrt{1+\Delta t_iG_i}}$$
This is D-LinOSS. Mamba-3 gives the same effect as a data-dependent rotation: $h_t=e^{\Delta_tA_t}R_t(\theta_t)h_{t-1}+\Delta_tB_tx_t$.

**What it does.** A bank of forced, damped resonators. Stiffness $A$ sets the frequency and damping $G$ sets the decay. They do not interfere, and every stable eigenvalue can be reached.

**Why it matters.** It gives a natural substrate for rhythmic parts of the internal state: breathing-like arousal, turn rhythm, the beat of backchannels. Real-diagonal SSMs cannot represent phase. Mamba-3's rotations solve parity and modular counting, which real-valued SSMs cannot.

**Sources:**
- boyer-2025-d-linoss-learned-damping;
- rusch-2025-linoss-oscillatory-state-space;
- lahoti-2026-mamba-3;
- farr-2026-streaming-rl-partial-observability-rtrl (the same complex-diagonal recurrence makes exact online real-time recurrent learning, RTRL, cost $O(|\psi|)$; see 11).

**Goal:** S.

**Cost:** $O(m)$ per step, plus a parallel scan for training.

### 7. Availability-gated coupling between banks (self ↔ partner, face ↔ voice)
$$y''=-P_ny+B\tilde u,\quad P_n=A-D_{a^n}CD_{a^n},\quad \sum_{j\ne k}|c_{kj,r}|\le(1-\epsilon)\alpha_{k,r}$$
**What it does.** There is one oscillator bank per stream. Banks are joined by springs $C$ that act only when *both* streams are present ($a_k a_j$). Each unit's coupling is budgeted so that $P_n$ stays positive definite whatever the pattern of missing streams.

**Why it matters.** Energy can grow only at the moments a stream switches on or off, and the bound is $E_N\le E_0e^{2\gamma V_N/\mu}$. It never grows with sequence length. This is a guarantee-carrying way to let the agent's body bank and its model-of-him bank pull on each other only while he is visible or audible, so that his face dropping out (he turns away) cannot destabilise the agent's state.

**Sources:** rahman-2026-camos-coupled-oscillatory-ssm.

**Goal:** P, S.

**Cost:** $O(Md)$ per step with a diagonal implicit step.

### 8. Power-law forgetting from a log-spaced leaky bank
$$s_{t,m}=e^{-\Delta_t\lambda_t^{1/\alpha_t}/\tau_m}s_{t-1,m}+\tilde\beta_{t,m}b_{t,m}u_t,\qquad h_t=\sum_mc_{t,m}s_{t,m},\quad \tau_m=\tau_0q^{m-1}$$
**What it does.** Sixteen leaky integrators with geometrically spaced time constants approximate a fractional (Caputo) relaxation. The result is forgetting that follows a power law $t^{-\alpha}$, not an exponential. The tail weight $\alpha_t$ is chosen per input.

**Why it matters.** Emotional after-effects in people decay with heavy tails, and a single exponential cannot fit both minutes and weeks. Making $\alpha$ depend on salience gives intensity-dependent retention. Log-linear attention's Fenwick-tree states are the attention-side relative: about $\log T$ states at doubling scales, mixed by input-chosen weights.

**Sources:** kobyzev-2026-frac-fractional-ssm, guo-2025-log-linear-attention.

**Goal:** S, L.

**Cost:** $O(Md)$ with $M\approx16$.

### 9. Salience-warped polynomial memory, queryable at any horizon
$$\dot{\mathbf s}=g(t)\,[A\mathbf s+\mathbf bf(t)],\qquad \varphi(t)=\int_0^tg$$
**What it does.** This is HiPPO run in "event time": when salience $g$ is high, the memory spends more coefficients on that stretch and pushes it back more slowly. It can be decoded back into the signal ($f(t-\tau)\approx\sum s_nP_n(\tau)$). The multiscale variant stores the state as a polynomial in log-timescale, so one state answers "the last 5 s" and "the last hour". A quadratic Volterra readout $\mathbf s^\top\beta^{(2)}\mathbf s$ gives plottable lag–lag interaction maps.

**Why it matters.** It gives an affect-weighted, decodable memory of his recent face and voice.

**Sources:** goffinet-2026-hippo-zoo.

**Goal:** S, P.

**Cost:** $O(N)$ to $O(N^2)$ per step, with $N\approx32$–64.

### 10. Bounded, contracting nonlinear unit whose responsiveness depends on its own level
$$\dot x=\varepsilon(\alpha+\beta x+\gamma x^2),\quad x_t=\frac{a_tx_{t-1}+b_t}{c_tx_{t-1}+d_t},\quad \beta=-(s+2|\gamma|B),\ \alpha=(sB+|\gamma|B^2)\tanh\hat\alpha$$
**What it does.** A Riccati unit: the quadratic term makes the local rate $\varepsilon(\beta+2\gamma x)$ depend on where the state is, so it is sluggish near one bound and quick near the other. The parameterisation keeps $x$ in $[-B,B]$ and keeps the Jacobian at most $-\varepsilon s$ (a contraction). The exact step is a Möbius map, so a nonlinear recurrence still trains as a parallel scan.

**Why it matters.** It is the cheapest found way to get level-dependent affect dynamics, such as "hard to cheer up when low", with a stability proof.

**Sources:** farsang-2026-riccati-ssm. Related settling dynamics:
- dack-2026-rncrn-learned-bifurcations: mass-action units whose values can never go negative, with a context input trained to switch the dynamics between a steady state, two stable states and a cycle;
- zhang-2025-stuart-landau-oscillatory-gnn: oscillation switched on above a threshold.

**Goal:** S.

**Cost:** $O(d)$ per step.

### 11. Metastable sequence of attractors with a closed-form dwell time
$$\mathcal T_f\dot v=\sum_\mu\xi^{(\mu)}\mathrm{softmax}(h)_\mu-v,\quad h_\mu=\alpha_s\xi^{(\mu)\top}v+\alpha_c\xi^{(\mu-1)\top}s,\quad \mathcal T_d\dot s=v-s;\qquad \langle t_e\rangle=-\frac{\mathcal T_d}{\mathcal T_f}\ln\big(1-\sqrt{\alpha_s/\alpha_c}\big)$$
**What it does.** A modern Hopfield memory plus a slow trace that leans toward the next stored pattern. When $\alpha_s/\alpha_c>1$ the state stays put; when it is below 1 the state moves from pattern to pattern, dwelling a predictable time in each.

**Why it matters.** The same move in Betteti's model: a slow saliency $z$ reshapes the Hopfield weights $\alpha=z\odot z$, giving self-sustained transitions iff $\kappa\ge4$. These are discrete moods or episodes that last a while and then give way, with the dwell time as one interpretable knob.

**Sources:** karuvally-2025-eden-dynamic-energy-sequence-memory, betteti-2026-sequential-retrieval-input-driven-hopfield.

**Goal:** S.

**Cost:** $O(NP)$ per step for $P$ stored patterns.

---

## C. Learning online from one stream without breaking

### 12. Bounded streaming step, sized in output units
Stream-X:
$$v_t=\max(\beta v_{t-1},|u_t|),\qquad w\leftarrow w+\alpha\frac{u_t}{v_t+\varepsilon},\qquad u_t=\delta_tz_t$$
Intentional updates:
$$\alpha_t=\frac{\eta}{\sqrt{\bar\sigma_t\langle\rho_tz_t,z_t\rangle}}$$
**What it does.**
- *Stream-X:* each weight moves at most $\alpha$ per step, however large the error. Inputs are normalised online and LayerNorm uses sparse initialisation.
- *Intentional updates:* the step is chosen so that each update removes a fraction $\eta$ of the current prediction error. The learning rate is then stated in the units of what is predicted.

**Why it matters.** These are the two recipes that make deep TD learning work on one stream with batch size 1 and no replay. Stream-X ran 11 h on a real robot, and learned Pong on a microcontroller with about 70 KB of learning state. Because $\eta$ is in output units, an internal variable such as arousal could set it directly.

**Sources:**
- elsayed-2024-streaming-deep-rl-stream-x (the root);
- sharifnassab-2026-intentional-updates-streaming-rl;
- elelimy-2026-fsd-adaptive-step-sizes-eligibility-traces: step sizes belong inside the eligibility trace, and Adam has no correct online trace form;
- farr-2026-streaming-rl-partial-observability-rtrl: exact RTRL for complex-diagonal recurrences.

**Goal:** L.

**Cost:** One forward and one backward pass per step, plus a trace the size of the parameters.

### 13. Per-weight learned memory length
$$w^i_{t+1}=(1-\lambda^i)w^i_t+\alpha\delta_tx^i_t,\ \ \lambda^i=e^{\gamma^i};\qquad \gamma^i\mathrel{+}=\theta\,\delta_tx^i_tg^i_t,\ \ g^i\leftarrow g^i[1-\lambda^i-\alpha(x^i)^2]^+-\lambda^iw^i$$
**What it does.** Every weight learns online, by a forward-mode meta-gradient in the style of IDBD, how quickly it should forget.

**Why it matters.** Weights tracking stable traits of him end up with long memories. Weights tracking momentary state end up with short ones. Nobody has to pick a timescale.

**Sources:** ramesh-2026-fade-adaptive-weight-decay. The paper applies it to the last linear layer only.

**Goal:** L.

**Cost:** Two extra numbers per adapted weight. $O(n)$ per step.

### 14. Kalman filter over the weights themselves
$$\Sigma_{t|t-1}=\Sigma_{t-1}+Q,\quad K_t=\Sigma_{t|t-1}J_t^\top(J_t\Sigma_{t|t-1}J_t^\top+R)^{-1},\quad \theta_t=\theta_{t-1}+K_t\epsilon_t$$
**What it does.** The last layer carries a full covariance and the hidden layers a low-rank one (HiLoFi). Every weight's learning rate is set by how uncertain it is.

**Why it matters.**
- The drift $Q$ is a literal "how fast does this person change" parameter.
- The predictive variance is calibrated, so the agent knows how well it knows him.
- This is the weight-space counterpart of ingredient 1. Ingredient 1 is a Kalman filter on a fast memory; this is a Kalman filter on slow parameters.

**Sources:** duran-martin-2025-hilofi-martingale-posterior-nn.

**Goal:** L, P.

**Cost:** $O(d_\ell^2+d_hD_h)$ per step. Small for a last layer of about 64–256 units.

### 15. Two learners on two clocks, consolidated toward a slowly moving anchor
Elastic TTT:
$$\theta_{c+1}=\theta'_c-\lambda F_c\odot(\theta'_c-\theta^\star),\quad F\leftarrow\alpha F+(1-\alpha)(\Delta\theta)^2,\quad \theta^\star\leftarrow\beta\theta^\star+(1-\beta)\theta$$
sft-JEPA: a fast learner reset each episode, and a slow LoRA trained after each episode on windows drawn uniformly from a replay buffer of all episodes.

"Language Models Need Sleep": at sleep time, the fast memory is distilled into a new low-rank expert $A B$ inside a slower block, then reset; a "dreaming" phase trains on self-generated data.

**What it does.** Fast weights follow the conversation. A slow copy keeps what lasts. The pull toward the anchor is weighted by how much each weight has been moving.

**Why it matters.**
- sft-JEPA also splits the fast learner's error into a shared offset and an action-dependent part, which is a diagnostic for "is my model of him off globally, or only for some of my actions?".
- NeuMoSync makes the fast/slow mix per neuron, set by a controller: $w^i=\alpha^i_{SM}\theta^i+\alpha^i_{WC}\phi^i$ with $\phi\leftarrow\beta\phi+(1-\beta)\theta$.

**Sources:**
- ma-2026-elastic-ttt-fast-spatial-memory;
- niu-2026-slow-fast-ttt-latent-world-models;
- behrouz-2026-language-models-need-sleep;
- razavirohani-2026-neumosync-neuromodulatory-control;
- lin-2025-sleep-time-compute (idle-time precomputation: $S(c)\to c'$ during idle time gave about 5× less compute at answer time).

**Goal:** L.

**Cost:** Two copies of the adapted weights plus an importance vector. Consolidation runs offline, during "sleep".

### 16. Sparse slot writing for long-term facts
$$\mathrm{score}(i)=\frac{c(i)}{\sum_jc(j)}\log\frac{|B|+1}{\sum_b\mathbf 1_{c_b(i)>0}+1},\qquad \text{update only the values of the top-}t\text{ slots}$$
**What it does.** The model has a memory layer of about 1M key–value slots. A new episode updates only the slots it uses unusually often compared with background data, scored by TF-IDF.

**Why it matters.** It learned new facts as well as LoRA and full fine-tuning did. Forgetting, measured as the drop in NaturalQuestions F1 after learning 1,000 facts one at a time, was 11% against 71% for LoRA and 89% for full fine-tuning (abstract numbers). Paired with ingredient 4 (which moments) this gives "which parameters" for consolidation.

**Sources:** lin-2025-sparse-memory-finetuning.

**Goal:** L.

**Cost:** Product-key top-$k$ lookup, sublinear in the number of slots. Plain SGD on a few hundred to a few thousand value rows.

### 17. Plasticity keepers for a stream that never ends
Orthogonal gradient on a single stream:
$$u_t=g_t-\frac{g_t\cdot c_{t-1}}{c_{t-1}\cdot c_{t-1}}c_{t-1},\quad c_t=\beta c_{t-1}+(1-\beta)g_t$$
Isometry penalty outside Adam's moments: $\mathcal R=\|W^\top W-I\|_F^2$.

Selective reinitialisation: resample from the initial distribution the weights with the lowest $|w\,\partial L/\partial w|$.

**What it does.**
1. Removes the part of each gradient that just repeats the last few frames. On one continuous video this kept the ImageNet linear probe at 64.5 instead of collapsing to 6.1.
2. Keeps the singular values of each layer near 1, which also revives dead units.
3. Replaces weights that do nothing.

**Why it matters.** These three address the different ways a learner fed one autocorrelated stream for months stops learning.

**Sources:** han-2025-orthogonal-gradients-streaming-video, rosseau-2026-dynamical-isometry-adamo, hernandez-garcia-2025-selective-weight-reinitialization.

**Goal:** L.

**Cost:** $O(n)$ per step for (1). An $O(d^2)$ matrix product per layer for (2). Periodic and cheap for (3).

### 18. Meta-learned starting point for test-time learning
$$\min_{W_0}\frac1T\sum_t\ell_t(W_{t-1}),\qquad W_t=W_{t-1}-\eta\nabla\ell_t(W_{t-1})$$
**What it does.** Instead of pre-training and then fine-tuning online (dynamic evaluation), train the initial weights *through* the online update, so the model arrives knowing how to learn from its own stream.

**Why it matters.**
- TTT-E2E: this matches full attention's scaling with context at constant latency, while naive online fine-tuning barely helps.
- ProTTT: a per-user low-rank memory is meta-trained so that chunked next-token TTT on a user's history yields a memory that can write the user's profile.

**Sources:** tandon-2025-ttt-e2e-long-context, park-2026-prottt-semantic-user-memory, feng-2026-in-place-ttt (a drop-in fast-weight MLP with a next-token target, no backprop at test time).

**Caveat:** liu-2026-ttt-kv-binding-is-linear-attention shows that layer-wise TTT on key–value binding behaves as learned linear attention, not as a stored memory.

**Goal:** L.

**Cost:** Meta-training is second-order and offline. At inference it is one SGD step per chunk on the fast part.

---

## D. Learning a latent model of bodies and of him without collapse

### 19. SIGReg: an isotropic-Gaussian regulariser, also in local and temporally centred forms
$$\mathrm{SIGReg}=\frac1M\sum_{m}N\!\int\!\Big|\tfrac1N\textstyle\sum_je^{ita_m^\top z_j}-e^{-t^2/2}\Big|^2w(t)\,dt,\qquad \mathcal L=\|\hat z_{t+1}-z_{t+1}\|^2+\lambda\,\mathrm{SIGReg}(\{z_t-\bar z_t\})$$
**What it does.** It pushes the distribution of embeddings, seen along random 1-D projections, toward a standard Gaussian. That single term replaces stop-gradients, EMA teachers and the other heuristics for avoiding collapse.

**Why it matters.** There are three useful variants:
- **Temporally centred** (applied to $z_t-\bar z_t$): stops the slow component from eating the fast one. This protects micro-expressions and prosody.
- **Local** (Andrews 2026): a Hebbian timing rule plus homeostatic variance set-points on fixed random projections gives the exact gradient of prediction loss plus a covariance-only SIGReg. That makes it trainable online without backprop.
- **Theory.**
  - Klindt 2026: under OU latent dynamics, the optimum recovers the true latent up to a rotation, with $\hat z_{t+1}=\rho z_t$.
  - Arnez 2026: with SIGReg the JEPA loss is an exact free energy.
  - de Melo Costa 2026: a feature escapes collapse when its drive/decay ratio $\mu>1$, which motivates initialising the predictor as identity plus a residual.

**Sources:**
- balestriero-2025-lejepa-sigreg;
- liu-2026-temporally-centered-sigreg;
- andrews-2026-local-synaptic-sigreg;
- klindt-2026-when-lejepa-learns-world-model;
- arnez-2026-sigreg-variational-free-energy;
- demelocosta-2026-drive-vs-decay-jepa;
- maes-2026-leworldmodel (about 15M parameters, end-to-end from pixels; its prediction error spikes on impossible events, a ready surprise signal);
- botte-2026-glas-jepa-speech-sigreg (speech; apply SIGReg to the pooled marginal, not per time index).

**Goal:** L, S.

**Cost:** Training only: $O(NM\cdot17)$ per update. Online use needs a small replay window of embeddings. Zero cost at inference.

### 20. Split the latent into configuration and motion, and test whether the state is enough
TI-JEPA:
$$q_t=E_q(o_t),\quad v_t=\mathrm{MLP}_{\text{no-bias}}(q_t-q_{t-1},q_{t-1}-q_{t-2}),\quad (\hat q,\hat v)_{t+1}=P(q_t,v_t,a_t)$$
PSM-WSM sufficiency probe:
$$\mathrm{RHG}=\mathrm{perf}(S_t,H_t)-\mathrm{perf}(S_t)$$
**What it does.**
- *Configuration and motion.* A single-frame encoder provably cannot carry velocity, so $z_t\perp\dot q_t\mid q_t$. The fix is an explicit motion code. For a face this is the difference between a smile and a smile that is fading.
- *Sufficiency probe.* RHG measures how much raw history still helps once the state is known. A sufficient internal state should drive it to zero.

**Why it matters.** This gives a direct test of whether the agent's state of him is *enough*.

**Sources:** zhang-2026-frozen-in-a-frame-ti-jepa, meng-2026-psm-wsm-predictive-social-state; also wei-2026-human-jepa and bai-2025-peva-whole-body-egocentric-prediction.

**Goal:** P, S.

**Cost:** One more small MLP. The probe is offline.

---

## E. Reading him through its own body

### 21. One generative prior for self and partner, sampled at either slot
DyaPlex: sample $p_\theta(\mathbf m^B_t\mid\mathbf m^A_{\le t},\mathbf m^B_{<t})$ for oneself. MAGNet: one denoiser with an independent noise level per person-time token, so $P(A_{t:t+L}\mid A_{<t},B_{<t})$ and $P(B_t\mid A_{\le t},B_{<t})$ come from the same network.

Partner-use test:
$$\Delta_{\text{User}}=\frac{\mathrm{P\text{-}FD}_{\text{shuf}}-\mathrm{P\text{-}FD}_{\text{match}}}{\mathrm{P\text{-}FD}_{\text{match}}}$$
**What it does.** The network that generates the agent's own face and voice, queried at his slots, *is* its model of him. Simulation is literally the same parameters.

**Why it matters.**
- The shuffled-partner test checks whether the partner is actually being used.
- MAGNet's denoising offset between the two people sets how reactive one is to the other: a smaller offset gives more responsive motion.
- This is the closest the 2025–2026 literature comes to "reading the partner through its own body".

**Gap:** no paper found predicts a conversation partner's face or voice *in latent space at frame rate* and uses that prediction as the agent's state.

**Sources:** nagano-2026-dyaplex-speech-motion-duplex, maluleke-2025-magnet-multi-agent-diffusion-forcing.

**Goal:** P.

**Cost:** One generator. Both slots are evaluated per step.

### 22. Own dynamics first, partner as a modulation of them
UniLS: train $\hat M_{t+1}=\mathcal G(M_{\le t},\mathbf s)$ with no audio, then add own and partner audio through new cross-attention, with LoRA on the backbone.

Learn2Chat: $\mathbf x_d=D(E_S(\mathbf x_m),\mathbf z)$, with
$$\mathcal L_{\text{swap}}=\|D(\mathbf s_m,\mathbf z_d)-\mathbf x_d\|+\|D(\mathbf s_d,\mathbf z_m)-\mathbf x_m\|$$
**What it does.**
- *UniLS:* a listener's face is mostly self-generated motion that the partner only adjusts.
- *Learn2Chat:* motion in conversation is speech-only motion plus a low-dimensional "interaction" vector $\mathbf z$, factored out by swapping it between solo and dyadic versions of the same speech.

**Why it matters.** The partner's influence becomes a small, explicit, inspectable residual on the agent's own motor prior. This matches the repo's $\Delta y=y-y^\Sigma$ framing (K1).

**Sources:** chu-2025-unils-internal-motion-prior-listener, huang-2026-learn2chat-interaction-modulation; also cai-2026-echo-anchor-residual-dyadic-face (a deterministic anchor plus a stochastic residual, with per-region gains).

**Goal:** P.

**Cost:** One generator pass plus one cross-attention.

### 23. Running its own prediction forward while listening, and reading his turn moves from its own state
FLAIR's latent thought while listening:
$$Z_t=\mathrm{softmax}(\hat y_t)E,\qquad \mathcal L=\mathrm{KL}\big(\mathrm{sg}[q_{\text{non-causal}}]\,\|\,p_{\text{causal}}\big)$$
Riera's synchrony probe:
$$\mathbf y_t=\mathbf W\,\mathrm{LSTM}(\mathbf h_{t-\delta})$$
**What it does.**
- *FLAIR:* while he speaks, the model feeds back a soft blend of its own next-token guesses as input. It is trained so that this causal guess matches what a model seeing the whole dialogue would infer.
- *Riera:* two coupled duplex models' internal states align within about ±2 s. A small probe on the *listener's own* past state predicts the speaker's turn ends and hold/yield.

**Why it matters.**
- CounselPlex adds that a partner-state note helps only when it is *written into the input* while listening. Generating it without injecting it does nothing.
- *Caveat:* all of these need white-box access to a 3–7B duplex model. The project's cascaded stack (Claude is a black box) can use the operation only in its own small models.

**Sources:** wu-2026-flair-latent-thinking-while-listening, riera-2026-duplex-representational-synchrony, kim-2026-counselplex-stressor-state-injection.

**Goal:** P, S.

**Cost:** One extra embedding mix per step. The probe is a 64-unit LSTM.

---

## F. Body, need and neuromodulation as operations

### 24. Neuromodulatory gain and gated plasticity
Noradrenergic gain:
$$W^{\text{eff}}=g\,w=g_0w+(g-g_0)w,\qquad g\leftarrow\gamma g+(1-\gamma)g_0+\eta H$$
AutoHebb:
$$P\leftarrow\lambda P+\eta\,m\,h_ih_{i-1}^\top,\quad m=\mathcal C(h_L,\phi)$$
**What it does.**
- *Noradrenergic gain:* a phasic gain burst driven by uncertainty $H$ scales the effective weights. That is a fast/slow weight split, and it raises the effective step to $\alpha g^2$.
- *AutoHebb:* a modulator computed from the network's own activity, and from feedback when there is any, gates a three-factor Hebbian rule. The internal state decides *when* to learn.

**Why it matters.** Arousal becomes a transient rise in plasticity, and the internal state rather than a schedule decides learning.

**Sources:** rodriguezgarcia-2025-noradrenergic-gain-modulated-sgd, levine-2026-autohebb-autonomous-hebbian, razavirohani-2026-neumosync-neuromodulatory-control, chaudhary-2025-hebbian-gradient-plastic-transformers.

**Goal:** S, L.

**Cost:** One scalar or vector gain per layer, and a Hebbian outer product per plastic layer.

### 25. Need-weighted readout of a multi-timescale value bank, and the two routes to interoception
Masset:
$$V_i\leftarrow V_i+\alpha[r+\gamma_iV_i(s')-V_i],\qquad \widehat{\mathbb E(r\mid t)}=\mathcal L^{-1}_{\text{reg}}V$$
Grimbly: route precision $\kappa_m$ (fixed total budget) to the interoceptive channel with the largest deficit, or rewrite the preferences $C$ from deficits.

**What it does.**
- *Masset:* values learned with several discounts encode *when* reward is expected, and a fixed linear map recovers the reward-timing profile.
- *Sousa (the companion paper, read in words only):* a map over time × magnitude re-weighted by a need-dependent utility switches the policy at once, without relearning. HRRL, by contrast, must relearn values when the set-point changes.
- *Grimbly, the two routes:*
  - Precision routing sharpens beliefs about the body.
  - Preference rewriting keeps the body further from its limits but narrows the states the agent visits, so its body model is good only where it lives.
  - The two together are super-additive.
- *Information gain for curiosity:* a Bayesian last layer gives closed-form information gain, $\tfrac{d_x}{2}\log(1+\phi^\top S_x\phi)$, used for expected-free-energy planning. This is cheap, learned curiosity.
- *Body tendency field (Pae):* $\hat\eta(a)\approx\mathbb E[u_{t+k}-u_t\mid a]$ predicts how each action would shift the body, with a KL term pulling the policy toward it.

**Sources:**
- masset-2025-multi-timescale-rl-dopamine;
- grimbly-2026-two-routes-interoceptive-prioritisation;
- nuijten-2026-efe-planning-learned-world-models;
- pae-2026-body-grounded-perspective-conation;
- fujii-2025-daif-abstract-actions-temporal-hierarchy (expected free energy over 64 abstract actions in 2.37 ms on a GPU against 71.8 ms for step-by-step rollout).

**Negative result:** arrabal-campos-2026-where-cognition-lives-homeostatic-governor finds that a homeostatic field governor never beat a matched GRU, and that end-to-end training on stakes did not teach value.

**Goal:** S.

**Cost:**
- A value bank: $n$ TD learners and an $n\times T$ pseudo-inverse, fixed.
- Information gain: one quadratic form per candidate.

---

## Smaller items worth knowing
- **Long-run drift in duplex models** (kim-2026-fd-lhb-long-conversation-collapse): silence and then gibberish set in at about 1.6 and 2.7 sliding-window lengths. Pinning the first cache entry fixes most of it.
- **Training on drifted self-history** (yang-2026-base-backend-agnostic-embodiment, DAHP): $\tilde x_f=x_f+(T(x)_f-x_f)\min(1,(P-f)/8)$. Both items matter for an agent that runs for months.
- **Gap-driven control** (teotia-2026-steer-gap-driven-behaviour-control): $\mathbf h\leftarrow\mathbf h+\mathcal R([\mathbf h;(\mathbf b_{\text{req}}-\phi(\mathbf h))\odot\mathbf M])$. A slow state pushes the face only where it differs from what the generator would do anyway. This is the output side of an internal state.
- **Energy-based prediction** (gladstone-2025-energy-based-transformers): $\hat y\leftarrow\hat y-\alpha\nabla_{\hat y}E_\theta(x,\hat y)$, settling longer when unsure. The energy at the end is a verification score.
- **Recursive refinement** (jolicoeur-martineau-2025-tiny-recursive-model): tiny recursive networks give depth through repetition rather than parameters.
- **A persistence baseline is hard to beat.** Human-JEPA forecasts beat holding the last latent fixed only by 0.873 vs 0.798 cosine. The topic-4 screening notes that copying the last frame clears many world-model evaluations. This agrees with the repo's inertia finding.

## Index by goal
- **S (rich internal state):** 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 19, 20, 23, 24, 25.
- **L (learning by living):** 3, 4, 8, 12, 13, 14, 15, 16, 17, 18, 19, 24.
- **P (reading him through its own body):** 1, 3, 7, 9, 14, 20, 21, 22, 23.
