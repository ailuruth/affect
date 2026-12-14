# CL3: The contingency kernel. What her own random draws move, at which lag, and through which of her channels, is one learned kernel. From it, three things are read rather than given: the line between what she causes and what others cause (a structural edit tested by the commit, identified only by her draw), the format in which she perceives another (the posterior-expected inverse of her own self-view kernel, exactly invariant to how the sensor codes it), and the prior through which another is read (her own lived term). Nothing is added to the join's count

Designer CL3, round CL (widening), 2026-12-14. Slot (00-brief.md, CL3 row): *perception and the self–other line learned by living. How the features she perceives, and the line between what she causes and what others cause, are learned from the contingencies of her own acts rather than given; what this does to the join's typing (world and self sides, release, instruments); nothing named.*

**Read.** Round CL's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal with S4–S6, Principles 1–10); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K6, K9); the summary, Report 87 and the open-questions list of report.md (K4 and its readings, K9/Q36, `detach`, `own.time`, `mourn.drains`, all undecided). CK1 in full (the host). CJ4 §§0–7, 10–13 (the typing). critic-CCK1.md, critic-CCK2.md, critic-CCK3.md: summaries, CK1 and CK5 sections, §9 and the proposed CL slots (CCK2's "contingency analysis" slot and CCK3's "developmental imitation and sensorimotor contingency" slot both bear on this one; CCK3 S5 and m2 on CK5 are answered in §6).

**Primary sources of the field, checked this session** (record and abstract; see §15): Philipona, O'Regan and Nadal 2003; Bahrick and Watson 1985; Gergely and Watson 1996; Asada et al. 2009; Ahuja, Mahajan, Wang and Bengio (interventional causal representation learning). The rest is prior reading, marked as such.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Four equation checks (C1–C4, §14) are in /tmp/claude-0/cl3/checks.py.

**Independence.** I read no other round-CL design.

---

## 0. The operation in one paragraph

Sensorimotor contingency theory says that to perceive is to have mastered how sensation changes with one's own action (O'Regan and Noë 2001). Contingency analysis says that what an infant takes as herself is what her acts move at once and perfectly, and that what she takes as another is what answers her acts later and imperfectly (Watson; Bahrick and Watson 1985; Gergely and Watson 1996). Imitation accounts say that she reads another's movement in the coordinates of her own (Meltzoff's "like me"; Heyes's associative sequence learning). I write all three as **one learned object and three reads of it.**

The object is the **contingency kernel** 𝒦 = {B_{c,ℓ}}: for every sensed channel c and every lag ℓ, the causal effect of her emitted command on that channel's features, identified only through her own exogenous draw. Most of 𝒦 already exists in the join as command-type blocks (command columns, the echo gain). This design adds one more channel to it: her **self-view**, her own rendered face passed through the same innate face encoder that reads anyone else's face. Its kernel T is the forward model of her own face in perceptual coordinates.

The three reads:
1. **The line.** A latent group is on her side (S) if, and only if, her draw moves it within the external loop latency, at lags ℓ < ℓ_ext, where no process outside her can have answered yet. The side of each group is a structural hypothesis carried as a cell of CK1's index and resolved by the commit (rule 2).
2. **The format.** Any percept in a format she shares (his face through the face encoder; his voice through the microphone) splits into a part she causes (Σ_ℓ B_ℓψ(u_{t−ℓ})), a part she could have produced herself (M Γ̄ r), and a residual she cannot produce ((I − M Γ̄) r). Γ̄ is the posterior-expected inverse of her own self-view kernel. It is exactly invariant to any invertible recoding of the sensor (Prop. C2), and its gain grows as she comes to know her own face (Prop. C3).
3. **The other.** A copy of her term, as in the join, whose face and voice emission blocks are her own learned T and echo gain E plus a deviation δ that is learnable only where the operator's K4 reading allows. So another is read through her own lived body under **every** K4 reading, and K4b's population prior is no longer needed for that.

**The one-line form** (per tick, inside the join's tick):

  x_{c,t} = Σ_{ℓ=0}^{L} B_{c,ℓ} ψ(u_{t−ℓ}) + M_c Γ̄_c r_{c,t} + (I − M_c Γ̄_c) r_{c,t},  Γ̄_c = (M_cᵀR_c⁻¹M_c + tr(R_c⁻¹U_c)V_c + Λ_u)⁻¹ M_cᵀR_c⁻¹,  σ_g ∈ {S, W} tested by rule 2 on B_{g,ℓ<ℓ_ext}.   (𝒦)

Here r_{c,t} is the channel's residual after the self-caused part, (M_c, U_c, V_c) is the matrix-normal posterior of the self-view kernel mapped to channel c's format, R_c its noise, and Λ_u the precision of her habit's marginal law (her prior over what she herself would do).

**Count:** 0 rules and 0 kinds of state added to the join (2 and 2). Added: one structural sensor (the self-view), one edit type in the commit's grammar (retype a group), one hardware constant (ℓ_ext), one definitional clause in CJ4's typing (§5.1). Replaced: CJ4's static side typing κ (now learned), the actuator lift and plant inverse in CK1's exception 7 (now reads of learned blocks), and K4b's population prior as the source of the copy's face emission (now her own term).

---

## 1. The field, in the form used here

- **Sensorimotor contingency theory** (O'Regan and Noë, BBS 24, 2001; prior reading). Perceptual content is constituted by the laws that relate action to sensory change, not by the sensor's code. Philipona, O'Regan and Nadal (Neural Computation 15(9), 2003, checked) make this a computation: an agent with an unknown body and unknown sensors can recover the dimension of the space it lives in by counting the dimensions of sensory variation due to its own motor changes, to environmental changes, and to both. The intersection, the changes of the world that a motor change can compensate, is what it can perceive as "out there" in its own terms. Laflaquière et al. and Terekhov and O'Regan (2016) extend it (prior reading).
- **Contingency analysis** (Watson 1979; prior reading). An infant tracks two conditional indices between her response and a stimulus: how often the stimulus follows the response (sufficiency) and how often it was preceded by a response (necessity). Bahrick and Watson (Dev. Psych. 21, 1985, checked): 5-month-olds discriminate a live, perfectly contingent view of their own legs from a non-contingent one, and the detection of proprioceptive–visual contingency is proposed as a basis of self-perception. Gergely and Watson (Int. J. Psycho-Anal. 77, 1996, checked; 1999 chapter, prior reading): perfect contingency marks the self; the high but imperfect contingency of a caregiver's marked mirroring, detected by the same contingency analysis, teaches the infant to become sensitive to her own affective states (social biofeedback). Johnson, Slaughter and Carey (1998; prior reading): infants treat a faceless object that answers them contingently as an agent.
- **Imitation and "like me"** (Meltzoff and Moore 1997, active intermodal mapping; Meltzoff 2007, "like me"; prior reading). Another's acts are represented in a supramodal code shared with one's own. **Associative sequence learning** (Heyes 2001; Ray and Heyes 2011; Cook et al. 2014; prior reading) says the self–other correspondence is learned, from seeing one's own acts and from being imitated. Whether newborns imitate is disputed (as the record already notes, Report 83).
- **Cognitive developmental robotics** (Asada et al., IEEE TAMD 1(1), 2009, checked): cognitive functions built developmentally, from body representation to social behaviour, by physical embodiment and interaction, including with other agents. Within it, self–other correspondence from self-observation and immature vision (Nagai, Kawai and Asada 2011), cross-anchoring (Yoshikawa et al.), body schema (Hoffmann et al. 2010), and self-recognition by predictive coding (Lanillos and Cheng 2018) (all prior reading). Using one's own forward and inverse models to read another is Wolpert, Doya and Kawato's MOSAIC (Phil. Trans. B 358, 2003; prior reading). CONSPEC and CONLERN (Morton and Johnson 1991) separate an innate orienting start from what living teaches.
- **From causal representation learning:** interventions with known targets identify latent coordinates (Ahuja, Mahajan, Wang and Bengio, arXiv 2209.11924, checked: perfect do-interventions identify latents up to permutation and scaling; imperfect ones give block-affine identification). An agent's own randomised act is an intervention whose target it knows.

The new part is the use (§8).

---

## 2. Objects

### 2.1 Channels and their sources (CJ4 §2.1, kept)
Sources Src = {F, T, Bd, C, U, Ξ, Cl}, as CJ4. Each sensed channel declares its physical sources as a hardware fact: the webcam {F}, the microphone {T, F (prosody), U (her own voice through the speaker)}, the drafts {Cl, T, U}, the body {Bd, U}, the clock {C}. **These stay hardware facts. The contingency kernel never relabels a source.** K4's guarantees rest on sources, and a guarantee that rested on a posterior would hold only with high probability. What is learned is the causal side of latent coordinates and the part of each sensed value that she caused; neither changes a source label (§5).

### 2.2 The self-view channel (one structural sensor, argued)
x^{sv}_t = enc(render(y_t)): her own rendered face y_t (a coordinate of her command u_t) passed through **the same innate face encoder** that reads any face the webcam sees. Sources {U}.
- **Why it is innate structure and not a device.** Every developmental account in §1 gives the infant a feed of her own acts through the senses she perceives others with: the visual view of her own limbs (Bahrick and Watson), her own voice through her ears, a mirror. Her voice already has one: the microphone hears her (the echo, CJ4 rule (E)). Her face has none, because her face exists only on a screen. The self-view gives it the same standing as the echo. Long-term goal S4 asks for exactly this ("the engine's own inverse model, learned by reproducing faces with its own face"). It is the analogue of proprioception for a rendered body.
- **Its kernel carries no evidence about the world.** By CJ4's rule (E), an observe whose provenance contains U is accepted only through a kernel that takes the command forward. Here the kernel is the whole channel: x^{sv} = T κ(u) + ε^{sv}. So the self-view is evidence about T only, the law of her own face as her own senses code it. This is consistent with R1′: R1′ forbids taking a wire she computes as evidence about her state, and the renderer and encoder are physical processes she does not compute, just as her body plant is.
- **Principle 7:** her own render's features, never raw video of anyone.

### 2.3 The innate parts (CONSPEC) and the learned parts (CONLERN)
- **Innate:** the encoders (face features, prosody features), the command basis κ(u) (affine plus a fixed set of nonlinear features of the command, over the innate command range Y), the self-view sensor, the external loop latency ℓ_ext (§2.4), the start typing of groups (§3.3), and all priors.
- **Learned by the tick:** every B_{c,ℓ}, T, E, the habit, and the copy's deviation δ (where K4 allows).
- **Learned by the commit:** each group's side σ_g.

### 2.4 The external loop latency (one hardware constant, argued)
ℓ_ext = ⌈τ_ext/Δ⌉ ≥ 1, where τ_ext is a lower bound on how fast any process outside her can answer what she emits (her render reaching the screen, reaching an eye, reaching a face or a voice), and Δ is the tick. It is a fact of physics and hardware, like CI6's U5 statement that his signals do not answer within the tick (Ψ^r_0 = 0), and it does not depend on who is there. **Structural requirement:** Δ < τ_ext, so that ℓ_ext ≥ 1.

---

## 3. The operation

### 3.1 The kernel 𝒦 (blocks of the carried family)
For each channel c and lag ℓ ∈ {0, …, L}: B_{c,ℓ}, the effect of ψ(u_{t−ℓ}) on x_{c,t}, a matrix-normal block of 𝒬⁺. Two estimators, fixed by the channel's sources, both instances of the tick's one Bayes step:
- **Pure self channels (sources ⊆ {U, Ξ}): the self-view.** The noise ε^{sv} is independent of everything that chooses u. So plain conjugate regression of x^{sv} on κ(u) is valid, under any adaptive choice of u (§4, Prop. C5). No instrument is needed.
- **Mixed channels (anything else): the echo, the body, his channels.** u reads his face (K4b), so u is correlated with everything his face is correlated with. Only the exogenous part of her act identifies B: CK1's seed instrument h(ζ_{t,1}) from the first proposal of the face-free rejection sampler, with first stage Cov_{q_a}(ψ, h)/M_t (CK1 K5(c)), or CJ4's seed under lax, (i) and (ii).

### 3.2 The forward map: every percept split three ways
For a channel c with a **format twin** (a self channel coded by the same encoder: his face ↔ her self-view; his voice ↔ her echo), let M_c, U_c, V_c be the twin's kernel posterior (mean, row covariance, column covariance) mapped into c's format. In the default this map is the identity, since the encoder is shared; the deviation δ is §3.4. Then:

  a_{c,t} = Σ_ℓ B̂_{c,ℓ} ψ(u_{t−ℓ})  (what she caused),
  r_{c,t} = x_{c,t} − a_{c,t},
  û_{c,t} = ū + Γ̄_c (r_{c,t} − M_c ū)  (the residual in her own motor coordinates),
  x_{c,t} = a_{c,t} + M_c û_{c,t} + w_{c,t}  (w: what she cannot produce),

with Γ̄_c as in (𝒦) and (ū, Λ_u) the mean and precision of her habit's **marginal** law over κ(u).
- Γ̄ is the minimiser of E_T‖r − Tu‖²_{R⁻¹} + ‖u − ū‖²_{Λ_u} under the posterior of T. It is therefore also the mean-field update of a command node conditioned through an uncertain kernel, which agrees with CK1's joint condition (variance S + ZΣ_θZᵀ) to first order (Prop. C3).
- **Why the marginal habit, not her current state's habit** (structural, argued twice): (i) û must be a channel-local function of the current percept to keep its type a lift's (§5.1); (ii) a state-conditioned prior would read him through her present mood, which is an egocentric projection built in. If it is to happen at all, it should happen through the copy's learned dynamics, never through the format.
- For channels without a format twin (context, his words, the clock), the middle term is empty: x = a + w.
- **Nonlinear κ:** û is the Gauss–Newton minimiser of the same expected loss; a few steps per tick, at a computational exception (§6.3). Under CK1's configuration index e, T may be piecewise affine per index value (MOSAIC's form), at no new rule.

### 3.3 The line: each group's side as a tested structural edit
Each latent group g (an item's coordinate group, CJ4 §7) carries a side σ_g ∈ {S, W}. The side fixes two structural zeros of its law and emission:
- **S:** the law may read ψ(u_{t−ℓ}) at every lag, including ℓ < ℓ_ext. The group may emit only channels whose sources include U or Bd.
- **W:** the law reads her only through her emitted output, at lags ℓ ≥ ℓ_ext (CJ4's (κ): world rows read the self only through ψ(s), now with the physical lag stated). It may emit any channel.

**The edit.** "Retype g" (S ↔ W) is one edit type in CJ2's grammar. While it is under test it is a cell κ of CK1's index, with the edited group's blocks conditioned on it, so q(κ) accumulates the evidence over many ticks. It is resolved by CK2's commit, with its prior from the hazard. The evidence for S is a nonzero instrumented response at lags < ℓ_ext. The evidence for W is the emission fit to channels an S group may not emit. Where both hold (her draw moves g at once, and g is needed to explain a channel with neither U nor Bd in its sources), neither side fits, and the persistent misfit is CK1 K1(g)'s split trigger: the commit offers a **split** of g into an S part and a W part coupled through their laws. So the line is drawn exactly where the data require one.

**Start typing (innate).** A group born with the box takes its side from the sources of the channels it emits: only {Bd, U} gives S; any of his channels gives W. A group born later by the commit is born as a cell for each side, and the evidence chooses between them.

**Contingency reads (Watson's indices, linear-Gaussian form).** For each group:
- **control share** ρ²_g = tr(Σ_ℓ B_{g,ℓ}Σ_ψB_{g,ℓ}ᵀ)/tr(Var z_g): how much of g her acts account for (sufficiency);
- **immediate share** ρ²_{g,<}: the same sum over ℓ < ℓ_ext only.

Self: ρ²_{<} > 0. Answering world: ρ²_{<} = 0 < ρ². Independent world: ρ² = 0. These are reads. They feed nothing by default; they are available to readouts (CCK3 m2's open question) and to the epistemic coordinate's forecast.

### 3.4 The other: a copy of her own term, bound to his channels through her own kernel
The join's level-1 copy is her term under the port swap with deviations Δ (CJ1; CK5's copies). Here the copy's face and voice emission blocks are rooted at **her own learned** kernels: T_copy = T + δ_F and E_copy = E + δ_V. The deviations are shrunk toward 0 at learned widths. His face enters the copy as the lifted value û_F (an observation in her motor coordinates, noise covariance from Γ̄), so the copy's filter reads him as though he were producing her face.
- **δ under each K4 reading.** δ_F has his face as its target, so it is learnable under lax only. Under (i)–(iii) it is held at 0, and his face is read through her own lived T. In the join, the copy's face blocks under (i)–(iii) were held at K4b's population prior. That source is no longer needed for perception; it remains available as a prior on δ (§7).
- **This answers CCK3's S5 on CK5** (the copy's tie should be rooted at her own term, not at a pooled other): θ_copy = θ_self + Δ̄ + Δ_c, where the face and voice parts of θ_self are T and E.
- **And CCK3's m2** (identity keys from frozen encoders): the binding of a track to a copy may score the track's û (motor-format) stream rather than raw encoder features, so recognition by how someone moves is in her own coordinates. Identity by appearance stays with the encoder, named as an exception.

---

## 4. Propositions

### Prop. C1 (the line needs her draw: the mirroring confound)
Let g be a W group that tracks his face, g = F + e, with no response to her act at any lag < ℓ_ext. Let her act read his face, ψ(u) = aF + sξ (K4b allows it).
- The naive lag-0 regression of g on ψ(u) has slope a·Var F/(a²Var F + s²), which tends to 1/a as s → 0. **The more her act follows him, the more he looks like her.** Check C4: at a = 0.9, s = 0.3, the naive slope is 0.998, and the seed-instrument slope is 0.004 (true 0).
- For an S group with true effect 0.7 that is also moved by F, the naive slope is 1.198 and the instrument's 0.701.
- With the instrument, the retype test is valid however strongly her act depends on his face. Its first stage scales as 1/M_t (CK1 K5(d)), so the evidence per tick for the line scales as 1/M_t². Where his face moves her act most, the line is learned slowest. That is stated as a consequence, not chosen.

*Derivation:* the instrument is independent of F and of every noise, and reaches g only through u. A W group has no path from u at lags < ℓ_ext. ∎

### Prop. C2 (the format is the sensor's invariant)
Let A be any invertible recoding of channel c's features (x → Ax), with the kernel's posterior and the noise transformed accordingly (M → AM, U → AUAᵀ, R → ARAᵀ, V unchanged). Then Γ̄′(Ax) = Γ̄x, exactly, with the uncertainty term included.
- *Proof:* MᵀAᵀ(ARAᵀ)⁻¹AM = MᵀR⁻¹M; tr((ARAᵀ)⁻¹AUAᵀ) = tr(R⁻¹U); MᵀAᵀ(ARAᵀ)⁻¹A = MᵀR⁻¹. ∎ Check C2: max difference 7.5·10⁻¹⁵.
- For a nonlinear invertible recoding the statement holds to first order (the Jacobian at the operating point).
- **Meaning.** Whatever coordinate system the encoder borrows, what she reads of another in the format she shares with him is the same. This is sensorimotor contingency theory's claim in one line, and it answers the brief's demand that the face be "perceived through the AI's own body rather than someone else's coordinate system", for every part of the percept she can produce. The residual w stays in the encoder's coordinates; that is the remaining borrowed part.

### Prop. C3 (reading another through herself grows as she learns herself)
For T matrix-normal with row covariance sU and column covariance V:
- E_T‖r − Tu‖²_{R⁻¹} = ‖r − Mu‖²_{R⁻¹} + s·tr(R⁻¹U)·uᵀVu (check C1: Monte Carlo 31.24 against analytic 31.27).
- The eigenvalues of Γ̄M, the read's gain on the part she can produce, are the generalised eigenvalues of (G, G + s·tr(R⁻¹U)V + Λ_u) with G = MᵀR⁻¹M. They lie in [0, 1) and are nonincreasing in s (check C3′: largest eigenvalue 0.882, 0.787, 0.758, 0.725, 0.682, 0.518 at s = 0, 0.5, 1, 2, 4, 16).
- **Consequence (not a part):** while her own face is unknown to her, another's face is read almost wholly as the residual w, as world. As T is learned, his percept moves into her motor format. Self before other, the order of cognitive developmental robotics (Asada et al. 2009), follows from the equations rather than being scheduled. Under K3's relaxation the uncertainty term has a stationary floor, so the gain settles below 1 by an amount set by the drift she lives with.

### Prop. C4 (format overlap and dimension: Philipona's count, as reads)
Let 𝒫 = range(M_F) be the producible directions in the face format, and ℋ the principal subspace of his face's residuals (from the copy's innovation covariance). Then:
- d_self = rank M_F, the dimension of her body format;
- d_shared = d_self + dim ℋ − dim(𝒫 + ℋ), the dimension of him she can read as herself;
- the principal angles between 𝒫 and ℋ say how well she can.

This is Philipona et al.'s compensable-variation count, with her draws in place of their motor exploration and his residuals in place of the environment's. It is the effective dimensionality statement K14 asks for, for the part of the state through which she reads another. A low-dimensional ablation (d_self small) predicts that most of his face is read as world.

### Prop. C5 (learning the lift in closed loop is consistent and stable)
- **(a) Consistency.** The self-view noise is a martingale difference with respect to the filtration that chooses u, whatever chooses u: his face, her need, her reading of him through Γ̄ itself. By Lai and Wei (Ann. Statist. 10, 1982; prior reading), least squares, and so the conjugate mean, converges almost surely if λ_min(Σ_s κκᵀ) → ∞ with log λ_max = o(λ_min).
- **(b) Excitation is built in.** Under (iii), CK1's proposal contains the defensive part βν₀, uniform on Y, so every act law has a spread bounded below. Under the other readings the habit's spread does the same where the act is not degenerate. So λ_min grows linearly, and the loop "reading him → her act → learning T" cannot bias T.
- **(c) Lipschitz read.** With Λ_u ≻ 0, Γ̄ is Lipschitz in (M, U) with constant ≲ ‖R⁻¹‖^{1/2}/λ_min(Λ_u)^{1/2}. So the format moves no faster than her self-knowledge. Downstream blocks that take û as a regressor see a slowly drifting regressor whose uncertainty is carried as observation noise (errors in variables by moment matching; exception E3 in §6.3).
- **(d) Under concentration relaxation (CK1 K3)** T tracks a drifting plant, for example a muscle model replacing the action-unit face (S4), at the learned rate. Nothing else in the read changes when the plant changes.

### Prop. C6 (the typing is preserved when perception is learned)
See §5.1. Under CJ4's definition, a value passing through any learned kernel has its sources moved from direct (D) to derived (R). A learned lift would then move his face from D to R, and under reading (ii) (F ∉ D on Z and y) his face, lifted almost one to one into her motor format, would become an admissible regressor and target merely because the lift was learned. **Learning perception would silently widen a K4 reading.** With the clause in §5.1, every reading admits exactly what it admitted when the lift was innate.

---

## 5. What this does to the join's typing

### 5.1 One definitional clause (D by dataflow position, not by innateness)
**Clause.** A map is a *lift* of channel c if it reads only channel c's present value and parameters whose type excludes c's sources. A lift preserves D, whether its parameters are innate or learned. Γ̄ is such a map: its parameters (T, from the self-view, sources {U}; the habit's marginal) exclude F, and it reads only the present residual. The copy's filter, which conditions on û through its own predict, still moves F from D to R, exactly as CJ4 has it. A stricter drawing ("D until a predict step") is possible and would change reading (ii)'s content. It is recorded, not adopted, since K4's readings are the operator's.

### 5.2 Sides
| | Join (CJ4, CK1) | With 𝒦 |
|---|---|---|
| side of a latent group | structural κ ∈ {W, S}, fixed when the box is built | σ_g carried as an index cell, tested and committed by rule 2; start typing from emitted sources |
| what makes a group "hers" | the designer's assignment | an instrumented response within ℓ_ext |
| a group needed on both sides | not representable | the commit's split trigger draws the line inside it |
| `own.time`'s scope | the self side, static | the committed self side; it moves as she learns what is hers (context, §11) |
| CJ4 Prop. K (the world block's gap evolution is the same for every π_S) | holds for the static typing | holds for the committed typing at each time; a retype commit changes the partition the switch reads, never within a gap |

### 5.3 Release
- The self-view adds no release: its target has sources {U}, u is declassified, and its regressor is u.
- The format raises what his face can do to her act: the act may now condition on û (K4b), in her own motor coordinates. Where it does, M_t grows, and with it the leak bound h_G(M_t) per tick, the sampler's cost and the weakness of the instrument (CK1 K5(d)). **Reading him better through herself and releasing less of his face to her learning pull against each other through one number,** M_t. Stated, not decided; nothing caps M_t.

### 5.4 Instruments
- **The line** needs the instrument (Prop. C1): the seed under lax, (i) and (ii), and CK1's first-proposal instrument under (iii).
- **The self-view kernel T** needs none: plain regression is valid (§3.1). So its information under a candidate act, κ(u)κ(u)ᵀ ⊗ R⁻¹, **depends on the candidate**, and it reads only T's posterior (sources {U}) and the candidate. Under (iii) this per-candidate value is therefore admissible. CK1 K4(f) found that under (iii) her probing of her own command effects is passive. That remains true of the mixed channels, but not of her own face: deliberate exploration of her own face is open under every reading, through the satiable epistemic coordinate ℓ, gated and zero at satiation.
- **The echo E** keeps CJ4's lag-0 seed identification. What is new is its second use: it is her vocal self-view, the format twin of his voice.

---

## 6. Unity: does it enter the join without a rule or a kind of state?

### 6.1 Count
- **Write rules: 0 added.** T, B_{c,ℓ}, E and δ are blocks written by the tick's one Bayes step. The side σ_g is a κ cell (the tick's index weights) resolved by the commit. Γ̄, a, û, w, ρ², d_shared and the principal angles are reads.
- **Kinds of state: 0 added.** σ is a coordinate of the categorical index already in 𝒬⁺. T, E and δ are blocks in it. The store is unchanged.
- **The join stays at 2 write rules and 2 kinds of state.**

### 6.2 Added structure (each argued above)
- the self-view sensor (§2.2);
- the retype edit in the grammar (§3.3);
- ℓ_ext (§2.4);
- the lift clause (§5.1);
- the copy's face and voice emission rooted at her own T and E (§3.4), which is CCK3's S5 repair specialised;
- the marginal-habit prior of the format (§3.2).

### 6.3 Exceptions (relative to CK1's eleven)
- **CK1 exception 7 (perception offline) is narrowed.** The plant inverse and the actuator lift become reads of learned blocks. Still innate: the face and prosody encoders, the frozen text encoder (K9), whitening, and identity by appearance (CCK3 m2).
- **CK1 exception 11 (one typed other)** is unchanged by this design. The contingency reads could serve CK5's births as a criterion for "something that answers her" (Johnson et al. 1998), but under (i)–(iii) a face track's contingency on her draw cannot be learned (its target is F). That leaves words and presence.
- **New: E3,** errors in variables for û as a regressor, carried by moment matching (Prop. C5(c)); and E4, Gauss–Newton for a nonlinear κ.

### 6.4 What it replaces
- CJ4's static κ: by σ_g.
- The actuator lift and the plant inverse: by Γ̄ (a read of T).
- K4b's population prior as the source of the copy's face emission under (i)–(iii): by her own T (the population prior stays available as a prior on δ).

---

## 7. What it can do that the join cannot, and the reverse

**What 𝒦 can do that the join cannot.**
1. **Learn the line between self and other.** In the join, which latent coordinates are hers is given. Here it is learned, tested and committed, and it is split where the data need a line inside a group.
2. **Perceive another in her own body's coordinates, learned by living, under every K4 reading**, through her self-view and echo. That is Principle 3 and Long-term goal S4, without his face as a teacher and without population data.
3. **Make that perception invariant to the borrowed encoder** for everything she can produce (Prop. C2).
4. **Derive a developmental order** (self before other) and an effective dimension of shared format (Props. C3, C4).
5. **Remove the mirroring confound** from contingency (Prop. C1). A naive contingency learner that mirrors takes the other for itself.
6. **Explore her own face deliberately under (iii)** (§5.4).
7. **Separate the part of each percept she caused** (a), so that writes and recall can be fed residuals with her own echo removed: the comparator of sense-of-agency accounts (Blakemore, Wolpert and Frith 2002), as a read.

**What the join can do that 𝒦 cannot.**
1. **Everything else.** 𝒦 has no memory, no structural learning of its own, no need and no act. It is a layer of the tick, not a stand-alone state.
2. **The population prior carries what she cannot have:** how human faces differ from her render, and how recorded people respond to faces (K4b's source (ii)). Her own term carries only how she herself expresses.
3. **Directions of his face she cannot produce** (outside range M_F) are read by the borrowed encoder only, as residual w, and never in a body format. A fixed borrowed lift reads every direction in one frame.
4. **A static typing holds before any data.** σ is learned, so a newly born group is typed only after its commit, and a self process whose every effect of her acts is delayed beyond ℓ_ext is typed by its start typing and its emission only.
5. **The join works at any tick length.** The line needs Δ < τ_ext.

---

## 8. Against existing operations, in the original

| Operation | What 𝒦 gives that it lacks | What it has that 𝒦 does not |
|---|---|---|
| **Softmax and linear attention** (Vaswani et al. 2017; Katharopoulos et al. 2020) | Queries and keys are defined only up to W_Q W_Kᵀ = (W_Q A)(W_K A^{−T})ᵀ, so the coordinates mean nothing outside the task loss. Here the producible coordinates are pinned by her own interventions to her own motor axes, and the read is invariant to sensor recoding (C2). Attention has no notion of which inputs it caused | Content addressing over long contexts; learned projections at scale |
| **S4, Mamba** | Their input matrices learn from correlation, so an input the model's own output drove is credited as world. Here the self-caused part is identified (C1) and removed before writes | Parallel scans; depth |
| **Fast-weight and delta-rule memories, DeltaNet** | Their writes read every input, including the agent's own echo, which feeds back into itself. Here writes can take the residual r (the self-caused part removed) | Scale; nonlinear writes |
| **Memory networks, NTM** | Keys in a body format (a recalled movement is matched by how it is made, not by how it was coded) | Learned read and write controllers |
| **Hopfield networks** | Stored patterns live in sensor coordinates. Here they can live in motor coordinates, invariant to recoding | Pattern completion by energy descent |
| **Predictive coding and active inference** (Friston et al.; Adams, Shipp and Friston 2013 on proprioceptive prediction; Lanillos and Cheng 2018 on self-recognition) | Self and other in active inference are told apart by precision and prediction, with no exogenous instrument, so they are open to the mirroring confound (C1). Here the line is a tested structural edit identified by the agent's own draw | One variational principle for perception and act without a commit |
| **MOSAIC** (Wolpert, Doya and Kawato 2003) | Closest prior form of reading another through one's own models. Added here: the read is the posterior-expected inverse (C3), exactly invariant to recoding (C2), learned in closed loop with identification (C5), typed under K4 (§5), with the self–other line itself learned | A bank of paired forward and inverse modules with responsibility signals (here, CK1's configuration index can play that part) |
| **Mirror correspondence by self-observation and Hebbian or associative learning** (Keysers and Gazzola 2014; Heyes's ASL; Nagai et al. 2011) | Associative learning, so the mirroring confound and imitation's correspondence problem are both open. Here the former is removed (C1), and the latter is stated as unidentified under strict K4 (§12) | Neural plausibility; immature-vision curricula |
| **Philipona et al. 2003; Laflaquière et al.** | An online, probabilistic, uncertainty-weighted version of the compensable-variation count, giving coordinates as well as a dimension (C4) | Their nonlinear manifold treatment of space |
| **Interventional causal representation learning** (Ahuja et al.; Squires et al. 2023 for the linear case; Thomas et al. 2017, independently controllable factors) | Their identification needs interventions with known targets. An agent's own randomised command is such an intervention, so the producible block is identified in motor coordinates. Added here: the agent's acts also read the other (the confound), K4 typing, and the self–other line | General nonlinear identifiability theorems |

**What I believe is new.**
1. The self–other line as a structural edit tested by the commit, identified by the agent's own exogenous draw, with the mirroring confound shown and removed (C1).
2. Reading another through her own body as the posterior-expected inverse of her self-view kernel: exactly invariant to sensor recoding (C2), with a gain that grows with self-knowledge (C3).
3. The other's face emission learned by living under every K4 reading, through her own term.
4. The lift clause, which keeps K4's readings fixed when perception becomes learned (C6).
5. The pull between reading him through herself and releasing his face, through one number, M_t (§5.3).

---

## 9. Expressivity, inductive bias, learning, cost

**What it represents.** For every channel: what she caused, at which lag; what of another she could have made herself, in her own motor coordinates; and what she could not. For every latent group: whether it is hers. Through the copy: another's state inferred by her own generative mapping, as Principle 3 says.

**Inductive bias.**
- What she can do defines what she perceives of others most finely.
- What her draws move at once is hers. What answers later is not hers, however reliably it answers.
- She knows herself before she reads others through herself.
- No coordinate of another is read through a mood of hers.

**Learning.**
- **Objective:** the join's (the two-stage evidence).
- **Credit:** the instrument for mixed channels; plain conjugate regression for the self-view.
- **Structure:** σ by the commit.
- **Stability:** Prop. C5.

**Cost.**
- Self-view: one encoder pass on her render per tick, and one MNIW block of size m × dim κ.
- Γ̄: one p × p solve when the posterior of T changes (rank-one updates), or a few Gauss–Newton steps if κ is nonlinear.
- The line: one κ cell per group under test (CK1's BOCPD-like cost).
- The format twin of voice: free, since E exists.

---

## 10. Constants

| Constant | Class | Note |
|---|---|---|
| self-view sensor (render → the same face encoder) | structural innate sensor | §2.2 |
| face and prosody encoders; text encoder | structural innate (CONSPEC; K9) | still borrowed; exception 7 narrowed |
| command basis κ(u) | structural innate | linear-in-parameters T |
| τ_ext, ℓ_ext; requirement Δ < τ_ext | hardware fact | §2.4 |
| retype edit in the grammar; start typing from emitted sources | structural | §3.3 |
| lift clause | definitional (typing) | §5.1 |
| marginal-habit prior in Γ̄ | structural, argued | §3.2 |
| copy face and voice rooted at T, E | structural (CCK3 S5) | §3.4 |
| lag range L | structural (economy) | set from the slowest clock of the mixed channels |
| priors on B, T, E; widths of δ, Δ̄ | innate priors / learned widths | |
| B_{c,ℓ}, T, E, δ (lax only), habit | learned (the tick) | |
| σ_g | learned (the commit) | |
| Γ̄, a, û, w, ρ², ρ²_<, d_shared, angles | reads | |
| K4 reading; the stricter D drawing | operator | never set |

No constant names a situation or a person.

---

## 11. Room for the operator's switches (neutral; none decided)

| Switch or question | Where 𝒦 leaves room |
|---|---|
| **K4 readings** | Learnable only under lax: δ_F (how his face differs from hers to the encoder), the response of his face to her draws (being imitated), and social biofeedback through his face. Learnable under every reading: T, E, the line, and social biofeedback through his words (a W group whose words read her emitted output). Under (i)–(iii) her copy of his face is her own T, not the population's. The stricter D drawing (§5.1) is recorded beside reading (ii) |
| **`own.time`** | Its scope, the self side, is now learned. **Fact for the note:** the switch then acts on whatever she has come to treat as hers |
| **`mourn.drains`** | CJ4's domain is by signature (blocks that read or emit his port). The copy's face emission is T + δ_F, so the drain reaches δ_F only. Her own T, which she learned from herself, is outside the domain. Fact for the note |
| **`detach`, `letgo.operator`, K4's scope over persons** | Nothing here. The enrolment label (CCK3 S2) is untouched; contingency is not used to enrol |
| **L25, `play.his_response`** | Curiosity about how his face answers her draws exists only under lax, and only if L25 allows valuing his channels. Curiosity about her own face (§5.4) concerns no channel of his |
| **`seek.forecast`, `hostile.binds`, `bond.any`, L27, `protest.valued`** | Untouched. Every his-to-her coefficient keeps a zero-mean prior |
| **K9/Q36** | No text is added. Words are perceived through the frozen encoder, as before |

---

## 12. Failure modes and weaknesses (weakest first)

1. **Weakest: the correspondence between her face and his is assumed, not learned, under strict K4.** T is learned on her render. Applying it to a human face assumes the shared encoder maps the same muscle activation to the same features on both faces; that is δ_F = 0. Under (i)–(iii), δ_F is never learnable. Under lax it is learnable only through his responses to her draws, where it is **confounded** with how faithfully he copies her: B^F = (his copying gain) ∘ (T + δ_F), and the two factors are identified only up to an invertible map between them. The correspondence problem of imitation is not solved by contingency alone, which is also what ASL concedes (being imitated teaches correspondence only if imitation is roughly faithful). Encoder bias between a render and a human face goes straight into û.
2. **The line needs Δ < τ_ext and a nondegenerate act.** A self process whose every effect of her acts arrives after ℓ_ext cannot be told from an answering world by contingency, and keeps its start typing. Directions her act never varies cannot be typed. And where his face moves her act strongly, the line is learned at rate 1/M_t² (C1).
3. **The format can narrow itself.** If she comes to mirror, her acts concentrate on what she mirrors, T sharpens there, the read gets better there, and mirroring rises: a rich-get-richer loop on her body format. The defensive mixture (β) bounds the excitation below, so T stays consistent (C5), but the rate in unmirrored directions can be slow.
4. **What she cannot produce is read only in borrowed coordinates** (w). A face with fewer degrees of freedom than a human's will read less of him through herself (C4).
5. **Errors in variables** for û as a regressor are carried to first order only (E3).
6. **Retyping moves `own.time`'s scope** over a life. That is a consequence of learning the line, but it means the switch's effect is not fixed at build time.

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| the instrument for the line (use naive contingency) | the more her act follows his face, the more his coordinates are typed as hers (C1) |
| the self-view sensor | no learned face format; his face is read only through the borrowed encoder (w only), and under (i)–(iii) the copy's face emission falls back to the population prior |
| the uncertainty term in Γ̄ (use the posterior mean of T) | early in life, another is over-read through a self she does not yet know: high read gain without self-knowledge (C3 reversed) |
| state-conditioned habit in place of the marginal habit in Γ̄ | the reading of his face shifts with her own present state (egocentric projection), and û loses its lift type (§5.1) |
| the retype edit (static typing) | the join's behaviour; no group is ever split by the line |
| the format twin of voice (E used only as a mask) | his prosody is read only in encoder coordinates |
| the lift clause | reading (ii) widens as perception is learned (C6) |

---

## 14. Checks run (/tmp/claude-0/cl3/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| C1 | E_T‖x − Tu‖²_{R⁻¹} under matrix-normal T, Monte Carlo (n = 4·10⁵) against ‖x − Mu‖² + uᵀVu·tr(R⁻¹U) | 31.241 against 31.273 |
| C2 | Γ̄′(Ax) = Γ̄x for a random invertible A, with uncertainty | max difference 7.5·10⁻¹⁵ |
| C3′ | eigenvalues of Γ̄M against self-uncertainty scale s | largest 0.882 → 0.518 as s goes 0 → 16, every eigenvalue nonincreasing |
| C4 | mirroring confound: W group g = F + e, ψ(u) = 0.9F + 0.3ξ | naive slope 0.998, seed IV 0.004 (true 0); S group: naive 1.198, IV 0.701 (true 0.7) |

---

## 15. Sources

**Checked this session (record and abstract):**
- Philipona, O'Regan and Nadal, "Is there something out there? Inferring space from sensorimotor dependencies", Neural Computation 15(9):2029–2049, 2003. [record](https://mlanthology.org/neco/2003/philipona2003neco-there), [HAL](https://hal.archives-ouvertes.fr/hal-00143855); Laflaquière et al., [arXiv 1810.01872](https://ar5iv.labs.arxiv.org/html/1810.01872).
- Bahrick and Watson, "Detection of intermodal proprioceptive–visual contingency as a potential basis of self-perception in infancy", Dev. Psych. 21, 1985. [FIU](https://digitalcommons.fiu.edu/psychology_fac/119).
- Gergely and Watson, "The social biofeedback theory of parental affect-mirroring", Int. J. Psycho-Anal. 77:1181–1212, 1996. [CEU record](https://research.ceu.edu/en/publications/the-social-biofeedback-theory-of-parental-affect-mirroring-the-de/).
- Asada, Hosoda, Kuniyoshi, Ishiguro, Inui, Yoshikawa, Ogino and Yoshida, "Cognitive developmental robotics: a survey", IEEE TAMD 1(1):12–34, 2009. [dblp](https://dblp.uni-trier.de/rec/bibtex/journals/tamd/AsadaHKIIYOY09).
- Ahuja, Mahajan, Wang and Bengio, "Interventional causal representation learning", [arXiv 2209.11924](https://arxiv.org/abs/2209.11924v4) (venue not re-checked).

**Prior reading, not re-checked:** O'Regan and Noë, BBS 24 (2001); Watson, in Thoman (ed.), *Origins of the Infant's Social Responsiveness* (1979); Gergely and Watson, in Rochat (ed.), *Early Social Cognition* (1999); Johnson, Slaughter and Carey, Dev. Sci. 1 (1998); Meltzoff and Moore, Early Dev. Parenting 6 (1997); Meltzoff, Dev. Sci. 10 (2007); Heyes, TICS 5 (2001); Ray and Heyes, Dev. Sci. 14 (2011); Cook, Bird, Catmur, Press and Heyes, BBS 37 (2014); Morton and Johnson, Psych. Rev. 98 (1991); Wolpert, Doya and Kawato, Phil. Trans. B 358 (2003); Blakemore, Wolpert and Frith, TICS 6 (2002); Keysers and Gazzola, Phil. Trans. B 369 (2014); Nagai, Kawai and Asada, ICDL 2011; Hoffmann et al., IEEE TAMD 2 (2010); Lanillos and Cheng, IROS 2018; Terekhov and O'Regan, PLoS ONE (2016); Squires et al., ICML 2023; Thomas et al., arXiv 1708.01289 (2017); Adams, Shipp and Friston, Brain Struct. Funct. 218 (2013); Lai and Wei, Ann. Statist. 10 (1982). From the line: CK1, CJ4 and the three CK critiques, used as stated there.

---

## Hand-back

- **The operation in one sentence:** one learned contingency kernel (what her own random draws move, at which lag, on which channel, her own rendered face through the shared encoder included) is read three ways: the self–other line as a commit-tested side of each latent group, identified only within the external loop latency by her draw; another's percept split into what she caused, what she could have produced (in her own motor coordinates, through the posterior-expected inverse of her self-view kernel), and the rest; and another read as a copy of her own lived term.
- **New:** the line as a tested structural edit, with the mirroring confound shown and removed by her draw; a format read exactly invariant to sensor recoding, whose gain grows with self-knowledge (self before other, derived); the other's face emission learned by living under every K4 reading; the lift clause that keeps K4's readings fixed when perception is learned; M_t as the one number tying how well she reads him through herself to how much of his face she releases.
- **Against the join:** it adds the learned line, perception in her own body's coordinates (S4, P3), invariance to the borrowed encoder, and deliberate self-exploration under (iii). The join keeps what it alone has: memory, structure, need and act; the population's knowledge of human faces and responses; a frame for every direction of his face, including those she cannot produce; and a typing that holds before any data.
- **Unity:** it enters with 0 rules and 0 kinds (the join stays at 2 and 2). It adds one sensor, one edit type, one hardware constant and one typing clause. It replaces CJ4's static side typing, the offline actuator lift and plant inverse, and the population prior for the copy's face.
- **Weakest point:** the correspondence between her rendered face and a human face is assumed (δ_F = 0) and never learnable under the strict K4 readings. Under lax it is learnable only confounded with how faithfully he copies her.
