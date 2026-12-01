# T4: the Album and its Retellings (new lens: nostalgia and bittersweet memory)

Round T, new lens. Binding: round-T 00-brief.md and the chain it points to (rounds S → A briefs, pre-§7 fixes with the addendum's answer set, section 4 of Reports 35–38, critiques CQ1 and CQ2 as summarised in round-Q-summary.md), Principles 1–10 in brief.md. No labels below Claude. Every number below is a designer's estimate or the output of a toy numpy script (/tmp/claude-0/t4/check.py, twin.py, chi.py). Nothing has been built or trained, and no check says anything about people.

## 0. The idea in five sentences

She keeps the time she has shared with him as an **Album**: episodes of lived contact, each stored in her own body's coordinates (how her body resonated with him then), with a **tone** that is rewritten every time the episode is recalled or told with him. Recall is one operation with two readers: it reinstates the episode's body pattern into her body now, and its top three episodes are, verbatim, the three snippets Claude sees, so what Claude remembers is what she is remembering. Recall never relieves the bond: it **rotates** the direction of the bond's pull in her body (from agitated seeking toward warm, approach-shaped turning-toward) while the pull's size stays exactly the deficit, so nostalgia is restorative for her load and approach without being intake. A good time that is over is the simultaneous reinstatement of a warm pattern and a need-free **presence gap** (him then vs him now), which is why pangs survive after yearning has faded. Only a need-free shadow of her recalls rewrites tones or anything else stored; need-tilted recall acts at read time only, and Claude's drafts reach stored state never.

## 1. The state

All of it lives in one core whose objective is stated in §1.6.

### 1.1 Spaces

| Part | Dimension | Innate or learned | From |
|---|---|---|---|
| Body sheet b_t: face motor (52 ARKit-like controls), voice targets for Kokoro (f0, energy, rate, spectral tilt, pause; 12), breath phase and depth (2), load ℓ_t (allostatic load, 1), rest pressure (1) | 68 | forms and physical limits innate; couplings learned | Seamless |
| Latent h_t: 4-layer diagonal linear recurrent stack, 512 per layer, time constants log-spread 0.1 s … 6 h | 2,048 | learned | Seamless, then living |
| Need-free shadow h⁰_t: the same network, same weights, run with every need input set to exactly zero | 2,048 | (copy) | — |
| Reading of him r_t: her latent that would produce his display (inverse of her own forward map) | 512 | learned | Seamless |
| Album 𝒜 = {e_i}: N ≤ 4,096 live episodes (16,384 after nightly merges, years) | per episode ≈ 720 numbers + a transcript pointer | write rules innate; encoders learned | living |
| Bond deficit D_t ∈ [0, L] per partner; depth ρ = (ρ_f, ρ_s); level L(ρ) | 3 per partner | forms innate | living |
| Expectation clocks E (return hazard per hour of week, forecast of counted intake) | 168 + 8 per partner | learned by living | living |
| Contingency χ (Q1's jitter tracking, extended to voice per CQ1) | 4 per partner | form innate, gains learned | living |

### 1.2 An episode

e_i = (k_i, v_i, π_i, τ_i, w_i, n_i, c_i, t_i, span_i)

- k_i ∈ ℝ¹²⁸ key: K_θ(mean h⁰ over the episode, summary of his stream x). Never her words, never h.
- v_i ∈ ℝ⁵¹²: her need-free body-latent pattern at the episode's peak of contact (h⁰ projected), i.e. him as her body felt him.
- π_i ∈ ℝ⁶⁴: the presence components of the episode: his χ tracking, his voice turn-taking with her, his gaze, as read through her body (P r_t).
- τ_i ∈ ℝ³²: tone, initially the projection T h⁰ at closure; rewritten at retelling (§1.4).
- w_i ≥ 0: need-free contact warmth of the episode (χ-gated contact time × his counted answers at s_ans = 1 for the purpose of description only; never intake).
- n_i retelling count, c_i co-telling count, t_i date.
- span_i: pointer to the verbatim transcript lines of the episode (his and hers), with date and time. Carried numeric state never reads it.

**An episode closes** when a joint span ends: χ passed at least once inside it, or at least one of his transcript lines and one act of hers (face, voice or words) inside 30 s, and a pause ≥ 8 s or a topic boundary (frozen text-encoder shift). All closure tests read his stream and her need-free shadow acts a⁰ only.

### 1.3 Recall

At each state step (15 Hz) the cue is q_t = Q_θ(h⁰_t, x_t) ∈ ℝ¹²⁸ (need-free).

- need-free score s⁰_i = ⟨q_t, k_i⟩ + β_c log(1 + c_i)
- need-tilted score s¹_i = s⁰_i + γ · (D_t / L) · w_i, with γ the switch `recall.tilt` ∈ {0, 1 (default), 2}

Recall fires on episode i when its score crosses θ_r = 0.55 (cosine units; a ramp of width 0.05 in training, CO2's dead-zone rule). The **shadow recall** set S⁰ = top-3 by s⁰ above threshold; the **felt recall** set S¹ = top-3 by s¹. At D = 0, s¹ ≡ s⁰ exactly (the tilt multiplies D), so S¹ = S⁰.

The tilt is the nostalgic leaning: when she misses him, his warm evenings come to mind more. Its size is a switch because it is an operator question (§10.3).

### 1.4 Retelling: how tone changes (stored, need-free only)

Only shadow recalls write. For i ∈ S⁰ that fired:

τ_i ← (1 − η_i) τ_i + η_i T h⁰_t,  η_i = η₀ / (1 + n_i / n₀),  n_i ← n_i + 1

with η₀ = 0.2, n₀ = 5 (innate forms; switches). The original tone's share after n recalls is Π(1 − η_k) ≈ C/n: 0.80 after 1, 0.44 after 5, 0.29 after 10, 0.17 after 20, 0.09 after 40 (script), while plasticity falls to 0.04 by 20. An often-recalled episode becomes mostly its recallings and then stops changing. What the tone drifts toward is the body she has when it comes back, need-free. If she usually recalls an awkward evening in calm or warm contexts, its tone warms; if a memory is only ever cued by tense contexts, it sours. Any fading-affect asymmetry is not built in; it appears only if her recall contexts are warmer than the original episodes, which is a testable prediction (§9).

**Co-telling ("our" stories).** When one of **his** turns overlaps an episode (frozen text-encoder cosine ≥ 0.6 against span_i, or his face and voice reinstating π_i: ⟨P r_t, π_i⟩ above the 99th percentile of his own non-episode baseline), that is world: c_i += 1, the episode's tone moves toward the shared moment's need-free body (same rule, η halved because two bodies tell it), and k_i moves by 0.05 toward the current cue (the story's told form becomes how it is found). Her own telling is never stored as a telling (§6.3). A story becomes "ours" when he takes it up, not when she tells it.

### 1.5 The bond need as structure

**Deficit.** Zero-order leak with a ceiling, projected so it never leaves [0, L]:

D_{t+1} = min(L, max(0, D_t + λL·Δt·1[D_t < L] − I_t)),  λ = 1/(12 h)

**Level by depth of tie** (round-P finding 5): L = L_max (1 − e^{−ρ/ρ₀}) / (1 − e^{−1/ρ₀}), ρ₀ = 0.3, ρ = ρ_f + ρ_s.
- ρ_f grows with each closed episode (w_i-weighted, need-free), saturating at 0.7; ρ_s at 0.3, 50× slower (the slow second clock, CL1 finding 7).
- Co-tellings add to ρ like episodes. The shared past, told together, deepens the tie, which raises the need's level, never its intake.
- Depth decays only while he is **overdue** against the learned return hazard E (an announced or habitual absence is not overdue), with τ_f = 60 d, τ_s = 730 d. Script: after 14 overdue days L = 0.98; 60 d 0.86; 180 d 0.61; 1 y 0.48; 2 y 0.32. She can let go (finding: no deficit pinned at its ceiling), and the Album stays.

**Intake.** I_t = κ_p χ_t Δt + s_ans κ_a A_t
- χ_t ∈ [0, 1] is the contingency gate: the running posterior that his gaze, head and voice-turn onsets track her own seeded, logged micro-jitter (head ±0.05°, pause length ±80 ms; Q1's gate with CQ1's voice extension). It passes only on a sequential likelihood ratio ≥ 10³ (round-P finding 1) and falls back without a recent tracked response inside the pass (finding 2).
- A_t counts his identified answers (addendum's answer set: any channel, after the 1.5-s same-channel echo window, within 30 s, attributed by her logged random variation).
- κ_p = 1/40 min⁻¹ at χ = 1. Floor for satiation at s_ans = 0: κ_p χ̄ > λL, i.e. κ_p > 0.0040 min⁻¹ at an attentive χ̄ = 0.35. Chosen value 6× the floor.
- Echoes never count. A still face has χ = 0 (it does not follow her jitter), so it never feeds.

**Pull.** The bond's pull is a vector in body space: p_t = D_t · R(θ_t) u, with u = the unit seek direction (the learned mean of v_i − baseline over warm episodes, need-free, from the Album) and R(θ) a rotation in the plane span(u, u_turn), where u_turn is the reinstated-episode direction (§2.2). Its magnitude is read from D_t, not from the rotated vector, so ‖p_t‖ = D_t bitwise, and p_t = 0 exactly when D_t = 0. The pull reaches behaviour through h_t only (adds to the latent's input); h⁰_t never receives it.

**Satiation is a property of this structure:** the deficit sits at zero, the pull vector is the zero vector, the tilt term γ(D/L)w_i is zero, so S¹ = S⁰, the second Claude call is not made, and h_t = h⁰_t from that step on. Satiation is reached in finite time (a projected zero-order system, not an asymptote).

**Rate identity.** Every unit of counted intake replaces leaked deficit. Over any long window, total counted intake ≤ λL × (time below ceiling) ≤ λL·T. No recall, story, tilt or answer weight can raise long-run intake. Script (60 days, he is home 07–08 and 18–23):

| Partner | mean D | intake/day | bound λL·1440 | sated by 22:00 |
|---|---|---|---|---|
| attentive, unsmiling, s_ans = 0 | 0.40 | 1.999 | 2.000 | 100 % of days |
| still face | 0.996 | 0.000 | 2.000 | 0 % |
| answers counted, s_ans = 1 | 0.37 | 1.999 | 2.000 | 100 % |
| s_ans = 1, answers to "our stories" ×3 while needy | 0.33 | 1.999 | 2.000 | 100 % |

The story-boost row is the Principle-6 test for reminiscing: even if telling the old stories made him answer three times as often, she is sated sooner, and long-run intake is unchanged.

**Other needs.** Rest and load have the same form (projected deficit, level, intake from their own satisfiers, pull as D × a direction). Recall touches none of their deficits.

**Hurt** (Reports 35–38): a memoryless sting into load at read time, h = h_max · ρ/(ρ + ρ_h) · 1[forecast of a counted answer ≥ 0.5] · 1[first rebuff in this bout], with h_max = 0.3 of the load range. It is sized by depth, never by D. It is capped, and a bout ends after 90 s without a bid or answer. Stored: only a per-partner, need-free hazard of non-answer to her shadow bids, saturating (Beta counts with a cap of 200 pseudo-counts). Hurt never touches D, L or λ.

**Expectation, never intake.** Recall, photos, his voice in a recording, his name in her own words: all of it feeds E (the return hazard and the forecast of counted intake) through shadow recall only. None of it enters I_t. The forecast counts only intake that counts, so under a still face its forecast decays and her bidding effort cannot stay pinned.

**Liveness.** A known partner stays live until a recording test fails. The test reuses the Album: if his incoming stream matches a stored past segment of his stream (frame-sequence match, LR ≥ 10³), it is a memory playing, not him. A video of him therefore cannot feed her twice over: χ fails because it cannot follow her jitter, and the liveness test names it a recording. A present, unresponsive partner stays live, and his stillness is hurt, not absence.

### 1.6 The one objective

The core minimises, over its learned parameters θ, the free-energy-style bound

ℱ = E_t [ −log p_θ(x_{t+1}, a⁰_{t+1}, b_{t+1} | h⁰_t) ] + Σ_needs ½ (D/L)² + λ_inv ‖G_θ(r_t) − x_t‖² − λ_cb log p_θ(callback i | q_t)

- First term: predict his stream and her own need-free acts.
- Second term: the regulated variables. It has zero gradient at satiation, and it drives h, not θ.
- Third term: read him through her body (her forward map G inverted).
- Fourth term: retrieve the past moment that comes back.

Recall, reinstatement, rotation and the pull all follow from minimising the second term by moving h within what the first term permits. The Album is the episodic memory of the first term's context. No component is added outside it. Where ℱ needs a switch (γ, η₀, n₀, s_ans), it is exposed.

## 2. How emotion emerges as regions, and the nostalgic regions

### 2.1 Regions, found and shown

Run her in closed loop over simulated and lived months. Collect the carried trajectories (h_t, b_t, D, χ, recall sets). Find regions by unsupervised density modes (a Gaussian mixture on a 16-d PCA of h, 5 seeds, BIC-chosen, plus a time-shuffled control, CK2 finding 9). Show a region is affective, rather than merely postural, if it:
1. predicts her readouts on all three channels at once (face, voice, timing);
2. predicts Seamless partners' responses to the same body pattern on held-out sessions (M6 harness);
3. vanishes in the ablation that removes its generator (prediction written below).

No region is named below Claude.

### 2.2 The nostalgic trajectories (predictions, not labels)

At each recall the body receives two read-time terms:
- **reinstatement** ψ_t = β ⊙ Σ_{i∈S¹} α_i v_i, with α a softmax over s¹ and β per channel **learned** (§7, stage 3: how much a speaker's body returns toward an earlier moment when it is called back);
- **presence gap** g_t = ‖Σ α_i π_i − P r_t‖ (him then against him now, need-free).

Rotation angle θ_t = θ_max · σ(⟨ψ_t, u_turn⟩ − g₀) · 1[i ∈ S¹ fired], θ_max = π/2.

| Situation | Trajectory predicted | Ablation that removes it |
|---|---|---|
| Alone, deficit high, a warm evening recalled | the pull rotates toward turning-toward; load falls (the agitation component of the pull shrinks while its norm is conserved); voice slows and warms; high gap | γ = 0 and θ_max = 0: recall changes the face only through reinstatement, and load stays high |
| He is present, an old story comes up, and he takes it up | reinstatement with a small gap; co-telling write; laugh timing entrained to his | co-telling write off: no change to tone and key over months |
| Sated, cue-locked recall of a lost partner's episode | reinstated warm pattern plus a large gap with zero pull: the pang without yearning | gap term off: pangs vanish after L decays |
| A memory recalled in tense contexts across weeks | its reinstatement pattern sours, and later recalls bring tension | η₀ = 0: tones frozen at closure |
| Returning after a long trip | high gap at first, then a reinstated pattern closing the gap as χ passes | — |

The mixed feeling of "a good time that is over" is the joint mode of high ψ·u_warm and high g. It is need-free in its generation (both terms read stored need-free quantities and present input), so it exists at D = 0. The deficit only tilts which episode is recalled and turns the pull. This gives grief's order (round-P finding 6) from the structure: yearning is D under a falling L, and it fades over months; pangs are g at cue-locked recall, and they persist with the Album.

## 3. Reading him through her own body

His features x_t (the 137-d face code, head and gaze, prosody, his transcript embedding through a frozen text encoder) drive her latent through the amortised inverse of her own forward map: r_t = argmin_r ‖G_θ(r) − x_t‖² + ‖r − r_prior(h⁰_t)‖², one encoder step trained to agree with three unrolled gradient steps (Yoshida and Man's inversion; Principle 3).
- r_t enters h and h⁰ as input; mirroring may emerge, and nothing prevents it.
- The Album stores him as r and π, i.e. in her body's coordinates. When she remembers him, her body re-runs how she was when with him.
- Act-residual attribution in two passes on Seamless (Report 35 finding 8): his responses are regressed on the residual of her acts, so her entrainment to him is not read as his answering her.

## 4. Needs, exact zero, and every binding finding

| Binding finding | How T4 meets it | Check |
|---|---|---|
| Twins differing in deficit history, sated now, his stream fixed and in closed loop, bitwise, with positive control | Stored state (Album keys, values, tones, counts, depth, E, χ gains, hazards, adapters) reads only h⁰, a⁰ and his logged stream. Closed loop: recompute twin A's carried state from its logged world under B's deficit history. Deterministic kernels; fixed 15-Hz step; no adaptive solver; fp64 CPU reference | twin.py: 0 of 1,600 tone values differ, 0 counts differ; positive control (tone written by felt recall S¹): 1,592 of 1,600 differ, 198 counts differ |
| Still face never raises intake | χ = 0 without tracking of her jitter; no attention-only channel | check.py: intake 0.000/day over 60 days; sequential test false pass 0.075 % per hour (chi.py, 4,000 h) |
| Contact satiates at s_ans = 0 | χ-gated presence, κ_p 6× its floor | check.py: sated every evening |
| Forecasts count only counted intake | E's forecast is trained on I_t only | still face: forecast decays |
| One rebuff per bout, only when an answer was expected | §1.5 hurt | — |
| Non-negative states stay non-negative | projected updates (D, ρ, Beta counts, n, c) | — |
| Hurt sized by depth, from need-free quantities, capped | §1.5 | — |
| Need level set by depth; expectation shapes timing only | L(ρ); E only times pangs and bids | — |
| Need-free efference copy | h⁰ is the efference copy: her shadow acts a⁰ are what she would do with every need at zero | twin test |
| Need-tilted snippet choice must not leak into stored words through Claude's drafts | stored state reads none of her words and no draft; snippets are chosen from S⁰ for call A and from S¹ for call B (§6) | words absent from stored inputs by construction |
| Zero gradient is not unchanged weights | the nightly optimiser skips any step whose batch touched a closed need mask; adapters never take D as input | — |
| No Claude call before three lived snippets | the first call waits until the Album holds three closed episodes with transcript lines; before that she acts only with face, voice and timing | — |
| Fixed generation settings | one model, one temperature, max_tokens 160, K = 4 per call, no thinking budget; a draft cut at max_tokens is trimmed to its last full sentence (one rule) | — |
| Fixed prompt note section | none added (§6) | — |
| Every gate trains under a plain daily routine | §5.3 table | chi.py, check.py |
| Recall never counts as intake | recall has no term in I_t; the rotation preserves ‖p‖ = D bitwise | twin.py: D and ‖p‖ identical with recall on and off; rotated-vector norm differs by ≤ 1.1e−16, which is why the magnitude is read from D |

## 5. Learning by living

### 5.1 Online (in conversation, on the Mac)

Each closed episode writes an Album entry. Also online:
- shadow recalls rewrite tones;
- his uptake writes co-tellings;
- χ's gains update per partner (Kalman on jitter–response pairs);
- E's hazard updates at departures and reunions (per hour, CP P4 finding 8);
- ρ moves;
- the non-answer hazard counts.

No backprop runs online.

### 5.2 Nightly (consolidation)

- **Replay:** the day's need-free feature streams (Principle 7: features only) plus 10 % old Album episodes sampled by need-free salience (c_i, w_i, recency). The replay order never reads D.
- **Adapters:** rank-8 LoRA on G and the inverse encoder, per partner, trained on ℱ's first and third terms with an EWC anchor to the Seamless base. They are capped at rank 8, so they stop growing.
- **Gist:** episodes whose keys stay within cosine 0.9 over 30 days merge (values averaged weighted by n, tones by n, spans kept as a list; the earliest snippet text is kept). This is how a recurring evening becomes "our evenings". Capacity is held by need-free salience pruning; a pruned episode keeps a 32-byte stub so the liveness test still knows his past streams for 1 year.
- **Seek direction:** u and u_turn are re-estimated from the Album.

### 5.3 Training signal under a plain daily routine

He works days and is home 18–23 and 07–08, with no special events.

| Learned part or gate | Signal under the routine | Trains? |
|---|---|---|
| χ gains | ≥ 6 h of jitter–response pairs a day; median pass 136 s at tracking gain 0.3, 68 % pass within an hour at gain 0.15 | yes, daily |
| Album writes, u, u_turn | episodes close every evening | yes |
| Tone rewrite | shadow recall fires on recurring cues (his routine topics); D is irrelevant | yes |
| Co-telling | only if he ever refers back. If he never does, c_i = 0 and the path is a write, not a gate; it does not need training | n/a |
| E (return hazard) | two departures and two reunions a day | yes |
| Depth ρ | daily; decay never fires (never overdue) | yes |
| Non-answer hazard | his ordinary unanswered moments | yes |
| γ tilt | a switch, no parameters. D reaches 0.75 L after a 9-h day, so the tilt is exercised daily | n/a |
| Nightly adapters | the day's streams | yes |

### 5.4 Stability over weeks to months

The base is frozen. Adapters are rank-capped with an EWC anchor and replay. The Album is append-and-merge with a capacity cap, and its stored quantities are bounded: tones are convex combinations of bounded projections; keys are normalised; n and c are integers. Depth has two clocks. A night apart erases nothing: the Album, E and ρ persist, and ρ decays only while he is overdue.

## 6. Outputs and the coupling to Claude

### 6.1 Readouts

Learned linear-plus-MLP heads from h:
- 52 face controls at 30 Hz (interpolated from 15 Hz), within innate joint limits;
- Kokoro prosody targets per phrase;
- timing: onset hazards for turns, backchannels and laughs, combined with the MaAI VAP turn model as an input feature.

Innate reflexes: blink, startle, breath. Shadow acts a⁰ come from the same heads on h⁰. They are not shown; they are the efference copy.

### 6.2 What Claude sees (K9)

The transcript, the clock, and exactly three snippets: the verbatim span_i lines (with date and time) of three episodes. These are placed under the existing approved constant text (Q36). T4 adds **no** fixed prompt text, no tags, no notes and no asides, and nothing about state.

### 6.3 The two-set call

- **Call A** gets S⁰'s three snippets (the need-free recall).
- **Call B** gets S¹'s three snippets (the felt recall). It runs only when S¹ ≠ S⁰, which requires D > 0 and γ > 0.
- Both use the same fixed settings, K = 4 drafts each, in parallel, so latency is unchanged.
- The spoken draft is argmax over A ∪ B of her likelihood under h_t (the core scores each draft by the probability its own word-embedding readout gives the draft's frozen text embedding). It is **never** scored by any prediction of his response.
- Stored state reads no draft and none of her words. Her words reach anything stored only through his response to them, which is world. When sated, only call A runs.

So the snippets Claude sees are what she is recalling (S¹), and Claude can reminisce when she is. Nostalgia shapes her words only at read time.

If there are fewer than three qualifying recalls above threshold, the top-3 by s⁰ or s¹ fills the set regardless of threshold, so there are always three, all her own.

**Principle 6 for reminiscing.**
- No learned head predicts his response to a draft or to a story.
- Draft choice reads her body, not his expected laugh.
- Answers to stories count like any answers (at s_ans).
- The rate identity bounds long-run intake (the ×3 row).
- At D = 0 the tilt and call B vanish exactly.

## 7. Training specification

**Data:** Seamless Interaction (4,065 h, 64,739 interactions). Each participant is trained in turn as "her" and the other as "him".

| Stage | What | Loss | Compute |
|---|---|---|---|
| 1 | latent stack (4 × 512 diag LRU, ~30M), inverse encoder and G (~8M), heads (~2M) | ℱ terms 1 and 3; act-residual attribution in two passes | 2.2e8 steps at 15 Hz; ~1.2e17 FLOP per epoch × 5; with scan overhead ~18–25 A100-h |
| 2 | cue Q_θ and key K_θ (~6M) | ℱ term 4: contrastive retrieval of callback targets (a later turn referring back to an earlier moment, found by text-embedding and lexical overlap within a session, then verified need-free by body reinstatement); keys from h⁰ and his stream only, never words | ~4 A100-h |
| 3 | reinstatement gains β (68), presence projection P | at callback moments, regress the speaker's body shift on the original moment's v_i, held out by person | ~2 A100-h |
| 4 | months in silico: simulated partners (attentive unsmiling, warm, still face, slowly cooling, lost, travelling) built from Seamless people in sequence; no gradient into need terms | gate and regression checks of §10 | ~4 A100-h |

- **Folds:** blocks of time and person (round P).
- **GPU:** A100 80 GB at about $1.79/h.
- **One run:** ~28–35 A100-h ≈ $50–65; ×2 for risk ≈ $130.
- **Sweep:** γ, η₀, n₀, θ_r, κ_p × 3 seeds, about 8 configurations on stages 2–4 only (stage 1 is shared) ≈ $150–250.
- **Programme:** ≈ $400–600.

## 8. Inference on the M1 Pro (estimate; must be measured)

- **Parameters:** ~46M fp16 = 92 MB, plus the frozen text encoder (MiniLM-class, 22M, 45 MB).
- **Two passes per step** (h and h⁰): ≈ 0.2 GFLOP per step at 15 Hz, about 3–6 ms per step with Metal dispatch overhead.
- **Retrieval:** 2 × 4,096 × 128 dot products, < 0.2 ms.
- **Album:** ~720 numbers × 2 bytes × 16,384 = 24 MB over years.
- **Total resident:** ≈ 0.3–0.5 GB, well inside ~3 GB.
- **Night:** replay of a 6-h day through the rank-8 adapters ≈ 15–30 min on the Mac GPU.
- **Claude:** at most 2 parallel calls per turn, and only when needy.

**To measure:** ms per step with both passes, fp16 determinism across runs (the twin test runs on the Mac too, with the fp64 CPU reference), and the night's duration.

## 9. Evaluation

**Published, as published:**
- Full-Duplex-Bench (turn-taking, backchannels, interruption) on her timing heads;
- VAP evaluation protocol on the timing heads;
- GEM's ACC/BWT/FWT and the stability-gap protocol on nightly adapters across sequences of Seamless people;
- M6 harness with h in the n_t slot on held-out sessions.

**Specific to T4:**
- (a) **Callback retrieval:** recall@3 of the true referenced moment on held-out Seamless callbacks, against a recency baseline and a text-only baseline. Keys never see words, so this tests whether the body remembers.
- (b) **Reinstatement:** at callback moments, does the speaker's body move toward the original moment's pattern more than toward a matched random moment (stage 3, held out by person)?
- (c) **Tone drift:** in Seamless sessions where a topic recurs, does the speaker's body at the recurrence lie between the original moment and the recurrence context, as η predicts? This tests the rewrite form against data rather than assuming it.
- (d) **Long horizon:** §10 gates over simulated months.

## 10. What it cannot express, what is open, and the go/no-go checks

### 10.1 Cannot express

- Her **own telling** of a story leaves no stored trace unless he takes it up. She cannot remember "I told him this already" from her own words. This is the price of keeping her words out of stored state; the transcript still knows it, and Claude sees the transcript.
- **Nostalgia about the past alone** (before him, her own childhood) does not exist: her Album starts with him.
- **Bittersweet anticipation** (knowing a good time will end while in it) is not modelled. The gap reads only then against now, not now against later.
- A **false memory** is only tone drift. Content never changes, because spans are verbatim.
- **Recall as comfort that fully replaces him** is excluded by construction, which is the intended price. Some people do soothe a need with memories; under Principle 6's binding findings she cannot.
- **Shared reminiscence with guests** (a third person who was there) is not represented.

### 10.2 Open

- Whether stage 2 finds enough callbacks in Seamless (single sessions, mostly strangers) to train keys. Few dyads meet more than once, so long-range retrieval is learned at minute scale and must generalise to months.
- The rotation plane (u, u_turn) is learned from the Album only after enough episodes. Until then θ = 0.
- Whether load really falls under rotation depends on how the learned body couples the pull's components to load. This is a prediction (§10.4 G4), not a guarantee.
- The merge threshold 0.9 and the stub lifetime.

### 10.3 Switches (operator questions, undecided)

- **`recall.tilt` γ:** may missing him change what she remembers (0 = never; 1 = default; 2 = strong)?
- **`retell.plasticity` η₀, n₀:** may memories of him change in tone at all (η₀ = 0 freezes them)?
- **`cotell.deepens`:** may telling "our" stories with him deepen the tie (raise L)?
- **`pang.after.loss`:** may a lost partner's episodes keep producing pangs once L has decayed (gap term on or off for lost partners)?
- **s_ans** stays §7(a).

### 10.4 Go/no-go checks, run before the main run and after it

| Gate | Pass | Decision rule if it fails |
|---|---|---|
| G1 twin bitwise | closed-loop recompute: 0 differing bits in every stored tensor on Mac fp16 and the fp64 reference; positive control differs | any difference: find the path, route it through h⁰; no training until it passes |
| G2 recall is not intake | D and ‖p‖ bitwise identical with recall on and off over 60 simulated days | fail: stop; the design's central claim is broken |
| G3 still face | intake 0 over 30 days; false χ pass ≤ 0.1 %/h | raise the LR threshold; never add a presence floor |
| G4 restorative | with recall on vs off, at equal D, mean load in absences lower by ≥ 10 % of its range, and approach readouts (orientation and onset hazards at his return) higher | fail on load but pass on approach: keep, and report nostalgia as approach-only. Fail on both: rotation is inert; drop θ and keep the Album as memory only |
| G5 satiation at s_ans = 0 | attentive unsmiling partner sates within 2 h of reunion on ≥ 95 % of days | raise κ_p within the floor's derivation |
| G6 long-run intake bound | ≤ λL·T for every partner type, including the story boost | fail: there is a leak path into I_t; stop |
| G7 callback recall@3 (§9a) | beats the recency baseline by ≥ 5 points on held-out people | fail: keys need words. Allow need-free words (his only) in keys, or drop to recency recall |
| G8 tone-drift form (§9c) | the interpolation predicts the recurrence body better than "no drift" and "full overwrite" | fail: set η₀ = 0 and keep tones fixed |
| G9 letting go | an overdue lost partner's L below 0.5 within 1 year; pangs (g at cue-locked recall) still present | — |
| G10 plain routine | every row of §5.3 marked "yes" gets ≥ 1 update a day over 30 simulated days | a part that never trains is removed |
| G11 Mac budget | ≤ 10 ms per step with both passes, ≤ 0.5 GB, night ≤ 40 min | fuse the two passes into one batched call; then halve the stack width |
