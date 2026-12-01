# Yang, Kautz & Hatamizadeh 2025: "Gated Delta Networks: Improving Mamba2 with Delta Rule" (read in the original, 2026-12-01)

Citation: S. Yang, J. Kautz, A. Hatamizadeh. "Gated Delta Networks: Improving Mamba2 with Delta Rule." ICLR 2025. arXiv:2412.06464. https://arxiv.org/abs/2412.06464

What I read: arXiv PDF, text-extracted: §1–2 (background), §3.1 (gated delta rule; online-learning Table 1), §3.2 (S-NIAH case study), §3.4 (block, hybrids), Table 3 LM numbers (from extracted table columns), §5 discussion on future objectives, footnotes 2–4. Not read: §3.3 chunkwise algorithm derivation, App. A proofs, remaining experiment tables in detail.

## What it is (exact)
- **Gated delta rule (eq. 10):** S_t = S_{t−1}(α_t(I − β_t k_t k_tᵀ)) + β_t v_t k_tᵀ, o_t = S_t q_t, with data-dependent α_t ∈ (0, 1) (decay) and β_t ∈ (0, 1) (write strength). α uses Mamba2's parametrisation (footnote 4: "We use Mamba2's parameterization for α but omit it for brevity"), i.e. α_t = exp(Δ_t A) with Δ_t = softplus(·), A < 0.
- Footnote 2: β_t ∈ (0, 2) allows negative eigenvalues for state tracking (Grazzi et al. 2024; Siems et al. 2025).
- Limits: α_t → 0 clears memory; α_t → 1 recovers pure delta rule (selective update without touching other content).
- Block: q, k, v from linear projection + short conv + SiLU; **L2 normalisation on q, k "for training stability"**; α, β from linear projections; output normalised and SiLU-gated before output projection. Hybrids: H1 = Gated DeltaNet + sliding-window attention (SWA); H2 = Mamba2 + Gated DeltaNet + SWA.

## Results and conditions
- **Online-learning objectives (Table 1, framework of Liu et al. 2024 "Longhorn"):** each update is the closed-form minimiser of
  - Linear attention: ‖S − S_{t−1}‖²_F − 2⟨S k_t, v_t⟩ → S_t = S_{t−1} + v_t k_tᵀ
  - Mamba2: ‖S − α_t S_{t−1}‖²_F − 2⟨S k_t, v_t⟩ → S_t = α_t S_{t−1} + v_t k_tᵀ
  - Longhorn: ‖S − S_{t−1}‖²_F − β_t‖S k_t − v_t‖² (sign as printed) → S_t = S_{t−1}(I − ε_t k_t k_tᵀ) + ε_t v_t k_tᵀ, ε_t = β_t/(1 + β_t k_tᵀk_t) (implicit online learning, Kulis & Bartlett 2010)
  - DeltaNet: ‖S − S_{t−1}‖²_F − 2⟨S k_t, β_t(v_t − S_{t−1}k_t)⟩ → S_t = S_{t−1}(I − β_t k_t k_tᵀ) + β_t v_t k_tᵀ
  - **Gated DeltaNet: ‖S − α_t S_{t−1}‖²_F − 2⟨S k_t, β_t(v_t − α_t S_{t−1}k_t)⟩ → S_t = S_{t−1}α_t(I − β_t k_t k_tᵀ) + β_t v_t k_tᵀ.**
- **SGD reading (§3.1, stated):** with L(S) = ½‖S k_t − v_t‖², the delta rule is S_{t+1} = S_t − β_t ∇L(S_t); "the gated delta rule can be viewed as incorporating an adaptive weight decay term α_t into the SGD update". Exactly: S_t = α_t S_{t−1} − β_t ∇L(α_t S_{t−1}) — a decay-then-gradient step.
- Interpretation given: the ‖S − α S_{t−1}‖² term is a proximity regulariser that "prevent[s] state divergence from previous values"; α_t relaxes it when the state is saturated.
- **S-NIAH (1.3B, Table 2):** S-NIAH-1 (pass-key) at 8K: DeltaNet 98.8, Mamba2 30.4, Gated DeltaNet 91.8 ("decay hurts retention"). S-NIAH-2 at 8K: DeltaNet 14.4 (collision without clearance), Mamba2 17.0, Gated DeltaNet 29.6. S-NIAH-3 (UUIDs) at 4K: DeltaNet 22.4, Mamba2 4.6, Gated DeltaNet 27.6 ("delta rule helps memorisation").
- LM (1.3B, 100B FineWeb-Edu tokens), Wiki ppl as read from the extracted table, in row order RetNet, HGRN2, Mamba, Mamba2, DeltaNet, Gated DeltaNet: 19.08, 19.10, 17.92, 16.56, 17.71, 16.42 (lowest among recurrent models).
- §5 points to nonlinear-regression objectives ½‖f_S(k) − v‖² (TTT, Titans) as more expressive but needing chunk-level nonlinear updates.

## Relevance to the internal-state design
- **The best-supported single update rule for an affective fast memory:** S_t = α_t S_{t−1}(I − β_t k_t k_tᵀ) + β_t v_t k_tᵀ. It is exactly (decay by α) then (one SGD step with LR β on ½‖S k − v‖²). Both gates are per-tick functions of the percept: α = how much the whole affective memory relaxes (sleepiness, context switch, "new conversation"), β = how strongly this moment is learned (salience, surprise).
- **Contraction condition (my derivation from the stated eigenvalues):** with ‖k_t‖₂ = 1, β_t ∈ [0, 1], α_t ∈ (0, 1): ‖α_t(I − β_t k kᵀ)‖₂ = α_t < 1, so the state map S ↦ S α(I − βkkᵀ) + βvkᵀ is a contraction in Frobenius norm with modulus α_t, and ‖S_t‖_F ≤ α_t‖S_{t−1}‖_F + β_t‖v_t‖. With α_t ≤ α_max < 1 and ‖v‖ ≤ V: sup_t ‖S_t‖_F ≤ V/(1 − α_max). Two trajectories driven by the same inputs converge at rate Π α_t (incremental stability / fading memory) — reusable directly in a stability proof.
- **Proximal objective = Lyapunov-style certificate per tick:** S_t is the exact argmin of a strongly convex objective (Table 1), so each step is well-defined and unique; useful for deriving properties (e.g. monotone decrease of the per-key error (S k_t − v_t) → (1 − β)(α S_{t−1}k_t − v_t)).
- Nightly consolidation fit: the fast state S (a few hundred kB) can be replayed during the night to distil persistent associations into slow weights, while α keeps the daytime fast state bounded.
- Cost at 10 Hz on CPU: as DeltaNet, ~3 d_k d_v MACs per head per tick plus projections; negligible.
- Limits: α scalar per head forgets all associations uniformly (trade-off measured in S-NIAH-1); eigenvalues in [0,1] unless β ∈ (0,2); retrieval quality limited by d_k (capacity ~ d_k near-orthogonal keys).

## Sources
- arXiv:2412.06464 PDF, https://arxiv.org/pdf/2412.06464 (downloaded 2026-12-01).
