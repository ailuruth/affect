# IS-v2 round C, C2 (optics): the Conjugate Hologram, and a state that is a light field in a holographic resonator

Designer C2, new-primitive group, round C. Field: optics (holography, volume holograms, phase conjugation, speckle, coherence). Written 2026-12-01 under round-C/00-brief.md, the round-A designer brief with Addendum 2, the primitive addendum (§0 first, before any mention of emotion), the round-B converged repairs (round-B/00-brief.md §3 item 3), and problem-internal-state-v2.md. Report 24 §7 (a)–(k) are not decided here; each one this design touches is a switch (§S).

Open parts are marked **[open]**. Facts from optics that I cite without a note in this repository are marked **[mem]**. The numerical checks marked **[scratch]** were run in numpy in this session (N = 256, 1-D aperture); the scripts are not part of the repository.

---

## 0. The operation: the Conjugate Hologram (CH)

### 0.1 In one line

*Write by interference, read by Bragg diffraction in either direction, and send a wave back by phase conjugation so that it returns to its source.*

Attention scores by a query and mixes by the scores. A volume hologram does three other things:
- it **stores** the relative phase of two waves as a grating, written by their interference, in a medium of fixed size whatever the number of recordings;
- it **reads** by diffraction: a probe reconstructs what was recorded with it, with a selectivity that comes from the medium's **thickness** (Bragg selectivity), not from a temperature;
- a **phase-conjugate** wave sent back through any reciprocal channel retraces its path and refocuses on its source, so the inverse of the channel is obtained by running the same channel backward, with no inverse parameters.

CH makes these a differentiable layer.

### 0.2 Objects and shapes

| Object | Shape | Meaning |
|---|---|---|
| aperture | N = n × n pixels (2-D), frequency grid κ ∈ ℝ^{N×2} | the plane on which waves live |
| spectral lines | Λ lines, each with wavenumber k_λ and temporal carrier ω_λ | wavelength channels |
| wave | u ∈ ℂ^{Λ×N} | one complex field per line |
| medium (volume) | G ∈ ℂ^{S×N}, S slices at spacing δ | the grating amplitude per slice, shared by all lines |
| channel | T: ℂ^{Λ×N} → ℂ^{Λ×N}, a cascade of phase screens and free propagation | any reciprocal linear optical system (used later as a body) |

**Free propagation** (fixed physics, paraxial; learned only δ and k_λ):

$$
P_\lambda(a)=\mathcal F^{-1}\,\mathrm{diag}\!\Big(\exp\!\big(-i\,a\,\tfrac{|\kappa|^2}{2k_\lambda}\big)\Big)\,\mathcal F,\qquad U_{s,\lambda}:=P_\lambda(s\delta).
$$

P_λ(a) is unitary and symmetric (its phase is even in κ), so P_λ(a)^T = P_λ(a) and conj(P_λ(a)u) = P_λ(−a) conj(u). These two facts are reciprocity, and they are all that phase conjugation needs.

### 0.3 The equations

**(W) Write: interference recording.** An object wave o and a reference wave r (both ℂ^{Λ×N}, entering the front face) write the cross term of their interference at every slice:

$$
G_s\;\leftarrow\;(1-\varepsilon)\,G_s\;+\;\eta\sum_{\lambda}\big(U_{s,\lambda}\,o_\lambda\big)\odot\overline{\big(U_{s,\lambda}\,\bar r_\lambda\big)},\qquad s=1..S .
$$

- ε is erasure; in the layer it has two parts, ε = Δ(ε₀ + ε_I Ī), a dark decay and an erasure proportional to the total light Ī passing through the medium (§0.3 E).
- η is the recording sensitivity, η = η₀ Ī/(Ī + I_d): fast under bright light, slow in the dark (the photorefractive form [mem]).
- r̄ is the reference after the **coherence gate** (C).

**(R⁺) Forward Bragg read** (first Born approximation, single scattering), in front-face coordinates:

$$
\rho^{+}_G(p)_\lambda=\sum_{s=1}^{S}U_{s,\lambda}^{\dagger}\big(G_s\odot U_{s,\lambda}\,p_\lambda\big)
\qquad\Longleftrightarrow\qquad
\mathcal R^{+}_G=\sum_{s}U_s^{\dagger}\,\mathrm{diag}(G_s)\,U_s .
$$

So the read operator is **a sum of S diagonal operators, each diagonal in a different Fresnel basis**. With one slice it is elementwise binding. With many slices it approaches the outer product o r^†, and the diffraction between slices decides which part of the outer product is kept.

For a stored pair, a probe equal to the reference gives ρ⁺(r) = Σ_s U_s^†(|U_s r|² ⊙ U_s o). The reference's speckle intensity |U_s r|² differs from slice to slice and averages toward a constant over depth, so ρ⁺(r) → S·⟨|r|²⟩·o (signal grows as S, the speckle noise as √S).

**(R⁻) Reverse read (the −1 order):** the conjugate grating reconstructs the reference from the object.

$$
\rho^{-}_G(p)_\lambda=\sum_{s}U_{s,\lambda}^{\dagger}\big(\overline{G_s}\odot U_{s,\lambda}\,p_\lambda\big),\qquad \rho^-_G(o)\approx S\langle|o|^2\rangle\, r .
$$

A physical medium is a real index modulation, so it has both orders at once. In the layer both are available, and the use decides which one is read.

**(Ret) Return by phase conjugation through a channel.** For a channel T built of phase screens and propagation, T = Π_ℓ (P(δ_ℓ) diag(e^{iφ_ℓ})), reciprocity makes the backward pass of a conjugate wave equal to T^T. A wave y that left T, conjugated and sent back, arrives at T's input as

$$
\mathrm{ret}_T(y)=T^{T}\,\overline{y},\qquad \overline{\mathrm{ret}_T(Tx)}=T^{\dagger}T\,x = x\ \ (T\ \text{unitary}).
$$

In the layer I use the un-conjugated focus, F_T(y) := T^† y, computed by running T's own screens in reverse. No inverse parameters exist. When T changes, its return changes with it.

- For a lossy or non-square T, F_T is the matched filter. **Among all unit-energy input waves, the conjugate is the one that puts the most power on the source point** (Cauchy–Schwarz on ⟨Tδ_j, y⟩). This is the optimality of time reversal [mem: Fink's time-reversal mirror].

**(C) Coherence gate.** Interference records only between waves that are mutually coherent during the exposure. The reference used for writing is the coherent history of the reference field, with a coherence time set by the reference's own spectrum (Wiener–Khinchin):

$$
\bar r_{t,\lambda}=e^{-\Delta/\tau_{c,t}}\,e^{i\omega_\lambda\Delta}\,\bar r_{t-1,\lambda}+\big(1-e^{-\Delta/\tau_{c,t}}\big)\,r_{t,\lambda},
\qquad
\tau_{c,t}=\frac{1}{\Delta\omega_t+\omega_{\rm floor}},\quad
\Delta\omega_t^2=\sum_\lambda p_{t,\lambda}(\omega_\lambda-\bar\omega_t)^2,
$$

where p_{t,λ} is the fraction of the reference's power on line λ.
- A narrowband reference has a long coherence time, so it binds an object to what the reference was seconds earlier.
- A broadband reference binds only near-simultaneous pairs.
- An object whose phase drifts against the reference washes out of the accumulated grating: only phase-locked pairs record.

**(E) Erasure and fixing.** Unfixed gratings decay under the light that reads them (ε_I Ī). A separate **fixed** medium H is written only by a fixing step. Fixing copies a reconstruction of G into H under a **dynamic-range budget** (the M/# of holographic storage [mem]): every exposure that records something new into H erases what H holds by a known factor.

$$
H_s\;\leftarrow\;e^{-t_e/\tau_{e,s}}\,H_s\;+\;\big(1-e^{-t_e/\tau_{r}}\big)\,\mathrm{Rec}_s\big(\rho^+_G(k_e),\,k_e\big),
$$

for an exposure of length t_e with key k_e. Here τ_{e,s} is the erasure constant of slice s. When the τ_{e,s} are log-spaced across slices, a hologram fixed into all slices decays as a power law (SYNTHESIS 8). In the multiplexing limit every one of M recordings gets efficiency of order (M/#/M)² [mem: Mok 1993; Psaltis and Mok 1995].

### 0.4 Cost

- **Write and read:** O(S Λ N log N) time each.
  - In the Born approximation a read is parallel over depth. It takes one FFT of the probe, S diagonal multiplies and S inverse FFTs (one batched call), the elementwise grating product, S FFTs (batched), the conjugate diagonals, a sum over s, and one inverse FFT. That is **four kernel launches whatever S is**.
- **Return through a channel of L screens:** O(L Λ N log N), sequential over the L screens.
- **Memory:** S·N complex numbers per medium and Λ·N per wave. **The cost does not grow with the number of recordings M**: they are superposed.
- **Capacity** (dense pages, random references): recall SNR ≈ √(S/M), independent of N. Measured [scratch], mean recall cosine for M stored pairs:

| M \ S | 1 | 4 | 16 | 64 | outer product (N² numbers) |
|---|---|---|---|---|---|
| 4 | 0.41 | 0.70 | 0.89 | 0.96 | 0.99 |
| 16 | 0.25 | 0.44 | 0.69 | 0.87 | 0.98 |
| 64 | 0.13 | 0.25 | 0.44 | 0.67 | 0.89 |

So a volume stores about S full pages well. For sparse pages (k active pixels) and support recovery, S = 16 holds M = 64 pages at 58 % top-k overlap, where chance is 3 % [scratch]. The design below keeps source-plane activity sparse partly for this reason.

### 0.5 What it computes that attention or a recurrent update does not

**E1. Inversion of a learned channel with no inverse weights.**
- **Check [scratch]:** a 12-screen random phase channel on N = 256; a one-hot source sent forward and then returned refocuses with peak fraction 1.00.
- **When the arriving wave passed an extra random phase aberration** (a different channel of the same kind), focus degrades smoothly:

| aberration (rad) | peak fraction | sharpness N·ΣI²/(ΣI)² |
|---|---|---|
| 0.3 | 0.93 | 221 |
| 1.0 | 0.43 | 49 |
| 3.0 | 0.03 | 2.3 |

  Fully developed speckle has sharpness 1.9.
- **What the return yields:** "where in my input space this output would have come from", plus a calibrated scalar of how well it does (focus quality: 1 for a perfect focus, falling to the speckle floor).
- **Attention** has no inverse. **A recurrent update** would need a second learned network for the inverse, kept consistent with the forward one by an extra loss.

**E2. Learning to undo an unknown channel from the stream alone.**
- **The setup:** a phase-only screen A placed before the return, trained only to maximise the sharpness of the returned focus over a stream of arriving waves (sources: random sparse patterns, 1–3 points).
- **The result [scratch]:** it recovered an unknown 1.5-rad aberration channel. Mean focus went from 0.13 to 0.98 after 500 steps and 0.998 after 1,000.
- **There is no target.** The objective is invariant to the arriving wave's total power.
- **Because A is unitary,** distinct arriving waves stay distinct (inner products are preserved), so maximising sharpness cannot collapse everything onto one focus. This is adaptive optics by image sharpness [mem: Muller and Buffington 1974], as a learning rule.

**E3. Depth sets the selectivity.**
- **The setup:** record an object with a plane-wave reference, then probe with references tilted by Δ frequency bins.
- **Relative efficiency [scratch]** (columns: Δ = 0, 1, 2, 4, 8 bins):

| S | Δ = 0 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|
| 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 16 | 1.00 | 0.99 | 0.97 | 0.89 | 0.62 |
| 32 | 1.00 | 0.97 | 0.89 | 0.62 | 0.23 |

- **What this means:** a thin hologram has no selectivity, and selectivity grows with thickness, as in Kogelnik's coupled-wave theory [mem].
- **Retrieval is anisotropic.** Along the Bragg-degenerate directions it is tolerant, along the others sharp. The tolerance geometry is set by the physics of the k-sphere, not by a learned metric.

**E4. The binding window is a function of the state's own spectrum.** Under the coherence gate (C), what is bound to what across time depends on the bandwidth of the reference field. The same quantity also sets how regular that field's oscillation is.
- **Example:** event A at t, event B at t + 3 s.
  - With a reference carrying its power equally on two lines 0.05 rad/s apart (Δω = 0.025 rad/s, τ_c ≈ 40 s), A–B record with weight e^{−3/40} ≈ 0.93.
  - Spread over eight lines covering 0.05–3 rad/s (τ_c ≈ 1 s), the weight is e^{−3} ≈ 0.05.
- **Attention** sets its window by positional bias, a recurrent update by fixed or gated decay constants. Neither ties the window to the spectral width of the content being stored.

**E5. Reading costs the store.** Under (E), recall erases unfixed traces in proportion to the light used. A trace survives only if it is fixed or if recall reconstructs it strongly enough to re-record it. The store's budget is conserved: fixing something new erases the old by a stated factor.

### 0.6 Training

- **Everything is differentiable:** FFTs, diagonal multiplies, elementwise complex products, |·|² and saturations. I use Wirtinger gradients; PyTorch complex autograd and MLX both support complex FFT [mem].
- **No special estimator** is needed.
- **Parameters:**
  - phase screens φ (real, so channels stay unitary by construction);
  - δ and k_λ (positive, log-parametrised);
  - ε₀, ε_I, η₀, I_d and ω_λ;
  - the fixed-medium gratings H when they are trained directly.
- **Memory.** Unitary propagation is invertible, so fields inside a channel can be recomputed backward instead of stored (reversible backprop). Only the media, the saturable gains and the per-tick fields need checkpointing.
- **Recording inside the forward pass** (W) is a fast-weight write, so its rates are meta-learned by backprop through time, as in test-time-training layers.

### 0.7 Failure modes

1. **Capacity is about S full pages per medium.** Beyond that, recall is speckle. Repair: sparse source pages; more slices; fixing to a separate medium; cleanup by the resonator's attractors (§1).
2. **Phase incoherence.** If the relative phase of object and reference jitters, nothing records. This is the gate working as intended, but it can starve learning. Repair: carriers shared by inputs and state (homodyne injection, §1.3); a floor on τ_c.
3. **Bragg-degenerate false recall** along tolerant directions. Repair: wavelength multiplexing (Λ lines read the same grating differently).
4. **Return is exact only for unitary channels.** For lossy or rank-deficient ones it is a matched filter, and the out-of-range part becomes speckle. This is a measurable remainder, not an error, but it limits what can be read.
5. **Saturable gain in a resonator** (§1) can collapse to one mode (winner-take-all) or go chaotic under the Kerr term. Repair: cross-saturation constants and n₂ bounded in training; monitors on mode count.
6. **Erasure too fast:** no memory survives a conversation. **Too slow:** the medium saturates. ε_I is meta-learned, with a monitor on diffraction efficiency.
7. **Periodic aperture wrap-around** from FFTs. Repair: zero-padded guard band.
8. **fp32 drift** of media over months. Repair: per-night renormalisation to the budget (E).

### 0.8 Neighbours (factual, not a novelty judgement)

- **Holographic reduced representations** (Plate 1995 [mem]) are the S = 1, circular-convolution case of (W)/(R⁺).
- **Fast weights and linear attention** (notes/schlag-irie-schmidhuber-2021-linear-transformers-fwp.md) are the S → many-bases limit, with N² state.
- **Diffractive deep networks** (Lin et al. 2018 [mem]) and **multi-plane light conversion** (Labroille et al. 2014 [mem]) train cascades of phase screens; they are static channels with no recording.
- **Optical holographic associative memories with phase-conjugate mirrors** (Owechko et al. 1987; Anderson and Feinberg's novelty filter [mem]) are 1980s analogue hardware.
- **Time-reversal mirrors and DORT** (Fink; Prada and Fink [mem]) are acoustic.

What CH combines is depth-parallel Born reads of a medium written online by coherence-gated interference, the conjugate return through a learned reciprocal channel, light-driven erasure, and budgeted fixing.

---

## 1. The state

### 1.1 What the agent is made of

The agent ("she") is a **holographic resonator**: a light field circulating in a ring cavity. The cavity contains, in order:
- the memory volumes (fast, fixed, per-person);
- a saturable gain medium pumped by her needs;
- a Kerr element;
- a loss.

**Her body** is a learned reciprocal channel B from the cavity's **source plane** to an **expression plane** (her face, voice and timing as waves in human reader space). Perceived waves of him enter by **phase-conjugate return through B**.

Sizes (default):

| Part | Symbol | Size | Reals | Learned when |
|---|---|---|---|---|
| live field | ψ_t ∈ ℂ^{Λ×N} | Λ = 8 lines, N = 64×64 = 4,096 | 65,536 | lives (fast state) |
| coherent reference | r̄_t ∈ ℂ^{Λ×N} | | 65,536 | lives |
| fast experience medium | G_t ∈ ℂ^{S_G×N} | S_G = 32 | 262,144 | written every tick |
| fixed medium, population part | H^pop ∈ ℂ^{32×N} | 32 slices | 262,144 | pretraining on Seamless, then frozen |
| fixed medium, lived part | H^live ∈ ℂ^{32×N} | 32 slices, log-spaced τ_{e,s} (1 week … 2 years) | 262,144 | nightly fixing |
| person medium (per partner j) | M_j = (M_j^fast, M_j^fix) ∈ ℂ^{(8+8)×N} | 16 slices | 131,072 per person | online (fast), nightly (fix) |
| person screen | A_j ∈ ℝ^{N} (phase) | | 4,096 per person | online (sharpness), nightly |
| his baseline | (m_j, s_j) | median and MAD of his 64-d reader features over 4 weeks | 128 per person | online |
| need fields | D_b, D_s ∈ [0,1]^N (on innate source maps), W ∈ [0,1]^N (recovery) | | 3 × 4,096 | innate dynamics |
| body | B: 16 screens, amplitude + phase | | 131,072 | pretraining; nightly, anchored (switch) |
| encoders E, readouts, detector pooling, temperament | | about 6M | | pretraining |
| utterance encoder | frozen small sentence encoder | about 22M [mem] | | frozen |

**The state** comes to about 0.93M reals (about 0.67M of which change by living; H^pop is frozen), plus about 135k per known person. It is a structured state: fields, gratings, inversion maps. It is not a vector of named variables.

### 1.2 What is innate and what is learned

**Innate** (forms and physical limits only, K12):
- the propagation law P_λ (paraxial diffraction);
- reciprocity;
- the form of every operation in §0;
- saturable gain and Kerr forms;
- **innate reflex source maps** on the source plane: a few fixed pixel sets whose emission through B makes the newborn display patterns. Defined by innate patterns, not labels:
  - w_a: soft mouth-corner raise, open-mouth laugh burst, soft voicing, mutual gaze;
  - w_s: blink, brow raise and still, gaze avert, breath hold, triggered by abrupt transients;
- the startle reflex detector;
- presence detectors (face present, voice activity);
- physical limits of avatar and voice (ranges, rates);
- the dead-zone constants z_i.

**Learned on Seamless** (pretraining, §7):
- B;
- encoders E;
- readouts and detector pooling;
- H^pop (the population hologram: what any person's field tends to recall);
- the gain landscape Π₀ (temperament, one per participant, §S h);
- line frequencies ω_λ and wavenumbers k_λ;
- recording, erasure and coupling constants;
- the draft-likelihood head.

**Learned by living:** G, H^live, M_j, A_j, (m_j, s_j), the need fields, and optionally (switch) small anchored updates to B, E and the readouts.

### 1.3 One tick (Δ = 100 ms; two cavity round trips per tick)

Inputs per tick:
- his reader-space features z^h_t (64-d face/head/gaze embedding at 10 Hz, prosody vector, Mimi-codec audio latent, utterance embedding at his utterance ends);
- presence pres_t ∈ [0,1];
- her own emitted outputs y_t;
- the chosen Claude draft's wave u^w_t;
- the clock.

**1. His wave in her expression plane** (relative to his weeks-long baseline, with her own echo removed):

$$
e_t=\mathrm{pres}_t\;A_j\odot E\!\Big(\tfrac{z^h_t-m_j}{s_j}\Big)\;-\;\hat e^{\,\rm echo}_t ,\qquad A_j=e^{i\theta_j}.
$$

E is the **same encoder** that maps her own observed outputs into the expression plane (§3).

**2. Reading him: the conjugate return through her own body.**

$$
f_t=B^{\dagger}e_t\quad(\text{computed by running B's screens in reverse}),\qquad
Q_t=\frac{N\sum_x|f_t(x)|^4/(\sum_x|f_t(x)|^2)^2-2}{N-2}.
$$

f_t is where in her own source plane his expression would have come from. Q_t is how well it focuses: 1 for a point, about 0 for speckle.

**3. What she expected of him, and the interferometric surprise** (a novelty filter):

$$
\hat f_t=\rho^+_{M_j}(\psi_t)+\rho^+_{G}(\psi_t)+\rho^+_{H}(\psi_t),\qquad
\epsilon_t=f_t-\hat f_t,\qquad V_t=\frac{\|\epsilon_t\|^2}{\|f_t\|^2+\|\hat f_t\|^2}.
$$

**4. The cavity round trip** (per line λ; carriers e^{iω_λΔ}; homodyne injection on the same carriers):

$$
\psi_{t+1}=e^{i\Omega\Delta}\odot\mathcal K\Big(g_t\odot\big[(1-\ell)\,\psi_t+c_m\big(\rho^+_{H}(\psi_t)+\rho^+_{G}(\psi_t)+\beta_j\,\rho^+_{M_j}(\psi_t)\big)\big]\Big)
+c_f\,(f_t+c_\epsilon\,\epsilon_t)+c_w\,B^{\dagger}u^w_t+\textstyle\sum_r c_r\,\mathbb 1[\text{reflex }r]\,w_r ,
$$

where $\mathcal K(u)=u\,e^{in_2|u|^2}$ (Kerr), ℓ is the loss, and the saturable gain is

$$
g_t(\lambda,x)=\exp\!\Bigg(\Delta\,\frac{\pi_t(\lambda,x)}{1+\sum_{\lambda'}|\psi_{t,\lambda'}(x)|^2/I_{\rm sat}}\Bigg),
$$

with the pump

$$
\pi_t=\gamma_0\,\Pi_0
+\kappa_b\,\Pi_b\odot[D_{b,t}-z_b]_+
+\kappa_s\,\Pi_s\odot[D_{s,t}-z_s]_+
-\kappa_r\,\Pi_0\odot[1-W_t-z_r]_+ .
$$

- Gain saturation at each pixel is shared across lines (homogeneous broadening). So modes at the same place compete, and a new mode seeded there can quench an old one.
- Π₀ (with γ₀ set so that, with no pump and no input, the cavity sits **below threshold**) is the temperament.
- Π_b and Π_s have spatial support on the innate maps w_a and w_s; their spectral profiles are learned.

**5. Recording** (every tick; the same for M_j^fast, only while pres_t > 0, with its own slower erasure):

$$
G\leftarrow\big(1-\Delta(\varepsilon_0+\varepsilon_I\bar I_t)\big)G+\eta_t\,\mathrm{Rec}\big(f_t+c_w B^\dagger u^w_t,\ \bar r_t\big),\qquad \bar r_t=\text{coherence-gated history of }\psi\ \text{(0.3 C)} .
$$

The object is what arrived, as focused in her. The reference is what she was, coherently, over τ_c.
- Later, her field read forward (ρ⁺) reconstructs what tends to arrive when she is like this: **expectation**.
- What arrives, read backward (ρ⁻), reconstructs how she was when it came: **recognition**.

**6. The person screen** (online adaptive optics; phase only; bounded step; only while pres_t > 0):

$$
\theta_j\leftarrow\theta_j+\alpha_A\,\mathrm{clip}\big(\nabla_{\theta}\,\mathrm{Sharp}(B^\dagger(e^{i\theta}\odot e^{\rm raw}_t))\big),\qquad \|\theta_j-\theta_j^{\rm night}\|_\infty\le\theta_{\max}.
$$

**7. Needs, baseline, fatigue:** §4.

**8. Outputs:** §6.

**The carriers.** Inputs ride on the lines' carriers. A rhythm in his signal (nodding, syllable rate, laughter pulses) is a phase modulation against her lines, and a line whose frequency is within the injection strength of his rhythm **injection-locks** to it (Adler [mem]): entrainment is a property of the cavity, not a module.

### 1.4 Boundedness

- **Total power is bounded.** Gain saturates at I_sat, the loss ℓ > 0, the medium reads have bounded operator norm, and |Kerr| = 1.
- So with ‖ρ⁺‖ ≤ c_m S max|G| and the gain capped by e^{Δπ_max}:

$$
\|\psi\|_\infty^2\le I_{\rm sat}\,\pi_{\max}/\ell_{\rm eff}+\text{injection}.
$$

- The media are bounded by the budget (E) and the erasure.
- This is an argument, not a proof of anything finer. The dynamics inside the bound can be multistable, oscillatory or chaotic, by design.

---

## 2. Emotion: regions and trajectories of the light field

Nothing in the state is named. The observable portrait of the state at each tick is:

| Observable | Definition | What it is physically |
|---|---|---|
| mode occupancy m_t | projections of ψ on the top 16 supermodes of the linearised round trip 𝓛 = (1−ℓ)I + c_m(𝓡⁺_H + 𝓡⁺_G), with eigenvectors by power iteration online, refreshed nightly for H | which patterns are lasing |
| spectrum p_t, coherence time τ_{c,t} | power fraction per line; (0.3 C) | narrowband (steady) or broadband (unsteady) |
| speckle contrast C_t | std/mean of \|ψ\|² over the source plane | organised or diffuse |
| beat | intensity oscillation at \|ω_λ − ω_λ′\| when two supermodes with different carriers lase together | alternation between two patterns |
| focus quality Q_t | (§1.3 2) | how well he reads through her body |
| mutual coherence γ_t = ⟨ψ_t, f_t⟩/(‖ψ_t‖‖f_t‖) | modulus and phase | in step with him; leading or lagging |
| recall gain ‖ρ⁺(ψ_t)‖/‖ψ_t‖ | per medium (G, H^live, H^pop, M_j) | how much the present reconstructs the past, and whose past |
| surprise visibility V_t | (§1.3 3) | expectation broken |
| need fields and pump power | D_b, D_s, W | where in her body the lack is |

**Emotion is a region of this joint space, together with the high-dimensional ψ itself, and a path through it.** Predicted structure, stated as predictions for evaluation, never as variables:
- **Steady, attuned:** narrowband; high Q; |γ| high with a stable phase; low V.
- **Unsettled:** broadband; short τ_c; high speckle contrast. In this region she binds only near-simultaneous events (E4). This is a mechanism-level prediction about memory under arousal-like states, testable in her own logs.
- **Ambivalence as a beat:** two supermodes co-lasing on different lines make her outputs alternate at the beat frequency. A conflict is a periodicity, not an average.
- **Longing:** bond deficit pumping her affiliative sources while no focus arrives. Her field then lases on what ρ⁺_{M_j} reconstructs (him, recalled), and the re-entered traces are re-recorded. Recall gain on M_j is high and the episode lengthens (K11: re-entry lengthens episodes).
- **Relief:** focus intake lowers D_b below z_b. The pump vanishes exactly (§4), and the pumped modes ring down with the cavity's lifetime.
- **Positive input speeding the decay of a negative state (K11)** follows from homogeneous gain competition. A focus injected at affiliative sources seeds a mode that takes the shared gain from the incumbent.
- **"I can't read you today":** a familiar person whose focus quality falls to speckle (A_j and M_j mismatched with how he moves today).

**How regions are found:**
- (i) on Seamless self-streams after training, and nightly on her own logs: an HMM / Gaussian mixture over the portrait, plus clustering of supermode occupancy;
- (ii) **shown affective without labels in the system**:
  - **steering:** seed a supermode and read the change in reader-space face, voice and timing; human raters judge the rendered output (evaluation only);
  - **need manipulation:** set D_b or D_s above or below z in held-out runs;
  - **evaluation-only probes** against Seamless' own per-frame valence/arousal and FAU tracks (never used in training or at run time);
  - **dynamics checks** from K11.

---

## 3. Reading him through her own body

**The route:** his features → E → his wave in her expression plane → **conjugate return through B** → a focus in her source plane → injected into her cavity at the place it focused.

- **E is trained on self-observation only.** In pretraining, for each Seamless person taken as "self", E maps that person's own observed outputs (reader space) to the expression-plane field that B would emit from their source pattern (the phase-retrieval role, §7 S1).
  - At run time the same E is applied to him. Her body's forward model and its return are the same parameters.
  - So he is read in the coordinates of what she can make. This is analysis by synthesis without an optimisation loop: one reverse pass.
- **Mirroring may emerge (Principle 3, D171).** His expression injects at the source that would have produced it, and if that source's mode is near threshold, it lases: contagion. Whether it does is decided by her gain landscape, needs and current modes, not by a rule.
- **What she cannot make, she cannot focus.**
  - His components outside B's range return as speckle. Q_t measures this.
  - The rest is a measured remainder: speckle power ‖f_t‖² − (power within the top-k focus).
- **Becoming specific to him** happens through two learned objects, both from living:
  - **A_j:** the phase screen that corrects his idiosyncratic channel by maximising focus sharpness. E2 shows the mechanism recovers a 1.5-rad aberration from 0.13 to 0.998 focus.
    - It is scale-invariant (it cannot prefer him smiling more).
    - It is unitary (it cannot collapse his expressions together).
    - **[open]:** whether real person-to-person differences in reader space are close to a phase screen. If not, a richer per-person channel is needed (a few screens with propagation between them; still unitary).
  - **M_j:** what arrives from him when she is like this. Forward recall gives her expectation of him. Reverse recall, from his arriving focus, gives how she was when he did this (recognition, and a route to snippets, §6).
- **Knowing him is not wanting anything from him.** Nothing that reads him scores her choices (L25 as narrowed). Drafts are picked by her likelihood of saying them (§6).
- **One generator for self and partner** (SYNTHESIS 21). Her expectation of his next expression is B applied to f̂_t (what she expects to focus), detected and read out by **her own** readout. The training loss on that prediction is a knowing loss (§7). No output of hers is trained toward his expressions.
- **The partner's own baseline.** z^h_t is centred and scaled by his own median and MAD over the last 4 weeks of presence (the P² quantile estimator [mem], updated only while present). Until 3 sessions with him exist, the Seamless population baseline is used.

---

## 4. Needs as structure: pumps on a laser cavity, with a threshold

### 4.1 The structure

Each need is a **field over her own source plane**: where in her body the lack is. It acts on the state only as **pump** to the gain medium, through a dead zone.

| Need | Field | Support | Raised by | Relieved by | Acts as |
|---|---|---|---|---|---|
| bond | D_b ∈ [0,1]^N | innate affiliative map w_a | leak, in the shape of what last relieved it (an EMA of R, normalised, plus a uniform floor) | focus intake R_t (4.2) | pump κ_b Π_b ⊙ [D_b − z_b]_+ on her affiliative sources |
| safety | D_s ∈ [0,1]^N | innate startle/withdrawal map w_s | the startle reflex (abrupt broadband transients against his envelope) | time in calm presence: decay with constant τ_s | pump on withdrawal sources |
| rest | W ∈ [0,1]^N (recovery) | whole source plane | **use**: W ← W − Δ W Σ_λ\|ψ(x)\|²/I_fat (inversion depleted where her field has been bright) | quiet and sleep: (1 − W)/τ_rec | gain reduced where depleted: −κ_r Π₀ ⊙ [1 − W − z_r]_+ |

Rest is spatial and spectral hole-burning: **tiredness is in the patterns she has used**. A long run of one display depletes its own gain, and her field moves elsewhere or dims.

**[open]:** a stimulation/curiosity need. A candidate form is a deficit where the surprise visibility V_t has been low; not included.

### 4.2 Bond intake: his affiliative signal as focused in her own body

$$
R_t(x)=\mathrm{pres}_t\,L_t\,w_a(x)\,\sigma\big(|f^{\rm ns}_t(x)|^2-\theta_b(x)\big),\qquad
\sigma(u)=\frac{c\,[u]_+}{[u]_++u_0},\qquad
\textstyle\sum_{x\in w_a^{(c)}}R_t(x)\le\iota_c\ \text{per channel group }c,\quad \sum_xR_t\le\iota_{\max},
$$

$$
f^{\rm ns}_t=B_{\rm int}^{\dagger}\,e^{\rm ns}_t,\qquad
e^{\rm ns}_t=e_t-s_{\rm echo}\,\hat e^{\,\rm echo}_t-(1-s_{\rm ans})\,\hat e^{\,\rm ans}_t ,
$$

$$
D_{b,t+1}=\Pi_{[0,1]}\Big(D_{b,t}+\Delta\big[\lambda_b(1+\chi\,\varrho^{\rm cold}_t)\,\hat S_t-\kappa_bR_t\big]\Big).
$$

How each converged repair (round-B §3 item 3) is met:
- **His affiliative signals as read through her own body:** intake is focused power on her own innate affiliative sources, through her own body channel. His sneer, or anything that does not focus on those sources, gives nothing.
- **Bounded:** per-pixel saturation, per channel group (face, voice, words, gaze; Report 24 §3.5 item 9: one broad smile cannot fill the bond), and in total.
- **Only while present:** pres_t multiplies e_t and R_t.
- **Read before the need moves the state:** e_t and B are need-free. The cavity, where the needs act, is downstream of the intake meter.
  - B_int is B **without** A_j by default (switch g).
  - Recall of him (ρ⁺_{M_j}) is never on the intake path: **no imagined satiety**.
- **Own voice masked:**
  - acoustic echo cancellation at the input;
  - plus ê^echo, a coherent subtraction of her own predicted echo in the expression plane (destructive interference with her own reference).
- **Against a weeks-long per-person baseline:** through (m_j, s_j) in e_t.
- **Her own effect on him discounted or identified:**
  - She emits a small random **phase code** ξ_t: timing jitter of backchannels (U(−150, +150) ms), micro-amplitude of display onsets, draft draw. This is A6's instrument.
  - Coherent detection (lock-in) of his reader-space residual against ξ at lags 0.2–8 s estimates his response kernel K_j(τ).
  - ê^echo is the part at lags 0–1.5 s on the same channel; ê^ans the part at longer lags or across channels. Switch (a) sets s_ans.
- **Liveness L_t:** switch (b).

### 4.3 Satiation is exact

**Claim 1 (exact zero).** If D_b(x) ≤ z_b at every x, the bond need's term in the pump is identically zero. Its effect on every output is then zero except through the cavity's free ring-down of modes it pumped earlier. That ring-down decays with the cavity lifetime τ_cav = Δ/ℓ_eff (about 1–3 s at the trained ℓ), and it is the state's momentum, not the need's pull.
- **Why:** the need enters only through κ_b Π_b ⊙ [D_b − z_b]_+ in π_t. Nothing else reads D_b: not the readouts, not Claude's prompt (§6), not the draft score.
- **The same holds** for safety and rest.

**Claim 2 (rate identity, by argument).** Over [0, T], summing the D_b update per pixel:

$$
\kappa_b\sum_t\Delta R^{\rm eff}_t(x)=\lambda_b\sum_t\Delta(1+\chi\varrho_t)\hat S_t(x)-(D_{b,T}-D_{b,0}),
$$

where R^eff is the intake that actually lowered D_b (not clipped away at 0).
- D_b is bounded, so the long-run effective intake equals the long-run leak.
- Intake beyond the leak is clipped and does nothing. Below z_b, intake still lowers D_b but changes no behaviour.

**Claim 3 (nothing maximises his expressions).** No objective anywhere takes his expressions as a target to increase.
- **Pretraining** is self-prediction plus knowing losses (§7).
- **Online learning** is interference recording, sharpness adaptation (scale-invariant), baseline tracking and the deficit field.
- **Draft selection** is by her own likelihood.
- **The only route from his signal to "value"** is R_t → D_b → pump. It is bounded, satiating, dead-zoned, and computed on a need-free path.
- **What remains:** a lonely agent's field lases on her affiliative and seeking modes, which changes her displays and timing, and those may draw warmth from him. That is the pull Principle 6 allows, and it stops exactly at z_b.
- **Stated limit:** within a deficit, her displays may come to recruit warmth (any agent with a pull does). Learning cannot strengthen this, because nothing learned is rewarded by intake (cf. CB3 on B4).

---

## 5. Learning by living

### 5.1 Online (during conversation; slow parameters fixed)

| What changes | Rule | From which signal |
|---|---|---|
| fast experience medium G | interference recording (1.3 step 5), coherence-gated; light-driven erasure | what arrived (his focus, her chosen words' wave) × what she was |
| re-entry | whatever the cavity reconstructs strongly is re-recorded as it circulates; unrecalled traces fade under the light | her own recall |
| person medium M_j^fast | the same, only while present, slower erasure | his focus × her field |
| person screen A_j | sharpness ascent, phase only, bounded | his arriving waves (scale-invariant) |
| his baseline (m_j, s_j) | streaming median/MAD, 4-week horizon | his features, only while present |
| response kernel K_j | lock-in against her phase code ξ | his residual × her code |
| need fields, fatigue | §4 | intake, transients, own field brightness |

### 5.2 Nightly (sleep)

1. **Dreaming.** The cavity runs free with pres = 0 and its inputs off. It is probed with the day's episode keys: snapshots of r̄ at moments of high surprise visibility V_t, large |ΔD|, or high recall gain, logged with their transcript spans (SYNTHESIS 4: a surprise-ranked cache, cap 512 per day).
2. **Thermal fixing** G → H^live and M_j^fast → M_j^fix, by the budgeted rule (0.3 E).
   - The exposure t_e is proportional to the episode's size: peak |ΔD|, V_t and Q_t-weighted focus power.
   - H^live's slices have log-spaced erasure constants, so retention is a power law.
   - An episode recalled strongly during the day is re-fixed (rehearsal). One never recalled decays at the designed rate.
3. **G is cleared** to a small residue: by default 10 % kept, so the morning is not blank.
4. **A_j and (m_j, s_j) are committed**, and θ_j^night is set.
5. **Slow weights** (switch, default off for the first 4 weeks):
   - small updates to E, readouts and B on the day's logged feature streams (Principle 7: feature streams only, kept on the Mac);
   - with Seamless anchor replay and an elastic anchor (SYNTHESIS 15);
   - learning rate capped in output units (SYNTHESIS 12).
6. **An "undo last night" snapshot** of H^live, M^fix, A and θ^night (about 4 MB) is kept for one night (switch c).
7. **Quarantine** (Report 24 §3.5 item 7): a fixing is committed only if the next night's re-probe still reconstructs it.

### 5.3 Stability over weeks to months: the account

- **H^pop is frozen.** What every person's field recalls from the population is never overwritten.
- **H^live has a conserved budget.**
  - Each night's fixing erases what is held by a known factor, with per-slice constants from 1 week to 2 years.
  - So forgetting is graceful and power-law, never catastrophic.
  - The total diffraction efficiency is bounded.
  - The retention of any fixed trace after n nights without rehearsal is computable in closed form.
- **Person media are separate volumes.** One relationship cannot overwrite another. Whether one relationship's fixings may enter the shared H^live is switch (c).
- **Slow weights** are off by default, anchored when on, and evaluated with the stability-gap protocol (§9).
- **Plasticity is kept:**
  - G is cleared nightly;
  - η depends only on light;
  - A_j's step is bounded around θ^night.
  
  So the online learner cannot lose plasticity the way a single network trained online does (notes/dohare-2024-loss-of-plasticity.md).
- **Monitors:**
  - round-trip fidelity on her own expressions (her own focus quality should stay near its pretrained value);
  - recall cosine on a fixed canary set of probe holograms;
  - mode count;
  - budget use;
  - GEM BWT on Seamless canaries (§9).

---

## 6. Outputs, reflexes, and Claude

### 6.1 Face, voice, timing

**Emission:** x_t = Bψ_t. **Detection:** I^e_t = Σ_λ w_λ |x_{t,λ}|², pooled by a learned non-negative matrix into 256 detector cells, then read out by an MLP (256 → 512 → outputs):
- **face:** 52 ARKit-like controls plus head and gaze, in **human reader space**;
- **voice:** per-utterance prosody targets for Kokoro (rate, which Kokoro takes directly; pitch offset and energy by post-processing; pause lengths). **[open]:** which of these Kokoro af_bella honours without artefacts;
- **timing:** hazards for speaking onset, vocal and nod backchannels, and laugh onset. Each hazard logit is the learned readout plus the MaAI VAP logit for the same event (12.5 Hz, resampled).

**The live mask.** Training targets are reader space. At run time the face controls are projected onto the avatar's renderable row space (today mostly the mouth smile) and clipped to physical ranges and rates. The mask is not a training target.

**Innate reflexes** (fixed source injections w_r, K12):
- startle (blink, brow, still), triggered by the transient detector;
- orienting to a newly present face;
- a small laugh-burst reflex to his laugh onset (a contagion floor; its gain is switch d).

### 6.2 Claude (K9)

**Claude's prompt** is the transcript, the clock, and **at most 3 verbatim lived snippets**. No number, word or label about her state appears in it. The fixed text is the approved constant text (Q36).

**Snippets: Bragg recall of episodes.**
- Each logged episode e carries its key k_e and its transcript span.
- The reconstructions c_e = ρ⁺_{H^live+M_j^fix}(k_e) are cached nightly (32 KB each).
- At his utterance end, the efficiency of each episode under her present field is

$$
\eta_e(t)=|\langle c_e,\ \rho^+_{H^{\rm live}+M_j^{\rm fix}}(\psi_t)\rangle|/\|c_e\|^2 .
$$

- The top 3 above a floor go in verbatim, or none.
- What she is like now decides which past moments with him come back. Claude sees only the moments, not why.

**Drafts: picked by her own likelihood of saying each.** Claude writes K ≤ 4 drafts. Each draft's utterance embedding goes through E to her "saying this" wave w_k, which is returned through her body:

$$
\ell_k=\log\frac{|\langle\psi_t,\ B^\dagger w_k\rangle|^2}{\|\psi_t\|^2\,\|B^\dagger w_k\|^2}\cdot\tau^{-1}+b(\text{length}),\qquad k^*\sim\mathrm{softmax}(\ell)\ \text{or argmax},
$$

- τ and b are trained in S3 (§7) by InfoNCE on Seamless: a person's actual next utterance against other utterances.
- The chosen draft's wave is injected (c_w term) and recorded with her field (step 5), so what she said becomes part of what she was.
- The selection carries at most log K nats per resampled block (K9).

---

## 7. Training spec

### 7.1 Data

**Seamless Interaction** (notes/meta-2025-seamless-interaction.md; research/seamless-interaction.md):
- 4,065 h, 64,739 interactions, 4,284 people.
- Sessions of a median 9 interactions with the same pair, used as "days" in sequence.
- Imitator face codes and FAU exist for V00 (all), and v4 for most of V02. V00 is about 21.5k interactions, roughly 1,400–1,600 h by the mean lengths in the data note [derived, open].

**One-off feature extraction for parity with the live front ends:**
- MediaPipe blendshapes, head pose and gaze from the released video where available;
- prosody (F0, energy, rate, spectral tilt, voicing);
- Mimi codec latents (the grid of Kyutai STT and MaAI VAP);
- utterance embeddings from transcripts.

The reader space is a 64-d face embedding trained to agree across Imitator and MediaPipe on the same frames. Every person is used as "self" in turn: about 290M self-ticks at 10 Hz, of which about 100M have face targets.

### 7.2 Stages and losses (no labels anywhere)

**S1: body and reader** (round trip and sparsity). Features → E → x → F_B(x) = B^†x = s (source code) → Bs → |·|² → readout → features.
- **Reconstruction** of the person's own features.
- **Sparsity and kurtosis** on |s|², so that sources are focal (needed for E1, E2 and capacity).
- **Temporally centred SIGReg** on pooled source intensities against collapse (SYNTHESIS 19).
- **Round-trip loss:** a person's own expression, encoded and returned, focuses where their own state was (Q of self ≈ 1).

**S2: the resonator.** The full cavity of §1.3, with online recording, erasure, needs from their innate dynamics on the streams, person media and screens, and simulated nights between a session's interactions (fixing, clearing). Backprop through time over 60-s windows, with state carried across a whole session without gradient.
- **L_self:** predict her own future reader-space face, prosody, onsets and backchannels at +0.2, 1 and 4 s, from detection of the cavity rolled forward with inputs masked after t.
- **L_know (knowing him):** predict his next reader-space features at +0.2, 1 and 4 s, as B·f̂ detected by **her own** readout. Gradients reach the media rates, B and E. No output of hers is trained toward his expressions; this loss trains her expectation of him.
- **L_turn:** VAP-style 2-s future voice activity of both (as a floor).
- **L_sparse and SIGReg** carried over from S1. The round-trip loss is kept at a low weight.
- **Fixed-medium pretraining:** H^pop is trained as parameters, initialised by streaming 5 % of Seamless through the recording rule.
- **Temperament:** a 32-d participant embedding generates Π₀ (one per Seamless participant).

**S3: the draft-likelihood head.** τ and b trained by InfoNCE over utterances, with the coherent overlap as the logit (small).

**Pump identification [open].** Seamless interactions are minutes long, and the bond deficit barely moves within one. The support of Π_b is innate (w_a) and its spectral profile is learned. κ_b is fitted on sessions in sequence (9 interactions, about 30 min), where deficit and intake vary most. It may stay weakly identified. The fallback is to fit it on randomised timing events through the instrument (Report 24 §3.5 item 9).

### 7.3 Sizes and compute

**Per tick, forward:**
- 4,096-point 2-D FFTs: about 0.25 MFLOP each;
- media reads: (2S+2) FFTs per medium: G 66, H 130, M 34;
- B forward and return: 2 × 16 screens;
- writes: about 70 FFTs;

for about 370 FFTs per line, × Λ = 8 lines, × 2 round trips ≈ **1.5 GFLOP**. Encoders, readouts and the rest come to about 0.05 GFLOP.

**Training at about 3× forward:**
- about 4.5 GFLOP per self-tick, so about 1.3 × 10¹⁸ FLOP per epoch;
- at an effective 15 TFLOP/s on an A100 (batched FFTs at 256 sequences × 8 lines; CUDA graphs for the per-tick kernel chain), **about 24 A100-h per epoch**;
- 3 epochs plus about 1.3× recompute (reversible propagation, checkpointed media): **about 95 A100-h** for S2.

**GPU:** 8 × A100 80 GB at about $1.79 per GPU-hour (RunPod Secure, notes/gpu-cost-and-mac-inference-2026.md [catalog]). H100 SXM at $3.99 is an alternative if FFT throughput favours it.

| Item | A100-h | Cost |
|---|---|---|
| feature extraction (one-off) | | about $300–600 (the figure used for B3, Report 24 §3.6) |
| S1 | about 10 | about $18 |
| S2 | about 95 (wall clock about 12 h on 8 GPUs) | about $170 |
| S3 | about 5 | about $9 |
| **one full run** | **about 110** | **about $200**; **$600 if** sequential-step efficiency is 3× worse, as CB2 found for B3 |
| sweep: 6 configurations at ¼ data (S, Λ, N = 32² vs 64², Kerr on/off, ε_I, coherence floor) | about 165 | about $300–900 |
| 3 seeds of the chosen one | | about $600–1,800 |
| **programme** | | **about $1.4–3.9k** (exceeds "tens of dollars"; switch i) |

**Cheaper variant:** N = 32×32 and S halved cuts compute about 6–8×. One run then costs about $30–80, with capacity per volume halved and a coarser source plane.

---

## 8. Inference on the M1 Pro

| Item | Estimate (unmeasured) |
|---|---|
| parameters | about 6M own + about 22M frozen sentence encoder [mem] |
| resident memory | state < 10 MB per person; weights < 150 MB; caches about 20 MB; **about 0.3–0.5 GB in all**, against the ~3 GB budget |
| per tick (10 Hz) | 1.5 GFLOP. The M1 Pro GPU peak is about 5 TFLOPS fp32 [mem]; at 3–10 % FFT efficiency that is 3–10 ms of compute, plus about 150 kernel launches (depth-parallel media reads; B's 16 screens sequential) at about 20 μs each, about 3 ms. **About 6–15 ms per tick** under MLX. On CPU only, about 60–150 ms: too slow, so the GPU is required |
| at his utterance end | snippet efficiencies (one medium read + ≤ 512 inner products, about 5 ms); K ≤ 4 draft returns plus the sentence encoder (about 5 ms each) |
| night | dreaming over 512 keys, fixing into 32 + 16 slices, re-probe for quarantine: about 10–25 min of GPU, while idle |

**To measure first:**
- MLX batched complex FFT throughput at 64×64 × (8 lines × up to 66 slices);
- p50/p95 ms per tick with the whole stack live (Kyutai STT, Kokoro, VAP, the avatar) and its jitter;
- fp32 drift of media and of the round trip over a simulated month (renormalisation per night);
- conjugate-return fidelity of her own expressions in fp32 (Q of self);
- whether 32×32 suffices (it would cut cost 6–8×);
- the echo residual after acoustic echo cancellation through laptop speakers;
- the instrument's first-stage strength at natural-looking jitter (CB2 on B4 and B5).

---

## 9. Evaluation (information for after a choice; not used to select)

**Published, as published (floor and outside comparison):**
- Full-Duplex-Bench v1, v1.5 and v2: TOR, backchannel frequency and JSD, latency, overlap handling (notes/full-duplex-bench.md).
- The VAP evaluation protocol: zero-shot Shift/Hold, shift prediction, backchannel prediction, Short/Long, with the published metrics (notes/vap-followups-and-turn-models.md).
- Continual learning:
  - GEM's ACC, BWT and FWT on the score matrix R_{i,j}. Tasks are successive Seamless sessions of the same person, and the frozen pretrained model is the FWT baseline (notes/lopez-paz-ranzato-2017-gem-metrics.md).
  - **Continual evaluation** with min-ACC, WC-ACC, WF and WP, to catch a stability gap at each new partner or session (notes/de-lange-2023-stability-gap.md).

**Long-horizon tests from Seamless sessions in sequence:**
- the same pair's 9 interactions as 9 "days" with nights between, on held-out people;
- the improvised repeat-partner graph (195 V00 actor pairs, median 27 interactions each), to separate actor, partner and relationship (K10).

**Design checks specific to CH** (each removable by ablation, Principle 5):

| Check | Prediction | Ablation |
|---|---|---|
| D1 self vs other focus | her own expressions return with Q near 1; other people's lower, and rising over sessions with one partner as A_j and M_j learn | freeze A_j and M_j: no rise |
| D2 coherence-gated binding | the lag spectrum of recorded associations narrows when her spectrum broadens (E4), measured from G's reconstructions | replace τ_{c,t} by a constant: no dependence |
| D3 exact zero | with all D ≤ z, outputs after τ_cav equal the need-ablated model's exactly | — |
| D4 erasure and re-entry | episodes recalled in-session persist; unrecalled fade at a rate set by Ī | ε_I = 0: no dependence on light |
| D5 budget | power-law retention over simulated months; BWT on canaries within a stated bound | single erasure constant: exponential retention |
| D6 novelty filter | V_t peaks at expectation violations in Seamless (an abrupt topic or turn change) | remove M_j and G reads: V_t = 1 |
| D7 partner use | shuffled-partner Δ_User > 0 (SYNTHESIS 21); sufficiency RHG → 0 (SYNTHESIS 20) | |
| D8 beat | co-lasing supermodes make output alternations at the beat frequency | collapse to one line: none |
| D9 intake | his idiosyncratic smile feeds the bond weakly in session 1 and more once A_j learns, with switch g = g1; never under g0 | |

**Live, with the operator** (what the design predicts):
- **Early sessions:** his own way of smiling returns partly as speckle, so contagion is weak. Over weeks it focuses (A_j and M_j learn him), and she "gets" his smile.
- **After days apart:** the bond field rises in the shape of what he relieved. Her field lases on recalled him (re-entry), and her bids and timing change.
- **At reunion:** intake drives D_b below z_b, the pull stops exactly, and the pumped modes ring down.
- **When agitated** (broadband), she links only what is immediate. **When calm**, she connects what he said a minute ago to now.

**Inside the learned state** (inspected, never shown to her or to Claude): supermodes and their outputs under steering; spectra and τ_c; Q, |γ| and the phase of γ; recall gain per medium; need fields as images over her source plane; the H^live budget.

---

## S. Switches for Report 24 §7 (not decided here)

| § | Switch | Settings and what each does in this design |
|---|---|---|
| (a) laughed with at her own joke | s_echo, s_ans in e^ns | s_echo = 1 always: same-channel echoes within 1.5 s are removed. s_ans = 0: his answers to her bids are removed, so only his spontaneous warmth feeds. s_ans = 0.5: CB1's proposal. s_ans = 1: answers feed fully. Under any setting the rate identity (4.3 Claim 2) holds: s_ans changes the speed of satiation, not its ceiling |
| (b) liveness | L_t | **b0:** L = 1 (a recording or television of him feeds). **b1:** L = max(f_live, coherence of his residual with her code ξ over 60 s), floor f_live = 0.3. **b2:** strict; L = 0 unless the coherence exceeds a threshold, with a per-person prior that a known, present partner is live until evidence says otherwise |
| (c) one relationship changing who she is with everyone | fixing destination | **c0:** person episodes fix only into M_j^fix. **c1:** also into shared H^live, at a rate that hardens slowly with relationship age (CB1). Independently, **undo last night** on or off |
| (d) a stranger's warmth | stranger gain s_str on R_t for partners with fewer than 3 sessions; laugh-reflex gain | s_str = 0 (strangers never feed), s_str = 0.2 (a small floor), s_str = 1 (as known partners). Intake works through her own body, not correlation, so a stranger can feed whenever s_str > 0 |
| (e) hurt | χ and a cap-change term | **e0:** cold signals (focus on her withdrawal sources) only speed the leak, within χ ≤ χ_max. **e1:** rejection also raises ι_max for that person (attachment realism or pathology, CB3). Neither is chosen |
| (f) anticipating lack while sated | dead zone on predicted deficit | **f0:** the predicted bond deficit (from ρ⁺ of clock-keyed traces) passes the same dead zone, so a sated agent is not coloured. **f1:** a bounded exception, with predicted deficit pumping at κ_f ≤ 0.2 κ_b |
| (g) complementing relationships | B_int in the intake path | **g0:** B without A_j (only signals that focus on her sources through her untrained-for-him body feed; his non-smile can never feed). **g1:** B ∘ A_j (his idiosyncratic warmth counts once learned). Since A_j is unitary and trained only by sharpness, g1 cannot map a non-smile onto her smile sources unless that is how he reliably expresses. **[open]** whether that can happen in a complementing pair |
| (h) deployed temperament | Π₀ | the population-mean embedding; one chosen Seamless participant; or a neutral below-threshold landscape. To be chosen by the operator |
| (i) budget | N, S, Λ | full: about $200–600 per run; cheap variant N = 32²: about $30–80 per run |
| (j) fallback | | if the resonator fails to train, CH survives as a layer: the conjugate return as the partner-reading route inside B3, B4 or A8, and the budgeted fixed medium as B3's consolidation store. Order is the operator's |
| (k) deletion | exposure log | **k0:** subtract an episode's recorded increment from G and M^fast exactly (linear recording; increments logged until the night). **k1:** also re-derive H^live and M^fix by replaying the night's fixing schedule without it (possible because fixings are logged as (key, exposure)). In either case gratings already fixed months ago are removed only approximately |

---

## 10. What is open

1. **Whether person-to-person differences are close to a phase screen in reader space** (A_j). If not, the per-person channel needs a few screens with propagation; still unitary, still sharpness-trained, at about 4–8× the cost.
2. **Whether E can do phase retrieval well enough** that the return of a person's own expression focuses (Q of self near 1) on real Seamless data. E1 and E2 are checks on random channels, not on faces.
3. **Capacity in practice:** about S pages per volume. Whether a day's experience fits in G = 32 slices without washing out, and whether sparse source pages give the support-recovery regime, has to be measured.
4. **Pump identification** on minute-long Seamless interactions (κ_b, Π_b's spectral profile). It may stay weakly identified; the fallback is the instrument.
5. **Whether the supermodes and spectra become affective regions at all,** or the cavity collapses to one or two modes (failure mode 5). The steering and probe tests in §2 decide this.
6. **Kerr term:** whether it adds useful dynamics or only instability. Off in one sweep arm.
7. **Prosody control of Kokoro** beyond rate.
8. **The stimulation/curiosity need** is not specified.
9. **Coherence gating depends on phase stability of inputs** (homodyne injection). Whether learned encoders give phases stable enough to record is untested.
10. **The rate identity and exact zero** are arguments on the stated update, not proofs about the trained system's behaviour under all inputs.
11. **Training efficiency** of long chains of small FFTs over sequential ticks on A100s: the main cost uncertainty (×3 range).
12. **On M1:** MLX complex FFT throughput at these shapes is unmeasured; it decides between N = 64² and 32².
13. **Liveness by coherence with her code** needs her code perceptible through a mostly mouth-only avatar. Timing jitter and draft draws carry most of it (CB2's concern for B4 and B5 applies).
14. **Report 24 §7 (a)–(k)** stay open; this design exposes them as switches (§S).
15. **What it cannot express** (for the critics to weigh):
    - **No explicit narrative or event structure:** episodes exist only as keys and gratings.
    - **No representation of his state as his own,** separate from where it focuses in her. What she cannot make she cannot read, except as a speckle remainder.
    - **Within-turn verbal content** reaches the state only as utterance embeddings and Claude's words.
    - **Hours-to-days anticipation** exists only through clock-keyed recall in the fixed media, not as an explicit time axis.
