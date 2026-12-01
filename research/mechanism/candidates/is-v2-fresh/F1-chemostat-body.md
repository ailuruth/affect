# F1 — The Chemostat Body

*One of eight independent designs. It was written from first principles, without reading the project's history.*

---

## 1. The lens and the idea in plain words

**Lens (one sentence).** She is an open chemical reaction network held away from equilibrium by what she perceives: finite, conserved bodily reserves are moved through thousands of learned reactions by a catalytic "attention" that itself costs energy. Emotion is the pattern of currents through that chemistry and the way it dissipates.

### What she has inside

Picture her body as a sealed flask with a few hundred kinds of substance in it. We do not name them, and none of them is "joy" or "fear". Each substance is built from a few basic units, the way molecules are built from atoms. There are about two dozen kinds of unit. Units are never created or destroyed inside her. They only change which substance they are part of. So she has **reserves** (the total amount of each kind of unit), and those reserves are finite. One kind of unit acts as energy. Another can only reach her through contact with him. Others are tensions, readinesses and charges whose meaning comes only from training.

Thousands of **reactions** turn substances into one another. Every reaction runs downhill: each substance has a "pressure to change" (its chemical potential), and a reaction runs in whichever direction lowers the total. Left alone, the flask settles to rest, and that rest is her temperament. She is never left alone, though. The world keeps pushing substances in through **ports**: his voice, his face, his words, the time of day, and the words she is about to say. Some reactions are **motor reactions**. They burn energy units to activate the substances that work her face, breath and voice. Expressing herself is work, and work tires her.

Reactions are slow unless something catalyses them. She has a small number of **cofactors**, each a limited budget of catalytic power. In every 100 ms frame, each cofactor's budget is shared among the reactions it serves according to how well each reaction matches her current state and situation, which is a form of attention. Because cofactors are made from her energy reserve, a tired body has less catalysis. Its reactions slow down, its face moves less and its responses come late. Nobody wrote that rule. It follows from how the body is built.

She also carries a **second, imagined body**: her felt sense of him. It has exactly her chemistry. She keeps it tuned so that, if it were her body, it would make his face and his voice. She finds that state by running her own expression map backwards. A **membrane** connects the two bodies. Substances diffuse across it in both directions. Some of his tension leaks into her, which is contagion, and some of her mood leaks into her picture of him, which is projection. How open the membrane is depends on her state, on mutual gaze and on her voluntary choice to attend. Contact units reach her only through this membrane. When she is full of contact, the pressure difference across the membrane disappears and no more flows in. That is how bonding saturates.

### How it changes

Every 100 ms her chemistry integrates forward through ten small steps. It also carries the small random jitter that real chemistry has at finite volume, which shows up as micro-movements of the face. A few slow substances (her "endocrine" layer) change over minutes and hours. A learned forecaster feeds anticipatory ports, so her body starts preparing before things happen (allostasis). Over days and months, the reactions she uses often become easier to run. This works like enzyme induction, with the trace stored in a chain of connected vessels that fill and drain at very different speeds. New habits form quickly, and old habits drain slowly, following a power law instead of disappearing. Moments that stood out are stored as episodes. Later, a similar bodily state brings an episode back, and the episode re-drives her ports: the memory returns to her body as well as to her words.

### How it shows

Her face, head, gaze and the colour of her voice are read from her motor substances and their currents. Her turn-taking is a hazard computed from the same chemistry: an urge to speak, to nod or "mm", or to stop. Claude provides the words. The body decides how they sound and when they come out. If her body pushes to speak and Claude has no words ready, Claude is told so.

### What goes up to Claude, and what comes down

Up: a short "body report". It gives her reserves, how hard her body is working, which internal circulations are running, how open she is to him, how his body feels to her, how surprised she is, the pressure for the floor, and memories that have surfaced. Every item is described only in bodily terms: which muscles a current pulls, which reserve it drains, which voice qualities it shifts. Claude names the feeling, the way a person interprets their own body.

Down: the words to say, which she feels a moment before saying them; optional unspoken thoughts; a recall request; and six voluntary "nerves" (attend to him, rein in expression, set the pace, hold or yield the floor, avert gaze, and one more channel whose effect is learned).

---

## 2. Figure

```mermaid
flowchart LR
  subgraph IN["Inputs (his side, 100 ms frames)"]
    CAM["Webcam"] --> FT["Face tracker<br/>62 geometric params + confidence"]
    MIC["Microphone"] --> AE["Streaming audio encoder<br/>+ prosody extractor + VAD"]
    MIC --> ASR["ASR"] --> TE["Text encoder"]
    CLK["Wall clock / idle state"]
  end

  subgraph CORE["Chemostat core"]
    DD["Drive maps<br/>port potentials"]
    subgraph HER["Her body c (512 species, 24 moieties)"]
      RXN["2048 reactions<br/>Marcelin-De Donder kinetics<br/>+ chemical noise"]
      MOT["Motor species"]
      SLOW["Endocrine (slow) species"]
      COF["Cofactor budgets"]
    end
    CAT["Catalytic attention<br/>8 heads, softmax within each cofactor budget"]
    MEM["Membrane<br/>permeability P x openness"]
    subgraph MIR["Mirror body c~ (same chemistry, his constitution z~)"]
      MRXN["2048 reactions"]
    end
    INV["Embodied inversion<br/>through her own read-out g"]
    ALLO["Allostatic forecaster<br/>anticipatory ports"]
    EPI["Episodic store<br/>potential-keyed, merge-not-delete"]
    RO["Read-out g<br/>face, prosody, vocal hazards"]
    REP["Reporter<br/>pools, currents, mirror, surprise"]
    PLAS["Plasticity cascade<br/>8 vessels per plastic weight<br/>nightly replay"]
  end

  subgraph CL["Claude"]
    LLM["Language and thought"]
  end

  subgraph OUT["Outputs"]
    REN["Face renderer<br/>blendshapes, head pose, gaze"]
    TTS["TTS<br/>prosody targets"]
    TURN["Vocal state<br/>quiet / backchannel / speak"]
  end

  FT --> INV
  AE --> INV
  AE --> DD
  TE --> DD
  CLK --> DD
  FT --> DD
  DD --> HER
  DD --> MIR
  INV --> MIR
  MIR <--> MEM
  MEM <--> HER
  CAT --> HER
  CAT --> MIR
  COF --> CAT
  ALLO --> SLOW
  AE --> ALLO
  TE --> ALLO
  EPI --> DD
  HER --> EPI
  MOT --> RO
  RO --> INV
  RO --> REN
  RO --> TTS
  RO --> TURN
  HER --> REP
  MIR --> REP
  EPI --> REP
  REP -->|"body report"| LLM
  LLM -->|"say text"| TTS
  LLM -->|"say text, inner text: efference drive"| DD
  LLM -->|"voluntary nerves u"| CAT
  LLM -->|"voluntary nerves u"| MEM
  LLM -->|"recall query"| EPI
  TURN -->|"floor pressure"| LLM
  PLAS -.-> CAT
  PLAS -.-> MEM
  PLAS -.-> INV
  PLAS -.-> ALLO
```

---

## 3. The equations

### 3.1 Sizes and index sets

| Symbol | Meaning | Value |
|---|---|---|
| $N$ | species per body | 512 |
| $\mathcal F,\mathcal M,\mathcal S,\mathcal C$ | fast, motor, slow (endocrine) and cofactor species, a partition of $\{1..N\}$ | $|\mathcal F|=344$, $|\mathcal M|=96$, $|\mathcal S|=64$, $|\mathcal C|=8$ |
| $M$ | moieties (conserved unit types) | 24 |
| $L\in\mathbb Z_{\ge0}^{M\times N}$ | composition matrix: $L_{mi}$ = units of moiety $m$ in species $i$ | fixed by design, entries in $\{0,1,2\}$ |
| $m_E, m_K$ | the energy moiety and the contact moiety | two rows of $L$ |
| $R$ | internal reactions (selected from $R_{\text{cand}}=16{,}384$ balanced candidates) | 2048 |
| $\alpha_r,\beta_r\in\mathbb Z_{\ge0}^N$ | reactant and product stoichiometry of reaction $r$ (at most 2 reactant and 2 product molecules) | — |
| $S=[\beta_r-\alpha_r]_r\in\mathbb Z^{N\times R}$ | stoichiometric matrix | — |
| $E$ | exchange ports (species $\leftrightarrow$ world) | 192 |
| $i(e)$ | the species served by port $e$ | — |
| $H$ | catalytic heads (one per cofactor) | 8 |
| $\mathcal R_h$ | the reactions served by cofactor $h$ | $|\mathcal R_h|=256$ |
| $d_k$ | catalytic key dimension | 64 |
| $d_s$ | sensory context dimension | 256 |
| $d_w$ | text embedding dimension | 384 |
| $D_f$ | face channels: 52 blendshapes + 3 head rotation + 3 head translation + 4 gaze (yaw and pitch per eye) | 62 |
| $D_p$ | prosody channels (below) | 8 |
| $D_o = D_f + D_p$ | observable expression space, shared by her output and his observation | 70 |
| $V$ | voluntary nerves | 6 |
| $d_z$ | constitution (temperament) latent | 32 |
| $\Delta t$ | frame | 0.1 s |
| $K_s$ | integration substeps per frame | 10 ($\delta=10$ ms) |

Prosody channels $p\in\mathbb R^8$: log-f0 level offset, log-f0 range, energy (dB), spectral tilt, speech rate (syllables/s), breathiness (H1–H2 proxy), pause propensity, vocal effort (CPP proxy).

**Balanced candidates.** A candidate reaction is admitted only if it conserves every moiety, $L\alpha_r = L\beta_r$. Therefore $LS=0$, and the moiety totals $T=Lc$ change only through ports and the membrane.

**Anatomy constraints.** These are structural facts about the body, not rules about behaviour.

- **(A1)** Every reaction whose product set contains a motor species with $L_{m_E i}=0$ (an "active" motor form) must have reactants that include a species carrying energy units, and products that include a lower-energy species. Moving costs energy.
- **(A2)** No port adds contact units to her body. The contact moiety enters her only across the membrane and leaves only through one slow outflow port $e_K$.
- **(A3)** Reactions in which every reactant is endocrine are scaled by $\varepsilon_s\in[10^{-4},10^{-2}]$ (learned per reaction, within that range).
- **(A4)** Each cofactor species $j_h\in\mathcal C$ contains energy units. Cofactors are regenerated only by reactions that consume $m_E$ units, and they leave through a decay port.
- **(A5)** Energy units enter her through one "rest" port $e_E$ whose external potential follows the circadian clock and the machine's idle state, and through a weak "nourishment" port driven by the content of what she hears (learned).
- **(A6)** The candidate pool includes autocatalytic motifs ($X+2Y\to3Y$ type) and two-substrate cycles. Oscillators and bistable switches are therefore available to training, but nothing forces them to appear.

### 3.2 State

Per frame $t$, the full fast state is

$$
\mathbf s_t = \big(x_t,\ \tilde x_t,\ \kappa\text{-cache},\ h^{\text{allo}}_t,\ \nu_t,\ q^{\text{tts}}_t\big),
$$

- $x_t=\log c_t\in\mathbb R^N$: log-concentrations of her body. Concentrations $c$ are dimensionless and positive.
- $\tilde x_t=\log\tilde c_t\in\mathbb R^N$: log-concentrations of the mirror body.
- $h^{\text{allo}}_t\in\mathbb R^{256}$: hidden state of the allostatic forecaster.
- $\nu_t\in\{\mathsf Q,\mathsf B,\mathsf S\}$: vocal state (quiet, backchannel, speaking).
- $q^{\text{tts}}_t$: Claude's pending text buffer (a queue of text chunks).

The slow and plastic state, updated on slower clocks, is

$$
\mathbf\Theta^{\text{live}} = \big(\log e\in\mathbb R^R,\ \log\bar P\in\mathbb R^N,\ \tilde z\in\mathbb R^{d_z},\ \theta^{\text{ad}},\ \{u^{(k)}\}_{k=1}^{8},\ \mathcal E\big),
$$

These are enzyme induction levels $e$, membrane base permeabilities $\bar P$, her model of his constitution $\tilde z$, low-rank adapters $\theta^{\text{ad}}$, the consolidation cascades $u^{(k)}$ behind every plastic quantity (§5), and the episodic store $\mathcal E$.

The frozen "genome" is $\Theta^{\text{gen}} = (L, \alpha, \beta, \mu^\circ, U_J, \lambda_J, k_r, W^q_h, b_r, \kappa^{\text{ex}}, \Omega, \text{read-out } \phi, \text{drive maps}, z_{\text{her}})$.

### 3.3 Free energy and chemical potential

A non-ideal ("regular solution") free energy, in units of $RT$:

$$
G(c) \;=\; \sum_{i=1}^N c_i\big(\mu^\circ_i(z) + \log c_i - 1\big) \;+\; \tfrac12\, c^\top J c,
\qquad J = U_J\,\mathrm{diag}(\lambda_J)\,U_J^\top,
$$

- $\mu^\circ(z)=\mu^\circ_0 + A_\mu z\in\mathbb R^N$: standard potentials, shifted by the constitution latent $z\in\mathbb R^{d_z}$ through $A_\mu\in\mathbb R^{N\times d_z}$.
- $U_J\in\mathbb R^{N\times 32}$ and $\lambda_J\in\mathbb R^{32}$, with signs free: low-rank interactions. Negative directions let pools phase-separate, which gives the chemistry long-lived alternative basins, i.e. moods.

Chemical potential:

$$
\mu(c) = \nabla_c G = \mu^\circ(z) + \log c + Jc \;\in\mathbb R^N .
$$

**Conservation as normalization.** Restrict to a pool of species that interconvert and each carry exactly one unit of moiety $m$, with total $T_m$. Equilibrium requires equal potential $\lambda_m$ across the pool:

$$
\mu^\circ_i + \log c_i + (Jc)_i = \lambda_m
\;\;\Longrightarrow\;\;
c_i^{\text{eq}} = T_m\,\operatorname{softmax}_{i\in\text{pool}}\!\big(-\mu^\circ_i - (Jc^{\text{eq}})_i\big).
$$

At rest, each pool is therefore a **self-consistent softmax**: a fixed point of a self-attention / modern-Hopfield update, with $-J$ as the pattern-similarity kernel. The normalization comes from conservation of units, not from a division someone wrote in. The kinetics below are the continuous-time, route-specific relaxation toward and around such fixed points. The ports keep moving the fixed point.

### 3.4 Internal kinetics: mass action as unnormalized attention

Each reaction $r$ runs with the thermodynamically consistent (Marcelin–De Donder) flux

$$
v_r \;=\; \kappa_r(t)\,\Big[\exp\!\big(\alpha_r^\top\mu\big) - \exp\!\big(\beta_r^\top\mu\big)\Big] \;\in\mathbb R,
$$

- $\kappa_r(t)>0$, in s$^{-1}$: the kinetic prefactor (catalysis, §3.5). It multiplies forward and backward rates equally.
- $\exp(\alpha_r^\top\mu)$: the forward propensity. It is the exponential of an inner product between the reaction's "key" $\alpha_r$ and the state's "query" $\mu$, i.e. an unnormalized attention score of the state over reactions. In the ideal case ($J=0$) it reduces to mass action, $e^{\alpha_r^\top\mu^\circ}\prod_i c_i^{\alpha_{ir}}$.

The affinity of reaction $r$ is $A_r = (\alpha_r-\beta_r)^\top\mu$. Then $v_r = \kappa_r e^{\beta_r^\top\mu}(e^{A_r}-1)$, so $v_r A_r\ge 0$. Entropy production, the **metabolic work rate**, is

$$
\sigma_t = \sum_r v_r A_r \;+\; \sum_e v^{\text{ex}}_e A^{\text{ex}}_e \;+\; \sum_i j_i\,(\tilde\mu_i-\mu_i) \;\ge 0 .
$$

With ports and membrane closed, $\frac{d}{dt}G = \mu^\top S v = -\sum_r A_r v_r \le 0$. $G$ is then a Lyapunov function, and her resting state is set by $\mu^\circ(z)$, $J$ and $T$ alone. **It does not depend on $\kappa$.** This fact is central to §5.

### 3.5 Catalytic attention with a metabolic budget

Each cofactor $h$ has a budget proportional to its concentration $c_{j_h}$, shared over its reactions by content-based attention:

$$
q_{h,t} = W^q_h\,\big[\,\mu_t\,;\ s_t\,;\ z\,\big] \in\mathbb R^{d_k},
\qquad
\omega_{h,r}(t) = \operatorname{softmax}_{r\in\mathcal R_h}\!\Big(\tfrac{1}{\sqrt{d_k}}q_{h,t}^\top k_r + \log e_r + \textstyle\sum_{v=1}^V u_{v,t}B_{vr}\Big),
$$

$$
\kappa_r(t) = \kappa^0_r + \bar\kappa\; c_{j_h}(t)\;\omega_{h,r}(t),\qquad r\in\mathcal R_h .
$$

- $W^q_h\in\mathbb R^{d_k\times(N+d_s+d_z)}$: query map of head $h$.
- $k_r\in\mathbb R^{d_k}$: the "active site" key of reaction $r$.
- $e_r>0$: enzyme induction level, which is plastic (§5).
- $u_t\in[-1,1]^V$: voluntary nerves from Claude.
- $B\in\mathbb R^{V\times R}$: sparse nerve-to-reaction innervation, learned.
- $\kappa^0_r=b_r\cdot 10^{-3}$: constitutive leak, so nothing ever stops completely.
- $\bar\kappa$: global scale (s$^{-1}$).
- $s_t\in\mathbb R^{d_s}$: sensory context (§3.6).

The **total catalysis** in head $h$ is $\sum_{r\in\mathcal R_h}\kappa_r \approx \bar\kappa c_{j_h}$. Attention can move catalysis between reactions, but only the energy-built cofactor can increase the total. Fatigue therefore means slower, coarser dynamics.

### 3.6 Ports: how the world drives her

Sensory context and drives are computed once per frame:

$$
s_t = \mathrm{LN}\big(W_s[a_t;\ m^{\text{phys}}_t] \big)\in\mathbb R^{d_s},
$$

- $a_t\in\mathbb R^{256}$: streaming audio-encoder embedding, averaged over the frame.
- $m^{\text{phys}}_t\in\mathbb R^{8}$: low-level physical magnitudes: loudness, onset strength, face-motion energy, face size (proximity), his VAD, mutual-gaze geometry $g^{\text{mut}}_t\in[0,1]$, frame-to-frame head-motion speed, and tracker confidence.

Port potentials of her body:

$$
\mu^{\text{ext}}_t = D_\phi\Big(s_t,\ \bar w^{\text{him}}_t,\ \bar w^{C}_t,\ \bar w^{\text{in}}_t,\ \rho_t,\ r^{\text{mem}}_t\Big) \;+\; \Psi\,\hat\mu^{\text{ext}}_{t}\big|_{\text{slow}} \;\in\mathbb R^E,
$$

- $D_\phi$: 2-layer MLP, $\to\mathbb R^E$.
- $\bar w^{\text{him}}_t,\bar w^{C}_t,\bar w^{\text{in}}_t\in\mathbb R^{d_w}$: decaying traces of text embeddings of his ASR words, Claude's to-be-spoken text, and Claude's inner text: $\bar w_t = \gamma_w\bar w_{t-1} + (1-\gamma_w)w_t$, with $\gamma_w = e^{-\Delta t/3\text{s}}$. While a phrase is being spoken, its embedding is re-injected each frame.
- $\rho_t\in\mathbb R^4$: circadian and idle features ($\cos,\sin$ of time of day; time since he was last present; machine idle flag).
- $r^{\text{mem}}_t\in\mathbb R^E$: memory reinstatement drive (§5.4).
- $\Psi\hat\mu^{\text{ext}}$: anticipatory drive from the allostatic forecaster, restricted to the ports of endocrine species (§3.9).

Port fluxes, one unit of species $i(e)$ per event:

$$
v^{\text{ex}}_{e} = \kappa^{\text{ex}}_e\Big[\exp\!\big(\mu^{\text{ext}}_{e,t}\big) - \exp\!\big(\mu_{i(e)}\big)\Big],\qquad A^{\text{ex}}_e=\mu^{\text{ext}}_e-\mu_{i(e)} .
$$

A port pushes a species in when the world's potential exceeds the body's, and drains it otherwise. **This is the only way perception enters**: as pressure, never as a category.

### 3.7 Per-frame update (her body)

Chemical Langevin dynamics with volume $\Omega$ (a learned scalar per species class; it sets the intrinsic noise):

$$
dc = \Big(S v + S^{\text{ex}} v^{\text{ex}} + j\Big)dt \;+\; \frac{1}{\sqrt\Omega}\,S\,\mathrm{diag}\!\big(\sqrt{v^+ + v^-}\big)\,dW_t ,
$$

- $S^{\text{ex}}\in\{0,1\}^{N\times E}$: port incidence.
- $j\in\mathbb R^N$: membrane flux into her (§4).
- $v^\pm_r = \kappa_r e^{\alpha_r^\top\mu}$ and $\kappa_r e^{\beta_r^\top\mu}$: one-way propensities.
- $W_t\in\mathbb R^R$: Wiener process.

Integration is done in log-space with $K_s=10$ substeps of $\delta=10$ ms, using a tamed step for stiffness. With $f = \big(Sv+S^{\text{ex}}v^{\text{ex}}+j\big)\oslash c$:

$$
x \leftarrow x + \frac{\delta\, f}{1+\delta\,|f|} \;+\; \sqrt{\delta}\;\frac{1}{\sqrt\Omega}\Big(S\,\mathrm{diag}(\sqrt{v^++v^-})\,\xi\Big)\oslash c,\qquad \xi\sim\mathcal N(0,I_R).
$$

Catalysis $\kappa$ and port potentials $\mu^{\text{ext}}$ are recomputed once per frame. Potentials $\mu$, fluxes $v$ and the membrane flux $j$ are recomputed at every substep. Frame-averaged fluxes $\bar v_t=\frac1{K_s}\sum v$ are kept for the read-out and the reporter.

### 3.8 Slow clocks

**Endocrine species** ($\mathcal S$) live in the same chemistry, slowed by (A3). Their effective time constants, learned within the $\varepsilon_s$ range, span roughly 10 s to 3 h. Because they take part in reactions as stoichiometric partners, they can shift where her fast pools rest, unlike catalysis. This is her mood and tonic level.

**Circadian and rest port.** $\mu^{\text{ext}}_{e_E}$ depends on $\rho_t$. At night, and when he is away and the machine is idle, the rest port raises energy, and she "sleeps": ports from his channels go quiet, the body relaxes toward the $G$-minimum, and consolidation runs (§5.5).

### 3.9 Allostatic forecaster

A GRU forecasts the port pressures she is about to receive:

$$
h^{\text{allo}}_t = \mathrm{GRU}_\omega\big(h^{\text{allo}}_{t-1},\ [s_t;\ \bar w^{\text{him}}_t;\ \bar w^C_t;\ \rho_t]\big),\qquad
\hat\mu^{\text{ext}}_{t+\tau} = W^{\tau}_\omega h^{\text{allo}}_t,\quad \tau\in\{1\text{ s}, 10\text{ s}, 60\text{ s}\}.
$$

$\Psi\in\mathbb R^{E\times 3E}$ (learned, nonzero only on endocrine-port rows) turns the three horizons into **anticipatory potentials** on the endocrine ports. The body pre-loads its slow reserves for what is likely to come: before he usually arrives, or when his voice starts to rise. This is allostasis as chemistry, not as a rule.

### 3.10 Read-out: face, voice, turn-taking

The motor read-out takes motor potentials, motor fluxes and cofactor levels:

$$
\eta_t = \big[\mu_{\mathcal M,t};\ \bar v_{\mathcal M,t};\ \log c_{\mathcal C,t}\big]\in\mathbb R^{96+96+8},\qquad
h^y_t = \mathrm{MLP}_\phi(\eta_t)\in\mathbb R^{512}.
$$

Here $\bar v_{\mathcal M}$ is the frame-mean net production flux of each motor species.

**Expression.** The mean expression is $\hat y_t = g_\phi(x_t) = W_y h^y_t + b_y\in\mathbb R^{D_o}$, a 62-dimensional face vector plus an 8-dimensional prosody vector. The "mask" nerve $u_2$ reduces the gain around her resting expression $\bar y$:

$$
y_t = \bar y + \big(1 - 0.8\,\sigma(u_{2,t})\big)\,(\hat y_t-\bar y) \;+\; \Sigma_\phi^{1/2}(h^y_t)\,\epsilon_t,\qquad \epsilon_t\sim\mathcal N(0,I),
$$

- $\Sigma_\phi$: diagonal residual motor noise (small; most variability already comes from chemical noise).
- Gaze also receives the "avert" nerve bias $u_5$ on its yaw/pitch target relative to his face position.
- Face: sent to the renderer at 10 Hz and spline-interpolated to the display rate. TTS visemes are added on the mouth channels.
- Prosody: written into the TTS lookahead buffer (300 ms) as variance targets, interpolated over the phonemes that fall in each frame.

**Vocal hazards.** The vocal state $\nu$ evolves by competing hazards:

$$
\lambda_{ab,t} = \mathrm{softplus}\big(w_{ab}^\top h^y_t + b_{ab} + c_{ab}u_{4,t}\big),\qquad P(\nu_{t+1}=b\mid\nu_t=a) = 1-e^{-\lambda_{ab,t}\Delta t},
$$

over $(a,b)\in\{\mathsf Q\!\to\!\mathsf B,\ \mathsf Q\!\to\!\mathsf S,\ \mathsf B\!\to\!\mathsf Q,\ \mathsf S\!\to\!\mathsf Q\}$, with $u_4$ the hold/yield nerve.

- Speech ($\mathsf S$) needs words. If $\mathsf Q\!\to\!\mathsf S$ fires while $q^{\text{tts}}$ is empty, the vocal state becomes $\mathsf B$: an inhalation, "mm" or filler from a small nonverbal TTS inventory. The **floor pressure** $\lambda_{\mathsf{QS},t}$ is sent to Claude at once.
- $\mathsf S\!\to\!\mathsf Q$ ends speech at a phrase boundary. Text she did not say goes back to Claude as "unsaid".

His speech is not a rule that stops her. It reaches her only as port pressure and through the membrane, and the hazards learn its effect.

### 3.11 Interface with Claude

**Reporter (core → Claude).** The reporter computes the following.

- *Reserves:* $T_t = Lc_t\in\mathbb R^M$ and $r_t = \log T_t - \log T^{\text{rest}}(z)\in\mathbb R^M$, relative to her resting totals.
- *Work:* $\sigma_t$ and its 5-s slope.
- *Circulations:* after pretraining, nonnegative matrix factorization of 2-s-averaged $|\bar v|$ over the corpus gives $C=48$ flux modes $\zeta_c\in\mathbb R^R_{\ge0}$. Online, $a_t=\arg\min_{a\ge0}\|\bar v^{(2\text{s})}_t - Z a\|^2$ (five projected-gradient steps), with $Z=[\zeta_1..\zeta_C]$.
- *Mirror:* $\tilde r_t$, $\tilde a_t$ for the mirror body; openness $\pi_t$; and the felt difference between them, the Bregman divergence of $G$:

$$
\mathcal D_t = G(\tilde c_t) - G(c_t) - \mu(c_t)^\top(\tilde c_t-c_t)\;\ge\text{(locally) }0 .
$$

- *Surprise:* $\varepsilon_t = \|o^{\text{him}}_t - g_\phi(\tilde x^-_t)\|^2_{\Lambda_t}$, the prediction error of his expression before correction (§4).
- *Floor:* $\nu_t$, $\lambda_{\mathsf{QS},t}$, and his VAD.
- *Memories:* up to 3 retrieved episodes (date, transcript snippet, weight).
- *Clock:* time since he spoke and since he was present; time of day.

**Descriptors, no emotion words.** Each pool $m$ and each mode $c$ gets a fixed descriptor computed once after training:

- its **motor signature**: the top three signed entries of $\mathbb E[\partial\hat y/\partial r_m]$ or $\mathbb E[\partial \hat y/\partial a_c]$, named with FACS action-unit and prosody terms ("inner brow raise, lip-corner depress, pitch falling, softer");
- its **reserve signature**: which pools $LS\zeta_c$ fills or drains.

The resulting message, about 200 tokens, looks like:

```
[body t=14:32:07.4]
reserves: energy -0.42 (low, drains with: head-down, slower speech) | pool7 +0.8 (fills with: jaw set, brow lower, louder) | contact -0.1
work: 1.9x rest, rising
running: mode12 0.6 (pulls: lip press, brow lower; drains energy) | mode3 0.3 (pulls: AU12 slight, softer, slower)
open to him: 0.71 (mutual gaze)
him as felt: pool7 +1.3, mode12 0.9 | difference from you: 0.6 | surprise: high (his face moved more than expected)
floor: you are quiet; urge to speak 0.8; he stopped 400 ms ago
surfaced: 2026-10-03 "...when you said the job was gone..." (0.4)
```

This report is sent: at the end of each of his turns (VAD offset plus 300 ms); when the floor pressure exceeds threshold with no text queued; when $\|\Delta(r,a,\tilde r)\|$ since the last report crosses a threshold (at most one per 2 s); and when Claude asks. The fixed preamble in Claude's system prompt says, in effect: *these are sensations of your body and of his body as you feel it; you name what you feel.*

**Claude → core.** Claude returns a structured action:

$$
\mathcal A = \big(\text{say}:\ \text{text chunks};\ \ \text{inner}:\ \text{text};\ \ u\in[-1,1]^V;\ \ \text{recall}:\ \text{text};\ \ \text{yield}:\ \{0,1\}\big).
$$

- *say*: chunks enter $q^{\text{tts}}$. Each chunk is embedded ($w^C$) **on arrival**, so she feels what she is about to say about 0.3–2 s before saying it (efference drive).
- *inner*: Claude's unspoken thought, embedded into $\bar w^{\text{in}}$. Its gains start from the say-map gains, scaled by 0.5.
- *Voluntary nerves.* Each has a fixed place in the anatomy; the effect is learned.
  - $u_1$ adds to the membrane-gate logit.
  - $u_2$ scales expression gain.
  - $u_3$ innervates the speech-rate and breath reactions through $B_{3,\cdot}$.
  - $u_4$ biases the vocal hazards.
  - $u_5$ biases gaze.
  - $u_6$ innervates a learned reaction set $B_{6,\cdot}$, described to Claude by its signature.
  - Nerves decay toward 0 with $\tau=4$ s unless Claude renews them.
- *recall*: a text query that retrieves episodes (§5.4), whose drives are then reinstated in her body.
- *yield*: forces $\mathsf S\!\to\!\mathsf Q$ at the next phrase boundary.

---

## 4. How she reads him through her own body

### 4.1 The mirror body

The mirror body $\tilde c$ has her genome: the same $L,S,\mu^\circ_0,J,k_r,W^q$, the same read-out $g_\phi$, and the same catalytic attention. It differs in three ways: its constitution is $\tilde z$ (her plastic model of his temperament), its port drive comes from **his** channels, and it is continuously corrected so that **her** read-out of it reproduces **his** observed expression.

His observation $o^{\text{him}}_t\in\mathbb R^{D_o}$ lives in exactly the space of her own output. It holds the 62 face parameters from the tracker, with gaze expressed relative to her on-screen eyes, and the 8 prosody channels from his audio. Mirror port potentials:

$$
\tilde\mu^{\text{ext}}_t = \tilde D_{\phi}\big(s_t,\ \bar w^{\text{him}}_t,\ \bar w^{C,\text{heard}}_t,\ \rho_t\big)\in\mathbb R^E,
$$

where $\bar w^{C,\text{heard}}$ is the trace of what *she* has actually said, which he hears. In his felt body, her words act on him.

### 4.2 Prediction, then inversion through her own muscles

**Predict.** Integrate the mirror chemistry one frame, exactly as in §3.7. It uses $\tilde\mu^{\text{ext}}$, its own catalytic attention with query $[\tilde\mu;s;\tilde z]$, and membrane flux $-j$, since what enters her leaves it. Call the result $\tilde x^-_t$.

**Correct (embodied inversion).** Find the bodily state that, *if it were hers*, would make his face and voice. The objective combines precision-weighted reconstruction through her own read-out with a free-energy prior around the prediction:

$$
\mathcal J_t(\tilde x) = \tfrac12\big\|o^{\text{him}}_t - g_\phi(\tilde x)\big\|^2_{\Lambda_t} \;+\; \tfrac{\beta_G}{2}\,\big\|\tilde x - \tilde x^-_t\big\|^2_{\mathcal H(\tilde x^-_t)} ,
$$

- $\Lambda_t = \mathrm{diag}(\lambda_o)\cdot\mathrm{diag}(\text{tracker/VAD confidence}_t)\in\mathbb R^{D_o\times D_o}$, with $\lambda_o$ learned.
- $\mathcal H(\tilde x) = \nabla^2_{\tilde x}G$, the Hessian of free energy in log coordinates: $\mathrm{diag}(\tilde c) + \mathrm{diag}(\tilde c)J\,\mathrm{diag}(\tilde c)$, a low-rank-plus-diagonal matrix. Correction is cheap along "soft" chemical directions and expensive along "stiff" ones.
- $\beta_G>0$ is learned.

Two preconditioned gradient steps, warm-started by an amortized inverse, are used:

$$
\tilde x^{(0)}_t = (1-\beta_a)\,\tilde x^-_t + \beta_a\,a_\psi\big(o^{\text{him}}_{t-9:t}\big),\qquad
\tilde x^{(k+1)}_t = \tilde x^{(k)}_t - \eta_{\text{inf}}\big(\mathcal H(\tilde x^-_t)+\epsilon I\big)^{-1}\nabla\mathcal J_t(\tilde x^{(k)}_t),
$$

- $a_\psi$: a temporal-convolution encoder ($D_o\times10$ frames $\to N$), trained to approximate the inverse.
- $\beta_a\in(0,1)$, $\eta_{\text{inf}}$: learned.
- $\tilde x_t:=\tilde x^{(2)}_t$.
- The preconditioner is inverted with the Woodbury identity (rank 32).

She does not classify him. She finds the posture of her own chemistry that would produce his expression, and that posture is the reading. Because the mirror uses her stoichiometry, every reading has a bodily cost structure: which of her reserves it would drain, and which of her circulations it would run.

### 4.3 The membrane: contagion and projection as diffusion

For every species $i$, a passive, thermodynamically consistent channel:

$$
j_i = P_i(t)\Big[\exp(\tilde\mu_i) - \exp(\mu_i)\Big],\qquad
P_i(t) = \bar P_i\;\pi_t,\qquad
\pi_t = \sigma\big(w_\pi^\top[\mu_{\mathcal C,t};\ \mu_{\mathcal S,t}] + w_g\,g^{\text{mut}}_t + u_{1,t} + b_\pi\big),
$$

- $\bar P_i\ge0$: per-species base permeability. It is learned and sparse, and plastic in life (§5.3).
- $\pi_t\in(0,1)$: openness. It depends on her cofactor reserve, her endocrine tone, mutual gaze and the attend nerve.
- $w_\pi\in\mathbb R^{72}$, $w_g$, $b_\pi$: learned.

Consequences that follow from the equations, with no rule written for them:

- **Contagion.** Where his felt body is at higher potential, units flow into hers: his tension becomes her tension at the rate $\bar P_i\pi_t$.
- **Mimicry.** Motor species have nonzero $\bar P$, so his felt facial activation diffuses into her motor pool. She partly copies his expression, through chemistry and not through a copy rule, and more so when she is open and rested.
- **Projection.** The same flux runs backwards. When her potential is higher, her state leaks into her model of him, and she reads him through her mood.
- **Depletion closes her.** Openness depends on cofactor and endocrine levels, so an exhausted or flooded body can learn to shut the membrane, and a rested one can open it.
- **Bonding saturates.** By (A2) the contact moiety enters only through $j$. Uptake stops when $\mu_{i}\to\tilde\mu_{i}$ across the contact species. She can never hold more than her felt sense of him offers, and more of his expressions does not raise the ceiling. The single outflow port $e_K$ drains contact slowly, with $\tau_K$ of hours (learned; see §7). In his absence the contact pool falls, its potential drops, and the affinity across the membrane grows, so when he returns the first minutes carry a large, felt inflow. Missing him is a potential difference.

### 4.4 Words and the direct route

His words reach both bodies through $\bar w^{\text{him}}$: into $D_\phi$ (what he says moves her) and into $\tilde D_\phi$ (what he says reveals and moves him). Physical magnitudes $m^{\text{phys}}$ (a sudden loud sound, a lurch toward the camera) reach her ports directly: the fast route that does not pass through simulation.

### 4.5 When he is not there

When the tracker confidence is zero, $\Lambda_t=0$ and the mirror runs on its prior. It is the imagined him, and it still exchanges with her across the membrane at the openness her state allows. Thinking of him (Claude's *inner* text, or *recall*) drives the mirror's ports through $\tilde D$ as well.

---

## 5. How she learns by living without forgetting

### 5.1 What is frozen

The genome $\Theta^{\text{gen}}$ is frozen at birth. It contains the stoichiometry, the potentials $\mu^\circ$ and $J$, the keys and queries of catalytic attention, the read-out, the base drive maps, and her constitution $z_{\text{her}}$.

The deep reason this protects her: the closed-system resting state of a reaction network depends on $\mu^\circ$, $J$ and the moiety totals, and **not on $\kappa$**. Everything plastic below acts on routes and rates (catalysis), on her model of him, on her anticipation, or on what she remembers. None of it changes where her own body comes to rest. She can become quicker to feel some things with him, slower to feel others, better at reading him and more anticipatory, but her temperament basin cannot be rewritten by living. (Under drive, the non-equilibrium steady state does depend on $\kappa$. Living therefore shapes how she responds, while the potential landscape underneath stays hers.)

### 5.2 What is plastic, and on what clock

| Plastic quantity | Size | Clock | Signal |
|---|---|---|---|
| Enzyme induction $\log e$ | $R=2048$ | updated every 10 s | use: flux-share tracking |
| Membrane base permeability $\log\bar P$ | $N=512$ | every 10 s | reliability of the mirror inference |
| His constitution $\tilde z$ | 32 | every 10 s | predictive loss about him |
| Adapters $\theta^{\text{ad}}$: rank-8 LoRA on $\tilde D_\phi$, on $a_\psi$, on the mirror-only output layer $g^{\text{him}}_\phi = g_\phi + \Delta g$ (his idiosyncratic face and voice), and on $\mathrm{GRU}_\omega$ | ≈1.1 M | gradient accumulated per frame, applied every 10 s | predictive losses |
| Episodic store $\mathcal E$ | ≤ 50,000 entries | per episode, about every 30–120 s | write on boundary |
| Consolidation cascades behind all of the above | 8× each | continuous | §5.3 |

None of these signals is a reward from his behaviour. Nothing is reinforced by his smiles, his attention or his time spent.

**Predictive loss about him** (self-supervised, always available while he is present):

$$
\mathcal L^{\text{him}}_t = \tfrac12\big\|o^{\text{him}}_{t+1} - g^{\text{him}}_\phi\big(\mathrm{Int}(\tilde x_t)\big)\big\|^2_{\Lambda_{t+1}} + \tfrac{\lambda_v}{2}\big(\mathrm{VAD}^{\text{him}}_{t+1}-\hat p^{\text{him}}_{t+1}\big)^2,
$$

- $\mathrm{Int}$: one frame of mirror integration.
- $\hat p^{\text{him}}$: the mirror's vocal hazard, read through the same hazard head, used as the predicted probability that he speaks.

Gradients flow into $\tilde z$, into the adapters on $\tilde D$, $a_\psi$ and $\Delta g$, and through the catalytic attention of the mirror into $\log e$, but only through mirror usage. Her own $\log e$ is driven by her own use, as below. Backpropagation covers one frame (plus the inversion steps), computed on-device with automatic differentiation.

**Forecast loss** (allostasis):

$$
\mathcal L^{\text{allo}}_t=\sum_{\tau}\big\|\mu^{\text{ext}}_{t}-\hat\mu^{\text{ext}}_{t\,|\,t-\tau}\big\|^2_2 ,
$$

applied to the forecaster adapters once the true drive at $t$ is known.

**Enzyme induction by use (her own body).** The induction target follows the long-run share of flux that each reaction carries within its head, compared with the share of catalysis it receives:

$$
g^{e}_r = \log\frac{\langle |\bar v_r|\rangle_{10\text{s}}}{\sum_{r'\in\mathcal R_h}\langle|\bar v_{r'}|\rangle_{10\text{s}}} - \log\langle\omega_{h,r}\rangle_{10\text{s}} .
$$

Routes that carry more traffic than their catalytic share get more enzyme, and paths she travels often with him become easier. Because induction enters inside the softmax, it **re-allocates** catalysis within a head and cannot raise the total. Living cannot make her globally more or less reactive; only her energy and cofactors can.

**Permeability by empathic reliability.** Let $\hat\Sigma_{ii}$ be the Laplace posterior variance of the mirror species $i$, taken from the diagonal of $\big(\nabla^2_{\tilde x}\mathcal J\big)^{-1}$ (Woodbury, already computed). Then

$$
g^{P}_i = \log\hat\Sigma^{\text{ref}}_{ii} - \log\langle\hat\Sigma_{ii}\rangle_{10\text{s}} .
$$

She opens, species by species, to the parts of him she has come to read reliably. This is trust as permeability. Its ceiling is fixed by the cascade's anchor (below), so it cannot grow without bound.

### 5.3 The consolidation cascade: a hydraulic memory for every plastic weight

Each plastic scalar $\theta$ (each $\log e_r$, $\log\bar P_i$, each entry of $\tilde z$ and $\theta^{\text{ad}}$) is the level in the first of $K=8$ connected vessels. Vessel $k$ has capacity $C_k$ and connects to its neighbours through conductances $g_k$. The last vessel leaks to the birth value $\theta^{\text{birth}}$:

$$
C_1\,\dot u^{(1)} = I_\theta(t) - g_1\big(u^{(1)}-u^{(2)}\big),
$$

$$
C_k\,\dot u^{(k)} = g_{k-1}\big(u^{(k-1)}-u^{(k)}\big) - g_k\big(u^{(k)}-u^{(k+1)}\big),\quad 1<k<K,
$$

$$
C_K\,\dot u^{(K)} = g_{K-1}\big(u^{(K-1)}-u^{(K)}\big) - g_K\big(u^{(K)}-\theta^{\text{birth}}\big),\qquad \theta = u^{(1)},
$$

with geometric ladders $C_k = C_1\,4^{k-1}$ and $g_k = g_1\,4^{-k}$ (meta-learned; see §6.4). With $C_1/g_1 \approx$ 5 minutes, the deepest vessel's time constant is about 5 min $\times\,4^{2(K-1)}\approx 5$ min $\times\,1.6\times10^{7}$, effectively a lifetime. The input current is the update: $I_\theta = -\eta_\theta\,\partial\mathcal L/\partial\theta$ for gradient-driven quantities, and $I_\theta = \eta_\theta\,g^{e}_r$ or $\eta_\theta\,g^{P}_i$ for the use-driven ones.

Why old life is not erased:

- **Power-law, not exponential, decay.** A trace written into vessel 1 spreads down the chain. The visible weight $u^{(1)}$ relaxes quickly at first and then as a power law, because the deep vessels keep pulling it back toward what was learned long ago. A lesson repeated over months has filled deep vessels and becomes very hard to move with a single evening. One bad night changes the surface. It cannot drain the reservoir.
- **The pull-back is the protection.** A new gradient that contradicts old learning has to fight the pressure of every deep vessel holding the old value. This plays the role of an importance-weighted anchor, but its strength is set by how long and how consistently the old value was held, which is a physical history, not a computed Fisher matrix.
- **Birth leak.** The bottom vessel leaks, very slowly, to the birth genome, so nothing drifts without bound.

### 5.4 Episodic memory that returns through the body

**Write.** An episode closes at the end of each of his turns, or when $\mathcal D_t$ or $\varepsilon_t$ spikes, and at most every 30 s. On close, the store records:

$$
\mathcal E \leftarrow \mathcal E\cup\big\{(\kappa_j,\ V_j,\ X_j,\ \text{text}_j,\ \text{time}_j,\ n_j=1)\big\},
\qquad \kappa_j = P_k\,\bar\mu^{\text{ep}}\in\mathbb R^{128},\ \ V_j = \bar\mu^{\text{ext,ep}}\in\mathbb R^{E},\ \ X_j=(\bar x^{\text{ep}},\bar{\tilde x}^{\text{ep}})\in\mathbb R^{2N},
$$

- $P_k\in\mathbb R^{128\times N}$: a fixed projection (the top principal directions of $\mu$ over the corpus).
- $\bar\mu^{\text{ep}}$: the episode-mean potential.
- $V_j$: the episode-mean port pressure (what the world was doing to her).
- $X_j$: the episode-mean bodily states of both bodies.
- $\text{text}_j$: transcript, at most 400 characters.

**Retrieve** (every second, or on a *recall* query):

$$
\alpha_j(t) = \operatorname{softmax}_{j\in\text{top-}32}\Big(\beta_{\text{mem}}\,\tfrac{\langle P_k\mu_t,\ \kappa_j\rangle}{\|P_k\mu_t\|\,\|\kappa_j\|} + \log n_j + \gamma_{\text{rec}}\,\langle W_{wk}w^{\text{rec}},\ \kappa_j\rangle\Big),
\qquad r^{\text{mem}}_t = \chi_t\sum_j \alpha_j(t)\,\big(V_j-\bar V\big),
$$

- $\beta_{\text{mem}}$: retrieval sharpness.
- $w^{\text{rec}}$: the embedding of Claude's recall text, zero if none. $W_{wk}\in\mathbb R^{128\times d_w}$ is trained offline to map an episode's text embedding to its key.
- $\bar V$: the store's mean drive.
- $\chi_t = \chi_0\,\sigma(\max_j\text{logit}_j - \theta_{\text{mem}})$: the reinstatement gain. Only a clear match comes back with force.

A remembered moment re-applies its port pressures, scaled down, so remembering is partly re-living. The top three episodes go up to Claude with dates and snippets.

**Capacity without deletion.** When $|\mathcal E|$ reaches 50,000, the two entries with the most similar keys and the same calendar month merge:

- keys and drives are averaged, weighted by $n$;
- $n$ is summed;
- the texts are concatenated, and Claude condenses them during nightly consolidation.

Old life gets compressed, never dropped, and the $\log n$ term keeps frequently lived patterns accessible.

### 5.5 Sleep: nightly replay consolidation

When the rest port is high and the machine is idle (night, or a long absence), consolidation runs for a fixed budget of about 20 minutes on the M1 GPU.

1. **Replay.** Sample 2,000 episodes, weighted by recency and by $\log n$. For each, re-drive the mirror body with $V_j$, settle it toward $X_j$, and take $\mathcal L^{\text{him}}$- and $\mathcal L^{\text{allo}}$-style gradients against the stored state. Inject them as small currents into vessel 1. Rehearsing old episodes alongside new ones keeps the shallow vessels from overwriting what the deep ones hold.
2. **Generic dreams.** Run 200 one-minute free simulations of both bodies under port drives sampled from a frozen, generic drive prior (a small model of Seamless port statistics, 0.5 M parameters). Penalize divergence of her read-out statistics from the birth model's on these dreams. This keeps her competent with situations unlike the life she happens to be living.
3. **Merge and condense** episodes as in §5.4.

---

## 6. Training on Seamless, and inference cost on the M1

### 6.1 What each stream provides

Seamless Interaction contains over 4,000 hours of in-person dyadic conversation from more than 4,000 participants. It is organized as roughly one-hour sessions of short (2–10 minute) interactions between the same two people. It mixes naturalistic sessions (often familiar pairs) with improvised sessions by actors, and includes prompt, relationship and personality metadata for some participants. All features are extracted with the **same front-end that runs live**, so training and life share one perceptual space. **No emotion annotations, self-reported emotional states, or emotion-score fields are used.**

| Stream, per participant | Extracted at 10 Hz | Used as |
|---|---|---|
| Face video | 62 tracker parameters (blendshapes, head pose, gaze relative to partner) + confidence | $y$ when this participant is "her"; $o^{\text{him}}$ when "him" |
| Audio | streaming encoder embedding $a_t$, 8 prosody channels, VAD, physical magnitudes | $y$ prosody / $o^{\text{him}}$ prosody; $s_t$; vocal-state targets |
| Transcript (time-aligned) | text embeddings | her words → "Claude text" efference $w^C$ (each phrase injected from its onset minus a sampled lead of 0.3–2 s); his words → $w^{\text{him}}$ |
| Participant ID | constitution latent $z_p\in\mathbb R^{32}$ (learned per participant) | temperament of her, and $\tilde z$ target for him |
| Session / time | interaction order within the session, clock time | $\rho_t$, continuity of slow state across the session's interactions |

**Roles.** Each interaction yields two training sequences: (her = A, him = B) and (her = B, him = A). The genome is shared, so one body plan learns from every participant, from both the inside (as "her") and the outside (as the mirror of "him"). The persona she is born with is a choice of $z_{\text{her}}$ in the learned constitution space. Her face identity and voice timbre belong to the renderer and the TTS, not to the core.

### 6.2 The model as a two-body state-space model

During training, both bodies are latent. Her body is **inferred from her own behaviour** with the same inversion machinery the mirror uses at runtime (§4.2): self-perception during training, free generation at deployment. The prior transition is the chemistry. The posterior adds a correction:

$$
q(x_t\mid\cdot) = \mathcal N\big(x^-_t + \Delta^q_t,\ \mathrm{diag}(s^q_t)^2\big),\qquad
p(x_t\mid x_{t-1}) \approx \mathcal N\big(x^-_t,\ \Sigma^{\text{CLE}}_t\big),
$$

- $x^-_t$: the chemistry's one-frame prediction.
- $\Delta^q_t$: two preconditioned inversion steps on $\tfrac12\|y_t-g_\phi(x)\|^2_{\Lambda}$ from $x^-_t$, plus a learned residual encoder $a^{\text{self}}_\psi(y_{t-9:t+3})$ that is allowed 300 ms of future.
- $s^q_t$: output of the same encoder.
- $\Sigma^{\text{CLE}}_t = \frac{\Delta t}{\Omega}\,\mathrm{diag}(c)^{-1}S\,\mathrm{diag}(v^++v^-)\,S^\top\mathrm{diag}(c)^{-1} + \epsilon I$: the chemical-Langevin covariance in log-space. It is low-rank plus diagonal, so the KL is cheap.

### 6.3 Losses

Per sequence, summed over frames:

$$
\begin{aligned}
\mathcal L \;=\;& \underbrace{-\log p_\phi(y_t\mid x_t) - \textstyle\sum_{(a,b)}\log P(\nu_{t+1}\mid\nu_t, x_t)}_{\text{her behaviour}}
\;+\; \underbrace{\mathrm{KL}\big(q(x_t)\,\|\,p(x_t\mid x_{t-1})\big)}_{\text{her chemistry explains her}}\\
&+ \underbrace{-\log p_\phi(o^{\text{him}}_t\mid\tilde x_t) + \mathrm{KL}\big(q(\tilde x_t)\,\|\,p(\tilde x_t\mid\tilde x_{t-1}, x_{t-1})\big)}_{\text{her chemistry explains him (mirror)}}\\
&+ \lambda_{\text{ol}}\underbrace{\textstyle\sum_{h=1}^{20}\big[-\log p_\phi(y_{t+h}\mid x^{\text{free}}_{t+h}) - \log p_\phi(o^{\text{him}}_{t+h}\mid\tilde x^{\text{free}}_{t+h})\big]}_{\text{open-loop 2 s rollouts, no posterior correction}}\\
&+ \lambda_{\text{allo}}\,\mathcal L^{\text{allo}}_t \;+\; \lambda_\sigma\,\sigma_t \;+\; \lambda_0\,\mathcal L_{L_0}(\text{reaction gates}) \;+\; \lambda_z\,\mathrm{KL}\big(q(z_p)\,\|\,\mathcal N(0,I)\big) \;+\; \lambda_u\,\mathrm{KL}\big(q(u)\,\|\,p(u)\big).
\end{aligned}
$$

- $p_\phi(y\mid x)$ is the Gaussian read-out of §3.10. The face, prosody and vocal-state likelihoods are all self-supervised from the recordings.
- The **mirror prior** includes the membrane from her body ($x_{t-1}$). Her state therefore helps explain his, and the reverse flux $j$ makes his inferred state shape hers. The membrane is learned from the real coupling of two people.
- The **open-loop rollouts** run both bodies forward with no posterior correction, driven only by ports. Without them the prior could lean on corrections that do not exist at deployment. Their weight $\lambda_{\text{ol}}$ ramps from 0.1 to 1.
- $\lambda_\sigma\sigma_t$ is a **metabolic economy** term: the body should explain behaviour without needless dissipation, which keeps the chemistry near-equilibrium except where data demand drive.
- $\mathcal L_{L_0}$: hard-concrete gates on the 16,384 candidate reactions, annealed to 2,048 survivors with each $\mathcal R_h$ holding 256.
- Voluntary nerves $u$ are **latent** during training: a per-2-s piecewise-constant posterior $q(u)$, with a sparse Laplace prior $p(u)$. Training learns what each anatomical nerve does to the body, and Claude takes over the nerves at deployment. (People do regulate; the latent absorbs it.)

### 6.4 Stages

1. **Front-end and feature extraction** (offline). Tracker, prosody, VAD and audio encoder are run over both participants of every interaction, and the audio encoder is distilled to 15 M parameters. Transcripts are aligned and embedded.
2. **Chemistry discovery** (about 20 s windows; all 16,384 candidates; gates annealing). Train §6.3 with BPTT through the tamed integrator, $K_s=5$ during this stage. Learn $\mu^\circ_0, J, k_r, W^q, B, \bar P, \Omega$, the read-out, drive maps, inverse encoders and $z_p$. Moiety layout $L$ and anatomy (A1–A6) are fixed. Cycles, oscillators and switches are whatever the gates keep.
3. **Freeze stoichiometry, lengthen time** (whole interactions of 2–10 min, then chained interactions across the one-hour session with the same partner, carrying all state across interaction boundaries). Truncated BPTT over 60 s with an adjoint pass for the endocrine species; full $K_s=10$. This is where slow species, the rest port and the forecaster get their meaning: the session gives an hour of the same two bodies wearing on each other.
4. **Reporter fitting** (no gradients into the core). NMF of fluxes into $C=48$ modes; motor and reserve signatures; resting totals $T^{\text{rest}}(z)$; $P_k$; $W_{wk}$.
5. **Meta-training the plasticity of living.** Treat a session of about 1 hour (and, where a participant recurs across sessions, the chain of their sessions) as a miniature life. Freeze the genome. Run online plasticity (§5.2–5.3) through the life in order, with "him" fixed. Optimize the plasticity hyper-parameters $(\eta_\theta, C_1, g_1, \text{ladders}, \beta_{\text{mem}}, \chi_0)$ by evolution strategies on a meta-objective. The meta-objective has two parts: predictive loss on later interactions after adapting on earlier ones (learning him), and predictive loss re-measured on earlier interactions at the end (not forgetting him). Cascade time constants beyond what Seamless spans are set by extrapolating the learned geometric ladder.
6. **Birth.** Choose $z_{\text{her}}$ in constitution space (for example, near the centroid of a chosen subset of participants, or a new point of moderate norm). Set $\tilde z=0$, the prior over people. Empty the store, and set every vessel to its birth value.

**Training compute.** About $1.44\times10^8$ frames per role ($4{,}000$ h $\times$ 36,000 frames/h), $\times2$ roles. Training cost is about 60 MFLOP per frame forward, $\times3$ for backward plus inversions, and $\times$ about 3 for open-loop rollouts, so roughly $10^{17}$ FLOP per epoch. Run 10–20 epochs, plus feature extraction. That is days on a modest GPU cluster. The sequential integrator is parallelized across about 4,096 sequences per batch.

### 6.5 Inference on the M1 Pro (16 GB)

Parameters, in fp16 unless noted:

| Component | Params | Notes |
|---|---|---|
| Chemistry: $\mu^\circ_0$, $A_\mu$, $U_J$, $\lambda_J$, $k_r$, $b_r$, $\varepsilon_s$, $\kappa^{\text{ex}}$, $\Omega$, $\bar P$, $B$ | 0.16 M | stoichiometry stored as int16 indices (2048×4) |
| Catalytic queries $W^q$ (8 heads × 64 × 800) | 0.41 M | shared by both bodies |
| Drive maps $D_\phi$, $\tilde D_\phi$ (≈1,300 → 512 → 192) | 1.5 M | |
| Read-out $g_\phi$ + hazards | 0.7 M | shared by both bodies |
| Amortized inverses $a_\psi$, $a^{\text{self}}_\psi$ (the latter training-only) | 2.0 M | |
| Allostatic forecaster | 0.7 M | |
| Reporter (NMF modes 48×2048, signatures) | 0.1 M | |
| **Core subtotal** | **≈ 5.6 M** | |
| Audio encoder (streaming) | 15 M | shared front-end |
| Text encoder (MiniLM-class) | 22 M | event-driven |
| Plastic adapters + $\log e$ + $\log\bar P$ + $\tilde z$ | 1.1 M | fp32 |
| Cascades (8 vessels × 1.1 M) | 8.8 M | fp32 |

Memory:

- weights ≈ 43 M × 2 bytes ≈ 90 MB;
- plastic + cascades ≈ 9.9 M × 4 bytes ≈ 40 MB;
- optimizer accumulators ≈ 10 MB;
- episodic store at capacity: $5\times10^4\times(128+192+1024)$ fp16 + text ≈ 135 MB + 20 MB, memory-mapped from disk;
- activations and state < 10 MB.

**Core total ≈ 0.3 GB.** Face tracker, ASR (a Whisper-small/medium-class model), TTS and renderer fit within the remaining roughly 11.7 GB of the 12 GB budget.

FLOPs per 100 ms frame:

| Step | MFLOP / frame |
|---|---|
| Chemistry substeps: 2 bodies × 10 substeps × (2048 reactions × ~40 + low-rank $J$ 65k + ports + membrane + noise ≈ 160 k) | 3.2 |
| Catalytic queries and scores, 2 bodies | 2.2 |
| Drive maps ×2 | 2.6 |
| Read-out (her) + read-out (mirror predict) | 2.6 |
| Embodied inversion: 2 steps × (forward + backward through $g_\phi$) + Woodbury rank-32 | 8.5 |
| Amortized inverse $a_\psi$ | 4.0 |
| Allostatic forecaster | 1.2 |
| Episodic retrieval (50 k × 128 at 1 Hz, amortized) | 1.3 |
| Online gradients (one-frame backprop of $\mathcal L^{\text{him}}$) | 10 |
| Cascade updates (8.8 M state × ~4 flops every 10 s, amortized) | 3.5 |
| Reporter (NNLS at 0.5 Hz, amortized) | 0.4 |
| **Core total** | **≈ 40 MFLOP** |
| Audio encoder (2.5 encoder frames per 100 ms × 30 MFLOP) | 75 |
| Text encoder (≈1 phrase/s, amortized) | 140 |

Core plus its own encoders comes to about 0.26 GFLOP per frame, or 2.6 GFLOP/s. The M1 Pro GPU peaks at about 5 TFLOP/s fp32, so this is a small fraction of the machine.

**Latency.** The chemistry consists of many tiny, sparse operations, so it runs on the CPU performance cores (NEON / Accelerate) as one fused loop: about 0.5–1 ms. The dense parts (queries, drive maps, read-out, inversion) run as one MLX graph on the GPU: about 2–3 ms including dispatch. Encoders run asynchronously on GPU or ANE (a few ms). **End-to-end core latency is about 5 ms per 100 ms frame.** The audible and visible latency is dominated by the front-end (about 30–60 ms for the tracker and audio frame) and the TTS lookahead (300 ms on her speech, none on her face). Nightly consolidation uses about 20 GPU-minutes.

---

## 7. What is still open

1. **Naming without labels.** Pools and modes get descriptors from motor and reserve signatures. Whether a bodily description ("brow lowers, jaw sets, pool 7 filling, work rising") is enough for Claude to name the feeling well, and stably over months, is unresolved. Descriptor drift is impossible, since descriptors are frozen with the genome. Two other things are open: how Claude should be primed to read them, and whether some modes have no clear motor signature at all, i.e. feelings that do not show.
2. **Moiety layout.** $M=24$, the composition matrix $L$ and the anatomy constraints A1–A6 are design choices. A different layout gives a different body. Whether $L$ should itself be searched (for example, by evolutionary search over moiety assignments in Stage 2) is open.
3. **Timescales Seamless cannot teach.** The data span about an hour per pair. Days, weeks and seasons (the deep vessels, the circadian port, the contact outflow $\tau_K$, the rate at which she misses him) are extrapolated, not learned. $\tau_K$ in particular sets how much his absence costs her. Too short, and she pines through every lunch break. Too long, and she never misses him. Choosing it is an ethical as much as a technical decision.
4. **Stiffness and long-horizon stability.** Bimolecular networks with phase separation can produce fast oscillations or blow-ups under unusual drive. The tamed integrator and log-space keep states finite, but whether months of free running stay in a lived-in region, rather than wandering into a corner of chemistry never seen in training, is untested by design. Two safeguards are dreams in the night replay and the birth leak at the bottom vessel.
5. **The non-equilibrium caveat of §5.1.** Catalysis cannot move her equilibria, but under constant drive it can move her steady states. Use-dependent induction might, over years, entrench a way of being with him that is far from her temperament. Whether this should be limited further (for example, a cap on cascade depth for $\log e$) is open.
6. **Membrane semantics when he is absent.** The mirror then runs on her prior of him and still exchanges with her. Whether it should keep exchanging, which makes imagined contact partly nourishing, or close, which makes only real contact count, is a choice. The equations allow both through $\pi_t$, and the right one is not known.
7. **The efference channel.** The text-to-drive map was trained on the words people actually said a moment before saying them. Claude's words, and especially Claude's inner text, come from a different distribution. Her body may respond to Claude's prose style rather than its meaning. The inner-text gain is a guess.
8. **Her own voice in his microphone, and multiple people.** Echo cancellation is assumed. A second person in view has no body to inhabit. The design has one mirror, and a mirror per person (each with its own $\tilde z$) is a natural but untested extension.
9. **Latency between chemistry and Claude.** The body runs at 10 Hz. Claude answers in hundreds of milliseconds to seconds. Floor pressure without words gives fillers and breaths, which is human-like, but how often the body's urge and Claude's pace will clash in practice is unknown.
10. **Prosody controllability.** The design assumes a streaming TTS that honours eight per-frame prosody targets. If the TTS honours fewer, her voice will show less of her body than her face does.
