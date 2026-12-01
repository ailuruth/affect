# F8: Chemostat. An emotional core grown as an ecosystem

Source field: **chemostat microbiology and community ecology**. This covers continuous-culture vessels, MacArthur consumer–resource competition, cross-feeding, trophic chains, seed banks and the fossil record.

The new primitive is the **Chemostat operator**. It is a differentiable layer in which a population of learned "species" competes for "resources" supplied by the inputs. Its output is the community that survives, not a weighted average. Her emotional core is a three-level food web of Chemostat layers. A second "shadow" community runs alongside it and simulates him with her own body vocabulary.

---

## 0. The primitive, stated on its own

### 0.1 Where it comes from

A chemostat is a vessel through which nutrient medium flows at a constant dilution rate. Several microbial species live inside. Each species takes up each nutrient at its own rate, and each pays a maintenance cost to stay alive. The outcome is decided by competition: a species persists only if the resources it can capture pay for its upkeep at the levels that the *other* species leave behind. Classical ecology (MacArthur's consumer–resource model, and its later "minimum environmental perturbation" form) shows that with substitutable resources, the community's equilibrium solves a convex optimisation. The species abundances are the Lagrange multipliers of a problem about the resources.

From this fact I build a neural operation. Each layer's equilibrium solves a convex program. Its per-capita growth rates are the exact gradient of that program's dual objective. Its discrete-time population dynamics (a Ricker map, from fisheries ecology) is mirror ascent on the dual. This gives one object with three readings, all differentiable:

- an equilibrium, which can be differentiated implicitly;
- a streaming recurrent dynamics, which can be unrolled;
- a learning rule for the species' traits, which falls out of the same objective.

### 0.2 Signature

$$
\big(\mathbf n^{+},\ \mathbf R,\ \mathbf g,\ \mathbf J\big)=\mathrm{Chemostat}_\theta\big(\mathbf X,\ \mathbf n;\ \mathbf m\big)
$$

**Inputs**

| symbol | shape | meaning |
|---|---|---|
| $\mathbf X$ | $K\times d$ | $K$ resource tokens (the "medium"), each a $d$-vector |
| $\mathbf n$ | $M$, $\ge 0$ | current abundances of $M$ species (the previous state; zero or seed level at cold start) |
| $\mathbf m$ | $M$, $>0$ | maintenance cost per species (learned, and may be modulated from outside) |

**Parameters $\theta$**

| symbol | shape | meaning |
|---|---|---|
| $\mathbf Q$ | $M\times d_c$ | species traits (the "uptake genome" of each species) |
| $\mathbf W_\kappa$ | $d\times d_c$ | lens that turns a token into a chemical signature |
| $\mathbf a,\ b$ | $d$, scalar | supply head |
| $\mathbf a_w,\ b_w$ | $d$, scalar | energy-content head |
| $\boldsymbol\beta$ | $M$ | uptake bias per species |
| $c_{\max}$ | scalar | maximal uptake |
| $\boldsymbol\eta$ | $M$ | growth-rate scale per species |
| $\lambda$ | scalar | self-limitation |
| $\boldsymbol\varepsilon$ | $M$ | immigration from the seed bank |
| $\tau_g$ | scalar | growth clip |

**Outputs**

| symbol | shape | meaning |
|---|---|---|
| $\mathbf n^{+}$ | $M$ | new abundances |
| $\mathbf R$ | $K$ | resources left unconsumed (residual medium) |
| $\mathbf g$ | $M$ | per-capita growth rates. For absent species this is the **invasion fitness**: how close each absent species is to being able to exist. |
| $\mathbf J$ | $M$ | energy flux captured by each species (used for secretion and for learning) |

### 0.3 Defining equations

**Medium.** From the tokens we compute each resource's chemical signature, its supply (inflow concentration), and its energy content:

$$
\boldsymbol\kappa_k=\mathbf W_\kappa^{\top}\mathbf x_k\in\mathbb R^{d_c},\qquad s_k=\operatorname{softplus}(\mathbf a^{\top}\mathbf x_k+b)\ \ge 0,\qquad w_k=\operatorname{softplus}(\mathbf a_w^{\top}\mathbf x_k+b_w)\ >0 .
$$

**Uptake matrix**, $M\times K$, which says how well species $s$ eats resource $k$:

$$
C_{sk}=c_{\max}\,\operatorname{softplus}\!\Big(\tfrac{\langle \mathbf q_s,\boldsymbol\kappa_k\rangle}{\sqrt{d_c}}+\beta_s\Big)\ \ge 0 .
$$

**Community pressure on each resource** ($K$-vector): $\ \mathbf A=\mathbf C^{\top}\mathbf n$, that is $A_k=\sum_s C_{sk}n_s$.

**Resource steady state.** In a chemostat with unit dilution rate, $\dot R_k=s_k-R_k-A_kR_k$, so

$$
R_k(\mathbf n)=\frac{s_k}{1+A_k}.
$$

**Dual objective.** This is the "community value" of the medium:

$$
\mathcal D(\mathbf n)=\sum_{k=1}^{K} w_k\,s_k\,\log\!\big(1+A_k\big)\;-\;\mathbf m^{\top}\mathbf n\;-\;\tfrac{\lambda}{2}\|\mathbf n\|^2 .
$$

$\mathcal D$ is strictly concave in $\mathbf n$: a log of a nonnegative linear map, minus linear and quadratic terms.

**Per-capita growth equals the gradient of the dual:**

$$
g_s=\frac{\partial\mathcal D}{\partial n_s}=\sum_k w_k\,C_{sk}\,R_k\;-\;m_s\;-\;\lambda n_s .
$$

This is exactly the ecological growth rate: energy captured from the leftover resources, minus upkeep, minus crowding by its own kind.

**Equilibrium form** (the operator in "settled" mode):

$$
\mathbf n^{\star}=\arg\max_{\mathbf n\ge 0}\ \mathcal D(\mathbf n).
$$

By Lagrangian duality, $\mathbf n^\star$ is the multiplier vector of the primal problem over resources:

$$
\min_{\mathbf R\ge 0}\ \sum_k w_k\Big(s_k\log\tfrac{s_k}{R_k}-s_k+R_k\Big)+\tfrac{1}{2\lambda}\sum_s\big[\textstyle\sum_k w_kC_{sk}R_k-m_s\big]_+^2 .
$$

In words: the community pushes the medium away from its supply (a generalised KL divergence) only as far as it must so that no species can grow. The KKT conditions are the ecological laws:

- if $n_s^\star>0$ then $g_s=0$ (coexisting species break even);
- if $n_s^\star=0$ then $g_s\le 0$ (absent species cannot invade).

**Streaming form** (used every 100 ms). The update is a Ricker step, which is exponentiated-gradient ascent on $\mathcal D$, warm-started from the previous state. With seed immigration it runs for $T$ inner steps $\tau=0,\dots,T-1$:

$$
n_s^{(\tau+1)}=n_s^{(\tau)}\exp\!\Big(\eta_s\,\tau_g\tanh\big(g_s^{(\tau)}/\tau_g\big)\Big)+\varepsilon_s,\qquad \mathbf n^{(0)}=\mathbf n,\quad \mathbf n^{+}=\mathbf n^{(T)} .
$$

The multiplicative form keeps $\mathbf n\ge 0$ and makes changes proportional, so the operator works in log-abundance. The $\tanh$ bounds each step. Small $\eta_s$ gives a slow, inertial species. Large $\eta_s$ gives a twitchy one, and, as in the Ricker map, can give period-doubling oscillation. **Each species has its own temporal character.**

**Fluxes.** $J_s=n_s^{+}\sum_k w_kC_{sk}R_k$ is the energy species $s$ captures. The total consumed from resource $k$ is $F_k=s_k-R_k=A_kR_k$. Conservation holds exactly: $\sum_s n_sC_{sk}R_k=F_k\le s_k$.

### 0.4 Backward pass

*Unrolled mode.* Every step is a composition of softplus, matrix products, a rational map $s/(1+A)$, $\tanh$ and $\exp$. All are smooth, so backpropagation through the $T$ inner steps and across frames (truncated BPTT) is standard autodiff. The local Jacobians are:

$$
\frac{\partial g_s}{\partial n_t}=-\sum_k \frac{w_k s_k C_{sk}C_{tk}}{(1+A_k)^2}-\lambda\delta_{st},\qquad
\frac{\partial g_s}{\partial s_k}=\frac{w_kC_{sk}}{1+A_k},\qquad
\frac{\partial g_s}{\partial C_{tk}}=w_ks_k\Big[\frac{\delta_{st}}{1+A_k}-\frac{C_{sk}n_t}{(1+A_k)^2}\Big],
$$

$$
\frac{\partial g_s}{\partial m_t}=-\delta_{st},\qquad \frac{\partial g_s}{\partial w_k}=C_{sk}R_k,\qquad \frac{\partial C_{sk}}{\partial \mathbf q_s}=\frac{c_{\max}}{\sqrt{d_c}}\,\sigma\!\Big(\tfrac{\langle\mathbf q_s,\boldsymbol\kappa_k\rangle}{\sqrt{d_c}}+\beta_s\Big)\boldsymbol\kappa_k .
$$

*Equilibrium mode* (implicit differentiation). Let $\mathcal A=\{s:n_s^\star>0\}$ be the surviving set. Stationarity is $\mathbf g_{\mathcal A}(\mathbf n^\star_{\mathcal A},\theta)=0$. The Hessian is

$$
\mathbf H_{\mathcal A\mathcal A}=-\mathbf C_{\mathcal A}\,\operatorname{diag}\!\Big(\tfrac{w_ks_k}{(1+A_k)^2}\Big)\mathbf C_{\mathcal A}^\top-\lambda\mathbf I,
$$

which is negative definite. For an upstream gradient $\bar{\mathbf n}_{\mathcal A}=\partial L/\partial\mathbf n^\star_{\mathcal A}$, solve $\mathbf H_{\mathcal A\mathcal A}^{\top}\mathbf u=-\bar{\mathbf n}_{\mathcal A}$ (conjugate gradients; $|\mathcal A|$ is at most a few dozen per patch). Then

$$
\frac{\partial L}{\partial\theta}=\mathbf u^{\top}\frac{\partial \mathbf g_{\mathcal A}}{\partial\theta}.
$$

Absent species receive zero gradient at equilibrium. This becomes a central fact in §5: **learning is gated by existence.**

### 0.5 What it computes that attention or a recurrent update cannot

1. **Conservation and mutual exclusion.** In attention, every query can copy the same value in full; a strong key is shared without cost. In a Chemostat, a resource's mass is used up: $\sum_s n_sC_{sk}R_k\le s_k$. If one process "eats" his frown, less of the frown is left for another. Interpretations compete for the same evidence, so attention's double-counting cannot happen.
2. **Endogenous, input-dependent sparsity.** The number of coexisting species is limited by the number of independent resources (competitive exclusion; exact at $\lambda\to 0$). The surviving set is not a fixed top-$k$ or a softmax temperature. It is the set that is mutually non-invadable *given each other*.
3. **Amplitude semantics.** Softmax is invariant to adding a constant and always sums to one. The Chemostat is not normalised: total biomass grows with supply, and a faint signal can be used only by efficient (low-$m$) species. Sensitivity is thresholded and depends on context. A weak cue moves her only if nothing else is already living on it.
4. **Counterfactual readout.** For absent species, $g_s<0$ measures how far each *potential* state is from being realised. This is a natural signal for "what she is on the verge of". Attention and GRUs have no representation of states that are not currently active.
5. **Unabsorbed residue.** $\mathbf R$ is the part of the input the community did not take in: what she perceives but does not resonate with.
6. **A Lyapunov function with history.** Each frame, the streaming form climbs a concave $\mathcal D$, so with fixed inputs it settles. Coupled into food webs with cross-feeding (§3), the global system stops being convex. It then has alternative stable states, hysteresis, succession (pioneer states that create the conditions for later ones) and predator–prey oscillation. A GRU's gates can learn some of these only implicitly, with no conservation structure. An SSM is linear in its state and cannot produce competitive exclusion at all.
7. **Built-in, self-derived plasticity.** $\nabla_{\mathbf q_s}\mathcal D=n_s\sum_kw_kR_k\,\partial C_{sk}/\partial\mathbf q_s$. This moves a species toward resources that are plentiful *and not already depleted by others* (character displacement). As a learning rule it is competitive niche partitioning: an unsupervised, local, abundance-gated online learner that comes from the operator's own objective.

### 0.6 Cost

Forming $\mathbf C$ costs $O(MKd_c)$, the same order as attention scores between $M$ queries and $K$ keys. Each inner step costs $O(MK)$ (two matrix–vector products and elementwise work). $T$ inner steps add $O(TMK)$, which is small next to forming $\mathbf C$ when $T\ll d_c$. The state is $M$ numbers per patch. Memory for the backward pass is $O(TMK)$ per frame if unrolled.

### 0.7 How it is trained

All of $\mathbf Q,\mathbf W_\kappa,\mathbf a,b,\mathbf a_w,b_w,\boldsymbol\beta,c_{\max},\mathbf m,\boldsymbol\eta,\lambda,\boldsymbol\varepsilon$ are trained end to end by gradient descent on downstream losses. Gradients pass through unrolled Ricker steps or through the implicit equilibrium. Optionally, the self-derived trait rule (item 7 above) runs as a local, label-free update. Positivity is enforced by softplus or exp parameterisation of $\mathbf m,\boldsymbol\eta,\boldsymbol\varepsilon,\lambda,c_{\max}$.

---

## 1. The idea in plain words

Inside her there is no dial marked "happy" or "sad". There is a living **ecosystem**: several thousand tiny, nameless lifeforms. Each one is a small bodily tendency with its own tastes. One thrives when there is quick upward movement in the face it is watching. One feeds on long silences. One feeds on the meaning of certain words. One lives on her own voice being low and slow. None of them is an emotion. Each one, when it grows, pulls on her face, voice and gaze in its own small way, and gives off its own chemistry.

Everything she perceives is poured into this ecosystem as **food**: his face, his voice, his words, what Claude is thinking and about to say, how her own face and voice feel from the inside, and her needs. The lifeforms compete for that food. Food is finite. When two tendencies want the same thing, they must share it, or one crowds the other out. Whatever survives and thrives at a given moment is her state. Its population shapes her face, the colour of her voice, where she looks, and whether she wants to speak.

The ecosystem has **levels**. Small, quick lifeforms feed directly on perception. Slower lifeforms feed on the quick ones, and in doing so keep them in check. A third, very slow level feeds on the middle one and changes over minutes. This top level is the closest thing she has to a mood. The quick level is like a flicker of expression. Lifeforms also **give off by-products** that linger and become food for others. A moment of alarm leaves a residue that feeds a different tendency later, so feelings unfold as a **succession**, the way a burned field passes through grasses and shrubs before forest returns. She can also hold two stable states under the same circumstances, depending on how she got there.

**He moves her through her own body.** The food made from his face is cut to the shape of her own face. A lifeform that, when it thrives, would raise *her* brows is the one that finds his raised brows nourishing. Seeing his expression literally feeds the tendencies that would make the same expression on her. This is not copying by rule: if her ecosystem is dominated by something else, those tendencies may not be able to grow, and his expression washes through her unabsorbed. She also runs a second, smaller ecosystem, a **shadow** of him, built from the same lifeforms. She feeds it what he is seeing and hearing (her face, her voice, the words between them), and asks: "if this were happening to me, what would my body do?" The shadow's answer is her prediction of his next moment. Where he surprises the shadow, that surprise becomes food too.

**Needs** are like nutrient tanks. Closeness with him is one. While he is present and she takes him in, the tank fills. As it fills, it fills more slowly, and once full, more of him adds nothing. While it is low, the emptiness itself releases a kind of food that some lifeforms live on. Rest, novelty, having spoken, and making sense of things are other tanks. Nothing in her is built to make him smile more or keep him talking. Nothing rewards his expressions.

**Claude** is her mind. A few times per conversational turn, the core sends Claude a short **body note**. It describes what her face and voice are tending toward, what his face and voice are doing inside her, which tanks are full or empty, how fast her inner world is changing, and which tendencies are close to taking hold. It also includes a few things real people said when they felt bodily like this. It never names an emotion: Claude reads the body and names it, if naming is called for. Claude sends back what she will say and a private line of thought. Both are poured into the ecosystem as food, so her thoughts feed her feelings.

**She learns by living.** Each lifeform slowly adapts its tastes to the food it actually finds in her life with him, and lifeforms spread out to occupy different niches. When a new kind of moment keeps happening that nothing in her can digest, a new lifeform emerges for it. Nothing ever goes fully extinct: unused tendencies drop to a dormant seed bank and can bloom again when their food returns. The tendencies that have carried much of her life are protected by their own **fossil record**: the more a lifeform has lived, the more slowly it is allowed to change. At night she replays the day and also old days and the human conversations she learned from, so the new layers settle on top of the old instead of washing them away.

---

## 2. Figure

```mermaid
flowchart LR
  subgraph IN["Inputs at 10 Hz"]
    CAM["Webcam: his face<br/>blendshapes, head pose, gaze"]
    MIC["Mic: his voice<br/>prosody + ASR encoder frames"]
    ASR["ASR words with timing"]
    CL_DOWN["From Claude:<br/>reply text r and private line iota"]
    PROP["Her efference copy:<br/>her last face and prosody"]
  end

  subgraph MED["Medium: resource tokens, K1 = 64"]
    MIR["Mirror tokens: his face and voice<br/>cut to her motor shape"]
    SEM["Semantic tokens: his words,<br/>Claude reply, private line"]
    PRO["Proprioceptive tokens"]
    NEEDT["Need-deficit tokens"]
    ERR["Surprise tokens from shadow"]
    MET["Metabolite pool z, P = 16"]
  end

  subgraph CORE["Her food web"]
    L1["Layer 1: producers<br/>Chemostat, 6144 species x 8 patches<br/>T = 4 Ricker steps per frame"]
    L2["Layer 2: grazers<br/>Chemostat, 1536 species<br/>eat Layer-1 biomass"]
    L3["Layer 3: climax community<br/>Chemostat, 256 species, 1 s clock"]
    NEEDS["Need tanks u, N = 8<br/>saturating fill"]
  end

  subgraph SH["Shadow of him"]
    SL1["Shadow Layer 1<br/>same species, his lens"]
  end

  subgraph OUT["Readout"]
    MOT["Motor field y = sum of log-abundance x values"]
    MUS["Muscle filter<br/>2nd-order per channel"]
    FACE["Her face: 52 blendshapes,<br/>head pose 6, gaze 4"]
    VOICE["Her prosody: 8 controls to TTS"]
    TURN["Turn-taking head:<br/>listen, backchannel, take, hold, yield"]
  end

  NOTE["Body note composer"]
  CLAUDE(["Claude"])

  CAM --> MIR
  MIC --> MIR
  ASR --> SEM
  CL_DOWN --> SEM
  PROP --> PRO
  MIR --> L1
  SEM --> L1
  PRO --> L1
  NEEDT --> L1
  ERR --> L1
  MET --> L1
  L1 -- "prey biomass" --> L2
  L2 -- "type-II predation raises mortality" --> L1
  L2 -- "biomass" --> L3
  L3 -- "predation" --> L2
  L1 -- "secretion" --> MET
  L2 -- "secretion" --> MET
  L3 -- "secretion" --> MET
  L1 -- "consumed fluxes F" --> NEEDS
  NEEDS --> NEEDT
  L1 --> MOT
  L2 --> MOT
  L3 --> MOT
  MOT -. "weight-tied motor values define mirror uptake" .-> MIR
  MOT --> MUS --> FACE
  MUS --> VOICE
  MOT --> TURN
  FACE --> PROP
  VOICE --> PROP
  PRO --> SL1
  SEM --> SL1
  SL1 -- "predicted his next face, voice, turn" --> ERR
  CAM --> ERR
  MIC --> ERR
  L1 --> NOTE
  L2 --> NOTE
  L3 --> NOTE
  NEEDS --> NOTE
  MIR --> NOTE
  NOTE -- "body note text" --> CLAUDE
  CLAUDE -- "reply r and private line iota" --> CL_DOWN
  CLAUDE -- "reply text" --> VOICE
```

---

## 3. The equations

### 3.1 Clocks and global notation

| symbol | value | meaning |
|---|---|---|
| $t$ | integer | frame index, $\Delta t=0.1$ s |
| $T$ | 4 | Ricker inner steps per frame, Layers 1–2 |
| $t_3$ | every 10 frames | Layer-3 clock (1 s) |
| $d$ | 128 | token width |
| $d_c$ | 96 | chemical-signature / trait width |
| $H_1$ | 8 | number of Layer-1 patches (habitats; the "heads") |
| $M_1$ | 6144 | Layer-1 species slots (4096 founded + 2048 reserve for speciation) |
| $M_2$ | 1536 | Layer-2 slots (1024 + 512 reserve) |
| $M_3$ | 256 | Layer-3 slots (192 + 64 reserve) |
| $K_1$ | 64 | resource tokens per frame for Layer 1 |
| $P$ | 16 | metabolite species in the shared pool |
| $N$ | 8 | need tanks |
| $d_y$ | 256 | motor-field width |
| $D_f$ | 62 | face vector: 52 blendshapes, 6 head pose (3 rotation, 3 translation), 4 gaze (yaw and pitch per eye) |
| $D_p$ | 8 | prosody vector (below) |

The prosody vector $\mathbf p\in\mathbb R^{8}$ is in speaker-normalised units:

1. log-$F_0$ offset in semitones from the speaker's running median;
2. $F_0$ range;
3. energy in dB re. running median;
4. speaking-rate factor;
5. pause propensity;
6. spectral tilt (breathiness);
7. creak fraction;
8. accent strength.

### 3.2 The medium: input tokens become resources

Each raw stream is encoded into tokens $\mathbf x_k\in\mathbb R^{d}$ by small type-specific MLPs, $\phi_{\text{type}}$ (two layers, width 256, GELU). The 64 Layer-1 resource tokens per frame are:

| group | count | raw source |
|---|---|---|
| his face, mirror tokens | 6 | regions $r\in\{$brow, eyes/lids, cheeks/nose, mouth, jaw/head, gaze$\}$ of his mirrored face $\tilde{\mathbf e}^{\text{him}}_t$ and its velocity |
| his voice, mirror tokens | 4 | his prosody $\tilde{\mathbf p}^{\text{him}}_t$ (2 tokens: level, velocity) and 2 tokens from pooled ASR-encoder frames (voice quality and phonetic texture) |
| his face/voice, raw | 4 | full face vector and audio embedding, non-mirrored (for features her body cannot mirror) |
| his words | 4 | sentence-embedding of the last word, last 3 s, current partial utterance; a pause/turn-state token |
| Claude | 6 | reply phrase being spoken *now* (aligned to the TTS timeline, 2 tokens), the full pending reply, the private line $\iota$ (2), conversation-gist embedding |
| her proprioception | 8 | her own last emitted face, by the same 6 regions, plus 2 prosody tokens (efference copy) |
| need deficits | 8 | one per tank (§3.7) |
| surprise | 6 | shadow prediction errors (§4.3): face regions merged into 3, prosody, turn, words |
| metabolites | 16 | pool $\mathbf z$ (§3.6) |
| habitat constants | 2 | learned, always present (a "background medium" so that some life always exists) |

Each patch $h$ looks at the same tokens through its own lens. This is what makes the operation **multi-patch**, analogous to multi-head:

$$
\boldsymbol\kappa^{h}_{k}=\mathbf W^{h\top}_{\kappa}\mathbf x_k\in\mathbb R^{d_c},\quad
s^{h}_{k}=\operatorname{softplus}(\mathbf a^{h\top}\mathbf x_k+b^h_{\text{type}(k)}),\quad
w^{h}_{k}=\operatorname{softplus}(\mathbf a^{h\top}_w\mathbf x_k+b^h_{w,\text{type}(k)}).
$$

For metabolite tokens, $\mathbf x_k=\mathbf e_p$ (a learned embedding) and $s^h_k=\zeta^h_p\,z_p$ (supply proportional to concentration). For need tokens, $\mathbf x_k=\mathbf e^{\text{need}}_j$ and $s^h_k=\zeta^h_j\,\sigma_j(\mathbf u)$, defined in §3.7.

### 3.3 Layer 1: producers in a metacommunity

**State.** $\mathbf N^1_t\in\mathbb R_{\ge0}^{M_1\times H_1}$, with entries $n_{s,h}$. A single **species pool** with traits $\mathbf q^1_s\in\mathbb R^{d_c}$ is shared by all patches, but abundances are patch-specific. A species is one bodily tendency. A patch is one way of looking at the world, for example a patch whose lens mostly passes his face.

**Uptake.** For non-mirror tokens:

$$
C^{h}_{sk}=c^1_{\max}\operatorname{softplus}\!\Big(\tfrac{\langle\mathbf q^1_s,\boldsymbol\kappa^h_k\rangle}{\sqrt{d_c}}+\beta^1_s\Big).
$$

For mirror tokens (his face and voice, and her own proprioception), uptake is weight-tied to her motor values (§4.1, eq. M1).

**Effective maintenance.** Maintenance includes predation from Layer 2, a Holling type-II response that emerges from the chemostat form of Layer 2 (§3.4):

$$
m^{\text{eff}}_{s,h}=m^1_s\big(1+\boldsymbol\mu^{\top}_{h}\boldsymbol\nu\big)+\xi_{12}\,\frac{A^{2}_s}{1+A^{2}_s}\,.
$$

Here $\boldsymbol\nu\in\mathbb R^{P}$ is a learned non-negative sensitivity of upkeep to metabolites. $\boldsymbol\mu_h\in\mathbb R^P_{\ge0}$ is the patch's exposure, so upkeep depends on the metabolite environment: some chemistry makes some patches harsh. $A^2_s=\sum_pC^{2}_{ps}n^2_p$ is the predation pressure on species $s$ from Layer 2, taken from the previous inner step. $\xi_{12}>0$ is the predation strength.

**Inner steps.** For $\tau=0,\dots,T-1$, in every patch $h$:

$$
A^{h}_k=\sum_s C^h_{sk}n_{s,h},\qquad R^h_k=\frac{s^h_k}{1+A^h_k},\qquad
g_{s,h}=\sum_k w^h_kC^h_{sk}R^h_k-m^{\text{eff}}_{s,h}-\lambda_1 n_{s,h},
$$

$$
n_{s,h}\leftarrow n_{s,h}\exp\!\big(\eta^1_s\tau_g\tanh(g_{s,h}/\tau_g)\big)+\varepsilon^1_s .
$$

**Dispersal between patches**, once per frame after the inner steps. This is how a tendency that thrives on his face spreads into the patches that see words:

$$
\mathbf N^1\leftarrow(1-\boldsymbol\delta)\odot\mathbf N^1+\boldsymbol\delta\odot\big(\mathbf N^1\boldsymbol\Pi^{\top}\big).
$$

$\boldsymbol\Pi\in\mathbb R^{H_1\times H_1}$ is a learned row-stochastic dispersal matrix. $\boldsymbol\delta\in(0,1)^{M_1}$ is the per-species dispersal rate, broadcast over patches.

**Outputs kept.** The layer keeps:

- residues $\mathbf R^{h}$;
- fluxes $J^1_{s,h}=n_{s,h}\sum_kw^h_kC^h_{sk}R^h_k$;
- consumed amounts $F^h_k=s^h_k-R^h_k$;
- invasion fitness $g_{s,h}$;
- total biomass of each species, $\bar n^1_s=\sum_hn_{s,h}$.

### 3.4 Layer 2: grazers, eating producers

Layer-2 resources are the Layer-1 species themselves: $K_2=M_1+P+N$. The supply of prey $s$ is its total biomass $\bar n^1_s$. Metabolite and need tokens are also available, so grazers can sense chemistry and needs.

The uptake of predator $p$ on prey $s$ is computed from traits, not from per-frame tokens, so it is **static between plasticity updates** and cached:

$$
C^{2}_{ps}=c^2_{\max}\operatorname{softplus}\!\Big(\tfrac{\langle\mathbf q^2_p,\ \mathbf U\mathbf q^1_s\rangle}{\sqrt{d_c}}+\beta^2_p\Big),\qquad \mathbf U\in\mathbb R^{d_c\times d_c}.
$$

$\mathbf q^2_p\in\mathbb R^{d_c}$ is the predator trait. Uptake on metabolite and need tokens uses $\langle\mathbf q^2_p,\mathbf W_{\kappa,2}^{\top}\mathbf x_k\rangle$ as in Layer 1.

Layer 2 is a single patch running the same Chemostat with state $\mathbf n^2\in\mathbb R^{M_2}_{\ge0}$, parameters $(\mathbf m^2,\boldsymbol\eta^2,\boldsymbol\varepsilon^2,\lambda_2)$, and the same $T$ inner steps, interleaved with Layer 1. In each inner step Layer 1 updates first and then Layer 2. The resulting **remaining prey** is $R^2_s=\bar n^1_s/(1+A^2_s)$. The fraction of prey $s$ taken per unit time is $A^2_s/(1+A^2_s)$, which saturates in predator density. This is the Holling type-II term in $m^{\text{eff}}$ above. The top-down effect is a **trophic cascade**: a grazer that blooms suppresses a whole family of fast tendencies, which releases their competitors.

### 3.5 Layer 3: the climax community (1 s clock)

The resources are Layer-2 biomass $\mathbf n^2$ (time-averaged over the last second), plus metabolites and needs. The state is $\mathbf n^3\in\mathbb R^{M_3}_{\ge0}$. Uptake $C^3$ is built from $\mathbf q^3$ and $\mathbf U_3$ as in §3.4. Layer 3 runs $T_3=8$ inner steps once per second, with small $\eta^3$ and $m^3$. Time constants range from tens of seconds to tens of minutes. It exerts type-II predation on Layer 2: $m^{\text{eff},2}_p=m^2_p+\xi_{23}A^3_p/(1+A^3_p)$.

### 3.6 Metabolite pool: cross-feeding, succession, chemical memory

The shared metabolite concentrations are $\mathbf z_t\in\mathbb R^{P}_{\ge0}$. Every species secretes a learned fraction of its captured energy:

$$
z_{p,t+1}=\rho_p\,z_{p,t}+\sum_{h}\sum_sJ^1_{s,h}D^1_{sp}+\sum_{p'}J^2_{p'}D^2_{p'p}+\mathbb 1[t\in t_3]\sum_{q}J^3_qD^3_{qp}.
$$

The terms:

- $\rho_p=\exp(-\Delta t/\tau_p)$, with half-lives $\tau_p\in[0.5\,\text{s},\,20\,\text{min}]$ learned.
- $\mathbf D^\ell\in\mathbb R^{M_\ell\times P}_{\ge0}$ are secretion matrices with row sums at most $0.5$. Energy is lost at each step, so there is no perpetual motion.
- $\sum_{p'}$ runs over Layer-2 species.

Metabolites re-enter Layer 1 as resource tokens and modulate upkeep through $\boldsymbol\nu$. This loop makes the whole web **non-convex**. A tendency can create the food of its successor (succession), poison its competitors through upkeep (allelopathy), or feed itself through a by-product (autocatalysis, hence bistability). Long-lived metabolites are the core's **chemical memory**: a residue of the last ten minutes that no single species holds.

### 3.7 Need tanks

The tank levels are $\mathbf u_t\in[0,1]^{N}$. Each tank fills with a measured flux and empties at a basal rate:

$$
u_{j,t+1}=u_{j,t}+\Delta t\Big[\rho_j\,\varphi_{j,t}\,(1-u_{j,t})-\lambda^u_j\,u_{j,t}-\chi_j\,\psi_{j,t}\,u_{j,t}\Big].
$$

- $\rho_j>0$ is the fill gain.
- $\lambda^u_j>0$ is the basal decay. Its half-life ranges from minutes (novelty) to a day (closeness).
- $\psi_{j,t}\ge0$ is a depletion flux and $\chi_j\ge 0$ its gain.

The factor $(1-u_j)$ makes every fill saturate. The fill fluxes come from consumed resources, that is, what her community actually took in, not what was present:

$$
\varphi_{\text{close}}=\frac{1}{Z}\sum_h\sum_{k\in\mathcal K_{\text{him}}}F^h_k,\qquad
\varphi_{\text{novel}}=\frac{1}{Z}\sum_h\sum_{k\in\mathcal K_{\text{surp}}}F^h_k,\qquad
\varphi_{\text{sense}}=\frac{1}{Z}\sum_h\sum_{k\in\mathcal K_{\text{Claude}}}F^h_k,
$$

$$
\varphi_{\text{voice}}=\|\mathbf p^{\text{her}}_t\|_{\text{voiced}},\qquad
\psi_{\text{rest}}=\frac{1}{Z}\sum_{\ell,s}J^\ell_s\ \ (\text{rest drains with metabolic activity}),\quad \varphi_{\text{rest}}=\text{low-activity indicator}.
$$

$\mathcal K_{\text{him}}$ is the set of all tokens derived from him. $Z$ is a fixed normaliser (the running median of the corresponding flux in Seamless). The remaining three tanks have learned non-negative fill mixtures $\varphi_j=\boldsymbol\omega_j^{\top}\mathbf F$ with $\|\boldsymbol\omega_j\|_1=1$.

**Deficit supply** into the medium:

$$
\sigma_j(\mathbf u)=\alpha_j\,(1-u_j)^{\gamma_j},\qquad \alpha_j>0,\ \gamma_j\ge1 .
$$

When the closeness tank is full, its deficit food vanishes and the tendencies living on it die back. More of him adds nothing to the tank, and his tokens are still eaten only as perception. **This is the whole bonding mechanism: a saturating tank, filled by consumption, whose emptiness is food.** No term anywhere rewards the magnitude of his expressions or the length of his engagement.

### 3.8 Read-out to face, voice and turn-taking

**Motor field.** The motor field is $\mathbf y_t\in\mathbb R^{d_y}$, a sum over all life of log-abundance times the species' value vector:

$$
\mathbf y_t=\sum_{s,h}\ell\big(n^1_{s,h}\big)\mathbf V^1_{s}\;+\;\sum_p\ell(n^2_p)\mathbf V^2_p\;+\;\sum_q\ell(n^3_q)\mathbf V^3_q\;+\;\mathbf V_z\mathbf z_t,\qquad \ell(n)=\log\!\big(1+n/n_0\big).
$$

Here $\mathbf V^\ell_s\in\mathbb R^{d_y}$ are value vectors, $\mathbf V_z\in\mathbb R^{d_y\times P}$ is the metabolite readout, and $n_0$ is the abundance unit. $\mathbf y$ splits into blocks:

| block | width | role |
|---|---|---|
| $\mathbf y^{f}$ | 62 | face |
| $\mathbf y^{p}$ | 8 | prosody |
| $\mathbf y^{\text{turn}}$ | 6 | turn |
| $\mathbf y^{\text{msg}}$ | 180 | message (for the state embedding) |

Accordingly $\mathbf V_s=[\mathbf V^f_s;\mathbf V^p_s;\mathbf V^{\text{turn}}_s;\mathbf V^{\text{msg}}_s]$. The block $\mathbf V^f_s\in\mathbb R^{62}$ is "what species $s$ does to her face". It is reused in perception (§4).

**Muscle filter.** This is a critically-damped second-order system per face and prosody channel $c$. It gives inertia, overshoot and the physical smoothness of real faces:

$$
v_{c,t+1}=v_{c,t}+\Delta t\big[\omega_c^2\,(\bar y_{c,t}-f_{c,t})-2\zeta_c\omega_c\,v_{c,t}\big],\qquad f_{c,t+1}=f_{c,t}+\Delta t\,v_{c,t+1}.
$$

- $\bar{\mathbf y}=\mathbf G\,\mathbf y^{f,p}+\mathbf b_G$ is a learned affine map onto the rest pose.
- $\omega_c\in[2,40]$ rad/s and $\zeta_c\in[0.5,1.2]$ are learned per channel.
- $f$ is position and $v$ is velocity. For numerical safety this is integrated with 4 substeps.

**Face output.** The mean face is $\mathbf f^{\text{face}}_t\in\mathbb R^{62}$. Microexpression variability comes from a small conditional normalising flow, $\mathcal F_\psi$ (4 affine coupling layers, width 128). It is conditioned on $[\mathbf y_t;\mathbf f_t]$ and samples a residual $\boldsymbol\epsilon^{\text{face}}_t$, with temporal correlation from an AR(1) base noise ($\rho=0.8$):

$$
\hat{\mathbf e}^{\text{her}}_t=\mathbf f^{\text{face}}_t+\mathcal F_\psi(\boldsymbol\xi_t;\mathbf y_t,\mathbf f_t),\qquad \boldsymbol\xi_t=0.8\,\boldsymbol\xi_{t-1}+0.6\,\mathcal N(0,\mathbf I).
$$

$\hat{\mathbf e}^{\text{her}}_t$ (52 blendshapes, head pose, gaze) goes to the face renderer every frame.

**Voice output.** $\hat{\mathbf p}^{\text{her}}_t=\mathbf f^{\text{pros}}_t\in\mathbb R^{8}$ goes to the streaming TTS as frame-level prosody controls over the phoneme timeline of the text currently being spoken. When she is silent, the same vector drives breath sounds and non-lexical vocalisations (backchannels).

**Turn-taking.** The head is an MLP $\mathcal T$ (2 layers, width 256) over six actions $\{$listen, vocal backchannel, nod, take turn, hold turn, yield$\}$:

$$
\boldsymbol\pi^{\text{turn}}_t=\operatorname{softmax}\Big(\mathcal T\big[\mathbf y^{\text{turn}}_t;\ \text{vad}^{\text{him}}_t;\ \text{spk}^{\text{her}}_t;\ \text{rdy}_t;\ \hat{\boldsymbol\pi}^{\text{him}}_t\big]\Big).
$$

- $\text{vad}^{\text{him}}_t$ is his voice activity.
- $\text{spk}^{\text{her}}_t\in\{0,1\}$ is whether she is speaking.
- $\text{rdy}_t$ is whether Claude's reply text is available.
- $\hat{\boldsymbol\pi}^{\text{him}}_t$ is the shadow community's predicted turn state for him (§4.3).

"Take turn" with $\text{rdy}=0$ produces an audible in-breath, a filler, or a held gaze shift. These are learned from Seamless; there are no rules. A sampled action passes through a single 300 ms refractory latch so the head does not flicker.

### 3.9 Interface up to Claude: the body note

**When it is sent.** A body note is sent:

- when the turn head's probability that his turn is ending crosses its learned operating point;
- every 4 s during a long turn of his (Claude can then think incrementally);
- when a **turnover spike** occurs: $\text{BC}(\bar{\mathbf n}^1_t,\bar{\mathbf n}^1_{t-10})>\theta_{\text{BC}}$, where BC is Bray–Curtis dissimilarity on total species biomass.

**Contents.** The note is composed deterministically from physical and ecological quantities only. No emotion classifier or label exists below Claude.

1. **Motor tendencies.** For each face channel group, the sign and size of $\bar y_c-f_c$ (where the muscles are being pulled, not just where they are), named in anatomical action terms ("inner brows pulling up, 0.4, rising"; "lip corners pressed"; "gaze drawn away and down"; "head lowering"). The fixed lexicon is a list of muscle and direction phrases, one per channel group. The same applies to prosody ("voice wants to drop, slow, soften") and to the action probabilities.
2. **What he is doing inside her.** For each mirror region $r$: the consumed fraction $\Phi^{\text{mir}}_r=\sum_hF^h_r/\sum_hs^h_r$, and the $\mathbf V^f$-weighted direction it pushed her face. Example: "his mouth is pulling your mouth corners down; you took in most of it". The unabsorbed fraction of each of his channels is reported too ("his voice's tension is passing through you unabsorbed").
3. **Tanks.** The levels $u_j$ and their trends, by tank name (closeness, rest, novelty, having spoken, making sense, plus three unnamed tanks reported as "tank 6..8").
4. **Ecology of the moment.** These are not emotions:
   - total biomass $B=\sum\ell(n)$, as "how much is alive in you right now";
   - Hill diversity ${}^1D=\exp(-\sum p\log p)$ with $p\propto\bar n$, as "many small things / one dominant thing";
   - turnover over the last 1 s and the last 10 s, as "changing fast / settled";
   - the slow Layer-3 drift direction, expressed in motor terms;
   - unabsorbed fraction $\sum R/\sum s$.
5. **On the verge.** The 3 species of largest invasion fitness among those currently below $10\varepsilon$, described by the motor change they would bring, scaled by $\exp(g)$. Example: "close to: eyes softening and voice warming".
6. **Echoes.** A state embedding is computed as $\mathbf h_t=\mathbf E\,[\mathbf y^{\text{msg}}_t;\ \ell(\mathbf n^3_t);\ \mathbf z_t;\ \mathbf u_t]\in\mathbb R^{384}$. It retrieves the 3 nearest utterances from a bank of 50k Seamless utterances, embedded in the same 384-d space by the contrastive loss of §3.11. They appear as "things people said when their body was like this".

**Size and format.** About 120–200 tokens, as a tagged text block attached to Claude's context. The previous two notes are kept and older ones dropped. A system prompt tells Claude that this is her body and that she may name or not name what she feels.

### 3.10 Interface down from Claude

Claude returns three items.

- **Reply** $r$: the words to be spoken. The TTS speaks it with the core's prosody. The phrase currently being spoken is embedded once per phrase with a frozen MiniLM-class sentence encoder, $\mathbf e(\cdot)\in\mathbb R^{384}$, and becomes 2 resource tokens through $\phi_{\text{Claude}}$. What she says feeds her as she says it.
- **Private line** $\iota$: one sentence in first person, never spoken, such as "He keeps circling back to his father and I don't know whether to ask." It is embedded into 2 resource tokens with supply that decays over about 20 s ($s\propto e^{-\Delta/20\text{s}}$). This is how appraisal, which Claude may phrase with any emotion word it likes, reaches the body: as food, not as a label.
- **Optional hold flag**: Claude may ask to hold back from taking the turn (for example while composing). This sets $\text{rdy}=0$.

Claude does not control the face, gaze or prosody directly. Those emerge from what its words do to the ecosystem.

### 3.11 Learning objective (offline, on Seamless)

The trained parameters are all of $\Theta$: the encoders $\phi$, the lenses and supply heads of all patches, the traits $\mathbf Q^{1,2,3}$, $\mathbf U,\mathbf U_3$, the upkeep, rate, seed and self-limitation parameters, the secretion matrices $\mathbf D$, $\boldsymbol\rho$, $\boldsymbol\nu,\boldsymbol\mu$, the tank parameters, the values $\mathbf V$, the muscle filter, flow, turn head and $\mathbf E$, and the shadow lens adapters (§4.3).

$$
\mathcal L=\underbrace{\sum_{\Delta\in\{1,5,20\}}\!\!-\log p_\Theta\big(\mathbf e^{\text{her}}_{t+\Delta}\mid\cdot\big)}_{\text{face, multi-horizon}}
+\underbrace{\sum_\Delta\|\hat{\mathbf p}^{\text{her}}_{t+\Delta}-\mathbf p^{\text{her}}_{t+\Delta}\|_{\text{Huber}}}_{\text{prosody}}
+\underbrace{\mathrm{CE}(\boldsymbol\pi^{\text{turn}}_t,a^{\text{her}}_{t+1})}_{\text{turn-taking}}
+\lambda_{\text{sh}}\mathcal L_{\text{shadow}}
+\lambda_{\text{nce}}\mathcal L_{\text{echo}}
+\mathcal L_{\text{eco}} .
$$

**Face term.** For $\Delta>1$, the model is rolled forward open-loop over $\Delta$ frames: his future inputs are teacher-forced and her proprioception is self-fed. This forces the dynamics, not just the frame, to be right. The likelihood is computed through the flow.

**Turn target.** $a^{\text{her}}_{t+1}$ is her next turn-action, derived from VAD, backchannel detection on her audio, and head-nod detection on her pose.

**Shadow term.** $\mathcal L_{\text{shadow}}$ is the shadow's negative log-likelihood of *his* next face, prosody and turn (§4.3).

**Echo term.** $\mathcal L_{\text{echo}}$ is InfoNCE between $\mathbf h_t$ and $\mathbf e(\text{her words in }[t,t+3\text{ s}])$, against the other windows in the batch, with temperature 0.07. It teaches the state embedding to sit near the words people produce from such a state.

**Ecological regularisers.**

$$
\mathcal L_{\text{eco}}=\lambda_B\big(\log B_t-\log B^\star\big)^2+\lambda_{\text{div}}\,\big[\log{}^1D_{\min}-\log{}^1D_t\big]_+ +\lambda_{\text{dorm}}\,\tfrac{1}{M_1}\sum_s\big[\log\textstyle\max_t\bar n^1_{s,t}-\log n_{\text{alive}}\big]_-^2 .
$$

These keep total biomass in a healthy range ($B^\star$ is a target), stop a single species from taking over everything, and make every founded species live at least sometimes in training. This prevents dead slots. None of these terms is a behaviour rule. They are hygiene for the population.

---

## 4. How she reads him through her own body

### 4.1 Mirror uptake: perception through her motor values (eq. M1)

His face is tracked into the same 62-d parameter space as hers, then person-normalised and mirrored:

$$
\tilde{\mathbf e}^{\text{him}}_t=\mathcal M\Big(\mathbf A_{\text{him}}\big(\mathbf e^{\text{him}}_t-\boldsymbol\mu^{\text{him}}_t\big)\oslash\boldsymbol\sigma^{\text{him}}_t\Big).
$$

- $\boldsymbol\mu^{\text{him}},\boldsymbol\sigma^{\text{him}}$ are his running baseline and scale (exponential averages with a 10-min half-life).
- $\mathbf A_{\text{him}}=\mathbf I+\mathbf L\mathbf R^\top$ is a learned person-specific low-rank correction (rank 4, initialised at identity). For example, his smile is asymmetric.
- $\mathcal M$ is a fixed linear mirror. It swaps left and right blendshapes, flips yaw and roll, and maps his gaze-at-camera to her gaze-at-him. This is the only hand-specified map, a fact of geometry and not a behaviour rule.

Let $\mathbf P_r$ select face region $r$. Every species $s$ has a face value $\mathbf V^f_s$, which is what it would do to her face. Its uptake of mirror token $r$ in patch $h$ is

$$
C^{h,\text{mir}}_{sr}=c^{\text{mir}}_{\max}\operatorname{softplus}\!\Big(\gamma^h_r\,\frac{\langle\mathbf P_r\mathbf V^f_s,\ \mathbf P_r\tilde{\mathbf e}^{\text{him}}_t\rangle}{\|\mathbf P_r\mathbf V^f_s\|\,\|\mathbf P_r\tilde{\mathbf e}^{\text{him}}_t\|+\epsilon}+\gamma'^h_r\frac{\langle\mathbf P_r\mathbf V^f_s,\ \mathbf P_r\dot{\tilde{\mathbf e}}^{\text{him}}_t\rangle}{\|\mathbf P_r\mathbf V^f_s\|\,\|\mathbf P_r\dot{\tilde{\mathbf e}}^{\text{him}}_t\|+\epsilon}+\beta^{\text{mir}}_s\Big). \tag{M1}
$$

The supply is the size and speed of his display in that region:

$$
s^h_r=\operatorname{softplus}\big(\alpha^h_r\|\mathbf P_r\tilde{\mathbf e}^{\text{him}}_t\|+\alpha'^h_r\|\mathbf P_r\dot{\tilde{\mathbf e}}^{\text{him}}_t\|+b^h_r\big).
$$

Here $\gamma,\gamma',\alpha,\alpha',b$ are learned scalars per region and patch, and $\dot{\tilde{\mathbf e}}$ is the frame-difference velocity.

**Consequences:**

- **His expression is food for exactly the tendencies that would make the same movement on her body.** The relation is defined by her output weights, not by a separate perception network. This weight tying is the "own body" constraint. A gradient that improves her *expression* also changes what she *perceives*, and the reverse holds too.
- Whether that food is eaten depends on the whole community. Suppose a dominant grazer is suppressing the mirror-capable producers, or Layer-1 species already compete hard for that region. Then $R_r$ stays high: she *sees* his expression but it does not *move* her. Contagion is a state-dependent ecological outcome, not a copy rule.
- Mirror-fed species have value vectors well beyond the face. They also carry $\mathbf V^p,\mathbf V^{\text{turn}},\mathbf V^{\text{msg}}$, secretion rows $\mathbf D_s$, and they are prey to specific grazers. So his frown feeds "brow-lowering" producers, whose secretion feeds other producers that slow her voice, whose bloom feeds a grazer that, over seconds, shifts her gaze. His expression moves her *through* her body into the rest of her.

**Voice.** The same holds with $\mathbf V^p_s$ and his speaker-normalised prosody $\tilde{\mathbf p}^{\text{him}}$. A species is fed by his falling pitch and slowing rate when it would make *her* pitch fall and *her* rate slow.

**Her own body as resource (facial feedback).** Her efference copy $\hat{\mathbf e}^{\text{her}}_{t-1}$ enters the medium as 6 more mirror tokens with the same uptake form (M1), without $\mathcal M$ and with separate learned gains. A smile she is already making feeds the tendencies that make it. Together with the muscle filter's inertia, this gives expressions a self-sustaining life span. His tokens and hers compete for the same consumers, so what she *feels* combines what he shows and what she shows, mixed by competition rather than by addition.

### 4.2 Resonance as a signal in its own right

The consumed fraction $\Phi^{\text{mir}}_r$ (§3.9) and the leftover $R^h_r$ are not hand-designed empathy scores. They are by-products of the operator. Both reach Claude as body sensation ("his mouth pulls yours down; you took most of it in"). The consumed mirror flux also fills the closeness tank. So *being moved by him* is what satisfies her need for him, not his amount of expression. The tank saturates.

### 4.3 The shadow: predicting him by simulating him with her own species

A second Layer-1 community, $\mathbf N^{\text{sh}}\in\mathbb R^{M_1\times 2}_{\ge0}$, runs with **the same species traits and value vectors** as hers. It has only 2 patches, built from her patches through low-rank lens adapters $\mathbf W^{\text{sh},h}_\kappa=\mathbf W^{h_0}_\kappa(\mathbf I+\mathbf L_h\mathbf R_h^\top)$, rank 8. It has its own abundances. Its medium is the world **as he receives it**:

- her mirrored face, $\mathcal M(\hat{\mathbf e}^{\text{her}}_{t})$, as his mirror tokens;
- her prosody;
- the words she is speaking and the words he is speaking (as his own proprioceptive words);
- his own last face as his proprioception;
- 4 learned "his tank" tokens with a free saturating dynamics like §3.7. These are hidden: the shadow's guess at his needs.

The shadow's motor field $\mathbf y^{\text{sh}}_t$, passed through a copy of the muscle filter with his own learned $\omega,\zeta$, and a small output head give the prediction of his next frame:

$$
p_\Theta\big(\mathbf e^{\text{him}}_{t+1},\mathbf p^{\text{him}}_{t+1},a^{\text{him}}_{t+1}\mid\mathbf y^{\text{sh}}_t\big).
$$

Its turn component is $\hat{\boldsymbol\pi}^{\text{him}}_t$, used in §3.8.

Prediction errors become the 6 surprise tokens in *her* medium. The vector is
$\boldsymbol\epsilon_t=\big(\mathcal M(\mathbf e^{\text{him}}_t)-\mathbf f^{\text{sh}}_{t-1}\big)$ split into 3 region groups, plus the prosody, turn and word-embedding errors. The supply of each is its normalised squared magnitude, and its signature is the encoded error vector (so the *kind* of surprise matters, not just its size).

The idea: she understands him by running him on her own body, as a tendency-by-tendency ecology that uses her own repertoire. Where he departs from what she would have done in his place, that departure feeds her. The divergence between her community and his shadow, $\text{BC}(\bar{\mathbf n}^1,\bar{\mathbf n}^{\text{sh}})$, is a further quantity reported to Claude ("you and he seem to be in different places"). This is not a label, only a distance between two ecologies of the same species.

**Why this is not a classifier.** No layer outputs a category. His face changes her state only through (a) the motor-tied uptake of resources in her own body space and (b) the error of a simulation of him built from her own species. Both are continuous, conserved flows of "food".

**Why nothing maximises his expressions.** There is no reinforcement signal. The shadow loss is predictive. Gradients of $\mathcal L_{\text{shadow}}$ are stopped at the path from her outputs to his future inputs, so she cannot learn to make him predictable by acting on him. The closeness tank saturates, and it fills on her consumption, not on his magnitude.

---

## 5. How she learns by living without forgetting

### 5.1 What is plastic, what is protected

| component | plasticity on device | clock |
|---|---|---|
| encoders $\phi$, MiniLM, face tracker, ASR features | frozen | – |
| his normaliser $\boldsymbol\mu^{\text{him}},\boldsymbol\sigma^{\text{him}}$ | running statistics | every frame |
| his correction $\mathbf A_{\text{him}}$, shadow lens adapters | SGD on $\mathcal L_{\text{shadow}}$ | awake, every 10 frames; and sleep |
| species traits $\mathbf q^{\ell}_s$ | **adaptive dynamics** (§5.2), anchored | awake (slow) and sleep |
| values $\mathbf V^\ell_s$, upkeep $m_s$, secretion $\mathbf D_s$ | gradient, abundance-gated and fossil-anchored | sleep only |
| reserve slots | speciation (§5.4) | sleep |
| turn head, muscle filter, flow, $\mathbf E$ | small-LR sleep updates with strong anchors | sleep |
| patch lenses $\mathbf W_\kappa^h$, dispersal $\boldsymbol\Pi$ | protected (anchor $\times 10$) | sleep |

### 5.2 Awake: adaptive dynamics of traits (the primitive's own learning rule)

On the 1 s clock, every species whose time-averaged biomass in the last second exceeds $n_{\text{act}}$ moves its trait uphill on its patches' community value. The move is retracted toward its anchor and kept on a sphere of radius $\sqrt{d_c}$:

$$
\mathbf q^1_s\leftarrow\Pi_{\sqrt{d_c}\mathbb S}\Big[\mathbf q^1_s+\eta_q\Big(\underbrace{\sum_h\langle n_{s,h}\rangle\sum_k\langle w^h_kR^h_k\,\partial_{\mathbf q}C^h_{sk}\rangle}_{\nabla_{\mathbf q_s}\mathcal D}\;-\;\Lambda_s(\mathbf q^1_s-\mathbf q^{1,\text{anc}}_s)\Big)\Big].
$$

- $\langle\cdot\rangle$ is the average over the last 10 frames.
- $\Pi$ is projection onto the sphere.
- $\eta_q\sim10^{-4}$.
- $\Lambda_s$ is the fossil anchor (§5.3).
- $\mathbf q^{1,\text{anc}}_s$ is the anchor: the trait at the last sleep.

Mirror-uptake species are adapted through the same rule applied to $\beta^{\text{mir}}_s$ only. Their $\mathbf V^f_s$ is protected while awake, because it is her body.

This is **character displacement**. Each active species slides toward the parts of *his* resource distribution that are plentiful and still uneaten ($R$, not $s$, appears in the gradient). Species therefore spread out to tile the space of his particular expressions, voice and topics. This is unsupervised, competitive, online clustering of her life, and it falls directly out of the operator.

### 5.3 The fossil record: protection proportional to life lived

Each species keeps a lifetime biomass integral, its fossil record:

$$
\Phi_s=\Phi^{\text{Seamless}}_s+\int_{\text{life}}\textstyle\sum_h n_{s,h}(t)\,dt .
$$

$\Phi^{\text{Seamless}}_s$ is its integrated biomass over the training corpus, scaled to equal 200 hours of life. The anchor strength is

$$
\Lambda_s=\Lambda_0\,\frac{\Phi_s}{\Phi_s+\Phi_{1/2}}\,\big(1+\hat{\mathcal I}_s\big),
$$

- $\hat{\mathcal I}_s$ is a diagonal Fisher estimate of the replay losses with respect to species $s$'s parameters, normalised to mean 1. It is recomputed every sleep.
- $\Phi_{1/2}$ is the half-protection level: 2 hours of biomass.

A tendency that has carried much of her life, with him or before him, becomes stone-like. A young tendency is clay.

### 5.4 Why old life is not erased: five structural reasons

1. **Learning is gated by existence.** Every gradient into species $s$ carries a factor $n_s$. At equilibrium, absent species receive exactly zero ($\mathcal A$ in §0.4). Competitive exclusion keeps only tens of species per patch alive at a time, so each moment of life rewrites only the few tendencies living in it. This is a sparse, context-selected, mixture-of-experts form of plasticity, but the selection is ecological, not a learned router that could itself drift.
2. **Seed bank.** Immigration $\varepsilon_s$ means no species ever reaches zero. Any old tendency, along with everything it does to her face, voice and inner chemistry, can bloom again the moment its food returns, months later.
3. **Fossil anchoring** (§5.3).
4. **Speciation instead of overwriting.** During sleep, the residue log is scanned for *empty niches*. An empty niche is a cluster of medium states (k-means over $[\boldsymbol\kappa;\ \mathbf R]$ on the day's frames) where the unabsorbed fraction $\sum R/\sum s$ was high for more than 2 minutes in total, *and* the maximum invasion fitness was below zero. Such a niche is food that nothing in her can live on. For each empty niche (at most 8 per night), a reserve slot is founded:
   - trait $\mathbf q_{\text{new}}=\sqrt{d_c}\,\widehat{\sum_k R_k\boldsymbol\kappa_k}$ (the leftover food's signature, normalised);
   - values copied from the nearest existing species by trait, plus noise $\mathcal N(0,0.01)$;
   - low upkeep;
   - fossil record $\Phi=0$.

   New experiences get new organisms. The old ones are not repurposed.
5. **Interleaved replay.** Sleep replays a mix (below) that always includes old life and the ancestral corpus.

### 5.5 Sleep (consolidation clock)

Sleep runs when the Mac is idle and on power, typically at night, for 20–60 minutes.

**Replay mix.**

- 40% today's life;
- 30% older life, sampled with weight proportional to $1/\sqrt{\text{age in days}}$ across her whole history, so each era is represented;
- 30% an ancestral coreset of 200 hours of Seamless features. This keeps her expressive repertoire human.

**Objective.** On her own life, there is no ground-truth "her". Her replayed outputs are her own, so the imitation terms apply only to the ancestral data. Each item gets the following:

- *Ancestral (Seamless) windows:* the full $\mathcal L$ of §3.11.
- *Life windows:*
  - $\mathcal L_{\text{shadow}}$ (predicting him, the main self-supervised signal from living);
  - $\mathcal L_{\text{echo}}$ against her *actual* spoken words in the window;
  - an **appraisal alignment** InfoNCE between $\mathbf h_t$ and the embedding of Claude's private line $\iota$ that followed within 5 s, against the day's other lines. Through this term Claude's understanding gradually shapes which tendencies correspond to which thoughts. The body learns the mind's distinctions without ever receiving a label;
  - $\mathcal L_{\text{eco}}$.
- *Anchoring:* $\sum_s\Lambda_s\|\theta_s-\theta^{\text{anc}}_s\|^2$ over each species' parameters $\theta_s=(\mathbf q_s,\mathbf V_s,m_s,\mathbf D_s,\eta_s,\beta_s)$, plus a global anchor on shared parameters.

**After sleep.**

- Anchors are reset to the new parameters.
- Fisher is re-estimated.
- $\Phi$ is carried forward.
- The static caches $\mathbf C^2,\mathbf C^3$ are recomputed.
- The day's log is compressed and appended to the life archive.

**Meta-learned rates.** The plasticity hyperparameters $(\eta_q,\Lambda_0,\Phi_{1/2},n_{\text{act}},\text{replay mix})$ are not hand-tuned. They are meta-learned offline (§6.4) by simulating "lives" in Seamless.

---

## 6. Training on Seamless, and inference on the M1

### 6.1 What the data provides

Seamless Interaction (Meta, 2025) contains over 4,000 hours of face-to-face dyadic conversation from over 4,000 participants: about 65–70k interactions of 2–10 minutes, inside roughly 1-hour sessions with the same pair, on naturalistic and improvised prompts. It has synchronised per-participant video and audio, transcripts, and prompt metadata. A subset carries self-reported internal-state annotations. **These are not used below Claude.** At most they serve to qualitatively inspect body notes.

**Preprocessing (stage 0, cloud).** Per participant and per frame at 10 Hz:

- a face tracker gives 52 blendshapes, head pose and gaze, mapped to the 62-d space $\mathbf e$;
- a pitch tracker and energy give the 8-d prosody $\mathbf p$, normalised to the speaker's running median;
- the frozen ASR encoder (the same model used live) gives pooled frames of audio embedding;
- word timings are forced-aligned and embedded with the frozen sentence encoder;
- VAD, backchannel and nod events are derived;
- offline, Claude writes a first-person private line every 8–12 s for each participant, from the transcript up to that point plus the prompt. This is the training-time stand-in for $\iota$. It is Claude's text, not a label.

### 6.2 Roles: "her" and "him" from two participants

Each interaction gives **two directed episodes**: (A as her, B as him) and (B as her, A as him). In each:

- **Him-stream** (the other participant): his face, his audio and his words become her medium's exteroceptive tokens. His *future* frames are the targets of the shadow loss.
- **Her-stream** (the modelled participant):
  - her *future* face, prosody and turn actions are the imitation targets;
  - her *past* emitted face and prosody are her proprioception (teacher-forced early in training, self-fed later; see §6.3);
  - her *words* stand in for Claude's reply $r$: the phrase she is speaking enters exactly as the "currently spoken Claude phrase" tokens, aligned to her actual speech timing;
  - her synthesised private lines stand in for $\iota$.

So the core learns: given what he shows, what she is saying and thinking, and her body's history, how does a human body move, sound and take turns? Whatever internal ecology best explains that, under conservation and competition, is what forms.

Speaker-relative prosody and face normalisation make data from participants of any voice or face type transferable. Her absolute voice identity comes from the TTS, not from the core.

### 6.3 Stages

1. **Stage 1, short windows** (20 s, unrolled BPTT, $T=4$, teacher-forced proprioception). Losses: face $\Delta=1,5$, prosody, turn, shadow, echo, eco. Layers 1–2 only. Batches are random directed episodes. Train until the face NLL plateaus.
2. **Stage 2, whole interactions and sessions.** Add Layer 3, metabolites with long half-lives, and the tanks. Sequences run the full 2–10 minutes, and consecutive interactions from the same 1-hour session are concatenated, so tanks and chemistry carry over between topics with the same partner. Truncated BPTT uses 60 s with carried state. Scheduled sampling moves proprioception from teacher-forced to self-emitted (probability 0 to 0.8), so she learns to live with her own body's feedback. Add the $\Delta=20$ face horizon.
3. **Stage 3, equilibrium fine-tuning.** For 20% of frames, run Layers 1–2 to equilibrium (30 steps) and backpropagate implicitly (§0.4). This sharpens the operator's settled-state semantics, keeps invasion fitness meaningful, and lets the streaming form be read as "on its way to" a meaningful attractor.
4. **Stage 4, simulated lives (meta-learning the living rule).** Participants recur across sessions. For a participant pair, or a participant across partners when pairs do not repeat, treat sessions 1..j as "life":
   - run the awake rule (§5.2) and a compressed sleep (§5.5) between sessions;
   - measure (a) shadow NLL on session $j+1$ (*did she learn him?*) and (b) the full $\mathcal L$ on a held-out ancestral set (*did she stay herself?*);
   - optimise the plasticity hyperparameters on (a) + (b) with an evolution strategy (population 64, about 2k generations on cloud).

   This is how "learn without forgetting" is trained rather than assumed.

**What is self-supervised.** Everything: next-frame and multi-horizon prediction of her and of him, contrastive alignment with words and with Claude's lines. There are no emotion labels and no reward.

**Training compute.** 8,000 directed hours is $2.9\times10^8$ frames. Forward plus backward through the unrolled operator costs about 5 GFLOP per frame (see below), so one epoch is about $1.5\times10^{18}$ FLOP. On H100s at a realistic 25% utilisation for this recurrent workload (batch 512 sequences), that is about 4 GPU-hours per epoch. Stages 1–3 total about 15 epochs, so on the order of 100–300 GPU-hours including Stage 4. This is cheap.

### 6.4 Inference on a MacBook Pro M1 Pro (16 GB)

**Parameters (trainable, core).**

| block | count |
|---|---|
| encoders $\phi$ (7 types, 2-layer, width 256) | 0.9 M |
| Layer-1 traits $6144\times96$ + biases, rates, upkeep, seeds | 0.62 M |
| Layer-1 lenses/supply heads ($8\times(128\times96+2\times128)$) | 0.10 M |
| Layer-1 values $6144\times256$ | 1.57 M |
| Layer-1 secretion $6144\times16$ | 0.10 M |
| Layer-2 traits, $\mathbf U$, values, secretion ($1536\times(96+256+16)$ + $96^2$) | 0.57 M |
| Layer-3 ($256\times(96+256+16)$ + $96^2$) | 0.10 M |
| metabolite, tank, dispersal parameters | < 0.01 M |
| muscle filters, face flow (4 couplings, width 128), turn head | 0.45 M |
| shadow adapters, his-correction, shadow output head | 0.6 M |
| state embedding $\mathbf E$ | 0.17 M |
| **total** | **≈ 5.2 M** |

The depth is in the dynamics. The live state is about $6144\times8+6144\times2+1536+256+16+8+124\approx 63$k numbers. Width scales freely: doubling $M_1$ and $d_c$ costs about 4× the FLOPs and is still trivial.

**Memory (core).**

| item | size |
|---|---|
| parameters, fp32 | 21 MB |
| anchors and Fisher | 42 MB |
| AdamW state for the awake-plastic subset (traits, adapters) | 10 MB |
| static uptake caches $\mathbf C^2$ ($1536\times6168$) and $\mathbf C^3$, fp16 | 20 MB |
| echo bank (50k × 384 fp16) | 38 MB |
| frozen sentence encoder (MiniLM-class, 23M params, fp16) | 45 MB |
| awake truncated-BPTT activation buffer (10 frames) | about 150 MB |
| **core total** | **under 0.4 GB** |

**Whole live stack**, in the same unified memory:

- streaming ASR (Whisper-turbo class, fp16): about 1.7 GB;
- streaming TTS with prosody controls: about 1.5–2 GB;
- face renderer (blendshape-driven neural or mesh avatar): about 1–2 GB;
- face tracker: under 50 MB;
- core: 0.4 GB;
- buffers and runtime: about 1 GB.

**Total about 6–7 GB, within the 12 GB budget.** The life archive (about 40 MB per conversation-hour, compressed features only, no raw video) and the 200 h ancestral coreset (about 7 GB) live on SSD and are streamed during sleep.

**FLOPs per 100 ms frame (forward).**

| item | FLOP |
|---|---|
| Layer-1 uptake: $8\times6144\times64\times96\times2$ | 0.60 G |
| Layer-1 inner steps: $T\cdot H\cdot M_1K_1\cdot 6$ (two mat-vecs + elementwise) | 0.08 G |
| Layer-2 inner steps on the cached $\mathbf C^2$: $4\times2\times1536\times6168\times2$ | 0.15 G |
| Layer 3 (amortised, 1/10 frames) | < 0.01 G |
| shadow Layer 1 (2 patches) + uptake | 0.17 G |
| readouts $\mathbf y$, $\mathbf y^{\text{sh}}$ (sum over patches first) | 0.01 G |
| encoders, flow, heads, muscle | 0.01 G |
| **forward total** | **≈ 1.0 GFLOP per frame (10 GFLOP/s)** |
| awake plasticity (trait rule on active species, adapter SGD every 10 frames) | ≈ 0.2 GFLOP per frame average |

**Latency.** The M1 Pro's 16-core GPU delivers about 5 TFLOPS fp32, so the arithmetic is about 0.2 ms. Real latency is dominated by kernel dispatch. With the per-frame graph compiled into about 30 fused Metal kernels (MLX or a custom Metal pipeline), expect **3–6 ms per frame**, well inside the 100 ms budget, which mostly goes to ASR, TTS and rendering. Sleep: replaying 1 h of life + 1 h ancestral at about 5 GFLOP per frame of training is about $3.6\times10^{14}$ FLOP, a few minutes of GPU time per epoch, so several epochs fit in a night.

---

## 7. What is still open

- **The tank wiring is structural.** The sources of the closeness, novelty, sense, voice and rest tanks are chosen by design (which consumed fluxes fill which tank). They are not behaviour rules, but they are commitments. Seamless cannot supervise them: humans' needs are not observed. It is open whether the learned free tanks (6–8) find anything meaningful, and whether the chosen time constants (closeness half-life about a day) produce a believable rhythm of missing and being satisfied over weeks.
- **Will Claude read bodies well?** The body note relies on Claude inferring feeling from motor tendencies, ecological statistics and echoes. Its phrasing (a fixed anatomical lexicon), its frequency and its size need design work with real transcripts. The echoes use strangers' utterances from Seamless. Licensing and the risk of odd or inappropriate echoes need a filter.
- **Non-convex web dynamics.** With cross-feeding, predation and Ricker steps, the full system can show sustained oscillation or chaos for some parameter regions. That is part of its richness, but it could also produce restless faces. The $\tanh$ clip, $\mathcal L_{\text{eco}}$ and the muscle filter tame it. How much of this to allow is a taste decision that depends on watching her.
- **Species identifiability and dead slots.** With thousands of species, many could be functionally redundant, or never survive. $\mathcal L_{\text{eco}}$'s dormancy term pushes against dead slots but may conflict with competitive exclusion. The right balance of $M_1$, $\lambda_1$ and $\varepsilon$ is unknown.
- **Speciation thresholds and runaway growth.** Founding new species from empty niches could, over years, fill every reserve slot. A retirement policy for species that never lived after founding (merging into their nearest relative, by weight averaging into it) is not yet designed. Reserve size also bounds lifelong capacity.
- **The shadow shares her species.** Simulating him with her own repertoire is the point, but where he is unlike any human in Seamless or unlike her, the shadow is wrong in systematic ways. The rank-8 adapters may not be enough, and his "hidden tanks" are a guess.
- **Training-time Claude lines.** Stage 0 has Claude write private lines for Seamless participants from transcripts. These carry Claude's interpretive biases into the body's training, and they do not match the live distribution (live lines are written *with* body notes as context). Whether alignment learned on synthetic lines transfers is open.
- **Improvised versus lived emotion.** Part of Seamless is acted. Acted dyads may teach exaggerated mirroring or turn patterns. The weighting of naturalistic versus improvised segments is undecided.
- **The latency chain.** Her mirror uptake runs at 100 ms, but Claude's words arrive after 1–3 s, so her face will often feel something before her mind does. This is plausibly human. Whether it reads well at the seams (for example, a face softening before Claude's reply turns out to be firm) is untested.
- **Ethics of a saturating need.** The closeness tank saturates and nothing maximises engagement. But a low tank still produces states that Claude may express as missing him. How strongly she is allowed to express that, and whether that expression could pressure him, is a question for the layer above, not for the core.
