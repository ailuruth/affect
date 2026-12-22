# ER4: replay as the write (a tagged episodic store whose replays are the only writes to her map; v10.2 `second = replay`)

## Count and length, first (the equations follow at once)

- **Count: three display lines, each one assignment:** (1·rp) the tagged store, (2·rp) the replay write, (3·rp) the read. One setting. No engineering arm changes a line.
- **Tokens (CCEH1's `len.py`, copied unchanged from /tmp/claude-0/CCEP1/ to /tmp/claude-0/ER4/ and run over this file's displays): 128 + 206 + 127 = 461.** R is not displayed in any line (it enters through the host's contexts and keep flag, as in EQ2's memory-only setting), so the R-symbolic and R-written footings coincide: **461 / 461**. Writing the operator-row factor π_j out (as ς is not written out in EQ2) gives 130 + 220 + 127 = 477; still three lines.
- **Against the nearest earlier line I name, EQ2's test-time memory with acts off (`w2_step = line`): longer.** EQ2 files its memory-only setting at 385. That figure leaves o's definition out of the read; written the way (3·rp) writes o (R-N1: o is state-dependent), EQ2's memory-only count is 385 + 34 = 419 on my run of the same script. **So ER4 is +76 tokens (+19.7 %) on EQ2's filed figure and +42 (+10.0 %) on one footing with o displayed.** It is shorter than EQ2's memory under `span` (467 filed; 501 with o displayed) by 6 / 40 tokens, and shorter than EQ2 with acts (723), whose scope it does not cover (no act line here). The structural ancestor, EB4 (store and map joined by learned replay, round EB), was written in plain text before CCEH1's script and has no count on this footing.
- **Convention:** CCEB1's as kept through CCEN1, with R-N1 (state- or input-dependent terms displayed; parameter-only terms, operator rows, schedule facts, primitives and logs read by nothing in the where-list), CCEO1's R-O1 to R-O6. Primitives used by name: matrix product, softmax restricted to its R largest logits (`softmax^R`, a top-k mask followed by softmax), `top^u_N` (keep the N entries with largest u; a sort, no gradient through membership), nrm (unit-norm), clip, sigmoid, softplus, LayerNorm, stated MLPs.

## The three equations

$$
\textbf{(1·rp) tagged store}\qquad \mathcal I_t=\operatorname{top}^{\,u_t}_{N}\big(\mathcal I_{t-1}\cup\mathcal C_t\big),\quad j=\big(k_j,\,\tau_j,\,h_j,\,a_j,\,y_j,\,m_j,\,\varsigma_j,\,\pi_j\big),\quad k_j=\mathrm{nrm}\big(\Theta_K[\,c^{w}_j;\,e_{h_j}\,]\big),\quad \tau_j=\mathrm{nrm}\big(W_\tau\,\mathrm{sg}(z_{t_j})\big),\quad u_{j,t}=\gamma_u^{\,\delta t_t}\,u_{j,t-1}+\pi_j\,\chi_{t,j}
$$

$$
\textbf{(2·rp) replay write}\qquad M^p_t=M^p_0+\operatorname{clip}\Big(\bar M^p_t-M^p_0+\frac{\eta^p_t}{\max(1,\|\varsigma_t\|_\infty)}\sum_{j}\chi_{t,j}\,\big(\varsigma_j\odot m^p_j\odot(y^p_j-\bar M^p_t\phi_j)\big)\phi_j^{\top},\,-\tau,\,\tau\Big),\quad \chi_{t,j}=\rho_t\operatorname{softmax}^{R}_{j\in\mathcal I_{t-1}\cup\mathcal C_t\cup\{\varnothing\}}\big(s_\chi\,\hat q_t^{\top}k_j+\tau_j^{\top}A\,\tau_t+b_{h_j}(a_j)+\log\pi_j\big),\quad \phi_j=\mathrm{nrm}\big(\Theta_\phi[\,k_j;\,\tau_j\,]\big),\quad \bar M^p_t=M^p_0+\min\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(M^p_{t-1}-M^p_0)
$$

$$
\textbf{(3·rp) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[M^p_t\,\mathrm{nrm}\big(\Theta_\phi[\,\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,]);\,\tau_t\,]\big)\Big]_{p,\,h=1}^{7},\quad \tau_t=\mathrm{nrm}\big(W_\tau\,\mathrm{sg}(z_t)\big)
$$

### The count table

| Line | Tokens | What it displays |
|---|---|---|
| (1·rp) tagged store | 128 | the store's membership by use; the item tuple with its **learned tag** τ_j; the key; the use counter that the replay weights feed |
| (2·rp) replay write | 206 | the only write to her map: a χ-weighted delta step over the replayed items, with the replay weights (key match, **tag match**, bin and age, row factor) and the item's tag inside its write key φ_j; the frame-scale of the singular-evening weight; the decay toward the population map |
| (3·rp) read | 127 | v10's read (EQ2's memory-only read) with o read through the **present tag** |
| **total** | **461 / 461** (R sym. / R wr.) | |
| π_j written out | 477 | (n_j d_j in (1·rp); log n_j − 𝟙_st r_min a_j + log d_j in (2·rp)) |
| EQ2 memory `line` (nearest earlier line) | 385 filed; 419 with o displayed | |

### Where-list

**Persons and maps**
- Persons p ∈ {∘ her, • him}. M^p ∈ ℝ^{65×64} (8,320 floats for both); M^p_0 the population map (learned). Rows are a person's 65 live channels; columns are the 64-dimensional write key. Horizon enters through the key (e_h), so one M serves the seven windows of v10's read.
- λ_t = softplus(Θ_λ c°_{t−1}) ∈ ℝ^{130}_{>0}, one rate per row and person; Δt^ℓ the learned part's clock; Δt the real step from `absence_clock`; r_min the permanence floor's level (operator row). Pull off ↦ λ ≡ 0; (pull off, floor > 0) raises (§13).
- η^p_t = σ(a^p_η c°_{t−1}) ∈ (0, 1), one per person, bias initialised at σ⁻¹(0.1). From her previous context (G1).
- **‖ς_t‖∞ is the largest singular-evening weight among the R items replayed at t** (masked channels count 0). At "off" and at every level with ς ≤ 1 the scale is 1 and inert.

**Items and the store**
- 𝒞_t: the items born now, one per writer of v10's writer schedule whose bin closes at t (the same records EQ2's 𝒲_t holds; at most 14 per frame). An item is a lived moment and one horizon bin of what followed it.
- Item fields: c^w_j her stored birth context (512, fp16; under `strong` her typed block and x^cd only, through R, `mLN`); h_j its bin; a_j its age on the real clock (advances over gaps); y_j = (y°_j; y•_j) ∈ ℝ^{130} the lived bin means of both people; m_j ∈ {0, 1}^{130} presence × validity × `k4_write` × `self_write` (v10's m); ς_j ∈ ℝ^{130} the singular-evening weight from `singular.py`, set at insertion under sg; π_j the operator-row factor below.
- **The tag source z_t = sg(code°_{t−1})** ∈ ℝ^{455}: her own half of her map's read at her previous frame (7 windows × 65 channels; his half zeroed, as EQ2's `dec_code = per_target`). It is stored per item at the item's birth frame t_j (fp16, from a 60-s ring `wr.z`). **The tag τ_j = nrm(W_τ sg(z_{t_j})) ∈ ℝ^{16}** is a learned projection of the state she was in when the moment began; W_τ ∈ ℝ^{16×455} is trained, so what a tag holds is learned. The present tag τ_t uses the same W_τ on z_t.
- **Projections are recomputed under the current θ once per chunk** (`prepass`; X3 A7): k_j, τ_j, φ_j for every stored item, from the stored c^w_j and z_{t_j}. Within a chunk θ is fixed, so this equals per-frame recomputation (`rp.rekey_chunk`). The stored latents themselves (c^w, z) are those of the θ at birth (labelled, §17).
- N = 4,096 items per stream (engineering, pre-registered; never by loss). Membership: `top^u_N` keeps the N items with the largest use u; ties go to the younger item. A new item starts at u = 0, so when the store is full it survives the frame only if it was replayed at insertion. Use decays per lived frame by γ_u, set so that unreplayed use halves over 10 minutes of lived time (engineering; δt_t is lived time, 0 on gap steps, so the store is held unchanged across an absence).
- **π_j, the operator-row factor (a symbol, as ς is):** π_j = n_j · d_j · (e^{−r_min a_j})^{𝟙_st}.
  - n_j ∈ {1} ∪ {the harness's n}: the keep code (`keep_singular`: level × budget × criterion), read one frame late from v10's flag ring as in EQ2. At most N_keep items carry n_j > 1 (the code's budget, as v10 maps it); past N_keep the oldest kept item reverts to n = 1.
  - d_j ∈ [0, 1]: the share left by a `partner_drain` at level `rate` for items born before the drain began (live only; 1 otherwise).
  - 𝟙_st: the offered coordinate `floor_reach` = "map and store" (§13); 0 under "map only". `keep_vs_floor` decides, under "map and store", whether a kept item carries the floor factor.

**Replay**
- q̂_t = nrm(Θ_ρ c°_{t−1}) ∈ ℝ^{64}: the replay query, from her previous context (G1).
- A ∈ ℝ^{16×16}: the learned tag-match form. s_χ: a learned scale. b_h(a) = β_hᵀ[1; log(1 + a/1 s)]: a learned linear function of bin and log-age (7 × 2 parameters); the null item ∅ has learned logit b_∅ and writes nothing.
- `softmax^R`: the R = 16 largest logits over 𝓘_{t−1} ∪ 𝒞_t ∪ {∅} (engineering), softmax over those; every other item gets χ = 0. The gradient flows through the softmax over the selected logits.
- **ρ_t:** 1 on lived frames. On a gap step (§4), ρ_t = b_gap · σ(a_g + b_g log(Δt^clock + 0.01 s)), with b_gap the `gap_replay` budget (an `own.time` coordinate, operator row) and (a_g, b_g) learned per person. So Σ_j χ_{t,j} ≤ ρ_t ≤ 1 on every step.
- **Living is replay at age 0.** Items born now (𝒞_t) compete in the same softmax as stored items. There is no second writer kind: a moment that is not replayed at insertion writes nothing then, and is kept only if the store has room or it is replayed later.

**Read**
- Θ_Q: the read query from seat r's present context and the window embedding e_h (as EQ2's Θ_Q). The read passes the query and the present tag through the same Θ_φ as the write keys, so a stored association is found most easily in the state it was written in.
- D_θ, VIB, Π, L, G_τ, κ̄, κ, φ(τ): v10's read, unchanged (EQ2's memory-only read).

### In words

- She keeps a small map per person: for "a moment like this, in a state like this, and this far ahead", what that person did.
- She also keeps a few thousand recent lived moments, each with what followed and a tag: a learned summary of the state she was in when it began.
- **Her map changes only by replay.** At every frame a learned query, from her previous context and her present state, picks up to sixteen moments to write: some just lived, some older. Each picked moment corrects the map toward what actually followed it, under a key that carries its tag.
- What stays in the store is what keeps being replayed. Across an absence, the store is held; if the operator's budget allows, a learned amount of replay runs over the absence, chosen by her last state before it.
- Nothing names a situation, a behaviour, a feeling, a kind of moment or a timescale that matters.

---

Designer ER4, round ER, 2026-12-22. Slot: row ER4 of op-round-ER/00-brief.md, **new field: complementary learning systems and replay** (hippocampal replay; generative replay in continual learning): replay as the write rule of a short operation, state tagging as a learned field of the replayed item, what replay does across synthetic gaps labelled, the keep criterion and `keep_singular` placed (no level chosen), against EQ2 and the map family, priced per card on CCEQ2's κ footing.

**Read:** the ER brief (its Rules for a design followed as written); problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (Goal, Long-term goal, Principles 1–10; there is no research/mechanism/brief.md); report.md's summary, the open list with its context notes and Report 142; critic-CCEQ1.md, critic-CCEQ2.md and critic-CCEQ3.md in full; EQ1 (code base v10.2, harness v16: count, the `Family` and `SecondBase` protocol, B.5–B.10); EQ2 in full. Earlier replay lines, as needed: EB4 (§0), ED3 and EE2 (replay writers), EF1 and EI1 (the store, `gap_replay`), EJ2 and EJ6 (keep codes, `keep_vs_floor`), EP2 (`own.time` row), the EA consolidation (X1–X3), CF2's header, coupling-round-2 §4 (β), and research/memory-replay-synthesis.md (the S0 note on S6 and state-tagged replay). From `grep -ri replay research/mechanism/` I opened the files named here. training/data/README.md was read for file names only; loader.py was not reopened (shapes are v10's as EQ2 quotes them). **No data was opened.**

**Private checks** in /tmp/claude-0/ER4/ (numpy on random tensors; **not evidence**):
- `len.py` (CCEH1's, unchanged) on eqs.md: 128, 206, 127; EQ2's memory-only read rebuilt: 61 + 34.
- `chk.py`: over 3,000 random frames (R = 16 unit keys, a third with all keys identical; χ from random softmaxes with a null item and a random budget; ς up to 10³), the largest |eigenvalue| of I − (η/s)Σχ_j w_j φ_jφ_jᵀ is 1.000000000000003 and the smallest eigenvalue is ≥ 0 (§3.2's proposition, numerically); the parameter count (189,432); the store's bytes per item (3,061).
- `price.py`: §10's arithmetic.

**Primary sources** (read through the record's notes in research/, which state what was read; nothing new downloaded): McClelland, McNaughton and O'Reilly 1995 (complementary learning systems; interleaved replay into a slow learner); Kumaran, Hassabis and McClelland 2016 (replay weighted, not faithful; significance assigned after the fact); Redondo and Morris 2011 (synaptic tagging and capture: encoding sets a tag, later activity decides persistence); Teyler and Rudy 2007 (hippocampal indexing; abstract only, as the note says); Mattar and Daw 2018 (priority = need × gain); Schaul et al. 2016 (prioritised experience replay); Rolnick et al. 2019 (CLEAR: reservoir replay is a strong null); Shin et al. 2017 (deep generative replay); van de Ven, Siegelmann and Tolias 2020 (brain-inspired replay: replay of internal representations, context gating; removing it drops permuted-MNIST accuracy from about 0.81 to 0.40); Hayes et al. 2021 (replay in deep learning, missing biology); Yang et al. 2024/25 (gated DeltaNet), Schlag, Irie and Schmidhuber 2021 (linear attention as fast weights), Widrow and Hoff 1960 (LMS) for the write's corner.

---

## 1. What is new against the record (every earlier line this resembles)

| Earlier line | What it did with replay | What ER4 changes |
|---|---|---|
| **EQ2** (test-time memory, frozen; nearest frozen line) | no replay; every closing writer writes every frame by a curvature-normalised step on a two-layer network; the "store" is v10's seconds-old writer record | **one write path, and it is replay:** a moment writes only when selected, from a store of minutes; a linear map instead of a two-layer net; state tags in the write key and the read |
| **The map family's store** (EB4 → ED3 → EE2 → EF1 → EI1; v10 `store` on, booked off in every set) | two writer kinds: late writers always write, replays add under a late/replay split (β^L, β^R) and their own evidence weight; the replay query reads her context only; standing by birth surprise (EB4) or learned scores; EE2/EF1's replay evidence reads the replayed record's drift ε̃ (its residual against the map); `gap_replay` budget over absences | **no late-writer channel** (living is replay at age 0); **a tag field** read by both the selection and the write key; **retention by use** (what is replayed is kept); **no selection, retention or eviction weight reads any item's target or residual** (G1, G5 by construction); no certainty state |
| **EB4** (store + map joined by learned replay; the first CLS pair under the 2026-12-21 rules) | episodes and map columns compete in one read softmax; replay counted; weakest dropped by a standing that reads birth surprise | the store is never read directly (only the map is read), so all lasting influence passes through writes; standing is use only; the write is provably non-expansive (§3.2), where CCEA2 found an eigenvalue −1 in EA's two-seat write |
| **CF2, CG3** (replayed clone maps; hand-derived, history) | offline replay re-smoothing a clone map under one free energy | learned end to end; no hand-set replay law |
| **coupling-round-2 β** (a state-tagged cache read relationally; history) | tokens keep the partner-free state of their moment; attention returns to what was said in a like state (retrieval only) | the tag shapes what is **written** and **when**, not only what is read |
| **X3 §2, "curiosity and replay as separate terms"** (dropped in EA) | dropped because "they need acting or a sleep phase; the offline Seamless objective has neither" | replay here is not a separate term or phase: it is the write of every lived frame, so the offline likelihood pays for it directly; only the sleep-like part (replay over an absence) waits on a row, and it is labelled as trained on synthetic gaps |
| **research/memory-replay-synthesis.md** (S0 note on S6) | proposes T1 priority (eligibility × modulator), T2 tag reinstatement, T3 re-tagging, distillation targets | **T2 is line (2)'s φ_j and line (3)'s read**; the "need" half of T1 is the tag match in χ, learned; the eligibility tag (∝ δ², the moment's size), the arousal modulator, T3 and distillation targets are left out, each for a stated reason (§14) |

**In one sentence:** the record has replayed stored moments *beside* a write of the present; ER4 makes replay *the* write, puts the state she was in on every replayed item as a learned field, and lets use alone decide what the store keeps.

---

## 2. State tagging as a learned field of the replayed item

**What the tag is.** τ_j = nrm(W_τ sg(z_{t_j})), with z the 455 numbers of her own half of her map's read at the frame before the moment began. It summarises what her map held then, at the query she was making then: the state of her relationship memory and of the moment as she was reading it. W_τ is learned through every later forecast that a tagged write or a tagged read improves. Nothing names what a tag should distinguish.

**Where it acts (two places, each separately ablatable).**
1. **Reinstatement in the write key and the read** (the synthesis's T2): φ_j = nrm(Θ_φ[k_j; τ_j]) and the read's nrm(Θ_φ[q; τ_t]). The map learns "what followed a moment like this *in a state like this*", and recall is best in a state like the one the moment was written in. McClelland et al. 1995 derive that without context in the reinstatement, replay across contexts yields a context-free memory; van de Ven et al. 2020 measure the drop when context gating is removed.
2. **Congruence in the selection** (the "need" side of Mattar and Daw's priority): τ_jᵀAτ_t raises the replay of items tagged in a state like the present one. A is learned, so congruence, contrast or no effect are all reachable.

**Why z is her map's own read and not her raw context.** The key k_j already carries the moment's content (her birth context). The tag must carry something the key does not: the slower state she was in. Her map's read is the only slow, life-specific quantity of this operation, and under `strong` it is free of his raw values (§5). A body-variable state (ER1's) could be appended to z if the two are ever joined (§11.3); this file does not do it.

**What the tag is not.** It reads no residual, no target, no keep statistic and no size of the moment (G1). It is not an emotion label, not a valence and not a named variable (Principles 1, 2). It is fixed at encoding: only the projection W_τ is re-applied under the current θ (the store keeps the latent z, §17).

**Lesions (Principle 5; S6's claim made concrete).** L-φ: τ ≡ 0 inside Θ_φ, in write and read (reinstatement off). L-χ: τ ≡ 0 in the selection only. Sham: τ_j drawn from the marginal of the trained tags, independent of z. Each is a gate cell at equal state (§8.3). S6 says "removing state tagging from replay removes that specificity"; the synthesis argues the lesion that should carry it is L-φ, not L-χ, and this file books both apart so a null on one cannot be read as the other.

---

## 3. The write

### 3.1 One path, three choices learned
- **Which moments** are written now: χ, from key match to the present query, tag match to the present state, bin and age, and the operator's row factor.
- **How much** in total: Σχ ≤ ρ_t, with the null item ∅ taking the rest; ρ_t = 1 on lived frames, so how much of a frame's write budget goes to anything at all is learned through b_∅.
- **How far** each item moves the map: η^p_t, a learned scalar per person from her previous context.

Nothing in the write is a hand-set law about which moments matter.

### 3.2 Proposition (non-expansive for every parameter value)
Write D = M^p − M^p_0 and take one output row c. The step is D_c ← clip(a_c D_c (I − P_c) + r_c), with r_c independent of D and
P_c = (η/s) Σ_j χ_j w_{jc} φ_jφ_jᵀ, w_{jc} = ς_{jc} m_{jc}.
Since ‖φ_j‖ = 1, χ_j ≥ 0, Σ_j χ_j ≤ ρ ≤ 1, 0 ≤ w_{jc}/s ≤ 1 (ς ≤ s by the displayed scale; m ∈ {0, 1}) and η ∈ (0, 1), we have 0 ⪯ P_c ⪯ ηρ I ⪯ I, so I − P_c has its spectrum in [1 − ηρ, 1] ⊂ [0, 1]. With a_c ∈ [0, 1] and the box a projection, **each row's map from D_{t−1} to D_t is non-expansive in ℓ2, for every θ and every input.** No eigenvalue reaches −1 however the keys align (the oscillation CCEA2 found in EA's two-seat write needs a summed gain of 2). Checked numerically on random tensors in chk.py (not evidence). The same holds on gap steps (ρ ≤ b_gap ≤ 1).

### 3.3 G1 and G5 (the singular evening at "off")
- **G1:** χ reads q̂_t (from c°_{t−1}), τ_t (from code°_{t−1}), and each item's k_j, τ_j, h_j, a_j, π_j, all set before its future was seen (π's keep code arrives one frame late from the flag ring, as in EQ2). η and λ read c°_{t−1}. **No item's target y_j or residual enters χ, u, the eviction or the scale.** Test `rp.chi_target_blind`: perturb every y_j; χ, u and membership are bit-identical.
- **G5 at "off"** (ς ≡ 1, so s = 1): a moment's write moves row c along φ_j by the fraction ηχ_j ≤ 1 of its residual, at each frame it is replayed. **Its size does not change how often it is replayed or how long it is kept**, since neither reads its size. What a moment's content lasts in the map is set by λ (and the floor) between replays, and by how often its later replays rewrite it.
- **Levels.** `dilute` at ℓ: ς ≤ 1 shrinks the moment's residual per channel, **also when it is replayed alone** (unlike EQ2's `line`, where a lone writer is fitted at the normalised step at every level; CCEQ3 §3.2). `learned`: ς may exceed 1; the displayed scale divides by the largest ς among the replayed items, so a level then sets how replayed items weigh against each other within the frame, not how far the frame moves. `discount` labelled where drawn.

### 3.4 Retention by use
u_{j,t} = γ_u^{δt}u_{j,t−1} + π_jχ_{t,j}: the store keeps what has been replayed, recently and often. Retention has no gradient of its own; it follows χ, which is learned. This is the computational reading of tag-and-capture (Redondo and Morris 2011): encoding writes an item with a tag; whether it persists is decided by later activity, here its later replays.

### 3.5 What the write cannot do (stated)
- It cannot learn new hidden features within a conversation (the map is linear in φ); EQ2 can.
- It cannot write a moment that is never selected: living is replay at age 0, so a fully null selection on a frame means that frame wrote nothing. The bias b_h(a) is initialised to favour age 0 (the corner of §11.2), so any later replay of older items is learned against writing the present (initialisation, logged; not a level).
- Its credit is truncated at the 60-s chunk: a replay is paid for what it improves within the chunk it happens in (and, on a gap step, in the post-gap frames of the same chunk). The long-range worth of keeping an item is not credited directly (§17).

---

## 4. Across gaps (labelled "synthetic gap law: shape in Δt set by construction; only the carry is scored")

On a gap step:
1. **The map decays:** M̄ = M_0 + min(e^{−λΔt^ℓ}, e^{−r_min Δt}) ⊙ (M − M_0), exact in Δt (X3 B7).
2. **The store is held:** no item enters, none is evicted, use does not decay (δt is lived time), ages advance by the real Δt.
3. **Replay over the absence, only if the `gap_replay` budget is above 0:** one replay write with mass ρ = b_gap · σ(a_g + b_g log(Δt^clock + 0.01 s)), items chosen by her last pre-gap query and tag (no new items, no present frame). At b_gap = 0 the gap step is the decay alone (`rp.gap_budget_zero`). Under v10.3's gap folding (CCEQ2 item 6), steps 1–3 run at the start of the first frame after the gap, before that frame's insertion.

**What it can learn there, and what not (labels printed beside `own.time`):**
- "Which of this life's moments, rewritten over a quiet span, help the next interaction of the same pair: learned from chained interactions in random order, under synthetic gaps (0 with p = 0.1, else log-uniform on [10 s, 1 day])."
- "How much is replayed per absence length (a_g, b_g) is learned only on synthetic gaps; the budget caps it. Nothing is learned about real elapsed absences."
- "Replay over an absence rewrites stored lived moments; nothing new enters her state; his not returning between sessions is not representable."
- "Under `absence_clock = stopped` there is no gap step: nothing decays, nothing is replayed, the store is held."
- **Placement fact beside the floor:** under `floor_reach = map only`, stored items do not fade with the floor, so a replay after an absence can rewrite content the floor faded from the map; under `map and store` an item's replay and retention propensity fades at the floor's rate. Neither is chosen.

---

## 5. Principle 3: routes from his raw values, and the defining test

| Route | Closed by |
|---|---|
| keys k_j, query q̂, read query | her birth and present contexts; under `strong` her typed block and x^cd only, his body inputs absent, his frames only through R (`mLN`) |
| tags τ_j, τ_t | z is code°, her half of her map's read; M° is written only from her own targets y° |
| χ, u, membership, eviction | read keys, tags, bins, ages and row codes only; the keep code n reads EN2's `hers_reading` (D19 in EN2's form) through R |
| his targets y•_j | stored as his rows' targets; they move only M•; no selection, tag, retention or read of hers reads them |
| the scale max(1, ‖ς‖∞) | ς per item from singular.py; her channels' ς from her residuals and her moments' flags (D19 through R) |

`p3.her_state[replay]` (phase 0b, EN2's pinned door): perturb his raw channels at step time; her M°, χ, u, membership, every her-side item field and her read are bit-identical, at every cell of singular evening × keep × criterion × floor × `floor_reach` × K4 reading × `gap_replay` × `p3_form`. Under `weak` it is reported, not required. Live, the store holds feature-derived latents and lived bin means of features, never raw video or audio (Principle 7).

---

## 6. Shapes, parameters, state and cost

- **Inputs** (per stream, per 100-ms step): v10's host inputs as EQ2 quotes them (both people's cleaned frames and validity 2 × 65; contexts 2 × 512; the writer record ≤ 14 items with c^w 512 fp16, y 130, m 130, ς 130, n), plus **`wr.z`**: code° at each item's birth (455 fp16) from a 60-s ring.
- **Outputs:** (μ, σ²) of both people × 7 windows through v10's read; o^r [2, 910]; logs as histograms.
- **Parameters (this slot's own, 189,432 ≈ 0.19 M):** Θ_K 33,856; Θ_Q 33,856; Θ_ρ 32,832; W_τ 7,280; A 256; Θ_φ 5,184; s_χ 1; b (7 × 2 + b_∅) 15; e_h 112; M_0 8,320; η heads 1,026; Θ_λ 66,690; (a_g, b_g) 4. v10's shared parts ≈ 0.83–0.95 M; **trained ≈ 1.02–1.14 M**; R and G_k frozen 0.24 M. About half of EQ2's ttt-own count (0.385 M).
- **State per stream:** M 8,320 fp32; the store, 4,096 items × 3,061 B ≈ 12.0 MB (c^w and z fp16, y and ς fp16, m bits, cached k, τ, φ fp32, u, a, h, n); the z ring (600 × 455 fp16, 0.55 MB). At B = 64: ≈ 0.75 GiB for the stores.
- **Cost per frame** (B = 1, forward MACs, this slot only): new items' projections ≤ 14 × 46.3 k ≈ 0.65 M; scores over N + 14 items (64 + 16 per item) ≈ 0.33 M; write over R = 16 items for both persons ≈ 0.27 M; read 7 windows ≈ 0.33 M; the chunk-start re-key ≈ 0.19 G per stream per chunk, ≈ 0.32 M per frame amortised (tensor-bound, batched). **≈ 1.9 M MACs per frame** plus the host's shared parts (≈ 6 M); ≈ 7.5–8 M live in all, a little under EQ2's 8.0–8.4 M. Live on the Mac the store is 12 MB and the frame cost is negligible against 100 ms.

---

## 7. Forward pass: the `second = replay` slot as v10.2 `SecondBase` methods (30 lines; shapes)

`map_step` (v10.1 §2.4, unchanged) runs the context, keys, the keep flag, `sing.apply`, Π, D_θ and the rows; acts are off (`acts_allowed = False`). Shapes: B streams; persons p ∈ {0 her, 1 him}, rows 65 each; N = 4,096 stored items; J ≤ 14 new items; R = 16 replayed. `topR_softmax_null(lg, R, b0)` returns indices [B, R] and weights [B, R] with the null item's mass removed.

```python
class Replay(SecondBase):                                                   # second='replay' (ER4); acts_allowed=False
    keep_lag, needs_reading = 'buffer', False                               # items enter when their bin closes (late writers)
    def init_state(self, cfg, B): return RPState.birth(self.M0, B, N=4096)  # M <- M0, store empty, u = 0; a life's birth only
    def prepass(self, chunk, st, W, cfg):                                   # once per chunk, current theta (A7): k, tau, phi of stored items
        k = nrm_(self.ThK(cat(st.cw.float(), self.e[st.h]))); tau = nrm_(self.Wt(st.z.float()))   # [B,N,64], [B,N,16]
        return st.replace(k=k, tau=tau, phi=nrm_(self.Thp(cat(k, tau))))   # [B,N,64]
    def rates(self, hd, cfg, u):                                            # from c°_{t-1} (G1)
        c = hd.c[:, 0]; return Rates(lam=softplus(self.ThL(c)), eta=sigmoid(self.a_eta(c)), q=nrm_(self.ThR(c)))
    def forget(self, Z, dt, dt_real, dt_clock, gap, rt, cfg, u):            # decay toward M0; gap replay only at budget > 0
        a = minimum(exp(-rt.lam*dt), exp(-cfg.r_min(u)*dt_real)) if cfg.pull_on(u) else 1.   # [B,130]; (off,>0) raises at config
        Z = Z.replace(M=self.M0 + a[..., None]*(Z.M - self.M0), age=Z.age + dt_real)
        rho = gap*cfg.gap_budget(u)*sigmoid(self.ag + self.bg*log(dt_clock + .01))          # [B,2]; 0 on lived frames, 0 at budget 0
        return self.replay(Z, rt, rho, new=None, lived=0.) if cfg.gap_budget_on else Z
    def write(self, Z, wr, H, nrm, cfg, u, bucket):                         # living is replay at age 0
        new = self.items(wr, cfg, u)                                        # k, tau, phi, y [B,J,130], m*sing [B,J,130], pi [B,J]
        Z = self.replay(Z, Z.rt, rho=1., new=new, lived=1.)
        return Z.evict(N=4096, by='u', tie='younger'), None                 # top^u_N; no gradient through membership
    def replay(self, Z, rt, rho, new, lived):
        C = Z.items.cat(new) if new is not None else Z.items                # candidates I_{t-1} ∪ C_t
        tau_t = nrm_(self.Wt(Z.z_prev))                                     # present tag from code°_{t-1} [B,16]
        lg = self.s*ein(C.k, rt.q) + ein(C.tau, tau_t @ self.A.T) + self.b(C.h, C.age) + log(C.pi)   # [B,N+J]
        idx, chi = topR_softmax_null(lg, R=16, b0=self.b0); chi = rho*chi    # [B,16]; sum <= rho
        ph, y, w = C.phi.at(idx), C.y.at(idx), C.msig.at(idx)               # [B,16,64], [B,16,130], [B,16,130]
        s = maximum(1., C.sig.at(idx).amax((-1, -2)))                        # displayed scale; = 1 at 'off'
        e = (w/s[:, None, None])*(y - ein(Z.M, ph))                          # residual per replayed item, both persons' rows
        M = self.M0 + clip_elem(Z.M - self.M0 + rt.eta_rows[:, :, None]*ein(chi, e, ph), cfg.tau)  # (2·rp)
        u = C.u*self.gamma_u**lived + scatter(idx, C.pi.at(idx)*chi)          # (1·rp)'s use counter
        return Z.replace(M=M, items=C.replace(u=u))
    def mread(self, Z, q): return ein(Z.M, nrm_(self.Thp(cat(q, bc(nrm_(self.Wt(Z.z_prev)), q)))))  # o of (3·rp); q [B,7,64]
    def stats(self, *a): return self.log.hist()                             # histograms only; read by nothing live
    def aux_out(self, st): return {}                                        # no score term; lesion cells are configurations
```

**Notes.** After the read, the host stores z_prev ← sg(code°_t) (her half of o) and pushes it into `wr.z`. Every Python branch is on a run-level flag; per-stream choices go through masks. `rt.eta_rows` broadcasts each person's η over that person's 65 rows. A stream with no live item gets a zero move and no NaN (`rp.nan_free`).

---

## 8. Training data, objective, recipe, baselines

### 8.1 Data
- The Seamless Interaction train split through the harness's loader (training/data/loader.py), as 100-ms windows of both people: per window both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9 with f0 NaN where unvoiced, log(1 + `stt_word_emits`)), `face_present`, Δt and gap flags, the reset at a life's start. Voice inputs are the harness's one offline-cleaned stage (EQ1 item 4 / CCEQ3 ruling 12).
- Lives are 4–40 chained interactions of the same pair under the synthetic gap law (labelled). Whoever the loader puts in seat 0 is "her" for that stream. Turn labels are never inputs. Validation and test on the record's split with `eval_disjoint`. Similar real dyadic data only through the same pipeline; none booked. **No data was opened.**

### 8.2 Objective
- **L_total** = v10's per-horizon masked Gaussian NLL of both people's future features over the seven windows, through (3·rp) (her targets from her half of o, his from his), the VIB term, and the K4 terms at shares (0.4, 0.2, 0.4) with the word clause at factor 1 and (iii)'s two labelled forms. Nothing else: no replay loss, no reconstruction, no distillation, no inner loss (the write is a delta step, whose implicit objective is ½Σ_j χ_j‖w_j ⊙ (y_j − Mφ_j)‖², not an objective term).
- Θ_K, Θ_Q, Θ_ρ, W_τ, A, Θ_φ, s_χ, b, e_h, M_0, the η heads, Θ_λ and (a_g, b_g) learn only through what later reads of M forecast. The gradient runs first-order through every write of the 60-s chunk, through χ's softmax over the selected logits, and into the chunk-start projections of stored items.
- **No term rewards his expressions.** His frames are forecast targets scored symmetrically with hers.
- **Why this objective makes her state carry what brief.md asks:**
  - *Principle 2:* the only path from a pair's history beyond the context to her forecasts is M, and the only way into M is a replay. The likelihood pays the selection for writing what later forecasts use, the tag for separating states in which the same moment is followed differently, the rates for keeping what keeps paying, and retention (through use) for holding what keeps being worth rewriting. Nothing is named.
  - *Principle 3:* under `strong`, what she writes into her map, when, and what she keeps are shaped by him only as her body reads him (§5).
  - *Principle 5:* each part has an ablation written before training (§15).
  - *Principle 6:* nothing is maximised; no value, return or reward selects a replay (Mattar and Daw's gain term, which needs a value, is not used).
  - *Principle 10:* replay is one of the components the brief lists; here it is not added beside a core, it is the core's write line.

### 8.3 Recipe (written before any run)
1. R pre-fitted and frozen (hash), on the one cleaned voice stage.
2. Phase 0a: `perf.block_profile` (κ̂ per block type, 3090 and 4090 apart). Phase 0b: the tests of §9.
3. Memory: v10's S-row structure with `second = replay`; B = 64, L = 600, single-level checkpoints every 25 frames (M and u saved; the store is not differentiated across checkpoints); AdamW on the harness's schedule (lr from {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0); bf16 inside the MLPs and heads only; fp32 state. Operator rows drawn per stream as the harness draws them, `gap_replay` budget at equal shares on every stream, `floor_reach` ½ / ½ where a floor is drawn; absence flow tied to the budget (§13), its raising cells not drawn.
4. **Gate cells at equal state** (each a configuration, never adopted by loss): L-φ, L-χ, sham tags; the age-0 corner (§11.2); uniform replay (χ uniform over the store, the reservoir null of Rolnick et al.); EQ2 `line` memory at its booked size, if EQ2 is not in the set.
5. No stage B (no acts).

### 8.4 Baselines it must beat (each on the held-out multi-horizon NLL of both people, per cell, never pooled)
- **The age-0 corner** (the store keeps nothing past the frame; same M, same lines): if ER4 does not beat it after gaps and late in long lives, replay of older moments did not pay on Seamless, and the file says so.
- **Uniform replay** over the same store (the strong null for the selection).
- **Tag lesions** L-φ, L-χ, sham (the S6 contrast).
- **EQ2 `line` memory** (the nearest frozen line), and v10's map S (the anchor) where the set holds it.
- A matched GRU and a Mamba-style SSM at equal trained parameters (full set only).

---

## 9. Hosting in v10.2 / v10.3 (what this slot needs)

| Item | Need | Test |
|---|---|---|
| protocol | `SecondBase` with `init_state`, `prepass` (exists in v10.2), `rates`, `forget`, `write`, `mread`, `stats`, `aux_out`; `acts_allowed = False` (CCEQ1 EQ1-m2) | `slot.conform.protocol`, `slot.conform.signature` |
| writer record | **`wr.z`** (new): code° at each writer's birth, fp16, 60-s ring; `wr.sing` (CCEQ2 §1.4 item 12) | `rp.z_ring_causal` (z at t_j uses frames ≤ t_j − 1 only) |
| keep | the map path's `keep_flag` before `sing.apply`, c• under k4mask; n read at insertion from the flag ring | `slot.conform.keep_lag`, `keep.k4_count` |
| gaps | under v10.3's gap folding (item 6), the gap decay and gap replay run at the start of the first post-gap frame | `rp.gap_fold_equal` (folded = unfolded on synthetic gaps) |
| drains | `Family.drain(st, scope, d)` (item 10) clears or masks store rows (§13) | `rp.drain_birth`, `rp.his_drain` |
| u map | the `gap_replay` budget slot (in the layout since v9); **`floor_reach`** (offered; until v17 adds it, "map only" is the only value and the label says so) | `rows.u` |
| κ | block types and shares (§10.2) | `perf.card_timing` |
| registries | engineering, never Rule A: N, R, γ_u, the b init, u₀ = 0; evaluations read by nothing: the lesion cells' contrasts, the replay-age histogram; routes RP1–RP5 (§13.3) | `slot.conform.routes`, `rows.no_place` |
| hosted table | "[P-ER4] `second = replay`: 461 / 461; acts off; lean 31.9 net" | (CCER1 recounts) |

**New tests** (phase 0b, synthetic tensors): `rp.contraction` (§3.2, eigenvalues of I − P in [0, 1] on random frames at every level), `rp.off_inert` (scale = 1 at ς ≡ 1), `rp.chi_target_blind` (G1), `rp.g2_flag_blind` (with keep unset, flipping a moment's flag leaves χ unchanged: a flagged item's gate is an ordinary item's), `rp.items_lived`, `rp.rekey_chunk`, `rp.gap_budget_zero`, `rp.store_held_gap`, `rp.drain_birth`, `rp.his_drain`, `rp.nan_free`, `rp.topR_grad_finite` (ties among logits), `p3.her_state[replay]`.

---

## 10. Memory on the card, κ per block (CCEQ2's one footing), GPU-hours

### 10.1 Memory (24 GB; reserved = allocated × 1.15 until measured; rule ≥ 1.8 GiB with a display)
The host's parts as EQ2's memory run (10.4–14.1 GiB reserved), minus the smaller map's checkpoints (≈ −0.3 GiB), plus the stores (0.75 GiB × 1.15) and the chunk-start projections with gradient (≈ 0.15 GiB): **≈ 11.1–14.8 GiB reserved; headroom ≥ 7.7 GiB with a display, ≥ 8.7 headless.** Passes.

### 10.2 κ̂ per block, on CCEQ2 §3's one footing (EQ1's type priors × this slot's time shares; not measured)

| Type | Time share | 4090 / 3090 prior |
|---|---|---|
| L: per-frame loop of small kernels (top-R, gathers, scatter, eviction, the write) | 0.53 | 0.9 / 1.1 |
| T: bf16 MLPs (host context, heads, chunk-start re-key) | 0.25 | 1.6 / 2.6 |
| W: bandwidth (store gathers, z ring, checkpoint recompute) | 0.17 | 2.0 / 2.1 |
| other | 0.05 | 0.9 / 1.0 |
| **κ̂ on the one footing** | — | **1.26 / 1.64** |
| L-heavy sensitivity (CCEQ2 O-4: per-frame MLPs launch-bound; T 0.03, L 0.75) | — | **1.11 / 1.31** |

Phase 0a's `perf.block_profile` replaces both.

### 10.3 GPU-hours (data-centre = A100-80G-class GPU-h, low–high (central); home = one 24-GB card)

| Item | Data-centre |
|---|---|
| core memory lean: EO2's line-only memory lean (15.8–34.0; 23.4 net) × step-time ratio 0.9–1.25 (1.05) | 14.2–42.5 (24.6 net) |
| five gate cells at equal state (L-φ, L-χ, sham, age-0 corner, uniform replay), 1.0–1.4 (1.2) each | 5.0–7.0 (6.0) |
| EQ2 `line` gate cell (dropped when EQ2's memory is in the set) | 1.0–1.4 (1.2) |
| phase 0b `rp.*` tests | 0.05–0.1 (0.1) |
| **ER4 lean** | **20.3–51.0 (31.9 net)** |
| on its own (+ R 1.5, v10's tests 0.3) | 33.7 central → home 43.8 / 53.9 / 67.3 h at κ 1.3 / 1.6 / 2.0 = **1.8 / 2.2 / 2.8 days** |

**Per card, the lean alone (one footing; L-heavy):** 4090 ≈ 40.2 h (1.68 days); 35.3 h (1.47). 3090 ≈ 52.3 h (2.18 days); 41.7 h (1.74).

**Sets** (arithmetic on the filed blocks; anchor 146.9, EN2 lean 20.75; CCEQ2's per-card figures for K1 and K2; none ranked, none chosen; the final set is the operator's):

| Set (not a ranking) | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 | 4090 (one footing) | 3090 (one footing) |
|---|---|---|---|---|
| anchor + EN2 + ER4 | 199.5 | 10.8 / 13.3 / 16.6 | 278 h; 11.6 days | 366 h; 15.2 days |
| CCEQ2's K2 (anchor + EN2 + EQ6 + cache) + ER4 | 215.2 | 11.7 / 14.4 / 17.9 | 296 h; 12.3 days | 390 h; 16.3 days |
| CCEQ2's K1 (anchor + EN2 + EQ2 memory and acts) + ER4 (no EQ2 cell) | 232.3 | 12.6 / 15.5 / 19.4 | 320 h; 13.3 days | 420 h; 17.5 days |

What ER4 would add to a first set: the only state in the record that trains replay, and the S6 tag lesion as a measured contrast. What it does not train: her acts, ϑ_N, body variables.

---

## 11. Comparison with existing operations

### 11.1 Table

| Operation | What it keeps and how it writes | What ER4 can represent or learn that it cannot (stated, not shown) |
|---|---|---|
| **Attention** | every past token, read by similarity; nothing is written | ER4 holds a constant-size map that is *rewritten* by chosen past moments, in an order other than arrival; what persists is decided by reuse, not by context length |
| **SSMs (S4, Mamba)** | a linear state written by the present input, input-dependent decay | the state can be written by a moment minutes old, again and again (spaced rewriting); the write order is learned, not the arrival order |
| **Linear attention, fast weights, DeltaNet, gated DeltaNet** | an associative matrix written by the present key and value | the corner of §11.2 is a gated delta rule; ER4 adds a selection over stored items, a tag in the key, and retention by use; its write is non-expansive for every parameter value (§3.2) |
| **LSTM / GRU** | a gated vector | per-row rates act as forget gates; the store is outside the gated state and re-enters only by replay |
| **NTM / DNC** | slots with content addressing and write heads that write the present | ER4's memory slots are never read by the output; they write a separate parametric map, so episodic and structured memory are complementary, not one memory |
| **Experience replay (DQN, PER, CLEAR)** | a buffer sampled to train the network's weights offline, prioritised by TD error (PER) or uniformly | replay here writes a per-life state inside the forward pass and is differentiable end to end; priority is learned and reads no error (G1) |
| **Generative replay (Shin et al. 2017; van de Ven et al. 2020)** | a generator's samples, labelled by the previous solver, interleaved to prevent forgetting | ER4 replays stored lived moments with their lived futures; context gating appears as the tag in the write key; regenerated targets are left out (§14) |
| **CLS models (McClelland et al. 1995)** | a fast store and a slow learner fed by interleaved reinstatements, rates hand-set | the selection, the tag's content, the rates and the store's retention are all learned from data |
| **EQ2 (nearest frozen line)** | a two-layer network per person written by every closing writer every frame | written only by replay; a moment can be rewritten after later ones (interleaving), and across an absence selectively; state-dependent associations through the tag; EQ2 can learn hidden features online and certifies each step's decrease, which ER4 cannot |
| **The map family with store on** | late writes plus replays under a split, with certainty | one write kind, a tag, retention by use, no residual read in selection; no certainty state |

### 11.2 Special cases (exact by settings)
- **Age-0 corner:** N = 0 retained (the store holds only 𝒞_t for the frame), τ ≡ 0: a gated delta rule over v10's writers, with per-item weights χ. With χ_j ∝ EQ2's ω_j and `f = linear`, it moves along the same direction as EQ2's `f = linear, line` step (NLMS on the summed gradient); EQ2 takes the exact line length, the corner takes Σχ_jη.
- **One item, ρ = 1, χ = 1, η = 1, ς ≡ 1:** M's row moves to fit that item exactly along φ_j (NLMS with unit-norm keys).
- **τ ≡ 0 and uniform χ:** reservoir-style replay into a linear map (CLEAR's null, without the cloning term).
- **b_gap = 0 or `absence_clock = stopped`:** gaps only fade (EQ2's stance).

### 11.3 Joins (each must stay within three lines; counts are estimates for CCER1)
- **J-rp-ta: replay selection writing EQ2's network.** EQ2's (1·ta″) with its writer set replaced by the replayed items (weights χ_j ς_j m_j), (2s) unchanged, (3·ta″) with acts; the store and χ displayed inline in (1·ta″). Three lines, ≈ 723 + 110 + 70 ≈ 900 tokens (estimate). It would give EQ2's hidden-feature learning the replay write and tags.
- **J-rp-body (with ER1):** z ← [code°; ER1's body variables] as the tag source. Zero new lines if ER1's state is hosted as an input; ϑ_N would still need ER1's site. Not written.
- **Refused:** ER4 inside the map family's (1S)/(2S) as its write (the store line makes four assignments); a second store read by the output (two reads of different states, four lines).

---

## 12. Objections carried from the nearest lines, with the repair and where it sits

ER4 deepens no EQ file. These are the objections the record holds against the lines it resembles (EQ2 and the map family's store) that would apply to a replay write, and how this file meets each.

| # | Source | Objection | Repair here | Where |
|---|---|---|---|---|
| 1 | CCEQ3 §3.2 | in EQ2 a lone writer is fitted at the normalised step at every singular-evening level | the write is not normalised by the frame's gradient; ς ≤ 1 shrinks a lone item's residual too; above 1 the displayed scale makes a level act within the frame | (2·rp); §3.3 |
| 2 | CCEQ1 EQ2-m1, CCEP2 EP2-T2 | a learned ς above 1 must not break conditioning or move a frame further | the scale max(1, ‖ς‖∞) is displayed; with it the write is non-expansive at every level (§3.2) | (2·rp); `rp.contraction` |
| 3 | CCEQ2 EQ2-T1 | EQ2's hooks are missing from v10.2 | this slot's hooks listed (`wr.z`, `wr.sing`, `acts_allowed`, gap folding, drain) | §9 |
| 4 | CCEE2 / EE2 "replays slow living down" | under a shared budget every replay is a tax on writing the present | the tax is the operation's design and is learned: age bias b_h(a) and the null item set it; the age-0 corner is booked as the baseline that shows whether the tax paid | §3.5; §8.4 |
| 5 | CCED3, CCEE3 (singular evening) | "off" must override any learned replay or confirmation weight, not multiply it | no learned weight reads a moment's size or flag; at "off" nothing overrides anything because nothing reads the moment; with keep unset a flagged item's gate is an ordinary item's (G2) | §3.3; `rp.g2_flag_blind` |
| 6 | CCEF3 G1 (via EF1's replay evidence d(ε̃)) | replay evidence that reads the replayed record's drift couples a moment's size to its persistence | χ, u and eviction read no target or residual; tested | §3.3; `rp.chi_target_blind` |
| 7 | CCEB1/EB1–EB3 (Report 127) | what held content does over a long gap must not be set by the order of operations | gap step order fixed and stated (decay, then budgeted replay, store held); the amount is the budget's and the learned (a_g, b_g)'s | §4 |
| 8 | CCEA2 | a two-seat delta write can reach a summed gain of 2 (eigenvalue −1) | Σχ ≤ ρ ≤ 1 and η < 1: no eigenvalue below 0 | §3.2 |
| 9 | CCEQ3 §3.1 item 4, CCEQ2 item 4 | one debleed stage for every family | reads the harness's one offline stage; R fitted on it | §8.1 |
| 10 | CCEQ1 EQ1-m2 | acts admitted by a code being present | `acts_allowed = False`; code° exists but no act head reads it | §9 |
| 11 | X3 §2 (EA) | replay needs acting or a sleep phase the offline objective lacks | replay is the write of every lived frame, paid by the likelihood; only gap replay waits on the row | §1; §4 |
| 12 | memory-replay-synthesis §4 item 1 | "removing state tagging" names several lesions | L-φ and L-χ booked apart, with a sham | §2; §8.3 |

---

## 13. Configuration: operator rows, switches, guards (none decided; no default; none chosen or labelled as chosen)

### 13.1 Rows with a site here (drawn per stream where the harness draws them; settable live)

| Row | Levels (as recorded) | Code path here |
|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` labelled | ς per item per channel in (2·rp). G5 at off: "a moment's write moves the map along its key by at most ηχ of its residual per channel at each replay; its size changes neither how often it is replayed nor how long it is kept". Dilute acts on a lone item too. At `learned` above 1, a level sets how replayed items weigh against each other within the frame |
| **`keep_singular`; the keep criterion; `keep.decay`; hold; `keep_vs_floor`** | the harness's codes (level × budget × criterion; `keep.decay` ages / exempt; hold; `keep_vs_floor`) | **placed in π_j:** a kept item counts n-fold in replay propensity (log n in χ's logit) and in retention (n in u); at most N_keep items kept at once. Criterion: n reads EN2's `hers_reading` (D19 in EN2's form): her surprise plus his step through her body map, so his expected change that does not come cannot make a moment kept; `hers` labelled broader, never live; never pooled (G4). `keep.decay = ages` is the operation's own law (kept content in M decays at M's rates between replays); **`exempt`: not representable in M** (a kept item may stay in the store and be replayed again, which is not exemption of its content); **hold: not representable**; `n_k`: not used on this host (labelled); `keep_vs_floor`: representable under `floor_reach = map and store` (whether a kept item carries the floor factor), not separable under `map only` |
| **Permanence floor** (joint (pull, floor) row) | none; 1 per week; 1 per day; 1 per hour | r_min in M̄ on the real Δt. **Offered coordinate `floor_reach` ∈ {map only; map and store}** (½ / ½ where a floor is drawn; no default; which one the floor's wording covers is the operator's): under "map and store" an item's propensity carries e^{−r_min a_j}. Placement fact (§4): under "map only" a replay after an absence can rewrite what the floor faded |
| **The prior pull on means** | as the harness draws its cells | pull off ↦ λ ≡ 0; (off, none): the map forgets only by being overwritten by replays. (Off, > 0) raises: "the floor's only destination in this map is M₀, which is the pull's; not separable here" (as EQ2). A life is born at M₀ and an empty store whatever the pull |
| **Erasing or overlaying** | erase; overlay | erase only in M (a replay overwrites along its key). Placement fact: the store keeps earlier moments beside later ones until use evicts them, so replay can write an earlier association again after a later one overwrote it; that is not overlay (no record of the later write is kept beside the earlier) and no level of the row maps to it. Overlay not representable |
| `cause_birth`; `write_depth`; `drain_depth` | as recorded | not representable |
| **K4 and its readings; K4b** | D172; (i); (ii-a); (ii-b); (iii)-kept; (iii)-excluded; `k4_write` at (0.4, 0.2, 0.4); word clause at factor 1 | m carries `k4_write`, so with one write path every write of a covered group, at age 0 or replayed later, is scaled. **Reading (i)'s "replay and eviction weights":** χ and u read no channel of his, so no replay or eviction weight escapes the factor. c• under k4mask in the keep statistic. K4b, K9/Q36, `send_snippets`, habit exponents: no place |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed`; **`gap_replay` budget {0, ¼, ½, 1}**; absence flow {moves; only fades} | Δt in M̄; Δt^clock in the gap replay mass; stopped ⇒ no gap step. **`gap_replay` has a site here** (§4). **Absence flow is tied to the budget on this host:** (only fades, 0) and (moves, > 0) representable; (only fades, > 0) and (moves, 0) raise, "not separable here". Stance column: "both, through `gap_replay`". Labels of §4 printed beside the row |
| **`mourn.drains`** | `partner_drain` none / rate / full; `partner_maps` one / per partner; `drain_scope` {both; his side only} | live only; destination independent of the pull. Full: M → M₀ and the store emptied (a life's birth state; `rp.drain_birth`). Rate: M relaxes toward M₀ at the drain rate and items born before the drain carry the remaining share d in π, so replay cannot undo a drain. His side only: M• → M•₀ and his rows of every stored item masked (m• ← 0); her map, χ, u and membership unchanged ("a drain of his side does not reach her state"). `partner_maps = per partner`: a host-side stash of (M, store), representable, not booked. Not drawn; no default |
| **ϑ_N** | realised; need-free; mix | **no site on this host; its setting has no effect** (a warning) |
| **`seek.forecast`** | off; on | no place; no act; every route guarded (§13.3) |
| **Principle 3** (decided; recorded decision point) | `strong` live; `complete` beside, labelled broader | `strong` live (§5); `complete` distinct (his targets); unranked |

### 13.2 Switches with no place here
`hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `disclose.valued`, guests' templates, **`ache.ages` — no place (no deficit)**, `attn.feeds` (through R only), and every row in v16 B.10's no-place row (v13 B.10's further rows by name). `rows.no_place` checks that none has a config entry, slot, flag or code path.
- **`omission.stings`:** not separable. A predicted movement of his that does not come is an ordinary residual in his rows of an item, written when that item is replayed; under the strong forms it cannot make a moment kept through `common`.
- **N, R, γ_u, u₀ = 0, the b initialisation, the selection, the tag and the use counter are not places for any switch.**

### 13.3 Routes to the forecast handle, every one guarded
Each carries the label "encodes no act path; broader than off; not the record's direct-effect form".
- **RP1** χ over a substituted candidate set that includes a constructed item (for instance a candidate act of hers): `guard.rp_items_lived` (every item has a recorded birth frame and a lived target; no item is ever constructed).
- **RP2** M• read at a query built from a candidate frame of hers: no act path exists (`acts_allowed = False`); `guard.rp_no_act`.
- **RP3** the gap replay at a counterfactual Δt (what a longer absence would restore): evaluation only, read by nothing (`guard.rp_eval_unread`).
- **RP4** the tag at a counterfactual z (what she would replay in another state): `guard.rp_eval_unread`.
- **RP5** his stored targets y• as his response to her past moments: his realised response, data and not an estimate (CCEP3's EP ruling 2; same class as O5-9).
- D19 and D19-e as v10.2-9: the keep statistic reads his recorded frames only through R.

### 13.4 G1–G5 and H1–H3
- **G1:** §3.3 (`rp.chi_target_blind`). **G2:** χ is a content-selecting gate; with keep unset, a flagged item's gate is the gate any item with its key, tag, bin and age gets (`rp.g2_flag_blind`); n > 1 belongs to the keep side only. **G3, G4:** one keep code through n and N_keep; results never pooled over `p3_form`, criterion, `floor_reach` or `gap_replay`. **G5:** §3.3 and the row above.
- **H1:** rate, step and replay heads see c°_{t−1}, logged at every level. **H2:** spans as the host. **H3:** hold not representable.

### 13.5 Nothing decided by code or default
N, R, γ_u and the initialisation are engineering, pre-registered, never by loss. The lesion cells, the corner and uniform replay are baselines and contrasts, never adopted. `floor_reach` is offered with both values drawn and no default. `gap_replay` and the absence flow are drawn at equal shares where representable. No row is labelled chosen.

---

## 14. Ingredients (cited to the X-files), and what was left out

**Used:**
- **X1 S8** (episodic store whose values are filled in by what followed; R22, R25, R27, R31): the items' lived targets.
- **X3 A7** (stored records with keys recomputed under the current encoder; R111 DI3, R112 DJ1): the chunk-start re-key (with latents stored, §17).
- **X3 B1** (write by innovation; R123 DU1, R124 DV1, R87 CK5) and **X3 A3** (matrix fast-weight state, the delta rule as its corner; R79 CC5, R80 CD4): the write.
- **X2 I5** and **X3 D4** (population slow weights plus a per-pair fast state; R53 AE1, R54 AF1; R57 AI6, R98 CV5): M₀ plus a deviation.
- **X3 B7** (a gap is one step, exact in Δt; R79, R80 CD4, R122–R125): the gap decay.
- **X3 B11** (bounded-influence weight; R89 CM1, R88 CL5): ς.
- **X3 D1** and **X2 I32** (the multi-horizon likelihood of both people; R57 AI6, R59 AK2, R89 CM1): the objective.
- **X3 A9** (reading him through her own generator): R, through the host.
- **X2 I19** (consolidation gated by how much the model changed; R52 AD3, R53 AE2, R54 AF2) in a changed form: what lasts is decided by use (replays), not by the size of a write.
- v10's shared machinery: the flag ring with D19 in EN2's form, `singular.py`, R, the read.

**Left out, and why:**
- **A priority that reads the item's error** (PER's |δ|; the synthesis's eligibility tag ∝ δ²; Mattar and Daw's gain): it would couple a moment's size to its persistence and make the singular evening's "off" not off (G1, G5).
- **A global arousal modulator on replay** (the synthesis's m(t)): it needs a named variable or body variables; ER1's state could supply one in a later join.
- **Re-tagging on replay** (T3, reconsolidation; X2 I8): a replay would then rewrite the item's tag from the present state, which mixes the state at encoding with the state at recall and removes what the lesion L-φ is meant to test.
- **Regenerated targets (generative replay proper):** in continual learning it stands in for data the learner cannot keep. Here Principle 7 lets her keep feature streams, and the lived future is the better target. A regenerated target would write her past forecast as if lived (self-confirming), and in his rows a forecast of him written as his target (a new route beside `seek.forecast` and D19).
- **The store read directly by the output** (EB4's shared softmax; attention over episodes): it would make the store a second state with its own read (four lines) and let an unconsolidated moment act without a write.
- **Certainty or evidence counts** (the map family's C setting): not needed for the write's stability (§3.2) and they would add a line.
- **Her acts** (EQ2's act line): out of this slot's scope; J-rp-ta is the join that would add them.
- **Any mapping of a no-place switch onto a row.**

---

## 15. Ablation predictions (written before any run; not evidence)

1. **L-φ (tag out of the write key and read):** the gain over the population map on later interactions of the same pair falls toward the age-0 corner, while the overall NLL changes little (McClelland et al. 1995; van de Ven et al. 2020's context-gating loss). On Seamless the effect is small: about 1.2 sessions per person, so pair-specific content across days is thin; within a session, the forecast gain conditioned on tag similarity between write and read should drop most.
2. **L-χ (tag out of selection only):** a smaller effect, mostly on which items are retained; specificity largely kept.
3. **Sham tags:** like L-φ if the tag carries specificity; like the intact operation if specificity comes from the keys alone.
4. **Age-0 corner:** equal in the first minutes of a life and at horizons ≤ 1 s; worse after gaps and late in long lives, where moments from earlier interactions recur.
5. **Uniform replay:** close to ER4 in mean NLL (Rolnick et al.'s strong null); worse on rare moments that recur later.
6. **`gap_replay` budget > 0 against 0:** better post-gap NLL in the first minute after gaps of minutes to hours, under the synthetic gap law; reported per budget, never as a reading of `own.time`.
7. **Against EQ2 `line`:** EQ2 better at 1–15 s within a conversation (hidden features online); ER4 better after gaps and across chained interactions.
8. **Replay ages:** the learned age histogram is bimodal (age 0 and older items of the same pair), with older items replayed most right after gaps (logged, read by nothing).

Decision rules: the lesion cells, the corner and uniform replay are contrasts, reported per cell, never adopted by loss. If ER4 does not beat the corner in any powered cell, the report says "replay of older moments did not pay on Seamless".

---

## 16. What could reach Claude
Nothing from this file. No map value, item, tag, replay weight, use count, age, rate, scale, lesion contrast or label is written into a prompt, and the forecast handle has no public door. No fixed text for Claude is proposed.

---

## 17. Open items

- **For CCER1:** the count (461 / 461; 477 with π written out) and whether π_j as a symbol meets R-N1; the proposition of §3.2 (non-expansive for every θ); the corner's relation to EQ2's `f = linear, line` step; whether `softmax^R` and `top^u_N` are admissible primitives; J-rp-ta's count.
- **For CCER2:** the step-time ratio (0.9–1.25) against EO2's line memory, the κ̂ shares, the store's 0.75 GiB at B = 64; whether the chunk-start re-key is cheaper than per-frame keys at N = 4,096; whether the top-R kernels are launch-bound as assumed.
- **For CCER3:** `floor_reach` as an offered coordinate with both values drawn; the tie between absence flow and `gap_replay` (two cells raise); `keep_singular` placed in π (n-fold propensity and retention); erasing or overlaying's placement fact; RP1–RP5.
- **For ER5 (v10.3):** `wr.z`, the gap-fold order of §4, `Family.drain` clearing store rows, the `floor_reach` u-map slot.
- **Left open, labelled:**
  - **Stored latents:** c^w and z are kept as computed under the θ at an item's birth; during training an item from an earlier chunk was encoded by an earlier θ (live θ is frozen, so live it is exact). Storing the input window and re-encoding it (X3 A7 in full) would remove the staleness at the cost of running the context network over the store once per chunk; not priced here.
  - **Credit beyond 60 s:** the selection is paid only within its chunk; the long-range worth of an item is not credited.
  - **What replay should do over real absences** (not identifiable from Seamless's synthetic gaps); N live equals N trained (a larger live store would change the competition).
  - Hold, `keep.decay = exempt`, overlay, `cause_birth`, acts, ϑ_N.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
