# EL2: Principle 3 complete at three lines (deepens EK4, EK2 and EK3)

Designer EL2, round EL, 2026-12-21. Slot: row EL2 of op-round-EL/00-brief.md. It deepens op-round-EK/EK4-second-order-attributable.md (its join `key = inverse` and its sketch `rows_other = inverse`), EK2-coupling-exact.md (the shared reading, `regressor = inverse`, J-a) and EK3-events-scoped.md (the frozen event head H*, the hosted marks). It answers the objections CCEK1, CCEK2 and CCEK3 made against EK4, and those against EK2 and EK3 that touch Principle 3 or the reading R. EL1 writes code base v7 in parallel; §16 is the interface v7 must host.

## Count and length, first

- **Count: three display lines, EH1-C's (1C) and (2C) unchanged token for token, and one read line (3·p).** The read line carries everything Principle 3 needs:
  - the key through her body map R (EK4's join, unchanged);
  - his rows' lived targets as readings, y^• = ⟨R(y^•, m^•)⟩;
  - his rows read back through her own generator, R†.
  
  R and R† are where-functions with no state. Under CCEJ1's and CCEK1's ruling, a reading that is not a listed primitive counts inside the line that reads it, so both are counted in (3·p). Nothing is added outside the three lines: P_m and the summaries are masked by a where-list rule, and the marks come from the frozen convolution H*, a listed primitive, applied to R†∘R.
- **Longer than EK4's join.** CCEH1's script (/tmp/claude-0/CCEH1/len.py, run unchanged over /tmp/claude-0/EL2/eq_final.md, strong_marks.md and ja.md), label-normalised to "(3) read" as EK4 counted:

  | Setting (three lines each) | EK parent | EL2 | Against the parent |
  |---|---|---|---|
  | **Map C, `p3_form = complete`**: (1C) 104 + (2C) 94 + (3·p) 395 | EK4 join 485 | **593** | **+22.3 %, longer** |
  | Map S, `complete`: (1S) 78 + (2S) 39 + (3·p) 395 | EK4 join 404 | **512** | **+26.7 %, longer** |
  | Map C, `complete` with `events = channels` and `mark_input = reading` ((3·p) 415) | EK4/EK3 join 485 | 613 | +26.4 % |
  | Map C, **`p3_form = strong`** (the record's scope; masks are where-list items) | 485 | **485** | **identical** |
  | Map C, `strong` with his marks through her body ((3·i) 320) | 485 | 518 | +6.8 % |
  | Coupling, `regressor = inverse`, `rows_other = inverse`: (1) 125 + (2) 101 + (3) 347 + (xR) 54 | EK2 inverse 514 | 627 | +22.0 % |
  | J-a strong (`mark_input = reading`; targets his recorded marks): 125 + 101 + 141 + (xe) 161 | EK2 J-a 422 | 528 | +25.1 % |
  | J-a complete (rows in her coordinates as well): 125 + 101 + 347 + (xe) 59 | 422 | 632 | +49.8 % |

- **Where the +108 tokens of (3·p) go** (395 against 287):
  - R†, her generator as the read of his rows, with its variance: ≈ 66;
  - the target definition y^• = ⟨R(y^•, m^•)⟩: ≈ 15;
  - the per-person selection (ô, v̂): ≈ 20.
  
  EK4 estimated ≈ +40 for the read alone. My figure is larger because the variance and the target definition are displayed, not left in the where-list.
- **In short: three equations, longer than EK4's join** (+22 % on C, +27 % on S). The setting that stays within the record's accepted scope (`strong`) is **identical** to EK4's join: every repair there is a where-list mask.
- **Private files (not evidence):** /tmp/claude-0/EL2/eq_final.md (all blocks), strong_marks.md, ja.md, checks.py (decode identity, positivity, parameter and MAC counts), budget.py.

---

## The three equations (map host, C; S uses (1S), (2S) with the same (3·p))

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_{t,j} \;=\; \bar\Lambda_{t,j}\;+\;\check{\mathbf a}_{t,j}^{\top}\,\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma^{(-j)}_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t\,\check{\mathbf a}_{t,j}\qquad\text{(row by row; } \bar\Sigma^{(-j)}=\bar\Sigma \text{ with entry } j \text{ set to } 0\text{)}
$$

$$
\textbf{(3$\cdot$p) read, his rows in her coordinates}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,G_\tau\,\hat o^r_t,\ (L\,G_\tau)^{\odot2}\,\hat v^r_t\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big),\ \ (\hat o,\hat v)=\big(o^{\circ},v^{\circ};\,R^{\dagger}(o^{\bullet},v^{\bullet})\big)}_{\text{per block } b},\quad \underbrace{k^r_t=\operatorname{sparsemax}\!\Big(\big(W_q\big[R(y^{p}_t,m^{p}_t)\big]_{p\in r}+\chi\,W_c\,c^r_t\big)/T\Big),\ \ \mathbf y^{\bullet}_t=\big\langle R(y^{\bullet},m^{\bullet})\big\rangle_{\mathcal L},\ \ R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\ \ R^{\dagger}(o,v):\big(\hat o,\hat v+\hat o^{\odot2}\big)=\textstyle\sum_k\hat q_k\big(\hat g_k,\hat g_k^{\odot2}+J_0^{\odot2}v^{z}\big),\ \hat q=\tfrac{[o^{q}]_+}{\mathbf 1^{\top}[o^{q}]_+},\ \hat g_k=G_k(o^{z})}_{g_k=G_k(z_0)}
$$

**Symbols that are new against EK4's join:**
- ∘ is her, • is him, **by person in every seat** (§3.4).
- o^• = (o^q, o^z) ∈ ℝ^{16+32} is the per-block read of his 48 reading rows of bin h. v^• = (v^q, v^z) is its read variance.
- y^• are his rows' lived targets: ⟨·⟩_𝓛 is the harness's `lived` primitive, the validity-weighted bin mean (prefix sums) over the writer's lived window, applied to the per-frame readings R(y^•_f, m^•_f) instead of his raw channels. Her rows' targets are unchanged.
- R† is her generator applied to a stored reading. Its mean is the mixture Σ_k q̂_k G_k(o^z), and its variance is the mixture spread plus the stored latent variance carried through J_0.
- J_0 = Σ_k π_k ∂G_k/∂z |_{z_0} ∈ ℝ^{65×32} is a constant, computed once when the frozen R is loaded. The variance term is linearised at the rest point (labelled).
- q̂ renormalises the stored responsibility means. Where 𝟏ᵀ[o^q]_+ < 10⁻⁴, q̂ = π (where-list).
- Everything else is EH1-C's and EK4's join, unchanged. At `rows_other = raw`, (ô, v̂) = (o, v) on every block and y^• is his raw lived rows, so (3·p) is EK4's (3·i) exactly.

### Where-list (EK4's join items hold unless marked ▲)

- **▲ W1. `p3_form` ∈ {weak, strong, complete}**, a fidelity item. It is never in Rule A, and the configuration raises if it is unset. Each row is a fixed bundle of the flags below (§4, table).
- **▲ W2. `rows_other` ∈ {raw, inverse}.**
  - At `inverse`, his rows per bin are 48 reading rows (16 responsibility means, 32 latent means) instead of 65 raw rows.
  - Under `events = channels` he also keeps 8 event rows per bin, whose targets are shares of the marks of W5.
  - His rows are written by (1C) and (2C) unchanged, with the reading targets y^•.
- **▲ W3. `ctx_rows` ∈ {all, hers}: no context or decoder input may depend on his raw stored values.**
  - At `rows_other = raw` with `p3_form = strong` it is `hers`. P_m reads M̄_t k restricted to her rows, through a LayerNorm over the unmasked entries; the weights stay 910 × 64, so the strong and weak rows have equal parameters.
  - The value-bearing row-group summaries of his rows are masked: S's log mean |S k|. C's summaries are log mean state variances. These depend on keys, evidence weights and validity only, never on his values, so they pass the test and stay.
  - **Π's input blocks of his rows in o, ϱ (S only) and M_t q are zeroed** (§4.2: the route CCEK3's repair missed).
  - At `rows_other = inverse` the rule is met with nothing masked, because every stored row of his is a reading.
  - The rule is defined by its test: `p3.ctx_rows`, finite differences of every input of x, Π, D_θ, κ̄, the key and every head with respect to his body channels are 0 except through R, **with the map not held fixed** (CCEK3's form of the test).
- **▲ W4. κ mask (EK4's, one function for every host).**
  - Kept: her `vad_live`, both face presences, the gap flag and log δt.
  - Zeroed: his `vad_live`, `who_live` (4), `floor_live` (3) and the since-change number.
  - The mask is applied before κ̄, Π and D_θ. Test `p3.kappa_inverse`, shared by the map, the coupling and J-a.
- **▲ W5. `mark_input` ∈ {raw, out, reading}.**
  - At `reading`, his present marks are ε^• = H*(R†∘R(y^•, m^•)): EK3's frozen head applied to **the frame her own body would show for his reading**. R† at a single frame takes the mean part only.
  - Her marks stay H*(y^∘).
  - No head is trained on readings (§5.1).
- **▲ W6. One body map R** (§2): d = 32, K = 16, one pairing term on the pooled reading, `pair_only`, pre-fit once and frozen, hash-checked in every run.
- **▲ W7. His embedding e^him under `strong` and `complete`** is recomputed by E_in with his face, head, voice and Mimi inputs absent. His live text and word emissions are kept (the word clause, labelled). This is CCEK2 M1 #8.
- **▲ W8. K4.** His covered groups are zeroed in v before R:
  - for the write reading (and therefore his reading-row targets) under (i);
  - for every use under (ii) and (iii).
  
  Shares (0.4, 0.2, 0.4), the word clause at factor 1 and both labelled (iii) forms are carried. Labels and test: §15.1.
- **EK4's standalone (carried, where-list only; its lines unchanged):** CCEK1 EK4-m1 and CCEK3 EK4-m2 and m3 (§1 rows), which are `mix` started at −6, `seat.swap_tie`, the tanh label, `gap_target` and the H1 × Δt log.

---

## In words

- Her body map R is one small autoencoder of her own frames. The encoder is one recognition step of her generator, and the decoder is the generator itself. It is trained once, on people's frames in their own seat, to reproduce those frames, and then frozen.
- **What EL2 adds:** every quantity about him that her state stores, writes or reads is held in that map's coordinates.
  - She reads his frame through her body (R).
  - She stores what he went on to do as what her body would have had to be to show it (his rows hold readings).
  - She forecasts his face and voice by running her own generator on that stored state (R†).
  - His change marks are the changes her own body would show in reproducing him (H* applied to R†∘R).
- **No raw feature of his reaches her state, her context, her address or her decoder, live, except through R.** His presence bits are validity. His words are kept, labelled.
- His recorded features remain what his forecasts are scored on. Training needs targets.
- Three rows sit side by side, and none is chosen by loss:
  - weak (EH1's raw reading);
  - strong (the record's accepted scope: his stored raw futures may be read back as his own forecast, and no further);
  - complete (nothing of him is stored raw).
- Nothing names a mode, a channel's meaning, a situation, a behaviour or a feeling.

---

## 1. Objection table: every EK critic's objection against EK4, and those against EK2 and EK3 that touch Principle 3 or R, each with its repair and where it sits

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEK1 R-S1** (EK2 and EK4, serious) | "One body map" is two maps: d 16 against 32; two pairing terms; EK4's per-module term does not train the pooled reading the hosts use | **One R:** d = 32; **one pairing term on the pooled reading with R's own precision ϖ**, L_pair = Σ v^∘[½ϖ(y^∘ − Σ_k q̃_k G_k(ẑ))² − ½ log ϖ]; one rule named `pair_only`; one checkpoint. It is the very decode R† that his rows use (identity D1) | §2; W6; §16 |
| CCEK1 EK4-m2 | EK4's memory reason for d_R = 16 does not hold; its per-module L_pair does not train ẑ | Absorbed by R-S1: d = 32; pooled term | §2.1 |
| CCEK1 EK4-m1 | 2+ against 1+ is non-nested; `mix` starts at ½; perspective needs the seat-swap tie | EK4 standalone where-list: a_g initialised at −6 (g ≈ 0.0025, so `mix` starts at 1+); the encompassing reading 1+ ⊂ mix beside step 2 of the chain; `seat.swap_tie` a prerequisite of the order chain | where-list (EK4 standalone) |
| CCEK1 EK2-m3 | (xR)'s q̃ uses ϖ while EK2's L_pair uses σ²_k | One noise model, ϖ, in both (R-S1) | §2.1 |
| CCEK1 EK3-m2 | The join's count is stale (491 / 410) | Recounted on one footing: strong 485 / 404; complete 593 / 512 | Count table |
| CCEK1 refusal (joins) | "a strong-form J-a whose marks are recomputed from R" refused as a second learned head on readings | **No second head.** `mark_input = reading` applies the **frozen** H* (a listed primitive, EK1's primitive list) to R†∘R(y^•), a 65-channel frame in H*'s own input space. Nothing is trained on readings, no state is added, and the count stays at three lines | W5; §5.1 |
| **CCEK2 M1 #6** | R: one d, one L_pair, one rule; d = 32, ϖ-form, pair-only, pre-fit frozen; one module path; `reading.shared` ≡ `R.shared_identity` | Adopted exactly. The ϖ form at the pooled reading satisfies CCEK1's and CCEK2's wording at once. One module `harness/reading.py`; one test name `reading.shared` (alias `R.shared_identity`) | §2; §16 |
| CCEK2 M1 #7; CCEK3 EK2-m2 | EK2 zeroes κ_t entirely under the strong form, her own voice included | EK4's mask, one function, every host (map, coupling, J-a) | W4 |
| CCEK2 M1 #8 | v6 does not host e^him with body inputs absent | Hosted in `build_x`'s strong branch (+1 E_in pass for his seat; +0.1 GiB, CCEK2 M5) | W7; §16 |
| CCEK2 M9 | ψ's freeze lives in R's pre-fit; `psi.freeze` must gate every Principle-3 arm | ψ capped at min(ψ̄, F̄_v) and frozen at 80 % of the pre-fit; `psi.freeze` and `psi.cap` are prerequisites of all three rows | §2.3; §12.4 |
| CCEK2 EK4-1 | d_R = 16 against 32 | d = 32 | W6 |
| CCEK2 EK4-2 | The lean join has one seed per row, while Rule A's `key` choice is "never cut" at three seeds | Full set: two more weak-row seeds (§10.4). Lean set: the `key` choice is labelled "gate/one-seed scale" | §10.4; §12.5 |
| CCEK2 EK4-3; EK6-3 | R's pre-fit must exist before any Principle-3 run | Run order: R pre-fit → H* (EK3's standalone, or the hosted `learned` run) → every row of §4 → J-a | §12.1; §16 |
| CCEK2 EK2-3 | The event target, R's pairing form, κ zeroed, the K4 schedule differ from the owners' | R and κ as above. His event rows take EK3's share ratio with the mark scale in ω_r (CCEK1 EK2-m2). The K4 phase is v10's | §5.2; §16 |
| CCEK2 EK2-5; EK3-1 | J-a and the frozen-head runs need H* first | Run order above; `mark_input = reading` also waits for H* | §12.1 |
| CCEK2 joins 2 | One frozen BodyMap for every Principle-3 arm | Every host reads one checkpoint, including R† and J_0 | §2; §16 |
| **CCEK3 EK4 serious (ruling 2)** | `p3_form = strong` overreaches: his stored raw futures feed the context through P_m and the row-group summaries | (a) **`strong`**: `ctx_rows = hers` (W3), with `p3.ctx_rows` run **without** holding the map fixed. (b) **I add the route CCEK3's repair misses**: Π reads his stored rows' o, ϱ and M_t q, and its code feeds D_θ for **her** targets too, so his blocks of Π are zeroed at `strong` (§4.2). (c) **`complete`**: `rows_other = inverse` closes all of these, and the read of his own rows, with nothing masked | W3; §3; §4 |
| CCEK3 EK4-m1; EK1-m3; EK2-m1 | R's d; R not one object; three owners | One owner (v7's `harness/reading.py`); d = 32; one pairing form; one hash | §2; §16 |
| CCEK3 EK4-m2 | Under `z_bound = tanh` every level, "off" included, is bounded | EK4 standalone label beside the singular-evening row: "under `z_bound = tanh`, every level including off is bounded on every write"; the mean slope tanh′ at "off" printed as the bite's analogue. The join has no box | where-list (EK4 standalone); §15.2 |
| CCEK3 EK4-m3 | Over an absence the slots relax to a Z^∞ set by the last pre-gap context | EK4 standalone: H1 × Δt logged for Z^∞ on gap steps; `gap_target` ∈ {context, static} reported; placement fact beside `own.time` (moves). The join's map is EH1-C's (fades toward W₀); R and R† are stateless | §8; §15.4 |
| CCEK3 EK4-m4; EK6-m3 | D2′, D10, D11 and the other new routes must be registry rows | All listed with tests, plus this file's D12–D15 and R8-k now opened | §15.3 |
| CCEK3 EK2-m4; EK3-m3; join 2 | J-a is weak (marks over raw frames); hosted events drop his marks under strong | `mark_input = reading`: his marks return to x and J-a's regressor through her body. J-a's strong row is booked under the fidelity rule | W5; §5 |
| CCEK3 EK2-m3 (carried for the J-a row I write) | J-a's "unwritten" stance is said to be unrepresentable | Under J-a, `nonarrival` "unwritten" = π ≡ 0 on his whole event group (decided before the moment, as K4 (i) masks); drawn as in the hosted map | §5.2; §15.4 |
| CCEK3 EK6-m2 | The coupling's strong form is defined without its context | Every row names all its flags (§4 table): the coupling's `strong` = `regressor = inverse` ∧ `ctx_other = inverse` ∧ κ mask; `complete` adds `rows_other = inverse` | §4 |
| CCEK3 join 4; EK4 §7.5 sketch | `rows_other = inverse` would close the value route | Written, counted (593 / 512), nested and priced | §3; Count |
| EK2 §4.3 label | "A stricter scope (his rows written in reading space) is not offered: his rows must forecast his recorded features" | With R† his reading rows **do** forecast his recorded features, scored on them. So the coupling's target-write route s_write closes at `complete` | §3.5; §5.3 |

---

## 2. One body map R: one function, one pairing term, one checkpoint

### 2.1 Definition

R is displayed inside (3·p). Its shapes:
- y ∈ ℝ^65 cleaned; v = validity × presence × K4 mask ∈ [0, 1]^65;
- K = 16, **d = 32**;
- G_k a stated MLP 32 → 128 → 65 (tanh);
- Ẽ_k ∈ ℝ^{32×65} with ‖Ẽ_k‖₂ ≤ 1;
- ϖ ∈ ℝ^65_{>0}; log π ∈ ℝ^16; z_0, κ_0 ∈ ℝ^32;
- ψ ∈ [1, min(ψ̄, F̄_v)].

R returns (q̃, ẑ) ∈ Δ^15 × ℝ^32, 48 numbers per person and frame. R† is the same parameter object read the other way (generator at a reading).

**The one pairing term** (CCEK1's form: the pooled reading, R's own noise model):

L_pair = Σ_t Σ_c v^∘_{t,c} [ ½ ϖ_c ( y^∘_{t,c} − R†(R(y^∘_t, v^∘_t))_c )² − ½ log ϖ_c ],

with R† at one frame taken at its mean, Σ_k q̃_k G_k(ẑ). **On her own present frames only.**

- **Identity D1 (`decode.pair_identity`):** at one frame with v^z = 0, R†'s mean equals the pairing term's reconstruction exactly (checks.py (a): 8·10⁻¹⁷).
  - So the term that trains R is the term that makes R† a faithful decoder of R. **R is an autoencoder of her own frames whose encoder is one recognition step of the decoder** (X3 A9: "amortised as an encoder tied to that decoder").
  - Storing his futures as R-readings and reading them back through R† uses exactly the pair this term was fitted for. That is why the pooled term, not a per-module one, is the right single term (CCEK1 R-S1).
- **Formal kin** (Baek, McLachlan and Flack 2010, IEEE TPAMI 32(7):1298–1309, mixtures of common factor analysers: title, venue and the common-loadings idea checked by web search this round): one latent space shared by every module is what makes a pooled posterior mean meaningful. R's modules share z by construction (G_k(z) of one z), and the pooled term asks the pooled ẑ to be decodable.

### 2.2 Gradient rule `pair_only`

- G, Ẽ, ϖ, log π, z_0, κ_0 and ψ receive gradient only from L_pair.
- Every host calls R, R† and J_0 with detached parameters (`functional_call`), for her frames and his.
- The forecast loss shapes how readings are **used**: W_q, the context MLP, W₀'s reading rows, the coupling's Γ, D_θ. It never shapes the readings or the generator.
- Test `reading.grad_isolated`: the forecast loss's gradient into R is exactly 0.
- `inverse_grad = self` keeps its EJ4 meaning in EK4's standalone only (CCEK1).

### 2.3 Pre-fit (`R_train = pre`, main; engineering, not by loss)

- **Recipe:**
  - one epoch of self-seat frames of the train split through the harness's iterator and cleaning;
  - AdamW 10⁻³;
  - K-means (K = 16) on 10⁵ present self-frames for the initialisation;
  - Ẽ_k = pinv(J_k(z_0))/max(1, ‖·‖₂);
  - σ²-based ϖ start floored at 0.05;
  - re-seed of starved modules until 80 %;
  - ψ's ceiling rising over the first 15 %, then **capped at F̄_v and frozen at 80 %** (CCEK2 M9).
- **Alive conditions (implementation, never loss):** N_eff ≥ 2; ≤ 2 re-seeds in the last quarter; ψ inside its cap; the pairing NLL finite.
- **J_0 is computed at load** (65 × 32, fp32) and stored in the checkpoint beside the hash.
- **`R_train = joint`** is a gate check only. It is reported to show that the schedule does not matter, and never chosen.
- **Label (placement fact, carried):** "her own body" in training is the population of recorded self-seats. A partner in one life can be a self in another. Nothing in a life's partner frames reaches R through that life.

### 2.4 Every host reads the same numbers

| Caller | Reads | Since |
|---|---|---|
| Map key (`key = inverse`) | W_q[R(y^∘); R(y^•)] in seat order (96 → 128) | EK4 join |
| Map context (`strong`, `complete`) | R(y^•) (48) in place of his innovation block | EK4 join |
| **Map rows (`complete`)** | ⟨R(y^•)⟩ as his targets; R† on read | **EL2** |
| Coupling regressor (`regressor = inverse`) | P_R F_α(ẑ, w), P_R ∈ ℝ^{16×32} | EK2 |
| **Coupling rows (`complete`)** | as the map's rows | **EL2** |
| **Marks (`mark_input = reading`)** | H*(R†∘R(y^•)) | **EL2** |

Test `reading.shared`: one parameter object; bit-identical (q̃, ẑ, R†) for every caller on the same frame.

---

## 3. `rows_other = inverse`: his rows stored in her coordinates

### 3.1 Layout

| | Her rows per bin | His rows per bin | Rows P (7 bins) | Row groups |
|---|---|---|---|---|
| raw (EH1) | 65 | 65 | 910 | 14 (person × bin) |
| **inverse** | 65 | **48** (16 q-means, 32 z-means) | **791** | 14 |
| raw, `events = channels` | 73 | 73 | 1,022 | 14 |
| **inverse, `events = channels`** | 73 | **56** (48 + 8 event rows) | **903** | 14 |

W₀, the per-row biases and Λ₀ shrink with P. K = 128, the key, the ring and the closing schedule are unchanged. Ring records hold his rows' lived values in reading coordinates (fp16, 48 per bin).

### 3.2 Targets, write and certainty

- **Targets.** His rows' lived target for writer j and bin h is the validity-weighted mean over the writer's lived window of the per-frame readings R(y^•_f, m^•_f). Frames enter with weight w_f = Σϖv/Σϖ. These are prefix sums of the 48 numbers per frame that the key already computes, so R runs once per frame for both uses.
  - **Why the mean of readings, not the reading of the mean frame:** R is nonlinear. The per-frame reading is the object every other host reads.
  - The responsibility mean is a point in the simplex. The latent mean is the frames' mean reading.
- **Write.** (1C) and (2C) unchanged. His rows' innovation is y^• − A M̄ **in reading space**, so his raw features reach the map's write only through R. This closes EK2's s_write analogue in the map.
- **Validity.** His reading rows' m is the bin's w-share. A bin with no valid frame of his does not write them (B8: absence is missing data).
- **Certainty.** Per row, as for every row. His row-group summary in C stays a function of keys and evidence.

### 3.3 Read

- His blocks of o are mixed exactly as hers, through the per-block softmax over item 0 and stored records.
- They are then decoded by R†: mean Σ_k q̂_k G_k(o^z); variance = the mixture spread + J_0^{⊙2} v^z.
- L G_τ then maps 65 channels per bin to the horizon τ as before.
- **What D_θ may do (labelled):** D_θ's inputs under `complete` see him only through readings. It may learn a correction from her coordinates of him to his features. That is prediction from a state held in her coordinates, not a second reading.
- The **generator share** is reported: the share of his rows' NLL improvement, over W₀ alone, that R†'s mean carries against D_θ's correction (§6.3).

### 3.4 By person, in every seat; the seat swap

- His rows are readings in both seats; her rows are raw in both seats. This is EK4's "her own frames are her body", applied to rows.
- **Label:** under `strong` and `complete` the engine is asymmetric by person, by construction: her body is the coordinate system. EH1's seat-swap test T21 holds at `weak` only. Under the other rows it is replaced by `p3.person_asym`, which checks that the swapped run differs from the original only through the listed masks and layouts.
- Training stays symmetric over lives, because each recorded person is "her" in their own lives.

### 3.5 The same rows in the coupling (EK2)

- Under `rows_other = inverse`, Γ's rows for him are his 48 reading rows per bin (plus 8 event rows under J-a).
- His five validity-class write groups collapse to one reading group (validity w; the AND rule on w > 0), plus his event group under J-a.
- Groups: 6 (main), or 8 under J-a. The person-level lean arm is unchanged.
- The read (3) decodes P_r Γ x on his rows by R†, with v = ω ⊙ (1 + xᵀΣx). The line is displayed in /tmp/claude-0/EL2/eq_final.md (347 tokens).
- Σ per group is 129 × 129 as before, with fewer groups: **memory falls** (6 groups against 10).

### 3.6 Nestings and corners (each a named test)

- **N1. `rows_other = raw` gives (3·p) = (3·i)** bit for bit (`rows.raw_is_ek4`).
- **N2. EH1-C ⊂ weak** at χ = 1, W_q = 0 (`key.nest_encoder`, carried).
- **N3. R's EJ2 corner** (`reading.ej2_corner`, carried).
- **N4. Decode identity D1** (`decode.pair_identity`).
- **N5. `complete` and `strong` are not nested in each other.** They share every parameter that is not row-indexed, and their shapes are identical there. They differ in row layout, and in W₀, the per-row biases and P_m's and Π's input widths. The comparison is paired by stream and seed, and reported as a price under the fidelity rule, never under Rule A.
- **N6. `mark_input`: out ⊂ reading** at zero weight on the 8 his-mark inputs of x (`marks.nest_out`). Rule A may choose within the strong row (§4.3).
- **N7. A perfect autoencoder gives raw marks.** If R†∘R were the identity on his frames, H*∘R†∘R = H*. Their agreement is reported (`marks.reading_agreement`), not required.

---

## 4. Three rows, one rule

### 4.1 The rows

| `p3_form` | χ | `ctx_other` | κ | `ctx_rows` | `rows_other` | `mark_input` | e^him body inputs | What of his frames reaches her state, context, address and decoder, live |
|---|---|---|---|---|---|---|---|---|
| **weak** | 1 | raw | full | all | raw | raw | present | raw and through R |
| **strong** (the record's accepted scope) | 0 | inverse | mask | **hers** | raw | out or reading | absent | R, presence, words; his raw stored futures **only as his own forecast's mean and variance** |
| **complete** | 0 | inverse | mask | all (= rows in her coordinates) | **inverse** | reading | absent | **R, presence, words only** |
| coupling strong | — | inverse | mask | — | raw | (J-a: reading) | absent | R as regressor; his raw targets written (s_write) |
| coupling complete | — | inverse | mask | — | inverse | (J-a: reading) | absent | R only |

### 4.2 The route CCEK3's repair misses: Π into D_θ

- In (3), D_θ's code is VIB(Π[o; ϱ; M_t q; κ̄; c]). Π compresses each of three 130-wide per-bin reads (both persons' channels) to 16. One code serves the corrections for every target, **hers included**.
- His blocks of o and M_t q are his stored raw futures, and in S so is ϱ = S k. So at `strong` with only P_m and the summaries masked, his raw stored values still shape **her** forecasts through D_θ.
- That is the kind of route CCEJ3 and CCEK3 ruled "neither clause". EK4's test `p3.ctx_inverse_eh1` hid it because it held the map fixed.
- *Repair:*
  - at `strong`, Π's his blocks are zeroed (W3). The labelled cost: his own forecast's decoder correction also loses them;
  - at `complete`, nothing is masked, because the blocks are readings.
  - `p3.ctx_rows` checks Π's inputs without holding the map fixed.

### 4.3 One rule (EK2 §4.2, EK4 §5.2, EK6 §8; extended to three rows)

1. **Principle 3 is decided; it is not an operator row.** Every row is booked to full runs, and none is adopted or demoted by loss or by Rule A.
2. **Fidelity order by inclusion of closed routes:** weak ⊂ strong ⊂ complete. Every route closed at strong is closed at complete; complete also closes his own value read and his rows' write.
   - **The live arm is the most faithful row that is implemented.** Implemented means:
     - R alive (§2.3);
     - `p3.complete` and `p3.ctx_rows` pass;
     - R†'s outputs are finite;
     - the reading-marks are not dead (each of his 8 fires on ≥ 0.1 % of frames).
   - A row that fails is reported **"not implemented"**, never "worse", and the next row down stands.
3. **Scope label.** The record's accepted scope (CCEI3 §5, CCEJ3 §2.4, CCEK3 ruling 2 (a)) puts "his rows' values read back as his own forecast" inside the strong form.
   - So `complete` is **"broader than the record's scope on the value route"**, labelled as such.
   - If CCEL3 rules that the record's scope, not the inclusion order, names the arm, `strong` is the arm and `complete` is reported beside it as broader. That is a ruling on fidelity, not on loss, and either way no row is chosen by loss.
4. **Rule A acts only inside a row,** on questions of quality, not of Principle 3:
   - `key` ∈ {encoder, inverse at χ = 1} inside weak (EK4);
   - `mark_input` ∈ {out, reading} inside strong (nested: out ⊂ reading; a tie keeps out);
   - `key_inv` ∈ {full, resp} at the gate.
5. **The price** of each row against weak is ΔL_pred at 2–30 s, paired by stream, per target person, per seat, at every operator cell (never pooled over floor levels or keep criteria). Seeds are as booked (§10.4).

---

## 5. `mark_input = reading`: the hosted events and J-a through her body

### 5.1 Why this is not a second head

- EK2 §1 and CCEK1 refused "a strong-form J-a whose marks are recomputed from R" because it would need an event head trained on 48-channel readings: a new learned object.
- `mark_input = reading` trains nothing. It decodes his reading back to a 65-channel frame with her own generator, R†∘R(y^•), and applies the **frozen** H*, EK3's causal convolution and rank threshold, unchanged.
- H* is a listed primitive in v6. R and R† are counted inside (3·p) (or inside (xe) where J-a displays them). No state is added, so no assignment is added.
- **What the marks mean:** the moments when the frame her body would show in reproducing him changes, in the sense of what counts as a change for her (H* is fitted once, in EK3's programme).
- **The price** is an input shift for H*: decoded frames are smoother than raw ones, so his reading-marks may fire less often. This is reported as `marks.reading_agreement` (per-mark rate ratio and agreement against H*(y^•) on validation) and, in the dead case, as "not implemented".

### 5.2 J-a (EK2's three lines) with `mark_input = reading`

- **Regressor:** x = [1; F_α(ε^∘, p^∘); F_α(ε^•, p^•)], with ε^• = H*(R†∘R(y^•, m^•)). Counted 161 tokens with R written out (ja.md). The J-a strong total is 528 (+25.1 % on EK2's J-a).
- **Targets at `strong`:** his event rows keep his recorded marks H*(y^•) as targets (prediction), with EK3's share ratio (n/N)/p̄_m and the mark scale (1 − p̄_m)/p̄_m in ω_r (CCEK1 EK2-m2, CCEK2 M1 #4). J-a's EK3-convention row is carried.
- **Targets at `complete`:** his event rows store shares of reading-marks.
  - Their NLL is a different target from the raw arm's, labelled "event-row NLL not compared across `rows_other`". The feature rows' NLL is the comparable price.
- **`omission.stings` in J-a (carried, CCEK3 EK2-m3):** "his event rows unwritten" = π ≡ 0 on his whole event group, decided before the moment, as K4 (i) masks a group. It is drawn as in the hosted map.

### 5.3 The hosted events (`events = channels`) through her body

- Under `strong` and `complete`, his 8 present-mark bits re-enter x as reading-marks instead of leaving x (EK3 §6.3's "targets only" is lifted).
- His event rows: recorded marks at `strong`; reading-mark shares at `complete`.
- Her marks and her event rows are raw (her body).
- (3·p) with the mark definition is 415 tokens (C 613).

---

## 6. Route shares (evaluation only; recorded streams; his channels set absent in one route at a time; hers never altered; door D9)

### 6.1 Routes

| Route | weak | strong | complete | Removal pass |
|---|---|---|---|---|
| r1 key | R and c | R | R | s_key |
| r2 context x (innovation block, e^him body inputs) | raw | R | R | s_ctx |
| r3 κ | his VAD, turn one-hots | presence | presence | s_κ |
| r4 words (e^him text, word emissions; word channel inside R) | kept | kept | kept | s_words |
| r5 marks (x; J-a regressor) | raw | out or reading | reading | s_marks |
| r6 value-ctx (P_m, value-bearing summaries) | raw | 0 by construction | through R | s_val-ctx |
| r7 value-dec (Π into D_θ) | raw | 0 by construction | through R | s_val-dec |
| r8 value-read (his targets' mean and variance) | raw | raw (prediction) | through R and R† | s_val-read |
| r9 write (his rows' innovations) | raw | raw | through R | s_write |
| all | | | | Δ(all) |

- **Report:** s_r = Δ_r/Δ(all), on her rows and his rows separately, in her seat and his seat, at every row, with the interaction remainder 1 − Σ s_r.
- **Two checks, not results:** at `strong` s_val-ctx = s_val-dec = 0; at `complete` every raw share outside r4 is 0, which `p3.complete` verifies.
- **At `complete` a second pass** separates "through R" from "through R's input": his body channels are replaced by the values that leave R unchanged in the affected route (a no-op check that R is the only door).

### 6.2 The decode floor (evaluation; computed on the frozen R before any host run)

- F_dec = E_his-frames[½ϖ(y^• − R†R(y^•))² − ½ log ϖ] against E_her-frames[same] on validation.
- It is the part of his frames her body map cannot reproduce: the price `complete` pays before any learning, and a lower bound on what D_θ must recover for his rows.
- It is printed per channel group, next to `complete`'s price. It costs one evaluation pass of R.

### 6.3 Generator share

- The share of his rows' NLL improvement over W₀ carried by R†'s mean, against D_θ's correction.
- It is reported, never a condition.

---

## 7. What the strong form costs against the weak

| | weak | strong | complete |
|---|---|---|---|
| Forecast-trained parameters (C host; EH1-C ≈ 1.02 M) | ≈ 1.03 M (+W_q 12.4 k) | ≈ 1.025 M (x 566 → 553: −7.5 k) | **≈ 1.00 M** (W₀ −15.2 k, P_m −7.9 k, Π −0.8 k, per-row −0.4 k, x −7.5 k, W_q +12.4 k) |
| Frozen R (+ J_0) | 235 k | 235 k | 235 k |
| Live MACs per stream-step over EH1-C's 3.8–5.9 M | +≈ 0.08 M (R on both persons 2 × 35 k; W_q) | the same | **+≈ 2.8 M** (R† on his 7 blocks in two seats: 2 × 7 × 16 × 12.4 k), **+≈ 0.2 M** per frame for reading-marks |
| Training step time against weak (estimate, κ̂ in phase 0 replaces it) | 1 | ≈ 1 | **≈ 1.3–1.6** (bf16 G matmuls, recomputed in the window) |
| Peak memory, C store off (64, 600) | EK4's 11.7–12.7 alloc / 12.3–14.6 res | + e^him recompute ≈ 0.1 | **+0.25–0.55** (G activations in the recompute window ≈ 0.2–0.4; marks decode ≈ 0.05–0.1; map state −13 %) → **12.0–13.4 alloc / 12.6–15.4 res; headroom ≥ 7.1 GiB with a display** |
| Loss price (predicted, §17; not measured) | 0 | largest on his rows at 0.1–2 s (raw kinematics, turn one-hots, his decoder correction) | strong's price + decode floor F_dec on his rows at all horizons, partly recovered by D_θ; her rows ≈ strong's |

- **The strong form's compute is free against the weak.** Its price is in loss only, and it is reported with its spread.
- **The complete form's price is the decode**: about 1.3–1.6 × the step time of the map's join, and ≈ +0.4 GiB.
- Long run (64, 1,200, two-level): EK4's 12.3–14.3 alloc becomes ≈ 12.7–15.0; reserved ≤ 17.3; headroom ≥ 5.2 GiB.
- Coupling complete: Σ memory falls with 6 groups against 10 (ten-group B = 48 peak 13–16 GiB after CCEK2 M2's repair, here ≈ −35 % on the Σ term); R† adds 2 × 7 × 16 × 12.4 k MACs per stream-step.

---

## 8. Input validity, gaps, and the synthetic gap law

- **Validity.**
  - Every input is cleaned by the harness's one function, `inputs.clean`, before R.
  - v comes from `build_channels`, so an absent face's zeros are never observations (`data.face_zero_is_invalid`).
  - `R.validity_invariance`: R's outputs and R†'s are identical when invalid entries are NaN, 0 or arbitrary before cleaning.
  - His reading rows get weight w_f, so a frame with nothing valid of his writes nothing (B8).
  - `where` comes before any cast.
- **Across gaps.**
  - R, R† and H*∘R†∘R are per-frame and stateless.
  - The map carries his reading rows across a gap exactly as it carries any row (EH1-C's ρ and certainty relax toward W₀ and Λ₀).
  - Nothing in EL2 adds a Δt-shaped quantity.
- **Synthetic gap law (labelled, CCEJ2 K1).** Gap lengths are drawn by the harness independently of the recordings. The data can score whether carrying his rows across a gap helps, never how their retention should depend on Δt. Every Δt-shaped factor carries **"shape set by construction; only the carry is scored."**
  - The host's gap-blind cell (v7's one definition, {clocked, blind} × {context, static}, with the floor on the real Δt) runs once with `p3_form = complete`.
  - Over an absence the map's rows only relax toward W₀ ("fades": CCEK3's placement for C).
  - The EK4 standalone's `gap_target` is §1's row.

---

## 9. Training data and objective

- **Data:** the Seamless Interaction train split through `training/data/loader.py`'s windows as the harness serves them:
  - paired 100-ms frames of both people;
  - 65 live channels (`face_bs` 52, `head_deg` 3, the 9 `VOICE_COLS`, log(1 + `stt_word_emits`)), cleaned, with validity and `face_present`;
  - lives of 4–40 interactions; the harness's gap law;
  - L = 600, B = 64, state carried detached, reset only at a life's birth;
  - validation and test on the harness split, `eval_disjoint` for the final evaluation.
  
  Offline `speech`, `word_onsets` and text are targets only. The pair-level turn labels are never inputs. Each recorded person is "her" in their own lives. Similar real dyadic data could enter only through the same pipeline; none is booked. **No data was opened for this file.** The shapes are those EK1–EK4 cite from training/data/README.md and loader.py.
- **Objective (every row):** the harness's L_total:
  - both people's recorded features at τ ∈ (0, 60] s from each seat's read (3·p), both seats at weight 1;
  - event rows by EK3's share score;
  - β_VIB · KL;
  - the K4 terms with shares (0.4, 0.2, 0.4), the word clause at factor 1, and (iii)'s two labelled forms.
  
  **His recorded features remain his rows' targets in every row.** R is trained beforehand by L_pair alone on her frames (§2), or by the same term under `joint`.
- **No term rewards his expressions.** Every term is a log-likelihood of recorded features. None prefers any value of his face, voice, words or engagement. The decode floor, route shares, agreement rates and generator share are evaluations, not loss terms.
- **Why this makes her state carry what Principle 3 asks.**
  - The only path from his past frames to any forecast is her state, and under `complete` every entry of that state about him is a reading through her body. So the loss can pay only for holding him in her coordinates, and for decoding him with her own generator plus a correction that itself sees only her coordinates.
  - Clause (b) holds for every stored quantity, not only the live context.
  - Clause (a) holds as before: his readings drive her context, key and gains, so mirroring may emerge and is never prevented.
  - Principle 6 holds: nothing is maximised; every quantity is a forecast.

---

## 10. Shapes, parameters, cost, memory, budget

### 10.1 Shapes (C host, per stream; both seats)

- **Inputs:** y ∈ ℝ^{2×65} cleaned; v ∈ [0, 1]^{2×65}; e ∈ ℝ^{2×128}; κ ∈ ℝ^6 (+ masks); u ∈ ℝ^40; Δt; gap bit.
- **State:** M ∈ ℝ^{P×128} (P = 910 / 791; 1,022 / 903 with events); Λ (row ⊕ slot); the ring (store on), whose records hold birth readings 2 × 48 fp16 and lived rows in the layout of §3.1.
- **Outputs:** (μ, σ²) for 69 targets of both persons at every τ.
- R outputs 48 per person-frame; R† outputs 65 + 65 per block.

### 10.2 Parameters

See §7. R ≈ 235 k (G 201.7 k, Ẽ 33.3 k, constants 0.15 k; checks.py (c)); J_0 is 2.1 k constants.

### 10.3 Cost

See §7. R pre-fit ≈ 0.24 M MACs per self-frame (encode and decode), input-bound.

### 10.4 GPU-hours, both columns

Data-centre class = A100-80G-class. Home = one 24 GB card at κ 1.3 / 1.6 / 2.0 on the central. EK4's unit prices; complete runs × 1.3–1.6. budget.py; private arithmetic, **not evidence**.

| Block | Data-centre, low–high (central) |
|---|---|
| Phase 0 (§12.3's tests; `mem.reserved`, `perf.card_timing` with R† live) | 0.15–0.3 (0.2) |
| R pre-fit, d = 32, pooled term (**booked once per programme, shared with EK2's arms and EL1's**) | 0.35–1.0 (0.6) |
| Gate, 10 map cells: weak; strong (`mark_input` out / reading); complete; complete + events; `R_train = joint`; `ctx_rows = hers` under complete (diagnostic); S-host complete; blind cell at complete; `words_other = absent` | 2.5–4.2 (3.2) |
| Gate: coupling complete; J-a strong | 1.2–2.0 (1.6) |
| Full: weak, strong, complete | 11.2–20.9 (15.6) |
| Seeds: strong ×1, complete ×1, weak ×2 (CCEK2 EK4-2) | 13.8–24.8 (18.9) |
| Full: coupling complete (lean, `cov_per = person`) ×1 | 3.5–6.5 (4.8) |
| Full: J-a strong ×1 | 3.0–4.5 (3.7) |
| Evaluation: route shares (9 routes × 3 rows × 2 seats), decode floor, marks agreement, generator share | 1.0–2.5 (1.6) |
| **Total** | **36.7–66.7, central ≈ 50** |
| **Home** | **65 / 80 / 100 GPU-h; ≈ 3.3 days at κ 1.6; span 48–133 h** |
| **Lean** (replaces EK4's join lean: gate 6 cells; full weak, strong, complete; R; phase 0; evaluation) | **13.8–26.2, central ≈ 19.3; home 25 / 31 / 39 h, ≈ 1.3 days** (EK4's join lean was 13: +6.3 for the complete row) |

The EH1-C comparator at equal total parameters, if wanted, is +3.4–5.8 (EK4's booking).

---

## 11. Forward pass (the read with every row; v7's `map_step` otherwise unchanged; 29 lines)

```python
# B streams; seats r in {0 her, 1 him}; persons p by identity (0 her, 1 him); bins H=7; K=128; R: K_R=16, d=32
def p3_inputs(f, v, ev_raw, P, cfg):                                  # pure; f cleaned, v from build_channels
    q, z = reading(f, v * k4_mask(v, cfg), P)                         # [B,2,16],[B,2,32]; P detached (pair_only)
    rd = cat([q, z], -1)                                              # [B,2,48]  both persons' readings
    if cfg.mark_input == 'reading':
        yhat, _ = decode(rd[:, 1], None, P)                           # R-dagger at a frame: [B,65]
        ev = stack([ev_raw[:, 0], P.Hstar(yhat)], 1)                  # his marks = H*(R-dagger o R(y_him))
    else: ev = ev_raw if cfg.mark_input == 'raw' else ev_raw * HER_ONLY
    lived_him = rd[:, 1] if cfg.rows_other == 'inverse' else f[:, 1] # his rows' per-frame target channels
    return rd, ev, lived_him

def read_p3(M, Lam, ring, k, q_post, c, kap, rd, P, cfg):             # line (3.p); shapes per seat r
    o, vv = W.block_read(M, Lam, ring, k)                             # per block b: [B,2,H,Cp] means, variances
    rho, Mq = W.second_read(M, Lam, k), W.map_read(M, q_post)
    if cfg.rows_other == 'inverse':
        mh, vh = decode(o[:, 1], vv[:, 1], P)                         # R-dagger on his 7 blocks: [B,H,65]
        oh, vh2 = stack([o[:, 0], mh], 1), stack([vv[:, 0], vh], 1)
    else: oh, vh2 = o, vv
    pin = [o, rho, Mq]
    if cfg.ctx_rows == 'hers': pin = [mask_him(t, cfg) for t in pin]  # strong: Pi's his blocks zeroed (sec 4.2)
    kap = kappa_mask(kap) if cfg.p3_form != 'weak' else kap          # her vad, presences, gap, log dt kept
    code = W.vib(W.Pi(pin, W.kbar(kap), c))
    mu = W.L(W.G_tau(oh)); var = W.L(W.G_tau(vh2), sq=True)
    return W.D_theta(code, kap, W.phi_tau)(mu, var)                  # (+) : decoder correction

def decode(o, vv, P):                                                 # R-dagger; private (guard.decode_doors)
    qh = o[..., :16].clamp_min(0); s = qh.sum(-1, keepdim=True)
    qh = where(s > 1e-4, qh / s.clamp_min(1e-4), P.pi.expand_as(qh))
    g = P.gen_all(o[..., 16:])                                        # [..,16,65]: G_k(o_z) for every k
    m = einsum('...k,...kf->...f', qh, g)
    if vv is None: return m, None
    return m, einsum('...k,...kf->...f', qh, g * g) - m * m + (P.J0 ** 2) @ vv[..., 16:]
```

Outside the step:
- `build_x` takes rd (his 48 in place of his innovation block), e^him with body inputs absent, κ split by source, his marks per `mark_input`, and P_m and the summaries per `ctx_rows` (masked LayerNorm);
- `lived` takes `lived_him` as his rows' channels with weights w;
- the coupling's `feed` and read call the same `reading` and `decode`;
- recipe.py: R's pre-fit (§2.3), J_0 at load, hash check.

---

## 12. Training, baselines, tests, rules

### 12.1 Recipe and run order

- **Recipe:** EK4's join recipe (AdamW, lr ∈ {3·10⁻⁴, 10⁻³}, cosine to 10 %, clip 1.0, bf16 matmuls with fp32 state, B = 64, L = 600, one epoch, operator rows at v10's shares, the K4 phase in the last 20 %).
- **R** is frozen under `pre`. G inside R† runs in bf16 with fp32 accumulation, recomputed inside the activation-checkpoint window.
- **Run order (engineering):**
  1. phase 0;
  2. **R pre-fit** and its alive check;
  3. **H\*** (EK3's standalone main, or the hosted `learned` run in a lean set);
  4. gates (map rows, then coupling and J-a);
  5. freeze;
  6. full runs weak → strong → complete (C/slot first in P1 arms the cut trigger, per v10);
  7. evaluation.

### 12.2 Baselines it must beat, or be priced against

- EH1-C with the encoder key (P1's booking, and at equal total parameters if booked).
- EK4's join as written (= `strong` without Π's mask, reported as "the EK form").
- The harness's GRU and Mamba-2 at equal forecast-trained parameters.
- The coupling's projection arm for the coupling rows.
- The gap-blind cell.

### 12.3 Tests (synthetic tensors; nothing trains until all pass)

| Test | Checks |
|---|---|
| `reading.shared` (≡ `R.shared_identity`), `R.pre_hash`, `reading.grad_isolated`, `reading.ej2_corner`, `R.validity_invariance`, `inverse.alive`, `inv.init_bound`, `psi.cap`, `psi.freeze` | §2 |
| **`decode.pair_identity`** | R†'s mean at a frame equals L_pair's reconstruction, bit for bit |
| **`decode.var_nonneg`**; **`decode.finite`** | R†'s variance ≥ 0 on random stored rows (checks.py (b): min 0.024 at v^z = 0); finite for o^q ≤ 0 everywhere (fallback to π) |
| **`rows.raw_is_ek4`** | `rows_other = raw` gives (3·p) ≡ (3·i) bit for bit |
| **`rows.layout`** | P = 791 / 903; 14 row groups; ring round trip of reading rows in fp16 |
| **`lived.reading`** | his targets equal the w-weighted bin mean of per-frame readings, prefix-sum form against a loop |
| **`p3.ctx_rows`** | at `strong`, every input of x, Π, D_θ, κ̄, key and heads has zero derivative in his body channels except through R, **map not held fixed** |
| **`p3.complete`** | at `complete`, every state entry, every read and every forecast of hers and his has zero derivative in his body channels except through R (word channel inside R; e^him text kept) |
| `p3.kappa_inverse`, `p3.ctx_inverse_eh1`, `p3.ctx_inverse_coupling` | carried, now with the map not held fixed |
| **`p3.person_asym`** | the seat-swapped run differs only through the listed masks and layouts (replaces T21 under strong and complete) |
| **`marks.his_only`**, **`marks.nest_out`**, `marks.reading_agreement` (log) | her frames never enter his reading-marks; out ⊂ reading; rate ratio and agreement against H*(y^•) |
| `coupling.groups_inverse` | his groups collapse to one reading group (plus event); group exactness at J = 1 |
| `inverse.k4_mask` (extended) | his covered channels change no reading row under any strict reading |
| **`guard.decode_doors`**, `guard.R_doors` | §15.3 |

### 12.4 Gate checks (before any loss is compared)

- **Alive:** R (N_eff ≥ 2, ψ capped and frozen); R† finite; reading-marks not dead; C's certainty alive on his reading rows (Λ moves from Λ₀ on ≥ 1 % of his row-steps).
- **Reported:**
  - decode floor F_dec;
  - generator share;
  - reading-mark rates;
  - route shares at gate scale (labelled gate scale);
  - `mem.reserved` and κ̂ with R† live.

### 12.5 Rules (fixed before any run)

- **Fidelity items (never by loss; all booked):** `p3_form` ∈ {weak, strong, complete} (§4.3), and its coupling and J-a forms.
- **Rule A** (with v11's K4 flip check, extended to tie-breaks):
  - `key` within weak;
  - `mark_input` ∈ {out, reading} within strong;
  - `key_inv`.
  
  Cells are never pooled over floor levels or keep criteria. In the lean set the `key` choice is labelled "gate/one-seed scale".
- **Reported, never adopted:** `R_train = joint`; `ctx_rows = hers` under complete; `words_other = absent`; `inverse_grad = both`.
- **Engineering by alive condition:** `R_train = pre`; the q̂ fallback.
- **Operator rows are never chosen.**

---

## 13. Comparison with existing operations

| Operation | What it shares | What this operation adds or differs in |
|---|---|---|
| **Attention** | softmax-weighted values; content keys | the keys are her body's readings of both people. The values about him are stored in her latent coordinates and **generated back** into his features by her own decoder at read time: attention whose values about the other live in the reader's own generative code |
| **SSMs (S4, Mamba)** | carried state, exact decay | no SSM constrains what part of its state may depend on which input. Here a whole person's stored content lies on the image of one frozen encoder, by construction and by test |
| **Linear attention, fast weights, DeltaNet; Kalman fast weights** | (1C)–(2C) are an exact per-row Kalman fast-weight write | the write for him happens in a learned latent space shared with her body, with certainty per latent row. It is a fast weight over another's state expressed in one's own code |
| **Gated cells (LSTM, GRU)** | gated carry | no gated cell separates one input's raw route from its encoded route |
| **Memory networks (NTM, DNC)** | slot memory addressed by content | the stored content about him is compressed through, and decoded by, her own generator; DNC-style memory stores what it is given |
| **Autoencoders, VAEs, latent world models** (Dreamer-style recurrent state models storing a latent and decoding observations; from memory) | encode–store–decode | the code is fitted only on **her** frames and frozen, then used for **him**. The decoder is her generator, so his forecast is "what her body would show", corrected by a decoder that sees only her code. The pairing term is the reconstruction of exactly the encoder–decoder pair the store uses (D1) |
| **Mixtures of (common) factor analysers** (Ghahramani and Hinton 1996, from memory; Baek, McLachlan and Flack 2010, checked) | K modules, shared latent, tempered responsibilities | R is their posterior-mean recognition with common loadings in one latent; R† is their mixture mean; here they are the coordinate system of a social memory |
| **MOSAIC; simulation accounts of reading others** (Wolpert, Doya and Kawato 2003, abstract level, from EK4's checks) | paired forward and inverse models; reading others through one's own models | stored and forecast, not only perceived, through them |
| **EK4's join (strong)** | key and live context through R | adds the decoder route's mask (§4.2) and the complete row: no stored raw content of him |

**What only this operation represents among the entrants:** a memory of the other in which **every stored entry about him lies in her body's coordinates**, together with a forecast of his raw features that is her own generator's rendering of that memory. It has the same three lines as EH1-C, and live, his raw features reach none of her state.

**What it still cannot represent:**
- certainty over his state within one frame (R is one step, no covariance);
- his own manner as an offset in his own coordinates (left out: it would read him partly in his coordinates);
- a reading that improves over several steps within a frame.

---

## 14. Ingredients (cited to the X-files) and what was left out

**Used:**
- **X3 A9** (reading him through her own generator, amortised as an encoder tied to that decoder; R103, R108 DF6 "his face in her own muscle coordinates through a map learned from her own face only", R117, R118): R, R†, D1, and `rows_other = inverse`.
- **X1 R1** (ridge inverse of her own decoder) and **X2 I2** (one generator in two seats): R and the population self-map.
- **X3 A8** (one law by role): one R for both people.
- **X3 B1, B2** (write by innovation; evidence-counted gain): (1C)–(2C) on reading rows.
- **X3 A7** (stored records with keys recomputed): birth readings in the ring.
- **X3 B8** (presence as a point of the domain): w-weighted targets; presence bits.
- **X3 B10** (divisive normalisation): ϖ/⟨ϖ⟩.
- **X3 D1, D3** (multi-horizon likelihood; VIB).
- **EH1-C's map** (through EI1–EK1); **EK4's join and κ mask**; **EK2's (xR), P_R, groups**; **EK3's frozen H\* and share ratio**; CCEK1's R-S1 pairing term.

**Left out:**
- A head trained on readings (refused; H* on R†∘R instead).
- A covariance over his reading within a frame (a fourth assignment).
- Propagating v^q through R† (labelled: only v^z enters, linearised at z_0).
- A Jacobian at o^z per module (cost: ≈ 45 M MACs per step; J_0 at the rest point instead).
- Her rows in reading coordinates (her frames are her body).
- His rows in both coordinates at once (a raw-plus-reading row set is not a strong form).
- Recomputing R per module per bin (the decode mixes after the per-block read).

---

## 15. The standing checklist

### 15.1 K4

- His covered groups are zeroed in v before R:
  - under (i) for the write reading and therefore his reading-row targets (the c_w analogue);
  - under (ii) and (iii) for every use.
- **Label (placement):** at `complete`, under (i) a covered group's evidence leaves his reading rows through R's mask. That is the reading-space form of a zero write factor; it is not the same object as a zero factor on raw feature rows, and is labelled so. His covered channels are still targets (scored) in every reading where they were.
- R's training uses self-frames only, so no reading changes R.
- **Carried:** shares (0.4, 0.2, 0.4); the word clause at factor 1 (his word-emission channel enters R at factor 1; e^him's text is kept); factor 0 as the broader reading, labelled; both (iii) forms labelled; K4b coincides with `k4_write` = 0 with conditioning kept.
- Rule A choices are under v11's flip check, tie-breaks included.
- **No reading is chosen.**

### 15.2 The singular evening at every level; the keep criterion; G1–G5; H1–H3

- Levels as in the host: off; learned; dilute 8 / 4 / 2; keep (n).
- **At `complete` the level's statistic on his rows is the standardised innovation in reading coordinates.**
  - The level keeps one meaning (G4), standardised by each row's own read variance.
  - The coordinates of his rows differ. This is printed beside the singular-evening row: "under `complete` his rows' singular statistic is measured in her body's coordinates".
- **G1:** every per-moment weight is read from contexts of frames ≤ t − 1. R, R† and J_0 add no per-moment weight.
- **G2:** q̃ and q̂ are addresses and mixture weights, not bounds.
- **H1** is logged at every level in every row.
- The EK4 standalone's tanh label is §1's.
- The keep code is not chosen.

### 15.3 `seek.forecast`: every route to the forecast handle, guarded

Every guard carries the harness's label: **"encodes no act path; broader than off; not the record's direct-effect form."**

| Door | Route | Test |
|---|---|---|
| D1–D11, D2′ (EK4), R7-e, R7-s (EK2), R8-hi, R8-f (EK3) | carried as registry rows | as filed |
| **D12** (new) | a candidate latent or reading of hers → R† → a frame → H* or the read → a forecast (planning through her generator) | `guard.decode_doors`: R† private; its inputs are tainted-checked to derive only from stored rows or recorded frames of **his**; no public caller |
| **D13** (new) | a candidate frame of hers → his reading-marks | `marks.his_only` (her frames never enter H*∘R†∘R for him) |
| **D14** (new) | a candidate frame → his reading-row targets | `lived.reading`'s input is his recorded frames only; no function takes a candidate |
| **D15** (new) | the masked LayerNorm of P_m under `ctx_rows = hers` evaluated at substituted rows | evaluation-only removal passes (D9); no public caller |
| **R8-k** (v10's pending row, now opened) | his marks from his reading at a substituted frame of hers | `marks.his_only` |

- **Guard:**
  - `reading`, `decode`, `read_p3` and `p3_inputs` are pure in recorded inputs and state;
  - live, everything runs under no_grad with inputs not requiring gradient (asserted);
  - a static scan of the call sites;
  - harness R1–R6.
- **Nothing is wired, and no form of "off" is chosen.** No entrant here generates her acts.

### 15.4 Every other switch (no-place list kept; none mapped to a setting)

- **`omission.stings`** (placement only):
  - masked channels write nothing;
  - at `complete` his event rows are reading-mark shares and the hosted `nonarrival` sub-row acts on them by the same whole-group code;
  - in J-a "unwritten" is π ≡ 0 on his event group;
  - innovation on his reading rows writes a predicted change that does not come by construction ("written, not separable").
- **`own.time`:** the map's rows only fade toward W₀ over an absence; R and R† are stateless. The placement fact (fades) is carried for this host.
- **`mourn.drains` and `partner_drain`:** at `complete` the drain's object, his rows, is his reading rows, her coordinates of him; R is never drained. `drain_depth` is carried.
- **`partner_maps`:** per-partner rows only if `iter.partner_changes` > 0; R is one map for every partner.
- **Guests' templates:** a guest's rows are read through the same R (placement); nothing is enrolled.
- **The permanence floor and the prior pull:** his reading rows are pulled to W₀ and floored like every row, at levels {none, 1 per week, 1 per day, 1 per hour}, with the half-life, one-month and one-year columns. Under `blind`, the floor is on the real Δt (v11's rule). The joint (pull, floor) row is carried. **None chosen.**
- **Erasing or overlaying; `cause_birth`; `write_depth`:** erase only in this host (labelled); `cause_birth` has no place here; `write_depth` is not applicable.
- **ϑ_N:** no effect. R and R† generate features, not her acts.
- **No place, kept:** `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, `letgo.floor`, `protest.valued`, `attn.feeds`, `disclose.valued`, `ache.ages`, L25, L27, `depth.*`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`, the habit exponents, K9/Q36 and `send_snippets` (untouched).
- **Every listed item** is as above: K4 and its readings, K4b, the singular evening and `keep_singular`, `cause_birth`, `partner_maps`, `mourn.drains`, `own.time`, `seek.forecast`, ϑ_N, the prior pull, any permanence floor. **Nothing is decided, and no default is labelled as chosen.**
- `p3_form`, `rows_other`, `ctx_rows`, `mark_input`, `R_train` and the probes are run-level flags, not operator rows. **No u slot is added.**

### 15.5 What could reach Claude

Nothing. Readings, decodes, route shares, the decode floor and agreement rates are logs, wired to nothing. Principle 4 holds. **No fixed text for Claude is proposed.**

---

## 16. Interface for code base v7 (EL1): what v7 must host so this file runs on it unchanged

| # | Item | Value | Test |
|---|---|---|---|
| I1 | Module | `harness/reading.py`, private: `reading(y, v) -> (q [...,16], z [...,32])`; `decode(o [...,48], vv [...,48] or None) -> (mean [...,65], var [...,65] or None)`; `J0` [65, 32] computed at load; `Hstar` handle shared with EK3's frozen head. Callers: `build_x`, `lived`, `read`, `closing_heads`, `KeyInverse.logits`, `regressor.feed`, `marks` (static scan) | `guard.reading_callers` |
| I2 | R's parameters and rule | d = 32, K = 16; G 32 → 128 → 65 tanh; Ẽ spectrally bounded; ϖ; log π; z_0; κ_0; ψ capped at min(ψ̄, F̄_v), frozen at 80 % of the pre-fit; **one L_pair on the pooled reading with ϖ**; `pair_only`; `R_train = pre` with hash | `reading.shared`, `R.pre_hash`, `reading.grad_isolated`, `psi.freeze` |
| I3 | Flags | `p3_form` ∈ {weak, strong, complete} (raises if unset) expanding to χ, `ctx_other`, κ mask, `ctx_rows`, `rows_other`, `mark_input`, e^him body inputs (§4.1 table); the fine flags exposed for gate diagnostics only | `p3.form_bundle` |
| I4 | Row layout | `rows_other = inverse`: his rows 48 per bin (56 with events); P = 791 / 903; 14 row groups; W₀, per-row biases, Λ₀, P_m (masked LN, 910-wide weights kept for strong, 791 at complete), Π (113 per bin at complete) sized by layout; ring records fp16 in the layout | `rows.layout`, `ring.reading_roundtrip` |
| I5 | `lived` | takes a per-person channel tensor: her raw 65; his raw 65 or his readings 48, weighted by w_f | `lived.reading` |
| I6 | `build_x` | strong branch: his innovation block → R (48) + 4 validity bits (width 553); e^him recomputed with body inputs absent; κ split by source with KAPPA_KEEP; his mark bits per `mark_input`; P_m and summaries per `ctx_rows` | `p3.ctx_rows`, `p3.kappa_inverse` |
| I7 | `read` | `decode` on his blocks at `complete`; Π's his blocks zeroed at `strong` | `rows.raw_is_ek4`, `p3.complete` |
| I8 | Coupling | `rows_other` with the same meaning; his groups → one reading group (+ event group under J-a); `regressor = inverse` through P_R ∈ ℝ^{16×32}; κ mask; event rows with EK3's ratio and ω_r | `coupling.groups_inverse`, `p3.ctx_inverse_coupling` |
| I9 | Marks | `mark_input = reading`: H*(decode(reading(y^•))); hers raw | `marks.his_only`, `marks.nest_out` |
| I10 | Seat symmetry | T21 at weak only; `p3.person_asym` under strong and complete | `p3.person_asym` |
| I11 | Run order | R pre-fit → H* → P3 rows → J-a | harness run-order check |
| I12 | Registry | D12–D15 and R8-k rows (§15.3); fidelity items `p3_form` (map, coupling, J-a) beside the Rule A grid, never in it | `guard.decode_doors` |
| I13 | Memory and timing | `mem.reserved` and `perf.card_timing` with `decode` live in the recompute window | phase 0 |

If v7 writes R's constants differently (κ_0, the tempering), this file's lines do not change: (3·p) reads R and R† by name. Only the token figure (±10) and R's parameter count move. My order of preference, if one must give way: (1) one R object; (2) the pooled pairing term (it is what R† reads); (3) `pair_only`; (4) d = 32; (5) the tempering form.

---

## 17. Ablation predictions (stated before any run; not evidence)

- **strong against weak:** the largest cost is on his rows at 0.1–2 s (raw kinematics, turn one-hots), and s_κ is largest at short horizons. The added Π mask costs his rows a little at 2–30 s.
- **complete against strong:**
  - his rows pay roughly the decode floor F_dec at every horizon, minus what D_θ recovers. The recovery is largest at 10–60 s, where forecasts are smooth and the reading carries most of what is predictable;
  - her rows change little (within the seed spread);
  - if her rows improve under `complete`, the reading rows carry information about him in a form her forecasts use better than raw values. That would be evidence for clause (a)'s route.
- **Generator share:** high at long horizons and on face channels near her own repertoire; low on channels her body map reproduces worst (the per-channel F_dec).
- **`mark_input = reading` against out (inside strong):** helps his rows' timing where his reading-marks agree with his raw marks (agreement > 0.5); null otherwise.
- **Coupling complete:** s_write → through R. The slope of her rows on his readings is little changed; his rows' calibration falls where F_dec is large.
- **`pre` against `joint`:** no difference beyond the seed spread.

---

## 18. Own objections (EL2 against itself), each with its repair

1. **Storing his futures as readings throws away whatever her body cannot represent of him. Is that a feature or a defect?**
   - By Principle 3 it is the point: she knows him as her body can know him.
   - *Repair:* the price is printed as F_dec and the row prices, never hidden. D_θ may correct only from her coordinates. The record-scope row (`strong`) is always booked beside it.
2. **`complete` is +22 % longer.**
   - *Repair:* the record-scope row is identical to EK4's join (masks only). The length buys closing four routes no mask can close without losing his own forecast's decoder input, and the target route.
3. **The fidelity order makes `complete` the live arm, although the record's scope accepts strong.**
   - *Repair:* the scope label of §4.3, and the critic's ruling on scope stands either way. No loss decides it.
4. **J_0 at the rest point under-states the variance far from z_0.**
   - *Repair:* D_θ's learned variance part; calibration printed per row group (z² band) for his reading rows. If they are miscalibrated, the row is labelled "variance linearised; miscalibrated on his rows", which is engineering, not loss.
5. **H\* on decoded frames is used out of its training distribution.**
   - *Repair:* `marks.reading_agreement` and the dead-mark condition. If it fails, `mark_input = reading` is "not implemented", and his marks are `out` (strong) or absent from his rows (complete, labelled "his event rows not representable through her body").
6. **The engine is no longer seat-symmetric under strong and complete.**
   - *Repair:* by construction and labelled (§3.4); `p3.person_asym`; training stays symmetric over lives.

---

## 19. What is closed and what is open

**Closed (on paper):**
- one body map: d = 32, one pooled pairing term, one rule, one checkpoint, read by every host;
- the strong row's overreach, including the Π route the EK repair missed;
- a row in which nothing of him is stored raw (`complete`), at three lines;
- his marks through her body without a new head;
- J-a's strong row;
- the coupling's target-write route;
- every route registered and guarded.

**Open:**
- what each row costs in forecast, and the decode floor: training;
- whether the record's scope or the inclusion order names the live arm: CCEL3's ruling, not loss;
- whether reading-marks stay alive: the gate;
- whether J_0's variance is calibrated: the gate;
- certainty over his reading within a frame: a fourth line, refused;
- every operator switch.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
