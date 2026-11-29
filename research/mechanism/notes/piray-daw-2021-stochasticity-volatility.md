# Piray & Daw 2021: A model for learning based on the joint estimation of stochasticity and volatility (with a note on Behrens et al. 2007, unreachable)

P. Piray, N. D. Daw. "A model for learning based on the joint estimation of stochasticity and volatility." *Nature Communications* 12:6587, 2021. doi:10.1038/s41467-021-26731-9. PMC8592992.

**What I read (2026-11-29):** the PMC full text **through a fetch tool that returns structured summaries**, covering the Introduction, all Results subsections, the Discussion and the Methods (generative model, particle filter, every simulation's parameters). The tool did not read the final third of the page (reference list and back matter). So this is a faithful summary, not a verbatim reading.

**Behrens, Woolrich, Walton & Rushworth 2007** ("Learning the value of information in an uncertain world", *Nat Neurosci* 10:1214) **could not be read.** The publisher page is paywalled; the course-hosted copy (home.cs.colorado.edu) was refused by the network proxy; pubmed.ncbi.nlm.nih.gov and www.ebi.ac.uk do not resolve in this session. Nothing below rests on Behrens except what Piray & Daw say about it.

## The exact object

- **The Kalman baseline (Eqs. 1–4):** δ_t = o_t − m_t; **α_t = (w_t + v_t) / (w_t + v_t + s_t)**; m_{t+1} = m_t + α_t δ_t; w_{t+1} = (1 − α_t)(w_t + v_t). Here v is volatility (process noise), s is stochasticity (outcome noise) and w is the posterior variance.
- **The learning rate rises with volatility and falls with stochasticity.** Both make outcomes noisier, so a learner must "explain away" one by the other. They differ in autocorrelation (volatility raises it, stochasticity lowers it), which makes them separable from outcomes alone.
- **The generative model (Methods):** x_t = x_{t−1} + e_t with Var = v_t; o_t ∼ N(x_t, s_t); inverse volatility and inverse stochasticity follow multiplicative Beta-noise random walks with update rates λ_v = 1 − η_v and λ_s = 1 − η_s.
- **Inference:** a Rao-Blackwellised particle filter with 100 particles over (v, s) and a Kalman filter per particle. The authors found variational methods failed at explaining away.

## Key results (their numbers, as summarised)

- **Simulations, Figs. 1–3** (λ_v = λ_s = 0.1, v₀ = 1, s₀ = 2): in a 2 × 2 design the model raises α with volatility and lowers it with stochasticity. **Lesioning one estimator reverses, not abolishes, the other effect:** without stochasticity estimation, α *rises* with noise; without volatility estimation, α *falls* with volatility.
- **Pavlovian data:** Hall–Pearce omission (faster relearning after surprising omissions) is explained as higher inferred volatility. The partial-reinforcement extinction effect is explained as higher inferred stochasticity, which slows learning; volatility-only models predict the opposite.
- **Anxiety:**
  - The proposal is that anxiety primarily *underestimates stochasticity*, so volatility is overestimated.
  - Piray et al. data (n = 44): high-anxiety people are worse in stable blocks and equal in volatile ones.
  - Browning et al. reanalysis: the stable-condition effect is r(28) = 0.26, p = 0.16, not significant.
  - Huang et al. (n = 122): more lose-shift in anxious people.
- **Amygdala lesions** (Holland & Gallagher rats; Costa et al. monkeys) are modelled as a volatility lesion. Surprise is then pushed into stochasticity, and learning slows after a contingency shift.
- **On Behrens-type tasks:** they cross only volatility. Binary rewards fix stochasticity by the mean, so they cannot separate volatility, posterior uncertainty and learning rate in their neural signals.

## What it offers here

- **What the affective state is.** A sharp constraint on any "affect sets the learning rate" proposal. **Two distinct uncertainty states** move the learning rate in *opposite* directions. A single arousal-like dial that raises plasticity under "surprise" is the stochasticity-lesioned model: it learns *faster* from noise, which is exactly the anxious pattern in the paper. If emotion is control of learning, at least two separable controls are needed (one for "the world changed", one for "the world is noisy"), and their *imbalance* is a candidate for temperament: the paper models trait anxiety as the ratio of their update rates.
- **Emotion as structure in a self-modifying system.** A meta-learned modulator trained on non-stationary data should come to represent both quantities, if the data contain both. The paper gives the diagnostic: lesion one and the other's effect should *reverse*. That is an internal-state test usable on a meta-learned engine.
- **Learning by living from little data.** Estimating two variances per person needs many outcomes. L14 says conversational event rates (about 10 events a minute) support one or two dynamic invariants per window. Joint estimation over days is plausible; within a session it is marginal. The paper used thousands of simulated trials.
- **Principle 6, L4, L12.** The outcomes o_t are prediction targets. If they are his face or his approval, the learner's volatility estimate becomes *his* volatility, and its learning rate follows his face: a face-read write weight, forbidden by L4. If they are the agent's own body and drive outcomes and T-typed events, the two uncertainty states are the agent's own.

## Limits

- Abstract tasks; the authors note they neglect valence effects.
- My reading is a summary; the last third of the page was not read.
- Behrens 2007, the classic volatility → learning-rate result, was not read at all.

## Relation to repo notes

- **eldar-2016-mood-momentum.md:** momentum biases the update target; volatility and stochasticity set its step size. These are two different affective controls of learning: credit bias versus rate.
- **mechanism/notes/eldar-niv-2015-mood-instability-feedback.md:** asymmetric learning rates cause persistent mood there. Here the mis-estimated noise type causes anxious learning-rate patterns. Both locate dysfunction in the control of learning.
- **ewc-si-2017-weight-importance.md:** the Kalman gain is the per-parameter, uncertainty-derived version of what EWC does with Fisher stiffness. Volatility is the drift prior the EWC note asked for ("an explicit drift prior").

## Verdict

**Adopt (as a constraint on any affect → learning-rate mapping).** At least two separable learning controls with opposite effects, a lesion-reversal test, and temperament read as the ratio of their update rates.
