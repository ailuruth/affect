# Tschantz, Barca, Maisto, Buckley, Seth & Pezzulo 2021/2022: "Simulating homeostatic, allostatic and goal-directed forms of interoceptive control using Active Inference" (read in the original, preprint v1, 2026-12-01)

Alexander Tschantz, Laura Barca, Domenico Maisto, Christopher L. Buckley, Anil K. Seth, Giovanni Pezzulo. bioRxiv 2021.02.16.431365 v1 (Feb 2021). doi:10.1101/2021.02.16.431365. Published version: *Biological Psychology* (2022), PMID 35051559. The published version is not in PMC and was not read; the bioRxiv v1 full text was.
URL read: https://www.biorxiv.org/content/10.1101/2021.02.16.431365v1.full-text

**How it was read.** Two fetch-tool passes over characters 0–100,000, which hold the main text and figure captions; the unread tail is mostly references. bioRxiv returned HTTP 429 on several earlier attempts, and the PDF could not be downloaded. **The equations are images on the HTML page and could not be read as text.** Only their verbal definitions are recorded below. Do not reconstruct the equations from this note.

## What it is / claims (exact)
- **Aim.** "the goal of interoceptive control is to minimize a discrepancy between expected and actual interoceptive sensations".
- **Free energy.** F "quantifies the Kullback-Leibler divergence (KL-divergence) between the approximate posterior and the generative model."
- **Prediction error (Eq. 2, verbal).** "ε_l = o − g(μ)". μ "is the mean of the approximate posterior q(s)". g "is some (possibly non-linear) function describing the relationship between states and observations". σ "are the variances of the corresponding distributions". "(Note that the term 'precision' here refers to inverse variance.)"
- **Autonomic action.** "the gradient descent scheme for action can be specified in terms of interoceptive prediction errors" (equation not readable), "where k is the learning rate". "these actions can still be cast as performing gradient descent on free energy".
- **Expected free energy.** G(π) "quantifies the free energy that is expected to occur from executing some sequence of actions or policy π."
- **The three forms of control.**
  - **Homeostatic:** "the preferred 'target' value of the interoceptive variable is encoded as a prior, analogous to a 'set point'."
  - **Allostatic:** "make prospective changes to the prior belief about the interoceptive variable of interest". "This relation is formalised by having exteroceptive beliefs predict (e.g., act as a prior on) interoceptive beliefs." "the model encodes an inverse relationship between these two variables".
  - **Goal-directed:** "requires considering actions courses or policies (in a POMDP setting)" with "explicit predictions about the future values" of states.
- **Valence.** "we formulate valence as the negative rate of free energy over time [33]". Reference 33 was not visible in the text read; the attribution to Joffily & Coricelli is not verified here, but see research/joffily-coricelli-2013-valence-free-energy.md. Caption: "Current valence, as measured by the negative rate of change of free energy."

## Results and conditions
- **Simulation 1, homeostatic.** Prior (set point) at 0, standing for about 37 °C. Disturbances at time steps 1000 and 5000. Free energy spikes at each disturbance and autonomic action cancels it. Valence = −dF/dt is negative during the deviation and positive during the restoration.
- **Simulation 2, allostatic.** An exteroceptive cue lowers the interoceptive prior before the heat arrives, giving a proactive autonomic response. Body temperature "does not exceed zero" during the later rise.
- **Simulation 3, precision failure.** Interoceptive precision 0.01 against 1 (normal). Belief barely moves, autonomic action is "very small", and temperature rises much more. "failing to set an adaptive level of interoceptive precision can severely disrupt interoceptive control." No oscillation or instability is reported. The failure is under-regulation, not divergence.
- **Simulation 4, goal-directed.** 20 discrete steps and two policies ("run with water" or "run without water"). The temperature under "run without water" saturates after 12 steps. The agent picks "run with water" by expected free energy.
- **Caveat.** "the models discussed below are generic and not intended to mimic the biological details of thermoregulation."
- No learning: all simulations use fixed generative models.

## Relevance to the internal-state design
- **Valence without labels, from the regulator itself.** v_t = −dF/dt, the rate of change of the agent's own free energy, which for a Gaussian set-point prior is essentially precision-weighted squared deviation. This is a readout of the agent's own regulation and needs no emotion label.
  - With F ≈ drive, −dF/dt equals the Keramati–Gutkin reward r = D(H_t) − D(H_{t+1}) in continuous form. This is our observation, which follows from Laurençon et al.'s r = −d′.
  - So in a homeostatic agent, "valence" and "drive-reduction reward" are the same signal. That should be stated in the design, and it has a consequence: by the bound in laurencon-2021-continuous-time-hrrl.md, **integrated discounted valence is bounded by the current drive**.
- **Allostasis as cue → prior coupling.** Reading the partner can be modelled the same way. Partner cues act as a prior on the agent's own bond interoceptive belief, shifting it before the bond variable itself changes. That is "reading the partner through one's own body" in a minimal, label-free form.
  - The hazard: if this prior shift itself generates valence (a drop in F because the prior moved toward the observation), cue-induced valence could be farmed. The design must make valence depend on the true regulated variable, or penalise prior shifts that are not followed by bodily change. The paper does not address this.
- **Precision as a stability knob.** Low interoceptive precision gives sluggish, insufficient regulation, not oscillation, in these linear-Gaussian simulations. For a stability derivation, precision sets the loop gain. Too low gives under-regulation (shown here). Too high, with delays, is the classical oscillation risk; that is not tested in this paper.
- **Limits.** Fixed models, one variable (temperature), no social variable, no learning. The equations were not readable as text.

## Sources
- https://www.biorxiv.org/content/10.1101/2021.02.16.431365v1.full-text (two fetch passes, 2026-12-01)
- Attempted: https://www.biorxiv.org/content/10.1101/2021.02.16.431365.full.pdf (HTTP 429 repeatedly)
