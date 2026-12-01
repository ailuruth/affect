# Wu, Wang, Yu, Zhang, Chang & Yu 2025: "LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory" (read in the original, 2026-12-01)

Citation: D. Wu, H. Wang, W. Yu, Y. Zhang, K.-W. Chang, D. Yu. "LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory." ICLR 2025. arXiv:2410.10813v2 (4 Mar 2025). https://arxiv.org/abs/2410.10813. Code and data: github.com/xiaowu0162/LongMemEval.

What I read: the arXiv v2 PDF, text-extracted (raw and layout). I read the abstract, §1, §3.1 (formulation), §3.2 (abilities, question types, curation, history compilation), §3.3 (metrics), the pilot study (Fig. 3 values) and the Fig. 9 statistics caption. Skimmed: §4–5 (the indexing/retrieval/reading framework and its optimisations). Not read: the full appendices beyond the attribute ontology mention and the judge-agreement paragraph.

## What it is / protocol (exact)
- **Instance (§3.1):** a 4-tuple (S, q, t_q, a). S = [(t_1, S_1), …, (t_N, S_N)] is a timestamp-ordered list of multi-turn user–assistant sessions. "During test time, S is provided to the system one by one." Then question q is asked at t_q > t_N. a is a short answer or a rubric.
- **Five abilities:**
  - Information Extraction (IE);
  - Multi-Session Reasoning (MR);
  - **Knowledge Updates (KU)**: "recognize the changes in the user's personal information and update the knowledge of the user dynamically over time";
  - Temporal Reasoning (TR): explicit time mentions *and* timestamp metadata;
  - **Abstention (ABS)**: "identify questions seeking unknown information ... and answer 'I don't know'".
- **Seven question types:**
  - single-session-user;
  - single-session-assistant;
  - single-session-preference ("utilize the user information to generate a personalized response", rubric-graded);
  - multi-session;
  - knowledge-update;
  - temporal-reasoning;
  - plus 30 abstention items made by turning other types into "false premise" questions.
  - **500 questions in total.**
- **Curation:**
  - A human-built ontology of 164 user attributes in five categories.
  - LLM-proposed seed QAs, which human experts filter and rewrite.
  - Answers are decomposed into evidence statements with optional timestamps.
  - Each statement is embedded *indirectly* in a task-oriented self-chat **evidence session** (e.g. car insurance questions revealing a new car).
  - Sessions are manually screened, with evidence positions annotated and timestamps added by hand.
  - "Most questions require evidence from multiple sessions (up to six)."
- **History compilation (needle-in-a-haystack style):** evidence sessions are inserted among unrelated sessions (simulated self-chats on non-conflicting attributes, plus ShareGPT/UltraChat), all with plausible timestamps. Length is freely configurable. Standard settings:
  - **LongMemEval_S ≈ 115k tokens/question**;
  - **LongMemEval_M = 500 sessions ≈ 1.5M tokens**;
  - an Oracle setting with evidence sessions only.
- **Metrics:**
  - QA correctness judged by prompt-engineered **gpt-4o-2024-08-06**, ">97% agreement with human experts".
  - Where the system exposes retrieval, **Recall@k and NDCG@k** against the annotated evidence locations.
- **Memory design framework (§4):** indexing, retrieval, reading. Proposed optimisations: session decomposition for value granularity, fact-augmented key expansion, time-aware query expansion. These gave +9.4% recall@k and +5.4% QA accuracy (abstract/intro).

## Results and conditions
- **Online commercial assistants (97 questions, 3–6 sessions, human-driven turn by turn):**
  - Offline reading with GPT-4o scores 0.918.
  - **ChatGPT (GPT-4o) 0.577 and Coze (GPT-4o) 0.330**: the paper's "37% and 64% performance drop".
  - ChatGPT "tended to overwrite crucial information as the chat continues". Coze "often failed to record indirectly provided user information".
- **Long-context LLMs, Oracle → S (no chain-of-note):**
  - GPT-4o 0.870 → 0.606 (−30.3%);
  - Llama 3.1 70B 0.744 → 0.334 (−55.1%);
  - Llama 3.1 8B 0.710 → 0.454;
  - Phi-3 14B 0.702 → 0.380;
  - Phi-3.5-mini 0.660 → 0.342.
  - With chain-of-note: GPT-4o 0.924 → 0.640.
  - Overall a "30% to 60% performance decline".
- Evaluations were run in August 2024.

## Relevance to the internal-state design
- **Knowledge Update is the ability most specific to learning by living with one person,** and LoCoMo does not test it separately. People change: a new job, a breakup, a different mood baseline. A state model that consolidates must *overwrite* stale person-knowledge while keeping the rest. That conflicts directly with naive anti-forgetting (EWC-style anchoring holds the old value).
  - **Our protocol proposal:** in the sequenced-sessions life, plant a change at day d (the person's typical reaction to X flips). Measure (a) post-change next-session performance on X-contexts (update speed) and (b) retention on unrelated contexts (selectivity). Score with KU questions/probes asked at later t_q. Report KU separately from BWT, because good KU *requires* negative backward transfer on the stale fact.
- **"Overwrite" vs "failed to record" are the two failure modes the paper observed.** They correspond to too-high plasticity (ChatGPT) and too-low plasticity or gating (Coze), the two horns of the stability–plasticity trade-off. The two should be measured separately: retention probes for overwrite, first-exposure probes for failure to record.
- **Indirect evidence:** facts are revealed incidentally, not stated. For an affect agent, most person-knowledge arrives implicitly in face and voice. Test items should come from implicit cues, not explicit statements.
- **Abstention → calibration:** for a state model, "I don't know" is a high-uncertainty state for contexts never lived. This is testable as calibration (e.g. expected calibration error) of the model's predictive distribution on held-out novel contexts.
- **Configurable haystack length:** the same planted-evidence lives can be padded with more filler sessions to sweep "weeks" vs "months" at a fixed evidence set. This gives a retention-vs-elapsed-time curve, the right figure for a weeks-to-months claim.
- **Separate storage from use:** Oracle vs full-history (S) isolates memory management from reasoning. For us: an Oracle condition (state model given only the evidence sessions, then probed) vs the full life. The gap is the cost of living through interference.
- **Limits:** text-only, LLM-judged, user facts rather than affect, and only "single user per question". There are no learned weights inside the memory, since all tested systems are retrieval/context systems. The benchmark structure transfers; the data does not.

## Sources
- arXiv:2410.10813v2 PDF, https://arxiv.org/pdf/2410.10813 (downloaded and read 2026-12-01).
