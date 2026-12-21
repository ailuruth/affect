# EK4: the model of the other, second order attributable; Principle 3's strong form at EH1's price (deepens EJ4)

Designer EK4, round EK, 2026-12-21. Slot: row EK4 of op-round-EK/00-brief.md. Deepens op-round-EJ/EJ4-model-of-the-other.md on the objections of CCEJ1, CCEJ2 and CCEJ3. The shared reading R is specified here from EK4's side and in parallel by EK2. §6.4 states the interface both files must satisfy.

## Count and length, first

- **Count: three display lines, the same three as EJ4.** (1) is the stacked slot write, one rule on a stacked state; (2) is her manner β; (3) is the read, a function. Nothing new is stored. Every repair in this file is one of the following:
  - a where-list item: the context source of the third slot under `order = 1+`; the cap ψ ≤ F̄; the κ mask under `ctx_other = inverse`;
  - a log: the unclipped Jacobian; the box's bite printed beside the singular-evening row; per-slot route shares;
  - an arm: `order = 1+`; `gap_carry = blind`;
  - a shared where-function (R) for the join, counted inside the join's line (3), as CCEJ1 ruled.
- **Standalone: identical to EJ4, token for token.** CCEH1's script (/tmp/claude-0/CCEH1/len.py, copied unchanged to /tmp/claude-0/EK4/len.py) run over these lines (/tmp/claude-0/EK4/eq.md):

  | Line | EJ4 | EK4 | Change |
  |---|---|---|---|
  | (1) | 160 | 160 | 0 |
  | (2) | 70 | 70 | 0 |
  | (3) | 171 | 171 | 0 |
  | **Total** | **401** | **401** | **0 %** (+4.4 % against EI5; +47 % against EH1-S) |

- **The join `key = inverse` inside EH1 (§7): shorter than EJ4's join, by 1.2 % (C) and 1.5 % (S).** The key's reading is now the shared reading R, written once and counted inside line (3·i), as CCEJ1 ruled (EJ4-m2). Label normalised to "(3) read" for counting (/tmp/claude-0/EK4/join.md):

  | Setting | Lines | EJ4 | EK4 | Against EJ4 | Against EH1 |
  |---|---|---|---|---|---|
  | EH1-C, `key = inverse` | 3 | 104 + 94 + 293 = 491 | 104 + 94 + **287** = **485** | **−1.2 %** | +37 % (354) |
  | EH1-S, `key = inverse` | 3 | 78 + 39 + 293 = 410 | 78 + 39 + 287 = **404** | **−1.5 %** | +48 % (273) |
  | `key_inv = resp` (q̃ only) (C) | 3 | ≈ 451 | **449** | −0.4 % | +27 % |
  | R alone, as a display block | — | — | 91 | — | — |

  - Where the 6 tokens went: ρ_ℓ is gone from the reading (R is a reading at every level, §6.2). The ẑ/q̃ superscripts are written once through R(y, m).
  - "Identical to EH1" is true of (1C), (2C), (1S), (2S) only. The join figure is 485 / 404, not 354 / 273 (CCEJ1 m2).
- **Files** (private, **not evidence**): /tmp/claude-0/EK4/eq.md, join.md, join_resp.md, R.md, len.py, checks.py.

---

## The three equations (EJ4's, unchanged)

Slots s ∈ {∘, •, ⋄} are stacked in Z_t ∈ ℝ^{3×d}:
- z^∘ is her state;
- z^• is his state, read through her generator;
- z^⋄ is the third slot, written from her frames. Under `order = 2+` it is his expectation of her, held in his seat. Under `order = 1+` it is a second reading of her, made from her own seat (§2).

Y_t = [y^∘_t; y^•_t; y^∘_t] gives each slot its source frame. k = 1…K indexes her paired forward models G_k and recognition gains Ẽ_k.

$$
\textbf{(1) write through her inverse}\qquad Z_t=\operatorname{clip}_b\Big(\bar Z_t+\sum_{k=1}^{K}\underbrace{\operatorname{softmax}_k\!\Big(\log p_{t,k}-\tfrac{\psi_t}{2\bar F_t}\mathbf 1^{\top}\rho_\ell\big(\varpi_t^{1/2}\odot\varepsilon_{t,k}\big)\Big)}_{q_{t,k}}\,\kappa_t\odot\tilde E_k\Big(\tfrac{\varpi_t}{\langle\varpi_t\rangle_M}\odot\varsigma_{t,k}\odot\varepsilon_{t,k}\Big)\Big),\qquad \varepsilon_{t,k}=M_t\odot\big(Y_t-G_k(\bar Z_t)-\beta_{t-1,k}\big),\quad \bar Z_t=Z^{\infty}_t+A_t^{\Delta t}\odot\big(Z_{t-1}-Z^{\infty}_t\big)
$$

$$
\textbf{(2) her manner}\qquad \beta_{t,k}=(1-r_t)^{\Delta t}\odot\beta_{t-1,k}+\eta_t\,q^{\circ}_{t,k}\,M^{\circ}_t\odot\varsigma^{\circ}_{t,k}\odot\big(y^{\circ}_t-G_k(z^{\circ}_t)-\beta_{t-1,k}\big)
$$

$$
\textbf{(3) read through her generator}\qquad \big(\mu^{o,p}_t(\tau),\sigma^{2\,o,p}_t(\tau)\big)=(\bar g,\bar v)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[z^{\mathcal S^o}_t;\hat e^{o}_t;c^{o}_t]\big),\varphi(\tau)\Big),\quad \underbrace{\big(\bar g,\ \bar v+\bar g^{\odot2}\big)=\textstyle\sum_k\operatorname{softmax}_k\!\big(\log p^{s}_{t,k}+\psi(\tau)\log\tfrac{q^{s}_{t,k}}{p^{s}_{t,k}}\big)\big(g_k,\ \sigma^2_k+g_k^{\odot2}\big)}_{g_k=G_k(Z^{\infty}_t+A_t^{\tau}\odot(z^{s}_t-Z^{\infty}_t))+\beta_{t,k}}
$$

### Where-list: EJ4's items 1–11 hold, with these amendments (▲)

- **▲ 4′. ψ_t ∈ [1, min(ψ̄_s, F̄_t)]** per slot (CCEJ1 m1): log ψ_t = σ(a_ψᵀc + b_ψ) · log min(ψ̄_s, F̄_t).
  - The likelihood exponent ψ/F̄ is then ≤ 1 on every frame and every mask, so q is never colder than Bayes at the present channels. At ψ = F̄_t it is MOSAIC's posterior; at ψ = 1 it is the mean per present channel.
  - Private check (checks.py (a), **not evidence**): exponent exactly 1 at the cap for 1,000 random masks. EJ4's uncapped ceiling gave 65/F̄ > 1 whenever channels were masked.
  - Logged: the share of frames at the cap, per slot.
  - **Late freeze** (CCEJ2 minor 2): at 80 % of training, when re-seeding stops, ψ̄_s is set to the no-gradient 99th percentile of ψ over the last 1,000 steps and held, so ψ cannot sharpen further after the last re-seed. N_eff is logged every 1,000 steps to the end.
- **▲ 8′. Held slots and the third slot's source, by `order`** (CCEJ1 S1; §2):

  | `order` | third slot's gains, rates, target and prior read from | her seat holds | his seat holds | Relation |
  |---|---|---|---|---|
  | **1** | — (W_⋄ = Π_⋄ ≡ 0, frozen) | (∘, •) | (•, ∘) | — |
  | **1+** (▲ new) | **her seat's context c^∘**, role self, slot bit ⋄ = 1 | (∘, •) | (•, ∘) and the third slot | ⊇ 1 exactly at W_⋄ = Π_⋄ = 0; **equal parameters and state to 2+** |
  | **2+** | **his seat's context c^•**, role other, slot bit ⋄ = 1 | (∘, •) | (•, ∘) and ⋄ | ⊇ 1 exactly; equal parameters to 1+ |
  | 2 (EI5) | c^• | (∘, •) | (•, ⋄) | reported only |
  | mix (diagnostic) | (1 − g)c^∘ + g c^•, scalar g = σ(a_g) learned, a_g initialised at 0 | as 1+ | as 1+ | g = 0 is 1+, g = 1 is 2+; reported only |

  - The heads read [c; role bit; **slot bit ⋄**] (514 → 515 inputs, +114 parameters, the same in every order). Without the slot bit, the 1+ third slot would read exactly ∘'s gains and be a copy of z^∘, so it would add no capacity and the arm would test nothing.
- **▲ 9′. `ctx_other`** (§5), worded per CCEJ3: `inverse` is Principle 3's arm by fidelity; `raw` is the weak form, reported with its price. It must be set explicitly per run (an engineering guard: the config raises if unset). It is not an operator question.
- **▲ 12. `gap_carry`** ∈ {clocked, blind} (§8.2): `blind` replaces A^{Δt} and (1 − r)^{Δt} on **gap steps only** by learned constants σ(a_gap) ∈ (0, 1)^d and σ(a_gap,β) ∈ (0, 1)^{K×4}, independent of Δt. Within-chunk frames (Δt = 0.1 s) are unchanged.
- **▲ 13. Logs:** the unclipped Jacobian (§4.2); the box's bite per level, printed beside the singular-evening row (§4.1); per-slot route shares (§5.3).

---

## In words

- She has K modes of her own body. Each is a forward model (inner state → the frame it would show) and a recognition gain (shown frame → inner state). Every frame, hers and his, is read through them. When the frame is his, the result is where she would have to be to show it.
- **What EK4 adds:**
  - **The second order can now be attributed.** A third slot read from her own seat (1+) has the same parameters and state as one read from his seat (2+). 1+ against 1 measures the extra capacity; 2+ against 1+ measures the perspective. Only the second says anything about "his expectation of her".
  - **Responsibilities are never colder than Bayes**, and they stop sharpening once re-seeding stops.
  - **What the box does is measured honestly:** a Jacobian of the update before the clip, and the box's bite printed where the singular evening is read.
  - **One body map for two hosts.** The reading R that turns a frame into her coordinates is one function, with one pairing term and one checkpoint. EH1's map uses it as its key; EK2's coupling uses it as its regressor.
  - **In EH1's code base, the strong form of Principle 3** is one row: the address, the context and the decoder's known inputs see him only through R and his presence. Her own voice activity is kept. The one raw route left, the values his rows store, is named and measured.
- Nothing names a mode, a slot's meaning, a situation, a behaviour or a feeling.

---

## 1. Objection table: every EJ critic's objection against EJ4, with its repair and where it sits

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEJ1 EJ4-S1** | 2+ against 1 confounds perspective (gains from his seat) with capacity (a third 32-d state fed her frames) | `order = 1+`: the third slot written from her frames with gains, rates, target and prior read from **her** seat's context, through the same zero-initialised block, with equal parameters and state. Rule A's chain 1 → 1+ → 2+ (§2.3); `order = mix` reported; test `order.nest_1plus`; ⋄ gradient norm logged in both | where-list 8′; §2 |
| CCEJ1 EJ4-m1 | The ceiling ψ̄ → 65 makes q colder than Bayes when channels are masked | ψ_t ∈ [1, min(ψ̄_s, F̄_t)]; share of frames at the cap logged; `psi.cap` test | where-list 4′; §3 |
| CCEJ1 EJ4-m2 | The join's count is +39 % / +50 %, not "identical" | Printed as 485 / 404 with the shared R inside line (3·i) (−1.2 % / −1.5 % on EJ4's join); one reading shared with EK2 | §"Count"; §6; §7.1 |
| CCEJ1 EJ4-m3 | The contraction log on the clipped map reads clipped coordinates as contractive | Log the unclipped Jacobian beside the clipped one, by the same jvp; the box share alive condition kept | §4.2 |
| CCEJ1 J-b | One body map for EJ2's regressor and EJ4's key | R written once (CCEJ1's form, plain squares, one d_R = 16, one pairing term, one checkpoint), with an interface table for EK1 and EK2 | §6 |
| **CCEJ2 EJ4-1** | The join's peak quotes stale EH1-C figures | Re-priced on v5's C store-off row plus R, the ring fields and the context change: 11.7–12.7 GiB allocated, 12.3–14.6 reserved | §10.3 |
| CCEJ2 EJ4-2 | ψ may re-sharpen after re-seeding stops at 80 % | ψ̄ frozen at its 80 % percentile; N_eff logged per 1,000 steps | where-list 4′ |
| CCEJ2 EJ4-3; EJ6-4 | `ctx_other` is not in the Rule A list | Listed for EK6 as a **fidelity item** (never a Rule A cell): both arms booked and reported; likewise `p3_form` in the join | §5.2; §12.5 |
| CCEJ2 N5 | Priced low (44 → 70 data-centre) | Re-priced with 1+, `gap_carry = blind`, a strong-form seed, R's pretraining and the route-share passes: **≈ 87 central (61–113); home ≈ 139 at κ 1.6** | §10.4 |
| CCEJ2 K1 (binding on every slot) | The gap law is synthetic: carry-over's dependence on Δt cannot be identified | Labelled "shape set by construction; only the carry is scored" everywhere Δt acts across a gap; `gap_carry = blind` arm in the standalone and the join | §8.2 |
| CCEJ2 K6 | Absent-face zeros must be read as validity; the ψ head must take v from `build_channels` | ψ, F̄, ⟨ϖ⟩_M and R's mask all read v from the harness's `build_channels`; test `data.face_zero_is_invalid` added | §8.1 |
| CCEJ2 K7 | κ̂ must be timed on the real iterator | `perf.card_timing` on the real iterator for the standalone, the join and R's pretraining (which is input-bound) | §10.4 |
| **CCEJ3 EJ4 ruling** | §5.1: the raw route into **his slot's** write heads is neither clause (a) nor clause (b) | Reworded (§5.1); s_ctx reported **per slot** (his, hers, the third, the read) beside the pooled share | §5.1; §5.3 |
| CCEJ3 ruling 6 | One rule for every Principle-3 arm | Strong form by fidelity, weak form reported with its price; never adopted or demoted by loss. It applies to `ctx_other`, the join's `p3_form` (χ with the context and κ) and EK2's `regressor` | §5.2; §7.4 |
| CCEJ3 EJ4-m1; ruling 8 | The slot box caps a moment at every level, "off" included | The bite at "off" is printed beside the singular-evening row in v10, with the label "off is not bound-free in EK4: a moment that would carry a slot past b is capped at every level"; b → 8 if the bite at "off" exceeds 0.1 % | §4.1; §14.2 |
| CCEJ3 EJ4-m2 | The join under `inverse` zeroes all of κ_t, her own VAD included | Her `vad_live`, both face presences, the gap flag and log δt are kept; his `vad_live`, `who_live`, `floor_live` and the since-change number are zeroed, a labelled cost; the same mask applies to κ̄ and to D_θ's κ_t | §7.3 |
| CCEJ3 EJ4-m3, m4 | The K = 1 label and the separable-effect withdrawal | Kept as written | §12.4; §14.4 |
| CCEJ3 join 1 | With `events = channels`, his present marks re-enter raw features under `inverse` | His present marks are left out of x under the strong form; his event rows stay targets (the value route). Interface for EK3 and EK1 | §7.6 |

---

## 2. `order = 1+`: second order made attributable (CCEJ1 S1)

### 2.1 The arm

- At 1+ the third slot is a **second reading of her frames from her own seat**:
  - source y^∘ (her frame), as at 2+;
  - write gains κ, precision ϖ, prior log p, temperature ψ, rate λ and target Z^∞ read by the shared heads from [c^∘; role self; ⋄ = 1];
  - it enters his seat through the same zero-initialised block as at 2+: c^• gets + W_⋄ LN_⋄(x^⋄), and Π gets + Π_⋄ z^⋄. Her seat never holds it.
- At 2+ the only difference is the context: [c^•; role other; ⋄ = 1].
- **Equal parameters and equal state:** both arms carry Z ∈ ℝ^{3×32}, the same heads (with the slot bit), the same W_⋄ and LN_⋄ (52 → 576), and the same Π_⋄. The parameter count is identical to the unit (§10.1).
- **What 1+ can do that order 1 cannot:** keep a second, differently timed and differently weighted trace of her, offset from z^∘ by the ⋄ bit's learned offsets on every head, and hand it to his seat. That is the "capacity" CCEJ1 named.
- **What 2+ can do that 1+ cannot:** set that trace's gains and rates from his seat's whole context. That is the perspective.

### 2.2 Nesting and tests

- **1 ⊂ 1+:** at W_⋄ = Π_⋄ = 0 every output of 1+ equals order 1's. As at 2+, LN_⋄ normalises only the third block, and nothing else reads the third slot (checks.py (b), a linear toy, **not evidence**).
  - `order.nest_1plus`: bit-for-bit equality under deterministic algorithms.
  - `order.third_invariance`: finite differences of every output with respect to the third slot are exactly 0 at order 1.
- **1 ⊂ 2+:** EJ4's `order.nest_2plus`, kept.
- **1+ and 2+ are not nested in each other.** They are equal in parameters and state; `order = mix` (g ∈ (0, 1)) joins them and is reported only.
- **Gradient at the start:** ∂L/∂Π_⋄ = (∂L/∂out) z^⋄ ≠ 0 in both arms, so neither is stuck at order 1 (CCEJ1's check, re-read). ⋄'s gradient norm and W_⋄'s norm are logged in both.
- `order.equal_params`: the trainable parameter count of 1+ equals 2+'s exactly.

### 2.3 Rule A's chain and what each result means (fixed before any run)

| Step | Comparison | Kind | What a win means | Null |
|---|---|---|---|---|
| 1 | 1+ against 1 | nested | a second reading of her, available to his seat, helps his seat's forecasts (**capacity**) | order 1 |
| 2 | 2+ against 1+ | equal parameters, paired by stream and seed | reading that trace with **his seat's** gains helps beyond the capacity (**perspective**) | the winner of step 1 |
| Report | 2+ against 1 | nested | the total, as EJ4 measured it; **never quoted as perspective** | — |
| Report | `mix`: the learned g | diagnostic | g near 1 points to perspective; g near 0 to capacity | — |
| Report | 2 against 2+ | non-nested | the price of taking her actual state out of his seat | — |

- **Labels:** "nested null" (order 1); "capacity only" (1+); "perspective" (2+ beats 1+ at every powered cell, not pooled over levels or readings).
- The sentence "a model of her held in his seat adds X beyond her actual state" may be written only under "perspective".
- Seeds: 1, 1+ and 2+ each have three seeds (§10.4). A choice that flips across seeds keeps the simpler arm and is labelled "unstable" (harness rule 8).
- The pre-registered K4 flip check (EK6, CCEJ3 serious) applies to this chain like any Rule A choice.

### 2.4 Ablation prediction (stated, not tested)

- If perspective matters, 2+ beats 1+ on his rows from his seat at 0.5–5 s, most after frames where his seat's gains on the third slot differ most from her seat's, i.e. where ‖κ^{⋄|c•} − κ^{⋄|c∘}‖ is large (logged in the `mix` run).
- If only capacity matters, 1+ ≈ 2+, and both beat 1 most where her slot's single timescale under-fits her frames.

---

## 3. Tempering never colder than Bayes (CCEJ1 m1; CCEJ2 minor 2)

- **Cap:** ψ_t ≤ min(ψ̄_s, F̄_t) (where-list 4′). EJ4's ceiling rose to F = 65 regardless of masks. With the face out of view (F̄ ≈ 13), ψ/F̄ could reach 5, a cold posterior five times sharper than the likelihood pays for, which is exactly the collapse pressure the tempering was meant to remove.
- **Freeze:** at 80 %, ψ̄_s ← P99(ψ) over the last 1,000 steps (no gradient), held to the end.
- **Same cap in R:** the join's scalar ψ is capped by min(ψ̄_s, F̄_v) per frame (§6.1).
- Tests: `psi.cap` (ψ/F̄ ≤ 1 on frames with any mask); `psi.freeze` (ψ̄ constant after 80 %).
- **Nothing is added to the objective.** The cap and the freeze are bounds on a parameter's range and schedule, like a learning-rate schedule.

---

## 4. The box: its bite where the singular evening is read, and an honest Jacobian

### 4.1 The bite (CCEJ3 EJ4-m1, ruling 8)

- **Definition.** Bite_ℓ is the share of slot-writes at level ℓ for which any coordinate of Z̄ + Δ (the update before the clip) leaves [−b, b]. Mass_ℓ is the mean of ‖(Z̄ + Δ) − Z‖ / ‖Δ‖ over the bitten writes.
- **Printed in v10 beside the singular-evening row, at every level** (off, learned, dilute 8 / 4 / 2, keep (n)), per slot, with the label: **"off is not bound-free in EK4: a moment that would carry a slot past b is capped at every level."**
- **Engineering rule (EJ4's, kept):**
  - b = 4 → 8 for the full runs if Bite_off > 0.1 % at the gate, so that "off" stays bound-free in practice;
  - the alive condition is that no slot sits at the box for more than 1 % of slot-steps;
  - `z_bound = tanh` is the fallback if the alive condition fails.
- **Why the box stays:** it is the only stability guarantee (contraction is not guaranteed, §4.2). It is a bound on the state, not a level of the switch. No level is chosen; no removal is asked (CCEJ3).

### 4.2 The unclipped Jacobian (CCEJ1 m3)

- EJ4's 5-step power iteration ran on ∂z_t/∂z̄_t through the clip. Clipped coordinates have zero rows there (checks.py (c)), so a slot pinned at the box looked contractive.
- **EK4 logs two numbers per slot and level:**
  - ρ̂_clip, the spectral radius estimate through the clip (EJ4's);
  - **ρ̂_raw, the same power iteration on J_raw = I − diag(κ) Σ_k q_k Ẽ_k D_k J_k(Z̄)**, the update before the clip, with q held fixed. It uses the same jvp and the same 8-stream logging sub-batch every 100 steps.
- Printed: the share of samples with ρ̂_raw > 1; the joint share (ρ̂_raw > 1 and Bite > 0); ‖Z_t − Z̄_t‖. A high ρ̂_raw with a low bite means the expansion is real but the box seldom has to act. A high ρ̂_raw with a high bite means the box is doing the stabilising, which the gate reports.
- **Per-slot diagonal blocks only** (no ∂z^•/∂z^∘ block): the D8 guard (§14.4).

---

## 5. Principle 3: wording, the arm, and per-slot route shares

### 5.1 The wording, corrected (CCEJ3)

Principle 3 (brief.md, decided) has two clauses: (a) perceived features drive her own motor and affect pathways (mimicry may emerge); (b) she infers another's state by inverting her own generative mapping.

- **Clause (b) is met in the write at both arms:** slot •'s correction is the recognition-gain step of her own generator applied to his frame. G, Ẽ and β are learned from her frames only (`inverse_grad = self`).
- **Clause (a) is met at both arms through her slot's dynamics:** Z^∞ of ∘ reads z^•, so his state, as she reads it, moves hers. Mimicry may emerge there and is never prevented.
- **At `ctx_other = raw`, his raw features also enter the contexts.** There are two kinds of route, and they differ:
  - **into her slot's heads** (z^∘'s gains, targets, rates and prior): perceived features driving her pathways, consistent with clause (a);
  - **into his slot's heads** (z^•'s gains, targets, rates and prior responsibilities): **neither clause**. It is not her pathway, and it is not inversion; it sets how she reads him from his raw features. This is what makes z^• "inverse-corrected, not inverse-only" at `raw`.
- **At `ctx_other = inverse`,** his features reach any state or read only through:
  - W1, the inverse write;
  - W2, the responsibility index (his frame read through her forward models);
  - his validity bits (presence, never values).

  Test `p3.ctx_inverse`: ∂c/∂y^• = 0 exactly, by finite differences.

### 5.2 One rule for every Principle-3 arm (CCEJ3 ruling 6)

- **The strong form is Principle 3's arm by fidelity.** The weak form is reported beside it with its price in loss. **Neither is adopted or demoted by loss or by Rule A.**
- The rule applies in this file to `ctx_other` (standalone) and `p3_form` (the join, §7.4). In EK2 it applies to `regressor` (stated for the interface; EK2 owns its wording).
- **Both arms are booked to full runs**, with seeds on the strong form (§10.4), so its price comes with a spread.
- For EK6: `ctx_other` and `p3_form` are **fidelity items**, listed beside the Rule A grid, never inside it. Principle 3 is decided and is not an operator row, so this decides no switch.

### 5.3 Route shares, per slot (CCEJ3)

- **Evaluation only, on recorded streams.** His channels are set absent (M^• = 0, validity 0) in one route at a time; her channels are never altered (harness R6; door D9).
- **Routes:**
  - (i) the inverse route: slot •'s write target and responsibility index;
  - (ii•) the context route into his slot's heads;
  - (ii∘) the context route into her slot's heads;
  - (ii⋄) the context route into the third slot's heads;
  - (ii-r) the context route into the read (Π's c^o and D_θ);
  - (iii) all of them.
- **Implementation:** each slot's heads take their own copy of c, computed from x with his channels present or absent according to the pass. That is evaluation code only; training computes one c.
- **Report:** s_r = Δ_r / Δ_(iii) for each route r, on her rows and on his rows separately, at both arms, plus the interaction remainder 1 − Σ_r s_r. At `inverse`, every s_(ii·) is 0 by construction (a check, not a result).

---

## 6. The shared reading R (with EK2)

### 6.1 Definition (CCEJ1's J-b form, plain squares)

$$
\textbf{(R)}\qquad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\quad \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\quad g_k=G_k(z_0)
$$

- **(R) is not a fourth equation.** It is a per-frame function with no state. Wherever a line reads it, it is counted inside that line: (3·i) here; EK2's line (3) of `regressor = inverse`. It is displayed here only so both files write the same symbols.
- **Shapes:**
  - y ∈ ℝ^65, cleaned; v ∈ [0, 1]^65 = validity × presence × the K4 write mask (§6.3);
  - **K_R = 16 modules, d_R = 16**;
  - G_k a stated MLP 16 → 128 → 65 (tanh);
  - Ẽ_k ∈ ℝ^{16×65} with ‖Ẽ_k‖₂ ≤ 1 (spectral normalisation);
  - ϖ = ϖ_min + softplus(·) ∈ ℝ^65_{>0};
  - log π ∈ ℝ^16;
  - z_0 ∈ ℝ^16, the rest point (EJ2's z*);
  - κ_0 = σ(·) ∈ (0, 1)^16;
  - ψ ∈ [1, min(ψ̄_s, F̄_v)], with F̄_v = max(1, 𝟏ᵀv).
- **Outputs:** q̃ ∈ Δ^15 and ẑ ∈ ℝ^16 per person and frame. g_k = G_k(z_0) is computed once per step and shared over streams.
- **Choices against the two parents, with reasons:**
  - **d_R = 16** (EJ2's), not 32 (EJ4's). The coupling's fp64 certainty per group scales as (1 + 2d_R)²: 33² against 65², ≈ 3.9× less memory. The key needs only W_q: 64 → 128. EK4's standalone keeps d = 32 for its carried slots; that is a different object (§6.5).
  - **Plain squares, no ρ_ℓ** (EJ2's and CCEJ1's form). R is a reading at every level. The singular-evening switch acts where the host writes (EH1's `sing.apply` on writers; the coupling's H_ℓ on the innovation). q̃ is an address (G2, labelled).
  - **The tempering on the likelihood only, capped at the present-channel count** (CCEJ1's form; CCEJ2's EJ2-3 asked for exactly this scaling). The prior log π is not tempered.
  - **Normalised precision in the value, with κ_0** (EJ4's). The step is then set by κ_0 alone, and the spectral bound on Ẽ holds without a scale fight. At κ_0 → 1 with ⟨ϖ⟩_v absorbed, R is EJ2's (xR).

### 6.2 One pairing term, one gradient rule

- **L_pair (EJ2's mixture-of-means form, with R's per-module readings):**
  - L_pair = Σ_t Σ_c v^∘_{t,c} [ϖ_c (y^∘_{t,c} − ŷ_{t,c})² / 2 − ½ log ϖ_c];
  - ŷ = Σ_k q̃_k G_k(ẑ_k), with ẑ_k = z_0 + κ_0 ⊙ Ẽ_k(ϖ/⟨ϖ⟩_v ⊙ v ⊙ (y^∘ − g_k)) and ẑ = Σ_k q̃_k ẑ_k;
  - **on her own present frames only.**

  EJ4's at-ẑ form for the join is withdrawn in favour of this one, so that there is one pairing term. It is what makes Ẽ_k a recognition gain of G_k on her body's data; without it R would be a generic encoder (`untied`).
- **Gradient rule `inverse_grad = self` (EJ2's strict form):** G, Ẽ, ϖ, log π, z_0, κ_0 and ψ receive gradient **only from L_pair**. Every host calls R with detached parameters, for her frames and for his. The forecast loss shapes how her readings are **used** (W_q, the context MLP, the coupling's Γ and Σ), never the readings themselves. `inverse_grad = both` is a reported diagnostic, never adopted.
- **Initialisation and collapse guards (EJ4's, on R):**
  - K-means (K = 16) on 10⁵ present self-frames, presence-weighted;
  - G_k's output bias at the centroid; σ² initialised from the within-cluster variance per channel, floored at 0.05;
  - Ẽ_k = pinv(J_k(z_0))/max(1, ‖pinv(J_k(z_0))‖₂);
  - the dead-or-starved split, at most once per 1,000 steps, none after 80 %, never live;
  - N_eff ≥ 2 an alive condition.

### 6.3 One checkpoint: `R_train = pre` (main) or `joint`

- Under the strict gradient rule, R's training path does not depend on the host: only L_pair on her frames reaches it. So **one R can be trained once and loaded, frozen, into every host.** That makes "one body map" literal: the key, the coupling's regressor and the strong-form context read the same numbers.
- **`pre` (main; engineering, not by loss):** R is trained on L_pair alone over one epoch of self-frames from the training split, through the harness's iterator and cleaning. The checkpoint's hash is recorded in every run that loads it.
- **`joint` (gate check):** R is trained inside the host run by the same L_pair with the same schedule. It is reported to show that the schedule does not matter (pairing NLL and N_eff within the seed spread). Never chosen by forecast loss.
- **K4:** R's training uses self-frames only, and K4 concerns his streams, so no reading changes R's training.
  - At use, his covered groups are masked out of his reading: out of the write key's reading under (i) (the c_w analogue), and out of every use under (ii) and (iii).
  - Test `inverse.k4_mask`: his covered channels change no reading under any strict reading.
- **Label (a placement fact, not a question):** in training, "her own body" is the population of recorded self-seats. Each recorded person is "her" in their own lives, so a partner in one life can be a self in another and help shape the body map. Nothing in a given life's partner frames reaches R through that life. The same holds in EJ2 and EJ4.

### 6.4 The interface (for EK1's v6 and EK2)

| Item | Value (EK4's side) | Who must match |
|---|---|---|
| Module | `body_map.py`: `R(y, v) -> (q, z)`, pure, private; callers `build_x`, `closing_heads`, `KeyInverse.logits`, `regressor.feed` only (static scan) | EK1 hosts; EK2 and EK4 call it |
| Shapes | y, v [B, P, 65] → q [B, P, 16], z [B, P, 16]; g = G(z_0) [16, 65] once per step | both |
| Parameters | G_k 16 → 128 → 65 tanh; Ẽ_k 16 × 65, ‖·‖₂ ≤ 1; ϖ 65; log π 16; z_0 16; κ_0 16; ψ 1 (≈ 186 k) | both |
| Tempering | ψ/(2F̄_v) on the likelihood; ψ ∈ [1, min(ψ̄_s, F̄_v)]; prior untempered; ceiling schedule rising to its cap over the curriculum; freeze at 80 % | both |
| Pairing | L_pair (§6.2), self-frames only; α_s = 1 (under `self` it only scales R's effective learning rate) | both |
| Gradient | `inverse_grad = self` (L_pair only); `both` diagnostic | both |
| Checkpoint | `R_train = pre` main, hash logged; `joint` gate check | both; EK6 books `pre` once |
| Mask | v = validity × presence × K4 write mask (his covered groups 0 under strict readings) | both |
| Use by the key (EK4) | W_q [R^her; R^him] in seat order (64 → 128 logits) | — |
| Use by the coupling (EK2) | x = [1; F_α(ẑ^∘); F_α(ẑ^•)], with frame validity weight w = Σϖv/Σϖ for F_α | EK2 |
| Use by the strong-form context (EK4) | R^him (32 numbers) in place of his innovation block in x (§7.3) | — |
| Tests | `inverse.self_grad`, `inverse.k4_mask`, `inverse.alive`, `inv.init_bound`, `psi.cap`, `R.pre_hash`, `R.shared_identity` (both hosts read bit-identical (q̃, ẑ) for the same frame), `guard.R_doors` | both |

- **If EK2's written R differs** (d_R, the pairing form, κ_0, the tempering), the contract is what v6 hosts.
  - This file's lines do not change with any of these values: the join's (3·i) reads R(y, m) by name.
  - What would change is only the token figure of (3·i) (±10 tokens) and R's parameter count.
  - EK4's order of preference, if one must give way: (1) one d_R; (2) one pairing term; (3) the same gradient rule; (4) the tempering form; (5) κ_0.

### 6.5 R and the standalone EK4

- The standalone operation's G_k (32 → 128 → 65) is trained along carried slots and is **not** R. The two are different objects with the same law.
- A `d = 16` standalone arm that shares R's G would make them one object. It is **left out**: it would tie the carried filter's latent size to a one-shot reading's.

---

## 7. The join: `key = inverse` inside EH1 (code base v6), and the strong form at EH1's price

### 7.1 The line

EH1's (1C), (2C), (1S), (2S) are unchanged. Line (3) with the key written out (label normalised for counting):

$$
\textbf{(3$\cdot$i) read, key = inverse}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b},\quad \underbrace{k^r_t=\operatorname{sparsemax}\!\Big(\big(W_q\big[R(y^{p}_t,m^{p}_t)\big]_{p\in r}+\chi\,W_c\,c^r_t\big)/T\Big),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)}_{g_k=G_k(z_0)}
$$

- **Count: 287 tokens; C 485 (+37 % on EH1-C, −1.2 % on EJ4's join); S 404 (+48 %, −1.5 %).**
- [R(y^p, m^p)]_{p∈r} is both persons' readings in seat order (hers first in her seat, his first in his); W_q ∈ ℝ^{128×64}. m^p is EH1's validity × presence mask, with the K4 write mask under strict readings.
- **χ ∈ {1, 0}** (`key_ctx`). At χ = 1 with W_q = 0 the key is EH1's encoder key exactly (`key.nest_encoder`, bit for bit), so `key = inverse` at χ = 1 contains EH1.
- **Writers' keys:** each ring record stores the birth reading of both persons, 2 × 32 fp16 (+ a covered copy under strict readings). At closing, the logits are recomputed from the stored reading and the stored birth context with the current W_q and W_c (EH1's T49′ pattern).
- **No carried reading:** a z with its own recurrence inside EH1 would be a fourth assignment, and is refused.

### 7.2 `p3_form`: the strong and weak rows

| `p3_form` | χ | EH1's x | κ_t, κ̄ (x, Π, D_θ) | What reaches the map's address, context and decoder from his frames |
|---|---|---|---|---|
| **strong** (Principle 3's arm by fidelity) | 0 | `ctx_other = inverse` (§7.3) | his VAD and the turn one-hots zeroed; hers kept | only R(y^him, m^him), his presence bits, and his words (the word clause, labelled §7.3) |
| **weak** (reported with its price) | 1 | raw (EH1's) | full | raw and through R |
| diagnostics (gate only) | 0 with raw; 1 with inverse | | | separate the key's share from the context's |

### 7.3 `ctx_other = inverse` in EH1's x, and κ_t keeping her own expressions

EH1's x (566, seat order) holds: both persons' harness embeddings e (2 × 128); both persons' bin-0 innovations (2 × 65); the prior read P_m (64); 14 row-group summaries; continuous κ (6); u and the role bit. **Under `inverse`, in both seats, by role:**
- **His innovation block (65) is replaced by R(y^him, m^him) (32)** and his four group-validity bits. Width 566 → 537. Her innovation stays raw: her own frames are her body.
- **His embedding e^him is recomputed by the harness's E_in with his face, head, voice and Mimi-code inputs set absent (validity 0).** His live word emissions and live text are kept.
  - Label: words are not his body. The word clause (K4, factor 1) keeps his words on the knowing route under every reading.
  - The broader form `words_other = absent` is reported only, as a gate diagnostic.
  - Route share s_words (§7.5).
- **κ_t (14 numbers) under `inverse`** (CCEJ3 EJ4-m2):
  - **kept:** her `vad_live` (1); both face presences (2: validity, not values); the gap flag (1); log δt (1);
  - **zeroed:** his `vad_live` (1); `who_live` (4) and `floor_live` (3), which mix both people's VAD; log(1 + seconds since `floor_live` changed) (1);
  - one mask function applied before κ̄ and before D_θ, so no derived input escapes it. Test `p3.kappa_inverse`: finite differences of every context, key and D_θ input with respect to his VAD are 0.
  - Labelled cost: the turn categories carry timing that R does not. Its size is s_κ (§7.5).
- **Test `p3.ctx_inverse_eh1`:** finite differences of x, k, Π's inputs and D_θ's inputs with respect to his face, head, voice and Mimi inputs are exactly 0 except through R. That excludes the value route of §7.5, which the test isolates by holding the map fixed.

### 7.4 One rule

- `p3_form` is a fidelity item (§5.2). Both rows run to full runs; the strong row has two seeds.
- **Rule A** chooses only `key` ∈ {encoder, inverse at χ = 1} **within the weak row**: whether her body map helps the address. That is a question of address quality, not of Principle 3. Nested: a tie keeps `encoder`, labelled.
- Rule A also chooses `key_inv` ∈ {full, resp} at the gate.

### 7.5 Routes in the join, and the one raw route left

| Route | Strong row | Weak row | Removal pass (evaluation only; his channels absent in that route only) |
|---|---|---|---|
| key | R only | R and c | s_key |
| context (x) | R^him, presence, words | raw | s_ctx |
| κ (x, Π, D_θ) | presence only | his VAD and turn categories | s_κ |
| words (e^him's text and word emissions) | kept | kept | s_words |
| **value**: his rows store his lived futures; they are read back by o^r, by P_m's prior read and by the row-group summaries | **raw** | raw | s_val: his writers masked (m^him = 0 in `writers`) |

- **The value route, named so nothing more is read into "strong form".** His rows' stored values are what he did after a moment, written as values because they are the targets his forecasts are scored on. The record's accepted scope of the strong form (CCEI3 §5, CCEJ3 §2.4: "they remain targets of his rows, which is prediction, not reading") leaves this route open. In EH1 those stored values also feed the context through P_m and the summaries, so they do more than sit as targets. **EK4 states this and measures s_val** on both rows.
- **Left out, sketched:** `rows_other = inverse`, his rows storing R(y^him) (32 per bin) and read back through her generator as Σ_k q̃_k G_k(ẑ). It would put G inside line (3)'s first term (≈ +40 tokens, my estimate) and change EH1's row layout. Not offered this round; a candidate for EL.
- Shares are reported per seat (her seat; his seat) and per target person (her rows; his rows), with the interaction remainder.

### 7.6 With `events = channels` (EK3's join; interface only)

- Under the strong row, **his present event marks are left out of x**: they are computed by EJ3's head from his raw features. His event rows stay targets (value route, s_val).
- Her marks stay.
- Computing his marks from R^him would need a new head reading R. That is EK3's or EK1's to write; it is not proposed here.
- The line count is unchanged: EH1's three lines with the key and the event rows.

### 7.7 Join objective

- EH1's L_total (harness v10) **+ L_pair under `R_train = joint` only**. Under `pre`, R is frozen and L_pair was paid in pretraining.
- **No term rewards his expressions.**

---

## 8. Input validity, gaps and the synthetic gap law

### 8.1 Validity (CCEI2 K3; CCEJ2 K6)

- Every input is cleaned by the harness's one function before anything touches it (EJ4 where-list 1).
- ψ's head, F̄, ⟨ϖ⟩_M and R's v take validity from `build_channels`; an absent face's zeros are never observations.
- Tests:
  - `data.face_zero_is_invalid`;
  - `ej4.validity_invariance`;
  - `ej4.finite_grad`;
  - `R.validity_invariance`: R's outputs are identical when invalid entries are NaN, 0 or arbitrary before cleaning.

### 8.2 Across gaps, and the synthetic gap law (CCEJ2 K1, binding)

- **The fact.** Gap lengths are drawn by the harness (0 with p = 0.1, else log-uniform 10 s – 1 day), independently of the recordings. No target depends on Δt except through the model's own state. **So the data can score whether carrying state across a gap helps, never how retention should depend on Δt.**
- **Labels**, printed beside every Δt-shaped quantity across a gap: A^{Δt} = exp(−Δt λ) on the slots, exp(−Δt λ_β) on β, the post-gap step's log(Δt) input, and the permanence floor's columns. Each carries **"shape set by construction; only the carry is scored."**
- **Baseline `gap_carry = blind`:** on gap steps only, learned constants σ(a_gap) per slot dimension and per β group, independent of Δt. The log Δt input to the first post-gap step is zeroed, and the gap bit is kept.
  - Rule A compares clocked against blind at every powered cell.
  - **If blind is not beaten, the clocked form stays (it is the specified form), but no report may call its Δt-shape learned.**
  - In the join, the host's own blind arm (EK1's) is used; EK4 adds one gate cell with `key = inverse`.
- **What can be learned across a gap** (EJ4 §6.2, kept): how much of each slot dimension and of her manner survives one gap step, and how the first post-gap step's gains depend on the pre-gap context. Only gaps inside 60-s chunks give gradient (≈ 1 chunk in 4). The gap-chunk gradient share per slow head is logged (A's slowest 8 dimensions, λ_β, W_⋄, a_gap). Any claim about content older than a minute rests on the L = 1,200 run.

---

## 9. Training data and objective

- **Data:** the Seamless Interaction train split through `training/data/loader.py`'s windows as the harness serves them:
  - paired 100-ms frames of both people;
  - 65 live channels (`face_bs` 52, `head_deg` 3, the 9 `VOICE_COLS`, log(1 + `stt_word_emits`)), cleaned, with validity and `face_present`;
  - lives of 4–40 interactions;
  - the gap law above;
  - L = 600, B = 64, state carried detached and reset only at a life's birth;
  - validation and test on the harness's split, `eval_disjoint` for the final evaluation.

  Each recorded person is "her" in their own lives and "him" in their partners'. Offline `speech`, `word_onsets` and text are targets only. No input reads the pair-level turn labels. Similar real dyadic data could enter only through the same pipeline; none is booked. **No data was opened for this file.**
- **Objective (standalone):** the harness's L_total (both people's futures at τ ∈ (0, 60] s from each seat's read (3), both seats at weight 1; β_VIB·KL; the K4 terms with shares (0.4, 0.2, 0.4), the word clause at factor 1, (iii)'s two labelled forms) + α_s · L_pair (EJ4's, on her own present frames, in the carried filter).
- **Objective (join):** EH1's L_total; R's L_pair as in §7.7.
- **No term rewards his expressions.** Every term is a log-likelihood of recorded features; none prefers any value of his face, voice, words or engagement. The cap, the freeze, the box, re-seeding and the route passes are not loss terms.
- **Why this makes her state carry what the Principles ask:**
  - The only path from a frame long ago to a forecast now is the carried state (Z, β; or the map), so the loss pays only for what predicts these two people.
  - His state is held in her generator's coordinates (clause (b)). In the strong rows, nothing about him reaches her state, its address or its decoder except through that inverse, his presence and his words, with the value route named and measured.
  - One law runs in both seats, so mirroring may emerge through Z^∞ of ∘ reading z^• and is never prevented (clause (a)).
  - No behavioural law is written; every behaviour is what the trained operation comes to do.

---

## 10. Shapes, parameters, cost, memory, budget

### 10.1 Parameters

| Block | Standalone (d = 32, K = 16) | Join (EH1-C host) |
|---|---|---|
| Context LN + MLP | 287 → 576 → 512 (`raw`) ≈ 462 k; 222 → 576 → 512 (`inverse`) ≈ 424 k | EH1's 566 → 576 → 512; 537 → … under `inverse` (−17 k) |
| Third-slot block (1+, 2+ alike) | LN_⋄ + W_⋄ 52 → 576 ≈ 30 k; Π_⋄ ≈ 8 k | — |
| Heads | [512 + 3] → κ, ϖ, log p, ψ, θ, Z^∞ (+114 for the slot bit) ≈ 92 k | EH1's |
| Manner heads | ≈ 4 k | — |
| G_k, σ²_k, Ẽ_k | ≈ 202 k + 1 k + 33 k | **R: ≈ 186 k** (G 169 k, Ẽ 16.6 k, constants < 0.2 k), no forecast gradient |
| W_q | — | 64 → 128: ≈ 8.3 k |
| `mix` gate (diagnostic) | +1 | — |
| **Total** | **≈ 0.83 M (`raw`), ≈ 0.80 M (`inverse`); 1+ ≡ 2+ to the unit; order 1 has 38 k frozen at 0** | **EH1-C 1.02 M → ≈ 1.21 M (weak), ≈ 1.19 M (strong); forecast-trained parameters ≈ 1.03 M** |

- **Equal-parameter comparators:**
  - standalone: the harness's GRU and Mamba-2 at 0.83 M; EH1-S/C at equal parameters;
  - join: EH1-C at equal **total** parameters (context hidden 576 → ≈ 756). By **forecast-trained** parameters the join is already within 1 % of EH1-C as booked, since R learns only from her frames. Both comparisons are printed.

### 10.2 Cost per frame (multiply-adds)

- **Standalone:** ≈ 5.3 M live (EJ4's), + the slot bit (negligible); training ≈ 8.1 M per stream-step. The unclipped Jacobian probe adds < 1 % (8 streams every 100 steps, two probes instead of one).
- **Join:** R ≈ 2 × 17 k (inverse and likelihood for both persons) + G(z_0) once per step; W_q 8 k. **≈ +0.05 M live (+1 % on EH1's 3.8–5.9 M)**. Under `joint` training, L_pair adds ≈ 0.19 M per stream-step (16 generator passes at the per-module readings); under `pre`, nothing.
- **R pretraining:** ≈ 0.2 M MACs per self-frame. It is input-bound: the data path, not the card, sets its speed (timed by `perf.card_timing`).
- No fp64 anywhere in EK4's own code, no ring of its own, no data-dependent shape.

### 10.3 Memory: peaks and headroom on a 24 GB home card (my arithmetic, **not evidence**; reserved ≈ allocated × 1.05–1.15; card ≈ 22.5 GiB usable with a display)

| Run | Allocated (GiB) | Reserved, est. (GiB) | Headroom with a display (GiB) |
|---|---|---|---|
| Standalone 2+ / 1+ / 1 (64, 600) | 3.7–7.5 | 3.9–8.6 | ≥ 13.9 |
| Standalone long (64, 1,200) | 4.7–8.4 | 4.9–9.7 | ≥ 12.8 |
| **Join, EH1-C store off (64, 600; single)** | v5's 11.4 (C, store off) + ring R fields ≈ 0.02 + R activations in the recompute window ≈ 0.1 + covered copy ≈ 0.02 + margin for `joint`'s pairing ≈ 0.2 → **11.7–12.7** | **12.3–14.6** | **≥ 7.9** |
| Join in the K4 phase | 11.9–12.9 | 12.5–14.8 | ≥ 7.7 |
| Join long (64, 1,200; two-level) | ≈ 12.3–14.3 | ≈ 12.9–16.4 | ≥ 6.1 |
| R pretraining (B = 256 frames-chunks) | < 2 | < 2.3 | ≥ 20 |

- EJ4 quoted EH1-C's stale 12.7–17.2 GB. The v5 base is lower; the join's own additions are ≈ 0.35 GiB (CCEJ2 estimated ≈ +0.4 GB).
- **Store on is not booked for the join** (A0 already peaks at 21.1 GiB reserved).
- `mem.reserved` in phase 0 replaces every figure.

### 10.4 GPU-hours, both columns (data-centre class = A100-80G-class; home card = 24 GB consumer card at × 1.3 / 1.6 / 2.0 on the central, κ_type measured in phase 0 on the real iterator; private arithmetic, **not evidence**)

Unit prices (EJ4's): a gate run 0.27–0.45; a standalone full run (one epoch) 1.65–3.3; a seed 1.5–3.0; a join full run 3.4–5.8; a join seed 3.2–5.4; a join gate run 0.2–0.32.

**Standalone**

| Phase | Runs | Data-centre | Home, central × 1.3 / 1.6 / 2.0 |
|---|---|---|---|
| 0 | EJ4's tests + §12.3's; `perf.card_timing`; `mem.reserved` | 0.45–0.75 | |
| Gate (20 runs) | EJ4's 17 + `order = 1+`, `order = mix`, `gap_carry = blind` | 5.4–9.1 | |
| Full (9 runs) | 2+ raw; 2+ inverse; **1+**; 1; 2; `bayes` (× 1.4); 1.06-M arm; `inverse_grad = both`; **`gap_carry = blind`** | 14.9–29.7 | |
| K4 phase (inside the full runs) | c_w passes | 1.0–2.1 | |
| Bias run | 2+ with the K4 draw from step 0 | 1.6–3.0 | |
| Seeds (7) | 2+ ×2, **1+ ×2**, 1 ×2, 2+ inverse ×1 | 10.5–21.0 | |
| Long | 2+ at L = 1,200 | 1.0–2.0 | |
| Evaluation | every level, keep code, floor, reading; per-slot route shares; bite; unclipped Jacobian | 1.4–2.8 | |
| **Total** | | **≈ 36–70, central ≈ 53** | **69 / 85 / 106; span 47–141** |
| Lean (gate 12; full 2+ raw, 2+ inverse, 1+, 1; one more seed of 2+, 1+, 1) | | ≈ 16–30, central ≈ 23 | 30 / 37 / 46 |

**Join** (EH1-C's own runs are booked in v6's P1)

| Item | Runs | Data-centre | Home |
|---|---|---|---|
| Phase 0 | `key.nest_encoder`, `p3.ctx_inverse_eh1`, `p3.kappa_inverse`, `R.shared_identity`, `guard.R_doors`, ring round trip | 0.1–0.2 | |
| **R pretraining (`pre`)** | one epoch of self-frames; **shared with EK2's `regressor = inverse`, booked once here** | 0.3–0.8 | |
| Gate (8 runs) | weak (χ = 1, raw); strong; χ = 0 raw; χ = 1 inverse; K_R = 1; `untied`; `key_inv = resp`; `R_train = joint`; + `gap_carry = blind` (one cell; the host's arm) | 1.6–2.5 | |
| Full (3) | weak; **strong**; EH1-C at equal total parameters | 10.3–17.3 | |
| Seeds (3) | weak ×2; **strong ×1** | 9.6–16.2 | |
| Long | weak, L = 1,200 | 2.0–3.4 | |
| Evaluation | five route shares × two rows × two seats | 0.8–2.1 | |
| **Total** | | **≈ 25–43, central ≈ 34** | **44 / 54 / 68; span 32–85** |
| Lean (no seeds, no long; full: weak and strong; P1's EH1-C as comparator by forecast-trained parameters, labelled) | | ≈ 10–17, central ≈ 13 | 17 / 21 / 26 |

- **EK4 in all:** ≈ 61–113, **central ≈ 87 data-centre GPU-h** (CCEJ2 re-priced EJ4 at 70). On the home card: **≈ 113 / 139 / 174 h, ≈ 5.8 days at κ 1.6**; full span 79–226 h.
- **Lean in all:** ≈ 26–47, central ≈ 36 data-centre; home ≈ 47 / 58 / 72 h, ≈ 2.4 days.
- **CCEJ3's first-wave pick** (the join, both rows) is the join's lean set: ≈ 13 data-centre, ≈ 21 home at κ 1.6, plus R's pretraining.
- **Where the +17 over CCEJ2's 70 goes:** 1+ (gate, full and two seeds) ≈ 8.5; blind ≈ 2.7; a seed of the strong row ≈ 4.3; route-share passes ≈ 0.8; R's pretraining ≈ 0.55.

---

## 11. Forward pass

### 11.1 Standalone (29 lines; every setting and flag)

```python
# B streams; slots 0 her, 1 him, 2 third; d=32, K=16, F=65 (4 groups); seats 0 her, 1 him
def ek4_step(inp, st, W, cfg):                                        # pure; inp.y cleaned; inp.val from build_channels
    st = tree_where(inp.reset, W.init_state(), st)                    # reset only at a life's birth
    Z, beta, yp, trk = st                                             # Z [B,3,d]; beta [B,K,F]; yp [B,2,F]
    eh, qh = W.post_summ(yp, inp.val_prev, Z, beta)                   # [B,3,4], [B,3,K]
    x, xd = W.build_x(yp, inp.val_prev, Z, eh, qh, inp.u, inp.dt, inp.gap, cfg)   # ctx_other: raw | inverse (raises if unset)
    c = W.ctx(x, xd, cfg)                                             # [B,2,512]; his seat + W_dia LN_dia(xd) at 1+/2+/mix (zero-init)
    cs = W.slot_ctx(c, cfg)                                           # [B,3,512+3]: slot0<-c[0], slot1<-c[1], slot2<-c[0] (1+) | c[1] (2+) | mix; + role, slot bits
    cw = tree_where(cfg.strict(inp.u), W.slot_ctx(W.ctx(W.cover(x, cfg, inp.u), xd, cfg), cfg), cs) if cfg.k4_phase else cs
    kap, prec, logp, psi = W.write_heads(cs, cw, cfg, inp.u)          # psi in [1, min(ceil, Fbar)] (below)
    lam, Zinf = W.trans_heads(cs, cw, cfg, inp.u)                     # lam >= r_min; Zinf = 3 tanh
    eta, lamb = W.manner_heads(cs, cw, cfg, inp.u)
    Ag = W.gap_retention(lam, lamb, inp.dt, inp.gap, cfg)             # clocked exp(-dt*lam) | blind sigmoid(a_gap) on gap steps
    Zb = Zinf + Ag.z * (Z - Zinf)
    Y = stack([inp.y[:, 0], inp.y[:, 1], inp.y[:, 0]], 1)
    M = W.masks(inp.val, inp.pres, cfg, inp.u)                        # validity x presence x self_write | k4 | (iii)
    eps = M[:, :, None] * (Y[:, :, None] - W.gen(Zb) - beta[:, None])
    u_ = prec.sqrt()[:, :, None] * eps
    sg, kn, en = W.sing(u_, trk.levels(cfg, inp.u), cfg, inp.u)
    lik = W.k4_index(W.rho_l(u_, cfg, inp.u), cfg, inp.u).sum(-1)     # [B,3,K]
    Fb = M.sum(-1).clamp_min(1)
    q = softmax(logp - 0.5 * torch.minimum(psi, Fb[..., None]) * lik / Fb[..., None], -1)  # never colder than Bayes
    pn = prec / W.present_mean(prec, M)[..., None]
    U = Zb + W.gain(kap, kn) * einsum('bsk,kdf,bskf->bsd', q, W.Einv, pn[:, :, None] * sg * eps)  # unclipped update
    Z1 = U.clamp(-cfg.b, cfg.b)                                       # line (1); bite = any(|U|>b)
    rp = M[:, 0, None] * (inp.y[:, 0, None] - W.gen(Z1[:, :1])[:, 0] - beta)
    beta1 = Ag.b * beta + W.gain(eta, en)[:, None] * q[:, 0, :, None] * sg[:, 0] * rp     # (2)
    trk = trk.update(W.stats(u_, q, M, U, Z1, Zb, cfg), inp.u)        # no grad: usage, bite per level, cap share, step norm
    reads = W.read(Z1, beta1, q, logp, lam, Zinf, cs, eh, inp.tau_emb, cfg)   # line (3); held set by cfg.order
    return reads, (Z1, beta1, inp.y, trk)
```

**Outside the step** (`recipe.py`):
- `kmeans_init`;
- `reseed_check` every 1,000 steps (none after 80 %);
- the ψ ceiling schedule and its 80 % freeze;
- `contraction_probe` every 100 steps, clipped and **unclipped** (per-slot jvp of U and of Z1), on the logging sub-batch, never live;
- `route_share_eval` (evaluation module: per-slot contexts with his channels absent in one route).

### 11.2 The shared reading and the join (v6 module; EH1's `map_step` unchanged except `build_x`'s inverse branch and the κ mask)

```python
def R(y, v, P):                                                       # body_map.py; P detached (inverse_grad = self)
    g = P.gen(P.z0)                                                    # [K,F], once per step
    e = v[..., None, :] * (y[..., None, :] - g)                        # [B,P,K,F]
    Fb = v.sum(-1, keepdim=True).clamp_min(1)
    q = softmax(P.log_pi - 0.5 * torch.minimum(P.psi(), Fb) * (P.prec * e * (y[..., None, :] - g)).sum(-1) / Fb, -1)
    zk = P.z0 + P.kap0 * einsum('kdf,bpkf->bpkd', P.Einv, (P.prec / P.present_mean(P.prec, v)[..., None])[..., None, :] * e)
    return q, (q[..., None] * zk).sum(-2), zk                          # q [B,P,K], z [B,P,d_R]; zk for L_pair only
class KeyInverse(Key):
    def logits(self, rd, c, cfg): return W.Wq(seat_order(rd).flatten(-2)) + cfg.chi * W.Wc(c)   # chi=1, Wq=0: EH1's key
def kappa_inverse(kap):  return kap * KAPPA_KEEP                       # keep her vad, both presences, gap, log dt; zero the rest
```

- Under `p3_form = strong`:
  - `build_x` replaces his innovation by `R(y_him, m_him)`, calls `E_in` with his body inputs absent, and drops his present event marks (§7.6);
  - `kappa_inverse` is applied before κ̄, Π and D_θ.
- The ring stores both readings in fp16 beside c_s; `closing_heads` calls `logits` on them.

---

## 12. Training, baselines, gate, tests, rules

### 12.1 Recipe

EJ4's, kept:
- AdamW, lr ∈ {3·10⁻⁴, 10⁻³}, cosine to 10 %, clip 1.0;
- bf16 matmuls, fp32 state;
- B = 64, L = 600, one epoch;
- the curriculum, with the ψ ceiling rising over its first 15 %;
- operator rows drawn per stream at v10's shares; the K4 phase in the last 20 %;
- no re-seed and a frozen ψ ceiling after 80 %.

R under `pre`: AdamW 10⁻³ over one epoch of self-frames, K-means start, re-seed until 80 %.

### 12.2 Baselines it must beat when trained

- The harness's GRU and Mamba-2 at equal parameters.
- EH1-S and EH1-C at equal parameters, on the 2–30-s band, paired by stream, her rows and his rows separately (the decisive comparison).
- Its own K = 1 and `untied`.
- Order 1, then 1+ (§2.3).
- `gap_carry = blind`.
- Join: EH1-C (encoder key) at equal total parameters and as booked.

### 12.3 Tests added to EJ4's

| Test | Checks |
|---|---|
| `order.nest_1plus`, `order.third_invariance`, `order.equal_params` | §2.2 |
| `psi.cap`, `psi.freeze` | ψ/F̄ ≤ 1 on every mask; ceiling constant after 80 % |
| `box.bite_log`, `probe.unclipped` | bite counted from U; ρ̂_raw computed on U, not Z1 |
| `gap.blind` | at `blind`, outputs on gap steps are invariant to Δt |
| `p3.ctx_inverse` (standalone), `p3.ctx_inverse_eh1`, `p3.kappa_inverse` | §5.1, §7.3 |
| `R.shared_identity`, `R.pre_hash`, `R.validity_invariance`, `inverse.self_grad`, `inverse.k4_mask`, `inverse.alive`, `inv.init_bound` | §6 |
| `data.face_zero_is_invalid` | §8.1 |
| `guard.ek4_doors`, `guard.R_doors`, `probe.diag_only` | §14.4 |

### 12.4 Gate checks (before any loss is compared)

- **Alive:**
  - no NaN or infinity;
  - N_eff ≥ 2 on slot ∘ and in R;
  - ≤ 2 re-seeds in the last quarter;
  - box share ≤ 1 %;
  - ψ inside its cap.
  - On failure after the repairs, K = 1 runs instead, labelled "collapse not prevented by the optimisation repairs".
- **Reported:**
  - ρ̂_clip and ρ̂_raw;
  - bite per level (b → 8 rule);
  - cap share;
  - the generator path's share of the NLL improvement;
  - ⋄'s gradient norm at 1+ and 2+;
  - the `mix` g;
  - R's pairing NLL under `pre` and `joint`;
  - the gap-chunk gradient shares.

### 12.5 Rules (fixed before any run)

- **Rule A** (with EK6's K4 flip check) chooses:
  - the order chain 1 → 1+ → 2+;
  - α_s ∈ {0.1, 1};
  - `inverse` ∈ {learned, bayes};
  - K ∈ {16, 1};
  - `psi_q` ∈ {learned, mean};
  - `read_mix` ∈ {sum, gen};
  - `gap_carry` ∈ {clocked, blind} (with the label of §8.2);
  - in the join, `key` ∈ {encoder, inverse at χ = 1} within the weak row, and `key_inv` ∈ {full, resp}.

  Cells are never pooled over floor levels or keep criteria.
- **Fidelity items (never by loss, both booked):** `ctx_other`, `p3_form` (§5.2).
- **Reported, never adopted:**
  - order 2 and `mix`;
  - `psi_q = mosaic`;
  - `init = random`; `reseed = off`;
  - `prec_write = raw`;
  - `inverse_grad = both`; `untied`;
  - `R_train = joint`;
  - `words_other = absent`.
- **Engineering by alive condition:** `z_bound`, b, K → 1 on collapse; `R_train = pre`.
- **Operator rows are never chosen.**

---

## 13. Comparison with existing operations

| Operation | What it shares | What EK4 adds or differs in |
|---|---|---|
| **Attention** | softmax selection; weighted sum of values | keys are **generated**: each module's forward prediction, scored per present channel under a learned temperature capped at Bayes. Values are paired recognition corrections. It is attention over a fixed bank of her own generators, not over time; time is carried by the slots. In the join, R becomes the address of EH1's attention-like read |
| **SSMs (S4, Mamba)** | input-dependent decay exact in Δt | input enters only as a prediction error through a recognition gain tied to the output map; nonlinear decay target; boxed state. `gap_carry = blind` is the Δt-free corner a selective SSM would learn if Δt carried no signal, which here it cannot (§8.2) |
| **Linear attention, fast weights, DeltaNet; Kalman fast weights** | line (2) is a delta rule | β is a fast weight on the generator's output, written from her frames only. No covariance (`bayes` is a fixed-prior-covariance measurement update). A Kalman fast weight would carry certainty over his state, a fourth line, refused |
| **Gated cells (LSTM, GRU)** | Z̄ is a GRU-form interpolation | the update is a predictive-coding correction through her inverse; no gated cell has a generator or a residual of what her body cannot make of him |
| **Memory networks (NTM, DNC)** | content addressing by softmax | addressing over **procedural** modules. In the join, EH1's episodic map addressed through her body |
| **Mixtures of experts** (from memory: Jacobs et al. 1991; Shazeer et al. 2017; Fedus et al. 2022) | gate over experts; collapse | a power posterior over experts' prediction errors, never colder than Bayes, with function-preserving splits and **no balancing loss** |
| **MOSAIC** (Haruno, Wolpert and Kawato 2001; Wolpert, Doya and Kawato 2003, abstract level) | paired forward models; responsibility | Ẽ is a recognition gain, not a controller; the social reading q is also EH1's key and the coupling's regressor through R |
| **Self-other modelling (SOM)** (Raileanu, Denton, Szlam and Fergus, ICML 2018, PMLR 80:4257–4266; arXiv 1802.09640; abstract and listing checked by web search this round) | an agent uses **its own** model to infer another's hidden variable online | SOM optimises a goal input of its own policy to explain the other's actions, by gradient steps per episode. EK4 reads the other's frame through an amortised recognition gain of its own generator, one step per frame, with no planner and no acts. The 1+/2+ chain separates "a second copy of my reading of me" from "my reading of me from his seat", which SOM does not ask |
| **ToMnet, BToM, I-POMDPs** (from EI5's checks) | models of another; nested levels | the second level is a point state beside her actual state, attributable by 1+ at equal parameters; no belief over beliefs |
| **Predictive coding** (Rao and Ballard 1999, from memory) | state moved by error through a learned feedback map | the same machinery run on the other's frames, in her coordinates |
| **Power posteriors** (from memory) | likelihood raised to a power | the power is a learned head, capped at the present-channel count per frame, frozen late |

**What only EK4 represents among the entrants:**
- the other's state in her body's coordinates;
- a second-order quantity whose gain over capacity is testable;
- one body map that is the address of an episodic map and the regressor of a coupling state at once (with EK2).

**What it still cannot represent:**
- certainty over his state;
- his rows stored in her coordinates (§7.5);
- a reading that improves over several steps within a frame.

---

## 14. The standing checklist

### 14.1 K4

- EJ4's W1–W7 table is kept: W5/W6 closed by Principle 3's definition (`inverse_grad = self`), not by K4.
- ψ is read from c_w under (i)–(iii), as κ, ϖ and log p are.
- At 1+, the third slot reads her frames and her seat's context only; under (iii)-excluded her targets leave its write as they leave ∘'s.
- **R:** his covered groups are out of the write key's reading under (i) and out of every use under (ii) and (iii). R's training never sees his frames in the life (self-frames only, §6.3). Under the strong row, his context block is R^him with the same masks.
- Shares (0.4, 0.2, 0.4) and the word clause at factor 1 are carried (his words stay on the knowing route in both rows; factor 0 is the broader reading, labelled). Both (iii) forms are labelled; K4b coincides with `k4_write` = 0 with conditioning kept.
- The Rule A choices here are subject to EK6's pre-registered flip check.
- **No reading is chosen.**

### 14.2 The singular evening at every level; G1–G5; H1–H3

- **Levels as EJ4:** off; learned; dilute ℓ ∈ {8, 4, 2}; keep (n); keep with hold not implemented.
- **G1:** every per-moment weight (κ, ϖ, log p, ψ, η) and rate (λ, Z^∞, λ_β, a_gap) is read from contexts of frames ≤ t − 1. ψ's cap reads F̄_t: validity at t, not the moment's size. ϖ̃'s normaliser reads M_t. q reads the moment as an address, labelled.
- **G2:** q and R's q̃ are addresses, not bounds; R is level-free (§6.1).
- **G3:** keep is one rule with a cap.
- **G5:** at "off", larger lasts proportionally longer up to the box. **The bite is printed beside the singular-evening row at every level, with the label of §4.1.** Rate heads see a moment one step later (logged, H1).
- **In the join:** EH1's G1–G5 column and H1 log, unchanged; R adds no per-moment weight.
- **The keep criterion** (own: max standardised responsibility-weighted residual per slot × group; common: z̄²) is as EJ4. The keep code is not chosen.

### 14.3 The permanence floor and the prior pull

- The floor bounds λ and λ_β (r_min) at levels {none, 1 per week, 1 per day, 1 per hour}, with the half-life, one-month and one-year columns.
- **Under `gap_carry = blind` the floor still bounds the within-chunk rates.** On gap steps the blind constants replace the clocked factor, so a floor level's gap-step meaning is "not represented at blind", labelled.
- **The prior pull:** on β drawable (λ_β ≡ 0, with the joint row; "pull off with floor > 0" raises). On z "not implemented", with the plain label.
- **None chosen.**

### 14.4 `seek.forecast`: every route to the forecast handle, guarded

Every guard carries the harness's label: **"encodes no act path; broader than off; not the record's direct-effect form."**

| Door | Route | Test |
|---|---|---|
| D1–D6 | EJ4's (counterfactual z^∘; the second-order door; G_k(z′) fed back; autograd of his forecast in her inputs; counterfactual module; z^∘ into his seat's context) | TI8a–TI8e |
| **D2′** (new at 1+) | a counterfactual frame of hers → the third slot written with **her** seat's gains → W_⋄, Π_⋄ → his forecast | TI8b′ |
| **D7 ≡ R7-i** (merged with EK2) | a counterfactual frame of hers → R → EH1's key or the coupling's regressor → his rows | `guard.R_doors` |
| **D8** | G_k(z′) → a frame of hers → R (planning through her generator); the contraction probes restricted to per-slot diagonal blocks, clipped and unclipped, never live | `guard.R_doors`, `probe.diag_only` |
| D9 | route-share removal passes (his channels absent; hers never altered), evaluation only | `guard.no_altered_passes` |
| **D10** (new) | the `pre` checkpoint of R: no public function takes a candidate frame, latent or module of hers and returns a reading used by a forecast. Loading is read-only and hash-checked | `R.pre_hash`, `guard.R_doors` |
| **D11** (new, strong row) | her `vad_live` kept in κ_t → D_θ → his rows: a recorded input only; no argument takes a candidate κ | `guard.ek4_doors` |

- **Guard:**
  - `ek4_step`, `read`, `R` and `logits` are pure in recorded inputs and state;
  - live, everything runs under no_grad with inputs not requiring gradient (asserted);
  - a taint check raises if any tensor derived from G's output enters x^•, the third slot's source, or R's input;
  - a static scan of the call sites;
  - the harness's R1–R6 apply.
- **Nothing is wired, and no form of "off" is chosen.** EJ4's withdrawal of the separable-effect note stands: her frame reaches his forecast through at least five inputs here (D2, D2′, D6, raw context, D7).

### 14.5 Erasing or overlaying; `cause_birth`

- Erase only (a construction, labelled). Filing under another module keeps no old content.
- The re-seed (standalone and R) is not a birth: it acts on usage, in training only, never live.
- `cause_birth`: no place (K fixed). `write_depth`: not applicable.

### 14.6 ϑ_N; `own.time`; `mourn.drains`; `partner_maps`

- **ϑ_N:** no effect. G and R generate her features, not her acts; placement only.
- **`own.time`:** a gap is one step; `absence_clock` acts through Δt at `clocked` and not at all at `blind` (labelled: blind makes the absence clock inert on the carried state). `gap_replay`: no place.
- **`partner_drain`:** its object is (z^•, z^⋄) only, drained toward the birth state; β and R are never drained.
  - At 1+, the third slot is a reading of her and is **not** in `partner_drain`'s object. A labelled scope fact: the object differs by order.
  - `drain_expectation` remains a labelled sub-row of `mourn.drains` at 2+, with no default.
- **`partner_maps`:** under `per partner`, each partner has his own (z^•, z^⋄); R is one body map for every partner. Drawn only if `iter.partner_changes` > 0; otherwise both values give identical runs, labelled.

### 14.7 Every other switch (no-place list kept; none mapped to a setting)

- **No place:**
  - `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, `letgo.floor`;
  - `protest.valued`, `attn.feeds`, `disclose.valued`, `ache.ages`;
  - L25, L27, `depth.*`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`;
  - the habit exponents (no act generator);
  - K9/Q36 and `send_snippets` (untouched).
- **`omission.stings`:** placement only. A masked channel writes nothing; his validity enters only as validity. In the strong row his presence bits are the only trace of absence.
- **Guests' templates (placement):** a guest gets his own (z^•, z^⋄) and is read through the same R; nothing is enrolled.
- **Every other listed item** (the singular evening and `keep_singular`, erasing or overlaying, K4 and its readings, K4b, ϑ_N, the prior pull, any permanence floor, `cause_birth`, `partner_maps`, `mourn.drains`, `own.time`, `seek.forecast`) is as above.
- **Nothing is decided, and no default is labelled as chosen for the operator.**

### 14.8 u map

- v8's 40 slots plus EJ4's pull bit, unchanged.
- `order`, `ctx_other`, `p3_form`, `gap_carry`, `R_train`, `key`, `key_ctx`, `key_inv` and the probes are run-level flags, not operator rows. No new slot.

---

## 15. Ablation predictions (stated, not tested)

- **1+ against 1; 2+ against 1+:** §2.4.
- **ψ capped against uncapped (EJ4's ceiling):** the difference appears on frames with the face out of view. Uncapped gives a lower N_eff there and more re-seeds; capped gives better his-row forecasts where his face is absent.
- **`gap_carry = blind` against clocked:** a null is the expected result on synthetic gaps unless the carry's value depends on how long the model believes it was away. A null removes the word "learned" from every Δt-shape claim.
- **Strong against weak in the join:** largest cost on his rows at 0.1–2 s (raw kinematics and turn categories), smallest at 10–60 s. s_κ is largest at short horizons. s_val stays substantial in both rows (the value route is shared).
- **`pre` against `joint`:** no difference beyond the seed spread; a difference would mean the schedule, not the objective, shapes the body map.
- **`key_inv = resp` against full:** ẑ matters where two of her modes cover one context with different intensities.

---

## 16. Ingredients (cited to the X-files) and what was left out

**Used:**
- **X3 A9** (reading him through her own generator; R103, R108, R117, R118) and **X1 R1** (ridge inverse of her own decoder): line (1) on slot •; R.
- **X3 A8, X2 I2** (one law by role; one generator in two seats): shared heads; the slot bit; 1+ and 2+.
- **X1 S2** (coupled states with shared weights): slots coupled through Z^∞(c).
- **X3 B4, A6** (attribution by softmax over prediction errors; soft regime posterior without carry): q and q̃, capped.
- **X3 B1, B3** (write by innovation with a learned gain; own acts as known inputs).
- **X3 B5, B7** (learned forgetting in elapsed time; a gap is one step), now with the blind corner.
- **X3 B8** (presence as a point of the domain): masks; presence bits as the strong row's trace of him.
- **X3 B10** (divisive normalisation): ϖ/⟨ϖ⟩.
- **X3 B11** (bounded-influence weight): ς, ρ_ℓ.
- **X3 D4** (population prior with per-person adaptation): line (2).
- **X3 D1, D3** (multi-horizon likelihood; VIB).
- **EH1's key and map** (X3 B2, A7 through EI1): the join.
- **EH2's dead-module pattern:** re-seed.
- **EJ2's inverse arm** (pairing term, strict gradient rule, d = 16) and **CCEJ1's J-b**: R.

**Left out:**
- X3 B12's implicit step (not closed form under a nonlinear G).
- A covariance over his state (a fourth assignment).
- A carried responsibility (a fourth assignment).
- A balancing loss (a second objective).
- His own manner offset (reads him partly in his own coordinates).
- Inverse planning and beliefs over beliefs (too long).
- Live re-seeding (a birth).
- K = 128 modules in the join (cost).
- `rows_other = inverse` (§7.5; a candidate for EL).
- A d = 16 standalone sharing R (§6.5).
- Recomputing his event marks from R (EK3's).

**Sources.**
- Checked this round by web search: Raileanu, Denton, Szlam and Fergus 2018 (ICML; PMLR 80:4257–4266; arXiv 1802.09640), abstract and proceedings listing only.
- From EJ4's checks: SoundStream's codebook practice (secondary sources); MOSAIC (Neural Computation 13(10):2201–2220, 2001).
- From memory, said so: Jacobs et al. 1991; Shazeer et al. 2017; Fedus et al. 2022; power posteriors; Ghahramani and Hinton 2000; Rao and Ballard 1999.

Nothing in the design rests on a quotation.

---

## 17. What could reach Claude

- Nothing is decided. Reads, route shares, the bite, ρ̂ and the `mix` g are logs or harness outputs, wired to nothing.
- `send_snippets`, K9 and Q36 are untouched.
- Principle 4 holds: no number, slope, reading, label or share reaches a prompt.
- **No fixed text for Claude is proposed.**

---

## 18. Own objections (EK4 against itself), each with its repair

1. **1+'s capacity is only offsets on the heads; 2+'s third slot reads a whole other context. Is that still "equal"?**
   - Equal in parameters and state, and both third slots read a full 512-d context: c^∘ at 1+, c^• at 2+. The offsets are shared by both arms.
   - *Repair:* the `mix` run gives a continuous reading of the same contrast. If 1+ and 2+ differ only where c^∘ and c^• differ (logged as ‖κ^{⋄|c•} − κ^{⋄|c∘}‖), the attribution stands.
2. **The value route keeps the strong form from being complete.**
   - *Repair:* named, measured (s_val) and labelled, with the arm that would close it sketched for EL (§7.5). The record's accepted scope is quoted, not widened.
3. **Pretraining R separately looks like a module trained apart from the operation.**
   - Under the strict gradient rule, joint training reaches R through L_pair alone, so the objective is identical; only the schedule differs.
   - *Repair:* `joint` runs at the gate as the check. The forecast loss still trains everything that uses R end to end.
4. **Keeping his words under the strong row may look like a raw route.**
   - Words are not his body. Principle 3 concerns reading through her body; K4's word clause keeps his words on the knowing route.
   - *Repair:* s_words is reported; `words_other = absent` runs at the gate as the broader form, labelled.
5. **The budget grew by a quarter (70 → 87).**
   - *Repair:* the lean sets (≈ 23 standalone, ≈ 13 join) carry the attribution chain and both Principle-3 rows. The rest is seeds and the long run.

---

## 19. Open

- **Whether a second-order slot adds anything beyond capacity:** Rule A's chain 1 → 1+ → 2+ at training.
- **What reading him only through her body costs:** the strong and weak rows, reported with s_key, s_ctx, s_κ, s_words and s_val. Not chosen.
- **Whether the value route can be closed in three lines:** `rows_other = inverse`, for EL.
- **The shared R's final constants:** EK4's side is §6.4. If EK2 differs, v6 (EK1) hosts one, and this file's lines do not change.
- **Whether the modules stay alive under the cap and the freeze:** the gate.
- **λ_• = 1** and the fidelity-item listing: [P-EK6].
- **Every operator switch.**

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
