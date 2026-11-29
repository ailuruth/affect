# Hendel, Geva & Globerson 2023: in-context learning creates task vectors

Hendel, R., Geva, M. & Globerson, A. "In-Context Learning Creates Task Vectors." arXiv:2310.15916, v1 (24 Oct 2023); Findings of EMNLP 2023. https://arxiv.org/abs/2310.15916

**What I read (2026-11-29):** the whole v1 PDF as extracted text, including the appendix (Tables 4–7, Figures 6–9 captions). Figures 3–5 and 7–9 were read only through captions and surrounding text. The number of demonstrations per prompt is not stated in the parts of the text I could extract; I do not report it.

## The exact object

- **Decomposition** T([S, x]) = f(x; A(S)): a "learning algorithm" A maps the demonstrations S to a query-independent vector θ(S); a "rule application" f maps the query to the output using θ, without direct access to S. Hypothesis class H = {f(·; θ) | θ}.
- **Implementation:** run the model on S plus a *dummy* query x′ and take the hidden state of the final "→" token after layer L as θ. Then run the model only on [x, →] and patch θ in at layer L at the "→" position.
- **Tasks:** 18 single-token-output tasks in 4 categories (algorithmic: list first/last, next/previous letter, case; translation: fr/es↔en; linguistic: gerund, past, plural, antonyms; knowledge: capital, language, continent, religion). Models: LLaMA 7B/13B/30B, GPT-J 6B, Pythia 2.8B/6.9B/12B.

## Key results with numbers

- **One intermediate layer works for all models:** accuracy vs L peaks at a similar intermediate layer regardless of size (Fig. 3, 7).
- **The patched single vector keeps ~80–90% of ICL accuracy;** no-demonstration baseline reaches 10–20% (Fig. 4; per-task values in Table 6, whose columns did not survive text extraction cleanly enough for me to quote single cells).
- **Task vectors cluster by task** (t-SNE of 50 vectors per task from different S and x′, LLaMA 7B) and are closer within task than across (Fig. 8): θ is stable across which demonstrations are used.
- **The vector dominates the demonstrations (Table 2):** giving demonstrations of task A but injecting θ from task B yields task-B accuracy 0.77–0.95 (e.g. next letter ← previous-letter demonstrations 0.77; list last ← list first 0.78; present→past ← to-gerund 0.95). The last token mostly uses θ, not S directly.
- **θ projects onto task words never in the context:** for fr→en, "English", "translate", "equivalent"; for country→capital, "capital", "administrative", city names (Table 3, 7).

## What it offers for coupling a continuous state to Claude, text in / text out

- **What retrieved snippets do inside the model, to first order:** they are compressed into one vector at a middle layer, and that vector, not the snippets themselves, modulates the rest of the forward pass. This is the mechanistic counterpart of Xie et al.'s posterior over concepts (xie-2021-icl-bayesian.md), and it makes context composition an indirect way of writing a soft-prompt-like vector into Claude (cf. li-2021-lester-2021-soft-prompts.md), except that the engine cannot write θ directly; it can only choose S.
- **Consequence for the state map:** the image of "choose S" is a set of points θ(S) in a space that clusters by what S demonstrates. Different S with the same "register" land near each other (within-task distances small). So the effective dimension of the retrieval channel is the number of distinguishable clusters the chosen episodes can produce, not log₂ C(M, k). That tightens the capacity reading of the C4 row of llm-coupling-synthesis.md: the many ways of picking 3 of 50 episodes collapse to a few θ-clusters. A continuous engine state can move θ only by mixing episodes from different clusters, and whether a mix yields an interpolated θ is not tested here.
- **Vocabulary projection shows θ carries a label-like meaning** ("translate", "capital"). In an emotion engine, episodes chosen by state may create a θ that projects onto emotion words, i.e. Claude internally names the register even though no label is in the text. This is the grounding route the synthesis wants (Claude names what the episodes share), and also exactly the label-equivalence risk: functionally, a well-chosen S may be a label delivered by another route. The label-equivalence test of llm-coupling-synthesis.md §4.3 is the right test.

## What it cannot do

- All tasks are single-token, simple mappings; the authors say complex tasks may need more than one vector, and multi-token outputs are untested. Conversational register over a whole reply is far from this setting.
- Requires activations to extract and patch θ; nothing here is available through `claude -p`. What transfers is only the interpretation.
- No account of how θ is formed or how f uses it; no Claude model; no RLHF chat model.

## Relation to existing repo notes

- Mechanistic complement to chen-2025-persona-vectors.md (last-prompt-token projection predicts trait) and anthropic-emotion-concepts.md (Claude's emotion vectors recomputed from context): all three say the context is summarized into a few directions before generation.
- turner-2023-activation-addition.md and zou-2023-representation-engineering.md add such vectors directly; Hendel shows the context already computes one. The black-box engine is limited to choosing contexts whose θ lands where it wants.

## Verdict

Adopt as the account of what in-context episodes do inside an LLM: they write a compact, task-clustered vector at a middle layer that dominates later processing. It implies that the retrieval channel's real capacity is the number of distinguishable clusters of θ, and that well-chosen episodes may act inside the model like a label even when none appears in the text.
