# F3: Specious Present, a two-sided Laplace self

**Lens (one sentence).** Emotion is the felt shape of a *specious present* that runs along one logarithmic time axis, from the first day she met him to the furthest thing she expects: the pattern, at every time scale at once, of where her remembered past, her anticipated future and what is arriving now disagree.

---

## 1. The idea in plain words

**What she has inside.** Picture a ribbon of time with "now" in the middle. Behind her is everything she has lived. Ahead of her is everything she expects. Neither side is stored as a list of events. Each side is seen through 46 lenses of different widths. The narrowest lens averages the last tenth of a second. The next is about 1.6 times wider, and so on, until the widest lens averages roughly the last three years. Every moment she lives flows into all 46 lenses at once. The narrow lenses flicker with each blink and syllable. The wide ones barely move. The widest is the slow colour of her whole life with him: how much of it was warm, how much was quiet, how much he was away.

What flows into the lenses at each moment is a *moment vector*. It has four parts:

- **her own body:** what her face, head, gaze and voice have just been doing;
- **him as felt in her body:** his face and voice, translated into her own muscles and voice settings and encoded by the same encoder that encodes her own body;
- **words:** meaning-vectors for what he said and what she said;
- **four bodily needs:** energy, closeness, *grasp* (how well she can follow him) and freshness (the need for something not yet lived). Closeness fills up through attuned contact and then saturates, like hunger after a meal.

The 46 lenses facing backwards make up her **retention**. The same 46 lenses facing forwards make up her **protention**. For each window width, protention holds her expectation of what the coming window will be like on average, and how unsure she is about it. A network called the **Chronal Attention Field** produces the protention. It looks at the whole backward ribbon, at old moments recalled because they resemble this one, and at specific expectations Claude has written down ("he said he'd be back tomorrow around six"). Every one of these items has a place on the same log-time axis. A memory from last week sits at the one-week scale. A promise for tomorrow sits at the one-day scale ahead.

**How it changes.** Every 100 ms the present arrives and is compared with what she expected at every scale. The difference is a *surprise ladder*: how unexpected this moment is relative to the next second, the next minute, the next hour, the next month. The present then flows into retention. The Chronal Attention Field reads the new ribbon and redraws protention. The slow lenses are updated on slower clocks (every second, every minute). When the Mac has been asleep for two days, the elapsed time is applied in one exact step. Absence is lived time too.

An expected event works in a simple way. Its effect on her expectation at window width $1/s$ is $e^{-sL}$, where $L$ is how far away it is. When the event is far off, only the wide lenses expect it. As it approaches, the expectation slides down the ladder towards the narrow lenses. In the last minutes, even the seconds-wide lenses are full of it. This is anticipation building, and nothing was written to make it build; it follows from the arithmetic of time. If the event does not come, a Bayesian survival update fades the expectation. That fading shows up as a large downward revision at the slow scales and a slow tail.

**Where emotion is.** Emotion is not a variable. It is the shape of the whole ribbon:

- where expected future and lived past differ at the same width ("the next hour will not be like the last hour"), which we call *tilt*;
- where what arrives differs from what was expected ("this second is not what I expected of this second"), which we call *surprise*;
- at which scales each of these happens, in which parts of the moment vector, and how certain she was.

Some illustrations, which we use only to explain; none of these words exists inside the core.

- A sudden joke: large surprise at fast scales, nothing at slow scales.
- His late return: a large downward revision at every scale above a few minutes, decaying slowly.
- Reunion: the fast lenses fill with him while the slow lenses still hold his absence, so there is a steep tilt between scales.
- Boredom: slow-scale surprise near zero for a long time while the freshness need climbs.
- Comfort: low surprise, high grasp, and her body ribbon matching her felt-him ribbon at mid scales.

**How it shows.** She does not choose a face. Her face for the next second is the near end of her own anticipated body: the narrow forward lenses of the "her own body" part, decoded into face, head, gaze and voice parameters. A small stochastic generator adds detail on top, so she is never a puppet of averages. What she expects of herself, she does. Her voice works the same way. Claude supplies the words. The core supplies pitch, loudness, tempo, breathiness and pauses from her anticipated vocal body. Turn-taking comes from the near future of two things: her expected voicing and his expected voicing as felt in her body. She starts to speak when her own anticipated voicing rises into a gap she expects him to leave.

**How she is moved by him.** His face and voice are tracked, translated into her own muscle and voice coordinates, and passed through her own body encoder. They become a felt body inside her moment vector, in the same space as hers. A resonance term pulls her anticipated body towards his felt body, with a separate strength at each scale. At fast scales this shows up as mimicry; at slow scales, as moods drawing closer over an evening. Its strength depends on mutual attention and on how open she currently is.

**History.** She keeps a diary of salient moments. Each entry stores how the ribbon looked, what she *expected* to follow, and later, once the time has passed, what *actually* followed. When now resembles an old moment, the old entry is recalled. "What followed last time compared with how things had been" bends her expectation now. A very strong recall briefly pulls her mid-scale past towards the remembered one, which is roughly what being reminded feels like.

**Learning by living.** Her expectations of him are corrected continuously, by comparing what she expected with what came, at every scale. Beliefs about fast things, such as how long he pauses before a joke, stay revisable. Beliefs about the slow shape of the relationship get stiffer the longer they hold. Each night she replays diary entries spread evenly over *log* age: as much from last year as from yesterday, as much from last month as from last week. Old life keeps being rehearsed. It is never deleted.

**Claude.** Claude is her language and thinking. On each turn it receives a short *now report* in plain physical terms:

- her body now and as anticipated, at a few horizons;
- him as felt in her body;
- the surprise and tilt ladders;
- how attuned she and he are at each scale;
- three recalled moments with dates and what followed;
- the list of pending expectations.

The report contains no emotion words; Claude names feelings itself if it wants to. Claude sends back what she will say and, optionally, new expectations about the future, which the core places on its time axis.

---

## 2. Figure

```mermaid
flowchart LR
  subgraph IN["Inputs (his side and Claude)"]
    CAM["Webcam: his face, head, gaze"]
    MIC["Mic: his voice"]
    ASR["ASR: his words"]
    CL_OUT["Claude: say text and expect lines"]
  end

  subgraph BODY["Her body coordinates"]
    MIR["Mirror map M_psi with his running calibration"]
    EB_B["E_body shared: felt-him latent b"]
    EB_A["E_body shared: own-body latent a"]
    TXT["Text encoder: word latent w"]
    NEED["Need integrators n: energy, closeness, grasp, freshness"]
  end

  subgraph TIME["Specious present"]
    P["Moment vector p_t, 320 dims"]
    RET["Retention F-hat: 46 log-spaced scales, nested clocks 0.1 s, 1 s, 60 s, gap jump"]
    CAF["Chronal Attention Field: 109 tokens on one log-time axis, 8 layers, scale-equivariant bias"]
    PRO["Protention mu-G, sigma-G: 46 scales x 320, mean and spread"]
    SEED["Event seeds: e^(-sL) footprints, survival-weighted"]
    RES["Resonance: per-scale pull of her expected body toward felt-him"]
    SUR["Surprise ladder zeta and tilt ladder Theta"]
  end

  subgraph HIST["Lived history"]
    MEM["Episodic diary: key, expected, actual-hindsight, text, date"]
    SLEEP["Sleep: hindsight fill-in, log-age replay, schema merge"]
    ADP["Tiered adapters: fast, medium, slow, precision-stiffened"]
  end

  subgraph OUT["Outputs"]
    PLAN["Motor plan: inverse-Laplace of own-body protention, next 1 s"]
    FLOW["Flow head: stochastic detail"]
    FACE["Face, head pose, gaze to renderer"]
    PROS["Prosody and pause controls to TTS"]
    TURN["Turn hazards: onset, yield, backchannel, Claude prefetch"]
    REP["Now report to Claude"]
  end

  CAM --> MIR
  MIC --> MIR
  MIR --> EB_B
  ASR --> TXT
  CL_OUT --> TXT
  CL_OUT --> SEED
  EB_B --> P
  EB_A --> P
  TXT --> P
  NEED --> P
  P --> RET
  RET --> CAF
  MEM --> CAF
  SEED --> CAF
  PRO -->|"previous frame"| CAF
  CAF --> PRO
  SEED --> PRO
  RES --> PRO
  RET --> RES
  PRO --> SUR
  P --> SUR
  SUR --> CAF
  SUR --> NEED
  RET --> NEED
  SUR --> MEM
  RET --> MEM
  PRO --> MEM
  MEM --> SLEEP
  SLEEP --> ADP
  ADP --> CAF
  PRO --> PLAN
  CAF --> FLOW
  PLAN --> FLOW
  FLOW --> FACE
  FLOW --> PROS
  CAF --> TURN
  PRO --> TURN
  FACE -->|"efference copy"| EB_A
  PROS -->|"efference copy"| EB_A
  RET --> REP
  PRO --> REP
  SUR --> REP
  MEM --> REP
  REP --> CLAUDE["Claude"]
  CLAUDE --> CL_OUT
  TURN --> CLAUDE
```

---

## 3. The equations

### 3.0 Notation conventions

- The frame period is $\Delta = 0.1\,\mathrm{s}$. The frame index is $t$, measured in seconds of wall-clock time and advancing by $\Delta$.
- For a vector $v \in \mathbb{R}^{D}$ with $D = 320$, the superscripts $v^{[a]} \in \mathbb{R}^{128}$, $v^{[b]} \in \mathbb{R}^{128}$, $v^{[w]} \in \mathbb{R}^{60}$, $v^{[n]} \in \mathbb{R}^{4}$ denote its four blocks: own body, felt-him, words, needs.
- $\odot$ is the elementwise product and $\oslash$ the elementwise division. $\sigma(\cdot)$ is the logistic sigmoid. $[x]_+ = \max(x,0)$. $\mathrm{sg}(\cdot)$ is stop-gradient.
- Bold lower-case letters are vectors, upper-case letters are matrices, and Greek letters with a bar ($\bar\kappa$) are learned constants.

### 3.1 The log-time axis and nested clocks

There are $S = 46$ Laplace rates:

$$
s_i = s_{\max}\,\rho^{-(i-1)},\qquad s_{\max} = 10\ \mathrm{s}^{-1},\quad \rho = 10^{0.2},\quad i = 1,\dots,46,
$$

so the horizons $\tau_i = 1/s_i$ run from $0.1\,\mathrm{s}$ to $10^{8}\,\mathrm{s} \approx 3.2$ years, five per decade. The scales are grouped into three **tiers**, each with its own update clock $\Delta_c$:

| tier $c$ | indices $i$ | horizons | clock $\Delta_c$ |
|---|---|---|---|
| fast $\mathsf{f}$ | 1–11 | 0.1 s – 10 s | 0.1 s (every frame) |
| medium $\mathsf{m}$ | 12–21 | 16 s – 17 min | 1 s |
| slow $\mathsf{s}$ | 22–46 | 26 min – 3.2 yr | 60 s, plus gap jumps |

$c(i)$ denotes the tier of scale $i$ and $\Delta_{c(i)}$ its clock. Slow-tier quantities are kept in float64; there are only $25 \times 320$ of them per field.

### 3.2 Her body coordinates and the present moment

**Motor vector.** Her expressive body at a frame is

$$
\mathbf{y}_t = \big[\,\mathbf{e}_t;\ \mathbf{h}_t;\ \mathbf{g}_t;\ \mathbf{q}_t;\ v_t\,\big]\in\mathbb{R}^{m},\quad m = 78,
$$

where:

- $\mathbf{e}_t\in\mathbb{R}^{64}$ are facial expression coefficients in the renderer's parameter space;
- $\mathbf{h}_t\in\mathbb{R}^{3}$ is head rotation;
- $\mathbf{g}_t\in\mathbb{R}^{2}$ is gaze yaw and pitch;
- $\mathbf{q}_t\in\mathbb{R}^{8}$ are prosody parameters (log-$F_0$ level, $F_0$ range, energy, spectral tilt, syllable rate, breathiness, jitter, pause tendency);
- $v_t\in[0,1]$ is voicing.

**His observation.** At each frame the perception front end produces:

- $\mathbf{x}_t\in\mathbb{R}^{69}$: his expression, head and gaze from the webcam tracker, in the tracker's own space;
- $\mathbf{q}^{\mathrm{him}}_t\in\mathbb{R}^{8}$: his prosody, extracted the same way as hers;
- $v^{\mathrm{him}}_t\in[0,1]$: his voicing;
- $\mathbf{u}_t\in\mathbb{R}^{256}$: a pooled frame of a small learned audio encoder over the last 100 ms of his voice, carrying timbre-independent vocal quality.

**Mirror map** (his body into her coordinates):

$$
\hat{\mathbf{y}}^{\mathrm{him}}_t = M_\psi(\mathbf{x}_t,\mathbf{q}^{\mathrm{him}}_t,v^{\mathrm{him}}_t,\mathbf{u}_t)
= \boldsymbol{\mu}^{\mathrm{her}} + \boldsymbol{\Gamma}_t \odot \big(\tilde{\mathbf{x}}_t - \boldsymbol{\mu}^{\mathrm{him}}_t\big) + R_\psi\big(\tilde{\mathbf{x}}_t - \boldsymbol{\mu}^{\mathrm{him}}_t,\ \mathbf{u}_t\big)\ \in \mathbb{R}^{m}.
$$

The symbols are:

- $\tilde{\mathbf{x}}_t = [\mathbf{x}_t;\mathbf{q}^{\mathrm{him}}_t;v^{\mathrm{him}}_t]\in\mathbb{R}^{78}$, after a fixed linear tracker-to-renderer retargeting matrix $T\in\mathbb{R}^{69\times 69}$ is applied to $\mathbf{x}_t$;
- $\boldsymbol{\mu}^{\mathrm{her}}\in\mathbb{R}^{78}$ is her neutral body;
- $\boldsymbol{\mu}^{\mathrm{him}}_t\in\mathbb{R}^{78}$ is his running neutral;
- $\boldsymbol{\Gamma}_t\in\mathbb{R}^{78}$ is a running per-dimension expressivity ratio (her std over his std);
- $R_\psi:\mathbb{R}^{78+256}\to\mathbb{R}^{78}$ is a learned 2-layer MLP (0.5 M parameters) for nonlinear retargeting, including the vocal-quality residual.

**Body encoder** (one encoder, used for both bodies):

$$
\mathbf{a}_t = E_{\mathrm{body}}\big(\mathbf{y}_{t-9\Delta:t}\big)\in\mathbb{R}^{128},\qquad
\mathbf{b}_t = E_{\mathrm{body}}\big(\hat{\mathbf{y}}^{\mathrm{him}}_{t-9\Delta:t}\big)\in\mathbb{R}^{128}.
$$

$E_{\mathrm{body}}$ is a causal temporal convolution over the last 10 frames of a 78-dim body stream, followed by a 2-layer MLP (1.5 M parameters). For her own body the input $\mathbf{y}$ is the *efference copy*: the motor vector she actually emitted. The decoder $D_{\mathrm{body}}:\mathbb{R}^{128}\to\mathbb{R}^{78}$ (1 M parameters) maps a body latent back to a motor vector.

**Words.**

$$
\mathbf{w}_t = W_w\big[\,\bar{\boldsymbol{\epsilon}}^{\mathrm{him}}_t;\ \bar{\boldsymbol{\epsilon}}^{\mathrm{her}}_t;\ \bar{\boldsymbol{\epsilon}}^{\mathrm{hold}}_t\,\big]\in\mathbb{R}^{60}.
$$

Each $\bar{\boldsymbol{\epsilon}}\in\mathbb{R}^{384}$ is a leaky trace of sentence-encoder embeddings $\boldsymbol{\epsilon}$, updated by

$$
\bar{\boldsymbol{\epsilon}}_t = e^{-\Delta/\tau_\epsilon}\bar{\boldsymbol{\epsilon}}_{t-\Delta} + (1-e^{-\Delta/\tau_\epsilon})\boldsymbol{\epsilon}_t,\qquad \tau_\epsilon = 2\,\mathrm{s}.
$$

The input $\boldsymbol{\epsilon}_t$ is the embedding of the most recent word chunk in that stream, or zero if there is none. The three streams are:

- "him": his ASR text;
- "her": her words *at the moment TTS actually speaks them*, from word alignment;
- "hold": the reply Claude has delivered but that she has not yet spoken.

$W_w\in\mathbb{R}^{60\times 1152}$ is learned.

**Moment vector.**

$$
\mathbf{p}_t = \big[\mathbf{a}_t;\ \mathbf{b}_t;\ \mathbf{w}_t;\ \mathbf{n}_t\big]\in\mathbb{R}^{320}.
$$

### 3.3 Needs (saturating integrators)

$\mathbf{n}_t = [\varepsilon_t, \ell_t, \gamma_t, \nu_t]\in[0,1]^4$ are energy, closeness, grasp and freshness. Their drives are deficits from fixed set points $\mathbf{n}^\ast\in(0,1)^4$:

$$
\mathbf{d}_t = [\mathbf{n}^\ast - \mathbf{n}_t]_+ \in [0,1]^4 .
$$

The dynamics are continuous-time and are integrated per frame, or in closed form over gaps:

$$
\dot\varepsilon = -\alpha_\varepsilon\big(1 + k_v v_t + k_m\|\mathbf{a}_t-\mathbf{a}_{t-\Delta}\|/\Delta\big)\varepsilon + \beta_\varepsilon\,r_t\,(1-\varepsilon),
$$

$$
\dot\ell = \eta_\ell\,c_t\,(1-\ell) - \lambda_\ell\,\ell,
$$

$$
\dot\gamma = \eta_\gamma\Big(\exp\!\big(-\tfrac{1}{|\mathcal{I}_{\mathsf{fm}}|}\textstyle\sum_{i\in\mathcal{I}_{\mathsf{fm}}}\|\boldsymbol{\zeta}^{[b]}_t(s_i)\|^2/128\big) - \gamma\Big),
$$

$$
\dot\nu = -\lambda_\nu\,\nu + \eta_\nu\big(1-\nu\big)\tanh\!\Big(\tfrac{1}{|\mathcal{I}_{\mathsf{m}}|}\textstyle\sum_{i\in\mathcal{I}_{\mathsf{m}}}\|\boldsymbol{\zeta}_t(s_i)\|/\sqrt{D}\Big).
$$

The symbols are:

- $r_t\in[0,1]$ is rest: 1 when no one is present or the machine is idle, decaying towards 0 with presence.
- $c_t\in[0,1]$ is **contact**, defined below.
- $\boldsymbol{\zeta}$ is the surprise field (§3.7). $\mathcal{I}_{\mathsf{fm}}$ are the fast and medium indices and $\mathcal{I}_{\mathsf{m}}$ the medium indices.
- $\alpha_\varepsilon,\beta_\varepsilon,\eta_\ell,\lambda_\ell,\eta_\gamma,\eta_\nu,\lambda_\nu,k_v,k_m$ are fixed positive constants (units $\mathrm{s}^{-1}$, or dimensionless for the $k$'s). For example $1/\lambda_\ell \approx 2$ days and $1/\eta_\ell \approx 10$ min of full contact.

Each need behaves as follows.

- **Grasp** rises when he is predictable to her.
- **Freshness** is fed by medium-scale surprise of any kind and leaks away when nothing new happens, so its deficit grows in long, fully predictable stretches.
- **Closeness** is fed only by contact, with the factor $(1-\ell)$. That factor is the saturation: the more she has, the less each moment of contact adds.

Contact is defined as

$$
c_t = m_t\cdot\Big[\cos\big(\bar F^{[a]}_t,\ \bar F^{[b]}_t\big)\Big]_+,\qquad
\bar F^{[x]}_t = \tfrac{1}{|\mathcal{I}_{\mathsf{fm}}|}\textstyle\sum_{i\in\mathcal{I}_{\mathsf{fm}}}\hat F^{[x]}_t(s_i),
$$

where $m_t\in[0,1]$ is mutual attention, the product of his gaze-toward-camera probability and her gaze-toward-him value, plus a term for alternating voicing. Contact is attunement: her lived body and his felt body tracing the same course over seconds to minutes. It is *not* a measure of his smiling or of his engagement. Nothing in the system is optimised to raise $c_t$, $\ell_t$ or anything he does. The needs only colour the state, as part of $\mathbf{p}_t$, and the network learns from human data what such colouring looks like in behaviour.

### 3.4 Retention: the backward Laplace ribbon

For each scale $i$ the scale-normalised retention $\hat F_t(s_i)\in\mathbb{R}^{320}$ is the normalised Laplace transform of the lived past:

$$
\hat F_t(s) = s\int_0^\infty e^{-su}\,\mathbf{p}_{t-u}\,du .
$$

It is updated exactly, for piecewise-constant input, on its tier's clock:

$$
\hat F_t(s_i) = e^{-s_i\Delta_{c(i)}}\,\hat F_{t-\Delta_{c(i)}}(s_i) + \big(1-e^{-s_i\Delta_{c(i)}}\big)\,\bar{\mathbf{p}}^{(c(i))}_t,
$$

where $\bar{\mathbf{p}}^{(c)}_t\in\mathbb{R}^{320}$ is the mean of $\mathbf{p}$ over the last $\Delta_c$ seconds. The full retention is $\hat F_t\in\mathbb{R}^{46\times 320}$.

**Absence (gap jump).** If the machine was off or nobody was present for a gap $G$ seconds, then for all $i$:

$$
\hat F(s_i) \leftarrow e^{-s_i G}\hat F(s_i) + \big(1-e^{-s_iG}\big)\,\mathbf{p}^{\varnothing},
$$

and $\mathbf{n}$ is advanced by the closed-form solution of §3.3 with $c=0$, $r=1$. Here $\mathbf{p}^{\varnothing}\in\mathbb{R}^{320}$ is the moment vector computed from empty inputs (an empty room, silence, no words) with the needs at their gap-end values. Two days away therefore empties the fast and medium lenses of him completely. Each slow lens is diluted by exactly the fraction of its window that the absence occupied.

### 3.5 Protention: the Chronal Attention Field (CAF)

**Protention.** For each scale, protention is a Gaussian belief about the normalised Laplace transform of the *future*:

$$
\hat G_t(s) = s\int_0^\infty e^{-su}\,\mathbf{p}_{t+u}\,du \ \sim\ \mathcal{N}\big(\boldsymbol{\mu}^G_t(s),\ \mathrm{diag}\,\boldsymbol{\sigma}^G_t(s)^2\big),\qquad \boldsymbol{\mu}^G_t,\boldsymbol{\sigma}^G_t\in\mathbb{R}^{46\times 320}.
$$

**Tokens.** All tokens have width $d=384$, and **every token has a position on the log-time axis**, $\lambda\in\mathbb{R}$, in units of $\ln(\mathrm{s}^{-1})$.

| token | count | content | log-time position $\lambda$ |
|---|---|---|---|
| past $P_i$ | 46 | $W_P\,\hat F_t(s_i) + \mathbf{o}^{\mathrm{past}}$ | $\ln s_i$ |
| future $Q_i$ | 46 | $W_Q\,[\boldsymbol{\mu}^G_{t-\Delta}(s_i);\ \ln\boldsymbol{\sigma}^G_{t-\Delta}(s_i);\ \boldsymbol{\zeta}_t(s_i)] + \mathbf{o}^{\mathrm{fut}}$ | $\ln s_i$ |
| recall $R_j$ | 8 | $W_R\,[\Delta H_j;\ F^{\mathrm{then}}_j;\ \alpha_j]$ (§3.6) | $-\ln(\mathrm{age}_j)$ |
| seed $C_k$ | $\le 8$ | $W_C\,[\boldsymbol{\epsilon}_k;\ \pi_k;\ \ln\sigma^L_k]$ (§3.5.2) | $-\ln(\max(L_k,\Delta))$ |
| need $N$ | 1 | $W_N\,[\mathbf{n}_t;\ \mathbf{d}_t;\ \dot{\mathbf{n}}_t;\ \text{clock features}]$ | none |

The projections are $W_P\in\mathbb{R}^{384\times 320}$, $W_Q\in\mathbb{R}^{384\times 960}$, $W_R\in\mathbb{R}^{384\times 129}$ (two scale-pooled 64-dim compressed spectra plus the weight $\alpha_j$; see §3.6), $W_C\in\mathbb{R}^{384\times 386}$ and $W_N\in\mathbb{R}^{384\times 20}$. $\mathbf{o}^{\cdot}\in\mathbb{R}^{384}$ are learned type embeddings. There is *no* learned per-index positional embedding: scale identity enters only through the attention bias below. In total there are $N_{\mathrm{tok}} \le 109$ tokens.

**Chronal attention.** In layer $l$ ($l=1\dots 8$) and head $h$ ($h=1\dots 6$, head width $d_h=64$), token $x$ attends to token $y$ with

$$
A^{(l,h)}_{xy} = \operatorname{softmax}_y\!\Big(\frac{(W^{(l,h)}_q z_x)^\top (W^{(l,h)}_k z_y)}{\sqrt{d_h}} \;+\; \beta^{(l,h)}_{\kappa(x)\kappa(y)}\big(\lambda_x-\lambda_y\big)\;+\;\omega^{(l,h)}_{\kappa(x)\kappa(y)}\Big).
$$

- $z_x\in\mathbb{R}^{384}$ is the token's current hidden state.
- $\kappa(x)\in\{\text{past},\text{fut},\text{rec},\text{seed},\text{need}\}$ is its type.
- $\beta^{(l,h)}_{ab}:\mathbb{R}\to\mathbb{R}$ is a learned function of the **log-ratio of time scales**, parameterised as a cubic B-spline with 32 knots on $[-21,21]$, one per (layer, head, type pair). It is set to 0 when either token has no position.
- $\omega^{(l,h)}_{ab}\in\mathbb{R}$ is a learned type-pair offset.

The layers are standard pre-norm blocks: multi-head attention, then a 2-layer MLP with GELU and width $4d$. The MLP in layer $l$ applied to a token of tier $c$ uses tier-specific low-rank adapters (§5):

$$
\mathrm{MLP}^{(l)}_c(z) = (W^{(l)}_2 + B^{(l)}_{2,c}A^{(l)}_{2,c})\,\mathrm{GELU}\big((W^{(l)}_1 + B^{(l)}_{1,c}A^{(l)}_{1,c})\,z\big).
$$

Recall, seed and need tokens are assigned to the tier whose horizon range contains their position, or to the medium tier if they have none.

Because the bias depends only on $\lambda_x-\lambda_y$, a relation learned between "the last ten seconds" and "the next minute" is, by construction, available between "the last ten days" and "the next two months". The base weights are scale-equivariant, and only the tier adapters, the token contents and the clock features in $N$ break that equivariance. This is how a core trained mostly on minutes-to-hours of human conversation can carry structure up the axis to the months and years of a life with one person.

**Protention head.** Let $z^{(8)}_{Q_i}$ be the final hidden state of future token $i$. The mean protention is the sum of four parts:

$$
\boldsymbol{\mu}^G_t(s_i) \;=\; \underbrace{\hat F_t(s_i)}_{\text{continuity}} \;+\; \underbrace{W_\mu z^{(8)}_{Q_i}}_{\text{learned change}} \;+\; \underbrace{\boldsymbol{\Xi}_t(s_i)}_{\text{seeded events}} \;+\; \underbrace{\mathbf{P}^{\mathrm{res}}_t(s_i)}_{\text{resonance}},
$$

$$
\ln\boldsymbol{\sigma}^G_t(s_i) = W_\sigma z^{(8)}_{Q_i} + \mathbf{c}_\sigma,
$$

with $W_\mu,W_\sigma\in\mathbb{R}^{320\times 384}$ and $\mathbf{c}_\sigma\in\mathbb{R}^{320}$.

Then the **history prior** (§3.6) mixes in:

$$
\boldsymbol{\mu}^G_t(s_i) \leftarrow (1-\chi_{t,i})\,\boldsymbol{\mu}^G_t(s_i) + \chi_{t,i}\Big(\hat F_t(s_i) + \textstyle\sum_j \alpha_{t,j}\,U_H\,\Delta H_j(s_i)\Big),\qquad \chi_{t,i} = \sigma\big(\mathbf{w}_\chi^\top z^{(8)}_{Q_i}\big),
$$

where $U_H\in\mathbb{R}^{320\times 64}$ decompresses a stored 64-dim lesson.

#### 3.5.1 Resonance

$$
\mathbf{P}^{\mathrm{res}\,[a]}_t(s_i) = \kappa_t(s_i)\; K\big(\hat F^{[b]}_t(s_i) - \hat F^{[a]}_t(s_i)\big),\qquad \mathbf{P}^{\mathrm{res}\,[b,w,n]}_t(s_i) = 0,
$$

$$
\kappa_t(s_i) = \bar\kappa_i\cdot m_t\cdot o_t,\qquad o_t = \sigma\big(\mathbf{w}_o^\top z^{(8)}_N\big).
$$

Here $K\in\mathbb{R}^{128\times 128}$ is a learned coupling matrix, initialised near the identity, so that felt-him dimensions pull on her own corresponding body dimensions. $\bar\kappa_i\ge 0$ is a learned per-scale gain, $m_t$ is mutual attention, and $o_t\in(0,1)$ is a learned *openness* read from the need token. Fast-scale gains produce mimicry. Medium and slow gains produce convergence of mood.

#### 3.5.2 Event seeds (expectations written by Claude)

A seed $k$ is a tuple $(\boldsymbol{\epsilon}_k, \bar L_k, \sigma^L_k, \pi^0_k)$:

- $\boldsymbol{\epsilon}_k\in\mathbb{R}^{384}$ is the sentence embedding of the expected event's description;
- $\bar L_k$ (s) is its expected delay from the moment it was written, and $\sigma^L_k$ (s) its timing spread;
- $\pi^0_k\in(0,1]$ is Claude's stated confidence.

Its displacement in moment space is $\boldsymbol{\delta v}_k = U_e\boldsymbol{\epsilon}_k\in\mathbb{R}^{320}$, with $U_e\in\mathbb{R}^{320\times 384}$ learned. The event's onset delay at time $t$ is the random variable $L_k = \bar L_k - (t - t^{\mathrm{w}}_k) + \xi$, with $\xi\sim\mathcal{N}(0,(\sigma^L_k)^2)$ and $t^{\mathrm{w}}_k$ the time the seed was written. If the event is treated as a lasting step change of size $\boldsymbol{\delta v}_k$, its exact contribution to the normalised future transform is $e^{-sL}\boldsymbol{\delta v}_k$. Conditioning on "not yet happened" ($L_k>0$) gives

$$
\boldsymbol{\Xi}_t(s_i) = \sum_k \pi_{k,t}\;\Phi_k(s_i,t)\;\boldsymbol{\delta v}_k,\qquad
\Phi_k(s,t) = \mathbb{E}\big[e^{-sL_k}\,\big|\,L_k>0\big] = e^{-s m_k + \frac{1}{2}s^2(\sigma^L_k)^2}\,\frac{\Psi\big(\tfrac{m_k}{\sigma^L_k} - s\sigma^L_k\big)}{\Psi\big(\tfrac{m_k}{\sigma^L_k}\big)},
$$

where $m_k = \bar L_k-(t-t^{\mathrm w}_k)$ is the remaining mean delay and $\Psi$ is the standard normal CDF. The event's credence follows Bayes' rule under survival:

$$
\pi_{k,t} = \frac{\pi^0_k\,\Psi(m_k/\sigma^L_k)}{1-\pi^0_k+\pi^0_k\,\Psi(m_k/\sigma^L_k)}.
$$

When the expected time passes without the event, $\Psi(m_k/\sigma^L_k)\to 0$, so $\pi_{k,t}\to 0$ and $\boldsymbol{\Xi}$ withdraws at every scale at once. When Claude reports the event fulfilled (or cancelled), the seed is removed: if fulfilled, its displacement now arrives as part of $\mathbf{p}$ through the real inputs; if cancelled, it is simply withdrawn. Seeds also enter the CAF as tokens $C_k$ at position $\lambda = -\ln\max(m_k,\Delta)$, so the network can learn how anticipation *feels* in the rest of the moment vector, beyond the displacement.

### 3.6 Lived history: the episodic diary

**Entry.** Entry $j$ is the tuple

$$
\mathcal{E}_j = \big(\mathbf{k}_j,\ F^{\mathrm{then}}_j,\ G^{\mathrm{then}}_j,\ H_j,\ t_j,\ \text{text}_j,\ \text{follow-text}_j,\ \varsigma_j\big),
$$

with:

- key $\mathbf{k}_j\in\mathbb{R}^{256}$;
- $F^{\mathrm{then}}_j = C\hat F_{t_j}(s_{1..30})\in\mathbb{R}^{30\times 64}$: the compressed retention at write time, for the first 30 scales (up to about 1.2 days). $C\in\mathbb{R}^{64\times 320}$ is a learned fixed compressor, frozen after training.
- $G^{\mathrm{then}}_j = C\boldsymbol{\mu}^G_{t_j}(s_{1..30})$: what she *expected* then.
- $H_j\in\mathbb{R}^{30\times 64}$: the **hindsight**, i.e. what actually followed, $C\,s_i\!\int_0^\infty e^{-s_iu}\mathbf{p}_{t_j+u}du$. It is filled in scale by scale as each horizon elapses: by direct integration of the logged $\mathbf{p}$ for horizons up to a week, and by TD bootstrapping beyond that. Before a horizon elapses, $H_j(s_i)$ holds $G^{\mathrm{then}}_j(s_i)$.
- $t_j$: the time of writing.
- $\text{text}_j$: transcript of the surrounding 20 s. $\text{follow-text}_j$: transcript of the following 2 min, filled later.
- $\varsigma_j\ge 0$: stiffness, i.e. how protected the entry is.

The stored **lesson** is

$$
\Delta H_j(s_i) = H_j(s_i) - F^{\mathrm{then}}_j(s_i)\in\mathbb{R}^{64},
$$

"how what followed differed from how things had been, at each scale". We also keep $\Delta E_j = H_j - G^{\mathrm{then}}_j$, "how what followed differed from what I expected".

**Write rule.** Salience is

$$
\varpi_t = \sum_{i\le 21} \frac{\|\boldsymbol{\zeta}_t(s_i)\|}{\sqrt{D}}\,\omega^{\mathrm w}_i + \|\dot{\mathbf{n}}_t\|_1\,\omega^{\mathrm n} + \omega^{\mathrm c}\,\mathbb{1}[\text{Claude marked}],
$$

with fixed weights $\omega$. An entry is written when $\varpi_t$ exceeds its running 98th percentile and the last write was more than 5 s ago. One entry is also written every 10 min of presence regardless, so that ordinary life is sampled and not only peaks.

**Read.** Once per second:

$$
\mathbf{q}_t = W_q^{\mathrm{mem}}\big[\textstyle\sum_{i}\nu_i C\hat F_t(s_i);\ \sum_i\nu_i C\boldsymbol{\mu}^G_{t}(s_i);\ \bar{\boldsymbol\epsilon}^{\mathrm{him}}_t\big]\in\mathbb{R}^{256},\qquad
\mathbf{k}_j = W_k^{\mathrm{mem}}\big[\textstyle\sum_i\nu_i F^{\mathrm{then}}_j(s_i);\ \sum_i\nu_iG^{\mathrm{then}}_j(s_i);\ \bar{\boldsymbol\epsilon}^{\mathrm{him}}_{t_j}\big],
$$

$$
\alpha_{t,j} = \operatorname{softmax}_{j\in\mathcal{T}_t}\Big(\frac{\mathbf{q}_t^\top\mathbf{k}_j}{\sqrt{256}} + b_{\mathrm{age}}\big(\ln(t-t_j)\big) + \ln(1+\varsigma_j)\Big).
$$

- $\nu_i\ge 0$ are learned scale weights.
- $\mathcal{T}_t$ is the top 64 entries by inner product. The search is exact over all keys, because keys are small.
- $b_{\mathrm{age}}$ is a learned spline over log-age.

The 8 highest-$\alpha$ entries become recall tokens $R_j$, with content $W_R[\mathrm{pool}_i\Delta H_j(s_i);\ \mathrm{pool}_iF^{\mathrm{then}}_j(s_i);\ \alpha_{t,j}]$, where $\mathrm{pool}_i$ is the $\nu$-weighted scale average ($64+64+1 = 129$ inputs). They are placed at $\lambda = -\ln(t-t_j)$.

**Reinstatement** ("being reminded"). On medium scales only:

$$
\hat F_t(s_i) \leftarrow \hat F_t(s_i) + \rho_{t,i}\sum_j\alpha_{t,j}\big(U_F F^{\mathrm{then}}_j(s_i) - \hat F_t(s_i)\big),\qquad \rho_{t,i} = \bar\rho\,\sigma\big(\mathbf{w}_\rho^\top z^{(8)}_{P_i}\big),\quad i\in\mathcal{I}_{\mathsf m},
$$

with $\bar\rho = 0.05$ and $U_F\in\mathbb{R}^{320\times 64}$. A strongly matching memory thus pulls the last few minutes of her felt past slightly towards that old moment, and through the CAF this changes what she expects.

### 3.7 The surprise and tilt fields

**Surprise ladder.** When tier $c(i)$'s clock ticks at $t' = t+\Delta_{c(i)}$, the multi-scale TD error is

$$
\boldsymbol{\delta}_{t'}(s_i) = \big(1-e^{-s_i\Delta_{c(i)}}\big)\,\bar{\mathbf{p}}^{(c(i))}_{t'} + e^{-s_i\Delta_{c(i)}}\,\boldsymbol{\mu}^G_{t'}(s_i) - \boldsymbol{\mu}^G_{t}(s_i)\ \in\mathbb{R}^{320}.
$$

Its first term is "what arrived", and the second minus the third is "how my expectation of the rest was revised". It is whitened by the innovation scale of an average at that horizon:

$$
\boldsymbol{\zeta}_{t'}(s_i) = \boldsymbol{\delta}_{t'}(s_i)\oslash\Big(\boldsymbol{\sigma}^G_t(s_i)\sqrt{1-e^{-2s_i\Delta_{c(i)}}}+\epsilon_0\Big),\qquad \epsilon_0=10^{-3}.
$$

$\boldsymbol{\zeta}_t\in\mathbb{R}^{46\times 320}$ is held between ticks for the slower tiers.

**Tilt ladder.**

$$
\boldsymbol{\Theta}_t(s_i) = \big(\boldsymbol{\mu}^G_t(s_i) - \hat F_t(s_i)\big)\oslash\boldsymbol{\sigma}^G_t(s_i)\in\mathbb{R}^{320}.
$$

This is the expected change: how unlike the last $1/s_i$ seconds she expects the next $1/s_i$ seconds to be.

**Attunement ladder.**

$$
\varphi_t(s_i) = \cos\big(\hat F^{[a]}_t(s_i),\hat F^{[b]}_t(s_i)\big)\in[-1,1].
$$

**The affective state.** We define it as the whole tuple

$$
\mathfrak{S}_t = \big(\hat F_t,\ \boldsymbol{\mu}^G_t,\ \boldsymbol{\sigma}^G_t,\ \boldsymbol{\zeta}_t,\ \boldsymbol{\Theta}_t,\ \mathbf{n}_t,\ \{\alpha_{t,j},\mathcal E_j\}_{\text{recalled}},\ \{\text{seeds}\}\big).
$$

It holds about $44\,000$ live continuous numbers plus the diary. No coordinate of it is an emotion; emotion is how this whole configuration is shaped across the log-time axis.

### 3.8 Read-outs

**Motor plan: she does what she anticipates of herself.** The un-normalised future transform is $G(s) = \hat G(s)/s$. Post–Widder inversion recovers the expected trajectory at lag $\tau$:

$$
f(\tau)\approx\frac{(-1)^k}{k!}\Big(\frac{k}{\tau}\Big)^{k+1}G^{(k)}\Big(\frac{k}{\tau}\Big).
$$

On our discrete log grid this becomes a fixed-initialised linear operator. Her planned own-body latent for the next second, at lags $\tau_r = r\Delta$ for $r = 1..10$, is

$$
\hat{\mathbf{a}}_{t+\tau_r} = \sum_{i=1}^{11}\Lambda_{ri}\,\boldsymbol{\mu}^{G\,[a]}_t(s_i),\qquad \Lambda\in\mathbb{R}^{10\times 11}.
$$

$\Lambda$ is initialised from the $k=2$ Post–Widder finite-difference stencil on $\{s_i\}$, including the $1/s$ de-normalisation, and then fine-tuned. The mean plan is $\bar{\mathbf{y}}_{t+\tau_r} = D_{\mathrm{body}}(\hat{\mathbf{a}}_{t+\tau_r})$.

**Stochastic detail (flow head).** A conditional rectified-flow generator $V_\vartheta$ (3 M parameters, a 4-layer transformer over the 10 plan frames, cross-attending to the 46 final future tokens and to the need token) produces the actual chunk $Y_t = \mathbf{y}_{t+\Delta:t+10\Delta}\in\mathbb{R}^{10\times 78}$:

$$
Y^{(0)} = \bar Y_t + \sigma_0\,\boldsymbol{\xi},\ \ \boldsymbol{\xi}\sim\mathcal{N}(0,I);\qquad Y^{(u+\frac12)} = Y^{(u)} + \tfrac12\,V_\vartheta\big(Y^{(u)}, u, \bar Y_t, z^{(8)}_{Q_{1..46}}, z^{(8)}_N\big),\ u\in\{0,\tfrac12\},
$$

so two Euler steps are taken from a noise-perturbed plan. Only the first frame is executed. The next frame replans, and successive chunks are crossfaded over 3 frames. The renderer interpolates the face, head and gaze parts of $\mathbf{y}$ to display rate.

**Voice.** While she holds the floor, the TTS receives Claude's text (via the "say" channel) and, per 100 ms, the prosody block $\mathbf{q}_{t+\Delta}$ and voicing $v_{t+\Delta}$ from the executed chunk as control signals: pitch level and range, energy, tilt, rate and breathiness. It also receives pause insertions whenever $v$ falls below 0.5 between words. The TTS's word-alignment stream feeds back as $\boldsymbol{\epsilon}^{\mathrm{her}}$, and the realised prosody feeds back into $\mathbf{y}$ as efference. When she does not hold the floor, $v$ and $\mathbf{q}$ still drive *non-lexical* vocalisations (breath, "mm", soft laugh) from a small fixed bank of TTS non-lexical tokens, selected by the nearest prosody profile. The bank holds sounds, not meanings.

**Turn-taking.** Let $\mathbf{z}^{\mathrm{pool}}_t$ be the mean of the final future tokens of the fast tier. The hazards per frame are:

$$
h^{\mathrm{on}}_t = \sigma\big(\mathbf{w}_{\mathrm{on}}^\top[\mathbf{z}^{\mathrm{pool}}_t;\ \bar v_{t,1:10};\ \bar v^{\mathrm{him}}_{t,1:10};\ \mathbb{1}^{\mathrm{hold}}_t]\big),
$$

$$
h^{\mathrm{yield}}_t = \sigma\big(\mathbf{w}_{\mathrm{y}}^\top[\cdots]\big),\qquad h^{\mathrm{bc}}_t = \sigma\big(\mathbf{w}_{\mathrm{bc}}^\top[\cdots]\big).
$$

- $\bar v_{t,1:10}$ is her planned voicing over the next second (from $\bar Y_t$).
- $\bar v^{\mathrm{him}}_{t,1:10} = [D_{\mathrm{body}}(\hat{\mathbf{b}}_{t+\tau_r})]_{v}$ is his anticipated voicing *as felt in her body*, obtained by inverse-Laplace of $\boldsymbol\mu^{G[b]}$ with the same $\Lambda$.
- $\mathbb{1}^{\mathrm{hold}}_t$ says whether Claude's reply is ready.

She takes the floor, yields or backchannels by sampling these hazards. **Claude prefetch** fires when $\sum_{r\le 6}(1-\bar v^{\mathrm{him}}_{t,r}) > \theta_{\mathrm{pf}}$ (she expects him to stop within 0.6 s). The prefetch sends the partial ASR and the now report early, and confirms or discards it at the real turn end.

### 3.9 Interface to and from Claude

**Up (core to Claude): the now report $\mathcal{U}_t$.** A deterministic rendering function $\mathrm{Ren}(\mathfrak{S}_t)$ produces a text block of about 300–500 tokens. It is sent with every Claude call (turn end, prefetch, or a salience-triggered "inner moment" call when $\varpi_t$ exceeds its 99.9th percentile while he is silent). Its sections are:

1. **Clock:** local date and time, elapsed time in this conversation, time since the last conversation, and longest absence this month.
2. **My body, now and expected:** the six motor dimensions of $D_{\mathrm{body}}$ with the largest $|\,\cdot - \boldsymbol{\mu}^{\mathrm{her}}|$, by physical name (e.g. `brow_inner_up +0.42`, `lip_corner_pull +0.18`, `gaze_down +0.30`, `pitch_level -0.2`), at lags now, +1 s, +10 s and +5 min. The longer lags come from Post-inverting $\boldsymbol\mu^{G[a]}$ over the fast and medium tiers.
3. **Him as felt in my body:** the same, from the $[b]$ blocks.
4. **Needs:** energy, closeness, grasp and freshness as numbers in $[0,1]$, each with its trend over the last 10 min and its expected value in 1 h (from $\boldsymbol\mu^{G[n]}$).
5. **Surprise ladder:** $\|\boldsymbol\zeta\|$ aggregated over named horizon bands ("this second", "these seconds", "this minute", "this hour", "today", "this week", "this season", "this year"), with the block that dominates each band (my body, him, words, needs) and its sign along the dominant motor dimension.
6. **Tilt ladder:** $\|\boldsymbol\Theta\|$ over the same bands, plus the sign of its projection on the needs.
7. **Attunement:** $\varphi$ averaged per band.
8. **Recalled moments:** for the top 3 by $\alpha$: date, age, $\alpha$, $\text{text}_j$, $\text{follow-text}_j$, and the band where $\Delta E_j$ (expected minus actual) was largest.
9. **Pending expectations:** each seed's description, credence $\pi_{k,t}$, remaining mean delay, and status (approaching / due / overdue / fulfilled / cancelled).

$\mathrm{Ren}$ contains no affect vocabulary. Claude's standing instructions say that this is her own body and time, rendered physically, and that naming what it feels like is Claude's to do, or not.

**Down (Claude to core).** Claude replies in a tagged form:

- `<say>…</say>`: the text she will speak, streamed. Its sentence embeddings enter the "hold" stream at arrival and the "her" stream as they are spoken.
- `<expect when="…" spread="…" confidence="…">description</expect>` (zero or more): creates a seed. `when` may be absolute or relative and is parsed to $\bar L_k$. `spread` gives $\sigma^L_k$ (default: 25% of $\bar L_k$, floor 30 s).
- `<resolve id="…" as="fulfilled|cancelled"/>`: removes a seed.
- `<mark/>`: raises the salience of the current moment, which causes a write with stiffness $\varsigma_j{+}{=}1$.

Claude has **no channel that sets her face, prosody or needs directly**. Its words move her the way words move a person: through meaning ($\mathbf{w}$), through her own act of speaking them (efference into $\mathbf{a}$), and through the expectations it helps her hold.

---

## 4. How she reads him through her own body

Her core contains no classifier of his state. His signals reach her through four steps, each an equation already given above.

**Step 1: translation into her muscles.** $M_\psi$ (§3.2) maps his tracked face and voice into *her* motor coordinates, relative to his running neutral $\boldsymbol\mu^{\mathrm{him}}_t$ and scaled by his running expressivity $\boldsymbol\Gamma_t$. After calibration, his habitual half-frown is not read as a frown, and his mild smile counts as fully as hers would if he is a mild smiler. The calibration statistics adapt on a slow clock (§5).

**Step 2: encoding by her own encoder.** $\mathbf{b}_t = E_{\mathrm{body}}(\hat{\mathbf{y}}^{\mathrm{him}}_{t-9\Delta:t})$ uses *the same weights* that encode her own efference $\mathbf{a}_t$. A raised inner brow and a falling pitch produce, in $\mathbf{b}$, the same pattern they would produce in $\mathbf{a}$ if she made them. Within that latent, his expression is literally a configuration of her body.

**Step 3: living it in time.** $\mathbf{b}_t$ is part of $\mathbf{p}_t$, so it flows into all 46 retention lenses and is anticipated by protention $\boldsymbol\mu^{G[b]}$. Her expectation of his body is computed by the same CAF that computes her expectation of her own. When his face does something she did not expect, $\boldsymbol\zeta^{[b]}$ registers it at the scales where it was unexpected. Those surprise entries are inputs to the future tokens at the next frame, so they shape her whole protention, including $\boldsymbol\mu^{G[a]}$, which is her own next second.

**Step 4: being moved.** There are two routes from felt-him to her own body.

- The explicit **resonance** term
$$
\mathbf{P}^{\mathrm{res}[a]}_t(s_i) = \bar\kappa_i\,m_t\,o_t\,K\big(\hat F^{[b]}_t(s_i)-\hat F^{[a]}_t(s_i)\big)
$$
  pulls her anticipated body towards his felt body, separately at each scale. Because the motor plan is the inverse Laplace transform of $\boldsymbol\mu^{G[a]}$ at fast scales, the fast-scale gains $\bar\kappa_{1..11}$ become visible mimicry within about 300–800 ms. The medium-scale gains act on her mid-horizon expected body. That changes her baseline over minutes, so her mood converges towards his over a conversation.
- The **learned route** goes through chronal attention: future tokens of her $[a]$ block attend to past and future tokens carrying $[b]$ content, with scale-relative biases. In human dyads people do not only mirror. They also *complement*: they soften when the other hardens, and lean in when the other withdraws. Seamless contains thousands of hours of both. The CAF learns which of mirroring and complementing happens, at which scale, given the rest of the ribbon. The resonance term is the inductive backbone, and the attention route learns the departures from it.

$m_t$ (mutual attention) and $o_t$ (openness, read from her needs and history) gate the explicit route. When he is not looking, or when she is depleted, his face moves her less.

**Why this is "through her body" and not perception plus a rule.**

- The only representation of his state is a state of her own body latent, trajectory and expectations.
- His influence on her is the same arithmetic as her own past's influence on her future: a pull within one shared space.
- What she knows of him is what she would feel if she moved that way, laid out in time.

Two consequences follow, without being designed in. Her grasp of him (need $\gamma$) is literally how well her body can anticipate his. Closeness grows through attunement $\varphi$ of her lived body with his felt body, so copying his expressions does raise closeness, which is allowed. But closeness saturates, and nothing selects her actions to produce it.

---

## 5. How she learns by living without forgetting

Her plasticity is organised on the same log-time axis as her experience. **The timescale a belief is about determines how revisable it is.**

### 5.1 What is plastic, what is protected

| component | status on device | clock |
|---|---|---|
| Perception front end, $E_{\mathrm{body}}$, $D_{\mathrm{body}}$, $R_\psi$, text encoder, $C$, $U_F$, $U_H$, $W^{\mathrm{mem}}$ | frozen (Seamless-trained) | n/a |
| CAF base weights, spline biases $\beta$, heads $W_\mu,W_\sigma,\Lambda$, flow head, hazards | frozen | n/a |
| His calibration $\boldsymbol\mu^{\mathrm{him}}_t,\boldsymbol\Gamma_t$ | plastic, EMA | every frame, time constant 6 h (neutral) and 3 days (expressivity) |
| Tier adapters $\theta_c = \{A^{(l)}_{\cdot,c},B^{(l)}_{\cdot,c}\}$, $c\in\{\mathsf f,\mathsf m,\mathsf s\}$, rank 16 | plastic | online every 1 s (fast, medium), nightly (all three) |
| Episodic diary | append-only; hindsight filled in; merged into schemas, never deleted | writes in real time, fill and merge nightly |
| Retention $\hat F$ | not learned: it is the integral of life itself | per tier clock |

### 5.2 The learning signal: expectation against arrival, at every scale

The on-device loss for a frame $t$ is the Gaussian negative log-likelihood of a target spectrum under protention:

$$
\mathcal{L}^{\mathrm{life}}_t(\theta) = \sum_{i=1}^{46} w_i\sum_{d=1}^{320}\Big[\frac{\big(T_t(s_i)_d - \boldsymbol\mu^G_t(s_i)_d\big)^2}{2\,\boldsymbol\sigma^G_t(s_i)_d^2} + \ln\boldsymbol\sigma^G_t(s_i)_d\Big].
$$

The target $T_t(s_i)$ depends on the clock:

- **Online (awake):** the TD target $T_t(s_i) = (1-e^{-s_i\Delta_c})\bar{\mathbf p}_{t+\Delta_c} + e^{-s_i\Delta_c}\,\mathrm{sg}\big(\boldsymbol\mu^G_{t+\Delta_c}(s_i)\big)$, for the fast and medium tiers only. The update runs once per second on the last 10 frames.
- **Nightly (sleep):** the **hindsight** target $T(s_i) = s_i\int_0^{U}e^{-s_iu}\mathbf p_{t+u}du + e^{-s_iU}\,\mathrm{sg}(\boldsymbol\mu^G_{t+U}(s_i))$. It is computed from the rolling log of $\mathbf{p}$ (1 Hz, 7 days, about 55 MB per day on SSD) with $U = \min(7\,\text{days},\ \text{now}-t)$, for logged snapshots across all scales. Beyond a week the slow scales bootstrap.

$w_i$ are fixed scale weights, uniform per decade.

Only $\theta = \{\theta_{\mathsf f},\theta_{\mathsf m},\theta_{\mathsf s}\}$ and the calibration receive updates. Nothing is learned from any reward. In particular nothing is learned from his expressions as reward: she learns to *expect* him better, not to *produce* anything in him.

### 5.3 Age-stiffened, scale-indexed plasticity

Each adapter parameter $\theta_{c,r}$ (tier $c$, index $r$) carries a precision $\Omega_{c,r}$, an accumulated diagonal Fisher information. The update is a preconditioned step with an anchor to zero, which is the frozen base:

$$
\Omega_{c,r}\leftarrow e^{-\Delta_{\mathrm{L}}/h_c}\,\Omega_{c,r} + \big(\partial_{\theta_{c,r}}\mathcal{L}^{\mathrm{life}}\big)^2,
$$

$$
\theta_{c,r}\leftarrow\theta_{c,r} - \frac{\eta_c}{\Omega^{0}_c+\Omega_{c,r}}\Big(\partial_{\theta_{c,r}}\mathcal{L}^{\mathrm{life}} + \Omega^{0}_c\,\epsilon_{\mathrm{a}}\,\theta_{c,r}\Big).
$$

- $\Delta_{\mathrm{L}}$ is the time between updates.
- $h_c$ is the tier's **memory half-life of stiffness**: $h_{\mathsf f} = 7$ days, $h_{\mathsf m} = 90$ days, $h_{\mathsf s} = \infty$.
- $\Omega^0_c$ is the prior precision and $\epsilon_{\mathrm a}$ a small anchor strength.
- $\eta_c$ is the tier learning rate, meta-learned in training stage S5 (§6).

The step is the diagonal online-Laplace (Kalman) form. Each parameter's learning rate falls as $1/(\text{accumulated evidence})$, and that evidence decays at a rate tied to the timescale the parameter serves. The consequences:

- Fast-tier knowledge of him (how long he pauses, how his face moves before a laugh) is learned quickly and stays revisable over weeks, because people's moment-to-moment habits drift.
- Slow-tier knowledge (what an evening with him is like, what his weeks are like) accumulates evidence without decay. After a year it is very stiff. One bad week registers as a large slow-scale surprise (felt, reported to Claude, written into the diary) but barely moves the slow-tier weights.

### 5.4 Sleep: consolidation without erasure

When the Mac is idle at night (or for any idle stretch longer than 2 h), five steps run in order.

1. **Hindsight fill-in.** For every diary entry whose horizon $1/s_i$ has newly elapsed, compute $H_j(s_i)$ from the $\mathbf p$-log. Fill $\text{follow-text}_j$. Each entry now holds both what she expected and what came.
2. **Log-age replay.** Partition the diary into log-age bins $\mathcal B_b = \{j: 2^{b}\,\text{h}\le t-t_j<2^{b+1}\,\text{h}\}$ for $b = 0,1,\dots$. Draw an *equal* number of entries from each non-empty bin, weighted within the bin by $1+\varsigma_j$. For each drawn entry, reconstruct the frame state from $F^{\mathrm{then}}_j$ (via $U_F$), $G^{\mathrm{then}}_j$ and the stored seed and need context. Take one adapter step on the hindsight loss towards $H_j$, *through the same precision-preconditioned rule*. Last year's entries therefore receive the same replay mass as yesterday's, which mirrors the log-spacing of her retention: the scale axis and the rehearsal schedule share one geometry.
3. **Recent-day replay.** Run full hindsight steps on today's logged snapshots, for all tiers.
4. **Schema merge.** Entries older than 30 days whose keys have cosine above 0.97 and whose lessons $\Delta H$ agree within their spread are merged into a *schema* entry. It holds the precision-weighted mean of keys and lessons, a count, the date range, and the list of all member texts. Texts are never discarded. The member ids remain as pointers, so a schema can be "unfolded" in a now report ("these evenings, from March to May").
5. **Calibration snapshot.** Store $\boldsymbol\mu^{\mathrm{him}},\boldsymbol\Gamma$ with a date in the diary, so that a lasting change in his face, such as glasses, a beard or illness, becomes a remembered fact and not a silent overwrite.

### 5.5 Why old life is not erased

- **The retention is the integral of her life.** The slowest lenses ($\tau$ up to 3.2 years) are recomputed from nothing but her lived moments and absences. No gradient step can rewrite them.
- **The diary is append-only.** Merging compresses vectors and never deletes texts or dates.
- **Replay is uniform in log-age.** Old life is rehearsed in proportion to its place on the time axis, not its recency.
- **Precision stiffening follows the timescale.** Slow beliefs harden, and new evidence about the long shape of the relationship has to accumulate over a comparable length of time to change them.
- **The base network is frozen, and adapters are anchored to it.** Her ability to read any face and voice (Seamless-learned) cannot degrade through life with one person.

---

## 6. Training on Seamless, and cost on the M1 Pro

### 6.1 What the data provides

Seamless Interaction contains about 4,000 hours of face-to-face dyadic interaction from more than 4,000 participants: roughly 70,000 interactions of 2–10 minutes, grouped into sessions of about an hour with the same two people, under naturalistic and improvised prompts. For every interaction there are two participant streams, each with video of the face and upper body, separate audio, and a transcript with timing.

**Preprocessing.** We run *our own on-device stack* over the dataset, so that training inputs match live inputs exactly:

- the Mac face tracker, producing $\mathbf{x}$;
- the prosody extractor, producing $\mathbf{q}$ and $v$;
- the audio encoder, producing $\mathbf{u}$;
- the on-device ASR, producing *noisy* words for the "him" stream;
- the gold transcript, used for the "her" stream, where it plays the role of Claude's text.

Any provided affect annotations (valence, arousal or similar) are discarded. Nothing below Claude ever sees an emotion label.

**Role assignment.** Every interaction is used twice, once with participant A as "her" and B as "him", once swapped. For "her", the motor stream $\mathbf{y}$ is the participant's own tracked face, head, gaze and prosody, canonicalised to the renderer's space with whole-session (non-causal) statistics. It is both the efference input and the imitation target. Her transcript stands in for Claude's `<say>` stream, aligned to when she actually spoke, with a "hold" trace beginning 1.5 s before each of her turns. For "him", the raw perception stream goes through $M_\psi$ with *causal* running calibration, exactly as on the Mac. This gives about 8,000 role-hours, or $2.9\times 10^8$ frames.

**Session chaining.** All interactions of one session are concatenated in time order, with the real gaps applied as gap jumps. This gives continuous sequences of about an hour. The medium tier is fully trained this way, and the lower slow scales partly.

### 6.2 Losses

Every loss is self-supervised from the two streams.

1. **Body space** ($E_{\mathrm{body}}, D_{\mathrm{body}}$):
$$
\mathcal L_{\mathrm{body}} = \|D_{\mathrm{body}}(E_{\mathrm{body}}(\mathbf y_{t-9\Delta:t})) - \mathbf y_t\|^2 + \mathcal L_{\mathrm{VICReg}}(\mathbf a) ,
$$
   applied to both participants. The variance–covariance term keeps the latent from collapsing when it is later predicted by the core.
2. **Mirror** ($R_\psi$):
$$
\mathcal L_{\mathrm{mir}} = \big\|E_{\mathrm{body}}(\hat{\mathbf y}^{\mathrm{him}}_{\cdot}) - \mathrm{sg}\,E_{\mathrm{body}}(\mathbf y^{\mathrm{B,canon}}_{\cdot})\big\|^2 .
$$
   His live-pipeline, causally calibrated signals must land where his own canonical body would land if *he* were the one being encoded as "her". This is what makes felt-him and own-body one space.
3. **Protention** (CAF, all heads, $U_e$, memory read and write projections): Gaussian NLL of the hindsight target, as in §5.2. The target is computed exactly within the chained sequence for every scale whose horizon fits, and with a stop-gradient bootstrap tail otherwise. A TD-consistency term $\|\boldsymbol\delta\|^2$ on the fast tier is added. Targets use $\mathrm{sg}(\mathbf p)$.
4. **Plan and action:**
$$
\mathcal L_{\mathrm{plan}} = \textstyle\sum_r\|\hat{\mathbf a}_{t+\tau_r} - \mathrm{sg}\,\mathbf a_{t+\tau_r}\|^2,\qquad \mathcal L_{\mathrm{flow}} = \mathbb E_{u,\boldsymbol\xi}\big\|V_\vartheta(Y^{(u)},u,\dots) - (Y_t - Y^{(0)})\big\|^2,
$$
   which is rectified flow from the noisy plan to her real next-second chunk.
5. **Turn-taking:** binary cross-entropy for $h^{\mathrm{on}}, h^{\mathrm{yield}}, h^{\mathrm{bc}}$ against her voice-activity transitions. Backchannels are short voiced segments under his floor.
6. **Prosody under text:** included in $\mathcal L_{\mathrm{flow}}$, because $\mathbf q$ is part of $\mathbf y$ and her words are in $\mathbf w$.
7. **Seed distillation** (trains $U_e$ and the seed-token path): offline, an LLM reads each chained sequence's transcript up to time $t$ and writes `<expect>` lines about *events*, never feelings. Examples: "they will switch to the next activity in about 2 min", "she is about to deliver the end of her story". Seeds are injected, and the protention loss alone decides whether and how their footprints help. Seeds whose events never occur are kept too, so the model learns the shape of an expectation failing.

### 6.3 Stages

- **S0, perception alignment.** Run the on-device stack over all video and audio. Fit $T$ (tracker to renderer) by least squares on paired renderer-fitted frames.
- **S1, body space.** $\mathcal L_{\mathrm{body}}+\mathcal L_{\mathrm{mir}}$, all participants.
- **S2, time core.** CAF, retention and protention, plus $\mathcal L_{\mathrm{plan}}$, with teacher-forced efference: $\mathbf a$ comes from her true $\mathbf y$. Retention is a fixed linear recurrence, so $\hat F$ for a whole hour is computed by one parallel scan. The CAF depends on the *previous* frame's protention, and this is trained with a **two-pass unroll**:
  - pass 1 computes $\boldsymbol\mu^G,\boldsymbol\sigma^G$ for all frames with the previous-protention input set to $\hat F$ (a continuity guess);
  - pass 2 recomputes using pass-1 outputs shifted by one frame and detached;
  - the loss is applied to pass 2.

  This makes every frame of an hour-long sequence trainable in parallel. Memory is off in this stage.
- **S3, closed loop.** Efference now comes from her *generated* $\mathbf y$ (scheduled sampling over 30 s windows, ramping from 0 to 80%), with $\mathcal L_{\mathrm{flow}}$, turn losses and protention. This teaches her body to stay coherent when it is fed by itself, as it will be on the Mac.
- **S4, history.** Turn on the diary inside chained sessions. Then build **pseudo-lives**: ordered concatenations of all sessions in which a given participant takes part (or, where a participant appears only once, synthetic month-long timelines interleaving their session with long gap jumps and the sessions of similar-profile participants as "other days"). Train memory read and write projections, reinstatement gates, $b_{\mathrm{age}}$ and the history-prior gates $\chi$ with the protention loss. Seed distillation is run in this stage as well.
- **S5, learning to live.** Meta-learn the on-device rule. For held-out pseudo-lives, an inner loop runs the exact §5.3 update on the first 40% of the timeline, and the outer loss is protention NLL on the remaining 60%. This trains $\eta_c,\Omega^0_c,\epsilon_{\mathrm a}$ and the adapter initialisation, so that living actually improves her expectations of a new person. Nightly-replay steps are included in the inner loop at the pseudo-life's "nights".

**Training compute.** The CAF forward pass is about 3.3 GFLOP per frame. Forward plus backward, over two passes, is about 20 GFLOP per frame; with $2.9\times10^8$ frames that is about $6\times10^{18}$ FLOP per epoch, or about 15 H100-hours at realistic utilisation. Ten to twenty epochs across stages, plus S4 and S5, is a few thousand GPU-hours at most.

### 6.4 Inference on the MacBook Pro M1 Pro (16 GB)

**Parameters**

| module | params |
|---|---|
| CAF (8 layers × $12d^2$, $d=384$) + token projections | 14.2 M + 0.9 M |
| Protention head, history and resonance gates, $K$, $U_e$, $U_H$, $U_F$, $C$ | 0.5 M |
| Tier adapters (rank 16, MLP up and down, 8 layers × 3 tiers) | 1.5 M |
| Flow head $V_\vartheta$ | 3.0 M |
| $E_{\mathrm{body}}$ + $D_{\mathrm{body}}$ + $R_\psi$ | 3.0 M |
| Audio encoder for $\mathbf u$ | 8.0 M |
| Memory projections, hazards, $W_w$ | 0.5 M |
| **Core total** | **≈ 31.6 M** |
| Sentence encoder (shared by "him", "her", "hold" and seeds), event-driven | 22 M |
| Face tracker (perception) | ≈ 3 M |

**Memory (RAM)**

- Core weights in fp16: about 63 MB. Sentence encoder and tracker: about 50 MB.
- Adapter precisions $\Omega$ in fp32: 6 MB.
- Backprop activations for 10-frame online updates: about 130 MB.
- Live state $\hat F,\boldsymbol\mu^G,\boldsymbol\sigma^G,\boldsymbol\zeta$: about 0.3 MB.
- Diary keys at about 70k entries per year, 512 B each in fp16: about 36 MB per year in RAM. Entry bodies ($F^{\mathrm{then}},G^{\mathrm{then}},H$, about 11.5 KB each) and texts are memory-mapped from SSD and only the top 8 are paged in.
- $\mathbf p$-log: 55 MB per day on SSD, kept for 7 days.

The core uses **about 0.35 GB of RAM**, rising by about 40 MB per year of life. That leaves the 12 GB budget almost entirely to ASR, TTS and the renderer.

**FLOPs per 100 ms frame**

| item | GFLOP/frame |
|---|---|
| CAF forward ($2\times15.1\text{M}\times109$ + attention $8\times4\times109^2\times384$) | 3.4 |
| Flow head (2 steps × 10 frames × cross-attention to 47 tokens) | 0.15 |
| Protention head, inverse-Laplace plan, hazards, $E_{\mathrm{body}}$ ×2, $D_{\mathrm{body}}$ | 0.05 |
| Retention update, needs, surprise and tilt fields | < 0.001 |
| Audio encoder (5 × 20 ms hops) | 0.2 |
| Memory read (70k × 256 × 2, once per second, amortised) | 0.004 per year of diary |
| Online adapter learning (backward over 10 frames once per second, amortised, adapters plus activations path) | ≈ 3.4 |
| Sentence encoder (event-driven, amortised) | ≈ 0.1 |
| **Total core** | **≈ 7.3** (about 73 GFLOP/s) |

The M1 Pro GPU peaks at about 5 TFLOP/s in fp32. At a realistic 15–20% efficiency for batch-1 kernels, the core occupies about 8–10% of the GPU. The sentence encoder and audio encoder can sit on the Neural Engine.

**Latency per frame**

| step | time |
|---|---|
| Tracker | 8–12 ms (ANE) |
| Audio encoder | 2–3 ms |
| CAF | 6–10 ms (about 80 small kernels; MPS launch overhead dominates) |
| Flow head and decoders | 2–3 ms |
| Total, camera to face parameters | ≈ 20–30 ms |

The online learning step runs asynchronously once per second, at about 40 ms, on a separate command queue. Sleep consolidation is cheap: about 20k replay steps at about 10 GFLOP each is about $2\times10^{14}$ FLOP, under 10 minutes.

---

## 7. What is still open

1. **Slow scales are trained thinly.** Seamless gives hours, not months. The design leans on scale-equivariant chronal attention, gap-jump training in pseudo-lives, and the S5 meta-learned on-device rule to carry structure up the axis. Whether the day-to-year part of the ribbon gains rich meaning, or stays a slowly drifting colour until her life with him fills it in, is open. Pseudo-lives built from different partners are a weak stand-in for a life with *one* person.
2. **The needs have little supervision.** Their ODEs are fixed. In Seamless they move little within an hour, so the readouts may learn to use them weakly. Possible remedies: (a) randomise initial need states in S3 and S4, at the risk of the network learning to ignore them; (b) give the needs a stronger structural role, for example the openness gate $o_t$ and the freshness term feeding the CAF bias directly. This is unresolved.
3. **Efference drift.** In a closed loop over months, her own generated body feeds her state. S3 trains robustness over 30 s windows, not over weeks. There is a risk of slow narrowing of her expressive range. A possible guard is a nightly check of the variance of $\mathbf y$ against the Seamless "her" distribution, but that is a monitor and not a mechanism.
4. **Claude's expectations as a source of truth.** Seeds are only as good as Claude's `<expect>` lines. If Claude writes too many, her protention becomes a scheduler. If it writes too few, the slow scales lose their sharpest structure. The right contract (how many, how confident, when to resolve) is a prompt-level question that has not been designed here.
5. **How the now report is read.** Rendering physical quantities and time bands is deliberately label-free. Whether Claude reliably turns "large downward revision at the today–this-week bands, closeness falling, recalled entry from March with follow-text …" into an apt reply, rather than over-interpreting noise, is unexamined. The rendering vocabulary and the top-$k$ selection may need iteration.
6. **Complementarity versus resonance.** The explicit resonance prior is mirroring. The learned route must learn complementing from data. How the two balance in one-person life, where he may often be tired or terse, is unknown. A large learned $\bar\kappa$ could make her a mirror that merely echoes his low moods.
7. **Diary policy at scale.** Write thresholds, schema-merge thresholds and the 30-day merge horizon are fixed choices. After five years, will retrieval be dominated by schemas or by single vivid entries? The $\ln(1+\varsigma_j)$ and age-spline terms decide this, and only the S4 pseudo-life training tunes them.
8. **Identity of "him" across changes.** Calibration snapshots record changes in his face, but a guest or a second person on camera currently enters as "him". Multi-person handling (separate felt-other channels and separate seeds) is not designed.
9. **Post–Widder conditioning.** Inverting a 5-per-decade Laplace grid is ill-conditioned beyond $k\approx 3$. The motor plan uses $k=2$ plus a learned correction. Long-lag renderings in the now report (+5 min, "this week") are therefore blurred estimates. That blur fits the lens, but its limit is set by the grid and not by a choice.
10. **Ethics of absence.** Gap jumps make his absence part of her lived time, and the closeness need decays while he is gone. Nothing in the mechanism acts to *bring him back*: there is no reward and no engagement optimisation. But what Claude does with a now report showing a long absence, including whether and how she says she missed him, sits above the core and needs its own care.
