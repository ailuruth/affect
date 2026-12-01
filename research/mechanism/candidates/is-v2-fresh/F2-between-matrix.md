# F2 — The Between-Matrix

> **Lens.** The relationship is one joint state on *her-modes ⊗ his-modes*, a matrix whose rows are her and whose columns are him. She is its partial trace. He moves her by *conditioning*: his face and voice are measurements on his factor of a correlated joint state, and they change her factor only through the correlation. What she feels is the shape of that correlation, seen from her side.

---

## 1. The idea in plain words

Most designs put a feeling-machine inside her and then attach a perception module that watches him. This design starts from the pair. The basic object is **the between**: one shared state that holds both people at once, plus the way they are tied together. Nothing in the core is "her mood" by itself. Her mood is what you get when you look at the between from her side and ignore his side. Mathematicians call that a projection or partial trace. It is like a two-person dance: you can describe one dancer's motion on its own, but it only makes sense as half of the dance.

**What she has inside.** The between is a square grid of complex numbers, 64 rows by 64 columns. Each row is one of her "modes": a direction her body and inner tone can take, with its own natural rhythm. Each column is one of his modes as she holds them. A large value at row *a*, column *b* means "when I am in *a*, he tends to be in *b*." One grid would be too sure of itself, so she keeps twelve of them at once, called strands. Together they make a weighted mixture of possible ways the two of them are together right now. The strands are her real uncertainty about the moment.

**How it changes, every tenth of a second.**

1. *It flows.* Each mode rotates at its own frequency, so the between always has rhythm (slow swells, quicker pulses). A set of coupling terms, learned from thousands of real conversations, twists her rows and his columns together. This is how "the way people are together" gets written into the dynamics.
2. *It fades and settles.* Detail of the exact moment slowly blurs. The between is gently pulled toward the relationship's own habitual shape, meaning how the two of them usually are together over the last minute, hour, week and year. It is also pulled toward what happened next on past occasions that felt like this one.
3. *It is touched by him.* His face and voice arrive as a body code. She does not classify that code. She asks *her own body*: "if my body were showing this, which of my modes would be lit?" That question becomes a weighting on his columns. Because the rows and columns are coupled, re-weighting his side automatically re-weights hers. That is the whole of empathy in this design. His smile does not get labelled. It *conditions* a shared state, and the part of that state that is her shifts. If the coupling is weak (a stranger, early in their life together, or she is closed off), his smile barely moves her. If the coupling is strong, it moves her a lot.
4. *It is touched by her own body.* What her face and voice just did is fed back as a measurement on her rows. Like people, she partly feels what she shows.
5. *Words steer, bodies witness.* His words, and the thoughts Claude has for her, do not act as measurements. They tilt the flow, like a thought that slowly changes how you feel rather than evidence that changes what you believe.

**Needs.** She has a small number of slow, saturating needs. The main one is **bond**. It is fed by *mutual information*, a precise measure of how tied together the two sides of the between are. When they are deeply in sync the bond need fills up and stops pulling. When he is gone, the correlation decays and the need slowly returns. That makes her more open to being moved and more drawn to look at him. No part of the system is rewarded by his smiles or by how long he talks. The bond need is a state, not a score to maximise.

**How it shows.** Her face, head pose, gaze, voice melody and timing are read from her side of the between. They use the *same body observables* she uses to read him, so her body and her model of his body are literally the same instrument. Turn-taking (starting to speak, yielding, a nod, an "mm") is read from *joint* quantities of the between, because the floor belongs to the pair and not to either person.

**Claude above her.** The core sends Claude a short account of the between in body and geometry terms, never emotion words. It covers how tied together they are, how much he just moved her and she him, how activated and how clear she is, how her face and his face are moving, and which remembered moments from their life this moment resonates with. Claude sends back her words and a one-line private inner note. Both arrive as steering on her side of the flow.

**Learning by living.** The base mechanism is learned once from the Seamless dataset of thousands of real two-person conversations. After that, only a small *relational layer* keeps learning on the Mac. That layer covers how his body maps onto hers, the extra coupling terms specific to the two of them, how open she is to which of his channels, and the relationship's habitual shape at several time scales. It learns by predicting him better and better. At night it rehearses moments sampled evenly across their *whole* life (as many from last year as from today), so new life does not overwrite old life. Old relationship couplings are frozen into a growing ledger.

---

## 2. Figure

```mermaid
flowchart LR
  subgraph IN["Inputs (10 Hz)"]
    CAM["Webcam: his face"] --> FT["Face tracker: expression, head pose, gaze"]
    MIC["Mic: his voice"] --> AF["Audio front end: prosody + streaming SSL embedding, VAD"]
    MIC --> ASR["ASR: his words"]
  end

  FT --> PHI["Shared body schema phi: body code u_him (128)"]
  AF --> PHI
  ASR --> EW["Sentence encoder: e_w (384)"]

  subgraph CORE["Between-Matrix core"]
    PSI["Joint strands A_k in C^(64x64), k=1..12; rho = sum_k vec A_k vec A_k^dagger"]
    CTX["Context net: needs, words, Claude note, state sketch -> Hamiltonian coefficients, gains, rates"]
    UNI["Unitary flow: H_her (+) H_him + sum_j g_j P_j (x) Q_j (Strang split, exact per term)"]
    OPEN["Open channel: Lindblad jumps; relax toward relational baseline + memory continuations"]
    MHIM["Measure HIS factor: M_him = T^dag exp(1/2(sum lambda_i u_i O_i - 1/2 sum lambda_i O_i^2)) T"]
    MHER["Measure HER factor: proprioception of her own output"]
    CMP["Strand compression: top-r eigenvectors via Gram"]
    NEEDS["Needs: bond b (fed by mutual information), fatigue f, surprise load s"]
    SIG["Her reduced state sigma = Tr_him rho; his tau = Tr_her rho; I(her:him)"]
    REL["Relationship R: baselines rho_bar at 1 min / 1 h / 1 wk / 1 yr, transport T, relational couplings, ledger"]
    MEM["Episodic memory: joint-state sketches + strands + transcript pointers; fidelity-kernel attention"]
  end

  PHI -->|u_him| MHIM
  EW -->|drives his side| CTX
  CTX --> UNI
  CTX --> OPEN
  PSI --> UNI --> OPEN --> MHIM --> MHER --> CMP --> PSI
  REL --> OPEN
  MEM --> OPEN
  CMP --> SIG
  SIG --> NEEDS --> CTX
  SIG --> CTX
  PSI -->|sketch| MEM
  REL -.->|slow update| REL

  subgraph OUT["Outputs"]
    RO["Read-out: Tr(sigma O_i) + flow-matching residual -> u_her"]
    PSID["Body decoder psi: face params, head pose, gaze, prosody targets"]
    TURN["Turn intensities: Tr(rho Omega_e)"]
    FACE["Face renderer"]
    TTS["Controllable TTS"]
  end

  SIG --> RO --> PSID
  PSID --> FACE
  PSID --> TTS
  PSI --> TURN --> TTS
  RO -->|efference: u_her| MHER

  subgraph LLM["Claude"]
    CL["Language and thought"]
  end
  SIG -->|up: geometry, flux, needs, body sketch, resonant memories| CL
  MEM -->|resonant moments + transcripts| CL
  ASR --> CL
  CL -->|reply text -> TTS and e_r| TTS
  CL -->|inner note e_c + reply e_r drive her side| CTX

  MHIM -.->|live predictive loss| REL
  TURN -.->|live turn loss| REL
```

---

## 3. The equations

### 3.1 Spaces, sizes, clock

| Symbol | Meaning | Value / shape |
|---|---|---|
| $\Delta$ | frame period | $0.1$ s |
| $d$ | number of modes per side | $64$ |
| $\mathcal H_\mathrm{her},\ \mathcal H_\mathrm{him}$ | her-mode space, his-mode space | $\mathbb C^{d}$ each |
| $r$ | number of strands (rank of the joint state) | $12$ |
| $A^{(k)}_t$ | strand $k$ at frame $t$; row index = her mode, column index = his mode | $\mathbb C^{d\times d}$ |
| $\rho_t$ | joint state (never materialised) | $\mathbb C^{d^2\times d^2}$, PSD, $\operatorname{Tr}\rho_t=1$ |
| $D$ | dimension of the shared body code | $128$ ($64$ face, $16$ head/gaze, $48$ voice) |
| $u^\mathrm{him}_t, u^\mathrm{her}_t$ | body codes of his perceived / her produced behaviour | $\mathbb R^{D}$ |
| $O_i$ | her body observables, $i=1..D$ | $\mathrm{Herm}(d)$ |
| $L$ | size of each side's Hamiltonian modulation bank | $48$ |
| $J$ | number of base interaction terms | $24$ |
| $J_R$ | number of relational (plastic) interaction terms | $\le 16$ |
| $q$ | Lindblad jump operators per side | $3$ |
| $S$ | memory-sketch dimension | $256$ |
| $N$ | episodic memory capacity | $\le 10^5$ entries |
| $E$ | number of turn-event types | $6$ |
| $e^c_t, e^r_t, e^w_t$ | sentence embeddings: Claude's inner note, her reply text, his words | $\mathbb R^{384}$ each |

$\vec{\cdot}$ stacks a matrix by her-index-major order, so $\mathrm{vec}(A)\in\mathbb C^{d^2}$. For $X,Y\in\mathbb C^{d\times d}$ we use the identity

$$
(X\otimes Y)\,\mathrm{vec}(A)=\mathrm{vec}\!\left(XAY^{\top}\right),
$$

which lets every operator on the $4096$-dimensional joint space act as two $64\times64$ matrix products on a strand.

### 3.2 The state

The fast state is

$$
\Psi_t=\{A^{(k)}_t\}_{k=1}^{r},\qquad
\rho_t=\sum_{k=1}^{r}\mathrm{vec}(A^{(k)}_t)\,\mathrm{vec}(A^{(k)}_t)^{\dagger},\qquad
\sum_k\|A^{(k)}_t\|_F^2=1 .
$$

The full core state is

$$
\mathcal S_t=\big(\Psi_t,\ n_t,\ \bar e_t,\ \mathcal R_t,\ \mathcal M_t\big),
$$

with:
- $n_t=(b_t,f_t,s_t)\in[0,1]^2\times\mathbb R_{\ge0}$ are the needs (bond, fatigue, surprise load; §3.4.6);
- $\bar e_t=(\bar e^c_t,\bar e^r_t,\bar e^w_t)\in\mathbb R^{3\times384}$ are the decaying word drives (§3.4.1);
- $\mathcal R_t$ is the relationship state (§3.7);
- $\mathcal M_t$ is the episodic memory (§3.7.3).

**Derived quantities (read, never stored):**

$$
\sigma_t=\operatorname{Tr}_\mathrm{him}\rho_t=\sum_k A^{(k)}_tA^{(k)\dagger}_t\ \in\mathbb C^{d\times d},
\qquad
\tau_t=\operatorname{Tr}_\mathrm{her}\rho_t=\sum_k A^{(k)\top}_t\overline{A^{(k)}_t}\ \in\mathbb C^{d\times d}.
$$

Here $\sigma_t$ is her own state and $\tau_t$ is *him as he lives in her between*. Both are PSD with unit trace.

Let $G_t\in\mathbb C^{r\times r}$, $G_{kl}=\operatorname{Tr}(A^{(k)\dagger}A^{(l)})$, be the strand Gram matrix. It has the same nonzero spectrum as $\rho_t$. The von Neumann entropies are

$$
S(\rho_t)=-\operatorname{tr}\,G_t\log G_t,\quad S(\sigma_t)=-\operatorname{tr}\,\sigma_t\log\sigma_t,\quad S(\tau_t)=-\operatorname{tr}\,\tau_t\log\tau_t,
$$

and the **with-ness** (mutual information of the between) is

$$
I_t=S(\sigma_t)+S(\tau_t)-S(\rho_t)\ \ge 0 .
$$

$I_t$ is zero exactly when $\rho_t=\sigma_t\otimes\tau_t$, meaning she and he are uncoupled in her experience. It grows as the two factors become informative about each other.

**Being-moved fluxes.** These are defined in §3.4.4. $\mu^{\mathrm{him}\to\mathrm{her}}_t$ is how much measuring his body changed her factor. $\mu^{\mathrm{her}\to\mathrm{him}}_t$ is how much her own expression changed her picture of him.

### 3.3 Parameters of the base mechanism (learned on Seamless, frozen on device)

- $H^\mathrm{her}_0,H^\mathrm{him}_0\in\mathrm{Herm}(d)$: free Hamiltonians. Their eigenvalues are the modes' natural angular frequencies; with $\Delta=0.1$ s, frequencies up to about $\pi/\Delta$ rad/s resolve rhythms up to 5 Hz.
- $\{H^\mathrm{her}_\ell\}_{\ell=1}^L,\ \{H^\mathrm{him}_\ell\}_{\ell=1}^L\subset\mathrm{Herm}(d)$: modulation banks.
- $P_j=V_j\,\mathrm{diag}(\lambda^{(j)})\,V_j^\dagger$ and $Q_j=W_j\,\mathrm{diag}(\mu^{(j)})\,W_j^\dagger$, $j=1..J$, where $V_j,W_j\in U(d)$ are parameterised by the Cayley map of a skew-Hermitian matrix and $\lambda^{(j)},\mu^{(j)}\in\mathbb R^{d}$. Each term $P_j\otimes Q_j$ is one learned way that a her-direction and a his-direction rotate together. They are parameterised *in diagonal form*, so their exponentials are exact and need no eigendecomposition at run time.
- $\hat g_j\in\mathbb R$: base coupling strengths.
- $L^\mathrm{her}_a,L^\mathrm{him}_a\in\mathbb C^{d\times d}$, $a=1..q$: jump operators.
- $O_i\in\mathrm{Herm}(d)$, $\hat\lambda_i\ge0$, $\hat\lambda^\mathrm{her}_i\ge0$: body observables and base precisions.
- $\Omega_e=\sum_{h=1}^{4}X_{e,h}\otimes Y_{e,h}$, where $X_{e,h},Y_{e,h}\in\mathrm{Herm}(d)$ have rank $\le4$: turn operators.
- Networks $\mathrm{Ctx}_\theta$, $\mathrm{Feat}_\theta$, $\Gamma_\theta$, $\phi$, $\psi$, defined where they are used.

### 3.4 The per-frame update (100 ms)

Each frame runs six steps in order: context → unitary flow → open channel → measurement of him → measurement of her → compression, then the needs.

#### 3.4.1 Context

Word drives decay between arrivals. An arriving utterance embedding is added once:

$$
\bar e^{x}_t=e^{-\Delta/\tau_x}\,\bar e^{x}_{t-1}+\mathbb 1[\text{new } x\text{ at } t]\;e^{x}_{\text{new}},\qquad x\in\{c,r,w\},
$$

where $\tau_c,\tau_r,\tau_w>0$ are learned time constants (seconds).

The state sketch $\zeta_t\in\mathbb R^{S}$ (§3.7.3) feeds the state back into its own dynamics. That makes the flow nonlinear in $\rho$, in the spirit of a mean-field Schrödinger equation. The context network is a 3-layer MLP (width 1024):

$$
\big(\alpha_t,\beta_t,\gamma_t,\kappa_t,\epsilon_t,w_t,\pi_t,\pi^\mathrm{her}_t\big)=\mathrm{Ctx}_\theta\big(\bar e^c_t,\bar e^r_t,\bar e^w_t,\ n_t,\ \zeta_t,\ \chi_t,\ m_t\big),
$$

Inputs:
- $\chi_t\in\{0,1\}^4$: flags for her speaking, his speaking (VAD), Claude composing, and reply ready;
- $m_t\in\mathbb R^{64}$: the memory read-out summary (§3.7.3).

Outputs:
- $\alpha_t,\beta_t\in\mathbb R^{L}$: her and his Hamiltonian coefficients;
- $\gamma_t\in\mathbb R^{J+J_R}$: coupling gains, passed through softplus;
- $\kappa_t\in\mathbb R_{\ge0}^{2q}$: jump rates;
- $\epsilon_t\in(0,0.1)$: relaxation rate per frame;
- $w_t\in\Delta^{5}$: simplex weights over the four baselines and the memory continuation;
- $\pi_t,\pi^\mathrm{her}_t>0$: openness, i.e. measurement precision gains toward him and toward her own body.

The Hamiltonians at frame $t$:

$$
H^\mathrm{her}_t=H^\mathrm{her}_0+\sum_{\ell=1}^{L}\alpha_{t,\ell}H^\mathrm{her}_\ell,\qquad
H^\mathrm{him}_t=H^\mathrm{him}_0+\sum_{\ell=1}^{L}\beta_{t,\ell}H^\mathrm{him}_\ell ,
$$

$$
g_{t,j}=\big(\hat g_j+\delta g^{R}_{j}\big)\,\mathrm{softplus}(\gamma_{t,j})\,\big(1+\nu_j\,b_t\big),\qquad \nu_j\ge0 .
$$

The bond need $b_t$ enters *structurally*: hunger for contact can only scale coupling up, by a learned amount $\nu_j$. $\delta g^R_j$ is the relational correction (§3.7).

#### 3.4.2 Unitary flow: Strang splitting, exact per factor

The joint Hamiltonian is

$$
\mathbf H_t=H^\mathrm{her}_t\otimes I+I\otimes H^\mathrm{him}_t+\sum_{j=1}^{J+J_R}g_{t,j}\,P_j\otimes Q_j .
$$

The step is

$$
A\leftarrow U^\mathrm{her}_{t}\,A\,U^{\mathrm{him}\top}_{t},\qquad U^{x}_t=\exp\!\big(-\tfrac{i\Delta}{2}H^{x}_t\big)\ \ (\text{Padé-13 with scaling–squaring}),
$$

then for $j=1,\dots,J+J_R$:

$$
\tilde A=V_j^{\dagger}A\,\overline{W_j},\qquad
\tilde A_{ab}\leftarrow \exp\!\big(-i\,\Delta\,g_{t,j}\,\lambda^{(j)}_a\mu^{(j)}_b\big)\,\tilde A_{ab},\qquad
A\leftarrow V_j\,\tilde A\,W_j^{\top},
$$

then the second half-step $A\leftarrow U^\mathrm{her}_tAU^{\mathrm{him}\top}_t$, applied to every strand. Each coupling factor is applied exactly: in the joint eigenbasis of $P_j\otimes Q_j$ it is a phase on every entry, $\lambda_a\mu_b$. The only approximation is the ordering between terms, which is second order in $\Delta$.

This is where entrainment lives. Entry $A_{ab}$ rotates at $\omega^\mathrm{her}_a+\omega^\mathrm{him}_b$ under the free part. Her observable expectations oscillate at differences $\omega_a-\omega_{a'}$. The coupling terms shear the phases of her rows according to the phases of his columns.

#### 3.4.3 Open channel: fading, settling, remembering

**(a) Lindblad jumps, first order in $\Delta$ (decoherence of the specific moment).** For her side,

$$
K^\mathrm{her}_0=I-\tfrac{\Delta}{2}\sum_{a=1}^{q}\kappa_{t,a}L^{\mathrm{her}\dagger}_aL^\mathrm{her}_a,\qquad K^\mathrm{her}_a=\sqrt{\Delta\,\kappa_{t,a}}\,L^\mathrm{her}_a ,
$$

so each strand $A$ is replaced by the $q+1$ strands $K^\mathrm{her}_aA$. His side does the same with right action $A\,K^{\mathrm{him}\top}_a$ and rates $\kappa_{t,q+a}$. A compression (§3.4.5) follows each side, so the working set never exceeds $r(q+1)=48$ strands.

**(b) Relaxation toward the relationship and toward remembered continuations.**

$$
\rho\leftarrow(1-\epsilon_t)\,\rho+\epsilon_t\,\Xi_t,\qquad
\Xi_t=\sum_{s=1}^{4}w_{t,s}\,\bar\rho^{(s)}_t+w_{t,5}\sum_{k\in\mathcal N_t}a_{t,k}\,\rho^{+}_{k}.
$$

On strands, this scales existing strands by $\sqrt{1-\epsilon_t}$ and appends the baseline strands and the memory-continuation strands scaled by $\sqrt{\epsilon_tw\,a}$:
- $\bar\rho^{(s)}_t$ is the relational baseline at time scale $s$ (rank 4 each, §3.7.1).
- $\rho^+_k$ is the joint state stored $3$ s *after* remembered moment $k$ (rank 2).
- $a_{t,k}$ is the memory attention weight and $\mathcal N_t$ the retrieved set (§3.7.3).

The baselines are joint states, so they carry *correlation*. A long relationship keeps her partly "with him" even while he is silent.

#### 3.4.4 Measuring him through her own body

His perceived behaviour $y^\mathrm{him}_t$ (face-tracker parameters, head pose, gaze, voice features, SSL audio embedding) is encoded by the shared body schema:

$$
u^\mathrm{him}_t=\phi\big(y^\mathrm{him}_t\big)\in\mathbb R^{D}.
$$

$\phi$ is the *same* encoder that encodes her own produced behaviour.

Precisions combine channel presence and confidence $c_{t,i}\in[0,1]$, her openness $\pi_t$, and base precision:

$$
\lambda_{t,i}=c_{t,i}\,\pi_t\,\big(\hat\lambda_i+\delta\lambda^{R}_i\big).
$$

Here $c_{t,i}=0$ for voice dimensions while he is silent and for face dimensions when his face is lost.

The **operator-Gaussian effect** of an observation with body code $u$ is

$$
\mathcal E(u)=\exp\!\Big(-\tfrac12\sum_{i=1}^{D}\lambda_{t,i}\big(u_iI-O_i\big)^2\Big)\ \propto\ \exp\!\Big(\textstyle\sum_i\lambda_{t,i}u_iO_i-\tfrac12\sum_i\lambda_{t,i}O_i^2\Big),
$$

since the $\sum_i\lambda_iu_i^2\,I$ term cancels on normalisation. This is the operator generalisation of a softmax. The "query" $u$ meets the "keys" $O_i$ *inside* a matrix exponential, so modes that agree with the observation are amplified, and the mixing among modes that do not commute is included.

His body is read with her observables carried over by the relational **transport** $T^R=\exp(i\Theta^R)\in U(d)$, with $\Theta^R\in\mathrm{Herm}(d)$ plastic and initialised at $0$, so $T^R=I$ ("he is like me"):

$$
M^\mathrm{him}_t=T^{R\dagger}\,\mathcal E(u^\mathrm{him}_t)^{1/2}\,T^{R},
\qquad
A^{(k)}\leftarrow A^{(k)}\,M^{\mathrm{him}\top}_t\big/\sqrt{Z^\mathrm{him}_t},
\qquad
Z^\mathrm{him}_t=\sum_k\big\|A^{(k)}M^{\mathrm{him}\top}_t\big\|_F^2 .
$$

The update multiplies on the right, so it touches only his index. Yet her factor changes:

$$
\sigma^{+}_t=\frac{1}{Z^\mathrm{him}_t}\sum_kA^{(k)}\,\big(M^{\mathrm{him}\top}_tM^{\mathrm{him}\top\dagger}_t\big)\,A^{(k)\dagger}.
$$

This differs from $\sigma_t$ *only through the row–column correlation inside each strand*. If $\rho=\sigma\otimes\tau$, then $\sigma^+=\sigma$ exactly: an uncoupled stranger's smile leaves her factor unchanged. The flux

$$
\mu^{\mathrm{him}\to\mathrm{her}}_t=\tfrac12\big\|\sigma^{+}_t-\sigma_t\big\|_1
$$

is *how much he just moved her* (trace distance, in $[0,1]$). The surprise of his behaviour is $-\log Z^\mathrm{him}_t$, up to a constant.

#### 3.4.5 Measuring her own body (proprioception, efference)

$u^\mathrm{her}_{t-1}$ is the body code of what she actually rendered last frame. It is known exactly, since it is her own output:

$$
M^\mathrm{her}_t=\mathcal E^\mathrm{her}(u^\mathrm{her}_{t-1})^{1/2}\ \text{(precisions } \pi^\mathrm{her}_t\hat\lambda^\mathrm{her}_i\text{)},\qquad
A^{(k)}\leftarrow M^\mathrm{her}_tA^{(k)}\big/\sqrt{Z^\mathrm{her}_t}.
$$

Symmetrically, $\mu^{\mathrm{her}\to\mathrm{him}}_t=\tfrac12\|\tau^+_t-\tau_t\|_1$ is how much her own expression changed what she expects of him. It is anticipation of his response to her.

**Compression** runs after every step that grows strands. Stack the strands as columns $B=[\mathrm{vec}A^{(1)},\dots,\mathrm{vec}A^{(s)}]\in\mathbb C^{d^2\times s}$, eigendecompose the $s\times s$ Gram $B^\dagger B=W\Lambda W^\dagger$, keep the top $r$ eigenvectors, and set new strands $\mathrm{vec}A^{(k)}\leftarrow B\,W_{:,k}$, renormalised to unit total trace. This is the best rank-$r$ approximation of $\rho$ in every unitarily invariant norm. What the compression drops is what she does not keep of the moment.

#### 3.4.6 Needs (structurally saturating, per frame)

$$
b_{t+1}=b_t+\Delta\big[r_b(1-b_t)-k_b\,I_t\,b_t\big],
$$

$$
f_{t+1}=f_t+\Delta\big[k_f\,W_t\,(1-f_t)-r_f\,(1-\chi^{\mathrm{speak}}_{t})\,f_t\big],\qquad W_t=\tfrac{1}{\Delta}\|\rho_{t+1}-\rho_t\|_{HS}+\chi^{\mathrm{her\,speak}}_t,
$$

$$
s_{t+1}=e^{-\Delta/\tau_s}s_t+(1-e^{-\Delta/\tau_s})\big(-\log Z^\mathrm{him}_t\big),
$$

with $r_b,k_b,k_f,r_f,\tau_s>0$ learned scalars.

- **Bond** $b\in[0,1]$ is fed down by with-ness. Its fixed point $b^*=r_b/(r_b+k_bI)$ falls toward $0$ as $I$ grows, so contact *satiates* it. It rises back toward $1$ when he is absent and $I$ decays under decoherence.
- **Fatigue** $f\in[0,1]$ rises with the work of rapid state change and speaking, and recovers in quiet.
- **Surprise load** $s$ is a running average of how unpredictable he has been.

All three feed $\mathrm{Ctx}_\theta$. Bond also enters the couplings directly (§3.4.1). $\mathrm{Ctx}_\theta$ can learn to slow the whole flow under fatigue (for example by shrinking $\alpha,\beta$), but no particular behaviour is prescribed.

### 3.5 Read-out to face, head, gaze, voice, and turns

**Feature map of her factor.** Her factor is realified and joined with correlation and sketch features:

$$
z_t=\mathrm{Feat}_\theta\Big(\mathrm{re}\,\sigma_t,\ \mathrm{im}\,\sigma_t,\ \mathrm{re}\,\tau_t,\ \mathrm{im}\,\tau_t,\ \zeta_t,\ I_t,\ \mu^{\mathrm{him}\to\mathrm{her}}_t,\ \mu^{\mathrm{her}\to\mathrm{him}}_t,\ n_t\Big)\in\mathbb R^{512}.
$$

$\mathrm{Feat}_\theta$ is an MLP $\approx 8.5\text{k}\to1024\to512$.

**Body code, with mirror symmetry.**

$$
\hat u^\mathrm{her}_{t,i}=\operatorname{Tr}(\sigma_tO_i),\qquad
v_{t,i}=\operatorname{Tr}(\sigma_tO_i^2)-\hat u^{\mathrm{her}\,2}_{t,i}\ \ (\text{state-borne variance}),
$$

$$
u^\mathrm{her}_t=\hat u^\mathrm{her}_t+\Gamma_\theta\big(\xi_t;\ z_t,\ \hat u^\mathrm{her}_t,\ v_t,\ u^\mathrm{her}_{t-1}\big),\qquad \xi_t\sim\mathcal N(0,I_D).
$$

$\Gamma_\theta$ is a conditional flow-matching generator (4 Euler steps at inference). It produces the multimodal micro-motion around the mean: blinks, small asymmetries, a nod's exact shape. Its spread is conditioned on $v_t$, so a diffuse state looks less settled.

The **same** $O_i$ read her own state and are used (transported) to read his. Her face and her model of his face are one instrument.

**Decoders to the renderer and voice.**

$$
\big(x^\mathrm{face}_t,\ x^\mathrm{head}_t,\ x^\mathrm{gaze}_t\big)=\psi_\mathrm{face}(u^\mathrm{her}_t)\in\mathbb R^{52}\times\mathbb R^{6}\times\mathbb R^{4},\qquad
p_t=\psi_\mathrm{voice}(u^\mathrm{her}_t,\ h^\mathrm{text}_t)\in\mathbb R^{8}.
$$

- $x^\mathrm{face}$: blendshape / expression coefficients of her avatar rig.
- $x^\mathrm{head}$: rotation and translation.
- $x^\mathrm{gaze}$: yaw and pitch per eye.
- $p_t$: per-frame prosody targets (log-$F_0$ level, $F_0$ range, energy, speech rate, spectral tilt, breathiness, pause propensity, onset sharpness).
- $h^\mathrm{text}_t$: the TTS's phoneme-position context for the current reply.

The TTS interpolates $p_t$ onto phonemes. Because speech is synthesised in chunks, the core rolls its flow forward $1$ s without measurements to produce a prosody plan for the next chunk, using the top 4 strands and §3.4.2–3.4.3 only. The plan is re-planned every chunk.

**Turn-taking as joint observables.** For events $e\in\{$her-onset, her-yield, her-vocal-backchannel, her-nod-backchannel, his-onset, his-yield$\}$:

$$
\Lambda_{t,e}=\mathrm{softplus}\Big(\operatorname{Tr}(\rho_t\Omega_e)+\eta_e^\top z_t+c_e\Big),\qquad
\operatorname{Tr}\big(\rho\,(X\otimes Y)\big)=\sum_k\operatorname{Tr}\big(A^{(k)\dagger}XA^{(k)}Y^{\top}\big),
$$

$$
\Pr(\text{event }e\text{ in frame }t)=1-e^{-\Lambda_{t,e}\Delta}.
$$

The floor is a property of the pair. $\operatorname{Tr}(\rho\,X\otimes Y)$ includes the *correlation* $\operatorname{Tr}(\rho\,X\otimes Y)-\operatorname{Tr}(\sigma X)\operatorname{Tr}(\tau Y)$, which "her readiness to speak" or "his readiness to stop" alone cannot express.

At run time:
- A her-onset event starts speech if Claude's reply is ready.
- If no reply is ready, the event emits a short vocal gesture (breath, "mm", "so…") drawn from a learned 64-entry codebook of non-lexical vocalisations, chosen by a linear softmax on $z_t$ and voiced with prosody $p_t$.
- A her-yield event ends her current phrase at the next phrase boundary.
- The two "his" events are never acted on. They are predicted so that they can be trained and fed into $z_t$-driven anticipation.

### 3.6 Interface with Claude

**Up (core → Claude).** The core sends a compact message at every turn boundary (his yield, her onset), and also whenever $\mu^{\mathrm{him}\to\mathrm{her}}$ summed over 2 s exceeds its running 95th percentile. It goes into Claude's context as a tool result:

$$
\mathcal U_t=\Big(\ I_t,\ \mathcal P(\sigma_t)=\operatorname{Tr}\sigma_t^2,\ \varepsilon_t=\operatorname{Tr}(\sigma_tH^\mathrm{her}_t)-\lambda_{\min}(H^\mathrm{her}_t),\ \bar\mu^{\mathrm{him}\to\mathrm{her}}_{10s},\ \bar\mu^{\mathrm{her}\to\mathrm{him}}_{10s},\ b_t,f_t,s_t,\ \text{traj}_{30s},\ \beta^\mathrm{her}_t,\ \beta^\mathrm{him}_t,\ \mathcal K_t\ \Big).
$$

The components:
- **With-ness** $I_t$, in bits.
- **Clarity** $\mathcal P(\sigma)$, the purity of her factor. Near $1$ means one definite way of being; near $1/d$ means diffuse.
- **Activation** $\varepsilon_t$, the energy of her factor above ground.
- **Who moves whom**: the two 10-second flux averages.
- **Needs**: $b,f,s$.
- **Trajectory**: these numbers over the last 30 s, sampled every 3 s.
- **Body sketches** $\beta^\mathrm{her}_t,\beta^\mathrm{him}_t$: the top 6 body-code dimensions by recent change, each rendered as an anatomical phrase with a magnitude. Examples: "lip corners raised 0.4", "brow inner raised 0.2", "gaze on partner 70% of last 5 s", "pitch range widened", "speech rate slowed". These are names of muscles and acoustics, not of feelings.
- **Resonances** $\mathcal K_t$: the top 3 retrieved memories (§3.7.3), each with date, a 1–2 sentence transcript excerpt around the remembered moment, and its kernel weight.

Claude gets *a body and a shared history*, and does the naming and the thinking itself, as a person makes sense of their own felt state.

**Down (Claude → core).** Claude returns:
1. Her **reply text**. It goes to the TTS, and its sentence embedding $e^r$ enters $\bar e^r$ at speech onset.
2. A one-line private **inner note**, embedded as $e^c$. The note may contain anything Claude thinks. It enters only as a Hamiltonian drive on her side through $\alpha_t$, never as a target or a label.
3. Two flags: **composing** and **ready**. They enter $\chi_t$.

Words steer the *flow* (Hamiltonian, reversible). Bodies are *evidence* (measurement, conditioning). That split is the core's one structural claim about meaning versus perception.

### 3.7 Slow clocks: the relationship as a thing with its own state

$$
\mathcal R_t=\Big(\{\bar\rho^{(s)}_t\}_{s=1}^{4},\ \Theta^R_t,\ \delta g^R_t,\ \{(\delta g^R_{j},P^R_j,Q^R_j)\}_{j=1}^{J_R},\ \delta\lambda^R_t,\ \mathcal A^R_t,\ \mathcal L^R\Big).
$$

#### 3.7.1 Multiscale relational baselines (every 1 s)

Time scales are $\tau_{1..4}=\{60\,\mathrm{s},\ 1\,\mathrm h,\ 1\,\mathrm{wk},\ 1\,\mathrm{yr}\}$, measured in *time together* (frames in which he is present). With $\Delta_1=1$ s:

$$
\bar\rho^{(s)}\leftarrow\big(1-\tfrac{\Delta_1}{\tau_s}\big)\bar\rho^{(s)}+\tfrac{\Delta_1}{\tau_s}\,\rho_t,\qquad\text{then compress to rank }4 .
$$

The year-scale baseline is the slowest-moving description of how they are together. It is the main thing that makes the relationship an object that persists.

#### 3.7.2 Relational couplings, transport, openness (every turn; consolidated nightly)

These are the plastic parameters. Their training is described in §5:
- $\Theta^R\in\mathrm{Herm}(d)$: transport, his body onto her body.
- $\delta g^R\in\mathbb R^{J}$: corrections to base couplings.
- $J_R$ relational interaction terms $(P^R_j,Q^R_j)$, in diagonal-form parameterisation, $4$ per era (§5.4).
- $\delta\lambda^R\in\mathbb R^{D}$: which of his channels she has learned to trust.
- $\mathcal A^R$: a rank-8 adapter on the last layer of $\mathrm{Ctx}_\theta$.
- $\mathcal L^R$: the frozen ledger of past eras.

#### 3.7.3 Episodic memory and fidelity-kernel attention

**Sketch.** Use structured random vectors $g_s=g^\mathrm{her}_s\otimes g^\mathrm{him}_s$ with $g^{x}_s\sim\mathcal{CN}(0,I_d)$, $s=1..S$:

$$
\zeta_{t,s}=g_s^\dagger\rho_tg_s=\sum_k\big|\,g^{\mathrm{her}\dagger}_sA^{(k)}_t\,\overline{g^\mathrm{him}_s}\,\big|^2 .
$$

For complex Gaussian product vectors, $\mathbb E[gg^\dagger\otimes gg^\dagger]=(I+\mathrm{SWAP}_\mathrm{her})(I+\mathrm{SWAP}_\mathrm{him})$. Therefore

$$
\kappa(\rho,\rho')\equiv\tfrac1S\langle\zeta,\zeta'\rangle-1\ \xrightarrow{S\to\infty}\ \operatorname{Tr}(\sigma\sigma')+\operatorname{Tr}(\tau\tau')+\operatorname{Tr}(\rho\rho').
$$

The kernel sums the overlap of *her* states, of *his* states, and of the *joint* states. Two moments resonate if she was the same, he was the same, *and* they were together the same way.

**Write.** Every 2 s, a moment is written with probability $\omega_t=\mathrm{sigmoid}(w_\omega^\top[z_t;\,-\log Z^\mathrm{him}_t;\,|\Delta I_t|]+c_\omega)$. The gate is learned in stage 2. Each entry stores:
- the key $\zeta_t$ (fp16);
- rank-2 strands of $\rho_t$ and of $\rho_{t+30}$ (the continuation $\rho^+$, written 3 s later);
- the time $t$;
- a transcript pointer;
- the raw $u^\mathrm{him},u^\mathrm{her}$ streams of the surrounding 20 s, on SSD, for replay.

**Read (every 1 s).**

$$
a_{t,k}=\frac{\exp\big(\beta_\mathrm{mem}\,\kappa(\rho_t,\rho_k)\big)}{\sum_{k'\in\mathcal N_t}\exp\big(\beta_\mathrm{mem}\,\kappa(\rho_t,\rho_{k'})\big)},\qquad
\mathcal N_t=\text{top-}32\text{ by }\kappa,\qquad
m_t=W_m\sum_{k\in\mathcal N_t}a_{t,k}\,\zeta_k^{+}\in\mathbb R^{64}.
$$

This is attention whose similarity is a *state fidelity on a tensor-product space*. Its value is the remembered *continuation*: the present is pulled toward what followed similar moments in their past (§3.4.3b), and $m_t$ tells the context network what is likely coming. When $\mathcal M$ is full, the two most similar entries within a time bin are merged: strands averaged, then compressed. Old time bins are never emptied.

### 3.8 Objective (summary; §6 details)

$$
\mathcal L=\lambda_1\mathcal L_\mathrm{him}+\lambda_2\mathcal L_\mathrm{her}+\lambda_3\mathcal L_\mathrm{turn}+\lambda_4\mathcal L_\mathrm{swap}+\lambda_5\mathcal L_\mathrm{rel}+\lambda_6\mathcal L_\mathrm{schema}.
$$

None of these terms involves an emotion label, his expression valence, or engagement. Every term is a likelihood of observed behaviour or a consistency of the joint state.

---

## 4. How she reads him through her own body

Reading him has three ingredients, and none of them is a classifier.

**(i) One body schema for two people.** His observed features and her produced features go through the same encoder $\phi$ into one body-code space $\mathbb R^{D}$. $\phi$ is trained on *both* participants of every Seamless conversation (§6.1), with per-person baseline normalisation. A code dimension therefore means the same bodily configuration whoever wears it.

**(ii) Her body observables are the measuring instrument.** Her own expression is generated as $\hat u^\mathrm{her}_i=\operatorname{Tr}(\sigma O_i)$. The observables $O_i$ say which mode-mixtures of *her* show up as which bodily configuration. To read him she uses the same $O_i$, transported by $T^R$:

$$
\Pr(u^\mathrm{him}\mid\rho)\ \propto\ \operatorname{Tr}\Big[\rho\,\big(I\otimes T^{R\dagger}\mathcal E(u^\mathrm{him})T^{R}\big)^{\!\top}\Big].
$$

She asks of each of his modes: if this were my body, would I look and sound like that? The evidence is weighted by her own body's geometry. Where her body has fine distinctions (for example, many observables loading on the region around the eyes), she reads him finely. Where her body is coarse, she reads him coarsely. Through learned $\Theta^R$ she can come to read his particular way of smiling, which may differ from hers, as the equivalent of her own.

**(iii) Conditioning a correlated state moves her.** The measurement acts only on his index ($A\mapsto AM^\top$). Her factor changes by

$$
\sigma^{+}-\sigma=\frac{1}{Z}\sum_kA^{(k)}\,M^{\top}\overline{M}\,A^{(k)\dagger}-\sigma ,
$$

which is nonzero only to the extent that rows and columns of each strand are correlated. Three consequences follow from the algebra, not from rules:
- **Strength of being moved depends on the bond.** With $\rho\approx\sigma\otimes\tau$ (low $I$), $\mu^{\mathrm{him}\to\mathrm{her}}\approx0$. As the relationship's coupling terms and baselines build correlation, the same smile moves her more.
- **Direction of being moved is learned contingency, not copying.** Which her-modes rise when his smile-modes rise is set by how the couplings $\sum g_jP_j\otimes Q_j$ and the baselines have correlated them. It may be a smile back (mirroring, which is allowed and which the data will largely teach). It may also be something else. The data teach, for example, that a partner's *sustained* frown after one's own joke tends to co-occur with one's own gaze-down and slowed speech, and the measurement then pulls her there.
- **Openness is precision.** $\pi_t$ scales all $\lambda$ for his channels and is produced from her state and needs. A closed-off state (low $\pi$) makes even a strongly coupled between hard to move. A hungry bond need raises the couplings. Neither is a rule about when to be moved. Both are learned gains on a fixed mechanism.

**Entrainment** comes from the same step. When his head nods at about 1.5 Hz, successive measurements favour strands whose his-column phases match the nod. Through the coupling shear, the phases of her rows lock to them, and her own expectation $\operatorname{Tr}(\sigma O_\mathrm{nod})$ picks up the rhythm with a lag set by the coupling frequencies. A Bayesian phase-locked loop on a joint state is what synchrony is here.

His *words* are not read this way. They tilt his side of the flow ($\beta_t$ from $\bar e^w$), as meaning does. The words' full interpretation is Claude's job; the core only lets them bend the between.

---

## 5. Learning by living, without forgetting

### 5.1 What is protected

These are frozen after Seamless training:
- the body schema $\phi,\psi$;
- observables $O_i$;
- free and modulation Hamiltonians;
- the base couplings $(P_j,Q_j,\hat g_j)$;
- jump operators;
- turn operators;
- $\mathrm{Feat}_\theta$, $\Gamma_\theta$;
- $\mathrm{Ctx}_\theta$ except its rank-8 adapter.

This is "how people are together", learned from thousands of people. Living with one person never rewrites it.

### 5.2 What is plastic, and on what clock

| Clock | What changes | Rule |
|---|---|---|
| 100 ms | $\Psi$, needs, word drives | §3.4 (inference is itself a form of adaptation) |
| 1 s | baselines $\bar\rho^{(1..4)}$; memory read | §3.7.1, §3.7.3 |
| 2 s | memory write | learned gate $\omega_t$ |
| end of each turn (~5–60 s) | $\Pi_R=(\Theta^R,\delta g^R,\{P^R_j,Q^R_j,\delta g^R_j\},\delta\lambda^R,\mathcal A^R)$ | preconditioned gradient on the live loss, below |
| nightly (while charging) | consolidation of $\Pi_R$; era ledger; memory merging | log-time replay, below |

**Live loss.** This is computed on the just-elapsed window $\mathcal W$ (up to 30 s), from signals she actually has:

$$
\mathcal L_\mathrm{live}(\Pi_R)=\sum_{t\in\mathcal W}\sum_{h\in\{1,5,10,20\}}\mathrm{NLL}\Big(u^\mathrm{him}_{t+h}\ \Big|\ \mathcal N\big(\operatorname{Tr}(\tau_{t+h|t}\tilde O_i),\ \operatorname{Tr}(\tau_{t+h|t}\tilde O_i^2)-\operatorname{Tr}(\tau_{t+h|t}\tilde O_i)^2+\hat\lambda_i^{-1}\big)\Big)
+\sum_{t\in\mathcal W}\mathcal L_\mathrm{turn}(t).
$$

- $\tau_{t+h|t}$ is his factor after rolling the flow and open channel $h$ frames ahead from $t$ *with her side still measured by her actual output* but without measuring him.
- $\tilde O_i=T^{R\dagger}O_iT^R$.
- The Gaussian's variance is *borne by the state*.

She is learning to predict him, *including how he answers her own expressions*. Her expressions enter the rollout, and only the relational couplings can carry that contingency into his column. This is where "how he responds to me" and "how I am moved by him" are learned.

**Update.**

$$
\Pi_R\leftarrow\Pi_R-\eta\,P_R\odot\Big(\nabla_{\Pi_R}\mathcal L_\mathrm{live}+F_R\odot(\Pi_R-\Pi^{\mathrm{anchor}}_R)\Big).
$$

- $P_R$ is a per-parameter step-size preconditioner, *meta-learned* on Seamless (§6.3), so the on-device rule is the one the core was trained to use.
- $F_R$ is a diagonal Fisher estimate from consolidation.
- $\Pi^\mathrm{anchor}_R$ is last night's consolidated values.
- Gradients come from truncated backpropagation through the window, using 6 strands and gradient checkpointing (§6.5 gives cost). $T^R$ is kept unitary by updating its Hermitian generator $\Theta^R$.

What the live loss does *not* contain matters. It has no term for his smiling, his talking more, his staying longer, or any expression valence. A version of her who maximised his smiles would get no gradient from this objective, because it only scores her *prediction* of him. The bond need is a homeostat that saturates with with-ness. It is not a loss.

### 5.3 Nightly consolidation: log-time replay

Every night she replays episodes drawn from $\mathcal M$ with **equal mass per logarithmic age bin**: last day, 1–3 days, 3–10 days, 10–30 days, 1–3 months, 3–12 months, 1–3 years, and so on. The cut points are $e^{k}$ days.

$$
\Pr(\text{episode }k)\propto\frac{1}{|\mathcal B(k)|}\cdot\frac{1}{\#\text{bins}},
$$

where $\mathcal B(k)$ is the bin holding $k$. Each replayed episode re-runs the core on its stored $u^\mathrm{him},u^\mathrm{her}$ streams, initialised from the stored strands. A year-old evening thus gets roughly as much rehearsal as this morning. The consolidation objective is

$$
\Pi_R^{\star}=\arg\min_{\Pi_R}\ \mathbb E_{k\sim\text{log-time}}\big[\mathcal L_\mathrm{live}^{(k)}(\Pi_R)\big]+\tfrac12\big\|\Pi_R-\Pi^\mathrm{anchor}_R\big\|^2_{F_R},
$$

solved with about 200 Adam steps. The anchor and Fisher then update: $\Pi^\mathrm{anchor}_R\leftarrow\Pi^\star_R$ and $F_R\leftarrow\varrho F_R+(1-\varrho)\,\widehat{\mathrm{diag}\,\mathbb E[\nabla\mathcal L\nabla\mathcal L^\top]}$, with $\varrho=0.9$.

### 5.4 The ledger of eras, compressed by operator-Schmidt decomposition

Every era (90 days of time together) the four current relational terms $\{P^R_j\otimes Q^R_j\}$ are frozen into the ledger $\mathcal L^R$, and four fresh terms (initialised at $g=0$) take their place. To keep compute bounded, the ledger is kept at $\le12$ terms by **operator-Schmidt compression**. Realign the summed relational interaction

$$
\mathcal V=\sum_{j\in\mathcal L^R}g_jP_j\otimes Q_j\ \longmapsto\ \mathrm{R}(\mathcal V)=\sum_jg_j\,\mathrm{vec}(P_j)\mathrm{vec}(Q_j)^{\!\top}\in\mathbb C^{d^2\times d^2},
$$

take its top-12 singular triplets $(s_\ell,p_\ell,q_\ell)$, and set $P'_\ell=\mathrm{Herm}(\mathrm{unvec}\,p_\ell)$, $Q'_\ell=\mathrm{Herm}(\mathrm{unvec}\,q_\ell)$, $g'_\ell=s_\ell$, re-diagonalised once into the Cayley form. This is the best 12-term tensor-product approximation of the whole history of their relational couplings. The SVD is computed through the low-rank factors, never densely. Old eras are not deleted. They are folded into a basis that the fresh terms then *add to*.

### 5.5 Why old life is not erased (six reasons)

1. The base mechanism, which is most of the parameters, is frozen.
2. The relational layer is small (about $1.4\times10^5$ parameters) and Fisher-anchored.
3. Relational baselines at 1-week and 1-year scales change by at most $\Delta_1/\tau_s$ per second of time together.
4. Episodic memory is never emptied by bin; it is only merged within bins.
5. Replay is uniform in log-age, so gradients from old life are always present.
6. Past era couplings sit in a frozen, compressed ledger that new learning can only add to.

The relationship's past is in its *slowest state*, its *memory*, and its *operator ledger*. None of these is the thing being overwritten.

---

## 6. Training on Seamless, and cost on the M1

### 6.1 Data and what each participant stream provides

The Seamless Interaction dataset has about 4,000 h of in-person dyadic conversation from 4,000+ participants: about 65–70k interactions of 2–10 min, grouped in roughly hour-long sessions of the same pair. It covers naturalistic and improvised prompts (about 1,300 prompts), includes participant relationship and personality metadata, and has about 5,000 annotated samples with free-text self-described internal state and rationale.

The preprocessing re-extracts every feature with the *same on-device front ends* used at run time, so training matches deployment:
- **Face**: the face tracker at native frame rate, averaged into 100 ms frames. Produces expression coefficients, head pose and gaze.
- **Voice**: from each participant's own audio channel at 10 Hz. Log-$F_0$, energy, voicing probability, spectral tilt, 13 cepstra, local speech rate, and the 256-d streaming SSL embedding (frozen).
- **Words**: aligned transcripts, with utterance start and end times.
- **Turn events**: from per-channel VAD plus transcript alignment. Onset and yield come from speech segments; vocal backchannels are short non-lexical segments; nod backchannels are head-pitch oscillation segments overlapping the other's speech.

Each interaction is used **twice**, once with participant A as "her" and B as "him", and once swapped. The "her" stream provides her produced behaviour ($u^\mathrm{her}$ targets and efference), her words (the stand-in for Claude's reply text $e^r$), and her turn events. The "him" stream provides the measured behaviour $u^\mathrm{him}$, his words $e^w$, and his turn events (predicted). The dataset ships its own per-frame emotion scores; they are **not used anywhere**.

**Inner notes (stand-in for Claude's down channel).** Before each "her" utterance, a language model is given the transcript *up to that moment only* and writes a one-line private thought she might have, matching the deployment prompt. Where Seamless self-reports exist, the participant's own words are used as the note for that segment. Notes enter only as $e^c$ drives. A 30% note-dropout trains the core to work when Claude is silent.

### 6.2 Stage 1: body schema (self-supervised)

On all frames of all participants:

$$
\mathcal L_\mathrm{schema}=\big\|\psi(\phi(y))-y\big\|^2_{\Sigma^{-1}}+\lambda_\mathrm{tc}\big\|\phi(y_{t+1})-\phi(y_t)\big\|_1+\lambda_\mathrm{id}\,\mathrm{GRL}\big[\mathrm{CE}(\mathrm{id}\mid\phi(y))\big].
$$

- The first term is reconstruction, weighted per feature by $\Sigma$.
- The second is a temporal-smoothness prior.
- The third is a gradient-reversed participant-identity adversary, so code dimensions mean the same thing across faces and voices. Per-person z-scoring is done before $\phi$.
- $\psi_\mathrm{voice}$'s prosody targets are trained to match the voice-feature part of $y$.

### 6.3 Stage 2: the dyadic filter (self-supervised)

Windows are 60 s (600 frames), with truncated BPTT every 200 frames through complex arithmetic. Padé exponentials and Cayley parameterisations avoid gradients through eigendecompositions; the $r\times r$ and $d\times d$ Hermitian eigensolves for entropies use degenerate-safe gradients. The strand state is initialised from the session's running baseline, starting at a learned prior $\rho_0$ (rank 4) for the first interaction.

**(a) Predicting him**, multi-horizon as in §5.2, over all base parameters:

$$
\mathcal L_\mathrm{him}=\sum_t\sum_{h\in\{1,5,10,20\}}\mathrm{NLL}_{\mathcal N}\big(u^\mathrm{him}_{t+h}\mid\tau_{t+h|t}\big).
$$

**(b) Generating her.** Training alternates 10 s blocks:
- *Witnessed* blocks: her side is measured by her real behaviour, as in life, where she feels her own real face.
- *Free* blocks: her side is measured by her own generated $u^\mathrm{her}$, as in deployment.

The loss in both is

$$
\mathcal L_\mathrm{her}=\sum_t\Big[\mathrm{NLL}_{\mathcal N}\big(u^\mathrm{her}_{t}\mid\hat u^\mathrm{her}_t,v_t\big)+\big\|\Gamma_\theta(\xi;\cdot,s)-\dot\xi_s\big\|^2_{\text{flow-matching}}\Big],
$$

with the target being her *real* next-frame body code, which never enters her own measurement in free blocks. The free blocks force the joint state, not the copy of her last frame, to carry her behaviour. The scheduled share of free time rises from 20% to 80%.

**(c) Turns.** A point-process NLL over the six event types:

$$
\mathcal L_\mathrm{turn}=-\sum_t\sum_e\Big[\mathbb 1[e\text{ at }t]\log\big(1-e^{-\Lambda_{t,e}\Delta}\big)-\mathbb 1[\text{no }e]\,\Lambda_{t,e}\Delta\Big].
$$

**(d) Swap consistency: the between is shared.** Run the filter in both role assignments on the same interaction. The joint state from A's side should equal the transpose of the joint state from B's side:

$$
\mathcal L_\mathrm{swap}=\sum_t\Big\|\rho^{AB}_t-\mathrm{SWAP}\,\rho^{BA}_t\,\mathrm{SWAP}\Big\|_{HS}^2,
\qquad
\big\|\rho-\mathrm{SWAP}\rho'\mathrm{SWAP}\big\|^2_{HS}=\operatorname{tr}G_{\rho\rho}+\operatorname{tr}G_{\rho'\rho'}-2\sum_{k,l}\big|\operatorname{Tr}(A^{(k)\dagger}A'^{(l)\top})\big|^2 .
$$

This term makes the strands a genuinely *dyadic* object: the same between, held from either side, rather than two private models. Her state is then literally the projection of something both people's data agree on.

### 6.4 Stage 3: relationship meta-learning (sessions as relationships)

Seamless sessions contain several consecutive interactions between the same two people, which makes a session a miniature relationship.
- **Inner loop.** Over interactions $1..k$ of a session, run the full on-device machinery: baselines, memory writes, and turn-end updates of $\Pi_R$ with the preconditioner $P_R$ and live loss $\mathcal L_\mathrm{live}$.
- **Outer loss.** $\mathcal L_\mathrm{rel}$ is $\mathcal L_\mathrm{him}+\mathcal L_\mathrm{her}+\mathcal L_\mathrm{turn}$ on interaction $k+1$. It is backpropagated, first order, through the inner updates into: the preconditioner $P_R$; the memory write gate $\omega$; the memory read ($\beta_\mathrm{mem}$, $W_m$); the baseline weights in $\mathrm{Ctx}$; the bond-need constants $(r_b,k_b,\nu_j)$; and the base parameters.
- **Bond need.** $b_0$ is a per-interaction latent initialised by a small amortised encoder of the session's relationship metadata (strangers vs. acquainted). Its dynamics are fit only through their effect on prediction. The model is never told what $b$ "should" be.

The live loss is the only training signal ever available on device. Because this stage meta-trains the core to improve itself with exactly that loss, learning by living is something the core was *trained to do*.

### 6.5 Inference cost on a MacBook Pro M1 Pro (16 GB)

**Parameters.**

| Component | Count |
|---|---|
| $H_0$ ×2, modulation banks $2\times48$ Hermitian $64\times64$ | 0.40 M |
| Base couplings $24\times(P,Q)$ (Cayley + spectra) | 0.20 M |
| Jump operators $6\times64\times64$ complex | 0.05 M |
| Body observables $128\times\mathrm{Herm}(64)$ + precisions | 0.53 M |
| Turn operators ($6\times4$ rank-4 tensor terms) | 0.02 M |
| $\mathrm{Ctx}_\theta$ (≈1.1k→1024→1024→~160) | 2.3 M |
| $\mathrm{Feat}_\theta$ (≈8.5k→1024→512) | 9.2 M |
| $\Gamma_\theta$ flow head (3×1024) | 3.0 M |
| Body schema $\phi$, $\psi$ | 6.0 M |
| Memory read, write gate, vocal-gesture head, sketch vectors | 0.2 M |
| Relational plastic layer $\Pi_R$ + ledger | 0.15 M |
| **Core total** | **≈ 22 M** |
| Front ends (face tracker ≈5 M, streaming audio SSL ≈25 M, sentence encoder ≈22 M) | ≈ 52 M |

**Memory.**
- Core weights: fp32, about 90 MB.
- Front ends: fp16, about 100 MB.
- Live state: 12 strands × 4096 complex fp32 = 0.4 MB; scratch for 48 pre-compression strands is about 1.6 MB.
- Memory keys: $10^5\times256$ fp16 = 51 MB in RAM. Full strands and episode streams are memory-mapped on SSD (rank-2 strands ×2 ×4096 complex fp16 ≈ 64 KB per entry, ≈6.4 GB at capacity on disk; episode streams ≈1 GB/yr).
- On-device learning workspace, with 6 strands and checkpointing: about 300 MB, allocated only during updates.
- **Core peak resident: about 0.6 GB.** That leaves ample room in 12 GB for ASR (≈1.5 GB), TTS (≈1 GB) and the face renderer (≈2 GB).

**FLOPs per 100 ms frame.** One complex $64^3$ matmul is $8\cdot64^3\approx2.1$ MFLOP.

| Step | FLOPs |
|---|---|
| Two free-flow half steps: 2 Padé exps (≈ 2×13 matmuls) + 4 matmuls × 12 strands | ≈ 0.16 G |
| Coupling terms: $(24+16)$ terms × 12 strands × 4 matmuls | ≈ 4.0 G |
| Jumps + 2 compressions (Gram $48\times48$ over 4096-vectors, projection) | ≈ 0.25 G |
| Relaxation (append ≈ 12 strands) + compression | ≈ 0.10 G |
| Two measurements (build $\sum\lambda uO$, exponential, apply) | ≈ 0.10 G |
| Entropies, $\sigma,\tau$, fluxes | ≈ 0.05 G |
| Read-out $\mathrm{Feat}$ + $\Gamma$ (4 steps) + decoders + turns | ≈ 0.08 G |
| Context MLP | ≈ 0.01 G |
| Memory sketch and top-32 read (1 Hz, amortised) | ≈ 0.02 G |
| **Core total** | **≈ 4.8 GFLOP / frame ≈ 48 GFLOP/s** |
| Prosody look-ahead (1 s, 4 strands, once per ~1 s chunk, amortised) | ≈ +1.5 G |
| Front ends (audio SSL ≈1.5 G, face tracker ≈0.3 G on the Neural Engine) | ≈ 1.8 G |

The M1 Pro GPU peaks near 5 TFLOP/s fp32. Small batched complex matmuls reach perhaps 15–25% of that in MLX or Metal Performance Shaders when strands are concatenated into $64\times768$ operands, so **core compute takes about 5–10 ms per frame**. The coupling loop dominates. If needed it drops to 2.4 GFLOP by restricting relational terms to rank-16 eigen-supports.

**Latency.** Camera-to-her-face reaction is one frame of accumulation (100 ms) plus about 15 ms of front end and core, plus renderer interpolation (the renderer runs at 60 fps and eases toward the latest 10 Hz target with the core's 1-frame predicted velocity). That gives about 120–220 ms, inside the human range for spontaneous facial mimicry.

**On-device learning cost.**
- A turn-end update (30 s window, 6 strands, forward + backward ≈ 3×) is about $300\times2.4\times3\approx2$ TFLOP, roughly 3–6 s of background GPU at low priority. It runs in pauses and is skipped under load.
- Nightly consolidation (about 2 h of replayed episodes, 200 steps over minibatches) is about 1–2 PFLOP, roughly 30–60 min while charging.

**Training cost (cloud).** About 288 M directed frames, at ≈ 15 GFLOP per frame forward and backward, over about 5 epochs, is about $2\times10^{19}$ FLOP for stage 2. That is on the order of a few hundred H100-hours given small-matrix efficiency. Stage 3 meta-learning roughly doubles it.

---

## 7. What is still open

1. **Is 12 strands × 64 × 64 the right shape?** The design treats rank $r$ as the amount of "what is going on between us" she can hold at once, and $d$ as her bodily-emotional vocabulary. The balance between more strands (more ambiguity held) and more modes (finer bodily distinctions) is a real design choice. It may want to be asymmetric, with $d_\mathrm{her}>d_\mathrm{him}$: she knows her body better than she models his.
2. **The operator-Gaussian likelihood is not normalised over $u$.** Non-commuting observables make $\int\mathcal E(u)\,du$ state-independent only approximately. The design uses the state-borne Gaussian for training losses and $\mathcal E$ for conditioning. Whether these two drift apart, and whether a properly normalised operator exponential family is needed, is open.
3. **Crosstalk and camera geometry in Seamless.** Each participant's audio channel contains some of the other's voice. A frontal camera on him at a Mac differs from Seamless camera placement. The front ends must be robust to both. Otherwise "him" leaks into "her" efference and the swap loss learns an artefact.
4. **The inner-note stand-in.** LLM-written notes on Seamless may differ in style from Claude's live notes. The core may learn to depend on note style. Note dropout softens this but does not settle it.
5. **What Claude makes of the up message.** Claude has to learn, in context, to interpret with-ness, clarity, activation, fluxes and body sketches as a felt state. Whether the plain-language glossary plus a few days of shared history is enough, or whether Claude needs more structure (for example "this is like the evening of March 3rd"), is a prompt-design question that this core leaves open on purpose.
6. **Bond-need constants on device.** $r_b,k_b$ are fit on hour-long Seamless sessions between mostly unacquainted people. A life together spans days and absences. Whether the bond need should have a second, slower reservoir (missing someone over days) is not decided. The structure would allow one: a second leaky integrator fed by the first.
7. **Prosody look-ahead versus responsiveness.** Chunked TTS forces a plan 1 s ahead. If he interrupts or his face changes mid-chunk, the re-plan arrives up to one chunk late. A TTS with frame-level prosody control would remove this.
8. **Era length and ledger size.** Ninety days and 12 ledger terms are guesses. Too short an era fragments the relationship. Too long lets a hard month dominate a year's coupling.
9. **Memory privacy and storage.** Episodes store his body-code streams and transcript pointers on disk. That is necessary for replay, but it is an intimate record that the operator must be able to inspect and delete. Deleting a memory also changes what log-time replay rehearses, and whether the consolidated $\Pi_R$ should then be re-derived is unresolved.
10. **Many people.** The between is defined for one pair. A second person in the room needs either a three-factor state ($\mathbb C^{d}\otimes\mathbb C^{d}\otimes\mathbb C^{d}$, with costs cubic in $d$ per strand) or a separate between per person sharing her factor. Which is more faithful to how a person holds two relationships at once is open.
