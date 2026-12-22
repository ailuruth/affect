# ES5: replay final, with need-conditioned replay (J-rp-hq: ER4 tagged by ER1's body, need keying the read and never the write)

## Count and length, first (the equations follow at once)

- **Count: three display lines per setting, each one assignment** (a tuple counts as one, CCER1's R-R1; the state-rule count is printed beside it).
  - **Main setting, ER4 final (`second = replay`):** (1·rp) tagged store, (2·rp) replay write, (3·rp) read. **128 + 206 + 127 = 461 / 461** (R symbolic / R written; R is not displayed, as in ER4). **The same as the ER4 parent to the token (0 %).** Every repair of this file sits in the where-list, a test, a log, a label or the harness; the three renames (tag ζ, clip bound β, bin-age bias α) are token-neutral. State rules: 3 (membership, u, M), as CCER1 counted ER4.
  - **The join, J-rp-hq (`second = replay`, `need = body`):** (1·rp-b) tagged store and body, (2·rp) replay write (byte-identical to the main setting's), (3·rp-n) need-keyed read. **313 + 206 + 179 = 698 R symbolic; 777 R written** (R's block +79, CCEN1's footing as ER1 used it). **Longer than the ER4 parent by +237 (+51.4 %)**; shorter than ER4 and ER1 run side by side (461 + 447 = 908 R sym., six lines) by 210. Against the critics' estimates: CCER3's J-rp-h ≈ 660 (my form adds the need port and the need-free tag source, +38), CCER1's J-rp-allo ≈ 750 / 830, CCER2's J-rb ≈ 760. State rules: 4 (membership, u, M, b).
  - **J-rp-ta (counted, §11.3; not a setting of this slot):** 316 + 172 + 430 = **918 R written / 839 R symbolic, against EQ2's 723 / 644: +195 (+27.0 % R wr.; +30.3 % R sym.).** ER4 estimated ≈ 900.
- **Convention:** CCEB1's as kept through CCEN1, with R-N1 (state- or input-dependent terms displayed; parameter-only terms, operator rows, schedule facts, primitives and logs read by nothing in the where-list) and CCEO1's R-O1 to R-O6; R-R1's state-rule column beside every count. Tokens: CCEH1's `len.py`, copied unchanged from /tmp/claude-0/ER4/ to /tmp/claude-0/ES5/ and run over this file's displays (it reproduces ER4's 128 / 206 / 127 and EQ2's 161 / 163 / 399 on their own files). Private, not evidence. Primitives used by name: matrix product, `softmax^R` (top-R mask then softmax), `top^u_N` (keep the N largest u; no gradient through membership), nrm, clip, sigmoid, softplus, exp, [·]₊, LayerNorm, stated MLPs.

## The three equations

**Main setting (ER4 final).**

$$
\textbf{(1·rp) tagged store}\qquad \mathcal I_t=\operatorname{top}^{\,u_t}_{N}\big(\mathcal I_{t-1}\cup\mathcal C_t\big),\quad j=\big(k_j,\,\zeta_j,\,h_j,\,a_j,\,y_j,\,m_j,\,\varsigma_j,\,\pi_j\big),\quad k_j=\mathrm{nrm}\big(\Theta_K[\,c^{w}_j;\,e_{h_j}\,]\big),\quad \zeta_j=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}(z_{t_j})\big),\quad u_{j,t}=\gamma_u^{\,\delta t_t}\,u_{j,t-1}+\pi_j\,\chi_{t,j}
$$

$$
\textbf{(2·rp) replay write}\qquad M^p_t=M^p_0+\operatorname{clip}\Big(\bar M^p_t-M^p_0+\frac{\eta^p_t}{\max(1,\|\varsigma_t\|_\infty)}\sum_{j}\chi_{t,j}\,\big(\varsigma_j\odot m^p_j\odot(y^p_j-\bar M^p_t\phi_j)\big)\phi_j^{\top},\,-\beta,\,\beta\Big),\quad \chi_{t,j}=\rho_t\operatorname{softmax}^{R}_{j\in\mathcal I_{t-1}\cup\mathcal C_t\cup\{\varnothing\}}\big(s_\chi\,\hat q_t^{\top}k_j+\zeta_j^{\top}A\,\zeta_t+\alpha_{h_j}(a_j)+\log\pi_j\big),\quad \phi_j=\mathrm{nrm}\big(\Theta_\phi[\,k_j;\,\zeta_j\,]\big),\quad \bar M^p_t=M^p_0+\min\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(M^p_{t-1}-M^p_0)
$$

$$
\textbf{(3·rp) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[M^p_t\,\mathrm{nrm}\big(\Theta_\phi[\,\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,]);\,\zeta_t\,]\big)\Big]_{p,\,h=1}^{7},\quad \zeta_t=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}(z_t)\big)
$$

**The join J-rp-hq (line (2·rp) unchanged; lines (1) and (3) extended).**

$$
\textbf{(1·rp-b) tagged store and body}\qquad \big(\mathcal I_t,\,b_t\big)=\Big(\operatorname{top}^{\,u_t}_{N}\big(\mathcal I_{t-1}\cup\mathcal C_t\big),\ b^{*}_t+\big(b_{t-1}-b^{*}_t\big)\odot e^{-\Delta t^b_t\,(k_t+\ell_t)}\Big),\quad j=\big(k_j,\,\zeta_j,\,h_j,\,a_j,\,y_j,\,m_j,\,\varsigma_j,\,\pi_j\big),\quad k_j=\mathrm{nrm}\big(\Theta_K[\,c^{w}_j;\,e_{h_j}\,]\big),\quad \zeta_j=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}[\,z_{t_j};\,b_{t_j}\,]\big),\quad u_{j,t}=\gamma_u^{\,\delta t_t}\,u_{j,t-1}+\pi_j\,\chi_{t,j},\quad b^{*}_t=k_t\oslash(k_t+\ell_t),\quad (k_t,\ell_t)=\big(\Lambda(\mathrm{MLP}_k\,x_t),\ \Lambda(\mathrm{MLP}_\ell[x_t;\mathbb 1^{\rm gap}_t])\big),\quad \Lambda(v)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(v)},\quad x_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2·rp) replay write}\qquad M^p_t=M^p_0+\operatorname{clip}\Big(\bar M^p_t-M^p_0+\frac{\eta^p_t}{\max(1,\|\varsigma_t\|_\infty)}\sum_{j}\chi_{t,j}\,\big(\varsigma_j\odot m^p_j\odot(y^p_j-\bar M^p_t\phi_j)\big)\phi_j^{\top},\,-\beta,\,\beta\Big),\quad \chi_{t,j}=\rho_t\operatorname{softmax}^{R}_{j\in\mathcal I_{t-1}\cup\mathcal C_t\cup\{\varnothing\}}\big(s_\chi\,\hat q_t^{\top}k_j+\zeta_j^{\top}A\,\zeta_t+\alpha_{h_j}(a_j)+\log\pi_j\big),\quad \phi_j=\mathrm{nrm}\big(\Theta_\phi[\,k_j;\,\zeta_j\,]\big),\quad \bar M^p_t=M^p_0+\min\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(M^p_{t-1}-M^p_0)
$$

$$
\textbf{(3·rp-n) need-keyed read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[M^p_t\,\mathrm{nrm}\big(\Theta_\phi[\,\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,]+W_d\,\hat d_t);\,\zeta_t\,]\big)\Big]_{p,\,h=1}^{7},\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell_t}\big]_+,\quad \zeta_t=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}[\,z_t;\,b_t\,]\big),\quad z_t=o^{\circ}_{t-1}\big|_{\hat d=0}
$$

### The count table

| Line | ER4 (parent) | **ES5 main** | **J-rp-hq** | What changed |
|---|---|---|---|---|
| (1) | 128 | **128** | **313** | main: tag renamed τ → ζ (CCER1 ER4-m3), 0 tokens. Join: ER1's body for her seat, as a tuple component, and the body at an item's birth in its tag (+185) |
| (2) | 206 | **206** | **206** | clip bound renamed τ → β, bin-age bias b → α (token-neutral); byte-identical in both settings |
| (3) | 127 | **127** | **179** | join: the need port W_d d̂ inside the read query, d̂ displayed, the body in the present tag, and the tag source z as the **need-free** read (+52) |
| **total** | **461 / 461** | **461 / 461 (0 %)** | **698 / 777 (+51.4 % / +68.5 % on 461)** | R sym. / R wr. |
| state rules (R-R1) | 3 | 3 | 4 | membership, u, M (+ b) |

### Where-list (ER4's holds item for item except where marked ▲)

**Symbols (CCER1 ER4-m3; ▲).** ζ_j, ζ_t: the item's and the present tag (was τ). β: the elementwise box on M − M₀ (was τ). α_h(a): the bin-and-age logit (was b_h(a)). τ now means only the forecast horizon of v10's read. Λ: ER1's rate map (ER1's ρ, renamed because ρ_t is the replay mass here). b: her body (ER1's h, renamed because h_j is an item's bin and h the window index). T_a: ER1's allostatic horizon τ_a.

**Persons and maps.** p ∈ {∘ her, • him}; M^p ∈ ℝ^{65×64}; M^p_0 the population map (learned). λ_t = softplus(Θ_λ c°_{t−1}) ∈ ℝ^{130}_{>0}; Δt^ℓ the learned clock, Δt the real step from `absence_clock`; r_min the floor's level (operator row). η^p_t = σ(a^p_η c°_{t−1}) ∈ (0, 1). ‖ς_t‖∞ is the largest singular-evening weight among the R items replayed at t (masked channels count 0).

**Items and the store.** 𝒞_t: the items born now, one per writer of v10's schedule whose bin closes at t (≤ 14 per frame). Fields: c^w_j her stored birth context (512, fp16; under `strong` her typed block and x^cd only); h_j its bin; a_j its age on the real clock; y_j ∈ ℝ^{130} the lived bin means of both people; m_j ∈ {0, 1}^{130} presence × validity × `k4_write` × `self_write`; ς_j ∈ ℝ^{130} from `singular.py`, under sg; π_j = n_j · d_j · (e^{−r_min a_j})^{𝟙_st} the operator-row factor (keep code n_j read one frame late from v10's flag ring; drain share d_j; `floor_reach` indicator 𝟙_st). **Tag source z_t** ∈ ℝ^{455}: her own half of her map's read at the previous frame (main: z_t = sg(code°_{t−1}); join: displayed, the read at d̂ = 0). W_ζ ∈ ℝ^{16×455} (main) or ℝ^{16×463} (join). N = 4,096; γ_u halves unreplayed use over 10 min of lived time; δt_t lived time (0 on gap steps); a new item starts at u = 0; ties go to the younger item. ▲ Each item also carries an int32 **parameter-version stamp** (the optimiser step at its birth; log only, §5.2).

**Replay.** q̂_t = nrm(Θ_ρ c°_{t−1}) ∈ ℝ^{64}; A ∈ ℝ^{16×16}; s_χ a learned scale; α_h(a) = β_hᵀ[1; log(1 + a/1 s)] (7 × 2) with the null item's logit α_∅. `softmax^R` over the R = 16 largest logits of 𝓘_{t−1} ∪ 𝒞_t ∪ {∅}. ρ_t = 1 on lived frames; on a gap sub-step ρ_t = b_gap · σ(a_g + b_g log(Δt^clock + 0.01 s)) with b_gap the `gap_replay` budget (operator row), so Σ_j χ_{t,j} ≤ ρ_t ≤ 1 always. Living is replay at age 0.

**Read.** Θ_Q from seat r's present context c^r_t and the window embedding e_h; D_θ, VIB, Π, L, G_τ, κ̄, κ, φ(τ) are v10's read, unchanged.

**▲ The body (join only; ER1's (1·h) for her seat).**
- b_t ∈ (0, 1)^8, fp32 with v10's compensated add. x_t = [ĝ°_t; ĝ•_t] ∈ ℝ^{260}: both people's frames as her own body would show them for her reading of them (R†∘R at one frame, through v10's readings cache; strong and complete rows), with masks; the weak row (ĝ^p = (m^p ⊙ f^p, m^p)) booked beside it under the fidelity rule, at equal parameters.
- MLP_k: 260 → 128 GELU → 8 (intake); MLP_ℓ: 261 → 128 GELU → 8 (load; reads the gap flag). Λ(v) = r_lo (r_b/r_lo)^{σ(v)} with r_b = 1 s⁻¹, r_lo = 1/172,800 s⁻¹ (ER1's engineering constants; a speed bound, not a floor level). Initialisation: time constants log-uniform on 30 s – 1 h, b* = ½.
- Δt^b_t = Δt_t · (1 − 𝟙^gap_t 𝟙^held_u): the absence flow's bit ("only fades" ↦ held), drawn jointly with `gap_replay` (§4). Birth: b ← b*_∅ (rest balance) at a life's first step, an affine mask; no gradient crosses a birth.
- **The body's rates read x and the gap flag only, never b, d̂, θ, T_a, W_d or any read** (X2 I23).
- **The need port (join, (3·rp-n)).** θ = ξ_max σ(θ̃) ∈ (0, 0.9)^8: the levels; T_a = 60 s · σ(T̃_a) ∈ (0, 60 s)^8: the horizon over which load alone is anticipated; W_d ∈ ℝ^{64×8} unconstrained (D6's "query term"; its "zero at d = 0" is carried by the ramp). d̂_t ∈ [0, ξ_max)^8 is her anticipated lack per variable, exactly 0 on every variable at or above its level. The ramp's backward uses a surrogate (§5.3); its forward is exact.
- **z_t = o°_{t−1}|_{d̂=0}:** her half of her read at the previous frame computed with the need port at zero (one extra 7-window matvec on M°; an efference copy of the read in the sense of X2 I24). It is the only read quantity anything carried ever sees.

### In words

- She keeps a small map per person: for "a moment like this, in a state like this, this far ahead", what that person did. **The map changes only by replay**: each frame a learned query picks up to sixteen lived moments, some just lived and some minutes old, and each corrects the map toward what actually followed it, under a key that carries the state she was in when it began.
- What the store keeps is what keeps being replayed. Across an absence the store is held; within the operator's budget a learned amount of replay runs over it.
- **In the join,** the state on each moment also holds her body: eight unnamed slow numbers, filled and drained by learned rates read from both people through her own body. Her body therefore shapes which moments are replayed and where in the map each is written. **Her need, the part of each number that will be short of its learned level shortly, only changes how she reads the map.** It never chooses a moment to write, never enters a write, and when nothing is short her read is exactly the read with no need at all, whatever she needed before.
- Nothing names a situation, a behaviour, a feeling, a kind of moment or a timescale that matters.

---

Designer ES5, round ES, 2026-12-22. Slot: row ES5 of op-round-ES/00-brief.md (deepens ER4, with ER1 for the join): non-expansiveness stated conditional on the selection; the keep-code label and test; symbols; gap placement; the store overwrite log and recompute test; the stale-latent repair and `rp.key_drift`; `floor_reach` as a placement fact; `rp.keep_reach`; the erase-in-the-map label; one need-conditioned replay join written and counted, with the critics' three forms compared; J-rp-ta against EQ2's 723 counted; the interface asked of v10.4 (ES1 writes it in parallel).

**Read:** the ES brief (its Rules for a design followed as written); problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (there is no research/mechanism/brief.md); report.md's summary, the open list's context notes as quoted in Report 143 and CCER3 §9, and Report 143; critic-CCER1.md, critic-CCER2.md and critic-CCER3.md (counts, the ER4 and ER1 sections, the join sections, the home sets, the ES slots; CCER2's §1.3–§1.4 for the host items); ER4 in full; ER1 (count, lines, where-list, in words, §1); ER5 where it concerns `SecondBase`, the gap hook, [P-ER4] and B.10; EQ2's displays, count table and where-list (for J-rp-ta); op-round-EA's X2 (I23–I25) and X3 (D6). **No data was opened**; training/data/README.md and loader.py were not reopened (shapes are v10's as ER4 and EQ2 quote them).

**Private checks** in /tmp/claude-0/ES5/ (**not evidence**): `len.py` (CCEH1's, unchanged) on es5.md, join.md, rpta.md and eq2.md (counts above); rwr.md (R's block: 78 tokens without its label, +79 on CCEN1's footing as ER1 printed it); `price.py` (§9's arithmetic). No numeric check was needed for the propositions of §3: each is an exact fact by construction, proved in the text.

**Primary sources** (through the record's notes in research/, which state what was read; nothing downloaded): ER4's list (McClelland, McNaughton and O'Reilly 1995; Kumaran, Hassabis and McClelland 2016; Redondo and Morris 2011; Mattar and Daw 2018; Schaul et al. 2016; Rolnick et al. 2019; Shin et al. 2017; van de Ven, Siegelmann and Tolias 2020; Schlag, Irie and Schmidhuber 2021; Yang et al. 2024/25; Widrow and Hoff 1960) and ER1's (Keramati and Gutkin 2014; Sterling 2012; Zhang, Berridge et al. 2009). **From memory, and said so where used:** that Mattar and Daw's "need" term is the expected discounted future occupancy of the replayed state (a successor-representation quantity), not a homeostatic deficit.

---

## 1. Which need-conditioned join, and why (the three critics' forms compared)

### 1.1 The three forms as filed

| Form (critic) | Lines | Where the body enters | Where the need enters | Estimate |
|---|---|---|---|---|
| **J-rp-allo** (CCER1) | ER4's three, ER1's body as a tuple component of (1·rp), ER1's incentive s_j displayed in (2·rp) | tag source [code°; h°] | **β·s_j added to χ's logit** (selection of what is written) | ≈ 750 R sym. / 830 R wr. |
| **J-rb** (CCER2) | (1) ER1's body; (2) ER4's store and write with β·s_{j,t} in χ; (3) ER4's read | — | **β·s_{j,t} in χ** | ≈ 760 R sym. |
| **J-rp-h** (CCER3) | (1·rp) as a tuple (𝓘, h) with ER1's (1·h); (2·rp), (3·rp) unchanged | tag source sg([z; h°]) | **none** (the need bias on χ refused by X2 I23 and X3 D6) | ≈ 660 R sym. |

### 1.2 Why the need-biased selection is refused (J-rp-allo, J-rb)

A selection weight in (2·rp) decides which items write M. With β·s_j in χ:

1. **The deficit selects what is written.** χ then reads Ψ(ĥ), so M_t depends on θ, ω, τ_a, τ_c at every earlier frame. That is the carried state reading the deficit (X2 I23), and because M's rows are mean forecasts, a need-selected write moves her expectations toward what followed the moments that would fill her (X3 D6: need may key a read, never shift a mean).
2. **Satiation then holds for one frame only.** CCER1 and CCER2 note that at satiation every s_j is 0, so that frame's replay is need-free bit for bit. True, but the map read at that frame was written by every earlier need-biased replay. So her read at satiation is not the need-free read: **the need's pull outlives the need, stored in the map.** Principle 6 asks that once a need is met its pull fades; under J-rb it fades from the selection but stays in what she expects.
3. **It gives `ache.ages` a structural answer.** How long a deficit lasted would set how much of the map was need-selected, which is the structure CCF3 flagged in CF2 ("a long deficit changes what she replays, and so the structure of her map"). `ache.ages` is the operator's and has no place.
4. **It couples persistence to filling, as G1 forbids coupling it to size.** u reads χ, so the store would keep what fills her; retention would read the need.
5. **ER1-S1 travels into the write.** The incentive values a record by intake with load left out (CCER1's serious objection), so a moment whose living would drain a variable could be selected for writing as if it filled.

**Can a need-biased selection be shown not to let the deficit select what is written?** I looked for a form that would pass the brief's test and found none:
- *Importance correction* (select by need, write with weight χ⁰_j/χ^N_j): exact only if the top-R sets coincide, which is the case where the bias did nothing; otherwise need still decides membership.
- *Need-biased selection with need-free write mass:* the bias then changes only u (retention), so need still decides what the store keeps and what later writes; the deficit selects what is written, one step removed.
- *A need-biased read of the store itself* (no write): that is a second state with its own read (EB4's shared softmax), four lines, refused by ER4 §14.

So the refusal stands, on the brief's own criterion.

### 1.3 Why J-rp-h alone is not yet a need-conditioned join

CCER3's form is admissible and is the base I build on. As filed it has two gaps:
- **The body is untrained.** Its tag source is sg([z; h°]), and in J-rp-h nothing else reads h. So MLP_k, MLP_ℓ (and θ, ω, τ, which nothing reads at all) receive no gradient: the body is a randomly initialised selective scan (the same fact CCER2 noted for ER1 at β = 0).
- **There is no need in it.** The body state is not a need: a need is a lack relative to a learned level, and nothing in J-rp-h has a level.

### 1.4 The join written here: J-rp-hq

J-rp-h, plus two changes:
1. **A need port on the map read** (X3 D6's "query term"; EA2's need port, never booked because no body existed): the read's query becomes nrm(Θ_Q[c^r_t; e_h] + W_d d̂_t), with d̂_t = [θ − b̂_t]₊ her anticipated lack. Need keys what she recalls from the map and nothing else. It is the body's only training signal (with sg on the tag), so the body's levels, horizon and rates are learned only as far as need-keyed recall helps forecasting both people (ER1's stance, kept).
2. **The tag source is the need-free read** (z_t = o°_{t−1}|_{d̂=0}; X2 I24's efference copy, applied to the read). Without it the need would reach the next frame's tag, hence χ, hence M, and refusal reason 1 would return through the back door.

**Its properties (proved in §3.3):** no write, selection, retention or body step depends on the need's parameters, for every parameter value; at any frame where nothing is short, her read equals the need-free twin's read bit for bit, **whatever her need was before** (history-exact, which J-rb's frame-local satiation is not); the write stays non-expansive conditional on the selection.

**What it gives up against J-rp-allo and J-rb:** replay order no longer follows need, so "replay what would fill her" is not representable; and ER1's drive-reduction valuation (Keramati and Gutkin's n = 4, m = 2 drive, its concavity and its bound by the present drive) is not used. The need tilts a read key; it does not price a record. Both are labelled in §13.

**A category note on "need" in replay (from memory, labelled).** Mattar and Daw's priority multiplies a gain by a *need* that is the expected future occupancy of the replayed state. That is a successor-representation quantity, not a homeostatic deficit. ER4's tag-congruence term ζ_jᵀAζ_t is the learned analogue of their need (similarity of the item's state to the present one); a body deficit in χ (J-rp-allo, J-rb) is a different object under the same word. CCER1's "turns Mattar and Daw's 'need' into a satiable term" conflates the two.

---

## 2. State tagging (ER4 §2 holds; the join's addition)

- **What a tag holds.** Main: ζ_j = nrm(W_ζ sg(z_{t_j})), a learned projection of her map's read at the frame before the moment began. Join: ζ_j = nrm(W_ζ sg[z_{t_j}; b_{t_j}]): that read and her body then. Fixed at encoding; only W_ζ is re-applied under the current θ.
- **Where it acts, separately ablatable:** reinstatement in the write key and the read (φ_j and the read's Θ_φ; L-φ); congruence in the selection (ζ_jᵀAζ_t; L-χ); sham tags from the marginal of trained tags. **Join:** L-bχ (the body's part of the present tag zeroed in χ only, so the body reaches the map only as an item's address, never as which items write), and the need-free twin (W_d ≡ 0).
- **What a tag is not:** no residual, target, keep statistic, size of the moment or need. In the join the body part is her body's level, not its lack: it reads no θ, T_a or W_d (§3.3).

---

## 3. The write, and the join's propositions

### 3.1 One path, three learned choices (ER4 §3.1 holds)
Which moments (χ), how much in total (Σχ ≤ ρ_t, the null item takes the rest), how far (η). Retention by use (u); tag-and-capture's computational reading (Redondo and Morris 2011).

### 3.2 Proposition 1 (non-expansive, conditional on the selection; CCER1 ER4-m1 repaired)
**Statement.** Fix a frame t. **For fixed selection weights χ_{t,·}, rates λ_t, step η_t and box β (each a function of the state and inputs before the frame), each output row's map D_{t−1} ↦ D_t (D = M − M₀) is non-expansive in ℓ2**, for every parameter value and every input; no eigenvalue of the linear part is below 0.

**Proof.** For row c, D_c ← clip(a_c D_c(I − P_c) + r_c, −β, β) with a_c = min(e^{−λΔt^ℓ}, e^{−r_min Δt}) ∈ [0, 1], r_c independent of D, P_c = (η/s) Σ_j χ_j w_{jc} φ_jφ_jᵀ, w_{jc} = ς_{jc} m_{jc}, s = max(1, ‖ς‖∞). With ‖φ_j‖ = 1, χ_j ≥ 0, Σχ_j ≤ ρ ≤ 1, 0 ≤ w_{jc}/s ≤ 1 and η ∈ (0, 1): 0 ⪯ P_c ⪯ ηρI, so I − P_c has spectrum in [1 − ηρ, 1]; the box is a projection. ∎

**Scope (stated, not hidden).** χ, η and λ read the state: the present tag reads z_t (her map's read at t − 1, so a function of D_{t−1}), and η, λ, q̂ read c°_{t−1}. The full map D_{t−1} ↦ D_t therefore has a Lipschitz constant that includes ∂χ/∂D times residual terms, and is **not** claimed non-expansive. The stop-gradient changes gradients, not this. What holds unconditionally: the oscillation CCEA2 found (an eigenvalue −1 from a summed gain of 2) cannot occur, because no frame's linear part has a negative eigenvalue, whatever the selection. In the join the selection also reads b_t; the statement is unchanged.

### 3.3 The join's propositions

Write ν = (θ, T_a, W_d), the need's parameters.

**Proposition 2 (writes are need-blind, for every parameter value).** For every value of the parameters other than ν and every input stream, the trajectories of the store 𝓘, the use u, the selection χ, the map M and the body b do not depend on ν.

*Proof, by induction over frames.* ν appears only in d̂_t, and d̂_t only in the read query of (3·rp-n). The read's output o enters (a) the forecasts (μ, σ²), which feed the loss and nothing carried; (b) the tag source z_t, which is defined at d̂ = 0, where W_d·0 = 0 removes ν. The body step reads x and the gap flag only. The write (2·rp) reads χ, η, λ, ρ, y, m, ς, φ; χ reads q̂ (from c°_{t−1}), ζ (from z and b), keys, bins, ages and π; none reads ν. So if the state at t − 1 is ν-free, so is the state at t; the base case is the life's birth (M₀, empty store, b*_∅). The one premise outside this file: **v10's contexts c, and the heads η, λ, q̂ that read them, read no output of the read** (v10.4 item 11, `rp.ctx_read_free`). ∎ In floating point: d̂ = [·]₊ returns +0.0 exactly on satiated coordinates, W_d·(+0.0) is ±0.0 for finite W_d, and adding a signed zero to a finite number returns it unchanged; z is computed with the port's term absent. Test: `rp.write_need_blind` (perturb θ, T_a and W_d, or set W_d = 0; 𝓘, u, χ, M and b bit-identical over a chunk, in both gradient modes).

**Proposition 3 (satiation exact, with history).** At any frame where d̂_t = 0 (every variable at or above its level at the horizon), her read of either person, for every window, equals the read of the need-free twin (W_d ≡ 0) bit for bit, **whatever d̂ was at any earlier frame.** Coordinate-wise: a variable at or above its level contributes exactly nothing to the read.

*Proof.* By Proposition 2 the twin's M_t, ζ_t and c_t equal the operation's bit for bit; the queries differ by W_d d̂_t = 0 (exact as above). ∎ **This is the property J-rb lacks** (§1.2 item 2).

**Proposition 4 (the need's reach is a bounded tilt of one read key).** The pre-norm query moves by ‖W_d d̂_t‖₂ ≤ ‖W_d‖₂ ‖θ‖₂ < 0.9·√8·‖W_d‖₂; the read stays M^p times a unit vector, so ‖o‖ is bounded by the map exactly as without need; nothing is written. It is monotone in the present lack only in this bound; the direction of the tilt is learned.

**Proposition 5 (the body, ER1's P0 and the half-step identity).** b ∈ (0, 1)^8 for any Δt and any rates; one step of Δt equals two of Δt/2 at constant rates. (Convex combination with weight e^{−Δt(k+ℓ)} ∈ (0, 1].)

**What is not claimed:** ER1's P2 (a record worth at most the present drive) and P3 (concave saturation) have no object here, since no record is priced; the KG exponents are not used. Whether a deprived variable's tilt suppresses an unrelated one's is left to nrm and the learned W_d (a reading, not a property).

### 3.4 G1 and G5 (ER4 §3.3 holds; the keep-code label, CCER1 ER4-m2)
- **G1, with the label owed:** "**χ, u and eviction read no item's target or residual, except through the operator's keep code n_j, whose criterion is the row's own** (EN2's `hers_reading`, D19 in EN2's form)." Tests: `rp.chi_target_blind` (perturb every y_j; χ, u, membership bit-identical) and **`rp.chi_flag_inputs_blind`** (with keep off, perturb every input of the keep flag, her surprise included; χ, u, membership bit-identical). With keep on, the second test is reported, not required.
- **G5 at "off"** (ς ≡ 1): a moment's write moves row c along φ_j by at most ηχ_j of its residual per replay; its size changes neither how often it is replayed nor how long it is kept. Join: nor does her need.
- **`rp.keep_reach`** (CCER3 §3.4 item 1): the replay share and the retention share of kept items against unkept items, per level of `keep_singular`, logged beside the G5 line, read by nothing; a level whose kept items are never replayed shows as such.

### 3.5 What the write cannot do (ER4 §3.5 holds)
No new hidden features within a conversation; no write of a moment never selected; credit truncated at the 60-s chunk.

---

## 4. Across gaps (labelled "synthetic gap law: shape in Δt set by construction; only the carry is scored")

**Order on a gap sub-step, fixed and stated** (v10.4's gap sub-step for per-frame families, CCER2 O-1; ER4 is per-frame, not an affine scan): on a frame with `inp.gap = 1`, under the host branch on `sch.any_gap[t]`, `SecondBase.forget(…, gap, Δ, Δt^clock)` runs **before** the frame step:
1. the map decays, exact in Δt: M̄ = M₀ + min(e^{−λΔt^ℓ}, e^{−r_min Δt}) ⊙ (M − M₀);
2. replay over the absence, only if the `gap_replay` budget is above 0: one write of mass ρ = b_gap σ(a_g + b_g log(Δt^clock + 0.01 s)), items chosen by her last pre-gap query and tag;
3. **join:** the body's gap step (Δt^b = Δt under "moves", 0 under "only fades");
4. the store is held: no item enters or leaves, use does not decay, ages advance by the real Δt.

Then the frame step runs on the first real frame after the gap, with its input and its write (`rp.gap_substep_equal`: sub-step plus frame equals the unfolded two-step sequence, bit for bit on synthetic gaps; this replaces ER4's `rp.gap_fold_equal`, which assumed a fold that is exact only for affine scans).

**Gap placement (CCER1 ER4-m4).** Gap replay is paid only by post-gap frames of the same chunk. **Iterator rule (v10.4 item 3): every synthetic gap is placed at least 100 frames (10 s) before its chunk's end;** the post-gap frames per chunk are logged (`iter.gap_margin`, histogram). Without the rule (a, b)_g could see almost no credit.

**The absence flow and `gap_replay`, drawn jointly on this slot** (CCER2 item 7; CCER3 §3.4): the harness draws (only fades, 0) and (moves, > 0) at equal shares where the set holds this slot; (only fades, > 0) and (moves, 0) are printed "not separable here" and never drawn or silently redrawn. In the join both of the slot's absence-flow sites follow the same draw: under "moves" the body relaxes toward the gap's balance and replay runs within the budget; under "only fades" the body is held and nothing is replayed.

**Labels printed beside `own.time`:** ER4's four (what is learned on synthetic gaps; the budget caps it; nothing new enters her state; `stopped` means no gap step), plus for the join: "what an absence does to the body's load is learned only on synthetic gaps (MLP_ℓ reads the gap flag)".

---

## 5. Training-side repairs

### 5.1 The store under checkpointing (CCER2 ER4-T2)
- **Overwrite log.** Per chunk and stream, every slot overwritten by an insertion or eviction is logged with its previous contents (≤ 14 slots × 3,093 B per frame; ≈ 25.9 MB per stream per chunk; ≈ 1.6 GiB reserved at B = 64). A 25-frame segment's recompute restores the store as it was at the segment's start by undoing the log backwards. (CCER2's alternative, an append-only buffer of N + 8,400 slots compacted once per chunk, has the same footprint; the log is chosen as engineering because it keeps one slot layout.)
- **Test `rp.recompute_equal`:** a segment's recompute equals the forward bit for bit (M, u, membership, χ), at every checkpoint of a chunk.
- Gradients are as ER4 said: the store's membership is not differentiated; gradients flow through χ's softmax over the selected logits and into the chunk-start projections.

### 5.2 Stale latents (CCER2 ER4-T1; CCER1 ER4-m5)
- **The fact (labelled):** c^w_j and z_{t_j} (and b_{t_j} in the join) are computed under the θ at the item's birth; only Θ_K, W_ζ and Θ_φ are re-applied per chunk. A training life spans up to ≈ 200 chunks (40 interactions of a few minutes), so a replayed item can be ≈ 200 optimiser steps old. Live, θ is frozen and the issue does not arise.
- **Repair (a training device; engineering, pre-registered, never by loss):** warm-start the host from the anchor checkpoint, and train the host's context network at ×0.1 the slot's learning rate for the slot's gate and run (an optimiser group, `opt.group_lr`).
- **`rp.key_drift`:** on a probe set of 256 items per run whose input windows are kept (≈ 10 MB), the cosine between an item's key from its stored latent and from a latent recomputed under the current θ, per chunk; printed with **the age distribution of replayed items' parameter versions** (the stamp of §where-list). Read by nothing. If drift exceeds a pre-registered 0.05 (1 − cosine) at the median replayed age, the report says so beside every result of the slot; no setting changes.
- **Not taken:** storing every item's input window and re-encoding the whole store per chunk (X3 A7 in full). It would remove the staleness but run the context network over 4,096 × 64 items per chunk; z, a read of the map itself, could not be recomputed at all without replaying the life. A tag is the state she was in, so its encoding-time value is what it means.

### 5.3 The join's body (ER1's trainability items, CCER2 ER1-T1 to T3, CCER1 ER1-m4)
- **T1 (NaN at exact satiation):** no square root appears (no Ψ); d̂ is a ramp. `rp.need_grad_finite` at satiated and near-satiated states in fp32.
- **T2 (an always-satiated variable cannot revive):** the ramp's backward uses a straight-through surrogate, ∂[u]₊/∂u ↦ σ(β_s u) with β_s = 20 (pre-registered), forward exact. `rp.need_surrogate_forward_equal`. θ − b̂'s drift per variable printed at every satiated share (ER1-m4).
- **T3 (slow body):** the body group {MLP_k, MLP_ℓ, θ̃, T̃_a, W_d} at ×10 the slot's learning rate (engineering, pre-registered). `rp.body_grad_share` logged at the gate.
- **Alive conditions, pre-registered per variable** (printed, never decided): satiated share of frames within (1 %, 99 %); body-group gradient share above 10⁻³ of the global norm; time constant inside the rate bounds on ≥ 1 % of frames. A variable that fails is reported "not alive on Seamless"; nothing is cut.

---

## 6. Principle 3: routes from his raw values, and the defining test

ER4 §5 holds route by route (keys, query, tags, χ, u, membership and eviction read her contexts, her map's read and the row codes only; his targets move only M•). **Join:** the body reads him only as her body reads him (ĝ• through R, EN2's door), and the need port reads only her body. `p3.her_state[replay]` is extended to b, d̂ and the need-keyed read: perturb his raw channels at step time; her M°, χ, u, membership, every her-side item field, b and her read are bit-identical at every cell of singular evening × keep × criterion × floor × `floor_reach` × K4 reading × `gap_replay` × `p3_form`. Under `weak` it is reported, not required. Live, the store holds feature-derived latents and lived bin means, never raw video or audio (Principle 7).

---

## 7. Shapes, parameters, state, cost

- **Inputs per stream per 100-ms step:** v10's host inputs (both people's cleaned frames and validity 2 × 65; contexts 2 × 512; the writer record ≤ 14 items with c^w 512 fp16, y 130, m 130, ς 130, n), `wr.z` (455 fp16 at each item's birth, from a 60-s ring); join: ĝ° and ĝ• (2 × 130 from the readings cache) and `wr.b` (8 fp32 at birth).
- **Outputs:** (μ, σ²) of both people × 7 windows; o^r [2, 910]; logs as histograms.
- **Parameters.** Main (ER4's, 189,432 ≈ 0.19 M): Θ_K 33,856; Θ_Q 33,856; Θ_ρ 32,832; W_ζ 7,280; A 256; Θ_φ 5,184; s_χ 1; α 15; e_h 112; M₀ 8,320; η heads 1,026; Θ_λ 66,690; (a_g, b_g) 4. **Join adds 69,664:** MLP_k 34,440; MLP_ℓ 34,568; θ 8; T_a 8; W_d 512; W_ζ +128 → **259,096 ≈ 0.26 M.** v10's shared parts ≈ 0.83–0.95 M; trained ≈ 1.02–1.21 M.
- **State per stream:** M 8,320 fp32; the store 4,096 × 3,061 B (main) / 3,093 B (join) ≈ 12.0 / 12.1 MB; the z ring 0.55 MB; join: b 8 fp32. At B = 64 ≈ 0.75 GiB of stores, plus the overwrite log ≈ 1.6 GiB reserved.
- **Cost per frame** (B = 1, forward MACs, this slot only): ER4's ≈ 1.9 M (insertion projections ≤ 0.65 M, scores over N + 14 items ≈ 0.33 M, write over R = 16 items ≈ 0.27 M, read ≈ 0.33 M, chunk-start re-key ≈ 0.32 M amortised). Join adds the body (≈ 0.07 M), the need-free read for z (≈ 0.06 M) and the tag's extra width (≈ 0.01 M): **≈ 2.0 M.** With the host's shared parts ≈ 7.5–8.2 M live; on the Mac the store is 12 MB and the frame cost negligible against 100 ms.

---

## 8. Forward pass (v10.4 `SecondBase`; ≤ 30 lines; shapes)

`map_step` (v10.1 §2.4) runs the contexts, keys, the keep flag, `sing.apply`, Π, D_θ and the rows; `acts_allowed = False`. B streams; p ∈ {0 her, 1 him}, 65 rows each; N = 4,096; J ≤ 14 new items; R = 16. `cfg.need` is a run-level flag (main: off; join: on).

```python
class Replay(SecondBase):                                                   # second='replay' (ES5); acts_allowed=False
    keep_lag, needs_reading = 'buffer', False; init_state = lambda s, cfg, B: RPState.birth(s.M0, B, N=4096, body=s.b_rest if cfg.need else None)
    def prepass(self, ch, st, W, cfg):                                      # once per chunk under current theta: k, zeta, phi of stored items
        k = nrm_(self.ThK(cat(st.cw.float(), self.e[st.h]))); zt = nrm_(self.Wz(cat(st.z.float(), st.b) if cfg.need else st.z.float()))
        return st.replace(k=k, zeta=zt, phi=nrm_(self.Thp(cat(k, zt))))  # [B,N,64],[B,N,16],[B,N,64]
    def rates(self, hd, cfg, u): c = hd.c[:, 0]; return Rates(lam=softplus(self.ThL(c)), eta=sigmoid(self.a_eta(c)), q=nrm_(self.ThR(c)))
    def body(self, b, x, gap, dt):                                          # (1·rp-b) body, her seat; rates read x and gap only (I23)
        k, l = Lam(self.MLPk(x)), Lam(self.MLPl(cat(x, gap))); bs = k/(k + l); return bs + (b - bs)*exp(-dt*(k + l)), l   # [B,8]
    def forget(self, Z, dt, dt_real, dt_clock, gap, rt, cfg, u):            # v10.4 gap sub-step, before the frame step (§4)
        a = minimum(exp(-rt.lam*dt), exp(-cfg.r_min(u)*dt_real)) if cfg.pull_on(u) else 1.
        Z = Z.replace(M=self.M0 + a[..., None]*(Z.M - self.M0), age=Z.age + dt_real)
        rho = gap*cfg.gap_budget(u)*sigmoid(self.ag + self.bg*log(dt_clock + .01))           # 0 at budget 0 (joint draw with the flow)
        Z = self.replay(Z, rt, rho, new=None, lived=0.) if cfg.gap_budget_on else Z; return Z.replace(b=self.body(Z.b, Z.x_prev, gap, dt_real*cfg.flow_moves(u))[0]) if cfg.need else Z
    def write(self, Z, wr, H, nrm, cfg, u, bucket):                         # living is replay at age 0
        if cfg.need: Z = Z.replace(b=(bl := self.body(Z.b, H.ghat, H.gap, H.dt))[0], l=bl[1])
        Z = self.replay(Z, Z.rt, rho=1., new=self.items(wr, Z, cfg, u), lived=1.)  # items carry z, b at birth; version stamp
        return Z.evict(N=4096, by='u', tie='younger', log=Z.ovlog), None    # overwrite log for exact recompute (§5.1)
    def tag(self, Z, cfg): return nrm_(self.Wz(cat(Z.z_prev, Z.b) if cfg.need else Z.z_prev))   # present tag [B,16]; sg'd sources
    def replay(self, Z, rt, rho, new, lived):
        C = Z.items.cat(new) if new is not None else Z.items                # I_{t-1} ∪ C_t
        lg = self.s*ein(C.k, rt.q) + ein(C.zeta, self.tag(Z, self.cfg) @ self.A.T) + self.alpha(C.h, C.age) + log(C.pi)
        idx, chi = topR_softmax_null(lg, R=16, a0=self.alpha0); chi = rho*chi   # [B,16]; sum <= rho
        ph, y, w = C.phi.at(idx), C.y.at(idx), C.msig.at(idx); s = maximum(1., C.sig.at(idx).amax((-1, -2)))
        e = (w/s[:, None, None])*(y - ein(Z.M, ph))                         # [B,16,130]
        M = self.M0 + clip_elem(Z.M - self.M0 + rt.eta_rows[:, :, None]*ein(chi, e, ph), self.beta)   # (2·rp)
        return Z.replace(M=M, items=C.replace(u=C.u*self.gamma_u**lived + scatter(idx, C.pi.at(idx)*chi)))
    def mread(self, Z, q, cfg):                                             # (3·rp-n); q [B,7,64] pre-norm Theta_Q output
        zt = bc(self.tag(Z, cfg), q); o0 = ein(Z.M, nrm_(self.Thp(cat(nrm_(q), zt))))       # need-free read -> z_prev
        d = ramp_st(self.theta - Z.b*exp(-self.Ta*Z.l), beta_s=20.) if cfg.need else None   # [B,8]; exact forward, surrogate backward
        return (ein(Z.M, nrm_(self.Thp(cat(nrm_(q + d @ self.Wd.T), zt)))) if cfg.need else o0), o0   # (read, need-free read)
```

**Notes.** After the read the host stores z_prev ← sg(her half of the need-free read o0) and pushes it into `wr.z`; `wr.b` receives b. Every Python branch is on a run-level flag or a host integer (`sch.any_gap`); per-stream choices go through masks. A stream with no live item gets a zero move and no NaN (`rp.nan_free`).

---

## 9. Training data, objective, recipe, baselines, price

### 9.1 Data
The Seamless Interaction train split through the harness's loader (training/data/loader.py) as 100-ms windows of both people: 65 live channels each (`face_bs` 52, `head_deg` 3, `voice` 9 with f0 NaN where unvoiced, log(1 + `stt_word_emits`)), `face_present`, Δt and gap flags, the life's reset; voice inputs from the harness's one offline-cleaned stage. Lives of 4–40 chained interactions of the same pair under the synthetic gap law (labelled), gaps placed ≥ 100 frames before a chunk end. Whoever sits in seat 0 is "her". Turn labels are never inputs. Validation and test with `eval_disjoint`. Similar real dyadic data only through the same pipeline; none booked. **No data was opened.**

### 9.2 Objective
- **L_total** = v10's per-horizon masked Gaussian NLL of both people's future features over the seven windows, through (3·rp) or (3·rp-n), the VIB term, and the K4 terms at shares (0.4, 0.2, 0.4) with the word clause at factor 1 and (iii)'s two labelled forms. **Nothing else:** no replay loss, no reconstruction, no distillation, no inner loss, **no body loss, no drive, no reward.** No term rewards his expressions; his frames are targets scored symmetrically with hers.
- **Why this makes her state carry what brief.md asks:**
  - *Principle 2:* the only path from a pair's history beyond the context to her forecasts is M, and the only way into M is a replay; the likelihood pays the selection, the tag, the rates and (through use) retention. In the join the body's variables are innate in form only (bounded, two learned rates, a learned level each); what fills or drains them is learned, unnamed.
  - *Principle 6:* nothing is maximised. The need is satiable by construction (Proposition 3, history-exact), it keys a read only, and it never selects, writes or scores anything (Proposition 2).
  - *Principle 10:* replay is the core's write line, paid by the one likelihood (CCER3 ruling 10).
  - *Brief.md S0 (need-conditioned attention):* her anticipated lack forms part of the query over her memory; what she expects is not bent by it (D6).

### 9.3 Recipe (written before any run)
1. R pre-fitted and frozen (hash), on the one cleaned voice stage; the host warm-started from the anchor checkpoint, its context network at ×0.1 (§5.2).
2. Phase 0a: **`perf.block_profile` on a 64 × 600 chunk at N = 4,096, before any set holds this slot** (CCER2 §5.4), 3090 and 4090 apart. Phase 0b: §10's tests.
3. v10's S-row structure with `second = replay`; B = 64, L = 600; checkpoints every 25 frames with the overwrite log; AdamW on the harness's schedule (lr from {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0); the join's body group ×10; bf16 inside MLPs and heads only; fp32 state.
4. Operator rows drawn per stream as the harness draws them; (absence flow, `gap_replay`) jointly (§4); `floor_reach` ½ / ½ where a floor is drawn.
5. **Gate cells at equal state** (configurations, never adopted by loss): L-φ, L-χ, sham tags; the age-0 corner; uniform replay; EQ2 `line` memory if EQ2 is not in the set. **Join:** the need-free twin (W_d ≡ 0; this is J-rp-h, whose body then receives no gradient, so it is run once with the body at its initialisation and once with the body copied from the trained join: both printed); ER4 main at equal parameters (body tag zeroed); L-bχ.
6. No stage B (no acts).

### 9.4 Baselines it must beat (held-out multi-horizon NLL of both people, per cell, never pooled)
The age-0 corner; uniform replay (Rolnick et al.'s strong null); the tag lesions; EQ2 `line` memory and v10's map S where the set holds them; a matched GRU and a Mamba-style SSM at equal trained parameters (full set only). **Join:** its need-free twin (if it does not beat it on frames with d̂ ≠ 0, the report says "need-keyed recall did not pay on Seamless"); ER4 main at equal state; ER1 alone at its own state (for scale, not equal state).

### 9.5 Memory on the card (24 GB; reserved = allocated × 1.15; ≥ 1.8 GiB with a display)
ER4's 11.1–14.8 GiB reserved, plus the overwrite log ≈ 1.6 GiB (CCER2): **headroom ≈ 5.9 GiB with a display.** Join: + items' body fields (8 MB), the body's activations per 25-frame segment and the need-free read (< 0.1 GiB), the key-drift probe (10 MB): **≈ 5.8 GiB.** Passes.

### 9.6 κ̂ per block (CCEQ2's one footing; EQ1's type priors; not measured)
| Block | Shares | 4090 / 3090 | L-heavy |
|---|---|---|---|
| ES5 main | L 0.50, T 0.25, W 0.20 (the log adds bandwidth), other 0.05 | **1.30 / 1.67** | 1.14 / 1.34 |
| J-rp-hq | L 0.50, T 0.26, W 0.19, other 0.05 | **1.29 / 1.68** | ≈ 1.14 / 1.34 |

### 9.7 GPU-hours (data-centre = A100-80G-class GPU-h, low–high (central); home = one 24-GB card; arithmetic in price.py, not evidence)

**The narrowed price (CCER2).** ER4 priced its core as EO2's line-only memory lean (15.8–34.0; 23.4 net) × a step ratio of 0.9–1.25. The ratio is the only factor this slot owns. Its frame MACs are 0.9–1.0 of EQ2's, so the ratio is set by launches: ≈ 8 more small kernels per frame (top-R, gathers, scatter, eviction) and 2 for the log, on ≈ 40, so **1.0–1.2 (central 1.1)**; below 1.0 is not credible once the log is in. The rest of the width is EO2's own core range, which only phase 0a's profile can narrow; it runs before any set holds this slot.

| Item | Data-centre |
|---|---|
| core: 15.8–34.0 (23.4) × 1.0–1.2 (1.1) | 15.8–40.8 (25.7) |
| five gate cells at equal state (L-φ, L-χ, sham, age-0 corner, uniform) | 5.0–7.0 (6.0) |
| EQ2 `line` cell (dropped where EQ2's memory is in the set) | 1.0–1.4 (1.2) |
| phase 0b tests (ER4's and this file's) | 0.1–0.2 (0.15) |
| **ES5 main lean** | **21.9–49.4 (33.1)** (ER4 filed 20.3–51.0 (31.9)) |
| join: body, need-free read, wider tag (+5–8 % of the core) | 1.3–2.0 (1.7) |
| join gate cells: need-free twin, ER4 at equal state, L-bχ | 3.0–4.2 (3.6) |
| **J-rp-hq lean** | **26.2–55.6 (38.4)** |

**Per card (one footing):** main 4090 ≈ 42.9 h (1.79 days), 3090 ≈ 55.3 h (2.30); join 4090 ≈ 49.6 h (2.07), 3090 ≈ 64.3 h (2.68). On its own (+ R 1.5, v10's tests 0.3): main 34.9 → 1.89 / 2.33 / 2.91 home days at κ 1.3 / 1.6 / 2.0; join 40.2 → 2.18 / 2.68 / 3.35.

**Sets** (arithmetic on filed blocks; anchor 146.9 + EN2 lean 20.75 = 167.65; K2 = + EQ6 15.7 + cache 0.75; CCER3's set = shared base + EQ6 + ER1, 200.36; none ranked, none chosen; the final set is the operator's):

| Set (not a ranking) | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| anchor + EN2 + ES5 main | 200.7 | 10.9 / 13.4 / 16.7 |
| anchor + EN2 + J-rp-hq | 206.0 | 11.2 / 13.7 / 17.2 |
| K2 + ES5 main | 217.2 | 11.8 / 14.5 / 18.1 |
| K2 + J-rp-hq | 222.5 | 12.1 / 14.8 / 18.5 |
| CCER3's base + EQ6 + ER1 + J-rp-hq (the body trained twice, in two families) | 238.8 | 12.9 / 15.9 / 19.9 |

What the join adds to a first set: the only state in which replay, state tagging and a satiable need are trained together, with the need provably kept out of every write; the need-free twin as an exact contrast. What it does not train: her acts, ϑ_N.

---

## 10. Hosting: the interface this slot needs from v10.4 (ES1 writes it in parallel)

| # | Item | Need | Test |
|---|---|---|---|
| 1 | protocol | `SecondBase` with `init_state`, `prepass`, `rates`, **`forget(…, gap, Δ, Δt^clock)`** (CCER2 O-4: the gap hook on `SecondBase`, not `Family.gap_replay`), `write`, `mread` returning (read, need-free read), `stats`, `aux_out`; `acts_allowed = False` | `slot.conform.protocol`, `signature` |
| 2 | gap sub-step | the host branch on `sch.any_gap[t]`: gap sub-step, then the frame step on the first real post-gap frame (CCER2 O-1) | `slot.conform.gap_fold` against the two-step sequence; `rp.gap_substep_equal` |
| 3 | iterator | synthetic gaps ≥ 100 frames before a chunk end; post-gap frames per chunk logged | `iter.gap_margin` |
| 4 | writer record | `wr.z` (her need-free code° at t − 1, fp16, 60-s ring); **join: `wr.b`** (8 fp32); `wr.sing`; a per-item version stamp | `rp.z_ring_causal`, `rp.z_need_free` |
| 5 | buffers | the store with its **overwrite log** declared as a checkpointed buffer | `rp.recompute_equal` |
| 6 | optimiser groups | host context ×0.1 for this slot; the join's body group ×10; warm start from the anchor checkpoint | `opt.group_lr`; `rp.key_drift`, `rp.body_grad_share` (logs) |
| 7 | keep | the flag ring before `sing.apply`; **the flag's inputs exposed to the test harness** | `slot.conform.keep_lag`, `keep.k4_count`, `rp.chi_flag_inputs_blind` |
| 8 | u map | `floor_reach` ∈ {map only; map and store} as a [P-ES5] placement slot; **the joint draw of (absence flow, `gap_replay`)** with the two raising cells excluded and printed | `rows.u`, `rows.joint_flow_replay` |
| 9 | drains | `SecondBase.drain(st, scope, d)`: full → M → M₀, store emptied; rate → d share in π; his side → his rows of M and of every item masked | `rp.drain_birth`, `rp.his_drain` |
| 10 | readings cache | ĝ° and ĝ• for the join's body (the cache ER1 uses) | `allo.cache_hash` |
| 11 | **context certificate** | **v10's contexts c and the heads reading them (η, λ, q̂) read no output of any read** | **`rp.ctx_read_free`; `rp.write_need_blind`** (Proposition 2 rests on it) |
| 12 | registries | routes RP1–RP6 under O11- (now [P-ES5]); engineering: N, R, γ_u, u₀ = 0, the α init, β, r_lo, r_b, ξ_max, β_s, the learning-rate multipliers, the probe size, the drift threshold | `slot.conform.routes`, `rows.no_place` |
| 13 | κ tag map | §9.6's shares | `perf.card_timing` |
| 14 | hosted table | "[P-ES5] `second = replay`: main 461 / 461; J-rp-hq 698 / 777; acts off; lean 33.1, join 38.4" | CCES1 recounts |
| 15 | patch | with this slot unconfigured, v10.4 / v18 equal v17 bit for bit on every EQ setting (`nest.v17_1`) | `nest.v17_1` |

**New tests of this file** (phase 0b, synthetic tensors): `rp.contraction` (eigenvalues of I − P in [0, 1] at fixed selection, every level), `rp.off_inert`, `rp.chi_target_blind`, `rp.chi_flag_inputs_blind`, `rp.g2_flag_blind`, `rp.items_lived`, `rp.rekey_chunk`, `rp.gap_budget_zero`, `rp.store_held_gap`, `rp.gap_substep_equal`, `rp.recompute_equal`, `rp.drain_birth`, `rp.his_drain`, `rp.nan_free`, `rp.topR_grad_finite`, `p3.her_state[replay]`; join: `rp.write_need_blind`, `rp.z_need_free`, `rp.satiated_read_twin` (Proposition 3, bit-equal at d̂ = 0), `rp.need_grad_finite`, `rp.need_surrogate_forward_equal`, `rp.body_bounds` (Proposition 5), `rp.ctx_read_free`.

---

## 11. Comparison with existing operations

### 11.1 Table

| Operation | What it keeps and how it writes | What this slot can represent or learn that it cannot (stated, not shown) |
|---|---|---|
| **Attention** | every past token, read by similarity; nothing written | a constant-size map rewritten by chosen past moments in a learned order; persistence by reuse. Join: a need term that tilts one read key and vanishes exactly at satiation with history, where an attention bias (ALiBi-like) has no such guarantee |
| **SSMs (S4, Mamba)** | a linear state written by the present input, input-dependent decay | spaced rewriting by old moments. The join's body *is* Mamba's zero-order hold with A = −(k + ℓ), Bx = k, kept in the box; the novelty is not the scan but where its lack may act |
| **Linear attention, fast weights, DeltaNet, gated DeltaNet** | an associative matrix written by the present key and value | the age-0 corner is gated DeltaNet with up to 16 weighted writes per step; added: selection over stored items, a tag in the key, retention by use, non-expansiveness at fixed selection for every parameter value |
| **Kalman fast weights (v10's map), EQ5's RLS** | a matrix with certainty | LMS, not RLS: no certainty, so no conditioning to protect; the stability argument is the contraction of §3.2 |
| **LSTM / GRU** | a gated vector | per-row rates act as forget gates; the store sits outside the gated state and re-enters only by replay |
| **NTM / DNC** | content-addressed slots written by the present | the slots are never read by the output; they write a separate map (complementary systems) |
| **Experience replay (DQN, PER, CLEAR)** | a buffer sampled to train weights offline, by TD error (PER) or uniformly | replay writes a per-life state inside the forward pass, differentiable end to end; priority is learned and reads no error |
| **Generative replay** (Shin et al.; van de Ven et al.) | generated samples labelled by the old solver | lived moments with their lived futures; context gating as the tag in the write key; no regenerated targets (§14) |
| **CLS** (McClelland et al. 1995) | fast store, slow learner, hand-set rates | selection, tag content, rates and retention all learned |
| **Mattar and Daw 2018** | priority = gain × need (expected occupancy), a value-based planner | no value and no gain (Principle 6); the occupancy-like "need" is the learned tag congruence; a homeostatic need never sets priority (§1.2) |
| **EQ2** (nearest frozen line) | a two-layer net per person written by every closing writer | written only by replay; selective rewriting across an absence; tags. EQ2 learns hidden features online and certifies each step's decrease, which this slot cannot (J-rp-ta, §11.3, would add that) |
| **The map family with store on** | late writes plus replays, with certainty | one write kind, a tag, retention by use, no residual read in selection |
| **ER1** | a satiable body whose incentive biases a 60-s ring read | the join keeps ER1's body, drops its record pricing, and moves the need from a ring read to the read of a map written by replay; satiation is history-exact (Proposition 3); ER1's ring holds a moment one minute, this store until use evicts it |

### 11.2 Special cases (exact by settings)
- Age-0 corner (N = 0 retained, ζ ≡ 0): a gated delta rule over v10's writers; along EQ2 `f = linear, line`'s direction, with learned length Σηχ.
- One item, ρ = χ = η = 1, ς ≡ 1: NLMS with unit-norm keys.
- ζ ≡ 0 and uniform χ: reservoir replay into a linear map (CLEAR's null without cloning).
- b_gap = 0 or `absence_clock = stopped`: gaps only fade.
- **Join at W_d ≡ 0:** J-rp-h (CCER3's form) with an untrained body; **at W_d ≡ 0 and the body's tag part zeroed:** ES5 main bit for bit. **At d̂ ≡ 0 on a stream:** its read equals the need-free twin's (Proposition 3).
- Neither EQ2 nor the map family is a special case of this slot, nor it of them (CCER1).

### 11.3 J-rp-ta: replay selection writing EQ2's network (written and counted against EQ2's 723)

EQ2's (1·ta″) with its writer set replaced by the replayed items (weight χ_{t,j} m_j ⊙ sg(ς_j), the keep code moved from ω into π), the store and χ displayed inline; (2s) with **η̄ scaled by the replayed mass Σ_jχ_{t,j}** (+9 tokens; the reason follows); (3·ta″) with o read through the present tag.

$$
\textbf{(1·rp-ta) inner loss over the replayed items}\qquad \ell_t(W)\;=\;\tfrac12\sum_{j\in\mathcal I_{t-1}\cup\mathcal C_t}\Big\|\big(\chi_{t,j}\,m_j\odot\mathrm{sg}(\varsigma_j)\big)^{\odot\frac12}\odot\big(y_j-f_W(\phi_j)\big)\Big\|^2,\qquad f_W(k)=\big[\,W^{p}_2\tanh(W^{p}_1k+b^{p}_1)\,\big]_{p\in\{\circ,\bullet\}},\quad \phi_j=\mathrm{nrm}\big(\Theta_\phi[\,k_j;\,\zeta_j\,]\big),\quad k_j=\mathrm{nrm}\big(\Theta_K[\,c^{w}_j;\,e_{h_j}\,]\big),\quad \zeta_j=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}(z_{t_j})\big),\quad \mathcal I_t=\operatorname{top}^{\,u_t}_{N}\big(\mathcal I_{t-1}\cup\mathcal C_t\big),\quad u_{j,t}=\gamma_u^{\,\delta t_t}\,u_{j,t-1}+\pi_j\,\chi_{t,j},\quad \chi_{t,j}=\rho_t\operatorname{softmax}^{R}_{j\in\mathcal I_{t-1}\cup\mathcal C_t\cup\{\varnothing\}}\big(s_\chi\,\hat q_t^{\top}k_j+\zeta_j^{\top}A\,\zeta_t+\alpha_{h_j}(a_j)+\log\pi_j\big),\quad y^{\circ}_j=\tilde y^{\circ}_j-(1-\upsilon)\odot\mathrm{sg}\big(a^{w}_j-a^{{\rm tw},w}_j\big)
$$

$$
\textbf{(2s·rp) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\big[\Delta^b_t\big]_{b\in\mathfrak B},\quad \Delta^b_t=\operatorname{clip}_{\epsilon^b}\!\Big(\bar\eta^b_t\textstyle\sum_j\chi_{t,j}\,\frac{\|g^b_t\|^2\,g^b_t}{\epsilon_0+\|\partial_{W^b}r_t(\bar W^{<b}_t)\,g^b_t\|^2}\Big),\;-\tau,\;\tau\Big),\quad g^b_t=\nabla_{W^b}\ell_t(\bar W^{<b}_t),\quad \bar W^{<b}_t=\bar W_t-\big[\Delta^{b'}_t\big]_{b'<b},\quad \bar W_t=W_0+\min\!\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(W_{t-1}-W_0)
$$

$$
\textbf{(3·rp-ta) read and act}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[f_{W_t}\big(\mathrm{nrm}(\Theta_\phi[\,\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,]);\,\zeta_t\,])\big)\Big]_{h=1}^{7},\quad \zeta_t=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}(z_t)\big),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\quad \hat c_t=\big(\hat q_t,\hat z_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\breve r_{t-1});\,\mathrm{Conv}_g(e^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c_t=\big(\hat q_t,\,\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t\big),\ c^{\rm tw}_t=c_t\big|_{W_{t-1}\to W_0},\ e^{\circ}_t=R(\tilde y^{\circ}_t,v^{\circ}_t)-(1-\upsilon)\odot\mathrm{sg}\big(c^{w}_t-c^{{\rm tw},w}_t\big),\ x^{\rm cd}_t=\big[e^{\circ}_t;\,v^{\circ}_t\odot(y^{\circ}_t-\mathrm{sg}(\bar a^{\circ}_t))\big],\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

| Line | EQ2 `line` | **J-rp-ta** | Change |
|---|---|---|---|
| (1) | 161 | **316** | +155: the store, use, χ and the tagged key inline |
| (2) | 163 | **172** | +9: Σ_jχ_{t,j} on η̄ |
| (3) | 399 | **430** | +31: the present tag in o |
| **total** | **723 / 644** (R wr. / sym.) | **918 / 839** | **+195 (+27.0 % / +30.3 %)**; state rules 3 (membership, u, W) against EQ2's 1 (W) |

**Why η̄ carries Σχ.** EQ2's line step Δ = η̄‖g‖²g/(ε₀ + ‖Jg‖²) is invariant to a common rescaling of the inner loss's weights (ε₀ aside; CCEQ3 §3.2). Without the factor, the null item's mass and the gap budget ρ_t would set nothing: a frame that chose to write almost nothing would still take EQ2's full line step on whatever it chose. With it, the step is at most the line step (Σχ ≤ ρ ≤ 1), so EQ2's exact-decrease certificate still holds at the smaller η̄. **Labels carried:** a lone replayed item is fitted at the normalised step at every singular-evening level below the scale (CCEQ3's EQ2 objection, unchanged here); Proposition 1 does not carry (EQ2's net is nonlinear; its own certificate replaces it); y°_j stores her act's twin difference at the item's birth, so ϑ_N's site (EQ2's υ, `lived_share`, engineering) sits in every replayed item. **Not proposed for a set by this file;** priced only as EQ2's memory and acts (33.95) + this slot's store and selection (≈ +6–9) + the gate cells, for whoever proposes it.

### 11.4 Refused joins
- ER4 inside the map family's (1S)/(2S) (four assignments).
- A second store read by the output (four lines).
- **A need-biased selection in any form** (§1.2).
- ER1's ring read beside this map's read (two reads of different states, four lines).

---

## 12. Objections from the ER critics, each with its repair and where it sits

**Against ER4 (the parent).**

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCER1 ER4-m1 | "non-expansive for every θ and every input" is conditional on the selection | Proposition 1 restated: fixed χ, λ, η, β; the full map's Lipschitz constant not claimed; the −1 eigenvalue still excluded | §3.2 |
| 2 | CCER1 ER4-m2 | "no residual enters χ" holds except through the keep code | label "except through the operator's keep code n_j, whose criterion is the row's own"; `rp.chi_flag_inputs_blind` at keep off | §3.4; §10 item 7 |
| 3 | CCER1 ER4-m3 | τ means three things | tag ζ, box β, bias α; τ only the horizon; token-neutral (461 unchanged) | equations; where-list |
| 4 | CCER1 ER4-m4 | gap replay earns credit only in the post-gap part of its chunk | gaps ≥ 100 frames before a chunk end; post-gap frames logged | §4; §10 item 3 |
| 5 | CCER1 ER4-m5 | stored latents of θ at birth | per-item version stamp; age distribution of replayed versions per chunk, logged | §5.2 |
| 6 | CCER1 (check table) | not a special case of EQ2 or the map family | stated; J-rp-ta written and counted (918 / 839, +27 %) | §11.2; §11.3 |
| 7 | CCER2 ER4-T1 | stale latents mismatch keys and queries early in training | warm start; host context ×0.1; `rp.key_drift` with a pre-registered print threshold; live exact (label) | §5.2; §10 item 6 |
| 8 | CCER2 ER4-T2 | the store under activation checkpointing | overwrite log (+1.6 GiB; headroom 5.9); `rp.recompute_equal` | §5.1; §9.5 |
| 9 | CCER2 ER4-T3; price | per-frame hard selection; the widest price in the round | standard; step ratio narrowed to 1.0–1.2 by a launch count; `perf.block_profile` before any set holds the slot; 33.1 (21.9–49.4) | §9.7; §9.3 |
| 10 | CCER2 O-1 | per-frame families need a gap sub-step | `forget` as the sub-step under `sch.any_gap`; order stated; `rp.gap_substep_equal` | §4; §10 item 2 |
| 11 | CCER2 O-4 | `Family.gap_replay` on the wrong protocol | `SecondBase.forget(…, gap, Δ, Δt^clock)` | §10 item 1 |
| 12 | CCER2 item 7 | host items: `wr.z`, `floor_reach`, the joint (flow, budget) draw, the store log | all in §10 | §10 items 4, 5, 8 |
| 13 | CCER3 §3.4.1 | `keep_singular`'s level can be inert unseen | `rp.keep_reach` per level, beside G5, read by nothing | §3.4 |
| 14 | CCER3 §3.4.2 | `floor_reach` worded as a question | reworded as a placement fact beside the floor row (§13.1) | §13.1 |
| 15 | CCER3 §3.4.3 | Seamless's thin pair data | label beside L-φ: "≈ 1.2 sessions per person; the tag lesion at gate scale tests specificity within sessions and chained synthetic lives, not months of living" | §15 |
| 16 | CCER3 (erasing) | erase is erase in the map only | the row's level named "erase in the map; earlier moments retained in the store may be rewritten by replay"; strict erase n.r. (it would need target-keyed eviction, a G1 break) | §13.1 |
| 17 | CCER3 (absence flow) | tie with `gap_replay` | joint draw; two cells printed n.r., never silently redrawn | §4 |
| 18 | CCER3 (engineering) | γ_u and N set how long an unreplayed moment can still be replayed | label: "engineering, pre-registered; not a level of the floor, `mourn.drains` or `ache.ages`; the store's age histogram printed" | §13.5 |

**Against ER1, where they touch the join.**

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 19 | CCER1 ER1-S1 (serious) | a record is valued by intake with load left out | **no record is valued in the join** (no outcome map, no incentive per item); the need is the body's own anticipated lack under load (b̂ = b ⊙ e^{−T_a ℓ}), so load is in; ER1's wording or full-step arm stays ES2's | §1.4; (3·rp-n) |
| 20 | CCER1 ER1-m1 | P3 and P5 wording | P2, P3, P5 not claimed here (no record pricing, no drive); Propositions 2–5 stated instead | §3.3 |
| 21 | CCER1 ER1-m2, m3 | ϑ_N's coordinates; satiation at the act's frame | acts off: ϑ_N has no site in the join (warning); "satiated" is per frame of the read (Proposition 3 names its frame) | §13.1; §3.3 |
| 22 | CCER1 ER1-m4 | the leak moves θ at satiation | the surrogate's drift printed per variable at every satiated share | §5.3 |
| 23 | CCER2 ER1-T1 | NaN at exact satiation | no square root; `rp.need_grad_finite` | §5.3 |
| 24 | CCER2 ER1-T2 | an always-satiated variable cannot revive | straight-through surrogate (β_s = 20), forward exact | §5.3 |
| 25 | CCER2 ER1-T3 | the body learns ≈ 10× slower | body group ×10; `rp.body_grad_share` | §5.3 |
| 26 | CCER2 (special case) | at β = 0 ER1's body is untrained; the same holds for J-rp-h | the need port is the body's training path; the need-free twin booked with the body frozen and unfrozen | §1.3; §9.3 |
| 27 | CCER3 ER1 | `allo.his_share` probe | carried: the share of each variable's intake that his half of x supplies (intake with his half zeroed against full), read by nothing | §13.1 |
| 28 | CCER3 ER1 | `allo.records_lived` | the store holds lived items only (`rp.items_lived`, `guard.rp_items_lived`) | §13.3 |
| 29 | CCER3 ER1 | a fence keeping drive gradients from any act head | no act head (`acts_allowed = False`); `guard.rp_need_no_act`: in any later join with acts, d̂ and W_d reach no act head | §13.3 |
| 30 | CCER3 ER1 | his-only drain: n.r. or a his-half mask | for the join's body both offered, none chosen (§13.1) | §13.1 |

**Against the joins (all three critics).** The need-biased selection: refused with five reasons and three attempted forms (§1.2); the written join keeps writes need-blind and satiation history-exact (§3.3).

---

## 13. Configuration: operator rows, switches, guards (none decided; no default; none chosen or labelled as chosen)

### 13.1 Rows with a site here (drawn per stream where the harness draws them; settable live)

| Row | Code path here (main; join where it differs) |
|---|---|
| **The singular evening (`innovation_bound`)** | ς per item per channel in (2·rp), with the displayed scale. G5 at off: "a moment's write moves the map along its key by at most ηχ of its residual per channel per replay; its size (join: and her need) changes neither how often it is replayed nor how long it is kept". `dilute` acts on a lone item too; at `learned` above 1 a level sets how items weigh against each other within the frame |
| **`keep_singular`; criterion; `keep.decay`; hold; `keep_vs_floor`** | placed in π_j: n-fold replay propensity (log n in χ) and retention (n in u), at most N_keep items; criterion n reads `hers_reading` (D19 in EN2's form); `rp.keep_reach` logged. "Kept" means "more often rewritten and longer retained in the store", never permanence in the map. `exempt` and hold n.r.; `keep_vs_floor` representable under `floor_reach = map and store` only |
| **Permanence floor; `floor_reach`** | r_min in M̄ on the real Δt. **Placement fact, beside the floor row (CCER3's wording):** "on a replay host the floor's rate can act on the map only, or on the map and the store's replay propensity; both are drawn; under 'map only' the floor's level does not bound how long a stored moment can still rewrite her map (replay after an absence can restore what the floor faded), so results under 'map only' are not reported as the floor's effect." ½ / ½ where a floor is drawn; no default; never pooled |
| **The prior pull** | pull off ↦ λ ≡ 0; (off, > 0) raises ("the floor's only destination here is M₀, the pull's; not separable"). Join: the body has no population point and the pull does not reach it (all cells the same body state) |
| **Erasing or overlaying** | **"erase in the map; earlier moments retained in the store may be rewritten by replay"**; overlay n.r.; strict erase n.r. |
| `cause_birth`; `write_depth`; `drain_depth` | n.r. |
| **K4 and its readings; K4b** | m carries `k4_write` on every replay, at age 0 or later; reading (i)'s "replay and eviction weights": χ and u read no channel of his; c• under k4mask in the keep statistic; K4 shares (0.4, 0.2, 0.4), word clause at 1, (iii)'s two forms. Join: the body's x reads masks m^p at `k4_write` (ER1's form). K4b, K9/Q36, `send_snippets`, habit exponents: no place |
| **`own.time`** | Δt in M̄; Δt^clock in the gap mass; `stopped` ⇒ no gap sub-step. `gap_replay` {0, ¼, ½, 1} with a site; **absence flow drawn jointly with it** (§4). Join: the body follows the same draw. Stance: "both, through `gap_replay`" |
| **`mourn.drains`** (`partner_drain`, `partner_maps`, `drain_scope`) | live only; destinations independent of the pull. Full: M → M₀, store emptied. Rate: M relaxes toward M₀ at the drain rate; items born before carry the remaining share d in π. His side only: M• → M•₀ and his rows of every item masked. `partner_maps = per partner`: a host-side stash, representable, not booked. **Join, the body:** not drained by any level (it is her body, not a memory); under "his side only", two placements offered, none chosen: (a) n.r. for the body; (b) a his-half mask on x for the body's intake after the drain. Not drawn; no default |
| **ϑ_N** | **no site in either setting (acts off); its setting has no effect** (warning). Its site is ES2's (J-allo-a) |
| **`seek.forecast`** | no place; no act; every route guarded (§13.3) |
| **Principle 3** | `strong` live (§6); `complete` distinct (his targets); unranked |
| `allo.his_share` (join; a probe, not a row) | per variable, the share of intake his half of x supplies; read by nothing; never names or selects a variable |

### 13.2 Switches with no place here
`hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `disclose.valued`, guests' templates, **`attn.feeds`** (a mask on the partner's half of the body's intake would be its place; not written), **`ache.ages`**: no place: the need reads the present anticipated lack, never its duration, and by Proposition 2 no lasting trace of the need's history is kept anywhere. Label for CCES3: **the body's history (its level, not its lack) shapes selection through the tag; L-bχ removes that path and is booked.** `omission.stings`: not separable (a predicted movement of his that does not come is an ordinary residual in his rows, written when replayed). N, R, γ_u, u₀, the α init, the selection, the tag, the use counter, θ, T_a and W_d are not places for any switch. `rows.no_place` checks that none has a config entry, slot, flag or code path.

### 13.3 Routes to the forecast handle, every one guarded (label: "encodes no act path; broader than off; not the record's direct-effect form")
- **RP1** χ over a candidate set with a constructed item: `guard.rp_items_lived` (every item has a birth frame and a lived target).
- **RP2** M• read at a query built from a candidate frame of hers: no act path (`acts_allowed = False`); `guard.rp_no_act`.
- **RP3** gap replay at a counterfactual Δt; **RP4** the tag at a counterfactual z or b: evaluation only, `guard.rp_eval_unread`.
- **RP5** his stored targets y•: his realised response, data and not an estimate (same class as O5-9 and ER1-1).
- **RP6 (join)** the need-keyed read at a counterfactual d̂ (what she would recall under another lack): evaluation only, read by nothing; `guard.rp_eval_unread`; `guard.rp_need_no_act` for any later join with acts.

### 13.4 G1–G5, H1–H3
G1 §3.4 (with the keep-code label); G2 `rp.g2_flag_blind`; G3, G4: one keep code through n and N_keep, results never pooled over `p3_form`, criterion, `floor_reach`, `gap_replay` or the joint flow draw; G5 §3.4 and §13.1. H1: rate, step and replay heads see c°_{t−1}, logged; the body's rates read x (logged). H2: spans as the host. H3: hold n.r.

### 13.5 Nothing decided by code or default
N, R, γ_u, β, the initialisations, r_lo, r_b, ξ_max, β_s, the learning-rate multipliers, the probe size and the drift threshold are engineering, pre-registered, never by loss. Label: "γ_u and N set how long an unreplayed moment can still be replayed; engineering, not a level of the floor, `mourn.drains` or `ache.ages`; the store's age histogram printed". Lesion cells, the corner, uniform replay and the need-free twin are contrasts, never adopted. `floor_reach` and the joint (flow, `gap_replay`) draw at equal shares; no row labelled chosen.

---

## 14. Ingredients (cited to the X-files) and what was left out

**Used:** X1 S8 (store valued by what followed); X3 A7 (keys recomputed under the current encoder; latents kept, labelled); X3 B1 and A3 (write by innovation; matrix fast weights with the delta rule as corner); X2 I5 and X3 D4 (population slow weights plus a per-pair fast state); X3 B7 (a gap is one step, exact in Δt); X3 B11 (bounded-influence weight ς); X3 D1 and X2 I32 (the multi-horizon likelihood of both people); X3 A9 (reading him through her own generator, R); X2 I19 in changed form (what lasts is decided by use). **Join:** X2 I23 (the deficit acts at read time only; the carried state never reads it: Proposition 2), X2 I24 (the efference copy, here of the read: z at d̂ = 0), X2 I25 (bounded, satiable deficit with smooth ramps: d̂ and its surrogate), X3 D6 (need may key a read, never shift a mean: the query port), X1 K1 (needs act through a memoryless overlay), and ER1's body (EL4 → EM4 → EN4 → ER1).

**Left out, and why:** an error-reading priority (PER, the eligibility tag, Mattar and Daw's gain): it couples size to persistence (G1, G5); a global arousal modulator (would need a named variable); re-tagging on replay (mixes encoding and recall states, breaks L-φ); regenerated targets (self-confirming; a forecast of him as his target would be a route beside `seek.forecast`); the store read directly by the output (four lines); certainty (not needed for stability; a line); her acts (J-rp-ta's and J-allo-a's); **a need-biased selection** (§1.2); **ER1's drive Ψ and per-record incentive** (they exist to price records, and pricing records for selection is what §1.2 refuses; pricing ring records for a read is ER1's own line, ES2's slot); his seat's body (the tag and the need are hers; ER1's his-seat pass forecasts him through her body law, which the map's his rows already do).

---

## 15. Ablation predictions (written before any run; not evidence)

1. **L-φ:** the gain over the population map on later interactions of the same pair falls toward the age-0 corner; overall NLL changes little. **Label (CCER3):** "on Seamless, ≈ 1.2 sessions per person; the tag lesion at gate scale tests specificity within sessions and chained synthetic lives, not months of living."
2. **L-χ:** smaller, mostly on retention. **Sham:** like L-φ if the tag carries specificity.
3. **Age-0 corner:** equal in the first minutes of a life and at horizons ≤ 1 s; worse after gaps and late in long lives.
4. **Uniform replay:** close in mean NLL; worse on rare moments that recur.
5. **`gap_replay` > 0 against 0:** better post-gap NLL in the first minute after gaps of minutes to hours, under the synthetic law, reported per budget, never as a reading of `own.time`.
6. **Against EQ2 `line`:** EQ2 better at 1–15 s within a conversation; this slot better after gaps and across chained interactions.
7. **Join, need-free twin:** identical on frames with d̂ = 0 (exact); on frames with d̂ ≠ 0, a small gain if the body's lack carries information about which stored associations apply. On Seamless, with no body data, the body is innate form only, so a null here is likely and is reported as "need-keyed recall did not pay on Seamless", not as a test of Principle 6.
8. **Join, L-bχ:** if the body's congruence in selection carries anything beyond its place in the write key, L-bχ loses it; otherwise equal.
9. **Join, alive conditions:** some of the eight variables may be always or never satiated; printed per variable.

Decision rules: every cell is a contrast, reported per cell, never adopted by loss.

---

## 16. What could reach Claude
Nothing. No map value, item, tag, body value, need, replay weight, use count, age, rate, scale, lesion contrast or label is written into a prompt; the forecast handle has no public door. No fixed text for Claude is proposed.

---

## 17. Open items

- **For CCES1:** the counts (461 / 461; J-rp-hq 698 / 777; J-rp-ta 918 / 839 against 723 / 644); Proposition 1's scope; Propositions 2–3 (their one premise, `rp.ctx_read_free`); whether the need port's single tilt is expressive enough to be called need-conditioned (§1.4 says what it gives up); the Mattar–Daw category note (from memory).
- **For CCES2:** the step ratio 1.0–1.2; the overwrite log's 1.6 GiB; whether `perf.block_profile` at N = 4,096 should gate the slot's entry into any set; the body's ×10 group and the surrogate; the ×0.1 host group's effect on the shared anchor if trained jointly.
- **For CCES3:** the refusal of every need-biased selection; whether the body's level shaping selection (not its lack) sits at `ache.ages`'s place (L-bχ booked); the join's two his-side body placements; `floor_reach`'s wording; the erase label.
- **For ES1 (v10.4):** §10's fifteen items, the context certificate (item 11) above all.
- **Left open, labelled:** credit beyond 60 s; what replay should do over real absences; N live equals N trained; hold, `keep.decay = exempt`, overlay, `cause_birth`; acts and ϑ_N on this host (J-rp-ta's and ES2's).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
