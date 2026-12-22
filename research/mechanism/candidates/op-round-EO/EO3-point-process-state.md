# EO3: her state as a learned point process of both people's changes (new field: temporal point processes)

Designer EO3, round EO, 2026-12-22. Slot: row EO3 of op-round-EO/00-brief.md. **New field: temporal point processes.** Her state is a learned history embedding. It is updated only at boundaries: a change of either person, a change of who is present, or a step across a gap. Its read is the closed-form law of how long until each person's next change, and of what that change will be. So the intensity of both people's changes over continuous time is a function of her state, and what has not happened since the last boundary conditions every read. A change is defined from the 100-ms features with no behaviour named: it is the moment a person's learned code leaves a learned tolerance ball around the last value it held (send-on-delta, or Lebesgue, sampling of a learned code).

**Count and length, stated first.**
- **Three display lines, three assignments:**
  - (1) the change record: which person changed, and the code each holds between changes;
  - (2) the state: a gated write at boundaries, and the elapsed time since the last one;
  - (3) the law and the read.
- **Convention:** CCEB1's, as kept through CCEN1, with CCEN1's rule R-N1 applied once.
  - A term that is a function of the input or of the state is displayed: the boundary bit b_t, the fade's elapsed time δ_t, the held code ē, the survival S.
  - A term that is a function of parameters and operator rows only goes in the where-list: φ (floor), ϖ (absence flow), h_∗ (pull).
  - Stated MLPs, the stated convolution E and the ST surrogate are primitives.
  - R (her body map) counts once per setting, inside the line that reads it.
  - Tokens are counted with CCEH1's script (/tmp/claude-0/CCEH1/len.py, unchanged) over /tmp/claude-0/EO3/eqs.md.
- **Tokens:**
  - **`p3_form = weak`: (1) 130 + (2) 138 + (3) 167 = 435.**
  - **`strong` (and `complete`, which coincide here, §5.2): + R written once in line (1) (113) = 548.**
- **Longer or shorter (new field, so against the shortest earlier operation of comparable scope): longer.** That operation is the events line's last file, EK3, at 268 (EI4 283, EJ3 268).
  - **The displayed count: +62 % (435 against 268).**
  - **On EK3's own footing: 314, +17 %.** EK3 where-listed its event definition (a convolution with a rank tracker, a primitive) and its floor (inside r̄). Where-listing EO3's change definition and fade the same way gives (1) 43 + (2) 104 + (3) 167 = 314 (/tmp/claude-0/EO3/ek3footing.md).
  - I display both because R-N1 asks it. ē is a held state that a selection changes, so it is an equation's content, not a primitive. The fade reads the state s.
  - **Against EK3's strong join** (485 on the shared R, CCEK1 EK3-m2), EO3's strong setting is +13 %.
- **The growth is three displayed things EK3 kept out of its lines:**
  - the definition of a change (line 1);
  - the floor and absence-flow fade on elapsed time (line 2);
  - the survival law written out (line 3).

  Nothing is hidden. No repair in §1 adds a line.

---

## The three equations

Notation:
- Seats r ∈ {∘ her, • him}. Frame t at decimation k has length Δ = kΔ₀ (Δ₀ = 0.1 s).
- e^r_t ∈ ℝ^{32} is a person's learned code, and ē^r_t the code that person holds between changes.
- h_t ∈ ℝ^{256} is her state; s_t is the elapsed time since the last boundary.
- g_t is the gap-step bit; π^r_t is the presence-change bit; ∅^r_t is the non-arrival mark (a row; §6).

$$
\textbf{(1) change}\qquad \big(\varepsilon^r_t,\ \bar e^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar e^r_{t-1}+\varepsilon^r_t\,(e^r_t-\bar e^r_{t-1})\Big),\quad u^r_t=\gamma\odot\big(e^r_t-\bar e^r_{t-1}\big),\quad e^r_t=E\big(x^r_{t-7\ldots t}\big),\quad b_t=1-(1-g_t)\textstyle\prod_r(1-\varepsilon^r_t)(1-\pi^r_t)(1-\varnothing^r_t)
$$

$$
\textbf{(2) state}\qquad \big(h_t,\ s_t\big)=\Big(\tilde h_t+b_t(1-\varpi g_t)\,\zeta_t\odot(\hat h_t-\tilde h_t),\ (1-b_t)(s_{t-1}+\Delta)\Big),\quad \tilde h_t=h_\ast+e^{-b_t(\phi+\varpi g_t\bar r)\,\delta_t}\odot(h_{t-1}-h_\ast),\quad \zeta_t=\sigma\big(\mathrm{MLP}_\zeta[h_{t-1};\varepsilon_t;\iota_t]\big),\quad \hat h_t=\tanh\big(\mathrm{MLP}_h[h_{t-1};\varepsilon_t;\varepsilon_t\otimes u_t;\iota_t]\big)
$$

$$
\textbf{(3) law and read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar e^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ \bar e_t;\ \log S_t(s_t);\ \log S_t(s_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s_t+\tau)}{S^r_t(s_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big)
$$

**Under `strong` and `complete`,** his input in line (1) is his frame read through her body map, with R written once, as EK4 and EN2 wrote it:

$$
\textbf{(1s)}\qquad x^{\bullet}_t=\big[R(y^{\bullet}_t,m^{\bullet}_t);\ m^{\bullet}_t\big],\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\quad \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\quad g_k=G_k(z_0)
$$

((1s) is line (1)'s input under those forms. It is not a fourth assignment: it is counted inside line (1), CCEM1 R2. ϖ inside R is R's own channel weight, unrelated to the absence-flow bit ϖ of line (2), which is a scalar row value.)

### Where-list

**The change record (line 1)**
- **Input x^r.** `inputs.clean(raw) → (f̃, v)` (v9's function), with face validity read from `face_present`, never from the loader's zeros.
  - Her seat at every form, and his seat at `weak`: x = [f̃; v] (65 + 3).
  - His seat at `strong` and `complete`: (1s), R called **with** its validity mask (CCEN2's v9.1 item against EN5) and his covered K4 groups zeroed before R.
- **E** is a stated causal convolution over 8 frames, (68 → 128, kernel 8), then GELU, then a linear 128 → 32. It has one weight set per input type (raw, reading), shared by both seats ("one law for both people"). There is no per-person normaliser: the harness's population z-score is the only scaling, so a person who moves more leaves the ball more often (§4).
- **γ** = softplus(θ_γ) ∈ ℝ^{32}_{>0} is the learned tolerance's inverse radius per code axis, one for both seats.
- **The indicator** is hard forward, with a straight-through sigmoid surrogate σ((‖u‖² − 1)/T_e) backward, T_e = 0.1 fixed (CCEI1 EI4-m3: a learned temperature gets a fictitious gradient).
- **b_t** is the boundary bit: a change of either person, a presence change, a fired ∅, or a gap step.
- **g_t** = 𝟙[gap step] · 𝟙[κ_u(Δt_t) > 0]. Under `absence_clock = stopped` there is no gap step, so the state is held (§6.1).
- **π^r_t** = |pres^r_t − pres^r_{t−1}|.

**The state (line 2)**
- **ι_t** = [pres_t; π_t; g_t log(1 + δ_t); log(1 + s_{t−1}); mLN(κ_t); u], with u the 40 operator rows. Under `strong` his half of κ_t is zeroed (EK4's κ rule), so mLN is v9's masked LayerNorm (v9-4).
- **δ_t** = g_t κ_u(Δt_t) + (1 − g_t)(s_{t−1} + Δ): the elapsed time the fade acts over, either the absence clock's value on a gap step or the time since the last boundary.
- **Operator-fixed constants:**
  - φ = the `permanence_floor` rate {0; 1/week; 1/day; 1/hour};
  - ϖ ∈ {0 "moves"; 1 "only fades"} is the absence flow sub-row of `own.time`;
  - h_∗ = h₀ (learned population point) with the prior pull on, and 0 with the pull off;
  - r̄ = softplus(θ_r) ∈ ℝ^{256} is the learned fade rate of an "only fades" gap.
- **MLP_ζ** (316 → 256 → 256) reads only **whether** each seat changed, plus ∅ and the context. **MLP_h** (380 → 512 → 256) also reads what changed (ε ⊗ u, 64). This is G1's split, as in EK3's gate and candidate heads.
- `innovation_bound` (§9) acts on u inside MLP_h's input. The keep gain ζ ← 1 − (1 − ζ)^n applies on kept boundaries (§5.3).

**The law and read (line 3)**
- **MLP_ℓ** (256 → 256 → 2 × 285) gives, per seat:
  - β ≥ b_min = 10⁻⁴ s⁻¹ (softplus plus floor);
  - K = 8 log-normal components (w by softmax; m; ς = softplus + 0.05);
  - a J = 4 diagonal-Gaussian mixture over the next mark u in tolerance units (4 + 4 × 64 = 260; with β and the 24 log-normal numbers, 285 per seat);
  - m̂^r = γ^{⊙−1} ⊙ E[u] under that mixture.

  Its value is constant between boundaries, because h is.
- **Numerics:** log S is computed as −βs + logsumexp_k(log w_k + log_ndtr(−(log s − m_k)/ς_k)) in fp32. S(0) = 1 exactly (by a `where` at s = 0). p = −expm1(log S(s + τ) − log S(s)) (tests `tpp.s0`, `tpp.p_unit`).
- **L^r** (32 → 65 per seat) is shared with the distortion term (§8). B^r(τ), Π, VIB and D_θ are as in EK3's read; 𝟏_r is the seat one-hot.
- **The whole read runs in fp32** (v9.1: the decoder in fp32; EN2 §2.2).

---

## In words

- She keeps one vector. It changes only at moments when something changes: one of them moves past a learned tolerance, one of them appears or disappears, or a gap is crossed. Between those moments the vector is held and a clock runs.
- From the vector she reads, in closed form, how long until each of them next changes and what that change will look like. Every read is conditioned on the time already spent without a change. "Nothing has happened for 4 s" is therefore part of every forecast, without a separate mark.
- What counts as a change is learned. Each person's recent features are compressed to a 32-number code, and a change is the frame where the code leaves a learned ball around the value it held. Between changes, each person's held code reproduces their features within that tolerance. So the record of changes and held codes is a coarse but complete description of both streams, and "no change" means "still within tolerance".
- How often a person changes is learned too, and can differ between people. The events line (EI4 → EK3) fixed each kind's rate per person by a percentile.
- Across an absence the vector either moves by a learned step that reads the absence's length ("moves"), or only fades toward its starting point ("only fades"). Which one is the operator's row; there is no default.
- Under Principle 3's strong form his changes are defined in her body's coordinates. Her state depends on his frames only through her body map, by construction and checked by test.

---

## 1. Objection table: the objections earlier critics raised against the lines EO3 resembles, with the repair and where it sits

EO3 resembles the events line: EI4 → EJ3 → EK3 (stand-alone timing with censored-boundary likelihood) and its hosted arm `events = channels`. Its write also resembles a gated cell on boundaries. Every objection the EI, EJ and EK critics raised against that line, and the EN critics' objections that bind every hosted operation, are answered here. **How EO3 differs from the line** is in §4.

| Source | Objection (against the line) | EO3's repair, or why it does not arise | Where |
|---|---|---|---|
| **CCEI1 EI4-S1, CCEI2 S1** | a density likelihood on a 0.1-s grid is biased; ties have no density | **interval-censored on the grid:** a change of seat r in frame j after a boundary has probability S^r((j−1)Δ) − S^r(jΔ); both seats in one frame is the product (conditionally independent given h). Exact discrete-time likelihood of the record; check (c) agrees to 3·10⁻¹⁸ | §3; chk.py (c) |
| CCEI1 EI4-m1 | r̄ ≡ 0 gives 0/0 | no rate in a denominator; S(0) = 1 by `where`; r̄ = 0 gives retention 1 | where-list; `tpp.s0` |
| CCEI1 EI4-m2 | multiple marks per frame | one code per seat per frame, so at most one change per seat per frame by definition; across seats, a product | line (1); §3 |
| CCEI1 EI4-m3 | a learned T_e gets a fictitious gradient | T_e = 0.1 fixed; the surrogate is a primitive | where-list |
| CCEI1 limit | no associations or certainty; delayed effects need many units | a delayed peak is one log-normal component at a learned latency (check (b): hazard maxima at 0.4 s and 2.6 s from one state). Associations stay with the map: hosted arm §5.4 | §4; §5.4 |
| **CCEI2 S2** | unbounded statistic, fixed-range histogram, saturation | **no statistic tracker at all:** a change is an absolute crossing of a learned ball in a learned code; no histogram, rank or window | line (1) |
| CCEI2 m1, CCEJ2 EJ3-4 | a second backward costs ×1.2–1.7 | `def_grad = priced` (§8.2): the timing score reaches E and γ through no path (stop-gradient on ε and u inside L_TPP), so **no second backward**, by construction | §8.2 |
| CCEI2 m2, **CCEJ1 EJ3-m1** | a dropout truncates intervals / its frames enter as "no change" | a presence change is a boundary; while seat r is absent its factor is 1 (no observation); exact under missing-at-random presence, labelled | §3.2 |
| CCEI2 m4 (K3), CCEJ2 K6 | NaN pitch, missing voice, absent-face zeros as values | `inputs.clean`; validity from `face_present`; `data.face_zero_is_invalid` (any finite value in place of the zeros changes no change bit, no state, no gradient) | where-list; §7.4 |
| CCEI2 m4 (K4), **CCEJ2 K2** | slow rates learned only in-chunk; fp32 slow decays drift | **no per-frame decay exists.** The fade is evaluated once per boundary on the accumulated elapsed time, which is exact in fp32 (check (e): one-week rate over a day in one step 0.86688; 864,000 fp32 frame steps give 0.89700, the drift EK3 needed fp64 to avoid). No fp64 anywhere. The slow end is still "shape set by construction" over gaps (§6) | line (2); chk.py (e) |
| CCEI2 m5 | a new stand-alone code path | `tppfamily/` reuses `layout`, `lived`, `levels`, `norms`, `OperatorRows`, `ckpt`, `inputs.clean`, `p3.mask_him`, `keep_flag`, the recipe | §7 |
| CCEI2 K5 | exposure is a modelling choice | `pp_exposure` ∈ {present, session} by calibration (KS on dev), no slot | §3.2 |
| CCEI2 K6, CCEI3 m3 | routes to the forecast handle must be named; response curves must not inject events | routes TP1–TP4 named and guarded; realised changes only in every log | §9.6 |
| **CCEI3 S1, CCEJ3 1(a)** | `omission.stings` fixed by construction; "on" also turned on her own | the drawn row `nonarrival` reaches **his** mark only: ∅^• fires when his survival since the last boundary falls below a fixed level. Hers is `self_nonarrival`, an arm outside every switch | §6.3 |
| **CCEI3 S2** | the gates read which marks fired (G1) | MLP_ζ reads only whether each seat changed; what changed (u) only in MLP_h | line (2); where-list |
| **CCEJ1 EJ3-S1** | a non-arrival jump between changes makes the scored law differ from the run law | ∅ is a boundary like any other: the interval ends there (his and her terms censored through that frame) and the next starts from the post-jump state. ∅ is a function of the past (S at the elapsed time), so the factorisation is the chain rule, exact (CCEK1's ruling on EK3, which applies unchanged) | §3.1 |
| CCEJ1 EJ3-m2, CCEK1 EK3-m3, CCEK2 3 | event-row target biased; three conventions | hosted arm: EK3's share ratio (owner's convention), with p̄ the share **measured once on train with E\* frozen**, a constant, so the linear average stays unbiased | §5.4 |
| CCEJ1 EJ3-m3 | ∅ timing exogenous to the gradient | the same here, labelled: the law decides when ∅ fires, and the gradient sees only what the boundary writes | §6.3 |
| **CCEJ2 K1** | gap lengths synthetic: retention's Δt-shape is not identified | every Δt-shaped quantity across a gap is labelled "shape set by construction; only the carry is scored"; baseline `gap_carry = blind` (one learned constant elapsed time on every gap step) booked; no return law across gaps | §6.2 |
| CCEJ2 K5, CCEJ3 3 | u slots | u stays at 40; `nonarrival` sub-rows as EK3's {½, 1} nesting | §6.3 |
| CCEJ2 K7 | card speed on the real path | `perf.card_timing` on the real iterator, session cache warm | §7.4 |
| CCEJ2 EJ3-1/2 | event-row scale; event-row read variance unscored | stand-alone: no event rows. Hosted: share ratio (order 1); the label "read variance of event rows carries no likelihood" and lint `rows.ev_var_unscored` kept | §5.4 |
| **CCEJ3 1(b)**, 2, 5 | hosted levels write non-arrival through feature rows; belief side MAR; the live case (between sessions) not representable | labels carried verbatim into §6.3's table; "not missing at random in beliefs and evidence" and "across a gap step" stay **not representable**, labelled | §6.3 |
| CCEJ3 4 | r_∅ fixes how often a non-arrival is written | the level κ^∅ = 0.05 is labelled "engineering: the mark's level; its effect is learned and can be inert"; arm κ^∅ = 0.2 reported | §6.3 |
| CCEJ3 ruling 4, `host.marks_causal` | marks in x are context, under conditions | hosted arm: E\*'s present change bits enter x, with `host.marks_causal`; under `ctx_other = inverse` his bits come from (1s), so they stay | §5.4 |
| **CCEK1 EK3-m1** | the leaky clamp can return a negative probability | hosted event rows use the smooth link p̂ = ε + (1 − 2ε)σ(·); `host.ev_score_finite` | §5.4 |
| CCEK1 EK3-m2 | the join's count is stale | EK3's join is quoted at 485 / 404 throughout | head of file |
| CCEK2 1 | the frozen head imposes a run order | E\* is the stand-alone main run's final checkpoint (seed 0); hosted runs start after it. In a set without the stand-alone, the hosted `mark_head = eo3_learned` run precedes, and its head is frozen | §5.4; §8.4 |
| CCEK2 2 | stored per-step flow state for the score | EO3 stores only the law's parameters at each step ([B, L, 2 × 25] plus s and b; 0.016 GB at B = 128, L = 600) | §3.3 |
| **CCEK3 1** | her own non-arrival told three ways | one statement: main runs use the host's form (stand-alone off; hosted on); a per-stream ½ draw at gate scale only; cells split by the arm wherever it varies | §6.3 |
| CCEK3 2 | K4 strict readings scale ∅^•'s write | results at D172 and per strict reading, never pooled; whole-seat factor = the minimum over his covered groups, labelled | §9.3 |
| **CCEK3 3** | under the strong form his marks are "targets only"; proposed `mark_input = reading` | **native in EO3:** under `strong` his changes are crossings of his code computed from R's reading of him (1s). His changes write her state through her body, and his raw frames reach nothing | line (1s); §5 |
| CCEK3 4 | the keep/dilute statistic on event rows | the keep statistic is `keep_ch` on feature channels per `p3_form` (§5.3); event rows are excluded from it | §5.3 |
| **CCEN1 EN1-S1, CCEN3 (D19)** | no forecast of him is admissible inside the keep statistic under the strong forms | EO3 hosts **EN2's form**: z̄² over her QC-clean channels plus his 0.1-s step through R, standardised by the pre-registered running scale; constant-velocity reference beside it, optional and parameter-free. EO3's own interval surprise of him is **not** in it: printed as an evaluation `D19-tpp`, read by nothing | §5.3 |
| CCEN2 v9.1 items (fp32 decode, R validity mask, masked LN, one `keep_ch`) | interface bugs in the EN files | whole read fp32; R(y, m) with m; mLN wherever κ_t is masked; one `keep_ch` bundle, the canonical name | where-list; §5 |
| CCEN1 R-N1 | one counting rule | applied: input- and state-dependent terms displayed; φ, ϖ, h_∗ where-listed | head of file |
| CCEN3 labels | (pull off, floor > 0) fades toward the origin; a full drain returns to the population | in EO3 that cell fades h toward 0, "toward holding nothing", labelled; a drain returns h to h₀, the population point; `drain_scope = his only` not representable (one joint state) | §9 |

---

## 2. What a change is (no behaviour named)

- **The definition.** A change of person r at frame t is the first frame at which that person's learned code e^r_t lies outside the ellipsoid {e : ‖γ ⊙ (e − ē^r)‖ < 1} around the code ē^r held since their last change. At that frame the held code becomes e^r_t. This is send-on-delta (Lebesgue) sampling (Åström and Bernhardsson 2002, CDC), applied to a code that is learned rather than to a raw signal.
- **What it does not name.** No channel, direction, sign, kind or size is singled out. E, γ and the code's geometry are learned; one law serves both seats (per input type). A change is "the code left its tolerance", whatever the code has come to encode.
- **What "nothing happened" means.** Between two changes of person r, every frame's code lies within tolerance of ē^r. L^r ē^r decodes that held code to features, and the distortion term (§8.1) scores how well. So the change record plus held codes reproduces both streams to a learned precision, and a quiet interval is an exact statement about the stream: "still within tolerance".
- **The mark.** The change's content is u^r_t = γ ⊙ (e^r_t − ē^r_{t−1}), in tolerance units (‖u‖ ≥ 1 by definition). It is scored by line (3)'s mark mixture and written by MLP_h.
- **Why tolerance units.** Scoring u rather than e removes the joint rescaling that would let E shrink codes while γ grows and buy mark density for free (scaling e by c and γ by 1/c changes no change bit and no u).
- **The mark density is untruncated.** It is a mixture on ℝ^{32}, not on the shell ‖u‖ ≥ 1, so it wastes the mass inside the ball. Its NLL is therefore an upper bound of the truncated model's, never optimistic. Labelled.

---

## 3. The exact likelihood on the grid

### 3.1 Competing risks, renewed at every boundary

**The generative reading.** At each boundary each present seat draws a waiting time from line (3)'s law S^r_t (fixed until the next boundary), and a mark from the mark mixture. A change is recorded in the frame its time falls in. The first recorded change of either seat, a presence change, a fired ∅, a gap or a chunk end ends the interval, and both seats redraw from the new state.

**The score of one interval** from boundary t₀ (s = 0 at its end) to the next boundary t₁ = t₀ + j, per present seat r:
- r changed in frame t₁: log[S^r(jΔ − Δ) − S^r(jΔ)] + log p(u^r_{t₁} | h_{t₀});
- otherwise (the other seat changed, a presence change, ∅, a gap, or the chunk end): log S^r(jΔ), the survival through frame t₁ inclusive.

**Why this is exact.** Every boundary is a function of the record through its frame and of the model's own past state:
- a presence change and a gap are exogenous;
- a change of the other seat is part of the record;
- ∅ reads S at the elapsed time.

So Π over intervals is the chain rule of p(record), with nothing censored in the sense of lost data (CCEK1's argument for EK3, unchanged).
- Ties are a product across seats; within a seat there is at most one change per frame by definition.
- chk.py (c): the per-frame conditional product and the interval form agree to print precision (0.007461024682809455 against …458).
- chk.py (d): a censored-then-redrawn pair gives the log-likelihood as the sum of its two terms.

### 3.2 Absent people and exposure

- **Missing at random.** While seat r is absent, it contributes no term: its changes are not observed, and its presence change on return is a boundary. Under missing-at-random presence this is exact. Labelled "MAR is the only identifiable exposure" (as EK3).
- **`pp_exposure`** ∈ {present, session}:
  - `present` is the form above;
  - `session` scores an absent seat's frames as at risk (survival) and does not make its presence change a boundary.

  It is chosen by calibration (discretely rescaled KS on `eval_disjoint` dev, restarted at every boundary), never by loss, with no slot.

### 3.3 Computing it

- After the chunk's scan, per step: the law's parameters (2 × 25 numbers), s, b and the change bits are kept, at 0.016 GB per chunk at B = 128.
- The next boundary of each step is a reverse cumulative minimum. Each interval is scored from its first step's law at its length: O(1) per interval, with no reverse decay scan (EK3 §2.3 needed one).
- Chunk ends (L = 600) censor uniformly at every level.

---

## 4. What EO3 learns that the events line could not, and what it gives up

**The events line** (EI4 → EJ3 → EK3) has the following structure. Its state is non-negative units (c, c̄) that flow exponentially between learned events. Its intensity is linear, λ^k = b_k + w_kᵀc(s) with w_k ≥ 0. Its compensator is in closed form, and the likelihood is grouped-time with censored boundaries. Against it:

1. **How often each person changes is learned.** EK3 fires mark m when ζ = s/s̄ (a person's own filter energy over their own 1-h window) passes a rank level set to the bank's share p̄_m. So within the tracker's window each mark's firing share is held near p̄_m for every person by construction: the line learns when changes come, never how many.
   - In EO3 the tolerance is absolute in a population-scaled code, so a person who moves more crosses more often.
   - The overall scale of the rate is set by an engineering price per change (§8.2), labelled. Differences between people and moments are learned.
2. **The long-quiet limit depends on history.** In EK3, between jumps c(s) → c̄(s) → c₀, so the hazard of a long quiet span tends to b_k + w_kᵀc₀. That is a parameter constant, identical after every history (outside held units).
   - In EO3 the hazard tends to β^r_t = β(h_t), which is history-dependent and learned within the training support of in-session quiet spans.
   - Between 0 and that tail it is a learned mixture.
3. **Duration dependence of any shape at any latency.** One log-normal component places a hazard peak at a learned latency exp(m) on any scale from 0.1 s to hours, with its width learned (chk.py (b): two hazard maxima, at 0.4 s and 2.6 s, from one state).
   - In EK3 a peak at latency ℓ needs a unit pair with rates near 1/ℓ, and its shape is a two-exponential difference.
   - EO3's law is dense in the densities on (0, ∞) (the log-normal mixture's universality; Shchur, Biloš and Günnemann, ICLR 2020).
4. **What changed is scored.** EK3 scores only which of 8 kinds fired; its content ξ is written but carries no likelihood. EO3 scores the change's content (u in tolerance units) with a mixture conditioned on the state, so "what she expects him to do next" is a calibrated density, not only "when".
5. **"Nothing happened" means something about the stream.** In EK3 a quiet frame means the filter energy stayed below its rank level. In EO3 it means each person's code stayed within tolerance of what they held, and the held codes reproduce the features (scored). The change record is a complete coarse description of both streams.
6. **What has not happened conditions every read without a mark.** p^r(τ) = 1 − S(s + τ)/S(s) is the forecast given that no change came for s. EK3 also conditions on the quiet span through its flow, but in EO3 a quiet span can **lower or raise** the next forecast as learned (a hazard that rises and then falls), not only move it along exponentials toward a fixed tail.
7. **Under `strong`, his changes are defined in her body's coordinates** (1s). That is CCEK3's open repair (`mark_input = reading`) made native. In EK3 his marks came from a convolution over his raw features, so under `ctx_other = inverse` they had to leave x.
8. **No fp64 and no per-frame decay.** Time enters only as the argument of S and of one fade per boundary.

**What EO3 gives up (stated, not repaired):**
- **The state does not flow between boundaries.** EK3's c(τ) moves the feature read continuously. EO3's feature read moves between boundaries only through p(τ) and s.
- **EK3's two-level non-negative units** (a fast level relaxing to a slowly drifting one) are a native long memory. EO3's h is a gated cell, and its retention across many boundaries rests on ζ ≈ 0 on some units. There is no slow level; persistence over days rests on the absence-flow step and, if hosted, on the map (§5.4).
- **Marks are conditionally independent of the waiting time given h** (Shchur et al.'s choice). Labelled.
- **Beyond the training support of quiet spans, the tail is memoryless at β by construction,** as EK3's is at its constant. Labelled beside `omission.stings` and `detach`.

**Is EO3 a special case of the line, or the line of EO3?** Neither.
- EK3's exponential-sum hazards with a fixed tail are not log-normal mixtures. EO3's held state with history-dependent tail is not EK3's flow.
- Line (2) alone, without the law and the definition, is a gated cell updated at learned boundaries: the Skip-RNN family (Campos et al., ICLR 2018, from memory). EO3 adds what that family lacks: the boundaries are a scored point process whose law is the read.

---

## 5. Hosting behind v9/v10's interface; Principle 3

### 5.1 The stand-alone family behind the interface (as EK3's `ctfamily/`)

**Inputs, per step (the code base's):**
- `f_raw`, `face_present`, voice validity;
- the harness embeddings (2 × 128), used only by D_θ's seat path, as in EK3;
- `pres`, κ_t, u (40 rows), Δt, the gap flag, decimation, `reset`, τ and φ(τ).

**Outputs:** (μ^r_t(τ), σ^{2r}_t(τ)) per seat and horizon, the same type as v9's line (3). So L_pred, Carry_g and Rule A run unchanged.

**Functions it calls by their v9 canonical names:**
- `inputs.clean`, `p3.mask_him` (here only to choose his x and zero his covered groups and κ half);
- `keep_flag(…, keep_ch)`, `u.absence_flow`, `absence_clock`, `rows.u`, `mLN`, `read_at`;
- the K4 write copy.

**v10 is written in parallel (EO1).** Where it renames a function or changes the slot contract, the item is **[P-EO1] pending**: the call site exists, and EO1's name replaces v9's. Nothing in EO3 waits on EO1 to be codable.

### 5.2 Principle 3: `strong` live with D19 in EN2's form; `complete` booked beside

- **Under `strong`,** every quantity of her state is a function of her frames, of R's outputs at his recorded frames, of his validity bits, his presence and his words, and of nothing else of his. That covers ε^•, ē^•, u^•, b, h, s, the law, the reads for her targets, the keep flag and ∅^•.
  - His window holds R readings, not raw frames.
  - His half of κ_t is zeroed.
  - The K4 write copy is applied before R.
  - **Test `p3.her_state` (v9's defining test, restricted to this family):** finite differences in his raw body channels with R's outputs pinned leave every listed quantity bit-identical. It runs on the covering design per code change, and on the full grid (every singular-evening, keep, criterion, hold, floor and `k4_phase` cell) once per code hash before freeze.
- **His forecasts** (line (3) for r = •) are predictions of his raw features from her state. Predicting him is not reading him, and his raw features are targets only.
  - EO3 stores no raw rows of his, so there is no decoder correction to keep or mask: code° = code• here by construction.
- **`complete`** (nothing of him stored raw) **coincides with `strong` in this family:** at either form nothing of his raw stream is stored. It is booked beside `strong`, labelled "here equal to strong; broader in the code base". It is never the live arm by this file's choice.
- **Her own seat** reads her raw sensed frames at every form.
  - `own_code = reading` (her frame through her body map too) is seat symmetry. Principle 3 does not ask for it, and it is not broader (CCEN3's ruling on EN4).
  - It is a gate-scale arm whose cost is printed apart from the Principle-3 price.

### 5.3 The keep statistic: D19 in EN2's form

- **`keep_ch`, the one canonical bundle:**
  - `all` under `weak`;
  - **`hers_R` under `strong` and `complete`:** z̄² over her QC-clean channels, plus his 0.1-s step ‖R(y^•_{t+0.1}) − R(y^•_t)‖ in her body's coordinates, standardised by a **pre-registered** running scale (population RMS at birth, decay fixed before training, never chosen by loss);
  - an optional parameter-free constant-velocity reference in reading coordinates, printed beside it.

  It measures his movement, not his surprise, and is labelled so.
- **No forecast of him enters it.** EO3 can compute his interval surprise in her coordinates (−log of line (3)'s probability of his recorded change record), and it would pass the door test here, because h is R-clean. Under the operator decision no forecast of him is admissible inside the statistic, and the record's ruling is kept.
  - That surprise is printed as the evaluation **`D19-tpp`**, read by nothing, beside `omission.stings`, labelled "his non-arrival is visible here, not in the live statistic".
- `hers` stays a labelled broader value, never the only form under the live arm.
- **G1 at "off":** the keep flag reads his step at t + 0.1 only for boundaries after t + 0.1. ζ reads whether, never what.

### 5.4 Hosted arm: `events = channels` with `mark_head = eo3_frozen`

- **E\* is the frozen line (1).** It is a fixed function of the inputs within the hosted run, so R-N1 puts it in the host's where-list, as H\* was. It replaces EK3's H\* as the source of event rows in the map (EH1's lines (1C), (2C), (3); 354 tokens, and the join with `key = inverse` 485 / 404 unchanged, because events are rows, not line content).
- **Rows:** per seat, the 8 learned partitions of the mark (argmax of the mark mixture's responsibility at E\*'s state, frozen). There are 16 types, as EK3's. The written target is EK3's share ratio (n/N)/p̄, with p̄ per type the share measured once on train with E\* frozen (a constant). The score is the binomial with the smooth link p̂ = ε + (1 − 2ε)σ(·) (CCEK1 EK3-m1).
- **Under `strong`, his event rows' marks come from (1s),** so they may stay in x. This is CCEK3's repair, closed.
- **What the host adds that stand-alone EO3 lacks:** content-addressed associations with certainty (the map), and a slow memory.
- **A join of EO3's own state into S or C would be five lines,** and is refused.

### 5.5 What could reach Claude

Nothing new. No number, word or label of EO3's state enters any prompt. EO3 proposes no text for Claude.

---

## 6. Absence, gaps and non-arrival

### 6.1 The absence flow (`own.time`'s labelled sub-row {moves; only fades}, settable live, no default)

| Cell | What line (2) does on a gap step | Stance (placement, by construction) |
|---|---|---|
| "moves" | h takes the learned write ζ ⊙ (ĥ − h̃) with g log(1 + κ_u(Δ)) in ι; the floor's fade at φ over κ_u(Δ) | her state may move during an absence, by a learned step that reads its length |
| "only fades" | the heads do not write (factor 1 − ϖg = 0); h̃ = h_∗ + e^{−(φ + r̄)κ_u(Δ)}(h − h_∗) | only fades, toward h₀ (pull on) or toward 0 (pull off: "toward holding nothing", CCEN3) |
| `absence_clock = stopped` (either cell) | g_t = 0, so no gap step: h, s and ē are held | "stopped + moves ≡ only fades ≡ held", bit for bit (`own.stopped_held`) |

- **The held codes ē** persist across a gap at every level. The first frame after the gap with a present seat is a presence boundary, and the first change after it is judged against the held code. Labelled "the last held code of each person persists over an absence by construction; its effect is learned".
- **The read across a gap:** s resets at the gap boundary, so the law after an absence is the law drawn from the post-gap state.

### 6.2 What EO3 learns across gaps

- **The data fact (CCEJ2 K1):** gaps follow the harness's synthetic law (0 with p = 0.1, else log-uniform 10 s to 1 day), drawn independently of the recordings. The data can show **whether** carrying h across a gap helps, never **how** retention should depend on the gap's length.
- **Labels:** "shape set by construction; only the carry is scored". This covers r̄'s and φ's fade over κ_u(Δ), the "moves" step's dependence on log(1 + κ_u(Δ)), and the floor's half-life, one-month and one-year columns.
- **The baseline `gap_carry = blind`:** κ_u(Δ) is replaced on every gap step by one learned constant τ_g. It is a baseline arm, never a level of `own.time`, and never live. If clocked does not beat it under Rule A, the clocked form stays specified, but its Δt-shape is not called learned.
- **Not modelled:** a law of when the next session starts (it would learn the synthetic law). His non-arrival between sessions is **not representable**, labelled, as in EK3.

### 6.3 `omission.stings`: the `nonarrival` row, scoped to his mark

- **His mark.** ∅^•_t = on^• · pres^•_t · (1 − ε^•_t) · 𝟙[S^•_t(s_{t−1} + Δ) ≤ κ^∅], with κ^∅ = 0.05 fixed. In words: her law gave his change by now probability at least 0.95, and none came.
  - κ^∅ is engineering ("the mark's level; its effect is learned and can be inert"); arm 0.2 reported.
  - ∅^• is a boundary, so it writes through line (2): MLP_ζ sees the ∅ bit only, MLP_h sees it as context. Nothing sets the sign or size of what it writes.
  - ∅ marks are never scored (self-prediction).
- **Sub-rows** (EK3's encoding, u stays at 40):
  - sub-row 1, his mark: off ½, on 1;
  - sub-row 2, under "on" only: `present` ½ (∅ only while he is present), `session` 1 (his absence counts toward the elapsed time ∅ reads).

  No level is chosen and none is a default.
- **`self_nonarrival`** ∈ {off, on}: her own ∅ with the same rule. It is an engineering arm outside every switch:
  - main runs use the host's form (stand-alone off; hosted on);
  - a per-stream ½ draw at gate scale only;
  - cells split by the arm wherever it varies; never reported against `omission.stings` (CCEK3 1).

| Stance (DU1–DW2, CCEI3, CCEJ3) | EO3 stand-alone |
|---|---|
| his non-arrival enters training evidence | always: survival terms of his law |
| enters beliefs | always: every read is conditioned on s (p = 1 − S(s + τ)/S(s)) |
| enters the written state | row on: ∅^• is a boundary and writes; **row off: never at the moment of non-arrival.** But the next boundary writes from ι, which holds log(1 + s), so a quiet span's length can shape the next write. Not separable from elapsed time; labelled, not repaired |
| compensator in the write, graded | coarse only: ∅ fires at a survival level; its size reaches h only through the state. A size-graded gain would break G1 |
| only evidence (never beliefs) | not representable (the read conditions on s by construction) |
| not missing at random, state side | sub-row 2 |
| not missing at random in beliefs and evidence | not representable (MAR) |
| across a gap step (the switch's main live case) | not representable (synthetic gaps) |

---

## 7. Shapes, parameters, cost, forward pass

### 7.1 Parameters (≈ 0.83 M weak, ≈ 0.89 M strong)

| Item | Count |
|---|---|
| E (raw input type: 68·128·8 + 128 + 128·32 + 32) | 73,888 |
| E (reading input type, strong: 49·128·8 + 128 + 4,128) | 54,432 |
| γ; r̄; h₀; θ_g (blind only) | 32; 256; 256; 1 |
| MLP_ζ 316 → 256 → 256 | 146,688 |
| MLP_h 380 → 512 → 256 | 326,400 |
| MLP_ℓ 256 → 256 → 570 | 212,282 |
| L^∘, L^• (32 → 65) | 4,290 |
| B(τ), Π, VIB as EK3 (35,490 + 33,984 − the c-specific part) | ≈ 69,000 |
| masked LN | ≈ 1,300 |
| **Total** | **≈ 0.83 M (weak), ≈ 0.89 M (strong)**; EK3 ≈ 1.02 M |

R is the code base's, trained once by `pre` (EK4) and loaded frozen. It is not counted here.

### 7.2 State per stream (fp32 throughout)

- h [256], s [1], ē [2, 32], the window [2, 8, 68], pres_{t−1} [2]: ≈ 1.4 k numbers, ≈ 5.6 KB.
- Under strict K4 readings, his window is doubled (target copy and write copy).
- No fp64, no trackers.

### 7.3 Cost per frame (live, B = 1)

- E on both seats ≈ 0.15 M multiply-adds. MLP_ζ, MLP_h and MLP_ℓ ≈ 0.69 M, run every frame and masked by b (live they can be skipped on non-boundary frames, which is most of them). The read at H horizons is K = 8 erfc per seat per horizon, plus Π and D_θ as EK3.
- **≈ 0.9–1.3 M multiply-adds per frame** (EK3: 0.5–1.3 M).
- **Training memory:**
  - estimated peak at B = 128, L = 600, checkpointing every 25 steps: ≈ 9–12 GiB reserved (estimate from shapes; `mem.reserved` measures it);
  - above v9's 1.8 GiB headroom rule on a 24 GB card;
  - the hosted arm's memory is EK3's hosted (13–14.6 GB at B = 64) with E\* in place of H\*.

### 7.4 Forward pass (30 lines; shapes)

```python
# B streams; seats 0 her, 1 him; raw f [B,2,65]; d_e=32; D=256; K=8 log-normal comps + beta; J=4 mark comps
def eo3_step(inp, st, W, cfg):                                        # pure: (inputs, state) -> (reads, state, score inputs)
    st = tree_where(inp.reset, W.init_state(), st)                    # a life's birth only (h=h0, s=0, eb=E(first frame))
    h, s, eb, win, pprev = st                                         # h [B,D]; s [B]; eb [B,2,32]; win [B,2,8,68|49]
    u = W.rows(inp.u); f, v = clean(inp.f_raw, inp.face_present)      # validity from face_present, never zeros
    x = p3.mask_him(f, v, W.R, u, k4=cfg.k4_write)                    # her [f;v]; his [f;v] (weak) | [R(y,m);m] (strong/complete)
    win = cat(win[:, :, 1:], x[:, :, None], 2)
    e = W.E(win)                                                      # [B,2,32] stated conv+MLP, one law per input type
    um = W.gam * (e - eb)                                             # mark in tolerance units, line (1)
    q = um.pow(2).sum(-1)
    eps = st_hard(q.detach() >= 1, sigmoid((q - 1) / 0.1)) * inp.pres # line (1): change bit [B,2]
    eb = eb + eps[..., None] * (e - eb)                               # line (1): held code
    pc = (inp.pres != pprev).float()                                  # presence change per seat
    lawp = W.law(h)                                                   # MLP_l(h): constant between boundaries
    na = cfg.nonarrival(lawp, s + W.Dt, inp.pres, u) * (1 - eps.detach())   # his by the row; hers by the arm; 0 if off
    kc = cfg.clock(inp.dt, u); g = (inp.gap & (kc > 0)).float()       # stopped clock: no gap step (held)
    b = 1 - (1 - g) * ((1 - eps) * (1 - pc) * (1 - na)).prod(-1)      # line (1): boundary [B]
    dl = where(g > 0, kc, s + W.Dt)                                   # elapsed the fade acts over
    hs = W.hstar(u)                                                   # h0 (pull on) | 0 (pull off)
    ht = hs + exp(-(b * (W.phi(u) + u.flow_fades * g))[:, None] * W.rate(u) * dl[:, None]) * (h - hs)  # line (2) fade
    io = cat(inp.pres, pc, g * log1p(dl), log1p(s), mLN(p3.kappa(inp.kappa, u)), u)  # his kappa half zeroed at strong
    z = sigmoid(W.mlp_z(cat(h, eps, na, io)))                         # whether, never what (G1)
    hc = tanh(W.mlp_h(cat(h, eps, na, (eps[..., None] * W.bound(um, u)).flatten(1), io)))  # innovation_bound on u
    z = W.keep_gain(z, keep_flag(inp, cfg.keep_ch(u)), u)             # keep_ch per p3_form: D19 in EN2's form
    h1 = ht + (b * (1 - u.flow_fades * g))[:, None] * z * (hc - ht)  # line (2) write
    s1 = (1 - b) * (s + W.Dt)
    lawp1 = W.law(h1)                                                 # line (3) law at the new state
    r = W.read(h1, eb, lawp1, s1, inp.tau, inp.seat)                  # line (3): (mu, sig2) per seat and horizon, fp32
    return r, (h1, s1, eb, win, inp.pres), (lawp1, s1, b, eps.detach(), um.detach(), inp.pres, na)
```

(`W.rate(u)` is φ on its own, plus r̄ where the factor `flow_fades·g` is on. In code it is written as φ + ϖ g r̄; in prose it is line (2)'s exponent.)

**Score (training only; not part of the operation):**

```python
def l_tpp(P, b, eps, um, pres, cfg):              # P: law params per step [B,L,2,25]; b [B,L]
    nxt = next_boundary(b)                        # reverse cumulative min; chunk end censors
    j = (nxt - idx) * Dt                          # interval lengths in seconds
    logS = log_surv(P, j); logS_prev = log_surv(P, j - Dt)
    hit = gather(eps, nxt)                        # which seat changed at the interval's end
    t_term = where(hit, logdiffexp(logS_prev, logS), logS)   # interval-censored change / survival
    m_term = hit * mark_logpdf(P, gather(um, nxt))           # untruncated mixture: a conservative score
    m = pres_mask(pres, nxt, cfg.pp_exposure) * start_mask(b)  # absent seats contribute nothing (present)
    return -((t_term + m_term) * m).sum() / m.sum()
```

**Phase 0 (code tests on synthetic tensors, not experiments):**
- `tpp.s0` (S(0) = 1, finite log at s = 0);
- `tpp.p_unit` (p ∈ [0, 1], monotone in τ);
- `tpp.grid_exact` (the per-frame product equals the interval form, with ties and ∅);
- `tpp.absent_neutral` (inserting a run of absent frames for one seat changes no term of the other seat and none of that seat's terms outside it);
- `tpp.no_second_backward` (under `priced`, the gradient of L_TPP with respect to E and γ is exactly 0);
- `own.stopped_held`;
- `own.fades_only` (under "only fades" no head output reaches h on a gap step);
- `p3.her_state` (§5.2);
- `p3.kappa_masked`;
- `data.face_zero_is_invalid`;
- `rows.u`; `num.fade_once` (one gap step against 864,000 frames in fp64);
- `mem.reserved`;
- `perf.card_timing` on the real iterator, with the session cache warm, for the stand-alone and hosted run types;
- `host.frozen_head`, `host.marks_causal`, `host.ev_score_finite` (hosted).

---

## 8. Training data and objective

### 8.1 Data and the objective

**Data.**
- The Seamless Interaction `official_split = train`, both people of every interaction, per 100-ms window.
- It is read through the harness's session cache and stream iterator over training/data/loader.py's features, after `inputs.clean`. Only the shapes documented there were used; **no data was opened.**
- Streams per person; lives of 4–40 interactions; gaps by the harness's law, one step each; decimation k ∈ {1, 2, 3}; chunks L = 600 with state carried and detached; a curriculum of single interactions for the first 15 %.
- Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test.
- Similar corpora only through the same extraction.

**Objective.**

L = L_harness + λ_PP · L_TPP + λ_D · L_dist + c_ev · Σ_{t,r} ε̃^r_t

- **L_harness** is the harness's L_total, unchanged:
  - the masked Gaussian NLL of both people's features at τ log-uniform on (0.1, 60] s through line (3);
  - β_VIB · KL with free bits;
  - the mismatched-partner contrast;
  - λ_• · his seat's loss;
  - the K4 terms with shares (0.4, 0.2, 0.4), the word clause at factor 1, and (iii)'s two labelled forms.
- **L_TPP** is §3's exact interval-censored score of both people's change times and marks.
- **L_dist** = the masked Gaussian NLL of each present frame's features given its held code: f̃^r_t ~ 𝒩(L^r ē^r_t, B^r(0)). This is the distortion between changes.
- **c_ev** is the price of a change in nats, on the surrogate ε̃. It is engineering: it sets the overall scale of the change rate, labelled "sets the event scale; how the rate varies between people and moments is learned". Gate levels {0.5, 1, 2}, chosen by Rule A on L_pred.
- λ_PP, λ_D ∈ {0.3, 1, 3} by the gate rule (engineering).

### 8.2 Which gradient reaches the definition of a change (`def_grad`)

- **`priced` (main).** E and γ learn from L_harness, L_dist and c_ev. The definition trades distortion and forecasting against the price, a rate–distortion trade (Ballé, Laparra and Simoncelli, ICLR 2017, from memory). L_TPP reaches only the state and the law, through stop-gradients on ε and u inside it. So the definition is never rewarded for producing changes that are easy to predict, and no second backward is needed.
- **`joint` (reported).** L_TPP's gradient also reaches E and γ: a two-part description length. It is reported with a collapse log (change rate, share of changes at frames whose features moved less than the median), never adopted unless Rule A chooses it on L_pred.

### 8.3 Why this objective makes her state carry what the Principles ask

**No term rewards his expressions.**
- L_TPP and L_dist are likelihoods of both people's records under her model, maximised by calibrated prediction, never by more or fewer changes of his. The survival term charges every expected change that did not come.
- c_ev prices both people's changes equally, as a cost of description; it is not a target.
- No act is generated, scored or chosen. ∅^• is a boundary, never a loss term.

**What the state is made to carry:**
- **Persistence.** h is the only path from a past change to any later forecast, of times, marks or features, and its carry across gaps is scored (§6.2).
- **Timing as state.** L_TPP pays for a state whose law predicts when each person's next change comes and what it will be, scored exactly on the grid. Because every read conditions on s, the state is trained to make "no change yet" informative.
- **Learned, not derived.** All of the following are learned:
  - what a change is (E, γ);
  - how often each person changes;
  - what a change writes and how strongly (ζ, ĥ);
  - the shape of every waiting-time law and of every mark law;
  - how an absence moves her ("moves"), or how fast it fades ("only fades");
  - where the row is drawn on, what his long non-arrival writes.

  The forms (send-on-delta, gated write, log-normal mixture) are stated primitives with no behavioural content.
- **One law for both people.** One E per input type, one γ, one MLP_ℓ with seat outputs.
- **Principle 1.** Continuous features in; no label anywhere. **Principle 2.** No emotion variable; h is unnamed. **Principle 3.** §5. **Principle 6.** No reward term; c_ev and the likelihoods are descriptive.

### 8.4 Recipe, gate, baselines, decision rules

**Recipe.**
- AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0.
- fp32 for the read, the law and line (2); bf16 for E and the MLP bodies.
- B = 128 (B = 96 above 21.5 GiB reserved); checkpoint every 25 steps; one epoch; the K4 phase in the last 20 %; operator rows drawn as the harness draws them.

**Gate** (one-epoch subsample, 1 seed), 16 runs:
- main;
- λ_PP ∈ {0, 3}; λ_D ∈ {0, 3}; c_ev ∈ {0.5, 2};
- `def_grad = joint`;
- `law = rmtpp` (only β, i.e. an exponential hazard with a history rate: the RMTPP-like corner);
- K = 4; `change_def = ek3` (EK3's H\* marks, as the change record under EO3's law; needs H\*, else skipped and labelled);
- `own_code = reading`; κ^∅ = 0.2; `self_nonarrival = on`; `gap_carry = blind`;
- one K4-phase run; lr × 2.

The `nonarrival` row and its clock are drawn inside every run.

**Arm choices.**
- **Rule A** (cells over every singular-evening level, floor level, pull cell and `nonarrival` cell, never pooled; the K4 flip check applied): `def_grad`, `law`, K, c_ev, and `gap_carry` (clocked against blind).
- **Calibration:** `pp_exposure`.
- **Reported only:** `own_code`, `self_nonarrival`, κ^∅.
- **Never by loss:** `p3_form`, `keep_ch`, χ.

**Baselines.**
- **L_pred at 2–30 s** on interactions k ≥ 2: the harness's GRU, Mamba-2 and GDN at ≈ 1 M; EK3 stand-alone; EH1-C; `gap_carry = blind`.
- **Timing: NLL_seq on one frozen record** (E\*'s change record, decimation 1):
  - EO3;
  - EK3's lines trained on E\*'s record (one type per seat, M = 1);
  - the GRU with a cloglog hazard head (EK3's C3);
  - `law = rmtpp`.

  Where H\* exists, the cross cell: EO3's law against EK3's on H\*'s record. This separates the law's contribution from the definition's.
- **Calibration:** discretely rescaled KS per seat, restarted at every boundary.
- **Carry:** Carry_g(τ) per gap decade, beside blind.

**Decision rules (fixed before training).**
1. EO3 earns a first-wave slot if its 2–30-s L_pred is within one seed SD of the best ≈ 1 M baseline, **and** its NLL_seq on E\*'s record beats both EK3-on-E\* and the GRU-hazard by more than the seed spread.
2. The hosted arm (`mark_head = eo3_frozen`) is kept if its feature-row L_pred is within one seed SD of EH1-C's at every level, and its NLL_seq beats EK3's hosted arm on the same record.
3. Otherwise each is a reported diagnostic family. **No operator row is chosen by loss.**

### 8.5 GPU-hours (estimates scaled from EK3 §11 by multiply-adds, without fp64 and without the second backward; not measured)

| Block | Data-centre GPU-h, central (low–high) | Home h at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| phase 0 tests and card timing | 0.3 | 0.4 / 0.5 / 0.6 |
| gate, 16 runs | 5.6 (4.2–7.3) | 7.3 / 9.0 / 11.2 |
| main, 3 seeds | 18.0 (13.5–24) | 23.4 / 28.8 / 36.0 |
| EK3 on E\*'s record, GRU-hazard, `law = rmtpp` (1 seed each) | 12.5 (9–16) | 16.3 / 20.0 / 25.0 |
| `gap_carry = blind` (1 seed) | 6.0 (4.5–8) | 7.8 / 9.6 / 12.0 |
| cross cell on H\* (only if H\* exists) | 6.0 (4.5–8) | 7.8 / 9.6 / 12.0 |
| **all** | **48.4 (36–63)** | **62.9 / 77.4 / 96.8** (≈ 3.2 days at κ 1.6) |
| **lean** (phase 0, gate main + 5 arms, main 1 seed, EK3-on-E\* and GRU-hazard at gate scale, blind at gate scale) | **11.3 (8.4–15)** | **14.7 / 18.1 / 22.6** |
| hosted arm, lean (E\* frozen; EK3's hosted lean with E\* for H\*) | ≈ 11.6 | ≈ 15 / 19 / 23 |

---

## 9. The standing checklist and the settings rows (no switch decided; no default labelled chosen)

### 9.1 G1–G5, H1–H3

- **G1 at "off":** ζ reads h, whether each seat changed, ∅ and the context, never u. The keep flag's D19 part reads his step at t + 0.1 only for later boundaries. **One exception, stated:** the change bit itself is a selection by size (‖u‖ ≥ 1), as EK3's rank selection was.
- **G2–G4:** keep criteria `common` and `own` per `p3_form`, never pooled. `common` means "her channels plus his movement through her body" under `strong` (G4, labelled as CCEN3 ruled).
- **G5 line:**
  - "only moments at a boundary are written, at every level; a change is selected by its size against a learned tolerance, never by which axes moved";
  - "the state is bounded by tanh at every level: at 'off' a singular moment can at most replace the state (ζ = 1, ĥ saturated)". The saturation share is printed on flagged moments (v9's denominator).
- **H1:** ζ sees the present only through the two change bits and ∅. **H2:** the floor's levels span the gap law. **H3:** hold of individual moments is not representable (one state).

### 9.2 Settings rows (placement facts only; every level open)

| Switch or row | Place in EO3 | Levels (none chosen, none default) |
|---|---|---|
| `own.time`: absence flow | ϖ in line (2) | {moves; only fades}, settable live; stance column §6.1 |
| `own.time`: `absence_clock` | κ_u(Δ) in δ and ι; stopped ⇒ held | {raw; warped; stopped} |
| `omission.stings` | `nonarrival` sub-rows (his mark; clock) | off ½; on-present ¼; on-session ¼ |
| `ache.ages` | which clock ages h over an absence: κ_u on gap steps; φ on real elapsed time in session | the code base's rows; placement only |
| `mourn.drains`, `drain_scope`, `partner_maps` | a drain sets h ← h₀ (the population point, not empty); one joint h, so `his only` is **not representable**, labelled; `partner_maps` takes no slot | the code base's rows |
| the singular evening | `innovation_bound` on u in MLP_h's input; `keep_singular` × budget × criterion via the keep gain; `keep.decay` and `keep_vs_floor`: **not representable** (no per-moment storage), labelled | {off; learned; 8; 4; 2}; unset ½, else {99th; 99.9th; 99.99th} |
| `permanence_floor` | φ in line (2), applied once per boundary on elapsed time; half-life, one-month and one-year columns as v9 | {none; 1/week; 1/day; 1/hour} |
| the prior pull | h_∗ ∈ {h₀; 0}; (pull off, floor > 0) fades toward 0, "toward holding nothing", labelled | the joint (pull, floor) row's cells, drawn as v9 draws them |
| Principle 3 | `p3_form` | `strong` live; `complete` booked beside (equal here, labelled); `weak` |
| K4, its readings, shares | his writing changes from the write copy; his targets from full features; whole-seat ∅ factor = the minimum over his covered groups | shares (0.4, 0.2, 0.4); word clause at 1; (iii)'s two forms ½ / ½ |
| ϑ_N | **no site** (no acts) | — |
| `seek.forecast` | guarded routes TP1–TP4 (§9.6) | — |
| erasing or overlaying; `cause_birth`; `write_depth` | erase only (h revised in place); overlay not representable; no place for the other two | — |

### 9.3 K4

- Under a strict reading, his change bits, held code and marks that **write** her state come from the write copy of his features (his E window doubled). ∅^• is scaled by `k4_write` like his changes.
- His L_TPP, L_dist and L_pred targets always come from his full features: predicting him is not crediting him.
- A reading whose test fails is reported "not implemented". Results by reading are never pooled.

### 9.4 No place

`hostile.binds`, `bond.any`, `detach` (∅ releases nothing), `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, `attn.feeds`, K4b, K9/Q36, `send_snippets`, the habit exponents, guests' templates. None has a place in EO3: it has no acts, values, bond variable or partner set. The record's no-place list is kept.

### 9.5 Long-quiet tail

Beyond the training support of in-session quiet spans, the hazard tends to β(h) by construction. The believed chance of his next change then neither falls to 0 nor returns to a population constant. Labelled beside `omission.stings` and `detach`; nothing decided.

### 9.6 `seek.forecast`: routes named, none wired

- **Guard:** no act is generated, scored or chosen. Labelled "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision".
- **TP1:** his law after a counterfactual change of hers injected into line (1).
- **TP2:** line (2) with a change of hers withheld, which moves the timing of ∅^• through his law.
- **TP3:** the hosted read at a context whose change bits of hers are substituted.
- **TP4:** `D19-tpp` evaluated at a substituted record of hers.

Each route is guarded by `guard.tpp_routes` and listed for EO1's registry [P-EO1].

---

## 10. Comparison with existing operations

| Operation | What EO3 does that it cannot | What it does that EO3 cannot |
|---|---|---|
| **Attention / Transformer Hawkes** (Zuo et al., ICML 2020; AttNHP, Yang, Mei and Eisner, ICLR 2022, from memory) | a fixed-size state; a closed-form survival at any elapsed time (no Monte-Carlo integral); constant cost per frame for months of life | direct content-addressed recall of any past change |
| **SSMs (S4, Mamba)** | time enters as the argument of a law, not as a discretisation step. A quiet span is a quantity the read conditions on, not a run of decays. Updates only at learned boundaries | dense per-frame mixing; long linear memory by construction |
| **Linear attention, fast weights, Kalman fast weights** | a likelihood over when and what changes; no time law exists there | associative storage with certainty |
| **LSTM, GRU** | the cell is written only at learned boundaries, whose times and contents are a scored point process read in closed form (the Skip-RNN family lacks that law) | per-frame updates without a definition of change |
| **NTM, DNC** | none of their addressing; EO3 has one state | external memory |
| **The neural Hawkes process** (Mei and Eisner, NeurIPS 2017) | an exact likelihood without sampling the integral; flexible multimodal waiting times; a learned definition of what an event is | a state that flows between events (EK3 is its closed-form, excitatory special case) |
| **RMTPP** (Du et al., KDD 2016, from memory); **FullyNN** (Omi, Ueda and Aihara, NeurIPS 2019) | multimodal, history-dependent hazards with closed-form sampling and moments (RMTPP's is monotone; RMTPP is EO3's `law = rmtpp` corner) | FullyNN: any monotone cumulative hazard, at higher sampling cost |
| **Intensity-free TPP** (Shchur, Biloš and Günnemann, ICLR 2020) | two people as competing risks renewed at every boundary; grid-exact interval censoring; learned events from continuous streams; presence and gap boundaries; hosting and Principle 3 | — EO3 is built on its law |

**Original here:** a point process whose events are the learned moments a learned code leaves its tolerance, scored jointly with the distortion between them. Its state conditions every read on what has not happened, and under the strong form both people's events are defined in her body's coordinates.

---

## 11. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| a point-process likelihood of both people's events, learned | X2 I29 (R54) | L_TPP |
| an event-gated write with learned events | X2 I9 (R35, R39) | line (2)'s b |
| unwriting on omission, his only, as a drawn row | X2 I9 (R35, R39) | ∅^• |
| a hazard read for timing | X3 C3 (R91, R102, R106) | line (3); the GRU-hazard comparator |
| an elapsed-time step; a gap is one step | X3 B7 (R79, R80, R122–R125) | δ_t; one fade per boundary |
| presence as a point of the domain | X3 B8 (R73, R77, R120, R121) | presence boundaries; neutral absence |
| a state-dependent timescale | X1 U6 | the law's latencies from h |
| a store of "when" | X2 I7 (R34, R37, R38, R40) | s and the law |
| learned forgetting hazards | X3 B5 | r̄, φ |
| one law for both people | X3 A8; X2 I2; X1 S2 | one E, γ, MLP_ℓ |
| a population prior plus a per-pair fast part | X3 D4; X2 I5 | h₀ and h |
| births at the population point | X3 B13 | reset to h₀ |
| the map family | X3 B2 | hosted arm |
| reading him through her own generator | X3 A9; X1 R1 | (1s) |
| a multi-horizon likelihood; contrast; sufficiency | X3 D1–D3; X2 I31, I32 | L_harness |

**Primary sources outside the X-files.**
- **Found this round by web search** (titles, venues and abstracts only; nothing downloaded):
  - Shchur, Biloš and Günnemann, "Intensity-Free Learning of Temporal Point Processes", ICLR 2020 (arXiv 1909.12127; LogNormMix);
  - Mei and Eisner, "The Neural Hawkes Process", NeurIPS 2017 (arXiv 1612.09328; continuous-time LSTM cells that decay toward a steady state between events);
  - Zuo et al., "Transformer Hawkes Process", ICML 2020 (PMLR 119);
  - Omi, Ueda and Aihara, NeurIPS 2019 (arXiv 1905.09690; a cumulative-hazard network with an exact likelihood);
  - Åström and Bernhardsson, "Comparison of Riemann and Lebesgue sampling for first order stochastic systems", CDC 2002.
- **From memory:** Du et al. 2016 (RMTPP); Yang, Mei and Eisner 2022 (AttNHP); Campos et al. 2018 (Skip RNN); Ballé, Laparra and Simoncelli 2017; Prentice and Gloeckler 1978; Andersen, Borgan, Gill and Keiding 1993.

**Left out, deliberately:**
- a state that flows between boundaries (that is EK3's, and needs fp64 or a Monte-Carlo integral once the intensity is nonlinear);
- attention over the event history;
- a law of session returns across gaps (it would learn the synthetic law);
- scoring ∅ marks; a size-graded write gain at "off";
- per-person rank thresholds (they fix each person's rate);
- a learned T_e; a truncated shell density for marks;
- any act head, value or reward.

---

## 12. Left open (recorded, nothing decided)

- Whether a rate–distortion definition of change finds structure finer or coarser than EK3's rank-fixed marks is an empirical question for the first run (§8.4, rule 1 and the cross cell).
- c_ev sets the overall event scale. It is engineering under Rule A, and how much the downstream results depend on it is printed, not assumed.
- `complete` and `strong` coincide here. Whether v10 keeps them as separate hosted values for this family is EO1's [P-EO1].
- The hosted arm's 8 learned partitions of the mark are one way to give the map discrete event rows. A continuous mark row in the map is not written here.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
