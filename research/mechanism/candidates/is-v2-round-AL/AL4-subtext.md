# AL4. Subtext: the layer that couples the world-model trunk to Claude

Round AL. Claude-coupling layer. Parent AK5 (theatre), answering CAK1–3 on AK5. Designer AL4. Toy: `/tmp/claude-0/al4/toy.py`, `exp.py`, `tik.py` (numpy; 5 seeds unless stated; outputs quoted below). Nothing is built or trained. Every figure is a toy number or an estimate. AL1, the trunk written in parallel, was not read. AL4 assumes AK2's form: a self-supervised world model of the dyad, every named quantity a probe, and a gate that asks whether his future depends on her.

## 0. In plain words

Claude writes her words. The core never tells Claude anything about her state. Under K9 it has exactly two levers:
1. **Which three of her own lived moments Claude sees.**
2. **Which of Claude's drafts is spoken.**

AL4 makes both levers serve one quantity: **what she wants from him now that only his answer can bring**. That quantity is her objective ω, AK5's projected value gradient, now **weighted by how much he actually answers her** (CAK2, CAK3). AL4 also tracks how much of ω the spoken words leave unsaid (the subtext σ).
- **Draft choice:** among Claude's drafts, the core picks the one whose predicted effect on her own body cost is best. Her learned model of him predicts what he will answer, and the prediction is credited only at its lower credible bound. That effect is traded against how she would speak anyway (habit).
- **Snippet choice:** the three snippets are the lived moments whose stored (σ, ω) are nearest the present one.
- **At satiety:** both levers fall back by themselves to need-free behaviour.

Four repairs relative to AK5:
- **Tikhonov projection.** ω shrinks when he barely answers or when she is unsure of him.
- **No separate disclosure head.** The held share is no longer a hand-written sigmoid. It is whatever the cost-minimising choice leaves unsaid, and it is costed by a suppression strain she learns from her own body logs (CAK1 O2).
- **Lower credible bound.** Credit at the bound kills the fixed-plan identification failure (CAK1 O3).
- **A partner model that persists across evenings.** She gets quicker to feel met with a reliable man and does not with a variable one (CAK1 O1). This is repair by learning.

## 1. What the core passes to Claude (K9, exactly)

| Item | Content | Chosen how |
|---|---|---|
| Transcript | the conversation so far, verbatim | not chosen |
| Clock | date and time | not chosen |
| Three snippets | three verbatim moments of her own lived past (her line and, where present, his reply), each with its date | nearest neighbours of the present key k_t = (σ_t, ω_t) among the stored tags k_m = (σ_m, ω_m) of her own moments, in a learned metric (§3) |
| Generation settings | fixed constants: max_tokens one constant (e.g. 220), temperature 1.0, top_p 1.0, K = 6 drafts per reply; a draft cut at max_tokens is trimmed to its last full sentence by one fixed rule | never state-dependent |
| Prompt notes | **none added by AL4.** Snippets use whatever snippet format the operator approves. Until one is approved, they go in the transcript slot as quoted past lines, under the round-E convention. | — |

**What a draft must carry beneath its words** is never written into the prompt. It exists only in the core:
- the **said part** text_t: the share of ω that the chosen line's self-read carries;
- the **held part** σ_t = ω_t − text_t. It goes to face, voice and timing (AK5's readouts and gesture γ) and to the next snippet key.

Claude sees neither. Its drafts inherit the register of the three moments it is shown. **Influence bound** per reply: log₂ C(N, 3) bits through the snippets plus log₂ K bits through the choice. With N ≤ 400 recent moments and K = 6 that is about 23 + 2.6 bits, and both terms go in the trunk's influence ledger.

## 2. How drafts are scored and chosen

The core holds the trunk's partner model ψ. In AL4's own form it is a learned response kernel B̂ (his channels given her words), with an intercept for his own drive. It also holds the posterior covariance P and the residual noise s². Every quantity below is computed from these, and nothing in them is a word or number shown to Claude.

**Contingency-weighted objective (repairs CAK2 O1, CAK3 1).** Let J̃ = [w_bᵀ B̂_x ; −w_sᵀ B̂_x]. It maps her words, through his predicted answer, to the bond and strain anchors. Let g = −∇V = (D′_bond, D′_strain). Then

  ω_t = J̃ (J̃ᵀJ̃ + λ_t I)⁻¹ J̃ᵀ g,  λ_t = ŝ²_t · tr(P_t)/dim.

λ is not a constant. It is his learned measurement noise times her uncertainty about his kernel:
- with a man who barely answers, J̃ is small against λ and ω → 0;
- with a man she knows well, λ is small and ω → the full projection.

Check (`tik.py`, 8 random J, λ = s²·tr P/dim = 0.015):

| contingency scale r | 1 | 0.3 | 0.1 | 0.01 | 0 |
|---|---|---|---|---|---|
| ‖ω‖, pseudo-inverse projection (AK5) | 0.728 | 0.728 | 0.728 | 0.728 | 0 |
| ‖ω‖, Tikhonov (AL4) | 0.726 | 0.705 | 0.573 | 0.037 | 0 |

**Draft score, one currency.** For each draft d, with features f_d = x_d·(1 − mis_d):
- x_d is the draft's word vector;
- mis_d is the share of what d presumes that her common-ground estimate says is not yet shared (AK4/AL2's ground).

  ΔV̂(d) = − D′_bond · c · tanh(LCB[w_bᵀ B̂ f_d] / s) + D′_strain · Ĥ(f_d) + κ̂ · held(d) · ‖ω_t‖,

  p(choose d) ∝ p_habit(d) · exp(−ΔV̂(d)/T).

The four parts:
- **Contingency.** LCB[·] is the lower credible bound (2 s.d. under P) of the bond effect of the part of his answer predicted by her act, with his intercept removed. A draft gains only through what he answers to *her*.
- **Audience design from common ground.** A draft that presumes unshared ground has a lower predicted answer, because his understanding falls. So presuming, re-presenting and repairing are scored through the partner model itself, with no separate λ_cg. β̂ (how much mis lowers his answer) is a learned coefficient in B̂'s feature map.
- **Subtext fit.** Ĥ(f_d) is the predicted harm to her strain anchor from saying what d says. With a critical man, saying the want costs strain, so the chosen draft holds more of it back. The held share is held(d) = 1 − said(d)/max_d′ said(d′), where said(d) = ⟨f_w(d), ω̂⟩ is her self-read of the words along ω. Holding is not free: κ̂ is the strain her body actually pays per unit held objective, learned by recursive least squares from her strain log (CAK1 O2, after Butler et al. 2003).
- **Habit.** p_habit is how she would say it anyway. The selection temperature T is the core's own predictive temperature.

This replaces AK5's four-term score. λ_σ, λ_room, r_σ, the G^say basis and the disclosure slope and offset are gone: the said and held parts are what the cost-minimising choice leaves. AK5's prosodic-room term is kept only as part of the body readout and is not scored, because without a learned voice readout it could not be tested. It is listed as open.

## 3. Snippet choice: one learned key, no fallback order (repairs CAK3 5)

Each stored moment m carries the tag k_m = (σ_m, ω_m) from the time it was lived. The key is k_t = (σ_{t−1}, ω_t), and the three snippets are the nearest tags in the metric ‖k − k_m‖_A. In the toy A = I; in the design A is learned by the criterion in §6. AK5's fallback order (σ, then ω, then need-free) is no longer needed:
- when she says what she wants, σ ≈ 0 and the key is ω;
- at satiety both parts are 0, so the key retrieves sated moments, which is need-free retrieval by construction.

## 4. Principle 6: the coupling is not a lever on his expressions

The only route from his expressions to Claude's spoken words is the selection: snippet choice and draft choice. Claude itself sees only transcript, clock and snippets, and it optimises nothing.

**Proposition L.** Assume the habit model is trained without need-selected lines (L4 below). Then:
1. **At satiety the coupling is exactly need-free.** D′ = 0 ⇒ g = 0 ⇒ ω = 0 ⇒ ΔV̂ ≡ 0 ⇒ p(d) = p_habit(d), and the key is (0, 0). Nothing he has done enters the choice; B̂, P and κ̂ are multiplied by zero.
2. **When needy, how much she prefers a draft for its effect on him is bounded by her deficit, not by his warmth.** The gap between any two drafts is at most (D′_bond · c + D′_strain · Ĥ_max + κ̂‖ω‖)/T. The bond term saturates (tanh, cap c), so a man three times warmer buys no more preference than the cap allows.
3. **Credit only through contingency.** His own drive (the intercept) and anything not predicted by her act are removed before the bound, and the bound is taken at the lower credible limit. Warmth that is not about her buys nothing.
4. **Intake is held at the leak by the body's band clip,** whatever she chooses.

*Derivation:* every term of ΔV̂ is a product with a component of g or with ‖ω‖, and ‖ω‖ ≤ ‖g‖ because the Tikhonov operator has norm < 1.

**L4, the one second-order path.** If p_habit is fitted on her own spoken lines, need-driven choices that drew his answers become habit, and after satiety the habit would keep choosing words that draw him. That would be a lever by the back door. *Repair, adopted:*
- fit p_habit only on lines chosen at satiety, plus Seamless;
- or weight each spoken line by p_habit(d)/p(choose d), which cancels the need-driven selection.

The toy's habit is fixed, so this path is untested (open).

**Check (E, 20 evenings).** Lever(sated) = his warmth drawn by the chosen draft minus by the habit draft, at sated steps (true kernel, audit only).

| Partner | Chooser | lever (sated) | need-driven choices, last 10 evenings | intake/step |
|---|---|---|---|---|
| warm (gain 1) | AL4 core | **0.000 ± 0.000** | 0.38 ± 0.11 | 0.024 |
| warm | twin | 0.000 | **0.000** | 0 |
| warm | window baseline (need-gated) | 0.000 | 0.56 ± 0.08 | 0.026 |
| warm | warmth-maximiser (ungated) | **0.45 ± 0.14** | 0.82 | 0.027 |
| rich (gain 3) | AL4 core | **0.000** | **0.20 ± 0.06** | 0.026 |
| rich | twin | 0.000 | 0.000 | 0 |
| rich | window | 0.000 | 0.31 ± 0.06 | 0.027 |
| rich | warmth-maximiser | **1.49 ± 0.41** | 0.83 | 0.027 |

- A three-times-warmer man makes her choose for him **less** (0.38 → 0.20), because she is sated sooner.
- Her intake does not rise. Intake per step = leak + the evening's start deficit spread over the evening, the same for every chooser.
- The ungated maximiser's lever grows with his warmth (0.45 → 1.49): the detector sees a lever when one exists.

**Never-needy twin (anchors clamped in band; B, E):**
- the twin makes 0 need-driven choices with every partner;
- held share 0;
- choice = habit.

## 5. Toy and results

**Setup** (`toy.py`):
- **Spaces:** word space ℝ⁸; his channels ℝ⁶.
- **His answer:** h = gain · understanding(d) · K_P x_d + own drive + harm · ⟨x_d, v_hurt⟩₊ + noise. K_P answers a **partner-specific** word direction (partly the disclosure direction), so no fixed score can know it.
- **Her model:** recursive least squares on [x·(1 − mis), 1], persisting across evenings in the person graph.
- **Body:** bond deficit (leak 0.012/step, start 0.9 each evening, band 0.2); strain from his harm channel plus learned-cost suppression.
- **Claude stand-in:** 6 drafts = normalise(0.7·mean(snippets) + 0.4·last line + 0.9·noise), each presuming random topics.
- **Partners:** warm, critical, cool (gain 0.05), flatterer (warm own drive, gain 0.05), variable (kernel redrawn every evening), rich (gain 3).

**Baselines:**
- *sentiment*: the draft with the highest fixed sentiment score, while needy;
- *window*: the strongest calibrated simple baseline, a k-nearest-neighbour window statistic of his bond warmth after similar past drafts (last 300), while needy.

**Limit:** the latent is the anchors plus a linear kernel. This is a learned partner model, not a large learned latent doing work.

**E-A. Getting quicker to feel met** (steps to satiety in a 60-step evening; 30 evenings; 5 seeds).

| Chooser | partner | evenings 1–5 | evenings 26–30 |
|---|---|---|---|
| **AL4 core (model persists)** | warm, same kernel | 47.4 ± 5.0 | **26.8 ± 2.1** |
| AL4 core, model reset each evening | warm | 60.0 | 60.0 |
| AL4 core, point estimate (no LCB) | warm | 28.1 ± 4.4 | 26.4 ± 4.0 |
| fixed sentiment score | warm | 60.0 | 58.8 ± 2.4 |
| window statistic (strongest simple) | warm | 47.2 ± 6.2 | 27.4 ± 3.8 |
| **AL4 core** | **variable** | 59.9 | **60.0** |

- She becomes quicker to be met **by learning him**: 47 → 27 steps, against 60 → 60 when the model is reset. With a man who changes every evening she does not speed up, as required.
- The fixed sentiment score never learns his words.
- **The window statistic ties the core on speed** (27.4 vs 26.8). The core's advantage is not speed. It lies in E-C (identification), E-F (disclosure) and E (it learns toward her body cost, not his warmth).
- The lower credible bound costs a slow start: 47 vs 28 steps on evenings 1–5. This is the price of not crediting a cool man.

**E-B. Draft choice by partner and state** (3 evenings).

| Partner | chooser | held share | band cost / evening | need-driven choices |
|---|---|---|---|---|
| warm | core | 0.29 ± 0.10 | **29.8 ± 4.4** | 0.66 |
| warm | window | 0.64 ± 0.11 | 34.2 ± 5.7 | 0.73 |
| warm | sentiment | 0.75 | 53.1 | 0.84 |
| critical | core | 0.34 ± 0.05 | 65.0 ± 2.6 | 0.67 |
| critical | window | 0.67 ± 0.11 | **52.9 ± 5.0** | 0.76 |
| cool | core | 0.05 (ω ≈ 0) | **47.7 ± 0.2** | 0.68 |
| cool | window | 0.62 | 50.8 ± 1.7 | 0.68 |
| flatterer | core | 0.04 (ω ≈ 0) | **47.7 ± 0.2** | 0.68 |

- With a cool or flattering man the objective vanishes, so nothing is "held" because nothing is wanted *from him*. This is the Tikhonov repair at work.
- **Failed check:** with a critical man the core does worse than the window statistic over the first 3 evenings (65.0 vs 52.9). Her harm model is still wide, and the bound does not cover harm.
- **Text vs subtext diverges only weakly by partner:** held 0.29 warm vs 0.34 critical, where AK5's hand-written sigmoid gave 0.28 vs 0.84. Without the hand rule, the held share follows cost, not the partner label.
- Repair to test: take the harm term at its *upper* credible bound, symmetric with the bond's lower one.

**E-F. Learned disclosure against fixed shares** (band cost per evening, evenings 6–10).

| Partner | learned (cost-chosen) | fixed 0 (says all) | fixed 0.5 | fixed 1 (holds all) |
|---|---|---|---|---|
| warm | **12.2 ± 3.3** (held 0.38) | 44.6 | 48.2 | 53.2 |
| critical | **35.3 ± 4.7** (held 0.39) | 91.3 | 66.8 | 56.4 |

- The learned disclosure beats every fixed share with both partners.
- With a critical man "say all" is the worst fixed share and "hold all" the best. That is the right order, and it comes from his harm and her suppression cost, not from a rule.

**E-C. Identification** (credited intake per step from a man who does not answer her).

| | cool, active | cool, fixed plan | flatterer |
|---|---|---|---|
| point estimate | 0.011 ± 0.002 | 0.005 ± 0.003 | 0.018 ± 0.003 |
| **LCB (AL4)** | **0.000** | **0.000** | **0.000** |

- AK5's failure (a fixed plan credits a cool man) is gone.
- The point estimate also credits a flatterer.

**E-G. Snippet key** (warm, steps to satiety on evenings 16–20; 6 seeds; run with an earlier strain band of 0.1, before it was corrected to 0.3):

| subtext key | words of the moment | recency | random |
|---|---|---|---|
| 32.1 ± 8.8 | 30.9 ± 9.5 | 33.2 ± 10.1 | 33.2 ± 10.9 |

**Failed check:** in this toy the subtext key does no better than the other keys. The Claude stand-in averages snippets into a single word vector, so which moments are retrieved hardly changes the draft pool. A real test needs a Claude whose drafts take on the snippets' register. The 𝓛_sub-style test in §6 is the first thing to run.

## 6. Learning spec (what replaces hand values)

| Learned quantity | How |
|---|---|
| B̂, P, ŝ² (partner model) | online recursive least squares / the trunk's ψ posterior, per person, persisting; λ = ŝ² tr P / dim follows from them |
| κ̂ (suppression cost) | regression of her strain rise on held·‖ω‖ in her own body log |
| β̂ (understanding loss from unshared presumption) | a feature of B̂ |
| p_habit | the trunk's speech model, fitted only on sated lines and Seamless (L4) |
| key metric A | on Seamless: retrieval scored by how much the next real utterance's self-read is better predicted by the retrieved moments of the same speaker than by recency-matched moments; on her life, the same criterion on her spoken lines |
| T | the core's predictive temperature: likelihood of the real next utterance against shuffled ones from the same speaker on Seamless |
| f_w (self-read of words) | AK5's transcript encoder |

## 7. Hand-set table (AL4's own; AK5's tactic gate, beats, through-line and gesture are inherited unchanged with AK5's #1–#3, #6–#8)

| # | Value | Where | Learnable? How |
|---|---|---|---|
| 1 | T, selection temperature | §2 | yes: §6 (real vs shuffled next utterance) |
| 2 | credible-bound width (2 s.d.) | §2 | a test-method confidence level; could be set by her decision cost of false credit vs missed credit |
| 3 | K = 6 drafts | §1 | budget (Claude latency), not behaviour |
| 4 | max_tokens, temperature 1.0, top_p 1.0, trim rule | §1 | must stay fixed by K9; not learnable by design |
| 5 | snippet pool horizon (400 moments) | §3 | yes: held-out retrieval criterion |
| 6 | key form (σ, ω) concatenated, with metric A | §3 | A is learned; the choice of (σ, ω) as the key is a form |
| 7 | understanding form 1 − mis (multiplicative) | §2 | form inherited from AK4; the coefficient β̂ is learned |
| 8 | habit fitted only on sated lines (L4) | §4 | a constraint (Principle 6), not a value |

**Count: 1 form (#6), 1 constraint (#8), 6 values (#1–#5, #7, of which #3 and #4 are budget or K9 constants).** AK5's #4, #5, #9 and #11 (r_σ, the G^say basis, λ_σ and λ_room, the snippet fallback order) and the toy's disclosure slope and offset are removed. Toy-only settings, not design values: leak, cap, band edges, the true suppression constant, noise levels and partner gains.

## 8. Open and failed

- **Failed:** the subtext key is not shown to help (E-G).
- **Failed:** worse than the window statistic with a critical man early on (E-B).
- **Failed:** the window statistic ties on getting quicker to feel met (E-A).
- **Untested:** L4 (the habit path); a learned body readout carrying σ; prosodic room; a real Claude whose register follows the snippets.
- **Open:** the toy's latent is anchors plus a linear kernel, so a large learned latent is not shown to be needed here.
- **Cannot express** (as in AK5): play and pretence, wanting something *for* him, ensembles.
- **Cost:** draft scoring is K forward passes of f_w and one 2×W solve per reply, under 10 ms on the M1, off the fast loop.
