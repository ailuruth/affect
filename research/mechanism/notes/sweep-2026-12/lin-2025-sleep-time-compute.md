# Lin, Snell et al. 2025: "Sleep-time Compute: Beyond Inference Scaling at Test-time"
Citation: Kevin Lin, Charlie Snell, Yu Wang, Charles Packer, Sarah Wooders, Ion Stoica, Joseph E. Gonzalez (Letta; UC Berkeley). "Sleep-time Compute: Beyond Inference Scaling at Test-time." arXiv:2504.13171, submitted 2025-04-17. Code: github.com/letta-ai/sleep-time-compute. Link: https://arxiv.org/abs/2504.13171
Read: arXiv HTML: abstract, §1, §3 (formalism), §4 (datasets, models), the query-predictability analysis (§5.4), §7 (discussion and limitations). Result figures read only through the text's summaries; the SWE case study was not read.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
In stateful applications (a conversation history, a codebase, a document) the context is available *before* the user's next question. Instead of idling, the model can spend compute in the gap ("sleep time") thinking about the context: anticipating likely questions, deriving intermediate results, and rewriting the context into an enriched version. When the question arrives, the model answers from the enriched context with a much smaller reasoning budget. The work done in sleep is shared across all later questions about the same context. Nothing is learned in the weights: the "memory" is a re-written natural-language context. The benefit depends on how predictable the questions are from the context.

## Core equations
The paper's formalism (no learned parameters):
$$\text{test-time only: } T_B(q,c)\rightarrow a;\qquad \text{sleep-time: } S(c)\rightarrow c',\quad T_b(q,c')\rightarrow a,\quad b\ll B$$
- $c$: pre-existing context; $q$: user query (arrives later); $a$: answer; $T_B$: a test-time-compute method (chain of thought, best-of-N) with budget $B$; $S$: a sleep-time procedure (here: prompt the model to draw inferences and rewrite $c$); $c'$: re-represented context, reusable across queries $q_1,\dots,q_N$.

Amortisation (implied by the setup): total cost for $N$ queries ≈ $\mathrm{cost}(S)+N\cdot\mathrm{cost}(T_b)$ instead of $N\cdot\mathrm{cost}(T_B)$.

Predictability score used in the analysis: $\log p_{\text{Llama2-70B}}(q\mid c)$ (log-probability of the question given the context under a base model).

## What it can do that earlier methods could not
- About 5× less test-time compute for the same accuracy on Stateful GSM-Symbolic and Stateful AIME (problems split into context and question). Scaling sleep-time compute raises accuracy by up to 13% (GSM-Symbolic) and 18% (AIME) at a fixed test-time budget.
- Multi-Query GSM-Symbolic (several questions per context): 2.5× lower average cost per query.
- The gain from sleep-time compute grows with how predictable the query is from the context. Unpredictable queries gain little, so test-time reasoning should be kept for them.
- Earlier test-time scaling (o1-style reasoning, best-of-N) treats every query as stateless and repeats the context reasoning per query.

## Compute at inference
- The sleep phase is ordinary LLM generation (any size of budget), run offline. The answer phase is a short generation with $c'$ in context. No gradients, no weight updates. The state is text ($c'$), so it grows with the context.
- Models used were API models (GPT-4o/-mini, o1, o3-mini, Claude 3.7 Sonnet, DeepSeek-R1); no on-device numbers.

## Relevance here
- Learning by living, offline phase: gives an idle-time scheduling principle for the agent. Between encounters, spend compute re-representing the day (what the partner seemed to feel, what they will likely bring up), so face-to-face responses can be fast. That suits a 10 Hz loop on one Mac where heavy reasoning cannot run live.
- The "predictability of the next query" criterion is a natural allocator: spend sleep compute on aspects of the partner that the agent can predict, and keep live compute for surprises.
- The sleep phase could write to weights rather than text (SEAL self-edits, Doc-to-LoRA adapters), making this a consolidation stage. The paper itself stays in token space.
- Caveat: benchmarks are math problems artificially split into context and question, not conversations. Gains for open-ended social prediction are untested.
