# Critique: concern attention, novelty and reduction (independent critic, 2026-11-29)

Target: research/mechanism/candidates/concern-attention.md (status "drafted"). Binding rules applied: brief.md Principles and Long-term goal; the README capability test; Q9 ("whatever the key space, the time scales or the naming"; the reason to exist must be a failure measured on real data, "with numbers"); report 3's two readings, A and B. The standard is the one used in critique-dyadic-map-memory-novelty.md and critique-character-reading-novelty.md. I did not write the design.

**What I read, and what I could not reach.** Primary sources were fetched from arxiv.org and read as text (sections named per row in §3). Every non-arXiv host I tried was outside this session's network: www.cs.uky.edu and people.ict.usc.edu (both copies of Marsella & Gratch 2009, EMA), cs.uwaterloo.ca (Gratch & Marsella 2004), cacm.acm.org (Marsella & Gratch 2014), cgi.csc.liv.ac.uk, and apps.dtic.mil. Moffat & Frijda 1995 (Will) is on Springer only. **So EMA, Frijda's ACRES and Will, and OCC are not read here in the original.** Where I describe EMA, I use the description in the FAtiMA Toolkit paper's §2 (read), and I mark anything beyond it as unverified. Repository material I read: brief.md; mechanism/README.md; report.md (report 3); questions.md Q9; known-failures.md; design-cayley-ledger.md §0, §2.1, §2.5–2.12; design-cayley-ledger.r7.md (grep for "population word reader" and "Λ", plus §2.1 and §6.7 rows); r2 §2.7–2.8 and r4 §2.11 (the retrieval that 9.1 inherits); notes park-2023-generative-agents-retrieval.md, brans-verduyn-2014-emotion-duration.md, mac-m3-measured-dyad-facts.md, bahdanau-2014-attention.md, moors-2013-appraisal-theories.md, ng-2023-lm-listener.md; and both earlier novelty critiques.

## 1. Summary verdict

- **Reading A: a recombination, and the capability is not new.** Every part exists: keyed slots with content-gated refresh and forgetting by normalisation (EntNet), an attention read of stored values (key-value memory), and lifetimes extended by re-entry (MemoryBank, and Generative Agents' recency counted from last access). Emotions bound to a cause event, held concurrently, with a decay rate per type, exist in affective agents (FAtiMA). The same capability, a state that is about content and lasts while that content keeps returning, is shown by the first three.
- **Reading B: not new as stated.** The design's own wording passes the first half of B, but the claim it would need is narrower than the one §6 makes. Three legs of the capability are already shown by methods used for this problem:
  - **aboutness:** FAtiMA's cause and target per emotion; EMA's in-focus emotion instances;
  - **long text history driving a dyadic face:** ECHO, 2026;
  - **need-queried memory:** the build core's own retrieval.

  A fourth leg, lifetime sustained by conversational return, is shown for memory, not affect, in a companion agent (MemoryBank). What no method for this problem shows together is the narrow conjunction stated in §4.
- **B's second condition fails today.** The words bottleneck in §0 is a reading of the design, not a measurement, and it overstates what the core lacks. Under B the candidate can at most be **"new pending measurement"**, and only if T1 is run with stronger controls than §8 lists (§4).

## 2. Per-claim findings

### §0, the words bottleneck of the build core

**What is true.** The readers that drive the face from words see only his last utterance, as a few numbers (design-cayley-ledger.md §2.1 table):
- the population reader's need and (V, A, T);
- Λ (64-d embedding → 3, ridge, 192 weights; r7 §2.1, §6.2 row 20);
- L_d, a ridge map from the population reader's (V, A, T) of his last utterance, Λ(his words) and turn-event times;
- the gate's Λ_V and 𝒟_p(N_L).

q̂ reads slightly more: his last two turns and the agent's last turn. Nothing in the core binds an affective quantity to a particular piece of content. To that extent consequences 1 and 3 hold.

**What is overstated.** "Everything the agent can feel about what he said is therefore a function of a few numbers about his latest sentence" is false for four parts of the core:
1. **𝓜, the world model**, is an LRU stack with moduli from 1 s to 2 min. It takes every utterance's lexical embedding as a turn-indexed input, and it has an own-body head f_recv: "the agent's own body change after receiving a partner act (words, voice, face) given its own state" (r2 §2.7). It scores drafts and initiative in 9.1 (§2.1 "initiative", §2.9). So the core already has a history-dependent somatic value for utterances. The design itself takes v_i from that same rollout (§2), so its v_i is already a function of history.
2. **Retrieval** is need-conditioned attention over the episodic store. Its query is built from ∇𝒟, N̂, the concept posterior and the curiosity topic, with an ALiBi recency slope of 1/(7 days) (r2 §2.8 item 2; r4 §2.11 table). J trains the query (r6). Revision 9.1 inherits it through "as revision 7" (§2.12), and the revision-9 audit table removes no retrieval row. The design calls these "content-keyed snippets" (§5); they are state-keyed.
3. **Claude** receives the whole normalised transcript (§2.12). Its words reach the agent's face through Λ_V(own) in g and g_o and through P_name. So the system's words already carry the full history, though only the language layer sees it.
4. **The hurt latch** h ← max(h, v_w), τ 10 min (§2.8), is a word-driven state that outlasts the utterance. It is content-blind and has a fixed duration.

**"No return" (consequence 2) is therefore wrong as stated.** A remark that links back is read in 𝓜's 2-minute state, and by Claude with the full transcript. What is missing is narrower: no affective variable whose lifetime is set by return to its content.

**It is not measured.** Q9 asks for the failure "with numbers", as Bahdanau had it: BLEU falling with sentence length (Cho et al. 2014b, cited in bahdanau-2014-attention.md). §0 gives no number. The only data cited, face coupling confined to smiles (mac-m3-measured-dyad-facts.md), is about faces. "Most of what passes between two people … is in what is said" does not follow from it. Weak face–face coupling says nothing about how much a listener's later movement is predicted by words beyond the last utterance, and that quantity was never measured. T1 in §8 would be the first measurement. As written it is the candidate's own test, not a measured bottleneck that precedes the design.

**Part of the "bottleneck" is a deliberate typing choice.** The core keeps word → face routes frozen, low-capacity and capped (L_d frozen, |L_d,k| ≤ 0.45, "nothing he does with his face can strengthen it", §2.7). Widening that route is legitimate. It is a change of a safety-motivated restriction, though, not the removal of an unnoticed limit, and it should be argued that way.

### P1 (aboutness: two different concerns are two different states)

- **The argument is unsound for what the face and body see.** f_t = Σ_j σ_j a_j lives in ℝ^{d_b}, the drive space. In the core that space has about half a dozen to ten body variables (E, K, P, C, I, hurt and so on).
  - Two concerns with different content and the same somatic pull, say "worried about his exam" and "worried about his father" with the same predicted rise in care load, give **the same f_t**.
  - The face, the voice targets and the body read only f_t (§5). So for them the felt state is again a few numbers. It is a sum over live slots, but it is the same kind of fixed vector §0 calls the bottleneck.
- **Where aboutness actually survives.** Only in the slot keys q_j, which act in two places:
  - the future dynamics (which later remarks refresh which pull, that is P2 and P3);
  - which verbatim spans Claude is shown.

  "Different f_t" holds only when the pulls differ. P1 should be restated as "different *future* responses to the same remark, and different retrieved words". That is a property of the memory, not of the felt state.
- **Prior work has it.** FAtiMA's emotional state is "the set of active emotions", each a tuple ⟨type, valence, intensity, cause, target⟩, where "the cause corresponds to the event that triggered the emotion and the target is the name of the agent or object that the emotion is directed at". Several are active at once with different intensities (FAtiMA Toolkit, arXiv 2103.03020, §3.4).
  - That is aboutness in an affective agent used for conversational characters.
  - EMA has "in-focus emotion instances" that coping acts on (the same paper's §2 summary of EMA). EMA's per-proposition appraisal frames, its mood as an aggregate over frames, and its re-appraisal when focus returns are, from memory of the 2009 paper, **unverified here** (unreachable).
  - The design differs from both in using unlabelled vectors and learned similarity instead of OCC types and rule unification.

### P2 (return)

- **The mechanism is an existing one.** A new key k_u gates an update of slot j by its match with q_j, and a_j moves toward v_u. This is EntNet's dynamic memory: g_j = σ(s_tᵀh_j + s_tᵀw_j) with a "content" term and a "location" (key) term, h_j ← h_j + g_j ⊙ h̃_j, then normalisation so that "as new information is added, old information is forgotten" (Henaff et al., arXiv 1612.03969, §2.2, eqs. 2–5). Concern attention uses a softmax with a "new" option instead of independent sigmoids, and explicit exponential decay instead of normalisation. Those are variants within the family.
- **The re-entry read is a key-value memory read.** m_u = Σ_i γ_i v_i over stored (embedding, affect value) pairs. Affect-tagged memories retrieved by content exist:
  - Emotional RAG stores, per memory fragment, a semantic vector and an emotion vector, and retrieves by both together with the current state (arXiv 2410.23041, §II-B, eqs. 2–7). Its emotion vectors are LLM-scored labels.
  - FAtiMA's autobiographical memory registers each event "and the emotions it caused" (§3.1).
- **What is different.** The read result is added to the incoming somatic value, so a recalled moment's weight re-enters the state. This is the step that makes P2 more than retrieval for Claude.
- **Counter-case: this re-entry is the rumination loop.** A recalled hard moment raises v_u. The raised v_u raises σ of the slot that holds that moment. The stronger slot pulls the next remark's attention toward the same content. The design's weak point 4 sees this only for the agent's own words; it holds for his words as well.

### P3 (episode length from content)

- **Prior work has it.** "Lifetime = decay unless refreshed by return to the content" is MemoryBank's update rule:
  - R = e^{−t/S}, with S initialised to 1;
  - "When a memory item is recalled during conversations … We increase S by 1 and reset t to 0" (arXiv 2305.10250, §2.3), in an AI companion (SiliconFriend, §3).

  It is also Generative Agents' recency, which decays "since last access", together with an importance term that plays the role of ‖v‖ (Park et al. 2023, §4.1; repo note). Both act on memory, not affect. The rule itself is identical.
- **The cited evidence does not fit the mechanism.** Brans & Verduyn's strongest lengthener is self-reported rumination: re-entry generated by the person, measured retrospectively over episodes of 30 min to 18 h (repository note). It is not the partner returning to a topic within a conversation.
  - Weak point 4 proposes to *lower* refresh from the agent's own words. That is the agent's nearest analogue of rumination. The design would damp the mechanism its evidence names, and keep the one its evidence does not measure.
- **"Needs no hand-set duration" holds only formally.**
  - τ_σ is learned "per slot type", but the slot types are not defined. Unless "type" means speaker (his or own), it reintroduces a category.
  - Seamless conversations are about 4 minutes and 61 utterances long. Offline fitting can therefore identify lifetimes only up to a few minutes. "Tens of minutes" (P6) is extrapolation until living data exist.

### P4 (need-conditioned selection at attention richness)

**This is not new even inside this project.** q = W_k k_u + W_n n_t, attention over the content memory, is the build core's retrieval with the content term added. That retrieval is need-conditioned attention over an episodic store, query from ∇𝒟 and N̂, recency-biased, trained by J (r2 §2.8; r4 §2.11). Need-plus-content queries over memory also exist outside: Emotional RAG combines semantic and emotional similarity; Humanoid Agents (arXiv 2310.05418, §3) let basic needs and emotion steer what an LLM agent does and talks about, by prompting.

What the design adds is that the same need-keyed attention also decides which *affective* slots are refreshed, not only which snippets Claude sees. That is an extension of an existing core part to one more consumer.

### P5 (no new route from his face)

Not a novelty claim. One fit problem matters for "fits behind the existing interfaces":
- Rule 12′ in 9.1 (§2.2, line 208): "the agent's own Ω text enters only Λ_V(own) in g and g_o (and P_name)". It was added because rule 12 read literally let Claude's text feed the free display (9.1 history, F19).
- Concern attention lets the agent's own words open and refresh concerns. Through f_t those concerns drive the body and replace the T driver of the appraisal display and L_d. That reopens exactly the route rule 12′ closed. Its own-words caveat (L11) is a second issue on top of this one.
- Also, "the build core's anticipation term" in the body dynamics (§2, "Felt state") does not exist in 9.1. Anticipation there is the appraisal display's training objective (§2.5–2.7; r4 ablation table). "Body variables relax toward b + f_t" is a **new** route into the body and must be counted as one.

Left to the failure critic.

### P6 (time scales from structure)

Standard. Refresh and decay give seconds to minutes; the retained store gives cross-session re-entry (the core's retrieval already does this, with a 7-day ALiBi slope); nightly refits give slow change. Nothing here is beyond the core or MemoryBank.

### §6, the claimed capability

The claim: "no affective agent or listener-reaction model shows: affect about content, returning with it, lasting as long as the conversation keeps it alive, learned without labels from recorded listeners' own later behaviour".

1. **"Those models condition on seconds of input" is out of date for dyadic face models.** ECHO (Kong et al., arXiv 2603.17427, March 2026; §3 overview, eqs. 1–3, §3.1; Table 1) generates the avatar's facial behaviour from:
   - the user's audio-visual stream over 1:T, with state-space (Mamba) memory;
   - "multi-turn dyadic dialogue history" P_hist, from which an LLM infers the avatar's "descriptive emotional state", y^emo = Ψ(P_hist).

   Its ablation "w/o LAU" (the dialogue-derived affective state removed) worsens reactiveness, rPCC from 0.109 to 0.124. So a face model whose affect depends on long text history exists. Its affect is a text label written by an LLM, which the Principles forbid. It has no persistence beyond the context window and no content-bound refresh. LM-Listener already conditions on W^history, though within 480 tokens (repo note, §3.1).

   known-failures.md rows 5–7 (written 2026-11-25) predate ECHO and should not be cited as "no listener model has history".
2. **"About content" and "lasting":** FAtiMA has both, as cause-bound active emotions with per-type decay, labelled.
3. **"Returning with it":** MemoryBank for memory. EMA's re-appraisal on return is plausible but unverified here.
4. **"Learned without labels from recorded listeners' later behaviour"** is the build core's own recipe (Λ, L_d, q̂ fitted on Seamless listener movement; r7 §6.7). Offline, with "a fixed linear map" from predicted listener response to proxy v (§3), concern attention *is* L_d with an attention-and-slot history encoder in front. Offline novelty therefore reduces to "L_d with history". That is LM-Listener's and ECHO's move, made label-free.

**What survives the four is the conjunction** of:
- (a) unlabelled own-body pulls;
- (b) bound to content keys;
- (c) refreshed by learned need-and-content attention;
- (d) re-entering the state through recall;
- (e) driving the face and body.

I found no method for this problem that has all five. Each leg has prior work.

## 3. Prior work found

| Source | What it has | Read |
|---|---|---|
| FAtiMA Toolkit, Mascarenhas et al., arXiv 2103.03020 | Emotional state as a set of active emotions ⟨type, valence, intensity, cause, target⟩; concurrent; intensity decays to removal; decay rate and threshold per type; mood updated by each new emotion; events stored in autobiographical memory with "the emotions it caused" | §2 (related work: PSI, EMA, WASABI, GAMYGDALA), §3.1, §3.4, §3.5 read; rest skimmed. I found no re-appraisal reinforcement of an active emotion in the text read |
| EMA, Marsella & Gratch 2009; Gratch & Marsella 2004 | Appraisal of propositions in a causal interpretation; coping on "in-focus emotion instances" (as summarised in FAtiMA §2) | **Not reached** (four hosts outside the network). Per-proposition frames, mood aggregation and re-appraisal on return are unverified here |
| Moffat & Frijda 1995 (Will); Frijda's ACRES | — | **Not reached** (Springer only). Moors et al. 2013 (repo note, read by its author) gives the theory's term: concerns are "needs, attachments, values, current goals, and beliefs", standing dispositions, not utterances |
| MemoryBank, Zhong et al., arXiv 2305.10250 | Content-keyed (dense-retrieval) memory in an AI companion; strength S += 1 and t ← 0 on recall; R = e^{−t/S} | §2.1–2.3, §3 read |
| Generative Agents, Park et al. 2023 | Recency since last access, importance, relevance | Repo note (its author read §4.1 in full) |
| EntNet, Henaff et al., arXiv 1612.03969 | Keyed slots; gate with content and key terms; additive update; normalisation as forgetting | §2.2 read |
| Emotional RAG, Huang et al., arXiv 2410.23041 | Memory fragments carrying a semantic and an emotion vector; retrieval by both with the current state | Abstract, §I, §II-A, §II-B read |
| Humanoid Agents, Wang et al., arXiv 2310.05418 | Basic needs, emotion (7 labels) and closeness steering an LLM agent's activities and conversations | Abstract, §1, §3 skimmed |
| Emotional Chatting Machine, Zhou et al., arXiv 1704.01074 | An internal emotion state that decays while a reply is generated | §3 internal memory, skimmed |
| RECCON, Poria et al., arXiv 2012.11820 | Emotion causes as spans in the conversation history, often ≥ 3 turns back (labelled recognition) | Abstract and §2–3 skimmed |
| ECHO, Kong et al., arXiv 2603.17427 | Dyadic head generation conditioned on long-range user audio-visual input and multi-turn dialogue history; LLM-inferred emotional state; ablation table | §1, §3, §3.1, Table 1 read |
| Geng et al., arXiv 2301.10939 | Listener retrieval from the transcript via GPT-3, on 15.36-s clips (short context) | §1, §3–4.2, §5.4 read |
| VividListener, arXiv 2504.21718; REALM, arXiv 2609.33095 | Long listener sequences driven by text descriptions or tags (VividListener); listener motion history (REALM). Neither binds affect to dialogue content | Abstracts and introductions only |
| MemGPT, arXiv 2310.08560 | FIFO eviction and recall storage; no affect, no decay by return | §2 skimmed |
| Build core (r2 §2.7–2.8, r4 §2.11, r7, 9.1 §2.1–2.12) | Need-conditioned retrieval; f_recv; 𝓜 history; last-utterance readers; hurt latch | Read |
| DialogueRNN; conversational memory networks; NTM; slot attention | Named by the design | Not re-read here |

## 4. What, if anything, is new

- **Not a new computation.** The design says so itself.
- **Not a new capability under A.** EntNet, MemoryBank and Generative Agents show content-bound state sustained by re-entry; FAtiMA shows it for affect.
- **Under B, one narrow thing is unshown in this problem's methods:** affect as **unlabelled own-body pulls bound to content keys**, refreshed and re-entered by learned need-and-content attention, and driving face and body. That is FAtiMA's emotional state with OCC labels replaced by 𝓜-predicted body change, rule unification replaced by learned attention, and MemoryBank's refresh rule applied to the affect rather than to memory. It is a real step for this project's core. As the novelty, it should be stated in those words, not as "affect that is about content", which FAtiMA already has.
- **B also needs the bottleneck measured, and it has not been.** To make T1 that measurement, rather than a test of concern attention against its own lesion, it needs controls that represent the existing methods:
  1. **History without slots.** Ridge on multi-τ exponential traces of the utterance embeddings; or a plain causal attention or LRU encoder over the history feeding the same head. This is LM-Listener's and ECHO's idea, label-free, and close to the core's own 𝓜 state.
  2. **MemoryBank's rule.** Strength += 1 on retrieval, t reset, with the same stored v. This tests whether learned refresh beats the existing rule.
  3. **The design's own controls:** `history = last`, shuffled and reversed history.

  If (1) matches concern attention on T1, the bottleneck is real but is answered by an existing history encoder, and the slots add nothing. If (1) also loses on T2's return-concentrated subset, the slot structure has earned its place.
- **Fix before hand-off:**
  - restate P1 as a property of future dynamics and retrieval, not of f_t;
  - correct §0 on 𝓜, the retrieval, Claude's transcript and the hurt latch;
  - drop the claim that listener models have no history (ECHO, LM-Listener);
  - rename "concerns" or say plainly that they are FAtiMA- or EMA-type affect bound to events, not Frijda's concerns, which here are the drives n_t;
  - resolve the rule 12′ conflict and the new body route (P5).
