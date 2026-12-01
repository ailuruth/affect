# Keramati & Gutkin 2014: "Homeostatic reinforcement learning for integrating reward collection and physiological stability" (read in the original, 2026-12-01)

Mehdi Keramati, Boris Gutkin. *eLife* 3:e04811 (2014). doi:10.7554/eLife.04811. PMC4270100, PMID 25457346. License CC BY.
URL read: https://pmc.ncbi.nlm.nih.gov/articles/PMC4270100/ (full HTML, with MathML converted to text by script and spot-checked against the raw MathML; I checked the operators of Eqs. 6–9 in the raw markup).

This note is the equation-level companion to the earlier summary note `research/keramati-gutkin-2014-homeostatic-rl.md`, which covers evidence, licence and the verdict. Here the aim is to copy every definition and proposition exactly, and to state the conditions a "satiable need gives no runaway" argument can use. Derivations marked **[ours]** are not in the paper.

## What it is / claims (exact)

**Homeostatic space and drive (Eq. 1).** "$H_t=(h_{1,t},h_{2,t},..,h_{N,t})$" is the internal state and "$H^*=(h_1^*,h_2^*,..,h_N^*)$" the setpoint. The drive is "the distance of the internal state from the setpoint":

    D(H_t) = ( Σ_{i=1}^{N} |h*_i − h_{i,t}|^n )^{1/m}          (1)

"m and n are free parameters that induce important nonlinear effects on the mapping between homeostatic deviations and their motivational consequences."

- Source error: the text says "for the simple case of m = n = 1, the drive function reduces to Euclidian distance". With m = n = 1, Eq. 1 is the L1 distance. The Euclidean case is n = 2, m = 2.
- Surprise reading: "the drive function can be viewed as equivalent to the information-theoretic notion of surprise ... (D(H_t) = −ln p(H_t))". Eq. 14 makes this explicit: "p(H_t) ∝ e^{−D(H_t)}".

**Reward as drive reduction (Eq. 2).** An outcome has effect "$K_t=(k_{1,t},..,k_{N,t})$" on the state, with "$H_{t+1}=H_t+K_t$".

    r(H_t, K_t) = D(H_t) − D(H_{t+1}) = D(H_t) − D(H_t + K_t)          (2)

**Objectives (Eqs. 3–5, continuous form).**

    SDD_π(H_0) = ∫_{p(π)} γ^t · D(H_t) · dt                                 (3)
    SDR_π(H_0) = ∫_{p(π)} γ^t · r_t · dt = ∫_{p(π)} γ^t · (D(H_t) − D(H_{t+dt})) · dt   (4)
    if γ < 1 :  argmin_π SDD_π(H_0) = argmax_π SDR_π(H_0)                     (5)

In words: "any behavioral policy, π, that maximizes the sum of discounted rewards (SDR) also minimizes the sum of discounted deviations from the setpoint, and vice versa."

**Discounting is necessary.** "in the absence of discounting, the rewarding value of a behavioral policy that changes the internal state only depends on the initial and final internal states, regardless of its trajectory in the homeostatic space." "These results hold for any form of temporal discounting (e.g., exponential, hyperbolic)." "to maintain internal stability, it is necessary to discount future rewards."

**Sensory estimate of the outcome (Eq. 10).**

    r(H_t, K̂_t) = D(H_t) − D(H_t + K̂_t)          (10)

The body still moves by the true K: "the evolution of the internal state itself depends only on the actual (K_t) post-ingestive effects of the outcome. That is H_{t+1}=H_t+K_t." The condition is stated outright: "the rationality of our theory, as shown in Equation 5, holds only as long as K̂_t is an unbiased estimation of K_t. Otherwise, pathological conditions could emerge."

**Drive-independent bonus (Eq. 11).** "the drive-reduction reward for these outcomes is augmented by a drive-independent term, T (T > 0 for palatable foods, and T = 0 for 'normal' foods)":

    r(H_t, K_t) = D(H_t) − D(H_t + K_t) + T          (11)

**Linearisation (Eqs. 12–13).**

    r(H_t, K_t) ≡ dD(H_t + K_t)/dK_t                         (12)  [as printed]
    r(H_t, K_t) ≅ −K_t · ∇D_H(H_t) + O(∇²D_H(H_t))           (13)

"the rewarding value of outcomes is linearly proportional to their need-reduction capacity (K_t), as well as a function (the gradient of drive) of the deprivation level." Eq. 12 as printed omits the minus sign that Eq. 13 carries.

## Results and conditions

### Proposition (Methods, Eqs. S1–S5), exact

- **Definitions.** "A 'homeostatic trajectory', denoted by p = {K_0, K_1, K_2, …}, is an ordered sequence of transitions in the v-dimensional homeostatic space." "We also define P(H_0) as the set of all trajectories that if start from H_0, will end up at H*."
- **Objectives.**
  - SDD_p(H_0) = Σ_{t=0}^{w−1} γ^t · D(H_{t+1})   (S1)
  - SDR_p(H_0) = Σ_{t=0}^{w−1} γ^t · r_t = Σ_{t=0}^{w−1} γ^t · (D(H_t) − D(H_{t+1}))   (S2)
- **Proposition.** "For any initial state H_0, if γ<1, we will have: argmin_{p∈P(H_0)} SDD_p(H_0) = argmax_{p∈P(H_0)} SDR_p(H_0)" (S3).
- **Proof.** It telescopes, with D_{i,w} = D* = 0:

      SDR_{p_i}(H_0) = D_0 + (γ−1) · (D_{i,1} + γ D_{i,2} + … + γ^{w−2} D_{i,w−1}) = D_0 + (γ−1) · SDD_{p_i}(H_0)   (S5)

  "Since D_0 has a fixed value and γ−1<0, ... if a certain trajectory from P(H_0) maximizes SDR(H_0), it will also minimize SDD(H_0), and vice versa."
- **Conditions as stated.**
  1. γ < 1.
  2. Deterministic trajectories.
  3. Only trajectories that **end exactly at H\*** (the set P(H_0)).
  4. Full observability: the authors list relaxing this as future work.
  5. A fixed setpoint: also future work.
  6. Reward computed from the true K, or from an unbiased K̂.

### Behavioural properties (Eqs. 6–9)

All hold for "Appropriate choice of m and n (n > m > 1)", and "the equations in this section hold only when the internal state remains below the setpoint". Each holds for K_t = (0,…,k_{j,t},…,0) with k_{j,t} > 0.

| Eq. | Statement | Property |
|---|---|---|
| 6 | ∂r/∂k_{j,t} > 0 | reward rises with dose |
| 7 | ∂r/∂\|h*_j − h_{j,t}\| > 0 | deprivation potentiates reward |
| 8 | ∂r/∂\|h*_i − h_{i,t}\| > 0 for all i≠j **[sign as printed]** | "inhibitory effect of irrelevant drives" |
| 9 | ∂²r/∂k_{j,t}² < 0 | concavity, i.e. risk aversion |

- **Eq. 8 has a sign error in the source.** The raw MathML has ">", but the text calls the effect inhibitory, which needs "< 0". **[ours]** Write S = Σ_i d_i^n and Δ = d_j^n − (d_j − k)^n > 0. Then r = S^{1/m} − (S−Δ)^{1/m} and ∂r/∂S = (1/m)[S^{1/m−1} − (S−Δ)^{1/m−1}]. That is negative exactly when m > 1. So **cross-need inhibition requires m > 1**: it comes from the outer root.
- **Eqs. 7 and 9 need the exponent above one. [ours]** In one dimension with p = n/m, r(k) = d^p − (d−k)^p. Then ∂r/∂d = p[d^{p−1} − (d−k)^{p−1}] > 0 and ∂²r/∂k² = −p(p−1)(d−k)^{p−2} < 0, both iff p > 1. So **deprivation-potentiation and concavity require n > m**.
- **Overshoot is punished.** "When the setpoint is reached, consuming more water results in overshooting the setpoint (increasing homeostatic deviation) and thus, is punishing." Prediction 2 is "an inverted U-shaped utility function": "the rewarding value of a large outcome can be negative, if it results in overshooting the setpoint" (Fig. 11B).

### Other results

- **Anticipatory responding.**
  - Set-up: "the rewarding value of each action is defined by the sum of discounted drive-reductions during the 24 hr upon taking that action". The cue-triggered tolerance response is learned, averaged over "500 simulated agents".
  - When the cue is followed by no ethanol, "the cue-triggered tolerance response increases the temperate beyond the setpoint".
  - Prediction: "animals are capable of learning not only Pavlovian ... but also instrumental anticipatory responding".
- **"Stepping back from the brink"** (tabula rasa, 1-D, start at 30, setpoint 0; α = 0.4, β = 0.05, γ = 0.9, n = 4 in Fig. 6 supplement 2):
  - one agent "never visits states with a deviation of more than 40 units after 10^6 trials";
  - over 10^5 agents × 1500 trials, the "maximum deviation ... was 61";
  - the property is "insensitive to" initial state, exploration rate, m and n, and γ (supplements 3–7, including γ = 0 and γ = 1). "These parameters only affect the rate of convergence or the distribution over visited states". This is simulation, not proof.
- **Satiation is separate from reinforcement (McFarland 1969).**
  - "whereas the ascending limb of the response curve represents a learning effect, the descending limb is due to mitigated homeostatic imbalance (i.e., unlearning vs. satiation)".
  - Satiation "only depends on the total amount of water ingested, regardless of the delivery route". Only K moves H.
- **Hyper-palatability as a shifted setpoint (S6, "for the especial case that m/n = 1", written with squared deviations).**
  - r = (H_t − (H* + T/(2K_t)))² − (H_t + K_t − (H* + T/(2K_t)))².
  - "the effect of T is equivalent to having a simple HRL system (without term T) whose drive function is shifted such that the new setpoint is equal to H* + T/(2K_t)".
  - Equivalently (S7), "hyper-palatability makes the behavior look like as if the subject is hungrier than what they really are". Simulation: "the internal state is defended at a level beyond the setpoint" (Fig. 10F).
  - Inconsistency in the source: the derivation uses a squared drive (n/m = 2), not m/n = 1.
- **Transitory burst after a dose reduction** (prediction 5). This is a learning lag in K̂.
- **Stated limitations.**
  - "our theory only applies to rewards that have a corresponding regulatory system. How to extend our theory to rewards without a corresponding homeostatic regulation system (e.g., social rewards, novelty-induced reward, etc.) remains a key challenge".
  - Partial observability, an adaptive setpoint, and asymmetric gain/loss risk attitudes are listed as future work.

## Relevance to the internal-state design

**1. Bounded total reward: the core of a "bond need satiates, so no runaway" proof. [ours, from S5]**

- Drop the restriction to trajectories ending at H*. For any infinite trajectory with bounded D and γ < 1:

      SDR = Σ_{t≥0} γ^t (D_t − D_{t+1}) = D_0 − (1−γ) Σ_{t≥1} γ^{t−1} D_t ≤ D_0

  Equality holds iff D_t = 0 for all t ≥ 1.
- The same holds in expectation for stochastic policies, by linearity. So:
  - every policy's discounted drive-reduction return is bounded by the current drive;
  - the unique way to attain the bound is to sit at the setpoint;
  - over any finite window, the undiscounted return telescopes to D_0 − D_T, whatever the policy.
- For a bond need D_b(h_b), this means the agent cannot earn more bond reward by producing more partner signal than the deficit allows. Once sated (D_b = 0), every further "bond-increasing" outcome overshoots and is punished (Fig. 11B).
- Equivalently, the HRL reward splits as r_t = (D_t − γD_{t+1}) − (1−γ)D_{t+1}: a term of potential-difference form with potential −D, plus a base cost −(1−γ)D(H_{t+1}). The optimal policy is that of discounted drive minimisation. This is the authors' Eq. 5 in a form that needs no endpoint condition.

**2. The proof breaks in exactly two documented places. The design must close both.**

- **(a) Biased K̂ (Eq. 10).** If the bond outcome is read from the partner's expressions, the agent's estimate K̂_b of bond replenishment can be inflated by expressions the agent itself elicits (smiles, laughter). That is the saccharin case: "rationality ... holds only as long as K̂_t is an unbiased estimation of K_t". In design terms, the bond state h_b must be updated by K (the integrated, slow evidence of the bond), and the partner-display channel must not be a free route to K̂.
- **(b) A drive-independent bonus T (Eq. 11).** Any term in the bond reward that does not vanish at the setpoint (a "liking" bonus per smile) breaks satiation.

**3. With a superlinear drive, a bias gives bounded overshoot, not runaway. [ours]**

- 1-D, drive D = |h − h*|^p, overshoot d ≥ 0, constant bonus T. Each further consumption has reward d^p − (d+K)^p + T.
- For p > 1 this turns negative at a finite overshoot d̄, where (d̄+K)^p − d̄^p = T; for p = 2, d̄ = T/(2K) − K/2, consistent with S6. Behaviour is then a new, shifted fixed point.
- For p = 1 (linear drive, the m = n case) the reward is T − K per step whatever d is. If T > K it never turns negative: unbounded maximisation.
- **Condition to state in the design:** the bond drive must be strictly superlinear in deviation (n > m in Eq. 1). A linear "bond deficit" is the one form in which a small engagement bonus produces runaway.

**4. Discounting is required for stability.** With γ = 1 all policies with the same endpoint are equal (Eq. 5 discussion). The learned value of a need-based agent needs γ < 1, or an average-reward equivalent; see sennesh-2022 for the average-rate form.

**5. Cross-need inhibition (Eq. 8, corrected) needs m > 1.** A depleted energy or rest need lowers the reward of bond outcomes. This lets the design derive "a tired agent values contact less" from the drive's form, not from a rule.

**6. Anticipation arises from learning by living.** Cue-triggered pre-emptive responses are learned from drive-reduction reward with no allostatic module. The flip side is that when the predicted perturbation does not come, the anticipatory response overshoots: "increases the temperate beyond the setpoint". An agent that has learned to "pre-comfort" a partner will over-comfort when the partner is fine.

**7. Limits.** The authors explicitly exclude social reward. Making the bond a regulated variable with its own K is our extension. The theory gives no account of how K for a social need is measured; that is where the reading-through-own-body mechanism has to supply an unbiased K̂. The paper also offers no stability analysis of the state dynamics beyond the "brink" simulations.

## Sources
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4270100/ (full text, including Materials and methods and figure legends; read 2026-12-01)
- PMC ID lookup: https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?ids=10.7554/eLife.04811
