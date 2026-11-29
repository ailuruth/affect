# Critique: concern attention, concrete failures (independent critic, 2026-11-29)

Design critiqued: research/mechanism/candidates/concern-attention.md (candidate 3, drafted 2026-11-29). I did not write it. The standard is Q19: concrete failures, not rigour. A proof gap is reported only where it hides a failure.

Binding context read:
- brief.md (Principles 1–10, Long-term goal);
- questions.md: Q15, Q18, Q20, Q22, Q26, Q29 with its 2026-11-28 note (D104), Q36, Report 2;
- conjecture-five-passes.md (the per-expression bound is a given, downstream layer);
- design-cayley-ledger.md §0–§2.14 (types; rules 6, 7, 10, 11′, 12′, 13′, 14; T1; the shadow run and ledger §2.13; L_d and its F23 caveat);
- the type rules T1 and E1 as written in r5 §2.2;
- 𝓜's inputs (r2 §2.7, r3 §6.2 layer 14, "as revision 3" in r6–r9) and critique-3-design-cayley-ledger-agent.md §2.2 (anything computed from 𝓜 is F);
- the care term C = 𝒟_p(max(N̂_F, N̂_L)) (r5 §2.8);
- lessons L1–L15;
- DECISIONS D118, D127, D129;
- notes/mac-m3-measured-dyad-facts.md;
- the engine as built: engine/omega/scorer.py (draft score −E[Σ𝒟(b) + 𝒟_p(N)]; "the world model is not built yet (M8)"), engine/memory/retrieval_index.py (the existing need-conditioned retrieval), engine/boundary/embed.py (the 64-d key is a mean-centred PCA of MiniLM).

Numbers marked **(calc)** come from a scratch numpy check of the design's own update rules on synthetic values (scratchpad `checks.py`, not in the repository). They are algebra, not evidence about people. Every formula is given inline so it can be reproduced.

## Summary

**Fatal to the design's main safety claim as written, not to the candidate.**
- **P5 ("his face enters nowhere; the shadow has the same concerns") is false at the mechanism's core input** (finding 1).
- The somatic value v is computed by the 𝓜 rollout. 𝓜 is the world model whose inputs include his face, voice and timing streams, so v is F by the type rule.
- The need query n_t includes the care term, which reads his face through N̂_F/C_F.
- f_t is built from both and then fed to the free display, L_d and the phrase targets. That breaks E1, rule 7 and rule 14 directly.
- So either the shadow computes different concerns (and the ledger sees them only to 300 s, while concerns live for tens of minutes and across sessions), or it is given the same concerns (and nothing sees them).
- The fix exists: compute v and the query from T-only sources. It costs the face-read part of care.

**Serious.**
- **2. The shadow-draft mitigation for L11** can be built only in part. It closes the smallest of at least four closed-loop routes through T. It also turns the build core's ≤ 1.6 bits per turn of face-influenced draft choice into a held state that drives the face.
- **3. Tempo.** Refresh per utterance is an increasing function of his speaking rate (calc: σ 0.30 → 0.71 from 5 to 30 utterances a minute). Per-minute normalisation is itself a counter (forbidden in T) and makes one remark after a 60-s pause count about 15 times as much as one in fast talk. The number of live slots also rises with rate (calc: 2.8 → 8). At root, P3 as stated is a rate effect, so it conflicts with T1. A max-latch form reduces the conflict to the level the build core already accepts.
- **4. Principle 6 / Report 2.** Scoring drafts "given the concerns" credits a draft for refreshing a concern. Concerns opened by his engaged talk, or by his face looking relieved (N̂_F in care), then pay drafts that steer back to those topics. That passes his engagement and his face around the rollout rule that was built to stop exactly this. The same scoring prefers changing the subject to asking him about his trouble.
- **5. The nightly refit.** Its target ("realised drive changes") contains drives that his face moves (L4). It also fits f_t to changes that f_t itself causes through the anticipation term (calc: ×2.7 inflation at a 60-s relaxation, ×20 at 20 s).
- **6. What is learned offline is not what runs.**
  - The offline v is a fixed linear map of a recorded listener's later face. The runtime v is 𝓜's predicted drive change. v_open, v̄, η and θ_new are fitted on the first and applied to the second.
  - W_n cannot be fitted offline at all, because recordings have no needs.
  - τ_σ of tens of minutes cannot be identified from 4-minute conversations.
  - 𝓜 is not built, so on day 1 the mechanism is inert.
- **7. Face and voice see only f_t ∈ ℝ^{d_b} (3–6 numbers), a sum.**
  - Aboutness reaches Claude, not the face.
  - Opposed concerns cancel.
  - Σσ is a whole-face expressiveness dial with time constants beyond the 300-s scan (L13).
- **8. Cross-session re-entry (L2).**
  - The retained store holds v values computed under his face.
  - At a few thousand entries, attention tuned on 60 entries spreads over about 360 of them (calc), so m_u becomes a store-wide mood carried from session to session.
  - If re-entered values are stored again, a hard moment grows with every return (calc: ×6.5 after 10 returns at weight 0.9; linear at 1).
- **9. Rumination.**
  - The agent's own turns alone hold a concern at σ* 0.87–0.98 (calc).
  - Showing Claude the top concern's words closes a loop through his replies. A lower gain for the agent's own words does not touch that loop.

**Fixable.**
- **10.** The F23 route: estimated at about 0.15–0.25 c_LP on the smile group, about 0 elsewhere. It should be measured.
- **11.** f_t reaches the echo gate g and g_o through the agent's own face (L3).
- **12.** Mechanics:
  - σ can exceed 1 and diverge (calc);
  - slots can collapse onto a common direction (calc; mostly prevented by embed.py's centring, but the leading principal components carry dialogue form);
  - slot thrashing depends on a threshold transferred between scales.
- **13.** Q29: no situation rule. A hand-set lower gain for the agent's own words is a grey item and should be learned or listed.
- **14.** The Claude side drops the build core's cross-session retrieval and re-declares its bit budget.
- **15.** Centrality: a wide fan-out of a words reader, not a core.
- **16.** Tests:
  - T1 and T2 are listener-face prediction, a surface criterion (Q15), and test the offline proxy, not the runtime mechanism;
  - they can pass through person style, articulation, conversation phase and F23;
  - T2 has about 1–3 returns per conversation and about 20–60 returns to hard moments on the test side;
  - T3 has no published data;
  - T4 passes by wiring, and its random-key prediction is wrong for the face.

## Findings

### 1. v and the need query read his face, so P5 is false, E1, rule 7 and rule 14 break, and the shadow cannot have "the same concerns" (serious; fatal to P5 as written)

**What the design says.**
- §2: v_i is "the build core's own predicted change in the agent's body drives over the next 60 s caused by that utterance (from the 𝓜 rollout already used for draft scoring; an own-body quantity, L5-compliant)".
- §2: n_t is "the agent's own need vector (drive deficits; build core §2.8)".
- §4 P5: "Every input to the concern machinery is T … or the agent's own body. His face enters nowhere, and the shadow run (his face neutral) has the same concerns."

**What the build core says.**
- 𝓜 is the LRU world model with "inputs 35 + 3 + 64 + 6 + 32" (r3 §6.2 layer 14; "as revision 3" through r9). Its partner head models "the partner's streams (face, voice, bursts, timing, lexical embedding)" (r2 §2.7).
- Critique 3 of the core (§2.2) already ruled: "𝓜 takes u and a as inputs, so anything computed from 𝓜 is F by Check T's own clause". That is why lexical surprise was moved to a words-only predictor.
- A rollout starts from 𝓜's current state, which has integrated his face. The rollout rule imputes his *future* face at F_ā, but not the state the rollout starts from.
- The draft score as built is −E[Σ𝒟(b) + 𝒟_p(N)] (engine/omega/scorer.py), and care is C = 𝒟_p(max(N̂_F, N̂_L)) with N̂_F = Π̃(his 20-s face trace) (r5 §2.8). "Body drives" in the sense the scorer uses them therefore include a face-read care term.
- "Own body" in 𝓜 is L4/L5-safe only for the own-body head (i), "trained only on E, I and own-driven A" (r3 §2.9 item 5). The design does not restrict v to that head. Its examples (worry about his father, hard moments) need care, hurt and contact, which are exactly the parts that read him.

**Scenario.**
- He sits with a sad face for 20 s, then says "yeah, I don't know".
- Factual run:
  - C_F is high, so n_t's care component is high, and the query W_n n_t attends to the earlier concern about his troubles;
  - 𝓜's state carries his sad face, so v_u is a large predicted care deficit;
  - so σ_trouble is refreshed and a_trouble moves toward more distress.
- Shadow run (his face neutral, same words): C_F is low, and 𝓜's state is calm, so v_u is small. Nothing is refreshed.
- f_t then drives the free display through L_d's slot (|L_d,k| ≤ 0.45) and the phrase targets. On BI that is up to 0.45 against a causal total of ≤ 0.10 (ledger §3.11), so 4.5 c_BI is available to a route that reads his face.
- This is the same failure E1 was written to close: r5 routes finding 2, where face-borne care into the free display gave BI 0.32–0.42, above c_BI.

**Consequences.**
- **Types.**
  - E1 says N̂_F, C_F and V_F never enter the free display or a phrase target; here they enter both, through n_t and v.
  - Rule 7 lists the T values that phrase targets may read; f_t is not among them, and it is not T.
  - Rule 14 requires L_d's inputs to be T-only, frozen and T1-compliant; f_t is none of the three (findings 3 and 5).
- **Shadow (rule 10).** There are two readings, and both fail.
  - (a) The shadow runs its own concern machinery on its own 𝓜 and C_F. Then the concerns differ and are partner-caused. The ledger sees them only at lags ≤ 300 s, but a concern opened by his sad face at minute 2 can hold the brow for 20 minutes after he looks neutral. That is a held, delayed copy beyond the scan (the same shape as the dyadic-map critique's finding 1). The cost is a second set of 𝓜 rollouts per utterance.
  - (b) The shadow is handed the factual concerns ("the same concerns"). Then Δ = 0 and neither the ledger nor the downstream per-expression bound of conjecture-five-passes sees the route at all. That layer bounds the partner-caused part measured against the shadow; a route made identical in both runs by declaration is outside it.
- **Mirror partner.** If 𝓜 has learned that his distressed face predicts the agent's own arousal or care load, a partner who mirrors the agent's concern face raises v. That raises σ and a, which raises the agent's concern face. Copy then becomes attracting through a T-labelled display (D78 condition 4). The loop gain cannot be sized before 𝓜 exists. The design has no bound on it.
- **Across sessions.** Every v_i in the retained store was computed under his face at the time (finding 8).

**Fix.**
- Compute v from T-only sources:
  - 𝓜's own-body head (E, I, own A);
  - care from the word reader only, 𝒟_p(N̂_L);
  - contact and play relief only from their T parts;
  - his future streams from the words-only partner model 𝓛_w, or 𝓜 run in the shadow's state (his face neutral).
- Drop C_F and N̂_F from n_t.
- Then P5's first sentence becomes true, the shadow computes equal concerns by construction, and E1 holds.
- **Cost:** the concerns can no longer carry "he looked shaken". That knowledge stays in C_F and reaches the agent only through the capped routes and the bids, as the build core intends.
- Amend rule 7 and rule 14 explicitly to admit a T-typed f_t.

### 2. The shadow-draft mitigation is only partly buildable and closes the smallest of four second-order routes (serious)

**Is it buildable?**
- The three forks are scored when their first sentence ends, and "the best of those wins, the others are interrupted" (r6 §6.5, kept in r7–r9).
- The shadow can score the same three first sentences with the shadow's state. That is cheap: 3 × 60 rollout steps, under 0.2 s.
- But when the shadow's winner differs from the factual one, the concern memory would hold words the agent never said, often only one sentence of them. The memory's w_i, which §5 sends verbatim to Claude ("Claude never sees the state; it sees only real words that were said"), would then show Claude a fabricated turn.
- Using the shadow's choice for the key and the factual text for w breaks the link between what a concern is "about" and what Claude reads.

**Does it close L11?** No. With the draft choice made in the shadow, his face still reaches the content memory by at least four other routes:

| # | Route | Why the shadow draft does not stop it |
|---|---|---|
| a | the draft *set*: Claude writes the three forks from a transcript of earlier factual agent turns, each chosen under his face | the shadow chooses among drafts conditioned on a face-shaped history |
| b | his own later words answer the factual agent's words | his utterances carry the trace, and they refresh at full gain |
| c | when the agent speaks: the turn-end predictor and hazard read both faces (R54); initiative's ΔĴ reads care 𝒟_p (C_F) | which own utterances exist, and when, sets how many refreshes happen (finding 3) |
| d | the draft choice itself, at the current turn | closed by the mitigation |

**How large.**
- The build core declares R18′ at ≤ log₂3 = 1.6 bits per turn, harmless because it is a one-shot choice of words.
- Here those choices are written into a state with a lifetime of minutes to sessions, which then drives T displays.
- Over a 30-turn session up to about 48 bits of face-influenced selection is integrated.
- The display it reaches is bounded only by L_d's per-channel bound, 0.45. On BI that is 4.5 c_BI, in the toward direction (his sad face → more serious drafts win → a distress concern → the agent's inner brow rises), at lags beyond the scan, invisible to the ledger because T is held equal.

**Fix.**
- Count the route instead of mitigating it. Give the part of f_t written by the agent's own words a per-channel cap inside c_k, with 0 on the zero-ceiling channels, and declare it in §3.11 as a closed-loop T route.
- Alternatively, let only his words open and refresh concerns, and accept route (b) as the build core already accepts it for L_d (content), measured as F23 (finding 10).
- Either way, P5's caveat is not "a second-order trace" to be mitigated. It is an uncounted route with a held lifetime.

### 3. Tempo: per-utterance refresh is a rate code, per-minute normalisation is a counter, and P3 conflicts with T1 at root (serious; fixable at a cost to P3's form)

**The rules.**
- Build-core T1 (r5 §2.2): within a session no T value may be an increasing function of the partner's event rate; counters, accumulators and event rates are forbidden in T.
- L6: an integrator of T values is itself a count.

**(calc) The design's own update.** σ ← σ + ηα(1 − σ)x between exponential decays (η 0.2, α 0.8, x = ‖v‖/v̄ = 1, τ_σ 300 s, Poisson utterances).

| Utterances per minute | 5 | 10 | 15 | 20 | 30 |
|---|---|---|---|---|---|
| mean σ, every utterance on topic | 0.81 | 0.89 | 0.92 | 0.94 | 0.96 |
| mean σ, 10 % of utterances on topic | 0.30 | — | 0.56 | — | 0.71 |
| per-minute normalised (budget 0.16 per min) | 0.44 | 0.44 | 0.44 | 0.45 | 0.44 |
| live slots (an opening on 5 % of utterances, N 8) | 2.8 | 7.7 | 8.0 | 8.0 | 8.0 |

**What normalisation fixes and what it breaks.**
- It removes the mean-rate dependence of σ.
- But it needs the number of refreshes in the last 60 s. That is a counter in a T field, which A15 and T1 forbid by name.
- It also creates a new tempo dependence: the size of one remark's refresh depends on the pauses before it.
  - (calc) For a 15-per-minute talker, a remark 2–10 s after the previous one gets a refresh gain of 0.011–0.012.
  - The same remark after a pause of 60 s or more gets 0.160, about 14 times as much.
  - A slow or hesitant talker's every remark counts as much as a minute of a fast talker's.
- It normalises refresh, not opening, so the live-slot count, and with it ‖f_t‖ = ‖Σσ_j a_j‖, still rises with rate (last row).
- The agent's own turns are also refresh events, and their timing comes from R54, which reads his face (finding 2c). So his face sets part of the refresh rate.

**The root conflict.**
- P3 is "lifetime is τ_σ times a function of how often the conversation returns to it". That is, by definition, an increasing function of the rate of on-topic events.
- Brans and Verduyn's prolongation by re-entry is a rate effect. T1 forbids exactly that in T.
- So no normalisation can give P3 as stated and T1 together.

**Fix.**
- Use T1 (a)'s own "maxima" form: σ_j(t) = max over touching utterances k of g_k e^{−(t − t_k)/τ_σ}, with g_k = clip(ηα_k x_k, 0, 1).
- Each return resets the clock; returns do not add.
- (calc, 10 % on topic) The mean σ is then 0.43 / 0.55 / 0.57 at 5 / 15 / 30 per minute: a 1.3× spread against the additive form's 2.4×, and never above one remark's own latch.
- That residual dependence (more returns mean less time since the last) is the same as for the build core's own latches (the hurt latch), so it is inside what T1 already admits.
- Cap the number of live slots that reach f_t by their σ rank, not by how many have opened.
- **Cost:** P3 becomes "a concern lasts τ_σ past its latest strong return", not "the more returns, the longer". That is a weaker, honest form of the Brans–Verduyn claim.

### 4. Principle 6 and Report 2: draft scoring "given the concerns" pays for his engagement and his relieved face, and penalises asking about his trouble (serious)

**Mechanism.**
- §5 scores a draft "by the change each would make to the agent's own body given the live concerns (v of the draft through 𝓜, added to f_t)".
- A draft also refreshes the concerns its content attends to: its key enters the same attention and raises σ_j by ηα(1 − σ)x.
- If the score includes that refresh (which "given the concerns" implies), the score rewards touching concerns whose pull a_j lowers deficits.

**Where relief concerns come from.**
- v_u for his utterances includes contact relief, which is relieved "while he is present and has spoken in the last 60 s" (ledger §2.1, contact relief).
- It also includes care relief when N̂ drops. N̂ = max(N̂_F, N̂_L), so it drops when his face looks relieved.
- So the topics on which he talked a lot, or on which his face brightened, open concerns with relief pulls.

**(calc).** A relief concern with a = −r (deficit along r −1) and σ = 0.4; a draft that revisits it (α 0.9, x 1).
- Off topic, the deficit along r is −0.40.
- Revisiting gives −0.51 at η 0.2 and −0.67 at η 0.5.
- The scorer prefers steering back to what kept him talking or smiling, by 0.11–0.27 deficit units.

**Why this is the withdrawn piece.**
- The build core's rollout rule (r3 §2.9 items 1 and 5) imputes his face at F_ā and computes "the partner part of K's and P's relief … from F_ā and from the imputed exchange structure". This is precisely so that a draft earns nothing for his predicted reaction.
- Here the *factual* relief that his engagement and his face produced is stored in a_j and paid out to any draft that returns to it.
- That is reward for his attention and time (Principle 6), and with N̂_F it is reward for his smiles: L12 ("care … evaluated on how his face responds to the agent is an approval route") with a delay.
- **A flattery loop.** The agent compliments him → he smiles and says "thanks!" → that utterance opens a relief concern keyed to compliment-like content → the next compliment attends to it → that draft wins.

**The other side.**
- The refresh uses the norm ‖v‖, not its sign, so any on-topic remark raises σ.
- (calc) For a distress concern (a = d, σ 0.5):

| Draft | f along distress (η 0.5, λ 0.3) | (η 0.5, λ 0.1) | (η 0.3, λ 0.1) |
|---|---|---|---|
| change the topic | +0.50 | +0.50 | +0.50 |
| ask "what happened?" | +0.51 | +0.60 | +0.58 |
| comfort | +0.02 | +0.19 | +0.13 |

- Asking about his trouble scores *worse* than changing the subject, and reassurance wins. That reverses the build core's "exploration first" (r3: a question about this moment scores above advice under the need path).
- If v is made L4-safe (finding 1: no face-read care), comfort no longer predicts own relief, and changing the subject wins outright.

**Fix.**
- Score drafts as the build core does, −E[Σ𝒟 + 𝒟_p] under the rollout rule, with f_t entering only as the body's starting offset.
- Exclude the draft's own refresh of the concerns from its score.
- Never let a_j that contain partner-driven relief (contact, care through N̂_F, the partner part of play) enter a score.
- With finding 1's fix, a_j contain no N̂_F. The contact relief must still be imputed, as rule 5 does.

### 5. The nightly refit trains on his face and on itself (serious; fixable)

**What the design says.** §3, living: "the attention and concern parameters may be refit at a small rate so that f_t predicts the agent's realised drive changes (own body only; L4)".

**Two problems.**
- **L4.** The realised drive changes of the whole body include the partner-driven loads A_F and V_F, contact relief, which reads his presence, and care through N̂_F. So the target has his face in it. Only the own-body head's variables (E, I, own A) are L4-safe, the rule the core adopted in r3 (K3 fix).
- **Self-fulfilment.**
  - The body "relaxes toward b + f_t", so part of the realised change *is* f_t's own effect.
  - Write the realised 60-s change as k_eff f + c s, where s is the concern signal, f = g s and k_eff = 1 − e^{−60/τ_a}.
  - Least squares then drives g to g* = c/(1 − k_eff). (calc) The inflation is ×1.1, ×1.6, ×2.7 and ×20 at anticipation relaxation times of 600, 120, 60 and 20 s.
  - The design says only "an innate small gain", so the size is unknown. Over many nights the concern strength and τ_σ grow until the anticipation gain or a clip stops them.

**Fix.**
- Target only E, I and own A.
- Fit against the change with the anticipation term removed: run the body forward without the f_t pull, or subtract k f.
- State τ_a and show that k_eff is small.

### 6. What is learned offline is a different quantity from what runs, and part of it cannot be learned at all (serious)

**Two different v.**
- Offline, v is "a fixed linear map" of a recorded listener's predicted face, head and latency response over 2–20 s.
- At runtime, v is 𝓜's predicted drive change over 60 s.
- These have different units, scales and meanings. v̄, v_open, η and θ_new are fitted on the first and applied to the second.
- If runtime ‖v‖ is often above v_open, every utterance opens a slot. With 8 slots and 15 utterances a minute, a slot then lives about 8/(15 p_open) minutes (about 1 min at p_open 0.5), so nothing survives to be returned to (P2 and P3 fail).
- If it is rarely above v_open, no concern opens.
- A running v̄ hides the scale mismatch, but makes trivial remarks in a calm session look large.

**The fixed proxy map is unspecified.**
- If it is hand-set (say, lip pull → relief), it is a hand-written mapping from facial movement to drives: Principle 2 in spirit, and a Q29 item.
- If it is Π̃₀ (the agent's innate inverse of its own newborn display), it is reading through its own body. It should be stated as such and listed as innate.

**What cannot be fitted.**
- **W_n cannot be fitted offline.** Recorded listeners have no n_t, so the need part of the query, which P4 rests on, is zero or random on day 1. It is learned only by living, from one person, at "a small rate".
- **τ_σ cannot be identified.** Seamless conversations last 3.5–4.6 min (ledger §3.17 item 14). Any τ_σ much longer than 4 min fits them equally well, so "τ_σ learned per slot type from data" is in effect hand-set for the tens of minutes that P3 and P6 claim.

**Day 1.** 𝓜 is not built (engine/omega/scorer.py: "the world model is not built yet (M8)"; `untrained` scores every draft 0). So on day 1 v ≡ 0 or noise: no concern opens, f_t = 0, and the mechanism is inert.

**What the offline machine is.**
- Trained end to end to predict the listener's later face from transcripts, the offline machine is a listener-face predictor. This is the data-driven-avatar pattern the brief rejects ("the face nods because people nod there").
- L_d already is one, within its 0.45 bound. The concern version adds history and persistence to it.

**Fix.**
- Fit offline only what is defined offline: the attention over content (W_k, W_c, β), with the proxy as an auxiliary target.
- Leave v_open, v̄ and η to be set from the agent's own v distribution once 𝓜 exists: a stated calibration statistic, as the core does for per-person calibration.
- Declare τ_σ innate (a general time constant) or bound it by the data's span.
- Say plainly that P4 is untested until the agent has lived.

### 7. Face and voice see only a d_b-vector sum: aboutness does not reach them, and Σσ is a whole-face expressiveness dial beyond the ledger (serious)

**The bottleneck.**
- f_t = Σ_j σ_j a_j ∈ ℝ^{d_b}.
- d_b is the number of body drives. 𝓜's own-body head has 3 outputs (r6 §6.2 layer 16), and the drive gradient in the retrieval query has 6 (engine/memory/retrieval_index.py). So the face, the voice targets and the body see at most 3–6 numbers, through one linear display map.
- Consequences:
  - "Worried about his exam" and "worried about his father" with equal pulls give the same face and the same voice. P1 holds only for Claude's retrieval.
  - Two strong concerns with opposed pulls (relief at his news, distress at its cost) sum to f ≈ 0, so ambivalence is a neutral face.
  - The brief's expressive-structure clause says that "an affective core that reduces to a few scalar gauges … and linear maps is a sketch". At the face, this one does.

**Q18.**
- Each σ_j scales its concern's pull on every channel at once, so per concern it is a whole-face gain.
- It is not a flat-to-copy dial only if a_j is not a copy of his face. That holds after finding 1's fix and fails before it: v reads his face, and f_t's gain then runs that face-borne part on every channel together.
- The display map can flip sign per channel and is bounded by |L_d,k| ≤ 0.45. But the strength is not set "separately per expression": all channels move with one d_b-vector.

**L13.**
- Σσ_j (and the count of live slots, finding 3) scales every f_t-driven display together, with time constants of τ_σ, "seconds to tens of minutes", and across sessions through re-entry. It is a whole-face expressiveness dial outside the 300-s scan.
- It is memory-integrated, which L13 says to keep off.
- It is driven by tempo (finding 3) and, as written, by his face (finding 1).

**Fix.**
- Name Σσ as a dial and bound ‖f_t‖ (for example, normalise by Σσ and cap the display contribution per channel within c_k for any F-reachable part).
- If aboutness is meant to reach the face, give each concern its own display pattern (a_j mapped through the display before the sum, with per-channel caps), not one shared map on the sum.
- That is the "behaviour a low-dimensional version cannot produce" the brief asks for. As written, ablating slots to N = 1 changes the face only through how pulls add.

### 8. Cross-session re-entry: old hard moments come back carrying his old face, the store becomes a mood, and re-stored values can grow (serious; fixable)

**L2.**
- The retained store keeps v_i from past sessions. Under the design as written, these were computed under factual 𝓜 and C_F (finding 1).
- The read m_u = Σγ_i v_i is added at gain 1 to the incoming v_u.
- So his face in last week's session reaches this week's concerns and through them the face, at lags of days. Lemma S\* covers only ω, and the ledger stops at 300 s.
- L2 says retrieval may use only partner-free (shadow) content, with per-channel gains below 1. Neither holds.

**Dilution (calc).** β is fitted on conversations of about 60 entries and then applied to "a few thousand across retained sessions". With logits of unit spread at gain 1.5 and one true match 2.5 spreads above the rest:

| Entries | 60 | 600 | 3,000 |
|---|---|---|---|
| weight on the true match | 0.29 | 0.045 | 0.010 |
| effective number of entries | 9 | 77 | 361 |

- At months' scale, m_u is the store's mean v, not a return.
- The large-‖v‖ entries (hard moments) dominate that mean. The build core also replays hard moments with κ_replay = 4, so the agent's hard days weigh more again.
- Hence a standing bias added to every utterance's v. It pushes more remarks over v_open, opens more distress concerns, and grows as the store grows.
- This is a slow mood set by store size, outside the ledger (L13), and it reaches the face.

**Re-storing (calc).** The design does not say whether an entry stores v_u or v_u + m_u.
- If it stores v_u + m_u, a hard moment returned to n times holds 1 + γ + … + γ^{n−1} times its own value: 1.43 at γ 0.3, 2.48 at 0.6, 6.5 after 10 returns at 0.9, and n at γ = 1 (linear growth).
- This is the self-feeding shape of the dyadic-map critique's finding 1.

**Fix.**
- Store only the T-typed v_u (finding 1), never m_u.
- Give m_u a gain below 1 and a temperature that scales with log N, so that a true match keeps its weight as the store grows.
- Store the shadow's somatic value if any F part remains.
- Let consolidation decide which entries survive, by usefulness (pass 16: what is replayed should be what is still useful, not what was hard).

### 9. Rumination: the agent's own words hold a concern, and Claude's context closes a loop that a lower own-word gain does not touch (serious)

**Own words alone (calc).** The agent speaks every 8 s on average (61 utterances in about 4 min, two speakers), and its turns touch the concern while he talks of other things. The fixed point σ* = g/(1 − e^{−8/τ}(1 − g)), with g = η_own α, gives:

| η_own, α | τ_σ 600 s | τ_σ 1,800 s |
|---|---|---|
| 0.20, 0.8 | 0.94 | 0.98 |
| 0.10, 0.8 | 0.87 | 0.95 |
| 0.05, 0.8 | 0.76 | 0.90 |
| 0.02, 0.4 | 0.38 | 0.65 |

- Even a gain ten times lower than his keeps the concern above 0.5 for as long as the agent keeps mentioning it.

**The loop through Claude.**
- §5 shows Claude "the verbatim words of the top-σ concerns' most attended entries".
- Claude writes about what it is shown. The agent's reply then attends to the top concern and refreshes it, so it stays top-σ and is shown again.
- Even if own words refresh at zero gain, Claude asks him about it, and *his* answer refreshes at full gain.
- Scenario: he mentioned his father's illness at minute 3 and moved on to holiday plans at minute 6. At minute 25 the agent's face still shows the concern, and Claude keeps returning to his father, because the concern holds itself up through the context it chooses.
- P3 then says that lifetime is set by how often "the conversation" returns to the cause, and the agent is now the party doing the returning. The episode length is self-set.

**Is the lower own-word gain allowed (Q29)?**
- It applies in every situation, so it is not a situation rule.
- But it is neither body, reflex, newborn pattern, ceiling nor a learning bias that makes rare events learnable. It is a dynamics constant, in the same grey zone as the core's β = 4 decision constant, and should at least be listed under "still assembly".
- It could be learned offline (s_i distinguishes the listener's own words). But 4-minute stranger conversations contain no rumination to learn from, so it is not identifiable either way.

**Fix.**
- Do not select Claude's context by σ. Keep the build core's need-conditioned retrieval (finding 14), with the concerns entering at most as one term of its query.
- Use the max-latch form (finding 3), so that self-refresh cannot accumulate.
- Give Claude's regulation path (source 1) a way to end the episode: a concern is closed when the agent's own words close it, with the closing judged by T-only content.
- Report the measured σ* under the agent's own turns alone as a falsifier.

### 10. F23: the route that tracks his face through his words, sized (fixable; measure)

**The mechanism.**
- The proxy target, the listener's face over 2–20 s, contains the listener's mimicry of the speaker's face.
- The speaker's words, and with history his conversation-level mood, predict the speaker's face.
- End-to-end training therefore learns E[listener face | transcript] ⊃ g_m E[his face | transcript].

**The size.** The slope of the agent's display on his face through words is about g_m × R²(his face | transcript history) × the display gain.
- At the minute scale D129 measures listener–speaker coupling only in the smile group, ρ 0.22–0.32, all positive.
- If the history raises the share of his smile variance that words predict to R² 0.2–0.3 (laughable content, earlier laughter context; laughter tokens are removed at runtime by the ASR normaliser, so they must be removed offline too), the slope is about 0.25 × 0.2–0.3, or 0.05–0.08 on LP.
- Against c_LP 0.35 that is about 0.15–0.25 c on the smile group, and about 0 on the other channels, which do not couple.
- The concern's persistence turns it into a *held* correlate of his conversation-level mood over minutes. This is the "face follows because faces follow there" pattern, now slow.

**Status.**
- It is not partner-caused in the ledger's sense: Δ = 0 with his words fixed. So the formal guarantee does not count it.
- It adds to the counted routes' 0.974 c_k sup-gain total as a correlation an observer would see.
- At runtime its size depends on which offline-fitted parts are reused (the attention and the display map), given finding 6.

**Fix.**
- Report it as the build core does for L_d (F23): the pooled correlation of the agent's display with his face on held-out Seamless, engine in the listener's seat.
- Residualise the offline target on the speaker's concurrent face before fitting, so the attention is not trained to find mimicry predictors.

### 11. Memory-derived f_t reaches the echo gate and g_o through the agent's own face (fixable)

**The path.**
- f_t drives the free display and the body.
- The echo gate g and the own-display gate g_o read V_own, Π̃₀'s V on the agent's own rendered face (ledger §2.1).
- So a memory-integrated state sets the smile echo's size and the agent's own smiles: L3, "nothing memory-derived may reach the echo gate g, g_o or any gain, including through the body or the drives".
- With finding 1 unfixed, his slow mood then modulates his own smile's echo, the pass-13 flaw.
- g ≤ 1 keeps this inside W and W′, but R1g's declared 0.31–0.53 c was measured on a gate without such an input.

**Fix.** Mask the f_t-driven part of the agent's face out of V_own, or keep f_t off the smile–laugh group. Re-measure R1g.

### 12. Mechanics: overshoot, collapse, thrashing, the 30-s exclusion (fixable)

**Overshoot and divergence (calc).**
- The refresh is σ′ = (1 − g)σ + g with g = ηα‖v‖/v̄, and ‖v‖/v̄ is unbounded (heavy-tailed v, plus m_u).
- From σ = 0: g = 0.5 gives 0.5, 0.75, 0.88, …; g = 1.5 oscillates above 1 (1.5, 0.75, 1.12, …); g = 2.5 diverges (2.5, −1.25, 4.4, −4.1, 8.6, …).
- Opening sets σ = ‖v_u‖/v̄, which can exceed the stated domain [0, 1].
- Fix: clip g to [0, 1], and clip the opening value.

**Collapse (calc).**
- With keys that share a common direction (weight 0.8 or more against a topic part of 0.6), the running-mean slot wins every attention, so 1 slot opens and takes 100 % of refreshes across 6 topics. With centred keys, 7 slots open and the largest takes 19 % (6 equal topics give 17 %).
- engine/boundary/embed.py's projection is mean-centred PCA, so the plain case is mostly avoided.
- But PCA keeps the directions of largest variance. In conversation those are likely dialogue form (backchannel against statement, length), so "returns" and slot membership may follow form rather than topic: "yeah, totally" at minute 4 returns to "yeah" at minute 0. The same matters for T2 (finding 16).
- Fix: rank the projection by predictability (L9), or exclude short utterances from opening and refresh.

**Thrashing.** The slot lifetime is about N/(rate × p_open). It is set by a threshold transferred between two scales (finding 6), so it can be anywhere from seconds to never.

**The 30-s exclusion.**
- It is a hand-set constant, general and not situation-specific, so it belongs on the "still assembly" list.
- Inside the window the content memory is not read but the slots are, so a remark returning to something said 20 s ago refreshes without re-entry. That is harmless, but it makes T1's history gain partly a recent-context gain (finding 16).

### 13. Q29 audit (no situation rule found; grey items to list)

| Item | Verdict |
|---|---|
| W_k, W_c, β, θ_new, v_open, η, λ, display map | learned (source 2): allowed; but v_open, η and v̄ are fitted on a different quantity (finding 6) |
| W_n | learned only by living; allowed, and untested |
| N = 8 slots | an architectural capacity, general: allowed if listed under "still assembly" |
| τ_σ "per slot type" | allowed if the types are speaker (his, own); a violation if they are content classes (a trouble concern, a laughter concern), which would be situation-named; the design does not say which; and not identifiable beyond 4 min (finding 6) |
| the fixed linear proxy map | if hand-set, a mapping from face to drives (Principle 2, Q29); if Π̃₀, innate body: state which |
| a lower refresh gain for own words | not situation-specific; a dynamics constant, not a learning bias: grey, should be learned or listed (finding 9) |
| 30-s exclusion, 60-s horizon, 2-Hz decay clock, v̄ normaliser | general constants: list them |
| per-minute normalisation | not a situation rule, but a T-field counter (finding 3) |

### 14. The Claude side: cross-session memory is lost, and the bit budget changes (fixable)

**Cross-session memory is lost.**
- §5 replaces "content-keyed snippets" with the top-σ concerns' entries.
- The build core's retrieval is already need-conditioned and cross-session: query [∇𝒟, N̂, concept posterior] over identity × topic × time with an ALiBi recency slope (engine/memory/retrieval_index.py, engine/omega/retrieval.py).
- Concerns open only from current utterances, so their entries are mostly in-session lines Claude already has in its transcript. Showing them again is emphasis, and "Claude asks about last week's interview" is lost.
- Part of P4's "need-conditioned attention over content" already exists there.

**The bit budget.**
- R18 is declared at about 6 bits. Choosing 3 spans from a few thousand entries per utterance is up to about 3 log₂3000 ≈ 35 bits, and as written part of it is F-selected (finding 1). Re-declare it.

**Fix.** Keep the existing retrieval, and add the concern keys as one more input to its query.

### 15. At the centre or a peripheral words reader?

**What is central.**
- One state (f_t) feeds the body's anticipation, the appraisal display's T driver, L_d, the phrase targets, Claude's context and the draft score. "The same state driving face, voice and Claude" is met by wiring.
- Valence and arousal are readouts.

**What is not.**
- **Emotion as emergent structure.** What reaches the face is a 3–6-d sum through one linear map (finding 7). The slots are a memory of predicted body changes, not a learned latent whose structure is emotion.
- **Reading through its own body.** v is the agent's own predicted change, as intended, but only after finding 1's fix. Nothing changes in how his face or voice is perceived.
- **Learning by living.** The day-1 parameters are fitted on a proxy that does not run (finding 6). Living refits at "a small rate" against a target that, as written, contains his face (finding 5). W_n, the need side, is learned only by living, from one person.
- **Untouched.** The fast loop, mimicry, the cone and the perception of him.

**Verdict.** A history-aware words reader with a wide fan-out. It replaces the last-utterance T driver and the snippet choice. It is a better T driver for the build core, not a new core.

### 16. Tests: what T1–T4 can show on Seamless, and sharper controls

**Counts (calc).** 61 utterances spread uniformly over a conversation of D minutes. The returns asked for are at least 3 min apart.

| D | pairs ≥ 3 min apart | utterances with any earlier partner ≥ 3 min back | with a close one (1 % of pairs close) | (3 %) |
|---|---|---|---|---|
| 3.5 min | 37 | 7.7 | 0.35 | 1.0 |
| 4.0 min | 114 | 14.3 | 1.1 | 3.0 |
| 4.6 min | 221 | 20.3 | 2.1 | 5.5 |

- That is about 1–3 return utterances per conversation.
- At 4–5 trouble utterances per 100 (D127), a return whose earlier member is a hard moment occurs about 0.05–0.13 times per conversation.
- On the test side (874 files, about 437 conversations if there are two files per conversation) that is about 400–1,300 returns of any kind, many of them form matches (finding 12), and about 20–60 returns to hard moments.
- T2's concentration test is feasible pooled. Its affective subset is underpowered. Count it before fitting, as §6.7 of the core requires for rare events.

**T1 and T2 are surface tests of the wrong machine.**
- Information about the listener's later face and latency is listener-face prediction, the criterion Q15 rejects. This is the same as the dyadic-map critique's finding 10: with the listener's face as the body proxy, a pass can certify a learned mimicry map.
- They also test the offline proxy model, not the runtime machinery with 𝓜's v (finding 6; the character-reading critique's finding 9 in the same form).

**T1 can pass without aboutness.** Ways the history can carry information about the target with no return in it:
- **Person style.** History reveals the listener's verbosity and latencies, and the 2–20-s window is mostly the listener's own next turn, whose face is dominated by articulation (jaw drop r 0.27). History predicts how much the listener will talk. The shuffled-across-conversations control destroys this; time reversal keeps it. A pass over "shuffled" could be identity.
- **Conversation phase.** The history's length encodes how far into the conversation it is. The warm-up trend is then predictable.
- **Latency from rhythm.** Turn latency is readable from the transcript's own timing.
- **F23.** History predicts his smiliness and therefore the listener's mimicry (finding 10).
- **Recent context, not return.** Slots include the last 30 s.

**Sharper controls.**
- **The same person's history from another conversation:** it keeps identity and style and removes content return.
- **A timing-only history:** utterance lengths, gaps and speaker sequence, no content.
- **A bag-of-history reader:** mean embedding, no attention, no slots.
- **A recent-window reader:** the last 30 s only.
- **History length matched** in every control.
- **The targets:**
  - residualise on the speaker's concurrent face (F23);
  - report the smile group and the non-smile channels separately (D129);
  - exclude frames in which the listener speaks, or regress out articulation predicted from the listener's own words;
  - impose a strict causal cut at the utterance end for latency.
- **For T2:**
  - exclude utterances under about 4 content words, greetings and closings;
  - fix the similarity threshold before fitting;
  - use as the control utterances with an equally close partner *under 3 min* back, so that return is separated from mere similarity.

**T3.** It runs only on the living agent, with one person and no published data. By the brief's rule it is to be stated as untested.

**T4.** It passes by wiring, and one of its predictions is wrong.
- f_t fans out to the face, the phrase targets and the snippet choice by construction, so "they move together and dose-dependently" is the linear wiring, not evidence of a learned state.
- At insertion f = σa does not depend on the key, so a random key with the same a moves the face and voice *exactly as much*. Only the snippets (and later refreshes) differ. The prediction "a random key should move them less" is false for the face.
- Sharper versions:
  - re-present a real past utterance (not a slot), and measure Claude's *words* (does the reply take up the concern's topic?), the face and the voice;
  - lesion the slots to N = 1, and f_t to a scalar, to show the behaviour a low-dimensional version cannot produce (brief);
  - swap the concern memory with another conversation's (L7).

## Argument checks

**P1 (aboutness): holds narrowly; wrong for face and voice.**
- f_t depends on the slots, so two sessions with different live concerns differ: true, for the slot set and for Claude's retrieval.
- But f_t ∈ ℝ^{d_b} (3–6-d) is a sum. Equal pulls about different topics give the same face, voice and body, and opposed pulls cancel (finding 7).
- The contrast with the core is overstated. The core's T state also carries history (the D_τ traces at 20 s, 2 min and 10 min; the hurt latch, 10 min), and its retrieval is already need-conditioned over topic (finding 14). The core lacks aboutness in the *affect*, not in the context.

**P2 (return): holds mechanically; gap.**
- The refresh and m_u do give inheritance, as long as the slot is still live and not evicted (finding 12) and m_u is not diluted.
- At a few thousand retained entries the true match keeps about 1 % of the weight (finding 8).
- In the data a return of 3 min or more happens 1–3 times per conversation, so the refresh parameters are barely identified (finding 16).

**P3 (episode length from content): wrong as stated.**
- The lifetime is a function of the number of touching utterances per unit time: his speaking rate (finding 3) and the agent's own turns (σ* 0.87–0.98 from its own words alone, finding 9). It is not "how often the conversation returns to its cause" in the Brans–Verduyn sense.
- As stated it is a rate code that T1 forbids.
- "No hand-set duration" fails too, because τ_σ beyond 4 min cannot be identified from the data (finding 6).

**P4 (need-conditioned selection): gap.**
- W_n cannot be fitted offline, so on day 1 the query is content-only.
- As written, n_t includes care read from his face (finding 1).
- The mechanism is the brief's need-conditioned attention in form. Its existence as a property depends on living, and it is untestable on published data.

**P5 (no new route from his face): wrong.**
- v is F (𝓜) and n_t is F (C_F) (finding 1).
- The own-word route is uncounted and held, and the mitigation closes one of four paths (finding 2).
- Tempo reaches the strength (finding 3).
- The cross-session store carries his past face (finding 8).
- "The shadow has the same concerns" is false or vacuous.

**P6 (time scales from structure): gap.**
- Reflexes are unchanged: holds.
- "Concerns: seconds to tens of minutes, by refresh": the tens of minutes are a τ_σ the data cannot set, and the refresh scale is tempo-driven.
- "Re-entry across sessions": as written it is an uncounted cross-session route, and dilution turns it into a store-wide mood (finding 8).
- "Temperament: nightly refits of W_n" from one person at a small rate, against a target with his face in it and a self-fulfilling term (finding 5).
