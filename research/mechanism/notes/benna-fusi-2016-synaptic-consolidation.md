# Benna & Fusi 2016: "Computational principles of synaptic memory consolidation" (read in the original preprint, 2026-12-01; the Nature Neuroscience version NOT READ: nature.com blocked)

M. K. Benna, S. Fusi. "Computational principles of synaptic memory consolidation." *Nature Neuroscience* 19:1697–1706, 2016. doi:10.1038/nn.4401.

What I read: the preprint of the same work, "Computational principles of biological memory", arXiv:1507.07580v1 (27 Jul 2015), https://arxiv.org/abs/1507.07580, through pdftotext. That covered the main text (memory benchmark, model construction, discretisation and scaling, robustness, biological phenomena, discussion, optimality) and Methods M.1–M.2. M.3 onward and the Supplementary Information were skimmed or not read.

The published version may differ in wording and figure numbering; no claim here is checked against it. A bioRxiv URL guess (367888) was wrong (Cloudflare error), so ignore it.

## What it is / claims (exact)

- Abstract (preprint): "The memory capacity scales almost linearly with the number of synapses, which is a substantial improvement over the square root scaling of previous models. This was achieved by combining multiple dynamical processes that initially store memories in fast variables and then progressively transfer them to slower variables. Importantly, the interactions between fast and slow variables are bidirectional."
- The dilemma (exact): "Synapses that are highly plastic are good at storing new memories but poor at retaining old ones. Less plastic synapses are good at preserving memories, but poor at storing new ones."
- **Abstract kernel model (M.2, Eq. 3):** w_ij(t) = Σ_{t′<t} Δw_ij(t′) r(t − t′), with Δw = ±1 balanced and uncorrelated.
- **SNR (Eq. 4):** S/N(t − t′) = sqrt( N r²(t − t′) / Σ_{t″<t, t″≠t′} r²(t − t″) ).
- **Why 1/√t (exact, M.2):** "if the decay kernel is a power law r(t) = t^{−γ} it is clear that we must have γ > 1/2 or else this integral will not converge. Crucially, the divergence of this noise integral also implies that the variance of the synaptic weight would blow up ... Therefore, the slowest power-law decay we can afford is r(t) = t^{−1/2}, which is the critical case in which the synaptic variance just starts to diverge."
- **Chain model (Fig. 1A equation):** C_k du_k/dt = g_{k−1,k}(u_{k−1} − u_k) + g_{k,k+1}(u_{k+1} − u_k). u_1 is the synaptic weight and receives the plasticity input. The last variable leaks (u_{m+1} = 0).
- **Tuned chain (Fig. 1E):** C_k = 2^{k−1}, g_{k,k+1} = 2^{−k−2}. Then u_1 decays as ≈ 1/√t "over a time period that grows exponentially with the number of beakers", so "a number of biochemical processes that grows only logarithmically with the longest memory lifetime" suffices. Identical beakers also give 1/√t, but need m ~ √(lifetime). Merged beakers with equal tubes decay as 1/t.

## Results and conditions

- **Scaling (exact):**
  - the memory lifetime "increases exponentially with m ... up to a limit of order N";
  - with m fixed, lifetime grows "linearly with N ... until it saturates at the longest timescale ... (which is exponential in m). This saturation can be avoided by adjusting the longest timescale appropriately, which leads to a memory lifetime scaling as N/log(N)";
  - initial SNR scales as √N "and only decreases slowly with m (as 1/√m)";
  - previous bounded complex synapses (cascade model): lifetime at most √N.
- **Optimality (exact):** "one can prove (see Suppl. Info. S.1) that the 1/√t decay maximizes the area between the log-log plot of the signal to noise ratio and the threshold ... not only when one restricts the analysis to power laws, but also when all possible decay functions are considered." If the SNR is not log-discounted, "the optimal decay is faster, namely 1/t".
- **Robustness and conditions:**
  - Discretised variables with rigid bounds (35 levels; the slowest variable can be 2-level) keep performance, with near-Gaussian distributions of u_k whose width shrinks with k.
  - It is robust to beaker and tube size perturbations, but "the memory performance decreases drastically when potentiations are not balanced with depressions ... or when the set of communicating vessels has leaks that are larger than the one of the last beaker."
  - Bidirectionality matters: non-interacting variables give at best lifetime √N and initial SNR N^{1/4}.
- **Phenomena reproduced:** delayed expression of LTP/LTD; metaplasticity (a long LTP history makes later LTD transient, because hidden variables are loaded); spacing effects (massed repetition saturates a variable, while long gaps let the trace settle).
- **System-level reading (exact):** "the synapses containing the fastest variables might be in the medial temporal lobe, e.g. in the hippocampus, and the synapses with the slowest variables could reside in the long-range connections in the cortex"; coupling across neurons would be "mediated by processes that likely involve neuronal activity, such as the widely observed replay activity".

## Relevance to the internal-state design

- **The alternative to Robbins–Monro convergence, and the right target for "neither forgets nor loses plasticity".**
  - Two-timescale SA (borkar-two-timescale-sa.md) converges to a point only because step sizes → 0, which ends plasticity.
  - Benna–Fusi keeps a *constant* input plasticity at u_1 and gets a stationary weight distribution with bounded variance, forgetting each memory as 1/√t. They show this decay is the slowest that keeps variance finite and the optimum for the log-log SNR area.
  - So the provable statement for learning by living is a *stationary-regime* claim, not point convergence: under balanced, uncorrelated updates, the parameter process is a stable linear filter of the update stream, with memory kernel r(t) ∝ t^{−1/2} up to a horizon exponential in m.
  - For the design, the chain is linear with fixed C_k and g_k. Its convergence is immediate: a stable LTI system driven by bounded input has bounded state; and because the chain with a leak at u_m is a diffusion-like system with negative-definite coupling, it is asymptotically stable. (This last point is our reading of the equations.)
- **Online vs nightly split as one chain:**
  - u_1 to u_k, with fast timescales, update online at every learning step from words, face, voice and acts.
  - The deep variables (hours to months) can be advanced in one large Euler step at night. Kaplanis 2018 does exactly this, with Δt = 64 per replay batch (kaplanis-2018-complex-synapses-rl.md).
  - Nightly replay is then the "activity-mediated coupling" between fast and slow stores that the authors propose.
  - Choose m ≈ log₂(longest horizon in updates): months of conversations at ~10⁵–10⁶ updates per month need m ≈ 20–30. Kaplanis used 30.
- **Conditions the design must respect:**
  - Balanced potentiation/depression, i.e. zero-mean updates. Systematically signed updates, such as a persistent positive prediction error from a partner who is always kind, break the result. A homeostatic re-centring of the update stream is required (footnote: otherwise "a homeostatic mechanism would be needed").
  - Updates are assumed uncorrelated (random patterns). Real conversational updates are correlated, so the result is a benchmark, not a guarantee.
- **Metaplasticity and spacing as design features:** heavily rehearsed partner facts become resistant to contrary updates, and spaced re-encounters consolidate best. These are behavioural predictions the design inherits for free.

## Sources
- arXiv:1507.07580v1 PDF via pdftotext, 2026-12-01.
- Not read: doi:10.1038/nn.4401 (published version) and the Supplementary Information (including the S.1 optimality proof).
