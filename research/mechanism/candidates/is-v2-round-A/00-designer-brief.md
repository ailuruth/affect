You are an independent DESIGNER in a design competition for a research project (repository /home/user/affect). Other designers work in parallel in other directions; you must NOT open any other file in research/mechanism/candidates/is-v2-round-A/ except your own. Write ONLY your own file (path given below); edit no other file; do not run git.

THE PROBLEM (binding; read first): research/mechanism/problem-internal-state-v2.md (the operator's decisions of 2026-12-01, second and third), then research/mechanism/problem-internal-state.md (the first decision: copying not prevented; Principle 6 rewritten: social bonding is a satiable homeostatic need, the partner's affiliative signals satisfy it and are learned from by living; nothing maximises his expressions). The criteria are in research/mechanism/candidates/internal-state-obligations.md, section "v2". brief.md (repo root) has the Principles (no emotion labels or classifiers below Claude; others read through the agent's own body; Claude is the conceptual layer and never sees state numbers or words in its prompt; one formal core). The previous design IS-9 (research/mechanism/to-test/internal-state.md) was rejected as TOO SIMPLE ("few variables plus linear maps") — use it only for its carried constraints (listed in problem-internal-state-v2.md) and as a counterexample.

FACTS YOU CAN USE:
- Live structure on an M1 Pro 16 GB: Kyutai streaming STT, Claude (words; drafts/snippets), Kokoro TTS (af_bella), a learned turn model (MaAI en_kyoto VAP, ~9 ms/frame), the engine with a face avatar (FLAME/UIKA Gaussians, driven by ARKit-like controls; today its read-back shows a mouth smile only, AU6/frown/eye-widening ≈ 0). Whole stack measured 8.9 GB; the state model gets ~3 GB and must run in real time (10–30 Hz).
- Training: rented GPUs are cheap (A100 ~$1.79/h; a 50M model × 5 epochs on all of Seamless ≈ 4–12 A100-h). See research/mechanism/notes/gpu-cost-and-mac-inference-2026.md.
- Seamless Interaction: 4,065 h, 64,739 dyadic interactions, 4,284 people; per frame a 137-d unsupervised face code + body + audio + transcripts (research/mechanism/notes/meta-2025-seamless-interaction.md; research/seamless-interaction*.md).
- Reading: research/mechanism/index.md, sections "Reading round 7" and "Reading round 9" (state-space/attention models, continual learning, energy/vector fields, dyadic and world models, allostasis, social bonding, embodied simulation). Read the notes relevant to your direction in the original notes files.
- The measurement harness M6 (research/mechanism/measurements/state-uptake.md, v3) can host your state in its n_t slot for held-out Seamless tests.

YOUR TASK: write ONE full candidate design in your direction. Richness over provability: do not shrink the design to make it provable; derivations welcome where they help. Your file must contain:
1. The state: its space, dimension and structure; what is innate (only physical limits, innate reflexes, the forms of things) and what is learned, from which data.
2. How emotion emerges as regions/trajectories of the learned state (no labels), and how those regions would be found and shown to be affective.
3. How the partner is read through the agent's own body (not a classifier).
4. Needs, including the satiable bond need, as STRUCTURE inside the state (not a few scalars); how satiation is a property of that structure; keep the carried constraints (pull fades to zero at satiation; bond intake only while present; per-person baseline; nothing learned targets his expressions; own-voice echo masked).
5. Learning by living built into the core: what changes online (in conversation), what in nightly replay/consolidation, from which signals; an account of stability against forgetting over weeks to months.
6. Outputs: learned readouts to face, voice (prosody targets for Kokoro) and timing (onsets, backchannels, laughs), plus innate reflexes/physical limits; the coupling to Claude without numbers or words about the state in its prompt.
7. Training spec: data, losses, architecture sizes, GPU type, hours, cost (per run and for a sweep).
8. Inference spec: parameters, memory, ms per step on the M1 Pro (estimate), and what must be measured.
9. Evaluation: published benchmarks/protocols as published (Full-Duplex-Bench, VAP evaluation, established continual-learning protocols such as GEM's ACC/BWT/FWT or the stability-gap protocol — see notes), long-horizon tests built from Seamless sessions in sequence, and the M6 harness.
10. What your design CANNOT express (self-assessment), and what is new about its core mechanism versus prior work (cite notes).
Length: as long as needed to be complete, but no padding. Final reply (under 300 words): your file path and a summary of the design's core idea, state size, training cost, and its main self-declared limits.

---
ADDENDUM (2026-12-01T07:58:26Z): the operator's fifth decision (problem-internal-state-v2.md) expands round A to 16 designers:
- eight lens designers, A1–A8;
- eight new-primitive designers, P1–P8, each inventing one new differentiable operation from an assigned field (physics, pure mathematics, chemistry, biology outside the brain, ecology/evolution, economics/game theory, language/music, engineering).

The brief above applies to all. New-primitive designers also follow 00-primitive-addendum.md.

---
ADDENDUM 2 (operator decision 2026-12-01, sixth; binding): aim for the BOLDEST mechanism you can still state in equations. Do NOT judge your own novelty and do NOT hedge toward known designs (the critics and the operator judge that). A design may be strange, partly specified or expensive; say plainly which parts are open, and go on. In your item 10, list what is open instead of assessing novelty.
