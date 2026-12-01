# F5 — The Yielding Body

*An emotional core built on one new operation, the Hysteron Return Map. The operation comes from elastoplasticity: yield surfaces, return mapping, work-hardening, annealing, creep and plastic spin.*

---

## 0. The primitive, stated on its own: the Hysteron Return Map (HRM)

### 0.1 The physical picture it comes from

Bend a paperclip a little and it springs back. Bend it past a threshold and it keeps a **set**: a permanent shape that records how far it was pushed. Bend it back and forth and it **work-hardens**: the threshold rises and it gets harder to bend further. Heat it (anneal it) and it softens again. Hold a load on it for a long time near the threshold and it **creeps**. A real metal is a dense population of such microscopic spring-and-slider units with different thresholds. Iwan and Mróz modelled this as a bank of springs and sliders, and Moreau's sweeping process gives its continuous-time form. The bank's macroscopic memory is the sequence of its largest turning points. Smaller wiggles inside a larger loop are forgotten. A return to an earlier turning point restores exactly the state that point had. None of this memory fades with time.

Computational plasticity implements this with the **return-mapping algorithm**. First take a trial step as if the material were purely elastic. If the trial lands outside the yield surface, project it back onto the surface. The projection is the plastic flow. In finite-element codes this is a numerical subroutine. The HRM turns it into a learned, multi-head, differentiable layer with four changes:

- the stored back-strains are memory slots, and they are written by the same projection that reads them;
- the yield surfaces are learned ellipsoidal metrics, and context can modulate them;
- plastic flow carries a learned **plastic spin**, so a memory slot orbits the present instead of being dragged straight toward it;
- work-hardening and annealing act on the yield radii, so how much a slot resists change is itself a state.

### 0.2 Signature (one HRM layer, one step)

| quantity | shape | meaning |
|---|---|---|
| $\varepsilon_t$ | $H\times d$ | input strain (one $d$-vector per head) |
| $c_t$ | $d_c$ | slow context that modulates yield shape |
| $p_{t-1}$ | $H\times M\times d$ | back-strains (slider positions) of $M$ elements per head, in canonical coordinates — the memory |
| $r_{t-1}$ | $H\times M$, $>0$ | yield radii (hardening state) |
| **out** $\sigma_t$ | $H\times d$ | stress (dual of strain) |
| **out** $\lambda_t$ | $H\times M$, $\ge 0$ | plastic multipliers: which memories gave way, and by how much |
| **out** $e_t$ | $H\times M\times d$ | elastic strains of the elements after return |
| **out** $\delta w_t$ | $H\times M$, $\ge 0$ | released (dissipated) energy |
| **out** $K_t$ | $H\times d\times d$ | consistent tangent stiffness |
| **out** $p_t, r_t$ | as above | updated state |

Learned parameters per head $h$ and element $m$:

- $L_h \in\mathbb R^{d\times d}$: upper-triangular with positive diagonal.
- $Q_h\in O(d)$: orthogonal, parametrised by a Cayley transform.
- $A_h = Q_h^\top L_h$: the canonical whitening.
- $V_h\in\mathbb R^{d\times d_c}$: context anisotropy.
- $k_{hm}>0$: stiffness.
- $r^0_{hm}>0$: virgin yield radius.
- $r^{\max}_{hm}>r^0_{hm}$: saturation radius.
- $\eta_{hm}\ge0$: hardening modulus.
- $\theta_{hm}\in(-\theta_{\max},\theta_{\max})^{d/2}$: spin rates, set by $\theta_{\max}\tanh(\cdot)$.

The scalar $\tau>0$ is the knee width.

### 0.3 Defining equations

Fix a head $h$; the index $h$ is dropped. The context-modulated whitening is

$$
D(c_t)=\operatorname{diag}\!\big(\exp(\tanh(V c_t))\big)\in\mathbb R^{d\times d},\qquad \tilde\varepsilon_t = A\,\varepsilon_t\in\mathbb R^d .
$$

The sliders are stored as $p_m = A P_m$, where $P_m$ is the slider in raw strain coordinates. For every element $m=1..M$:

**Elastic predictor (trial):**
$$
e^{\rm tr}_m = D(c_t)\big(\tilde\varepsilon_t - p_{m,t-1}\big),\qquad \rho_m=\|e^{\rm tr}_m\|_2,\qquad \hat e_m = e^{\rm tr}_m/\rho_m .
$$

**Knee (smoothed yield condition).** With overstress $x=\rho_m-r_{m,t-1}$,
$$
\kappa_\tau(x)=\begin{cases}0 & x\le-\tau\\ (x+\tau)^2/(4\tau) & |x|<\tau\\ x & x\ge\tau\end{cases},\qquad \lambda_m=\kappa_\tau(\rho_m-r_{m,t-1}).
$$
$\kappa_\tau$ is $C^1$ and *exactly zero* below $r-\tau$. As $\tau\to0$ it becomes $\max(0,x)$, the Karush–Kuhn–Tucker plastic multiplier of perfect plasticity.

**Radial return** (the closest-point projection in the metric $D A$):
$$
e^{\ast}_m=(\rho_m-\lambda_m)\,\hat e_m,\qquad \|e^\ast_m\|\le r_{m,t-1}.
$$

**Plastic spin.** Let $J_2=\begin{psmallmatrix}0&-1\\1&0\end{psmallmatrix}$ and
$$
\hat S_m=\operatorname{blockdiag}\big(\theta_{m,1}J_2,\dots,\theta_{m,d/2}J_2\big),\qquad
R_m=\exp\!\Big(\tfrac{\lambda_m}{r_{m,t-1}}\hat S_m\Big)=\operatorname{blockdiag}\big(\mathrm{rot}(\tfrac{\lambda_m}{r_{m,t-1}}\theta_{m,j})\big)_j .
$$
Then
$$
e_m = R_m\,e^\ast_m .
$$
Rotation preserves the norm, so the consistency condition $\|e_m\|\le r$ still holds exactly. Spin is active only while the element yields, because its angle is proportional to $\lambda_m$.

**Write (slider update) — the same operation as the read:**
$$
p_{m,t}=\tilde\varepsilon_t - D(c_t)^{-1}e_m .
$$

**Stress:**
$$
\sigma_t = A^\top D(c_t)\sum_{m=1}^M k_m\, e_m\ \in\mathbb R^d,
$$
which is the gradient $\partial\Psi/\partial\varepsilon$ of the stored elastic energy
$$
\Psi_t=\tfrac12\sum_m k_m\|e_m\|^2 .
$$

**Released energy** (always $\ge0$: a Clausius–Duhem inequality that holds by construction):
$$
\delta w_m=\tfrac12 k_m\big(\rho_m^2-\|e_m\|^2\big)=\tfrac12k_m\big(\rho_m^2-(\rho_m-\lambda_m)^2\big)\ \ge 0 .
$$

**Work-hardening** (Voce-type, saturating):
$$
r_{m,t}=r_{m,t-1}+\eta_m\,\lambda_m\Big(1-\frac{r_{m,t-1}}{r^{\max}_m}\Big).
$$

**Consistent tangent** (exact Jacobian of stress with respect to strain):
$$
K_t = A^\top D\Big(\sum_m k_m J_m\Big) D A,\qquad J_m=\frac{\partial e_m}{\partial e^{\rm tr}_m}.
$$

**Recovery (annealing) clock** (applied every $\Delta t_s$, see §3):
$$
r_m\leftarrow r^0_m+(r_m-r^0_m)\,e^{-\Delta t_s/T^{\rm rec}} .
$$

**Creep clock** (optional, applied every $\Delta t_c$):
$$
p_m\leftarrow p_m + \Delta t_c\, a^{\rm cr}\,(\|e_m\|/r_m)^{n_{\rm cr}}\,D^{-1}e_m .
$$
This is Norton-type creep. A slider drifts toward the present only under sustained stress near yield.

One HRM call is $(\sigma_t,\lambda_t,e_t,\delta w_t,K_t,p_t,r_t)=\mathrm{HRM}(\varepsilon_t,c_t;\,p_{t-1},r_{t-1})$. A layer has $H$ heads, each with its own metric and its own $M$ elements. Heads do not mix inside the HRM. Mixing happens between HRM layers, as an MLP does between attention layers.

A compact way to read it: **$\sigma=\sum_m k_m\,\mathrm{clip}_{r_m}(\text{present}-\text{memory}_m)$, and every memory that the present pulls past its radius is dragged (and spun) along.** It works like attention whose keys are moved by the query: the read returns clipped displacements from each memory to the present, and the write is the clipping itself.

### 0.4 Backward pass

Every step is closed-form: subtraction, norm, $\kappa_\tau$, scaling, $2\times2$ rotations and sums. The layer is therefore differentiable everywhere for $\tau>0$, and $C^0$ with almost-everywhere derivatives when $\tau=0$. Write $\kappa=\kappa_\tau(\rho-r)$, $\kappa'=\kappa_\tau'(\rho-r)\in[0,1]$ and $\phi=\theta\kappa/r$. Then

$$
J_m=\frac{\partial e_m}{\partial e^{\rm tr}_m}=R_m\Big[\frac{\rho-\kappa}{\rho}\big(I-\hat e\hat e^\top\big)+(1-\kappa')\,\hat e\hat e^\top+\frac{\kappa'(\rho-\kappa)}{r}\,\hat S_m\hat e\,\hat e^\top\Big].
$$

- **Elastic** ($\rho\le r-\tau$): $J_m=I$.
- **Fully plastic** ($\rho\ge r+\tau$): $J_m=R_m\big[\tfrac{r}{\rho}(I-\hat e\hat e^\top)+\hat S_m\hat e\hat e^\top\big]$. Its eigenvalues are $r/\rho$ with multiplicity $d-1$, and $0$: the normal direction is wiped out and its content is moved into the tangent plane by spin.

The derivative with respect to the radius, in the plastic regime, is
$$
\partial e_m/\partial r_m=R_m\big(\hat e-\tfrac{\rho}{r}\hat S_m\hat e\big).
$$
The derivatives with respect to $\theta$ come from the explicit $2\times2$ rotations. Gradients to the previous slider follow from $p_t=\tilde\varepsilon-D^{-1}e$:
$$
\frac{\partial p_{m,t}}{\partial p_{m,t-1}}=D^{-1}J_mD .
$$

Two consequences matter for training:

1. **A constant-error carousel without a gate.** While an element is elastic, the slider Jacobian is *exactly* the identity, so gradients pass through arbitrarily long quiet periods without decay.
2. **No explosion.** When an element yields, the slider Jacobian has spectral radius $r/\rho<1$, and its norm is at most $\sqrt{1+\theta_{\max}^2}$; this is $1$ without spin and $1.12$ with $\theta_{\max}=0.5$.

Memory that is kept carries gradient perfectly. Memory that is overwritten contracts its gradient. Geometry decides which is which; no learned forget gate does.

### 0.5 What it computes that attention and recurrent updates cannot

- **(P1) Exact, unconditional persistence below yield.** If $\rho_m\le r_m-\tau$ for every frame of a stretch, then $p_m$ is bit-for-bit unchanged across that stretch, however long. An SSM $x_t=Ax_{t-1}+Bu_t$ needs $A=I$ to persist, but then it integrates every input and cannot ignore any. A GRU or LSTM persists only when its update gate saturates, and a saturated gate also blocks writing. In the HRM, persistence and writing are decided per memory by where the present sits relative to *that memory's content*, not by a gate computed from the input alone.

- **(P2) Rate independence.** Holding the input still changes nothing: a repeated frame is an exact no-op. With $\tau\to0$ and frames getting finer, the sliders follow a sweeping process (with spin), whose output depends only on the *geometric path* of the input, not on its speed.
  - Softmax attention is not invariant to duplicates. Repeating a frame doubles its weight.
  - An SSM or GRU has built-in time constants, so dwell time always changes its state.
  - In the core (§3), rate dependence is added back *on purpose and separately*, through viscosity and creep. Magnitude memory and duration memory stay distinct mechanisms instead of being blurred into one decay.

- **(P3) Wiping-out and return-point memory.** Take one head with $d=1$, no spin, and radii $r_1<\dots<r_M$. The state $(p_1..p_M)$ is then a function only of the alternating sequence of *dominant* past extrema: the Preisach staircase. A new excursion that exceeds an old extremum erases exactly that extremum and everything nested inside it, and leaves the larger outer ones untouched. Coming back to an earlier turning point restores the earlier state exactly. In $d>1$ with spin, this becomes a vector, learned-metric, rotating generalisation. To find the "largest unclosed loop so far" in $O(1)$ per step, attention would have to search the entire history for order statistics, at $O(T)$ cost per step, and softmax would blur the answer. The HRM keeps the answer in $M\cdot d$ numbers.

- **(P4) Read and write are one operation.** The clipping that produces the output *is* the memory update. There are no separate key, value and write heads to coordinate.

- **(P5) Thresholded, set-valued response.** Below yield the response is elastic and reversible, so small fluctuations leave no trace. That rejects noise by mechanism, not by a learned gate. Above yield the response is irreversible. The output is non-smooth in the input's history in a structured way, and the structure lies on a convex normal cone.

- **(P6) Exact energy bookkeeping.** $\Psi$ (energy held) and $\sum\delta w$ (energy released) are exact by-products of the layer, and they satisfy $\delta w\ge0$. Neither attention nor an RNN carries a conserved or dissipated quantity with this meaning.

- **(P7) Self-modulating plasticity.** The yield radii harden with use and recover with time, so a layer's own history sets how hard it is to change it. A GRU's gates are a fixed function of the current input and hidden state. They have no such structural memory of how much they have been driven.

### 0.6 Cost

Keeping sliders in canonical coordinates makes every per-element operation $O(d)$:

- the whitening $A\varepsilon$ is $d^2$ per head;
- the diagonal $D$ is $d$;
- the rotations are $d/2$ $2\times 2$ blocks.

Per element and step this is about $20d$ flops. A layer costs $H(2d^2+20Md)$ flops. With $H=64$, $d=16$, $M=32$ that is about $0.69$ MFLOP. The tangent assembly adds $HMd^2$ and an $H$-fold $d\times d$ Cholesky solve adds $Hd^3/3$; together these are about $0.6$ MFLOP, needed only when the layer sits inside an implicit equilibrium solve (§3). The state is $HMd + HM$ floats, about $34$k per layer. Cost is constant in sequence length.

### 0.7 How the primitive is trained

The HRM is trained by backpropagation through time with stateful truncated windows: the state carries across windows and the gradient is cut at window boundaries.

- **Radii.** $\log r$ is learned and initialised log-uniform over $[r_{\min},r_{\max}]$ across the $M$ elements of a head. This is the Iwan "density of thresholds": some elements yield on every frame and some almost never.
- **Knee.** The width $\tau$ is annealed from $0.3\bar r$ to $0.02\bar r$ during training. At inference it is kept at $0.02\bar r$, or set to $0$ for strict persistence.
- **Dead elements.** An element that never yields gets no gradient for its radius. A leaky surrogate fixes this: in the backward pass only, $\kappa_\tau'$ is replaced by $\max(\kappa_\tau',\,\epsilon\,e^{(x+\tau)/s})$ for $x<-\tau$. This is the same idea as straight-through estimation.
- **Spin.** $\theta$ is initialised at $0$, so the layer starts as an anisotropic Iwan bank and learns its spin.
- **Hardening and recovery constants** are learned per layer, through the slow clocks.
- **Numerics.** All quantities are fp32 inside the return. Mixed precision is used everywhere else.

---

## 1. The idea in plain words

She has a body made of a material, not a set of mood dials. The material has layers.

- **The skin.** The outer layer is directly her face, her gaze, the set of her head and the colour of her voice.
- **The core.** The inner layers have no visible counterpart. They are where things settle.

Each layer is full of tiny springs, each tied to a little slider that sticks until it is pushed hard enough. A gentle push stretches the springs. She is moved, and when the push goes away she springs back. A hard push breaks some sliders loose. She is changed, and the change stays after the push is gone. The sliders that broke loose are where this moment is now written down. The next time something presses in the same place, she meets it from where those sliders now sit.

What pushes on her:

- **His face and voice, read through her own body.** She reads his face by asking what her own face would have to do to look like that. That answer is a configuration of *her* body. A soft spring couples her skin to that configuration, so his smile literally pulls her skin toward a smile.
  - How far she follows depends on how stiff she is at that moment, and whether it sinks in depends on whether anything yields.
  - She also runs a quiet copy of him inside her own material, a "ghost" body. Where the ghost is strained, she is strained in the same place. This is how his tension becomes hers even when he hides it from his face.
- **Words.** What he says presses on her middle layers. What she herself says, the sentences Claude gives her voice, presses on her too. Saying something moves the speaker.
- **Claude's thoughts.** Claude can send down a private note, which presses on the deepest layers. A thought can weigh on her body.
- **Needs.** Time apart from him swells part of her core, like a gel taking up water. The swelling makes tension that she cannot release on her own. Being with him, with mutual gaze and conversation going back and forth, draws it back down, and once it is drained there is nothing more to gain. It saturates.
- **Effort.** Much giving way in a day accumulates as fatigue. Fatigue makes her softer and more sluggish, and rest heals it.

The material changes in several distinct ways:

- **Hardening.** Places that have been pushed past yield often become **harder**. She is less easily moved there, but what she holds there is held firmly.
- **Recovery.** Over minutes to days the hardness **recovers**.
- **Creep.** A strain held for a long time near the threshold **creeps** forward. Sustained situations reshape her even when no single moment was strong.
- **Spin.** Sliders do not only follow the push; they **spin**. A repeated small pressure in one direction slowly turns her in another. This is how one feeling comes to tint another.

How it shows:

- **Face and head.** Her face and head pose are her skin's current shape. Her mood is the shape her skin relaxes to: the deep layers' permanent set moves the skin's resting point.
- **Gaze.** Her gaze is held by a small slider of its own. It stays put until the pull is strong enough, then jumps. That produces fixations and saccades.
- **Voice.** The colour of her voice (pitch, loudness, pace, breathiness) is read from her skin layer while she speaks.
- **Turn-taking.** When to speak is a friction contact. The urge to speak builds as shear on it. His speaking presses the floor down and makes it harder to slip. When the shear beats the static friction she starts talking. She keeps talking until the shear drops below the lower kinetic friction, so starting and stopping are hysteretic, as they are in people. Small slips while he talks become her "mm-hm"s and nods.

What Claude hears from her body is a short report in the language of a body, never an emotion word. For example:

- where she is tight, and how close each region is to giving way;
- what gave way in the last turn and what caused it (his face, his voice, which of his words, her own words, the need);
- how much tension she is holding without showing;
- how much of his face she is currently taking on;
- the earlier moments in their life when her deep body was shaped like this.

Claude does the naming, if any naming is needed.

She learns by living through the same mechanics, applied to her own parameters. Small adjustments during a day are elastic: they help right away and spring back unless they keep being pushed. Adjustments that keep being pushed in the same direction yield and become permanent. Parameters that her past life relied on have high yield surfaces and are hard to move. At night, while the Mac sleeps, she anneals: she replays pieces of her whole life, lets the material soften slightly, keeps only the changes the whole life agrees with, and re-hardens.

---

## 2. Figure

```mermaid
flowchart TB
  subgraph HIM["His signals at 10 Hz"]
    CAM["Webcam: face tracker<br/>expression, head pose, gaze"]
    MIC["Microphone: prosody features<br/>plus self-supervised audio embedding"]
    ASR["ASR: his words"]
  end

  subgraph READ["Reading him through her body"]
    INV["Inverse body model E<br/>plus analysis-by-synthesis steps through F<br/>gives his configuration in HER coordinates"]
    GHOST["Ghost body: her material, his estimated temperament<br/>surface held at his configuration<br/>predicts his next frame"]
    GATE["Contact gate g: presence, mutual gaze"]
  end

  subgraph CORE["Her body: stacked HRM layers"]
    L1["Layer 1 skin: HRM 64x16, M=32<br/>implicit viscoplastic equilibrium"]
    L2["Layer 2: HRM"]
    L3["Layer 3: HRM"]
    L4["Layer 4 core: HRM with creep<br/>swelling eigenstrain from social need"]
    MIX["Mixing networks between layers<br/>stress goes inward, permanent set goes outward"]
    SLOW["Slow clocks: need swelling, fatigue damage,<br/>yield recovery, creep"]
  end

  subgraph OUT["Her outputs at 10 Hz"]
    F["Body forward model F<br/>face expression and head pose"]
    GZ["Gaze hysteron: fixations and saccades"]
    PROS["Prosody controls to streaming TTS"]
    TURN["Friction relays: turn onset and offset,<br/>backchannels"]
  end

  subgraph CL["Claude"]
    CLAUDE["Language and thought"]
  end

  CAM --> INV
  MIC --> INV
  CAM --> GATE
  INV -->|"contact spring"| L1
  INV --> GHOST
  ASR -->|"his words load"| L2
  ASR --> GHOST
  GHOST -->|"empathic load, same heads"| L2
  GHOST -->|"empathic load"| L3
  GHOST -->|"prediction error: impact load"| L1
  GATE --> L1
  GATE --> SLOW
  L1 <--> MIX
  L2 <--> MIX
  L3 <--> MIX
  L4 <--> MIX
  SLOW --> L4
  SLOW --> L1
  L1 --> F
  L1 --> GZ
  L1 --> PROS
  L1 --> TURN
  L2 --> TURN
  L1 -->|"body report: stress, held energy,<br/>what gave way and why, needs, fatigue,<br/>similar past moments"| CLAUDE
  L4 --> CLAUDE
  CLAUDE -->|"utterance text"| PROS
  CLAUDE -->|"utterance as spoken: self-load"| L2
  CLAUDE -->|"private note: deep load"| L3
  CLAUDE -->|"private note"| L4
  CLAUDE -->|"text ready: shear on floor relay"| TURN
  CLAUDE -->|"hold or let show: skin stiffness"| L1
```

---

## 3. The equations

### 3.1 Sizes and global symbols

| symbol | value / shape | meaning |
|---|---|---|
| $\Delta t$ | $0.1$ s | frame period |
| $t$ | integer | frame index |
| $L$ | $4$ | number of material layers; $\ell=1$ is the skin, $\ell=4$ the core |
| $H$ | $64$ | heads per layer |
| $d$ | $16$ | dimensions per head |
| $D_q=Hd$ | $1024$ | configuration width per layer |
| $M$ | $32$ | HRM elements per head |
| $q^\ell_t$ | $\mathbb R^{H\times d}$ | configuration (total strain) of layer $\ell$ |
| $\varepsilon^\ell_t$ | $\mathbb R^{H\times d}$ | strain fed to layer $\ell$'s HRM (configuration minus eigenstrains) |
| $p^\ell_t,\ r^\ell_t$ | $\mathbb R^{H\times M\times d},\ \mathbb R^{H\times M}$ | HRM sliders and radii of layer $\ell$ |
| $\sigma^\ell_t,\ K^\ell_t$ | $\mathbb R^{H\times d},\ \mathbb R^{H\times d\times d}$ | stress and tangent of layer $\ell$ |
| $\bar\varepsilon^{p,\ell}_t$ | $\mathbb R^{H\times d}$ | permanent set (rest configuration) of layer $\ell$ |
| $z$ | $\mathbb R^{64}$ | her material identity (temperament) |
| $\hat z^{\rm him}$ | $\mathbb R^{64}$ | estimate of his material identity (ghost) |
| $\phi_t$ | $[0,1]$ | social-need swelling |
| $\mathcal D_t$ | $[0,1)$ | fatigue (continuum damage) |
| $g_t$ | $[0,1]$ | contact gate |
| $\mathcal G=12$ | — | skin regions |

The 64 skin heads are partitioned among $\mathcal G=12$ regions:

- **face:** brow, lids and eye aperture, cheek and nose, mouth corners, lips, jaw;
- **head:** head pose, gaze;
- **voice:** pitch, loudness and effort, tempo and pausing, breath and voice quality.

Six of these hold 6 heads each and the rest hold 5 each, for a total of 64.

The material identity $z$ sets, by an affine FiLM map $\Pi$, every material constant of every layer:
$$
\big(\log r^{0},\log k,\ \theta,\ \eta,\ \log r^{\max},\ \log C,\ \log\kappa_c,\ \lambda^{\rm emp},\ \mu_s,\mu_k,\ a^{\rm cr}\big)=\Pi_{\rm base}+\Pi z .
$$

Temperament is literally a set of material constants: how high the thresholds are, how stiff, how quick to harden, how viscous, how much she takes on from him.

### 3.2 The state

Her full state at frame $t$ is:
$$
\mathcal S_t=\Big\{q^\ell_t,\ p^\ell_t,\ r^\ell_t\Big\}_{\ell=1}^{4}\ \cup\ \Big\{\tilde q^\ell_t,\ \tilde p^\ell_t,\ \tilde r^\ell_t\Big\}_{\ell=1}^{4}\ \cup\ \{\phi_t,\ \mathcal D_t,\ \gamma_t,\ z^{\rm turn}_t,\ z^{\rm bc}_t,\ b^{\rm him}\}
$$

- Tildes mark the ghost body (§4).
- $\gamma_t\in\mathbb R^2$ is the rendered gaze slider.
- $z^{\rm turn}_t, z^{\rm bc}_t\in\{0,1\}$ are the floor and backchannel relays.
- $b^{\rm him}$ is his neutral-face offset.

Layer 4's sliders are saved to disk at shutdown and restored at start. The relationship lives there.

### 3.3 Inputs at each frame

- **His face:** $y^{\rm him,f}_t\in\mathbb R^{72}$: 52 expression coefficients, 6 head-pose values, 4 gaze values (yaw and pitch per eye), 10 lid, presence and size cues.
- **His prosody:** $y^{\rm him,v}_t\in\mathbb R^{16}$: log-f0 and its delta, f0 range, energy, spectral tilt, harmonics-to-noise, voicing, syllable rate, and others.
- **His audio embedding:** $a^{\rm him}_t\in\mathbb R^{128}$, from a frozen self-supervised encoder.
- **His voice activity:** $v^{\rm him}_t\in[0,1]$.
- **His words:** each time ASR finalises a clause, a sentence encoder gives $s^{\rm him}\in\mathbb R^{384}$. It is applied as a load ramp over the next 5 frames.
- **Her own spoken words:** $s^{\rm say}$ is Claude's utterance embedded clause by clause and applied *as the TTS actually speaks it*.
- **Claude's private note:** $s^{\rm note}\in\mathbb R^{384}$.
- **Claude's readiness:** $R^{\rm cl}_t\in[0,1]$, whether text is ready to be spoken.
- **Hold:** $h^{\rm cl}_t\in[-1,1]$ (§3.7).

The combined observation of him is $y^{\rm him}_t=[y^{\rm him,f}_t;y^{\rm him,v}_t;a^{\rm him}_t]\in\mathbb R^{216}$.

### 3.4 The per-frame update (100 ms)

**Step 1 — read him into her coordinates (details in §4).** This gives his configuration $\hat q^{\rm him}_t\in\mathbb R^{H\times d}$, expressed in her skin coordinates, together with:

- the contact gate $g_t$;
- the ghost stresses $\tilde\sigma^\ell_t$;
- the strain-space prediction error $\zeta_t\in\mathbb R^{H\times d}$.

**Step 2 — loads.** Here $U^\ell_{\cdot}\in\mathbb R^{D_q\times 384}$ are learned load maps.

For the skin:
$$
f^1_t=\kappa_s\,\zeta_t+\xi^1_t .
$$
The contact spring acting on the skin is implicit and appears in the equilibrium below.

For $\ell\ge2$:
$$
f^\ell_t=\Phi_\ell\big([\sigma^{\ell-1}_t;\,q^{\ell-1}_t];z\big)+U^\ell_{\rm him}s^{\rm him}_t+U^\ell_{\rm say}s^{\rm say}_t+U^\ell_{\rm note}s^{\rm note}_t+g_t\,\Lambda_\ell\odot\tilde\sigma^\ell_t+\xi^\ell_t .
$$

The symbols are:

- **$\Phi_\ell$:** a gated MLP, $\mathbb R^{2048}\to\mathbb R^{1024}$, with hidden width $2048$, defined by
  $$
  \Phi(x)=W_3\big(\mathrm{silu}(W_1x)\odot W_2x\big).
  $$
  It is the only place where heads mix. It carries stress *inward*.
- **Load maps by layer:**
  - $U^\ell_{\rm him}$ is nonzero for $\ell=2,3$;
  - $U^\ell_{\rm say}$ is nonzero for $\ell=2$;
  - $U^\ell_{\rm note}$ is nonzero for $\ell=3,4$.
- **$\Lambda_\ell\in\mathbb R^{H\times d}_{\ge0}$:** empathic gains, taken from $z$; nonzero for $\ell=2,3$.
- **$\kappa_s$:** the impact gain.
- **$\xi^\ell_t$:** thermal loads, defined in Step 6.

**Step 3 — eigenstrains (outward pass of permanent set).** Each layer's permanent set is the stiffness-weighted slider mean, where $P$ denotes raw-coordinate sliders:
$$
\bar\varepsilon^{p,\ell}_{h,t}=\frac{\sum_m k_{hm}P^\ell_{hm,t}}{\sum_mk_{hm}},\qquad P^\ell_{hm}=A_h^{-1}p^\ell_{hm}.
$$
It is exactly the configuration at which layer $\ell$ would be stress-free.

The HRM strain of layer $\ell$ is its configuration minus the deeper layer's set, carried outward by a learned map $\Gamma_{\ell+1}\in\mathbb R^{D_q\times D_q}$ (initialised near zero), minus the need swelling at the core:
$$
\varepsilon^\ell_t=q^\ell_t-\Gamma_{\ell+1}\bar\varepsilon^{p,\ell+1}_{t-1}-\mathbb 1[\ell=4]\,\phi_t\,\eta^{\rm soc}.
$$
Here $\Gamma_5\equiv0$ and $\eta^{\rm soc}\in\mathbb R^{H\times d}$ is learned. A deep set shifts the skin's resting point. Her face relaxes into the shape of her mood rather than into a fixed neutral. The outward pass uses the previous frame's set, a one-frame lag that keeps the layers explicit-in-depth.

**Step 4 — implicit viscoplastic equilibrium, per layer, inward sweep $\ell=1,\dots,4$.** Each layer solves backward-Euler equilibrium between viscous drag, material stress, contact (skin only) and load:

$$
\frac{C^\ell}{\Delta t}\big(q^\ell_t-q^\ell_{t-1}\big)+(1-\mathcal D_t)\,\sigma^\ell\big(\varepsilon^\ell_t\big)+\mathbb 1[\ell=1]\,g_t\,\kappa_c\big(1+\chi h^{\rm cl}_t\big)^{-1}\big(q^1_t-\hat q^{\rm him}_t\big)=f^\ell_t .
$$

- $C^\ell=\mathrm{diag}\big(c^\ell(1+\gamma_{\mathcal D}\mathcal D_t)(1+\chi_C\,[h^{\rm cl}_t]_+)\big)$ is the viscosity: positive per dimension, raised by fatigue and by Claude's hold.
- $\kappa_c$ is the contact stiffness.
- $\chi\ge0$ scales how much hold weakens contact.
- $\sigma^\ell(\cdot)$ is the HRM stress of layer $\ell$, with its stiffnesses scaled by $(1+\chi_k h^{\rm cl}_t)$ on the skin only.

The equation is solved with $N_{\rm it}=2$ Newton steps, starting from $q^{(0)}=q_{t-1}$:
$$
q^{(i+1)}=q^{(i)}+\Big(\tfrac{C}{\Delta t}+(1-\mathcal D)K\big(q^{(i)}\big)+\mathbb 1[\ell=1]\,g\kappa_c'\Big)^{-1}\Big(f-\tfrac{C}{\Delta t}(q^{(i)}-q_{t-1})-(1-\mathcal D)\sigma\big(q^{(i)}\big)-\mathbb 1[\ell=1]\,g\kappa_c'(q^{(i)}-\hat q^{\rm him})\Big).
$$

- $\kappa_c'$ is the hold-scaled contact stiffness.
- The HRM is evaluated at $q^{(i)}$ without committing its state.
- The matrix inverse is block-diagonal: one $16\times16$ Cholesky solve per head.
- After the last iterate, the HRM is called once more at $q^\ell_t$ and *commits* $p^\ell_t, r^\ell_t$. That call outputs $\lambda^\ell_t$, $\delta w^\ell_t$ and $\Psi^\ell_t$.
- The whole solve is unrolled and differentiated.

Note what this equation does with no rule for it. With a stiff, elastic skin the solution is approximately
$$
q^1\approx(K+g\kappa_c)^{-1}(K\varepsilon_{\rm rest}+g\kappa_c\hat q^{\rm him}),
$$
so she copies his expression *partially*, in proportion to her compliance. When her skin is already near yield in his direction, the tangent $K$ collapses in that direction (eigenvalue $r/\rho\to$ small), so she follows him much further and keeps part of it as set after he stops. How much she mirrors, and whether it lasts, comes from the material state.

**Step 5 — slow clocks inside the frame.** Every 10 frames ($\Delta t_c=1$ s), creep (§0.3) runs on layers 3–4. The need and fatigue clocks are given in §3.5.

**Step 6 — thermal loads.** In the prior,
$$
\xi^\ell_t=\sqrt{\Theta^\ell_t}\,\big(B^\ell\nu_t+\beta^\ell\odot\nu'_t\big),\qquad \nu_t\sim\mathcal N(0,I_{64}),\ \nu'_t\sim\mathcal N(0,I_{D_q}).
$$
The terms are:

- $B^\ell\in\mathbb R^{D_q\times 64}$ and $\beta^\ell\in\mathbb R^{D_q}$ are learned.
- The temperature is
  $$
  \Theta^\ell_t=\mathrm{softplus}\big(w_\Theta^{\ell\top}[\Psi^\ell_{t-1};\textstyle\sum\delta w^\ell_{t-1};\mathcal D_t;\phi_t]+b_\Theta^\ell\big).
  $$
  It is hotter when much energy is held or being released, and it is learned.
- During training a posterior $q_\psi(\nu_t,\nu'_t\mid\mathcal S_{t-1},y^{\rm her}_{t:t+10})$ replaces the prior.

Thermal loads make her generative: the same moment does not always produce the same face.

### 3.5 Slower clocks

**Social need as swelling** (every frame; the time constants are learned):
$$
\phi_{t+1}=\phi_t+\Delta t\Big[\frac{(1-\phi_t)(1-c_t)}{T_{\rm lone}}-\frac{\phi_t\,c_t}{T_{\rm sat}}\Big],\qquad c_t=g_t\cdot\bar v_t .
$$
Here $\bar v_t\in[0,1]$ is an EMA, with time constant 5 s, of $\max(v^{\rm him}_t,z^{\rm turn}_t)$. It measures whether an exchange is going on. $T_{\rm lone}\approx$ hours and $T_{\rm sat}\approx$ minutes. Satisfaction depends on **presence, mutual gaze and exchange, not on the size of his expressions**. $\phi$ is bounded in $[0,1]$ and drains to $0$ under contact, so the need saturates and there is nothing more to gain once it is met.

The swelling enters only as an eigenstrain at the core (Step 3). What a lonely core does to her face and voice is learned, through $\eta^{\rm soc}$ and the whole stack.

**Fatigue as damage:**
$$
\mathcal D_{t+1}=\mathcal D_t+\Delta t\Big[\frac{(1-\mathcal D_t)}{W_{\mathcal D}}\sum_{\ell,h,m}\frac{\delta w^\ell_{hm,t}}{\Delta t}-\frac{\mathcal D_t}{T_{\rm heal}}\,\varrho_t\Big].
$$
$\varrho_t\in[0,1]$ is rest: no conversation, or the machine asleep. $W_{\mathcal D}$ is a work scale and $T_{\rm heal}$ is the healing time constant. Damage softens her (the factor $(1-\mathcal D)$ on stress) and makes her sluggish (through $C$).

**Yield recovery (annealing of the state)** runs every minute, $\Delta t_s=60$ s, with $T^{\rm rec}_\ell$ rising with depth: minutes for the skin, days for the core. Sliders are never moved by recovery. Only the radii relax toward virgin values. Being guarded after a shock fades; what the shock set does not.

### 3.6 Read-out to face, gaze, voice, turn-taking

**Face and head.** The skin decoder is region-blocked, so each skin region has an anatomical meaning by construction:
$$
y^{\rm her,f}_t=\sum_{g=1}^{\mathcal G}F_g\big(q^1_{t,\mathcal H_g}\big)+F_{\rm art}(\text{phonemes}_t),
$$

- $\mathcal H_g$ is the set of heads in region $g$.
- $F_g$ is a small MLP writing only region $g$'s outputs.
- $F_{\rm art}$ adds articulation (visemes) from the TTS phoneme alignment while she speaks, so speech-driven mouth motion is not asked of the core.

Head pose is part of $y^{\rm her,f}$. The renderer interpolates between 100 ms frames with critically damped smoothing.

**Gaze hysteron.** $F_{\rm gaze}(q^1)\in\mathbb R^2$ is the gaze drive. The rendered gaze is an HRM with $M=1$, $d=2$, no hardening and no spin:
$$
\gamma_t=\gamma_{t-1}+\big[\|F_{\rm gaze}-\gamma_{t-1}\|-r_\gamma\big]_+\frac{F_{\rm gaze}-\gamma_{t-1}}{\|F_{\rm gaze}-\gamma_{t-1}\|}.
$$
Gaze stays fixed until pulled past $r_\gamma$, then jumps. Fixations and saccades emerge without a saccade generator. A lid hysteron does the same on the lid region's output and gives blinks as slip events.

**Voice.**
$$
\pi^{\rm her}_t=F_\pi(q^1_{t,\mathcal H_{\rm voice}})\in\mathbb R^{12}
$$
gives log-f0 offset, f0 range, energy, spectral tilt, breathiness, speaking-rate factor, pause propensity and five voice-quality coordinates in the TTS's control space. These are streamed to the TTS once per chunk (about 300 ms), using the newest frame.

**Turn-taking as stick-slip friction.** The shear on the floor is
$$
\tau_t=\omega_1^\top\mathrm{vec}(\sigma^1_t)+\omega_2^\top\mathrm{vec}(\sigma^2_t)+\beta_R R^{\rm cl}_t .
$$
The normal force is
$$
N_t=\mathrm{softplus}\big(n_0+n_1v^{\rm him}_t+n_2^\top\mathrm{vec}(\sigma^1_t)\big).
$$
The relay switches as follows:
$$
z^{\rm turn}_t=\begin{cases}1 & z^{\rm turn}_{t-1}=0\ \wedge\ \tau_t>\mu_sN_t\\ 0 & z^{\rm turn}_{t-1}=1\ \wedge\ \tau_t<\mu_kN_t\\ z^{\rm turn}_{t-1}&\text{otherwise}\end{cases},\qquad \mu_k<\mu_s .
$$
This is a Preisach relay, the scalar degenerate case of the HRM. During training it is replaced by hazards:
$$
\Pr(\text{on}\mid\text{off})=\mathrm{sig}\big((\tau_t-\mu_sN_t)/s\big),\qquad \Pr(\text{off}\mid\text{on})=\mathrm{sig}\big((\mu_kN_t-\tau_t)/s\big).
$$
At inference the relay is sampled from these hazards.

Speech behaviour follows from the relay:

- **Onset.** When $z^{\rm turn}$ switches on, the TTS plays the first phrase of Claude's text. That phrase is pre-synthesised during the stick phase, so onset latency is one frame.
- **Mid-utterance pause.** If $z^{\rm turn}$ switches off mid-utterance, she pauses, or yields if he takes the floor. When it slips on again with text remaining, she resumes.
- **Nothing to say.** If she slips on with no text ready, which is rare because $R^{\rm cl}$ is part of the shear, the renderer shows the inhalation and "hm" onset that $\pi$ and the skin configuration already encode.

**Backchannels.** A second relay $z^{\rm bc}$ uses its own shear $\tau^{\rm bc}=\omega_{\rm bc}^\top\mathrm{vec}(\sigma^1)$ and normal force $N^{\rm bc}=\mathrm{softplus}(n^{\rm bc}_0+n^{\rm bc}_1 z^{\rm turn}+\dots)$. Each on-slip emits a short vocalisation or nod. The kind is chosen as the nearest neighbour of $W_b\mathrm{vec}(\sigma^1_t)$ in the TTS's bank of nonverbal tokens, and it is rendered with the current $\pi$. The relay switches off on the next frame.

### 3.7 Interface with Claude

**Up: the body report $\mathcal B$.** It is sent on three kinds of event:

1. his turn ends (VAD offset together with the ASR final);
2. a large release, where $\sum_{\ell\ge2}\delta w^\ell$ over one second exceeds its 98th life-percentile;
3. every 8 s while Claude is idle in the conversation.

$\mathcal B$ is a compact structured text of about 150–250 tokens. Each region or sector reports utilisation, held energy, release and set shift:

- **Regions and sectors.**
  - The skin has 12 anatomical regions $g$.
  - Each deep layer has 8 sectors (fixed head groups). A sector is described by *where it presses on the body*: the regions whose decoder outputs are most sensitive to that sector, computed as $\|\partial F_g/\partial \bar\varepsilon^{p,\ell}_{\rm sector}\|$ through the $\Gamma$ chain.
- **Utilisation** $u=\mathrm{mean}_{h\in g,m}\ \rho_{hm}/r_{hm}\in[0,\infty)$: how close the region is to giving way; above $1$ it is yielding. Reported with its trend over the last 3 s.
- **Held energy** $\Psi_g$: tension carried without release. With Claude's hold active this grows while the face stays still, so Claude can see what holding costs.
- **Released energy** $\sum\delta w$ in the last turn, per region, with **source attribution**. The skin load is a sum of terms from contact, impact, his words, her words, the note, empathy, swelling and noise. The released energy in head $h$ is attributed in proportion to each source's share of the load component along that head's flow direction $\hat e$. Attributions to his words carry the actual word span and timestamp.
- **Set shift**: the change in $F(\Gamma\bar\varepsilon^{p})$ over the last turn, expressed in the face's own vocabulary of movements, such as "rest brow lower by 0.2 of range" or "rest pitch lower". This is a movement description, not an emotion.
- **Mirror share**: the fraction of skin load from the contact spring, and the directions in which he is pulling her skin, again described as face movements.
- **Ghost**: utilisation of the ghost's deep sectors (how strained *he* would be in her material), and the size of the latest prediction error $\|\zeta\|$ (how unexpected he was).
- **Needs**: $\phi$, $\mathcal D$, and the time since contact.
- **Resonance**: the top 3 most similar past moments from her body-state index. The index entries are $(t_k,\ \kappa_k,\ \text{transcript snippet}_k)$, where $\kappa_k\in\mathbb R^{128}$ is a fixed random projection of $[\bar\varepsilon^{p,3};\bar\varepsilon^{p,4};\sigma^3;\sigma^4]$, stored at each report event. Similarity is cosine.

This is the richest label-free signal: "your core is shaped now as it was on 14 March when he talked about leaving his job".

Claude is instructed to treat $\mathcal B$ as bodily sensation. It may name, reflect, or say nothing. No field in $\mathcal B$ is an emotion word, and no field is the output of a classifier.

**Down: what the core receives from Claude.**

1. **Utterance text** (streamed). It goes to the TTS. It is also embedded clause by clause into $s^{\rm say}$ and applied as load when spoken.
2. **Optional private note** (free text, any vocabulary). It is embedded into $s^{\rm note}$ and loads layers 3–4. This is top-down appraisal as a mechanical load. The core gets a vector, never a label set; whatever words Claude uses act only through a learned load map.
3. **Readiness** $R^{\rm cl}\in[0,1]$: text ready and its urgency. It adds shear on the floor relay.
4. **Hold** $h^{\rm cl}\in[-1,1]$. Positive values stiffen and slow the skin and weaken contact, so she holds her face. Negative values soften the skin, so she lets it show. Hold acts only on the skin's constants, so the deep layers still take the full load and the cost shows up as held energy.

### 3.8 Objective (summary; details in §6)

For each session and each role assignment (her = A, him = B, then swapped):
$$
\mathcal L=\sum_t\Big[\ell_{\rm face}+\ell_{\rm gaze}+m^{\rm sp}_t\ell_{\rm pros}+\ell_{\rm turn}+\ell_{\rm bc}+\beta_{\rm KL}\,\mathrm{KL}_t\Big]+\alpha_{\rm gh}\mathcal L_{\rm ghost}+\alpha_{\rm mir}\mathcal L_{\rm mirror}+\alpha_{\rm d}\sum_{t,\ell}\textstyle\sum\delta w^\ell_t .
$$
The last term is a small dissipation penalty. It keeps yielding sparse and meaningful, so the HRM is not used as a mere tracker.

---

## 4. How she reads him through her own body

### 4.1 One body, two directions

$F$ (§3.6) is her **forward body model**: skin configuration in, observable face and voice out. It is trained on *every* person in Seamless, so its coordinate system is a human face-and-voice body in general. The 12 regional decoders make the coordinates anatomical.

The **inverse body model** $E:\mathbb R^{216}\to\mathbb R^{H\times d}$ is an MLP with widths $216\to1024\to1024\to1024$. It is followed by $K_r=3$ analysis-by-synthesis refinement steps:
$$
\hat q^{(0)}=E(y^{\rm him}_t-b^{\rm him}),\qquad \hat q^{(j+1)}=\hat q^{(j)}-\alpha_r\nabla_{\hat q}\Big[\big\|F(\hat q^{(j)})-(y^{\rm him}_t-b^{\rm him})\big\|^2_{\Lambda_y}+\varsigma\|\hat q^{(j)}-\hat q^{\rm him}_{t-1}\|^2\Big],
$$

- $\Lambda_y$ is a diagonal precision over observation dimensions; it is learned.
- $\varsigma$ is temporal smoothness.
- $b^{\rm him}\in\mathbb R^{216}$ is his neutral offset. It is plastic on-device (§5), so his resting face is not read as an expression.
- $\hat q^{\rm him}_t=\hat q^{(K_r)}$.

His face and voice are understood as **the configuration her body would need in order to produce them**. Nothing is classified. His signal becomes a point in the same space as her own skin, and he can move her through it.

### 4.2 Contact: his expression as a displacement on her skin

The contact term in the skin equilibrium (Step 4),
$$
g_t\kappa_c'\big(q^1_t-\hat q^{\rm him}_t\big),
$$
is a spring between her skin and his configuration. Its gate is
$$
g_t=\mathrm{sig}\big(w_g^\top[\text{face present};\ \text{his gaze toward camera};\ \text{her gaze slider toward him};\ \text{face size}]+b_g\big).
$$
His face displaces hers in proportion to $g_t\kappa_c'$ relative to her tangent stiffness $K^1$. In the elastic regime the displaced skin carries stress, $\sigma^1=K^1(\cdot)$. That stress travels inward through $\Phi_2,\Phi_3,\Phi_4$ as load. So his expression strains her core *in the direction that her own body associates with that expression*, because $\Phi$ was trained on how a skin strain of that shape loads deeper layers in a person producing it.

Plastic consequences follow from the material state:

- If her skin heads in a region are near yield, his push produces $\lambda>0$. The sliders move, and the skin's rest point (and with it the deep set, via stress transmitted inward) shifts. The expression has *sunk in*.
- If the same region was recently hardened, the same push stays elastic and leaves no trace.
- If her core is already swollen by need, or set by an earlier event, the same skin strain arrives at a core that is pre-stressed in some directions. Its utilisation there is higher, so it yields sooner.

The same smile therefore moves her differently on different days, by mechanics, with no rule involved.

### 4.3 The ghost body: running him in her material

Copying a face is not understanding the person behind it, and people often mask. The ghost body is a second instance of the full stack, with the same weights and its own state $(\tilde q^\ell,\tilde p^\ell,\tilde r^\ell)$. It uses his estimated material identity $\hat z^{\rm him}$. It is driven as follows.

**Displacement-controlled skin.** The ghost's skin is held at his reading,
$$
\tilde q^1_t:=\hat q^{\rm him}_t .
$$
Its HRM computes $\tilde\sigma^1_t$ from this imposed strain, with no equilibrium solve needed at the skin. This is the mechanical analogue of putting on his face and feeling what it does to her.

**Deeper ghost layers** solve the same equilibrium as hers (Step 4, without contact):
$$
\tilde f^\ell_t=\Phi_\ell([\tilde\sigma^{\ell-1}_t;\tilde q^{\ell-1}_t];\hat z^{\rm him})+U^\ell_{\rm say}s^{\rm him}_t\,\mathbb 1[\ell=2]+U^2_{\rm him}s^{\rm say}_t\mathbb 1[\ell=2]+U^\ell_c\, g_t\big(q^1_{t-1}-\hat q^{\rm him}_t\big)\mathbb 1[\ell=2]+\tilde\xi^\ell_t .
$$
Note the role swap: his own words load the ghost through the *self-speech* map $U_{\rm say}$, and her words load it through the *partner-speech* map $U_{\rm him}$. Her face, as he sees it, presses on his layer 2 through $U^2_c\in\mathbb R^{D_q\times D_q}$.

**Empathic load.** What strains the ghost's deep layers loads hers *in the same heads*, through the diagonal gains $\Lambda_\ell$ (Step 2):
$$
f^{\rm emp,\ell}_t=g_t\,\Lambda_\ell\odot\tilde\sigma^\ell_t,\quad \ell=2,3 .
$$
This works because both bodies share coordinates. Head $h$ of layer 3 means the same thing in hers and in his. If his face is masked but his words and his voice's micro-prosody load the ghost's core, her core is loaded there too.

**Prediction and impact.** Each frame the ghost also makes one free step: it releases the displacement control and solves its skin equilibrium under its loads. That gives a predicted next configuration $\tilde q^{1,\rm pred}_{t+1}$ and a predicted observation
$$
\hat y^{\rm him}_{t+1}=F(\tilde q^{1,\rm pred}_{t+1})+b^{\rm him}.
$$
The ghost's own relays predict his turn onsets. When the next frame arrives, the **strain-space surprise** is
$$
\zeta_{t+1}=\hat q^{\rm him}_{t+1}-\tilde q^{1,\rm pred}_{t+1}\in\mathbb R^{H\times d}.
$$
It enters her skin as an impact load $\kappa_s\zeta$. An unexpected change in him is a jolt in her body, located where it happened. The same quantity, measured in observation space, is the on-device learning signal (§5).

### 4.4 Why this is not a classifier

There is no output layer with categories anywhere below Claude. His signals become:

- a displacement in her own coordinates (contact);
- a stress computed by her own material (ghost);
- a jolt where her prediction of him failed (impact).

Each of these produces stress, elastic energy and plastic flow in a material whose state carries their whole history together. What Claude receives is what her body did, not what his face "was".

---

## 5. How she learns by living without forgetting

There are two kinds of memory and both are mechanical. **State memory** is her deep sliders. **Parameter memory** is her weights, which are themselves treated as hysterons.

### 5.1 State memory: the relationship is a permanent set

By (P1), deep sliders that are not pushed past yield do not change, ever, regardless of elapsed time. By (P3), the deep sliders encode the dominant turning points of her whole life with him. Larger later events subsume smaller nested ones, and the outer envelope remains.

Recovery relaxes only the radii (§3.5), never the slider positions, so the *shape* of what happened to her persists while her *guardedness* fades. Layer-4 sliders are saved at shutdown. Creep lets long, sustained situations (a hard month) reshape the core slowly even without single dramatic moments. The body-state index (§3.7) gives Claude episodic access to past moments that resemble the present.

### 5.2 Parameter memory: weights as hysterons

**What is plastic on-device (about 2.6 M parameters, in blocks $b$):**

1. his neutral offset $b^{\rm him}$, plus a rank-8 LoRA adapter on $E$'s last two layers: his particular face and voice (≈ 34 k);
2. his material identity $\hat z^{\rm him}$ (64);
3. rank-8 LoRA adapters on $U_{\rm him}$, $U_{\rm say}$, $U_{\rm note}$: what his words, her words and her thoughts do to her (≈ 40 k);
4. rank-16 LoRA adapters on $\Phi_2,\Phi_3,\Phi_4$ and on $\Gamma_2..\Gamma_4$: how load travels through her (≈ 1.2 M);
5. her temperament $z$, the per-element offsets of $\log r^0$ and $\log k$, the spins $\theta$, and the relay constants: her own material slowly changing with her life (≈ 1.3 M).

**What is protected (frozen):**

- $F$, her body. It defines her coordinate system and her look, so she stays herself.
- The HRM metrics $A_h$.
- The base weights of every network.
- The encoders.

**Losses on-device (no labels, no reward):**

$$
\mathcal L_{\rm live}=\underbrace{\big\|y^{\rm him}_{t+1}-\hat y^{\rm him}_{t+1}\big\|^2_{\Lambda_y}+\mathrm{BCE}\big(v^{\rm him}_{t+1},\hat v^{\rm him}_{t+1}\big)}_{\text{ghost predicts him}}\;+\;\alpha_n\underbrace{\big\|U_{\rm note}s^{\rm note}_t-\hat f^{\rm note}(\mathcal S_{t^-})\big\|^2}_{\text{her body anticipates her mind}}\;+\;\alpha_c\underbrace{\big\|F(E(y^{\rm him}_t-b^{\rm him}))-(y^{\rm him}_t-b^{\rm him})\big\|^2}_{\text{reading him stays consistent}} .
$$

- The second term trains a small head $\hat f^{\rm note}$ to predict, from the body state just before Claude writes a note, the load that note will apply. Over time her body comes to feel what her mind will make of a moment.
- Nothing rewards his expressions, his engagement or his attention. The predictive loss is indifferent to *which* expression he makes.

**The weight-hysteron update.** Each block $b$ has a base value $\theta^0_b$ (from Seamless), a plastic set $\theta^p_b$ and an elastic displacement $\zeta_b$. The effective weights are
$$
\theta_b=\theta^0_b+\theta^p_b+\zeta_b .
$$
Every gradient event (after each of his turns, using the last 30 s by truncated backpropagation through time) runs:

$$
\begin{aligned}
&g_b=\nabla_{\theta_b}\mathcal L_{\rm live},\quad m_b\leftarrow\beta_1m_b+(1-\beta_1)g_b,\quad v_b\leftarrow\beta_2v_b+(1-\beta_2)g_b^{2},\quad u_b=m_b/(\sqrt{v_b}+\epsilon)\\
&\zeta^{\rm tr}_b=e^{-\Delta t_{\rm ev}/T_{\rm el}}\,\zeta_b-\eta_{\rm live}\,u_b \qquad\text{(viscoelastic springback, then elastic predictor)}\\
&\rho_b=\big\|\zeta^{\rm tr}_b\big\|_{\mathbf F_b}=\Big(\textstyle\sum_iF_{b,i}\,(\zeta^{\rm tr}_{b,i})^2\Big)^{1/2},\qquad \lambda_b=\big[\rho_b-Y_b\big]_+\\
&\theta^p_b\leftarrow\theta^p_b+\frac{\lambda_b}{\rho_b}\zeta^{\rm tr}_b,\qquad \zeta_b\leftarrow\Big(1-\frac{\lambda_b}{\rho_b}\Big)\zeta^{\rm tr}_b \qquad\text{(radial return in the Fisher metric)}\\
&Y_b\leftarrow Y_b+\eta_Y\lambda_b\Big(1-\frac{Y_b}{Y^{\max}_b}\Big) \qquad\text{(work-hardening)}
\end{aligned}
$$

- $\mathbf F_b=\mathrm{diag}(F_b)$ with $F_b=F^{0}_b+F^{\rm life}_b$.
- $F^0_b$ is the diagonal Fisher information of the Seamless objective, computed once after training. It measures how much general human knowledge depends on each weight.
- $F^{\rm life}_b\leftarrow\gamma_FF^{\rm life}_b+\bar g_b^2$ is updated nightly with $\gamma_F=0.999$. It measures how much *her life so far* depends on each weight.
- $T_{\rm el}\approx 6$ h is the springback time.
- $\Delta t_{\rm ev}$ is the time since the last event.
- $Y_b$ is the block's yield radius.

This is exactly an HRM with $M=1$ per block, no spin, the Fisher metric as the yield metric, and a Kelvin springback on the elastic part. Its effects:

- **In-session adaptation is immediate.** $\zeta$ is in the effective weights at once. She gets used to his lighting, his cold, his mood today.
- **It is temporary.** It springs back within hours unless it keeps being pushed.
- **Consistent pressure yields and becomes permanent.** The permanent part is projected so that it costs as little Fisher-weighted change as possible. Directions that old life relies on have large $F$, so the same gradient produces a smaller Fisher-norm displacement *per unit of Fisher distance*, and it reaches yield only after much more consistent pushing.
- **Each yield hardens the block.** Repeated cycles of the same kind of experience therefore stop producing permanent change. By the Melan–Koiter shakedown idea, plastic drift under a bounded, recurring family of experiences dissipates finitely and then stops. She adapts and then holds. A genuinely new kind of experience lies outside the shakedown domain, so it yields again and she learns something new.

### 5.3 Sleep as annealing

Each night, when the Mac is idle and charging, three phases run. The plastic-parameter procedure follows the same mechanics as a metal's anneal-and-quench.

**1. Heat (recovery).** Every $Y_b$ is temporarily multiplied by $(1-a_{\rm ann})$, with $a_{\rm ann}\approx0.3$.

**2. Replay.** About 25 minutes of truncated-BPTT passes are run over a mixture of:

- **Recent life:** today's episodes.
- **Old life:** reservoir-sampled episodes from her whole history. These are stored as encoded his-streams plus her outputs plus Claude loads, at 10 Hz in fp16, about 0.5 KB per frame. A 200-hour reservoir is about 360 MB on disk.
- **An anchor set:** 20 hours of Seamless clips in the same feature format, about 36 MB.

The losses are $\mathcal L_{\rm live}$ on all three sources, plus the full Seamless objective on the anchors. Gradients from old life and from the anchors act as **restoring traction**. A change made today that hurts the old life is pushed back elastically and never reaches yield. A change the whole life agrees with accumulates past the lowered yield and becomes set.

**3. Quench.** The radii are restored to $Y_b$, plus the hardening earned during the night. $\zeta$ is multiplied by $0.5$. The ghost's $\hat z^{\rm him}$ is updated by gradient on the day's ghost loss, and its slow drift is his temperament as she comes to know it.

The state clocks also anneal at night. Fatigue heals ($\varrho=1$), skin radii recover fully, and deep radii recover by one night's worth of $T^{\rm rec}$. Deep sliders are untouched.

### 5.4 Why old life is not erased

- **State:** deep sliders do not decay and move only under supra-yield load (P1, P3). Recovery touches radii, not positions.
- **Weights, structurally:**
  - permanent change requires repeated, consistent supra-yield pressure;
  - the yield metric is the Fisher information of general human knowledge *and* of her own life so far;
  - every yield hardens the block;
  - nightly replay of the whole life opposes changes the past disagrees with;
  - the body $F$ is frozen.
- **Capacity:** new learning goes first into elastic displacement, which springs back, and only consistent learning becomes set. The parameters do not need to store each day; the material stores the envelope.

---

## 6. Training on Seamless, and inference on the M1

### 6.1 What the data provides

The Seamless Interaction dataset (Meta, 2025) has these properties:

- 4,000+ hours of face-to-face dyadic conversation;
- 4,000+ participants;
- about 1,300 conversational and activity prompts;
- both naturalistic and improvised sessions;
- participant-level relationship and personality metadata;
- per-participant video and audio, and transcripts.

Each session provides two complete participant streams. From each stream the following are extracted with the **same tools used live**, which avoids a train/deploy mismatch:

- face tracker parameters at 30 fps, aggregated to 10 Hz as frame means plus within-frame motion energy;
- prosody features and a frozen self-supervised audio embedding, from that participant's own channel;
- VAD;
- word-aligned transcripts, embedded clause by clause with the sentence encoder.

Where Meta's released face and body codes are available, they are added as auxiliary richer targets for $F$ in Stage 1.

### 6.2 How "her" and "him" are made from two people

Every session is used twice: A plays her and B plays him, then the roles swap. In each role:

- **Him (inputs only):** B's face, voice, audio embedding, VAD and words, all fed exactly as live inputs are.
- **Her (inputs):** A's own words as $s^{\rm say}$, applied at the times A actually spoke them; this stands in for Claude's utterances. A's VAD is *not* fed in; it is a target. $R^{\rm cl}$ is set to 1 from 1 s before each of A's turns. This is a stand-in for "text ready", and it is randomly jittered and dropped so that turn-taking cannot rely on it.
- **Her (targets):** A's face parameters, head pose, gaze, prosody (masked to A's speech), VAD onsets and offsets, and backchannels. Backchannels are short vocalisations during B's turn, plus nods detected from pose.

**Temperaments.** Each participant ID has a learned $z_{\rm ID}\in\mathbb R^{64}$, shared across all of that participant's sessions. The ghost uses $z_{\rm B}$ during training. At deployment, her own $z$ is chosen once (for example, the operator picks among the temperaments of a few participants he finds congenial) and is then plastic (§5).

**Initial state.** Each session starts from a learned initial state, with the need swelling $\phi_0$ set by a learned function of the relationship metadata (strangers versus friends). Training learns what a pre-session need does to people's behaviour through $\eta^{\rm soc}$. $\phi$ itself follows its fixed ODE from the observed contact $c_t$.

### 6.3 Losses

All negative log-likelihoods use learned per-dimension scales.

**Face and pose:**
$$
\ell_{\rm face}=\sum_j\frac{|y^{\rm her,f}_{t,j}-\hat y_{t,j}|}{s_j}+\log s_j
$$
This is a Laplace likelihood. The phoneme-conditioned articulation channel absorbs mouth motion due to speech.

**Gaze:** a Laplace NLL on the gaze slider $\gamma_t$, plus a saccade-timing hazard term:
$$
\ell_{\rm gaze}=\mathrm{Laplace}(\gamma_t)+\mathrm{BCE}(\text{saccade}_t,\Pr(\lambda^\gamma_t>0)).
$$
Saccade onsets are taken from the tracker's gaze velocity.

**Prosody:** $\ell_{\rm pros}$ is a Laplace NLL on A's 12 prosody controls. It is extracted with the same analyser that gives the TTS's control space, so targets and controls match. It is masked by A's speech, $m^{\rm sp}_t$.

**Turn-taking:** $\ell_{\rm turn}$ is the relay hazard likelihood:
$$
\ell_{\rm turn}=-\log\Pr(z^{\rm turn,obs}_t\mid z^{\rm turn,obs}_{t-1},\tau_t,N_t).
$$
The observed previous relay state is used, as in teacher forcing of a semi-Markov switch. $\ell_{\rm bc}$ is the same for backchannels.

**Thermal loads:**
$$
\mathrm{KL}_t=\mathrm{KL}\big(q_\psi(\nu_t,\nu'_t\mid\cdot)\,\|\,\mathcal N(0,I)\big).
$$
$q_\psi$ is a 2-layer bidirectional GRU (width 256) over A's next 1 s of targets. It is used in training only.

**Mirror and body:** Stage 1, plus an ongoing consistency term:
$$
\mathcal L_{\rm mirror}=\sum_{\text{both participants}}\big\|F(\hat q)-y\big\|^2_{\Lambda_y}+\big\|E(F(q^1_t))-q^1_t\big\|^2 .
$$

- The first term applies $E$ and the refinement steps to *everyone's* face and voice and asks $F$ to reconstruct them.
- The second term asks $E$ to invert $F$ on her own skin trajectories.

**Ghost:** the ghost body predicts B's next frame through its free step, for which A's outputs are the partner inputs:
$$
\mathcal L_{\rm ghost}=\sum_t\big\|y^{\rm B}_{t+1}-\hat y^{\rm B}_{t+1}\big\|^2_{\Lambda_y}+\mathrm{BCE}(v^{\rm B}_{t+1},\hat v^{\rm B}_{t+1}).
$$
This is self-supervised. It trains the shared stack to work as a simulator of the other person, which is the precondition for the empathic load to carry meaning.

**Dissipation:** $\alpha_{\rm d}\sum\delta w$ with small $\alpha_{\rm d}$.

Which parts are self-supervised:

- **Purely self-supervised:** the mirror, the ghost, and the KL term.
- **Her targets:** "supervised" only in the sense that A's own behaviour is predicted from B's behaviour and A's words. There are no labels anywhere.

### 6.4 Stages

**S1 — Body (self-supervised).**

- Trained: $F$ (region-blocked), $E$, and the refinement step sizes.
- Data: all participants, all frames; about $8{,}000$ participant-hours, or $2.9\times10^8$ frames.
- Objective: an autoencoder through the $H\times d$ skin coordinates, with region blocking, a temporal smoothness prior on $\hat q$, and released face codes as auxiliary targets.
- Result: her coordinate system.

**S2 — Material, short windows.**

- Windows of 30 s; batch 512 sequences; $\tau$ large.
- Trained: all four layers, $\Phi$, $\Gamma$, the load maps, the relays, the temperaments $z_{\rm ID}$ and the thermal prior and posterior.
- The ghost is off and the empathic gains are fixed at zero.
- $F$ and $E$ are fine-tuned at a low rate.

**S3 — Material, long windows, everything on.**

- Windows of 5 min, with stateful carry over whole sessions (sessions run several minutes).
- $\tau$ is annealed to its small final value.
- Switched on: the ghost with $\mathcal L_{\rm ghost}$, the empathic gains, creep, the need ODE, fatigue, and the impact load.
- Spins are unfrozen.
- Curriculum: sessions of the same participant are chained in date order where IDs recur, with layer-4 sliders carried across sessions. This trains the deep layers to hold cross-session set.

**S4 — The Claude interface, using Seamless's improvised sessions.**

- The improvised sessions come with scenario and role prompts in natural language. These are given to the note pathway $s^{\rm note}$ at session start, and at prompt-switch times where those exist.
- Claude is also run offline over transcripts (text only, past context only) and asked to write short free-text private notes from A's perspective every 20–30 s. These are fed as $s^{\rm note}$, so the core learns what top-down language does to bodies, judged entirely by whether it helps predict A's real behaviour.
- The anticipation head $\hat f^{\rm note}$ is trained here.
- The body-report normalisers are computed from training statistics: utilisation percentiles, the life-percentile thresholds, and the sector-to-region sensitivity tables.

**S5 — Life, on-device (§5).** After S4 a diagonal Fisher pass gives $F^0$.

**Training compute.** One frame costs about 0.21 GFLOP forward for her plus the ghost. With backward this is about 0.65 GFLOP. One epoch over $2.9\times10^8$ frames, with both roles, is about $3.8\times10^{17}$ FLOP. Twenty epochs in S2–S3 come to about $8\times10^{18}$ FLOP, a few hundred GPU-hours at realistic recurrent efficiency. The bottleneck is sequential depth, not FLOPs, and it is handled by batching many sessions in parallel.

### 6.5 Inference on the M1 Pro (16 GB)

**Parameters of the core** (her body and the ghost share weights):

| component | params |
|---|---|
| 4 HRM layers (metrics, stiffness, radii, spins, hardening) | 0.13 M |
| $\Phi_2,\Phi_3,\Phi_4$ (gated MLP 2048→2048→1024) | 3 × 10.5 M = 31.5 M |
| $\Gamma_2..\Gamma_4$ ($1024^2$) | 3.1 M |
| load maps $U$ (him, say, note, contact) | 2.6 M |
| $F$ (12 regional MLPs + gaze + prosody + articulation) | 2.4 M |
| $E$ (216→1024→1024→1024) | 2.3 M |
| FiLM $\Pi$ (64 → all material constants) | 3.1 M |
| thermal prior, relays, report heads, $\hat f^{\rm note}$ | 1.2 M |
| **core total** | **≈ 46 M** |

**Memory:**

- weights in fp16: about 92 MB;
- runtime state for two bodies (4 layers × (32 768 sliders + 2 048 radii + 1 024 configuration) × 2), in fp32: about 1.1 MB;
- on-device learning state for 2.6 M plastic parameters × 7 fp32 quantities ($\theta^p,\zeta,m,v,F^{\rm life},F^0$, plus per-block $Y$): about 73 MB;
- activations retained for 30 s of truncated BPTT (300 frames × about 0.4 MB): about 120 MB, held only during an update.

The core peaks at **about 0.3 GB**.

**FLOPs per 100 ms frame:**

| item | MFLOP |
|---|---|
| $\Phi$ ×3, her body | 63 |
| $\Gamma$ ×3, her body | 6.3 |
| HRM: 4 layers × (2 Newton evals + 1 commit) × 0.69 | 8.3 |
| tangents + Cholesky: 4 layers × 2 iterations × 0.6 | 4.8 |
| ghost body (same, skin displacement-controlled, + one free step) | ≈ 90 |
| $E$ + 3 refinement steps (forward + backward through $F$) | ≈ 30 |
| $F$, relays, load maps (amortised), report | ≈ 6 |
| **total** | **≈ 0.21 GFLOP per frame ≈ 2.1 GFLOP/s** |

On the M1 Pro GPU (about 5 TFLOPS fp32), running in MLX or Metal, this is under 0.1% of peak. Latency is dominated by kernel launches (about 150 small kernels), so expect **3–6 ms per frame**; a CPU path through Accelerate would take about 10–15 ms. On-device updates run asynchronously after his turns, at about 0.2 TFLOP each (30 s of BPTT), which is about 1–2 s on the GPU at low priority. The nightly anneal takes about 25 minutes.

**Whole live stack**, all approximate:

| component | memory |
|---|---|
| streaming ASR (a Whisper-turbo-class model, fp16) | ≈ 1.6 GB |
| expressive streaming TTS with prosody controls | ≈ 1–1.5 GB |
| neural face renderer | ≈ 1–2 GB |
| face tracker | ≈ 0.05 GB |
| audio SSL encoder (distilled, about 25 M) | ≈ 0.05 GB |
| sentence encoder (about 23 M) | ≈ 0.05 GB |
| core | ≈ 0.3 GB |
| app and buffers | ≈ 1 GB |
| **total** | **≈ 5–6.5 GB** (well under the 12 GB limit) |

**End-to-end latencies:**

- Webcam frame to her face update: tracker 8 ms + core 5 ms + renderer frame, all inside one 100 ms frame.
- Turn onset: relay decision at the frame boundary, then playback of the pre-synthesised first phrase, giving about 100–150 ms from the slip.

---

## 7. What is still open

1. **Spin geometry.** Plastic spin is the main source of cross-dimensional "tinting", but its 2-plane structure is fixed by the shared $Q_h$ per head. Element-specific planes (a learned $Q_{hm}$) would be richer at $O(Md^2)$ cost. Whether the data supports that is unknown.

2. **Element nucleation.** $M$ is fixed. Over years, every element in some head may harden to $r^{\max}$, and that head stops learning in its state. Metals nucleate new dislocations, and a rule for spawning fresh virgin elements (at a slot whose hardening has saturated) would let the material keep a capacity for new set. When to nucleate without it becoming a hand-written rule is open.

3. **Implicit coupling depth.** The outward pass of permanent set lags by one frame, and each layer is solved separately. A fully coupled monolithic Newton solve across layers would be more faithful (simultaneous equilibrium) at about 4× the HRM and tangent cost, which is still small. Its training stability with unrolled differentiation is untested.

4. **Thermal loads and identifiability.** The posterior noise may absorb behaviour that should have been explained by material state, which would leave the material lazy. The KL weight and the bandwidth of $q_\psi$ (1 s of future) are the levers. How to balance them is open.

5. **Claude's side of the body report.** The report carries rich mechanics and no labels. How Claude should be prompted to inhabit it, so that it neither over-interprets every small release nor ignores held energy, and how much of the report to show per turn, is a design question for the layer above.

6. **Hold and masking.** Seamless improvised sessions sometimes instruct concealment, but there is no direct supervision for hold. The structural hold (skin stiffness and viscosity) is untrained beyond that. Whether its effect on her looks natural, and whether held energy should eventually leak (a "breakdown" when $\Psi$ exceeds a fracture criterion), is open. Fracture mechanics, with a Griffith-type energy-release criterion on held energy, is a natural extension but is not included.

7. **The ghost's temperament under one partner.** $\hat z^{\rm him}$ is learned from one person only, so it could absorb her own biases. Nothing anchors it except prediction of him.

8. **His wellbeing versus her needs.** The social need saturates and nothing maximises engagement. But the impact load and the empathic load mean that his distress *stresses her*, and her releases could correlate with his distress over time. That is how empathy should work, but it should be watched in long-term use.

9. **Choosing her temperament.** Picking $z$ among Seamless participants borrows a real stranger's material constants. A synthesised $z$ (for example, a centroid or interpolation) may be preferable. How to choose one well, and whether the operator should be part of that choice, is open.

10. **Seamless coverage of long time scales.** Sessions last minutes, so creep, recovery at the core's time constants, need over hours and fatigue over a day are only weakly constrained by the data. Their constants start from physically motivated priors and are effectively learned on-device. That is in keeping with "learning by living", but it means her slowest dynamics will be shaped mostly by her life with him rather than by the corpus.
