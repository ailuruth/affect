# Fast–slow spoken dialogue agents, 2026: how a real-time duplex model and a slower LLM share the work

**What I read (2026-11-30).** I read everything in the original, as arXiv HTML converted to text. Tables were read row by row.

1. **SALMONN-duo** (Yu, Wang, … Zhang; Tsinghua and ByteDance), arXiv:2609.34247v1 (28 Sep 2026). Read: abstract, §1–6, App. A–D, and App. E (prompts, skimmed).
2. **MoshiRAG** (Chien, Orsini, Kharitonov, Zeghidour, Livescu, Défossez; ICML 2026), arXiv:2604.12928v3. Read: abstract, §1–6, Impact statement. Of the appendix, only the WER/trigger-rate passage.
3. **RelayS2S** (Mai & Liang), arXiv:2603.23346v2. Read: abstract, §1–5, Limitations, Ethics. Not the appendices.
4. **Gander, "Multimodal Duplex Interaction Agent"** (Orantqing, Ji, Tong, … ; 22 authors), arXiv:2609.08977v3. It is built on MiniCPM-o 4.5. Read: abstract, §1–6 (the conclusion and limitation list, as far as the text ran).
5. **Realtime-Venus** (Ant Group), arXiv:2609.13814v3. It is also built on MiniCPM-o 4.5. Read: abstract, §1, §3–§6, §7.1–7.2, the FDB-v3 and delegate-benchmark results (§7.6), and §8. I skipped the video-benchmark tables.
6. **Jarvis** (Wang, Cai, Zhao, … ; 10 authors), arXiv:2610.23804v1 (16 Oct 2026). Read: abstract, §1–8, App. B (Native Gate training), and the latency paragraph of the appendix.

**Only cited:**
- DuplexOmni (2606.09186): see notes/duplexomni-2026.md.

**Seen at abstract level only, not read:**
- Mind-Paced Speaking (2510.09592);
- LTS-VoiceAgent (2601.19952);
- RUBATO (2610.14299);
- Never Stop Thinking (2609.17416);
- DuplexAgent-RSI (2610.11299);
- Qwen-Audio-Agent (2609.25195);
- StepAudio 3 Realtime (2609.14005).

**Known only through the papers above:**
- KAME (Kuroki et al., ICASSP 2026). MoshiRAG describes it as making "frequent, fixed-interval LLM calls that are agnostic to conversational context". RelayS2S describes it as "no gating between drafted and committed tokens".

**Not covered here.** Thinker–Talker in Qwen2.5-Omni (2503.20215) splits a *single* model into text and speech heads. It is not a fast–slow pair, so I did not read it for this note.

---

## SALMONN-duo (2609.34247): a learned delegation token, with labels from the fast model's own knowledge boundary and a cost-aware RL reward

**Interface**

| Item | What the paper says |
|---|---|
| System 1 | SALMONN-omni: an 8B full-duplex model on Llama-3.1-8B-Instruct. It interleaves user and assistant streams in 80 ms time blocks; the echo stream was removed. |
| System 2 | Any text agent. gpt-4o for QA; gpt-5.2 with tools for τ-Voice. |
| Fast → slow | System 2 gets "a snapshot of the context at the time of invocation". The user side is transcribed by a separate streaming ASR (gpt-realtime-whisper). System 2 "first infers the user's intent and then carries out the task". |
| Slow → fast | "The output from system 2 is fed to the frontend by inserting N tokens per time block (N=100)." That is text in the token stream. |
| Hidden states | No hidden states cross in either direction. |

**Trigger**
- System 1 "is solely responsible for deciding whether to delegate". The decision is made "at each time block when the frontend decides to start speaking".
- Two mechanisms were compared:
  - (a) a delegation head on intermediate hidden states (layer ℓ = 16, 24, 32). It was motivated by query-level uncertainty work.
  - (b) a `DELEGATE` token emitted as the first token of the response.
- The token won on accuracy without system 2 on every dataset (Tables 1 and 8). AUROC and ARA were generally higher too; on HaluEval, heads at ℓ=16 and ℓ=32 had slightly higher AUROC (0.737 and 0.741 vs 0.732) and ℓ=16 slightly higher ARA (93.8 vs 93.6). TriviaQA: Acc without system 2 68.5 vs 54.5–56.9; AUROC 0.745 vs 0.661–0.684. The authors say the token also does least harm to the model's own ability.
- **Labels are knowledge-boundary-aware.**
  - For each training question, the system-1 backbone generates 3 rollouts. Whether the target begins with `DELEGATE` depends on whether those rollouts were correct.
  - "the target depends on the observed ability of the local model to answer a question rather than on its dataset or topic alone".
  - Delegated targets get an LLM-written filler sentence, followed by a reference-grounded answer.
- **Cost-aware GRPO** comes after SFT (group 4). The QA reward order is r(direct, correct) > r(delegate, correct) > r(direct, wrong) = r(delegate, wrong), with r_del,cor ∈ {0.65, 0.8, 0.9}.
- For τ-Voice the reward combines three parts, weighted 1 / 1 / 0.5:
  - pass;
  - safety (hallucination and policy violations);
  - cost: start at 1, subtract 0.2 for each delegation in which system 2 returned information without using any tool.

**Voicing.** The fast model integrates the result in its own words. That is learned: the SFT targets are "filler + reference-conditioned answer". The model must also re-order answers when results arrive late or the user interrupts (App. C.2, Table 7).

**Numbers**

*Delegation rate vs accuracy (Table 2).*

| Benchmark | SALMONN-duo Acc | SALMONN-duo %Del | MoshiRAG %Del | VoiceChat %Del |
|---|---|---|---|---|
| Llama Questions | 79.7 | 16.3 | ≈99.9–100 | 0–8 |
| HotpotQA | 46.1 | 61.3 | ≈99.9–100 | 0–8 |
| HaluEval | 43.9 | 59.0 | ≈99.9–100 | 0–8 |

The MoshiRAG and VoiceChat ranges cover all five datasets.

*MiniCPM-o-4.5 measured alone, as a baseline (same table).*

| LlamaQ | WebQ | TriviaQA | HotpotQA | HaluEval |
|---|---|---|---|---|
| 73.3 | 61.4 | 51.3 | 20.7 | 25.6 |

*Multi-turn.* 56.2% accuracy at 61.9% delegation, against MoshiRAG's 54.3% at 95.6%.

*GRPO effect.* MultiTurn routing AUROC rises from 0.730 to 0.754 (r_del,cor = 0.8).

*Sensitivity to backend latency (δ = 1.5 / 2.0 / 2.5 s, App. D.3).* Each MoshiRAG row is LlamaQ … HaluEval at one δ.

| System | Behaviour across δ |
|---|---|
| SALMONN-duo | flat |
| MoshiRAG | LlamaQ 82.7 → 74.1 → 62.0 as δ rises |

The authors attribute the stability to putting references directly into the time blocks.

*Latency simulation.* For tasks, each backend call is drawn from U(1.5, 2.5) s; for QA, MoshiRAG's lead-segment rule is used.

*τ-Voice (Table 5).*

| Configuration | Pass@1 | %Del | Effective-delegation rate |
|---|---|---|---|
| SFT | 57.0 | 48.1 | 87.9 |
| SFT, always calling system 2 | 65.0 | 100 | 70.6 |
| GRPO + safety + cost | 64.0 | 62.7 | 85.4 |
| GPT-realtime-1.5 (reference) | 64.0 | – | – |

**Training data for the interface**
- 309k single-turn QA examples; 36.6% need system 2.
- 36k multi-turn dialogues of 10–15 turns. They were made with a user LLM, an assistant LLM and a supervisor LLM, each from a different family "to avoid shared knowledge blind spots". The supervisor judges each answer; failed answers are repaired with filler plus a reference.
- 32k τ-Voice episodes, generated with a hidden backend simulator.
- Speech by CosyVoice2 (TTS); trained with LoRA r=32 on the LLM.

**Limits**
- The backend gets ground-truth history in the main evaluation; ASR effects are only in App. D.4.
- τ-Voice was run with interruptions and backchannels disabled.
- System 1 never corrects system 2: system 2 is assumed better.
- The cost penalty is hand-shaped: −0.2 per tool-less delegation.

---

## MoshiRAG (2604.12928): a learned `<ret>` token, and a compressed reference summed into the input embeddings

**Interface**
- **Front end:**
  - Moshi 7B, with all parameters fine-tuned except the reference encoder;
  - a 1B streaming ASR with 0.5 s latency.
- **Back end:** a text-in, text-out "retrieval" system: an LLM (Gemma 3 27B by default; also GPT-4.1) or web search (Tavily).
- **Communication.** "Communication between these components is conducted entirely in text format."
- **On `<ret>`:**
  - the system waits 0.5 s for ASR;
  - it then sends both sides' transcripts (user ASR plus Moshi's own text stream) to the back end.
- **Return path.** The reference text is encoded by a frozen ARC-Encoder, which compresses it ×4. A one-layer trainable linear projection then *adds* it to the temporal transformer input, one embedding per 12.5 Hz frame over l frames: h′_i = h_i + proj(emb_ref)_{i − (i_ret + d/f_r)} (Eq. 2).
- **Reference dropout.** Each reference is dropped with p = 0.2 in training and replaced by a learnable vector.

**Trigger**
- A special text token `<ret>` predicted by Moshi itself, learned by SFT.
- Placement is from data construction: `<ret>` replaces the text token just before the first token of the "lead" portion of every RAG-enabled turn.
- So the trigger is learned, but its *labels* are structural: every knowledge-intensive scripted turn gets one. SALMONN-duo measures ≈100% delegation on knowledge QA.
- Authors' limitation: "the retrieval trigger in MoshiRAG relies entirely on training data". They propose linking it to query difficulty, or RL.
- The trigger rate falls as the user's WER rises (appendix).

**Voicing**
- Each RAG turn is split into three parts:
  - a **lead**: a coarse answer or filler such as "Let me check that for you…";
  - a **body**: reference-grounded, said in Moshi's own words;
  - an optional **tail**.
- The reference is never read aloud verbatim.

**Numbers**

*Timing.*
- Design target: retrieval delay ≤ 2 s. It must be shorter than the "end-to-end keyword delay" (E2EKD), which for existing speech LMs "often exceeds 3 s".
- Simulated delay in training: d′ ~ U(1, d_lead − 1) with probability 0.8, otherwise U(0, d_lead). In most cases this leaves ≥ 1 s of buffer before the body begins.

*Delays and compute.*
- MoshiRAG: TTFAT 0.0 s, keyword delay 3.1 s, E2EKD 3.1 s.
- Vanilla Moshi: E2EKD 2.1 s. The template adds 1 s of keyword delay.
- MoshiRAG compute: 0.37 TFLOPs/s (table unit "FLOPs/sec.").

*Accuracy, reference vs response, with Gemma 27B.*

| Benchmark | Reference | Response |
|---|---|---|
| LlamaQ | 83.0 | 80.3 |
| HaluEval | 42.0 | 36.3 |

- "about 5% higher" accuracy is lost in integration.
- With GPT-4.1 the response on HaluEval is 51.3. Vanilla Moshi scores 10.5.

*Full-Duplex-Bench v1.*
- Lower TOR than Moshi on pause and backchannel. The authors attribute this to longer knowledge turns.
- Interruption GPT score 3.75 vs 0.77.

*Math, out of domain.* Summarising the LLM reference before injection helps, because raw references are too symbolic and verbose.

**Training data**
- About 1.9M synthetic conversations, built from 474k QA-derived topics plus 5.5k expert-domain topics.
- Three Gemma-27B roles with information hiding: the user LLM sees the topic but not the references; the Moshi LLM and reference LLM see the references but not the topic.
- Three styles: basic, challenging, and distracting small talk.
- Audio by multi-channel TTS.

**Limits**
- Trigger labels are structural (see Trigger).
- Single-turn benchmarks only.
- API back ends were evaluated at a fixed 1.5 s delay.
- Integration loss of about 5 points.

---

## RelayS2S (2603.23346): the fast model opens, the slow LLM continues verbatim, and a learned verifier gates the handoff

**Interface**
- **Fast path:** a duplex speech-to-text model (streaming conformer → CNN adapter → Qwen2.5-0.5B) with one update per 160 ms. It has control tokens [SIL] / [BOC] (backchannel) / [BOS] / [STP] / [EOS].
- **Forked speculation.** On [BOS], the fast path forks:
  - a *main stream* keeps listening (barge-in → [STP]);
  - a *speculative stream*, with user-speech input zeroed, free-runs to draft a 5-word prefix.
- **Slow path:** ASR (Whisper) → LLM: Qwen 0.5B/7B, Grok-4.1-fast or GPT-4.1.
- **The handoff is entirely in text.** "both write to a shared response buffer consumed by a single streaming TTS session".
- **Slow path conditioning.** The slow LLM is conditioned on the committed prefix as a hard constraint (prefilled, or given "as already-spoken assistant context"). It is prompted to repair a bad prefix aloud ("…actually, let me correct that…").

**Trigger**
- **Slow path: no learned decision.** It is consulted on *every* [BOS]: "the slow path reuses the fast path's [BOS] decision as its trigger".
- **What is learned is the commit gate.** A verifier takes the fast model's final-layer hidden states h_t plus three calibration scalars per drafted token: entropy, chosen-token log-probability and top-2 logit margin.
  - Architecture: projection, a multiplicative gate from the scalars, attention pooling, then a sigmoid.
  - Trained on 302K prefixes, 5.9% bad. Labels came from a majority vote of 3 LLMs over (context, prefix, GPT-5.4 continuation). Validation and test labels are human.

**Voicing.** The slow model's words are spoken verbatim, in the same TTS voice. The fast model contributes only the first ~5 words, or nothing on fallback.

**Numbers**

*Latency (first-chunk latency excludes turn detection and TTS).*
- Synthetic P90: 81 ms, vs 1,006 ms for the GPT-4.1 cascade. The verifier adds about 10 ms.
- Real-voice average: 269 vs 748 ms.
- Quality: within 1.6 pp of the cascade's low-quality rate.

*Verifier.*
- AUROC 0.94 on synthetic data, 0.88 on real.
- At threshold 0.5:
  - synthetic: commits 95.0% of good prefixes, 8.1% fallback;
  - real speech: commits 81.1% of good prefixes, 29.3% fallback (bad base rate 17.5%).

*Relay margin with GPT-4.1 (prefix audio minus the slow path's time to first chunk).*

| Prefix | Stalls |
|---|---|
| 3 words | 27.5% of committed turns (P10 −0.19 s) |
| 5 words | 1.9% |
| 7 words | ≈ 0 |

*Gating vs no gating.* Ungated commitment (the KAME regime) raises the low-quality rate by 5.7 pp from 3 to 7 words. With the gate, the low-quality rate stays within a 1.1 pp band across prefix lengths.

*Repair.* When the committed prefix was non-sensible (5.4% of commits), the slow path recovers in 63.2% of cases.

**Training data**
- 194K conversations, 2,437 h:
  - synthetic, made with CosyVoice2;
  - real user audio (GigaSpeech, Common Voice, Switchboard) paired with GPT-5.4 replies.
- Backchannels, interruptions and pauses were injected.

**Limits** (stated by the authors)
- Stalls with API LLMs.
- No user study.
- English only.
- The prefix-length budget depends on the language.
- The slow LLM is called on every turn; there is no budget logic.

---

## Gander (2609.08977): MiniCPM-o 4.5 fine-tuned as the "Cerebellum", task tool-calls to a training-free "Brain"

**Interface**
- **Front cerebellum:** MiniCPM-o 4.5, fine-tuned. It processes 1-s chunks, each holding [audio + visual tokens | one control token (listen / speak / interrupt) | N text tokens].
- **Context:** a 128-chunk sliding window, about 2 min.
- **Back brain:** Codex or Claude Code, "requires no additional task specific training". Experiments used Codex driven by GPT-5.6.
- **Fast → slow:** "the transcribed text of the audio query together with the relevant final frames of the input video".
- **Runtime binding.** The runtime binds task operations "to the final user turn confirmed at the transport layer ... rather than tool parameters independently generated by the front cerebellum".
- **Slow → fast:**
  - a `share` interface returns "verified important findings, intermediate progress, or corrective information";
  - the back brain also has `context_fetch` and `memory_search`.
  - I did not find the exact token format by which returns enter the chunk stream.

**Trigger**
- The cerebellum emits structured tool calls inside special tokens:
  - `task_start`;
  - `task_send` (main / fork);
  - `task_resolve` (cancel / allow_once / allow_session / deny).
- These are learned by SFT on 320.2K audio-agentic, 36K multimodal-agentic and 3.4K tool-reasoning trajectories. The trajectories were synthesised from hierarchically sampled task seeds by DeepSeek-V4-Pro.
- **An optional "coordinator mode"** inserts a separate control-plane model that sets reasoning intensity and delivery policy. Its output is validated by a deterministic gateway.

**Voicing**
- The cerebellum "is also responsible for summarizing the results returned by the back brain and generating the final response". The response is optimised for spoken delivery: a paraphrase.
- Whether to summarise intermediate states or final results is "a data scaling design choice".

**Numbers**

*Full-Duplex-Bench v3, 100 scenarios.*

| Metric | Gander | Back brain alone, from the transcript | GPT-Realtime |
|---|---|---|---|
| Pass@1 | 0.400 | 0.520 | 0.600 |
| Take-turn | 100 | – | – |
| Interrupt | 8.0% (best) | – | – |
| Filler | 51.6% (worst-but-one) | – | – |
| RespQual | 0.490 | 0.740 | – |

The authors name "delegation training and the speech delivery path" as the gap.

*SpokenQA.* LlamaQ 75.6, WebQ 59.3. "The back brain ... was never invoked on any of the 2,052 samples."

*Regression from MiniCPM-o 4.5 after interaction fine-tuning.*

| Benchmark | MiniCPM-o 4.5 | Gander |
|---|---|---|
| WorldSense | 55.70 | 49.62 |
| Daily-Omni | 80.20 | 78.53 |

The vision tower was frozen.

**Training data.** 2.7M examples. Agentic data are 13.3% of the total.

**Limits** (stated by the authors)
- "agent invocation and conversational behavior remain sensitive to training data distribution".
- No RL or on-policy distillation yet.
- "The current design primarily relies on ASR derived signals for communication between the two components"; richer bidirectional communication is called future work.

**Cross-check.** Jarvis, with the same DeepSeek backend under its own protocol, reports Gander passing 5 of 100 FDB-v3 recordings. The protocols differ.

---

## Realtime-Venus (2609.13814): MiniCPM-o 4.5 with `<delegate>` / `<backend>` spans on one causal timeline; the slow side writes the wording

**Interface**
- **Frontends.** Two 9B frontends adapted from MiniCPM-o 4.5: Omni and Audio.
- **Training.** "Only the Thinker is updated." The acoustic decoder is fixed.
- **New tokens.** Four control tokens were added to the tokenizer, the embeddings and the LM head: `<delegate>`, `</delegate>`, `<backend>`, `</backend>`.
- **Serialization per 1-s unit:** `<unit> V A [<backend> T </backend>] → <|listen|> | <|speak|> T … [<delegate> T </delegate>] <|chunk_eos|> <|turn_eos|> </unit>`.
- **Fast → slow.** The delegate span is "a self-contained natural-language task" written by the frontend. It is hidden from speech and display. The host "captures the context available at the request boundary" (an evidence snapshot) and enforces at most one work item per request.
- **Slow → fast.**
  - The harness "polishes the result into a reply for spoken delivery" and wraps it in a `<backend>` span.
  - The span is inserted at a chunk boundary "as external context rather than a prediction target".
  - Results carry a freshness deadline; a stale result is excluded.

**Trigger**
- In-stream tokens learned by SFT: the `<delegate>` span after `<|speak|>`.
- Data: 95k omni plus 90k audio "delegate–backend–restate" samples, out of 2.8M (delegation is about 6%).
- Trajectories come from LLM-planned scenarios. Delegation targets follow a design policy: "Simple or latency-sensitive conversational acts remain with the frontend… external information or executable actions are routed to tools".

**Voicing.** Verbatim. "The frontend chooses when to speak the prepared text…; the harness determines its content and wording." It is spoken through the native Talker.

**Numbers**

*Delegation routing (in-house delegate benchmark).*

| Frontend | Overall routing | Recall on external-capability requests | Specificity on routine requests |
|---|---|---|---|
| Audio | 68.89 | 92.22 | 39.44 |
| Omni | 75.93 | 68.33 | 84.44 |

So the Audio frontend over-delegates routine requests, and Omni misses external ones.

*FDB-v3 (Audio).* Tool F1 82.0, ArgAcc 52.2, Pass@1 42.0.

*FDB v1.5 (Audio).* Responds to 75% of interruptions; continues through 97% of backchannels, 88% of other-directed speech and 86% of background speech.

*Text pacing.* Text emission is matched to playback by n_k = argmin_n |τ_{k−1} + D(Y_{k,1:n}) − t_k|.

**Limits**
- Delegate execution and integration were not evaluated on the delegate benchmark: "require additional evaluation".
- 1-s chunks are too coarse for brief events (future work).

---

## Jarvis (2610.23804): a learned gate on the fast model's native tokens, then a typed decision model; code enforces task versions

**Interface**
- **Fast brain:** Realtime-Venus-Audio, "following the Omni-Flow design of MiniCPM-o 4.5". It runs the Qwen3-8B Thinker and Talker with frozen weights.
- **Turn binding (fast → slow).**
  - On DELEGATE, the runtime records the *audio sample* of the decision.
  - It attaches the most recent final transcript from a separate ASR (Qwen3-ASR-1.7B) that started before that sample.
  - So "the slow brain works from the transcript of what the user actually said rather than from text the front model generated".
- **Slow side:**
  - JEV, a typed judgment model;
  - a versioned Task Ledger;
  - up to 3 asynchronous DeepSeek-V4-Flash workers;
  - memory;
  - Delivery.
- **Voicing:**
  - "Spoken results are voiced by the front model's own Talker through its private backend channel". The worker's text is spoken as written.
  - DELIVERED requires a playback receipt for the full answer in the current "generation epoch". Stopping speech opens a new epoch; it does not cancel the task.

**Trigger: the "Native Gate", learned**
- **Policy.** A three-way policy is read from two native positions: P(<|listen|>) vs P(<|speak|>), then `<delegate>` vs any public first token.
  - π(DIRECT) = P(speak) · Σ_{w ∈ public} P(w | speak);
  - π(DELEGATE) = P(speak) · P(<delegate> | speak).
  - Action fires only at ≥ 0.8; otherwise LISTEN.
- **Training.** Only a LoRA is trained: rank 8 on the Thinker's q, v and o; 6.19M parameters, about 0.07%.
  - It is active only in a separate routing forward pass "that builds its own prefix instead of sharing the key-value cache of the speech pass". The voice is produced "by exactly the released weights".
  - GRPO with G = 8: reward +2 for a correct action, −1 for a wrong one; KL β = 0.03 to the stage start; entropy λ = 0.002. No token-level supervised loss.
  - "Because the reward is on the branch and not on a token, the optimizer raises the chance of answering directly without teaching the model how to begin its answers."
- **Training data.** 264 authored bilingual scenarios, synthesised with Qwen3-TTS.
  - Each scenario is cut into causal prefixes. Prefixes before the request is complete are labelled LISTEN; the rest carry a label "from a written rubric".
  - Four-stage curriculum, including telephony and conversational requests.
- **Result.** 98.8% of first admissions correct on held-out families (162 of 164). Median firing is 0.16 s after the end of the request (dev).
- **JEV.** After admission, JEV chooses among runtime-built options, such as REFINE:snacks:1, by Choice, Yes/No ("Noul") and Score questions.
  - It does nothing below θ = 0.8.
  - Median decision time 0.81 s per admitted turn; 0.30 s per request on the test set.
  - The general LLM controllers (DeepSeek-V4-Flash, Gemini-3.5-Flash) never decided correctly within 1 s.

**Numbers**

*Same front model and backend, only the harness swapped against Qwen Audio Agent (QAA).*

| Measure | Jarvis | QAA |
|---|---|---|
| τ-Voice tasks solved | 192 / 278 | 29 / 278 |
| FDB-v3 audible response | 97 / 100 | 68 / 100 |

*Published comparison.*
- FDB-v3 Pass@1: 0.69, vs GPT-Realtime 0.60. Jarvis interrupts in 7% of recordings.
- τ-Voice macro: 69.2%.

*Race suite.* With all ledger checks, 240/240 consistent runs. Removing the result-validity check gives 72 runs of stale audio.

*On MiniCPM-o 4.5 itself.*
- The harness ran there too, but "MiniCPM-o 4.5 has no native function head, so a neutral controller admits requests after the final transcript". **The learned gate was not used on MiniCPM-o.**
- Median speech onset 3.1 s after the end of an FDB-v3 request (QAA 3.5 s).

*Omni gate (SCENE action).* 75/96 correct, against 30 for the frozen control head.

**Limits**
- The gate's labels are a hand-written rubric applied to authored scenarios.
- The extra routing forward pass per 1-s unit is a compute cost.
- Coordination correctness rests on code invariants. The authors' principle is "models judge, code enforces".
- No result in the paper isolates the gate on a stock MiniCPM-o.

---

## For the Claude–layer division of labour

Context: the layer is MiniCPM-o 4.5 in llama.cpp-omni with 1-s units, coupling by hidden-state read/write or runtime LoRA (D155). Claude is text-only, has no logits, about 450 calls/day, and takes seconds. Requirements: learned, not rules (K12); Claude never reads the state (Principle 4; F3/F3′).

**1. Trigger forms in use (who decides to consult the slow model).**

| Form | Papers | How learned |
|---|---|---|
| (a) In-stream special token, SFT on scripted dialogues | MoshiRAG `<ret>`; Venus `<delegate>`; Gander `task_start`; DuplexOmni `[THINK]` | Labels come from how the data were scripted: structural position, or an LLM planner's policy |
| (b) Same token, labels from the fast model's own measured failure, then RL with an explicit per-call cost | SALMONN-duo | The only paper whose labels are not a designer's or LLM's notion of "needs help". The token beat a hidden-state head on accuracy on every dataset; on AUROC and ARA it was mostly, not always, better |
| (c) Separate learned gate on the fast model's native control tokens | Jarvis (GRPO, routing-pass-only LoRA, frozen speech weights) | Rubric-labelled prefixes |
| (d) Learned commit verifier | RelayS2S (hidden states + entropy / logprob / margin) | Here the slow model is called on every turn; only the use of the fast draft is gated |
| (e) Rules | RelayS2S (always on [BOS]); KAME, as described by others (fixed interval); Jarvis on MiniCPM-o (neutral controller after final transcript) | — |

**2. Interface forms in use (what crosses).**
- **Fast → slow** is text in every paper:
  - ASR transcript, plus the fast model's own text (MoshiRAG);
  - a context snapshot (SALMONN-duo);
  - a front-written task description (Venus, Gander);
  - the user's own ASR transcript bound to the decision's audio sample (Jarvis);
  - video frames in addition (Gander).
- **No paper sends hidden states or KV to the slow model.** Gander lists text-only communication as a limitation.
- **Slow → fast** comes in four forms:
  - (i) text inserted at unit boundaries as non-target context: SALMONN-duo, Venus `<backend>`, DuplexOmni `<…>`;
  - (ii) an encoded text reference *summed into the input embeddings* over frames: MoshiRAG, via ARC-Encoder and a linear projection. That is a soft write, not tokens;
  - (iii) the slow model's text spoken verbatim, the fast model only choosing timing: Venus, Jarvis;
  - (iv) the slow model continuing the fast model's committed prefix: RelayS2S.

**3. Which satisfy "Claude never reads the state".**
- All six do, in the narrow sense: the slow side sees text only.
- Under F3′ the question is *which text*. The cleanest form is Jarvis's binding: Claude gets the **user's** ASR transcript at the decision instant, plus the layer's already-spoken words. Those words are the words F3′ already bounds.
- Front-written private task descriptions (Venus `<delegate>` spans, Gander task text, DuplexOmni thinking requests) are an **extra, unspoken text stream** from layer to Claude. F3′ does not currently count it.
- If adopted, the delegate span is generated after a control token. Route H's bias would have to exclude it, or its KL would have to be added to the per-turn bound.
- The **binary delegate decision itself** is also a state-dependent channel: Claude learns *that* it was called. It must either be kept route-P-only, i.e. not in route H's bias set, or be counted. The same holds for the Jarvis-style gate if it reads a state-coupled forward pass.

**4. Which satisfy "learned, not rules".**
- **Strongest: SALMONN-duo's recipe.**
  - Its labels are measured: whether *this* layer answers correctly in k rollouts, using MiniCPM-o's own measured knowledge boundary (its SpokenQA numbers are in SALMONN-duo Table 2).
  - Its RL reward carries a call cost. That cost maps directly onto the 450-calls/day budget as a learned trade-off rather than a cap rule.
  - Caveats: the reward ordering and the 0.2 penalty are designer-set. And it needs a fine-tune of the layer, so per F9 that fine-tune comes first and the M5 Jacobians are re-measured.
- **Best fit to D155's runtime constraints: Jarvis's gate.**
  - A runtime LoRA, active only in a routing pass, with speech weights and the speech KV untouched.
  - But: its labels come from a hand-written rubric. It needs a second forward pass per unit, which is a feasibility problem on an M1 under F5. And its authors did not run it on MiniCPM-o 4.5, which lacks a `<delegate>` token. Venus and Gander added one by updating the Thinker.
- **What the two combine to.** A gate trained by GRPO on the layer's native listen/speak positions, with SALMONN-duo-style labels (own-correctness) and a cost term, inside a routing-only LoRA, would meet "learned" more fully than either paper. That combination is my inference; neither paper tested it.
- **Not acceptable as is:** always-call (RelayS2S, MoshiRAG's ≈100%), fixed-interval calls (KAME, as described by others), and transcript-final controllers (Jarvis on MiniCPM-o). These are rules, and at seconds-per-call they would also break the budget.

**5. Voicing, and latency for a seconds-scale Claude.**
- **Paraphrase by the layer** (SALMONN-duo, MoshiRAG, Gander, DuplexOmni):
  - lets the coupled state shape the delivery;
  - costs content fidelity: MoshiRAG loses about 5 points from reference to response, and SALMONN-duo's answer–reference agreement is 93–99%.
- **Verbatim** (Venus, Jarvis, RelayS2S):
  - keeps Claude's wording;
  - leaves only timing to the layer.
- **Latency budget, from MoshiRAG and RelayS2S.** Every paper hides the slow model's delay behind a fast-model lead: a filler or coarse answer, or a prefix of about 2 s for 5 English words.
- **The training recipe these suggest.** Train the lead with delays sampled from the slow model's measured latency distribution: MoshiRAG's Eq. 3, SALMONN-duo App. B. For Claude, the distribution must be measured.
- **What happens when the lead is too short.** RelayS2S's 27.5% stall rate with a 3-word prefix on an API model is the failure to expect.
- **The engine's own fast loop.** In the engine, any sub-second filler or backchannel during the wait remains the engine's own fast loop's job (F4), not the layer's.

**6. Interface training data, for F9.** Two concrete recipes exist:
- MoshiRAG's three LLMs with information hiding (user / assistant / reference);
- SALMONN-duo's user / assistant / supervisor from different model families, with reference-guided repair.

In both, Claude would play the reference/supervisor role, writing fragments over Seamless transcripts. That needs the transcripts on the cloud under the amendment F9 already names.
