# Sketch: action readiness (the face shows what the agent is about to do, and its words complete it)

Lens: ethology and action readiness. Frijda: an emotion is a change in readiness to act, with control precedence. Darwin and Tinbergen: displays come from intention movements, the first part of an act shown before the act is carried out. Levinson & Torreira 2015 (research/levinson-torreira-2015-turn-taking-timing.md): listeners plan their reply while the other person is still speaking. Nota et al. 2021 (research/nota-2021-facial-signals-questions-responses.md): 53 % of question frowns start before the question, median −267 ms. Written 2026-11-29 under sketch-brief-v2.md. This is a ground-up core. It does not plug into 𝓜, care or the build core's gates.

## 1. Intuition

People show what they are about to do before they do it. A frown starts before a question. The head starts to shake before a "no". Gaze drops before a dispreferred answer. Between the gesture and the words there is one plan, and the face shows its first part. In this core the agent's state is its **readiness**: a weighted set of candidate next acts, meaning things it might say next, each with its own timing. The face at each moment is the readiness-weighted average of the *pre-onset* faces of those acts. That face is learned from how recorded people's faces move just before they say things like them. Claude supplies the candidate wordings, and the same weights choose among them. The face shown so far counts as evidence of what the agent is doing, so the words chosen tend to complete what the face began. Acts readied but not carried out stay pending and return at the next chance. On this lens, what an emotion is shows in which acts are readied, how strongly, how soon, and how hard they are to let go.

## 2. The object

**Clocks.** Engine tick Δ = 0.1 s, the Seamless rate. Output is interpolated to 30 Hz. Readiness updates at 2 Hz and on ASR partials.

**Spaces.**
- Own motor space Y = ℝ²⁷: 17 action units (AUs, ≥ 0), head pitch, yaw and roll, gaze (2), laugh, breath, and voice (F0 level, energy, rate).
- Act space E = ℝ¹²⁸, where e = P[ε(opening 12 words); ε(whole utterance)]. ε is a frozen sentence encoder (a sensor) and P a fixed projection. Brief backchannels and laughs are utterances too ("mm", the transcript's laugh token).
- Typing:
  - **T** (may reach content): his words (ASR, normalised, with no laugh or face markers), his voice activity and turn events, the agent's own words, and the agent's own body b^sh computed in the shadow run, where his face and voice are neutral.
  - **F**: his face, head, gaze and voice prosody.

**Learned objects.**
1. **Pre-act motor model** m_φ(e, τ) ∈ Y, with log-variance s_φ(e, τ), for τ ∈ [−2.0, +1.5] s in 0.1-s steps. It is fitted offline on Seamless speakers. For every utterance u by person p with onset t_u, the target is y_p(t_u + τ) − ȳ_p, where ȳ_p is p's mean over the 20 s before. The loss is Gaussian NLL over a small MLP on (e, the gap since the partner's turn ended, whether the previous turn was the same speaker's). Jaw and lip channels at τ > 0 are left to the viseme layer. This is the agent's own "intention-movement" repertoire, ritualised from watching people (Q26 source 2). It is the same object for producing its own face and for reading his.
2. **Self-model of its own next act** q_θ(e | c_t): an 8-component mixture density on E. Its context c_t = [ε(his words so far in this turn); ε(his previous turn); ε(own previous turn); time since his turn started; b^sh_t] is all T. The population initialisation is fitted on Seamless: a person's next utterance given that context. A rank-8 adapter is trained nightly on the agent's **own** selected acts, with weights from which the commitment term is removed (see learning).
3. **Own onset hazard** λ_θ(t | c^T_t), from silence length, syntactic completion of his ASR partials and voice activity. It gives the planned onset lead δ_t, shared by all candidate acts of the coming turn.
4. **Own-body forward model** Δb̂_ψ(e), the change in b^sh if act e is executed. It is learned in the shadow only (L4).

**Body (innate, satiable).** Energy E costs per second of own speech and restores in silence. Pending tension is the set P = {(e_k, s_k)}, k ≤ 3. The deficit is 𝒟(b) = ½(E − E*)² + ½ Σ_k s_k². Nothing in b reads his face, voice or approval.

**State: readiness R_t.** R_t is a weighted particle set {(e_i, w_i)}, i = 0…N, plus the null act i = 0 (keep listening).
- Particles: 16 samples from q_θ, of which the 8 best are kept across updates, plus the embeddings of Claude drafts d_j as they arrive.
- Null mass: w_0 = 1 − Pr_λ(own onset within 2 s).
- The other weights are w_i = (1 − w_0) · softmax_i(ℓ̃_i), where

  ℓ̃_i = α log q_θ(e_i | c_t) + β Ĵ_i + γ C_i,

  Ĵ_i = ⟨−∇𝒟(b^sh_t), Δb̂_ψ(e_i)⟩ + Σ_k s_k cos⁺(e_i, e_k)   (own predicted body change; the second term is the pending discharge, from 𝒟's pending part),

  C_i = (1/|W|) Σ_{t′∈[t−1 s, t]} log 𝒩(ŷ^T_sh(t′); m_φ(e_i, t′ − t_on), diag e^{s_φ})   (commitment).

  ŷ^T_sh is the plan display as emitted in the shadow. The agent reads its own shown face through the same model it uses to read his.

**Display (one plan, two parts).**
- Before onset: y^T(t) = Σ_{i≥1} w_i m_φ(e_i, −δ_t), shown while δ_t ≤ 2 s.
- From onset (t_on) until about 1.5 s after it: m_φ(e*, t − t_on) for the executed act e*, plus visemes.
- Output: y = sat(y^T + y_reflex + y_given), then the given per-expression ceilings and the shadow ledger. y_given is the frozen fast partial-mimicry gear, kept as the given layer.

**Words.**
- During his turn, Claude forks are resumed from the engine-written transcript: at most 2 per turn, on his partial turn every 2.5 s of his speech, plus 3 at the predicted turn end.
- At the deadline set by λ_θ (T only), the agent picks d* ~ softmax_j(ℓ̃_j) over the drafts. Claude never sees R, b or any weight.
- Its words are the completion of the act whose opening the face has been showing.

**Pending acts (unfinished action, L17-compliant).** When the turn passes back to him, or e* has been executed, each particle's unexecuted mass is u_i = w_i (1 − cos⁺(e_i, e*)). The top three become pending, with s_k ← max(s_k e^{−Δt/τ}, u_i) at τ ∈ {30 s, 5 min, 60 min}, merging when cos > 0.8. This is a max of decaying latches: no counts, no rates.

**Reading him through its own body.** ρ_t(e) ∝ q_pop(e | his context) · Π_{t′} 𝒩(y_his(t′); m_φ^{his}(e, t′ − t̂^{his}_on), ·). m_φ^{his} is m_φ with a per-person scale calibration. This is what he is about to do, inferred by the model that makes the agent's own previews (Friston, Mattout & Kilner 2011 §4, below). It reaches behaviour by **one route only**: the motor onset shifts by Δδ(ρ_t), with |Δδ| ≤ 0.6 s. For example, the agent holds back when his face previews more speech, which is the Levinson & Torreira "go-signal". Draft selection never reads ρ.

**Objective (Principle 10).** One free energy over own acts: F = E_R[−α log q_θ − βĴ − γC] − H(R). The softmax above is its minimiser. Learning:
- m_φ and q_pop: NLL on Seamless.
- q_θ adapter: NLL on own acts, with targets w excluding C.
- ψ: shadow regression.

**Readouts (not used anywhere).**
- Valence v = Σ w_i Ĵ_i.
- Readiness intensity a = (1 − w_0)(1 − H(w)/log N).
- Control precedence = the pending term's share of ℓ̃.

## 3. The capability, and why the named methods cannot have it

**Claim.** Before its words exist (during his turn and in the gap), the agent's face carries information about *what it is about to say*, beyond everything either person has said or done so far, at human lead times. The words are then chosen to complete that face. In formulas: I(y_{[t_on−2 s, t_on)} ; W_next | H_t) > 0, and steering R moves face and words together, face first.

**Why each existing class has zero, structurally.**
- **Listener and dyadic face models** (REACT baselines, L2L, Seamless §4.1, Avatar Forcing): the face is f(partner streams, own audio so far), and the agent's next words W come from a separate LM called after the turn and never conditioned on the face. So W ⫫ y_pre | H, and the information is 0 (known-failures row 7).
- **LM-tag pipelines.** FurChat §3.4: "After receiving the response from the model", the expression is "triggered along with the generated speech". AffAdapt §2: affect scores are "sent just before the reply audio". The face exists only after the text exists, so during listening the information is 0. AffAdapt also reports that displays "can occasionally mismatch the verbal content" (no number).
- **Common-cause emotion engines** (EMA and FAtiMA per critique-concern-attention-novelty.md; AffAdapt's 14-d state, which is also put in the prompt, against Principle 4; the build core, where Claude's words reach only Λ_V(own) in the gates, §2.12): y = g(S) and W = LM(H) chosen by S. So I(y_pre; W | H) ≤ I(S; W | H) through a low-dimensional S. Two acts with the same affect but different content (a question and a disagreement) cannot be previewed differently. Nothing makes W complete the face.
- **Seamless §4.5.1**: an adapter reads "the hidden states of the agent speech tokens" and predicts valence, arousal and gesture tokens. Speech model "all frozen". Nothing flows back, and the paper links no listening-phase motion to the reply being planned.
- **Joint end-to-end generators** (one network that writes words and face together) could learn previews from data. They need the LM trained jointly, which a frozen subscription model rules out, and trained on human video they inherit row 1's copying.

The structural point: with a black-box LM, coherence between face and words can only come from *selection* conditioned on a face emitted earlier. This core is that construction.

**Effective dimensionality.** R lives on 128-d content with 16–24 particles. A low-dimensional version (readiness as 2–3 scalars) loses content-specific previews and content-specific commitment: test T-A(c1) below.

## 4. Closest prior work, read in the original, and the reduction

- **Da Costa, Parr, …, Friston 2020, "Active inference on discrete state-spaces: a synthesis"** (arXiv 2001.07203, §6.1–6.2, eqs. 10–12; full PDF read via text extraction).
  - Q(π) = σ(−G(π)).
  - Action u_t = argmax_u Σ_π δ_{u,π_t} Q(π).
  - Predicted states are the **Bayesian model average** s_τ = Σ_π s^π_τ Q(π).

  My display y^T = Σ w_i m_φ(e_i, ·) *is* eq. 12 applied to motor outcomes. Commitment is the evidence term F(π): one's own outcomes inform the posterior over policies.
- **Friston, Mattout & Kilner 2011, "Action understanding and active inference"** (Biol. Cybern. 104:137, PMC3491875; §§1–5 read, §6 read only to 6.1).
  - Action fulfils proprioceptive predictions (eq. 4, 13).
  - "the same generative models used to make predictions can be deployed to predict the actions of self or others". Observation lowers proprioceptive precision.
  - Inferred attractor states (the intention) are expressed "some 50–60 ms before the subsequent trajectory".

  My ρ_t is this reading.
- **Lew et al. 2023, SMC steering** (arXiv 2306.03081, read through research/mechanism/notes/lew-2023-smc-steering.md, which read it in full). With the model as proposal and an external potential, block-level reweighting needs no log-probabilities. My draft selection is a one-block case of this.
- **Domain, read:** FurChat (arXiv 2308.15214v2 §3.3–3.4, §4); AffAdapt (arXiv 2608.22702 §2–3); Seamless Interaction (arXiv 2506.22554 §4.5–4.5.1); Levinson & Torreira 2015 (the predict–prepare–release model, its Fig. 3, via the repository note).
- **Not reachable here, not read:** SAIBA/BML (Kopp et al. 2006, host blocked) and Dragan et al. 2013 on legibility (host blocked). From general knowledge only, flagged as such:
  - SAIBA fixes the communicative intent before realisation. Gesture preparation precedes the stroke, but there is no display while the intent is still undecided.
  - Legible motion is planned for a fixed goal.

  A critic should read both.

**Honest reduction.** Every part exists. The display is an active-inference model average. Commitment is policy evidence. Reading him is action understanding through one's own model. Drafts are SMC proposals, and planning during his turn is Levinson & Torreira's model. Under A the capability "displays that preview an act not yet chosen and constrain its choice" exists by construction in any active-inference agent with proprioceptive outcomes. **What survives:**
1. The policy space is open-ended text proposed by a frozen black box, so the motor prior must be learned separately (m_φ from human pre-onset faces) and joined only through weights.
2. The typing, under which the plan, and so the words, are T-only while his face reaches only onset timing.
3. The claim that, for this problem, listener expression is mostly the preview of one's own coming reply. That is testable (M2).

## 5. Face, voice, Claude, reading him, little data

- **Face:** y^T plus the executed act's onset face, then the given ceilings and ledger.
- **Voice:**
  - Now: m_φ's breath channel gives the pre-speech inhale, timed by δ.
  - Once D95 voice features are transferred: onset F0 and energy for the first 1.5 s of the act.
  - Until then: TTS defaults.
- **Claude:** only selection (≤ log K nats per turn) and the content of the transcript. The state shapes what Claude says by choosing the wording that completes the face's plan and that discharges pending acts. A fixed text for forks run on partial turns ("write what you would say next") is needed; under Q36 the operator approves it.
- **Reading him:** ρ_t, onset timing only (§2).
- **Little data:**
  - m_φ and q_pop come from about 273,700 Seamless utterances (population).
  - What is learned from living with him is the agent's *self*-model q_θ (its own acts, a few hundred a day, rank-8 adapter) and his scale calibration.
  - So most of what must be learned is about itself, not him.
- **Time scales:**
  - 0.1–2 s: preview and commitment.
  - Turn: readiness.
  - 30 s–60 min: pending latches.
  - Days: the q_θ adapter, its character.

## 6. Bottleneck and tests (held-out Seamless, test people)

**The bottleneck is not yet measured (L19). The first measurement, before anything is built:**
- **M1 (speaker preview).** At each utterance onset, a K = 8 choice: the true utterance against 7 others by the same speaker in the same conversation. Score each candidate by m_φ's log-likelihood of the face in [−1.5, 0) s, add a context-only scorer q_pop(e | H), and report the gain in accuracy and in bits per utterance.

  Controls standing for existing methods:
  - context only (listener models and common-cause engines, which have no own-word variable);
  - face window [0, 1.5] s (talking heads, where the words are known);
  - a time-shifted window from another onset of the same speaker (surrogate);
  - mouth channels dropped (articulatory preparation).
- **M2 (listener preview).** The same, with the window [−3, −0.5] s before the listener's own onset while the partner still speaks.
- **Prediction:** M1 > M2 > 0, with confidence intervals that exclude zero, largest on head yaw and pitch (nods ×1.97 and shakes ×4.15 around own yes/no words, mac-m3 facts) and on the brow.
- **Failure:** M2's interval includes 0, so there is no listener-phase claim. If M1's does too, the candidate loses its reason to exist on these data, as switch-and-hold did.

**Internal-state tests**, with the engine in the listener's seat (L7). 200 conversations run with amortised particles; 300 turn transitions also with Claude drafts.
- **T-A, preview information.** The M1/M2 statistic computed on the engine's own face against its own selected words, compared with the human value on the same turns. Prediction: within the human interval and above every control.
  - (c1) A 3-scalar readiness map gives chance on candidate sets matched for content valence.
  - (c2) A face generated only after Claude returns gives chance in the pre-return window.
- **T-B, steering.** Inject a pending act e* (a held-out disagreement embedding) at s ∈ {0, .25, .5, 1}. Prediction:
  - the display moves along m_φ(e*) and the words along e*, both monotone in s;
  - the face leads speech by 0.3–1.0 s;
  - with γ = 0, the word shift shrinks while the display shift stays the same.

  Failure: words move without the face, the face without the words, the face lags, or there is no dose response.
- **T-C, lesions.**
  - m_φ shuffled across acts: T-A at chance, with display amplitude unchanged.
  - P removed: a readied but unselected draft at turn n no longer predicts the selections at n+1…n+3 above a shuffled-turn surrogate.
  - γ = 0: preview–word contradictions rise, most when H(w) is high.
- **T-D, copy audit.** Partner swap and his face set neutral: the T display and the selected words have causal slope 0 on his face. The Δδ route's effect is visible to the ledger and stays within the ceilings.

## 7. Weak points, copy routes, rule issues

1. **Novelty under A fails** (§4). Under B it is conditional on M2.
2. **The human preview may be tiny.** Frowns are in 13 % of questions (Nota), and the speaking face is dominated by articulation. Information of a few hundredths of a bit per utterance would not justify a core.
3. **Content-carried mimicry in m_φ.** Speakers' pre-onset faces include their echo of the partner (a smile before answering a joke). m_φ(e) learns the part his words predict, and the ledger cannot see it (a T route, like L_d). Its pooled correlation with his face through his words must be reported at fit time.
4. **Self-reinforcement.**
   - q_θ learns from the agent's own acts, and commitment makes the selection follow q_θ's preview: the risk is collapse toward the agent's own habits (rumination, telephone-game attractors).
   - The mitigation, removing C from the training targets, is argued, not shown.
   - Pending acts are held by its own turns alone unless e* discharges them.
5. **His face's role is narrow:** onset timing plus the given gear. This departs from the Q22 answer ("strong expressions from words and face, through the agent's own appraisal"). That is a choice made to obey L11 and L18, and it needs the operator.
6. **Closed loops through T.** Δδ shifts when drafts are due, so his face can change which drafts exist at the deadline. The deadline is fixed by λ_θ (T only), so this route is small but not zero. Count it.
7. **Whole-face dial (L13).** The readiness mass 1 − w_0 scales every preview. It is T-typed and limited to about 2 s before onset, but pending latches up to 60 min feed it. It must be named and bounded.
8. **Cost and latency.**
   - The partial-turn forks add up to 2 calls per turn (Q37 call cap).
   - Claude's latency means previews during his turn mostly come from q_θ particles, not from drafts. The claim then rests on q_θ predicting Claude-written words, which commitment partly enforces.
9. **"Emotion as structure" is thin.** The body is energy and pending tension. Readiness is closer to intention than to feeling, and valence is a readout of a small Ĵ.
10. **Constants** (2 s preview window, 3 latch time constants, merge threshold 0.8, |Δδ| ≤ 0.6 s, fork cadence) are resource or general choices, not situation rules, but a critic should audit them under Q29.
