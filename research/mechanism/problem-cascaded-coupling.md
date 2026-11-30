# The central design problem, as changed by the operator on 2026-12-01

This file records the operator's decision of 2026-12-01 as given. It supersedes problem-minicpm-coupling.md, which stays on record as withdrawn.

## The decision

**MiniCPM-o 4.5 is withdrawn.** OpenBMB's documentation says M1/M2/M3 chips cannot run real-time duplex streaming. The operator will not use a cloud GPU at conversation time and will not replace the Mac.

**Constraints:**
- **During a conversation,** everything runs on the M1 Pro 16 GB, with total peak memory at or under 12 GB.
- **Training** may run on a cloud GPU the operator sets up.

**The conversation structure:**

| Part | Role |
|---|---|
| Kyutai streaming STT | hearing his words |
| Claude | content and memory, via the subscription; it receives the transcript plus a few memory snippets |
| Kokoro (af_bella) | the voice |
| the engine | the face, and the learned internal state |
| a small learned turn-taking model | full-duplex timing. VAP, or a stronger published model of similar size, is being measured on the Mac |

**The core mechanism to invent:** how the engine's learned internal state couples into this structure. These must emerge from the state, not from rules or prompt text:
- the timing and form of backchannels, laughs, turn-taking, interruptions and overlap;
- facial expression;
- tone.

**Claude stays coupled** without numbers or words about the state in its prompt.

**Kept from the MiniCPM-o rounds:** whatever still holds. That means the full-duplex reading, the frame critique, the K rules, and M5's sealed human ranges. Anything that depended on MiniCPM-o is marked as withdrawn.

## Requirements (the operator's)

1. **A genuinely new mechanism with mathematical depth on the level of attention.** Not a scalar gain, not a single linear injection, not a few hand-picked variables.
2. **All brief principles hold:**
   - no emotion labels or classifiers below Claude;
   - **the Q18 rule:**
     - no single quantity runs the face from flat to copy;
     - per-channel strengths are set per expression by context and relationship;
     - those strengths are sign-flippable, with an innate ceiling;
     - copying is never an attractor;
   - the user's expressions are evidence, never reward;
   - no hand-coded behaviour rules anywhere.
3. **Training:** on Seamless Interaction plus the operator's own recordings, on the Mac or on one cloud GPU.
4. **Evaluation,** with published protocols used as published:
   - turn-taking and full-duplex benchmarks that fit a cascaded system: the VAP evaluation and Full-Duplex-Bench;
   - plus the existing held-out Seamless tests for expression and internal state.

## The process asked for

**Read in the original before designing:**
- the VAP papers and their follow-ups;
- cascaded and semi-cascaded full-duplex systems: FireRedChat, FlexDuo, ChipChat, and newer;
- backchannel prediction work;
- the fast–slow dialogue agent papers already read.

**Then iterate:**
- read widely;
- design several candidates;
- critique them against the requirements;
- keep the strongest.

**Hand off each surviving design** to research/mechanism/to-test/, with a derivation, a training spec and a measurement spec. Write only under research/mechanism/.

## What carries over, and what is withdrawn (the search session's accounting)

| Item | Status |
|---|---|
| Reading round 5: the full-duplex survey, Moshi, PersonaPlex, BayLing-Duplex, DuplexOmni, the benchmarks, the conditioning literature, VAP and side networks, the in-domain steering papers, the fast–slow agents | **kept** (index.md). The MiniCPM-o notes stay as records |
| constraints.md (K1–K16, K4b, L25–L27) | **kept**, binding |
| The frame (candidates/coupling-round-2.md §1, §7–§9) and its critique | **kept where it does not depend on MiniCPM-o:**<br>• the route typing (P partner-free; H his influence, bounded by an accountant; R raw);<br>• re-typing the agent's own acts as H-influenced (D3);<br>• the learned joint laugh/speech onset policy;<br>• partner-free snippet retrieval;<br>• the stated-costs discipline.<br>**Withdrawn:** everything specific to MiniCPM-o's tokens, sampler, KV cache, TTS conditioning and masks. In the new structure, the user's raw face and voice reach no pretrained generator except through STT text. So route R shrinks to Kyutai STT's transcript (T) and the turn-taking model's audio input |
| The Claude division of labour (§8) | **partly kept.** Claude now writes the words again, as in the build core, so the delegate token is withdrawn. Claude gets the transcript plus snippets (Principle 4) |
| Question D3 | **withdrawn as posed.** Claude writes the words again, so the agent's own words are T again, as in the build core |
| M5, the coupling pre-test of MiniCPM-o | **withdrawn**, except its stage-A human ranges, which are kept for the new evaluation:<br>• speaking share;<br>• turn length;<br>• the §14 backchannel-like shares (n = 2: naturalistic 0–0.60, improvised 0.20–0.64);<br>• the seal's instruments and statistics conventions |
| Coupling rounds 1 and 2 (felt-phase encoding, OMC) | **withdrawn** with the layer. Their critiques' lessons stay:<br>• new uses of existing operators are not new operators;<br>• measure the bottleneck first;<br>• a logit bias is exact |
| M1–M4 (people measurements) | **unaffected**; they still bear on design |
| Q42 and its audio counterpart; the raw-audio amendment; Q44 | **withdrawn or moot** for the conversation-time structure. The raw-audio amendment may still matter for training a turn-taking model on Seamless audio |

## Evaluation facts from the build session's timing-model survey (research/build/timing-model.md; Q45; 2026-11-30T15:48Z)

- **VAP's published turn-taking evaluation runs on Switchboard** (LDC97S62), a paid corpus that is not on the Mac. **Q45** asks the operator whether to buy it, or to accept a stated substitute: the Seamless test side, scored by reading each file's audio once and keeping only the model's numbers.
- **MaAI's English model (`en`) was trained partly on Seamless Interaction.** So Seamless is not held out for it, our splits_v3 test side included. **Any coupling built on a turn model must use one that never saw Seamless test people:** VAP as released, MaAI's `en_kyoto`, or a turn model retrained here on splits_v3 train only. Otherwise every held-out Seamless test of the coupling is contaminated.
- **Real-time factor, latency and peak memory** of VAP and MaAI beside the engine are being measured now, on synthetic audio.
