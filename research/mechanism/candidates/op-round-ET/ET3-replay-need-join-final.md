# ET3: replay's need join final (J-rp-hq·𝒮: replay as the write, tagged by her body written as ES2's step operator, need keying the read and never the write)

## Count and length, first (the equations follow at once)

- **Count: three display lines per setting, each one assignment** (a tuple counts as one, CCER1's R-R1). The state-rule count is printed beside each figure.
  - **Main setting (`second = replay`, need off) = ES5 main = ER4, unchanged:** (1·rp) 128 + (2·rp) 206 + (3·rp) 127 = **461 / 461** (R symbolic / R written; R is not displayed). **The same as the ES5 parent to the token (0 %).** State rules: 3 (membership, u, M).
  - **The join J-rp-hq·𝒮 (`second = replay`, `need = body`):** (1·rp-𝒮) 357 + (2·rp) 206 (byte-identical to the main line) + (3·rp-n) 186 = **749 R symbolic / 828 R written** (R's block +79, CCEN1's footing as ER1 and ES2 use it). **Longer than its ES5 parent J-rp-hq (698 / 777) by +51 tokens (+7.3 % / +6.6 %).** State rules: 4 (membership, u, M, b).
    - Where the +51 sits: +44 in line (1): the body is now ES2's step operator 𝒮, defined once and called twice, so that the absence step runs on the absent frame and the real frame is read with the gap flag off (CCES1 ES5-m3). +7 in line (3): the need port is per read window (W_{d,h}, +2), and the anticipated state uses the real frame's load ℓ(x_t, 0) from the shared operator (+5).
    - CCES3's estimate for the 𝒮 form was ≈ 718 / 797 (+20). The extra 31 tokens display the absence step instead of hiding it in the where-list. **The compact form** writes 𝒮_{Δt^b_t}(b_{t−1}; x_t, 𝟙^gap_t) as ES2's display does and puts the composition in the where-list. It counts 352 in line (1), so 744 / 823. I keep the displayed form, because the gap composition is a state-dependent step and R-N1 asks for it to be displayed. Both forms compute the same function.
  - **Arm: the shared port (W_d not per window), counted:** (3·rp-n1) 181, so **744 / 823** (+46 on ES5's join). It is a nested special case (W_{d,h} ≡ W_d). Its training is not booked (§2.3).
- **Counting convention:** CCEB1's, as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6, with R-R1's state-rule column. Tokens are from CCEH1's `len.py`, copied unchanged from /tmp/claude-0/ES5/ to /tmp/claude-0/ET3/. It reproduces ES5's 313 / 206 / 179 on ES5's own join displays. The count is private and is not evidence. Primitives used by name: matrix product, `softmax^R` (top-R mask, then softmax), `top^u_N` (keep the N largest u; no gradient through membership), nrm, clip, sigmoid, exp, [·]₊, LayerNorm, stated MLPs.

## The three equations

**Main setting (ES5 main, unchanged; ER4 to the token).** ES5 displays (1·rp), (2·rp) and (3·rp), and they are not repeated here. Line (2·rp) is reprinted below because the join uses it byte for byte.

**The join J-rp-hq·𝒮.**

$$
\textbf{(1·rp-𝒮) tagged store and body}\qquad \big(\mathcal I_t,\,b_t\big)=\Big(\operatorname{top}^{\,u_t}_{N}\big(\mathcal I_{t-1}\cup\mathcal C_t\big),\ \mathcal S_{\delta t_t}\big(\mathcal S_{\Delta^{\varnothing}_t}(b_{t-1};\,x_\varnothing,\,1);\,x_t,\,0\big)\Big),\quad j=\big(k_j,\,\zeta_j,\,h_j,\,a_j,\,y_j,\,m_j,\,\varsigma_j,\,\pi_j\big),\quad k_j=\mathrm{nrm}\big(\Theta_K[\,c^{w}_j;\,e_{h_j}\,]\big),\quad \zeta_j=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}[\,z_{t_j};\,b_{t_j}\,]\big),\quad u_{j,t}=\gamma_u^{\,\delta t_t}\,u_{j,t-1}+\pi_j\,\chi_{t,j},\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(k(x)+\ell(x,\gamma))},\ b^\ast=k(x)\oslash\big(k(x)+\ell(x,\gamma)\big),\quad \big(k(x),\,\ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_k\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(v)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(v)},\quad x_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2·rp) replay write}\qquad M^p_t=M^p_0+\operatorname{clip}\Big(\bar M^p_t-M^p_0+\frac{\eta^p_t}{\max(1,\|\varsigma_t\|_\infty)}\sum_{j}\chi_{t,j}\,\big(\varsigma_j\odot m^p_j\odot(y^p_j-\bar M^p_t\phi_j)\big)\phi_j^{\top},\,-\beta,\,\beta\Big),\quad \chi_{t,j}=\rho_t\operatorname{softmax}^{R}_{j\in\mathcal I_{t-1}\cup\mathcal C_t\cup\{\varnothing\}}\big(s_\chi\,\hat q_t^{\top}k_j+\zeta_j^{\top}A\,\zeta_t+\alpha_{h_j}(a_j)+\log\pi_j\big),\quad \phi_j=\mathrm{nrm}\big(\Theta_\phi[\,k_j;\,\zeta_j\,]\big),\quad \bar M^p_t=M^p_0+\min\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(M^p_{t-1}-M^p_0)
$$

$$
\textbf{(3·rp-n) need-keyed read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[M^p_t\,\mathrm{nrm}\big(\Theta_\phi[\,\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,]+W_{d,h}\,\hat d_t);\,\zeta_t\,]\big)\Big]_{p,\,h=1}^{7},\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(x_t,0)}\big]_+,\quad \zeta_t=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}[\,z_t;\,b_t\,]\big),\quad z_t=o^{\circ}_{t-1}\big|_{\hat d=0}
$$

### The count table

| Line | ES5 J-rp-hq (parent) | **ET3 J-rp-hq·𝒮** | What changed |
|---|---|---|---|
| (1) | 313 | **357** | +44: ES2's 𝒮 defined once; body = 𝒮 at the real frame (γ = 0) after 𝒮 over the absence on the absent frame x_∅ (γ = 1) |
| (2) | 206 | **206** | none (byte-identical to ES5 and ER4) |
| (3) | 179 | **186** | +7: W_{d,h} per read window (+2); ℓ(x_t, 0) written through the shared operator (+5) |
| **total** | **698 / 777** | **749 / 828** | **longer, +51 (+7.3 % R sym. / +6.6 % R wr.)** |
| state rules | 4 | 4 | membership, u, M, b |
| arm: shared port | — | 744 / 823 | (3·rp-n1) 181 |
| compact body display | — | 744 / 823 | line (1) at 352; the same function |
| main setting | 461 / 461 | **461 / 461** | identical |

### Where-list (ES5's holds item for item except where marked ▲)

**Symbols.** ζ is the tag; β is the clip box; α_h(a) is the bin-and-age logit; τ is only the forecast horizon (ES5). ▲ **𝒮_Δ(b; x, γ)** is ES2's step operator with ES2's parametrisation (MLP_k, MLP_ℓ, the rate map, r_lo, r_b), renamed to this slot's letters: ES2's h is b here (h_j is an item's bin), ES2's ρ is Λ (ρ_t is replay mass), ES2's τ_a is T_a. **No other difference.** `nest.body_shared`: [P-ES5]'s body step equals [P-ES2]'s her-seat step on the same inputs and parameters. It is bit for bit on frames without a gap and within 10⁻⁶ relative on gap frames, because ES2 composes the two affine steps into one coefficient pair while this slot applies them in sequence.

**Persons, maps, items, store, replay, read.** As ES5 (where-list, "Persons and maps" to "Read"). Unchanged: N = 4,096, R = 16, γ_u, the version stamp, ρ_t on gap sub-steps, z_t as her need-free read at t − 1.

**▲ The body (join only; ES2's (1·h) for her seat).**
- b_t ∈ (0, 1)⁸, fp32. x_t = [ĝ°_t; ĝ•_t] ∈ ℝ²⁶⁰ through v10's readings cache (strong and complete rows; the weak row as ES2 books it).
- **x_∅ = 0 ∈ ℝ²⁶⁰ is the absent frame:** both halves with masks 0, as at ES2's and ER1's birth.
- **Δ^∅_t = 𝟙^gap_t · κ_u(Δ_t) · (1 − 𝟙^held_u):** the clocked absence on the first real frame after a gap under "moves"; 0 under "only fades" and on every frame without a gap. 𝒮₀ is the identity and is implemented as a masked branch, so frames without a gap are bit-exact.
- δt_t = 0.1 s on a real frame (ES5's lived time). **The real frame is always read with γ = 0** (CCES1 ES5-m3; ES2 §3.4).
- MLP_k: 260 → 128 GELU → 8 (intake). MLP_ℓ: 261 → 128 GELU → 8 (load; reads γ). Λ bounds the rates in [1/172,800, 1] s⁻¹ (engineering; a speed bound, not a floor level). Initialisation: ES2's (time constants log-uniform on 30 s – 1 h).
- Birth: b ← b*(x_∅, 1). No gradient crosses a birth, and there is no reset at a new partner.
- **The body's rates read x and γ only, never b, d̂, θ, T_a, W_{d,h} or any read** (X2 I23).
- **The need port.** θ = ξ_max σ(θ̃) ∈ (0, 0.9)⁸. T_a = 60 s · σ(T̃_a). ▲ **W_{d,h} ∈ ℝ^{64×8} per read window h = 1…7** (§2.3). d̂_t ∈ [0, 0.9)⁸ is exactly 0 on every variable at or above its level at the horizon. ℓ(x_t, 0) is the real frame's load.
- The ramp's backward is ES5's straight-through σ(β_s u), β_s = 20, with an exact forward. On this angle d̂ is a linear ramp, not ES2's L⁴ drive, so the surrogate's reach is the e^{−β_s d} that ES2 claimed and CCES1 found false only for the drive (CCES2 §2.4). `rp.surrogate_reach` prints it per variable.
- **z_t = o°_{t−1}|_{d̂=0}** is an efference copy of the read (X2 I24), and the only read quantity anything carried ever sees.

### In words

- She keeps a small map per person: "for a moment like this, in a state like this, this far ahead, what that person did". **The map changes only by replay.** Each frame a learned query picks up to sixteen lived moments, some just lived and some minutes old. Each one corrects the map toward what actually followed it, under a key that carries the state she was in when it began.
- In the join, that state includes her body: eight unnamed slow numbers that fill and drain at learned rates read from both people through her own body. The body is the same law as the satiable body family's (ES2's operator, one parametrisation). Over an absence it moves toward the absent world's balance, or it is held, as the operator's absence row says. The first real frame afterwards is read as an ordinary frame.
- **Her need is the part of each number that will be short of its learned level shortly. It changes only how she reads her map, in a direction learned separately for each forecast window.** It never chooses a moment to write and never enters a write. When nothing is short, her read is exactly the read with no need, whatever she needed before.
- Her body's level (not its lack) helps choose which moments are replayed. That is a recorded placement at `ache.ages`'s place, with two lesions booked and nothing chosen (§4).
- Nothing names a situation, a behaviour, a feeling, a kind of moment or a timescale that matters.

---

Designer ET3, round ET, 2026-12-22, under the operator decision of 2026-12-21. Slot: the ET3 row of op-round-ET/00-brief.md (deepens ES5; reads ES2 for 𝒮).

**Read:** op-round-ET/00-brief.md (its Rules for a design followed as written); problem-core-operation.md (both decisions; the 2026-12-21 one last); brief.md at the repository root (there is no research/mechanism/brief.md); report.md's summary, the open list's context notes for rounds ER and ES, and Report 144; critic-CCES1.md (count table, checks table, §5, §7, slots), critic-CCES2.md (§0, §1.2–§1.4, §2.4, §3, §6, slots), critic-CCES3.md (§0, §2 checklist, §3.2, §3.6 table G, §4, §6, slots, §9); ES5 in full; ES2 (count, lines, where-list, §3, §10); ES1 (v10.4-2, -3, -4, -6, §2.4); EP1's `map_step` (v10.1, for §3's data-flow proof). **No data was opened.** training/data/README.md and loader.py were not reopened, because the shapes are v10's as ES5 and ES2 quote them.

**Private checks** in /tmp/claude-0/ET3/, **not evidence:** `len.py` on et3.md and compact.md (the counts above); the price arithmetic of §9.

**Primary source read this round:** Mattar, M. G. & Daw, N. D. (2018), *Prioritized memory access explains planning and hippocampal replay*, Nature Neuroscience 21, 1609–1617 (doi 10.1038/s41593-018-0232-z). Read from the authors' copy at princeton.edu/~ndaw/md18.pdf; pages as cited in §1.3. Nothing else was downloaded.

---

## 1. What this file finalises, and why this form

### 1.1 The join on the body's own step operator (CCES2 §6, CCES3 §6.2)
ES5's (1·rp-b) wrote ER1's body inline. ES2 later defined the same body as an operator 𝒮 and changed its gap handling. Here the join's body **is** ES2's 𝒮 with ES2's parametrisation. In a set that holds both [P-ES2] and [P-ES5], the two families then run one body law, though with two parameter copies: each family trains its own body (labelled, not repaired; CCES3 §6.2). `nest.body_shared` checks the law. ET2 writes the body in parallel, and if ET2 changes 𝒮's parametrisation, [P-ES5] follows ET2's form (interface item V-3).

### 1.2 The refusal of a need-biased selection stands (CCES3 ruling 1, CCES2 §6)
ES5 §1.2 holds unchanged: five reasons and three tried escape forms. The decisive reason is that under a need-biased selection the need's pull outlives the need, because it is stored in the map. Nothing in this round reopens it.

### 1.3 Mattar and Daw's "need", cited by page (CCES3 provenance; CCES1 ES5-m4)
- p. 1609 (abstract and introduction): the utility of a memory access "is shown to be the product of two terms: a gain term that prioritizes states behind the agent when an unexpected outcome is encountered and a need term that prioritizes states ahead of the agent that are imminently relevant."
- p. 1610 (Fig. 1g caption): "The need term for a particular target state corresponds to its expected future occupancy, measuring how imminently and how often reward gains can be harvested there."
- p. 1611 (Results): the need term "quantifies the number of times the agent is expected to harvest the gain by visiting the target state in the future. Here earlier visits are weighted more heavily than later visits due to temporal discounting."
- Methods, "Need term", Eq. 6 (p. 10 of the authors' copy): Need(s_k) = Σ_i γ^i δ_{S_{t+i}, s_k}, "estimated by the SR", that is, the agent's-state row of (I − γT)⁻¹. Eq. 4–5 give EVB = Gain × Need.
- **So the note ES5 wrote from memory is now cited:** their "need" is discounted expected future occupancy, a successor-representation quantity. It is not a homeostatic deficit. ER4's tag congruence ζ_jᵀAζ_t is the learned analogue of their need. The body's lack d̂ is a different object under the same English word, and it acts only on the read (§2). Their gain term (a policy-change value) has no analogue here (Principle 6; G1).

---

## 2. The need port: initialisation, per-window form, labels

### 2.1 W_{d,h}'s initialisation (CCES2 ES5-T1)
The body's only gradient path is W_{d,h} d̂ in the read query (the tags are under sg). At W = 0 the body gets no gradient, and the ×10 body rate multiplies zero. **Pre-registered (engineering, never chosen by loss): W_{d,h} entries 𝒩(0, 1/8), independent across h.** With d̂ ≤ 0.9 per coordinate this gives ‖W_{d,h}d̂‖ ≲ 0.9 at init. That is a visible tilt of the pre-norm query, still small against Θ_Q's output (LeCun-scaled on 512 + 16 inputs). At init θ = 0.45 sits below b* = ½. With T_a = 30 s and load time constants between 30 s and 1 h, the anticipated level b ⊙ e^{−T_aℓ} falls below θ on a share of frames, so d̂ ≠ 0 there and both W and the body get gradient from step 0. `rp.body_grad_share` is logged from step 0, and `rp.need_active_share` (the share of frames with d̂ ≠ 0 per variable) is logged from step 0. Both are read by nothing.

### 2.2 Proposition 3 holds per window
W_{d,h}·(+0.0) = ±0.0 for finite W, and adding a signed zero to a finite number returns it unchanged, so at d̂ = 0 every window's read equals the need-free twin's bit for bit. ES5's proof holds per h.

### 2.3 Per read window or shared (CCES1's ET5 slot question), decided as design, counted
- **Main: per window** (W_{d,h}, 3,584 parameters, +2 tokens). The seven windows forecast 2 to 30 s ahead, and T_a ≤ 60 s anticipates load over a comparable range. A lack that bears on the next two seconds need not bear on the next half minute in the same direction. Θ_Q already reads e_h, but a shared W_d adds the same vector to each window's pre-norm query, so the direction of the tilt cannot differ by horizon. Per-window removes that constraint at a cost of 3,072 parameters.
- **Arm: shared** (W_d, 744 / 823), a nested special case. It is **not booked as a training cell**: it is a parametrisation of this slot, not a contrast anyone needs, and it is chosen here by the argument above, not by loss. If the operator's set wants it, it costs one gate cell (≈ 1.2 data-centre GPU-h).
- Every proposition holds in both forms.

### 2.4 The untied-tilt label and its prediction (CCES3 ruling 2)
- **Label, printed beside every join result:** "need tilts the read key in a learned direction per forecast window; nothing ties that direction to what fills her (no analogue of ES2's full-step tie); ER1's and ES2's drive-reduction valuation is not used here. 'Hunger makes food cues salient' is learnable, not structural."
- **Prediction, written before any run (not evidence):** if the tilt carries satisfier content, the need-free twin loses most on unsatiated frames whose forecast targets resemble the body's intake. Operationally, rank unsatiated validation frames by the cosine between the target window's realised features (through x's map) and ∇_x k(x) summed over the lacking variables. The twin's NLL gap is then larger in the top quintile than in the bottom quintile. `rp.tilt_satisfier` prints this, read by nothing. A null is reported as "the tilt carries no satisfier content on Seamless".

---

## 3. Propositions on ES2's step operator, with the narrowed premise

Write ν = (θ, T_a, W_{d,·}) for the need's parameters.

### 3.1 The premise, narrowed (CCES1 ES5-m1)
ES5 worded it as "v10's contexts read no output of the read". That is false: `build_x` reads `kb` (the block masses of a read at t − 1) and `kp` (the read key). **What Proposition 2 needs is narrower, and it holds:**

> **(P-ctx)** No input of `build_x`, `build_xw`, `read_key`, `keep.flag`, `trk.update`, `nrm.update`, the rate heads (λ, η, q̂), `second.write`, `second.gap_substep`, `hosted.step` or `ring.update_fields` is formed from the **need-keyed** output of `mread` or from ν. The block masses `kb` are formed from the need-free read.

**Input-stream clause (added):** Propositions 2 and 3 are statements about the operation **for a given input stream**. On this slot `acts_allowed = False`, and on Seamless the stream is the recording (teacher-forced), so it is fixed exactly. With acts on (not this slot), or live wherever anything rendered is formed from the need-keyed read, her rendered output can change what he does and so her later inputs. **The need then reaches her writes through lived frames.** This is the realised route (data, not a parameter path; ϑ_N's class), and Proposition 2 does not cover it.

### 3.2 (P-ctx) proved on the map host (CCES2 O-9: `rp.ctx_read_free` as a host certificate)
This is a data-flow argument over `map_step` as filed (EP1 v10.1, with v10.4's gap sub-step before it), with `second = replay`. Each carried field of `st1` and the outputs it reads:

| Carried field (st1) | Formed from | ν or the need-keyed read? |
|---|---|---|
| Z1 (store, u, M, b, z_prev) | `second.write(Zb, wr, H, nrm, …)`; z_prev ← need-free o0 (host stores it after `mread`, item V-6) | no: write reads χ, η, λ, ρ, y, m, ς, φ (ES5 Prop. 2); o0 is computed at d̂ = 0 |
| Zb (gap sub-step) | `second.gap_substep(Z, gap, Δ, Δt^clock, budget)` | no: decay, replay with the pre-gap query and tag, 𝒮 on x_∅ |
| cz, E | `forget`'s per-frame decay; write | no |
| ring | `ring.append(ctx = hd.c16, hw.c16, x_birth(aux), rd_birth(rd))`, `update_fields(wr)` | no: hd = heads(mlp(x)), x from `build_x` (below) |
| xr | `key.ring(xr, hd, inp, dt)` | no |
| k (kp at t + 1) | `read_key(hd, rd, Z1, aux, hs)` | no: reads the map state Z1 (ν-free by induction) and hd |
| wlog | `hw` from `build_xw` | no |
| rt (λ, η, q̂) | `rates(hd)` | no |
| **kb** | `W.read(Z1, k, …)` | **no, under the binding in item V-6:** with `second = replay`, `W.read` returns the **need-free** read o0 and its block masses; the need-keyed read enters only Π[2] → cd → (μ, σ²) |
| trk | `trk.update(stats(Z2, wr, …), hd.mu01, rd)` | no: hd.mu01 is the heads' 0.1-s forecast, not the decoder's μ |
| nrm | `nrm.update(zs, zo, wr, aux, dt, lv, k)` | no |
| aux, hs | `aux_step(f, v, rd, wr, …)`; `hosted.step(f, v, rd, dt)`; `acts.act(cd_her)` **only if `cfg.acts`**, refused at configuration (`acts_allowed = False`) | no |

Induction: at birth the state is ν-free. If st_{t−1} is ν-free, then x, hd, k, kb, rt, wr and the keep flag at t are ν-free, the write is ν-free (ES5 Proposition 2), and so st_t is ν-free. The only ν-dependent quantities, the need-keyed o, cd_her, cd_his, μ and σ², are outputs. ∎

**The certificate is a value test, not a tangent trace** (CCES1 ES1-S1: forward derivatives are zero through top-R, top-N and the keep threshold, so a jvp would pass vacuously). `rp.ctx_read_free` perturbs ν (θ, T_a, every W_{d,h}, and W ≡ 0) and the need-keyed read's output, re-runs a chunk, and asserts that every field of st1 and every carried store field is bit-identical, in both gradient modes. It is a v10.5 map-host group test (item V-6).

### 3.3 Propositions (ES5's, restated on 𝒮)
- **Proposition 2 (writes are need-blind, for every parameter value).** For every value of the parameters other than ν and every **given** input stream, the trajectories of 𝓘, u, χ, M and b do not depend on ν. The proof is ES5's induction, with (P-ctx) as proved in §3.2 and 𝒮 reading x, x_∅ and γ only.
- **Proposition 2′ (new: the body's reach into writes, by lesion).** Under **L-b** (§4.2: ζ formed from z alone on both sides of every use), the trajectories of 𝓘, u, χ and M do not depend on the body's parameters (MLP_k, MLP_ℓ) or on b at all. *Proof:* under L-b the body enters only d̂, which by (P-ctx) reaches outputs only; z is computed with ζ_t free of b. ∎
- **Proposition 3 (satiation exact, with history).** At any frame where d̂_t = 0, her read for every window equals the need-free twin's bit for bit, whatever d̂ was before. This is ES5's proof, per window (§2.2).
- **Proposition 4 (bounded tilt).** ‖W_{d,h}d̂_t‖₂ < 0.9·√8·max_h‖W_{d,h}‖₂. The read stays M times a unit vector.
- **Proposition 5 (the body on 𝒮).** b ∈ (0, 1)⁸ for any durations and rates, and 𝒮_Δ ∘ 𝒮_{Δ'} = 𝒮_{Δ+Δ'} at equal (x, γ) (convex combination; exponents add). The absence step and the real step use different (x, γ), so they compose as two affine maps (ES2's coefficient pair).
- **Proposition 1 (non-expansive at a fixed selection):** ES5 §3.2 holds unchanged.

---

## 4. The level, not the lack; `ache.ages` recorded as a fact (CCES1 ES5-m2; CCES3 ruling 3)

### 4.1 The label (CCES1 ES5-m2)
Printed beside the join: "**writes read her body's level, never its lack; the selection may learn a function of the level that tracks the lack for the trained levels; Proposition 2 is invariance in the need's parameters, not independence of what selection learns.**"

**Probe `rp.level_lack_r2`** (validation, read by nothing). Take χ's body component, the logit ζ_jᵀAζ_t minus the same logit under L-bχ, averaged over the R selected items. Regress it on d̂_t and, separately, on b_t, and print both R² per checkpoint.

### 4.2 A correction to ES5's lesion, and the lesion ladder (new)
ES5 defined L-bχ as "the body's part of the **present** tag zeroed in χ only". That leaves the body in the selection twice:
- (i) **the item's tag** ζ_j = nrm(W_ζ sg[z_{t_j}; b_{t_j}]) still carries her body at the item's birth, so ζ_jᵀAζ_t still reads her body history;
- (ii) **z_t**, the tag source, is her need-free read, and that read is keyed through a tag that contains b_t.

So ES5's wording "L-bχ removes the body from selection" is false. The repaired cells, all booked in every set that holds the join, all printed beside every join result, and **none adopted by Rule A or by any loss**:

| Cell | Definition | What it removes |
|---|---|---|
| **join** | as displayed | nothing |
| **L-bχ** (repaired) | in χ only, ζ^χ_j = nrm(W_ζ sg[z_{t_j}; 0]) and ζ^χ_t = nrm(W_ζ sg[z_t; 0]); φ and the read keep the full tags | the body's **direct** paths into selection and retention (both sides). Still present: the indirect path through z, and the body as an item's write address |
| **L-b** (new) | the body zeroed in every tag (ζ from z alone everywhere); the need port kept | **every** path from the body into writes (Proposition 2′); the body reaches only the need-keyed read |
| need-free twin | W_{d,h} ≡ 0 (run twice: body at init, body copied from the trained join, as ES5) | the need |
| ES5 main | L-b and W ≡ 0 | body and need |

The address-only form CCES3 offered (body in φ and the read key, not in χ) is the repaired L-bχ. It stays a cell and is not made main: which form is main is this owner's engineering, and I keep the filed join as main so that the comparison with ES5 is to the token. Both are printed.

Tests: `rp.lbchi_direct_free` (under L-bχ, perturbing b_{t_j} in stored items and b_t changes χ only through z; with z frozen, χ, u and membership are bit-identical) and `rp.lb_body_free` (Proposition 2′: under L-b, perturbing MLP_k and MLP_ℓ leaves 𝓘, u, χ and M bit-identical).

### 4.3 The `ache.ages` row for [P-ES5] (CCES3 ruling 3's wording, amended only for the repaired lesion)
> "**placement fact:** in the join, how long her body has stayed at a level (not its lack, which reads θ) changes which moments are replayed and so her map; this is where such a structure would be learned; it is not a row, and no level of `ache.ages` is set; L-bχ removes its direct path (both tags in the selection), L-b removes every path; both are booked, printed beside every join result, and never adopted by Rule A."

In the main setting `ache.ages` has no place. **The duration of a lack is read nowhere.** d̂ reads the present anticipated lack, and by Proposition 2 no trace of the lack itself (as distinct from the level) is kept. A loss-chosen removal or retention of the body in χ would be a loss-chosen answer at an operator switch's place. That is why no cell of §4.2 is ever adopted.

---

## 5. Across gaps (labelled "synthetic gap law: shape in Δt set by construction; only the carry is scored")

**Order on a gap frame (fixed):** under the host branch on `sch.any_gap[t]`, `SecondBase.gap_substep(st, gap, Δ, Δt^clock, budget)` (item V-1) runs **before** the frame step:
1. the map decays, exact in Δt;
2. replay over the absence, only if the `gap_replay` budget is above 0. One write of mass ρ = b_gap σ(a_g + b_g log(Δt^clock + 0.01 s)), with items chosen by her last pre-gap query and tag (body included: replay over the absence reads her last pre-gap state);
3. **the body's absence step on the absent frame:** b ← 𝒮_{Δ^∅}(b; x_∅, 1). Under "only fades" Δ^∅ = 0 and the step is the identity (CCES1 ES5-m3 repaired: ES5 relaxed toward the last pre-gap frame's balance);
4. the store is held: no item enters or leaves, use does not decay, ages advance by the real Δt.

Then the frame step runs on the first real frame with its input, **its body step at γ = 0**, and its write. Test `rp.gap_substep_equal`: the sub-step plus the frame equals the unfolded two-step sequence. **New:** `rp.gap_real_frame_equal`: the first real frame's body rates (k, ℓ) and its items equal those of the same frame with no gap before it, bit for bit; only b differs (ES2's `allo.gap_substep`).

The joint draw of the absence flow and `gap_replay` is as ES5 §4: (only fades, 0) and (moves, > 0) are drawn at equal shares; the two other cells are printed n.r. and never drawn. The body follows the same draw. Labels beside `own.time`: ES5's, plus "under 'moves' the body relaxes toward the absent frame's balance b*(x_∅, 1); what an absence does to load is learned only on synthetic gaps".

---

## 6. Training-side items

- **Data.** The Seamless Interaction train split through training/data/loader.py as 100-ms windows of both people. Each person has 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9 with f0 NaN where unvoiced, log(1 + `stt_word_emits`)), plus `face_present`, Δt and gap flags, and the life's reset. Voice comes from the one offline-cleaned stage (V2 rule as v10.5 fixes it). A life is 4–40 chained interactions of the same pair under the synthetic gap law (labelled). Seat 0 is "her". Turn labels are never inputs. Validation and test use `eval_disjoint`. Similar real dyadic data enters only through the same pipeline; none is booked. **No data was opened.**
- **Objective.** L_total = v10's per-horizon masked Gaussian NLL of both people's future features over seven windows through (3·rp-n), the VIB term, and the K4 terms at (0.4, 0.2, 0.4), with the word clause at factor 1 and (iii)'s two labelled forms. **Nothing else:** no replay loss, no body loss, no drive, no reward, and no term that rewards his expressions. His frames are targets scored symmetrically with hers.
- **Why it makes her state carry what brief.md asks.**
  - Principle 2: the only path from a pair's history beyond the context into her forecasts is M, and M is written only by replay. The likelihood pays the selection, the tag, the rates, retention and the body's rates (through the need port). The body is innate only in form (bounded, two learned rates, a learned level each); what fills or drains it is learned and unnamed.
  - Principle 6: the need is satiable by construction and history-exact (Proposition 3). It keys a read only and never selects, writes or scores (Proposition 2).
  - Principle 10: replay is the core's write, paid by one likelihood.
  - Brief S0: her anticipated lack forms part of the query over her memory, per window.
- **Optimiser groups** (CCES2 O-7; engineering, pre-registered, never by loss). Host context network ×0.1 with a warm start from the anchor checkpoint (ES5 §5.2). Body group {MLP_k, MLP_ℓ, θ̃, T̃_a, W_{d,·}} at ×10 with **Adam ε = 10⁻¹² (ES2's value, so one body law also has one optimiser constant)**. ES2's λ_b rule applies to the ×10 (if the median update ratio at the 20 % gate is below 0.1 of the read's, rerun the gate at ×100 and print both).
- **Host-context label (CCES2 ES5-T2):** "ES5's host context runs at ×0.1 from the anchor checkpoint; its anchor-relative results are against that host, not the anchor's own run". The age-0 corner and uniform replay use the same host schedule.
- **Iterator margin under `fair.same_inputs`** (CCES2 ES5-T3, O-9). The margin is **achieved by moving chunk boundaries, never gaps,** so the synthetic gap law is untouched. When a gap would fall in the last 100 frames of a chunk, the chunk ends just before that frame and is padded to L = 600 with frames marked `inp.pad`. Every family treats `pad` as the identity on its state (`tree_where(pad, st_prev, st_new)`: no write, no loss, no tracker step). Expected padding ≈ (100/3,000) × 50/600 ≈ 0.3 % of frames.
  - **In any set holding [P-ES5] the margin applies to every family of the set.** `fair.same_inputs` hashes the chunk boundaries, and `nest.v17_1` is defined at margin off.
  - Label: "the chunk placement differs between sets with and without replay; a family's results are comparable only within one placement".
  - Tests: `iter.gap_margin` (histogram of post-gap frames), `iter.pad_identity` (a padded frame leaves every family's state bit-identical).
- **Stale latents, store under checkpointing, overwrite log:** ES5 §5.1–5.2 hold (`rp.recompute_equal`, `rp.key_drift` with its 0.05 threshold printed, the version stamps).
- **Alive conditions (per variable, pre-registered, printed, never decided):** ES5's three (satiated share in (1 %, 99 %); body-group gradient share > 10⁻³; time constant inside the bounds on ≥ 1 % of frames), plus `rp.need_active_share` from step 0. A failing variable is printed "not alive on Seamless"; nothing is cut.

---

## 7. Shapes, parameters, state, cost

- **Inputs per stream per frame:** v10's host inputs; the writer record (≤ 14 items: c^w 512 fp16, y, m, ς 130 each, n); `wr.z` (455 fp16); `wr.b` (8 fp32); ĝ° and ĝ• (2 × 130, readings cache); `inp.gap`, `inp.Delta`, `inp.pad`.
- **Outputs:** (μ, σ²) of both people × 7 windows; o^r [2, 910].
- **Parameters:** ES5's main 189,432; the join adds MLP_k 34,440, MLP_ℓ 34,568, θ 8, T_a 8, **W_{d,·} 3,584** (ES5: 512), W_ζ +128, for a total of **262,168 ≈ 0.26 M**. The trained total with v10's shared parts is ≈ 1.02–1.22 M.
- **State per stream:** M 8,320 fp32; the store 4,096 × 3,093 B ≈ 12.1 MB; the z ring 0.55 MB; b 8 fp32.
- **Cost per frame** (B = 1, forward MACs): ES5's ≈ 2.0 M (the per-window port adds 7 × 512 MAC, negligible). The second 𝒮 call runs on gap frames only (≈ 2 % of frames, ≈ 0.07 M each).

---

## 8. Forward pass (≤ 30 lines; shapes; v10.5 `SecondBase`)

```python
class Replay(SecondBase):                                                   # second='replay'; acts_allowed=False; cfg.need: join on
    keep_lag, needs_reading, body = 'buffer', False, BodyS                 # BodyS: ES2's S, one class shared with [P-ES2] (nest.body_shared)
    def prepass(self, ch, st, W, cfg):                                      # once per chunk: re-key stored items under current theta
        k = nrm_(self.ThK(cat(st.cw.float(), self.e[st.h]))); zt = self.tags(st.z.float(), st.b, cfg)
        return st.replace(k=k, zeta=zt, phi=nrm_(self.Thp(cat(k, zt.full))))   # [B,N,64]; zt.full / zt.chi differ only under L-b-chi
    def tags(self, z, b, cfg):                                               # full tag and selection tag; lesions zero b (sec. 4.2)
        bf = b*(cfg.lesion != 'Lb') if cfg.need else None; f = lambda bb: nrm_(self.Wz(cat(z, bb) if cfg.need else z)); return Tags(full=f(bf), chi=f(bf*(cfg.lesion != 'Lbchi') if cfg.need else None))
    def rates(self, hd, cfg, u): c = hd.c[:, 0]; return Rates(lam=softplus(self.ThL(c)), eta=sigmoid(self.a_eta(c)), q=nrm_(self.ThR(c)))
    def gap_substep(self, Z, gap, Delta, dt_clock, budget, cfg, u):          # v10.5 gap hook; before the frame step (sec. 5)
        a = minimum(exp(-Z.rt.lam*cfg.dt_learned(Delta)), exp(-cfg.r_min(u)*Delta)) if cfg.pull_on(u) else 1.
        Z = Z.replace(M=self.M0 + a[..., None]*(Z.M - self.M0), age=Z.age + Delta)
        rho = gap*budget*sigmoid(self.ag + self.bg*log(dt_clock + .01))     # 0 at budget 0 (joint draw with the flow)
        Z = self.replay(Z, Z.rt, rho, new=None, lived=0., cfg=cfg) if cfg.gap_budget_on else Z; d0 = cfg.kappa(Delta)*cfg.flow_moves(u)*gap   # Delta^empty
        return Z.replace(b=where(d0 > 0, self.body.step(Z.b, self.body.x_empty, 1., d0), Z.b)) if cfg.need else Z   # absent frame, gamma=1
    def write(self, Z, wr, H, nrm, cfg, u, bucket):                         # living is replay at age 0
        if cfg.need: Z = Z.replace(b=self.body.step(Z.b, H.ghat, 0., 0.1), l=self.body.load(H.ghat, 0.))   # real frame, gamma=0
        Z = self.replay(Z, Z.rt, rho=1., new=self.items(wr, Z, cfg, u), lived=1., cfg=cfg)  # items carry z, b at birth; stamp
        return Z.evict(N=4096, by='u', tie='younger', log=Z.ovlog), None
    def replay(self, Z, rt, rho, new, lived, cfg):
        C = Z.items.cat(new) if new is not None else Z.items; tg = self.tags(Z.z_prev, Z.b, cfg)
        lg = self.s*ein(C.k, rt.q) + ein(C.zeta.chi, tg.chi @ self.A.T) + self.alpha(C.h, C.age) + log(C.pi)
        idx, chi = topR_softmax_null(lg, R=16, a0=self.alpha0); chi = rho*chi                  # [B,16]; sum <= rho
        ph, y, w = C.phi.at(idx), C.y.at(idx), C.msig.at(idx); s = maximum(1., C.sig.at(idx).amax((-1, -2)))
        e = (w/s[:, None, None])*(y - ein(Z.M, ph))                          # [B,16,130]
        M = self.M0 + clip_elem(Z.M - self.M0 + rt.eta_rows[:, :, None]*ein(chi, e, ph), self.beta)   # (2·rp)
        return Z.replace(M=M, items=C.replace(u=C.u*self.gamma_u**lived + scatter(idx, C.pi.at(idx)*chi)))
    def mread(self, Z, q, cfg):                                             # (3·rp-n); q [B,7,64] pre-norm Theta_Q output
        zt = bc(self.tags(Z.z_prev, Z.b, cfg).full, q); o0 = ein(Z.M, nrm_(self.Thp(cat(nrm_(q), zt))))   # need-free read
        d = ramp_st(self.theta - Z.b*exp(-self.Ta*Z.l), beta_s=20.) if cfg.need else None   # [B,8]; exact forward, surrogate backward
        return (ein(Z.M, nrm_(self.Thp(cat(nrm_(q + ein(self.Wd, d)), zt)))) if cfg.need else o0), o0   # Wd [7,64,8]: per window
```

**Notes.** The host stores z_prev ← sg(her half of o0) through `after_read` (item V-6) and binds `W.read` to o0, so that `kb` is need-free. `self.body` is ES2's 𝒮 class (`step(b, x, γ, Δ)`, `load(x, γ)`, `rest()`, `x_empty`). Every Python branch is on a run-level flag; per-stream choices are masks. The pass is 30 lines from `class` to the last `return`.

---

## 9. Price, memory, and the profile plan that narrows it

### 9.1 κ̂ (CCEQ2's footing; CCES2's figures)
J-rp-hq·𝒮: L 0.50, T 0.26, W 0.19, other 0.05 → **1.29–1.30 / 1.68** (4090 / 3090), unchanged from ES5's join (the second 𝒮 call on 2 % of frames is inside "other").

### 9.2 Data-centre GPU-h (A100-80G-class; low–high (central); arithmetic, not evidence)

| Item | Data-centre |
|---|---|
| core: EO2's line-only lean 15.8–34.0 (23.4) × step ratio 1.0–1.2 (1.1) | 15.8–40.8 (25.7) |
| five gate cells (L-φ, L-χ, sham, age-0 corner, uniform) | 5.0–7.0 (6.0) |
| EQ2 `line` cell (dropped where EQ2's memory is in the set) | 1.0–1.4 (1.2) |
| phase 0b tests | 0.1–0.2 (0.15) |
| join: body, need-free read, wider tag | 1.3–2.0 (1.7) |
| join cells: need-free twin (×2 body states), ES5 main at equal state, L-bχ (repaired) | 3.0–4.2 (3.6) |
| **new: L-b** | 1.0–1.4 (1.2) |
| **J-rp-hq·𝒮 lean** | **27.2–57.0 (39.6)** (ES5's join 26.2–55.6 (38.4)) |

**Per card:** 4090 ≈ 51.1 h (2.13 days), 3090 ≈ 66.5 h (2.77 days). On its own (+ R 1.5, v10's tests 0.3 = 41.4): **2.24 / 2.76 / 3.45 home days at κ 1.3 / 1.6 / 2.0.**

**Sets** (arithmetic on filed blocks; none ranked, none chosen; the final set is the operator's):

| Set (not a ranking) | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| anchor + EN2 (167.65) + J-rp-hq·𝒮 | 207.25 | 11.23 / 13.82 / 17.27 |
| K2 (+ EQ6 15.7 + cache 0.75) + J-rp-hq·𝒮 (CCES1's Q3 with the new cell) | 223.70 | 12.12 / 14.91 / 18.64 |
| CCES3's base + ES2 (201.70) + J-rp-hq·𝒮 (one body law, two parameter copies) | 241.30 | 13.07 / 16.09 / 20.11 |
| the same with ES2's acts (206.20) | 245.80 | 13.31 / 16.39 / 20.48 |

### 9.3 Memory (24 GB; reserved = allocated × 1.15; ≥ 1.8 GiB kept for a display)
ES5's join headroom was ≈ 5.8 GiB. On CCES2 O-11's device-level reading, expect 0.3–0.6 GiB less: **≈ 5.2–5.5 GiB.** W_{d,·} and the second 𝒮 call add < 1 MB. It passes. `mem.reserved` is read at device level in phase 0a (PF6 below).

### 9.4 The named profile plan (phase 0a `perf.block_profile`; before any set holds this slot; on each card; CCES2's "narrow 26–56")
The width of the price is EO2's core range (×2.2) times the step ratio (×1.2). Each named item measures one factor:

| Item | What runs (B = 64, L = 600, 25-frame checkpoints, 2 warm-up + 3 timed chunks, forward + backward) | Factor it fixes |
|---|---|---|
| **PF1** | the map host with `second = replay` stubbed to ES5's age-0 corner (no store, no top-R) | the core: replaces 15.8–34.0 by a measured figure (±10 %) |
| **PF2** | top-R over N + 14 scores, gathers, scatter into u, eviction, per frame | the launch part of the step ratio |
| **PF3** | overwrite-log append and a 25-frame segment undo-and-recompute | log bandwidth (in the ratio) |
| **PF4** | 𝒮 (both calls on a synthetic 2 % gap mask), the need-free read, the per-window port | the join adder (1.3–2.0) |
| **PF5** | one chunk with `iter.gap_margin` on, padding counted | the padding share (≈ 0.3 % expected) |
| **PF6** | `torch.cuda.max_memory_reserved` at device level, with the display reserve | §9.3 |

Price after profiling = PF1-derived core × (1 + (PF2 + PF3)/PF1-frame) + PF4 + the cells at the measured per-chunk time. Pre-registered rule: **the measured figure replaces the prior in every printed set; nothing else changes** (no set membership, no cell). A figure above 57.0 is printed "above the filed band". Cost: < 0.1 GPU-h per card, inside phase 0a.

---

## 10. Settings rows: the [P-ES5] fill for table G (nothing decided; no default; none labelled as chosen)

| Switch / row | Main (ES5 main) | Join J-rp-hq·𝒮 |
|---|---|---|
| **`ache.ages`** | no place | **placement fact (§4.3, verbatim); L-bχ (repaired) and L-b booked, printed beside every join result, never adopted by Rule A** |
| No-place list | `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates, `attn.feeds` (a mask on the partner's half of the body's intake would be its place; not written), K4b, K9/Q36, `send_snippets`, habit exponents (the join uses no drive exponent): no place. `rows.no_place` checks it | same |
| Singular evening; `keep_singular`; criterion | ς in (2·rp); keep in π_j as replay propensity and retention, never permanence; criterion `hers_reading` (D19 in EN2's form); `rp.keep_reach` | same; G5: "its size and her need change neither how often a moment is replayed nor how long it is kept" |
| Permanence floor; `floor_reach`; prior pull | r_min on the real Δt; `floor_reach` placement fact, ½ / ½ where a floor is drawn, never pooled; (off, > 0) n.s. | the body is not reached by floor or pull |
| Erasing or overlaying | "erase in the map; earlier moments retained in the store may be rewritten by replay"; overlay n.r. | same |
| `cause_birth`, `write_depth` | n.r. | n.r. |
| K4 and readings | (0.4, 0.2, 0.4), word clause at 1, (iii)'s two forms; m carries `k4_write` on every replay | the body's x reads masks at `k4_write` |
| `own.time` | both, through `gap_replay`, drawn jointly with the absence flow; two cells n.r. | the body follows the same draw: "moves" relaxes toward b*(x_∅, 1), "only fades" holds |
| `mourn.drains`, `drain_scope`, `partner_maps` | full: M → M₀, store emptied; rate: share d in π; his side: his rows of M and of every item masked; destinations independent of the pull | the body is not drained by any level; his-only: (a) n.r. or (b) a his-half mask on x after the drain, **offered, none chosen** |
| `omission.stings` | n.s. (a residual on replay) | same |
| **ϑ_N** | no site (acts off; warning: setting it has no effect) | no site; its site is [P-ES2]'s with acts |
| `seek.forecast` | no act; RP1–RP5 guarded | **RP6** (the need-keyed read at a counterfactual d̂) evaluation only; `guard.rp_need_no_act` |
| Principle 3 | `strong` live; `complete` distinct, unranked | the door extended to b, d̂ and the per-window read (`p3.her_state[replay]`) |
| `allo.his_share` (probe, not a row) | — | per variable, read by nothing; "a share is not a name" |
| Drawing | (off, > 0); the two untied flow cells; `floor_reach` | plus the booked cells L-bχ (repaired) and L-b |

Engineering (pre-registered; not a level of any switch): N, R, γ_u, β, r_lo, r_b, ξ_max, β_s, W's initial scale, the learning-rate multipliers and ε, the margin of 100 frames, the probe size and the drift threshold. Label: "γ_u and N set how long an unreplayed moment can still be replayed; engineering, not a level of the floor, `mourn.drains` or `ache.ages`".

**Routes (every one guarded; label: "encodes no act path; broader than off; not the record's direct-effect form"):** RP1 `guard.rp_items_lived`; RP2 `guard.rp_no_act`; RP3 and RP4 (the tag at a counterfactual z or b) and RP6 `guard.rp_eval_unread`; RP5 his realised targets (data). Registered as O11-1 … O11-6 for [P-ES5], superseding [P-ER4]'s O11 rows and closing CCES2's RP6 ↔ O11-6 clash; if v10.5 assigns another prefix, [P-ES5] follows it.

---

## 11. Every objection from the ES critics against ES5, with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCES1 ES5-m1 | the premise "contexts read no output of the read" is false as worded | (P-ctx) narrowed to the need-keyed read and ν, with `kb` bound to the need-free read; input-stream clause added; proved by data flow on `map_step`; certificate as a value test | §3.1, §3.2; V-6 |
| 2 | CCES1 ES5-m2 | χ can learn a function of the level that tracks the lack | the label; `rp.level_lack_r2`; **plus a correction: ES5's L-bχ left the item's birth body and z in χ**; the repaired L-bχ, the new L-b and Proposition 2′ | §4.1, §4.2, §3.3 |
| 3 | CCES1 ES5-m3 | the body's gap step reads the last real frame | 𝒮 on the absent frame x_∅, γ = 1, displayed in line (1); the real frame at γ = 0; `rp.gap_real_frame_equal`; `nest.body_shared` | (1·rp-𝒮); §5 |
| 4 | CCES1 ES5-m4 | Mattar–Daw note right, from memory | cited by page and equation | §1.3 |
| 5 | CCES1 (slot) | whether W_d should be per read window | per window (main), shared as a counted arm (744 / 823), decided by argument | §2.3; count table |
| 6 | CCES1 ES1-S1 (bears on this slot's certificates) | tangent coverage is blind through top-R and thresholds | every need-blindness certificate is a value test (re-run and compare) | §3.2, §4.2 |
| 7 | CCES2 ES5-T1 | W_d at zero gives the body no gradient | W_{d,h} ~ 𝒩(0, 1/8), pre-registered; `rp.body_grad_share` and `rp.need_active_share` from step 0 | §2.1 |
| 8 | CCES2 ES5-T2 | the slow host context is a different host schedule | the host-context label; baselines on the same schedule | §6 |
| 9 | CCES2 ES5-T3, O-9 | the iterator margin changes every family's stream | margin by moving chunk boundaries with `pad` frames (identity); applied to every family in sets holding [P-ES5]; `fair.same_inputs` hashes boundaries; `nest.v17_1` at margin off; label; `iter.pad_identity` | §6; V-4 |
| 10 | CCES2 O-9 | `rp.ctx_read_free` must be a host property | v10.5 map-host group test, proved in §3.2 | §3.2; V-6 |
| 11 | CCES2 O-9 / §1.2 | two `forget` signatures; two-output `mread` | the gap hook named `SecondBase.gap_substep(st, gap, Δ, Δt^clock, budget)`, because `forget` is already the per-frame decay in `map_step` (a name clash, found here); `mread → (read, read_need_free)` | §8; V-1, V-2 |
| 12 | CCES2 O-7 | per-group optimiser constants | body group ×10 with Adam ε = 10⁻¹² (ES2's); host ×0.1 | §6; V-5 |
| 13 | CCES2 §1.2 | `wr.b`, version stamps, keep-flag test hook, `drain` with his-side masking | listed for v10.5 | V-7 |
| 14 | CCES2 §1.2 | route clash RP6 ↔ O11-6 | O11-1 … O11-6 for [P-ES5] | §10 |
| 15 | CCES2 O-11 | memory at device level | 5.2–5.5 GiB headroom; PF6 | §9.3 |
| 16 | CCES2 §2.4, slot | a profile plan narrowing 26–56 | PF1–PF6, each mapped to a price factor; pre-registered replacement rule | §9.4 |
| 17 | CCES2 §6, CCES3 §6.2 | J-rp-hq with ES2's step operator | written and counted (749 / 828); one body law, two parameter copies (label) | equations; §1.1 |
| 18 | CCES3 ruling 2 | untied tilt | label and a prediction written before any run; `rp.tilt_satisfier` | §2.4 |
| 19 | CCES3 ruling 3 | the body's level in selection sits at `ache.ages`'s place | the placement fact, CCES3's wording amended only for the repaired lesion; L-bχ and L-b booked, never Rule A | §4.3; §10 |
| 20 | CCES3 ruling 3 | an address-only form as an equal-token alternative | it is the repaired L-bχ; kept as a cell, both printed, main unchanged as owner's engineering | §4.2 |
| 21 | CCES3 provenance | Mattar and Daw from memory | primary source read, cited by page | §1.3 |
| 22 | CCES3 table G | [P-ES5] column | filled | §10 |

---

## 12. The interface needed from v10.5 (ET1 writes it in parallel)

If v10.5 words an item differently, [P-ES5] follows v10.5. Until an item exists, the configuration that needs it raises.

| # | Item | Need | Test |
|---|---|---|---|
| V-1 | gap hook | `SecondBase.gap_substep(st, gap, Delta, dt_clock, budget)` (distinct from the per-frame `forget`), run under `sch.any_gap[t]` before the frame step | `slot.conform.protocol`; `rp.gap_substep_equal` |
| V-2 | read protocol | `mread(Z, q, cfg) -> (read, read_need_free)` | `signature`; `rp.z_need_free` |
| V-3 | **shared body** | ES2's 𝒮 as one class (`BodyS`: `step`, `load`, `rest`, `x_empty`) used by [P-ES2] and [P-ES5]; ES2's absence composition | **`nest.body_shared`** |
| V-4 | iterator | gap margin of 100 frames by chunk boundaries with `inp.pad`; every family treats `pad` as the identity; the margin applies to the whole set when [P-ES5] is held; boundaries in `fair.same_inputs` | `iter.gap_margin`, `iter.pad_identity`, `fair.same_inputs`, `nest.v17_1` |
| V-5 | optimiser groups | `lr_groups -> {name: GroupSpec(lr_mult, eps, wd)}`; ES2's λ_b rule | `opt.group_lr`, `opt.groups_applied` |
| V-6 | **map-host binding and certificate** | with `second = replay`, `W.read` returns the need-free read (so `kb` is need-free); `after_read(Z, o0)` stores z_prev; **`rp.ctx_read_free` in the map-host group as a value test** | `rp.ctx_read_free`, `rp.write_need_blind` |
| V-7 | writer and hooks | `wr.z`, `wr.b`, per-item version stamp; the store's overwrite log as a checkpointed buffer; keep-flag inputs exposed to tests; `SecondBase.drain(st, scope, d)` with his-side masking and the body's two offered placements | `rp.recompute_equal`, `rp.chi_flag_inputs_blind`, `rp.drain_birth`, `rp.his_drain` |
| V-8 | rows | `floor_reach` local to [P-ES5]; the joint (absence flow, `gap_replay`) draw; the booked cells L-bχ (repaired) and L-b in `requires_cells` for any set holding the join | `rows.u`, `rows.joint_flow_replay`, `sets.requires_cells` |
| V-9 | readings cache | ĝ° and ĝ• (ES2's cache) | `allo.cache_hash` |
| V-10 | hosted row and κ | "[P-ES5] `second = replay`: main 461 / 461; J-rp-hq·𝒮 749 / 828; acts off; lean 33.1, join 39.6; κ 1.30 / 1.68" | CCET1 recounts |
| V-11 | nest | with this slot unconfigured, v10.5 equals v17 bit for bit on every EQ setting | `nest.v17_1` |

**Tests of this file (phase 0b, synthetic tensors; code tests, not experiments):** ES5's list (`rp.contraction`, `rp.chi_target_blind`, `rp.chi_flag_inputs_blind`, `rp.recompute_equal`, `rp.nan_free`, `p3.her_state[replay]`, …); `rp.write_need_blind`, `rp.satiated_read_twin` (per window), `rp.ctx_read_free`, **`rp.lbchi_direct_free`, `rp.lb_body_free`, `rp.gap_real_frame_equal`, `nest.body_shared`, `iter.pad_identity`**, `rp.body_bounds` (Proposition 5 on 𝒮), `rp.need_grad_finite`, `rp.need_surrogate_forward_equal`. Logs (read by nothing): `rp.level_lack_r2`, `rp.tilt_satisfier`, `rp.need_active_share`, `rp.body_grad_share`, `rp.surrogate_reach`, `rp.key_drift`, `rp.keep_reach`.

---

## 13. Baselines, recipe, ablation predictions

- **Recipe:** ES5 §9.3 holds, with phase 0a's PF1–PF6 (§9.4), the gate cells of §9.2, and the optimiser groups of §6. B = 64, L = 600, checkpoints every 25 frames, AdamW on the harness schedule (lr from {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0), bf16 inside MLPs and heads only, fp32 state. No stage B (no acts).
- **Baselines it must beat** (held-out multi-horizon NLL of both people, per cell, never pooled): the age-0 corner; uniform replay; the tag lesions; EQ2 `line` and v10's map S where the set holds them; a matched GRU and a Mamba-style SSM at equal trained parameters (full set only); **join:** the need-free twin, ES5 main at equal state, L-bχ, L-b, and ES2 alone at its own state (for scale).
- **Predictions (written before any run; not evidence):** ES5 §15's nine hold. Added:
  - (10) **L-b against L-bχ:** equal unless the body's indirect path through z carries specificity.
  - (11) **the join against L-b:** a gain only after long stretches at a body level, if any. A null is reported "the body's level in selection did not pay on Seamless", **never** as a reading of `ache.ages`.
  - (12) **per window:** the learned W_{d,h} differ across h by more than their initial spread only if lack bears differently on short and long horizons (printed as the spread of cos(W_{d,h}, W_{d,h'})).
  - (13) `rp.tilt_satisfier` (§2.4).

---

## 14. Comparison with existing operations

ES5 §11 holds row by row. What this file changes:

| Operation | What this slot can represent or learn that it cannot (stated, not shown) |
|---|---|
| **Attention** (incl. ALiBi-like biases) | a per-horizon need term on one read key that vanishes exactly at satiation with history; attention keeps every past token and writes nothing |
| **SSMs (S4, Mamba)** | the body *is* a selective scan (zero-order hold with A = −(k + ℓ), B x = k) in the box; what is new is where its lack may act (a read key only), and that the same scan prices nothing and selects nothing |
| **Linear attention, fast weights, DeltaNet, gated DeltaNet** | the age-0 corner is gated DeltaNet with up to 16 weighted writes per step; added: selection over stored items, tags, retention by use, and a need that never writes |
| **Kalman fast weights, RLS** | LMS without certainty; stability from the fixed-selection contraction |
| **LSTM, GRU** | per-row rates act as forget gates; the store sits outside the gated state and re-enters only by replay |
| **NTM, DNC** | slots are never read by the output; they write a separate map |
| **Experience replay (PER, CLEAR), generative replay, CLS** | replay inside the forward pass, priority learned and error-free, lived targets only |
| **Mattar and Daw 2018** | their priority is Gain × Need, Need being SR occupancy (§1.3). Here the occupancy-like term is the learned tag congruence, there is no gain, and a homeostatic lack never sets priority |
| **ES2 (the satiable body)** | the same body law; ES2 prices ring records by a full-step drive reduction (tied direction), this slot only tilts a map read (untied); ES2's ring keeps a minute, this store until use evicts |
| **ES3 / J-vp-n** | J-vp-n would put the same need port on the turn-taking memory read; the per-window port here is its replay analogue (no join written: two write rules) |

**Special cases (exact by settings):** W ≡ 0 gives the need-free twin; L-b with W ≡ 0 gives ES5 main = ER4 bit for bit; at d̂ ≡ 0 on a stream the read equals the twin's (Proposition 3); the shared port is W_{d,h} ≡ W_d; the age-0 corner, NLMS and reservoir replay are as ES5 §11.2. Neither EQ2 nor the map family is a special case of this slot, nor it of them.

---

## 15. Ingredients (cited to the X-files) and what was left out

**Used:** ES5's list (X1 S8; X3 A7, B1, A3, B7, B11, D1, D4, A9; X2 I5, I19, I32). For the join: X2 I23 (the deficit acts at read time only), X2 I24 (the efference copy of the read), X2 I25 (bounded, satiable deficit with a smooth ramp), X3 D6 (need may key a read, never shift a mean), X1 K1, and **ES2's body operator 𝒮** (EL4 → EM4 → EN4 → ER1 → ES2).

**Left out, and why:**
- any need-biased selection (ES5 §1.2);
- ES2's drive Ψ and full-step record pricing (pricing records for selection is what §1.2 refuses; ES2's own line keeps it);
- an error-reading priority (G1, G5);
- re-tagging on replay;
- regenerated targets;
- the store read by the output (four lines);
- certainty;
- acts and ϑ_N (ES2's and J-rp-ta's);
- his seat's body;
- a tie between the tilt and what fills her (it would need ES2's pricing operator inside the read, a second state's law on this read; labelled §2.4).

---

## 16. What could reach Claude
Nothing. No map value, item, tag, body value, need, tilt, replay weight, use count, lesion contrast, probe or label is written into a prompt. The forecast handle has no public door. No fixed text for Claude is proposed.

## 17. Left open (recorded)
- For CCET1: the counts (749 / 828; arms 744 / 823), the data-flow proof of (P-ctx) on `map_step` as filed, Proposition 2′, and whether L-bχ's remaining indirect path through z should itself be cut (doing so would need a body-free z, which is L-b).
- For CCET2: the pad-frame margin's cost and its effect on other families' TBPTT; the per-window port's gradient share; PF1–PF6.
- For CCET3: the amended `ache.ages` wording; whether three body cells (L-bχ, L-b, twin) are the right booked set.
- Left open, labelled: credit beyond 60 s; what replay should do over real absences; the body trained twice when [P-ES2] and [P-ES5] share a set; acts and ϑ_N on this host.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
