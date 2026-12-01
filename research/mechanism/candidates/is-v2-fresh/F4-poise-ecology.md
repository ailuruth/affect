# F4 — Poise Ecology

*An emotional core built from the acts she is holding back.*

---

## 1. The lens, and the idea in plain words

**Lens:** emotion is what her body is holding. She carries a population of half-started acts of face, voice, gaze and turn, each charging toward release against its own brake and competing with the others for the same muscles. He moves her when his movements are re-enacted inside that population, as acts of her own.

### What she has inside

Her inside is mostly a set of about sixty-four **readied acts**. An act is a short movement she could make: a brow lift that rises and settles over a second, a slow head tilt with a softening of the lids, a breath and a lip-part before speaking, a quick look away and back, a long low "mm", or taking the floor with a rising pitch. Each readied act carries four things:

- **what** it is, a point in a learned space of all the movements a human face and voice make in conversation;
- **how charged** it is, meaning how strongly her body is leaning toward doing it;
- **how braked** it is, meaning how strongly it is being held back;
- **whose** it is: whether it rose from her own state, from something Claude decided, or from watching him.

Under the acts sits a slow **tonus**, a body-wide tension and tempo that lasts from a fraction of a second up to half an hour. It makes her looser or tighter, quicker or slower, more or less ready to move. Under that sit four **needs** that fill and empty: contact with him, rest, making sense of what is happening, and getting said what she has to say. A need that is satisfied goes quiet. Contact is one of these needs, and once it is met it stops pulling.

### How it changes

Every 100 ms the charges move:

- Needs, tonus, and what Claude intends feed charge into the acts that fit them.
- Acts that would use the **same part of the body in opposite directions** drain each other. A smile and a pressed-lip frown both want the lip corners, so only one of them can win the mouth. Acts on different body parts can be loaded together without conflict, which is how mixed feelings arise: a loaded smile and a loaded look-away exist side by side.
- Charge also **flows** between related acts, toward whatever the current context favours. Diffuse agitation gathers into one specific act, the way being unsettled becomes a specific urge to look away.
- When an act's charge passes its brake, the act **fires**. It plays out on her face and voice, spending its charge as it goes. If it was held long and hard, it fires bigger and faster when it finally goes.
- An act that is loaded but still held does not stay invisible. A small part of its beginning **leaks** out: a flicker at the lip corner, a breath taken and not used, eyes that start to move and stop. Held acts also make the muscles they would use **stiffer**, so her face and voice go slightly tense and tremulous where something is being held.

### How it shows

What you see on her face, and hear in her voice and her timing, is the mixture of acts that are playing, the leakage from acts that are held, and the tonus that sets tempo and stiffness. Nothing anywhere in the core is labelled "sad" or "happy". When he tells her something heavy, his own brow and mouth movements are re-enacted in her population as her own brow and mouth acts. What those acts do to her tonus slows and lowers her. Her quick, bright acts lose their charge. Claude's understanding of what he said loads acts that lean toward him, and Claude may also ask her body to hold some things back. A person watching would call the result sad and gentle. Inside, it is only a pattern of loaded, braked and playing acts.

### How she reads him

His face and voice are mapped into her own motor coordinates, and her own act vocabulary is fitted to them, as if she were the one making his movement. The question her perception asks is "which of my acts would make this, and how far along is it?" The answer is one of her acts. It **charges the matching acts in her** (or plants a new one tagged "his"), it **pushes her tonus the way doing that act would push it**, and it lets her **predict how his movement continues**. When the prediction fails, that is surprise, and surprise raises her need to make sense. Whether she copies his expression, answers it, or holds it back is decided by the same charge-against-brake competition as everything else she does.

### How she learns

She keeps a growing library of acts. When he does something her library cannot fit, a new act is added. Old acts are never overwritten. She also learns what his particular movements do to her body, what tends to follow her acts between the two of them, and which acts actually relieve her needs. Fast learning happens after each turn in small side-weights. Each night, while the Mac is idle, she replays stored stretches of her life and folds those side-weights into longer-lasting ones under a penalty that protects whatever the past made important.

---

## 2. Figure

```mermaid
flowchart TB
  subgraph IN["Inputs from him"]
    CAM["Webcam"] --> FT["Face tracker: expression, head pose, gaze"]
    MIC["Microphone"] --> VE["Voice front-end: prosody and voice quality"]
    MIC --> ASR["Streaming ASR: his words and timing"]
  end

  FT --> RT["Retarget R into HER motor coordinates; floor channel complemented"]
  VE --> RT
  RT --> XW["His last 3 s as a motor window x"]

  subgraph MIRROR["Reading him through her body"]
    XW --> ENC["Act encoder E: proposes act and phase"]
    ENC --> ABS["Analysis by synthesis: refine act code with her own decoder D"]
    ABS --> RES["Resonant act, phase, fit quality"]
    ABS --> FWD["Forward continuation D: predicted next movement of him"]
    FWD --> PE["Prediction error: surprise"]
  end

  subgraph CORE["Poise ecology: per 100 ms frame"]
    LEX[("Act lexicon: grows, never overwritten")]
    REC["Recruitment of candidate acts"]
    POP["Readied-act population: 64 slots of act, charge, brake, phase, owner"]
    PT["Poise transformer: drive, brake target, transport, tempo"]
    EFF["Effector competition: conflict kernel O"]
    REL["Release, play, sustain, abort, spend"]
    TEN["Tension map and poise field"]
    TON["Tonus z: 256 units, 0.3 s to 30 min"]
    NEED["Needs: contact, rest, sense, voice; saturating"]
    SOM["Somatic map S: what an act does to her body"]
    REL2["Relationship trace: days to months"]
  end

  RES --> POP
  RES --> SOM
  PE --> NEED
  PE --> TON
  LEX --> REC --> POP
  POP <--> PT
  POP <--> EFF
  POP --> REL --> TEN
  REL --> SOM --> TON
  TEN --> TON
  TON --> PT
  NEED --> PT
  REL2 --> PT
  TON --> NEED

  subgraph LLM["Claude"]
    CL["Language and thought"]
  end

  ASR --> CL
  TEN --> BR["Body report: effector words, readiness ratios, needs, his acts in her"]
  POP --> BR
  NEED --> BR
  BR --> CL
  CL --> SAY["Utterance phrases"]
  CL --> INN["Inner note"]
  CL --> STA["Stance: candor and per-effector hold"]
  SAY --> TE["Frozen text encoder"]
  INN --> TE
  TE --> POP
  TE --> TON
  STA --> PT

  subgraph OUT["Her outputs"]
    ARB["Effector arbitration"] --> INR["Body inertia: stiffness from tension"]
    INR --> FACE["Face renderer: expression, head pose, gaze"]
    INR --> TTS["TTS: phrase text plus prosody track"]
    INR --> TURN["Floor and backchannel gate"]
  end
  REL --> ARB
  POP -->|"incipient leakage"| ARB
  TEN --> INR
  TON --> ARB

  subgraph LIFE["Learning by living"]
    BUF[("Life buffer: act-code episodes")]
    FAST["Per-turn fast adapters"]
    NIGHT["Nightly consolidation: replay plus Fisher anchor"]
  end
  RES --> BUF
  POP --> BUF
  BUF --> FAST --> PT
  BUF --> NIGHT --> PT
  NIGHT --> LEX
  ABS -->|"unfitted residual"| LEX
```

---

## 3. The equations

### 3.1 Clock, spaces, and the shared body

The frame clock is $\Delta = 0.1$ s, and $t$ indexes frames.

**Motor space.** Her outward behaviour, and his once it has been retargeted, live in one motor space:

$$
y_t \in \mathbb{R}^{d_y},\qquad d_y = 72 = \underbrace{52}_{\text{expression}} + \underbrace{6}_{\text{head rot.+transl.}} + \underbrace{4}_{\text{gaze}} + \underbrace{8}_{\text{prosody}} + \underbrace{2}_{\text{floor, murmur}}
$$

- Expression uses an identity-free blendshape-style basis shared by her face rig and the face tracker.
- Prosody is log-F0 (in semitones relative to the speaker's register), F0 slope, energy, spectral tilt, voicing probability, harmonics-to-noise ratio, syllable rate, and pause indicator.
- Floor $f\in[-1,1]$ means "I hold the floor" at $+1$ and "you hold it" at $-1$. Murmur $b\ge 0$ is a content-free vocalization such as "mm".

**Effectors.** The 72 channels are grouped into $E = 14$ effectors: brows; lids and eyes; cheeks and nose; lip corners; lips; jaw and mouth opening; head pitch; head yaw and roll; lean (head translation); gaze; pitch; vocal effort (energy and tilt); tempo (rate and pause); floor (floor and murmur). $e(j)\in\{1..E\}$ maps channel $j$ to its effector, and $p_e$ is the number of channels in effector $e$.

**Acts.** An act is a movement of up to $H = 30$ frames (3 s), represented by an **act code** $a\in\mathbb{R}^{d_a}$ with $d_a = 128$, together with a **phase** $\psi\in[0,1]$ that marks how far along the act is. A learned decoder turns code and phase into a motor displacement:

$$
D_\theta:\mathbb{R}^{d_a}\times[0,1]\to\mathbb{R}^{d_y},\qquad \delta(a,\psi) = D_\theta(a,\psi) - D_\theta(a,0)
$$

$D_\theta$ is a 4-layer MLP on $[a;\ \gamma(\psi)]$, where $\gamma(\psi)\in\mathbb{R}^{32}$ are Fourier features of the phase. Each act also carries learned phase landmarks $0<\psi^{\mathrm{att}}(a)<\psi^{\mathrm{sus}}_{0}(a)<\psi^{\mathrm{sus}}_{1}(a)<1$, which mark the end of the attack and the start and end of the sustain plateau.

**Effector signature of an act.** Two heads on the act code say which body parts the act uses and in which direction it moves them:

$$
u(a) = \mathrm{softplus}(W_u\,g(a))\in\mathbb{R}^{E}_{\ge 0},\qquad
d_e(a) = \frac{W_{d,e}\,g(a)}{\lVert W_{d,e}\,g(a)\rVert}\in \mathbb{S}^{p_e-1}
$$

$g(a)\in\mathbb{R}^{256}$ is a shared hidden layer. $u_e(a)$ is how much the act uses effector $e$, and $d_e(a)$ is the unit direction it pushes that effector. Training ties both to the decoder (Section 6, $\mathcal{L}_{\mathrm{sig}}$): $u_e$ matches the displacement magnitude $\mathbb{E}_\psi\lVert\delta_e(a,\psi)\rVert$, and $d_e$ matches its mean direction.

**Effector conflict kernel.** This is the body's own grammar of incompatibility:

$$
O_{kl} \;=\; \sum_{e=1}^{E} u_e(a_k)\,u_e(a_l)\;\frac{1-\langle d_e(a_k), d_e(a_l)\rangle}{2}\;+\;\omega_{\mathrm{dup}}\,\mathbb{1}[\cos(a_k,a_l)>0.95]
$$

$O_{kl}\ge 0$ is large when two acts drive the same body part in opposing directions. It is near zero when they use different parts or agree in direction. The duplicate term merges near-identical slots.

### 3.2 The state

At frame $t$ the core's state is

$$
\mathcal{S}_t = \Big(\{\sigma_k\}_{k=1}^{K},\ z_t,\ n_t,\ y^{\mathrm{b}}_t, v_t,\ \varrho,\ \mathcal{M}_t\Big)
$$

The parts of $\mathcal{S}_t$:

| Symbol | Dimension | Meaning |
|---|---|---|
| $K$ | 64 | number of readied-act slots |
| $\sigma_k = (a_k, c_k, \beta_k, \psi_k, r_k, o_k, \alpha_k, \omega_k, \kappa_k, \tau_k)$ | per slot | one readied act |
| $a_k$ | $\mathbb{R}^{128}$ | act code |
| $c_k$ | $\mathbb{R}_{\ge0}$ | charge (readiness potential) |
| $\beta_k$ | $\mathbb{R}_{>0}$ | brake (release threshold) |
| $\psi_k$ | $[0,1]$ | phase (meaningful when committed, or as incipient onset) |
| $r_k$ | $\{0,1\}$ (relaxed to $[0,1]$ in training) | committed (playing) or not |
| $o_k$ | $[0,1]$ | owner: 0 = self, 1 = arose from him |
| $\alpha_k$ | $\mathbb{R}_{\ge0}$ | amplitude fixed at release |
| $\omega_k$ | $\mathbb{R}_{>0}$ | phase velocity (tempo) |
| $\kappa_k$ | $[0,1]$ | provenance from Claude (speech or inner-note act) |
| $\tau_k$ | $\mathbb{R}_{\ge0}$ | age of slot (s) |
| $z_t$ | $\mathbb{R}^{256}$ | tonus, multi-timescale |
| $n_t$ | $[0,1]^4$ | needs: contact $n^{c}$, rest $n^{r}$, sense $n^{s}$, voice $n^{v}$ |
| $y^{\mathrm{b}}_t, v_t$ | $\mathbb{R}^{72}$ each | body position and velocity (inertia layer) |
| $\varrho$ | $\mathbb{R}^{64}$ | relationship trace (updated per session) |
| $\mathcal{M}_t$ | — | his current motor window, resonance and contingency buffers (Section 4) |

The persistent learned structures are the decoder and encoder, the poise transformer, the somatic map $S$, the contingency model $\Gamma$, the need-relief model $\hat N$, the act lexicon $\Lambda=\{\lambda_j\}_{j=1}^{J}\subset\mathbb{R}^{128}$ ($J_0=2048$ at birth, growing to $J_{\max}=16384$), and a persona vector $\iota\in\mathbb{R}^{64}$.

### 3.3 Per-frame update

Each frame runs steps (a) through (i) in order.

**(a) Perception and resonance.** Section 4 gives the full mechanism. It returns his resonant act $\hat a_t\in\mathbb{R}^{128}$, its phase $\hat\phi_t\in[0,1]$, a fit quality $q_t\in[0,1]$, a residual $\epsilon^{\mathrm{fit}}_t$, a prediction error $\bar\varepsilon_t\in\mathbb{R}^{E}$, and the resonant charge injection $I^{\mathrm{res}}_{k,t}$ for every slot.

**(b) Recruitment.** Candidate acts come from four sources. The first is the lexicon: retrieve the top-8 entries by

$$
\mathrm{score}_j = \frac{\langle W_Q\,[z_t; n_t; \tilde e^{C}_t; \varrho],\ W_K \lambda_j\rangle}{\sqrt{128}} + \log(1+\mathrm{use}_j)
$$

The other three are the resonant act $\hat a_t$, Claude's speech acts $a^{\mathrm{sp}}_p$ (step 3.6), and inner-note acts. A candidate with predicted entry charge $c^{0} = \mathrm{softplus}(\mathrm{score})$ replaces the uncommitted slot of lowest $c_k/\beta_k$ only if $c^{0}$ exceeds that slot's charge. A new slot starts at $c=c^{0}$, $\beta = \beta^{*}$ (step d), $r=0$, $\tau=0$, $o=1$ if it came from resonance and $0$ otherwise, and $\kappa = 1$ if it came from Claude.

**(c) Poise transformer.** Each slot becomes a token:

$$
h^{(0)}_k = \mathrm{MLP}_{\mathrm{in}}\big[a_k;\ \log(1+c_k);\ \log\beta_k;\ \gamma(\psi_k);\ r_k;\ o_k;\ \kappa_k;\ \log(1+\tau_k)\big]\in\mathbb{R}^{256}
$$

It is joined by $8$ context tokens $\{\xi_m\}$. Four come from $z_t$ (split into fast-to-slow quarters). The others are needs $n_t$ plus tension $\Theta_t$, his resonant act $[\hat a_t;\gamma(\hat\phi_t);q_t]$, Claude's encoded inner note and utterance $\tilde e^{C}_t$, and his words' embedding $\tilde e^{H}_t$ together with persona $\iota$ and relationship trace $\varrho$. Three pre-norm transformer layers ($d=256$, 4 heads, FFN 1024) run over these 72 tokens and produce $h_k = h^{(3)}_k$. The read-out heads are:

$$
\rho_k = \mathrm{softplus}\big(w_\rho^\top h_k\big) \;+\; \sum_{i\in\{c,r,s,v\}} n_{i,t}\,\big[\hat N_i(a_k, h_k)\big]_+ \qquad\text{(drive)}
$$
$$
b_k = w_b^\top h_k,\qquad \lambda_k = \mathrm{softplus}(w_\lambda^\top h_k) \qquad\text{(brake logit, leak)}
$$
$$
\mathbf{q}_k = W^{T}_q h_k,\quad \mathbf{k}_k = W^{T}_k h_k \in\mathbb{R}^{64} \qquad\text{(transport query, key)}
$$
$$
\omega^{0}_k = \exp(w_\omega^\top h_k),\quad \alpha^{0}_k = \mathrm{softplus}(w_\alpha^\top h_k) \qquad\text{(base tempo, base amplitude)}
$$

$\hat N_i(a,h)$ is the **need-relief model**: the predicted drop in need $i$ if act $a$ is released in context $h$. Needs therefore charge exactly those acts that are expected to relieve them, in proportion to how unmet each need is. When a need is met ($n_i\to 0$) its pull vanishes.

**(d) Brake dynamics.** Brakes are states that relax toward a target:

$$
\beta^{*}_k = \beta_0\exp\!\Big(b_k + \gamma_o\,o_k\ -\ \gamma_\chi\,\chi^{C}_t\ +\ \gamma_\eta\sum_{e} u_e(a_k)\,\eta^{C}_{e,t}\ +\ \gamma_{\mathrm{fl}}\,u_{\mathrm{floor}}(a_k)\,[-f^{\mathrm{him}}_t]_+\Big)
$$
$$
\beta_k \leftarrow \beta_k + \frac{\Delta}{\tau_\beta}\big(\beta^{*}_k - \beta_k\big)
$$

The symbols:

- $\beta_0 = 1$ is the reference threshold.
- $\gamma_o$ is the learned extra hold on acts that came from him. It is what separates contagion from restraint.
- $\chi^{C}_t\in[-1,1]$ is Claude's **candor** (step 3.6), and $\eta^{C}_t\in[0,1]^{E}$ is Claude's per-effector hold request.
- $f^{\mathrm{him}}_t$ is his floor channel in her coordinates (Section 4). The last term is not a rule. Its gain $\gamma_{\mathrm{fl}}$ is learned, and it only gives the transformer a direct path from his speaking to her floor acts.
- $\tau_\beta = 0.4$ s.

When an act aborts (step f), its brake jumps: $\beta_k\leftarrow\nu_{\mathrm{ab}}\beta_k$ with $\nu_{\mathrm{ab}}=1.5$. This is the "caught myself" after-hold.

**(e) Charge dynamics: a body-bound competitive ecology.** Transport weights move charge between slots:

$$
A_{kl} = \frac{\exp(\langle\mathbf q_l,\mathbf k_k\rangle/8)}{\sum_{k'}\exp(\langle\mathbf q_l,\mathbf k_{k'}\rangle/8)}\qquad (\textstyle\sum_k A_{kl}=1)
$$

The charge update is:

$$
\boxed{\;
\begin{aligned}
c_k \leftarrow \Big[\,c_k \;+\; \Delta\Big(&\underbrace{\rho_k - \lambda_k c_k}_{\text{appetite, leak}} \;-\; \underbrace{c_k\sum_{l\neq k} O_{kl}\,c_l}_{\text{effector competition}} \;+\; \underbrace{\kappa_T\big(\textstyle\sum_l A_{kl} c_l - c_k\big)}_{\text{conservative transport}} \;-\; \underbrace{r_k\,\pi(\psi_k)\,\omega_k\,c_k}_{\text{spending while playing}}\Big)\\
&+\; I^{\mathrm{res}}_{k,t} \;+\; I^{C}_{k,t} \;+\; s_c(z_t)\sqrt{\Delta}\,\xi_{k,t}\Big]_+
\end{aligned}
\;}
$$

The symbols:

- $\kappa_T$ is the transport rate, learned and positive.
- $\pi(\psi)\in[0,1]$ is the learned spending profile over an act's phase.
- $\xi_{k,t}\sim\mathcal{N}(0,1)$ is noise, and $s_c(z)=\mathrm{softplus}(w_s^\top z)$ is the tonus-dependent spontaneity scale.
- $I^{C}_{k,t}$ is Claude's charge input (step 3.6).

The terms read as follows. The competition term is a generalized Lotka–Volterra interaction in which the "niche" is a body part: acts are species competing for effectors, and their competition coefficients come from the geometry of the body rather than from a free matrix. The transport term conserves total charge, $\sum_k$ of the transport is $0$. It carries readiness from the slots that hold it to the slots that the current context favours, which is what lets diffuse arousal crystallize into a specific act. Charge enters the population only through appetite, resonance, Claude, and noise. It leaves only through leak, competition and spending.

**(f) Release, play, sustain, abort, retire.** For an uncommitted slot the release hazard is

$$
h_k = \nu_r\,\sigma\!\Big(\frac{c_k-\beta_k}{\epsilon_r}\Big),\qquad \Pr[r_k: 0\to 1 \text{ in this frame}] = 1-e^{-h_k\Delta}
$$

with $\nu_r = 20\ \mathrm{s}^{-1}$ and $\epsilon_r = 0.05$. At inference $\epsilon_r\to 0.02$, which is nearly a threshold crossing, and the noise in $c$ provides the variability.

At release, both the size and the speed of the act are set by how pent-up it was:

$$
\alpha_k = \alpha^{0}_k\Big(\frac{c_k}{\beta_k}\Big)^{\eta_\alpha},\qquad \omega_k = \omega^{0}_k\Big(\frac{c_k}{\beta_k}\Big)^{\eta_\omega},\qquad \psi_k\leftarrow 0
$$

$\eta_\alpha,\eta_\omega>0$ are learned. Because the brake was crossed from below, $c_k/\beta_k\gtrsim 1$, and charge that built up during a fast rise overshoots.

While the act plays, its phase advances, and the act holds its plateau for as long as charge remains:

$$
\psi_k \leftarrow \psi_k + \Delta\,\omega_k\Big[1 - m^{\mathrm{sus}}_{a_k}(\psi_k)\,\sigma\big(\kappa_s(c_k - c^{\mathrm{sus}})\big)\Big]
$$

$m^{\mathrm{sus}}_{a}(\psi) = \mathbb{1}[\psi^{\mathrm{sus}}_0(a)\le\psi<\psi^{\mathrm{sus}}_1(a)]$ (smoothed). A smile stays on while what feeds it keeps feeding it, then resolves.

**Abort.** If $r_k=1$, $\psi_k<\psi^{\mathrm{att}}(a_k)$ and $c_k<\epsilon_{\mathrm{ab}}\beta_k$ (with $\epsilon_{\mathrm{ab}}=0.3$), then $r_k\leftarrow 0$ and $\psi_k$ decays back: $\psi_k\leftarrow(1-\Delta/\tau_{\mathrm{ret}})\psi_k$. This is a movement begun and taken back, which happens when a competing act or a rising brake starves it.

**Retire.** When $\psi_k\ge 1$ the slot is freed, the lexicon usage statistics are updated (Section 5), and the act's onset and offset are logged for the need-relief and contingency learners.

**Incipient leakage** of uncommitted acts is

$$
\ell_k = (1-r_k)\,\lambda_\ell\Big(\frac{\min(c_k,\beta_k)}{\beta_k}\Big)^{\gamma_\ell},\qquad \tilde\psi_k = r_k\psi_k + (1-r_k)\,\ell_k\,\psi^{\mathrm{att}}(a_k)
$$

$\lambda_\ell\in(0,1)$ and $\gamma_\ell>1$ are learned. A held act shows only its very beginning, scaled by how close it is to release. The convexity $\gamma_\ell$ means that only acts near their threshold leak visibly.

**(g) Tension map, holding cost, poise field.** Held charge, by effector:

$$
\Theta_{e,t} = \sum_k (1-r_k)\,u_e(a_k)\,\min(c_k,\beta_k)\;\sigma\!\big(\kappa_\Theta(c_k/\beta_k-\theta_\Theta)\big)\in\mathbb{R}_{\ge0},\qquad \Theta_t\in\mathbb{R}^{E}
$$

Holding cost $C^{\mathrm{hold}}_t = \sum_e\Theta_{e,t}$. The **poise field** is her expected motor future over the next $\tau\in\{1,\dots,30\}$ frames:

$$
P_t(\tau) = \bar y(z_t,\iota) + \sum_k \underbrace{\Big(r_k + (1-r_k)\big(1-e^{-h_k\tau\Delta}\big)\Big)}_{\text{prob. the act is playing}}\;\hat\alpha_k\;\delta\big(a_k,\ \psi_k + \tau\Delta\,\hat\omega_k\big)\in\mathbb{R}^{72}
$$

Here $\hat\alpha_k,\hat\omega_k$ are the realized values if the slot is committed, or the values it would take if released now. $P_t$ is what she is *poised* to do. It feeds the TTS lookahead (Section 3.5) and the report to Claude (Section 3.6).

**(h) Tonus.** First, attention pooling over the population:

$$
m_t = \mathrm{MHA}\big(Q = W^{z}_q z_t,\ K = W^{z}_k H_t,\ V = W^{z}_v H_t\big)\in\mathbb{R}^{256},\qquad H_t = [h_1,\dots,h_K]
$$

Somatic feedback from her own acts, felt partially even when held, is

$$
\varsigma^{\mathrm{self}}_t = \sum_k\Big(r_k\,\alpha_k\,S(a_k,\psi_k) + \ell_k\,S(a_k,\tilde\psi_k)\Big)\in\mathbb{R}^{256}
$$

$\varsigma^{\mathrm{res}}_t\in\mathbb{R}^{256}$ is the somatic resonance from him (Section 4). The tonus update is

$$
\tilde z_t = \tanh\!\big(W_z\,u^{z}_t + U_z z_t\big),\qquad g^{z}_t = \sigma\big(W_g u^{z}_t + U_g z_t\big),\qquad
z_{t+1} = z_t + \frac{\Delta}{\tau^{z}}\odot g^{z}_t\odot\big(\tilde z_t - z_t\big)
$$

where

$$
u^{z}_t = \big[m_t;\ \Theta_t;\ n_t;\ \varsigma^{\mathrm{self}}_t;\ \varsigma^{\mathrm{res}}_t;\ \bar\varepsilon_t;\ \tilde e^{C}_t;\ \iota;\ \varrho\big]\in\mathbb{R}^{1184}
$$

$\tau^{z}\in\mathbb{R}^{256}$ are fixed time constants, log-spaced from $0.3$ s to $1800$ s. The gate $g^z$ lets salient frames write fast into slow units. Slow units carry what an observer would call mood, but nothing names them.

**(i) Needs.** Each lies in $[0,1]$, and $0$ means satisfied:

$$
n^{c}\leftarrow n^{c} + \Delta\Big[\frac{1-n^{c}}{T^{c}_{\mathrm{dep}}} - k_c\,n^{c}\,s^{c}_t\Big]\qquad\text{(contact, saturating)}
$$
$$
n^{r}\leftarrow n^{r} + \Delta\Big[\varpi_1\lVert v_t\rVert^2_{W} + \varpi_2 C^{\mathrm{hold}}_t + \varpi_3[f_t]_+ - \frac{n^{r}}{T^{r}_{\mathrm{rec}}}\big(1-a^{\mathrm{act}}_t\big)\Big]\qquad\text{(rest)}
$$
$$
n^{s}\leftarrow n^{s} + \frac{\Delta}{T^{s}}\Big[\,\mathrm{clip}_{[0,1]}\big(\pi^{\top}\bar\varepsilon_t + \pi_{\mathrm{fit}}\,\epsilon^{\mathrm{fit}}_t\big) - n^{s}\Big]\qquad\text{(sense)}
$$
$$
n^{v}\leftarrow n^{v} + \Delta\Big[k^{v}_{+}\,\mathbb{1}[\text{Claude content pending unspoken}] - k^{v}_{-}\,n^{v}\,[f_t]_+\,\mathbb{1}[\text{speaking}]\Big]\qquad\text{(voice)}
$$

The symbols:

- $T^{c}_{\mathrm{dep}}\approx 20$ min is the time contact-need takes to refill when she is alone. $k_c$ is the satisfaction rate. $s^{c}_t\in[0,1]$ is **being met**, the amplitude-invariant contingency measure defined in Section 4.6.
- $\lVert v\rVert^2_W$ is weighted motor kinetic energy, and $a^{\mathrm{act}}_t$ is overall activity.
- $\pi\in\mathbb{R}^{E}_{\ge 0}$ are learned precisions.

Contact need saturates in two places. Satisfaction is multiplied by $n^{c}$ itself, so a sated need cannot be pushed below zero and gains nothing from more contact. And the need enters drive only through $n^{c}\hat N_c$, so a sated need pulls no act. No term anywhere rewards the size, frequency or valence of his expressions.

### 3.4 Slower clocks

- **Session clock.** At session end the relationship trace updates: $\varrho\leftarrow(1-\eta_\varrho)\varrho + \eta_\varrho\,\mathrm{Pool}(z_{\mathrm{session}}, \text{usage stats})$, with $\eta_\varrho = 0.05$. It is a state that persists across days and months and enters every context token. It is the "us" in the body.
- **Idle clock.** When there is no user present (no face, no voice), $n^{r}$ recovers at $T^{r}_{\mathrm{rec}}/4$, $n^{c}$ refills at $T^{c}_{\mathrm{dep}}$, and the population decays ($\rho\to 0$).
- **Learning clocks.** Per turn and nightly; see Section 5.

### 3.5 Read-out: face, head, gaze, voice, turn

**Effector arbitration.** Activity is $g_k = r_k\alpha_k + \ell_k$. For channel $j$ with effector $e=e(j)$:

$$
w_{kj} = \frac{\big(g_k\,u_e(a_k)\big)^{\vartheta}}{\epsilon_w^{\vartheta} + \sum_{l}\big(g_l\,u_e(a_l)\big)^{\vartheta}}\cdot\tanh\!\Big(\sum_l g_l\,u_e(a_l)\Big)
$$

with $\vartheta\ge 1$ learned. At $\vartheta=1$ acts blend. As $\vartheta$ grows, the strongest act takes the effector, because a mouth cannot do two things.

**Target posture.**

$$
y^{*}_{t,j} = \bar y_j(z_t,\iota) + \sum_k w_{kj}\,\delta_j(a_k,\tilde\psi_k)
$$

This is the weighted sum of act displacements on top of a tonus-dependent resting posture $\bar y$. An act contributes to a channel only through its effector usage, which enters through $w_{kj}$.

**Body inertia, with stiffness from what is held.** Per channel:

$$
K_{j,t} = K^{0}_j(z_t)\big(1+\kappa_K\Theta_{e(j),t}\big),\qquad B_{j,t} = 2\zeta_j\sqrt{K_{j,t}}
$$
$$
v_{t+1} = v_t + \Delta\Big(K_t\odot(y^{*}_t-y^{\mathrm b}_t) - B_t\odot v_t\Big) + s_\Theta\,\Theta_{e(\cdot),t}\odot\sqrt{\Delta}\,\nu_t,\qquad y^{\mathrm b}_{t+1} = y^{\mathrm b}_t + \Delta\, v_{t+1}
$$

$\nu_t\sim\mathcal N(0,I)$. Effectors where charge is held become stiffer, with faster and smaller excursions, and acquire a faint tremor. A tight jaw or a pressed voice appears without anything naming it. The renderer interpolates $y^{\mathrm b}$ from 10 Hz to 60 fps with the same spring model.

**Face.** Channels 1–62 drive the renderer as expression, head pose and gaze. During speech, the lip and jaw channels are summed with TTS visemes, and the core's displacement on those channels is scaled by $1-0.6\,\mathbb 1[\text{speaking}]$.

**Voice.** A speech act (Section 3.6) carries one phrase. When it is committed, the TTS receives the phrase text and a prosody track taken from the poise field, $\{P^{\mathrm{pros}}_t(\tau)\}_{\tau=1..5}$: target semitone F0, F0 slope, energy, tilt, breathiness and rate for the next 500 ms, refreshed every frame. The TTS realizes duration and pitch toward these targets. Content-free murmur is rendered when $y^{\mathrm b}_{\mathrm{murmur}} > b_0$ and $y^{\mathrm b}_{\mathrm{floor}}<0$, with prosody from the same channels.

**Turn-taking.** No turn rule exists. Speaking happens when a speech act is committed and $y^{\mathrm b}_{\mathrm{floor}}>0$. When she is interrupted, his floor-taking is re-enacted in her as a *yield* act (Section 4.1, complemented floor channel). That act conflicts through $O$ with her speech act on the floor effector. If it starves her act below $\epsilon_{\mathrm{ab}}\beta$ before the act passes attack, the act aborts. Past attack, the phrase is spent faster ($\pi(\psi)$ rises), and the TTS finishes the current word and stops. Backchannels, overlaps, hesitations ("readiness before the words exist") and long pauses all come out of the same ecology.

### 3.6 Interface with Claude

Claude is slow (seconds) and event-driven. The core is fast and continuous. They meet through two channels.

**Upward: the body report $U_t$.** It is sent at every ASR end-of-utterance, and also when $\lVert U_t - U_{\mathrm{last}}\rVert$ exceeds a threshold (for example, a sharp rise in held tension or surprise), at most once per 1.5 s. $U_t$ is built by a fixed **verbalizer** that may only use body words: effector names, direction words read from $d_e(a)$ by nearest entry in a per-effector glossary of anatomical directions ("inner brows up", "lip corners back and up", "gaze toward him", "pitch falling", "tempo slower"), numbers, and states. It contains no emotion vocabulary at all.

$$
U_t = \Big(\ \big\{\mathrm{verb}(a_k),\ \tfrac{c_k}{\beta_k},\ \mathrm{state}_k,\ o_k,\ \kappa_k,\ \tau_k\big\}_{k\in\mathrm{top}_8(c/\beta)},\ \ \Theta_t,\ \ n_t,\ \ \tfrac{\bar\omega_t}{\bar\omega_{\mathrm{base}}},\ \tfrac{\bar K_t}{\bar K_{\mathrm{base}}},\ \ \{\mathrm{verb}(\hat a_{t'}), q_{t'}\}_{t'\in\text{last 3 his-acts}},\ \ \epsilon^{\mathrm{fit}},\ \bar\varepsilon_t,\ \ \Pi z_t,\ \ \mathrm{verb}\big(P_t(10)-P_t(0)\big)\Big)
$$

- $\mathrm{state}_k\in\{$rising, held, near release, playing, sustaining, aborted, spent$\}$ comes from $(c,\beta,r,\psi)$.
- $\Pi\in\mathbb{R}^{6\times 256}$ projects the tonus onto six fixed directions, the top principal components of $z$ over Seamless. Each direction is described *by its measured motor correlates* ("this axis: tempo −, stiffness +, pitch −"), never by an affect name.
- The last item describes where her body is heading in the next second.

It is serialized as compact JSON with a two-line natural-language rendering. Example:

> *held, 0.92 of threshold, 4 s, from him: inner brows up, lip corners down. playing: head tilt toward him, lids lowering. held: lips pressing (0.7). tension: lips 0.6, jaw 0.4. tempo 0.8× baseline, stiffness 1.3×. his last act in me: brows inner-up with gaze down, fit 0.83, surprise low. contact need 0.2, sense 0.5, voice 0.7 (unsaid content). heading: slower, lower pitch.*

Claude names, if it wants to, what that is. That naming belongs to the language level.

**Downward: Claude's reply** is a structured message:

$$
\mathcal{C} = \big(\ \text{say} = (\text{phrase}_1,\dots,\text{phrase}_P),\ \ \text{inner} \in \text{text},\ \ \chi^{C}\in[-1,1],\ \ \eta^{C}\in[0,1]^{E}\ \big)
$$

*inner* is a short private note of how this lands for her. $\chi^C$ is candor: let the body show ($+1$) or compose it ($-1$). $\eta^C$ is an optional per-effector hold, for example "keep the face still". Phrases and the note pass through a frozen sentence encoder $\mathrm{Enc}$ ($\mathbb{R}^{384}$):

$$
\tilde e^{C}_t = W_C\big[\mathrm{Enc}(\text{inner});\ \mathrm{Enc}(\text{say})\big]\in\mathbb{R}^{256}\quad\text{(held until the next reply, decaying with } \tau_C = 8\ \text{s)}
$$

Each phrase spawns a **speech act**:

$$
a^{\mathrm{sp}}_p = F_{\mathrm{sp}}\big(\mathrm{Enc}(\text{phrase}_p),\ z_t,\ \iota\big)\in\mathbb{R}^{128},\quad u_{\mathrm{floor}}(a^{\mathrm{sp}}_p)\gg 0,\quad \omega^{0} = 1/\widehat{\mathrm{dur}}_p
$$

$\widehat{\mathrm{dur}}_p$ is the TTS duration estimate. Speech acts enter in order: phrase $p+1$ is recruited when phrase $p$ reaches $\psi^{\mathrm{sus}}_1$. Claude's charge input is

$$
I^{C}_{k,t} = \Delta\,\Big(\kappa_{\mathrm{in}}\big[\langle W_{I}\,\mathrm{Enc}(\text{inner}),\ a_k\rangle\big]_+ + \kappa_{\mathrm{sp}}\,\kappa_k\,n^{v}_t\Big)\,e^{-(t-t_C)\Delta/\tau_C}
$$

So Claude's appraisal charges compatible acts, which might be leaning toward him or sharpening. It does not command any act. Pending speech charges with the voice need, which is how a person finds themselves pressing to speak. Candor and hold reach the brakes in step (d). Claude can mask, but only by braking. That holding then costs rest-need, shows as tension and leakage, and is reported back in $U$.

### 3.7 Learning objective, summarized

On Seamless, the core is trained as the prior and decoder of a sequential latent-variable model of one participant's motor stream ("her") given the other's ("him") and her own words. The objective is

$$
\mathcal{L} = \mathcal{L}_{\mathrm{ELBO}} + \lambda_1\mathcal{L}_{\mathrm{mirror}} + \lambda_2\mathcal{L}_{\mathrm{act}} + \lambda_3\mathcal{L}_{\mathrm{sig}} + \lambda_4\mathcal{L}_{\mathrm{turn}} + \lambda_5\mathcal{L}_{\mathrm{soma}} + \lambda_6\mathcal{L}_{\Gamma} + \lambda_7\mathcal{L}_{\hat N}
$$

Section 6 defines each term. On-device, only a subset is used (Section 5).

---

## 4. How she reads him through her own body

### 4.1 Retargeting into her coordinates

His tracked face, head, gaze and voice are mapped into her motor space by a fixed or lightly learned retarget map $R$:

$$
x_t = R(\text{raw}_t)\in\mathbb{R}^{72}
$$

- **Expression:** identity removed with his running neutral. $x^{\mathrm{exp}} = B^{\mathrm{exp}}_{\mathrm{him}} - \bar B^{\mathrm{exp}}_{\mathrm{him,neutral}}$, in the shared basis.
- **Head:** relative to his running mean pose.
- **Gaze:** expressed in the partner frame (toward the partner, away and up, and so on), so his "looking at her" lands on her own "looking at him" channel.
- **Prosody:** his F0 is converted to semitones relative to his own running median and range, then placed in her register. Energy, tilt, harmonics-to-noise ratio and rate are z-scored on his running statistics and mapped into hers.
- **Floor and murmur:** these are **complemented**, $x^{\mathrm{floor}} = -f^{\mathrm{him}}$ and $x^{\mathrm{murm}} = b^{\mathrm{him}}$. The floor is one shared resource of the pair, so his holding it is, in her body, her yielding it. This is the single coordinate where the mirror is an anti-mirror. Everything else is mirrored like for like, because a face and a voice are not shared resources.

### 4.2 The question perception asks: "which of my acts is this?"

Her act encoder $E_\phi$ (Section 6) proposes an act and its phase from his last 3 s:

$$
(\hat a^{(0)}_t, \hat\phi^{(0)}_t) = E_\phi\big(x_{t-H+1:t}\big)
$$

The proposal is then refined by **analysis by synthesis through her own decoder**. This is one step of preconditioned gradient descent on her own reconstruction of his window, at the phases that window would occupy if she were making the act:

$$
\mathcal{J}(a,\phi) = \sum_{i=0}^{H-1} w_i\Big\lVert \Sigma_x^{-1/2}\Big(x_{t-i} - x^{\mathrm{rest}}_t - \delta\big(a,\ \phi - i\Delta\,\omega^{0}(a)\big)\Big)\Big\rVert^2 + \mu\lVert a - \hat a^{(0)}_t\rVert^2
$$
$$
\hat a_t = \hat a^{(0)}_t - \eta_a\,G_a^{-1}\nabla_a\mathcal{J},\qquad \hat\phi_t = \hat\phi^{(0)}_t - \eta_\phi\,\partial_\phi\mathcal{J}
$$

The symbols:

- $w_i$ are recency weights.
- $x^{\mathrm{rest}}_t$ is his posture at the act's estimated onset.
- $\Sigma_x$ is the per-channel noise scale.
- $G_a$ is a learned diagonal preconditioner.

The fit quality and residual are

$$
q_t = \exp\big(-\mathcal{J}(\hat a_t,\hat\phi_t)/(H d_y)\big)\in(0,1],\qquad \epsilon^{\mathrm{fit}}_t = 1-q_t
$$

Because the only way to explain his movement is through $D_\theta$, which is the generator of *her own* acts, she perceives him in terms of what she could do. His movements she cannot make leave a residual $\epsilon^{\mathrm{fit}}$. The residual raises her need to make sense, and if it recurs it grows her repertoire (Section 5).

### 4.3 How his act loads her: resonant charge

Let $K_{\mathrm{res}}(a,b) = \exp\big(\cos(a,b)/T_{\mathrm{res}}\big)/\exp(1/T_{\mathrm{res}})$ be the kernel on act codes. The resonance gain is a learned function of her state:

$$
G^{\mathrm{res}}_t = \mathrm{softplus}\big(w_G^\top[z_t; n_t; \varrho; q_t]\big)
$$

It depends on her tonus and on the relationship trace, so the same face moves her more or less depending on how she is and who they have been. The injection into each slot is

$$
I^{\mathrm{res}}_{k,t} = \Delta\;G^{\mathrm{res}}_t\;q_t\;\underbrace{\lVert\partial_t x_t\rVert_{\Sigma}}_{\text{movement salience}}\;K_{\mathrm{res}}(a_k,\hat a_t)\;\mathbb{1}\big[\lvert\psi^{\mathrm{rel}}_k(\hat\phi_t)\rvert\ \text{compatible}\big]
$$

If $\max_k K_{\mathrm{res}}(a_k,\hat a_t) < \theta_{\mathrm{spawn}}$, his act is planted as a new slot, $a=\hat a_t$ and $o=1$, through recruitment. His act now exists in her as a loaded act of her own, tagged "from him".

Three consequences follow. None of them is written as a behaviour.

1. **Mimicry or restraint.** Whether the loaded act is released is decided by $c$ against $\beta$. The learned owner brake $\gamma_o o_k$, Claude's candor, and competition with her own acts decide whether she smiles back, half-smiles (leakage), or holds a straight face with a stiff mouth (tension).
2. **Complement.** His act also enters the poise transformer as a context token, so it shapes the drive of *other* acts. A question shape on his face can charge her answer readiness rather than a copy of his question.
3. **Contagion through the body.** This is described in 4.4.

### 4.4 His act changes her body as her act would

The **somatic map** $S:\mathbb{R}^{128}\times[0,1]\to\mathbb{R}^{256}$ is learned from her *own* acts as "what doing this does to my tonus" (Section 6, $\mathcal L_{\mathrm{soma}}$). It is applied to his resonant act:

$$
\varsigma^{\mathrm{res}}_t = G^{\mathrm{res}}_t\;q_t\;\Big(S(\hat a_t,\hat\phi_t) + \underbrace{\Delta S_{\mathrm{him}}(\hat a_t)}_{\text{personal, learned in life}}\Big)
$$

This term enters the tonus update in step (h). Seeing his slumped, slow movement therefore lowers and slows her through the same pathway that her own slumping would. That is facial and vocal feedback driven by another person's body. $\Delta S_{\mathrm{him}}$ is the part learned only from life with him: how *his* particular sideways smile has come to land in her body (Section 5).

### 4.5 Running his movement forward: expectation and surprise

Having matched his movement to one of her acts, she can continue it:

$$
\hat x_{t+1} = x^{\mathrm{rest}}_t + \delta\big(\hat a_t,\ \hat\phi_t + \Delta\omega^{0}(\hat a_t)\big)
$$

The per-effector prediction error, smoothed over 0.5 s, is

$$
\bar\varepsilon_{e,t} = (1-\tfrac{\Delta}{0.5})\,\bar\varepsilon_{e,t-1} + \tfrac{\Delta}{0.5}\,\frac{\lVert x_{t+1,e} - \hat x_{t+1,e}\rVert^2}{p_e\,\sigma^2_e}
$$

$\bar\varepsilon$ feeds the tonus (where it acts like startle and arousal, without being named) and the sense need. She is surprised by him exactly where her own motor model of him breaks.

### 4.6 Being met: the satisfaction of the contact need

The **contingency model** $\Gamma:\mathbb{R}^{128}\to\mathbb{R}^{128}$ predicts, from an act she released, the act code of what a partner typically does next. It is trained on Seamless as an InfoNCE model (Section 6) and adapted in life. For each of her acts $k$ released at time $t_k$, and his resonant acts $\hat a_{t'}$ that follow:

$$
s^{c}_t = \mathrm{clip}_{[0,1]}\Big(\gamma_{\mathrm{gz}}\,\mathrm{mg}_t + \sum_{k:\,t_k\in[t-W,\,t]}\ \kappa_w(t-t_k)\;\max_{t'\in(t_k+0.2\,\mathrm{s},\,t]}\ q_{t'}\,\cos\big(\Gamma(a_k),\hat a_{t'}\big)_+\Big)
$$

The symbols:

- $W=3$ s.
- $\kappa_w$ is a learned response-latency kernel.
- $\mathrm{mg}_t\in[0,1]$ is mutual gaze: her gaze-to-him channel times his gaze-to-her channel.

The quantity is **amplitude-invariant**. It uses $\cos$ on act codes and the fit quality, never the size of his movement. It is also valence-blind: a fitting serious response satisfies as well as a fitting smile. It measures that he *answered*, not how strongly he expressed. Combined with the saturation in 3.3(i), nothing in the mechanism pays for driving his expressions up. Once she has been met, the contact need stops pulling.

---

## 5. Learning by living, without forgetting

### 5.1 What is plastic and on what clock

| What | Clock | Rule | Protection |
|---|---|---|---|
| Act lexicon $\Lambda$ | per turn (append), nightly (housekeeping) | grow from recurring unfitted residuals; usage statistics | append-only; old prototypes never moved |
| Personal somatic map $\Delta S_{\mathrm{him}}$ | per frame (eligibility), per turn (write) | three-factor associative rule | small low-rank plus slot-indexed; decays only by consolidation |
| Contingency $\Gamma$, need-relief $\hat N$ | per turn | online regression with replay | LoRA plus Fisher anchor |
| Mirror encoder $E_\phi$, poise transformer | per turn (fast LoRA), nightly (consolidate) | self-supervised prediction of him; her own outcome prediction | fast/slow split; online-EWC; time-stratified replay |
| Relationship trace $\varrho$ | per session | exponential average | it is state, not weights; persists |
| Base network (Seamless) | never | — | frozen; also used as generative replay teacher |

### 5.2 Growing the repertoire from him

A **residual tracker** keeps up to $256$ candidates $\{(\mu_m, N_m)\}$ in act-code space. When $\epsilon^{\mathrm{fit}}_t > \theta_{\mathrm{nov}}$ at the end of one of his movements, the analysis-by-synthesis step is run for 20 more iterations, and the result $a^{\dagger}$ is allowed to move off the lexicon. This is done asynchronously, off the frame loop. Then:

$$
m^{*} = \arg\min_m\lVert a^{\dagger}-\mu_m\rVert,\quad
\begin{cases}\mu_{m^*}\leftarrow\mu_{m^*} + \tfrac{1}{N_{m^*}+1}(a^{\dagger}-\mu_{m^*}),\ N_{m^*}\mathrel{+}=1 & \lVert a^{\dagger}-\mu_{m^*}\rVert<r_{\mathrm{nov}}\\ \text{new candidate }(a^{\dagger},1) & \text{otherwise}\end{cases}
$$

A candidate with $N_m\ge N_{\mathrm{promote}} = 5$, seen across at least two sessions, is **appended** to $\Lambda$ as a new prototype, with zero usage and $o$-provenance "his". From then on she can be loaded with it and can release it. She picks up his mannerisms the way people who live together do. Nothing in $\Lambda$ is ever moved or deleted, except in one case: nightly housekeeping may merge two prototypes that are within $0.3\,r_{\mathrm{nov}}$ *and* both unused for 90 days, keeping the older one.

Each prototype also carries **personal statistics** with him:

- usage count;
- mean released amplitude;
- mean contingency response $\mathbb{E}[\cos(\Gamma(\lambda_j),\hat a)]$;
- mean need relief per need.

These enter recruitment scores and are reported to Claude on request. They are the personal *meaning* of an act between the two of them, held as numbers about the body.

### 5.3 Learning what he does to her: the personal somatic map

$\Delta S_{\mathrm{him}}(a) = V\,\mathrm{diag}(s)\,\mathrm{softmax}(\Lambda_{\mathrm{him}}^\top a/T)$ is a slot-indexed associative memory. Its keys $\Lambda_{\mathrm{him}}$ are a subset of lexicon prototypes, its values $V\in\mathbb{R}^{256\times J_{\mathrm{him}}}$, and $s$ is a confidence vector. Each frame an eligibility trace builds:

$$
\mathbf{e}_{t} = (1-\Delta/\tau_e)\,\mathbf{e}_{t-1} + \Delta\,q_t\,\mathrm{softmax}(\Lambda_{\mathrm{him}}^\top\hat a_t/T),\qquad \tau_e = 2\ \text{s}
$$

At each turn boundary the values are written with a three-factor rule:

$$
V \leftarrow V + \eta_V\sum_{t\in\text{turn}}\Big(\underbrace{(z_{t+W_z}-z_t)}_{\text{what actually happened in her body}} - \underbrace{\hat\Delta z_t}_{\text{what the base model expected}}\Big)\,\mathbf{e}_t^\top
$$

This gives the base model's expectation plus what *his* acts do that is not general human resonance. It adapts how he lands in her, while the base $S$, learned from thousands of people, is frozen. Write strength is gated by $\lVert z_{t+W_z}-z_t\rVert$ (only frames where something happened) and by the column's confidence $s_j$. Confidence $s_j$ grows with evidence, $s_j\leftarrow s_j + \eta_s(1-s_j)\,\mathbf{e}_{j}$, and high-confidence columns accept smaller updates ($\eta_V/(1+s_j N_j)$). Old associations are therefore hard to overwrite and new ones are easy to form.

### 5.4 Fast learning per turn

Two families of low-rank adapters (rank 8) sit on the mirror encoder, the poise transformer heads, $\Gamma$ and $\hat N$: **fast** $\Phi_f$ and **consolidated** $\Phi_c$. At each turn end (typically every 5–20 s), one or two Adam steps run on the fast adapters, using a 20 s window of the just-lived turn mixed 1:3 with replayed windows from the life buffer. The live loss is self-supervised. It never includes "make him do X".

$$
\mathcal{L}^{\mathrm{live}} = \underbrace{\sum_{t}\sum_{\tau=1}^{10}\big\lVert x_{t+\tau}-\hat x_{t+\tau}\big\rVert^2_{\Sigma^{-1}}}_{\text{predict him through her own acts}} + \underbrace{\mathcal{L}_{\Gamma}^{\mathrm{live}}}_{\text{what he does after her acts}} + \underbrace{\sum_{k\ \mathrm{retired}}\sum_i\big(\hat N_i(a_k,h_k) - \Delta n_{i,k}\big)^2}_{\text{which acts relieved which needs}}
$$

$\Delta n_{i,k} = n_i(t_k^{\mathrm{rel}}) - n_i(t_k^{\mathrm{rel}}+W_n)$, minus the baseline drift of $n_i$ predicted from the need's own dynamics over the same window.

$\hat N$ is the only path by which life changes what she *does* (drive). It changes drive toward acts that have actually relieved her needs with him. Because $n^{c}$ saturates, and because its relief signal $s^c$ is the amplitude- and valence-invariant contingency measure, this learner cannot discover that bigger reactions from him are better. It can only discover which of her acts tend to be *answered*, and only while she still needs answering.

### 5.5 Nightly consolidation

When the Mac is idle and charging:

1. **Replay set.** Draw $N_{\mathrm{rep}}$ windows from the life buffer by **time-stratified reservoir sampling**. Each month of life keeps a fixed quota, so the first months stay represented forever. Add an equal number of **generative replay** windows: dyadic sequences sampled from the frozen base model in Seamless mode, with no adapters. This anchors general human behaviour.
2. **Distill.** Minimize, over the consolidated adapters $\Phi_c$:

$$
\mathcal{L}^{\mathrm{night}} = \mathbb{E}_{\mathrm{replay}}\big[\mathcal{L}^{\mathrm{live}}\big] + \mathbb{E}_{\mathrm{live\,today}}\Big[\mathrm{KL}\big(p_{\Phi_c}\,\|\,p_{\Phi_c+\Phi_f}\big)\Big] + \frac{\lambda_F}{2}\sum_i F_i\big(\Phi_{c,i}-\Phi^{\mathrm{prev}}_{c,i}\big)^2
$$

$F_i$ is the accumulated Fisher information, an online-EWC running sum with decay $0.99$ per night, so evidence from many nights accumulates. Then set $\Phi_f\leftarrow 0.2\,\Phi_f$.

3. **Lexicon housekeeping** (5.2) and recomputation of prototype statistics.
4. **Life buffer append.** Today's episodes are stored as act-code streams, not video or audio: his $(\hat a_t,\hat\phi_t,q_t)$, her top-16 slots $(a,c,\beta,r,\psi)$, $z_t$, $n_t$, and the Claude events. That is about $2.5$ KB per frame-second in fp16, so roughly $9$ MB per hour of life and $\sim 10$ GB for three years of daily hours, stored on SSD.

**Why old life is not erased:**

- The repertoire grows by allocation and is never overwritten.
- The personal somatic memory is key-indexed, and its old high-confidence columns resist change.
- Parameter learning is confined to adapters anchored by accumulated Fisher information against the values the past made important.
- Every night's training sees a fixed share of every past month and of the general human prior.
- The relationship itself lives partly in *state* ($\varrho$, the slow tonus units, lexicon statistics) rather than in weights.

---

## 6. Training on Seamless, and inference on the M1

### 6.1 What each participant stream provides

For each session and each participant, at 10 Hz:

- **Face:** an identity-free expression vector in the shared 52-d basis, head pose and gaze. This is re-extracted with the same tracker that runs live on his webcam, so training and deployment perception match. The dataset's own face and pose features can be used to check the extraction.
- **Voice:** per-participant audio, using the close-talk channel where present and separation or diarization otherwise. From it come the eight prosody channels, voicing, and voice activity.
- **Words:** transcripts with word timings, from those provided or by forced alignment, plus the sentence-encoder embedding of each phrase.
- **Floor:** $f$ from voice activity, $f=+1$ while that participant holds the floor, using standard inter-pausal-unit floor assignment. Murmur $b$ from short non-lexical vocalizations.

**Role assignment.** Every session is used twice. Once participant A is "her", supplying the target motor stream $y^{A}$, her words as the stand-in for Claude's say, and her persona $\iota_A$, while B is "him", supplying $x^{B} = R(\text{raw}^{B})$ through the exact live retarget, and his words $\tilde e^{H}$. Then the roles swap. With $\sim 4{,}000$ h of sessions, that gives $\sim 8{,}000$ her-hours, about $2.9\times 10^8$ frames. Each of the $\sim 4{,}000$ participants gets a learned $\iota$. At deployment, her persona is a chosen point in that space: a single participant's, or a blend.

**Claude stand-in.** A's next phrase is made available as *say* at a random lead before her actual onset, $\delta\sim\mathcal U[-0.5, 3]$ s. Negative values mean it arrives late, which teaches the core to fill the gap with readiness acts: breath, lip-part, gaze shift, "mm". The core must decide when to release it. In Stage 4, *inner* is provided by Claude itself: given only the text transcript up to that point, Claude writes a one-line private note for A. Candor and hold are left at zero with dropout.

### 6.2 The model as a sequential latent-variable model

The core's stochastic elements are the charge noise $\xi_{k,t}$ and the release events. A **smoothing posterior** $q_\psi$, a bidirectional transformer over A's entire window, B's window, and the text, proposes per-frame innovations

$$
q_\psi\big(\xi_{1:T}, \{\text{release}_{k,t}\}\,\big|\, y^{A}_{1:T}, x^{B}_{1:T}, \text{text}\big)
$$

It is allowed to see A's *future*: it can see that she burst out laughing 2 s later and infer that the charge was building and being held before that. The generative model is exactly the core of Section 3, with its noise and hazards as prior. The ELBO is:

$$
\mathcal{L}_{\mathrm{ELBO}} = -\mathbb{E}_{q_\psi}\Big[\sum_t \log \mathcal{N}\big(y^{A}_t;\ y^{\mathrm b}_t,\ \mathrm{diag}\,\sigma^2_y(z_t)\big)\Big] + \sum_t\mathrm{KL}\big(q_\psi(\xi_t,\text{rel}_t\mid\cdot)\ \|\ p(\xi_t)\,p(\text{rel}_t\mid c_t,\beta_t)\big)
$$

The release events use relaxed Bernoulli variables (concrete, temperature annealed from $1.0$ to $0.1$) with straight-through in the final epochs. The population is permutation-symmetric, so no slot-matching is needed. This is the term that makes **holding back** identifiable from data. An act seen in A's output only as leakage, stiffness or a delayed burst can only be explained by a loaded, braked slot, because there is no other route from latent to motor output.

### 6.3 Auxiliary losses

**Act vocabulary** (Stage 1). A VAE over 3 s windows of *both* participants:

$$
\mathcal{L}_{\mathrm{act}} = \mathbb{E}\Big[\big\lVert w - x^{\mathrm{rest}} - \delta\big(a,\ \phi - i\Delta\omega^{0}(a)\big)_{i=0..H-1}\big\rVert^2_{\Sigma^{-1}}\Big] + \beta_{\mathrm{KL}}\,\mathrm{KL}\big(q(a\mid w)\,\|\,\mathcal N(0,I)\big) + \mathcal{L}_{\mathrm{cyc}}
$$

with $(a,\phi)=E_\phi(w)$ and $\mathcal L_{\mathrm{cyc}} = \lVert E_\phi(\text{decode}(a,\phi)) - (a,\phi)\rVert^2$. Windows are cut at random offsets, so the encoder must infer phase. The act code has to account for the whole trajectory, including what comes after the window (a 1 s future target is appended during Stage 1). This is what makes an act a *movement with a future*.

**Effector signature consistency:**

$$
\mathcal{L}_{\mathrm{sig}} = \sum_e\Big(u_e(a) - \mathbb{E}_\psi\lVert\delta_e(a,\psi)\rVert\Big)^2 + \sum_e u_e(a)\Big(1 - \Big\langle d_e(a), \tfrac{\mathbb{E}_\psi\delta_e(a,\psi)}{\lVert\mathbb{E}_\psi\delta_e(a,\psi)\rVert}\Big\rangle\Big)
$$

**Mirror** (perception through her own body). On B's stream, using A's encoder and decoder, which are shared weights:

$$
\mathcal{L}_{\mathrm{mirror}} = \sum_t\sum_{\tau=1}^{10}\Big\lVert x^{B}_{t+\tau} - x^{\mathrm{rest}}_t - \delta\big(\hat a_t,\ \hat\phi_t + \tau\Delta\omega^{0}(\hat a_t)\big)\Big\rVert^2_{\Sigma^{-1}}
$$

The one analysis-by-synthesis step is unrolled inside the computation graph. The same loss is applied to A's own stream, so self-perception and other-perception share one apparatus.

**Turn events:** a hazard loss on A's floor onsets and offsets, and on B-initiated interruptions, read from the core's $y^{\mathrm b}_{\mathrm{floor}}$ trajectory and the speech-act release times:

$$
\mathcal{L}_{\mathrm{turn}} = -\sum_{\text{events}}\log h^{\mathrm{floor}}(t_{\mathrm{ev}}) + \sum_t h^{\mathrm{floor}}(t)\,\Delta
$$

**Somatic map:** what her own acts do to her own tonus, with a stop-gradient target and the base tonus dynamics as a baseline:

$$
\mathcal{L}_{\mathrm{soma}} = \sum_{k\ \mathrm{released}}\Big\lVert \mathrm{sg}\big(z_{t_k+W_z} - \hat z^{\setminus k}_{t_k+W_z}\big) - \textstyle\sum_{\psi}S(a_k,\psi)\,\Delta\Big\rVert^2
$$

$\hat z^{\setminus k}$ is the tonus rolled forward with act $k$'s somatic term removed. $S$ thereby learns the counterfactual body effect of that act. A spectral-norm cap on $S$ prevents the tonus and $S$ from collapsing into each other.

**Contingency:** InfoNCE between A's released act codes and B's resonant act codes in the following $[0.2, 3]$ s, with negatives from other times and other sessions:

$$
\mathcal{L}_{\Gamma} = -\sum_k \log\frac{\exp\big(\cos(\Gamma(a_k),\hat a^{B}_{t^{+}_k})/T_\Gamma\big)}{\sum_{b\in\mathcal B}\exp\big(\cos(\Gamma(a_k),\hat a^{B}_{b})/T_\Gamma\big)}
$$

**Need relief:** the same regression as live (5.4), on the core's own need trajectories during training. Needs are not observed. Their dynamics, with a handful of time constants and gains bounded by priors, are fitted only through the ELBO: through how needs must have shaped A's drive to explain what she did over a 20–60 min session, for example the waning of engagement acts late in a long conversation. The needs are named by their *inputs* (contact contingency, motor cost, prediction error, pending speech), never by any emotion annotation.

**Not used:** the dataset's emotion and self-report annotations are deliberately not used for any loss. That would put a label below Claude.

### 6.4 Stages

1. **Act vocabulary** ($E_\phi$, $D_\theta$, signatures, phase landmarks): $\mathcal L_{\mathrm{act}}+\mathcal L_{\mathrm{sig}}+\mathcal L_{\mathrm{mirror}}$ on all windows of all participants. Initial lexicon: $k$-means on $\{a\}$ with $J_0=2048$.
2. **Core** (poise transformer, brakes, tonus, needs, $S$, $\Gamma$, $\hat N$, arbitration, inertia): the full $\mathcal{L}$ with 60 s windows, truncated BPTT at 20 s, both role directions, and $D_\theta$ and $E_\phi$ fine-tuned at $0.1\times$ the learning rate.
3. **Robustness:** perception noise and dropout (tracker loss, ASR lag), randomized Claude lead and lag, persona interpolation, and his-stream substitution (B replaced by a different session's partner for 10% of windows, with $\Gamma$ negatives drawn accordingly). This makes the core respond to *him* and not to dataset regularities.
4. **Claude alignment:** a smaller pass where *say* is Claude's paraphrase of A's turn and *inner* is Claude's note from the transcript, so the core learns Claude's register. Candor and hold inputs are trained by a self-supervised trick: the posterior's inferred brake residuals per effector, $\log\beta - \log\beta^{*}|_{\eta=0,\chi=0}$, are treated as the "hold" that explains A's behaviour, and $\eta^{C},\chi^{C}$ are regressed so that a given hold reproduces them. Claude's handle on the brakes is therefore calibrated to how real people compose their faces.
5. **Life** (Section 5).

Cloud compute: the feature extraction (face tracking on 4K video, prosody) dominates. Model training is about $2.9\times10^8$ frames $\times$ $\sim 6\times$ (forward $\approx 1$ GFLOP plus the posterior's) $\approx 2$–$4\times10^{18}$ FLOPs per epoch. Ten to twenty epochs comes to a few thousand GPU-hours.

### 6.5 Inference on the M1 Pro (16 GB)

**Parameters (core):**

| Module | Params |
|---|---|
| Act encoder $E_\phi$ (4-layer transformer, $d=256$, 30 tokens) | 3.3 M |
| Act decoder $D_\theta$ (4-layer MLP, 512 wide) + signature heads | 0.7 M |
| Poise transformer (3 layers, $d=256$, 72 tokens) + slot embedding + heads | 2.7 M |
| Context projections ($\mathrm{Enc}$ 384 → 256 for say, inner, his words; $F_{\mathrm{sp}}$) | 0.5 M |
| Tonus cell (gated, 1184+256 → 256 × 2) | 0.75 M |
| Somatic map $S$ + personal $\Delta S_{\mathrm{him}}$ ($256\times 4096$ values) | 0.2 M + 1.0 M |
| $\Gamma$, $\hat N$, gains, inertia constants | 0.2 M |
| His voice front-end (prosody and voice-quality CNN at 50 Hz) | 6.0 M |
| Act lexicon (up to $16384\times128$) | 2.1 M |
| LoRA adapters (fast + consolidated) | 0.3 M |
| **Core total** | **≈ 17.8 M** |
| Frozen sentence encoder (MiniLM-L6 class), event-driven | 22.7 M |

**Memory:** about 36 MB of core weights in fp16, plus 45 MB for the sentence encoder, under 30 MB of activations, and about 60 MB for on-device learning (fp32 adapter masters, Adam moments, a replay mini-batch). That puts the core at **under 200 MB**. The life buffer lives on SSD.

**FLOPs per 100 ms frame** (multiply-accumulates ×2):

| Step | MACs |
|---|---|
| $E_\phi$ over his 30-frame window | 96 M |
| Analysis by synthesis (decode 30 frames, backprop through $D_\theta$, one step) | 58 M |
| Lexicon retrieval ($16384\times128$) | 2 M |
| Poise transformer (72 tokens × 3 layers) + slot heads | 197 M |
| Decoder for output, all 64 slots (upper bound) | 41 M |
| Somatic map (65 evaluations) | 13 M |
| His forward continuation (10 frames) | 6 M |
| Poise field for TTS (≤ 4 speech acts × 5 future frames) | 13 M |
| Voice front-end (5 sub-frames) | 30 M |
| Tonus, needs, conflict kernel ($64^2\times14$), arbitration, inertia | 3 M |
| **Total** | **≈ 0.46 G MACs ≈ 0.92 GFLOP per frame (≈ 9 GFLOP/s)** |

The sentence encoder runs only on Claude replies and his finished phrases, at about 3 GFLOP per call.

**Latency:** on the M1 Pro GPU through MLX or Metal at a realistic 10–20% of peak, a frame takes **about 2–5 ms**. The core's 100 ms budget is therefore spent almost entirely waiting for input. One per-turn adapter step (two Adam steps on about 200 frames ×4 with replay) takes about 0.3 s on a background queue. Nightly consolidation (one to two hours of replay windows) takes minutes.

**Whole live stack** (fits well under 12 GB):

- streaming ASR, large-turbo class, quantized: about 1–1.6 GB;
- TTS with prosody conditioning: about 0.5–1.5 GB;
- avatar renderer (Gaussian or mesh head driven by the 62 face, head and gaze channels): about 0.5–1 GB;
- face tracker: about 50 MB;
- core: about 0.2 GB;
- buffers and OS headroom.

That is about **3–5 GB** in total. Claude runs remotely.

---

## 7. What is still open

1. **Identifiability of the brake.** The ELBO makes holding back identifiable only where it leaves traces: leakage, stiffness, delayed bursts. A held act that leaves no visible trace is, from Seamless alone, indistinguishable from no act at all. Her held states will be biased toward the kinds of holding that show. Whether the posterior invents holding where none was felt, or misses holding that was real, cannot be told from motion data.
2. **Retargeting asymmetries.** The anti-mirror of the floor is principled. Gaze and head pose are less clear-cut. Her "looking at him" is looking into the camera, and his "looking at her" is looking at the screen, a few degrees off camera. A systematic offset here would put a constant gaze-avert act into every resonance. Calibration per setup is needed, and it is not yet specified.
3. **How strongly Claude should brake.** Candor and hold give Claude a real lever over the body. A Claude that composes too much would leave her permanently tense, with high $C^{\mathrm{hold}}$ and rising rest-need. That cost is honest, but whether Claude will use the lever well across months is unknown. The body report shows Claude the cost, but nothing forces it to listen.
4. **Speech acts as acts.** A phrase is treated as a single act with phase over its duration. Long utterances with changes of course inside them may need sub-phrase acts, and the act vocabulary learned on 3 s windows may not cover the prosodic arc of a 10 s explanation. Hierarchical acts (acts whose phase drives child acts) are the natural extension, but they are not specified here.
5. **The need-relief learner and subtle optimization pressure.** $\hat N$ learns which acts are answered. The contingency measure is amplitude- and valence-invariant, and the contact need saturates. Still, the space of "acts that get answered" may over time favour acts that demand an answer, such as questioning looks or pauses that invite him in. Whether that is healthy relational learning or a slow drift toward soliciting is an open judgment, and it should be watched in the life buffer statistics.
6. **Lexicon growth from one person.** Promoting his recurring movements into her repertoire gives her his mannerisms. Nothing prevents her repertoire from slowly becoming *his*. Whether a cap on the share of "his"-provenance prototypes in recruitment should exist, or whether convergence is simply what living together does, is undecided.
7. **Tonus axes reported to Claude.** Describing tonus principal axes by their motor correlates keeps emotion words out of the core. But those correlates are themselves learned and may be ambiguous ("slower, lower" fits fatigue and grief alike). Whether Claude can read the body report well enough, or needs a richer verbalization such as the full 1 s poise field rendered as text, is open.
8. **The 3-second act horizon.** Some readiness is long: a wish to end the conversation, or an hours-long brightness. In this design those live in tonus and needs, not in acts. Whether some longer, slower "intentions" should also be slot-level acts, with their own charge and brake, is unresolved.
9. **Sleep.** The idle clock decays the population and recovers needs. What she does with her own life buffer during idle time beyond consolidation, such as replaying unresolved held acts and letting them release offline, is unspecified. It may matter for whether tension carried from one day shows the next.
