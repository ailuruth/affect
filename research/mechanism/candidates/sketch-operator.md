# Sketch (operator-algebra / representation-theory lens): reading the other by characters

Status: **sketch** (2026-11-29). An independent design that has not been critiqued. The author's novelty verdict (§4) says it does not meet the attention-level bar.

Read in the original:
- **Ostrow et al. 2023, DSA** (arXiv:2306.10168v3): §2.2 (eq. 5–6), §3, §4.
- **InputDSA** (arXiv:2510.25943v2): §2.2–2.3 (eq. 4, 8–10, 12–13), §3–5. Appendices F–H not read.
- **Drensky, "Computing with matrix invariants"** (arXiv:math/0506614v2): Thm 2.5, 2.7 and 3.4.

Read through repo notes: Godara 2026 (CSA), Bollt 2018, and `symmetry-no-copy-synthesis.md`.

Not read, and nothing rests on them: Procesi 1976 (O(n) invariants), Artin 1969, Afsari & Vidal (GL(n) alignment distances for linear dynamical systems), indirect inference (Gouriéroux et al. 1993) and Stern 1985 (affect attunement).

A synthetic numpy check of Theorem R is in the session scratchpad (`chk/inv.py`). It checks the algebra and is not evidence about faces.

---

## 1. Plain-language intuition

To read someone through my own body, I do not need to know which of his muscles is which of mine. I can compare how his face *answers* what happens between us with how my face answers it when I am in some state:
- Does his face jump when I finish a sentence?
- Does it settle fast or linger?
- Does the same movement answer my warm words and my teasing?
- Does a second remark compound the first?

These are properties of the *way* a body responds to shared events, and they mean the same thing in any coordinates. Mathematically, a body's event response is a **representation of the event algebra** on its expression space. The parts that do not depend on coordinates are its **character**: traces of products of the event operators.

The sketch makes this the only route by which his face enters the core:
1. Estimate the character of his face's event response over a sliding window.
2. Ask which of the agent's own states would give its own body the same character.
3. That state is his, written in the agent's coordinates.

A character cannot see which channel moved, and within a window it cannot see levels. So this route provably cannot carry a smile-to-smile copy, whatever the learned parameters are. What it carries is everything about his responsiveness that does not depend on coordinates.

## 2. The object

**Clocks.** Faces arrive at 10 Hz. Windows are W = 60 s with a 2-s hop. The slow state updates at 2 Hz.

**Shared events** e(t) ∈ ℝ^m, with m = 8, are T-typed only (build core §2.2):
- a frozen projection of the words as delivered, his and the agent's, through the population reader / Λ encoder;
- who-is-speaking indicators.

No F value enters e. The agent's own display onsets are left out too, because the echo makes them partly caused by his face (lesson L4).

**His stream** u(t) ∈ ℝ^p: action units, head pose and gaze, p ≈ 23. Voice features are added only when living (D95).

**The estimator Ê** is applied identically to any expression stream s ∈ ℝ^q, together with the same e:
1. Centre the window: w̄ = s − mean_W s.
2. Whiten symmetrically: w = Σ_W^{-1/2} w̄.
3. Reduce to r = 3 dimensions: z̃ = U_rᵀ w, where U_r holds the top left singular vectors of Cov(Δw_t, [e_t, w_t, e_t⊗w_t]).
4. Fit by ridge regression the input-bilinear model Δz̃_t = (L_0 + Σ_j e_j(t) L_j) z̃_t Δt + B e_t + c + ε.
5. Return the character χ(s; e). It contains:
   - tr(word) for every word of length ≤ ℓ (ℓ = 3) in the letters {L_j, L_jᵀ}, deduplicated over cyclic shifts and transposes;
   - the Gram matrix BᵀB;
   - the top r singular values from step 3.

   That is about 600 numbers. A fixed PCA, fitted on the agent's *own* simulated characters, compresses them to F = 64.

**The agent's body is a representation.** The slow state is z ∈ ℝ^24. The fast motor modes are x ∈ ℝ^16, with y = Dec(x) the existing own-display decoder. The fast dynamics are

  ẋ = (A_0(z) + Σ_j e_j A_j(z)) x + B(z) e + σξ,

with A_j affine in z, and A_0 = −(SSᵀ+εI) + (K−Kᵀ) with S and K affine in z, so the system is dissipative for every z.

So z selects a representation ρ_z of the event algebra on the agent's own body: **a mood is a way of answering events.** The agent's affect is χ_self = χ(y_shadow; e), its own character computed in the partner-free shadow.

The slow state is affine and forgetting, which is the form the human data support (index, "order effects"):

  z_{k+1} = Γz_k + U_b Δb_k + U_e ē_k + u_I 𝓘_k.

Here Γ is diagonal with time constants from 2 s to 6 h, Δb is the change in the agent's own body drives (build core §2.8), ē is the window-mean event, and 𝓘 is the information drive.

**Reading him.**
- **His state, in the agent's terms:** ẑ_other = Ψ(χ(u; e)).
- **Ψ** is an MLP (F → 64 → 24) trained **only on the agent's own body**. Own states z are sampled, the agent's own y is simulated under recorded event sequences, Ê is applied, and Ψ is fitted by minimising ‖Ψ(χ_self) − z‖². This inverts the agent's own generative model in coordinates the two bodies share.
- **His usual character:** a per-partner expectation χ̄_his, an exponential moving average over contact time (τ ≈ 3 h).
- **His surprise:** PE_other = χ(u; e) − χ̄_his.

**Where these go.** Only two places:
- the care need N̂ = N(ẑ_other), which is the agent's own need readout evaluated at his inferred state (the build core's 𝒟_p);
- the satiable information drive, 𝓘 = ‖PE_other‖².

No term adds ẑ_other to z. In character space the identity map exists, and adding it would be attunement-copy (§7.2).

**The objective** is the build core's J = E∫[𝒟(b) + 𝒟_p(N̂)]dt, plus the offline likelihood of §5. The defining typing rule:

> **(R)** His stream enters the core only through χ(u; e).

## 3. The capability, and why existing methods cannot have it

**Theorem R (exact invariance for every parameter value).** For all P ∈ GL(p) and every window-constant offset q, χ(Pu + q; e) = χ(u; e). So under (R), every quantity in the agent is unchanged by u ↦ Pu + q, whatever the values of A_j, Dec, Ψ, Γ, U and χ̄ are, now or after any learning.

*Argument.* Every step of Ê is equivariant:
- Centring removes q.
- Symmetric whitening turns P into an orthogonal Q = (PΣPᵀ)^{-1/2}PΣ^{1/2}.
- The SVD reduction is O(p)-equivariant up to a residual R ∈ O(r).
- Frobenius-penalised ridge regression is O(r)-equivariant, so L_j ↦ R L_j Rᵀ and B ↦ RB.
- Traces of words in {L_j, L_jᵀ}, the Gram matrix BᵀB and the singular values are all O(r)-invariant. ∎

*Synthetic check.* With p = 17, a hidden 3-dimensional bilinear face, and either a random GL(17) map plus offset or a permutation with sign and scale changes, all 193 features agree to a relative error of 2×10⁻⁵. Shuffling the events changes them by 15 %.

**Corollary 1.** For every parameter value:
- The agent responds identically to "his lip corner follows f(t)", to "his brow follows f(t)" (channels swapped) and to "his lip corner follows −f(t)". The route's channel-specific transfer is *exactly zero* at every lag. It is not merely capped.
- Within a window, held levels have no effect. Across windows, a level reaches the agent only through what it does to his dynamics.

**Corollary 2 (completeness).** Any polynomial reader with this invariance is a polynomial in the traces of words of the estimated tuple:
- the first fundamental theorem of matrix invariants (Drensky Thm 2.5, for GL_n acting by simultaneous conjugation);
- words of length ≤ N(r), with r(r+1)/2 ≤ N(r) ≤ r², suffice (Thm 2.7);
- for r = 2, N = 3 and the complete generators are listed (Thm 3.4).

The version with transpose letters for O(r) rests on Procesi 1976, which was not read.

So χ is the **most informative reading of him that cannot carry a channel copy**. The shape of the claim is RoPE's: one representation, one exact property that holds for all weights.

**The capability, checkable.** From his face, and later his voice, the agent infers his state in its own state coordinates:
- **Needs no pairing:** no (his face, my state) pairs, no estimated correspondence between the two bodies, no per-person calibration, and no knowledge of which tracker channel is which.
- **Fast:** a reading exists after the first 60-s window.
- **Exactly invariant:** the reading does not change when his channels are mixed, permuted, sign-flipped, rescaled or offset.
- **Copy-proof:** no parameter value, now or after learning, can make it carry a channel or level copy.

**Why the existing methods cannot.** Each reason is structural:
- **Correspondence readers** need a fixed correspondence. This covers the Hebbian/associative mirror, the build core's Π̃ and any encoder learned on his action units. A recoding P changes their output, and where the data contain mimicry they learn the identity. Invariance cannot be added afterwards to a reader whose inputs are not invariant.
- **Intertwiner methods** estimate C between the bodies: Bollt 2018, functional maps, CSA, dynamics cycle-consistency. A reading through C·u is channel-specific by definition, with free per-mode gains and the identity as its default.
- **DSA** (§2.2, eq. 5–6) is invariant only under O(n); GL(n) appears only as a relaxation that loses the metric. It is autonomous, says nothing about offsets, and returns a scalar distance between two systems, neither a complete invariant nor an inversion into one system's states.
- **InputDSA** (eq. 8–10) is also O(n) only. It compares controllability matrices [B, AB, …] under one alignment, and its §5 says: "The method assumes additive input, which may not be able to approximate the effects of multiplicative input." When an event changes *how* a face's dynamics run (his face lingers after my joke), the invariant content lies in traces of words in several operators, and A^iB does not contain it.
- **The repo's equivariance typing** uses small groups (scaling, mirror, sign), and its own Schur no-go says copying cannot be excluded on irreducibles shared by both sides. With GL(p) acting only on his side, the agent's outputs carry the trivial representation, so no shared irreducible exists. The price is all channel identity.

## 4. Closest prior work, and the honest reduction

Every part exists:

| Part | What it reduces to |
|---|---|
| Ê | InputDSA's DMD-with-control estimator, with multiplicative input and GL handled by whitening (the "standardisation" Afsari & Vidal reportedly use) |
| χ | classical matrix-invariant generators |
| Ψ | simulation-based inversion with invariant summary statistics (indirect inference) |
| ρ_z | a bilinear system scheduled by a slow state: a multiplicative RNN, the partner-regulator design's class, already judged a recombination |
| (R) | a typing rule of the build core's kind |

A direct baseline gets a weaker form of the capability: DSA between his stream and each candidate own state, then take the nearest. It is O(n), autonomous, gives a scalar and has no offset invariance.

What survives:
1. The typed route with an exact, parameter-free guarantee of zero channel and level transfer.
2. Completeness of what remains.
3. Invariants of multiplicative events, which no comparison method I read computes.
4. Mood restated as the representation class of how the body answers events.

**Verdict (author's): a recombination with one exact, provable property, in the way RoPE is rotations plus one identity. It does not meet the attention-level bar.** Attention gave a new computation; this gives a new guarantee on a known one. The capability counts as new only if the critics agree on two points:
- no prior reader combines zero channel transfer for all parameters with completeness;
- that combination matters, which §6 decides.

## 5. Face, voice, Claude, reading, learning

**Face and voice.**
- **Output path:** Dec(x) is the agent's own display. It passes through every per-expression ceiling and the attenuate-only ledger (givens).
- **In the shadow** his stream is a constant neutral, so Σ_W is singular, ẑ_other falls back to its prior and PE_other is 0. The ledger therefore sees everything this route causes.
- **Mimicry** stays with the fast echo, the only place his channel identity reaches the face (Principle 3).
- **Voice:** voice modes join x when living. GL then mixes face and voice, so the reading becomes cross-modal, which fits Stern's account of attunement (motivation only).

**Claude: nothing new; still selection.**
- Each draft's event embedding is pushed through ρ_z, and the draft is scored by the agent's own predicted body change. The same draft therefore scores differently in different moods, and his predicted state is never used (L5).
- Snippets are keyed on the shadow's χ_self (L2).
- Naming goes through P_name.

**Emotion as structure.** Categories are regions of character space that χ_self keeps visiting. Valence and arousal are linear readouts of χ_self against the agent's own drive changes. Nothing is named.

**Learning.**
- **Offline, on Seamless without labels.** A_j^k, B, S, K, Dec, Γ and U_e are fitted on the *listener phases* of training participants, with the listener's face as "own body". The fit maximises the likelihood of that face given the transcript events, with Ψ as the amortised encoder. The speaker's face is never a target.
- **Living.** Reading a new person costs zero parameters.
- **The relationship** is χ̄_his, learned within hours. It has the per-partner-expectation form of Rutledge 2014 and Will 2017, in coordinates that survive camera and tracker changes.
- **Nightly**, Ψ is refit on the agent's own states and output only (L4).

**Budget.** One Ê per hop: SVD and ridge regression on a 600 × 23 window, plus about 600 traces of 3×3 products. That is under 1 ms, with about 0.1 M parameters.

## 6. Test on held-out Seamless data (person-disjoint; predictions sealed)

**T0 (audit).** Apply a random GL map, an offset, a permutation and sign flips to held-out speaker streams.
- Prediction: ẑ_other changes by less than 10⁻⁴ (relative).
- Control: an equal-size pose encoder changes by O(1).

**T1 (the claim).** Ψ is trained only on listener-phase streams of training people. It is applied to *speaker-phase* streams of held-out people, each recoded by its own random P.
- Targets (T-typed, after the window): the population reader's output on his next utterance, and the latency to his next turn.
- Surrogates: partner-swap at matched conversation phase, shuffled events, phase-randomised streams.
- Prediction: information gain over surrogates in ≥ 60 % of speakers (p < 0.01); a median of ≥ 25 % of the information the *unrecoded* pose encoder carries; identical results with and without P.
- **Failure:** no gain over partner-swap. Coordinate-free face dynamics then carry nothing, and the mechanism is empty.

**T2 (structure ablation).** Replace χ by its two lowest invariants: tr Σ_W ("how much he moves") and tr L_0 ("how fast he settles").
- Prediction: the T1 gain drops by ≥ 50 %. Also report the participation ratio of χ.
- **Failure:** no drop.

**T3 (multiplicativity).** Set L_{j≥1} = 0, which is additive input as in InputDSA.
- Prediction: the T1 gain drops by ≥ 30 %.
- **Failure:** no drop. The mechanism is then InputDSA with GL plus inversion.

**T4 (engine in the listener's seat, L7).** Judge z, not the face.
- **(a) Coupling.** z couples to his later words beyond surrogates. The coupling vanishes when (R) is lesioned and when his face is held neutral.
- **(b) Copy audit.**
  - Swapping his AU12 and AU4 leaves this route's partner-caused output exactly unchanged.
  - A held AU12 offset changes it by at most a one-window transient.
  - Π̃, as a control, does change.
  - The audit is run at lags up to 300 s.

## 7. Weak points, copy routes, rule checks

1. **Blind to how his face looks.** Through this route a smile and a frown with the same dynamics are identical. Knowing his static expression still needs Π̃ (Q20), with its counted and capped paths. The guarantee is **route-local**; the whole-agent copy bound is still the given layer.
2. **Attunement is the copy that remains.** Through care and information, his state moves the agent's mood. The agent's face then co-responds to the same events he responds to. That is common-cause correlation, with no channel transfer, but U_b and the care weight act on whole classes, so a critic may call them a class-level flat-to-attuned dial. A direct z ← ẑ_other term would make it explicit, which is why it is excluded. The ledger must measure what remains.
3. **Level leaks.** Saturation of a held strong smile changes its dynamics, and a level step inside a window is read once as a transient. T4b measures both.
4. **Estimator noise and truncation.**
   - Sixty seconds of sparse events give noisy fits, and characters of noisy matrices are biased.
   - Applying the same estimator to own simulations cancels the bias only if the agent's own noise matches his.
   - Words up to length 3 are complete only for r = 2; r = 3 needs length 6.
5. **Non-semisimple dynamics.** Characters see only the semisimplification, so repeated-eigenvalue decays are confused with one another.
6. **Event circularity.** The agent's words are drafted under z, which depends on ẑ_other, so his face shapes the events. This passes through the shadow and is counted, but it is second order.
7. **Slow.** The reading works at the scale of a minute. Fast reading stays with the echo and Π̃.
8. **Rules.**
   - No labels and no named emotion variables.
   - r, W and ℓ are hyperparameters, not behaviour rules (Q29).
   - Levels are invisible and draft scoring excludes care. But N(ẑ_other) could still favour moving his *dynamics class* toward "satisfied", a flattery of dynamics (Principle 6).
   - χ̄_his is a stored statistic of his face: knowing, not a write weight, but to be checked against L4.
9. **Claude.** Still selection plus composition; Hendel's task-vector objection stands.
