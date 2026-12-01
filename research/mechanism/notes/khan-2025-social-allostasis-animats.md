# Khan 2025: "[Social] Allostasis: Or, How I Learned To Stop Worrying and Love The Noise" (read in the original, 2026-12-01)

Imran Khan (independent researcher). arXiv:2508.12791v1 [cs.AI], 18 Aug 2025.
URL: https://arxiv.org/abs/2508.12791

What was read: the arXiv PDF v1 through pdftotext, from the abstract through Section 5 (Discussion, first part). The later part of the Discussion, the Conclusion and the references were not read. Figures were seen only as captions. `arxiv-sweep-2025-2026.md` lists this paper by title only.

## What it is / claims (exact)
- Abstract: "(social) allostasis proposes that these systems can proactively leverage these very perturbations to reconfigure their regulatory parameters in anticipation of environmental demands ... This paper formulates a computational model of allostatic and social allostatic regulation that employs biophysiologically-inspired signal transducers—analogous to hormones like cortisol and oxytocin—to encode information from both the environment and social interactions, which mediate this dynamic reconfiguration."
- Needs: "I = {Energy, Socialness}", with motivations {Hungry, Lonely}, resources {Food, Agents} and behaviours {Eat, Touch}.
- Action selection (Eq. 1): b(t) = [(I_i − A_i(t)) / M_i] · (1 + c_k(t)). Here I_i is the set point, with "defaults IEnergy = 0.7 ISocialness = 0.8". A_i is the current value, M_i the maximum deficit (1), and c_k the perceived availability of the resource. The behaviour with the highest b wins.
- Need refill: "λtouch = btouch(t) · κ · (1 + C(t))"; λ_eat = 0.25.
- Partner choice: φ_r = argmax_q V_rq (Eq. 2). Aggression when stressed: P = β · (1 − V_rφ) if C_r ≥ θ_s (Eq. 3), with β = 4. V_rq = R′_r − R′_q (Eq. 4). R′_i = R_i · (1 − σ(O_r)) + 0.5 · σ(O_r) (Eq. 5): oxytocin-like O "equalises" perceived rank.
- Cortisol-like C (Eq. 6): dC/dt = α · (E_s − S_k), with α = 0.005. E_s is the mean deficit and S_k the mean available resources; S_agent is the maximum partner value visible. Aggression received raises C by η · b_touch, with η = 0.3.
- Allostatic set point (Eq. 7): dI_Energy/dt = −k · dC/dt + γ · (I_base − I_Energy), with k = 2.0, γ = 0.001, I_base = 0.7, bounded to 0.5–1.0.
- Oxytocin-like O: ΔO = ω_g · b_touch after grooming, with ω_g = 0.2 for the actor and 0.1 for the recipient. It decays by 0.01 per step and is bounded to [0, 1].
- Social buffering of the stress threshold (Eq. 8): θ_s(t) = θ_base + θ_max · 1/(1 + e^{−κ(O(t) − µ)}), with θ_base = 0.5, θ_max = 0.5, κ = 15, µ = 0.65.

## Results and conditions
- **Design.** A 3 × 3 design: homeostatic / allostatic / social-allostatic regulation × Static / Seasonal / Extreme food worlds. Six agents, 30,000 steps, 24 runs per condition, NetLogo 6.2.0.
- **Homeostatic agents keep fixed set points.** The Socialness set point (0.8) is fixed in all conditions. Only the Energy set point and the stress threshold are reconfigured.
- **Life length.**
  - Regulation type: F(2,207) = 86.98. World type: F(2,207) = 339.67. Interaction: F(4,207) = 8.05 (all p < .001).
  - Allostatic > homeostatic: mean +13.15%, p = 0.04.
  - Social-allostatic > allostatic: +19.20%, p < .01.
  - Social-allostatic > homeostatic: +29.31%, p < .01.
- **Physiological stability (mean deviation from set points).** Regulation-type effect F(2,18) = 10.65, p = .002. Social-allostatic had lower deficits than homeostatic (M = −0.40, p = .035).
- **Set-point reconfiguration (windowed entropy).**
  - Social-allostatic agents kept higher entropy of the Energy set point in variable worlds (e.g., Extreme 3.82 vs 2.83 bits).
  - Their stress threshold rose to about 0.81 in Static and Seasonal worlds (+62%, +60%).
  - In the Extreme world it fell to 0.4487 (−10.3%, SD 0.244).
- **Limits.** Simulation only, with parameters taken from earlier work, a single author, a preprint, and a small society.

## Relevance to the internal-state design
- **Explicit set point below the maximum for the social need (I_Socialness = 0.8).** Unlike Khan & Cañamero 2022 (ceiling set point, `khan-canamero-2022-social-buffering-agents.md`), the drive here is (I − A)·(1 + c). If contact pushes A above I, the deficit term is negative and Touch cannot win the arbitration. This is a minimal formal instance of a satiable social need with an interior set point.
- **A template for an allostatic set point.** Eq. 7, a set point driven by the rate of change of a slow "stress" variable and relaxing to baseline, can be transplanted to the bond need. The bond set point could rise or fall with the trajectory of the agent's recent social experience, with drift γ back to a learned baseline. The paper itself does not let the social set point move. That extension is the design's.
- **Social input reshapes appraisal, not the need.** O equalises perceived rank differences (Eq. 5) and raises stress tolerance (Eq. 8). Positive contact changes how partners are valued and how stress is tolerated: a slow learned-by-living effect.
- **Limits.** "Touch" is symbolic; there is no partner expression and no embodied reading. Socialness is fixed-set-point homeostasis. There is no RL or learning beyond hormone-like integrators.

## Sources
- https://arxiv.org/pdf/2508.12791v1
