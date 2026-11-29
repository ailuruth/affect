# Candidate 3: concern attention (feelings that are about something said, held as concerns the conversation keeps returning to)

Status: **drafted** (2026-11-29). Not yet critiqued.

## 0. The measured bottleneck this answers

The build core (research/foundations/design-cayley-ledger.md, revision 9.1; r7 §2.1 table) reads his words as follows:
- Each utterance is turned into a 64-d embedding.
- Small frozen ridge readers map that embedding to a handful of numbers: the population reader's need and (V, A, T), and Λ's listener response (192 weights).
- Only his **last utterance** is read this way. L_d reads the same inputs plus time since the last turn events.

Everything the agent can feel about what he said is therefore a function of a few numbers about his latest sentence. This is the fixed-vector bottleneck of sequence-to-sequence models (Bahdanau 2014, research/bahdanau-2014-attention.md), in affective form. It has three consequences:
1. **No aboutness.** "Worried about his exam" and "worried about his father" are the same state.
2. **No return.** A remark that links back to something said ten minutes earlier is read as if it stood alone.
3. **No episode length from content.** How long a feeling lasts cannot depend on whether the conversation keeps coming back to its cause. Yet that is the main determinant of episode length people show (Brans & Verduyn 2014: rumination and event importance lengthen episodes; notes/brans-verduyn-2014-emotion-duration.md).

The data agree that words carry the link between two people. In 5,565 recorded conversations, minute-scale face coupling between partners exists only in the smile group (notes/mac-m3-measured-dyad-facts.md). Most of what passes between two people in these recordings is in what is said and when.

## 1. Plain-language intuition

The agent keeps a small set of **concerns**. Each concern is something said (by him or by the agent) that mattered to the agent's own body, together with how it bears on the agent's needs now.
- When he speaks, the agent's own needs and the new words look back over everything said so far. Each concern the new words touch is **refreshed**; concerns nothing touches **fade**.
- A strong new concern is **opened** when something said moves the agent's predicted body state a lot.
- The agent's felt state is the sum of its live concerns, each pulling the body its own way.
- Its face and voice show the concerns that are live. What Claude is shown is the verbatim words of those concerns. Claude's drafts are scored by how each would change the agent's own body given its concerns.

Feelings are then **about** something. They last as long as the conversation keeps returning to their cause, and the same sentence means different things depending on what else is live.

## 2. The object

**Clocks.** Concern updates at each utterance end (his or the agent's) and at 2 Hz in silence (decay only).

**Content memory** (per session, plus the build core's retained store across sessions):
- 𝒞 = {(k_i, v_i, w_i, s_i, t_i)}, one entry per utterance;
- k_i ∈ ℝ^64: the frozen utterance embedding (the build core's MiniLM projection, engine/boundary/embed.py), keyed to content;
- v_i ∈ ℝ^{d_b}: the **somatic value** of the utterance, i.e. the build core's own predicted change in the agent's body drives over the next 60 s caused by that utterance (from the 𝓜 rollout already used for draft scoring; an own-body quantity, L5-compliant);
- w_i: a pointer to the verbatim text;
- s_i ∈ {his, own}: the speaker;
- t_i: the time.

**Concerns.** At most N = 8 live concern slots c_j = (q_j, a_j, σ_j, ρ_j):
- q_j ∈ ℝ^64: the content key, a running mean of the keys that refreshed it;
- a_j ∈ ℝ^{d_b}: its somatic pull, the agent's own predicted body change it carries;
- σ_j ∈ [0, 1]: its strength;
- ρ_j: the time it was last refreshed.

**Need-keyed attention at each new utterance u** (key k_u, somatic value v_u):
- The query combines what is said and what the agent needs: q = W_k k_u + W_n n_t, where n_t is the agent's own need vector (drive deficits; build core §2.8).
- Attention over live concerns: α_j = softmax_j(β ⟨q, W_c q_j⟩ / √64), plus a "new" option with fixed logit θ_new.
- Attention over the content memory: γ_i = softmax_i(β ⟨q, W_c k_i⟩ / √64), restricted to entries older than 30 s.

**Concern update.**
- Refresh: σ_j ← σ_j + η α_j (1 − σ_j) ‖v_u‖ / v̄; q_j ← normalise((1 − λ α_j) q_j + λ α_j k_u); a_j ← (1 − λ α_j) a_j + λ α_j v_u.
- Open: if α_new is the largest and ‖v_u‖ > v_open, replace the weakest slot with (k_u, v_u, σ = ‖v_u‖/v̄, ρ = t).
- Decay: σ_j ← σ_j exp(−Δt/τ_σ) for every slot, τ_σ learned per slot type from data (below).
- Re-entry from history: the memory read m_u = Σ_i γ_i v_i (the somatic value of earlier things the new words bring back) is added to the incoming v_u before the update. So a remark that recalls an earlier hard moment carries that moment's weight.

**Felt state.** f_t = Σ_j σ_j a_j ∈ ℝ^{d_b}, the agent's predicted body change from its live concerns.
- It enters the body dynamics as the build core's anticipation term (body variables relax toward b + f_t with an innate small gain).
- It enters the appraisal display as the T driver it already has, replacing the last-utterance (V, A, T) input.

Valence and arousal are read out of f_t against the drive directions (Principle 2). Nothing is named.

**Learned parameters:** W_k, W_n, W_c, β, θ_new, v_open, η, λ, τ_σ (per slot type) and the display map from f_t to the free-display channels, about 15 k parameters in all.

## 3. Learning

**Offline, on Seamless (D70/D95/D118 data; person-disjoint; no labels).** From the listener's side:
- The somatic value v_i is not available in recordings, since there is no body.
- The offline proxy target is **the listener's own later movement**: the listener's face and head channels over the next 2–20 s (L_d's target) and the listener's turn latency.
- A fixed linear map turns each predicted response into the proxy v.
- The concern machinery is trained end to end to predict these targets from the transcript alone, with the speaker's face never an input.

**Living (learning by living).**
- v_i is the agent's own predicted body change, computed by its own 𝓜.
- Nightly, the attention and concern parameters may be refit at a small rate so that f_t predicts the agent's realised drive changes (own body only; L4).
- Nothing reads his face, smiles or attention as a target or weight.

## 4. Properties, each with an argument

**P1 (aboutness: two different concerns are two different states).** Two sessions with the same body and the same last utterance but different live concerns give different f_t and different retrieval for Claude.
- *Argument:* f_t = Σ σ_j a_j depends on the slots, not on the last utterance.
- The build core's T state is a function of the last utterance's few readouts and slow traces of them; it cannot separate what the feeling is about.

**P2 (return).** A remark whose content attends to a concern opened ten minutes earlier refreshes that concern and inherits its somatic pull. The same remark with no such concern does not.
- *Argument:* the refresh term, plus the re-entry read m_u.
- The build core's readers see only the last utterance.

**P3 (episode length from content).** A concern decays with τ_σ unless refreshed.
- Its lifetime is therefore τ_σ times a function of how often the conversation returns to it.
- This is the prolongation-by-re-entry pattern of Brans & Verduyn, and it needs no hand-set duration.

**P4 (content-dependent selection at attention richness; brief, expressive structure).**
- The agent's needs are part of the query, so a hungry, tired or lonely agent attends to different earlier content when the same sentence arrives.
- This is the brief's need-conditioned attention, over content.

**P5 (no new route from his face).** Every input to the concern machinery is T (his words, the agent's words, turn times) or the agent's own body. His face enters nowhere, and the shadow run (his face neutral) has the same concerns.
- *Caveat (L11):* the agent's own words are drafted under a state that his face influences through the existing capped routes. Concerns opened by the agent's own words therefore carry a second-order trace of his face, which the shadow does not see. Mitigation: the concern machinery may read the agent's own words **from the shadow's draft choice** only. This needs the shadow to run the draft scorer, at extra cost; see §7.
- *Tempo (T1, L6):* the update uses utterance content and fixed decay, not counts or rates. A fast talker refreshes concerns more often, so concern strength rises with his speaking rate. That is a tempo route, the same kind T1 forbids. Mitigation: refresh is scaled by the content's attention weight, not by the number of utterances, and the per-minute total refresh is normalised. Whether this is enough is a question for the critics.

**P6 (time scales from structure).**
- Reflexes: unchanged.
- Concerns: seconds to tens of minutes, by refresh.
- Re-entry across sessions: the retained memory.
- Temperament: nightly refits of W_n (which needs bring which content back).

## 5. How it drives face, voice and Claude, and how it fits

- **Face and voice:** f_t replaces the last-utterance (V, A, T) input to the appraisal display and L_d. It passes through every existing per-expression cap and the ledger. Voice phrase targets read f_t where they now read the appraisal (rule 7).
- **Claude:**
  - Context: the verbatim words w of the top-σ concerns' most attended entries, at most 3 spans, replacing content-keyed snippets.
  - Drafts: scored by the change each would make to the agent's own body given the live concerns (v of the draft through 𝓜, added to f_t). This is own body only (L5).
  - Claude never sees the state; it sees only real words that were said.
- **Reading him:** through his words only, as the build core already reads them, now with history. His face stays on Π̃'s capped routes.
- **Switches:** `concern.enabled`, `concern.slots N`, `concern.history ∈ {last, attention}`, `concern.need_query ∈ {on, off}`, `concern.reentry ∈ {on, off}`.
- **Budget:** one attention over ≤ 8 slots and over the session's utterances (≈ 60 per conversation, a few thousand across retained sessions) per utterance. Under 1 ms, about 15 k parameters.

## 6. Novelty, stated honestly

**Closest prior work.**
- Attention itself (Bahdanau 2014).
- Dialogue models with attention over history, for emotion *recognition* with labels: DialogueRNN, conversational memory networks.
- Slot-based memory with gated writes: NTM; slot attention for objects (research/locatello-2020-slot-attention.md).
- Episodic memory in agents.
- In this project: candidate 1's memory (dropped) and the build core's 3 retrieved snippets.

**What this design claims, and what it does not.**
- *Not claimed:* a new computation. The mechanism is need-queried attention plus slot memory with refresh and decay.
- *Claimed:* a capability that no affective agent or listener-reaction model shows. Those models condition on seconds of input and summarise words into valence and arousal labels (known-failures.md rows 5–7). The agent's affect becomes **about** content, **returns** with it, and **lasts** as long as the conversation keeps it alive, learned without labels from recorded listeners' own later behaviour.
- *The general mechanism* (attention over history) shows long-range content dependence elsewhere, so under the critics' reading so far this is a recombination. Whether the operator's test asks for a capability no method for *this problem* has, or one no mechanism *anywhere* has, is the open question in report 3.

## 7. Weak points (author's, before critique)

1. **Recordings have no body.** The offline somatic value is a proxy, the listener's later movement, which is partly mimicry of the speaker. So L_d's F23 concern carries over: the concern machinery can learn to predict the part of a listener's face that the speaker's words predict, including the part that copies the speaker's face. It is content, not his face, but it should be measured.
2. **The tempo route (P5).** Possibly a T1 violation.
3. **Second-order face route through the agent's own words (P5, L11).**
4. **Rumination.** A concern refreshed by the agent's own words can sustain itself. Concerns opened or refreshed by the agent's own words may need a lower refresh gain, which would be a general learning bias rather than a situation rule. This is to be checked against Q29.
5. **Short conversations.** About 61 utterances and 2–3 hard moments per recorded conversation give few returns to learn refresh from.
6. **Claude influence is still composition and selection.**

## 8. Tests (sketch; sealed in the hand-off after critique)

Held-out Seamless people, engine in the listener's seat, judged on internal state:
- **T1, does history carry anything?** Information carried about the listener's later movement and turn latency, compared across four readers: concern attention; the same model with `history = last`; a content-shuffled history (same utterances, shuffled across conversations); and a time-reversed history.
  - Prediction: concern attention beats every control, pooled over people.
  - Failure: no gain over `last`.
- **T2, return.** Pick utterances whose embedding is close to an utterance at least 3 min earlier in the same conversation.
  - Prediction: the gain of T1 is concentrated there.
  - Failure: no concentration, meaning it is generic context, not return.
- **T3, lesion.** `need_query = off` (only content in the query) on the living agent, not offline.
- **T4, steering.** Insert an artificial concern (a past utterance key with a set somatic pull). Face channels, phrase targets and the retrieved snippets should move together and dose-dependently. A random key should move them less.

---

## Critiques and answer (recorded 2026-11-29T20:41:40Z)

Two independent critics who did not write the design:
- **Novelty, under readings A and B:** [critique-concern-attention-novelty.md](critique-concern-attention-novelty.md).
- **Concrete failures and argument checks:** [critique-concern-attention-failures.md](critique-concern-attention-failures.md). Its numbers come from a scratch numpy check of the design's own update rules: algebra, not evidence.

**Findings accepted.**
1. **Novelty.**
   - *Reading A:* a recombination. Keyed slots refreshed by content with forgetting are EntNet (§2.2). Lifetime extended by recall is MemoryBank (§2.3) and Generative Agents' last-access recency. Concurrent cause-bound emotions with per-type decay are FAtiMA (§3.4).
   - *Reading B:* not new as stated. Methods for this problem already show each leg: FAtiMA and EMA for aboutness, ECHO (2026) for long dialogue history driving a dyadic face, the build core for need-keyed retrieval. The combination is unmet, but B's second condition fails: the bottleneck was asserted, not measured.
2. **§0 overstated the bottleneck.** The build core already has:
   - 𝓜 with about 2 min of utterance history;
   - need-conditioned retrieval (∇𝒟, N̂, a 7-day recency slope), which the design mislabelled "content-keyed";
   - Claude reading the full transcript;
   - a 10-min word-driven hurt latch.

   No number shows that history beyond the last utterance predicts listener behaviour.
3. **P5 is false at the core input.**
   - The somatic value v comes from 𝓜, whose inputs include his face, voice and timing.
   - The need query includes care, which reads his face (C = 𝒟_p(max(N̂_F, N̂_L))).
   - So f_t carries his face into the free display, L_d and the phrase targets (E1, rules 7 and 14), with concern lifetimes beyond the ledger's 300-s scan.
   - The shadow-draft mitigation closes one of four routes and shows Claude words never said.
4. **Tempo.**
   - σ rises from 0.30 to 0.71 as his rate goes from 5 to 30 utterances a minute, and the live slots from 2.8 to 8.
   - The per-minute normalisation is itself a counter (T1).
   - P3 is a rate effect by definition.
5. **Principle 6.** Scoring drafts "given the concerns" credits drafts that steer back to topics his engagement opened (0.11–0.27 deficit units): a flattery loop. Refresh by |v| makes "what happened?" score worse than changing the subject.
6. **Learning.**
   - The nightly target contains drives his face moves (L4), and it fits f_t to changes f_t causes (×2.7 to ×20 inflation).
   - The offline proxy and the runtime v differ, so nothing transfers.
   - W_n is unfittable offline, and τ_σ beyond 4 min is unidentifiable on 4-min conversations.
   - 𝓜 is not built yet.
7. **Aboutness does not reach the face.** Face and voice see only f_t, a few numbers in drive space, where opposed concerns cancel. Σσ is a whole-face expressiveness dial beyond the ledger (L13).
8. **Cross-session re-entry.** Stored v were computed under his face (L2). At thousands of entries the read becomes a store-wide mood. Re-storing re-entered values grows a hard moment ×6.5 in 10 returns.
9. **Rumination.** The agent's own turns alone hold a concern at σ* 0.87–0.98. Showing Claude the top concern's words closes a loop through his replies.
10. **Tests.**
    - T1 and T2 are listener-face prediction (Q15), and they test the offline proxy, not what runs.
    - Returns at least 3 min apart occur about 1–3 times per conversation; returns to hard moments about 20–60 on the whole test side.
    - Sharper controls are proposed in the failures critique.

**Answer: dropped.** No novelty under A or B. Its safety claim (P5) is false. The capability it claimed for the face does not survive the reduction to drive space.

**Lessons carried forward (L16–L20).**
- **L16.** The build core's 𝓜 and its care need read his face. Any design that plugs a "words-only" mechanism into them inherits his face; "T-only" must be checked at every input, including derived quantities such as 𝓜's predictions and the need vector.
- **L17.** Refresh, re-entry and "lasts while the topic returns" are rate effects. Under T1 they must use max-of-decaying-latch forms or be counted as tempo routes.
- **L18.** Scoring drafts by anything his reactions shaped (concerns opened by his engagement, his relief) is an approval route. Draft scoring stays on the agent's own predicted body change from a state his face cannot write (L5, sharpened).
- **L19.** Before claiming a bottleneck in the build core, measure it. A candidate's first hand-off may be the measurement itself, with controls standing for existing methods.
- **L20 (meta).** All three candidates were plug-ins to the build core and inherited its face-typed internals and its routes. A candidate at the centre must define its own state and its own typing from the ground up, not attach to 𝓜, care or the gates.
