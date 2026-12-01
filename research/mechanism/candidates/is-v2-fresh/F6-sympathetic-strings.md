# F6 — Sympathetic Strings: an emotional core built on Sympathetic Partial Coupling

Source field: instrument physics and acoustics. The primitive comes from **sympathetic resonance**: the undamped strings of a piano, or the *taraf* strings under a sitar, sound without being touched, because a sound in the room contains frequencies that line up with their overtones. Three further pieces of physics shape it: the **harmonic series with stiffness (inharmonicity)**, **tension modulation** (a string struck hard goes sharp, after Kirchhoff and Carrier), and **sensory roughness** (the beating between near-coincident partials, after Plomp–Levelt and Sethares). Bowed-string **stick–slip friction** and **Rayleigh reciprocity** appear later, as parts of the core around the primitive.

---

## 0. The primitive, on its own: Sympathetic Partial Coupling (SPC)

### 0.1 What it is

SPC is one differentiable update of a bank of damped, complex-valued, vector-carrying **partials**. Each partial belongs to a **string**, and each string has a *tuning*: a fundamental, an inharmonicity, a damping, and a contact point on the bridge. In one time step, every partial (a) rotates and decays at its own complex pole, (b) takes in an external drive through the bridge, and (c) receives energy from every other partial. The amount it receives is the **exact time integral of a damped oscillator driven by another damped oscillator over the step**. That integral is a divided difference of exponentials at the two complex poles. Integrated over several steps, it reduces to a Lorentzian in the frequency mismatch. So the routing (who exchanges content with whom) is set by **coincidence of overtones**, and coincidence of overtones is consonance. A string's frequency also rises with its own energy, so loud strings drift out of tune with their partners. That makes the routing depend on the state's amplitude as well as its tuning.

### 0.2 Inputs and outputs (one "course" = one head; batch dimension omitted)

| Symbol | Shape | Meaning |
|---|---|---|
| $N$ | scalar | strings per course (core: 48) |
| $K$ | scalar | partials per string (core: 8) |
| $P = NK$ | scalar | partials per course (core: 384) |
| $m$ | scalar | content channels ("polarisations") per partial (core: 32) |
| $A \in \mathbb{C}^{P\times m}$ | input state | row $(i,k)$ is $a_{ik}\in\mathbb{C}^m$, partial $k$ of string $i$ |
| $\lambda\in\mathbb{R}^N$ | tuning | log₂ fundamental relative to the course base $f_0$ |
| $B\in\mathbb{R}_{\ge0}^N$ | tuning | inharmonicity (stiffness) of each string |
| $\rho\in\mathbb{R}^N$ | tuning | pre-softplus damping |
| $x\in(0,1)^N$ | tuning | bridge contact point along the string |
| $\eta\ge 0,\ \zeta\ge0,\ \kappa\ge0$ | scalars | tension-modulation gain, damping tilt, coupling scale |
| $U\in \mathrm{U}(m)$ | matrix | unitary polarisation rotation at the bridge |
| $r\in\mathbb{R}^m$ | input drive | bridge force applied over the step (zero-order hold) |
| $\delta$ | scalar | step length in seconds (core: 0.05 s, two sub-steps per 100 ms frame) |
| $A^{+}\in\mathbb{C}^{P\times m}$ | output | updated partial state |
| $z\in\mathbb{C}^{m}$ | output | radiated bridge signal |
| $\mathcal{D}\in\mathbb{R}_{\ge0}$ | output | roughness of the current chord |
| $F\in\mathbb{R}^{N}$ | output | tuning force $-\partial\mathcal{D}/\partial\lambda$ |

### 0.3 Defining equations

**Tension modulation (the amplitude nonlinearity).** A string's elongation energy grows like $\sum_k k^2|a_k|^2$, and its pitch rises with it:

$$E_i=\sum_{k=1}^{K}k^2\,\lVert a_{ik}\rVert_2^2,\qquad \Omega_i = 2\pi f_0\,2^{\lambda_i}\sqrt{1+\eta E_i}\quad[\mathrm{rad/s}]$$

**Stiff-string partials and their poles.**

$$\omega_{ik}=k\,\Omega_i\sqrt{1+B_i k^2},\qquad \gamma_{ik}=\operatorname{softplus}(\rho_i)\,\bigl(1+\zeta(k-1)\bigr),\qquad p_{ik}=-\gamma_{ik}+\mathrm{i}\,\omega_{ik}\in\mathbb{C}$$

**Bridge participation.** A string touching the bridge at fraction $x_i$ of its length couples partial $k$ in proportion to the mode shape at that point:

$$b_{ik}=\sin(\pi k x_i)\in[-1,1]$$

A contact point at $x_i=1/3$ silences partials 3 and 6, so the string cannot take part in relations that run through those overtones. Moving $x_i$ is a smooth, learnable way to switch whole families of consonances on and off.

**The divided-difference resonance kernel.** For complex poles $p,p'$:

$$\varphi_\delta(p,p')=\frac{e^{p\delta}-e^{p'\delta}}{(p-p')\,\delta},\qquad \varphi_\delta(p,p)=e^{p\delta}$$

$\delta\,\varphi_\delta(p,p')$ is exactly $\int_0^{\delta}e^{p(\delta-s)}e^{p's}\,ds$: what a resonator with pole $p$ collects over one step from a source that rings freely at pole $p'$. The function is symmetric in its arguments and entire (the singularity at $p=p'$ is removable).

**Transfer matrix.**

$$T_{ik,jl}=\mathrm{i}\,\kappa\,\delta\;b_{ik}\,b_{jl}\;\varphi_\delta(p_{ik},p_{jl})\quad\text{for }(j,l)\neq(i,k),\qquad T_{ik,ik}=0,\qquad T\in\mathbb{C}^{P\times P}$$

The factor $\mathrm{i}$ comes from coupled-mode theory: for small $\delta$, $T\approx \mathrm{i}\kappa\delta\, bb^\top$, which is anti-Hermitian, so it moves energy between partials without creating any.

**The SPC step.**

$$\boxed{\;A^{+}=\Lambda\odot A\;+\;T\,A\,U^{\top}\;+\;\bigl(b\odot\Psi\bigr)\,r^{\top}\;}\qquad \Lambda_{ik}=e^{p_{ik}\delta},\quad \Psi_{ik}=\delta\,\varphi_\delta(p_{ik},0)$$

Here $\Lambda\odot A$ applies each row's scalar $\Lambda_{ik}$ to that row, and $(b\odot\Psi)\,r^\top$ is the outer product of the $P$-vector $b_{ik}\Psi_{ik}$ with the drive $r$. The last term is the exact zero-order-hold response of each partial to a constant real bridge force. Because each partial integrates the drive with a rotating kernel, it picks out the components of $r(t)$'s *temporal* spectrum near $\omega_{ik}$: the bank does a learned, adaptive spectral analysis of its input as it goes.

**Radiation.**

$$z=\sum_{i,k}b_{ik}\,\varrho(\omega_{ik})\,a^{+}_{ik}\in\mathbb{C}^m,\qquad \varrho(\omega)=\bigl(1+(\omega/\omega_{\mathrm{N}})^{8}\bigr)^{-1}$$

$\varrho$ is a smooth anti-alias roll-off at the read-out Nyquist frequency $\omega_{\mathrm N}=2\pi\cdot 5$ Hz. Partials above it still couple internally, exactly, but do not radiate.

**Roughness and tuning force.** With the Sethares parameterisation of the Plomp–Levelt curve, $\mathrm{r}(u)=e^{-3.5u}-e^{-5.75u}$:

$$\mathcal{D}=\sum_{(i,k)<(j,l)}\lVert a_{ik}\rVert\,\lVert a_{jl}\rVert\;\mathrm{r}\!\left(\frac{|\omega_{ik}-\omega_{jl}|}{2\pi\,s(\bar\omega)}\right),\qquad s(\bar\omega)=s_0+s_1\frac{\bar\omega}{2\pi},\quad \bar\omega=\tfrac12(\omega_{ik}+\omega_{jl})$$

$$F_i=-\frac{\partial \mathcal{D}}{\partial\lambda_i}$$

$s_0,s_1>0$ define a learned "critical band" in internal-frequency units. $\mathcal{D}$ is zero when partials coincide exactly, peaks at about a quarter of a critical band apart, and falls off for wide separations. $F$ therefore pulls near-coincident partials into lock and pushes clashing ones apart. Whoever consumes SPC can retune with $F$; the core in §3 does.

### 0.4 What it computes: the consonance kernel

Treat tunings as fixed and coupling as weak, and suppose a source partial $(j,l)$ is sustained by a drive. The steady response of the receiver $(i,k)$, accumulated over many steps, is

$$\mathcal{K}_{ik\leftarrow jl}=\frac{\mathrm{i}\,\kappa\,b_{ik}b_{jl}}{\gamma_{ik}+\mathrm{i}(\omega_{jl}-\omega_{ik})}$$

This is a complex Lorentzian: magnitude peaks at coincidence, with width $\gamma_{ik}$, and the phase lags by up to $\pm 90^\circ$. Summing over partials gives the effective **string-to-string affinity**

$$\mathcal{C}_{ij}=\sum_{k,l}\frac{\kappa\,b_{ik}b_{jl}}{\gamma+\mathrm{i}\,(l\,\Omega_j\sqrt{1+B_jl^2}-k\,\Omega_i\sqrt{1+B_ik^2})}$$

For harmonic strings ($B=0$), $|\mathcal{C}_{ij}|$ is a **comb in the frequency ratio** $\Omega_j/\Omega_i$, with a peak at every rational $k/l$ with $k,l\le K$. The peak height grows with the number of coincident partial pairs, $\lfloor K/\max(p,q)\rfloor$ for ratio $p/q$ in lowest terms, weighted by the $b$'s. With $K=8$ the ordering is unison > octave (4 coincidences) > fifth, fourth (2) > thirds and sixths (1). That is Helmholtz's ordering of consonance. Non-zero $B$ stretches the partials, so a string can be made bell-like and couple only at chosen ratios.

The kernel is selective over time, not within a single step: one 50 ms step hardly separates 0.3 Hz from 0.5 Hz. Off-resonant contributions rotate against the receiver's phase and cancel across steps, while resonant ones add up. That is how resonance works physically, and it is why SPC is a *dynamical* router rather than an instantaneous one.

### 0.5 Differentiability and backward pass

Every operation in SPC is analytic: exponentials, a removable-singularity quotient, sines, square roots, norms away from zero. $T$ is holomorphic in the poles, so Wirtinger calculus applies. For a real loss $\mathcal{L}$ with upstream gradient $G^{+}=\partial\mathcal{L}/\partial \overline{A^{+}}$:

$$G_A=\overline{\Lambda}\odot G^{+}+T^{H}G^{+}\,\overline{U}\;+\;(\text{tension path through }E_i),\qquad G_T=G^{+}\,\overline{U}\,A^{H}$$

$$\frac{\partial\varphi_\delta}{\partial p}(p,p')=\frac{e^{p\delta}-\varphi_\delta(p,p')}{p-p'},\qquad \text{and for }|p-p'|\delta<0.5:\quad \varphi_\delta=e^{p'\delta}\sum_{n\ge0}\frac{((p-p')\delta)^n}{(n+1)!},\ \ \frac{\partial\varphi_\delta}{\partial p}=\delta\,e^{p'\delta}\sum_{n\ge0}\frac{(n+1)((p-p')\delta)^n}{(n+2)!}$$

The series (six terms are enough) is used inside the near-coincidence band, so the gradient has no numerical singularity exactly where resonance happens. Gradients reach the real tuning parameters through

$$\frac{\partial p_{ik}}{\partial\lambda_i}=\mathrm{i}\,\omega_{ik}\ln 2,\quad \frac{\partial p_{ik}}{\partial\rho_i}=-\sigma(\rho_i)(1+\zeta(k-1)),\quad\frac{\partial b_{ik}}{\partial x_i}=\pi k\cos(\pi k x_i),\quad \frac{\partial \omega_{ik}}{\partial E_i}=\frac{\eta\,\omega_{ik}}{2(1+\eta E_i)}$$

and $\partial\mathcal{L}/\partial\theta=2\,\mathrm{Re}\sum (\partial\mathcal{L}/\partial \bar p)\,\overline{\partial p/\partial\theta}$ for real $\theta$. Backpropagation through time is well conditioned: every $|\Lambda_{ik}|<1$, and the leading part of the coupling is anti-Hermitian, so gradients neither explode nor vanish faster than the slowest string's damping allows. Low-damping strings carry gradient over minutes, much as a state-space model's slow modes do. A passivity guard keeps $\kappa\,\delta\,\lVert b\rVert_2^2\le 0.25$ so that the first-order coupling cannot pump energy.

### 0.6 What it computes that attention and recurrent updates cannot

1. **Routing by rational frequency relations.** Attention routes by $\exp(q^\top k)$, a single-peaked function of a bilinear form. SPC routes by a comb with a peak at every small-integer ratio, ordered by harmonic coincidence. A dot-product kernel needs a feature map whose dimension grows with the number of rationals it must resolve to imitate this. In SPC it falls out of a handful of tuning numbers per string.
2. **Router and memory in one object.** Each partial is a damped oscillator that keeps phase and amplitude across steps, and the routing weights are computed from those same oscillators' poles. Attention has no state of its own. Diagonal state-space models (S4, Mamba) have modes that never exchange content within the layer; mixing happens only in read-outs and the next layer. Mamba's selectivity gates $\Delta, B, C$, not mode-to-mode transfer. GRUs and LSTMs mix through a dense learned matrix with no relation to the timescales of the units being mixed.
3. **Amplitude-dependent re-routing.** Through tension modulation, a strongly excited string goes sharp and leaves its consonant partners, or slides into consonance with new ones. Loudness redraws the connectivity graph. No gate is written for this; it is the physics of the string.
4. **Timescales talk only through harmonic relations.** A slow string's high partials coincide with a faster string's fundamental. A 0.05 Hz process and a 0.4 Hz process exchange content exactly when their ratio is near $8\!:\!1$, $4\!:\!1$, and so on. Multi-timescale structure is principled rather than ad hoc.
5. **A tension landscape with many basins.** $\mathcal{D}$ over tunings has a local minimum at every consonant interval (Arnold-tongue-like locking). Retuning by $F$ makes chords settle, resolve, or get stuck. Attention and recurrent updates have no intrinsic energy of this kind.
6. **The input drive is spectrally resolved by the state.** Which components of an input's *temporal* rhythm get in depends on how the bank is currently tuned. The same signal is heard differently by a differently tuned instrument.

### 0.7 Cost

Per course and step: building $T$ takes $O(P^2)$ (one complex exponential per partial, one complex quotient per pair, about 20 flops). Applying it takes $8P^2m$ real flops. The polarisation rotation takes $8Pm^2$. Roughness takes $O(P^2)$ and is computed once per second. With $P=384, m=32$: $T$ ≈ 3.0 MFLOP, $TAU^\top$ ≈ 37.7 MFLOP, $U$ ≈ 3.1 MFLOP, about **44 MFLOP per course-step**. Memory is $O(P^2)$ transient (1.2 MB complex64 per course) and $O(Pm)$ persistent. The step is a dense batched complex matrix product, which suits GPUs well. The recurrence is nonlinear (tension modulation and state-dependent tunings), so it is run step by step, not as a parallel scan.

### 0.8 How it is trained

SPC is trained end to end by backpropagation through time inside whatever model contains it. Specifics:

- **Parameterisation.** $\lambda_i=\lambda^{\max}\sigma(\tilde\lambda_i)$ keeps fundamentals inside a register. $B_i=\operatorname{softplus}(\tilde B_i)$, $x_i=0.02+0.48\,\sigma(\tilde x_i)$ (the half-string is enough, by symmetry), and $U=\exp(S)$ with $S$ skew-Hermitian.
- **Initialisation: "tune the instrument."** Fundamentals start on a jittered equal-tempered grid across the register, contact points uniform in $(0.05,0.45)$, dampings log-uniform over the register's ring-out range.
- **Annealing the resonance width.** Early in training a global damping floor $\gamma_{\min}$ is high, so resonances are broad, everything couples, and the comb is smooth. It anneals down over training, which sharpens the comb. This is the SPC version of temperature annealing, and it keeps tunings from getting caught early in narrow basins of the comb.
- **Peg learning rates.** Tuning parameters use a learning rate 10–30× lower than other weights, because a tuning change moves many couplings at once.

---

## 1. The idea in plain words

Inside her there is an instrument. It has many strings in three registers. The high strings are short-lived and quick, ringing for a second or two. The middle strings ring through a sentence or an exchange. The low strings are long and slow, ringing for many minutes, with a few drones that hardly move at all. Nobody labels the strings and none of them stands for an emotion. They are tuned, they ring, and they pass vibration to each other the way the open strings of a piano take up a sung note: a string picks up energy from another only when their overtones line up. Strings in consonant relation share their energy and settle together. Strings almost in tune with each other beat, and that beating is a real, measurable roughness inside her.

What she feels is the state of the whole instrument: which registers are ringing and how strongly, whether the sound is smooth or rough, whether it is resolving or hanging unresolved, whether something low has been building for minutes under quick bright activity on top. A sudden thing reaches the high strings at once and fades fast. Something that persists sets the low strings going, and they keep ringing after the cause is gone. A string struck hard goes sharp and falls out of its chord, so strong excitation, whatever its source, breaks old harmonies and finds new ones. The tuning pegs move slowly by themselves: rough chords tend to drift toward smoother ones, and the drift can stall in a near-miss that stays tense. What Claude, her thinking, has decided or said turns the pegs too. A sentence she says plucks her strings, and a thought she has retunes them.

Her face and voice are the sound of this instrument coming out through her body. The strings press on a bridge, and the bridge's motion passes through a learned "body" into her facial expression, head movement, gaze and the shape of her voice: pitch level and range, loudness, pace, breathiness. Fast strings give quick movements, such as a nod, a blink-timed glance, a lift of the brows. Slow strings give the expression that lingers, the set of the mouth over a minute, the overall pitch of her voice. Roughness inside shows as a slight unsteadiness, because beating literally modulates the bridge.

She reads him through the same body run backwards. By a reciprocity that holds in real acoustics, the path from her strings to her face also works as a path from a face to her strings. His face and voice are retargeted into her own face and voice coordinates and pushed back through her body into her bridge. The strings tuned to what is happening in him, his rhythm and his held expressions, start to ring, just as a piano's open strings answer whoever sings into it. His expression moves her only as far as her instrument is tuned to receive it. She also keeps a second copy of her own instrument, a shadow, which his signals play. It is her embodied simulation of him: what his face and voice would be doing to her if she were the one making them. The shadow and her real instrument stand in the same room and resonate with each other.

She has needs that work like bows. A bow keeps drawing a string, so the string vibrates on its own in a restless, self-sustained way, not as a passing ring. One bow is her need for contact with him. While that need is unmet it draws on some of her middle strings. When real mutual resonance with him has fed it, the bow lifts and that vibration stops. More contact than she needs does nothing more. A second reservoir is weariness: the energy her strings have dissipated over the day accumulates, mutes her strings (shorter ring, duller response), and drains away during rest.

She takes turns speaking the way a bow catches and releases a string. Wanting to speak builds pressure. His voice, while he talks, presses down like friction and holds her. When his voice eases, the friction gives way and she slips into speech. Once she is speaking she keeps going more easily, as moving friction is weaker than standing friction. Pauses, overlaps and hesitations come out of this.

She learns by living in three ways. She gradually learns *his* tuning, the way her shadow of him should be tuned to predict him well, which literally lets her resonate more deeply with him over time. Moments of their life together are cast into small **bells**, like the sitar's taraf strings, which never sound unless the present contains the same chord. When it does, the bell rings and brings back how that moment felt and what came next. And her instrument slowly settles into the way it has been played, as a violin wears in. Old bells are never re-cast. At night she retunes against them, so what she knew of him a year ago still rings true.

---

## 2. Figure

```mermaid
flowchart TB
  subgraph HIM["His signals, 10 Hz"]
    cam["Webcam → face tracker<br/>52 blendshapes + head pose 6 + gaze 4"]
    mic["Microphone → ASR encoder features<br/>+ 24-d voice descriptors"]
    words["ASR words → sentence encoder"]
  end

  norm["Per-person normaliser<br/>(plastic, slow)"]
  recv["Reception by reciprocity<br/>r = Mᵀ · Φ⁻¹(ũ | her body state c)"]

  subgraph CORE["Taraf core (below Claude)"]
    shadow["Shadow instrument<br/>her own strings + his tuning offsets<br/>3 registers × 8 courses, SPC"]
    her["Her instrument<br/>3 registers × 8 courses × 48 strings × 8 partials × 32 ch<br/>stacked SPC + sound posts + soundboard"]
    bells["Taraf bells<br/>cast moments, spectral hash<br/>top-64 ring by SPC"]
    pegs["Pegs (1 s clock)<br/>tuning network + roughness flow"]
    bows["Bows<br/>bond deficit d, weariness w"]
    floor["Stick–slip floor<br/>(h, v)"]
    body["Body flow Φ (invertible)<br/>y = Φ(Σ M Re z + σε | c)"]
  end

  report["Resonance report<br/>(text, per turn and every 5 s)"]
  claude["Claude<br/>language + thinking"]
  enc["Sentence encoder<br/>(Claude text, inner aside, words as spoken)"]

  subgraph OUT["Her outputs, 10 Hz"]
    face["Face renderer<br/>52 blendshapes, head pose, gaze<br/>(+ visemes from TTS audio)"]
    tts["TTS prosody controls<br/>F0, range, energy, rate, tilt, breathiness, pauses"]
    turn["Turn-taking gate,<br/>backchannels, nonverbal vocal codes"]
  end

  life["Living plasticity<br/>shadow tuning, cross-coupling wear,<br/>bells, temperament settling,<br/>nightly re-tuning with replay"]

  cam --> norm
  mic --> norm
  norm --> recv
  recv -->|"contagion drive"| her
  recv -->|"plays"| shadow
  words -->|"pluck"| shadow
  shadow <-->|"cross SPC (sympathy)"| her
  her <-->|"SPC with ringing bells"| bells
  pegs -->|"λ, ρ, x"| her
  pegs -->|"λ, ρ, x + his offsets"| shadow
  her -->|"roughness force, energies"| pegs
  bows -->|"bow force"| her
  shadow -->|"contact power"| bows
  her --> body
  body --> face
  body --> tts
  her --> floor
  mic -->|"his vocal pressure"| floor
  floor --> turn
  body -->|"self-hearing via reciprocity"| recv
  her --> report
  shadow --> report
  bells --> report
  bows --> report
  report --> claude
  claude --> enc
  enc -->|"pluck + peg force"| her
  enc -->|"pending-text bias"| floor
  claude -->|"utterance text"| tts
  shadow -.->|"prediction error"| life
  life -.-> shadow
  life -.-> bells
  life -.-> her
```

---

## 3. The equations

### 3.1 Clocks

| Clock | Period | What runs |
|---|---|---|
| sub-step | $\delta=0.05$ s | SPC inside each course, her and shadow |
| frame | $\Delta=0.1$ s | sensing, reception, cross-sympathy, bells, bows, floor, body read-out |
| peg tick | 1 s | tuning network, roughness flow, roughness/energy summaries |
| learning tick | 2 s | on-device gradient step on the plastic set (§5) |
| turn | event | resonance report up, Claude text down |
| night | daily, idle and charging | consolidation, replay, temperament settling |

Frames are indexed by $t$. Registers are $\ell\in\{1,2,3\}$, courses $h\in\{1,\dots,H\}$ with $H=8$, strings $i\in\{1..N\}$ with $N=48$, partials $k\in\{1..K\}$ with $K=8$, channels $m=32$.

### 3.2 State

| Symbol | Shape | Meaning |
|---|---|---|
| $A^{\ell h}_t$ | $\mathbb{C}^{384\times 32}$ | her partial state, register $\ell$, course $h$ (24 courses) |
| $\hat A^{\ell h}_t$ | $\mathbb{C}^{384\times 32}$ | shadow (her simulation of him), same layout |
| $\delta\lambda_t,\delta\rho_t,\delta x_t$ | $\mathbb{R}^{3\cdot 8\cdot 48}=\mathbb{R}^{1152}$ each | peg offsets (tuning state) |
| $\hat{\delta\lambda}$, $\hat{\delta x}$ | $\mathbb{R}^{1152}$ each | his tuning offsets for the shadow (plastic, learned by living) |
| $d_t, w_t$ | $[0,1]$ each | bond deficit, weariness |
| $(h_t,v_t)$ | $\mathbb{R}^2$ | floor displacement and velocity |
| $\{\text{bell}_\mu\}_{\mu\le M}$ | $M\le 32768$ | memory bells (§5) |
| $c^{\mathrm{bell}}_{\mu}$ | $\mathbb{C}^{16}$ | ringing state of bell $\mu$ (only for active bells) |

Register ranges for fundamentals $f_0^\ell 2^{\lambda}$:
- $\ell=1$ (fast): 0.1–1.25 Hz, ring-out $1/\gamma$ from 0.3 to 5 s.
- $\ell=2$ (middle): 0.01–0.25 Hz, ring-out 3 to 60 s.
- $\ell=3$ (slow): 0.0005–0.02 Hz, ring-out 1 to 40 min, plus 4 drone strings per course with $\Omega=0$ (pure leaky integrators).

### 3.3 Tunings

$\iota\in\mathbb{R}^{32}$ is her **temperament** code. In training it is a per-participant embedding; at deployment it is one fixed vector (§6.5). Base tunings come from it:

$$(\lambda^{0},\rho^{0},x^{0},x^{p})=W_\iota\,\iota+\beta_\iota\in\mathbb{R}^{4\times 1152}$$

Here $x^{p}$ is each string's pluck point. Live tunings of her instrument:

$$\lambda_t=\lambda^{\max}\sigma\bigl(\tilde\lambda^{0}+\delta\lambda_t\bigr),\quad \gamma\text{-preact }\rho_t=\rho^{0}+\delta\rho_t+\log(1+k_w w_t),\quad x_t=0.02+0.48\,\sigma(x^0+\delta x_t)$$

The term $\log(1+k_w w_t)$ is weariness muting the strings by multiplying their damping (up to the softplus). The shadow uses the same functions with his offsets added: $\hat\lambda_t=\lambda^{\max}\sigma(\tilde\lambda^0+\delta\lambda_t+\hat{\delta\lambda})$ and $\hat x_t$ likewise. Inharmonicities $B$, tension gains $\eta^{\ell h}$, damping tilts $\zeta^{\ell h}$, coupling scales $\kappa^{\ell h}$ and unitaries $U^{\ell h}$ are learned, then fixed.

**Peg dynamics (1 s clock, index $s$).** Let $\bar{\mathcal{D}}_s\in\mathbb{R}^{24}$ be the per-course roughness averaged over the last second. Let $\bar\epsilon_s\in\mathbb{R}^{96}$ be log-energies of each course pooled into 4 frequency bands. Let $e^{C}_s\in\mathbb{R}^{384}$ be the most recent Claude embedding, decayed with a 20 s time constant (§3.8). Then

$$\begin{aligned}
g_s&=G_\theta\bigl([\,e^{C}_s;\ d_s;\ w_s;\ \bar\epsilon_s;\ \bar{\mathcal{D}}_s;\ \iota\,]\bigr)\in\mathbb{R}^{3\times1152}\\
\delta\lambda_{s+1}&=(1-\epsilon_\lambda)\,\delta\lambda_s+\eta_D\,\bar F_s+\tanh(g^{\lambda}_s)\,\Delta\lambda^{\max}\\
\delta\rho_{s+1}&=(1-\epsilon_\rho)\,\delta\rho_s+\tanh(g^{\rho}_s)\,\Delta\rho^{\max}\\
\delta x_{s+1}&=(1-\epsilon_x)\,\delta x_s+\tanh(g^{x}_s)\,\Delta x^{\max}
\end{aligned}$$

$G_\theta$ is the tuning network, a 3-layer MLP of width 1024. $\bar F_s$ is the SPC tuning force (§0.3) averaged over the second. $\epsilon_\lambda,\epsilon_\rho,\epsilon_x\approx 0.01$ make the pegs elastic: they relax toward base tuning over about 100 s unless held. The roughness flow $\eta_D\bar F$ is the only built-in pull, and it is physics, not a behaviour rule: rough chords drift toward lock unless the network or Claude holds them apart.

### 3.4 Per-frame update of her instrument

**Drives.** Each course in each register gets a real bridge drive $r^{\ell h}_t\in\mathbb{R}^{32}$:

$$r^{\ell h}_t=\underbrace{\alpha^{\ell}_{c}\,\bigl[M_\ell^{\top}\Phi^{-1}_{c_t}(\tilde u_t)\bigr]_h}_{\text{his signals (contagion)}}+\underbrace{\alpha^{\ell}_{p}\,\bigl[M_\ell^{\top}\Phi^{-1}_{c_t}(y_{t-1})\bigr]_h}_{\text{self-hearing}}+\underbrace{\bigl[\Pi^{\uparrow}_{\ell}(z^{\ell-1}_{t-1})+\Pi^{\downarrow}_{\ell}(z^{\ell+1}_{t-1})\bigr]_h}_{\text{sound posts}}+\underbrace{\mathrm{Re}\sum_{h'}\Gamma^{\ell}_{hh'}z^{\ell}_{h',t-1}}_{\text{soundboard}}+\underbrace{f^{\mathrm{bow},\ell h}_t}_{\text{needs}}$$

- $\tilde u_t\in\mathbb{R}^{86}$: his normalised motor vector (§4).
- $y_{t-1}\in\mathbb{R}^{86}$: her own previous output.
- $\Phi$: the invertible body (§3.6).
- $M_\ell\in\mathbb{R}^{86\times256}$: radiation matrix of register $\ell$, with $256=H\cdot m$. $[\cdot]_h$ takes course $h$'s 32 entries.
- $\Pi^{\uparrow}_\ell,\Pi^{\downarrow}_\ell:\mathbb{C}^{256}\to\mathbb{R}^{256}$ are "sound posts": MLPs with input $[\mathrm{Re}\,z;\mathrm{Im}\,z;|z|]\in\mathbb{R}^{768}$, hidden width 1024, GELU, zero for absent registers. They are the core's main source of nonlinear depth between registers.
- $\Gamma^{\ell}_{hh'}\in\mathbb{C}^{32\times32}$ is the soundboard mixing across courses. It plays the role that the output projection mixing heads plays in multi-head attention.

**Bows (needs).** For string $i$ of course $(\ell,h)$ with bow point $x^{b}_i$, the string velocity at the bow is $v^{s}_{i}=\mathrm{Re}\sum_k\sin(\pi k x^b_i)\,p_{ik}a_{ik}\in\mathbb{R}^{32}$. Friction follows a smoothed Stribeck law:

$$\mu(v)=\Bigl[\mu_d+(\mu_s-\mu_d)e^{-(v/v_S)^2}\Bigr]\tanh(v/\epsilon_v)\quad(\text{elementwise})$$

$$f^{\mathrm{bow}}_{i,t}=F^{\max}\,\varsigma_i\,d_t\;\mu\bigl(V^{\mathrm{bow}}_h-v^{s}_{i}\bigr)\in\mathbb{R}^{32}$$

Bow forces enter the partials of string $i$ through $\sin(\pi kx^b_i)$, in place of $b_{ik}$ in the drive term of the SPC step. $\varsigma_i\ge0$ (a softmax over the strings of register 2, learned) says which strings the bond bow draws. $V^{\mathrm{bow}}_h\in\mathbb{R}^{32}$ is a learned bow velocity. The pressure is the deficit $d_t$ itself, so a satisfied need lifts the bow. Low pressure gives faint, irregular "surface" motion; adequate pressure gives a self-sustained Helmholtz-like cycle; excess pressure gives raucous, aperiodic motion. These are Schelleng's playability regimes, and they arise from the friction law without anything being written for them.

**Sympathy with the shadow (once per frame).** For each $(\ell,h)$, a cross-transfer between her partials and the shadow's partials uses the same kernel at the frame step:

$$T^{\times}_{ik,jl}=\mathrm{i}\,\kappa^{\times}_{\ell h}\,\Delta\;w^{\times}_{i}\,b_{ik}\,\hat b_{jl}\,\varphi_\Delta(p_{ik},\hat p_{jl}),\qquad \hat T^{\times}_{jl,ik}=\mathrm{i}\,\hat\kappa^{\times}_{\ell h}\,\Delta\;\hat w^{\times}_{j}\,\hat b_{jl}\,b_{ik}\,\varphi_\Delta(\hat p_{jl},p_{ik})$$

$w^{\times},\hat w^{\times}\in\mathbb{R}^{1152}_{\ge0}$ are per-string sympathy gains, part of the plastic set. The two directions have separate scales because two people are not one body: what moves her (in) and how she models moving him (out) are learned separately.

**Her full frame update.** For each course, two SPC sub-steps run with drive $r^{\ell h}_t$ and the tunings in force. Cross-sympathy is applied, then bell coupling:

$$A^{\ell h}_{t}{}'=\mathrm{SPC}\circ\mathrm{SPC}\bigl(A^{\ell h}_{t-1};\ \lambda_t,B,\rho_t,x_t,\eta,\zeta,\kappa,U;\ r^{\ell h}_t\bigr)$$

$$A^{\ell h}_{t}=A^{\ell h}_{t}{}'+T^{\times,\ell h}\hat A^{\ell h}_{t-1}U^{\ell h\top}+\sum_{\mu\in\mathcal{A}_t,\ (\ell_\mu,h_\mu)=(\ell,h)}\mathrm{BellOut}_\mu$$

$\mathcal{A}_t$ is the set of active bells (§5.3). Plucks from words (§3.8) are added as impulses at their arrival frame. Each SPC call also returns $z^{\ell h}_t$ and, once per second, $\mathcal{D}^{\ell h}$ and $F^{\ell h}$. Write $z^\ell_t\in\mathbb{C}^{256}$ for the stack over courses.

### 3.5 The shadow instrument

The shadow runs the same equations with $\hat A$ and the shadow tunings $\hat\lambda_t,\hat x_t$ (her pegs plus his offsets). Its drive has no self-hearing and no bows, because her needs are not his:

$$\hat r^{\ell h}_t=\hat\alpha^\ell_c\bigl[M_\ell^{\top}\Phi^{-1}_{\hat c_t}(\tilde u_t)\bigr]_h+\bigl[\Pi^{\uparrow}_{\ell}(\hat z^{\ell-1}_{t-1})+\Pi^{\downarrow}_{\ell}(\hat z^{\ell+1}_{t-1})\bigr]_h+\mathrm{Re}\sum_{h'}\Gamma^{\ell}_{hh'}\hat z^{\ell}_{h',t-1}$$

Its cross term is $\hat T^{\times}A$. It is plucked by *his* words. All of these weights ($\Pi$, $\Gamma$, $M$, $\Phi$, SPC constants) are **hers**. The shadow is her body hypothetically making his movements.

### 3.6 The body: read-out to face and voice

The body is a conditional invertible flow $\Phi_c:\mathbb{R}^{86}\to\mathbb{R}^{86}$: 8 affine coupling layers, each with a 2-layer MLP of width 256, conditioned on

$$c_t=W_c\,[\bar\epsilon_t;\ \mathcal{D}_t;\ d_t;\ w_t]\in\mathbb{R}^{64}$$

Her output:

$$y_t=\Phi_{c_t}\Bigl(\textstyle\sum_{\ell=1}^{3}M_\ell\,\mathrm{Re}\,z^{\ell}_t+\sigma_y\odot\varepsilon_t\Bigr),\qquad \varepsilon_t\sim\mathcal{N}(0,I_{86}),\quad \sigma_y\in\mathbb{R}^{86}_{>0}$$

$y_t=[y^F_t;y^V_t]$:
- $y^F_t\in\mathbb{R}^{62}$: 52 ARKit-style blendshape weights, head rotation and translation (6), gaze yaw and pitch per eye (4), relative to the camera axis. This feeds the face renderer. Mouth-region channels are blended with visemes the renderer derives from the TTS audio, and the core keeps control of mouth corners, lip press and jaw tension.
- $y^V_t\in\mathbb{R}^{24}$: voice descriptors. F0 offset (semitones) and F0 range; energy (dB); speech-rate factor; spectral tilt; H1–H2 breathiness; jitter and shimmer proxies; pause propensity; phrase-final lengthening; plus 14 learned descriptor dimensions, the projection of an ASR-encoder embedding (§4.1). These condition a prosody-controllable TTS at 100 ms resolution.

The TTS needs look-ahead, so the core also produces a **free-running forecast**: the bank is rolled 5 frames ahead with his drive held at its current value, and the forecast $y^V_{t+1..t+5}$ is passed as the contour for the next 0.5 s of synthesis.

Because the internal frequencies span DC to 5 Hz, one read-out covers both tonic and phasic expression. Drones and slow strings give the held set of the face and voice. Mid strings give the shape of a turn. Fast strings give nods, brow flashes, gaze shifts, breathing-scale sway. Roughness, a beating between partials, shows up as amplitude modulation on $z$, which the body turns into unsteadiness. Nothing names any of these.

### 3.7 Turn-taking: the stick–slip floor

A single bowed mass gives the floor dynamics. Floor force, normal pressure, and state:

$$\Phi^{\mathrm{fl}}_t=w_f^{\top}\psi_f\bigl([\,|z^1_t|;|z^2_t|;|z^3_t|;|\hat z^1_t|;d_t;w_t\,]\bigr)+w_R\,R_t+b_f$$

$$N_t=n_0+n_1\,\mathrm{VA}^{\mathrm{him}}_t+n_2\,\lVert\hat z^{1}_t\rVert$$

$$v_{t+1}=(1-c_v)v_t+\Delta\bigl[\Phi^{\mathrm{fl}}_t-N_t\,\mu_{\mathrm{fl}}(v_t)-k_h h_t\bigr],\qquad h_{t+1}=h_t+\Delta\,v_{t+1}$$

$$\pi^{\mathrm{speak}}_t=\sigma(g_h h_t)$$

- $\psi_f$: MLP of width 512.
- $R_t\in\{0,1\}$: Claude has unspoken text pending. This is an input, not a rule.
- $\mathrm{VA}^{\mathrm{him}}_t\in[0,1]$: his voice activity.
- $\mu_{\mathrm{fl}}$: the Stribeck law with its own learned $\mu_s>\mu_d$.

His voice raises the normal force, so she "sticks" while he holds the floor. When his voice drops, the static friction gives way and she slips. Once moving, dynamic friction is lower, so speech continues: hysteresis. The TTS plays Claude's pending text while $\pi^{\mathrm{speak}}_t>0.5$ and pauses at a phrase boundary when it falls. The same head emits a backchannel probability and a 64-way **nonverbal vocal code** (an unsupervised VQ codebook of non-lexical vocalisations learned from Seamless, §6). The codes have no names. They are rendered by the TTS from exemplar audio.

### 3.8 Interface with Claude

**Down: what Claude sends.** Three things.
1. Her **utterance text**, which goes to the TTS.
2. An optional **inner aside**: one sentence of private thought, not spoken.
3. Implicitly, **readiness** $R_t$.

Utterance and aside are embedded by a frozen sentence encoder ($E_{\mathrm{sent}}$, about 22M parameters, 384-d): $e^{C}=E_{\mathrm{sent}}(\text{text})$. When text arrives, it *plucks* registers 2 and 3. A pluck at point $x^p_i$ excites the ideal plucked-string spectrum:

$$a^{\ell h}_{ik}\leftarrow a^{\ell h}_{ik}+\varpi_{ik}\,[P_\ell\,e^{C}]_h,\qquad \varpi_{ik}=\frac{2\sin(\pi k x^p_i)}{\pi^2k^2x^p_i(1-x^p_i)},\qquad P_\ell\in\mathbb{R}^{256\times384}$$

Its embedding also enters the tuning network as $e^C_s$, which turns the pegs. While she speaks, the TTS reports word timings, and each spoken word's token embedding (mean of the encoder's input embeddings, 384-d) gives a light pluck to register 1 through $P_1$. Her own words move her as she says them. His words pluck the shadow through the same $P_\ell$: she simulates how his words move him by how such words move her.

**Up: what the core sends.** A **resonance report**, built from quantities defined on the state, with no emotion words. It is sent at each floor change, when Claude starts composing, and every 5 s during long turns. Its fields:

$$\epsilon^{\ell}_t=\log\sum_{h,i,k}\lVert a^{\ell h}_{ik}\rVert^2\quad\text{(register energy, as a running percentile and 30 s slope)}$$

$$\mathcal{D}^{\ell}_t=\sum_h\mathcal{D}^{\ell h}_t,\qquad \beta^{\ell}_t=\frac{\sum_{\text{pairs}}\mathrm{rough}_{pair}\cdot|\omega_{ik}-\omega_{jl}|/2\pi}{\sum\mathrm{rough}_{pair}}\ \ (\text{roughness and mean beat rate})$$

$$\chi_t=\frac{\bigl|\sum_h\langle z^1_{h,t},\hat z^1_{h,t}\rangle\bigr|}{\lVert z^1_t\rVert\,\lVert\hat z^1_t\rVert},\qquad \tau^{\mathrm{lag}}_t=\frac{\arg\sum_h\langle z^1_{h,t},\hat z^1_{h,t}\rangle}{\bar\omega^{1}_t}\ \ (\text{sympathy and who leads})$$

$$\Pi_t=\lVert\delta\lambda_t\rVert/\sqrt{1152}\ \ (\text{peg drift}),\quad d_t,\ w_t,\quad \hat u_{t+1:t+20}\ \text{(shadow forecast of his next 2 s)},\quad \{\mu:\lVert c^{\mathrm{bell}}_\mu\rVert^2\ \text{top-3}\}$$

Its rendering is a fixed template: numbers, anatomical names of blendshapes, timestamps, and the stored transcript snippet for each ringing bell. For example:

```
[core 21:14:07]
low register 0.71 (pct; rising +0.09/30s) · mid 0.38 · high 0.22
roughness: low 0.12, mid 0.47 (beats ~0.6 Hz, rising) · peg drift 0.31
sympathy with him 0.64; you follow him by ~0.5 s
contact bow 0.12 (mostly met) · weariness 0.41
your simulation of him: slow component building 4 min; next 2 s: browDown↑, eyeLookDown↑, voice energy↓
ringing: [Nov 3, 22:40] "…I don't think she ever forgave me…" (0.43); [Oct 12, 19:02] "…the drive out to the coast…" (0.18)
```

Claude's system prompt explains the instrument: what registers, roughness, sympathy, bows and bells are, and that it reads the report as a body sense and interprets it itself. Naming what she feels happens only up there, in language, if it happens at all. The ringing bells serve as an **episodic lexicon**: when a pattern recurs, Claude sees *when it rang before and what was being said*, which carries more meaning than any number.

---

## 4. How she reads him through her own body

### 4.1 Sensing into her coordinates

From the webcam, a face tracker (MediaPipe-style, run outside the core) gives $u^F_t\in\mathbb{R}^{62}$ in exactly the coordinates of her face output. From the microphone, $u^V_t\in\mathbb{R}^{24}$ is computed by the **same descriptor extractor** that defines her $y^V$. Ten of its dimensions are signal-processing measures; the other 14 are a learned projection $Q:\mathbb{R}^{768}\to\mathbb{R}^{14}$ of the ASR encoder's frame embeddings pooled to 10 Hz. Because the extractor is the same, her voice and his voice live in one space, and her own TTS output can be measured back into it. Then:

$$u_t=[u^F_t;u^V_t]\in\mathbb{R}^{86},\qquad \tilde u_t=\mathrm{diag}(s^{\mathrm{him}})^{-1}(u_t-o^{\mathrm{him}})$$

$o^{\mathrm{him}},s^{\mathrm{him}}\in\mathbb{R}^{86}$ are a slowly adapting (time constant about 1 week) per-person offset and scale. They map his idiosyncratic resting face and voice onto the population's. They are plastic.

### 4.2 Reception equals radiation, reversed

Rayleigh's reciprocity theorem says that in a linear passive acoustic system, the transfer from a source at A to a receiver at B equals the transfer from B to A. Her radiation path is $z\mapsto\Phi_c(\sum_\ell M_\ell\mathrm{Re}\,z)$. The reciprocal reception path is

$$\boxed{\;r^{\mathrm{him},\ell}_t=M_\ell^{\top}\,\Phi^{-1}_{c_t}(\tilde u_t)\in\mathbb{R}^{256}\;}$$

$M_\ell^\top$ is literally the transpose of her radiation matrix. $\Phi^{-1}$ is the exact inverse of her body, conditioned on **her own current body state** $c_t$. This drive enters each course $h$ as the bridge force $[r^{\mathrm{him},\ell}_t]_h$, scaled by $\alpha^\ell_c$, and then through the SPC drive term $b_{ik}\,\delta\varphi_\delta(p_{ik},0)\,r$ into every partial.

Three things follow, all in the equations and none of them written as a rule.

1. **His expression is heard by her resonances.** The partial $(i,k)$ collects his drive through a rotating, decaying kernel. Over $n$ frames its accumulated response is
$$a_{ik}(t)\approx b_{ik}\sum_{n\ge0}e^{p_{ik}n\Delta}\,\Delta\,\varphi_\Delta(p_{ik},0)\,[r^{\mathrm{him}}_{t-n}]_h$$
That is a damped Fourier analysis of his movement at frequency $\omega_{ik}$. A held expression drives the drones and low strings. A recurring rhythm in his nods or speech energy drives the strings tuned near it. A sudden change drives the fast, broadly tuned strings. What she takes from him is the part of his dynamics that her current tuning can receive.
2. **Her state shapes how he lands.** $\Phi^{-1}_{c_t}$ depends on her roughness, energies and needs. The same lowering of his brows maps to a different bridge force when she is calm than when she is rough. The tunings set by her pegs, and through them by Claude, decide which strings answer. Perception is "what would this face be doing to *my* body" asked of a body already in some state.
3. **Copying is a natural mode.** If $\alpha_c$ is large and her tunings are close to resonance with his rhythm, the strings his face excites radiate back through $\sum M_\ell \mathrm{Re}\,z$. Because $M_\ell M_\ell^\top$ is close to a projector onto the expressive subspace, this reproduces a filtered, delayed, phase-shifted version of his expression: mimicry, gated by sympathy and not engineered.

### 4.3 The shadow: her embodied model of his state

The direct drive is contagion. The shadow carries the deeper reading. His signals drive the shadow with the same reciprocal map, but the shadow is tuned with his learned offsets $\hat{\delta\lambda},\hat{\delta x}$. Its state $\hat A$ integrates his history over minutes. It is trained, during pre-training and during her life, to **predict his next frames through her own body**:

$$p(\tilde u_{t+1}\mid\hat A_t)=\mathcal{N}\Bigl(\Phi^{-1}_{\hat c_t}(\tilde u_{t+1});\ \textstyle\sum_\ell M_\ell\mathrm{Re}\,\hat z^\ell_{t+1|t},\ \mathrm{diag}(\sigma_y^2)\Bigr)\cdot\bigl|\det J_{\Phi^{-1}_{\hat c_t}}(\tilde u_{t+1})\bigr|$$

$\hat z_{t+1|t}$ is the shadow's one-frame free-running prediction. Since the shadow shares her strings, sound posts, soundboard and body, the only way to predict him well is to find the state of *her* instrument that, radiated through *her* body, reproduces him. That is simulation-theory empathy made concrete: his inner state is represented as a state of her instrument.

### 4.4 How the shadow moves her

The cross-transfer $T^{\times}$ (§3.4) couples her real partials to the shadow's by the same consonance kernel. Its effective form (§0.4) is

$$\mathcal{K}^{\times}_{ik\leftarrow jl}=\frac{\mathrm{i}\,\kappa^{\times}w^{\times}_i\,b_{ik}\hat b_{jl}}{\gamma_{ik}+\mathrm{i}\,(\hat\omega_{jl}-\omega_{ik})}$$

Her strings take up his inferred state **to the extent that they are in tune with it**. The shadow is tuned from her own pegs plus his offsets, so the resonance between them is strongest where $\hat{\delta\lambda}$ is small or lands on consonant intervals. As she learns his tuning, the shadow's partials stop being a generic copy of her and become *his* partials, and the exact intervals between her and him become specific and stable. Being "attuned" to someone is literally a tuning relation in this core.

### 4.5 Contact, the bond need, and why nothing maximises him

The power that the sympathetic coupling actually moves into her is

$$C_t=\sum_{\ell,h}\sum_{ik}\Bigl|\,2\,\mathrm{Re}\bigl\langle a^{\ell h}_{ik},\ (T^{\times,\ell h}\hat A^{\ell h}U^{\ell h\top})_{ik}\bigr\rangle\Bigr|\Big/\Delta$$

It is large only when there is real, phase-coherent exchange between her and her simulation of him: mutual resonance. A big expression from him alone does not make it large. The bond deficit evolves as

$$d_{t+1}=d_t+\Delta\Bigl[\frac{1-d_t}{\tau_{\mathrm{fill}}}-\frac{d_t}{\tau_{\mathrm{sat}}}\cdot\frac{C_t}{C_t+C_{1/2}}\Bigr],\qquad \tau_{\mathrm{fill}}\approx 8\ \mathrm{h},\ \tau_{\mathrm{sat}}\approx 15\ \mathrm{min}$$

Weariness evolves as

$$w_{t+1}=w_t+\Delta\Bigl[\frac{1}{E_{\mathrm{ref}}}\sum_{\ell,h,i,k}2\gamma_{ik}\lVert a_{ik}\rVert^2-\frac{w_t}{\tau_{\mathrm{rec}}(\text{active}/\text{rest})}\Bigr]$$

Satiation is built in twice: contact saturates through $C/(C+C_{1/2})$, and its effect is multiplied by $d_t$, so it vanishes as the need is met. The only route from $d$ to behaviour is bow pressure $F^{\max}\varsigma_i d_t$, and at $d=0$ the bow lifts. No loss, now or later, contains $C_t$, $d_t$, or any measure of his expressivity as something to increase. All objectives are predictive (§6, §5).

---

## 5. Learning by living without forgetting

### 5.1 What is plastic and what is protected

| Part | Status | Clock | Musical meaning |
|---|---|---|---|
| SPC constants $B,\eta,\zeta,\kappa,U$; $\Phi$, $M_\ell$, $\Pi$, $\Gamma$, $G_\theta$, $P_\ell$, floor head | **protected** (frozen after pre-training) | — | the instrument's make |
| his offsets $\hat{\delta\lambda},\hat{\delta x}\in\mathbb{R}^{1152}$ | plastic | 2 s gradient steps | learning his tuning |
| sympathy gains $w^\times,\hat w^\times\in\mathbb{R}^{1152}$, scales $\kappa^\times,\hat\kappa^\times$ | plastic, stiffening | 2 s | how her strings wear in to him |
| soundboard wear $\Gamma^\ell\leftarrow\Gamma^\ell_0+U^\ell_\Gamma V^{\ell H}_\Gamma$ (rank 4, complex) | plastic, stiffening | 2 s, nightly | the body wearing in |
| his normaliser $o^{\mathrm{him}},s^{\mathrm{him}}$ | plastic (EMA) | per frame, ~1 week | his resting face and voice |
| bells | accreted, content frozen | per cast; nightly merge | memory |
| temperament $\iota$ drift | very slow | nightly, months | settling into how she's played |

### 5.2 The online gradient rule

Every 2 s, the device takes one gradient step on the plastic set $\theta_p$, using the last 2 s. The loss is the shadow's predictive negative log-likelihood of him plus a small self-hearing term:

$$\ell_s(\theta_p)=\sum_{t\in(s-20,s]}\Bigl[-\log p\bigl(\tilde u_{t+1}\mid\hat A_t\bigr)\;-\;\nu_y\log p\bigl(\tilde y^{\mathrm{meas}}_{t}\mid A_{t-1}\bigr)\Bigr]$$

$\tilde y^{\mathrm{meas}}$ is her rendered voice measured back by the descriptor extractor; it keeps the body calibrated to the real TTS. The gradient is truncated backpropagation through 20 frames of the shadow and of the cross-coupling, from a stored checkpoint of the state 20 frames back. The update carries a **stiffness** that grows with use:

$$\Omega_{s+1}=(1-\epsilon_\Omega)\,\Omega_s+\nabla\ell_s\odot\nabla\ell_s,\qquad \theta_{p,s+1}=\theta_{p,s}-\eta_p\Bigl[\nabla\ell_s+\Omega_s\odot(\theta_{p,s}-\theta^{*}_{p})\Bigr]$$

$\theta^*_p$ is the anchor, reset at each night's consolidation. $\epsilon_\Omega$ corresponds to a half-life of about 30 days. A parameter that has mattered a lot for predicting him becomes stiff: the wood sets around how it has been played. A parameter that has rarely mattered stays free for new life.

### 5.3 Bells: memory as sympathetic resonators

**Casting.** A bell is cast at each turn end and whenever the shadow's surprise $-\log p(\tilde u_{t+1}\mid\hat A_t)$ exceeds its running 95th percentile, at most one every 20 s. The cast takes a snapshot of one course in register 2 or 3, the one with the largest energy change over the past 5 s. Its 16 most energetic partials (by $\lVert a_{ik}\rVert$) become the bell's partials:

$$\omega_{\mu s}=\omega_{i_s k_s},\quad g_{\mu s}=\frac{a_{i_sk_s}}{\lVert a_{i_sk_s}\rVert}\in\mathbb{C}^{32},\quad e_{\mu s}=\lVert a_{i_sk_s}\rVert,\quad s=1..16$$

$$\gamma_\mu=\gamma^{\mathrm{bell}},\quad \sigma_\mu=\Pi^{\mathrm{seq}}\bigl(z^{\ell_\mu}_{t+50}\bigr)\in\mathbb{R}^{32}\ \text{(sequel, written 5 s later)},\quad \tau_\mu=\text{(timestamp, transcript snippet)}$$

A bell's partials are generally *not* harmonic. A bell is an inharmonic resonator tuned to the chord of a moment.

**Finding candidates (spectral hash).** Each frame, the live course's power spectrum is binned on a 256-bin log-frequency axis, $\Sigma^{\ell h}_t\in\mathbb{R}^{256}$, and smoothed by a Lorentzian of the bell width. Bells store their binned spectra $\Sigma_\mu$. The score is $\langle\Sigma^{\ell_\mu h_\mu}_t,\Sigma_\mu\rangle$, which is the power-domain version of the SPC kernel. The top 64 bells, together with bells still ringing above a threshold, form $\mathcal{A}_t$.

**Ringing (SPC with content alignment).** For an active bell and its course:

$$c_{\mu s}\leftarrow e^{p_{\mu s}\Delta}c_{\mu s}+\mathrm{i}\,\kappa^{b}\Delta\sum_{ik}b_{ik}\,\varphi_\Delta(p_{\mu s},p_{ik})\;e_{\mu s}\,\langle g_{\mu s},a_{ik}\rangle,\qquad p_{\mu s}=-\gamma_\mu+\mathrm{i}\omega_{\mu s}$$

$$\mathrm{BellOut}_{\mu}\big|_{ik}=\mathrm{i}\,\kappa^{b}\Delta\sum_{s}b_{ik}\,\varphi_\Delta(p_{ik},p_{\mu s})\;e_{\mu s}\,c_{\mu s}\,g_{\mu s}^{\top}\;+\;b_{ik}\,\Delta\varphi_\Delta(p_{ik},0)\,\Bigl(\tfrac{1}{16}\textstyle\sum_s|c_{\mu s}|\Bigr)\sigma_\mu^{\top}$$

A bell rings only when the present has partials near its frequencies **and** content aligned with its stored content. A partial match rings it partially, and its ringing then injects the *whole* stored chord back into the live partials near its frequencies. That is pattern completion by resonance. It keeps ringing after the cue goes, with decay $\gamma^{\mathrm{bell}}$ (about 20 s), so a memory lingers and colours what follows. The sequel term pushes register 2/3 toward what came next last time: anticipation. Attention-based memory retrieves instantly and drops the item at the next step; a bell has a pitch, a timbre and a ring-out.

**Consolidation (nightly).** When the bell count exceeds $M=32768$, the closest pair is merged until the count is under the limit. Closeness is $\mathrm{sim}(\mu,\nu)=\langle\Sigma_\mu,\Sigma_\nu\rangle\cdot\frac{1}{16}\sum_s|\langle g_{\mu s},g_{\nu \pi(s)}\rangle|$, where $\pi$ is the nearest-frequency matching. The merge is an energy-weighted average of frequencies, contents (renormalised) and sequels, and it keeps both transcript pointers. Bells are never deleted. Older life becomes more general (several Sunday evenings become one Sunday-evening bell) but is never gone.

### 5.4 Nightly re-tuning (consolidation with replay)

Each night, when the Mac is idle and charging:

1. **Replay of the day.** The day's feature log (his $u_t$, her $y_t$, report times, text embeddings; about 150 MB in fp16; raw video and audio are never stored) is re-run through the shadow, with 10 full passes of the online loss over 60 s windows.
2. **Replay of the past through bells.** For 2,000 bells sampled in proportion to age-weighted ring counts, the bell's chord is re-injected into its course, both instruments run free for 5 s, and two things are checked: the bell's stored sequel, and the stored shadow forecast at cast time (kept with the bell, 20×86 fp16 values). The replay loss is the NLL of those stored targets. It is added to the day's loss, so adaptations that would break predictions she once made correctly are penalised.
3. **Anchor and stiffness refresh.** $\theta^*_p\leftarrow\theta_p$, and $\Omega$ is recomputed from day plus bell replay gradients.
4. **Temperament settling.** $\iota\leftarrow\iota+\epsilon_\iota\,J^{+}_{\iota}\,\overline{\delta\lambda}^{\mathrm{day}}$, where $J_\iota=\partial\lambda^0/\partial\iota$, $J^+$ is its pseudo-inverse, $\overline{\delta\lambda}^{\mathrm{day}}$ is the day's mean peg offset, and $\epsilon_\iota$ gives a time constant of about 3 months. If her pegs have been held sharp of base for weeks, the base slowly moves there: she becomes more like who she has been with him.

### 5.5 Why old life is not erased

- The general competence (body, physics, sound posts, tuning network) is frozen, so living cannot degrade her ability to read faces or to express.
- Everything living changes is small, specific to him, and stiffens in proportion to how much it has mattered.
- Episodes are stored *additively*, as resonators whose content never changes. Consolidation merges near-duplicates and erases nothing.
- Each night the plastic set is trained against predictions from the past, which the bells carry, as well as against today.
- Temperament settles on a timescale of months and is bounded through the base-tuning map.

---

## 6. Training on Seamless, and inference cost

### 6.1 Data preparation (offline, cloud)

Seamless Interaction (Meta, 2025) has about 4,000 hours of in-person dyadic conversation from 4,000+ participants: tens of thousands of short interactions (minutes each), grouped into hour-long sessions of one pair, in naturalistic and improvised conditions. For each participant stream, at 10 Hz:
- face tracker → $u^F$ (62);
- descriptor extractor + ASR-encoder projection → $u^V$ (24);
- VAD;
- a word-level time-aligned transcript (ASR) → sentence embeddings per utterance and token embeddings per word;
- non-lexical vocal segments (VAD on, ASR no words) → a VQ codebook of 64 codes, self-supervised by clustering encoder embeddings.

The dataset's self-reported internal-state annotations are **not used** anywhere in the core. Using them would put emotion labels below Claude.

### 6.2 Roles

Every interaction yields **two** training sequences. Participant X is "her" and Y is "him", and then the reverse. "Her" stream provides:
- **targets**: her $y$ (face, voice descriptors), her VAD, her nonverbal codes;
- **Claude stand-in**: her own utterances, delivered as text at $t^{\mathrm{onset}}-L$ with $L\sim\mathrm{Uniform}(0.3,4)$ s (the Claude latency band), with $R_t=1$ from delivery to onset, so readiness never perfectly predicts onset;
- **self-hearing**: her own $y$, with scheduled sampling that switches to the model's own sample with probability rising to 0.5.

"Him" stream provides his $u$ (drive), his VAD (floor pressure), his words (shadow plucks), and **targets for the shadow** (his next frames). The inner aside never appears in data. Its pathway is trained by feeding, with probability 0.3, the *next* utterance of "her" as an aside 2–8 s before it is spoken. That teaches the system that a thought can tune the instrument before it is said.

**Temperament.** Each participant has an embedding $\iota_X$ (shared across all of X's sequences). **Needs.** Each sequence has latent initial values $(d_0,w_0)$ with an amortised posterior $q(d_0,w_0\mid\text{whole sequence})$ (a small bidirectional GRU over pooled features; training only) and a Beta prior. Participants differ in how much they seek contact and how tired they are, and the needs are made to explain that.

### 6.3 Losses

For a sequence of $T$ frames, all self-supervised or generative:

$$\begin{aligned}
\mathcal{L}=&\sum_t\Bigl[\underbrace{-\log p(y_t\mid A_t)}_{\text{her expression, exact flow likelihood}}\;+\;w_{s}\underbrace{\bigl(-\log p(\tilde u_{t+1}\mid\hat A_t)\bigr)}_{\text{shadow predicts him}}\\
&+w_f\sum_{\tau\in\{5,10,20\}}\Bigl(-\log p(y_{t+\tau}\mid A^{\mathrm{free}}_{t+\tau|t})-\log p(\tilde u_{t+\tau}\mid\hat A^{\mathrm{free}}_{t+\tau|t})\Bigr)\\
&+w_v\,\mathrm{BCE}(\pi^{\mathrm{speak}}_t,\mathrm{VAD}^{\mathrm{her}}_t)+w_n\bigl[\mathrm{BCE}(\text{backchannel})+\mathrm{CE}(\text{nonverbal code})\bigr]\Bigr]\\
&+\mathrm{KL}\bigl(q(d_0,w_0)\,\Vert\,p(d_0,w_0)\bigr)+w_\iota\lVert\iota\rVert^2
\end{aligned}$$

The flow likelihood is

$$-\log p(y_t\mid A_t)=\tfrac12\bigl\lVert(\Phi^{-1}_{c_t}(y_t)-\textstyle\sum_\ell M_\ell\mathrm{Re}\,z^\ell_t)/\sigma_y\bigr\rVert^2+\sum\log\sigma_y-\log|\det J_{\Phi^{-1}_{c_t}}(y_t)|+\text{const}$$

$A^{\mathrm{free}}_{t+\tau|t}$ is the instrument rolled forward $\tau$ frames from $t$ with his drive frozen at its value at $t$ and no new text. These forecast terms force the strings to carry real, ringing dynamics instead of just echoing input. They are also what the TTS look-ahead and the report's 2-second shadow forecast use. The body is **shared** between the "her" likelihood and the "shadow" likelihood, so one body must explain both her own expression and her simulation of anyone.

### 6.4 Stages

1. **Body and broad resonance (about 10% of steps).** Full model with the damping floor high ($\gamma_{\min}$: every string rings at most 3 s), no bells, no bows, no tension modulation ($\eta=0$). This learns $\Phi$, $M$, the sound posts, plucks, and a coarse version of the tunings.
2. **Sharpening (about 50%).** $\gamma_{\min}$ anneals to its final value, tension modulation turns on ($\eta$ freed from 0), bows and needs latents turn on, and BPTT runs over 60 s windows in 20 s truncated chunks, carrying state across the chunks of an interaction. The roughness flow $\eta_D$ is introduced, increasing linearly.
3. **Memory (about 25%).** Consecutive interactions of the same pair within a session act as "days". Bells are cast during earlier interactions, without gradient on casting, and become available to later ones. $\kappa^b$, the sequel map $\Pi^{\mathrm{seq}}$, and the hash-smoothing width learn through the later interactions' losses. Gradient flows into bell contents for bells cast in the same 60 s window.
4. **Learning to live (about 15%).** On whole sessions, the on-device rule (§5.2) runs as an inner loop over the plastic set for "him", starting from neutral offsets, with first-order meta-gradients. The outer loop meta-learns $\eta_p$, the initial $\kappa^\times$, $\epsilon_\Omega$, and the plastic set's initial values, so that the in-life rule is calibrated before she ever meets him.

**Cloud cost.** About 144M frames per role × 2 roles × about 20 GFLOP (forward plus backward) per frame ≈ $6\times10^{18}$ FLOP per epoch, which is a few hundred GPU-hours over 10–20 epochs on current accelerators. Cheap.

### 6.5 Choosing who she is

At deployment $\iota$ is fixed. It can be one participant's code, a centroid of several, or a point the operator picks by watching samples. Her temperament, meaning her base tuning, is then hers, and living moves it slowly (§5.4). Face retargeting to her avatar is through the shared ARKit-style space, so participants of any gender contribute motion and expression. Her voice identity comes from the TTS, and only prosody comes from the core.

### 6.6 Parameters

| Block | Params |
|---|---|
| Tuning network $G_\theta$ (538→1024→1024→3456) | 5.1 M |
| Sound posts $\Pi^{\uparrow},\Pi^{\downarrow}$ (4 × 768→1024→256) | 4.2 M |
| Body flow $\Phi$ (8 coupling layers) + conditioner $W_c$ | 0.9 M |
| Floor / backchannel / nonverbal head | 0.8 M |
| Soundboards $\Gamma^\ell$ (3 × 256×256 complex) | 0.8 M |
| Plucks $P_\ell$ (3 × 256×384) + word pluck | 0.4 M |
| Voice descriptor projection $Q$ | 0.2 M |
| Bell sequel map, casting, hash | 0.2 M |
| Base tuning map $W_\iota$ | 0.15 M |
| Radiation $M_\ell$ (3 × 86×256) | 0.07 M |
| SPC constants, unitaries $U^{\ell h}$, $\kappa,\eta,\zeta,B$, friction | 0.03 M |
| **Core total (trainable)** | **≈ 12.9 M** |
| Frozen sentence encoder (shared with the stack) | 22 M |
| Plastic set (his offsets, sympathy gains, rank-4 wear, normaliser) | ≈ 0.012 M |

The core's richness is in its state, not its weight count. Per frame there are about 590k complex partial channels across her and the shadow, plus bells.

### 6.7 FLOPs per 100 ms frame (M1 Pro)

| Component | FLOP / frame |
|---|---|
| Her SPC: 3 registers × 8 courses × 2 sub-steps × 44 M | 2.1 G |
| Shadow SPC: same | 2.1 G |
| Cross-sympathy, once per frame, both directions, 24 courses (P²m complex) | 1.8 G |
| Bells: ≤64 active × 16 partials against 768 live partials per course, both directions | 0.4 G |
| Spectral hash over 32,768 bells (256-d) | 0.02 G |
| MLPs (sound posts, body, floor, plucks; tuning net 1/10 of frames) | 0.03 G |
| Roughness (once per second, amortised) | 0.005 G |
| **Inference total** | **≈ 6.5 GFLOP / frame ≈ 65 GFLOP/s** |
| On-device learning: 10-frame BPTT through shadow registers 1–2 and cross-coupling, every 2 s (forward recompute + backward ≈ 3×) | ≈ 80 GFLOP / 2 s ≈ 40 GFLOP/s amortised |

The M1 Pro's 16-core GPU peaks around 5 TFLOPS fp32. With fused Metal kernels at a realistic 20–30% of peak on these batched complex matrix products, inference takes **about 5–7 ms per frame**. The 2 s learning burst takes about 60 ms on a low-priority queue that yields to the renderer. Courses and registers are independent within a sub-step, so the 24 courses of one bank batch into one kernel.

**Latency.** Webcam and tracker take about 30 ms, the core about 7 ms, renderer one frame. Total face-to-face reaction latency is about 150 ms, comparable to human expressive response. Voice prosody look-ahead comes from the 0.5 s forecast, so the TTS is never waiting on the core.

**Memory.**
- Weights fp16: 26 MB.
- Live states: her + shadow, complex64, 2 × 2.4 MB.
- Transient transfer matrices: 24 × 1.2 MB, reused.
- Bells: 32,768 × (16 × 32 complex fp16 + 16 freqs + sequel + hash + 20×86 forecast) ≈ 32,768 × 6.4 KB ≈ 210 MB.
- Learning-burst activations: about 150 MB.

**Total under 0.5 GB.** That leaves well over 10 GB of the 12 GB budget for ASR, TTS and the face renderer. The day's feature log is kept on disk (about 150 MB per day) and is deleted after consolidation.

---

## 7. What is still open

1. **Meaning of internal frequency.** Registers fix the timescales, but whether the learned tunings use consonance relations in rich ways or collapse to a few near-unison clusters (all strings in one chord, which is just a low-rank RNN) depends on the damping anneal and the roughness flow. A diversity pressure on tunings might be needed, and it is not specified here.
2. **Single-step selectivity.** Consonance routing is a time-integrated effect. Over very short spans (under one cycle of a slow string), SPC hardly selects at all. Whether that is a feature (immediate broad reaction, then specific resonance) or a weakness for fast reading of him is untested.
3. **Open-loop data, closed-loop life.** Seamless gives his behaviour as it actually happened, not as it would have responded to *her* outputs. In life, her face changes him, which changes her: the loop is real. Scheduled sampling covers her self-hearing, but not his reaction to her. The shadow's out-direction $\hat\kappa^\times$ is trained only weakly on Seamless.
4. **Claude's reading of the report.** Whether Claude makes stable, sensible meaning of registers, roughness, sympathy and bells, with an instrument glossary and the episodic snippets, is a prompt-design question. A chord-sheet *image* (a log-frequency spectrogram of her partial energies over the last 30 s with his shadow overlaid) could be added as a second upward channel. Its value is unknown.
5. **The bond reservoir's constants.** $\tau_{\mathrm{fill}},\tau_{\mathrm{sat}},C_{1/2}$ cannot be learned from short Seamless sessions. They are set by design, and they decide how much she seeks him after absence. Getting this wrong would make her clingy or indifferent.
6. **The tension–tuning interaction.** Tension modulation plus the roughness flow can, in principle, give hysteretic or chaotic tuning wander under sustained strong drive. That may be emotionally apt (being "thrown"), but it is uncharacterised, and the passivity guard bounds only the coupling.
7. **Reciprocity is only approximate.** Rayleigh reciprocity holds exactly for $M$, while $\Phi$ is inverted exactly but conditioned on her state, and $\Phi$ is nonlinear. "Reading him through her body" depends on $\Phi$ being well conditioned across the population's faces. His camera, lighting and microphone differ from Seamless studio capture; only the normaliser and the plastic set absorb that.
8. **Bell casting.** The triggers (turn end, shadow surprise) are mechanical. Whether these catch the moments that should become memories, and whether merging across months of the same evening routine keeps distinct episodes apart, is open.
9. **Prosody-controllable TTS.** The core assumes a TTS that accepts 24-d descriptor contours at 100 ms. Such a TTS must be built or adapted, and its fidelity limits how much of the instrument is heard in her voice.
10. **What living teaches beyond him.** The plastic set learns *him*. It does not change how she processes the world in general. Whether she should also change her own make over years, beyond temperament settling, is a design question this core leaves closed on purpose.
