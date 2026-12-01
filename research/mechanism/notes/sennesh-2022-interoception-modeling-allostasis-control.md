# Sennesh, Theriault, Brooks, van de Meent, Barrett & Quigley 2022: "Interoception as modeling, allostasis as control" (read in the original, 2026-12-01)

Eli Sennesh, Jordan Theriault, Dana Brooks, Jan-Willem van de Meent, Lisa Feldman Barrett, Karen S. Quigley. *Biological Psychology* 167:108242 (2022; online Dec 2021). doi:10.1016/j.biopsycho.2021.108242. PMC9270659 (author manuscript).
URL read: https://pmc.ncbi.nlm.nih.gov/articles/PMC9270659/

**How it was read.** Direct download of the PMC page returned a reCAPTCHA, and the author's site (esennesh.github.io) is not reachable from this session. The text was therefore read through the fetch tool in four passes covering the whole page, characters 0–200,000. The last 98k characters, mostly references and appendix tail, were not read. The fetch tool returns a model-written account with short verbatim quotes (≤125 characters each). Equations 5–8 were requested character by character, with their surrounding sentences. Equations 9–21 and C.1–C.3 come from the tool's transcription, with notation simplified. Treat them as accurate in structure and possibly imprecise in typography.

## What it is / claims (exact)

- **Allostasis and interoception.** "The brain regulates the body by anticipating its needs and attempting to meet them before they arise". "Allostasis requires a model of the changing sensory conditions within the body, a process called interoception."
- **Homeostasis.** "the regulation of bodily variables to fixed set points with fixed tolerances for error."
- **Reference.** "Control theorists call the driven system the plant, and its desired trajectory the reference trajectory."
- **Internal model.** "it must contain some sort of copy or mirror of the plant's expected behavior."
- **Feedforward control.** "The control signals calculated under such circumstances are called open-loop or feedforward controls."
- **Regulated resources vs controlled processes (§2.1).** "Regulated resources are kept relatively stable over time." "Controlled process rates are the rates at which physiological processes operate."
- **No separate reward module (§2.4).** "there is no unique, localized 'reward center' or 'reward system' in the brain". A plausible account "does not require a modular or separate 'reward system' in the central nervous system." Keramati & Gutkin 2014 is cited as homeostatic RL, i.e. a way to "translate interoceptive information into a teaching signal for a reinforcement learning system."

**Capacity curves (Eqs. 1–4).**

    y(x; μ, k, R, B) = R / (1 + exp(−k(x − μ))) + B                     (1)

Here R is "the response range", B "the lower boundary", x = μ "the operating point", and k "the gain".

    u(x; μ, k) = 1 / (1 + exp(−k(x − μ)))                               (2)

u ∈ (0, 1) is "called the quantile".

    y(u; R, B) = R·u + B                                                (3)
    x(u; μ, k) = μ + (1/k)·log(u / (1 − u))                             (4)

The curve normalised by its maximum "can be interpreted as a cumulative distribution function (CDF)". Its derivative is the reference density p(x; ρ).

- Trade-off in the shape (Fig. 2 caption): narrowing the curve "sacrifices performance (slope) at the operating point but provides greater resilience against uncertainty and perturbations."
- Settling range: resources "can freely vary over a range of possible values without regulatory response".

**Objective (§4.1–4.2). APIC = "Allostatic Path-Integral Control".**

    J(x_t, x_{t−1}) = Intake(x_t, x_{t−1}) − Effort(x_t, x_{t−1})                       (5)
    J(x_t, x_{t−1}) = log p(x_t; ρ_t^{(0:L−1)}) − log p(x_{t−1}; ρ_{t−1}^{(0:L−1)})        (6)

"The single-step capture rate is formalized as" Eq. 6. "Eq. (6) shows the difference between the log-density objective across two consecutive time steps." "movement towards an operating point will contribute positively to this equation, while movement away from an operating point will contribute negatively."

    J̄(x_{1:T}) = (1/T) Σ_{t=1}^{T} J(x_t, x_{t−1})                                        (7)

"The global capture rate is thus the average over time." It is attributed to optimal foraging (Stephens & Krebs).

    J̃(x_0) = lim_{T→∞} E_{p(x_{1:T}|x_0)} [ (1/T) Σ_{t=1}^{T} J(x_t, x_{t−1}) ]             (8)

This is "an indefinite-time form of the global capture rate."

**Control (§4.3–4.4; transcription).**

| Eq. | Content |
|---|---|
| 9 | State x_t = (o_t, s_t^{(1:L)}, a_t, ρ_t^{(0:L−1)}): observations, latent body states, reflex actions, reference parameters |
| 10 | Generative model x_{1:T} ~ p_θ(x_{1:T} \| x_0) |
| 12 | Differential Bellman equation V̄*(x_t, x_{t−1}) = J(x_t, x_{t−1}) − J̄(x_0) + max E[V̄*(x_{t+1}, x_t)] |
| 13 | Feedback controller x_{1:T} ~ q_φ(· \| o_{1:T}, x_0) |
| 14 | Penalised objective J̃ = J − D_KL(q_φ(x_{t+1}\|x_t) ‖ p_θ(x_{t+1}\|x_t)) |
| 15 | Optimal controller q*_φ(x_{t+1}\|x_t) ∝ exp(V̄*(x_{t+1}, x_t)) · p_θ(x_{t+1}\|x_t) |
| 20 | Advantage A = J − J̄(x_0) |
| 21 | Lower bound V̄*_{θ,φ} = E_{q_φ}[Σ_t A] ≤ V̄*(x_0) |
| C.3 | Path-integral form Z̄* = E_{p_θ}[exp(Σ_t (J − J̄(x_0)))] |

The controller "balances this deviation with the present and future allostatic value of an online behavior to determine what to do." "It is therefore risk-sensitive and information-seeking."

**Affect.** The paper has no formal valence variable. It states that "approach/avoid features of behavior and pleasant/unpleasant affective features of experience are not always aligned". Increases in a controlled process's responsiveness "could function as 'rewards'", which "may account for alliesthesia in decision making and behavior". Motivations "can be described with low dimensional features, such as reward, stress, threat, and so on." Nothing in the text read addresses social or interpersonal regulation.

## Results and conditions
- This is a theory paper. No simulations or numbers were found in the text read.
- Falsifiability is stated for primary reinforcers: if they do not behave as predicted, "then the specific objective-function formulation we have suggested would be falsified."
- **Eq. 6 is Keramati–Gutkin's reward with drive = surprise. [ours]** With D(x) = −log p(x; ρ), Eq. 6 is J = D(x_{t−1}) − D(x_t), exactly drive reduction (Keramati & Gutkin Eq. 2 with Eq. 14). The difference is that the "setpoint" is a time-varying reference density ρ_t, which is allostasis.
- **The average-rate objective of Eqs. 7–8 telescopes to zero. [ours]**
  - Each term in Eq. 6 carries its own ρ_t, so Σ_{t=1}^T J = log p(x_T; ρ_T) − log p(x_0; ρ_0).
  - Hence J̄ = [log p(x_T; ρ_T) − log p(x_0; ρ_0)]/T. If log p stays bounded along the trajectory, J̃(x_0) = 0 for every policy.
  - This is the undiscounted degeneracy Keramati & Gutkin point out ("only depends on the initial and final internal states").
  - In APIC the ranking among policies must therefore come from the KL control cost (Eq. 14), from the finite-T endpoint term, or from the Intake/Effort form of Eq. 5. It cannot come from the log-density rate itself.
  - The authors do not say this. My check rests on the transcribed Eqs. 6–8, which I requested character by character.

## Relevance to the internal-state design
- **Allostasis as a moving setpoint, with the drive-reduction reward unchanged.** A bond need can have a reference density p(h_b; ρ_t) whose parameters are themselves predicted, for example expected contact given time of day. The reward is still Δ log p, so it stays satiable: when h_b sits at the mode of p, no further change raises J.
- **Satiation and no runaway.** With a log-density objective the cumulative reward over any window is bounded by log p_max − log p(x_0), whatever the policy. So maximising partner expressions cannot pay unless the expressions move h_b toward the mode. Past the mode, they lower J. This is the same bound as in keramati-gutkin-2014-homeostatic-rl.md, in density language.
- **Choosing the time aggregation.** If the design uses an average-reward learner (Eq. 12 form), the stationary rate J̄ is zero for every bounded policy, and all learning signal comes from transients and control cost. Either use discounting (γ < 1, Keramati & Gutkin) or a per-step cost on deviation (−D(x_t) itself, not its difference) for the long-run term. Otherwise a stable state and a wildly oscillating one score the same.
- **Shape of the reference as precision.** Narrow capacity curves trade slope (gain) for robustness. In the design, the width of the bond reference density sets how sharply the agent cares about small departures, which is an arousal-like quantity. It should be a learned or stated parameter.
- **KL-regularised optimal control (Eqs. 14–15)** gives an explicit form for "learns by living" around a prior dynamics p_θ: the policy is the prior reweighted by exp(value). This bounds how far behaviour moves from habit per step, which is useful for stability.
- **Limits.**
  - It has no social channel, no learning results and no affect variable.
  - The reference distributions are defined for physiological capacity curves, and the paper gives no recipe for a social variable.
  - The equations were read through a summarising fetch tool, so re-check typography against the PDF before quoting in a proof.

## Sources
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9270659/ (four fetch passes, 2026-12-01; offsets 0 and 100000)
- Not reachable: https://esennesh.github.io/files/allostasis_biopsych_2021.pdf (host not resolvable from this session); direct curl of the PMC page returned a reCAPTCHA.
