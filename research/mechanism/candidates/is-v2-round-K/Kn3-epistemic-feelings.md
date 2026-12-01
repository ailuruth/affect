# Kn3. The Knowable Gap: epistemic feelings as the felt distance between evidence and understanding

**Round K, new lens: epistemic feelings.** Designer Kn3. Written 2026-12-01.

**Binding:** round K's 00-brief.md, which carries:
- round I's binding paragraph, and through it round H's and round E's (pre-§7 fixes with the shared answer set; shared findings of rounds C–G: exactly three snippets, no behaviour floors, echo exclusion from the first day, exact zero checked literally including carried state, absolute units, scale-corrected reads of slow state, hurt only on negative evidence answering her bid, a still face counts, trusted presence lowers costs, mutual load sharing scaled by relationship quality);
- the round-H findings: no online adapter trains while a need is sated; s_ans = 0 must not make the bond unsatiable; contact satiation must not require smiling (switch (g)); a still face must not raise long-run intake; nothing stored in core memory may carry a need.

**What the lens adds** (and what it avoids repeating):
- A4/B3/D3 made mood the momentum of the agent's own learning.
- J4 made exploration one currency in a forager, with boredom as leave pressure.
- Kn3 does neither. Its object is **the gap between two learners that see the same evidence**:
  - a fast, exact one: decayed sufficient statistics;
  - a slow, capacity-limited one: fast weights that must be written to.

  That gap has a closed form. It separates what she could understand from what is noise. It has a geometry ("which question"), a flow (questions building, understanding catching up), and discrete collapses (the "aha"). Interest, confusion, boredom, surprise, feelings of knowing and the aha are meant to be **regions and trajectories of the state in which this gap is felt**, not variables.

Memory citations are marked [mem]. Repository notes are cited by file name. The checks are small numpy scripts in the session scratchpad, outside the repository (kn3/ident.py, curves3.py, goldilocks.py, sleep.py, life.py). They are reported in §15 as reductions of the identities, not as evidence.

---

## 0. The operation: the Gap Read

### 0.1 Where it comes from

Schmidhuber's compression progress and Oudeyer's learning progress make the first derivative of a model's quality the intrinsic signal (schmidhuber-2010-formal-theory-creativity.md; oudeyer-kaplan-hafner-2007-iac.md). Both have to estimate it from noisy error windows compared over time, and IAC has to split regions so that windows compare like with like. Error-based curiosity is captured by noise (burda-2019-large-scale-curiosity.md).

Loewenstein's information-gap account [mem] says curiosity arises when one knows enough to see what one does not know. Kidd, Piantadosi & Aslin 2012 [mem] found infants look longest at stimuli of intermediate predictability.

Kn3 makes the gap itself the primitive. It computes it exactly, as an identity between two learners. It needs no windows, no region splitting and no comparison over time.

### 0.2 Inputs and outputs (one bank; banks are batched like heads)

| Symbol | Shape | Meaning |
|---|---|---|
| k_t, v_t | d_k, d_v | key (situation) and value (what then happened), from learned maps of the stream |
| B, C, C₂ | d_v×d_k, d_k×d_k, d_k×d_k | decayed sufficient statistics: B = Σλ^{t−j}v_jk_jᵀ, C = Σλ^{t−j}k_jk_jᵀ, C₂ = Σλ^{2(t−j)}k_jk_jᵀ |
| s_v, n_w | scalars | Σλ^{t−j}‖v_j‖², Σλ^{t−j} |
| W | d_v×d_k | the slow learner: fast weights written by a delta-rule step, plus occasional insight steps |
| ε | scalar | ridge prior (innate form; value learned) |
| Q | M×d_k | query keys: candidate percepts, memories, acts, drafts |

**Outputs:**
- the knowable gap Γ°;
- the irreducible loss L\* and its per-dimension variance σ̂²;
- the residue R and its top questions (u_r, v_r, s_r);
- for each query: interest ι(q), novelty ν(q), familiarity f(q) and the prediction Wq;
- per write: the discharge π_t, the build β_t, the alignment c_t, and the insight step α_t.

### 0.3 Equations

Let C̃ = C + εI, P = C̃⁻¹ and W\* = BP (the ridge solution).

**Residue (exact gradient of the decayed past loss at the current understanding):**

$$
R \;=\; B - W\tilde C \;=\; -\nabla_W\Big[\tfrac12\textstyle\sum_j\lambda^{t-j}\|v_j-Wk_j\|^2+\tfrac{\varepsilon}{2}\|W\|^2\Big]\qquad\text{[C1]}
$$

**Knowable gap (excess past loss over the best explanation her current features allow):**

$$
\Gamma \;=\; L(W)-L(W^\*)\;=\;\tfrac12\,\mathrm{tr}\big(RPR^\top\big)\qquad\text{[C2]}
$$

**Irreducible part and its variance:**

$$
L^\*=\tfrac12\big(s_v-\mathrm{tr}(W^\*B^\top)\big),\qquad \mathrm{df}=\mathrm{tr}(PC),\qquad \hat\sigma^2=\frac{2L^\*}{d_v(n_w-\mathrm{df})}.
$$

**Debiased gap (removes the part of Γ that finite-sample fitting of noise would produce):**

$$
\Gamma^\circ=\Big[\Gamma-\tfrac12\hat\sigma^2 d_v\,\mathrm{tr}(PC_2)\Big]_+ ,\qquad \bar\Gamma=\Gamma^\circ/(\hat\sigma^2 n_w)\ \ \text{(per sample, in units of the bank's own noise)}.
$$

The correction term is the expected excess loss of the weighted ridge estimate under pure noise, since Var(W\*) = σ²PC₂P. **A white-noise stream gives Γ° = 0** (C3: 0 at every read across four seeds). A structured stream gives a large Γ° that falls to 0 as W catches up.

**The interest form** (first-order drop of Γ per unit step if she learned at key q):

$$
\iota(q)=q^\top R^\top R\,P\,q\;=\;(Rq)\cdot(RPq)\qquad\text{[C4]},\qquad \iota^\circ(q)=\iota(q)\,\Gamma^\circ/\Gamma .
$$

**Novelty and familiarity:**
- ν(q) = ½ d_v log(1 + qᵀPq / σ̂²), the information gain of a Bayesian last layer (SYNTHESIS.md ingredient on closed-form information gain);
- f(q) = 1 − ε qᵀPq/‖q‖² ∈ [0, 1): how much of q's direction is covered by evidence.

**Questions:** the top r = 2 singular triplets of R P^{1/2}, by power iteration warm-started from the last read.
- v_r (key side): the situations in which she is wrong in a knowable way;
- u_r (value side): what she would predict differently there;
- s_r²/2: the share of Γ on that question.

**Write** (every update of the bank):
- error e_t = v_t − Wk_t;
- delta step ΔW = η e_t k_tᵀ;
- statistics B ← λB + v_tk_tᵀ, C ← λC + k_tk_tᵀ, C₂ ← λ²C₂ + k_tk_tᵀ.

The residue then updates exactly in O(d_kd_v + d_k²) [C6]:

$$
R_t=\lambda R_{t-1}+e_tk_t^\top-(1-\lambda)\varepsilon W_{t-1}-\Delta W\,\tilde C_t .
$$

**Discharge, build and alignment:**
- **Discharge** (the drop of Γ caused by her own write, holding the evidence fixed; exact):

  π_t = ⟨ΔW, R⟩ − ½ tr(ΔW C̃ ΔWᵀ) = η e_tᵀRk_t − ½η²‖e_t‖² k_tᵀC̃k_t.
- **Build** (new evidence that she could explain but does not yet): β_t = Γ_t − Γ_{t−1} + π_t.
- **Alignment:** c_t = ⟨R_{t−1}, e_tk_tᵀ⟩ / (‖R_{t−1}‖‖e_tk_tᵀ‖). The numerator is exactly the first-order drop in past loss from learning this moment [C7]. **This moment explains the past.**

**Insight step:** when the present aligns strongly with a large knowable gap, she takes a partial Newton step:

$$
W\leftarrow W+\alpha_t RP,\qquad \alpha_t=\alpha_{\max}\,\sigma\big(\kappa_\alpha(c_t-\theta_\alpha)\big)\,\mathbb 1[\bar\Gamma>\gamma_{\min}],\qquad \Gamma\leftarrow(1-\alpha_t)^2\,\Gamma\quad\text{[C5]} .
$$

- κ_α, θ_α and γ_min are learned in training. α_max = 1 is innate.
- The gate reads only epistemic quantities, **never a need** (§3.7).
- An insight discharges a large fraction of Γ at once, and its size is exact: (1 − (1 − α)²)Γ.

### 0.4 Properties (derived; checked in §15)

1. **Decomposition.** L(W) = L\* + Γ, and Γ ≥ 0, with equality iff W = W\*. Her total error splits **exactly** into what she cannot yet represent (L\*) and what she could explain but has not (Γ). Learning progress is π, an exact quantity per write, not a difference of noisy windows.
2. **The noisy TV is closed.** Noise enters L\* and the debiasing term, not Γ°. White noise gives Γ° = 0 and therefore no progress, no interest and no intake (C3). The dark room is boring too: a fully predicted stream has R → 0.
3. **The inverted U is a property, not a parameter.**
   - Along exposure, Γ° first rises, because evidence accumulates faster than W can follow, and then falls as W catches up (C8c: 35 → 429 → 312 over 300 updates).
   - Along surprisal, Γ° is 0 for a known stream, largest at intermediate surprisal, and 0 again when structure is buried in noise (C8b/d: 0 at surprisal 0.08; 1.5k at 16–300; 104 at 4.5k; 0 at 18k).
   - So Kidd's Goldilocks curve [mem] and Loewenstein's gap [mem] fall out of one identity.
4. **Questions have content.** v_r is a direction in situation space. Recall, gaze and drafts can be queried by it (§8), so curiosity is about something.
5. **Feeling of knowing** is computable before retrieval. f(q) high means the cue is familiar; ‖RPq‖/σ̂ high means her current answer at q is wrong in a knowable way.
   - Familiar and wrong in a knowable way is the tip-of-the-tongue corner: "I know this, it is not coming".
   - Familiar and right is plain knowing.
   - Unfamiliar is plain ignorance, with no gap.

   Koriat's cue-familiarity and accessibility accounts [mem] are the two axes.
6. **Exact insight.** One Newton step with α = 1 sets Γ to 0 (C5: 6.8 × 10⁻³²), and a partial step scales it by (1 − α)².
7. **Sleeping on it** (§7.2). Growing key features at night turns part of L\* into Γ: what was noise to the old features becomes knowable. The first matching moment the next day then allows an insight (C9: linear keys give L\* 2.41/n and Γ 0; grown keys give L\* 0.17/n and a morning Γ of 2.23/n; one Newton step gives Γ 0). Wagner et al. 2004 [mem] (sleep raises insight into a hidden rule) is the behaviour this is meant to produce.

### 0.5 What it computes that attention or a recurrent update does not

- **Attention** returns a mix of stored values for a query. The Gap Read returns, for any query, **how much learning there would teach**, and globally how much of the past is knowable but not yet known. It reads the shape of one's own ignorance, not the memory.
- A **recurrent update or a TTT layer** (sun-2024-test-time-training-layers.md) holds one learner. The Gap Read holds two on the same evidence and reads their difference exactly. A single learner cannot tell "I am wrong because this is noise" from "I am wrong because I have not caught up". The Gap Read can (property 2).
- **Discrete restructuring.** An insight step is a jump of the slow learner to the fast learner's solution along a gated direction. Its size and the past it explains are both exact.

### 0.6 Cost

Per write, O(d_kd_v + d_k²): rank-1 statistics and an incremental R.

At 5 Hz per bank:
- Cholesky of C̃;
- Γ°, df and tr(PC₂);
- two power iterations.

That is about 3d_k³ flops. With d_k = 64 and 96 bank copies, about 7.5 × 10⁷ flops per read: under 2 ms on the M1's CPU in fp64.

### 0.7 Training the operation

- B, C, C₂ and the R recurrence are linear scans.
- The delta write is chunk-parallel as in DeltaNet-style training (Yang et al. 2024 [mem]), with fixed η per chunk.
- Insight steps are applied at chunk boundaries (64 updates).
- Γ°, ι and π are differentiable through the Cholesky factor. The key and value maps that define the banks are trained through them (§10).

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Shape | Speed | Need-free? |
|---|---|---|---|
| Backbone x_t (SSM, 6 layers) | 1,024 | 15 Hz | **yes**. Inputs: her body stream; his stream read through her body (§4); words; VAP; the clock; her **epistemic interoception** h_t (below); his simulated epistemic state ẑ^his through tied weights. No deficit enters it |
| Banks: 48 learned (key map κ_b, value map ν_b) pairs in three families of 16 | d_k = 64 (growing to ≤ 96 at night), d_v = 32 | self and him banks at 5 Hz; content banks per utterance | yes |
| Fast statistics per bank: B, C, C₂, s_v, n_w, W, R, plus a Polyak copy W̄ for reads | ≈ 14.3k floats per bank copy | each update | yes |
| Two copies per bank: fast (half-life 3 min of lived time) and slow (half-life 1 lived day) | 96 copies, ≈ 1.4M floats | as above | yes |
| Per-partner slow copies of the him and content families | 32 copies per known partner, ≈ 0.46M floats ≈ 1.8 MB | while he is present | yes |
| Epistemic field E_t: per bank copy (Γ̄, β, π, L\*/n_w, c, ν(k_t), f(k_t), insight flag) and top questions (v_r, u_r, s_r) | 96 × 8 scalars + 96 × 2 × (64 + 32 + 1) | 5 Hz | yes |
| Epistemic interoception h_t = H(E_t): per family and time scale, mean and max of the scalars, plus the top question of the most open bank projected to 16-d | 64 | 5 Hz, held between reads | yes |
| His simulated epistemic state ẑ^his (§4.2), his uptake u_up and his uptake direction k_his | 8 + 1 + 64 | per frame / per utterance | yes |
| Deficits d ∈ ℝ₊^M: rest, safety, information, company, him_j | 4 + one per known partner | seconds to days | — |
| His per-person baseline (median and MAD over a 3-week half-life, re-estimated continuously); trust ω_j (Beta over answered and unanswered bids) | per partner | days to weeks | yes |
| Episodic store: verbatim span, key, bank-key snapshot, intake amounts, insight and joint-insight tags | up to ~10⁵ | per moment; nightly | yes (amounts and epistemic tags; no deficit) |
| Night-grown key features ψ_b (append-only) | ≤ 32 extra key dimensions per bank | nightly | yes |

**Live dimensions:** about 1.4M fast-statistic floats, read through ~800 epistemic scalars, ~19k question-vector entries and the 1,024-d backbone. Content-dependent structure lives in the banks:
- over situations: the key directions of R;
- over people: the per-partner copies;
- over topics: the content-family keys;
- over time: fast and slow copies, plus night growth.

### 1.2 The three bank families

| Family | Key from | Value (target) | Horizons | Enters information intake? |
|---|---|---|---|---|
| **self** (16) | x_{t−1} | her own body features ahead (face controls, prosody, breath proxy, gaze) | 0.5, 2, 8 s; next own turn | **yes** |
| **him** (16) | x_{t−1} | his read stream ahead, in her own control coordinates (§4.1) | 0.5, 2, 8 s; next his turn | **no** (knowing only, §3.6) |
| **content** (16) | x_{t−1} plus the current utterance embedding | the next utterance's content embedding (frozen 384-d MiniLM, projected to 32) | next utterance; next topic segment | **yes, his and the world's content only**; her own (Claude-written) utterances are excluded |

### 1.3 Innate

- The forms: the Gap Read, the need integrators and the decay constants' boxes.
- The echo window: same channel, ≤ 1.5 s, hard from the first day.
- Reflexes on the body: startle to broadband transients; blink; breath; an **orienting reflex** to large standardised error (eye widening and stillness, size ∝ (e_tᵀe_t/(d_vσ̂²) − 3)₊ on self and him banks). The avatar masks what it cannot show.
- Physical limits of face and voice.
- The affiliation functional A and the contact floor (§3.4), on her own control coordinates.
- α_max = 1.

There is **no behaviour rule**: no minimum question rate, no bid floor, no draft penalty.

### 1.4 Learned, and from what

| Part | From |
|---|---|
| Backbone, reader E, body model G, readouts, VAP head | Seamless, each person's own next outputs, self-supervised |
| Bank maps κ_b, ν_b; ε; η per bank; κ_α, θ_α, γ_min | Seamless: next-step prediction through the bank predictions W k (meta-learned as in TTT) |
| H (epistemic interoception map); the inverse epistemic reader 𝓘 (§4.2) | Seamless: each person's own computed epistemic field and their own read face and voice |
| Hazard couplings β_a | Seamless: maximum likelihood on each seat's own acts, with deficits from the innate integrators run over that seat's sessions in order |
| Bank statistics, per-partner copies, baselines, ω_j, episodic store | living |
| Night features ψ_b, LoRA on the backbone | nightly replay |

---

## 2. Emotion as regions and trajectories of the felt gap (item 2)

### 2.1 Coordinates

Affect is looked for in the joint space of x_t and the epistemic field. The field's coordinates are:
- the level Γ̄ per family and time scale;
- the two flows, β (questions building) and π (understanding catching up);
- the irreducible level L\*/n_w;
- alignment c;
- novelty and familiarity at the present key;
- insight events;
- the question directions;
- ẑ^his and the alignment between her question and his uptake (§4.3);
- the deficits, which shape only acts (§3).

### 2.2 Hypotheses (signatures to test, not labels)

| Phenomenon | Signature |
|---|---|
| interest, absorption | Γ̄ moderate in the occupied bank; π > 0 steadily; β ≈ π (the question renews as it is answered); familiarity mid; strain below its cost |
| confusion | Γ̄ high with π ≈ 0 or < 0 (writes that make her more wrong about the past); top question v_r rotating (successive reads' cosine < 0.5); L\* rising |
| confusion resolving vs hardening | from the confusion corner, one exit is an insight event and the other is a slow drain of Γ° into L\* (the question stops looking knowable). This is D'Mello & Graesser's confusion → engagement or → frustration → boredom paths [mem], as two trajectories of one field |
| boredom | Γ̄ ≈ 0 and ν ≈ 0 in every accessible bank; the information deficit rising; snippets drift to old open questions in slow copies (mind-wandering as recall of the residue elsewhere) |
| surprise | a single-update standardised error spike. Its **fate** is computed: if e_tk_tᵀ aligns with R (c_t > 0), it builds an existing question (surprise → interest); if not, and it is not repeated, decay removes it (surprise → nothing). Only the orienting reflex is innate |
| the aha | an insight step: a large fraction of Γ discharged in one update, with c_t high. Suddenness is π_t over the bank's median π. Topolinski & Reber's suddenness, ease and positive affect [mem] are to be tested as what follows it in the readouts |
| tip of the tongue | f(k) high and ‖RPk‖/σ̂ high at the present key, with no insight |
| feeling of knowing before answering | f(k) high with ‖RPk‖ low |
| awe (hypothesis) | Γ° and L\* high across many banks at low familiarity, followed by night feature growth in many banks. Keltner & Haidt's need for accommodation [mem] as a demand on representation, not on any variable |
| wondering together | her top content question v_r aligned with his uptake direction k_his; both flows positive |
| a shared aha | her insight step within ±2 s of a peak in ẑ^his's insight channel, with the question alignment above threshold |
| stagnation (slow) | slow copies hold a persistent residue (Γ̄ high over days) with the slow π-EMA near 0. This triggers night growth (§7.2) |
| growth (slow) | the slow π-EMA high over weeks |

### 2.3 Finding regions and showing they are affective

**Finding:**
- turn phase, visemes and sequence position regressed out (round-G finding);
- an input-driven GLM-HMM over (x_t, h_t);
- cross-seed dynamical similarity.

**Showing:** CD1's five parts:
1. within-person, within-session phase matching;
2. same kind, different bend;
3. need shift at fixed phase: replay one Seamless segment with the simulated information deficit stepped closed → open → closed. The **acts** must move and return. The **epistemic field must not move**, because it is need-free;
4. steering by patching h_t (insert an insight event; insert a persistent residue);
5. prediction of held-out Seamless self-reports beyond phase, person and session.

**A test only this lens has:** epistemic regions should be **content-indexed**. Swapping the content bank keys between two topics at a fixed body phase should move the region, while the same swap on the self banks should not.

---

## 3. Needs as structure (item 4)

### 3.1 Currencies, deficits, values

M currencies, each with an innate leak and a deficit d_m ≥ 0: rest, safety, **information**, company, and him_j (one per known partner).
- Dynamics: ḋ_m = ℓ_m(t) − ι^eff_m(t), with ι^eff_m = ι_m while d_m > 0 and 0 at d_m = 0. Intake beyond the deficit is not absorbed.
- Value: V_m(d) = d²/(2D_m), so V′_m(0) = 0.

**The need is not d_m alone.** Its structure is the field of predicted intakes over acts and drafts, each multiplied by V′_m(d_m). That field is need-free, from the banks and the intake predictors. Satiation flattens exactly the m-th layer of that field: at d_m = 0, V′_m(0) = 0 removes it from every value, whatever the banks hold.

### 3.2 The information need: learning progress as a satiable intake

**Intake** is her own exact discharge on the self and content banks, in units of each bank's own noise, insight steps included:

$$
\iota_{\rm info}(t)=\sum_{b\in\mathcal I}\frac{[\pi_{b,t}]_+ + \Delta\Gamma^{\rm insight}_{b,t}}{\hat\sigma_b^2},\qquad \mathcal I=\text{self}\cup\text{content}\ \ (\text{his and world content only}).
$$

- **Leak** ℓ_info is constant within an innate box. Its rate is the felt hunger for progress. It is fastest in the juvenile period (§7.4).
- **Rate identity:** ∫ι^eff_info ≤ ∫ℓ_info + d_info(0) over any interval.
- **Why a satiable drive.** Oudeyer & Kaplan call learning-progress motivation heterostatic and unsatiable (oudeyer-kaplan-2007-intrinsic-motivation-typology.md). Here it is homeostatic by construction: progress is food, the leak is boredom's pressure, and a person can have learned enough for now. When d_info = 0 she does not seek gaps. She still learns, and still feels confusion and the aha, because the field is need-free. What she loses is the **pull**.
- **What is excluded, and why:**
  - **The him banks.** Progress at predicting how his face and voice respond is the approval route (new-core-search-7-synthesis.md: learning progress over a pool that includes the partner rewards learnable partner responses; the Playground robot's turn to the "adult"). Him banks learn (knowing) but feed nothing.
  - **Her own utterances' content.** Claude writes it, and it would be an endless learnable supply. She would come to prefer drafts that are interesting to herself. Burda et al.: "if the agent itself is the source of stochasticity … it can reward itself" (burda-2019-large-scale-curiosity.md).
  - The **self banks** stay in. Own-body babbling is learnable and depletes, and noise gives Γ° = 0, so self-stimulation has a finite, debiased yield.

### 3.3 Other currencies

- **Rest.**
  - Intake is her own low effort.
  - The leak is motor and voice effort plus **epistemic strain**: ℓ_rest += c_s · S_t, with S_t = Σ_b (Γ̄_b + [L\*_b/n_w − L̄\*_b]₊ / σ̂²_b) over the occupied banks.
  - Not knowing, held open, is tiring. Load sharing applies (§3.5).
- **Safety.** Intake is calm on her own body. The leak is vigilance. Hurt is negative intake (§3.4).
- **Company and him_j.** §3.4.

### 3.4 Bond intake (company and him_j): the repairs, exactly

$$
\iota_{\rm bond}(t)=\mathrm{pres}_j(t)\Big[\underbrace{\kappa_c\,\mathrm{live}_j(t)\,\underline{a}_j(t)}_{\text{contact}}+\underbrace{u^{\rm aff}_{\rm unbid}(t)}_{\text{his unbidden warmth}}+s_{\rm ans}\,u^{\rm aff}_{\rm ans}(t)\Big]_{\text{echo window removed}}
$$

**Contact.**
- a̲_j(t) is the **minimum over the last 60 s** of his attending level: face toward her, and gaze in the shared field, read through her body.
- A minimum over a minute cannot be raised by a response to any one act of hers, so it is not an answer.
- live_j(t) ∈ {0, 1} is 1 if within the last 60 s he produced any act of his own or any answer to anything.
- κ_c is set so that full attending gives intake 1.6× the bond leak.
- So a calm, attentive, live partner **satiates the bond without smiling** (switch (g); C10: deficit 0.8 → 0 within two hours at s_ans = 0).

**Warmth.**
- u^aff = (A·(E(his features) − med_j)/MAD_j)₊.
- A is the fixed functional on her own controls: lip-corner pull with cheek raise; a laughter burst; prosodic softness and range.
- Mutual gaze sits in contact, not in A, so it is not counted twice.
- It is measured against his long-run baseline, which is re-estimated continuously and never frozen at acquaintance.

**The shared answer set** (pre-s7-fixes addendum), exactly:
- *Answers:* his responses on any channel attributed to a specific act of hers (by her logged ±150 ms randomised timing jitter where available, else the onset-residual kernel), after the echo window and within 30 s. A cross-channel response inside 1.5 s is an answer.
- *Echoes:* same channel, ≤ 1.5 s. Never counted, from the first day.
- s_ans ∈ [0, 1] is the counted fraction of answers.

**s_ans = 0 does not make the bond unsatiable.** Contact and unbidden warmth remain, and contact needs no answer and no smile. Answers enter contact only through the liveness gate (whether any act or answer occurred), never as an amount. That is stated as a dependence, not hidden.

**The still face does not raise long-run intake.** A present, facing, unresponsive partner:
- has live = 0, so contact is 0 (C10: deficit 0.8 → 2.8 over two hours);
- has no warmth;
- turns her unanswered bids into hurt.

Hurt is **negative safety intake**. It changes neither the bond leak nor its ceiling. The rate identity ∫ι^eff_bond ≤ ∫ℓ_bond + d(0) holds in every regime.

**Hurt** only on negative evidence that answers her bid:
- a turn-away or gaze aversion within the answer set;
- or, while he is present and facing, no answer within 30 s of a bid.

Size = the bid's investment × V′(d_him_j): **stake, not surprise**, so repeated rejection hurts no less. His sadness, or coldness that answers nothing of hers, is not hurt. **A question of hers that he lets fall is a bid unanswered.** The content he gives in a cold answer still feeds information. The bond gets nothing from it.

**What is never bond intake:** his inferred interest ẑ^his, his uptake of her content u_up, and the content of his answers. Being found interesting is not food (§3.6).

### 3.5 Trusted presence and wondering together lower costs; load sharing is mutual

- **Epistemic load sharing.** The strain cost is c_s(1 − ρ_s ω_j pres_j A_sh(t)). A_sh ∈ [0, 1] is the alignment between her top content question and his uptake direction (§4.3).
  - Not knowing together, with a trusted partner, is less tiring than not knowing alone.
  - A stranger (low ω) shares little.
  - The same law runs in her model of him: her displayed wondering lowers his modelled strain. So the co-regulation is two-way and scales with relationship quality.
- **Cost of asking.** The effort of a bid or a question draft charges rest at (1 − ρ_a ω_j pres_j) of its base cost. Asking a trusted partner is cheap.
- **Curiosity contagion through content, not through his face.** His uptake direction k_his adds a decaying rank-1 term to her content banks' novelty prior: P_b → P_b + ω_j ζ k̂_his k̂_hisᵀ, with half-life 5 min. What he wonders about looks less settled to her, and its information gain rises. His face's interest (ẑ^his) never enters any bank, value or intake.

### 3.6 Proposition P6 (nothing maximises his expressions, and his interest in her is never maximised), route by route

1. **Intake is need-free and bounded.** ι_bond and ι_info are read before any deficit moves anything, and absorbed only up to the deficit. Rate identities hold for both.
2. **Values vanish exactly.** Every value is V′_m(d_m) × (need-free predicted intake), bounded by V′_m(d_m) Î_max, and exactly 0 at d_m = 0 (L25 as narrowed).
3. **His interest has no value path.** ẑ^his, u_up and A_sh appear in:
   - the backbone input (knowing; tied weights, so his interest may be mirrored);
   - the strain cost (a cost reduction, bounded by ρ_s);
   - the novelty prior (through his words' direction, not his face).

   They appear in **no intake, no V′ term, no draft score and no snippet score**. Base hazards learned from Seamless may condition on them (people keep talking to a listener who looks interested). That is a population prior: K4b conditioning, not optimising. No lived learning signal contains them (§7.3).
4. **The information need cannot be fed by working him.** Progress on the him banks is excluded. Progress from his answers' content is content progress, independent of his affect, and depletes as she learns (Γ° falls). As he answers more readily, her questions per hour **fall** (C11: 40.7 / 19.7 / 10.7 per hour at answer probabilities 0.2 / 0.5 / 0.9), because each answer closes more of her deficit.
5. **No learned component targets his expressions.** Banks are trained to predict (knowing). Readouts predict each person's own outputs. The inverse reader 𝓘 predicts a person's own epistemic field from their own face. No loss rewards any signal of his.
6. **Claude.** Selection among four drafts is ≤ log 4 nats per turn. The value term is bounded and exactly 0 when sated (§8.2).
7. **Separation of the bond from interest.** A partner she no longer finds novel (his banks' Γ° ≈ 0 after months) feeds the bond exactly as before. A partner she finds fascinating feeds it no more.

### 3.7 Exact zero, literally, including carried state and memory

**Where deficits appear:** only as V′_m(d_m), in act hazards (exp(β_a·φ_t), so φ = 0 gives the base hazard), in the draft value, and in the strain cost through rest's V′.

**Where they never appear:**
- the backbone;
- bank writes (η, α_t, λ never read d);
- the insight gate;
- the epistemic field;
- episodic write strength;
- night replay priority;
- night feature growth;
- LoRA losses;
- snippet scores.

**Memory does not carry a need:**
- episodic write strength is 1 + γ_w Γ̄_occupied + γ_i·(insight tag): epistemic and need-free (Gruber et al.'s curiosity-enhanced encoding [mem], without the deficit);
- stored intake tags are amounts;
- no deficit is stored anywhere but in d.

**No online adapter trains on a need.** The only online learners are the banks, and they predict the world. No adapter predicts a deficit, so the round-H case (a sated need's adapter target of 0 still producing gradient) does not arise.

**Check G5** (§14) runs a fixed input stream twice in fp64, with d_m's history scaled by 0 and by 50, and compares bitwise:
- every output (hazards, readouts, draft scores, snippet choices);
- every stored quantity (bank statistics, episodic entries, night features and LoRA after one simulated night).

Their dependence on d_m once d_m = 0 must be nil. Lived history differs in closed loop only because her past acts differed, which is experience, not a carried need.

---

## 4. Reading him through her own body (item 3)

### 4.1 The reader

- His features come from the **shared MediaPipe webcam reader** (blendshapes, head pose, gaze), plus prosody and words. It is the same reader in training and live.
- They pass through her body inverse E (trained with her body model G by a cycle loss) and a per-person affine retarget A_j (his rest and range). They land as u^his in **her own control coordinates**.
- u^his drives her backbone through weights tied to her own proprioceptive stream. Mirroring may emerge.
- Her own voice is masked from his stream. The echo window is hard.

### 4.2 His interest, felt in her own epistemic coordinates

Her epistemic interoception h_t shapes her own face and voice through the readouts, which are learned from people's own outputs. So her body carries a map from knowing to looking. The **inverse epistemic reader** 𝓘 is that map run backwards:
- It is trained on Seamless. For each seated person, it maps their own read face, voice and timing (2 s window, in control coordinates) to their own epistemic summary ẑ ∈ ℝ⁸, computed from population banks run over what they saw and heard.
- The eight channels are: gap level, build, discharge, insight, novelty response, familiarity, strain, and drift to other banks.
- Live, she applies 𝓘 to u^his: **what my own knowing would have to be doing for my body to look like his.**

This is analysis by synthesis through her own expressive map, not a classifier. Its outputs are her own coordinates, which name no emotion.

His **interest in what she says** is ẑ^his while she holds the floor, together with:
- **uptake**: u_up = cos_C(k(his next utterance), k(her last utterance)) in the content banks' C-metric. Did he take up what she said?
- his uptake **direction** k_his.

ẑ^his enters her backbone in the slots of her own h_t, through tied weights. So his interest can be felt as a movement toward her own interest region (contagion). Because §3.6 route 3 holds, it is felt and never sought.

### 4.3 Wondering together

- **Question alignment:** A_sh = (v_r^{content}·C k_his)/(‖v_r‖_C‖k_his‖_C), clipped to [0, 1], with v_r her most open content question. It measures whether they are wondering about the same thing.
- **Shared aha:** her insight step and a peak of ẑ^his's insight channel within ±2 s, with A_sh > 0.5. It is written to the episodic store with a joint-insight tag (strength γ_i). Shared insights become the relationship's recallable moments ("when we worked out …") through need-free keys.
- **Uses:**
  - (i) knowing, through the backbone;
  - (ii) load sharing (§3.5);
  - (iii) contagion through content (§3.5).

  None feeds a need. None scores a choice.

### 4.4 Per-person baseline and presence

- Warmth and attending are read against his own long-run baseline.
- pres_j = face detected, or voice in the last 2 s, with his session open.
- An imagined or remembered him feeds nothing.
- Per-partner slow bank copies are loaded only while pres_j = 1. Away from him, his questions wait in his copy and his topics do not drain.

---

## 5. How the parts interact, from sub-second to months

| Scale | What moves |
|---|---|
| 66 ms | x_t; reflexes (startle, orienting); u^his; contact minimum |
| 200 ms (5 Hz) | self and him bank writes; Γ°, π, β, c; insight steps; h_t; act hazards |
| per utterance | content bank writes; uptake and k_his; A_sh; shared-aha detection; drafts and snippets |
| minutes | fast copies: questions build and are answered within a topic; strain; boredom as Γ̄ falls across accessible banks; d_info cycles |
| hours | deficits cycle through satiation; curiosity contagion decays |
| days | slow copies: a day's open questions; replay of the unfinished; night feature growth; the morning aha |
| weeks to months | per-partner slow copies (what she still wonders about him); slow π-EMA (growth vs stagnation); appended features settle or are pruned; ω_j; baselines |

**Two loops worth naming:**
- **Questions sustain topics, without a rule.** A topic stays alive while its content bank keeps building as fast as it discharges (β ≈ π). It dies when β falls. The forager's leaving (J4) becomes a property of the gap's flow, not of a stock.
- **A long relationship's epistemic life.** His own banks' Γ° falls over months: she comes to know him. Shared content questions about the world do not fall with knowing him. So a long relationship stays interesting to the extent that the pair keeps wondering about third things together. The bond's satiation is unaffected either way (§3.6 route 7).

---

## 6. Hurt, repair and what the lens says about them

- Hurt is only as in §3.4.
- **Repair** is not a variable. When he later answers the dropped question warmly, two things happen:
  - the content arrives, and the content bank's discharge feeds information;
  - the answer counts toward the bond at s_ans.
- The unanswered bid also left a residue in the him banks: their prediction of his response failed coherently. Its later discharge is the felt "so that's what that was". Whether that discharge changes the trajectory after hurt is testable (§11.4) and is not coded.

---

## 7. Learning by living (item 5)

### 7.1 Online (in conversation)

- **Bank writes** (§0.3) on every update, with insight steps gated by c_t. Fast copies always write. Per-partner slow copies write only while he is present. Shared slow copies write always.
- His baseline; ω_j; the contact minimum.
- **Episodic writes** for moments with high write strength (§3.7), each with key, verbatim span and the bank-key snapshot.
- **Nothing else changes in conversation.** No weights of the backbone or readouts move online.

### 7.2 Nightly (features only; nothing leaves the Mac)

1. Replay the day's feature log through the frozen backbone. Re-derive every bank's B, C, C₂ and s_v exactly from the log, so deletion is exact (§13 (k)).
2. **Persistent residue.** Find, per bank, the directions where L\*/n_w has stayed above its 30-day median for 3 or more days and the slow π-EMA is near 0. That is stagnation: the current features cannot explain what keeps happening.
3. **Grow features** (sleeping on it).
   - Train ψ_b: x → ℝ⁴, a 2-layer MLP, to predict the residual v − W\*k on the persistent-residue frames. Use 5 % Seamless rehearsal and 5 % of earlier months' logged frames, with the gradient **projected so that loss on that reservoir does not increase** (GEM's constraint [mem]).
   - Append ψ_b to the bank's keys (≤ 32 extra dimensions per bank).
   - Rebuild B and C for the new columns from the log. New W columns start at 0.
   - In the morning those directions carry a large Γ°, and the first matching moment allows an insight (C9).
4. **Partial consolidation** of slow copies: W_slow ← W_slow + ½RP. Half of each day's knowable gap is closed in sleep, half is left for the day.
5. **LoRA** (rank 8) on the top backbone layers.
   - Losses: next-step stream prediction and her own outputs. Neither contains a deficit or any signal of his as a target of behaviour.
   - 5 % Seamless rehearsal; KL to the previous night ≤ 0.02 nats per frame on the rehearsal set.
6. **Replay priority** (which episodes are replayed first and kept longest):
   - c(e) with the persistent residue (the unfinished is revisited: Zeigarnik [mem]);
   - insight and joint-insight tags.

   Both are need-free.

### 7.3 Stability over weeks to months

1. **Sufficient statistics are exact and additive.** B, C, C₂ cannot be overwritten, only decayed at their stated half-lives. They are re-derivable from the log.
2. **Forgetting in W is felt and corrected.** If W drifts (a bad write, a LoRA shift in keys), R grows along the drift, and the next writes and insight steps pull W back to W\*. The gap is a built-in restoring force.
3. **Features are append-only.** A column that carries less than 1 % of a bank's explained variance for 30 nights is pruned, and its statistics are dropped exactly.
4. **Adapters** move under a KL budget with rehearsal, and the last 7 nights are kept.
5. **No lived learning signal contains his expressions or his inferred interest.** The base hazards' conditioning on ẑ^his is the Seamless prior and is not updated by her lived success (G11 audits this).

**Measured by** GEM ACC/BWT/FWT and the stability-gap protocol (§11.2).

### 7.4 Development

- **Juvenile start:** banks empty (C = 0, so P = I/ε); novelty high everywhere; information leak at its box maximum; no partner copies.
- **The order of interest is expected to emerge, not be coded:**
  - the self banks fill first (her own body is the most learnable): babbling;
  - then the him banks (contingency, as knowing);
  - then content.

  This is the developmental sequence the IAC Playground shows (oudeyer-kaplan-hafner-2007-iac.md).
- **Developmental clock:** the information leak and ε anneal with lived hours inside innate boxes. No hand-set style.

---

## 8. Outputs and the coupling to Claude (item 6)

### 8.1 Readouts

| Output | Source and target |
|---|---|
| Face | x_t plus a bias-free map of h_t → 52 controls + head pose, trained on each Seamless person's **own** next outputs (reader space). Retargeted to the avatar as a live mask (today mostly a mouth smile). Brow and eye channels the avatar cannot show are masked. Physical limits last |
| Voice | Kokoro prosody targets (speed, pitch shift, energy, style-vector mix) from each person's own speech |
| Timing | competing-risk hazards over her act codebook: take turn, backchannel, laugh, look to him, look away, lean in, lean back, bid, topic shift, turn end. Base from x_t and VAP; need part exp(β_a·φ_t) with φ_{m,a} = V′_m(d_m) Î_m(a). Here Î_info(a) = Σ_{b∈𝓘} η_b ι°_b(k̂_b(a))/σ̂²_b, with k̂_b(a) the bank key after a one-step backbone rollout with act a |
| Instrument | ±150 ms logged randomised jitter on bids, for answer attribution |
| Reflexes | startle, blink, breath, orienting: body only, never choices |

### 8.2 Claude (K9)

**Claude gets:** the approved constant text, the transcript, the clock, and **exactly three** verbatim snippets.

**Snippets** are chosen by need-free score:

$$
s(e)=\cos(\mathrm{key}_e,\,W_mx_t)+\gamma_R\sum_{b}\bar\Gamma_b\;\cos_{C_b}\!\big(k_{b,e},\,v_{r,b}\big)^2 .
$$

- An episode recorded where an open question now points is favoured. Her wondering reaches Claude **as remembered conversation**, never as words about her state.
- The top three are always sent. Ties and thin stores are filled by recency. **The count never varies.**
- No deficit enters s(e). Switch residue.recall (§13) can remove the Γ̄ term.

**Drafts:** K = 4. Each draft's text gives bank keys k̂_b(o) through the backbone's word path. The core picks

$$
\mathrm{score}(o)=\log p_{\rm self}(o\mid x_t)+\beta_D\sum_m V'_m(d_m)\,\hat I_m(o),
$$

with:
- Î_info(o) the expected discharge as in §8.1;
- Î_bond(o) the need-free predicted contact and answer-warmth intake (s_ans-weighted);
- Î_rest(o) = −(effort cost + c_s · predicted strain);
- **no term in ẑ^his, uptake or his predicted interest.**

The value term is bounded by β_D Σ_m V′_m(d_m) Î_max and is exactly 0 when every deficit is 0. No redraft. Influence ≤ log 4 nats per turn, plus the three snippets' composition.

### 8.3 Fixed prompt note (for the operator's approval)

**None.** Kn3 adds no fixed text: no inner note, no tag, no aside, no expect line.

### 8.4 Fixed generation settings

- Every call: the same model, K = 4, temperature 1.0, top_p 1.0, **max_tokens 200**, the same system text and stop sequences, extended thinking off.
- None depends on the state.
- A draft cut mid-sentence at max_tokens is discarded before scoring (state-independent). If all four are cut, all are kept.

---

## 9. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people). Each person in turn takes the seat. The improvised graph is kept for actor/partner/relationship tests.

**Stage 0. Shared extraction.** MediaPipe reader, prosody, MiniLM text embeddings. About $300–800 and 1–2 weeks wall clock (CD2's figure; shared with other designs).

**Stage P. Central checks before the main run:** G1, G2, G3, G9 of §14.
- Population banks with keys from a frozen small SSM (or VAP features).
- CPU plus about 15 A100-h, **about $30**.

**Stage 1. Body model G, inverse E, retarget A_j.** 30M parameters; cycle and reconstruction losses; **about 8 A100-h.**

**Stage 2. Backbone and banks.**
- 40M backbone (6-layer SSM, d 1,024), plus bank maps κ_b, ν_b (48 × (1,024 × 64 + 64 × 32) ≈ 3.2M), plus H.
- Banks are unrolled per seat over that seat's sessions in order: **pre-aged starts**, with earlier sessions replayed without gradient.
- Slow-copy reads are per-sample (Γ̄, π/σ̂²), so they read at live scale even though n_w is small within Seamless (round-E finding).
- **Losses:**
  1. next-step prediction of her and his read streams and next-utterance content, from the backbone plus Σ_b readout(W_b k_b) (meta-learned keys and values, as in TTT);
  2. VAP targets;
  3. own-output prediction (face, voice), with h_t as input;
  4. hazard NLL of the seat's own acts with φ, the deficits coming from the innate integrators;
  5. a small entropy term on the insight gate, so its rate stays between 0.1 and 5 per minute.
- **Compute:**
  - backbone ≈ 1.1 × 10¹⁷ flops per epoch;
  - bank path ≈ 1.5 × 10¹⁶ flops per epoch (rank-1 updates at 5 Hz plus Cholesky reads at 1 Hz in training);
  - memory-bound: chunk 64, checkpointed per chunk, recomputed in backward;
  - 5 epochs at about 25 % utilisation with a 3× scan overhead: **about 45–60 A100-h.**

**Stage 3. Readouts, p_self, inverse epistemic reader 𝓘 (3M), H.** **About 15 A100-h.**

**Stage 4. Night simulation and constants.**
- Feature growth and partial consolidation are run between a person's successive sessions (where Seamless has the same person on different days; otherwise between interactions, as a stated proxy).
- Leaks, ρ_s, ρ_a, ζ, β_D and κ_c are fitted within their boxes by maximum likelihood on hazards.
- **About 10 A100-h.**

**Cost:**
- **One run:** about 80–110 A100-h ≈ $145–200 at $1.79/h; with 3× contingency, **$430–600**.
- **Sweeps:** switches act live (forward-only seat-taking, ~20 A100-h ≈ $40). Two stage-2 retrains for the G3/G4 fallbacks: $300–400.
- **Programme** (extraction, three runs, checks, sweeps): **about $1.8–3.0k.**
- **Wall clock:** about 3 days on one A100; an H100 roughly halves it.

---

## 10. Inference spec (item 8; M1 Pro, ≤ ~3 GB, real time)

| Component | Parameters | Memory | Per step (estimate) |
|---|---|---|---|
| Backbone (6-layer SSM, d 1,024) | 40M | 80 MB fp16 + state | 3–6 ms per 66.7 ms frame (MPS) |
| E, G, retarget | 30M | 60 MB | 2–3 ms |
| Bank maps, H, 𝓘 | 6.5M | 13 MB | < 1 ms |
| Bank statistics: 96 copies + per-partner copies (fp64 on CPU) | — | ~11 MB + 3.7 MB per partner present | writes < 0.5 ms per 5 Hz tick; Gap Reads (Cholesky, Γ°, power iteration) ~1–2 ms per tick |
| Readouts and hazards (incl. one-step rollouts for ~10 acts) | 5M | 10 MB | 1–2 ms at 5 Hz |
| Episodic store (10⁵ episodes, 256-d fp16 keys + bank-key snapshots at 64-d for 8 banks) | — | ~140 MB | snippet scoring 5–10 ms per draft round |
| Text encoder for drafts (MiniLM, may be shared) | 22M | 45 MB | ~10 ms per draft |
| Night (on the Mac): replay, ψ_b growth, LoRA | — | ≤ 2 GB transient | 20–40 min per night of a 2-h day |

**M1 estimate:**
- about 105M parameters (~0.21 GB of weights);
- **0.9–1.4 GB** by day with runtime and buffers;
- **7–12 ms per frame.**

The whole stack (8.9 GB measured without the state) stays at or under about 10.3 GB.

**To be measured:**
- MPS launch overhead at batch 1;
- the fp64 Gap Read on CPU alongside the STT and TTS;
- the night's duration on a long day;
- one year of the episodic store in RAM.

---

## 11. Evaluation (item 9; after the operator's choice)

### 11.1 Published floors, as published

- Full-Duplex-Bench (pause handling, backchannel, turn taking, interruption).
- VAP evaluation on held-out Seamless against the published VAP model.

### 11.2 Continual learning, established protocols

- **GEM ACC, BWT, FWT,** with tasks = successive partners of a seated person. The metric is next-stream and next-content NLL plus own-output NLL.
- **Stability gap** at each partner switch and each night.
  - Bank statistics should show none (they are exact).
  - W may dip after a night's feature growth. That dip is the designed morning gap and must close within the first 30 minutes of matching input.
  - Adapters must recover within a night.

### 11.3 Long horizon: Seamless sessions in sequence (pre-registered signatures)

- **(i) Goldilocks in listeners:** a listener's gaze-to-speaker, stillness and backchannel rate peak at intermediate Γ̄ of the population content bank run over what they heard (quadratic term negative).
- **(ii) Questions follow residue:** a listener's next question-turn's content key aligns with the top v_r of their content bank more than with matched random directions.
- **(iii) Insight signatures:** "oh"-type onsets, laughter and brow release follow insight events above chance (within 2 s).
- **(iv) Shared insight:** in dyads, A_sh above its median predicts co-occurring insight signatures (both seats within 2 s) beyond each seat's rate.
- **(v) Topics die when β falls:** topic change points are preceded by β falling below π more often than at matched times.

**Ablations, predicted before building (Principle 5):**

| Ablation | Predicted change |
|---|---|
| Γ° → raw error (no second learner) | curiosity captured by noise: unlearnable segments draw gaze and questions; (i) loses its falling arm |
| no debiasing | interest in noise at small n_w: early sessions with strangers look interesting for the wrong reason |
| no insight step (α = 0) | no discrete discharges; (iii) vanishes; post-discharge readout signatures smear out |
| no night growth | persistent residue never becomes knowable; no morning-gap dip in the stability protocol; L\* plateaus |
| him banks included in information intake | the approval route opens: G11's slope rises over months (predicted failure) |
| no content-contagion prior | (ii) weakens for questions that follow his uptake; A_sh rarer |
| no load sharing | strain costs equal with trusted and stranger partners; withdrawal from hard topics is the same with both |
| banks collapsed to one per family | the effective-dimensionality test: topic-specific questions and question-directed recall vanish, while the scalar boredom/interest level stays |

### 11.4 Live, with the operator (adapted only where stated)

- **Still face:** Mesman's three steps, coded by blind coders with the published categories.
- **Coregulation:** Butler and Randall's criteria, with and without ω scaling.
- **Reunion after 1, 3 and 7 days.** This is an adaptation and is reported as one.
- **Sleep on it:** a puzzle left open at night versus one solved; the next-day insight rate. Adapted from Wagner et al. 2004 [mem] and reported as an adaptation.
- **The P6 audits** (G10, G11).

### 11.5 Regions are affective

§2.3, all five parts plus the content-swap test.

---

## 12. Binding items, where each is met

| Item | Where |
|---|---|
| s_ans convention, shared answer set, echoes never count, hard window from day one | §3.4 |
| s_ans = 0 not unsatiable | §3.4 contact; C10 |
| contact without smiling | §3.4; switch (g) |
| still face does not raise long-run intake | §3.4; C10; rate identity |
| hurt only on negative evidence answering her bid; stake not surprise; his sadness not hurt | §3.4 |
| trusted presence lowers costs; mutual load sharing scaled by ω | §3.5 |
| exactly three snippets | §8.2 |
| no behaviour floors, no draft penalties | §1.3; §8.2 |
| no state-dependent generation settings; fixed prompt note | §8.3, §8.4 |
| exact zero literally, incl. carried state and memory; no adapter trains on a sated need | §3.7; G5 |
| per-person baseline re-estimated, not frozen | §3.4, §4.4 |
| absolute units; scale-corrected reads; pre-aged starts | Γ̄ and π/σ̂² per sample in units of each bank's own noise; §9 stage 2 |
| juvenile start | §7.4 |
| no hand-set attachment styles | §13 |
| shared MediaPipe reader | §4.1 |
| central properties checked before the main run | §9 stage P |

---

## 13. Switches: report 24 §7 (a)–(k), with what each setting does here

| Switch | Settings and effect in Kn3 |
|---|---|
| **(a)** answers as intake | **s_ans ∈ [0, 1]** on the shared answer set; echoes never count. **> 0:** the ceiling is the leak, and s_ans sets the speed of satiation and how many of his answers she draws per hour. **= 0:** the bond is still satiable by contact and unbidden warmth (C10). Answers matter only through the liveness gate. Answer *content* always feeds information, whatever s_ans is (stated, §3.6 route 4). Evaluations at 0, 0.5, 1 |
| **(b)** liveness | **b0:** live_j needs an act or answer in 60 s (default). **b1:** additionally, the jitter contingency test passes this session. **b2:** a known partner is live until the test fails |
| **(c)** one relationship changing who she is | the slow shared copies' half-life and night growth from his sessions. **c0:** per-partner copies only (growth from his sessions stays in his copy). **c1:** growth from any session enters shared banks (default). **c2:** juvenile rates throughout |
| **(d)** strangers | **d0:** strangers feed company and shared content banks only. **d1:** also population priors nightly. **d2:** as d1 at a floor weight |
| **(e)** hurt | **e0:** stake-sized negative safety intake. **e1:** also raises the him banks' decay (volatility), so after rejection he is less settled to her and she reads him more. "Rejection raises the bond ceiling" is **not expressible**: the ceiling is the leak |
| **(f)** anticipated lack while sated | **f0:** nothing (exact zero). **f1:** his copy's open questions enter the snippet query near his usual departure (need-free key) |
| **(g)** complementing relationships | **g0 (default):** contact (calm attending × liveness) and warmth both feed; no smile needed. **g1:** contact feeds company only, and him_j needs warmth (an ablation that violates the round-H finding; reported, not offered) |
| **(h)** temperament | leaks (incl. ℓ_info), D_m, ε, η, λ boxes, α_max (innate 1), insight gate (learned), ρ_s, ρ_a, ζ, β_D, κ_c. Fitted where identifiable, else swept; the operator picks the deployed set. A higher ℓ_info gives a more curious temperament; a lower ε gives faster familiarity |
| **(i)** budget | $430–600 per run; programme $1.8–3.0k |
| **(j)** fallback | (1) If G1 fails: epistemic coordinates drive acts, snippets and drafts but not readouts. (2) If G3 fails: α = 0, and insight is only a discharge spike. (3) If G6 fails: no night growth. (4) Then the operator's order |
| **(k)** deletion | Exact for bank statistics and episodes (re-derived from the log without the span). Night features grown on a deleted span are pruned and regrown from the remaining residue. Approximate for LoRA |
| setpoint.adapt | Off by default. Under chronic deficit, D_m widens ≤ δ per night and reverses when intake returns |
| residue.recall | **on (default):** open questions colour recall (need-free). **off:** snippets by key match only |
| joint.load | **on (default):** load sharing via A_sh. **off:** strain cost unshared |
| contagion.content | **on (default):** his uptake direction raises her novelty prior. **off** |

No switch sets an attachment style or a curiosity style.

---

## 14. Open parts, each with a go/no-go check and its decision rule (item 10)

**G1. Do computed epistemic quantities predict people's own faces and timing?** (central; before the main run)
- *Check:* population banks run over each seat's input. Does h_t predict the seat's own brow, gaze, stillness, lean and backchannel timing beyond the backbone (person-cluster CV)?
- *Go:* held-out NLL gain ≥ 0.5 % on those channels, CI excluding 0.
- *No-go:* switch (j)(1). Epistemic feelings then act and recall but have no face of their own (stated as lost).

**G2. Does Γ° separate learnable from unlearnable in Seamless?**
- *Check:* run the content and him banks on the true partner stream, and on a stream from another session aligned by turn timing (unlearnable from her keys).
- *Go:* median Γ̄_swapped / Γ̄_true ≤ 0.2 and L\*_swapped ≥ L\*_true.
- *No-go:* raise the debiasing to a held-out estimate (split-half W\*) and recheck; if it still fails, use novelty only for acts, and Γ° only for recall.

**G3. Do insight steps earn their place?**
- *Check:* prequential NLL with learned gating versus α = 0; and the inter-event distribution.
- *Go:* NLL gain ≥ 0.3 %, and insight rate 0.1–5 per minute with a heavier-than-exponential tail of discharge sizes.
- *No-go:* switch (j)(2).

**G4. Do banks specialise?**
- *Check:* a 1 % slice of stage 2.
- *Go:* ≥ 36 of 48 banks with distinct top-question directions (pairwise |cos| < 0.5), and content banks' v_r stable within topics and different across topics.
- *No-go:* bank maps initialised from topic segmentation (words) plus innate body-mode groups, and retrain.

**G5. Exact zero, literally.**
- *Check:* fp64, fixed input stream, 10⁴ frames plus one simulated night. For each m with d_m = 0, scale d_m's history by 0 and by 50. Compare outputs and stored quantities bitwise (§3.7).
- *Go:* identical.
- *No-go:* cut the differing path (every need path must pass through V′).

**G6. Does night growth turn L\* into Γ (sleeping on it)?**
- *Check:* same person, sessions in sequence. Compare growth on persistent-residue frames versus growth on random frames.
- *Go:* next-session L\* on the persistent directions falls ≥ 2 % relative more, with BWT ≥ −0.5 %.
- *No-go:* switch (j)(3); nights keep only consolidation and LoRA.

**G7. M1 latency.**
- *Check:* full stack, 30 minutes.
- *Go:* 99th-percentile frame ≤ 40 ms; state process ≤ 1.5 GB by day; night ≤ 60 min.
- *No-go:* d_k 48, 32 banks, Gap Read at 2 Hz.

**G8. Is the inverse epistemic reader more than a face-activity detector?**
- *Check:* does ẑ^his predict the partner's own computed field (for the partner's seat) beyond his face's motion energy and gaze-on-screen?
- *Go:* partial R² ≥ 0.05, person-cluster CI excluding 0.
- *No-go:* ẑ^his reduced to the channels that pass. Wondering together then rests on words (A_sh) only.

**G9. Is wondering together identifiable?**
- *Check:* signature (iv) of §11.3 against session-shuffled pairs.
- *Go:* rate ratio ≥ 1.3, p < .01.
- *No-go:* drop the shared-aha tag. Keep load sharing by ω and presence only.

**G10. P6 audit for the bond, live.**
- *Check:* the first 30 operator sessions. Regress her bids per hour on his answer rate, and her intake per hour against the leak.
- *Go:* slope ≤ 0 and intake ≤ leak.
- *No-go:* s_ans = 0 for that life, and inspect β_bid.

**G11. P6 audit for his interest, live (this lens's own risk).**
- *Check:* regress her turn length and question rate on ẑ^his interest channels, separately in month 1 and month 3.
- *Go:* the month-3 slope is not above month 1 (Δ CI includes 0 or is negative), and both are within the Seamless population slope's 95 % interval.
- *No-go:* freeze the backbone LoRA's top layer (the only place lived learning could amplify conditioning on ẑ^his), and remove ẑ^his from the backbone's tied input. The ablation in §11.3 says what is lost.

**G12. Is the information need satiable in life?**
- *Check:* the operator's sessions. Fraction of time with d_info = 0, and question rate versus his answer probability.
- *Go:* d_info reaches 0 in ≥ 30 % of sessions longer than 20 minutes, and the question-rate slope on answer probability is ≤ 0 (C11's direction).
- *No-go:* lower ℓ_info within its box. If it is still never sated, raise κ for content discharge (more intake per discharge), and report it.

### 14.1 Open, stated plainly

- **Linear banks.** The gap is exact only for the linear-in-features bank. Nonlinearity lives in the keys, the backbone and night growth. Whether 48 linear banks over learned keys carry enough of what people wonder about is G4's question.
- **The debiasing** uses a Gaussian noise model per value dimension. Heavy-tailed streams (laughter onsets) may need a robust σ̂².
- **The inverse epistemic reader is trained against computed fields, not people's actual knowing.** Its "his interest" is "what my knowing would be doing", by construction. That is the lens's claim, not a defect, but it is only as good as G1 and G8.
- **The insight gate** is learned from prediction gain only. Whether its events line up with what people experience as insight is (iii) and the live adaptation, untested.
- **Night features** use Seamless sessions of the same person as a proxy for days. Whether a night in Seamless terms means anything is uncertain.
- **Content from his answers** feeds information whatever s_ans is. This is the one place his responsiveness speeds a satiation without s_ans. It is bounded and depleting, and G12 audits it.
- **Self-bank babbling** could in principle be self-stimulating through learnable but meaningless own patterns. It depletes, but its juvenile volume is not derived.

### 14.2 What Kn3 cannot express

- **Curiosity that ignores satiation.** Obsessive wondering, a question she cannot put down while fully sated, appears only as residue-coloured recall, never as pull.
- **Wanting to be found interesting.** Pride in holding his attention, and the pleasure of being listened to beyond contact, are excluded by design (Principle 6 as this lens reads it).
- **Interest in a person as such,** apart from what can be predicted about him. She wonders about him only as his banks' gap.
- **Aesthetic interest without prediction.** Beauty or fascination that does not reduce to a knowable gap.
- **Wilful not-knowing:** avoiding a question because the answer may hurt. There is no value of ignorance, and information gain is never negative.
- **Insight that is wrong.** A Newton step to a W\* fitted on misleading evidence is felt as an aha. Correction only comes later, as a new residue. There is no sense of "too good to be true".

---

## 15. The scratch checks (session scratchpad kn3/; reductions, not evidence)

| Id | What | Result |
|---|---|---|
| C1 | R = −∇L (decayed ridge) | max |R + ∇L| = 1.6 × 10⁻⁷ (finite-difference) |
| C2 | Γ = ½tr(RPRᵀ) = L(W) − L(W\*) | 704.94259859 = 704.94259859 |
| C4 | dΓ/dη along a step at k = −(RPk)·(Rk) | −686.04664 vs −686.04664 |
| C5 | Newton step scales Γ by (1 − α)² | α = 0.3: 0.4900 vs 0.49; α = 1: 6.8 × 10⁻³² |
| C6 | incremental R equals B − WC̃ after 400 writes | max error 2.1 × 10⁻¹³ |
| C7 | first-order past-loss change = −⟨R, g⟩ | 320.59154 vs 320.59154 |
| C3 | debiased Γ°/n on a structured vs a white-noise stream (d_k 16, d_v 8, λ 0.999) | structured: 1.03 → 0.14 → 0.005 → 0 as W learns; noise: 0 at every read, 4 seeds |
| C8 | inverted U | over exposure: 35 → 429 (t = 160) → 312 (t = 300); over surprisal: gap 0 / 14 / 248 / 765 / 1,566 / 1,523 / 1,268 / 104 / 0 at surprisal 0.08 / 0.85 / 4.3 / 9.1 / 16 / 296 / 1,140 / 4,515 / 18,008 |
| C9 | night growth (quadratic target, linear keys) | day: L\*/n 2.41, gap 0; morning with grown keys: L\*/n 0.17, gap 2.23; after one insight step: gap 0 |
| C10 | bond deficit over 2 h (start 0.8, leak 1/h) | calm attentive live partner, no smile, s_ans = 0: 0.0; still face: 2.8; warm and responsive at s_ans = 1: 0.0 |
| C11 | her questions per hour vs his answer probability (toy hazard with zero pull at d = 0) | 40.7 / 19.7 / 10.7 at p = 0.2 / 0.5 / 0.9 |

C10 and C11 are toy lives that show the direction of the structure, nothing about people.
