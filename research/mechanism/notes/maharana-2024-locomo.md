# Maharana, Lee, Tulyakov, Bansal, Barbieri & Fang 2024: "Evaluating Very Long-Term Conversational Memory of LLM Agents" (LoCoMo) (read in the original, 2026-12-01)

Citation: A. Maharana, D.-H. Lee, S. Tulyakov, M. Bansal, F. Barbieri, Y. Fang. "Evaluating Very Long-Term Conversational Memory of LLM Agents." ACL 2024. arXiv:2402.17753v1 (27 Feb 2024). https://arxiv.org/abs/2402.17753. The ACL venue is from memory; the PDF read is the arXiv v1.

What I read: the arXiv v1 PDF, text-extracted (raw and layout). I read the abstract, §1, §3 (persona, temporal event graph, virtual-agent architecture, human editing), §4 (the three tasks and their metrics), §5 (setup), the §6.1 text, Table 2 (QA F1) and Table 5 (statistics). Not read: the event-summary and multimodal result tables in detail, or the appendix prompts beyond Fig. 8.

## What it is / protocol (exact)
- **Data generation:**
  - Two LLM agents (gpt-3.5-turbo), each with a persona statement expanded from MSC and a **temporal event graph G** of causally linked life events spanning months. They converse over many sessions on dated timestamps.
  - Agents use a generative-agent memory: a session summary w_k is stored in short-term memory, and each turn becomes an "observation" in long-term memory. A response in session k+1 is conditioned on the summary, retrieved observations, the current session, the persona, and the events of G that fall between the two session dates: {e ∈ G | t_sk < t_ei < t_sk+1}.
  - Agents share images (web-searched from captions) and react to them (BLIP-2 captions).
  - **Human annotators** then fix long-range inconsistencies and image grounding. "annotators edited nearly 15% of the dialog turns and removed or substituted approx. 19% images".
- **Statistics (Table 5):**
  - 50 conversations, 19.3 sessions on average (abstract: "up to 35 sessions"), 15.8 turns per session, ~9.2K tokens per conversation (abstract: "300 turns and 9K tokens on avg.").
  - 24.2 ground-truth events per conversation; 32.3 images per conversation.
- **Task 1, QA (7,512 questions):**
  - Categories: single-hop (2,705; 36%, "answers based on a single session"), multi-hop (1,104; 14.6%, "synthesizing information from multiple different sessions"), temporal reasoning (1,547; 20.6%), open-domain knowledge (285; 3.9%, needs world knowledge plus speaker info), adversarial (1,871; 24.9%, "designed to trick the agent ... expectation that the agent will correctly identify them as unanswerable").
  - Metric: **F1 (partial match) after normalisation**. Answers are taken verbatim from the conversation where possible.
  - Each QA item is annotated with evidence turn IDs, so **retrieval recall@k** is reported for RAG systems.
- **Task 2, event summarisation:** summarise a speaker's events within a time window and compare with G. Scored with **FactScore**: atomic-fact precision (summary facts found in G), recall (G facts covered) and F1. ROUGE is also reported, but the authors argue lexical metrics miss factuality.
- **Task 3, multimodal dialogue generation:** predict the next (image-bearing) turn and score its alignment with ground truth by MMRelevance plus NLG metrics. This tests "whether conversational agents can sustain a coherent persona and a continuous narrative over time".
- Systems tested:
  - Base LLMs with truncated context.
  - Long-context gpt-3.5-turbo-16K.
  - RAG with the DRAGON retriever over raw dialogue, observations or session summaries, with gpt-3.5-turbo-16k as reader.
  - Incremental summarisation for Task 2.

## Results and conditions
- **QA F1 (Table 2):**
  - **Human 87.9 overall** (single-hop 95.1, multi-hop 85.8, temporal 92.6, open-domain 75.4, adversarial 89.4).
  - Best base model: GPT-4-turbo (4K), 32.1 (the text says 32.4), with adversarial 70.2 but temporal 10.4.
  - gpt-3.5-turbo-16K: 37.8 overall at 16K, but **adversarial collapses to 2.1** as context grows, from 13.1 at 4K. "LLMs can be easily misled into generating hallucinations when they are subjected to long contexts".
- RAG over observations helps (~5% for gpt-3.5-turbo). Summaries give high recall but little QA gain because of "loss of information during the conversion of dialogs to summaries". **Temporal reasoning and open-domain questions are hardest.** Models also misassign events to the wrong speaker.
- Conditions: the dialogues are LLM-generated and human-edited, not natural. The time span is simulated through session dates.

## Relevance to the internal-state design
- **What transfers to a non-language affective state model (our protocol proposal):**
  - LoCoMo's construction (a persona plus a temporal event graph that drives sessions over months, with dated sessions) is a template for *synthetic* weeks-to-months test lives.
  - Seamless sessions are minutes long and, per participant, few. A "life" of a target person can be assembled by ordering their sessions, or by composing sessions from matched persons, and assigning dates.
  - An event graph then defines *what the agent should have learned*: e.g. "after day 12 the person is grieving" or "topic X reliably upsets them".
- **Map the five QA categories onto probes of the latent state rather than text QA:**
  - single-hop → can a probe recover a salient affective event from one earlier session;
  - multi-hop → aggregated regularities across sessions ("what usually calms them");
  - temporal → when or in what order states occurred (decodable time-since-event);
  - adversarial/unanswerable → calibrated uncertainty about never-seen contexts (the state model should not confabulate a learned response for a situation it never lived).
  - Report each category separately, as LoCoMo does. The aggregate hides the temporal and adversarial failures.
- **The adversarial-collapse finding is a warning for unbounded memories.** More stored context increased confident wrong answers. For a learning-by-living state model, the analogue is over-generalisation from accumulated fast weights. Adversarial probes should be part of the forgetting/stability test suite.
- **Evidence-ID annotation → retrieval recall:** if the design keeps an episodic buffer for nightly replay, annotate which stored episodes carry the evidence. Report recall@k of the replay selector, so failure can be located (storage vs consolidation vs readout), as LoCoMo separates retrieval from reading.
- **Limits:** text-only memory (images replaced by captions) and no affect labels. Only the protocol structure transfers, not the data.

## Sources
- arXiv:2402.17753v1 PDF, https://arxiv.org/pdf/2402.17753 (downloaded and read 2026-12-01).
