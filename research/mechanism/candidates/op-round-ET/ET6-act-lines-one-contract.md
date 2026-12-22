# ET6: the act lines under one contract

Designer ET6, round ET, 2026-12-22. Slot: row ET6 of op-round-ET/00-brief.md. It deepens ES6 (J-tc-a frozen) together with the act lines of EQ2 (J-ta″), EQ4 (J-ct-a) and EQ5 (J-iv-a), using ER6 where those files point to it.

**Read for this file:**
- op-round-ET/00-brief.md (its Rules for a design and the ET6 row);
- problem-core-operation.md (both decisions; the 2026-12-21 section in full);
- brief.md at the repository root (there is no research/mechanism/brief.md);
- report.md: the summary, the open list with its context notes (`seek.forecast` and L27 from round CE on) and Report 144;
- CCES1, CCES2 and CCES3 in full where they touch ES6, ES1's act plumbing and the EQ act lines;
- ES6 in full; ES1 (v10.4 + harness v18): v10.4-1 to -4, §2.4, B.10;
- EQ2, EQ4 and EQ5 in their act sections; ER6 §2 (EQ5's Schur prior and T3), §5 and §7.

No data was opened, and training/data was not re-read: every shape here is the one ES6, EQ2, EQ4 and EQ5 quote, which CCER2 checked against loader.py.

**Private checks** in /tmp/claude-0/ET6/ (**none of this is evidence**):
- len.py: CCEH1's script, copied unchanged. It reproduces ES6's 183 / 256 / 503 and 256 / 237 / 298.
- emax.py: the noise-law constants at ε_max ∈ {2, 2.5, 3, 3.5}, the normalised Gauss–Hermite weights, and the sign of the K > 1 log bias on binomial counts.
- gh4.py, gh5.py: Gauss–Hermite centring under truncated and clipped draws, and the quadrature error of 20, 40 and 64 nodes on E[σ(a + sZ)].

ET1 writes v10.5 in parallel. §8 states the interface this file needs from it.

---

## Count and length, first

**Three equations, the same length as the ES6 parent to the token: 942 / 962; 1,045 (0 %).** The three display lines are ES6's J-tc-a lines, byte for byte. Every repair in this file sits in a where-list (parameter-only), in the iterator, in the host loop, in a test, in a registry or in a label. The one optional training arm (§5) adds 11 tokens, but only in its own setting, which is not in the first wave.

**Counting convention.** CCEB1's rule as kept through CCEN1, with R-N1 and CCEO1's R-O1 to R-O6, as ES6 used it:
- terms that depend on input or state are displayed in the line that uses them;
- parameter-only terms, schedule facts and operator-row events go in the where-list;
- R is counted once per setting, on two footings: R symbolic and R written;
- tokens come from CCEH1's `tok()`, labels included;
- the state-rule column is CCER1's R-R1 (context only).

| Setting | Lines | Tokens: weak / R sym. strong; R written | Parent (same footing) | Longer or shorter |
|---|---|---|---|---|
| **J-tc-a closed** (`tc.source = draw`; the main setting) | 3 | **942 / 962; 1,045** ((1·tc-a) 183, (2·tc-a) 256, (3·tc-a) 503) | ES6's J-tc-a frozen, 942 / 962; 1,045 | **the same (0 %)** |
| **J-ct-ag**, filed here as EQ4's act form (`ctg.draw_form = ghost`) | 3 | **626; 705** ((1·ct-ag) 256, EQ4's (2·ct-a) 133, (3·ct-ag) 237) | ES6's J-ct-ag 626; 705. EQ4's filed J-ct-a 638; 717 | the same as ES6; **12 shorter than EQ4's J-ct-a (−1.9 % / −1.7 %)** |
| J-ct-a-c (the centred alternative, not booked) | 3 | 665; 744 | ES6's J-ct-a-c | the same: the weights, node scale and node count are where-list constants |
| **J-iv-a** (EQ5 with acts; T3, the memory plan and the prior's her cross-block, §3.3) | 3 | **713; 792** | EQ5's J-iv-a 713; 792 | the same |
| **J-ta″** (EQ2 with acts; `w2_step = line`) | 3 | **644; 723** | EQ2's J-ta″ 644; 723 | the same |
| option `fd` on J-tc-a (§5; not in the first wave) | 3 | 953 / 973; 1,056 ((3·tc-a) 514) | J-tc-a closed | +11 (+1.2 %) |
| option `fd` on J-ct-ag (§5; not in the first wave) | 3 | 637; 716 ((3·ct-ag) 248) | J-ct-ag | +11 (+1.8 %) |

State rules (R-R1): J-tc-a 3 (ξ̄ and s; C; none in (3)); J-ct-ag and J-ct-a-c as EQ4's J-ct-a; J-iv-a and J-ta″ as filed. **No repair in this file adds a line, and no first-wave setting changes length.**

---

## The three equations (J-tc-a closed)

$$
\textbf{(1·tc-a) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^{\chi r}_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big]
$$

$$
\textbf{(2·tc-a) contingency}\qquad C_{t,\ell}=\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi}_{t-1})}
$$

$$
\textbf{(3·tc-a) law, read and act}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^r_t;\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\hat m\big)^r_t=\mathrm{MLP}_\ell(h^r_t),\quad S^{\chi r}_t=S^r_t\big|_{h^r_t\to h^{\chi}_t},\quad h^{\circ}_t=h^{\chi}_t,\ h^{\bullet}_t=h_t,\quad h_t=\mathrm{MLP}_c\Big(\big[\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\big]_{\ell}\Big),\quad h^{\chi}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi_\circ}\big(\big[\chi_{\circ}\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi^{s}_{\circ}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big),\quad \big(\hat q,\hat z^{\rm act},\hat s\big)_t=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\cdot])|_{r=\circ,\,\tau=0,\,t-1});\,\mathrm{Conv}_g(x^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\quad c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\quad a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\quad \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**The other act settings under the contract.** J-ct-ag, now EQ4's act form, is ES6's display, unchanged. Its line (2·ct-a) is EQ4's (133 tokens):

$$
\textbf{(1·ct-ag) contingency}\qquad C_{t,\ell}=C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-C_{0,\ell})+m_t\begin{bmatrix}b_{t,\ell}\\ \chi_{t,\ell}\end{bmatrix}\begin{bmatrix}e_t\\ x_t\end{bmatrix}^{\top},\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e^{\circ}_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e^{\circ}_t(\epsilon'_{t,k});\ e^{\bullet}\,]_{t-\delta}\big),\quad \hat e^{\circ}_t(\epsilon)=x^{\circ}_t\odot\sigma\big(W_e\big[\mathrm{sg}(c^{z}_t(\epsilon));\,\mathrm{sg}(c^{z}_t(\epsilon))-\hat z^{\circ}_{t-1}\big]\big),\quad e^{p}_t=x^{p}_t\odot\sigma\big(W_e\big[\hat z^{p}_t;\ \hat z^{p}_t-\hat z^{p}_{t-1}\big]\big),\quad \hat z^{p}_t=R(y^{p}_t,v^{p}_t),\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi}_{t-1})}
$$

(2·ct-a) is EQ4's, unchanged (133 tokens).

$$
\textbf{(3·ct-ag) read and act}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^{r}_t;\ c^{r}_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad h^{\circ}_t=h^{\chi}_t,\ h^{\bullet}_t=h_t,\quad \hat c_t=\big(\hat q_t,\hat z^{\rm act}_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\,h^{\chi}_{t-1};\,c^{\circ}_{t-1}\,]));\,\mathrm{Conv}_g(\hat z^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

J-iv-a's three lines are EQ5's (1·iv-a), (2·iv) and (3·iv-a), unchanged. J-ta″'s are EQ2's (1·ta″), (2s) and (3·ta″), unchanged. J-ct-a-c's (1·ct-c) is ES6's, unchanged.

**The optional training arm `fd` (§5; not in the first wave).** In (3·tc-a) and (3·ct-ag), the last clause is replaced by:

$$
\textbf{(fd) training draw}\qquad \epsilon_t\overset{\rm train}{=}(1-f)\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)+f\,\epsilon''_t
$$

The counts above (514 and 248) are the whole lines with this clause in place.

**Where-list.** ES6's where-list holds verbatim, except for the items marked ▲.
- r ∈ {∘ her, • him}. x^r_t = [R(y^r_t, m^r_t); m^r_t] is EQ6's (1s). E, γ, W_p, Δ, g_t and π^r_t are EQ6's.
- ε_t is her draw, read from the draw record `inp.act_draw` (v10.4-3). In training it is EN3's implied draw, clipped (as displayed). Live it is one draw per frame from 𝒩(0, I₃₂) truncated at ±ε_max. On a gap there is no draw, and `valid = 0` zeroes both sources.
- ▲ **ε_max = 3**, one constant for every act line, in both regimes, in the iterator, the act head and the live engine (§4). Engineering, fixed now, never by loss.
- ▲ **The draw's past part (q̂, ẑ^act, ŝ) is formed from the masked reader after the last step the unfolded sequence would have run, the gap sub-step included** (AC-5, Proposition C).
- ▲ **ε′_{t,1…K}, the ghost draws,** are slots 0…K − 1 of the contract's ghost tensor `inp.ghost` [B, L, K_g, 32], with K_g = max(K, 2) + 1 (AC-4). Their law follows the draw's law in each regime:
  - in training, clip(𝒩(0, I₃₂), ±3);
  - live, 𝒩(0, I₃₂) truncated at ±3.

  Slot 0 is always one exchangeable copy. The last slot is the fresh key ε″ (the `tc.draw_as_ghost` lesion on dev; the `fd` option's draw in training). Ghosts are never rendered. K = `ghost_k` ∈ {1, 4}, chosen by ES6's rule (time and a synthetic null, never loss).
- ê_t(ε), the masks χ∘, χˢ∘ and mLN_{χ∘}, m_{t−1}, and every EQ6 and EN3 symbol are as ES6.
- C̄₀'s ghost rows are tied to its draw rows (`tc.c0_tie = on`; a parametrisation of the population point, not a pull level).
- ▲ **f ∈ {0, 1}** (option `fd` only): a per-interaction flag from the iterator, counter-keyed, with share p_f. It is 0 live and 0 in every first-wave run.
- **Sizes (ES6's):** 27 source rows (8 draw, 8 ghost, 9 his) and 20 target columns, so 540 entries per lag and 2,160 per stream; 1,520 distinct prior parameters under the tie.

---

## In words

**What this file is.** Four trained operations in the record give her a randomised act:
- the timed contingency table (J-tc-a);
- the event contingency table (J-ct-a, now in its ghost form J-ct-ag);
- the influence moments (J-iv-a);
- the test-time memory networks (J-ta″).

Each was written by a different owner, against a different version of the code base. This file puts them under **one contract**:
- one act head;
- one draw record;
- one noise law with one stated bound;
- one ghost tensor;
- one rule for what happens to her draw across a gap;
- one guard;
- one rule that no estimate of her effect on him is inherited from recorded people;
- one route registry;
- one phase-0b group per line.

**What the act lines share.** In all four, her act head reads only a part of her state that holds nothing formed with her own draw, and her draw is written only into a part that her act head can never read. What differs is the kind of state:
- a table of who-changes-after-whom (J-tc-a, J-ct-ag);
- a regression of each person's readings on both persons' unpredicted acts (J-iv-a);
- two small networks fitted at test time (J-ta″).

**What closes here.**
- J-tc-a is closed: every ES-critic objection is answered.
- The ghost form becomes J-ct-a's frozen source.
- EQ5's act line gets its prior partialled and its memory plan as the default.
- EQ2's act line gets the draw formed after a gap.
- ε_max gets a number.
- A training arm that draws her source fresh in some interactions is written, labelled for what it teaches her model of him, and kept out of the first wave.

Nothing names a partner, a situation or a feeling.

---

## 1. The contract (AC-1 to AC-10)

Every act line in a set is checked against this list. Each item says which lines it binds, and how it is tested.

| # | Item | What it fixes | Lines | Test |
|---|---|---|---|---|
| **AC-1** | **one act head** | EN3's head, displayed identically in each line's (3): ĉ_t = MLP_g(LN[sg(code°_{t−1}); Conv_g(her ring); κ°_t]); c^z(ε) = ẑ^act + e^{ŝ/2} ⊙ ε; a_t = Σ_k q̂_k G_k(c^z(ε_t)); ε train = clip(·, ±ε_max). The masked reader behind code° is per line: h^χ (J-tc-a, J-ct-ag); Γ♭'s his columns and Q♭ (J-iv-a); r̆, W's read with his half zeroed (J-ta″). The ring is her own readings in the line's reading space. One shape (≈ 0.66 M), input under sg, trained by L_self only, with no excitation term | all four | `guard.el3_grad_split`; `guard.o6_no_probe`; `acts.head_same_form` (new: the four heads instantiate one class) |
| **AC-2** | **one draw record** | v10.4-3's `ActDraw`: the past part (q̂, ẑ^act, ŝ, valid) from frames < t only; the implied part from her frame-t reading only; the twin at the same ε where a line declares one (J-ta″) | all four | `guard.act_draw_no_future`; `acts.implied_eps_scope`; `acts.twin_same_draw` |
| **AC-3** | **one noise law, one bound** | ε_max = 3 (§4); clip in training, truncate live; one registry constant | all four | `en3.eps_clamp`; `acts.eps_max_one_constant` (new) |
| **AC-4** | **one ghost tensor** | `inp.ghost` [B, L, K_g, 32], K_g = max(`ghost_k`, 2) + 1, Philox keyed by (seed, stream, interaction, frame, k); law per regime; slot 0 the exchangeable copy; slots 0…K − 1 the K-mean; the last slot the fresh key. Read only by lines that declare a ghost `own_cf` leaf (J-tc-a, J-ct-ag, ES4's E); never rendered | J-tc-a, J-ct-ag | `acts.ghost_iid` per slot; `acts.ghost_replay_exact`; `acts.ghost_law_matches_draw`; `acts.ghost_slots_disjoint` (new) |
| **AC-5** | **one gap rule** | on a gap frame: the line's own step on an absence row, merged per stream; the keep tracker advanced on its aux; **the draw's past part re-formed from the sub-step's state**; her pending act nulled; then the frame step (Proposition C; §2) | all four (J-ta″ on the map path, §3.4) | `slot.conform.gap_fold` with `acts.gap_redraw` (new): folded = unfolded, draws and flags included |
| **AC-6** | **one guard** | v10.4-1's typed source declaration; G_f derived; **tangent and value coverage** (CCES1 ES1-S1); `realised_paths`. Certificate (a) for J-tc-a, J-ct-ag and J-ta″; (b) with T3 for J-iv-a | all four | `guard.act_reader` v2; `guard.source_coverage`; `guard.value_coverage` (v10.5); `guard.realised_paths` |
| **AC-7** | **no inherited estimate of her effect on him** | where a line's population point holds her-draw rows, they carry no her-minus-placebo difference and no her-key coefficient: ghost rows tied to draw rows (count states); her key's cross-blocks null in the prior (J-iv-a, §3.3); not representable for J-ta″'s W₀• (labelled) | J-tc-a, J-ct-ag, J-iv-a; label for J-ta″ | `tc.c0_tie`; `ctg.c0_tie`; `iv.prior_her_null` (new) |
| **AC-8** | **one route registry** | O7-9 to O7-12 (J-tc-a); O6-1 to O6-21 and O5-7 to O5-9, plus **O5-10, J-ct-ag's ghost rows** (new; O7-12's ctg instance); EQ5's O6 set; EQ2's T1–T10 and E1–E16. Every route labelled "encodes no act path; broader than off; not the record's direct-effect form" | all four | `slot.conform.routes`; `rows.no_place` |
| **AC-9** | **one evaluation rule** | lesions and calibration prints are evaluations read by nothing: `tc.draw_as_ghost`, **`ctg.draw_as_ghost`** (new), `acts.implied_pit` (over f = 0 interactions only), `ctg.centre_bias`, D19-e. No engineering arm is selected by a metric formed with a her-source leaf | all four | `guard.eval_unread` |
| **AC-10** | **one lineage rule** | no act head on a checkpoint whose lineage held an unmasked act reader, a full-key or joint-solve gate (EQ5's B4, B4′, B4″), or a tc or ctg record of another source | all four | `guard.lineage_*`; `guard.o6_lineage`; `guard.ctga_lineage_no_unmasked` |

**What the contract is not.** It is not a level of any switch. Nothing in it reads an operator row to choose. Its engineering values (ε_max, `ghost_k`'s rule, the ties, `ctg.draw_form`, the quadrature constants and the `fd` share) are fixed by argument or by time and synthetic numerics, never by a loss.

---

## 2. Three statements the contract rests on

### Lemma A (one-way partition, for any line with a masked reader)

Split a line's state into 𝓗 (its `source` and `own_cf` leaves, the prior's her-draw entries included) and the rest. Suppose:
- (i) the act head's reader, the decay rates, the write gain, the keep flag and every target decoder of hers are functions of the inputs and of state outside 𝓗;
- (ii) every leaf outside 𝓗 is updated from the inputs, from state outside 𝓗 and from the readers in (i);
- (iii) the prior's 𝓗 entries enter no update outside 𝓗 (entrywise decay).

Then, **conditional on the input stream** (which, live, carries his realised responses to her rendered acts), every later act, reader and leaf outside 𝓗 is unchanged by any perturbation of 𝓗 at any frame.

*Proof.* Induction over frames. At frame t, (i) gives the readers from the inputs and non-𝓗 state at t − 1, and (ii) gives non-𝓗 state at t from those. 𝓗 at t − 1 enters neither. (iii) closes the prior. ∎

**Instances.** ER6's eight masks for J-tc-a, which CCER1 traced read by read; EQ4 §7.2's three for J-ct-ag, with "her draw rows" read as "her draw and ghost rows"; and EQ2 §4 for J-ta″, where 𝓗 is his network and code° zeroes its half. J-iv-a is certificate (b): it reads 𝓗 but is invariant to G_f's generators (T1–T3).

**What the lemma does not say.** It says nothing about the parameters. MLP_c, C̄₀, W₀, S₀ and D_θ are trained on recorded pairs in which h read 𝓗. The label "one-way in the state, not in the parameters" stays on every line.

### Proposition P (count-level placebo, for the ghost-row lines J-tc-a and J-ct-ag)

Take frame t and a lag ℓ ≥ δ. Let A_t be the product of every factor applied to this frame's increment after it is formed: the write weight, and the later decays. Suppose:
- **(a) "her draw moves him by no path"**: his events at t + ℓ are independent of (ε_t, ε′_t) given F_{t−1}. This is a **total-effect** null. It also excludes her draw reaching him through her later acts, since her rendered draw re-enters her code (CCES1 ES4-m2's wording, taken over here);
- (b) A_t is F_{t−1}-measurable.

Then the draw row's and the ghost K-mean's expected count increments are equal at every lag. Under the tie, the prior adds equally to both. This holds live for any draw law.

*Proof.* ES6 §3.4: (ε_t, ε′_{t,k}) are i.i.d. and independent of F_{t−1}; conditioning on F_{t−1} and on his events fixes A_t, so both rows have the same conditional mean. The K-mean has the same mean as one ghost. ∎

**Scope (unchanged from ES6, and agreed by CCES1 and CCES3).** (b) holds where keep is off, the singular-evening level is off and the pull is off. At pull on, the decay reads h^χ, which reads her re-entered frames. Elsewhere the two rows also differ by her draw's covariance with her own later write weights and decay rates. That difference is printed, not removed.

**At log level** (CCES1 ES6-m3, sign now stated). h reads log(C + γ̄). With E log X ≈ log X̄ − ½ Var X / X̄², the draw row, whose count has the larger variance, has the lower expected log. So at K > 1 the draw-minus-ghost log-lift is **biased negative**: a spurious "her draw lowers his rate" of size about ½(1 − 1/K)·v·W_eff/(C̄ + γ̄)². Here v is the per-frame variance and W_eff the effective window. At K = 1 it is zero to first order. *Private check, not evidence:* on binomial counts with mean 20, the K = 4 difference was −0.017 against −0.0004 at K = 1, matching the delta method's −0.016. `ghost_k`'s rule (ii) bounds this bias before K = 4 is taken. The bias reaches only h, so it decides nothing.

**In training.** The same holds only where the act head is calibrated in law, and, under the `fd` option, exactly in f = 1 interactions (§5).

**For ES4's bank (CCES1 ES6-m4, wording corrected).** Proposition G needs only equal conditional means, so it holds with the K-mean ghost. Only the law-exchangeability forms (the swap form) need one ghost, and slot 0 is that ghost.

### Proposition C (the gap fold with the draw re-formed)

Take a per-frame act line whose step S(inp, st) → (out, st′) is deterministic given its inputs. Suppose:
- the draw's past part is a function P(st′, out) of the post-step state and output;
- the keep tracker advances by T(trk, out.aux);
- the implied part and the ghost at frame t read only frame t's reading and frame t's counter key.

Then the folded loop gives, on every stream, the same sequence of states, draws, flags and outputs as the unfolded sequence with the absence row inserted. The folded loop is: S on the absence row, merged per stream; P and T applied to its result; her pending act nulled; then S on frame t with the gap bit cleared.

*Proof.* Per stream, the folded loop runs the same operations in the same order as the unfolded one: absence step, draw formation, tracker step, frame step. `tree_where` merges per stream and no operation reads across streams; pair rows inherit their stream's flag. On streams without a gap nothing changes. ∎

**What ES1's loop got wrong** (CCES2 O-1). It ran the sub-step and then used the draw formed before the absence, and it never advanced the tracker on the sub-step. So the past part of the first post-gap draw, and the keep flag one frame later, differed from the reference. The contract's loop (§9.1) applies P and T to the sub-step. Equal operation order makes it bit-exact in practice; the contract's tolerance is fp32 at 10⁻⁵ relative (v10.4-2).

---

## 3. Line by line

### 3.1 J-tc-a, closed

The display is ES6's. What closes here:

| Item | Closed by | Where |
|---|---|---|
| the sign of the K > 1 bias (CCES1 ES6-m3) | stated: negative ("her draw lowers his rate"); rule (ii) unchanged | §2 Proposition P |
| "the bank needs one ghost" is too strong (ES6-m4) | reworded: G holds with the K-mean; slot 0 serves the swap form | §2 |
| the ghost tensor and its law in the host (CCES2 O-2, ES6-T3) | AC-4: K_g = max(K, 2) + 1, the law per regime, slot 0 exchangeable, the fresh key in the last slot | §1; §8 I-2 |
| the draw after a gap (CCES2 O-1) | AC-5 and Proposition C | §2; §9.1 |
| C̄₀'s rows in the declaration (CCES2 §1.2) | `source` ∋ C̄₀'s draw and ghost rows; `own_cf` ∋ the ghost rows (O7-12) | §8 I-5 |
| value coverage (CCES1 ES1-S1) | J-tc-a's draw reaches the table through ê's hard threshold, where a forward tangent is zero. Value coverage (re-draw ε_t, compare every state value at t + 1 … t + 20) is required in J-tc-a's 0b group | §7 |
| the tie's label (CCES3 ruling 1) | beside the joint (pull, floor) row: "under the tie, at pull on her draw-against-ghost contrast relaxes toward none, not toward the population's; the population's her → him contingency is held in both rows equally, so her forecast of him at birth keeps it" | §14 |
| `ghost_k`'s null (CCES3 ruling 2) | label: "the synthetic null is an acceptance test of the numerics, not evidence about any behaviour" | §14 |
| the pull-on scope (CCES3, "other objection") | label beside `keep_singular`: "at keep or ς levels above off, and at pull on, the draw and ghost rows also differ by her draw's effect on her own later weights; printed, not removed" | §14 |
| ε_max unnumbered (ES6 open 3; CCES3) | ε_max = 3 | §4 |
| the fresh-draw training arm (ES6 open 1; CCES3) | written as option `fd`, labelled, not in the first wave | §5 |
| EQ5's memory headroom (CCES2 ES6-T2, O-11) | step 1 (Z recomputed) by default; headroom read at device level | §3.3 |

**Left to ET4, with this file's interface.** J-tc-a-h, ES4's own-view rate in J-tc-a (CCES1's join), would make Proposition P's scope include pull on. It is ET4's slot. This contract hosts it unchanged: the rate's reader moves from h^χ to his own view, which is outside 𝓗, so Lemma A's (i) still holds. `nest.tca_h` (rate view = her masked view ⇒ J-tc-a closed) is the test.

**Nesting.** `nest.er6_tca` (K = 1, tie off, ER6's ghost law ⇒ ER6's J-tc-a) and `nest.es6_tca` (ε_max = 3 and the contract's slot layout ⇒ ES6's J-tc-a at the same constants), both bit for bit.

### 3.2 J-ct-ag as EQ4's act form, and J-ct-a-c

**The choice (engineering, by argument; never Rule A on 𝓗; not an operator switch).** `ctg.draw_form = ghost` is EQ4's act form for the first wave, for three reasons:
- **exactness:** live it is null-centred at count level for any draw law, truncation included (Proposition P), with no quadrature;
- **state:** it keeps J-ct-a's state size exactly (24 source rows, 468 distinct entries per lag, 1,872 per stream);
- **length:** it is 12 tokens shorter.

EQ4's filed share form stays as `nest.eq4_ctga` (`draw_form = share` ⇒ EQ4's J-ct-a bit for bit). It is not a level and not an arm of any run in the first wave. EQ4's owner has no slot this round; CCES2 and CCES3 asked that the form be filed here.

**Changes to EQ4's J-ct-a where-list (ES6 §6.2's, with the contract):**
- her source rows are her drawn command's events ê°(ε_t) and the K-mean of the ghosts' events, 8 + 8 non-negative rows. His rows are unchanged;
- `ctg.c0_tie = on`: C₀'s ghost rows ≡ its draw rows, which gives 576 fewer distinct prior parameters (8 rows × 18 columns × 4 lags);
- the ghost slots and law are AC-4's. `ghost_k` follows ES6's rule, run on `ctg.draw_ghost_null` (count level, four (pull, keep) cells);
- the sg on c^z(ε) keeps O6-3 closed. W_e learns only through e^p and his rows, as in EQ4;
- the [u°]₋ label of EQ4 is retired (there is no signed source). The ghost row is "a never-rendered draw of her own head", outside `omission.stings`.

**Route O5-10 (new; the ctg instance of O7-12).** "J-ct-ag's ghost rows: K never-rendered draws of her own act head, from the iterator, with law matched to the draw's in each regime, written into 𝓗 as their mean events. Read only by h. Never rendered. Never read by an act, a row, a loss, a default or an arm's selection rule. Certificate (a). Tests: `ctg.draw_ghost_null`, `acts.ghost_iid`, `acts.ghost_replay_exact`, `acts.ghost_law_matches_draw`. Companion evaluation, read by nothing: `ctg.draw_as_ghost`."

**In training** (ES6's label, taken over). Unclipped, c^z(ε) = z^R, so the draw row is her recorded event row up to the clip and the head's reading-space restriction. J-ct-ag in training is EQ4 main's her rows plus a Monte-Carlo compensator row, null-centred only where the head is calibrated in law.

**J-ct-a-c, the centred alternative (written by ES6; not booked).** Three where-list repairs, 0 tokens:
1. **Normalised weights (CCES1 ES6-m1):** ϖ_j = w_j/√π, Σϖ = 1. The raw physicists' weights sum to √π ≈ 1.772 (checked).
2. **Moment-matched node scale (CCES1 ES6-m2):** ζ_j = √(2v)·x_j, with v the regime's per-coordinate variance. At ε_max = 3, v = 0.9733 live (truncated) and v = 0.9950 in training (clipped). At ε_max = 2 these would be 0.7737 and 0.9205.
3. **▲ Found here: 40 nodes, not 20.** Under the exact Gaussian law, 20-node Gauss–Hermite on E[σ(a + sZ)] has a quadrature error that grows with the unit's projected scale s = √v·‖W̃_e-row ⊙ e^{ŝ/2}‖, independent of truncation. *Private check, not evidence* (gh5.py, against adaptive quadrature, a ∈ [−4, 4]):

| s | 20 nodes | 40 nodes | 64 nodes |
|---|---|---|---|
| 2 | 3.4·10⁻⁶ | 1.1·10⁻⁸ | 7·10⁻¹¹ |
| 4 | 1.2·10⁻³ | 2.8·10⁻⁵ | 4.9·10⁻⁶ |
| 6 | 8.1·10⁻³ | 1.1·10⁻³ | 1.9·10⁻⁴ |
| 8 | 1.7·10⁻² | 4.5·10⁻³ | 1.1·10⁻³ |

   CCES1's random units sat at the small-s end. At s ≳ 6, the 20-node error is as large as the truncation bias the moment match removes. With 40 nodes the error is ≤ 3·10⁻⁵ up to s = 4 and ≈ 10⁻³ at s = 6. The cost is 40 sigmoid evaluations per unit per frame, which is trivial. `ctg.centre_scale` logs the share of units with s > 6, read by nothing.

*Private check of 1–2 at ε_max = 3 and 2 (gh4.py; units with ‖b‖ ≈ 1.7; Monte-Carlo error ≈ 10⁻³; not evidence):*

| Law | raw ζ, ε_max = 2 | matched ζ, ε_max = 2 | raw ζ, ε_max = 3 | matched ζ, ε_max = 3 |
|---|---|---|---|---|
| truncated (live) | 1.6·10⁻² | 1.2·10⁻³ | 2.2·10⁻³ | 9·10⁻⁴ (at MC floor) |
| clipped (training) | 5.8·10⁻³ | 6·10⁻⁴ | 9·10⁻⁴ | 1.0·10⁻³ (at MC floor) |

At ε_max = 3, the matched scale leaves J-ct-a-c's truncation bias at the Monte-Carlo floor of this check. `ctg.centre_bias` is printed, read by nothing. **Reading for the critics (not a choice):** J-ct-ag is exact for any law. J-ct-a-c is now bias-small with lower variance. They meet as K grows.

### 3.3 EQ5's act line (J-iv-a): T3, the memory plan, and the prior's her cross-block

**T3 is the default and mandatory** (v10.4-1): ER6's Schur prior, with her code's solve reading S♭ = S_lived + ζ(S₀ − S₀^{[∘]}). Under it her code's maps are invariant to block-unipotent substitutions of her keys on lived and pseudo-rows. `iv.code_solve = flat` without T3 raises at configuration.

**ES6's memory plan is the default for the first gate** (CCES2 ES6-T2 and O-11). The first gate runs at `tick = frame` with the fp64 her block:
- **step 1 is on by default:** Z is recomputed in the backward pass from the saved Cholesky factor (values bit-equal; ≈ +0.5 % time; `iv.z_recompute_equal`);
- **headroom is read at device level** (`torch.cuda.mem_get_info`), which includes the CUDA context and the cuSOLVER workspace;
- arithmetic: ≈ **2.1–2.6 GiB** (CCES2's figure after the context), against the rule of ≥ 1.8 GiB with a display and ≥ 2.0 headless. It passes on both cards on arithmetic, thinly at the low end;
- the pre-registered order on any card that reads below the rule: (2) 10-frame segments, values bit-equal, ≈ +8 % time; (3) fp32 moments at tol₀ = 10⁻⁴, labelled "fp32 her block on this card" and never pooled with fp64;
- on a 3090 the fp64 Cholesky adds +0.6–1.5 home h to the first gate (carried).

Gates after the tick check, stage A and stage B run at the 1-s tick (≥ 8.1 GiB, EQ5 §9) if the check passes.

**▲ Found here: J-iv-a inherits an estimate of her effect on him through the joint solve's prior (AC-7).** S₀ is learned on Seamless, where J-iv-a's her key in stage B is W_ε times the **implied** draw: her recorded deviation, which predicts his future. So S₀'s cross-blocks between her key and (his outcomes, his keys) hold the population's her → him regression, learned from recorded people. Her code is safe, since Γ♭ partials her keys out. But the joint Γ, which her model of him and the linear forecast term read (O6-12), starts each life at that coefficient and relaxes back to it at pull on. This is the regression form of the defect ES6 found in C̄₀, and CCES3's ruling 1 applies: it would put a population number, learned from proxies, into a state that `seek.forecast`'s row describes as "an estimate of her acts' influence on him".

**Repair (parametrisation; 0 tokens; for J-iv-a only): `iv.prior_her_null = on`.** The prior's moments are formed from S₀'s pseudo-rows as filed. Then the cross-blocks between her key block and the rest (S₀^{y∘} and S₀^{•∘}, with their transposes) are set to zero, keeping her own key Gram S₀^{∘∘} and the his-side block. This is a parameter-only function of the pseudo-rows, so it goes in the where-list. Facts:
- **PSD:** a block-diagonal matrix of PSD blocks;
- **T3 still holds:** the Schur complement of a block-diagonal prior is its his block D, and it is still the maximal invariant of the block-unipotent action (ER6 §2.1's argument). Her code's maps are born at the population's his-side moments D in place of D − BᵀA⁻¹B. That difference is the part of his population moments that her implied keys explained;
- **the joint Γ's her-source columns are born at zero, relax toward zero at pull on, and return to zero after a drain:** formed in this life only, at every (pull, floor) cell;
- **unlike the tie, the population's her → him association is not kept,** because a regression has no placebo row to hold it equally. His forecast at birth uses his keys and the intercept for that part. `iv.prior_null_cost` prints his-target NLL in early-life cells (`iv.lived_share` < 0.5) on dev, read by nothing.

**Label beside the joint (pull, floor) row:** "on the influence line with acts, the population point holds no her-key coefficient: her influence on him is estimated from this life only, at every cell; the population's his-side moments are kept." It sets no pull, floor or drain level. `nest.eq5_jiva` (`iv.prior_her_null = off` ⇒ EQ5's J-iv-a with ER6's prior, bit for bit). The main setting (no acts, learned innovation keys) is untouched.

**Gap (AC-5).** EQ5's absence step is filed ("moves" advances the key ring by κ_u(Δ) zero-innovation frames; "only fades" holds it). After it, the draw's past part is re-formed from the post-sub-step ι°, ν°, k and c. Under `solve_tick = 1 s`, the tick falls at the first real frame after a gap, as at every chunk start (a schedule fact).

**No ghost and no `fd`.** J-iv-a is certificate (b): her code is invariant to what her keys explain, not to her keys. Replacing her key by a fresh draw would change her code's partialling, so `fd` is not defined here. Its her-source estimate is an ITT regression coefficient on a randomised key live, which needs no placebo row.

### 3.4 EQ2's act line (J-ta″) under the draw re-formation

J-ta″ runs on the map path: `second = ttt`, with the act head inside `map_step`. Its act at t reads r̆_{t−1}, the code from W after step t − 1's sweep and box (`ta.causal_order`). The twin reads W₀ at the same ε (`twin_train = needed`).

**The defect, as it bears on EQ2 (CCES2 O-1).** v10.4's map path runs `W.map_gap_substep`, the map's decay with no write, plus `SecondBase.forget`. That moves W toward W₀ over κ_u(Δ), but it forms no r̆ and no draw at the post-absence state. It also leaves the flag ring one absence entry short. The first post-gap act then reads r̆ from before the absence, while the unfolded sequence reads it at the decayed W with the absence row's context.

**Repair (AC-5 on the map path).** For acts-on configurations, the sub-step **is `map_step` itself on the absence row** (presence 0, validity 0, `act_draw.valid = 0`, Δt = Δ, gap 1), merged per stream:

```python
if s.any_gap and cfg.acts:                                              # map path, acts on: the reference sub-step (AC-5)
    ab = batch.absence_row(t)                                           # pres 0, validity 0, act_draw.valid 0, dt = Delta, gap 1
    _, sub = map_step(ab, s.sub(), st, W, cfg)                          # SecondBase.forget, no write, keep_flag, r̆ and the past part at the decayed W
    st = tree_where(s.gap_mask, sub.replace(act=W.acts.null_act(sub)), st)   # per stream; her pre-gap act is not re-entered after the gap
elif s.any_gap:
    st = W.map_gap_substep(s.gap_mask, batch.Delta(t), st, W, cfg)     # acts off: v10.4-2's form, kept where gap_fold passes
```

- Because the head sits inside `map_step`, the past part for frame t is formed from r̆ at the decayed W **by construction**. The twin's past part is formed from `mread_rest` at W₀ with the post-absence context, at the same ε. The flag ring takes the absence entry, as unfolded.
- On the absence row nothing is written: (2s) reduces to the decay, with no solve, scale, ratio or certificate (EQ2 §9).
- **Tests:** `ta.gap_redraw` (folded = unfolded: r̆, the past part, a, a^tw and the flag ring, at fp32 10⁻⁵, every `own.time` cell); `ta.gap_reenter_masked` (no pre-gap act enters a frame after the gap).
- **Label unchanged:** "with the pull on, her act moves toward its twin over an absence at the rates the last pre-gap context set; with the pull off it is held."
- **Price:** `map_step` on ≈ 2 % of frames: ≈ +2 % of the acts adder's step time, about +0.1 GPU-h.
- **AC-7 for J-ta″ (label, not repaired).** W₀•, the population's resting network for him, maps keys built from both persons' contexts, her typed frames included, to his futures. So it holds an inherited association of her acts with his futures, learned from recorded people, read only by his code. No parametrisation removes it without removing her context from his keys, which would change what EQ2 is. Label beside the joint row: "on the test-time memory line, his resting network holds the population's association of both persons' contexts with his futures; it is read only by his code; it is inherited, not formed in this life".
- No ghost and no `fd`: her draw enters her own network through the typing share (1 − υ)·sg(a − a^tw), which her code reads, so a fresh draw would change her code.

---

## 4. ε_max, stated

**ε_max = 3**, one constant for every act line, both regimes, the ghost law and the live engine. It is engineering: fixed now, before phase 0a, by the argument below, never by loss, and never a level of any switch. EN3's line already carries one constant (CCEM1 EM3-m2); this file supplies its value. EN3's owner has no slot this round. The value stands in the registry unless a critic's repair, booked in a report, changes it.

| ε_max | clipped share per coordinate (2Φ̄) | frames with ≥ 1 of 32 coordinates clipped | v truncated (live) | v clipped (training) |
|---|---|---|---|---|
| 2 | 4.55 % | 77.5 % | 0.774 | 0.921 |
| 2.5 | 1.24 % | 33.0 % | 0.911 | 0.978 |
| **3** | **0.27 %** | **8.3 %** | **0.973** | **0.995** |
| 3.5 | 0.047 % | 1.5 % | 0.994 | 0.999 |

**Why 3:**
- **Training resembles live in law.** At 3 the clipped training draw and the truncated live draw have per-coordinate variances within 2.2 % of each other, and of 1. ES6's private check put the change-probability gap between the two laws at ≤ 0.02 on a quadratic threshold and ≤ 2.3·10⁻³ through a sigmoid. At 2, more than three frames in four clip somewhere, and the gaps are 0.10 and 1.2·10⁻².
- **The bound still bites.** EN3's boundedness claim (every added quantity bounded uniformly in t) needs a finite ε_max. Each act coordinate stays within sup|ẑ| + 3·e^{s_max/2} of the head's range. At 3.5 the bound loosens for a gain the checks cannot see.
- **J-ct-a-c's bias** is at the Monte-Carlo floor of the private check at 3 (§3.2).

**What is printed, never acted on.** `en3.eps_clamp` prints the training clipped share per coordinate against 0.27 %, and `acts.implied_pit` prints its KS distance. A share far from 0.27 % means the head is miscalibrated in law, which is a fact about training, not a reason to change ε_max.

---

## 5. The fresh-draw training arm (`fd`): written as an option, labelled, not in the first wave

**The form.** For J-tc-a and J-ct-ag only, the iterator sets a per-interaction flag f ∈ {0, 1} with share p_f = 0.25 (fixed now). Where f = 1, her training draw is the fresh key ε″ from the ghost tensor's last slot, drawn with the training ghost law, for every frame of that interaction. The (fd) clause displays this (+11 tokens). Live, f ≡ 0, because the live draw is already fresh.

**What changes, exactly.** In training her draw is not rendered: her recorded frame re-enters, her targets are her recorded frames, and L_self is the likelihood of her recorded command, which does not read ε. So f changes only ê(ε_t), the draw rows of C (in 𝓗), and the unrendered a_t. By Lemma A, every quantity outside 𝓗 is bit-identical between f = 1 and f = 0: h^χ, code°, her law, the marks, the rates, the gain, the keep flag and every act. **The arm changes only what h, her model of him, learns** (test `acts.fd_only_H`).

**What it teaches his law (the label, printed beside every `fd` result):**
- "In a share p_f of training interactions, her draw rows are draws of her own head's law that no one answered. There, the draw rows and the ghost rows are exchangeable, the draw-minus-ghost contrast is an exact placebo at count level within Proposition P's scope, and his recorded events are independent of it.
- His law learns to treat a null-centred contrast as carrying nothing about him, and to forecast him there from his rows, the exposure rows and the shared population point. This shrinks its learned reading of the draw rows toward the null, by about the share p_f.
- **It teaches no live effect of her draw.** No training interaction holds a randomised draw that he answered: the remaining interactions hold her recorded changes, which are a proxy, not a placebo contrast."

**Why it is not in the first wave.**
1. **No admissible way to adopt it by data.** Every metric that could show whether `fd` helps (held-out L_pred on his targets, `tc.draw_as_ghost`) is formed with h's reading of 𝓗. Choosing an arm by such a metric is route O6-5's ground. So `fd` cannot be adopted by Rule A, by a gate cell or by any score. It could only be adopted by a critic's argument booked in a report.
2. **It moves the meaning of the estimate.** It is a population-level shrinkage of how her model of him reads her draw rows. That is not a level of `seek.forecast`, but it changes what the number placed beside that switch means. It should not enter a first run silently.
3. **Its cost is a gate cell,** and its benefit cannot be measured on Seamless without the circularity in 1.

**Booked as an option only.** One gate cell (`fd` at p_f = 0.25, 20 % of a run, J-tc-a), 0.88 data-centre GPU-h. It is **not in the adder**. If it is run, its results are printed beside `tc.draw_as_ghost`, read by nothing, and labelled as above. `acts.implied_pit` excludes f = 1 interactions. `nest.fd_off` (p_f = 0 ⇒ J-tc-a closed, bit for bit).

**Where `fd` is refused.** For J-iv-a and J-ta″ a fresh draw would change her code (§3.3, §3.4). That breaks the "only h learns differently" property that makes the arm harmless to her acts.

**`fd` and `seek.forecast` or L27.** `fd` reads no operator row, and no act reads anything it changes. It is not offered as any level of `seek.forecast` or L27. **Nothing is decided.**

---

## 6. `seek.forecast` and L27: one placement sentence per line, nothing decided

**The common sentence (AC-6, AC-8, AC-9):** "On each act line, an estimate of how her randomised act moves him is part of her state. It is read only by her model of him, never by her code, her act head, her law, her marks, the state's rates, gain or keep flag, a row, a loss, a default, or the selection rule of any engineering arm. No act reads it, nor anything formed with it. No act is chosen by it. Under the contract it is formed in this life only."

**Per line:**
- **J-tc-a:** the draw-minus-ghost contrast in 𝓗, read by h (certificate (a)).
- **J-ct-ag:** the same in event-count form (certificate (a); O5-8 and O5-10).
- **J-iv-a:** the joint Γ's her-source columns, read by his code and by the linear forecast term (O6-12: read by no act, exported nowhere), never by her code, which reads Γ♭ (certificate (b) with T3). After `iv.prior_her_null`, born at zero.
- **J-ta″:** his network W•, read by his code (certificate (a), masked code). It inherits the population's association through W₀• (labelled).

**"On" is not representable** on any line: no function maps a candidate act to an estimate of its effect. **The record's "off"** (the interventional direct effect with his responses at their law) is held in no state, and is computed only as an evaluation read by nothing (D on validation; `tc.draw_as_ghost` and `ctg.draw_as_ghost` are lesions, not "off"). **Every guard is broader than "off".**

**L27 has no place on any line.** No row, level, loss or default values her acts by any estimate in 𝓗 (`rows.no_place`).

**What in this file could be mistaken for a decision, and is not:**
- ε_max bounds the noise law and sets no switch;
- `ghost_k`, the ties and `iv.prior_her_null` are parametrisations and numerics. They set how the estimate is formed, never whether anything reads it;
- `ctg.draw_form = ghost` is engineering, by argument;
- `fd` is an unbooked option.

None reads a metric formed with 𝓗, and none is a level of `seek.forecast` or L27.

---

## 7. Phase 0b: each line's group (synthetic tensors; acceptance tests, not tuned on, not evidence)

**The contract group (once per set holding any act line; ≈ 0.3 GPU-h):**
- `guard.act_reader` v2 with `guard.source_coverage` (tangent) and **`guard.value_coverage`** (CCES1 ES1-S1: re-draw ε_t, compare every state value at t + 1 … t + 20; every leaf that moves is typed);
- `guard.realised_paths`; `num.sg_transparent_jvp` (with `SgT`'s vmap rule);
- `guard.act_draw_no_future` (past part); `acts.implied_eps_scope`; `acts.head_same_form`;
- `en3.eps_clamp`; `acts.eps_max_one_constant`;
- `acts.ghost_iid` per slot; `acts.ghost_replay_exact`; `acts.ghost_law_matches_draw`; `acts.ghost_slots_disjoint`;
- `slot.conform.gap_fold` with `acts.gap_redraw`;
- `slot.conform.routes`; `rows.no_place`; `guard.eval_unread`; `guard.lineage_*`;
- `mem.reserved` at device level.

**J-tc-a (ES6's group, with the contract):**
- ER6's group: `guard.tca_one_way`, `p3.tc_a_state`, `tc.nonneg_counts`, `tc.inn_null` for the J-tc-a cell;
- `guard.gf_nonempty`; `tc.draw_ghost_null` in four (pull, keep) cells × K ∈ {1, 4} (an acceptance test on counts at (pull off, keep off), a print elsewhere, and the log-lift bias at K = 4 for `ghost_k`'s rule, with its sign);
- `num.stack_views_equal`; `nest.er6_tca`; `nest.es6_tca`;
- `acts.fd_only_H` and `nest.fd_off` only if `fd` is booked.

**J-ct-ag (EQ4's J-ct-a group, re-read for ghost rows):**
- `guard.ctga_one_way` (𝓗 = her draw and ghost rows of C and C₀, and her trace rows; bit-identical h^χ, code°, her (μ, σ²), flags, ς, a^C, ĉ, a and non-𝓗 C; power: h moves);
- `ctg.nonneg_counts`; `p3.ctg_a_state`;
- the O6 instances: `guard.ctga_realised_only`, `guard.o6_no_act_reader`, `ctga.src_sg` (EQ4's `ctga.u_sg` on ê°), `guard.o6_one_draw` (one rendered draw; ghosts unrendered), `guard.o6_no_value`, `guard.o6_no_probe`, `dec.her_from_hchi`, `ctga.mln_kept_only`, `ctga.his_rows_raw_events`, `guard.ctga_lineage_no_unmasked`;
- **`ctg.draw_ghost_null`** (Proposition P on counts, four cells, K ∈ {1, 4}); `ctg.c0_tie`; `nest.eq4_ctga`;
- J-ct-a-c only if booked: `ctg.gh_weights_sum` (Σϖ = 1 to 10⁻¹⁵), `ctg.gh_scale_regime` (ζ per regime), `ctg.centre_bias` (print).

**J-iv-a (EQ5's group, with the contract):**
- `guard.act_reader` (b) with T1–T3 and the power states (ρ_pow = 0.5, median over 16 draws > 10⁻² on B4″'s reader);
- `num.envelope_forward_equal`; `iv.envelope_grad_exact`; `iv.flat_dof`; `iv.lived_share`; `iv.by_bound`; `guard.o6_lineage`;
- **`iv.prior_her_null`** (PSD; T3 passes; the joint Γ's her columns are zero at birth and after a full drain); `nest.eq5_jiva`;
- `iv.z_recompute_equal`; `perf.flat48d`, `perf.chol97` and `mem.reserved` on both cards before the first gate.

**J-ta″ (EQ2's group, with the contract):**
- `ta.twin_at_birth`, `ta.twin_at_w0`, `ta.his_drain_no_act`, `ta.causal_order`, `guard.ta_twin_caller`, `guard.ta_rollout_unread`, `acts.twin_same_draw`, `acts.twin_unrendered`;
- `ttt.cert_sound`, `ttt.cert_zero_preact`, `ttt.span_mu_scale_inert`, `ttt.weight_le_sigma`, `num.chol_unrolled` (span gate cells only); `nest.ta_acts_off`; `slot.conform.keep_lag`;
- **`ta.gap_redraw`; `ta.gap_reenter_masked`.**

---

## 8. The interface this file needs from v10.5 (ET1 writes it in parallel)

| # | Item | What it must do | Test |
|---|---|---|---|
| **I-1** | the per-frame gap reference for act families (CCES2 O-1) | `family_loop` runs the line's own step on an absence row, merges per stream (pair rows inherit), advances `trk` on the sub-step's aux, **re-forms the draw's past part from the sub-step's typed reader**, nulls her pending act, then runs the frame step (§9.1). Map path with acts: `map_step` on the absence row (§3.4). A cheaper declared sub-step is kept only if `gap_fold` passes against this reference | `slot.conform.gap_fold`; `acts.gap_redraw`; `ta.gap_redraw`; `nest.v17_1` (2) for every act family |
| **I-2** | the ghost tensor (CCES2 O-2) | `inp.ghost` [B, L, K_g, 32], K_g = max(`ghost_k`, 2) + 1; Philox key with k; keys only, expanded on device (≈ 0.4 MB per chunk); law per regime; slot 0 exchangeable; last slot the fresh key; zero on gap frames and at `valid = 0`; slot claims registered per line (ET4 may claim slot 1 for ES4's ghost bank) | `acts.ghost_iid` per slot; `acts.ghost_replay_exact`; `acts.ghost_law_matches_draw`; `acts.ghost_slots_disjoint` |
| **I-3** | ε_max | one registry constant, 3, read by the iterator (ghost law; `fd`), the head's clip, the live engine's truncation and J-ct-a-c's v | `acts.eps_max_one_constant`; `en3.eps_clamp` |
| **I-4** | the `fd` hook (option only) | `W.acts.complete(drw, fr, cfg, eps_src)`; `fresh_flag` per interaction from the iterator, hashed in `fair.same_inputs`; absent or p_f = 0 ⇒ bit-identical to the filed path | `nest.fd_off`; `acts.fd_only_H` |
| **I-5** | declarations | J-tc-a: `source` ∋ draw and ghost rows of C **and C̄₀**, ring, traces; `own_cf` ∋ ghost rows (O7-12). **J-ct-ag:** `source` ∋ draw and ghost rows of C and C₀, her trace rows; `own_cf` ∋ ghost rows (**O5-10**); certificate (a). J-iv-a: as v10.4 with `moment_prior_her_block = true` (T3). J-ta″: as v10.4 {masked_code}, twin `own_cf` | `guard.act_reader` v2; `guard.gf_nonempty` |
| **I-6** | value coverage (CCES1 ES1-S1) | re-draw the draw at frame t; compare every state value at t + 1 … t + 20 beside the tangent trace; run for every act line | `guard.value_coverage` |
| **I-7** | registries | engineering, never Rule A on 𝓗, never operator rows: ε_max = 3; `ghost_k` and its rule; `tc.c0_tie`; **`ctg.c0_tie`; `ctg.draw_form = ghost`** (first wave; `share` only as `nest.eq4_ctga`); **`iv.prior_her_null`** (on for J-iv-a); the ghost law per regime; GH constants (40 nodes, ϖ = w/√π, ζ per regime); `fd` with p_f = 0.25 (option, unbooked); EQ5 memory steps 1–3 (1 by default); the ½ / ½ L_time weights. Routes: O7-9 to O7-12; **O5-10** | `slot.conform.registry`; `slot.conform.routes` |
| **I-8** | evaluations, read by nothing | `tc.draw_as_ghost`; **`ctg.draw_as_ghost`** (J-ct-ag's lesion with the fresh key); `acts.implied_pit` over f = 0 interactions; `ctg.centre_bias`; `ctg.centre_scale`; `iv.prior_null_cost`; `tc.contrast_ms` | `guard.eval_unread` |
| **I-9** | memory | `mem.reserved` from `torch.cuda.mem_get_info` on both cards; EQ5's step 1 on by default at the first gate | `mem.reserved`; `iv.z_recompute_equal` |
| **I-10** | protocol members | one `SecondBase.forget` signature (CCES2 O-9), used by EQ2's sub-step; `SecondBase.mread_rest` kept; `W.acts.null_act`; `SgT.generate_vmap_rule = True` | `slot.conform.*`; `num.sg_transparent_jvp` |
| **I-11** | nestings | `nest.er6_tca`; `nest.es6_tca`; `nest.eq4_ctga`; `nest.eq5_jiva`; `nest.fd_off`; `nest.tca_h` (for ET4) | each |
| **I-12** | hosted rows | **[P-ET6]:** J-tc-a closed 942 / 962; 1,045; J-ct-ag 626 / 705 (EQ4's act form); J-ct-a-c 665 / 744 (not booked); J-iv-a 713 / 792; J-ta″ 644 / 723; `fd` 953 / 973; 1,056 and 637 / 716 (option). Memory and κ̂ rows from §10 | — |

---

## 9. Forward passes

### 9.1 The contract's host loop (v10.5 `family_loop` for act families; 22 lines from `def` to `return`)

```python
def act_family_loop(slot, batch, st, W, cfg):                          # every per-frame act family: J-tc-a, J-ct-ag, J-iv-a (AC-1..AC-10)
    outs, auxs, trk, drw = [], [], st.trk, st.act_draw                 # drw: past part (q, z_act, s, valid) for frame t, formed after t-1
    for t in range(batch.L):                                           # [B(+7B pair rows), ...] per frame
        s = batch.sched(t)                                             # host: ticks, gap bits, pair flags, Delta
        if s.any_gap:                                                  # AC-5 / Proposition C: the line's own step on an absence row
            ab = batch.absence_row(t).with_keep(W.keep.serve(trk, slot.keep_lag))   # pres 0, validity 0, act_draw.valid 0, dt = Delta, gap 1
            ab, st_g = slot.reenter(st.act, ab, st, cfg)               # same op order as unfolded; validity 0 so nothing enters
            so_g, sub = slot.step(ab, s.sub(), st_g, W, cfg)
            st = tree_where(s.gap_mask, sub.replace(act=W.acts.null_act(sub)), st)   # per stream; pair rows inherit; pre-gap act not re-entered
            trk = W.keep.advance_where(s.gap_mask, trk, so_g.aux)      # tracker steps as on the unfolded absence row
            drw = where(s.gap_mask, W.acts.draw(W.acts.typed(slot, so_g, sub, cfg), cfg), drw)   # past part RE-FORMED after the sub-step
        g = batch.ghost(t)                                             # [B, K_g, 32]: law per regime; zero where valid = 0 (AC-4)
        fr = batch.frame(t).with_keep(W.keep.serve(trk, slot.keep_lag)).with_ghost(g)
        src = where(batch.fresh_flag[:, None], g[:, -1], nan) if cfg.fd else None   # option fd only (J-tc-a, J-ct-ag); f per interaction
        inp = fr.with_draw(W.acts.complete(drw, fr, cfg, src))         # implied eps from her frame-t reading, clipped at eps_max = 3 (AC-3)
        inp, st = slot.reenter(st.act, inp, st, cfg)                   # the act rendered at t-1 re-enters (live); recorded frame (training)
        so, st = ckpt(slot.step, every=slot.ckpt_every)(inp, s.cleared(), st, W, cfg)
        kf, trk = W.keep.flag_from_aux(so.aux, inp, trk)               # no grad
        st = st.replace(act=inp.act_draw.a)                            # rendered live; never a ghost, the twin or the fresh key
        drw = W.acts.draw(W.acts.typed(slot, so, st, cfg), cfg)        # past part for t+1, from the masked reader only (AC-1, AC-6)
        outs.append((so.mu, so.var)); auxs.append(so.aux)
    return outs, stack(auxs), st.replace(trk=trk, act_draw=drw)
```

- `W.acts.typed` returns the line's `ActReadable`: h^χ's code° (J-tc-a, J-ct-ag); code° from ι°, ν°, k, c (J-iv-a). The guard hash and the lineage are checked at configuration (AC-10).
- J-ta″ runs on the map path with §3.4's branch. Its head and draw formation are inside `map_step`, so the same order holds by construction.
- Every Python branch is on a run-level flag or a host integer.

### 9.2 J-ct-ag's step (`Family.step` under v10.5; 28 lines from `def` to `return`)

```python
def ctgag_step(inp, sch, st, W, cfg):                                     # J-ct-ag: EQ4's act form (ctg.draw_form = ghost); one-way as EQ4 7.2
    st = tree_where(inp.reset, W.init_state(), st)                        # birth: C <- C0, ghost rows gathered from draw rows (ctg.c0_tie)
    C, ring, b, chi, h, hx, zp, cdp = st                                  # C [B,L,1872] fp64; rows: 8 draw, 8 ghost, 8 his
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)                # cleaned offline in phase 0a (debleed, V2.pk)
    z = inp.rd if cfg.cached else reading.R(f, v * W.k4mask(inp.u), fp32=True)   # [B,2,32]
    sv = W.step_valid(v, inp.v_prev, inp.gap, inp.first)
    x = (sv * W.expo_factor(inp.u, v)).repeat_interleave(K, -1)           # [B,2K] exposures
    e = x * sigmoid(cat([z, z - zp, ones], -1) @ W.We.T).flatten(-2)      # [B,2K] target events of both persons
    d = inp.act_draw; zs = cat([d.eps[:, None], inp.ghost[:, :cfg.ghost_k]], 1)   # [B,1+K,32]: her draw, then K ghosts (never rendered)
    cz = (d.z_act[:, None] + (d.s[:, None] / 2).exp() * zs).detach()      # commanded latents; sg: no loss reaches the head (O6-3)
    eh = x[:, None, :K] * sigmoid(W.ev_in(cz, zp[:, None, 0]))           # [B,1+K,K] events of each commanded frame on her exposure
    src = cat([eh[:, 0] * d.valid, eh[:, 1:].mean(1) * d.valid, e[:, K:]], -1)   # [B,3K]: draw, ghost K-mean, his events; all >= 0
    dt = cfg.step_time(inp.dt, inp.gap, inp.u, W.dt_blind)
    rate = maximum(softplus(hx @ W.Wr.T), W.rmin(inp.u)) if cfg.pull_on(inp.u) else W.rmin(inp.u).expand(-1, L)   # from h^chi
    om, C0 = -expm1(-dt[:, None] * rate).double(), (W.C0_tied() if cfg.pull_on(inp.u) else 0.0)
    m = (~inp.gap) * W.sing(hx, inp.u) * inp.keep_n                       # gain from h^chi; keep flag served by the host loop
    C = C - om[..., None] * (C - C0) + (m[:, None, None] * W.outer_distinct(b, chi, e, x)).double()   # line (1·ct-ag)
    lC = log(C + W.g0_prop()).float()
    Lam = einsum('lq,blqij->blij', W.omega, stack(W.blocks(lC), 2))      # [B,L,3K,2K]
    ring, old = W.ring_push(ring, src, x, inp.gap)                        # dead time delta
    b1 = where(inp.gap[:, None, None], b, W.al * b + (1 - W.al) * old.e[:, None])
    chi1 = where(inp.gap[:, None, None], chi, W.al * chi + (1 - W.al) * old.x[:, None])
    xi, xix = einsum('blij,bli->blj', Lam, b1), einsum('blij,bli->blj', Lam, W.chis * b1)   # draw and ghost rows masked before the sum
    h, hx = W.mlpc_views(lC, xi, xix, W.chic, W.kept).split(B)            # one call on 2B rows (I-4 of ES6): h full, h^chi masked
    cd_her = W.vib(W.Pi(cat([hx, W.ctx_her_rows(f, v, inp)], -1)))       # code° from h^chi (O6-12 closed)
    cd_him = W.vib(W.p3.mask_him(W.Pi(cat([h, W.ctx_her_rows(f, v, inp)], -1)), cfg)[1])
    mu, var = W.Dtheta_per_target((cd_her, cd_him), W.kappa(inp, cfg), inp.tau_emb)
    return (cd_her, mu, var, dict(z=z, mu01_her=W.mu01_her(mu), keep=W.keep_stat(hx))), (C, ring, b1, chi1, h, hx, where(sv[..., None] > 0, z, zp), cd_her)
```

- `W.chic` (χ∘) zeroes her draw and ghost rows of C; `W.chis` (χˢ∘) zeroes them in the traces; `W.kept` is mLN's kept set. The act is rendered by the host loop from `inp.act_draw` (§9.1). `Family.act_reader('draw', st)` returns `ActReadable(cd_her, form='draw', cert='not_formed_with', leaves=(C.draw, C.ghost, C0.draw, C0.ghost, ring.her, traces.her))`.
- J-tc-a's step is ES6 §7.3's, with `inp.ghost[:, :cfg.ghost_k]` read from AC-4's slots. J-iv-a's is EQ5 §12's, with the prior's her cross-blocks zeroed once per step in `W.S0_prior()`. J-ta″'s is EQ2 §7's class.

---

## 10. Training data, objective, parameters, cost, price

**Data (every line).** The Seamless Interaction train split, through training/data/README.md's features and loader.py's shapes:
- both persons' 65 features and validity per 100-ms window (face and head 55, voice 9, word emissions 1);
- after v10.5's one offline input stage (debleed and V2.pk), materialised before R's pre-fit;
- 600-frame chunks, B = 64; the dev split for phase 0a only, stratified by vendor.

No data were opened for this file.

**Objective (each line's own, unchanged; one form):**

L = Σ_r NLL(features^r at the line's horizons | μ^r, σ^{2r}) + the line's own terms + β_VIB·KL + L_self

The line's own terms are: λ_time·L_time and L_type for J-tc-a; λ_pair·L_pair for J-ct-ag; none beyond the decoder for J-iv-a and J-ta″.
- Her targets, her code and every reader of the act head read the masked view; his targets read the full view.
- L_self, the likelihood of her own recorded command, reaches only the act head, whose input is under sg.
- The ghost rows enter no loss except through h's forecast of him. No term rewards any feature of his beyond predicting it.

**Why the objective makes the state carry what the Principles ask:**
- **P1, P2:** her state is built from continuous readings of both people through her own body map, with learned change, type, timing and influence. Nothing is labelled.
- **P3:** she reads him only through her own R, at his recorded frames. The door is pinned (`strong` live, `complete` booked). Nothing bounds mirroring (D171).
- **P4:** Claude reads no state. The export is v10's, from code°.
- **P5:** ablation predictions are written before any run (below).
- **P6:** nothing optimises his expressions. Her act head reproduces her own commands. The estimate of her effect on him is read by no act.
- **P10:** one likelihood over both persons' futures, with her own-command term.
- **AC-7** makes every estimate of her effect on him one learned by living with this partner, not inherited from recorded people: the Goal's "learned by living with the user", stated once for all four lines.

**Parameters, state and cost:**

| Line | Learned parameters | State per stream | Added cost per stream-frame |
|---|---|---|---|
| J-tc-a closed | ≈ 2.08 M (C̄₀ 1,520 distinct under the tie) | ≈ 25 KB (C 2,160 fp64; ring; traces; clocks; laws; buffer; h^χ) | ≈ +1.4–1.6 M MAC over EQ6 (stacked views, 1 + K change maps, act head) |
| J-ct-ag | ≈ 1.92 M (C₀ 1,296 distinct under `ctg.c0_tie`, −576) | ≈ 17 KB plus the head's ring | as J-ct-a: ≈ 2.7–3.7 M + head 0.7 M; the 1 + K event maps are one batched sigmoid (≈ 3 k MAC) |
| J-iv-a | EQ5's ≈ 0.59 M new + v10's shared + head 0.66 M; `iv.prior_her_null` adds none (it discards entries) | EQ5's (≈ 2.6 MB checkpointed) | EQ5's ≈ 13.9 M fp32 + 0.88 M fp64 at the 1-s tick + head |
| J-ta″ | ≈ 1.88–2.0 M trained | EQ2's (W 49,920 fp32; rings) | EQ2's ≈ 9.2–10.5 M training (`line`) |
| contract | none | `ActDraw` ≈ 3·32 + 4 numbers (+ 32 with a twin); the ghost is an input | the past part re-formed on ≈ 2 % of frames |

All four meet the 10-Hz live budget on the Mac with a wide margin (their owners' figures).

**Memory on the 24-GB card** (arithmetic; `mem.reserved` at device level replaces it):
- J-tc-a ≥ 9.5 GiB (the ghost maps are detached);
- J-ct-ag ≥ 12 GiB (EQ4's J-ct-a; the K-mean adds a [B, 1 + K, 8] detached tensor);
- J-iv-a's first gate at `frame` ≈ 2.1–2.6 GiB with step 1 on (§3.3), and ≥ 8.1 GiB at the 1-s tick;
- J-ta″ ≥ 6.4 GiB (stage B; EQ2 §10.1).

**Price** (data-centre = A100-80G-class GPU-h, central (low–high), net of phase 0b unless stated; my arithmetic, not measured; `perf.block_profile` replaces it):

| Block | Data-centre | 4090 / 3090 h (κ̂ per line) |
|---|---|---|
| contract 0b group (once per set) | 0.3 (0.2–0.5) | 0.4 / 0.5 |
| **J-tc-a adder** (ES6's; unchanged) | **10.86** (8.79–12.66) | 12.5 / 17.5 (κ̂ 1.15 / 1.61) |
| **J-ct-ag adder** (J-ct-a's; the ghost maps inside) | **7.95** (5.3–10.5) | ≈ 9.1 / 12.8 (J-tc-a's κ̂ assumed: same block types) |
| **J-iv-a adder** (stage A + B; EQ5's FLOP footing) + step 1 (+0.5 %) | **4.85** (3.5–7.65) | 6.1 / 8.0 (κ̂ 1.25 / 1.65) |
| **J-ta″ act adder** (EQ2's) + `map_step` sub-step (+0.1) | **8.6** (EQ2's range, net, + 0.1) | ≈ 10.8 / 14.0 (EQ2's κ̂ ≈ 1.25 / 1.63) |
| **all four act adders + contract** | **32.56** | **≈ 38.9 / 52.8 h** (≈ 1.6 / 2.2 days) |
| option, not in any adder: the `fd` gate cell (J-tc-a, 20 %) | 0.88 | 1.0 / 1.4 |
| option, not booked: J-ct-a-c as a stage-B cell | 1.4 | — |

**Hosts each adder needs** (already in the record's blocks, not re-booked here): EQ6 lean 15.7 (in every critic's base) for J-tc-a; EQ4 main 21.9 for J-ct-ag (stage A starts on the frozen EQ4 main checkpoint); EQ5 gates 10.4 for J-iv-a; EQ2 memory lean 25.45 for J-ta″.

**Set sums for scale only** (none ranked, none proposed; the final set is the operator's). On CCES2's base (anchor 146.9 + EN2 20.75 + EQ6 15.7 + cache 0.75 = 184.10):
- **+ J-tc-a and the contract:** 195.26, i.e. 10.58 / 13.02 / 16.27 home days at κ 1.3 / 1.6 / 2.0;
- **+ every act line with its host:** 184.10 + 32.56 + 21.9 + 10.4 + 25.45 = 274.41, i.e. 14.86 / 18.29 / 22.87 days.

**Baselines (the harness's, not re-booked):**
- v10's GRU, Mamba-2, GDN and linear attention;
- persistence and the per-stream mean;
- each line's own host without acts (EQ6 main, EQ4 main, EQ5 main, EQ2 memory);
- EQ4's filed share form (`nest.eq4_ctga`) as J-ct-ag's reference;
- all reading the same cleaned features (`fair.same_inputs`).

**Ablation predictions** (Principle 5; predictions, not results):
1. **Gap re-formation.** Without it, `gap_fold` fails on every act line at the first post-gap frame's draw and at the keep flag one frame later. With it, folded and unfolded runs agree to fp32 rounding.
2. **J-ct-ag against the share form** on a synthetic loop at β = 0: the share form's lift difference carries a past-dependent offset that tracks ẑ^act; J-ct-ag's is centred. At β > 0 both rise.
3. **K = 4 on counts:** the draw-minus-ghost log-lift at β = 0 has a negative mean of the delta method's size, shrinking as counts grow. At K = 1 it is centred.
4. **`iv.prior_her_null`:** on a synthetic population where her implied keys predict him and a live-style loop at β = 0, the joint Γ's her columns start at 0 and stay centred. Under ER6's prior they start at the population coefficient and, at pull on, relax back to it. His early-life NLL on Seamless worsens by less than seed spread (`iv.prior_null_cost`).
5. **`fd`, if run:** `tc.draw_as_ghost`'s NLL change shrinks by about the share p_f; her own-target NLL and every non-𝓗 quantity are unchanged to the bit.
6. **J-ct-a-c at 40 nodes against 20:** `ctg.centre_bias` falls on units with s > 6 and is unchanged below s = 4.

---

## 11. Every objection from the ES critics against ES6 (and the ET6 brief's items), with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCES1 ES6-m1 | Gauss–Hermite weights must be normalised (the raw ones sum to √π) | ϖ_j = w_j/√π, Σϖ = 1; `ctg.gh_weights_sum` | §3.2; I-7 |
| 2 | CCES1 ES6-m2 | the truncation bias has a free second-order repair | ζ_j = √(2v)·x_j per regime: at ε_max = 3, v = 0.9733 live, 0.9950 training. The private check leaves the bias at the Monte-Carlo floor at 3. **Found here:** 20-node quadrature error grows with the unit's scale (8·10⁻³ at s = 6), so **40 nodes**; `ctg.centre_scale` logged | §3.2 |
| 3 | CCES1 ES6-m3 | the sign of the K > 1 log-lift bias | **negative** (a spurious "her draw lowers his rate"), with size stated; rule (ii) bounds it; it reaches only h | §2 Proposition P |
| 4 | CCES1 ES6-m4 | "the bank needs one ghost" is too strong | G holds with the K-mean; only the swap form needs one ghost (slot 0) | §2 |
| 5 | CCES1 (join) | J-tc-a-h: the own-view rate would extend count-level exactness to pull on | ET4's slot; hosted unchanged under Lemma A; `nest.tca_h` | §3.1; I-11 |
| 6 | CCES1 ES1-S1 (bears on J-tc-a) | forward-tangent coverage misses J-tc-a's hard threshold in ê | value coverage in the contract group and in every act line's declaration check | AC-6; §7; I-6 |
| 7 | CCES2 ES6-T1 | the tie halves C̄₀'s ghost block | no repair (CCES2's ruling); the same holds for `ctg.c0_tie` | §3.2 |
| 8 | CCES2 ES6-T2; O-11 | EQ5's headroom: the CUDA context is outside the allocator | step 1 (Z recomputed) by default; device-level `mem.reserved`; 2.1–2.6 GiB; steps 2–3 pre-registered | §3.3; I-9 |
| 9 | CCES2 ES6-T3; §1.2 | the ghost tensor and law, C̄₀ in the declaration, registry entries, nest | I-2, I-5, I-7, I-11 | §8 |
| 10 | CCES2 O-1 | act families after a gap reuse the pre-gap draw and never advance the tracker | AC-5; Proposition C; §9.1's loop; the map path with acts runs `map_step` on the absence row | §2; §3.4; §9.1; I-1 |
| 11 | CCES2 O-2 | one ghost with one law | AC-4: K_g = max(K, 2) + 1, the law per regime, slot 0 exchangeable, the fresh key in the last slot | §1; I-2 |
| 12 | CCES2 (ET6 row) | EQ5 with T3 and ES6's memory plan as the default | T3 mandatory; step 1 default; device-level headroom | §3.3 |
| 13 | CCES2 (ET6 row) | J-ct-ag as EQ4's act form | `ctg.draw_form = ghost` by argument; O5-10; `ctg.c0_tie`; `nest.eq4_ctga`; the step written | §3.2; §9.2 |
| 14 | CCES2 (ET6 row) | EQ2's acts under the new draw re-formation | `map_step` on the absence row for acts-on configurations; `ta.gap_redraw`; `ta.gap_reenter_masked` | §3.4 |
| 15 | CCES2 (ET6 row) | each line's 0b group listed | four groups and the contract group | §7 |
| 16 | CCES3 ruling 1 | label owed beside the joint (pull, floor) row for the tie | written verbatim | §14 |
| 17 | CCES3 ruling 2 | label owed for `ghost_k`'s synthetic null | "an acceptance test of the numerics, not evidence about any behaviour" | §14 |
| 18 | CCES3 §3.4 (pull-on scope) | keep the printed residual and label it beside `keep_singular` | written verbatim | §14 |
| 19 | CCES3 (ET6 row); ES6 open 3 | ε_max unnumbered | **ε_max = 3**, by argument, one constant, never by loss | §4 |
| 20 | CCES3 (ET6 row); ES6 open 1 | the fresh-draw training arm written or refused | **written** as option `fd` (+11 tokens in its own setting), labelled for what it teaches his law, not in the first wave, with no admissible data rule for adoption; refused for J-iv-a and J-ta″ | §5 |
| 21 | CCES3 (ET6 row); ES6 open 5 | `ctg.draw_form` handed to EQ4's owner | filed here by the brief's ET6 row as engineering by argument; the share form kept as a nest | §3.2 |
| 22 | CCES3 §6 | J-ct-ag and J-ct-a-c are engineering forms; the choice is never Rule A on 𝓗 | by argument (exactness for any law, state size, length) | §3.2 |
| 23 | Report 144 | "ES6: the ghost law per regime in the host" | AC-4 and I-2 | §1 |
| — | **found here** | J-iv-a's joint solve inherits the population's her-key coefficient learned from implied draws | `iv.prior_her_null` (parametrisation; 0 tokens; PSD; T3 holds); label; `nest.eq5_jiva`; `iv.prior_null_cost` printed | §3.3 |
| — | **found here** | J-ta″'s W₀• holds an inherited association of her contexts with his futures | labelled, not representable to remove without changing EQ2 | §3.4 |
| — | **found here** | 20-node GH is not accurate on wide units | 40 nodes; `ctg.centre_scale` | §3.2 |
| — | **found here** | the folded sub-step left her pre-gap act pending for re-entry | `W.acts.null_act` on gap streams; `ta.gap_reenter_masked`, `acts.gap_redraw` | §9.1; §3.4 |
| — | **found here** | the implied-draw PIT would be contaminated by `fd` interactions | `acts.implied_pit` over f = 0 only | §5; I-8 |
| — | **found here** | J-ct-ag needs its own lesion and route | `ctg.draw_as_ghost`; O5-10 | §3.2; I-8 |

---

## 12. Comparison with existing operations

- **Attention** reads a window by content similarity. The act lines keep fixed-size states (a decayed who-changes-after-whom table, decayed key moments with a ridge solve, a test-time network) whose writes are partitioned by provenance. One part is indexed by a randomised input of the model's own, and is read by one readout only. Attention has no notion of a part of its memory that a head may not read, and no randomised source with a matched unused copy.
- **SSMs (S4, Mamba):** J-tc-a's and J-ct-ag's lines (1)–(2) are gated linear recurrences (decay a^C, gated write m). Their state, though, is a typed co-occurrence table with exposure marginals. Its rows are split into a randomised input, its placebo and the partner's events, with a structural mask on the readout. A diagonal SSM state has no row structure to mask, so no part of it can be certified unread.
- **Linear attention and fast weights:** the tables are decayed outer-product writes with a denominator, and J-ta″ is a test-time-trained fast-weight network (TTT, Titans). What the contract adds is the same across all of them: the act head reads a view certified to hold nothing formed with its own draws (certificate (a)), or a solve invariant to what those draws explain (certificate (b)). The draw's effect is estimated in a part the head never reads. **Kalman fast weights** carry a posterior over the weights. Here no posterior is carried. The certainty read is the count or the ridge, and the randomisation, not a prior, makes the her → him estimate unconfounded live.
- **LSTM / GRU:** one hidden vector. There is no sub-state that can be proved unread by a head, so none of Lemma A's partitions exists.
- **NTM / DNC:** learned addressing over a memory matrix. Here the address is fixed by the event type, lag and provenance, which is what makes the masks structural and certificate (a) checkable bit for bit.
- **What is new across the four lines:** a single contract under which four different trained recurrent states each carry the engine's own randomised experiment on its partner, where a negative-control exposure is available (J-tc-a, J-ct-ag), or an ITT regression on a randomised key (J-iv-a), or a masked partner network (J-ta″). Each keeps its acts provably blind to the result. None inherits an estimate of its own effect from the population it was trained on. To my knowledge no sequence model does this; ES6's and ER6's comparison rows hold for the details.
- **Causal-inference ingredients** (from memory, via CCER1 and CCES1): negative-control exposures (Lipsitch, Tchetgen Tchetgen and Cohen 2010); Monte-Carlo and quadrature centring of a known-law exposure; intention-to-treat estimation under randomisation; the total-effect null (CCES1's wording).

---

## 13. Ingredients, and what was left out

| Ingredient | Source | Where |
|---|---|---|
| J-tc-a's three lines, the ghost, the tie, the per-regime law | ES6; ER6 (EQ6 from X2 I29, I9, I7; X3 C3, B5, B7, B8, A8, A9) | the display; §3.1 |
| J-ct-a and its one-way partition | EQ4 §7 (EP2's sketch; X-files as cited there) | §3.2 |
| J-ct-ag and J-ct-a-c | ES6 §6; CCES1 ES6-m1, m2 | §3.2 |
| EQ5's influence moments, Γ♭, T1–T3, the Schur prior | EQ5; ER6 §2; CCEQ1's maximal-invariant argument | §3.3 |
| EQ2's test-time memory, the twin, the map path | EQ2; EP2; EO2 | §3.4 |
| EN3's act head, implied draw, clamped training draw | EN3; CCEM1 EM3-m2 | AC-1 to AC-3 |
| the typed guard, the certificates, the coverage traces | ER5 v10.3-1; ES1 v10.4-1; CCES1 ES1-S1 | AC-6 |
| the absence-row sub-step | CCER2 O-1; ES6 §7.1; CCES2 O-1 | AC-5; Proposition C |
| one population point, and no inherited estimate | the EQ/EP rounds' rule (CCEP3, CCEQ3); ES6 §3.3; CCES3 ruling 1 | AC-7 |
| the delta-method sign; Gauss–Hermite with matched scale | standard numerics; CCES1 | §2; §3.2 |

**Left out, deliberately:**
- a ghost or `fd` for J-iv-a and J-ta″ (each would change her code);
- adopting `fd` by any metric (every candidate metric is formed with 𝓗);
- the J-tc-a-h rate (ET4's slot);
- a parameter-only clock on 𝓗 to extend Proposition P's scope (+≈ 27 tokens; it would narrow where the singular-evening and keep levels act; CCES3 agreed with leaving it out);
- any change to EQ2's, EQ4's, EQ5's or EQ6's displays;
- a joint ghost bank (ET4's).

---

## 14. Settings rows (the [P-ET6] column; nothing decided; no default)

| Switch | J-tc-a closed | J-ct-ag | J-iv-a | J-ta″ |
|---|---|---|---|---|
| **No-place list** (incl. L25, L27) | no place: no row reads C's draw or ghost rows, h, or any contrast | no place (as EQ4) | no place: no row reads Γ or Γ♭ | no place (EQ2 §14.2) |
| **`seek.forecast`; L27's handle note** | §6's sentence; certificate (a); formed in this life only (tie); "on" not representable; the record's "off" held in no state; every guard broader than off. **Nothing decided.** L27: no place | the same, in event-count form; O5-8, O5-10 | §6's sentence; certificate (b) with T3; the joint Γ's her columns born at zero (`iv.prior_her_null`); B4′, B4″ prices, never live with acts | §6's sentence; certificate (a) masked code; W₀•'s inherited association labelled |
| **`omission.stings`** | his mark only, timed by S^χ•; results split by `tc.source`; her draw and ghost rows outside | written by construction (B without N); the ghost row is a never-rendered draw of hers, outside; no signed her row | written by construction (n.s.) | not separable (an ordinary innovation) |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | C ← C̄₀ whatever the pull; under the tie a drain zeroes the contrast | C ← C₀; under `ctg.c0_tie` a drain zeroes the contrast | toward S₀; under `iv.prior_her_null` a full drain zeroes the joint Γ's her columns | toward W₀; "a drain of his network only does not reach her acts" |
| **`own.time`** | only fades, through AC-5's sub-step | only fades; "moves" n.r. | "moves" advances the key ring; "only fades" holds it | only fades; "moves" n.r. |
| **ϑ_N** | no site | no site | no site (warning) | no site (warning) |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | K4 at (0.4, 0.2, 0.4) on the kept columns, per vendor; the others no place | as EQ4 | as EQ5 | as EQ2 |
| **Singular evening; `keep_singular`; keep criterion** | G5: a frame's mass × n, draw and ghost rows included (the ghost row is a K-mean, ≤ 1). **Label: "at keep or ς levels above off, and at pull on, the draw and ghost rows also differ by her draw's effect on her own later weights; printed, not removed."** No level chosen | the same label | EQ5's G5 line | EQ2's G5 per arm |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only; no place | erase only | erase only; n.r. | erase only; n.r. |
| **Joint (pull, floor) row; prior pull** | every cell representable; birth at C̄₀ with the tie. **Label: "under the tie, at pull on her draw-against-ghost contrast relaxes toward none, not toward the population's; the population's her → him contingency is held in both rows equally, so her forecast of him at birth keeps it."** None chosen | the same label for `ctg.c0_tie` | **label: "on the influence line with acts, the population point holds no her-key coefficient: her influence on him is estimated from this life only, at every cell; the population's his-side moments are kept."** None chosen | (off, > 0) raises (n.s.); label for W₀• |
| **Permanence floor** | sets a rate only; no level chosen | the same | the same | the same |
| **`attn.feeds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `hostile.binds`, `ache.ages`, `disclose.valued`, guests' templates** | no place | no place | no place | no place (`ache.ages`: no deficit) |
| **Principle 3** | `strong` live; `complete` booked, labelled broader; `p3.tc_a_state` | as EQ4 | as EQ5 | as EQ2 |
| **D19** | D19-tc evaluation, read by nothing | D19-e evaluation | D19-e `iv_R` | D19 in EN2's form |
| **Engineering settings this file fixes (never operator rows, never Rule A on 𝓗)** | ε_max = 3; `ghost_k` and its rule (label: "the synthetic null is an acceptance test of the numerics, not evidence about any behaviour"); the ghost law per regime; `tc.c0_tie`; `fd` (option, unbooked) | `ctg.draw_form = ghost`; `ctg.c0_tie`; GH constants (J-ct-a-c); `fd` (option) | T3; step 1 by default; `iv.prior_her_null` | the `map_step` sub-step; ε_max |

---

## 15. What could reach Claude, and what is left open

**What could reach Claude.** Nothing, as numbers or words (Principle 4). Every export comes from her code, which reads only her masked view. Ghosts, the twin and the fresh key are never rendered. No fixed text is proposed.

**Left open (recorded; nothing settled here):**
1. **`fd`'s adoption.** No admissible data rule exists. It needs a critic's argument booked in a report, if ever.
2. **Proposition P's scope at pull on** waits for ET4's J-tc-a-h. Elsewhere the residual is printed.
3. **`iv.prior_her_null`'s cost** to his early-life forecast is printed, not bounded in advance. It is a parametrisation by argument (as the tie was), for the critics to confirm or refuse.
4. **J-ct-ag's κ̂** is assumed equal to J-tc-a's until `perf.block_profile` measures it.
5. **EQ5's first-gate headroom** (2.1–2.6 GiB on arithmetic) is thin at its low end. The pre-registered order covers it.
6. **ε_max = 3** awaits countersignature by EN3's line in a later round. It is fixed in the registry until a booked repair changes it.
7. All prices and memory rows are arithmetic. `perf.block_profile`, `perf.flat48d`, `perf.chol97` and `mem.reserved` replace them on both cards.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
