# EQ5: influence, frozen (her influence out of the leverage and the ridge)

Designer EQ5, round EQ, 2026-12-22. Slot: row EQ5 of op-round-EQ/00-brief.md, deepening EP5 (op-round-EP/EP5-influence-final.md). **Field: causal inference under feedback**, as EO6 and EP5. The row asks for:
- her influence removed from the leverage her code reads and from the ridge (CCEP1's serious objection EP5-S1), by choosing among CCEP1's three repairs with an argument or by writing one that passes the perturbation test, **with the test stated**;
- O6-18 by checkpoint lineage;
- the solve tick's fidelity check at init and at the first gate;
- the tick's saving priced at about 8×, not 10×;
- the S₀ birth label;
- J-ci′ written with the her-source-free forecast and priced beside;
- the file fitted to CCEP2's protocol objections E1–E6, with the interface it needs from v10.2 (written in parallel by EQ1);
- and nothing that decides `seek.forecast` or L27.

**Read for this file, in the brief's order:** op-round-EQ/00-brief.md (Rules for a design; the Designs table; Critique); problem-core-operation.md (both operator decisions, the 2026-12-21 one in full); brief.md at the repository root (Goal, Long-term goal, Principles 1–10; there is no research/mechanism/brief.md); report.md's summary, the open list with its context notes (`seek.forecast` and L27 from round CE to EP, the prior pull and the floor, `mourn.drains`, `own.time`, `ache.ages`, Principle 3) and Report 141; CCEP1, CCEP2 and CCEP3 in full where they touch EP5, EP1 and the joins; EP5 in full; EP1 (v10.1's `Family` protocol, slot contract, κ types, B.1, B.7, B.10); CCEO1's J-ci lines (for J-ci′); EP4's price table (for J-ci′'s price). Data shapes are EP5's restatement of training/data/README.md and loader.py; **no data was opened.**

**Private files** in /tmp/claude-0/EQ5/ (none of this is evidence):
- len.py: CCEH1's script as CCEP1 copied it; eq_final.md, the display lines of this file; jci.md, J-ci and J-ci′;
- chk_flat.py: the perturbation test on random Gaussian keys (not Seamless), for EP5 as filed, CCEP1's option (a), and this file's solve;
- price.py: the arithmetic of §11.

Nothing was trained or simulated on data, and no data was opened.

**What her state carries (unchanged from EP5).** A learned, carried, uncertainty-weighted estimate of how each person's unpredicted acts move the other, at the seven bins of the next minute. Live, for her acts, the key is her act head's random draw (a true instrument); everywhere else it is a learned innovation, a labelled proxy. **No act is chosen by it. After this file, nothing her code reads changes when the part of his lived data that her keys explain changes, and the test that checks this is stated in §2.2.**

## Count and length, first

**Counting convention.** CCEN1's R-N1 as EP1 states it once and CCEP1 applies it: functions of input or state are displayed in the line that uses them; parameter-only functions, operator-row events and fixed schedule facts sit in the where-list; ring buffers, running normalisers, no-gradient ratios and stated MLPs are primitives; R is counted once per setting; evaluations read by nothing are not lines. CCEO1's R-O6 (a 1-s tick is a schedule fact) and R-N3 (a birth reset selected by the iterator's boundary bit is a schedule fact) are used as ruled. **Every figure is on both of CCEO1's R-O2 footings** (R written out, and R as a symbol; writing R costs 79 tokens). Counts are CCEH1's script, run once over this file's display blocks, labels included.

| Setting | Lines | Tokens (1) + (2) + (3), R written | R symbolic | EP5 parent (R written / symbolic) | Longer or shorter |
|---|---|---|---|---|---|
| **main** (`family = iv`) | **3** | 243 + 91 + 284 = **618** | **539** | 567 / 488 | **longer by 51 tokens (+9.0 % / +10.5 %)** |
| **J-iv-a** (EN3's act head on the influence state) | **3** | 266 + 91 + 435 = **792** | **713** | 740 / 661 | longer by 52 (+7.0 % / +7.9 %) |
| main, with the three new terms written with their (b, s, t) subscripts as EP5 writes its older terms | 3 | 243 + 91 + 333 = 667 | 588 | 567 / 488 | longer by 100 (+17.6 % / +20.5 %) |
| **J-ci′** (CCEO1's J-ci with the her-source-free forecast; §7) | **3** | 208 + 148 + 122 = **478** | **399** | J-ci 435 / 356 | longer by 43 (+9.9 % / +12.1 %) |

**In short: three equations, 618 tokens (539 with R as a symbol). EQ5 is 9.0 % longer than EP5** (10.5 % on the symbolic footing). The growth is one repair, displayed because it is a function of the state:
- line (1): the forecast that forms the key is read from Γ♭ instead of Γ (+1 token);
- line (3): Γ♭, P♭ and S♭, the her-span-free solve that her code reads, and the per-target superscripts on ι and P (+50 tokens).

The three new definitions are written without their (b, s, t) subscripts. They are per (b, s, t) like every other moment term; writing the subscripts adds 49 tokens (third row). Every other repair is a where-list item, a schedule fact, a label, a test, a guard or a log. No line is added. Line (2) is EP5's to the token.

## The three equations (main, `family = iv`)

$$
\textbf{(1·iv) innovation and key}\qquad k_t=\big[\,1;\ u_t;\ \mathrm{Conv}_u(u_{t-31:t-1})\,\big],\quad u^p_t=\operatorname{clip}_{\ell}\Big(W^p_u\,\mathrm{sg}\big((r^p_t-\hat r^p_t)\oslash s^p_{t-1}\big)\Big),\quad \hat r_t=\textstyle\sum_s\beta_{s,t-1}\Gamma^{\flat}_{1,s,t-1}\big(\bar\chi\odot k_{t-1}\big),\quad \beta_t=\operatorname{sparsemax}\big(W_\beta\,\mathrm{mLN}[k_{t-1};\,c_{t-1}]\big),\quad r^p_t=\big(\log\tilde q,\ z\big)=R(f^p_t,m^p_t),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

$$
\textbf{(2·iv) influence moments}\qquad S_{b,s,t}=\bar S_{0,b,s}+e^{-\Delta t_t\lambda_b}\odot\big(S_{b,s,t-1}-\bar S_{0,b,s}\big)+\omega_{b,t}\,\beta_{s,t-\tau_b}\,\big[\,\bar y_{b,t};\ k_{t-\tau_b}\,\big]\,k_{t-\tau_b}^{\top}
$$

$$
\textbf{(3·iv) read}\qquad \big(\mu_t(\tau_b),\,\sigma^2_t(\tau_b)\big)=\Big(R^{\dagger}\big(\textstyle\sum_s\beta_{s,t}\Gamma_{b,s,t}\,k_t\big),\ 0\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\chi_p\odot\iota^p_t;\ \nu^p_t;\ k_t;\ c_t\,]\big),\ \kappa_t,\ \varphi(\tau_b)\Big),\quad \Gamma_{b,s,t}=S^{yk}_{b,s,t}P_{b,s,t},\quad P_{b,s,t}=\big(S^{kk}_{b,s,t}+\rho_b\,n_{b,s,t}I\big)^{-1},\quad \Gamma^{\flat}=S^{\flat,yk}P^{\flat},\quad P^{\flat}=\big(S^{\flat,kk}+\rho_b\,n\,I^{\flat}\big)^{-1},\quad S^{\flat}=S-\zeta\,S^{[\circ]}_{0},\quad \iota^p_t=\big[\log\big(\epsilon+\|\Gamma^{(p)\,q\leftarrow p',j}_{b,s,t}\|\big)\big],\quad \nu^p_t=\big[(\chi'_p\odot k_t)^{\top}P^{(p)}_{b,s,t}(\chi'_p\odot k_t)\big],\quad R^{\dagger}(\hat y)=\Big[\textstyle\sum_k\operatorname{softmax}_k(\hat y^{q,p})\,G_k(\hat y^{z,p})\Big]_{p\in\{\circ,\bullet\}}
$$

**J-iv-a (EN3's act head on the influence state; three lines).** Line (2·iv) is unchanged. Lines (1) and (3) become:

$$
\textbf{(1·iv-a) draw, innovation and key}\qquad k_t=\big[\,1;\ u_t;\ \mathrm{Conv}_u(u_{t-31:t-1})\,\big],\quad u^{\circ}_t=\operatorname{clip}_{\ell}\big(W_\epsilon\,\epsilon_t\big),\quad u^{\bullet}_t=\operatorname{clip}_{\ell}\Big(W^{\bullet}_u\,\mathrm{sg}\big((r^{\bullet}_t-\hat r^{\bullet}_t)\oslash s^{\bullet}_{t-1}\big)\Big),\quad \hat r_t=\textstyle\sum_s\beta_{s,t-1}\Gamma^{\flat}_{1,s,t-1}\big(\bar\chi\odot k_{t-1}\big),\quad \beta_t=\operatorname{sparsemax}\big(W_\beta\,\mathrm{mLN}[k_{t-1};\,c_{t-1}]\big),\quad r^p_t=\big(\log\tilde q,\ z\big)=R(f^p_t,m^p_t),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

$$
\textbf{(3·iv-a) read and act}\qquad \big(\mu_t(\tau_b),\,\sigma^2_t(\tau_b)\big)=\Big(R^{\dagger}\big(\textstyle\sum_s\beta_{s,t}\Gamma_{b,s,t}\,k_t\big),\ 0\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\chi_p\odot\iota^p_t;\ \nu^p_t;\ k_t;\ c_t\,]\big),\ \kappa_t,\ \varphi(\tau_b)\Big),\quad \Gamma_{b,s,t}=S^{yk}_{b,s,t}P_{b,s,t},\quad P_{b,s,t}=\big(S^{kk}_{b,s,t}+\rho_b\,n_{b,s,t}I\big)^{-1},\quad \Gamma^{\flat}=S^{\flat,yk}P^{\flat},\quad P^{\flat}=\big(S^{\flat,kk}+\rho_b\,n\,I^{\flat}\big)^{-1},\quad S^{\flat}=S-\zeta\,S^{[\circ]}_{0},\quad \iota^p_t=\big[\log\big(\epsilon+\|\Gamma^{(p)\,q\leftarrow p',j}_{b,s,t}\|\big)\big],\quad \nu^p_t=\big[(\chi'_p\odot k_t)^{\top}P^{(p)}_{b,s,t}(\chi'_p\odot k_t)\big],\quad R^{\dagger}(\hat y)=\Big[\textstyle\sum_k\operatorname{softmax}_k(\hat y^{q,p})\,G_k(\hat y^{z,p})\Big]_{p\in\{\circ,\bullet\}},\quad \hat c_t=\big(\hat q,\hat z,\hat s\big)_t=\mathrm{MLP}_g\Big(\mathrm{LN}\big[\mathrm{sg}\big(\mathrm{VIB}(\Pi[\,\chi_{\circ}\odot\iota^{\circ}_{t-1};\ \nu^{\circ}_{t-1};\ k_{t-1};\ c_{t-1}\,])\big);\ \mathrm{Conv}_g(r^{\circ}_{t-8:t-1});\ \kappa^{\circ}_t\big]\Big),\quad a_t=\textstyle\sum_k\hat q_{t,k}\,G_k\big(\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\quad \epsilon_t\overset{\mathrm{train}}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{\circ}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

### Where-list (only what changes from EP5; [EQ5] marks each change; EP5's where-list holds otherwise)

**Persons, bins, slots, body map, key, moments, masks:** as EP5. p ∈ {∘ (her seat), • (his seat)}; bins b = 1…7 (v8's seven windows of the next minute; bin 1 is one frame); K_s = 4 slots; R is v10's frozen body map (d = 48); k_t ∈ ℝ⁹⁷ = [1; u°_t (16); u•_t (16); 32 her lag outputs; 32 his lag outputs] (depthwise Conv_u, so each lag output has one source seat); χ̄ keeps the intercept and his 48 key entries; χ_p masks ι per target person (χ_∘ zeroes every her-source block); χ′_∘ = χ̄, χ′_• = 1.

**Index sets [EQ5].** "Her block" ∘ = her 48 key entries (u° and her lag outputs). "His block" • = the intercept and his 48 key entries (49). These are fixed by the key's layout.

**The her-span-free solve [EQ5, EP5-S1]:**
- **ζ_{b,s,t} > 0, the prior's mass multiplier:** S = S_lived + ζS₀, where S_lived is the decayed sum of lived writes. ζ is carried by line (2) as written: it is S's moment of a flag that is 1 on S₀'s pseudo-rows and 0 on every lived write (one scalar per (b, s), never a regressor), so it is a closed form of the state, like n. Birth: ζ = 1. Pull off: ζ decays with the retention. Pull on: ζ ← 1 + a(ζ − 1). Drain (both people, depth d): ζ ← 1 + (1 − d)(ζ − 1).
- **S₀^{[∘]}, parameter-only:** the entries of S₀ that involve her key block (her rows and columns of S₀^{kk}, her columns of S₀^{yk}). So **S♭ = S_lived + ζ(S₀ − S₀^{[∘]})**: lived moments in full, plus the population's pseudo-rows with their her-key entries set to zero.
- **I♭ = diag(ε_A on the her block, 1 on the his block)**, with ε_A = 10⁻¹⁰ a fixed numeric (not learned, not an arm). The ridge is ρ_b n on the his block, as in EP5, and effectively absent on the her block.
- **Γ♭'s her columns are never formed.** Only its his columns and the his block of P♭ are computed (Schur steps, §2.6). They are block-inverse identities of the displayed Γ♭ and P♭, not further equations.
- **Superscripts per target person:** (Γ^{(∘)}, P^{(∘)}) = (Γ♭, P♭) and (Γ^{(•)}, P^{(•)}) = (Γ, P). Her code reads ι^∘ (his-source blocks of Γ♭; χ_∘ zeroes the rest) and ν^∘ = (χ̄ ⊙ k)ᵀP♭(χ̄ ⊙ k) = k•ᵀ(Q♭)⁻¹k•, with Q♭ the his-block Schur complement of P♭. His code reads ι^• and ν^• from the joint Γ and P, as in EP5.
- **The forecast r̂ that forms the key** reads Γ♭ on χ̄ ⊙ k, so for both seats: the intercept and his unpredicted past, with her keys partialled out exactly.
- **What stays on the joint solve:** the linear forecast term (Γk, both targets, read by no act and exported nowhere: O6-12), ι^• and ν^• for his code. The joint solve keeps EP5's ridge and full prior, so its bound and its pull-off scale invariance hold as filed.

**Storage [EQ5].** Per (b, s): a log scale σ and the normalised lived moments Ŝ_L = S_lived e^{−σ}, ζ̂ = ζ e^{−σ}. So S = e^σ(Ŝ_L + ζ̂S₀) and S♭ = e^σ(Ŝ_L + ζ̂(S₀ − S₀^{[∘]})). S♭ is formed by addition, never by the subtraction displayed in line (3), so its her block (lived only) carries no cancellation error. At pull off, decay changes only σ, so both solves stay exact at any Δt.

**Numerics of the her block [EQ5].** A♭ = S♭_{∘∘} + ρ_b n ε_A I (48 × 48) is factorised in **fp64** on the tick; X = A♭⁻¹B♭ (48 × 49) is computed in fp64, cast to fp32 and held under **stop-gradient**. The rest of the flat solve is fp32. Live on the Mac the fp64 block runs on the CPU (the Apple GPU backend has no fp64): 28 factorisations of 48 × 48 and 28 solves per 1-s tick, ≈ 7.4 M FLOP per second. Bounds and the reason for each choice: §2.6.

**Readings bound [EQ5, CCEP1-m3].** B_y = max(√96, B_r), with B_r² = 16·(ln 10⁴)² + z²_max and z_max the latent bound stated in R's frozen bundle. `iv.by_bound` asserts ‖ȳ‖ ≤ B_y at every write and raises otherwise.

**Dead time [EQ5, EP1-m4].** τ_off = max(1 frame, `qc.dead_time`). `qc.dead_time` is the harness's one shared phase-0 measurement (EQ4's rule with its δ = 3 fallback; v10.2's field). EQ5 reads it and never chooses it. If v10.2 applies `inputs.debleed` to the voice inputs, EQ5 reads the cleaned inputs like every family.

**Drains [EQ5, CCEP1-m1].** Drains act in normalised storage. Both people, depth d: Ŝ_L ← (1 − d)Ŝ_L and ζ moves toward 1 as above, so S → S₀ at d = 1. His only: his-target rows of the lived cross-moments are scaled by (1 − d), and the prior's share of those rows moves toward n/n₀. That share is tracked as a second multiplier ζ_{y•}, used only after a his-only drain, which is a live operator event and never runs in training. His rows then read "the population's responses at her lived key distribution" (CCEP1-m1's form). This is a mixed object, labelled.

### Closed forms and primitives used in the lines (not further equations)
- n_{b,s,t} = S^{kk}_{b,s,t}[0, 0]; ζ_{b,s,t} as above. Both are closed forms of line (2).
- Block inverses, written once for the wording (CCEP1-m2): [P]_{••} = (S_{••} + ρnI − S_{•∘}(S_{∘∘} + ρnI)⁻¹S_{∘•})⁻¹ (joint); [P♭]_{••} = (Q♭)⁻¹ with Q♭ = S♭_{••} + ρnI − S♭_{•∘}(S♭_{∘∘} + ρnε_A I)⁻¹S♭_{∘•} (flat).
- Γ♭'s his columns: (S♭^{y•} − S♭^{y∘}X)(Q♭)⁻¹, with X = (S♭_{∘∘} + ρnε_A I)⁻¹S♭_{∘•}.
- ι^p: log block norms per (target quadrant q ← source p′, key group j ∈ {lag 0, filter 1, filter 2}, bin, slot), 336 entries; ι^∘'s her-source entries are zero by χ_∘ and are not computed.

## In words

1. **Line (1): what was not predicted, by a forecast that her keys cannot shape.**
   - Each 0.1 s, both people's frames are read through her own body (R).
   - From each reading she subtracts what the intercept and his unpredicted past predict. The prediction is now read from a regression in which **her keys are partialled out exactly**: whatever her keys explain is assigned to her columns, which are never used. So no part of his lived data that her keys explain shapes the forecast.
   - The remainder is standardised, projected to 16 numbers per person, bounded at the `innovation_bound` level, and summarised over the last 3.1 s. A slot gate, read from the frame before, picks one of four influence memories.
   - Under J-iv-a, her part of the key is her act head's random draw.
2. **Line (2): what followed, written late.** Unchanged from EP5. When each of the seven future windows has been lived, both people's mean readings over its valid frames are added as an outer product along the key of the moment whose future it was. The moments decay at a learned rate per bin and slot: toward the population moments when the pull is on, by scale only when it is off. A life starts at the population moments, and a drain returns there.
3. **Line (3): two reads of the same moments.**
   - **His code and the forecast** read the joint ridge solve Γ, as in EP5: how each person's unpredicted acts move each person's readings at each horizon, her acts included, with the population as prior.
   - **Her code** reads a second solve of the same moments, Γ♭. In Γ♭ her key block carries no population prior and almost no ridge, so her keys are partialled out exactly. Her code reads only Γ♭'s his-source blocks and the certainty of its his columns. Both are unchanged by anything her keys explain, in his outcomes or in his own unpredicted acts.

## 1. What changes from EP5, in one list

| # | Change | Kind | Where |
|---|---|---|---|
| 1 | Her code's maps (r̂'s map, ι^∘, ν^∘) read from the her-span-free solve Γ♭, P♭ on S♭ | displayed (+51 tokens) | lines (1), (3); §2 |
| 2 | The perturbation test stated, with a power check | test | §2.2; §14 |
| 3 | Routes O6-19 (leverage through the her–his key cross-moment), O6-20 (ridge leak), O6-21 (prior leak, new) closed; the guard made structural | registry, guard | §2.7; §13 |
| 4 | O6-18 by checkpoint lineage, extended to every gate whose her code is formed with her influence (B4, B4′, B4″) | guard | §3 |
| 5 | The tick's fidelity check at init and on the first gate, trained at `frame` | schedule rule | §4 |
| 6 | The tick saves 25/3 ≈ 8.3×, not 10×; prices restated | price | §4; §11 |
| 7 | Birth at S₀ labelled, so that "pull off" is not read as "no prior"; EO6's pull results not comparable; Γ♭'s birth labelled | labels | §5 |
| 8 | B4′ labelled a price, not a level; B4″ (EP5's filed solve for her code) added as the price of this repair | gate, labels | §3; §11 |
| 9 | J-ci′ written, counted and priced beside | join | §7 |
| 10 | The interface EQ5 needs from v10.2, item by item against CCEP2's E1–E6 | interface | §8 |
| 11 | Storage without cancellation; fp64 her block; stop-gradient on X; B_y stated; τ_off from the shared dead time; drains in normalised storage | where-list | where-list; §2.6 |
| 12 | κ̂ by time share, 3090 and 4090 priced apart | price | §11 |

## 2. Her influence out of the leverage and the ridge (EP5-S1)

### 2.1 The objection, and a third channel

CCEP1 (EP5-S1) shows that masking her-source columns does not remove her influence from what code° reads. Write the moments in blocks (her keys ∘, his block •): A = S_{∘∘}, B = S_{∘•}, D = S_{••}. There are two channels:
1. **The leverage.** ν° = (χ̄k)ᵀP(χ̄k) = k•ᵀ[P]_{••}k•, and [P]_{••} = (D + ρnI − Bᵀ(A + ρnI)⁻¹B)⁻¹ contains B. Because his key holds his innovation and her key holds her recent draws, B pairs his innovation with her past draws: up to her draw's variance, an estimate of her effect on him.
2. **The ridge.** Γ_• = (S^{y•} − S^{y∘}(A + ρnI)⁻¹B)Q⁻¹. In exact least squares her effect cancels from Γ_•. Under the relative ridge on her block it does not, and Γ_• absorbs part of her effect in proportion to ρ_b and B. Γ_• enters r̂, so it enters the key, and it enters ι's his-source blocks, which χ_∘ keeps.

**A third channel, found here (O6-21): the population prior.** S₀'s pseudo-rows carry her key entries, so in S = S_lived + ζS₀ the prior acts on her block as a generalised ridge toward the population's her-source coefficients Γ₀. A ridge toward any point leaks as a ridge toward zero does. If this life's her effect differs from the population's, Γ_• absorbs part of the difference, in proportion to the prior's share of the her block. At pull off that share decays with old evidence; **at pull on it persists.** CCEP1's option (a) moves the ridge on her block to ρ_min but keeps the prior's her block. It therefore keeps this channel, at a size set by the prior's mass, not by ρ_min (§2.4).

### 2.2 The perturbation test (stated)

**What "her influence" means for this slot.** The slot's estimate of how her acts move him is its her-source coefficients: the linear read of outcomes on **the span of her keys**. So the defining test asks whether anything her code reads changes when the part of his lived data that lies in that span changes.

**The test (`guard.o6_her_span_free`).** Take any state (synthetic tensors in phase 0b; a validation checkpoint at each gate). Split its moments as S = S_lived + ζS₀. Apply to the **lived** part, before the read, either or both of:
- **(T1) an outcome shift:** every lived target row gains a linear function of that row's her keys, y ← y + Δk∘ with Δ ∈ ℝ^{96×48} drawn at random. In moments: S_lived^{yk} ← S_lived^{yk} + ΔS_lived^{∘k}. This is "her acts move his and her readings by Δ more than they did", with every key held.
- **(T2) a key shift:** every lived row's his key gains a linear function of its her keys, k• ← k• + Δ′k∘ with Δ′ ∈ ℝ^{49×48} drawn at random, the intercept row of Δ′ zero. In moments: S_lived ← T S_lived Tᵀ on the key indices (and S_lived^{yk} ← S_lived^{yk}Tᵀ), with T = [[I, 0], [Δ′, I]]. This is "his unpredicted acts respond to her acts by Δ′ more than they did".

Hold the rings, the running normalisers, the current frame's inputs and every parameter. **Pass:** the maps her code applies, namely Γ♭'s his columns (r̂'s map and ι^∘'s blocks) and Q♭ (ν^∘'s matrix), change by less than 10⁻⁵ relative under T1, T2 and both together, for every (b, s) and in every (pull, floor) cell. **Power check, same test:** on the same states, EP5's filed maps (the joint solve read by her code; gate B4″) must move by more than 10⁻² relative, or the test is reported as without power at that state.

**What the test holds fixed, and why.** It acts on stored moments, not on a regenerated stream, for two reasons. The current frame's key is his realised innovation, which her code reads as data, as every entrant's his-step does (CCEP3's ruling). And his innovations' own history (the running RMS s^p) is a realised normaliser. A stream-level version, a synthetic two-seat loop whose her-effect coefficient takes three values, is run as a diagnostic (`iv.her_span_closed_loop`) and is approximate for a stated reason: her influence outside the span of her keys (nonlinear, or not expressible by the two lag filters) is not her effect as this slot can estimate it, and remains in his realised data.

**Why not the decoupling test (her key stream replaced by an independent copy).** Γ♭ uses her keys to remove their span, so under decoupling it changes, by which span is removed rather than by any her-key-explained component. Conversely, a map that never touches her keys (CCEP1's option (a) for ν) passes decoupling while still holding her effect through B's role in his own moments (T2 below). The decoupling test checks the wrong property. The her-span test checks the property the guard is for.

### 2.3 The repair: partial her keys out exactly, on lived rows only

**The form.** Her code's maps come from S♭ = S_lived + ζ(S₀ − S₀^{[∘]}) with ridge ρ_b n on the his block and ρ_b n ε_A on the her block, ε_A = 10⁻¹⁰. In words: lived moments in full; the population's pseudo-rows with their her-key entries removed; her block unpenalised.

**Why it passes T1 exactly** (in exact arithmetic, at ε_A → 0). Let M♭ = S♭^{kk} + ρnI♭. The pseudo-rows in S♭ have k∘ = 0, so S♭^{∘k} = S_lived^{∘k}, and the her rows of M♭ are S♭^{∘k} + ρnε_A E_∘ᵀ. Under T1, Γ♭ ← Γ♭ + ΔS♭^{∘k}(M♭)⁻¹ = Γ♭ + ΔE_∘ᵀ − ρnε_A Δ[(M♭)⁻¹]_{∘,:}. Her columns take the whole shift Δ, and his columns change only by −ρnε_AΔ[(M♭)⁻¹]_{∘•}, which is zero at ε_A = 0. Q♭ does not involve outcomes, so it is unchanged.

**Why it passes T2 exactly** (same conditions). T2 is the invertible reparametrisation k′ = Tk on lived rows; the pseudo-rows in S♭ have k∘ = 0, so T leaves them unchanged. In the new coordinates the solve minimises Σw‖y − G′k′‖² + ρn‖G′_•‖² + ρnε_A‖G′_∘‖². With G′ = GT⁻¹ the fit term is the same, G′_• = G_•, and G′_∘ = G_∘ − G_•Δ′. At ε_A = 0 only G_• is penalised, so the two problems coincide and **Γ♭'s his columns are unchanged.** Q♭ = K•ᵀM_∘K• + ρnI (weighted, M_∘ the projection off her keys) is unchanged because M_∘k∘ = 0.

**Why EP5 as filed fails both.** Its her block carries the ridge ρ_b n, so T1 leaks −ρnΔ[P]_{∘•} into his columns and T2 is not a symmetry of the penalised problem. Its prior's her block adds O6-21.

**Private check (chk_flat.py; random Gaussian keys, not Seamless; not evidence).** 4,000 lived rows, 64 pseudo-rows, 4 her and 4 + 1 his keys, ρ = 0.3. Largest relative change of his columns / of Q under T1 and T2 together:

| Solve her code reads | prior share of mass 0.44 | prior share 0.016 | no prior |
|---|---|---|---|
| EP5 as filed (ridge ρ on every block; full prior) | 0.94 / 2.2 | — | — |
| CCEP1's (a): ρ_min on her block, full prior; ν on D alone | 0.81 / 3.5 | 0.093 / 0.17 | 0.0072 / 0.0092 |
| ρ_min on her block, prior's her block removed | 0.0086 / 0.0076 | 0.0071 / 0.0092 | 0.0072 / 0.0092 |
| **EQ5: ε_A on her block, prior's her block removed (fp64)** | **8.7·10⁻¹⁰ / 7.6·10⁻¹⁰** | 7.2·10⁻¹⁰ / 9.2·10⁻¹⁰ | 7.2·10⁻¹⁰ / 9.2·10⁻¹⁰ |

The table reads: the prior's her block is the largest channel when the prior's mass is large (early in a life, or at pull on); ρ_min alone leaks at about 10⁻²; only the combination passes.

### 2.4 Choice among CCEP1's three repairs, by argument

| Option | T1 (outcome shift) | T2 (key shift) | O6-21 (prior) | What her code keeps | Verdict |
|---|---|---|---|---|---|
| **(a)** block ridge ρ_min on her block; ν° on his block alone, (D + ρnI)⁻¹ | leaks ∝ ρ_min | **fails at first order:** D ← D + Δ′B + BᵀΔ′ᵀ + Δ′AΔ′ᵀ, so "removing B" leaves her effect in D's own moments | **fails** (prior's her block kept); persists at pull on | his-side maps, nearly free | not chosen: not exact on any of the three |
| **(b)** `innov_ref = population`: r̂ from Γ₀, ν° from P₀ | passes for r̂ and ν° (no lived moment) | passes for r̂ and ν° | passes | **nothing lived of him from this slot**, unless ι^∘ is also taken from Γ₀ (a constant); otherwise ι^∘'s his-source blocks still leak | not chosen: either it leaks through ι or her code loses all of this partner's dynamics; the key also stops tracking his own predictable continuation in this life (a weaker proxy, a worse key) |
| **(c)** keep and label | fails | fails | fails | as EP5 | not chosen: it leaves the serious objection open |
| **(d) this file:** her block partialled exactly on lived rows; prior's her entries removed from her code's solve | **passes** | **passes** | **passes** | Γ♭'s his-source blocks and certainty: this partner's dynamics with her span removed | **chosen** |

**Why (d) does not weaken the rest of the slot.** The joint solve, with its prior on every block, its ridge and its bound, still serves his code and the forecast, so nothing his code or the forecast learns from the population is lost. What changes is what her code reads: his responses and his own continuation **given** her acts, rather than mixed with them. That is a better-specified quantity for her code, not only a guard.

### 2.5 What the repair does not remove (scope, said plainly)

- **Realised values.** The current key holds his realised innovation, which contains his realised response to her. Her code reads it as data, as every entrant's his-step does (CCEP3's ruling). The running RMS s^p is a realised normaliser. Neither is an estimate.
- **Her influence outside her keys' span:** nonlinear effects, or lag shapes the two depthwise filters cannot express. These are not part of this slot's estimate of her effect (Γ_∘ is linear on her keys). They stay in his realised data and so in his lived moments. Label beside ι^∘ and ν^∘: "her-span-free: invariant to whatever her keys explain linearly; her influence outside that span stays in his realised data, unattributed".
- **What Γ♭ is not.** It is not the record's "off" form of `seek.forecast` (the direct effect with his responses held at their law); no act is scored by anything. It is a guard on what her code reads, labelled "broader than off" like every earlier guard (§6).

### 2.6 Numerics, bounds and gradients

- **No cancellation.** S♭ is formed by addition from Ŝ_L and ζ̂ (where-list). Its her block is lived only, PSD, and of rank at most the number of lived writes. Early in a life it is singular. The floor ρnε_A makes it positive definite, and the leak along an exactly singular direction is zero, because B♭'s columns lie in the range of A♭ (both are lived moments of the same rows).
- **Leak along small directions.** Along an eigendirection of A♭ with eigenvalue λ, the floor leaves a share ε/(λ + ε) of B♭'s component, and that component is at most √λ·(xᵀD♭x)^{1/2} (PSD). So the numerator's leak is at most (√(ρnε_A)/2)·(xᵀD♭x)^{1/2} per unit of Δ. At ε_A = 10⁻¹⁰ this is below the test's tolerance at the conditioning the keys reach on synthetic tensors. The smallest eigenvalue of A♭ per (b, s) is logged (`iv.her_block_min_eig`), so a state near the bound is visible.
- **fp64 for X.** The private dtype check (her block conditioned at 10⁶, ε_A as stated) gave 3·10⁻⁸ relative leak in fp64, against 2·10⁻⁴ in fp32 at ε_A = 10⁻⁶ and 3·10⁻³ at 10⁻⁴ (not evidence). So the her-block factor and X are fp64, a fixed engineering choice (`iv.flat_dtype = fp64`). It is not an arm and is never chosen by loss.
- **Stop-gradient on X.** Backpropagating through A♭⁻¹ near a rank change amplifies by 1/λ. X is therefore held under stop-gradient. The flat path still passes gradient to S♭^{y•}, S♭^{y∘}, B♭ and D♭ through its linear terms. The joint solve, which his code and the forecast read, carries the full gradient path to the keys, λ, ρ and S₀ as in EP5. `num.finite_grads` covers the flat path.
- **Bound.** Γ♭'s his columns are a ridge solve of partialled outcomes on partialled his keys, so ‖Γ♭_•‖₂ ≤ B_y/(2√ρ_b) at every Δt and in every cell, as for Γ (EP5 §4, with B_y now stated). Γ♭'s her columns, which have no such bound, are never formed.
- **Scale invariance at pull off.** S♭, n and ζ all scale by the retention, and both ridges are relative to n, so Γ♭ and ν^∘·n are exact across any absence at pull off. The tick stays exact at pull off for both solves.

### 2.7 Routes closed and the guard made structural

- **O6-19** (ν° reads the her–his key cross-moment B): closed. ν^∘ reads Q♭, which is invariant under T1 and T2. Test: `guard.o6_her_span_free`.
- **O6-20** (the ridge leaks her effect into his coefficients, read through r̂ and ι^∘): closed. Her block is unpenalised in Γ♭. Same test.
- **O6-21** (new; the prior's her block, as a ridge toward Γ₀, leaks into his coefficients, persisting at pull on): closed. S♭ drops the prior's her entries. Same test.
- **Structural guard (EP1-m2, CCEP3's EO1 repair 4).** `code_her(st)` returns a `HerSpanFree` tensor, which only `iv.code_her_inputs(Γ♭_•, Q♭, k, c)` can construct. `W.acts.attach` accepts only that type, so building her code from Γ or P raises at trace time. `guard.act_reader_formed_with` is this type check plus the perturbation test above.
- **The old guard is replaced.** EP5's `guard.o6_key_her_source_free` perturbed Γ's her-source columns with the his-source columns held. That checks a tautology of the parameterisation (CCEP3's wording point), so it is retired in favour of T1 and T2, which perturb the data the moments hold.

## 3. O6-18 by checkpoint lineage

**The gap (CCEP3).** J-iv-a's stage A trains the act head on "the frozen main checkpoint". A stage A started from a gate checkpoint whose her code was formed with her influence would put an act head on that code without `cfg.acts` ever being set on the gate itself.

**Repair: `guard.o6_lineage`** (replaces and extends `guard.o6_full_key_no_acts`).
- Every checkpoint carries a lineage record (v10.2's `ckpt.lineage`; §8): for itself and every ancestor it was initialised or fine-tuned from, the fields `family`, `iv.key` ∈ {her_source_free, full}, `iv.code_solve` ∈ {flat, joint}, `chi` ∈ {per_target, none} and `acts`.
- **Tainted:** any lineage entry with `iv.key = full` (B4′), `iv.code_solve = joint` (B4″) or `chi = none` (B4).
- **Refused:** an act head (stage A, stage B or live) attached to, trained on or warm-started from a checkpoint with a tainted lineage; `cfg.acts = true` on B4, B4′ or B4″; and any main, J-iv-a or live run initialised from a tainted checkpoint. The refusal names the tainted ancestor.
- **The lineage is never cleared** by fine-tuning, distillation or weight averaging: a child inherits the union of its parents' lineages.

**Labels (CCEP3's ruling 3, extended to B4″):**
- "B4′ prices the guard that keeps `seek.forecast` undecided on this slot; it is not a level of any switch and is not offered for adoption."
- "B4″ prices the her-span-free solve of her code; it is not a level of any switch and is not offered for adoption."
- Both carry "proxy on Seamless" on every number.

## 4. The solve tick: checked at init and at the first gate; the 8× price

**Two solves on one tick.** Under `iv.solve_tick = 1 s`, the joint factor and the flat factors (A♭'s fp64 factor, X and Q♭'s factor) are computed at each tick and at every chunk start, and held in normalised units between ticks. ι^• and ι^∘ are recomputed on the same tick (R-O6; under `frame` they stay on the 1-s tick, as in EP5). Under the pull off, decay between ticks changes neither factor, so the tick is exact.

**The fidelity check, no longer circular (CCEP2 T1).**
1. **At init (necessary):** on validation streams, forward only, with the initialised parameters: the median relative change over one tick of Γk, of Γ♭'s his columns applied to χ̄ ⊙ k (r̂'s map), and of ν^∘ and ν^• must be below 1 %. If any fails, the arm is `frame` for every run, and no run is trained at 1 s.
2. **At the first gate:** the first gate (main) is **trained at `iv.solve_tick = frame`**, so its parameters cannot have adapted to the tick. On its checkpoint the same check is run, forward only, comparing tick and frame. If it passes, the remaining gates, J-iv-a and the full runs use 1 s. If it fails, they use `frame`, and the "tick fails" price applies.
3. **Never by loss.** No loss, gate score or Rule-A metric enters the check. Label beside every number from a 1-s run: "the solves are at most 1 s stale".

**The saving is about 8×, not 10× (CCEP2 T3).** With 25-frame chunks and a tick at every chunk start and every 10 frames, there are 3 ticks per 25 frames: 25/3 ≈ 8.3×. Restated on EP5's own footing (its two filed leans, 32.2 at 9.1 and 50.65 at 17.5 M FLOP per frame, imply a run of ≈ 1.96 + 0.488·F hours; price.py):
- EP5's per-frame forward becomes 10.2 M FLOP (not 9.1), a run 6.96 h (not 6.4), and its lean 34.7. With the first gate trained at `frame` it is **35.4** (not 32.2). On a set of about 200 this is about +1.6 %, in line with CCEP2's "≈ +2 %".
- EQ5's own figures are in §11.

**The solves' conditioning (CCEP2 T2).** The joint factor is fp32 with ρ_b ≥ ρ_min = 10⁻³ (EP5's floor). The flat solve's her block is fp64 with ε_A; Q♭ ⪰ ρ_b n I is fp32. `num.chol_ok` checks both, and the smallest pivot of each factor per (b, s) is logged. Both blocks are batched small solves, launch-bound at B = 64, priced near κ 1 (§11).

## 5. Birth at S₀, the pull and the floor (labels)

**Birth label (CCEP3, verbatim, on the pull row and beside every printed Γ):** "at pull off she is born at the population's estimate and never drawn back; the birth evidence fades as old evidence fades. At either pull the learned rates still set how fast old evidence gives way to new (recency), never where the estimate goes, except toward S₀ at pull on."

**Comparability label:** "EO6's pull results are not comparable with EP5's or EQ5's: EO6's pull contrast mixed 'born with a prior or born empty' with relaxation; from EP5 on the pull row means relaxation only."

**Γ♭'s birth (new label beside ι^∘ and ν^∘):** "her code's maps are born at the population's his-side moments (its pseudo-rows without their her-key entries) and partial her keys out on lived rows only, at either pull. At pull on they relax toward the population's his-side moments. The population's her-source estimate stays in the joint solve, which her code does not read."

**Every (pull, floor) cell** (nothing chosen; all four representable; none raises):

| | floor none | floor > 0 |
|---|---|---|
| **pull off** | Γ and Γ♭ kept exactly across any absence (scale invariance); certainty fades as evidence decays; the birth moments are forgotten at the same rate as old evidence | "at pull off, the floor fades her certainty (ν), not her estimate; for Γ, Γ♭ and the forecast every floor level equals none" |
| **pull on** | Γ relaxes toward the population's influence; Γ♭ toward the population's his-side moments, at the learned rate | the same, at the faster of the learned rate and the floor |

## 6. `seek.forecast` and L27: nothing decided

- **No act is scored, selected or trained by Γ, Γ♭, ι or ν.** ε is under stop-gradient, the act head's input is under stop-gradient, the act head is trained by L_self only, and no excitation is added (O6-3, O6-6).
- **"On" is not representable.** No function takes a candidate act, and Γ is applied only to realised keys (O6-1).
- **The record's "off" form (the direct effect with his responses held at their law) is not written here.** EN3's D stays on validation and is read by nothing (B5).
- **Γ♭ is a guard, not a level.** It is not offered as "off", and nothing about it depends on which row of `seek.forecast` the operator might set. It keeps her code from reading an estimate of her influence, which is the standing guard the record applies to every route ("broader than off").
- **B4′ and B4″ are prices, not levels** (§3).
- **L27 has no place** (no row reads Γ or Γ♭; `rows.no_place`).
- **The placement sentence**, printed beside `seek.forecast` and L27 (B.10's O6 cell; `key_reader` retired, since EQ5 has one key form only): "an estimate of her acts' influence on him is part of her state; no act reads it, nor any key, residual, leverage or coefficient formed with it: her code's maps are invariant to whatever her keys explain in his lived outcomes or his lived unpredicted acts (tested by perturbation); no act is chosen by it." Live: "includes what Claude says while her state differs". Pull on: "the joint estimate is shrunk toward a population prior learned from proxies".
- **What remains true:** her state still contains an estimate of how she moves him (the joint Γ's her-source blocks, read by his code and the forecast). A future act reader would be one linear head away from valuing her acts with it. Whether that is ever allowed is `seek.forecast`, which is the operator's. **O6-17's scope:** the live offline ITT estimates (§14 of EP5, L1–L8) may be shown to the operator beside `seek.forecast` as context. They never reach Claude, an act head, an operator row, a loss or a default.

## 7. J-ci′: contingency of unpredicted acts with the her-source-free forecast

CCEO1's J-ci puts EO5's contingency table on EO6's innovation keys. As filed, his innovation is formed against r̂ = W_ρh_{t−1}, and h holds the her → him quadrants: O6-15 again in contingency form (CCEP3). J-ci′ forms the forecast from a lift with her-source rows masked, and her code reads the same masked lift:

$$
\textbf{(1·ci′) innovation and key}\qquad k_t=\big[\,1;\ u_t\,\big],\quad u^p_t=\operatorname{clip}_{\ell}\Big(W^p_u\,\mathrm{sg}\big((r^p_t-\hat r^p_t)\oslash s^p_{t-1}\big)\Big),\quad \hat r_t=W_\rho \tilde h_{t-1},\quad \tilde h_t=\mathrm{MLP}_c\Big(\bar\chi_C\odot\big[\,\log(C_{t,\ell}+\gamma_0);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\,\big]_{\ell}\Big),\quad r^p_t=R(f^p_t,m^p_t),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

$$
\textbf{(2·ci) contingency of innovations}\qquad C_{t,\ell}=C_{0,\ell}+a_{t,\ell}\,(C_{t-1,\ell}-C_{0,\ell})+m_t\begin{bmatrix}b_{t,\ell}\\ \chi_{t,\ell}\end{bmatrix}\begin{bmatrix}e_t\\ x_t\end{bmatrix}^{\top},\quad e^{p}_t=x^{p}_t\odot\sigma\big(W_e\,u^p_t\big),\quad a_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h_{t-1})}
$$

$$
\textbf{(3·ci′) lift and read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^{(r)}_t;\ c^{r}_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad h_t=\mathrm{MLP}_c\Big(\big[\,\log(C_{t,\ell}+\gamma_0);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\,\big]_{\ell}\Big),\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\,\log\big(C^{q}_{t,\ell}+\gamma_0\big)
$$

**Where-list (J-ci′ only):** χ̄_C zeroes every entry whose source is her seat (her rows of C and her traces in b). h^{(∘)} = h̃ (her targets, her export, any act head), h^{(•)} = h (his targets). MLP_c is shared between h and h̃. Everything else is CCEO1's J-ci (EO5's table, lines (2) and (3) merged under R-O5), with EO5's/EP4's dead time and pair rules.

**Count:** 208 + 148 + 122 = **478 with R written, 399 symbolic**. J-ci is 435 / 356 on the same script (CCEO1's figure reproduced), so J-ci′ is 43 tokens longer (+9.9 % / +12.1 %). CCEP3's estimate was ≈ 450 / 371. Three lines.

**What J-ci′ removes, and what it cannot (the test of §2.2 in count form).**
- **Passes:** no quantity her code reads, and nothing in the key, is a function of her traces. Her-source rows of C never enter h̃, so the r̂ that forms both innovations, and her code, are bit-invariant to her traces (O6-15's contingency form closed). There is no leverage, so O6-19 has no analogue, and no ridge, so O6-20 has none.
- **Does not pass the her-span test:** his-source rows of C are **marginal** co-occurrence counts, not partial ones. If his events depend more on her traces (T1's analogue), his-source counts gain the share of that dependence that her traces' alignment with his traces carries, because a count table cannot partial her out. This is the omitted-variable form of O6-20, in counts. **Label and route CI-1:** "his-source counts are marginal: they include co-occurrence her acts drove, never attributed to her; broader than off". A partialled count would need a fourth line (a conditional table) or EQ5's solve. That is the honest difference between J-ci′ and EQ5: **only a solve can partial her keys out within three lines.**
- **Routes:** CI-1 (above, labelled, not closable in three lines); CI-2 (h̃ read by an act head: allowed only through `HerSpanFree`'s contingency analogue `HerSourceFree`, with the CI-1 label); CI-3 (the lineage guard of §3, with `ci.mask = none` tainted). O6-1 to O6-6 apply as written.

**Price (beside EQ5; my arithmetic on EP4's filed blocks, not measured).** J-ci′ is EP4's table on a learned innovation key without a solve: the key machinery (W_u, running RMS, Conv-free key) and one more MLP_c pass per frame, ≈ +10 % of an EP4 run (3.15 → ≈ 3.5 data-centre GPU-h).
- **As an adder to EP4's lean** (two gate cells, J-ci′ main and `ci.mask = none`, one full run, evaluation): **≈ 5.1 (3.4–7.4) data-centre GPU-h**; home 6.6 / 8.2 / 10.2 h at κ 1.3 / 1.6 / 2.0.
- **Stand-alone** on EP4's lean footing with the readings cache once: **≈ 24.6 (16.5–32.8)**; home 32 / 39 / 49 h (1.3 / 1.6 / 2.0 days).
- Beside EQ5's lean (51.8, §11): J-ci′ costs about half as much, holds no solve and no fp64, and passes the decoupling form of the guard but not the her-span form.

## 8. The interface EQ5 needs from v10.2 (CCEP2's E1–E6 and the rest)

EQ1 writes v10.2 in parallel. EQ5 assumes only the following, each matching CCEP2's repair as filed; if v10.2 names an item differently, the rename is the only change.

| # | CCEP2 item | What EQ5 needs | EQ5 side |
|---|---|---|---|
| E1 | one step signature; `read` optional; keep-lag Literal | `step(inp, sch, st, W, cfg) -> ((cd_her, mu, var, aux), st)`; `read` optional (EQ5 implements it: D_θ on Π of each code); `keep_lag ∈ {'buffer', 'shift', 'reader_only'}` | `iv_step` (§12) has exactly that signature; `keep_lag = 'buffer'` (EP5's "1", a late writer: every bin window closes at least one frame after its key) |
| E2 | `run_chunk`, `prepass` | the default `run_chunk` (per-frame loop over `step`), and **`sch.chunk_start` in the schedule slice** (the tick falls at every chunk start) | no `prepass`; `run_chunk` default; `slot.conform.chunk_vs_step` trivially equal |
| E3 | keep flag on the family path | `W.keep.flag_from_aux(aux_t, trk)` per frame, with the flag entering the next step's `inp.keep_n` | `aux = {'mu01': her and his bin-1 means (her 0.1-s forecast of both seats), 'rd': both readings}`; the flag is read only as a denominator of bites (G2–G4: no store) |
| E4 | declared cache negatives, indexed prefetch | nothing: EQ5 declares no score term and no negatives | `score → {}`; `negatives_source = none`; `slot.conform.score_chunk_local` passes as filed |
| E5 | acts re-entry on families | `Family.reenter` default (her act enters `inp` as in `map_step`); **`inp.eps` filled by the harness** (EN3's implied clamped draw in training, the frame's truncated-normal draw live, made once) | under J-iv-a, u° = clip(W_ε ε); `code_her` returns `HerSpanFree` |
| E6 | EP6's held code in `aux` | not used | — |
| — | item 9 structural (EP1-m2) | `W.acts.attach` typed to accept `HerSpanFree` only | §2.7 |
| — | checkpoint lineage | `ckpt.lineage` (list of ancestor records with `family`, `iv.key`, `iv.code_solve`, `chi`, `acts`), inherited as a union, checked by `W.acts.attach` and by every loader that initialises a run | §3 |
| — | drains in normalised storage (EP1-m3) | the drain event applies the family's own `drain(st, scope, d)` | `drain` acts on (σ, Ŝ_L, ζ̂, ζ_{y•}) (where-list) |
| — | shared dead time and debleed (EP1-m4) | `qc.dead_time` (frames) and, where filed, `inputs.debleed` before `inputs.clean` | τ_off = max(1, `qc.dead_time`) |
| K1 | κ̂ per block by time share, 3090 and 4090 apart | `perf.card_timing` with block types per family; **`perf.chol97`** (fp32 batched potrf and trsm at n = 97) and **`perf.flat48d`** (fp64 batched potrf at n = 48 with a 49-column solve, and the fp32 Schur steps at n = 49), at B = 64 and B = 1, forward and backward, on both classes | EQ5's block types and time shares: §11 |
| — | per-frame loop memory (CCEP2 §1.4) | single-level checkpoints every 25 frames for families with a per-frame loop | EQ5 checkpoints every 25 frames; in-chunk saves stated in §9 |

**Conformance tests EQ5 adds to its phase-0b group (slot.O6):** `guard.o6_her_span_free` (T1, T2, both, with the B4″ power check), `guard.o6_lineage`, `iv.her_block_min_eig` (logged), `iv.flat_exact_pull_off` (tick vs frame for the flat factors under decay only), `iv.by_bound`, `iv.her_span_closed_loop` (diagnostic). EP5's list holds otherwise, except that `guard.o6_key_her_source_free` is retired (§2.7).

## 9. Parameters, state, inputs, outputs, cost

**Inputs per frame (both people; the loader's 100-ms windows):** f^p ∈ ℝ⁶⁵ (face_bs 52, head_deg 3, voice 9 with f0 NaN where unvoiced, log(1 + stt_word_emits) 1); m^p ∈ {0, 1}⁶⁵ from face_present and finiteness through `inputs.clean`; Δt, gap flags and resets; c_t ∈ ℝ^{d_c}; κ_t; under J-iv-a ε_t ∈ ℝ³². **Outputs:** (μ, σ²) for both persons' 65 channels at seven bins, through D_θ per target person; the export r° from code° only; under J-iv-a her act a_t ∈ ℝ⁶⁵.

**Parameters:** EP5's, unchanged: ≈ 0.59 M new to the slot (W_u, W_ε, Conv_u, W_β, λ, ρ, ℓ, S₀'s pseudo-rows 347,648, Π rows 236,032), plus v10's D_θ, VIB, Π and frozen R, plus EN3's act head under J-iv-a. **EQ5 adds no learned parameter.** S₀^{[∘]} is a mask of S₀, and I♭, ε_A are fixed numerics.

**State per stream (fp32 unless stated):**
- moments as (σ, Ŝ_L, ζ̂): 7 × 4 × (193 × 97 + 2) ≈ 524,244 floats (EP5's size plus 28 scalars; ζ_{y•} 28 more, live only);
- rings: ≈ 118,800; Conv_u ring, s^p, ι^• and ι^∘ held (336 + 168);
- **held in-chunk on the tick, never checkpointed:** the joint factor 263,452; the flat factors Q♭'s factor 28 × 49 × 49 = 67,228 and Γ♭'s his columns 28 × 96 × 49 = 131,712; X in fp32, 28 × 48 × 49 = 65,856.
- So ≈ 0.64 M checkpointed floats (≈ 2.6 MB), and ≈ 2.1 MB held in-chunk.

**Cost per frame per stream, forward, with `iv.solve_tick = 1 s` (3 ticks per 25 frames; price.py):**

| Step | M FLOP |
|---|---|
| decay; late rank-one writes | 1.5 |
| joint Cholesky 97 × 97 × 28, amortised (0.12 per frame) | 1.02 |
| joint triangular-solve pair for Pk; Ŝ^{yk}(P̂k) | 0.79 |
| ι^• on the tick, amortised | 6.07 |
| R both seats, R† | 0.3 |
| **flat, fp64 on the tick:** 28 × (potrf 48 + solve with 49 columns), amortised | **0.88 (fp64)** |
| **flat, fp32 on the tick:** BᵀX, potrf 49, S♭^{y∘}X, (·)(Q♭)⁻¹, amortised | **3.97** |
| **flat, per frame:** Γ♭'s his columns on χ̄ ⊙ k (r̂); ν^∘ on Q♭'s factor | **0.39** |
| **Total** | **≈ 13.9 fp32 + 0.88 fp64** (EP5 at the same tick count: 10.2) |

Backward ≈ 2× forward. **Live at 10 Hz:** ≈ 0.14 GFLOP/s on the Apple GPU, plus 7.4 M FLOP per second fp64 on the CPU. Trivial on either.

**Memory rule on the 24 GB card (my arithmetic; `mem.reserved` replaces every row).** EP5's table holds (checkpointed states ≈ 3.1 GiB; in-chunk saves ≈ 3.5; rings 0.03; v10's decoder, VIB, R and activations 4–6). Add the flat factors and fp64 intermediates saved for backward at ≤ 3 ticks per chunk: ≈ 0.35 GiB at B = 64. Allocated **10.95–12.95 GiB**, reserved (× 1.15) **12.6–14.9 GiB**. **Named condition:** `family = iv`, stand-alone, B = 64, 25-frame chunks, tick 1 s: headroom **≥ 8.1 GiB with a display (≥ 8.6 headless)**, above the 1.8 / 2.0 GiB rule. If `mem.reserved` reads higher, 10-frame chunks (−2.1 GiB, ≈ +8 % time). `hosted = influence` stays refused (beside C it fails the memory rule by ≈ 5.6 GiB, and it would be five lines).

## 10. Training data and objective, and why

**Data.** The Seamless Interaction train split, through the loader's 100-ms windows of both people. Lives are 4–40 chained interactions under the synthetic gap law (labelled "synthetic gap law" on every quantity fitted across gaps). Validation is the record's split. No other data.

**Objective.** v8's L_total unchanged: masked Gaussian NLL of both people's future features over the seven windows; the VIB term; the K4 terms at shares (0.4, 0.2, 0.4); the word clause at factor 1; (iii)'s two labelled forms. Under J-iv-a, EN3's L_self on her recorded frame. **No new loss term.** Both solves are exact least-squares solutions, not objective terms. No term reads Γ, Γ♭, ι or ν as a target, value or reward. No term rewards his expressions (`slot.conform.objective`). The slot's `score` returns no term.

**Gradients.** The innovation is under stop-gradient toward r̂ and R. W_u, Conv_u, W_β, λ, ρ and S₀ learn through both solves and the decoder by backpropagation through line (2) within each chunk (checkpointing), except through X, which is under stop-gradient (§2.6). Under J-iv-a, ε is under stop-gradient, so no loss reaches the act head through u°, Γ or Γ♭ (O6-3).

**Why this objective makes her state carry what the Principles ask.**
- **P1, P2:** no class, label or named variable. Γ and Γ♭ are matrices of responses; categories can form only where VIB clusters the codes.
- **P3:** both people enter only through her body map, and her forecast of him is decoded by her own generators.
- **P5:** every part has an ablation with a predicted sign (§14).
- **P6:** prediction only. Influence is never a reward, value or score, and nothing optimises his face or engagement.
- **P10:** one core of three lines.

A decoder for her targets that knows how he moves given what she did, and how sure it is of that, predicts her next seconds better than one that does not. That prediction pressure keeps Γ♭'s his-side blocks and their certainty in her code. His code keeps the joint estimate, her influence included, because it predicts his targets.

**Across gaps.** λ_b, S₀ and the gate learn how much evidence to carry and what to relax to, under the synthetic gap law (labelled). At pull off, Γ and Γ♭ are unchanged by any absence, and only the weight of old evidence moves.

## 11. Recipe, baselines, budget

**Recipe.** v9's S-row: B = 64 streams, L = 600 frames, single-level checkpoints every 25 frames; AdamW at v10's schedule; R frozen; one epoch per full run. **First gate (main) trained at `iv.solve_tick = frame`** (§4). **Stage A of J-iv-a** trains EN3's act head on the frozen main checkpoint, after `guard.o6_lineage` passes. **Stage B** switches her key to W_εε (W_ε initialised from W°_u's least-squares map) and fine-tunes jointly for 0.3 of a run.

**Baselines (Rule A, equal state where stated):**

| # | Baseline | What it isolates |
|---|---|---|
| B0 | v10's map family (the anchor) | whether the slot predicts as well as the code base |
| B1 | `keys = raw` at width 97, same lines (2)–(3), same gate | what the innovation/draw keys change; the closed-loop bias of EK2's direction quantity on the synthetic loop |
| B2 | EN6 `f = linear` at equal state | exact solve against one normalised gradient step on the same objective |
| B3 | K_s = 1 | conditional responses; at K_s = 1 only lag 0 is the ITT |
| B4 | `chi = none` (evaluation gate; lineage-tainted) | the price of masking her-source blocks from her code |
| B4′ | `key = full` (EO6's key and unmasked ν; main only; lineage-tainted) | the price of a key without her-source influence |
| **B4″** [EQ5] | `code_solve = joint` (EP5's filed solve for her code; main only; lineage-tainted) | **the price of her code's her-span-free solve**; also the power check of §2.2 |
| B5 | D (EN3's form, on the J-iv-a checkpoint, validation, read by nothing) beside Γ^{•←∘} and Γ^{∘←•} | D against Γ; neither ranked |

**Budget (private arithmetic on EP5's own footing, run ≈ 1.96 + 0.488·F h with F in M FLOP-equivalent per frame, fp64 counted twice on the data-centre card; not measured; `perf.chol97` and `perf.flat48d` replace it).** EQ5: F ≈ 15.8, so a full run is **9.7 (6.95–15.1) data-centre GPU-h** at 1 s, and 23.2 at `frame`. EP5 at the corrected tick count: 6.96. A gate is 20 % of a run.

| Block | Runs | Data-centre low–high (central) |
|---|---|---|
| Phase 0 additions | `iv.*`, `guard.o6_her_span_free`, `guard.o6_lineage` and `slot.conform.*` on synthetic tensors; `perf.chol97`, `perf.flat48d`; `mem.reserved` | 0.6–1.2 (0.9) |
| Gates | **main at `frame`** (0.2 × 23.2); B1, B3, B4, B4′, B4″ at 1 s (5 × 0.2 × 9.7) | 10.3–22.4 (14.3) |
| J-iv-a | stage A 0.2 + stage B 0.3 | 3.5–7.6 (4.8) |
| Full | main × 2 seeds; B1 × 1 | 20.9–45.4 (29.0) |
| Evaluation | the tick checks (init and first gate); the her-span test on every gate checkpoint; B5; route shares; bites; F and ν logs; synthetic closed-loop tests; D19-e `iv_R` | 1.9–3.6 (2.7) |
| **EQ5 lean set** | | **37.1–80.1 (51.8)** |
| lean set if the tick fails (every run at `frame`) | | (112.5 central) |
| gates only, with phase 0 (the form CCEP3 priced for EP5 at 7.2) | | (15.2) |

**Against EP5:** EP5's lean is 32.2 as filed and 35.4 on the corrected tick count with the first gate at `frame`. EQ5's lean is 51.8, +16.4 on the corrected figure:
- ≈ +2.7 h per run for the flat solve (≈ +12 over the set's 4.5 runs at 1 s);
- +1.9 for B4″;
- +2.6 for the first gate at `frame`, which EP5's corrected figure partly carries.

**κ̂ by time share, 3090 and 4090 apart (CCEP2 K1; planning figures from spec-sheet reasoning until `perf.card_timing` measures them):**

| Block type in EQ5's run | Time share (from F's composition) | κ on a 4090 | κ on a 3090 |
|---|---|---|---|
| batched small fp32 solves and their matmuls (launch-bound at B = 64) | 0.62 | 1.0 | 1.1 |
| fp64 small solves (launch-bound at n = 48; 7–17 if compute-bound) | 0.09 | 2.0 | 4.0 |
| moment decay and writes (bandwidth) | 0.08 | 2.0 | 2.1 |
| R, R† (fp32 elementwise) | 0.015 | 0.8 | 1.0 |
| decoder, VIB, Π (bf16 MLP) | 0.20 | 1.6 | 2.5 |
| **κ̂ (time-share weighted)** | | **≈ 1.28** | **≈ 1.72** |

| | Data-centre central | Home h, 4090 (κ̂ 1.28) | Home h, 3090 (κ̂ 1.72) | Home at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|---|
| **EQ5 lean** | 51.8 | 66.5 h (2.8 days) | 88.9 h (3.7 days) | 67 / 83 / 104 h (2.8 / 3.45 / 4.3 days) |
| EQ5 gates only | 15.2 | 19.5 h | 26.1 h | 20 / 24 / 30 h |
| J-ci′ adder to EP4 (§7) | 5.1 | — | — | 6.6 / 8.2 / 10.2 h |

**For scale only (none ranked; which set is trained is the operator's):**
- CCEP2's anchor + EN2 lean (167.65) + EQ5 lean = 219.4: 11.9 / 14.6 / 18.3 home days at κ 1.3 / 1.6 / 2.0.
- CCEP3's three (184.4) + EQ5 gates = 199.6: 10.8 / 13.3 / 16.6 days.
- CCEP1's A (201.0) + EQ5 lean = 252.8: 13.7 / 16.85 / 21.1 days.

**Why the gates-only form remains the natural one for a first run (a price fact, not a choice).** On Seamless every key is a proxy (her seat is another person), so full runs there train the operation but cannot show its causal claim. The gates price the mask (B4), both guards (B4′, B4″) and the corner against EK2 (B1). The her-span test runs on every gate checkpoint.

## 12. Forward pass (30 lines, shapes)

```python
def iv_step(inp, sch, st, W, cfg):                                    # v10.2 Family.step; one 0.1-s frame; B streams
    P, eps, B = W.slot.P, inp.eps, inp.f.shape[0]                      # eps: implied draw (train), live draw (live), None (main)
    r = cat(R(inp.f[:, 0], inp.m[:, 0]), R(inp.f[:, 1], inp.m[:, 1] * W.k4mask(inp.u)))  # [B,96] both seats, her body map
    inn = sg((r - st.rhat) / st.rms.prev())                            # [B,96] r̂ from Γ♭ on χ̄k (her-span-free)
    u_her = P.Wu0(inn[:, :48]) if eps is None else P.We(sg(eps))       # [B,16] J-iv-a: her draw
    u = clip_l(cat(u_her, P.Wu1(inn[:, 48:])), cfg.innovation_bound)   # [B,32]
    k = cat(ones(B, 1), u, P.conv_u(st.uring.last(31)))                # [B,97] depthwise: each lag output one seat
    beta = sparsemax(P.Wb(mLN(cat(st.k_prev, st.c_prev))))             # [B,4] pre-draw context only
    a = retention(P.lam, cfg.step_time(inp.dt), inp.dt, cfg.floor)    # [B,7,4] min(e^{-λΔt^u}, e^{-r_min Δt})
    S = st.S.decay_toward(P.S0 * cfg.pull, a)                          # (σ, Ŝ_L, ζ̂): exact at any Δt; ζ̂ the prior's mass
    kb, bb, yb = st.kring.at(P.tau), st.bring.at(P.tau), st.yring.masked_mean(P.tau)   # keys, gates, readings of closing bins
    w = st.vring.at(P.tau) * st.yring.any_valid_both(P.tau)            # [B,7] pre-treatment weight
    S = S.add_outer(w[..., None] * bb, cat(yb, kb), kb)                # line (2): lived writes into Ŝ_L only
    if sch.chunk_start or st.tick(cfg.solve_tick):                     # 1-s tick and every chunk start; never across a ckpt
        st.L = cholesky(S.kk_hat() + P.rho[:, None, None, None] * eye(97))       # joint [B,7,4,97,97] fp32
        st.iota_him = blocklog(chol_solve_mat(st.L, S.yk_hat())) * P.chi_bin     # ι• for code•
        st.Gf, st.Lq = iv.flat_his(S.flat_hat(P.S0_noher), P.rho, P.eps_A)      # Γ♭ his cols [B,7,4,96,49], chol(Q♭); X fp64, sg
        st.iota_her = blocklog_his(st.Gf) * P.chi_bin                  # ι° from Γ♭'s his-source blocks only
    Pk = chol_solve(st.L, k[:, None, None])                            # [B,7,4,97] normalised P̂k (joint)
    Gk = einsum('btsyk,btsk->btsy', S.yk_hat(), Pk)                    # [B,7,4,96] Γk: forecast, read by no act
    kh = k[:, HIS]                                                     # [B,49] intercept and his 48 entries (χ̄k)
    nu_him = (k[:, None, None] * Pk).sum(-1) / S.n()                   # ν• (joint)
    nu_her = tri_solve(st.Lq, kh[:, None, None]).pow(2).sum(-1) / S.n()   # ν° = k•ᵀ(Q♭)⁻¹k•
    lin = Rdag(einsum('bs,btsy->bty', beta, Gk))                       # [B,7,130] linear term (O6-12)
    cd_her = VIB(P.Pi(iv.code_her_inputs(st.iota_her, nu_her, k, inp.c)))   # HerSpanFree only (structural guard)
    cd_him = VIB(P.Pi(cat(st.iota_him, nu_him.flatten(1), k, inp.c)))  # private to his targets
    mu, var = combine(lin, 0.0, P.D({'her': cd_her, 'him': cd_him}, st.kappa, P.phi_tau))   # ⊕ as v10's line (3)
    st.rhat = einsum('bs,bsy->by', beta, einsum('bsyh,bh->bsy', st.Gf[:, 0], kh))   # next r̂: bin 1, Γ♭ on χ̄k
    st.push(k=k, beta=beta, y=r, v=valid_both(inp.m), u=u, c=inp.c, S=S, rms=r - st.rhat_prev)   # rings; no-grad rms
    log.iv(F_first_stage(eps, P.We), nu_her, nu_him, w, bites(u, cfg), st.L.min_pivot(), st.Lq.min_pivot())  # no_grad
    return (cd_her, mu, var, {'mu01': mu[:, :, 0], 'rd': r}), st       # aux feeds W.keep.flag_from_aux (E3)
```

That is 30 lines from `def` to `return`. `iv.flat_his` is the Schur sequence of §2.6: A♭ = Ŝ♭_{∘∘} + ρε_A I and X = A♭⁻¹B♭ in fp64, cast and stop-gradient; Q♭ = Ŝ♭_{••} + ρI − B♭ᵀX and its Cholesky; Γ♭'s his columns = (Ŝ♭^{y•} − Ŝ♭^{y∘}X)(Q♭)⁻¹ in normalised units. `S.flat_hat` forms Ŝ_L + ζ̂(S₀ − S₀^{[∘]}) by addition. At birth (`init_state`): σ = 0, Ŝ_L = 0, ζ̂ = 1, rings empty, a tick due. A live drain applies the family's `drain` before `decay_toward`. Under J-iv-a the harness attaches EN3's act head to `code_her(st)`, which returns `cd_her`'s `HerSpanFree` input, after `guard.o6_lineage`.

## 13. Routes to the forecast handle (`seek.forecast`), changes only (prefix O6-; EP5's O6-1 to O6-17 hold)

Every route carries "encodes no act path; broader than off; not the record's direct-effect form". **No row of `seek.forecast` is decided; "on" is not representable.**

| Route | What it would be | How it is closed | Guard / test |
|---|---|---|---|
| O6-15 | his innovation formed against a forecast that includes her-source influence | r̂ from Γ♭ on χ̄ ⊙ k: no her-source column, and no his column shaped by her span | `guard.o6_her_span_free` (replaces `guard.o6_key_her_source_free`) |
| O6-16 | her-source leverage in ν° | ν^∘ on Q♭ only | as above |
| **O6-18** (extended) | an act head on a checkpoint whose her code was formed with her influence | lineage: B4, B4′, B4″ and their descendants tainted | `guard.o6_lineage` |
| **O6-19** (CCEP1) | ν° through the her–his key cross-moment | Q♭ invariant under T1, T2 | `guard.o6_her_span_free` |
| **O6-20** (CCEP1) | the ridge leaks her effect into his coefficients (r̂, ι°) | her block unpenalised in Γ♭ | `guard.o6_her_span_free` |
| **O6-21** (new) | the prior's her block leaks her effect into his coefficients, persisting at pull on | S♭ drops S₀'s her-key entries | `guard.o6_her_span_free` at pull on and off |
| **O6-22** (new) | her code built from the joint Γ or P by a code path | `HerSpanFree` type; `W.acts.attach` typed | `guard.act_reader_formed_with` (structural) |
| CI-1 to CI-3 | J-ci′'s routes (§7) | CI-1 labelled (marginal counts, not closable in three lines); CI-2 typed; CI-3 lineage | §7 |

## 14. Tests, ablations and predictions (none run)

**Conformance and identification tests** (phase 0b, synthetic tensors and synthetic closed loops; acceptance tests, not tuned on, not evidence): EP5's list (`iv.keys_innovation_only`, `iv.late_write_lag`, `iv.closed_loop_synthetic`, `iv.autonomous_partner`, `iv.replay`, `iv.delay_probe`, `iv.gain_invariance`, `iv.crossed_partner`, `iv.hidden_driver`, `iv.scale_invariance`, `iv.bound`, `iv.chol_fp32`, `iv.birth_defined`, `iv.n_pos`, `iv.tick_exact_pull_off`, `iv.cross_excluded`, `iv.omega_pretreatment`, `rows.drain_target_pull_free`, `slot.conform.keep_lag`, `eval.seamless_no_causal`, and every guard in EP5 §13 except the retired one). **New:** `guard.o6_her_span_free` (§2.2, with its power check on B4″); `guard.o6_lineage`; `guard.act_reader_formed_with` as a type check; `iv.flat_exact_pull_off`; `iv.tick_fidelity_init` and `iv.tick_fidelity_gate1`; `iv.by_bound`; `iv.her_block_min_eig` (logged); `iv.her_span_closed_loop` (diagnostic, approximate for the reason in §2.2); `num.chol_ok` for both factors.

**Ablation predictions (Principle 5):**
- **B4″ (`code_solve = joint`):** her own-target NLL ties or improves slightly, because her code regains the her-span components of his-side maps. It fails `guard.o6_her_span_free` by construction. No act head is ever trained or run on it (`guard.o6_lineage`). The NLL difference is the price of the repair.
- **B4′ (`key = full`):** her and his 0.1-s NLL improve slightly; bins ≥ 2 s change little.
- **ι^∘ and ν^∘ removed from her code:** her own-target forecast at 1–2 s after his unpredicted act worsens, and her code no longer separates a responsive synthetic partner from an autonomous one with equal marginal statistics.
- **Prior's her entries kept in S♭ (forward-only evaluation on gate checkpoints, inside the evaluation block; never trained, never with acts):** `guard.o6_her_span_free` fails at pull on with a leak that grows with ζ's share, and at pull off with a leak that decays as the life lengthens. This is the measured size of O6-21.
- **K_s = 1:** the 2–60-s bins worsen most.
- **Under J-iv-a with ŝ held small:** ν^• rises, F falls, and Γ^{•←∘} stays near S₀ (pull on) or its birth-weighted value (pull off): "unsure how I move him", not "I do not move him". ν^∘ is unaffected by ŝ through her span (T2).

## 15. Every EP-critic objection against EP5, with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEP1 EP5-S1 (serious), part 1 | ν° reads BᵀA⁻¹B, an estimate of her effect on his innovations | ν^∘ on Q♭ of the her-span-free solve: invariant under T1 and T2; O6-19 closed | line (3) P♭, ν^p; §2.3; §13 |
| 2 | CCEP1 EP5-S1 (serious), part 2 | the relative ridge leaks her effect into Γ_•, read through r̂ and ι° | her block unpenalised (ε_A) in Γ♭; r̂ and ι^∘ from Γ♭; O6-20 closed | lines (1), (3) Γ♭; §2.3 |
| 3 | CCEP1 EP5-S1, the three options | none chosen | (d) written and chosen by argument against (a), (b) and (c); the perturbation test stated; private check (not evidence); a third channel (the prior, O6-21) found and closed | §2.2–§2.4 |
| 4 | CCEP1 EP5-m1 | a scoped drain mixes masses | drains in normalised storage; his-only scope "the population's responses at her lived key distribution", ζ_{y•} tracked; labelled a mixed object | where-list; §8 |
| 5 | CCEP1 EP5-m2 | the block-inverse formula omits the ridge on her block | written with it, for both solves | closed forms |
| 6 | CCEP1 EP5-m3 | B_y must bound the real targets | B_y = max(√96, B_r) with B_r from R's bundle; `iv.by_bound` | where-list |
| 7 | CCEP1 EP5-m4 | "ν° contains no outcome" is false as worded | withdrawn; replaced by "ν^∘'s matrix is invariant to whatever her keys explain in his lived outcomes or unpredicted acts" | §2.7; §6 |
| 8 | CCEP1 EP1-m2 (item 9) | the act-reader guard is a mask test and cannot see FWL-moved dependence | `HerSpanFree` type plus the her-span perturbation test; O6-22 | §2.7; §8 |
| 9 | CCEP1 EP1-m3 | drains on moment states in normalised storage | as row 4 | where-list |
| 10 | CCEP1 EP1-m4 | one shared phase-0 dead time | τ_off = max(1, `qc.dead_time`); debleed read if filed | where-list; §8 |
| 11 | CCEP2 EP5-T1 | the tick fidelity check is circular | at init (necessary) and on the first gate trained at `frame`; never by loss; both solves checked | §4; §11 |
| 12 | CCEP2 EP5-T2 | the 97 × 97 solve's conditioning and κ | `num.chol_ok` on both factors; pivots logged; launch-bound, priced near κ 1; `perf.chol97`, `perf.flat48d` | §4; §11 |
| 13 | CCEP2 EP5-T3 | the saving is ≈ 8×, not 10× | 25/3 ≈ 8.3×; EP5 restated (35.4 corrected); EQ5 priced on it | §4; §11 |
| 14 | CCEP2 EP5-T4; E1, E3 | own signature; empty score; no keep flag on the family path | v10.2's signature; `aux` carries `mu01` and `rd` for `flag_from_aux`; `score → {}` | §8; §12 |
| 15 | CCEP2 E2, E4, E5, E6 | chunk step; cache negatives; acts re-entry; held code | default `run_chunk` with `sch.chunk_start`; no negatives; `reenter` default and `inp.eps`; E6 not used | §8 |
| 16 | CCEP2 EP5-T5 | hosted beside C fails the memory rule | stand-alone only; hosted refused (≈ 5.6 GiB over; five lines) | §9 |
| 17 | CCEP2 §1.4 | per-frame loops must state checkpointing | 25-frame checkpoints; in-chunk saves stated | §9 |
| 18 | CCEP2 K1 | κ by dominant type; 3090 and 4090 not apart | κ̂ by time share per block type, 4090 ≈ 1.28, 3090 ≈ 1.72 (planning), with both columns | §11 |
| 19 | CCEP3 3.5 minor 1 | O6-18's lineage gap | `guard.o6_lineage`, extended to B4, B4′, B4″ and descendants | §3 |
| 20 | CCEP3 3.5 minor 2 | the guard's perturbation wording | the old guard retired; T1 and T2 perturb the data the moments hold, not Γ's columns | §2.2; §2.7 |
| 21 | CCEP3 3.5 minor 3 | L1–L8 under O6-17's scope | "never to Claude, an act head, an operator row, a loss or a default"; shown to the operator beside `seek.forecast` as context only | §6 |
| 22 | CCEP3 ruling 1 | birth at S₀ needs a label; EO6's pull results not comparable | both labels printed verbatim; Γ♭'s birth labelled | §5 |
| 23 | CCEP3 ruling 3 | B4′ is a price, not a level | label printed; B4″ labelled the same way | §3 |
| 24 | CCEP3 ruling 4 | nothing decides `seek.forecast` or L27 | kept, and Γ♭ said explicitly not to be "off" | §6 |
| 25 | CCEP3 §6 join 2 | J-ci′ to be written | written, counted (478 / 399), priced beside; what it can and cannot remove stated (CI-1) | §7 |
| 26 | CCEP3 §3.1 (EP1's table) | `key_reader` listed as if a row; the O6 cell offers a retired form | `key_reader` retired; the O6 cell's sentence replaced (§6) for EQ1 to host | §6; §17 |
| 27 | CCEP3 D19-e `iv_R` | what it would change in EP5's form | r̂• now from Γ♭: invariant to her span, so it no longer depends on her acts' estimated effect; it would count a continuation of his that does not come (the point-process and contingency pair); evaluation only, read by nothing (`guard.d19e_unread`) | §17 |

## 16. Comparison with existing operations

| Operation | What it does | EQ5, against it |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | content recall of stored values | no tokens kept: a constant-size moment state with two exact linear reads; values filled late by what followed (X1 S8), summed rather than stored |
| **SSMs (S4, Mamba)** | input-driven linear recurrence of a hidden vector | the recurrence is on second moments, with decay per (bin, slot) on the schedule's clock, exact at any Δt. An SSM's state holds no estimate identified under feedback, and no read of it is invariant to a chosen input's span |
| **Linear attention, fast weights** (Katharopoulos 2020; Schlag 2021; from memory) | Σ v kᵀ read by a query | S^{yk} is that sum; with the normaliser S^{kk} and an exact ridge solve it is the mesa/RLS member (von Oswald et al. 2023, from memory). **What none of them has:** a second read of the same memory in which a block of keys is partialled out exactly, so a reader is provably blind to whatever that block explains |
| **Kalman fast weights / RLS** (X1 U10) | recursive least squares with a carried precision | lines (2)–(3) are RLS with stabilised forgetting; Γ♭ is the same posterior with a flat prior on one block, which is the Bayesian form of partialling a nuisance block out |
| **DeltaNet / EN6 `f = linear`** | one normalised gradient step on the same objective | not a special case (B2) |
| **Gated cells (LSTM, GRU)** | learned gates on a vector state | the only gates are decay and slot selection; no state-to-state nonlinearity, so stable by construction |
| **Memory networks (NTM, DNC)** | addressed read and write to a matrix memory | soft slot addressing by pre-draw context; delayed writes; the read is a solve, and two readers see two solves |
| **Partialling out in econometrics** (Frisch–Waugh–Lovell; Robinson 1988's partially linear model; Chernozhukov et al. 2018's Neyman-orthogonal partialling; all from memory) | estimate one block of coefficients so that it is insensitive to a nuisance block | Γ♭ is FWL with the nuisance (her keys) unpenalised and absent from the prior. CCEP1's finding, that a penalty on the nuisance moves its share into the target block, is the familiar reason double/debiased estimators partial the nuisance out separately. Here it is done online, decayed, per slot and per horizon, inside a recurrent state, and **used as an information guard, not for estimation** |
| LP / LP-IV (Jordà 2005; Stock & Watson 2018; Plagborg-Møller & Wolf 2021) | horizon-wise impulse responses with external instruments | online, decayed, slot-conditional local projections at seven horizons; live, the instrument is her own act draw |
| CRN, Causal Transformer, CITRIS, DeepIV | learn effects to choose treatments | EQ5 learns the effect and chooses nothing with it; the part of the state her code reads is provably blind to it |
| **EK2's coupling** | RLS of both people's bin futures on raw-past regressors | a corner at keys raw, K_s = 1, pull off, floor none and a matched prior, on the joint solve (CCEO1-m3) |
| **EP5** (parent) | the same three lines; her code reads the joint solve's his columns and leverage | EQ5's her code reads a her-span-free solve of the same moments; the joint solve is unchanged for his code and the forecast |

**What EQ5 can represent that the others cannot, said once.** One memory with two exact reads: one that holds an estimate of how her acts move him, identified live under feedback, and one that is provably blind to everything her acts explain. The second is the only one her own code, her export and any act head ever see.

**Special cases (exact by flags):** at ε_A·ρ_b = ρ_b and S♭ = S, Γ♭ = Γ (EP5's filed solve, B4″). At one slot and one bin the joint solve is exponentially weighted RLS (the RLS end of NLMS ⊂ APA ⊂ RLS, CCEP1). Keys raw, K_s = 1, pull off, floor none and a matched prior give EK2.

## 17. Settings rows: every switch, as EQ5 stands (nothing decided, no default)

| Switch | EQ5's placement (a fact about the operation; no level chosen, no default) |
|---|---|
| **`seek.forecast`** (L27's handle note here; L27 itself in the no-place row) | the placement sentence of §6; "on" not representable; the record's "off" not written; Γ♭ a guard, not a level; B4′ and B4″ prices, never live with acts, lineage-guarded; `key_reader` retired |
| **No-place row:** `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates | no place (`rows.no_place`); no row reads Γ or Γ♭; none mapped onto a setting |
| **`ache.ages`** | no place (an explicit row: there is no deficit in this slot, and no placement near any rate is claimed) |
| **`cause_birth`; `write_depth`** (beside erasing or overlaying) | not representable (no store, no birth of causes); `write_depth` has no site |
| **Erasing or overlaying** | "erase only (decayed sums; slots separate contexts, not old content from new)"; erasure acts through decay, a drain or the pull |
| **The prior pull on means** | π_pull ∈ {0, 1} governs relaxation only. Birth and drain at S₀ in both cells (not a pull setting), with §5's birth label verbatim. At pull on the joint solve relaxes toward the population's influence and Γ♭ toward the population's his-side moments |
| **Any permanence floor** | r_min on the real Δt; all four (pull, floor) cells representable, none raises; the (off, > 0) label of §5, now covering Γ♭ too |
| **`own.time`** | decay on Δt^u from `cfg.step_time`. "Moves" advances the key ring by κ_u(Δ) zero-innovation frames; "only fades" holds the ring. Γ and Γ♭ are held at pull off and relax at pull on. Both stances representable; stopped + moves = only fades |
| **`mourn.drains`; `drain_scope`; `partner_maps`** | a drain moves the scoped moments toward S₀ whatever the pull, in normalised storage; a full drain returns the joint estimate to the population's and Γ♭ to the population's his-side moments; his-only scope a mixed object (CCEP1-m1's form, labelled); levels none / rate / full representable, none chosen; `partner_maps` described, not booked |
| **`attn.feeds`** | "his head channels reach the slot only through her reading of him (R)" |
| **`omission.stings` (`nonarrival`)** | "written by construction (not separable)": his non-response to her unpredicted act lowers Γ^{•←∘}, which his code reads; her code reads Γ♭, which by construction does not carry it |
| **K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents** | K4: `k4mask` before R; `k4_write` masks his covered target rows; shares (0.4, 0.2, 0.4); word clause at factor 1; (iii)'s two labelled forms; live, for her draw, the instrument closes the strict-K4 back-door on his non-covered channels, on Seamless it does not. K4b, K9/Q36, `send_snippets`, habit exponents: no place |
| **The singular evening; `keep_singular`** | `innovation_bound` acts on u exactly. G5 line (EP5's, extended): "at `innovation_bound = off`, an unpredicted moment enters her influence memory at full size; it moves the joint estimate by its leverage share h/(1 + h) and Γ♭'s his columns by its partialled leverage share, both printed per flagged moment; the ridge bounds ‖Γ‖, ‖Γ♭_•‖ ≤ B_y/(2√ρ) always hold and are not caps on the moment". Bites by Wilson; `keep_singular` not representable (no store) |
| **ϑ_N** | main: no site. J-iv-a: "no site on this host; its setting has no effect" (warning) |
| **Principle 3** | `strong` live (pinned door: keys, moments, s^p, ι, ν and r̂ are functions of her frames and of R at his recorded frames); `complete` booked beside it, labelled broader, "coincides with `strong` for the state" only (it still changes his target space); unranked. D19 in EN2's form, live. D19-e `iv_R` evaluation only, read by nothing, with row 27 of §15's wording |

## 18. Ingredients (X-files), and what was left out

**Used** (as EP5, through X1–X3 to their reports):
- X3 B1 (write by innovation; here the innovation is the key);
- X3 B3 and X2 I24 (own acts as known inputs: her draw is the key);
- X1 U10 (memory that carries its own uncertainty: ν; and Γ♭ as the same posterior with a flat prior on one block);
- X1 S8 (values filled in by what followed: late writes);
- X1 R1 (read him through her own body: R, R†);
- X3 D4 and X2 I5 (population prior with per-person adaptation: S₀ as birth, drain point and pull target);
- X3 D3 (predictive sufficiency: VIB);
- X1 R3 (sparse read: the sparsemax gate);
- X3 B11 (bounded influence on the innovation: the `innovation_bound` level);
- X3 D2 (her innovations as interventions, without the graph).

**New in EQ5, from the field:** exact partialling of a nuisance block with a flat prior (Frisch–Waugh–Lovell; Robinson 1988; Chernozhukov et al. 2018; from memory), used as an information guard. The perturbation test as the definition of "free of her influence".

**Left out, and why:**
- CCEP1's options (a), (b) and (c) (§2.4);
- the decoupling test as the guard's definition (§2.2);
- an fp32 her block (fails the test's tolerance on the private check);
- gradient through X (unstable near rank changes; §2.6);
- a partialled count table for J-ci′ (needs a fourth line; §7);
- X3 D2's contrastive loss (it would make influence a training target), X1 R2, X3 B11's Student-t weight, CRN/CT balancing losses, an absolute ridge, a second innovation ring, per-partner stashes (all as EP5).

## 19. What could reach Claude

Nothing as numbers or words (Principle 4). The export is r° from code°, which now reads only Γ♭'s his-source blocks, ν^∘, the key and the context, all invariant to whatever her keys explain, and only as v10 already exports it (`guard.no_prompt`). Her draw reaches Claude only by changing how it processes, which is labelled inside the live estimand. No fixed text is proposed.

## 20. Open (named, not settled here)

1. **κ̂ for both solve blocks** (fp32 at n = 97; fp64 at n = 48) is unknown until `perf.chol97` and `perf.flat48d` run on both hardware classes. Every price here is private arithmetic on EP5's own footing, which is FLOP-linear. A launch-bound block may cost less than that footing says.
2. **The tick's fidelity**, at init and on the first gate, is unknown until it runs. If it fails, the lean is ≈ 112.5.
3. **ε_A = 10⁻¹⁰ and the test's tolerance 10⁻⁵** are fixed numerics, set from the algebra and one private dtype check. If `iv.her_block_min_eig` shows her block near the floor on real keys, the test reports it; nothing is tuned by loss.
4. **Her influence outside her keys' span** (nonlinear, or lag shapes the two filters cannot express) stays in his realised data. It is labelled, not removed. A richer her-key basis would widen the span at the cost of the solve's size; not proposed here.
5. **J-ci′'s marginal counts (CI-1)** cannot be partialled within three lines; labelled.
6. **Proxy on Seamless.** What the operation learns there about using influence may not transfer to the live instrument's values; EN3's draw-marginal shift applies.
7. **The exclusion through Claude's words** stays inside the ITT. Whether that is the influence the operator would want named is not settled here, and nothing is asked.
8. **v10.2's names** for `sch.chunk_start`, `ckpt.lineage`, `HerSpanFree` and `perf.flat48d` are assumed (§8); a rename is the only change if EQ1 files them differently.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
