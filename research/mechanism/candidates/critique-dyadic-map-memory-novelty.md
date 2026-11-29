# Critique: dyadic map memory, novelty and reduction (independent critic, 2026-11-29)

Target: research/mechanism/candidates/dyadic-map-memory.md (status "drafted"). Binding rules applied: brief.md Principles and Long-term goal; the README's capability test; Q9's "whatever the key space, the time scales or the naming"; Q17 as relaxed by Q19 (a precise object and a convincing argument are enough; critique looks for concrete failures).

## Summary verdict

**This is a recombination under Q9, and it fails the README capability test as stated.** It is TEM-t (Whittington et al. 2022, §3), with continuous actions given by utterance embeddings. Its default (abelian) position is a data-dependent multi-axis RoPE: RoPE-Mixed or LieRE, applied to a running sum of event vectors. It also has a selective-SSM decay block, NEC/TEM-t memory writes, Ritter-style reinstatement of the agent's own past state, and episodic-control draft scoring.

None of C1–C4 is beyond existing methods. The table's "no" entries for TEM/TEM-t record what TEM was *applied to*, not what it *cannot* do. TEM's x is arbitrary content, so binding body and partner face into it is a choice of values.

In the default variant, P1's route generalisation is only the commutativity of addition. A content key built from the cumulative sum of the same event embeddings is the same function class, not a baseline it can beat. P4 ("no paired data") is wrong: every memory entry is a contiguity pair (his face, my body).

There is no genuinely new computation. Two parts are useful and, as far as I found, untried here, but they are application and accounting, not mechanism: a per-partner episodic store in listener models, and the shadow memory store.

## 1. Reduction, part by part

| Part of the candidate (§2) | Existing mechanism it is | Where (read) |
|---|---|---|
| g^s, abelian: θ_p = Σ_j (Σ_k a_k)_j ω_{j,p}, 24 commuting 2×2 rotations | RoPE with learned mixed frequencies over a multi-dimensional position, R = exp(i(θ^x p^x + θ^y p^y)) (RoPE-Mixed), and its dense form R(p) = exp(Σ p_i A_i) with learned skew-symmetric A_i (LieRE). Here the position p is the running sum of event vectors, which is a data-dependent position as in CoPE, where p_ij = Σ gates. Equivalently: a 24-d pure integrator h_k = h_{k−1} + Wᵀa_k read through cos/sin features | Heo et al. 2024 §3.2 eq. 14–15; Ostmeier et al. LieRE §3.1; Golovneva et al. 2024 (CoPE) §3; Dorrell et al. 2023 (repo note) |
| g^s, free: Π_k exp(Ω(a_k)) in SO(48) | TEM's action-indexed transitions (W_a, "or an MLP of a"); TEM-t's e_{t+1} = σ(e_t W_a); PaTH's data-dependent cumulative products of Householder-like transitions | whittington-2020 note; whittington-2022 note; Yang et al. 2025 (PaTH) §2.2 |
| g^d: exp(−D(a)) g^d + B a, softplus decay | Selective/gated linear recurrence; FoX data-dependent forget gates, which PaTH combines with exactly this; TEM's own learned exponential filters α_f per stream | PaTH §2.3 (FoX); whittington-2020 note ("x^f … learned α_f") |
| κ = LN(W_g g); softmax with β = log|𝓜|; write only if novel, else update the nearest entry | TEM-t's implementation, item for item; NEC's "if key exists, update value" (eq. 4) | whittington-2022 note; Pritzel et al. 2017 §3.1–3.3 |
| R_k: logit = position term + face term | TEM-t's multi-region conjunction (appendix; "or with +"). A sum of dot products is one dot product of concatenated keys [κ; ψ(ũ)] | whittington-2022 note |
| ε_b (r_k(b) − b) in body dynamics | Ritter et al. 2018's reinstatement: retrieved past cell states added into current working memory through a gate, c_t = i∘c_in + f∘c_{t−1} + r∘c_ep; one write per task, recalled when the context recurs, with weights frozen | Ritter et al. 2018 §3, eq. 6–7; §4.1–4.4 |
| Claude context = top-α spans; draft scored by retrieved drive at the predicted next position | Retrieval keyed by a state (the whittington-2022 note proposes exactly this g-keyed snippet selector). Draft scoring is model-based episodic control: a value is looked up in an episodic store at the state an action leads to (NEC uses one DND per action). CSCG-style planning as inference over drafts is already in the george-2021 note | whittington-2022 note; george-2021 note; Pritzel et al. 2017 §3.2 |
| "Half the spans from where this kind of moment led" | MERLIN's retroactive memory: each row stores [z_t, (1−γ)Σ_{t′>t} γ^{t′−t} z_{t′}], what followed the moment | Wayne et al. 2018, main text, "retroactive memory updating" |
| Categories = connected components of a thresholded similarity graph | Single-linkage clustering | – |
| Structure from strangers, then one-shot per person | TEM/CSCG schema transfer; ToMnet's population-trained character net with N_past few-shot per agent; CSCG "rebinding" with the transition graph frozen | whittington-2020, george-2021 notes; Rabinowitz et al. 2018 §2–3; Swaminathan et al. 2023 §2.2 |

Every row is on Q9's list: attention, Hopfield retrieval, fast-weight writes, recurrent/state-space models, linear operators. Under Q9 the candidate is a recombination "whatever the key space".

## 2. Per-claim findings

### P1 (route generalisation, exact for the abelian code)

- **Existing.** Commutativity is not a TEM property. It holds for any key that is a function of a pooled sum: a running mean or sum of utterance embeddings, Deep-Sets pooling, or the CoPE position, which is a cumulative sum of gates.
- **Exactly what the abelian g^s is.** The plane angles are θ = Wᵀ S_k with S_k = Σ_{i≤k} a_i and W ∈ ℝ^{32×24}. So g^s = [cos θ, sin θ]·amplitudes, which is a 24-d non-decaying linear accumulator of projected event vectors followed by a fixed periodic feature map. Retrieval keyed on it is content-keyed retrieval on the cumulative content S_k. With W_g = I, the logit is Σ_p r_p² cos(w_pᵀ(S_k − S_τ)), the RoPE-Mixed attention form (Heo et al. eq. 15) with S in place of pixel coordinates.
- **Soundness.** The algebra is right. But the property is trivial, and the "what it buys" line compares only against a key on the *present* words and a recency key. Neither is the right baseline. The right baseline is a key on S_k itself, the same function, so weak point 3's "content-keyed baseline with the same embeddings" must be cumulative. Otherwise the test is set up to win.
- **Counter-case 1 (null space).** ωᵀ is 24×32, so its null space has dimension ≥ 8. Any two histories whose summed events differ only in those 8 directions are *exactly* the same place, whatever was said. Route generalisation and loss of information are the same fact.
- **Counter-case 2 (counts, clocks and T1).** a_k is evaluated at every 2-Hz tick. It contains "his last utterance" (held) and "time since" bins. If any component is nonzero between events, S_k grows with dwell time: 20 s of silence after one sentence moves the position 40 steps along that sentence's vector. If instead a_k is nonzero only at events, S_k still contains n·μ, the number of utterances times the mean event vector, unless the projection is exactly centred.
  - Either way g^s carries counts and durations. Build-core Claim T1 (§3.4) forbids "counts or rates in T" precisely so that his tempo cannot reach the face.
  - The design checks T1 only for a_k, not for its integral g^s. Route: his speaking rate → S_k → g^s → r(y) → own display.
  - g is identical in the factual and shadow runs, so this route is invisible to the ledger even with the two stores of §5. It is a concrete uncounted T route.
- **Counter-case 3 (wrapping).** Because of the n·μ drift, θ wraps mod 2π many times over an hour. Moments with the same utterance count modulo the plane periods then retrieve each other: aliased "places" unrelated to meaning. G0 might detect this; the design does not predict it.
- **Internal inconsistency.** P1 says "restricted to g^s", but κ = LN(W_g g) uses g = (g^s, g^d). g^d is order- and recency-dependent, so with the full key route invariance does not hold. Landmark correction (§2.6) makes g depend on content retrieval as well, so exactness fails whenever λ > 0. It also moves position toward "where similar words were said", which turns weak point 3 into part of the design.
- **Free variant.** This is TEM-t with continuous actions (TEM: "W_a … or an MLP of a"), so the design's own sub-bullet concedes "exactly TEM's loop-closure generalisation". Not new.

### P2 (one-shot binding, cost in places visited)

- **Existing.** TEM-t (one write per novel conjunction); NEC (append every step, Pritzel §3.3); Ritter et al. (one write per task, reinstated after one exposure: regret drops from the second exposure with frozen weights, §4.2, Fig. 3c); CSCG schema transfer and rebinding.
- **Soundness.** "Learned after each place has been visited once" has no content in a continuous key space, where softmax always returns something. The design's own budget (§5: "≈ 7,200 [entries] per hour", 2 Hz × 3,600 s) assumes a write at every tick. Then the novelty gate never fires, a "place" is a 0.5-s moment, and "cost in places" equals cost in moments lived. TEM's node-not-edge advantage needs revisits, and the candidate gives no evidence that conversations revisit anything (this is G0).
- **Counter-case (the measured gap is not addressed).** Pass 13 measured partner-specific *smile return*: about 30 pairings cut return to a loss-associated face (Korb 2019). That is a gain on the echo. P2's third bullet forbids r(·) from setting any gain, as pass 14 requires, and r(y) only *adds* an own-display driver inside the caps. Adding a stored neutral or negative display does not reduce the fast gear's echo of his smile. So the candidate cannot reproduce the result it cites as its reason to exist.
- Separately, Q9 asks for a failure *measured on real data by running baselines*. Pass 13 is a literature figure set against a design projection (60 sessions), not a measured baseline failure.

### P3 (context-split reading of the same face)

- **Existing.** TEM-t's conjunctive query. More generally, any conditional model p(own response | partner face, context) has it by definition; DialogueRNN's listener update GRU_L(q, v ⊕ c), with visual cues v and context c, is a dyadic instance (Majumder et al. 2019 §3.3, eq. 7). The CSCG remark ("over one agent's observations") is about which variables are put in x, which is Q9's "key space".
- **The comparison to the associative mirror is a strawman.** Associative accounts are context-sensitive by construction (conditional or contextual control of associations). Cook, Dickinson & Heyes 2012 (J Exp Psychol Gen 141:774) report that counter-mirror sensorimotor associations are context-specific. *I could not read this paper:* both hosts were blocked. The claim rests on its abstract as returned by search, so treat it as provisional.
- **Soundness.** The ∎ argument is a tautology ("differs whenever the memories differ").
- **Counter-case (temperature).** LN on a 64-d key gives ‖κ‖² = 64, so ⟨κ_k, κ_τ⟩ ∈ [−64, 64]. With β = log|𝓜| ≈ 12 at 2×10⁵ entries, logit gaps are in the hundreds and the softmax is a hard 1-nearest-neighbour. R_k is then one past moment's body: a single-sample reading whose variance is the full within-place body variance, not "what the shared places make predictable" (P4's limit). TEM-t divides by √d. The design drops that and gives no scale between the position term and the face term, so which term decides R is arbitrary.

### P4 (correspondence anchored by shared events, not by pairs)

- **The argument is wrong in substance.** Every entry stores (ũ_τ, b_τ) at the same τ, so R is built from contiguity pairs of his face and my body. Delete the position term and R becomes the face-only key, still identified by the same pairs. Position only *weights* which pairs count; it does not identify the map. A shared event that drives both faces is the "synchronous action to a common stimulus" source of correlated experience in associative sequence learning (ray-heyes-2011 note), so C3 is ASL with that source.
- **"No copy map" is also not what the design does.** ũ is his face read "into the agent's own channel coordinates by the existing reader (Π̃)". The face-to-face correspondence is supplied by Π̃; R regresses body on an already-corresponded face.
- **Counter-case (feedback through memory).**
  - The route is R_k → knowing (care, H_id) → care load, a body drive in J → b → stored b_τ → R at later visits.
  - With a loop gain γ from R to b, the stored association at a face u settles at b₀(u)/(1 − γ). That amplifies whatever the counted routes already put into b, and diverges at γ ≥ 1.
  - The shadow store sees this only if the shadow's own R and care are computed from the shadow's own contents. The design specifies separate stores but not a separate R chain.

### P5 (emotion as structure)

- **Existing.** Thresholded similarity graph plus connected components is single-linkage clustering. Chaining over about 2×10⁵ entries gives one giant component or dust depending on the threshold; the design states neither the threshold nor a stability argument.
- **The rest is a re-description of the build core.** The valence and arousal readout and the P_name naming route already exist there. Not new.

### P6 (time scales from structure)

- **Existing.** TEM already has per-stream learned exponential filters (x^f with α_f), a frozen structure learned slowly, and a fast per-environment memory: the complementary-learning-systems split (whittington-2020 note). Gated decay is FoX, Mamba-type recurrence. Not new.
- **Mislabel.** "Position within a conversation (no decay)" is the counts-and-durations integrator of counter-case 2 above, not a structural time scale.

### P7 (Claude's influence)

- **Existing.**
  - Composition is the whittington-2022 note's own proposal.
  - "Where this kind of moment led" is MERLIN's retroactive memory.
  - The information bound log₂ C(|𝓜|, m) is a counting bound that any retrieve-m selector has.
- **Counter-case (order of operations).** C4(i) attaches spans "retrieved at the *predicted next* position under the draft actions", but the drafts exist only after Claude has been called with that context. Either Claude is called twice, so the second drafts are not the ones the spans were retrieved for, or the "next" spans come from the previous turn's drafts. As written the procedure is undefined, and both readings break P7's claim that these spans are "where this kind of moment led" for the current choice.

### C1 (one-shot anticipation in its own body at a place reached by a new route)

- **Existing.**
  - TEM-t with x ⊃ b has it.
  - Ritter et al. retrieve and reinstate the agent's *own past internal state* on recurrence of a context after one exposure (§3; §4.1–4.4, weights frozen at evaluation). Their key is a context embedding; here it is a cumulative event sum. That is a choice of key space.
  - NEC gives one-shot lookup whenever the embedding recurs.
- The table's TEM cell ("one agent, sensory content only, no body, no partner") describes TEM's experiments, not a limit of its mechanism: x is arbitrary content.
- In the abelian default, "new route" means "a different ordering with the same projected sum", which is what a cumulative content key gives.

### C2 (the same face read differently by place, in own-body coordinates)

- **Existing.** TEM-t multi-key retrieval (concatenated keys); conditional listener models such as DialogueRNN's GRU_L; contextual control in ASL (Cook et al. 2012, provisional; see P3).
- "In its own body's coordinates" is a choice of value field.

### C3 (correspondence with no paired data and no copy map)

- **False as stated.** The data are contiguity pairs (P4), and the correspondence is Π̃'s.
- The common-stimulus anchor is ASL's (Ray & Heyes 2011) and XIRL's "shared world process" (zakka-2021 note). Not new.

### C4 (one object choosing Claude's context and draft by place and by where each draft leads)

- **Existing.** This is retrieval-augmented selection plus one-step model-based episodic control.
- The cited notes already propose both halves for this very engine (whittington-2022 note: "a g-keyed retrieval would be a principled selector"; george-2021 note: "score Claude's drafts by where they take the dyad").
- It also has the order-of-operations defect above.

## 3. Prior work found

**Read as extracted full text (sections stated):**
- **Ritter, Wang, Kurth-Nelson, Jayakumar, Blundell, Pascanu & Botvinick 2018, "Been There, Done That: Meta-Learning with Episodic Recall"** (ICML; arXiv:1805.09692). §1–4.4 read.
  - Mechanism: a DND keyed by context embeddings stores the LSTM cell state at the end of each task; on recurrence it is reinstated through a learned gate, c_t += r_t ∘ c_ep.
  - Results: regret falls after one exposure with weights frozen; compositional recall in Exp. 3.
  - This is the closest prior art to C1's "brings back the agent's own state from then".
- **Pritzel et al. 2017, Neural Episodic Control** (arXiv:1703.01988). §1–3.4 read: kernel-weighted DND lookup, append-every-step writes, update-if-present (eq. 4), one memory per action.
- **Wayne et al. 2018, MERLIN** (arXiv:1803.10760). Main-text passages on the memory-based predictor, memory writes of z_t, read keys, and retroactive memory [z_t, filtered future z] read. Methods not read.
- **Golovneva, Wang, Weston & Sukhbaatar 2024, CoPE** (arXiv:2405.18719). Abstract, §1 and §3 method read: position = cumulative sum of content-dependent gates.
- **Heo et al. 2024, RoPE for ViT** (arXiv:2403.13298). §3.2 "Mixed learnable frequency", eq. 14–15, read.
- **Ostmeier, Axelrod et al., LieRE** (arXiv:2406.10322 v5). Abstract and §3.1 read: R(p) = exp(Σ p_i A_i), learned skew-symmetric generators over n-d positions.
- **Yang et al. 2025, PaTH Attention** (arXiv:2505.16381). Abstract, §1, §2.2–2.3 read: data-dependent cumulative products of transition matrices, combined with FoX forget gates.
- **Majumder et al. 2019, DialogueRNN** (arXiv:1811.00405).
  - §1–3.3 read: a shared global conversation state updated by each utterance and the speaker's state, attention over past global states, per-party states, and a listener update from the listener's facial features.
  - It is label-trained (excluded by Principle 1), but it is prior work for "a conversation state common to both parties used as memory keys".
- **Rabinowitz et al. 2018, Machine Theory of Mind** (arXiv:1802.07740). Architecture sections located and skimmed: a character net from N_past episodes of one agent, trained over a population.
- **Swaminathan et al. 2023, Schema-learning and rebinding** (arXiv:2307.01201). Abstract and §2.2 headings read: CSCG with a frozen transition graph and fast rebinding of new observations.
- **Tavares et al. 2015, "A map for social navigation in the human brain"** (Neuron 87:231; PMC4662863).
  - Read through the fetch tool's model-written account of the first 100,000 characters, not raw text. Numbers are as reported there.
  - Each dialogue choice in a role-play adds ±1 on a power or affiliation axis, and the choices accumulate as the character's "social coordinates". The left hippocampus tracks the egocentric angle (whole-brain p < 0.001, FWE < 0.05).
  - This is an abelian, cumulative-sum map of a relationship driven by conversational events: a direct precedent, missed by the design, for g^s's construction in a social and dialogue setting. It is an analysis model, not a mechanism.

**Already in the repo and re-used here:** the whittington-2020, whittington-2022, george-2021, dorrell-2023, keysers-gazzola-2014, zhang-kropff-2024, forli-yartsev-2023, zakka-2021, ray-heyes-2011 and ma-kragel-2026 notes. Ma & Kragel already fit TEM to emotion, on a label-built layout.

**Searched, nothing found:**
- TEM or CSCG applied to dialogue, dyadic or multi-agent settings: no arXiv hits.
- Listener-reaction generators (REACT challenge, ReactFace, INFP) with a per-partner episodic store across sessions: none. INFP's memory banks are learned weights, not episodes. I read only search abstracts, not the papers.

This absence is the candidate's real, but application-level, gap.

**Not reached (blocked hosts):**
- Cook, Dickinson & Heyes 2012 (openaccess.city.ac.uk, users.ox.ac.uk).
- Cook, Bird, Catmur, Press & Heyes 2014 BBS (UCL hosts).
- Hazarika et al. 2018 CMN and ICON, dyadic multimodal conversational memory networks (aclanthology.org).
- Europe PMC and NCBI E-utilities by direct request.

Nothing here rests on the content of these, except the provisional Cook 2012 point.

## 4. What would make it new (if anything)

1. **Nothing in the mechanism is new.** The honest record for candidates.md is "recombination: TEM-t with event-embedding actions (abelian default = data-dependent RoPE-Mixed on cumulative content), own-body and partner-face values, Ritter-style reinstatement, episodic-control draft scoring". It can be kept as a build component or baseline if G0 passes.
2. **Drop the abelian default as a novelty claim.** It cannot beat a cumulative-content key with the same projection, because it is one. Any capability claim has to rest on the free variant, and there it is TEM-t's loop closure. To count under the README test, a result would need a conversational loop closure: two event orders that are not equal as sums but are equal as products under the learned Φ, both predicting the listener's next response. TEM-t must fail it at matched data, and so must a GRU or global-state key (DialogueRNN-style), a cumulative-mean key, a face-only key and Ritter reinstatement. No mechanism argument for such a separation is given, and I see none: TEM-t *is* the free variant.
3. **What is genuinely the candidate's own is accounting, not mechanism.** The type discipline puts keys from shared T events only, keeps his face in values, and gives the shadow run its own memory so memory-mediated cross-session routes appear in the ledger. As far as I found it has no counterpart in prior work, because prior work has no ledger. It is a needed constraint for this engine, but a new constraint is not a new capability. It also needs the T1 repair of counter-case 2: g^s must not integrate counts or durations, for example by centring a_k and making it zero between events, and the decision must be stated.
4. **Before any hand-off, fix:**
   - the order of operations in C4/P7;
   - the softmax scale (1/√d or a fitted temperature) and the relative scale of the face term in R;
   - which key (g^s or g) P1 refers to;
   - whether the novelty gate writes at every tick (the budget says yes);
   - the feedback loop R → care → b → R.

   The G0 and C1 tests must include the cumulative-content key and Ritter-style reinstatement as baselines. Without them a pass shows nothing about the map.
