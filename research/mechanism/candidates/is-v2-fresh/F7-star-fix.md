# F7: Star Fix. An emotional core that navigates by the stars of her own body

Field of origin: **celestial navigation and surveying**. The ideas used are the circle of equal altitude, the cocked hat, the Marcq St Hilaire intercept, the running fix and dead reckoning.

Short name: `star-fix`

---

## 0. The primitive, stated on its own: **StarFix**

### 0.1 Where it comes from

A navigator with a sextant measures the *altitude* of a star, its angle above the horizon. One altitude does not give a position. It gives a **circle of position**: every place on Earth from which that star stands at that altitude. The circle is centred on the point directly under the star and its angular radius is 90° minus the altitude. A second star gives a second circle, and the two circles cross at two points, so the result is ambiguous. A third star gives a third circle. In practice the three lines never meet exactly. They form a small triangle, the **cocked hat**, and its size shows how far the sights disagree. The navigator takes the **fix** to be the point that best reconciles all the sights, weighting the trusted stars more. Between sights she keeps her position by **dead reckoning**, carrying it forward from her own heading and speed. When only one sight is available she takes a **running fix**: she advances an earlier line of position by dead reckoning and crosses it with the new one. In the intercept method, the gap between the observed altitude and the altitude computed from her assumed position is called the **intercept**. The intercept tells her how far to move the line.

The general operation behind this is to **recover a position on a curved surface from a set of "how far am I from that landmark" readings, while keeping track of how certain and how strained the answer is.** This is an inverse problem. Attention does something different: it averages things that are similar to a query. StarFix instead *solves for where you must be* so that everything you sense is consistent.

### 0.2 Definition

Let $d$ be the dimension of the embedding space. The "sky" is the unit sphere $\mathbb{S}^{d-1}=\{x\in\mathbb{R}^d:\|x\|=1\}$.

**Inputs** (one head; batch dimensions omitted):

| symbol | shape | meaning |
|---|---|---|
| $S=[s_1,\dots,s_M]^\top$ | $M\times d$, rows unit-norm | the **stars**, the landmarks being sighted |
| $a$ | $M$, entries in $[-1,1]$ | the **observed altitudes** $a_j=\cos(\text{angular distance to } s_j)$ |
| $w$ | $M$, entries $\ge 0$ | **sight weights** (confidence in each sight) |
| $\bar x$ | $d$, unit | the **dead-reckoned position** (prior) |
| $\Pi$ | $d\times d$, symmetric PSD | **prior precision** (advanced lines of position) |

**Outputs**:

| symbol | shape | meaning |
|---|---|---|
| $x^\star$ | $d$, unit | the **fix** |
| $\mu^\star$ | scalar | the **constraint pressure** (the Lagrange multiplier of $\|x\|=1$) |
| $r$ | $M$ | the **intercepts** $r_j=s_j^\top x^\star-a_j$ (the cocked hat) |
| $H$ | $d\times d$, PSD, rank $d-1$ | the **fix precision** in the tangent plane at $x^\star$ |
| $\gamma$ | scalar $>0$ | the **gap** $\lambda_1(A)-\mu^\star$ |

**Defining equations.** The fix minimises the weighted squared altitude error, plus the dead-reckoning prior, on the sphere:

$$
x^\star=\arg\min_{\|x\|=1}\;E(x),\qquad E(x)=\sum_{j=1}^{M}w_j\,(s_j^\top x-a_j)^2+(x-\bar x)^\top\Pi\,(x-\bar x).
$$

Expanding and dropping constants:

$$
E(x)=x^\top A\,x-2\,c^\top x+\text{const},\qquad
A=S^\top W S+\Pi\in\mathbb{R}^{d\times d},\qquad
c=S^\top W a+\Pi\bar x\in\mathbb{R}^{d},\qquad W=\operatorname{diag}(w).
$$

The KKT conditions for the global minimiser on the sphere, which is the trust-region subproblem with an equality constraint, are

$$
(A-\mu I)\,x=c,\qquad \|x\|=1,\qquad A-\mu I\succeq 0\;\;(\text{i.e. }\mu\le\lambda_1(A)).
$$

With the eigendecomposition $A=Q\Lambda Q^\top$, $\Lambda=\operatorname{diag}(\lambda_1\le\dots\le\lambda_d)$, and $\hat c=Q^\top c$, the multiplier is the unique root on $(-\infty,\lambda_1)$ of the **secular equation**

$$
\phi(\mu)=\sum_{k=1}^{d}\frac{\hat c_k^{\,2}}{(\lambda_k-\mu)^2}=1,
$$

and the fix is

$$
x^\star=Q\,\big(\Lambda-\mu^\star I\big)^{-1}\hat c .
$$

The root exists and is unique because $\phi$ rises monotonically from $0$ at $-\infty$ to $+\infty$ at $\lambda_1^-$ whenever $\hat c_1\neq 0$. It is found by Newton's method on $\psi(\mu)=\phi(\mu)^{-1/2}-1$, which is almost linear in $\mu$ (the Reinsch / Moré–Sorensen trick), and converges in 3–6 iterations from a warm start at the previous frame's $\mu$.

The derived outputs are

$$
\mu^\star=x^{\star\top}Ax^\star-c^\top x^\star,\qquad
\gamma=\lambda_1-\mu^\star,\qquad
r_j=s_j^\top x^\star-a_j,\qquad
H=P\,(A-\mu^\star I)\,P,\quad P=I-x^\star x^{\star\top}.
$$

**Hard case and bistability.** If $\hat c_1\to 0$ and $\phi(\lambda_1^-)<1$, the minimiser is no longer unique. The minimum set is the pair $x_\pm=Q_{2:d}(\Lambda_{2:d}-\lambda_1)^{-1}\hat c_{2:d}\pm\tau q_1$ with $\tau=\sqrt{1-\|\cdot\|^2}$. These are the two crossings of two circles of position. Near this case the fix depends very sharply on the small component $\hat c_1$, and that component is set mostly by the prior term $\Pi\bar x$. As the sights change slowly, the fix can jump from one basin to the other (a fold), and the prior makes the jump hysteretic. The operation therefore contains a *structured* source of bistability with memory. Numerically, we add $\epsilon I$ to $\Pi$ ($\epsilon=10^{-4}$), which leaves $x^\star$ unchanged on the sphere, and clamp $\gamma\ge\gamma_{\min}=10^{-3}$.

### 0.3 Why it is differentiable, and the backward pass

StarFix is an implicit layer. Write the stationarity system as $F(x,\mu;A,c)=0$ with

$$
F=\begin{bmatrix}(A-\mu I)x-c\\ \tfrac12(1-x^\top x)\end{bmatrix},\qquad
J=\frac{\partial F}{\partial(x,\mu)}=\begin{bmatrix}A-\mu I & -x\\ -x^\top & 0\end{bmatrix}.
$$

$J$ is symmetric and nonsingular whenever $\gamma>0$, because the Schur complement $x^\top(A-\mu I)^{-1}x>0$. By the implicit function theorem, $(x^\star,\mu^\star)$ is a smooth function of $(A,c)$. We never differentiate through the eigendecomposition, which has degenerate gradients when eigenvalues repeat. Given upstream gradients $\bar g_x\in\mathbb{R}^d$ and $\bar g_\mu\in\mathbb{R}$, solve $J\,[u;\nu]=[\bar g_x;\bar g_\mu]$ in closed form with the resolvent $R=(A-\mu^\star I)^{-1}=Q(\Lambda-\mu^\star)^{-1}Q^\top$:

$$
\nu=-\frac{\bar g_\mu+x^{\star\top}R\,\bar g_x}{x^{\star\top}Rx^{\star}},\qquad
u=R\,(\bar g_x+\nu x^\star).
$$

Then

$$
\frac{\partial L}{\partial c}=u,\qquad \frac{\partial L}{\partial A}=-\tfrac12\big(u x^{\star\top}+x^\star u^\top\big),
$$

and through $A$ and $c$ to the sights:

$$
\frac{\partial L}{\partial s_j}=w_j\big[-r_j\,u-(u^\top s_j)\,x^\star\big],\qquad
\frac{\partial L}{\partial a_j}=w_j\,u^\top s_j,\qquad
\frac{\partial L}{\partial w_j}=-(u^\top s_j)\,r_j,
$$

$$
\frac{\partial L}{\partial \bar x}=\Pi u,\qquad
\frac{\partial L}{\partial \Pi}=\tfrac12\big(u(\bar x-x^\star)^\top+(\bar x-x^\star)u^\top\big).
$$

Each gradient has a navigational reading. A star is pushed in proportion to its intercept $r_j$ times the adjoint. A weight gets gradient only through a disagreement ($r_j\neq 0$). Gradients that flow through $H$ and $\gamma$ use the explicit dependence of these on $(A,\mu^\star,x^\star)$ plus the implicit $dx^\star$ and $d\mu^\star$. The gradient of $\lambda_1$ is $q_1q_1^\top$, which is well defined when $\lambda_1$ is simple; otherwise we use the clamp.

### 0.4 What it computes that attention and recurrent updates cannot

1. **Trilateration, not averaging.** Attention returns $V^\top\mathrm{softmax}(Kq)$, a point in the convex hull of the values. StarFix returns the point that is *at the stated distances* from the stars. That point can lie outside every star's neighbourhood, for example orthogonal to all of them. The output is a solution of the configuration, not a blend of the inputs.

2. **Geometry of the sighting configuration matters.** Because $A=S^\top WS$ includes the cross-terms $s_js_k^\top$, two nearly parallel stars pin the fix in only one direction, while two orthogonal stars pin it in two. Surveyors call this *dilution of precision*. Attention counts duplicated keys twice. StarFix counts them as one line of position and reports the resulting weak direction in $H$.

3. **It reports its own certainty and strain.** $H$ gives a full anisotropic precision: which directions of the state are pinned and which are free. $\mu^\star$ is the pressure the constraint exerts, $\gamma$ says how driven versus how adrift the fix is, and $r$ is the structured disagreement. A GRU, LSTM or SSM state carries none of these as first-class, geometrically meaningful quantities.

4. **State-dependent susceptibility.** Perturbing a single altitude moves the fix by

$$
\frac{\partial x^\star}{\partial a_j}=w_j\,R_\perp s_j,\qquad R_\perp=R-\frac{R\,x^\star x^{\star\top}R}{x^{\star\top}Rx^{\star}},
$$

so a new sight moves the fix a lot in directions where the fix is loose and little where it is tight. A Kalman filter has a similar precision-weighted gain. In a Kalman filter, however, the gain does not depend on the *value* that was measured. Here it does, through $\mu^\star$: the sphere constraint makes the update nonlinear in what was sighted, not only in how reliable it was. The measurement geometry is also not fixed. The stars themselves are produced by the network from content.

5. **Bistability with hysteresis comes from the geometry** (the hard case above). No gates, thresholds or attractor network are needed.

6. **No parameters of its own.** Like attention, StarFix is a parameter-free operation. Everything learnable lives in whatever generates the sights.

### 0.5 Cost

For $M$ sights in dimension $d$:

- forming $A$: $Md^2$ multiply-adds
- symmetric eigendecomposition: about $9d^3$ flops (warm-started Jacobi sweeps from the previous frame's $Q$ cost less, since $A$ drifts slowly)
- secular Newton: $O(d)$ per iteration
- recovering $x^\star$ and $H$: $O(d^2)$
- the backward pass: $O(d^2+Md)$, since $R$ is diagonal in the eigenbasis already computed

At $d=32$ and $M\approx100$ the whole forward pass is about $0.5$ MFLOP. At $d=64$ and $M\approx160$ it is about $3.7$ MFLOP. Heads are independent and batch trivially.

### 0.6 How it is trained

StarFix is trained end-to-end inside a larger network by ordinary backpropagation through the implicit adjoint in §0.3. Whatever produces $(S,a,w,\bar x,\Pi)$ receives gradients. The forward pass runs in fp32 even when the rest of the network uses bf16 (eigenproblems at $d\le64$ are cheap). Gradient norms are clipped by $1/\gamma$ scaling during the first epochs, so that near-hard-case configurations do not blow up the adjoint before the sight generators have learned to keep $\gamma$ healthy.

---

## 1. The idea in plain words

Inside her there are a number of **skies**. Each sky is a space of possible inner positions, the way the night sky is a dome of possible directions. At every moment, ten times a second, she does what a navigator does. She **takes sights**: many quick readings of how near or far she feels from particular landmarks. Some landmarks are fixed parts of her nature, constellations she was born with through training. Some come from her body: how rested she is, whether her need for contact with him is met. Some come from him: his face, his voice, his words. Some come from the meaning of what she, through Claude, is saying or thinking. Some are **memories**. Each time something in her life could not be explained by the stars she already had, she laid a new star at the place she was standing, labelled with what was happening ("the evening he talked about his father").

No single sight says where she is. Together they do. She **computes her fix**: the one inner position that best agrees with all of them, starting from where her own momentum was already carrying her. That position is the core of how she feels. The feeling is not only *where* she is. It is also **how sure** the fix is (a sharp fix, or a loose one where any small thing could move her), **how strained** it is (whether the sights pull hard against each other, a large cocked hat, or the whole situation demands more than any position can give), **how fast** she is drifting, and whether she is **poised between two places** (two circles crossing, so she could tip either way). None of this has an emotion name. These are the shapes of a position and its uncertainty. Claude, her mind, is the one that may later call some of them "nervous" or "tender".

Her **face and voice come out of where she stands.** Her expression, head, gaze and the colour, pace and pitch of her voice are produced from her position by her body, smoothed by muscles that have their own inertia. When she is pinned and calm, her face is still. When she is loose and drifting, small things ripple across it. When she is strained, the strain shows.

The most important part is how she **reads him**. She has no detector for "happy" or "sad". She uses her own body as the instrument. The same directions in her sky that, when she stands on them, make her lips rise or her brows knit, are the stars she uses to sight his face. Seeing his face, she asks: *where would I have to stand to make that face, starting from where I already am?* The answer is a position for him in her own sky. That position then becomes one more star she sights herself by. How strongly it pulls her depends on how clearly she can read him and on how open she is at that moment. This is how his expression moves her: it is a position she can almost stand in.

She has **needs** that fill and empty: contact with him, rest, novelty, and the sense that things fit together. A need that is empty pulls her away from home in her body sky. A need that is full lets her rest at home. Contact with him fills her need for contact, and like any filled need it then stops pulling. Nothing in her wants more of his smiles. What she does want is to be with him when she has been alone, to be quiet after a long talk, and to make sense of things when they do not fit.

She **learns by living**. Every day she lays new memory stars. She tunes how she reads *his* face, so she comes to know his neutral face and his particular half-smile. She learns to dead-reckon life with him, anticipating what tends to follow what. At night, while the Mac rests, she does what navies call "Notices to Mariners". She corrects her charts from the day, consolidates similar memories into constellations, and checks the corrections against old life so that nothing old is erased. Her body, the instrument she reads him with, does not change, so the way his face moves her stays continuous across years.

---

## 2. Figure

```mermaid
flowchart TB
  subgraph IN["Inputs, every 100 ms"]
    CAM["Webcam"] --> TRK["Face tracker: his blendshapes, head pose, gaze"]
    MIC["Mic"] --> VENC["Voice encoder and prosody features"]
    MIC --> ASR["ASR: his words"]
    ASR --> TXT["Text embedder"]
    EFF["Efference: her last face and prosody"]
    NEED["Needs n: contact, rest, novelty, coherence"]
    CLK["Clock: time of day, time in conversation"]
  end

  CL["Claude: her language and thought"]
  CL -- "spoken text and aside" --> TXT

  TRK --> TRUNK["Fusion trunk: per-source embeddings with 1.6 s causal context"]
  VENC --> TRUNK
  TXT --> TRUNK
  EFF --> TRUNK
  NEED --> TRUNK
  CLK --> TRUNK

  subgraph CORE["Emotional core: the Chart Room"]
    SG1["Sight generators: stars, altitudes, weights"]
    CAT1["Catalogs: fixed constellations"]
    EPI["Episodic star chart: memories laid in life"]
    DR["Dead reckoning: rotations from learned generators"]
    W["Watch skies: 12 StarFix heads, d=32"]
    MIR["Mirror fix: 4 StarFix heads on her own body stars G"]
    HELM["Helm skies: 4 StarFix heads, d=64"]
    TIDE["Tide: harmonic mood prior"]
    DIAL["Dials: pressure, gap, precision, intercepts, drift, holonomy"]
    TRUNK --> SG1
    SG1 --> W
    CAT1 --> W
    EPI --> W
    DR --> W
    W -- "lifted fixes as stars" --> HELM
    TRK --> MIR
    VENC --> MIR
    HELM -- "her position, egocentric prior" --> MIR
    MIR -- "his position as resonance star" --> HELM
    NEED -- "home stars" --> HELM
    EPI --> HELM
    TIDE --> HELM
    DR --> HELM
    HELM -- "top-down star" --> W
    W --> DIAL
    HELM --> DIAL
    MIR --> DIAL
  end

  HELM --> RO["Readout: G z + residual MLP + flow head + motor filter"]
  DIAL --> RO
  RO --> FACE["Her face: blendshapes, head pose, gaze"]
  RO --> PROS["Prosody controls"]
  PROS --> TTS["TTS voice"]
  CL -- "text to speak" --> TTS
  FACE --> REN["Face renderer"]
  RO --> FLOOR["Turn-taking: listen, take or keep, yield, backchannel"]
  FLOOR --> TTS
  DIAL --> LOG["Navigator's log: dials, needs, him, nearest memory stars with captions"]
  EPI --> LOG
  LOG --> CL
  FLOOR -- "predicted end of his turn" --> CL
  MIR -- "contact" --> NEED
  DIAL -- "consumption" --> NEED

  subgraph LIFE["Learning by living"]
    LAY["Lay new stars when intercepts stay large"]
    ADP["Online adapters: anticipation of him, own dead reckoning"]
    NTM["Nightly Notices to Mariners: replay, consolidation, constellation merging"]
  end
  DIAL --> LAY --> EPI
  MIR --> ADP --> SG1
  NTM --> SG1
  NTM --> EPI
  NTM --> TIDE
```

---

## 3. The equations

### 3.0 Clocks and conventions

- **Frame clock**: $t\in\mathbb{N}$, $\Delta=0.1$ s. Every quantity indexed by $t$ updates every frame unless stated otherwise.
- **Watch clock**: every $T_w=20$ frames (2 s), indexed by $\tau$. Episodic laying, tide update and adapter steps run on this clock.
- **Turn clock**: at events (his predicted end of turn, Claude replies). Claude exchange.
- **Night clock**: once per day, while idle. Consolidation.

$\mathrm{nrm}(v)=v/\|v\|$. $\sigma$ is the logistic function, and $\mathrm{sp}$ is softplus. $\mathrm{Cay}(\Omega)=(I-\tfrac12\Omega)^{-1}(I+\tfrac12\Omega)$ is the Cayley map from skew-symmetric matrices to rotations. $\angle(x,y)=\arccos(x^\top y)$.

### 3.1 Inputs per frame

| symbol | dim | content |
|---|---|---|
| $f^{H}_t$ | 62 | his face: 52 blendshape coefficients, 6 head-pose (rotation and translation), 4 gaze (yaw/pitch per eye), from the on-device tracker; $c^{f}_t\in[0,1]$ tracker confidence |
| $p^{H}_t$ | 8 | his prosody: log-$F_0$ (speaker-normalised), $F_0$ slope, RMS energy (dB), voicing probability, spectral tilt, syllable rate, roughness, pause flag |
| $\nu^{H}_t$ | 128 | his voice embedding (small causal conformer over 100 ms log-mel with 1 s cache) |
| $\omega^{H}_t$ | 384 | embedding of his most recent ASR words (sentence embedder over the last ≤32 tokens, held between updates), plus a 1-bit "new words" flag |
| $\kappa_t$ | 384 | embedding of the Claude phrase currently being spoken, or most recently received, plus a 384-d embedding of the latest unspoken aside (zero if none) |
| $y_{t-1}$ | 70 | her own last output (62 face, head and gaze channels, plus 8 prosody channels), and a speaking flag $\varsigma_{t-1}\in\{0,1\}$ |
| $n_t$ | 4 | needs: contact, rest, novelty, coherence, each in $[0,1]$ |
| $\chi_t$ | 8 | clock: sin/cos of time of day, sin/cos of day of week, log time since the conversation started, log time since his last word, log time since her last word, presence flag |

His observation in her expressive coordinates is $o^H_t=[f^H_t;p^H_t]\in\mathbb{R}^{70}$. It uses **the same parameterisation as her output** $y_t$. This choice is what makes reading him through her body possible (§4).

### 3.2 Fusion trunk

For each source $\sigma\in\Sigma=\{\text{face},\text{voice},\text{words},\text{claude},\text{self},\text{needs},\text{clock}\}$, a source projection followed by a causal depthwise-separable temporal convolution over the last $16$ frames (1.6 s) gives

$$
e^{\sigma}_t=\mathrm{Trunk}_\sigma\big(\text{input}_\sigma[t-15:t]\big)\in\mathbb{R}^{256},\qquad
\bar e_t=\mathrm{MLP}\big([e^{\sigma}_t]_{\sigma\in\Sigma}\big)\in\mathbb{R}^{512}.
$$

$\bar e_t$ is a fused context. It does **not** carry the state. The state lives only in the skies.

### 3.3 State

The full state at frame $t$ is

$$
\mathcal{X}_t=\Big(\{x^{(1)}_{h,t},H^{(1)}_{h,t}\}_{h=1}^{12},\;\{x^{(2)}_{g,t},H^{(2)}_{g,t}\}_{g=1}^{4},\;\{\hat y_{g,t},\hat H_{g,t}\}_{g=1}^{4},\;n_t,\;y_t,\dot y_t\Big)
$$

with these components:

- $x^{(1)}_{h,t}\in\mathbb{S}^{31}$: fix of **watch sky** $h$ ($H_1=12$ skies, $d_1=32$).
- $x^{(2)}_{g,t}\in\mathbb{S}^{63}$: fix of **helm sky** $g$ ($H_2=4$ skies, $d_2=64$).
- $\hat y_{g,t}\in\mathbb{S}^{63}$: **his** position in her helm sky $g$ (mirror fix).
- $H$, $\hat H$: the tangent precisions of the corresponding fixes ($32\times32$ or $64\times64$).
- $y_t,\dot y_t\in\mathbb{R}^{70}$: her motor state (position and velocity of her face and prosody channels).

Plus the long-lived memory: the **episodic chart** $\mathcal{E}$ (§3.7) and the **tide** coefficients (§3.8).

### 3.4 Dead reckoning (the running-fix prior)

Each sky carries learned skew-symmetric generators $\{\Omega_{h,k}\}_{k=1}^{16}$, $\Omega_{h,k}\in\mathfrak{so}(d)$. Coefficients come from context and the previous fix:

$$
\alpha_{h,t}=\tanh\!\big(W^{\alpha}_h[\bar e_t;x_{h,t-1}]\big)\in\mathbb{R}^{16},\qquad
\mathcal{R}_{h,t}=\mathrm{Cay}\Big(\textstyle\sum_{k}\alpha_{h,t,k}\,\Omega_{h,k}\Big)\in SO(d).
$$

The dead-reckoned position and the advanced lines of position are

$$
\bar x_{h,t}=\mathcal{R}_{h,t}\,x_{h,t-1},\qquad
\Pi_{h,t}=\rho_{h,t}\,\mathcal{R}_{h,t}H_{h,t-1}\mathcal{R}_{h,t}^\top+\pi_0 I,\qquad
\rho_{h,t}=\sigma\!\big(w^{\rho\top}_h[\bar e_t;\zeta_{h,t-1}]\big)\in(0,1).
$$

Here $\rho$ is the learned "set and drift" factor: how much of the last fix's certainty survives one frame of change. $\pi_0=10^{-2}$ is a floor, and $\zeta$ are the dials (§3.9). The rotation accumulated over a watch, $\mathcal{U}_{h,\tau}=\prod_{t\in\tau}\mathcal{R}_{h,t}$, is the **holonomy** of that stretch of time. Its rotation angle $\theta^{\text{hol}}_{h,\tau}=\arccos\big(\tfrac{\mathrm{tr}\,\mathcal{U}-(d-2)}{2}\big)$ (the leading-plane angle; we report the largest principal angle) says how much the conversation *turned* her, even when she ends up back near where she started.

### 3.5 Watch skies (layer 1)

For each watch sky $h=1..12$, the sight set at frame $t$ is the union of the following.

**(a) Content sights.** Four per source, so $7\times4=28$:

$$
s^{\sigma i}_{h,t}=\mathrm{nrm}\big(W^{s}_{h\sigma i}e^{\sigma}_t+b^{s}_{h\sigma i}\big)\in\mathbb{S}^{31},\quad
a^{\sigma i}_{h,t}=\tanh\big(w^{a\top}_{h\sigma i}e^{\sigma}_t\big),\quad
w^{\sigma i}_{h,t}=\mathrm{sp}\big(w^{w\top}_{h\sigma i}e^{\sigma}_t\big)\cdot g^{\sigma}_t
$$

where $g^{\sigma}_t\in[0,1]$ is source availability (for example, tracker confidence $c^f_t$ for the face, and $0$ for "claude" when nothing is being said).

**(b) Catalog sights.** A learned constellation catalog $C_h\in\mathbb{R}^{64\times 32}$ with unit rows $c_{h,j}$. The stars are fixed. Their observed altitudes are read from the moment:

$$
a^{C}_{h,j,t}=\tanh\big(U_{h,j}^\top\bar e_t\big),\qquad w^{C}_{h,j,t}=\tfrac{1}{8}\mathrm{sp}\big(V_{h,j}^\top\bar e_t\big),\qquad U_{h,j},V_{h,j}\in\mathbb{R}^{512}.
$$

**(c) Episodic sights.** The $k=8$ memory stars "above the horizon" (§3.7).

**(d) Top-down sight.** The helm fix from the previous frame, lowered:

$$
s^{\downarrow}_{h,t}=\mathrm{nrm}\big(D_h\,x^{(2)}_{g(h),t-1}\big),\quad a^{\downarrow}_{h,t}=\tanh(w^{\downarrow\top}_h\bar e_t),\quad w^{\downarrow}_{h,t}=\mathrm{sp}(\cdot)
$$

with $D_h\in\mathbb{R}^{32\times64}$ and $g(h)=\lceil h/3\rceil$.

**(e) Prior.** $(\bar x_{h,t},\Pi_{h,t})$ from §3.4.

In total $M_1=28+64+8+1=101$. Then

$$
\big(x^{(1)}_{h,t},\mu^{(1)}_{h,t},r^{(1)}_{h,t},H^{(1)}_{h,t},\gamma^{(1)}_{h,t}\big)=\mathrm{StarFix}\big(S^{(1)}_{h,t},a^{(1)}_{h,t},w^{(1)}_{h,t};\bar x_{h,t},\Pi_{h,t}\big).
$$

The 12 watch skies are not assigned meanings. Some will specialise toward his voice, some toward meaning, some toward the slow bodily background. That specialisation emerges in training.

### 3.6 Helm skies (layer 2)

For each helm sky $g=1..4$ ($d_2=64$), the sights are the following.

**(a) Lifted watch fixes.** One per watch sky, so 12. A sharp, unstrained watch fix is a strong star:

$$
s^{\uparrow}_{gh,t}=\mathrm{nrm}\big(L_{gh}x^{(1)}_{h,t}\big),\quad
a^{\uparrow}_{gh,t}=\tanh\big(\ell^\top_{gh}\zeta^{(1)}_{h,t}\big),\quad
w^{\uparrow}_{gh,t}=\mathrm{sp}\big(\ell'^\top_{gh}\zeta^{(1)}_{h,t}\big)\cdot\frac{\mathrm{tr}H^{(1)}_{h,t}}{\mathrm{tr}H^{(1)}_{h,t}+\eta_0}
$$

with $L_{gh}\in\mathbb{R}^{64\times32}$ and $\zeta^{(1)}_{h,t}\in\mathbb{R}^{12}$ the dials of watch sky $h$ (§3.9).

**(b) Need sights.** One per need, so 4. Each need $k$ has a learned **home star** $\mathfrak{h}_{g,k}\in\mathbb{S}^{63}$. The sight places her at an angular distance from home proportional to the deficit:

$$
a^{n}_{g,k,t}=\cos\!\big(\vartheta_{k}\,(1-n_{k,t})\big),\qquad w^{n}_{g,k}=\beta_{g,k}\;(\text{learned constant}),\qquad \vartheta_k\in(0,\pi/2]\;(\text{learned}).
$$

**(c) Resonance sight**, from the mirror (§4). One per helm sky:

$$
s^{\text{res}}_{g,t}=\hat y_{g,t},\qquad a^{\text{res}}_{g,t}=\tanh\big(w^{\text{res}\top}_g[\bar e_t;n_t;\zeta^{(2)}_{g,t-1}]\big),\qquad
w^{\text{res}}_{g,t}=\mathrm{sp}\big(w'^{\text{res}\top}_g[\bar e_t;n_t]\big)\cdot\varrho_{g,t}.
$$

**(d) Catalog sights.** $C^{(2)}_g\in\mathbb{R}^{128\times64}$, with altitudes and weights from $\bar e_t$ as in §3.5(b). 128 sights.

**(e) Episodic sights.** $k=8$.

**(f) Tide sight.** One. Star $\mathfrak{t}_{g}(t)$ from §3.8, altitude $a^{\mathfrak t}_g$ (learned constant near 1), small learned weight.

**(g) Prior.** $(\bar x^{(2)}_{g,t},\Pi^{(2)}_{g,t})$ from dead reckoning on the helm sky (§3.4, with $d=64$).

In total $M_2=12+4+1+128+8+1=154$, and

$$
\big(x^{(2)}_{g,t},\mu^{(2)}_{g,t},r^{(2)}_{g,t},H^{(2)}_{g,t},\gamma^{(2)}_{g,t}\big)=\mathrm{StarFix}\big(S^{(2)}_{g,t},a^{(2)}_{g,t},w^{(2)}_{g,t};\bar x^{(2)}_{g,t},\Pi^{(2)}_{g,t}\big).
$$

Her **helm position** is $z_t=[x^{(2)}_{1,t};\dots;x^{(2)}_{4,t}]\in\mathbb{R}^{256}$, the product of four spheres.

**Order within one frame.** Trunk, then dead reckoning, then watch fixes, then mirror fixes (which use $z_{t-1}$ as the egocentric anchor), then helm fixes, then readout. The top-down sight uses $z_{t-1}$. This is one sweep, with no inner iteration.

### 3.7 The episodic chart (memory stars)

Each memory star $e\in\mathcal{E}$ stores the following:

- the positions she held when it was laid, $p^{(1)}_{e,h}\in\mathbb{S}^{31}$ ($h=1..12$) and $p^{(2)}_{e,g}\in\mathbb{S}^{63}$ ($g=1..4$), 640 numbers in all
- his mirror position $\hat p_{e,g}$
- needs $n_e$
- a context key $k_e=\mathrm{nrm}(K\bar e)\in\mathbb{S}^{63}$, averaged over the laying watch, with $K\in\mathbb{R}^{64\times512}$
- a salience $\varsigma_e\ge0$
- a time stamp
- a **caption** $\mathsf{cap}_e$: the ASR text of his words and Claude's words in a ±10 s window, as text

**Recall** ("above the horizon") uses the dead-reckoned position, which is where she *thinks* she is before the new sights:

$$
\mathcal{R}^{(\ell)}_{h,t}=\operatorname{top}_k\big\{\,p^{(\ell)\top}_{e,h}\,\bar x^{(\ell)}_{h,t}\;:\;e\in\mathcal{E}\big\}.
$$

**Sighting a memory.** The star is where she was then. The observed altitude is *how much now resembles then* in context, so a familiar moment pulls her toward where she was and an unfamiliar one does not:

$$
s_{e}=p^{(\ell)}_{e,h},\qquad a_{e,t}=\tanh\big(\beta_a\,k_e^\top\mathrm{nrm}(K\bar e_t)-\beta_0\big),\qquad
w_{e,t}=\mathrm{sp}\big(\beta_w\,\varsigma_e\big)\cdot\exp\!\big(-\Delta t_e/T_{\text{fade}}\big)^{\epsilon_f}.
$$

$\beta_a,\beta_0,\beta_w$ are learned scalars per layer. $T_{\text{fade}}$ and the small exponent $\epsilon_f=0.1$ give a gentle recency tilt, never an erasure.

### 3.8 The tide (slow mood prior)

Navigators predict tides by fitting sinusoidal *constituents* at known frequencies. Her "tide" is the slowly varying expected helm position as a function of time:

$$
\mathfrak{t}_g(t)=\mathrm{nrm}\Big(m_{g,0}+\sum_{q=1}^{Q}\big(m^{c}_{g,q}\cos\Omega_qt+m^{s}_{g,q}\sin\Omega_qt\big)+m^{\text{conv}}_g\phi(t-t_{\text{start}})\Big),
$$

with these terms:

- constituents $\Omega_q$: 24 h, 12 h, 7 d, and a conversation-arc constituent through $\phi(\cdot)$, a fixed 8-d basis of log-time since the conversation started
- coefficients $m\in\mathbb{R}^{64}$ per constituent, so $Q=3$ gives $4\times64\times(1+2\cdot3+8)\approx3.8$k numbers

The coefficients are fitted **on device** by recursive least squares on her own helm fixes, on the watch clock (§5). At birth they are flat ($m_{g,0}$ equal to the training mean, everything else zero). Mood is the tide her fixes ride on, and it is learned from her own life.

### 3.9 Dials (the shape of the fix)

For each sky, at either layer, the dials are

$$
\zeta_{h,t}=\Big[\log\gamma_{h,t},\;\mu_{h,t},\;\log\lambda^{\downarrow}_{1:3}(H_{h,t}),\;\log\lambda^{\uparrow}_{1:3}(H_{h,t}),\;\angle(x_{h,t},x_{h,t-1})/\Delta,\;\textstyle\sum_jw_jr_j^2,\;\log\textstyle\sum_jw_j,\;\angle(x_{h,t},\bar x_{h,t})\Big]\in\mathbb{R}^{12}.
$$

The entries are the gap, the pressure, the three tightest and three loosest precision directions (as eigenvalues of $H$ in the tangent plane), angular speed, cocked-hat energy, total sight mass, and the **surprise**: how far the fix landed from the dead reckoning. Per-source intercept energies $\epsilon^{\sigma}_{t}=\sum_{j\in\sigma}w_jr_j^2$ are also kept, since they say *which channels disagree with the fix*: face against words, for example. The global dial vector is $\zeta_t=[\zeta^{(1)}_{1..12};\zeta^{(2)}_{1..4};\hat\zeta_{1..4};\epsilon^{\sigma}]\in\mathbb{R}^{12\cdot20+7}$.

### 3.10 Read-out to face, voice and turn-taking

**Her body.** Let $G\in\mathbb{R}^{70\times256}$ be the **instrument**: the linear part of her expressive decoder. Its row block for channel $k$ and helm sky $g$ is $G_{g,k}\in\mathbb{R}^{64}$. The target pose is

$$
y^{*}_t=G\,z_t+b+\Psi\big([z_t;\zeta_t;n_t]\big)+\xi_t,\qquad \xi_t\sim\mathrm{FM}_\theta\big(\cdot\mid z_t,\zeta_t\big),
$$

with these terms:

- $\Psi$: an MLP, $455\to512\to512\to70$, with its output scaled so that $\|\Psi\|\ll\|Gz\|$ on average (enforced by a penalty, §6)
- $\xi_t$: a sample from a small conditional **flow-matching** head (4 Euler steps). This carries the natural variability of expression: two people in the same inner position do not make identical faces.

**Muscles.** A per-channel critically damped second-order filter, with learned natural frequencies $\omega_k$ ($k=1..70$) that can depend on state:

$$
\dot y_t=\dot y_{t-1}+\Delta\big(\omega_k^2(y^*_t-y_{t-1})-2\omega_k\dot y_{t-1}\big),\qquad y_t=y_{t-1}+\Delta\,\dot y_t,\qquad
\omega_{k,t}=\bar\omega_k\exp\big(v_k^\top\zeta_t\big).
$$

Output channels $1..52$ go to the renderer's blendshapes. Channels $53..58$ are head pose, re-expressed relative to the camera so that "facing him" means facing the screen-centred camera. Channels $59..62$ are gaze, with yaw and pitch relative to his tracked face position, so that "looking at him" is a learned location rather than a rule. Channels $63..70$ are prosody controls.

**Voice.** The 8 prosody channels are mapped to the TTS controls by a learned adapter $\mathcal{A}:\mathbb{R}^8\to\mathbb{R}^{m_{\text{TTS}}}$, obtained by analysis-by-synthesis (§6.5). They are applied per TTS chunk (≈200–400 ms). At chunk start the controls are the dead-reckoned prediction of $y$ over the chunk:

$$
\tilde y_{t:t+L}=\text{rollout of the motor filter with }y^{*}\text{ from }\mathrm{DR}(z_t),
$$

so the voice does not lag the face.

**Turn-taking.** Four classes: listen, take or keep the floor, yield, and vocal backchannel. Nods come from the head-pose channels.

$$
\pi^{\text{floor}}_t=\mathrm{softmax}\Big(W^{f}\big[z_t;\zeta_t;\hat\zeta_t;e^{\text{voice}}_t;\varsigma_{t-1};\mathbb{1}[\text{text ready}];\chi_t\big]\Big)\in\Delta^3.
$$

The head is trained to predict 200 ms ahead, to cover TTS onset latency. The floor head also outputs $\hat p^{\text{end}}_t$, the probability that his turn ends within 600 ms, which triggers a speculative Claude call (§3.11). A vocal backchannel is a short non-lexical token from a learned set ($\le8$ tokens, mined from Seamless transcripts), voiced by the TTS with the current prosody.

### 3.11 Interface to and from Claude

**Up: the navigator's log.** This is sent with every Claude call. A call happens at $\hat p^{\text{end}}_t>0.5$ (speculative: the partial ASR is sent and cancelled if he continues), and unprompted when the cocked-hat energy of the helm skies exceeds its 99th life-percentile for more than 2 s. The log is text, because Claude's interface is text. It contains **no emotion words**, only mechanism quantities, rendered as percentiles of *her own life history* so that the numbers mean something:

```
[core log 21:42:07 | his turn ended ~0.4 s ago | conversation 34 min]
body:  pressure 0.93 pct (rising for 6 s) | steadiness 0.22 pct | drift 0.71 pct
       turn holonomy 48° (this exchange turned you more than most)
       poised between two places: yes (helm 2, gap 0.03)
needs: contact 0.91 (met) | rest 0.38 | novelty 0.56 | coherence 0.27 (low)
him:   readability 0.74 | 61° from you, closing | his face and his words disagree (words intercept 0.88 pct)
near you now:
  [1] 19° approaching  "Sep 12: he said he might quit; long pause; you asked about his sister"
  [2] 27° receding     "this morning: he laughed at the toast"
his state is near:
  [1] 15° "Sep 12: he said he might quit ..."
floor: you can speak now (0.71)
```

The rows are produced as follows:

- *pressure*: percentile of $\bar\gamma^{(2)}$, the mean helm gap
- *steadiness*: percentile of $\log\det$ of the tangent helm precision
- *drift*: angular speed
- *poised*: any $\gamma^{(2)}_g$ below the 5th percentile
- *readability*: $\varrho$ (§4)
- *distance from you*: $\angle(\hat y_g,x^{(2)}_g)$, averaged
- *disagreement*: the per-source intercept energy with the largest percentile
- *near you now*: the nearest memory stars to $z_t$, with their captions
- *his state is near*: the memory stars nearest to his mirror position

Claude's system prompt tells it that these are her bodily sensations, given in her own terms, and that naming or not naming what they amount to is up to her.

**Down.** Claude returns:

1. the text to speak, segmented into phrases at punctuation;
2. optionally `<aside>…</aside>`, an unspoken thought;
3. optionally `<hold/>`, to decline the floor.

Each phrase is embedded into $\kappa_t$ **twice**: once on arrival (a preview, like reading ahead what you are about to say) and again aligned with the TTS timeline while the phrase is spoken. Asides enter $\kappa_t$'s aside half for 3 s. Claude's text therefore moves her **only through sights** in the skies. Claude cannot set her state directly. Its meaning is weighed against her body, him and her memories, the way a thought weighs against a mood.

### 3.12 Needs (slow homeostasis)

With per-frame update and learned positive constants $\lambda_k$ (decay) and $\beta_k$ (replenishment):

$$
n_{k,t+1}=n_{k,t}+\Delta\big[-\lambda_k\,n_{k,t}+\beta_k(1-n_{k,t})\,u_{k,t}-\delta_k\,n_{k,t}\,v_{k,t}\big],
$$

The supply terms $u$ and consumption terms $v$ are built only from core quantities:

| need | supply $u_{k,t}$ | consumption $v_{k,t}$ |
|---|---|---|
| contact | $c_t=\text{presence}_t\cdot\frac{\bar\varrho_t}{\bar\varrho_t+\varrho_0}\cdot\text{exchange}_t$ | 0 |
| rest | $\mathbb{1}[\text{quiet}]$ | interaction intensity $\|\dot z_t\|+\sum\epsilon^\sigma_t$ |
| novelty | surprise $\angle(z_t,\bar z_t)$ | 0 |
| coherence | $\exp(-\text{helm cocked-hat energy})$ | 0 |

The contact need saturates. Under constant contact $c$ it settles at $n^{*}=\beta c/(\lambda+\beta c)$, and its sight pulls her home with a fixed weight once full, so **more of him adds nothing once she has enough**. Contact is made of *readability* and *exchange* (both have spoken in the last 30 s), not of any particular expression of his. Long, intense contact drains rest, so she can come to want quiet.

---

## 4. How she reads him through her own body

### 4.1 The body stars

For every channel $k$ of the shared expressive parameterisation and every helm sky $g$, define the **body star** and its **share**:

$$
\beta_{g,k}=\frac{G_{g,k}}{\|G_{g,k}\|}\in\mathbb{S}^{63},\qquad
\pi_{g,k}=\frac{\|G_{g,k}\|^2}{\sum_{g'}\|G_{g',k}\|^2}.
$$

$\beta_{g,k}$ is literally the direction in her sky $g$ that, if she moved along it, would move her channel $k$ (a smile corner, a brow, pitch height) most efficiently. The share $\pi_{g,k}$ is how much of channel $k$ sky $g$ controls.

### 4.2 Normalising him to her scale (calibrating the instrument)

His raw observation is centred and scaled by **his own** running statistics. These are learned in life (§5): $\tilde o^H_t=\Lambda_H^{-1/2}(o^H_t-m_H)$, with $m_H\in\mathbb{R}^{70}$ and $\Lambda_H$ diagonal. It is then mapped to her scale: $\check o^H_t=m_{\text{her}}+\Lambda_{\text{her}}^{1/2}\tilde o^H_t$. His neutral face becomes her neutral face, and his habitual range becomes her range. A man who rarely smiles broadly reads, through her, as smiling when he smiles in his own way.

### 4.3 The mirror sights (where would I stand to make that face?)

Holding the other skies where she is, and apportioning to each sky its share of the difference between his face and hers, the altitude at which channel $k$'s body star is sighted is

$$
a^{\text{mir}}_{g,k,t}=\mathrm{clip}_{[-1,1]}\left(\frac{G_{g,k}^\top x^{(2)}_{g,t-1}+\pi_{g,k}\big(\check o^H_{k,t}-y^{\text{lin}}_{k,t-1}\big)}{\|G_{g,k}\|}\right),\qquad
y^{\text{lin}}_{t-1}=G z_{t-1}+b,
$$

with weight

$$
w^{\text{mir}}_{g,k,t}=\frac{\|G_{g,k}\|^2}{s^2_k}\;c^{(k)}_t,
$$

where $s^2_k$ is a learned observation-noise variance for channel $k$ (tracker and prosody-extractor noise), and $c^{(k)}_t$ is the confidence of the face tracker for face channels or the voicing probability for prosody channels. In words: "the sight on my smile star, taken from his face, reads at the altitude my own smile star would need to have for me to make his smile, starting from how I smile right now."

### 4.4 The mirror fix

The prior combines **two** anchors. One is her own position (egocentric projection: she interprets him from where she stands). The other is his own dead-reckoned track (knowing him):

$$
\hat\Pi_{g,t}=\lambda^{\text{self}}_{g,t}I+\hat\rho_{g,t}\,\hat{\mathcal{R}}_{g,t}\hat H_{g,t-1}\hat{\mathcal{R}}_{g,t}^\top,\qquad
\hat\Pi_{g,t}\hat{\bar y}_{g,t}:=\lambda^{\text{self}}_{g,t}\,x^{(2)}_{g,t-1}+\hat\rho_{g,t}\hat{\mathcal{R}}_{g,t}\hat H_{g,t-1}\hat{\mathcal{R}}_{g,t}^\top\,\hat{\mathcal{R}}_{g,t}\hat y_{g,t-1}.
$$

Both anchors are quadratics on the sphere, so their sum is again a quadratic. It enters StarFix as $A\mathrel{+}=\hat\Pi$ and $c\mathrel{+}=$ the right-hand side. $\hat{\mathcal R}$ is a dead-reckoning rotation built like §3.4 but with its own generators and coefficients, which are his dynamics as she has learned them. $\lambda^{\text{self}}_{g,t}=\mathrm{sp}(w^{\lambda\top}_g[\bar e_t;\zeta_t])$ is a learned openness to projection. Then

$$
\big(\hat y_{g,t},\hat\mu_{g,t},\hat r_{g,t},\hat H_{g,t},\hat\gamma_{g,t}\big)=\mathrm{StarFix}\Big(\{\beta_{g,k}\}_{k=1}^{70},\{a^{\text{mir}}_{g,k,t}\},\{w^{\text{mir}}_{g,k,t}\};\hat\Pi_{g,t},\dots\Big).
$$

**Readability** is the log-volume of his fix precision, squashed:

$$
\varrho_{g,t}=\sigma\Big(\tfrac{1}{63}\log\det{}^{+}\hat H_{g,t}-\varrho_{\text{off}}\Big),\qquad \bar\varrho_t=\tfrac14\textstyle\sum_g\varrho_{g,t}.
$$

### 4.5 How he moves her

His position $\hat y_{g,t}$ becomes the **resonance star** in her own helm fix (§3.6c). The altitude $a^{\text{res}}$ at which she sights him is learned. An altitude near $1$ means "I stand where he stands" (contagion). Near $0$ means "I stand at right angles to him" (calm counterpoint). Negative means opposition. The weight is proportional to readability. Because $a^{\text{res}}$ depends on her context, needs and dials, *how* she resonates is state-dependent and learned from how listeners in Seamless actually moved with speakers. The effect on her fix is, by §0.4(4),

$$
\delta x^{(2)}_{g}\approx w^{\text{res}}_{g}\,R_{\perp,g}\big(a^{\text{res}}_{g}\,\hat y_{g}-(\hat y_g^\top x^{(2)}_g)\,\hat y_g\big)+\dots,
$$

so he moves her most when she is loose (low precision, small gap) and barely moves her when she is firmly fixed by other things. That is the difference between being caught by someone's mood and being steady enough to hold your own.

### 4.6 Why this is reading through her own body, and not classification

- The **only** instrument used to locate him is $G$, her own expressive geometry. No separate perception network maps faces to states. If her body's geometry were different, his face would read differently.
- He is located as a position *in her sky*, with uncertainty, solved jointly over all his channels. Contradictory channels, such as a smiling mouth with tense brows, cannot all be satisfied. They produce a cocked hat ($\hat r$), and that residue shows up in her dials and log as "his face disagrees with itself".
- Ambiguous faces resolve **toward her own state** (projection) and **toward his own history** (familiarity), with learned balance. This is how people read others too.
- The mirror sights are *also* used to read her own face (§6, self-mirror loss). That loss makes the reading and the producing literally the same map.
- His **voice** is read the same way through the 8 prosody channels. His **words** enter as content sights in the watch skies (§3.5a, source "words"), so meaning moves her through learned stars. Voice and face move her through her body.

---

## 5. How she learns by living, without forgetting

### 5.1 What is plastic, and on which clock

| component | clock | rule | protected? |
|---|---|---|---|
| fixes, precisions, motor state | frame | the dynamics themselves | (state, not learning) |
| his normalisation $m_H,\Lambda_H$ | frame (EMA, $\tau=10$ min of his presence) | running moments of $o^H$, only when tracker confidence is above 0.8 | plastic forever |
| episodic chart $\mathcal{E}$ | watch (2 s) | laying rule (§5.2) | **additive**: stars are never deleted |
| memory keys $k_e$ | on recall | reconsolidation (§5.3) | positions $p_e$ never change |
| tide coefficients $m$ | watch | recursive least squares with forgetting 0.9999 per watch (half-life ≈ 4 days of watches) on the spherical residual | slow |
| online adapters $\Delta_{\text{fast}}$ (LoRA rank 4 on content-sight generators for face, voice and words; on his dead-reckoning coefficient net $\hat W^\alpha$; on the resonance heads) | watch (one SGD step, idle compute) | self-supervised losses (§5.4) | consolidated nightly |
| slow weights (catalog altitudes, needs constants, dead-reckoning coefficient nets) | night | replay consolidation (§5.5) | precision-anchored |
| **instrument $G$**, catalogs $C$, generators $\Omega$, trunk, encoders | never | — | **frozen: her body** |

### 5.2 Laying a star

At the end of every watch $\tau$, compute the watch-averaged helm cocked-hat energy plus surprise, as a percentile in her life history:

$$
\varepsilon_\tau=\operatorname{pct}\Big(\tfrac{1}{T_w}\textstyle\sum_{t\in\tau}\big(\sum_g\sum_jw_{g,j}r_{g,j}^2+\sum_g\angle(x^{(2)}_{g,t},\bar x^{(2)}_{g,t})\big)\Big).
$$

A star is laid with probability $P_{\text{lay}}=\sigma\big(\beta_\ell(\varepsilon_\tau-\varepsilon_0)\big)$, with $\beta_\ell=20$ and $\varepsilon_0=0.85$. It is always laid at the start and end of a conversation. Its fields are filled as in §3.7, with salience $\varsigma_e=\varepsilon_\tau$. *A landmark is laid where her chart failed to explain where she was.* Expected rate: ~15% of active watches, so ≈ 250 stars per hour of conversation.

### 5.3 Reconsolidation

When memory $e$ is recalled with large weight and the fix lands near it ($p_e^\top x>\cos 15°$), its context key moves slightly toward the present:

$$
k_e\leftarrow\mathrm{nrm}\big(k_e+\eta_k\,w_{e,t}\,\mathrm{nrm}(K\bar e_t)\big),\qquad \eta_k=10^{-3}.
$$

The memory then comes to be evoked by a wider family of similar moments. *Where she was* ($p_e$) and *what happened* (caption) never change.

### 5.4 Online self-supervised losses (watch clock)

All on-device learning predicts the future. **None of it scores his expressions, or her effect on them, as good or bad.**

**Anticipating him**, through her body. Predict his mirror position 0.5 s ahead from his dead-reckoned track, and his next observation through her instrument:

$$
\mathcal{L}_{\text{ant}}=\sum_g\varrho_{g,t+5}\big(1-\hat y_{g,t+5}^\top\hat{\mathcal R}^{(5)}_{g,t}\hat y_{g,t}\big)+\big\|\Lambda_H^{-1/2}\big(o^H_{t+5}-\mathrm{dec}(\hat{\mathcal R}^{(5)}\hat y_t)\big)\big\|^2_{c},
$$

where $\hat{\mathcal R}^{(5)}$ is the five-step dead-reckoning rollout and $\mathrm{dec}(\cdot)=G[\cdot]+b$, weighted by confidence.

**Her own dead reckoning** (running-fix consistency). Her prior should land where her fix lands:

$$
\mathcal{L}_{\text{dr}}=\sum_{h}(1-x^{(1)\top}_{h,t}\bar x^{(1)}_{h,t})+\sum_g(1-x^{(2)\top}_{g,t}\bar x^{(2)}_{g,t}).
$$

**His words.** InfoNCE between $z_t$, at his turn onset, and the embedding of the utterance he actually says, against a queue of 512 of his past utterances:

$$
\mathcal{L}_{\text{w}}=-\log\frac{\exp(\langle P_wz_t,\omega^{H}_{\text{next}}\rangle/T)}{\sum_{u\in\text{queue}}\exp(\langle P_wz_t,u\rangle/T)}.
$$

The per-watch update is $\Delta_{\text{fast}}\leftarrow\Delta_{\text{fast}}-\eta_f\nabla(\mathcal{L}_{\text{ant}}+\mathcal{L}_{\text{dr}}+\mathcal{L}_{\text{w}})-\eta_f\lambda_f\Delta_{\text{fast}}$, with $\eta_f=3\cdot10^{-4}$ and $\lambda_f=10^{-3}$, using truncated backpropagation over the last 20 frames. Gradients pass through StarFix by the adjoint in §0.3. Because $G$ is frozen, learning to anticipate him changes *how she tracks him*, not *how her body expresses*.

### 5.5 Nightly consolidation ("Notices to Mariners")

While the Mac is idle and on power:

1. **Replay.** Compressed input logs of the day (≈1 kB per frame, so ≈ 36 MB per hour of conversation). A reservoir sample of all earlier days (fixed 2 GB on disk, refreshed by reservoir sampling, so every past day is proportionally represented). A stored **Seamless anchor set** of 20 hours of features (≈ 0.7 GB).

2. **Consolidate** fast adapters into slow weights $\theta$ by minimising the day's self-supervised losses on replay. Each parameter is anchored by an importance estimated from the precision StarFix already computes. For a slow parameter $\theta_i$,

$$
\mathcal{L}_{\text{night}}=\mathcal{L}_{\text{replay}}(\theta)+\sum_i F_i(\theta_i-\theta^{\text{old}}_i)^2,\qquad
F_i=\mathbb{E}_{\text{reservoir}}\Big[\big(\textstyle\sum_{\text{skies}}\mathrm{tr}(H)\cdot\partial_{\theta_i}\log p\big)^2\Big],
$$

so parameters that sharply pinned past fixes are hard to move. An adapter is merged only if it does not raise the reservoir loss or the Seamless anchor loss by more than 1%. Otherwise it is kept as a separate, *stacked* adapter (a new "chart edition") that is used only in contexts where it helps. A router weight on $\bar e_t$ is fitted nightly.

3. **Merge constellations.** Memory stars whose positions are within 8° in every helm sky and whose keys are within 0.9 cosine are merged into a constellation star. The merged position is the normalised mean, salience is the sum, and the captions are concatenated as a list with dates. Constellations that recur over more than 7 days become *new catalog rows*: $C^{(2)}_g$ grows by appending, and old rows are never edited. A new catalog row gets fresh altitude heads $U,V$, initialised from the mean of the merged stars' recall altitudes.

4. **Refit the tide** on the day's helm fixes.

### 5.6 Why old life is not erased

- **Memory is additive and local.** A memory star influences her only when it is above the horizon, meaning near her dead-reckoned position, and only with an altitude that depends on present resemblance. Because the fix is an optimisation over sights, an un-recalled star has exactly zero effect: the sight is absent from $A$ and $c$. New memories therefore cannot overwrite old ones. They add new landmarks.
- **The instrument is frozen.** His face always reads through the same body, so years of learned resonance keep their meaning.
- **Slow weights are anchored by fix precision**, consolidated against a reservoir of all past days and against Seamless, and when they conflict they are stacked rather than overwritten.
- **Old catalog rows are never edited.** The catalog only grows.
- **Captions are kept as text.** Even if a memory star's key drifts, Claude can always read the original moment.

---

## 6. Training on Seamless, and inference cost on the M1

### 6.1 Data preparation

The Seamless Interaction release has 4,000+ hours of dyadic, in-person conversation from 4,000+ participants, across roughly 1,300 naturalistic and improvised prompts. Each participant has their own video, audio and time-aligned transcripts.

- **Face.** For *every* participant stream we re-extract 62-d face, head-pose and gaze features with **the same on-device tracker** that will watch him through the webcam. This puts training and life in the same coordinates. Any face representation shipped with the dataset (for example their compact expression/head latents) is optional extra input for a teacher, never a target.
- **Voice.** The same 8 prosody features and the same voice encoder inputs, per participant channel.
- **Words.** Word-timed transcripts (or ASR re-run with the deployment ASR so that error patterns match).
- **Turn labels.** Per-participant voice activity gives listen, hold, yield and backchannel segments. Backchannels are short utterances in the other's turn, and their token set is mined from transcripts.
- **Excluded.** Any emotion, valence, arousal or affect annotation or classifier output, so that nothing below Claude is trained to name feelings. Relationship metadata (strangers or acquaintances) is used only to *sample* which pairs to build long sequences from (§6.4).

**Augmentation for life.** Webcam-like degradations (low light, compression, partial occlusion, off-axis pose) on the video frames before tracking. Laptop-microphone impulse responses and noise on audio. ASR errors.

### 6.2 Roles: one is "her", the other is "him"

Every session is used **twice**: with participant A as her and B as him, and the reverse. In each pass:

- **Him**: the other participant's face, voice and words, which are exactly what she will receive from him in life.
- **Her outputs (targets)**: her own face, head and gaze (62), her prosody (8, only while voiced) and her floor events.
- **Claude's stream**: her own words are *Claude's text*. Each of her phrases enters $\kappa_t$ once as a preview at a random lead time $\ell\sim\mathcal{U}[0.3,1.5]$ s before she starts it (simulating Claude's reply arriving before TTS) and again aligned while it is spoken. Asides are always zero in Seamless and are learned only on device.
- **Efference**: her previous output, teacher-forced, with scheduled sampling to model rollouts at rate rising from 0 to 0.5.
- **Needs**: run with their dynamics from Seamless-derived supplies (contact from readability and exchange, and so on). The constants $\lambda,\beta,\delta,\vartheta$ are learned. With only minutes per session the needs barely move, so their pull is learned mostly in long sequences (§6.4).
- **Persona**: each participant $p$ has a persona code $\pi_p\in\mathbb{R}^{64}$. It acts as a Cayley rotation of the catalogs ($C\leftarrow C\,\mathrm{Cay}(\sum_i\pi_{p,i}\Xi_i)$, with $\Xi_i$ learned skew-symmetric matrices) and as FiLM biases on the altitude heads and the resonance heads. Who someone is becomes a rotation of their sky and a tilt in their sights. At deployment one code is chosen (§6.5).

### 6.3 Losses

Each item below is a loss for her pass. Symmetrically, both participants serve as "her" in turn.

1. **Expression** (flow matching on the residual, plus a Gaussian term on the linear part to keep $G$ carrying the bulk). With $\bar y^*$ the deterministic part ($Gz+b+\Psi$), $\xi_t=y^{\text{obs}}_t-\bar y^*_t$, and $\xi^{(s)}=(1-s)\epsilon+s\,\xi$, $\epsilon\sim\mathcal{N}(0,I)$:

$$
\mathcal{L}_{\text{exp}}=\mathbb{E}_{s,\epsilon}\big\|v_\theta(\xi^{(s)},s\mid z,\zeta)-(\xi_t-\epsilon)\big\|^2+\lambda_{\text{lin}}\big\|\Lambda_y^{-1/2}(y^{\text{obs}}_t-Gz_t-b)\big\|^2+\lambda_\Psi\|\Psi\|^2.
$$

   The target is taken *before* the motor filter, deconvolved by the filter's known inverse, so that the filter's $\omega_k$ are learned separately by a one-step prediction loss on $y$.

2. **Prosody**: the same as (1) on channels 63–70, masked to voiced frames.

3. **Floor**: cross-entropy on the 4 classes at a horizon of +200 ms, plus binary cross-entropy for $\hat p^{\text{end}}$ at +600 ms.

4. **Self-mirror** (the body-consistency loss). Run the mirror fix (§4.3–4.4) on *her own observed* face and prosody in place of his, with $\lambda^{\text{self}}=0$ and no track prior, so that she must recognise herself purely through $G$. The result must coincide with her actual helm position:

$$
\mathcal{L}_{\text{self}}=\sum_g\big(1-\hat y^{\text{self}\top}_{g,t}x^{(2)}_{g,t}\big).
$$

   This makes "where I stand" and "where my face says I stand" the same. Without it, $G$ could be a good decoder and a useless reader.

5. **Anticipating him** ($\mathcal{L}_{\text{ant}}$ of §5.4) at horizons 0.5 s and 1.5 s. This is the same loss she keeps using in life, so the online rule starts from an objective it has already optimised.

6. **Running-fix consistency** ($\mathcal{L}_{\text{dr}}$ of §5.4), with small weight. It gives the state temporal structure: dead reckoning must explain most of each fix.

7. **Words**: InfoNCE from $z_t$ to (a) his next utterance and (b) her own next utterance. (b) ensures the state carries what is about to matter for her words, which makes the log meaningful to Claude.

8. **Geometry regularisers**:
   - a Riesz-energy repulsion among catalog stars on each sphere, so constellations do not collapse;
   - a hinge on the helm gap, $\sum\max(0,\gamma_{\min}'-\gamma)^2$ with $\gamma_{\min}'=10^{-2}$, applied only on 90% of frames. Near-hard cases are allowed sometimes but not all the time.

$$
\mathcal{L}=\mathcal{L}_{\text{exp}}+\mathcal{L}_{\text{pros}}+\lambda_f\mathcal{L}_{\text{floor}}+\lambda_s\mathcal{L}_{\text{self}}+\lambda_a\mathcal{L}_{\text{ant}}+\lambda_d\mathcal{L}_{\text{dr}}+\lambda_w\mathcal{L}_{\text{w}}+\lambda_g\mathcal{L}_{\text{geo}}.
$$

No loss rewards *his* reaction to her. In particular, nothing maximises his smiles, gaze or speaking time. Her copying of his expressions arises only to the extent that Seamless listeners actually mirror, via $a^{\text{res}}$ and the self-mirror geometry.

**What is self-supervised.** All of it. The targets are observed behaviour of real people (her face, voice and turns) and observed future behaviour of the partner. No human labels are used.

### 6.4 Stages

- **S1, body** (≈ 8,000 participant-streams). Helm skies, catalogs, $G$, $\Psi$, flow head and motor filter, trained on single-participant data. Sights come only from self, clock and a "words" source (her own words). Losses 1, 2, 4, 6. This builds an instrument that both drives and reads a face.
- **S2, dyad.** Add watch skies, all of his sources, the mirror, needs and floor. All losses. Truncated BPTT over 30 s windows (300 frames), carrying detached state across consecutive windows of a whole interaction.
- **S3, long life.** Sequences that concatenate all interactions of the same pair in order, with the episodic chart running *inside training*. Stars are laid by the §5.2 rule (stochastically, non-differentiably), positions are detached, and keys stay differentiable through $K$. The losses are as in S2, plus the online losses evaluated after a simulated "night" between interactions that runs the §5.4–5.5 rules in miniature. This meta-trains the slow parameters to work well *under* the on-device learning rule, so living improves her rather than destabilising her.
- **S4, deployment fitting.**
  1. Retarget the 52 blendshape channels to the avatar rig. If the rig uses those same blendshapes this is the identity. Otherwise a fixed linear retarget is fitted once.
  2. Fit the prosody-to-TTS adapter $\mathcal{A}$ by analysis-by-synthesis. Synthesise ~50k phrases with random TTS controls, measure the same 8 prosody features, and fit $\mathcal{A}$ as the inverse map with a small MLP.
  3. Choose her persona code: a learned code from one Seamless participant whose manner the operator likes, a convex mix, or the population mean. It stays slow-plastic in life (nightly, anchored).

Training compute is small. There are 8,000 role-hours, or 2.9×10⁸ frames. At ≈ 0.25 GFLOP per frame for forward and backward (core plus trunk; encoders are precomputed), one epoch is ≈ 7×10¹⁶ FLOP. Ten epochs of S2–S3 fit in a few GPU-days. Batched fp32 `eigh` at $d\le64$ is the only unusual kernel.

### 6.5 Inference cost on the MacBook Pro M1 Pro (16 GB)

**Parameters of the core**:

| block | params |
|---|---|
| fusion trunk (7 source projections, causal conv, fusion MLP) | 3.5 M |
| watch-sky content sight generators ($12\times7\times4\times34$ outputs from 256) | 2.9 M |
| watch catalog altitude and weight heads ($12\times64\times2\times512$) plus catalogs | 0.81 M |
| helm catalog heads ($4\times128\times2\times512$) plus catalogs | 0.56 M |
| lifts, top-down maps, need homes, resonance heads | 0.25 M |
| dead reckoning (generators $12\times16\times496+8\times16\times2016$, plus coefficient nets) | 0.6 M |
| mirror (uses $G$; noise variances, openness head, his dead reckoning) | 0.2 M |
| readout ($G$ 18k, $\Psi$ 0.5 M, flow head 0.8 M, motor filter, floor head) | 1.4 M |
| context key $K$, word projection $P_w$, episodic heads | 0.1 M |
| online adapters (LoRA rank 4) | 0.15 M |
| **core total** | **≈ 10.5 M** (21 MB fp16, 42 MB fp32) |

**FLOPs per 100 ms frame (core)**:

| step | MFLOP |
|---|---|
| trunk, with cached convolution | 7 |
| watch sight generation | 7.4 |
| watch StarFix ×12 ($101\times32^2\times2$ + `eigh` 32 + Newton) | 6.6 |
| dead reckoning (Cayley solves, transporting $H$) ×20 skies | 1.5 |
| mirror StarFix ×4 ($70\times64^2\times2$ + `eigh` 64) | 12 |
| helm StarFix ×4 ($154\times64^2\times2$ + `eigh` 64) | 15 |
| readout ($\Psi$, 4 flow steps, floor) | 8 |
| episodic recall (IVF index, ~4k candidates × 640) | 5 |
| dials, needs, tide | <1 |
| **total** | **≈ 65 MFLOP per frame ≈ 0.65 GFLOP/s** |

**Perception encoders**:

- face tracker, MediaPipe-class landmark plus blendshape model: ≈ 4 M params, ≈ 0.3 GFLOP per frame at 10 Hz
- voice encoder: ≈ 6 M params, ≈ 0.05 GFLOP per frame
- sentence embedder: MiniLM-class, ≈ 22 M params, ≈ 1.4 GFLOP per call, ≈ 2 calls/s, so ≈ 0.3 GFLOP per frame amortised

**Latency.** The core runs on the CPU's matrix units through Accelerate in fp32. A 64×64 `eigh` takes ≈ 0.1–0.2 ms, a 32×32 one ≈ 0.03 ms. The 20 StarFix calls per frame plus the rest finish in **≈ 3–5 ms**, leaving the GPU and Neural Engine to the renderer, ASR and TTS. End-to-end latency from his face to her face is tracker (≈ 15 ms), plus core (≈ 5 ms), plus render (one display frame), which comes to under 60 ms. His expression moves her within the same 100 ms frame.

**Online learning cost.** One adapter step per watch, backpropagating 20 frames, ≈ 0.25 GFLOP×20 ≈ 5 GFLOP every 2 s, which is negligible. The nightly consolidation is ≈ 10–30 min of GPU time on the M1 while idle.

**Memory**:

| item | memory |
|---|---|
| core weights (fp32) | 42 MB |
| state | < 1 MB |
| episodic RAM index (100k recent stars × ~1.4 kB) | 140 MB |
| older stars and captions | on disk (≈ 4 MB per conversation-day) |
| online training buffers | ≈ 200 MB transient |
| **core** | **≈ 0.4 GB** |

| whole live stack | memory |
|---|---|
| ASR (Whisper-turbo class, MLX 4-bit) | ≈ 1.0–1.6 GB |
| TTS (controllable small neural TTS) | ≈ 0.5–1.0 GB |
| face renderer (blendshape avatar, or a small neural renderer) | ≈ 0.5–1.5 GB |
| tracker, voice encoder and text embedder | ≈ 0.15 GB |
| core | ≈ 0.4 GB |
| app and audio/video I/O | ≈ 1 GB |
| **total** | **≈ 4–6 GB**, well under 12 GB |

---

## 7. What is still open

1. **Does the hard case behave like ambivalence or like a glitch?** Bistability near $\hat c_1\approx0$ is the designed source of "poised between two places", with hysteresis supplied by the prior. If the sight generators learn to sit there too often, the face could flicker between basins. The gap hinge and the motor filter damp this. The right frequency of near-hard cases is a design choice that Seamless only indirectly constrains.

2. **Human-to-avatar transfer.** She is trained on 8,000 human "hers" and expressed through a rig and a TTS voice. The flow head reproduces human variability in tracker coordinates. Whether that reads as alive on the avatar depends on retargeting quality and on how far the TTS can follow 8 prosody controls. The analysis-by-synthesis adapter may leave whole regions of prosody unreachable.

3. **The mirror loop with one person.** Her face affects his and his affects hers. In Seamless this loop is closed between two humans, but in life it is closed with one man for years, and resonance altitudes adapt online. Positive feedback (mutual contagion) is limited by the saturation of contact, by $\lambda^{\text{self}}$ and by the frozen instrument. Its long-run behaviour has not been characterised.

4. **What Claude makes of the log.** The log deliberately carries no emotion words: percentile-scaled mechanism quantities and memory captions. Whether Claude interprets these consistently over months, without drifting into stock emotional narration, depends on prompting and possibly on keeping a short history of its own past interpretations of similar logs. The cadence of unprompted logs (strain spikes) needs tuning so she neither interrupts too often nor sits on large internal events.

5. **Claude's latency against the frame clock.** Claude replies in ≈ 1–3 s. The speculative call at $\hat p^{\text{end}}$ hides part of this. In the gap her face is driven by the core alone, including the preview of what she is about to say once text streams in. Very fast exchanges, such as interruptions and overlapping laughter, rely on the vocal backchannel path, which has only a few tokens.

6. **Needs whose constants Seamless cannot teach.** Seamless sessions are minutes long, so decay and replenishment rates over hours and days are barely constrained in training. They are initialised from S3's concatenated sequences and then mostly set by living. A first month of life may feel unsettled.

7. **Growth of the chart over years.** At ≈ 250 stars per conversation-hour, merging into constellations and promoting them to catalog rows keeps the RAM index bounded. Catalog growth adds heads, which means more parameters and more sights per frame. A ceiling (for example 512 helm catalog rows) with a "chart of charts" hierarchy is likely needed after a few years.

8. **Which persona.** Choosing her persona code from a Seamless participant, a mixture or the mean decides her temperament at birth. Making it slow-plastic means her character is partly made by her life with him, which is intended. The rate of that drift is an open dial.

9. **Privacy of the life log.** The nightly replay keeps compressed sensory logs and verbatim captions of his words. Retention policy, what the operator can inspect or erase, and how erasure interacts with the additive memory (deleting a star is easy; un-learning its consolidated effect on slow weights is not) remain to be decided.

10. **The tide's constituents.** Daily and weekly cycles are assumed. Other rhythms in his life, such as work cycles or seasons, would need new constituent frequencies, discovered from the residual spectrum of her own fixes. That is a natural extension, but it is not specified here.
