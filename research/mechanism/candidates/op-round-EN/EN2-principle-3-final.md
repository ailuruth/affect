# EN2: Principle 3 final (deepens EM2)

Designer EN2, round EN, 2026-12-22. Slot: row EN2 of op-round-EN/00-brief.md. This file deepens op-round-EM/EM2-principle-3-hosted.md on every objection CCEM1, CCEM2 and CCEM3 raised against it (and on the objections against EM1 and EM6 that concern the function this file owns), and writes its place in the code base: v8 as filed (EM1) and v9 (EN1, written in parallel; §16 states what v9 must host).

## Count and length, first

- **Count: three display lines**, (1C), (2C) and (3·p′), each one assignment. They are EM2's lines, byte for byte.
- **Against EM2: identical in length on every row.** No row got longer or shorter.
  - Counting convention: CCEB1's as kept by CCEM1 (one rule on a stacked state counts once; a running normaliser, a no-gradient decayed ratio, a ring and a stated MLP are primitives; a closed form fixed by a displayed line counts inside it; **R counts once per setting**, inside the line that reads it, CCEM1 ruling R2). Tokens are CCEH1's len.py, run unchanged over this file's display blocks. A private count, not evidence: (1C) 104, (2C) 94, (3·p′) 404 raw, 397 label-normalised as CCEL1 and CCEM1 count.

  | Setting (three lines each) | EM2 | **EN2** | Against EM2 |
  |---|---|---|---|
  | **Map C, `p3_form = strong`** (the live arm; = EK4's join, = v8's (3·i) setting) | 485 | **485** | **identical** |
  | Map S, `strong` | 404 | **404** | identical |
  | **Map C, `p3_form = complete`** (booked beside, labelled broader): 104 + 94 + 397 | 595 | **595** | **identical** |
  | Map S, `complete` | 514 | **514** | identical |
  | Map C, `complete`, `events = channels` | 615 | 615 | identical |
  | Coupling `complete`; J-a strong; J-a complete | 629; 528; 634 | 629; 528; 634 | identical |

- **Why nothing moves in the display.** Each repair this round sits in the where-list, in the harness or in numerics:
  - **W3′ per target** is a mask and a routing of line (3·p′)'s inputs and outputs (who reads code°, who reads code•), as in EM2.
  - **The keep statistic** is the harness's per-moment flag, owned by the harness and identical for every entrant since EF3 (a no-gradient running percentile of a per-frame mean, a primitive by the convention). Its new part for him reads R, which is already displayed in (3·p′), and a running per-dimension scale (a running normaliser, a primitive). It is not written into any entrant's lines, now or before. If a critic counted the flag's statistic as a line of its own, it would be a line of the harness, and every entrant since EF3 would carry it equally.
  - **fp32 from the generator** is numerics: the same G_k, evaluated in a different precision.
  - Route shares, forecast prices, decode floors, the read-scale decomposition, the curvature bound and the flag-agreement rates are evaluations, read by nothing (CCEK1's and CCEM1's ruling on evaluations).
- Private files (not evidence): /tmp/claude-0/EN2/eqs.md (the three lines), chk.py (numerics, the read-scale decomposition, the door test on a toy), budget.py, fwd.py (the 30-line forward).

---

## The three equations (map host C; S uses (1S), (2S) with the same (3·p′))

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_{t,j} \;=\; \bar\Lambda_{t,j}\;+\;\check{\mathbf a}_{t,j}^{\top}\,\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma^{(-j)}_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t\,\check{\mathbf a}_{t,j}\qquad\text{(row by row; } \bar\Sigma^{(-j)}=\bar\Sigma \text{ with entry } j \text{ set to } 0\text{)}
$$

$$
\textbf{(3$\cdot$p$'$) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,G_\tau\,\hat o^r_t,\ (L\,G_\tau)^{\odot2}\,\hat v^r_t\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big),\ \ (\hat o,\hat v)=\big(o^{\circ},v^{\circ};\,R^{\dagger}(o^{\bullet},v^{\bullet})\big)}_{\text{per block } b},\quad \underbrace{k^r_t=\operatorname{sparsemax}\!\Big(\big(W_q\big[R(y^{p}_t,m^{p}_t)\big]_{p\in r}+\chi\,W_c\,c^r_t\big)/T\Big),\ \ \mathbf y^{\bullet}_t=\big\langle R(y^{\bullet},m^{\bullet})\big\rangle_{\mathcal L},\ \ R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\ \ R^{\dagger}(o,v)=\Big(\hat o=\textstyle\sum_k\hat q_k\hat g_k,\ \textstyle\sum_k\hat q_k\big[(\hat g_k-\hat o)^{\odot2}+J_k^{\odot2}v^{z}\big]\Big),\ \hat q=\tfrac{[o^{q}]_+}{\mathbf 1^{\top}[o^{q}]_+},\ \hat g_k=G_k(o^{z})}_{g_k=G_k(z_0)}
$$

**Symbols:** every symbol is EM2's (and through it EL2's and EK4's). R(y, v) is her body map (a frozen mixture of K = 16 generator modules G_k, each a stated MLP 32 → 128 → 65 with tanh, and their amortised encoders Ẽ_k); R† is its decode, with mean Σ_k q̂_k G_k(o^z) and centred variance Σ_k q̂_k[(ĝ_k − ô)^{⊙2} + J_k^{⊙2} v^z]; J_k = ∂G_k/∂z at z₀. **∘ is her and • is him, by person in every seat;** "her" in training is each recorded person in their own lives (placement fact, §2).

**What changes behind the lines this round** (each marked ▲ below):
1. **W3′ per target is the one strong-form function** (one name, `p3.mask_him`; v8's `p3.ctx_rows_hers` and EM3's `w3` are aliases). It now includes the keep statistic in its faithful form and one normalisation rule.
2. **The keep statistic under `strong` and `complete`** reads her channels' surprise **plus his 0.1-s step read through her body map** (route D19). His part reads R only at his recorded frames, so it passes the door test that defines Principle 3 (§W3′.2 says why his own forecast cannot be the reference at `strong`).
3. **The generator runs in fp32 on the decode path**, so its output leaves the last layer in fp32 and the centred variance is formed before any bf16 rounding. A private check shows that an fp32 last layer alone is not enough; both layers must be fp32 (§2.2).
4. **Route shares and each form's forecast price are stated as training measures** (§6), with r10 split into its raw part (closed) and its through-R part (D19, open by design).
5. **Every interface item is reconciled with v8 as filed and with v9** (§16), `keep_ch` included.

---

## Where-list (EM2's W1–W11 hold unless marked ▲)

- **W1′. `p3_form` ∈ {weak, strong, complete}: a fidelity item, never in Rule A.** The configuration raises if it is unset. Each value is a fixed bundle of flags (§4.1). **The live arm is `strong`** (§4.3).
- **W2.** `rows_other` ∈ {raw, inverse}, stored on padded rows (W9).
- **▲ W3′. `p3.mask_him`: one function for every reader, defined per target person.** Under `strong` and `complete` it applies all of (a)–(f) below, at every singular-evening level, every keep level × criterion × hold, every floor level and both K4 phases. Under `weak` it is the identity and the keep statistic is the harness's original.
  - **(a) Summaries.** P_m and all 14 row-group summaries are computed from her rows only (v7-10; EM2 W3′ (a)).
  - **(b) Decoder code per target (`dec_code = per_target`).** One Π and one VIB, applied at two masks:
    - code° = VIB(Π[·] with his blocks of o, ϱ and M_t q zeroed) serves **her targets, the exported read vector r°, and every reader of r** (act head, body read, path read, `ttt` read, probes);
    - code• = VIB(Π[·] unmasked) serves **his targets only**.
    - At `complete` his rows are readings, nothing is masked, and code° = code• by construction.
  - **(c) ▲ The keep statistic (route D19).** Under `strong` and `complete` the harness's common statistic is **her QC-clean channels' surprise against her 0.1-s forecast, plus his 0.1-s step in her body's coordinates** (exact form in §W3′.2). His raw channels do not enter it; his frames enter only as R's readings of his recorded frames. `keep_stat` ∈ {all, hers_reading, hers}: `weak` ↦ all; `strong`, `complete` ↦ hers_reading. `hers` (his part removed) is a labelled value, "broader than Principle 3: his surprise leaves the common criterion", reported beside, never live.
  - **(d)** κ by `p3.kappa_inverse` (EL2, unchanged); e^him recomputed with his body inputs absent.
  - **(e) ▲ One normalisation rule under a mask** (CCEM2 interface item 3). Any normaliser downstream of the mask (LN inside Π where a host has one, EM3's normalisation of r°, any reader's input LN) takes its mean and variance **over unmasked entries only**, and writes 0 at masked entries. Full-width LN is the special case of an empty mask (`p3.ln_unmasked`, tested both ways). This removes a difference between EM1 and EM3 without letting any masked value back in.
  - **(f) The defining test is `p3.her_state`**, operationalised by **pinning R's door** (§W3′.3).
- **W4.** κ mask: EL2's, unchanged.
- **W5.** `mark_input` ∈ {raw, out, reading}: EL2's; R8-k opened with `marks.his_only`.
- **W6′. One R, one price:** 1.0–2.0 (central 1.5) data-centre GPU-h, booked once per programme, until phase 0b times it. **▲ Two more constants are stored with R's hash:** the population RMS of R's 0.1-s reading steps on the pre-fit frames, `R.step_rms` ∈ ℝ^48 (it starts D19's scale), and the curvature constants H_{k,f} ∈ ℝ^{16×65} (evaluation only, §6.3).
- **W7, W8:** EL2's (e^him without body inputs; K4 masks before R).
- **W9. Padded rows:** EM2's (his rows at `inverse` padded to 65: 48 reading rows, 17 dead rows at validity 0, never written, read or scored; their W₀, biases and Λ₀ frozen at 0 and not counted). `strong` and `complete` keep identical tensor and parameter shapes.
- **▲ W10′. R†'s numerics.**
  - **`decode_prec = all_fp32` (written):** both of G_k's layers run in fp32 with TF32 off on the decode path, so ĝ_k is fp32 out of the last layer, and ô and the centred variance are formed in fp32. Gradients flow through it as before.
  - **`decode_prec = last_fp32`** (CCEM1's form: first layer in bf16 autocast, last layer fp32 out) is an engineering arm. It may replace `all_fp32` only if `decode.var_train_precision` passes on stored rows of a real gate checkpoint (§12.3). It is chosen by that test, never by loss.
  - `num.no_tf32` covers this path. G's matmuls are no longer in the autocast region on the decode path. The mark path (H* on R†∘R) is unchanged and may stay bf16, because it uses the mean only.
- **W11.** q̂'s alive rule (EM2's): fallback share and negative-mass share logged per row group, alive if both < 1 %, else `q_norm = softplus` (engineering, by the alive condition).
- **▲ W12. J_k stays at z₀** (EM2's per-module rest-point Jacobians, 16 × 65 × 32 constants). The training line does not change. Calibration of his reading rows is printed per **distance band ‖o^z − z₀‖** (deciles on his live blocks), and an evaluation-only diagnostic computes the exact J_k(o^z) on 1 % of his blocks (`decode.jac_gap`, §12.4). Why not train with J_k(o^z): ≈ 4.3 M multiply-adds per block for 16 full Jacobians, ≈ 60 M per stream-step over his 14 blocks, about ten times the host's whole step (3.8–5.9 M).

### W3′.1 Per target, in one table (what of his may reach each consumer, live, under `strong`)

| Consumer | His raw recorded frames | His raw stored rows (o•, M q of his rows) | R's readings of his recorded frames | Presence, validity, words |
|---|---|---|---|---|
| Her rows' write, certainty, hold, singular-evening statistic | no | no | yes (through the key, x and the keep flag) | yes |
| P_m, 14 summaries, trackers, normalisers into x, κ̄, Π, D_θ | no | no (her rows only) | yes | yes |
| Key (χ = 0) | no | no | yes | — |
| **Keep flag (common)** | **no** | **no** | **yes (D19: his step)** | validity pattern only |
| D_θ for **her** targets; exported r°; act head, body, path, `ttt` reads, probes | no | no (code°) | yes | yes |
| D_θ for **his** targets (code•); L G_τ on his blocks | no | **yes: his own forecast only** (the record's scope) | yes | yes |
| His rows' write (r9) | yes (his rows only) | yes | yes | yes |

At `complete` the "his raw stored rows" column is empty everywhere: his rows hold readings and are decoded by R†.

**Placement sentence beside the strong row (CCEM3 m1):** "His raw stored values shape the read's shared weights (Π, VIB) in training only, through his targets' gradient, as every recorded partner's features shape every weight. This is population learning, not live state. Live, code° is a function of her rows and R's readings, and code• reaches his targets only." No mask is needed for this. His recorded features are targets in every row, because training needs targets.

### W3′.2 The keep statistic under the strong forms (route D19), exact

**The harness's statistic before this round** (EF3, EG6, v8): z̄²_t = the mean over QC-clean live channels of both persons of ((Y_{t+0.1 s} − μ_t(0.1 s))/σ_t(0.1 s))², from the shared decoder's 0.1-s forecast, no gradient, unclipped targets. The flag f_t is "z̄²_t at or above the stream's running percentile for the drawn keep level". It sets the confirmation count n of every write of moment t, her rows included, once Y_{t+0.1 s} is known.

**Under `strong` and `complete` (`keep_stat = hers_reading`):**

z̄²_t = ( Σ_{f∈her} w°_f e°_{t,f} + c•_t · m•_t ) / ( Σ_{f∈her} w°_f + c•_t ), with

- e°_{t,f} = ((Y°_{t+0.1,f} − μ°_{t,f})/σ°_{t,f})². Her surprise against her own 0.1-s forecast. Under W3′ (b) that forecast reads code° and her blocks only.
- m•_t = (1/48) Σ_{d=1}^{48} ((R_d(Y•_{t+0.1}) − R_d(Y•_t)) / ŝ_{t,d})². His 0.1-s step in her body's coordinates, standardised per reading dimension.
- ŝ_{t,d}: a per-stream running RMS of that step, no gradient. It starts at the population figure `R.step_rms`_d at a life's birth, is floored at ¼ of it, has a half-life of 10 lived minutes (a labelled engineering constant), does not update on gap steps, and is reset only at a life's birth.
- c•_t = Σ_f w•_f (his QC-clean valid channel count at t + 0.1, so a fully valid pair is weighted half and half, as under `weak`), **set to 0** when:
  - he has no valid frame at t;
  - a gap lies between t and t + 0.1;
  - his validity pattern differs between the two frames (a face that appears or vanishes moves the reading without his moving);
  - or it is the first frame of a life.
- The readings are the write reading under every K4 reading: his covered groups are zeroed in v before R, because the flag is a quantity of the write. They are R's fp32 outputs, computed once per frame for the key and cached for one step in the tracker. The ring's fp16 copies are not used, because a 0.1-s step is small against |R| and fp16 rounding would show in it.

**Why his reference is persistence in her coordinates, and not his own forecast read through R.** CCEM3 proposed "R's reading of his recorded frame at t + 0.1 s against R's reading of his forecast mean". At `complete` that is admissible: his forecast is a function of his reading rows and R† only. **At `strong` it is not, and the door test would refuse it:**
- At `strong`, μ•_t = L G_τ o•_t ⊕ D_θ(code•, …). o• is the attention mix of his raw stored lived rows (bin means of his raw recorded frames), and code• reads them too.
- Perturb his raw recorded frames by any δ while R's outputs of those frames are held fixed (the pinned door, §W3′.3). Every reading is unchanged, but his raw rows move by the bin means of δ, so μ• moves, and so does R(μ•). R is evaluated at a forecast, not at a recorded frame, so the pin does not reach it. Unless δ̄ happens to lie in the null directions of R's Jacobian at μ•, which differ from those at the recorded frames, the flag moves, n moves, and her rows move.
- So his stored raw values would reach her rows through his forecast. That is further than the record's scope ("read back as his own forecast, and no further"), and it would contradict code•'s privacy (D16, `dec.code_him_private`).
- Private toy (chk.py (c); a linear R with a null space, a nonlinear forecast from raw stored frames; not evidence): with R's outputs pinned, the persistence form changed by 0 and the forecast form by 0.78.

At `strong` no forecast of him is admissible without a new head and a new loss term, which this file does not add. So **persistence in her body's coordinates** is the only reference that is both admissible and free of new parameters. At 100-ms frames it is also the usual 0.1-s baseline. **One rule in both strong rows** keeps `strong` and `complete` paired (N5′): if their flags differed by construction, Δ(complete ‖ strong) would mix a change of keep criterion into the price of the value route.

**What `common` now means under the strong forms, labelled beside the keep row:**
- under `weak`: both persons' surprise against the shared decoder's 0.1-s forecast;
- under `strong` and `complete`: her surprise against her 0.1-s forecast, and his 0.1-s change as her body reads it, against persistence.

A moment can still be singular because of what he did, which is what the record's `common` keeps (CCEM3). The remaining difference (his reference) is forced by Principle 3's scope, not chosen. It is measured by the flag-agreement rates of §6.4, and keep results are reported per `p3_form`, never pooled (G4).

**Forms, one table:**

| `keep_stat` | Her part | His part | Where | Label |
|---|---|---|---|---|
| all | surprise vs forecast | raw surprise vs his forecast | `weak` only | the harness's original |
| **hers_reading** | surprise vs forecast | **0.1-s step of R's readings vs persistence** | **`strong`, `complete` (live arm's form)** | D19 |
| hers | surprise vs forecast | none | gate cell (full set) and evaluation removal pass | "broader than Principle 3: his surprise leaves the common criterion" |
| forecast_R (evaluation only, D19-e) | surprise vs forecast | R(Y•_{t+0.1}) vs R(μ•_t), per-dimension standardised | computed on validation, read by nothing | at `strong`: "outside the record's scope: his stored raw values reach her keep count through his forecast"; at `complete`: admissible, reported |

`own` is per row group and unchanged: her rows read her own surprise.

### W3′.3 `p3.her_state`: the defining test, with R's door pinned

- **The rule as an identity (34, restated per target; for v9 to host).** Under `p3_form = strong` with W3′, these are functions of her rows, R's outputs of his recorded frames, his validity bits, his words and his presence, **and of nothing else of his**:
  - every input of D_θ's her-target outputs, the exported r°, the key, κ̄, every head, the keep flag, every tracker and normaliser into x;
  - her rows' (M, Λ) after a lived window;
  - every hosted reader (act head, body, path, `ttt`).

  His-target outputs may also read his raw stored rows and code•.
- **The test, exact and without tolerance.** One harness context, `pin_reading`, serves R's outputs of his recorded frames from a cache filled on the unperturbed pass. R evaluated at anything else (a forecast, a candidate frame) is not served from the cache. Then:
  1. run a lived window (L = 64 frames, with a forced flagged moment and a forced gap step) with his raw body channels perturbed by random δ, and the map **not** held fixed;
  2. require the listed quantities to be **bit-identical** to the unperturbed run;
  3. as a power check, run the same perturbation unpinned and require a change in her key (the test can see a route).
- **At `complete`:** the same, plus his rows, code• and his targets' outputs. The word channel stays inside R, and e^him's text is kept.
- **The grid, batched (CCEM2).** The operator cells (singular-evening level 5 × keep {unset, level × budget} 10 × criterion 2 × hold 2 × floor level 4 = 800) are **values of u, so each stream of a batch carries one cell.** The whole grid is 13 batches of 64 streams under **one compile per (`p3_form`, `k4_phase`, host)**: 2 × 2 compiles per host, instead of 800.
  - Only a factor that some host maps to a compile-time constant falls back to a covering design over the route-relevant factors (singular level × keep level × criterion × hold, strength 3, ≈ 100 cells), with the full grid on any failure.
  - Cost: ≈ 3 short forwards per batch, inside phase 0b's 0.15–0.4 data-centre GPU-h.
- **One test, every host:** `p3.act_rows` (EM3/EN3), `guard.body_p3` (EM4/EN4), `p3.path_strong` (EM5/EN5) and `p3.ttt_split_isolated` (EM6/EN6, now at every keep level × criterion × hold) are instances of `p3.her_state` with the pinned door. Each owner lists its own quantities.

---

## In words

- Her body map R is a small autoencoder of her own frames. It is trained once, on people's frames in their own seat, and frozen.
- She reads his frame through it, and her context, address, decoder and every reader of her state see him only through it.
- In the live arm (`strong`), what he went on to do is stored as he did it, and may be read back only as her forecast of him.
- What decides whether a moment of hers is kept hard includes how much he moved, as her body reads him. It does not include how far he departed from a forecast built from his raw record.
- In the booked row (`complete`), what he went on to do is stored as what her body would have had to be to show it, and her own generator renders it back, now in full precision.
- Nothing names a mode, a channel's meaning, a situation, a behaviour or a feeling. Every weight is fitted by predicting recorded features.

---

## 1. Objection table: every EM critic's objection against EM2 (and against EM1 and EM6 where it concerns W3′), with its repair and where it sits

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEM3 §2.2 serious; ruling 3** | "Her channels only" in the keep statistic is broader than Principle 3 and changes what `common` means under the live arm; his surprise may reach the flag through R | **`keep_stat = hers_reading`** under `strong` and `complete`: her surprise plus his 0.1-s step read through R (D19), person-balanced as under `weak`. `hers` becomes a labelled value ("broader than Principle 3"), reported beside (a gate cell in the full set and an evaluation removal pass), never live. **Deepened:** the forecast-referenced form CCEM3 proposed is shown to fail the door test at `strong` (his stored raw values reach her rows through his forecast), so its reference is persistence in her coordinates. It is kept as an evaluation (D19-e). Test `p3.keep_stat_through_R` replaces `p3.keep_stat_hers` (alias kept) | W3′ (c); §W3′.2; §6.4; §12.3 |
| CCEM3 checklist (G4; "nothing decided by code") | The common statistic changes meaning between rows; a bundle fixes what a drawn column means | The only remaining difference (his reference) is forced by the decided Principle's scope, labelled beside the keep row, and **measured**: flag agreement among all, hers_reading, hers and forecast_R per keep level (§6.4). Keep results per `p3_form`, never pooled. The keep code is not chosen | §W3′.2; §6.4; §15.2 |
| CCEM3 m1 | code• trains the shared Π/VIB weights, so his raw stored values shape code°'s weights | Placement sentence beside the strong row: population learning in training only; live, code° is a function of her rows and R | §W3′.1; §9 |
| CCEM3 m2 | The placement fact should sit beside F_dec^w too | Printed beside every decode floor (frame, window, read) and every price | §6.3 |
| CCEM3 m3 | `omission.stings` per `p3_form` and K4's factor-0 label are right | Kept unchanged | §15.1; §15.4 |
| **CCEM3 ruling 2; EN slot** | W3′ is the strong form; v8's shared mask is a diagnostic; `p3.her_state` over every hosted reader | `p3.mask_him` is the one function (aliases `p3.ctx_rows_hers`, `w3`); v8's `pi_mask` survives as `dec_code = shared_masked` (gate diagnostic and departure form). `p3.her_state` runs on act head, body, path and `ttt` as instances with the pinned door | W3′; §5; §16 I8, I17, I18 |
| **CCEM1 EM2-m1** | ĝ_k is rounded to bf16 before centring, so with small module spread the variance is inaccurate; the fp64 reference must use unrounded outputs | **fp32 out of the generator's last layer, and more:** a private check shows an fp32 last layer alone still errs ≈ 4.5 % (median relative) at 1 % spread, because the first layer's bf16 inputs and weights are rounded independently per module. So `decode_prec = all_fp32` is written; `last_fp32` (CCEM1's form) is an engineering arm admitted only by the precision test on real gate rows. `decode.var_train_precision` compares against an **fp64 reference from fp32 weights and unrounded inputs**. Step time and memory re-priced | W10′; §2.2; §7; §12.3 |
| **CCEM1 EM2-m2** | J_k is taken at z₀ while ĝ_k is at o^z | J_k(z₀) kept in training (≈ 60 M multiply-adds per step for the exact form, ten times the host). Calibration printed per ‖o^z − z₀‖ decile; `decode.jac_gap` computes the exact J_k(o^z) on 1 % of his validation blocks and prints the variance gap per band | W12; §2.3; §12.4 |
| **CCEM1 EM2-m3** | The read-scale gap is a log, not a bound | **An exact three-term decomposition** of the gap (generator curvature at fixed weights, covariance of weights and outputs, Jensen gap of the weights), with a **closed-form bound on the curvature term**: \|T1_f\| ≤ ½ Σ_k q̂_k(q̄) H_{k,f} Σ_i s_i‖z_i − z̄‖², H_{k,f} = (4/(3√3)) Σ_h \|W2_{k,fh}\| ‖W1_{k,h}‖² for tanh. All printed beside the measured gap (identity residual 3.5·10⁻¹⁵ and bound ratio ≤ 0.01 on a private toy; not evidence) | §6.3 |
| **CCEM1 EM1-S1** (against EM1; my function) | v8 misses r10; identity 34 is stated for one decoder code | Identity 34 restated per target (§W3′.3) with the keep flag inside it; `p3.her_state` covers her rows' (M, Λ); v9 hosts W3′ in full | §W3′.3; §16 I8, I20 |
| **CCEM1 EM6-S1** (against EM6; my W3′ (c)) | The keep statistic reaches her test-time network's step weight | The keep flag is one harness function. Under `strong` its D19 form reaches ω^i's n only through R. `p3.ttt_split_isolated` runs at every keep level × criterion × hold with the pinned door | §5; §16 I18 |
| CCEM1 R2 | R counts once per setting | Used: strong 485, complete 595 | Count |
| **CCEM2 EM2 grid** | `p3.her_state` over ≈ 800 cells, each a compile | **Cells are values of u, so each stream carries one:** 13 batches under one compile per (`p3_form`, `k4_phase`, host). A strength-3 covering design only for compile-time factors | §W3′.3; §12.3 |
| CCEM2 interface 1 | Two masking forms coded (EM1 shared, EM2 per_target); r10 missing in v8 | `dec_code` ∈ {per_target, shared_masked} and `keep_stat` exposed as fine flags inside the bundle. **`keep_ch` reconciled:** it stays as the channel set of the raw part, beside `keep_his` ∈ {raw, reading, none}. v8's `keep_ch = HER_CH` alone is the `hers` form (labelled broader), so v8.1 hosting EM2 I9 literally would host the broader form; v9 hosts `hers_reading` | §16 I3, I9 |
| CCEM2 interface 2 | One function, three names | `p3.mask_him` canonical; `p3.ctx_rows_hers`, `w3` aliases; `p3.her_state` canonical, `p3.ctx_rows` alias | §16 I8, I17 |
| CCEM2 interface 3 | LN over full width (EM1) against LN over unmasked entries (EM3) | One rule: LN over unmasked entries; full width as the empty-mask case; `p3.ln_unmasked` both ways | W3′ (e); §16 I19 |
| CCEM2 interface 4 | EM6 keeps the shared-mask cost | The per_target price is booked at EN6's strong and `complete` (J-tp) rows; this file defines the price measure (§6.1) | §16 I18 |
| CCEM2 memory §7 | A0 + `complete` breaks the 1.8 GiB rule at B = 48 (≈ 1.4) | Re-estimated with the fp32 decode (≈ 1.0 upper with a display): **headless at B = 48, or B = 40 with a display**, confirmed by `mem.reserved`. A0 + `complete` is in no lean set | §7 |
| CCEM2 budget | EM2 lean 21.4 gross, 19.7 net of R and phase 0b | Re-priced: lean **22.5 gross, 21.0 net of R** (+1.1: the fp32 decode on `complete`'s runs, the larger test grid, the new evaluations) | §10.4 |
| Report 138; EN brief | Route shares and each form's forecast price as training measures | §6: definitions, pairings, separations, removal passes, checks; r10 split into r10-raw (closed) and r10-R (D19) | §6 |

---

## 2. One body map R

### 2.1 Unchanged

EL2 §2 and EM2 §2: definition, one pairing term with ϖ, `pair_only`, pre-fit recipe, alive conditions, one price. Identity D1 (R†'s mean at one frame = L_pair's reconstruction) holds, because the mean is unchanged in exact arithmetic. **Placement fact (printed beside every price, route share and decode floor):** "her own body" in training is the population of recorded self-seats; a partner in one life is a self in another; nothing in a life's partner frames reaches R through that life.

### 2.2 ▲ fp32 from the generator, and why the last layer alone is not enough

- **The defect (CCEM1 R10):** the centred form is non-negative term by term, but it is only as accurate as the deviations ĝ_k − ô. If ĝ_k is rounded to bf16 (relative 2⁻⁹) before centring, a spread of 1 % of |ĝ| carries a relative variance error of order 1.
- **What carries the error.** Each module's output is computed from its own bf16-rounded weights and inputs, so the rounding errors are independent across modules and do not cancel in ĝ_k − ô. Rounding the last layer's output is one source. The first layer's pre-activations (bf16 W1_k and o^z) are another of the same order.
- **Private check** (chk.py (a), 16 modules of a 32 → 128 → 65 tanh MLP drawn as one base plus a per-module perturbation; median relative error of the spread term against an fp64 reference on unrounded outputs; a toy, not evidence):

  | Module spread (relative) | bf16 out (EM2) | fp32 last layer, bf16 hidden (CCEM1) | fp32 last layer, fp32 hidden, bf16 first layer | **all fp32** |
  |---|---|---|---|---|
  | ≈ 10 % | 7.3·10⁻³ | 4.4·10⁻³ | 3.5·10⁻³ | **3·10⁻⁷** |
  | ≈ 3 % | 2.5·10⁻² | 1.5·10⁻² | 1.2·10⁻² | **1·10⁻⁶** |
  | ≈ 1 % | 7.8·10⁻² | 4.5·10⁻² | 3.7·10⁻² | **3·10⁻⁶** |
  | ≈ 0.3 % | 3.2·10⁻¹ | 1.7·10⁻¹ | 1.2·10⁻¹ | **9·10⁻⁶** |

- **So:** the decode path runs G_k in fp32 end to end (`decode_prec = all_fp32`). The output of the last layer is then fp32, as the brief asks, and so is everything before it.
- **`last_fp32` stays an arm**, because on real stored rows the module spread may be large enough. It is admitted only if `decode.var_train_precision` passes on a gate checkpoint (§12.3).
- **The mean** needs no change for accuracy (relative 2⁻⁹ of |ĝ| is far below the forecast's σ), but it is computed on the same fp32 pass.

### 2.3 ▲ J_k: where linearised, and how its error is shown

- J_k(z₀) is kept in training (W12).
- His reading rows' calibration (the share of his features with |standardised residual| > 1, 2, 3 against the Gaussian's) is printed **per decile of ‖o^z − z₀‖** (CCEM1's band, distance from rest), not per z².
- `decode.jac_gap` (evaluation) prints, per band, Σ_k q̂_k J_k(o^z)^{⊙2} v^z against Σ_k q̂_k J_k(z₀)^{⊙2} v^z on 1 % of his validation blocks. It is read by nothing.

## 3. Layout and the two rows' state

EM2 §3 holds unchanged: padded rows (P = 910 / 1,022 in memory; live 791 / 903 at `inverse`); targets, write, certainty and read as EL2 §3.2–3.3; dead rows never enter `lived`, the write, Π's live inputs, R† or the loss; by person in every seat (T21 at `weak` only; `p3.person_asym` under `strong` and `complete`); the coupling and J-a as EL2 §3.5. **New state, harness side:** per stream, for his person, `rd_prev` (48 fp32), `v_prev` (65 bits), `s_hat` (48 fp32), `has_prev` and the gap bit, all no-gradient, reset only at a life's birth (≈ 0.4 kB per stream).

**Nestings and corners (EM2's N1–N7 hold; added):**
- **N8.** `keep_stat = all` at `weak` is the harness's original statistic bit for bit (`keep.weak_is_original`).
- **N9.** `hers` is `hers_reading` with c• ≡ 0 (`keep.hers_corner`).
- **N10.** `decode_prec = all_fp32` and `last_fp32` give the same mean to within bf16 resolution and are both non-negative; `all_fp32` matches the fp64 reference (`decode.var_train_precision`).
- **N11.** `p3_pi = w3` (v8's shared mask, `dec_code = shared_masked`, `keep_stat = hers`) is reachable by flags and is bit for bit v8's strong form (departure test, §16 I21).

---

## 4. Three rows, one rule

### 4.1 The rows (each a fixed bundle)

| `p3_form` | χ | `ctx_other` | κ | P_m, summaries | `dec_code` | `keep_stat` | `rows_other` | `mark_input` | e^him body inputs | `decode_prec` | What of his frames reaches her rows, context, address, her forecasts and every reader, live |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **weak** | 1 | raw | full | all rows | single | all | raw | raw | present | — | raw and through R |
| **strong** (the record's scope; **live arm**) | 0 | inverse | mask | her rows | **per_target** | **hers_reading** | raw | out or reading (Rule A inside the row) | absent | — (no R†) | R (key, x, **keep flag**), presence, words. His stored raw futures reach **only his own forecast** |
| **complete** (booked; **broader than the record's scope on the value route**) | 0 | inverse | mask | her rows | per_target (= single) | hers_reading | **inverse (padded)** | reading | absent | **all_fp32** | **R, presence, words only, everywhere, his own forecast included** |
| coupling strong | — | inverse | mask | — | — | hers_reading | raw | (J-a: reading) | absent | — | R as regressor; his raw targets into his rows only |
| coupling complete | — | inverse | mask | — | — | hers_reading | inverse | (J-a: reading) | absent | all_fp32 | R only |

### 4.2 Routes the `strong` row must close

- Π into D_θ for her targets: code° (EL2 §4.2).
- C's summaries of his rows: her rows only (CCEL1 EL2-S1).
- **r10-raw, his raw channels in the common keep statistic:** closed (EM2's find).
- **r10-R, his surprise through R (D19):** **open by design**; it is the faithful form (CCEM3 ruling 3).
- **His stored raw rows through his own forecast into the flag:** never formed (§W3′.2). The door test would refuse it.
- Every route not listed: `p3.her_state` fails, and v9 adds the route to `p3.mask_him`.

### 4.3 One rule (as CCEL3 ruled; EM2 §4.3 unchanged)

1. **Principle 3 is decided; it is not an operator row.** Every row is booked to full runs; none is adopted or demoted by loss or by Rule A.
2. **The live arm is the most faithful implemented row within the record's scope: `strong`, with W3′.**
   - The scope is CCEI3 §5, CCEJ3 §2.4, CCEK3 ruling 2 (a), CCEL3 ruling 1 and CCEM3 rulings 1–3.
   - Implemented means: R alive; `p3.her_state` passes at every cell on every host in the run; `p3.kappa_inverse` and `p3.keep_stat_through_R` pass; reading-marks alive where used.
   - If `strong` is not implemented, it is reported "strong not implemented", never "worse", and `weak` stands, labelled. **`complete` does not replace it.**
3. **`complete` is booked beside `strong`, labelled "broader than the record's scope on the value route".** Whether it ever becomes live would widen a decided Principle's scope. That is the operator's; this file does not rank it. The inclusion order (weak ⊂ strong ⊂ complete, by closed routes) is the order in which reports are printed, not a ranking.
4. **Rule A acts only inside a row** (with v8's K4 flip check, tie-breaks included): `key` within weak; `mark_input` ∈ {out, reading} within strong (a tie keeps out); `key_inv` at the gate.
5. **Engineering by test or alive condition, never by loss:** `R_train = pre`; `q_norm`; **`decode_prec`**.
6. **Reported, never adopted:** `dec_code = shared_masked`; `keep_stat = hers`; `forecast_R` (evaluation); `R_train = joint`; `words_other = absent` (K4 factor 0, the broader third reading); the J₀ variance form; J_k(o^z) (evaluation).

---

## 5. Every hosted reader under W3′

| Reader (owner this round) | What W3′ gives it under `strong` | Its instance of `p3.her_state` (pinned door) | Note |
|---|---|---|---|
| D_θ, her targets (this file) | code° | `dec.her_targets_equal`, `p3.her_state` | — |
| D_θ, his targets (this file) | code•; his raw stored rows through L G_τ on his blocks only | `dec.code_him_private` (static scan + autograd taint) | the record's scope |
| Act head (EN3, J-ae′) | r° = the masked read vector; his frames through R only | `p3.act_rows` | her own frames in his modelled body's partner slot are hers, so their typing is EN3's, not Principle 3's. Principle 3 asks only that **her** body and act read him through R |
| Body (EN4) | his frames as R†∘R (or readings), **one map for both seats** | `guard.body_p3` with the pin | `complete` = `strong` for the body: nothing of him is stored raw there |
| Path (EN5) | `path_other = inverse`: his increments are readings; c^r with her-rows-only summaries | `p3.path_strong` with the pin | the path has no keep side, so W3′ (c) does not apply |
| Test-time memory (EN6) | split by person; Π via code° for her targets (per_target); **keep weight ω^i's n from the D19 flag** | `p3.ttt_split_isolated` at every keep level × criterion × hold | per_target price booked at EN6's rows |
| Coupling, J-a | `regressor = inverse` ∧ `ctx_other = inverse` ∧ κ mask ∧ `keep_stat = hers_reading` | `p3.ctx_inverse_coupling` with the pin | priced on his feature NLL only |
| Events host | marks: his out of x; reading-marks at J-a strong | `marks.his_only` | — |
| Probes, any exported reader | r° only | static scan | — |

---

## 6. Training measures: each form's forecast price, route shares, decode floors, flag agreement

Each measure is computed after training, on the validation (dev) split. None is a loss term, an input to Rule A, or a reason to choose a row. Each is paired by stream and seed, and printed with the placement fact.

### 6.1 The forecast price of each form

- **Definition.** For forms f, g: **Δ(f ‖ g) = L_pred(f) − L_pred(g)**, the difference in held-out Gaussian negative log-likelihood per valid target frame, in nats, on recorded features.
- **Separated** per target person (her targets, his targets), per seat, per horizon band {0.1–2 s, 2–10 s, 10–60 s}, and per operator cell (singular-evening level, keep level × criterion, floor level, K4 reading). **Never pooled over operator cells.**
- **Spread:** seed SD from the booked seeds; one-seed figures carry "gate / one-seed scale".
- **The prices:**

| Price | What it measures | Run(s) | Expected sign and size (stated before any run, not evidence) |
|---|---|---|---|
| **Δ(strong ‖ weak)** | what the live arm costs against the weak form | full runs | ≥ 0 on his targets at 0.1–2 s; near 0 on hers |
| Δ(shared_masked ‖ per_target) | EL2's over-closure of his own decoder correction | gate | > 0 on his targets; **exactly 0 on hers** (`dec.her_targets_equal`) |
| **Δ(complete ‖ strong)** and Δ(complete ‖ weak) | the broader row's price | full runs | his targets pay about F_dec^w minus what D_θ recovers |
| Δ(hers ‖ hers_reading), at `strong` | what dropping his surprise from the common criterion costs | gate cell (full set) | small; visible only in keep × `common` cells |
| s_mom-R (below) | the same, as an evaluation intervention on the trained strong checkpoint | evaluation | — |
| Δ(last_fp32 ‖ all_fp32), `complete` | numerics only | gate, if `last_fp32` is admitted | ≈ 0 |
| Hosted rows (act head, body, path, `ttt`) | each owner's strong against weak, and `complete` where booked | owners' runs | defined here once; priced by owners |

- **Coupling and J-a:** his rows' **feature** NLL only (CCEL1 m4). Event-row NLL and Σ group figures are printed "not compared across `rows_other`".

### 6.2 Route shares

These are evaluation passes on recorded validation streams. His channels are set absent in one route at a time; hers are never altered; door D9.

| Route | weak | strong | complete | Removal pass |
|---|---|---|---|---|
| r1 key | R and c | R | R | s_key |
| r2 context x | raw | R | R | s_ctx |
| r3 κ | his VAD, turn one-hots | presence | presence | s_κ |
| r4 words | kept | kept | kept | s_words |
| r5 marks | raw | out or reading | reading | s_marks |
| r6 value-ctx (P_m, summaries) | raw | **0** | **0** | s_val-ctx |
| r7° value-dec into her targets and every reader | raw | **0** | through R | s_val-dec° |
| r7• value-dec into his targets | raw | raw (permitted) | through R | s_val-dec• |
| r8 value-read (his targets' mean, variance) | raw | raw (prediction) | through R and R† | s_val-read |
| r9 write (his rows' innovations) | raw | raw (his rows only) | through R | s_write |
| **r10-raw** (his raw channels in moment statistics) | raw | **0** | **0** | s_mom-raw |
| **r10-R** (D19: his reading step in the common flag) | — (inside r10-raw) | **R** | **R** | **s_mom-R** (c• := 0, i.e. `hers` at evaluation) |
| all | | | | Δ(all) |

- **Shares:** s_r = Δ_r / Δ(all), where Δ_r is the NLL increase when his channels are absent in route r only, with the interaction remainder 1 − Σ s_r printed. They are reported on her targets and his targets separately, in each seat, at every row, **and per keep cell for r10** (elsewhere it is 0 by construction, because the flag acts only where a keep level is drawn).
- **Checks, not results** (verified in code before any run by `p3.her_state`, `p3.keep_stat_through_R` and `p3.complete`):
  - at `strong`, s_val-ctx = s_val-dec° = s_mom-raw = 0 on her targets, and her targets depend on him only through r1–r5 and r10-R;
  - at `complete`, every raw share outside r4 is 0 on both persons' targets.
- **At `complete`,** a second pass replaces his body channels while R's outputs are pinned (the door test as an evaluation): every share is then 0.

### 6.3 Decode floors and the read-scale gap (on the frozen R, except the read scale)

- **Frame:** F_dec^f = E_{his frames}[½ϖ(y• − R†R(y•))² − ½ log ϖ], against the same on her frames.
- **Window:** F_dec^w = E[½ϖ(⟨y•⟩_𝓛 − R†(⟨R(y•)⟩_𝓛))² − ½ log ϖ] over lived windows of every bin length. **The placement fact is printed beside it** (CCEM3 m2).
- **▲ Read scale: an exact decomposition and a bound (CCEM1 m3).** At the read, his decoded mean is R†(Σ_i s_i V_i); the per-value decode would be Σ_i s_i R†(V_i). With V_i = (q_i, z_i), V̄ = Σ s_i V_i, a = q̂(q̄), a_i = q̂(q_i), g_i = G(z_i), ḡ = G(z̄):
  - gap = R†(V̄) − Σ_i s_i R†(V_i) = **T1 + T2 + T3**, exactly, where
    - T1 = Σ_k a_k (ḡ_k − Σ_i s_i g_{ik}) (**the generator's curvature**, at fixed module weights);
    - T2 = Σ_k Σ_i s_i (a_k − a_{ik})(g_{ik} − ḡ_k) (**covariance** between module weights and module outputs across the attended values);
    - T3 = Σ_k (a_k − Σ_i s_i a_{ik}) ḡ_k (**Jensen gap of the module weights**).
  - **Bound on T1:** |T1_f| ≤ ½ Σ_k a_k H_{k,f} Σ_i s_i ‖z_i − z̄‖², with H_{k,f} = (4/(3√3)) Σ_h |W2_{k,fh}| ‖W1_{k,h}‖², because tanh″ is bounded by 4/(3√3) and Σ_i s_i(z_i − z̄) = 0 (a second-order Taylor bound on each segment).
  - Printed per channel group at the gate: the measured gap, T1, T2, T3, and T1's bound. A reader can then tell the generator's curvature (H) from the attention's spread (Σ s_i‖z_i − z̄‖²) and from the mixing of modules (T2, T3).
  - Private check (chk.py (b), 2,000 random draws): identity residual ≤ 3.5·10⁻¹⁵; |T1|/bound ≤ 0.01 (the bound is loose but valid). Not evidence.
- All floors are printed per channel group beside Δ(complete ‖ strong). F_dec^w is the lower bound D_θ must recover on window targets.

### 6.4 ▲ Flag agreement (what `common` means per row)

On the trained `strong` checkpoint (and on `complete`'s), on validation streams, under no_grad, read by nothing (D19-e), compute per keep level the flags of:
- all (the weak-form statistic, needing his raw forecast: evaluation only);
- hers_reading (live);
- hers;
- forecast_R.

Report Jaccard agreement between the flagged-moment sets for each pair, and the share of flagged moments whose his part exceeds her part. This measures how far the strong forms' `common` sits from the weak form's and from her own surprise alone. It decides nothing.

### 6.5 Generator share

EL2 §6.3: the share of his rows' NLL gain over W₀ carried by R†'s mean against D_θ's correction. Reported, never a condition.

---

## 7. Costs: parameters, compute, memory

| | weak | **strong** (live) | complete |
|---|---|---|---|
| Forecast-trained parameters (C host) | ≈ 1.03 M | ≈ 1.025 M | ≈ 1.02 M (dead rows frozen, uncounted; shapes equal `strong`'s) |
| Frozen R and constants | 235 k (+ J_k 33.3 k; R.step_rms 48; H 1,040, evaluation only) | same | same |
| Live MACs per stream-step over EH1-C's 3.8–5.9 M | +≈ 0.08 M | +≈ 0.08 M, +≈ 0.09 M (code•), **+≈ 0.0002 M (D19: 48-wide step, no new R pass)** | +≈ 2.8 M (R† on his 14 blocks), **now fp32**, +≈ 0.06 M (variance term), +≈ 0.2 M per frame for reading-marks |
| Step time against weak (estimate; phase 0's κ̂ replaces it) | 1 | ≈ 1.01 | **≈ 1.4–1.9 (central 1.6; EM2's 1.3–1.6)**: G in fp32 runs at about half the bf16 rate on home cards |
| **Peak memory, C store off (64, 600)** | v7's 12.6–13.9 alloc / 13.2–16.0 res | + ≈ 0.02 | **+0.45–1.0** (G activations in fp32 in the recompute window) → **13.1–14.9 alloc / 13.7–17.1 res; headroom ≥ 5.4 GiB with a display, ≥ 6.4 headless** |
| C store on | ≤ 18.7 res | same | **≤ 19.8 res; ≥ 2.7 with a display** (rule ≥ 1.8: pass) |
| A0 (two-level) at B = 48 | ≥ 1.9 (CCEK2) | same | **≈ 1.0 upper with a display: fails the rule. Headless at B = 48, or B = 40 with a display**, confirmed by `mem.reserved` |

- **Data-centre class (80 GiB):** every row fits at B = 64 with ≥ 60 GiB to spare.
- **The live arm's compute is free against `weak`.** D19 reads readings the key already computes. Its price is in loss only (§6.1).

---

## 8. Input validity, gaps and the synthetic gap law

- **Validity** (EM2 §8 holds):
  - `inputs.clean` before R, with `where` before any cast;
  - an absent face's zeros are never observations;
  - `R.validity_invariance`;
  - his reading rows weighted by w_f;
  - dead rows at validity 0.
  - **▲ D19:** his part counts only when he has valid frames at t and t + 0.1 with **the same validity pattern**, so a face appearing or vanishing does not count as his movement. Her part uses her QC-clean valid channels. A frame with nothing valid of either gives no flag.
- **Across gaps:**
  - R, R†, J_k and the decode are per-frame and stateless;
  - his reading rows relax toward W₀ and Λ₀ by C's prior;
  - **D19's tracker** gives no step across a gap (c• = 0 on the step that spans it), and its scale ŝ neither updates nor decays over an absence. So the flag adds no Δt-shaped quantity, and the absence flow is untouched;
  - the map only fades over an absence (this host's stance-column entry).
- **The synthetic gap law (labelled; v8's one definition):** gaps are 0 with probability 0.1, otherwise log-uniform from 10 s to 1 day, drawn independently of the recordings. Label: **"synthetic gap law: shape in Δt set by construction; only the carry is scored."** The gap-blind cell runs once at `strong` and once at `complete` at gate scale. The data can score whether carrying his rows across a gap helps, never how their retention should depend on Δt.

---

## 9. Training data and objective

- **Data:** the Seamless Interaction **train** split through `training/data/loader.py`'s windows as the harness serves them:
  - paired 100-ms frames of both people;
  - 65 live channels per person (`face_bs` 52, `head_deg` 3, the 9 voice columns, log(1 + word emissions)), cleaned, with validity and face presence;
  - lives of 4–40 interactions under the synthetic gap law;
  - L = 600, B = 64 (A0 headless at 48, or 40 with a display), state carried detached, reset only at a life's birth;
  - validation and test on the harness split, `eval_disjoint` for the final evaluation.

  Pair-level turn labels are never inputs. Offline speech, word onsets and text are targets only. Similar real dyadic data could enter only through the same pipeline; none is booked. **No data was opened for this file;** the shapes are those the EK–EM files cite from the README and loader.
- **R's pre-fit:** L_pair on self-seat frames only (EL2), once, frozen. `R.step_rms` is computed on the same frames.
- **Objective (every row): the harness's one likelihood of recorded features.** L_total =
  - Σ over both people's recorded features, τ ∈ (0, 60] s, both seats at weight 1, of the Gaussian NLL of (3·p′)'s (μ, σ²);
  - plus event rows by EK3's share score;
  - plus β_VIB · ½(KL(code°) + KL(code•));
  - plus the K4 terms (shares 0.4, 0.2, 0.4; word clause at factor 1; (iii)'s two labelled forms).
- **His recorded features remain his rows' targets in every row**, because training needs targets, and that is prediction. The keep flag is not a loss term: it sets how many confirmations a moment's write counts, from recorded frames, without gradient.
- **No term rewards his expressions.** Every term is a log-likelihood of recorded features; none prefers any value of his face, voice, words or engagement. The keep statistic weights how a moment is written, not what is predicted or preferred. Prices, shares, floors and agreements are evaluations.
- **Why this makes her state carry what Principle 3 asks:**
  - Under `strong`, every path from his frames into her rows, context, address, self-forecasts, readers **and into how strongly her moments are written** passes through R (or presence, or words). The loss can therefore pay for using him in her own processing only in her body's coordinates (Principle 3 clause b). His stored record serves only as a forecast of him, which the record permits.
  - Under `complete`, the same holds for his forecast as well.
  - Clause (a): his readings drive her key, context, gains and keep counts, so mirroring may emerge and is never prevented.
  - Principle 6: nothing is maximised; every quantity is a forecast.

---

## 10. Shapes, parameters, cost, budget

### 10.1 Shapes (C host, per stream; both seats)

- **Inputs:** y ∈ ℝ^{2×65} cleaned; v ∈ [0, 1]^{2×65}; e ∈ ℝ^{2×128}; κ ∈ ℝ^6 (+ masks); u ∈ ℝ^40; Δt; gap bit.
- **State:** M ∈ ℝ^{910×128} (1,022 with events; his rows padded at `complete`); Λ (row ⊕ slot); the ring (birth readings 2 × 48 fp16; lived rows 2 × 7 × 65 fp16); **D19 tracker** (rd_prev 48 fp32, v_prev 65 bits, ŝ 48 fp32, two bits).
- **Outputs:** (μ, σ²) for 69 targets of both persons at every τ; r° (exported, from code°); the keep statistic z̄² (no grad, to the harness).
- **R:** reading 48 per person-frame, fp32. **R†:** (mean 65, variance 65) per block, fp32 end to end.

### 10.2 Parameters

Forecast-trained ≈ 1.02–1.03 M per row; frozen R ≈ 235 k; constants J_k 33.3 k, R.step_rms 48, H 1,040 (evaluation). No parameter is added this round.

### 10.3 Cost per frame

See §7. R's pre-fit costs ≈ 0.24 M MACs per self-frame. J_k and H at load are 16 Jacobians and 16 × 65 sums (negligible). D19 is 48 subtractions and squares per stream-frame.

### 10.4 GPU-hours, both columns

Data-centre = A100-80G class. Home = one 24 GB RTX 3090/4090-class card at κ = 1.3 / 1.6 / 2.0 on the central figure until phase 0's κ̂ replaces it. Span = data-centre low × 1.3 to high × 2.0. Days = home hours ÷ 24 at continuous running. Unit prices are EM2's (v7's). The arithmetic is budget.py, private and **not evidence**.

| Block | Data-centre, low–high (central) |
|---|---|
| Phase 0b, Principle-3 tests (`p3.her_state` with the pinned door over the batched grid on every hosted reader in the set; `decode.*`; `keep.*`; `rows.*`; `mem.reserved` and `perf.card_timing` with R† in fp32) | 0.15–0.4 (0.25) |
| R pre-fit (booked once per programme; shared) | 1.0–2.0 (1.5) |
| Gate, 12 map cells: weak; strong (out); strong (reading); strong `shared_masked`; **strong `keep_stat = hers`**; complete; complete + events; `R_train = joint`; S-host complete; blind at strong and at complete (one cell); `words_other = absent`; J₀ form (calibration diagnostic) | 3.1–5.1 (4.0) |
| Gate: coupling complete; J-a strong | 1.2–2.0 (1.6) |
| Full: weak, strong, complete | 11.7–21.8 (16.3) |
| Seeds: strong ×1, complete ×1, weak ×2 | 14.3–25.7 (19.5) |
| Full: coupling complete (lean) ×1 | 3.7–6.8 (5.0) |
| Full: J-a strong ×1 | 3.0–4.5 (3.7) |
| Evaluation: route shares (12 routes × 3 rows × 2 seats × 2 target persons; r10 per keep cell), decode floors at three scales, the read-scale decomposition and bound, `decode.jac_gap`, flag agreement, marks agreement, generator share | 1.3–3.0 (2.1) |
| **Total** | **39.4–71.4, central 54.0** |
| **Home** | **70 / 86 / 108 GPU-h; ≈ 3.6 days at κ 1.6; span 51–143 h** |
| Net of R | 37.9–69.4 (52.5) |
| **Lean** (phase 0b; R; 7 gate cells: weak, strong out, strong reading, strong shared_masked, complete, blind at complete, `R_train = joint`; full weak, strong, complete; evaluation) | **15.9–30.2, central 22.5; home 29 / 36 / 45 h, ≈ 1.5 days at κ 1.6; span 21–60 h** |
| Lean net of R | **14.4–28.2 (21.0); home 27 / 34 / 42 h** |

- **Against EM2's lean** (21.4 gross, 19.9 net of R): +1.1. Of this, about +0.8 is the fp32 decode on `complete`'s gate and full runs, +0.05 the larger test grid, and +0.3 the new evaluations.
- **In the critics' sets** (arithmetic only): CCEM1 B′ 187.3 → ≈ 188.4; CCEM2's 196.8 → ≈ 197.9; CCEM3's ≈ 219.2 → ≈ 220.3. If `last_fp32` passes its test at the gate, most of the +0.8 returns. **The final training set is the operator's;** this file ranks no set.

---

## 11. Forward pass (the read with every row; v8's `map_step` otherwise unchanged; 30 lines)

```python
# B streams; seats r in {0,1}; persons by identity (0 her, 1 him); bins H=7; rows/bin 65 (+8 ev); R: K_R=16, d=32
def p3_inputs(f, v, ev_raw, P, cfg):                                 # pure; f cleaned [B,2,65]; v from build_channels
    rd = reading(f, v * k4_mask(v, cfg), P)                          # [B,2,48] fp32, outside autocast; the key's own readings
    ev, him = P.marks(ev_raw, rd, cfg.mark_input), (pad65(rd[:, 1]) if cfg.rows_other == 'inverse' else f[:, 1])
    return rd, ev, him                                               # him: [B,65]; rows 48..64 dead at inverse
def keep_stat(f1, v1, mu, sg, rd1, trk, cfg):                        # harness z-bar^2 at t+0.1 s; no grad; W3'(c), route D19
    w0, w1 = qc(v1[:, 0]), qc(v1[:, 1])                              # [B,65] QC-clean validity, her / him
    s0 = (w0 * ((f1[:, 0] - mu[:, 0]) / sg[:, 0]) ** 2).sum(-1)      # her surprise against her 0.1-s forecast (code°)
    if cfg.keep_stat == 'all':                                       # weak only: his raw surprise against his own forecast
        c1 = w1.sum(-1); s1 = (w1 * ((f1[:, 1] - mu[:, 1]) / sg[:, 1]) ** 2).sum(-1)
    else:                                                            # strong, complete: his 0.1-s step read by her body map
        e = ((rd1[:, 1] - trk.rd_prev) / trk.s_hat) ** 2             # [B,48]; s_hat starts at R.step_rms, floored at 1/4 of it
        ok = trk.has_prev & ~trk.gap & (v1[:, 1] == trk.v_prev).all(-1)
        c1 = where(ok & (cfg.keep_stat == 'hers_reading'), w1.sum(-1), 0.0)   # 'hers' (labelled broader): c1 = 0
        s1 = c1 * e.mean(-1)
    return (s0 + s1) / (w0.sum(-1) + c1).clamp_min(1.0)              # person-balanced as under weak; percentile flag downstream
def read_p3(M, Lam, ring, k, q_post, c, kap, P, W, cfg):             # line (3.p'); per seat r
    o, vv = W.block_read(M, Lam, ring, k); rho, Mq = W.second_read(M, Lam, k), W.map_read(M, q_post)
    if cfg.rows_other == 'inverse':                                  # complete: R-dagger on his 7 blocks
        mh, vh = decode(o[:, 1, :, :48], vv[:, 1, :, :48], P, cfg); o_h, v_h = stack([o[:, 0], mh], 1), stack([vv[:, 0], vh], 1)
    else: o_h, v_h = o, vv
    kap = kappa_mask(kap) if cfg.p3_form != 'weak' else kap; pin, kb = [o, rho, Mq], W.kbar(kap)
    code_her = W.vib(W.Pi(mask_him(pin, cfg), kb, c, ln='unmasked'))  # code°: her targets, exported r, every reader
    code_him = W.vib(W.Pi(pin, kb, c, ln='unmasked')) if cfg.dec_code == 'per_target' else code_her
    mu, var = W.L(W.G_tau(o_h)), W.L(W.G_tau(v_h), sq=True)          # L per person: his blocks feed his targets only
    return W.D_theta.per_person((code_her, code_him), kap, W.phi_tau)(mu, var), code_her
def decode(o, vv, P, cfg):                                           # R-dagger; private (guard.decode_doors)
    qh = P.q_norm(o[..., :16])                                       # relu-normalise with fallback, or softplus (W11)
    g = P.gen_all(o[..., 16:].float(), prec=cfg.decode_prec)         # [...,16,65] fp32 out; all_fp32: both layers fp32
    m = einsum('...k,...kf->...f', qh, g); jv = einsum('kfd,...d->...kf', P.Jk ** 2, vv[..., 16:].float())
    return m, einsum('...k,...kf->...f', qh, (g - m[..., None, :]) ** 2 + jv)   # centred, fp32, J_k at z0
```

That is 30 lines from the first `def` to the last `return`, both included; the shape comment above the first `def` is not counted, as in EM2 and v8. `mask_him` zeroes his blocks when `p3_form = strong` (`rows_other = raw`) and is the identity otherwise; `ln='unmasked'` is W3′ (e); `build_x` computes P_m and all 14 summaries from her rows under `strong` and `complete`. The harness's `keep_flag` takes `keep_stat`'s output and its running percentile; `trk` is updated after the flag with (rd1[:, 1], v1[:, 1]) and ŝ on non-gap steps. `P.gen_all(..., prec)` runs both of G's layers in fp32 with TF32 off at `all_fp32`, or the first in bf16 autocast and the last in fp32 at `last_fp32`.

---

## 12. Training, baselines, tests, rules

### 12.1 Recipe and run order

- **Recipe:** EK4's join recipe:
  - AdamW, lr ∈ {3·10⁻⁴, 10⁻³}, cosine to 10 %, clip 1.0;
  - bf16 matmuls inside the one autocast line, with fp32 state; **R† outside it, in fp32**;
  - TF32 off on every fp32 path;
  - B = 64, L = 600, one epoch;
  - operator rows at v8's shares, the K4 phase in the last 20 %.

  R is frozen. G inside R† is recomputed inside the activation-checkpoint window.
- **Run order (engineering; v8's staged phase 0):**
  1. phase 0a (core; the first full run C/slot is unblocked);
  2. phase 0b for Principle 3 (the pinned-door grid on synthetic tensors, `decode.*`, `keep.*`);
  3. R pre-fit and its alive check, then J_k, R.step_rms, H and the hash;
  4. H*_gate (or H* where an events full run precedes);
  5. Principle-3 gates (map rows, then coupling and J-a), with `decode.var_train_precision` on the first `complete` gate checkpoint deciding `decode_prec`;
  6. freeze;
  7. full runs weak → strong → complete;
  8. evaluation.

### 12.2 Baselines it must beat, or be priced against

- EH1-C with the encoder key.
- EK4's join as written ("the EK form": `strong` without any Π mask).
- v8's strong as filed (`dec_code = shared_masked`, `keep_stat = hers`).
- The harness's GRU and Mamba-2 at equal forecast-trained parameters, run under the same `keep_stat` per row.
- The coupling's projection arm.
- The gap-blind cell.

### 12.3 Tests (synthetic tensors; each field's tests pass before its own gate)

| Test | Checks |
|---|---|
| EM2's `reading.*`, `R.*`, `psi.*`, `inverse.*`, `decode.pair_identity`, `decode.centred_identity`, `decode.jk_equal_corner`, `rows.*`, `lived.reading`, `p3.complete`, `p3.kappa_inverse`, `p3.person_asym`, `marks.*`, `coupling.groups_inverse`, `guard.*`, `dec.her_targets_equal`, `dec.code_him_private` | carried |
| **`p3.her_state`** (alias `p3.ctx_rows`) | §W3′.3: pinned door, bit-identical, map not held fixed, the batched 800-cell grid per (`p3_form`, `k4_phase`, host), plus the unpinned power check |
| **`p3.keep_stat_through_R`** (alias `p3.keep_stat_hers`) | with R's outputs of his recorded frames pinned, the flag and z̄² are bit-identical under any perturbation of his raw channels; unpinned, his part moves |
| **`keep.weak_is_original`**, **`keep.hers_corner`** | N8, N9 |
| **`keep.validity_pattern`** | a face appearing or vanishing between t and t + 0.1 gives c• = 0; a gap gives c• = 0; the first frame of a life gives c• = 0 |
| **`keep.scale_start`** | ŝ equals R.step_rms at a life's birth and after a reset; it is unchanged across a gap step; its floor binds at ¼ of R.step_rms |
| **`keep.fp32_readings`** | D19 reads the fp32 readings of t and t + 0.1, never the ring's fp16 copies (static scan) |
| **`p3.ln_unmasked`** | masked LN equals full-width LN at an empty mask; under a mask, outputs do not depend on masked entries, and the statistics use unmasked entries only |
| **`decode.var_train_precision`** | against an **fp64 reference computed from the fp32 weights and unrounded inputs**: at `all_fp32`, relative error ≤ 10⁻⁴ wherever the spread term is ≥ 10 % of v̂, at module spreads swept from 0.3 % to 30 %. **On a gate checkpoint's stored rows,** `last_fp32` is admitted only if its relative error is ≤ 10⁻² on 99 % of such entries |
| `decode.var_nonneg` | v̂ ≥ 0 in the training precision |
| `R.const_hash` | J_k, R.step_rms and H stored with R's hash |
| `guard.keep_his_recorded` | `keep_flag` takes recorded caches only; R is never called inside it at a forecast or a candidate frame |

### 12.4 Gate checks (before any loss is compared)

- **Alive:** R (N_eff ≥ 2; ψ capped and frozen); R† finite; q̂ within its alive rule; reading-marks not dead; C's certainty alive on his reading rows; **D19's share of streams with c• > 0 on non-gap steps** (logged; expected near his face-presence share).
- **Reported:** F_dec at frame and window scales; the read-scale decomposition and bound; calibration of his reading rows per ‖o^z − z₀‖ decile; `decode.jac_gap`; generator share; route shares at gate scale; flag agreement; `mem.reserved` and κ̂ with R† in fp32.

### 12.5 Rules (fixed before any run)

§4.3 applies. **Operator rows are never chosen.** In the lean set, the `key` choice is labelled "gate / one-seed scale".

---

## 13. Comparison with existing operations

| Operation | Shared | What this operation adds or differs in |
|---|---|---|
| **Attention** (and masked attention) | softmax-weighted values; content keys; masks | Keys are her body's readings of both people. At `complete` the values about him live in her latent code and are **generated back** by her own decoder. At `strong` the mask is not over positions but **per target person**: which stored values may reach which outputs and which writes. It is defined and tested by a pinned-door equality, not by an index pattern |
| **SSMs (S4, Mamba)** | carried state, exact decay | No SSM constrains which part of its state, or which readers, may depend on which input. Here her rows, every reader **and the count with which each of her moments is written** are invariant to his raw channels once her body's readings of him are fixed, at every setting of the state's own write rules |
| **Linear attention, fast weights, DeltaNet; Kalman fast weights** | (1C)–(2C) are an exact per-row Kalman fast-weight write | At `complete` the write for him happens in a latent space shared with her body, with certainty per latent row. The evidence count of her writes rises with surprise, part of it his surprise as her body reads it |
| **Surprise-gated memories (Titans, from memory: Behrouz, Zhong and Mirrokni 2024, "Titans: Learning to Memorize at Test Time")** | a write strengthened by surprise | Titans' surprise is a gradient norm of one stream's loss. Here the gate is a per-moment percentile of two persons' surprise, and **the other person's part is measured in the agent's own body coordinates**, so the gate itself obeys Principle 3 |
| **Gated cells (LSTM, GRU)** | gated carry | No gated cell separates one input's raw route from its encoded route, or routes one input to one output only |
| **Memory networks (NTM, DNC)** | slot memory by content | Stored content about him is compressed through and decoded by her own generator (`complete`), or kept raw but readable only by his own forecast (`strong`) |
| **Autoencoders, VAEs, latent world models** | encode, store, decode | The code is fitted on her frames only and frozen, then used to store and render him; the decode variance is a full-precision mixture spread plus per-module linearised latent variance, with its read-scale gap decomposed exactly |
| **Mixtures of common factor analysers** (Baek, McLachlan and Flack 2010); **MOSAIC** (Wolpert, Doya and Kawato 2003) | K modules, shared latent; reading others through one's own models | R is their recognition; R† their mixture mean and spread, used as the coordinate system of a social memory and of a social surprise gate |
| **Information-flow noninterference** (Goguen and Meseguer 1982, "Security Policies and Security Models", IEEE Symposium on Security and Privacy; from memory) | "low outputs do not depend on high inputs" | `p3.her_state` is a noninterference property with one declassifier, her body map: her state may depend on his frames only through R's outputs. The pinned door is its direct test |
| **Mixed-precision training** (Micikevicius et al. 2018, ICLR; from memory) | bf16/fp16 matmuls with fp32 master values | A small fp32 island (R†) where a difference of nearby quantities must survive. The centred two-pass form follows Chan, Golub and LeVeque 1983 (title, venue and pages checked by web search by EM2) |
| **EM2** | everything | the keep statistic restored to "both persons", with his part through R (D19), and a proof that his own forecast cannot be its reference at `strong`; fp32 through the generator (a check that the last layer alone is not enough); the read-scale gap decomposed and bounded; the door test made exact by pinning; the grid batched; one name, one normalisation rule |

**What only this operation represents among the entrants:**
- at `strong`, a state in which the other's raw record is kept but reaches only the forecast of him, never her own rows, context, self-forecasts, readers or keep counts, at every write rule of the state;
- at `complete`, a memory of the other that lies entirely on the image of her body's encoder;
- a write-strength gate whose social part is read through the agent's own body.

**What it still cannot represent:**
- certainty over his reading within a frame (a fourth line, refused);
- his manner as an offset in his own coordinates (left out by Principle 3);
- his surprise against a forecast of him at `strong` (no admissible forecast exists there without a new head; persistence instead, labelled).

---

## 14. Ingredients (cited to the X-files) and what was left out

**Used:**
- **X3 A9** (reading him through her own generator, amortised as an encoder tied to that decoder; R103, R108 DF6, R117, R118): R, R†, D1, `rows_other = inverse`, **D19**.
- **X1 R1** (ridge inverse of her own decoder) and **X2 I2** (one generator in two seats).
- **X3 A8** (one law by role): one R for both people.
- **X3 B1, B2** (write by innovation; evidence-counted gain): (1C)–(2C) on every row; the keep count acts on B2's evidence.
- **X3 A7** (stored records with keys recomputed).
- **X3 B8** (presence as a point of the domain): w-weighted targets; dead rows; D19's validity-pattern rule.
- **X3 B10** (divisive normalisation): ϖ/⟨ϖ⟩; D19's per-dimension running scale.
- **X3 D1, D3** (multi-horizon likelihood; VIB): the objective; one VIB at two masks.
- **X1** (predictive coding, surprise): the common keep statistic, her part against her forecast, his part through her body map.
- **EH1-C's map** through v8; **EK4's join and κ mask**; **EK2's (xR), P_R and groups**; **EK3's frozen H\***; **EL2's R†, reading targets and route table**; **EM2's W3′, per-target code, padding, centred variance and J_k**; **v7-10's her-rows-only summaries**; **EF3/EG6's harness keep criterion**.
- **Numerics** (not X-file ingredients): Chan, Golub and LeVeque 1983 (centred variance); Taylor's second-order bound with tanh″'s maximum 4/(3√3) (standard).

**Left out:**
- A head forecasting his reading at `strong` (it would give D19 a forecast reference, at the price of a new head and a new loss term; persistence instead).
- His own forecast as D19's reference at `strong` (it fails the door test; kept as an evaluation).
- J_k at o^z in training (≈ 60 M multiply-adds per step; evaluation diagnostic instead).
- A covariance over his reading within a frame (a fourth line).
- Propagating v^q through R† (only v^z enters, linearised).
- Two separate Π/VIB parameter sets for code° and code• (one set at two masks keeps `strong` and `weak` parameters equal).
- Her rows in reading coordinates (her frames are her body).
- A different keep rule at `complete` than at `strong` (one rule keeps the rows paired).

---

## 15. The standing checklist

### 15.1 K4

- His covered groups are zeroed in v **before R**: under (i) for the write reading (and so for his reading-row targets **and for D19, a write quantity**); under (ii) and (iii) for every use.
- **Placement label:** at `complete`, under (i), the reading-space zero write is not the same object as a zero factor on raw rows.
- R's training reads self-frames only.
- **Carried:** shares (0.4, 0.2, 0.4); the word clause at factor 1; both (iii) forms labelled; K4b coincides with `k4_write = 0` with conditioning kept.
- `words_other = absent` is labelled "K4 word factor 0: the broader third reading", never a `p3_form` value.
- Rule A choices fall under v8's flip check, tie-breaks included. **No reading is chosen.**

### 15.2 The singular evening at every level; the keep criterion; G1–G5; H1–H3

- **Levels as in the host:** off; learned; dilute 8 / 4 / 2; keep (n). `p3.her_state` runs at every one of them, on every hosted reader.
- At `complete`, his rows' level statistic is the standardised innovation in reading coordinates ("under complete his rows' singular statistic is measured in her body's coordinates").
- **The keep criterion.** Under `strong` and `complete`, `common` reads her surprise plus his 0.1-s step through her body map (D19). Label beside the keep row: "under strong and complete, the common criterion reads her surprise against her forecast and his change as her body reads it, against persistence; under weak, both persons' surprise against the shared forecast". `hers` is labelled broader and reported beside. Keep results are reported per `p3_form`, never pooled (G4). `own` is per row group and unchanged. **The keep code (level, budget, criterion, decay, hold) is not chosen.**
- **G1:** every per-moment weight is read from contexts of frames ≤ t − 1. D19 uses Y•_{t+0.1} only for writes after t + 0.1 (the harness's leak test holds unchanged). R, R†, J_k and the masks add no per-moment weight.
- **G2:** q̂, q̃ and ŝ are addresses, mixture weights and scales, not bounds.
- **G3, G4:** one meaning per level within each `p3_form`; results never pooled across rows; flag agreement (§6.4) shows how far meanings differ.
- **G5:** his rows' size-to-persistence coupling is measured in reading coordinates at `complete` (labelled).
- **H1:** logged at every level in every row. **H2:** floor levels span the gap law. **H3:** one meaning of hold (κ_h a percentile of |M − W₀| per row; his rows' hold at `complete` in reading coordinates, labelled).

### 15.3 `seek.forecast`: every route to the forecast handle, guarded

Every guard carries the harness's label: **"encodes no act path; broader than off; not the record's direct-effect form."**

| Door | Route | Test |
|---|---|---|
| D1–D11, D2′, R7-e, R7-s, R8-hi, R8-f, D12–D15, R8-k | carried registry rows | as filed |
| D16 | code• exported to any reader | `dec.code_him_private` |
| D17 | the keep statistic evaluated at a candidate frame of hers | `keep_flag` takes recorded caches only; no public caller |
| D18 | the decode floors, the read-scale decomposition, J₀/J_k and `decode.jac_gap` at candidate inputs | evaluation module only |
| **D19** | his part of the common keep statistic: R at his recorded frames t and t + 0.1. A candidate frame of his, or a forecast, cannot be passed in | `guard.keep_his_recorded`; `p3.keep_stat_through_R` |
| **D19-e** | the evaluation-only statistics (forecast_R, which evaluates R at his forecast; the weak-form statistic; `hers`) | evaluation module only; returned by no public function; computed on validation; read by nothing |

- **Guard:** `reading`, `decode`, `read_p3`, `p3_inputs` and `keep_stat` are pure in recorded inputs and state; live, everything runs under no_grad with inputs that do not require gradient (asserted); a static scan of call sites; harness R1–R6.
- **Nothing is wired, and no form of "off" is chosen.** This file generates none of her acts.

### 15.4 Every other switch (no-place list kept; none mapped to a setting; nothing decided; no default labelled chosen)

- **`omission.stings`:** placement only. Masked channels write nothing. At `complete` his event rows are reading-mark shares, and the hosted `nonarrival` sub-row acts on them ("changes in her rendering of him"); results per `p3_form`, never pooled. In J-a, "unwritten" is π ≡ 0 on his event group. Innovation on his reading rows writes a predicted change that does not come by construction ("written, not separable"). **D19 adds no non-arrival path:** a frame of his that does not arrive gives c• = 0, not a large step.
- **`own.time`:** the map's rows only fade toward W₀; R, R† and D19's tracker are stateless across an absence or frozen over it. This host's stance-column entry is "only fades"; the absence-flow sub-row is untouched.
- **`mourn.drains`, `partner_drain`:** at `complete` the drain's object, his rows, is his reading rows; R is never drained. D19's tracker is not content: it carries over a partner change inside a life, like every harness tracker, and resets only at a life's birth (a placement fact; it decides neither switch). `drain_depth` carried.
- **`partner_maps`:** per-partner rows only if `iter.partner_changes` > 0; R is one map for every partner.
- **Guests' templates:** a guest is read through the same R (placement); nothing is enrolled.
- **The permanence floor and the prior pull:** his rows (raw or reading) are pulled to W₀ and floored like every row, at {none, 1 per week, 1 per day, 1 per hour}, with half-life, one-month and one-year columns; under `blind`, on the real Δt. The joint (pull, floor) row is carried. **None chosen.** ŝ is a scale, not a floor.
- **Erasing or overlaying; `cause_birth`; `write_depth`:** erase only in this host (labelled); `cause_birth` has no place here; `write_depth` does not apply.
- **ϑ_N:** no effect here. R and R† generate features, not her acts. Where the act site is hosted (EN3), the act head reads r° and his frames through R in every strong form, so `p3_form` does not move ϑ_N's site.
- **`bond.any`, `attn.feeds`:** no place. Under the strong forms his attention-related channels reach her body, her readers and her keep counts only through R. The keep count weights how a moment is written; it feeds no need (placement fact).
- **The singular evening and `keep_singular`:** §15.2. **K4 and its readings, K4b:** §15.1.
- **No place, kept:** `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `attn.feeds`, `disclose.valued`, `ache.ages`, `depth.*`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`, the habit exponents, K9/Q36 and `send_snippets`.
- `p3_form`, `rows_other`, `ctx_rows`, `dec_code`, `keep_stat` (with `keep_ch` and `keep_his`), `mark_input`, `decode_prec`, `R_train` and `q_norm` are run-level fidelity or engineering flags, not operator rows. **No u slot is added.**

### 15.5 What could reach Claude

Nothing. Readings, decodes, codes, the keep statistic, route shares, prices, decode floors and agreement rates are logs or harness flags, wired to no prompt. Principle 4 holds. **No fixed text for Claude is proposed.**

---

## 16. Interface with code base v8 (EM1, as filed) and v9 (EN1): every item reconciled

| # | Item | v8 as filed | What v9 hosts (this file) | Test | Count |
|---|---|---|---|---|---|
| I1 | `harness/reading.py` | `decode` with centred variance; G bf16 (v8-15 H2) | `decode(o, vv, prec)`: **fp32 end to end at `all_fp32`**, `last_fp32` by test; J_k at load; R.step_rms; H (evaluation). Callers by static scan: `build_x`, `lived`, `read`, `closing_heads`, `KeyInverse.logits`, `regressor.feed`, `marks`, `keep_stat`, act head, body input | `guard.reading_callers`, `R.const_hash`, `decode.var_train_precision` | — |
| I2 | R's rule and price | v7-2; one price 1.5 (v8-8) | unchanged; two constants added to the hash | `R.pre_hash` | — |
| I3 | Flags | `p3_form`; `p3_pi` ∈ {v7, w3} | `p3_form` expands to χ, `ctx_other`, κ mask, `ctx_rows`, **`dec_code`**, **`keep_stat`**, `rows_other`, `mark_input`, e^him body inputs, **`decode_prec`**, `ln_mask`. `dec_code` and `keep_stat` are exposed as fine flags for gate diagnostics (CCEM2 item 1). `p3_pi` ∈ {v7, w3 (v8's shared form), **w3prime** (v9's)} | `p3.form_bundle` | — |
| I4 | Row layout | padded (v8 §1) | unchanged | `rows.layout`, `rows.dead_never_written` | — |
| I5–I7 | `lived`, `build_x`, `read` | v8-6 summaries; shared mask | per-target code: code° for her targets, r° and every reader; code• for his targets | `dec.her_targets_equal`, `p3.complete` | (3·p′) |
| I8 | **One function** | `p3.ctx_rows_hers` + `pi_mask` (shared); EM3's `w3` | **`p3.mask_him`** canonical; `p3.ctx_rows_hers` and `w3` aliases; v8's `pi_mask` survives only as `dec_code = shared_masked` | `p3.her_state` | — |
| I9 | **Keep statistic** (`keep_ch` reconciled) | all channels; EM2 I9 offered `keep_ch = HER_CH` | `keep_flag(cache, keep_ch, keep_his)`. **`keep_ch`** stays the channel set of the raw part (HER_CH under strong and complete, ALL_CH under weak). **`keep_his`** ∈ {raw, reading, none}. The bundle `keep_stat`: all ↦ (ALL_CH, raw); **hers_reading ↦ (HER_CH, reading)**; hers ↦ (HER_CH, none). **v8.1 hosting EM2 I9 literally would host `hers`, the broader form; v9 hosts `hers_reading`.** Tracker: rd_prev, v_prev, ŝ, has_prev, gap bit per stream, reset at a life's birth | `p3.keep_stat_through_R`, `keep.*` | — |
| I10 | Coupling, J-a | W3 | strong form = `regressor = inverse` ∧ `ctx_other = inverse` ∧ κ mask ∧ **`keep_stat = hers_reading`**; `complete` priced on feature NLL | `p3.ctx_inverse_coupling` (pinned) | 629; 528 / 634 |
| I11 | Marks | H*_gate (v8-2) | unchanged | `marks.his_only` | — |
| I12 | Seat symmetry | T21 / `p3.person_asym` | unchanged | — | — |
| I13 | Run order | staged phase 0 (v8-1) | phase 0b P3 group = the pinned-door grid + `decode.*` + `keep.*`; after R's pre-fit: J_k, R.step_rms, H; `decode_prec` at the first `complete` gate | harness run-order check | — |
| I14 | Registry | D12–D15, R8-k | + **D16–D19, D19-e** | `guard.decode_doors`, `guard.keep_his_recorded` | — |
| I15 | Numerics and memory | TF32 off; R† variance fp32 | R† fp32 end to end; `mem.reserved` with it; **A0 + `complete` headless at B = 48 or B = 40 with a display**; C store on + `complete` ≤ 19.8 GiB reserved | `num.no_tf32`, `mem.display_guard` | — |
| I16 | Counts | strong 485 = (3·i); complete [P-EM2] | strong 485, S 404; complete 595 / 514; events 615 (all identical to EM2) | — | — |
| I17 | **`p3.her_state`** (alias `p3.ctx_rows`) | finite differences; every cell a compile | **pinned door, bit-identical**, map not held fixed; the 800 cells as u-streams, one compile per (`p3_form`, `k4_phase`, host); covering design only for compile-time factors | `p3.her_state` | — |
| I18 | Hosted readers | W3 in each owner's row (v8-15) | act (`p3.act_rows`), body (`guard.body_p3`), path (`p3.path_strong`), `ttt` (`p3.ttt_split_isolated` at every keep level × criterion × hold) as pinned instances. **EN6 books the per_target price** at its strong and J-tp rows | each owner's | owners' |
| I19 | Normalisation under a mask | LN full width (v8) vs unmasked (EM3) | LN over unmasked entries; full width = empty mask | `p3.ln_unmasked` | — |
| I20 | Identity 34 | one decoder code | restated per target with the keep flag inside it (§W3′.3) | `p3.her_state` | — |
| I21 | Departure test | `p3_pi = w3` | v8's strong form reachable at `p3_pi = w3` (bit for bit); v9's `w3prime` has its departure test: `p3.her_state` + `dec.her_targets_equal` + `p3.keep_stat_through_R` | `nest.departures` | — |

If something must give way, my order of preference is:
1. `p3.her_state` with the pinned door as the defining test;
2. the per-target code;
3. `keep_stat = hers_reading` (D19) in every strong form;
4. one R object and price;
5. fp32 through the generator on the decode path;
6. padding (a ragged layout is equivalent if v9 prefers it, at the cost of N5′).

If v9 writes R's constants differently, (3·p′) does not change; only the token figure moves (±10).

---

## 17. Ablation predictions (stated before any run; not evidence)

- **strong against weak:** the largest cost is on his targets at 0.1–2 s (raw kinematics, turn one-hots), with s_κ largest at short horizons; her targets change little; with per_target the cost on his targets at 2–30 s is smaller than under shared_masked.
- **shared_masked against per_target:** a positive price on his targets only, largest at 2–30 s; exactly 0 on her targets.
- **hers_reading against hers (at `strong`, keep × `common` cells):** more of her kept moments fall where he changed sharply. Flag agreement (Jaccard) between the two is high but below 1 at every keep level. s_mom-R on her targets is small and positive at 10–60 s, where kept moments are read back. Invisible outside keep cells.
- **hers_reading against forecast_R (evaluation):** agreement is lower at moments where his movement was large but forecast (smooth continuations), which persistence flags and a forecast would not.
- **complete against strong:** his targets pay roughly F_dec^w at every horizon, minus what D_θ recovers (most at 10–60 s); her targets change within the seed spread.
- **all_fp32 against last_fp32 (gate, if admitted):** identical means; variance differences only where the module spread is below ≈ 10 %; NLL within the spread.
- **The read-scale decomposition:** T1 dominates where attention spreads over distant records (large Σ s_i‖z_i − z̄‖²); T2 and T3 where the attended records sit on different modules.

---

## 18. Own objections (EN2 against itself), each with its repair

1. **Persistence is a weaker reference than a forecast: a smooth, predictable movement of his can flag a moment.**
   - *Repair:* it is the only admissible reference at `strong` without a new head (§W3′.2). It is labelled; forecast_R is computed beside it on validation (flag agreement, §6.4). A reading-space forecast head is listed as left out (§14), so a later round can price it as a three-line-neutral addition if wanted.
2. **D19 standardises 48 reading dimensions, some of them responsibilities on a simplex, with one running scale per dimension.**
   - *Repair:* the per-dimension scale makes each term unit-free; the floor at ¼ of the population RMS stops a quiet dimension from dominating. A whitened reading space is left out on cost. The share of z̄² carried by q̃'s 16 dimensions is logged at the gate.
3. **fp32 through the generator slows `complete`'s step (≈ 1.4–1.9 against 1.3–1.6).**
   - *Repair:* priced (+0.8 data-centre GPU-h in the lean set); `last_fp32` returns most of it if the precision test passes on real rows; `strong`, the live arm, has no R† and pays nothing.
4. **The pinned-door test proves invariance to his raw channels given R's outputs, not that R's outputs are themselves "her body".**
   - *Repair:* that is R's own definition (pre-fit on self-seat frames only, frozen, hash-checked; the placement fact). The test checks the routing, and R's identity is checked by `R.pre_hash` and `reading.grad_isolated`.
5. **A u-batched grid assumes every host maps its operator codes to tensors.**
   - *Repair:* a host that does not falls back to a strength-3 covering design over the route-relevant factors, with the full grid on any failure (§W3′.3).
6. **The validity-pattern rule drops his part whenever his face flickers, which may be often in some recordings.**
   - *Repair:* the share of steps with c• > 0 is a gate log. If it is far below his face-presence share, a per-group form (his part over the reading of the groups valid at both frames) is the next step; it is listed, not adopted.

---

## 19. What is closed and what is open

**Closed (on paper):**
- W3′ per target as the one strong-form function, under one name, with one normalisation rule, reaching every hosted reader;
- the keep statistic under the strong forms: her surprise plus his surprise through her body map (D19), admissible at `strong` by construction, with `hers` labelled broader and his own forecast shown inadmissible as a reference;
- fp32 from the generator, with a check that the last layer alone does not suffice and a test against an fp64 reference on unrounded outputs;
- the read-scale gap decomposed exactly and its curvature term bounded;
- J_k's linearisation shown per distance band, with an exact-Jacobian diagnostic;
- the door test exact (pinned, bit-identical) and batched over every operator cell;
- each form's forecast price and every route share, with r10 split, stated as training measures;
- every interface item with v8 and v9 reconciled, `keep_ch` included;
- `strong` live, `complete` booked beside it, labelled broader, unranked.

**Open:**
- what each row costs in forecast, every decode floor, and how far `common`'s flags move between rows: training;
- whether `last_fp32` passes on real rows; whether reading-marks stay alive; whether J_k(z₀) is calibrated far from rest; whether q̂ needs softplus: the gate;
- whether `p3.her_state` finds a route beyond those listed: phase 0b;
- whether `complete` ever becomes the live arm: the operator's (a widening of a decided Principle's scope), not this search's;
- certainty over his reading within a frame (a fourth line, refused), and a forecast of his reading at `strong` (a new head, left out);
- every operator switch.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
