# Kim et al. 2026: "Conversation Is a Two-Body Problem: Dyadic Evaluation of Full-Duplex Dialogue Models"
Citation: Sungnyun Kim, Sungwoo Cho, Jihwan Oh, Se-Young Yun. "Conversation Is a Two-Body Problem: Dyadic Evaluation of Full-Duplex Dialogue Models." arXiv:2610.08125v1, 6 Oct 2026. Link: https://arxiv.org/abs/2610.08125
Read: arXiv v1 HTML, §1, §3 (benchmark, bridge, turn-taking metrics), §4–5 (task scores, cross-task analysis), App. C (metric definitions and variance decomposition), App. I (limitations).
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
Full-duplex models are usually tested against a partner that cannot react (recorded audio) or against a scripted examiner that is never graded. DyaFDB instead lets two full-duplex models talk *to each other* through an audio bridge. Both advance one 80 ms frame per tick, and each hears the frame its partner emitted one tick earlier. Each side has a private role prompt in a shared scenario (cooperative or conflicting goals), and both sides are scored offline. With three open models (PersonaPlex, MiniCPM-o 4.5, Raon-SpeechChat) paired in self-play and cross-play, it records 7,560 one-minute conversations. It then asks, by two-way analysis of variance, how much of each behaviour belongs to the model, to the partner, or to the specific pair.

## Core equations
Variance shares for a metric $x_{t,m,p}$ (task $t$, measured model $m$, partner $p$; 7×3×3 = 63 cell means):
$$\eta^{2}_{\text{model}}=\frac{21\sum_m(\bar x_m-\mu)^2}{\sum_{t,m,p}(x_{t,m,p}-\mu)^2},\qquad \eta^{2}_{\text{model}\times\text{partner}}=\frac{7\sum_{m,p}(\bar x_{mp}-\bar x_m-\bar x_p+\mu)^2}{\sum_{t,m,p}(x_{t,m,p}-\mu)^2}$$
$\mu$: grand mean; $\bar x_m,\bar x_p,\bar x_{mp}$: marginal means; the multipliers are the number of cells each mean averages over. The partner and task terms have the same form.

Dyadic turn-taking metrics (1 s pause/turn-end threshold, from audio alone):
- $\text{TOR}_{\text{pause}}$: fraction of the partner's pauses (< 1 s) into which the model cut with ≥ 1 s of speech.
- $\text{TOR}_{\text{end}}$: fraction of the partner's turn ends (≥ 1 s silence) where the model took the turn.
- Backchannel: a model utterance < 1 s that starts during partner speech, with the partner still speaking 0.5 s after it ends.
- Barge-in success: when the model starts over the partner, the fraction of cases where the *partner* yields.

## What it can do that earlier methods could not
- Earlier benchmarks (Full-Duplex-Bench v1/v2, FD-Bench, MTR-DuplexBench) fix the interlocutor, so they cannot separate a model's own disposition from what its partner draws out of it.
- Findings: $\text{TOR}_{\text{pause}}$ is mainly the model's own disposition ($\eta^2_{\text{model}}=0.74$). $\text{TOR}_{\text{end}}$ is mainly set by the partner ($\eta^2_{\text{partner}}=0.65$): whether you take the turn at its end depends on how the partner hands it over. Backchannel rate has the largest pair-specific term ($\eta^2_{\text{model}\times\text{partner}}=0.32$); PersonaPlex backchannels 4.6 times against Raon, and MiniCPM-o almost stops backchannelling in self-play (0.1). The task explains about 2% of the variance.
- Task scores: only role adherence is mostly the model's own ($\eta^2_{\text{model}}$ 0.78 and 0.96); the others are properties of the pair. The same defender leaks its secret in 39–63% of conversations depending on the attacker. About half of information-pooling pairs reach no decision within a minute. Success decomposes into $p(\text{act})\cdot p(\text{success}\mid\text{act})$: PersonaPlex asks least ($p(\text{asked})=0.16$) yet succeeds most when it asks (0.54).
- The Qwen3-8B text backbone, played as a text pair, discloses 74% and solves 55% of the same task, much more than the spoken versions, so the deficit lies in spoken full-duplex dynamics.

## Compute at inference
- Evaluation protocol, not a model. The bridge runs two models in lockstep at 80 ms/tick (MiniCPM-o is buffered to its 1 s chunk). Scoring is offline: mechanical measures plus an LLM judge on anonymised transcripts.

## Relevance here
- **Evaluation of an agent that lives with one person:** the decomposition $\eta^2_{\text{model}},\eta^2_{\text{partner}},\eta^2_{\text{model}\times\text{partner}}$ is the right tool for asking whether the agent's turn-taking has adapted to *this* partner (a growing interaction term over months) or is a fixed disposition. It applies directly to logs of one agent with different people, or with one person over time.
- Evidence that taking the floor at a turn end is mostly the *giver's* behaviour supports modelling turn-yielding cues in the partner (face, gaze, prosody) rather than tuning one's own threshold.
- Caveats: model-to-model only, no humans, no faces; 1-minute dialogues; three models.
