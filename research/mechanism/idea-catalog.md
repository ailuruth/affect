# A catalogue of every core-mechanism idea in the affect project

Written 2026-12-01 from the repository as it stood at commit `0b09af8` (2026-12-01 09:26 UTC): the mechanism search (`research/mechanism/`), the syntheses and foundation designs (`research/`), the decision logs, the engine and the old TypeScript engine, and the git history, including deleted files. It reports what the files say. It does not judge or rank the ideas; the operator chooses. The mechanism search was still running while this was written (round B and its critiques were in progress), so later files are not covered.

## The goal, in plain words

The project builds **her**: a face and a voice on the operator's Mac that talk with **him**, the person in front of the camera and microphone. Claude writes her words. Everything else is meant to come from inside her.

The brief asks for one thing above all: her expressions "must come from an internal state that persists across turns and days, changes what it says and does, and is learned by living with the user" (`brief.md`). It is not meant to be "a talking head that reproduces the statistics of human video". In the long run she should acquire her emotions, her manner of speaking and her expressions "by living with people, starting from an innate body and reflexes, the way an infant does, and not by training on emotion data". The claim is functional only: "What this does not claim: that the system feels."

The brief's principles shape every idea below:

- **No labels below Claude.** His face and voice come in as continuous signals, never as emotion names. She has no hand-named emotion variables. Emotion is meant to be structure that appears in a learned state, and valence or arousal are read out of it.
- **She reads him through her own body.** She understands his face by asking what in her own body would make that face.
- **Claude is the layer of words and concepts.** It names, reinterprets and writes, but never reads her state as numbers or words; her state reaches Claude only by changing how Claude's text is chosen or prompted.
- **Homeostasis, not reward.** Every need fills and then stops pulling.
- **One formal core.** The engine should follow from one stated objective, not be a pile of modules.

Most ideas in this catalogue are answers to one hard question: what is the inside of her, so that it is rich enough to feel alive, learns from living with one person, shows on a real-time face, and works with a frozen language model?

### The operator's decisions of 2026-12-01

Many ideas were dropped under rules that changed on 2026-12-01. Each entry says whether its reason for dropping still holds. The changes are:

1. **Copying is not prevented** (D171). "Mirroring may emerge and is not stopped." Only the face's and voice's physical limits bound her output. Copy ledgers, copy ceilings, route budgets and the safety net are no longer requirements.
2. **Principle 6 is rewritten** (D172). Old wording: "No reward for the user's smiles, attention or time spent, because that trains flattery." New wording: social bonding is a satiable need; his smiles, laughter, warmth and attention satisfy it and "are learned from by living"; nothing optimises his face or engagement as an objective, and the need satiates.
3. **Richness over provability.** A design need not come with a proof or certificate.
4. **GPU training is cheap.** Only inference must fit the M1 Mac.
5. **Design comes first, and the operator chooses.** Candidates go to the operator side by side; benchmark selection (M6) stopped (D175).

Older wording of other principles also mattered for some ideas: Principle 3 once tied reading him to mimicry without a clause on copying, and Principle 7 once said webcam and microphone data never leave the Mac (now: not automatically; D155).

## How to read an entry

Each entry has the same parts:

- **Status**: *built* (in the engine), *built, then removed*, *live* (still a candidate), *superseded*, *dropped*, *never critiqued*, or *kept as a component*.
- **In plain words**: what she has inside, how it changes, and how it shows on her face and voice, then the intuition.
- **A figure**: what goes in (his face, voice and words, her body, Claude), what is inside, what comes out, and what she learns from. Dashed arrows mean learning.
- **Equations**: only those the sources give, each explained in one sentence with its symbols. Where a part has none, the entry says so.
- **Strongest form**, **Fate** (with a quote from the decision or critique), and **After 2026-12-01**: whether the reason for dropping still holds.
- **Grew out of**: the earlier ideas it came from.

Ideas that appear in several files (a sketch, then a candidate, then a critique, then a build) are one entry, with the versions listed in order. The families run roughly in the order the project met them: first cores and designs, the build core and its safety layer, the internal-state rounds, then topic families, new primitives, and the engine as built.

## The families at a glance

Each box is one family of ideas. An arrow from one family to another means that ideas in the second grew out of ideas in the first; the number on the arrow counts those links (links counted once are left out here but shown in the full map).

```mermaid
flowchart LR
  F1["1. Early bodies, first cores and len…<br/>27 ideas"]
  F2["2. Foundation designs<br/>13 ideas"]
  F3["3. The Cayley ledger<br/>7 ideas"]
  F4["4. Safety and copy bounds<br/>34 ideas"]
  F5["5. Internal-state rounds<br/>22 ideas"]
  F6["6. Round A: the internal state, vers…<br/>37 ideas"]
  F7["7. The fresh-eyes round<br/>8 ideas"]
  F8["8. Round B: cross-bred designs<br/>5 ideas"]
  F9["9. Cascade and A′ (timing and turn-t…<br/>12 ideas"]
  F10["10. Coupling to Claude<br/>32 ideas"]
  F11["11. Reading the partner<br/>28 ideas"]
  F12["12. Memory and consolidation<br/>25 ideas"]
  F13["13. Drives, needs and valence<br/>17 ideas"]
  F14["14. Development<br/>13 ideas"]
  F15["15. Neuromodulation, mood and time sc…<br/>11 ideas"]
  F16["16. Dyadic dynamics<br/>23 ideas"]
  F17["17. Face and voice<br/>16 ideas"]
  F18["18. New primitives<br/>22 ideas"]
  F19["19. The engine as built<br/>27 ideas"]
  F1 -->|5| F2
  F1 -->|3| F11
  F1 -->|4| F12
  F1 -->|5| F13
  F2 -->|2| F3
  F2 -->|3| F4
  F3 -->|4| F4
  F3 -->|2| F12
  F3 -->|2| F18
  F3 -->|5| F19
  F5 -->|5| F6
  F5 -->|2| F12
  F6 -->|17| F8
  F7 -->|7| F8
  F10 -->|3| F4
  F10 -->|3| F9
  F12 -->|2| F6
  F15 -->|3| F6
  F18 -->|2| F2
```

## Map of all families and ideas

Each small box is one entry, numbered as in the text; the outer boxes are the families. Inside a family, an arrow runs from an idea to an idea that grew out of it. When an idea grew out of ideas in other families, their numbers follow a ← under its name. Ideas with neither were proposed on their own. The map is long: on GitHub use the diagram viewer to zoom and pan; on the web page it scrolls inside its frame.

```mermaid
%%{init: {"flowchart": {"useMaxWidth": false}}}%%
flowchart TB
  subgraph G1["1. Early bodies, first cores and lens sketches"]
    direction LR
    n1_1["1.1 Legacy TypeScript body…"]
    n1_2["1.2 Wordless separation call"]
    n1_3["1.3 The brief's S0 starting…"]
    n1_4["1.4 Candidate A, variationa…"]
    n1_5["1.5 Round-1 lens sketches a…"]
    n1_6["1.6 Mirrored slow-fast flow"]
    n1_7["1.7 Thermodynamic mirror fl…"]
    n1_8["1.8 Tied dyad"]
    n1_9["1.9 The Mirror Game"]
    n1_10["1.10 Costate: shadow prices…"]
    n1_11["1.11 Parity system"]
    n1_12["1.12 Contingency homeostat (…"]
    n1_13["1.13 Robust homeostatic regu…"]
    n1_14["1.14 Affect as self-rewritin…"]
    n1_15["1.15 Somatic completion memo…"]
    n1_16["1.16 Shared-charge routing"]
    n1_17["1.17 Efference-keyed somatic…<br/>← 14.1"]
    n1_18["1.18 Dyadic contingency kern…"]
    n1_19["1.19 Surprise-gated re-noisi…"]
    n1_20["1.20 Resonant dyad"]
    n1_21["1.21 v2 convergence: own-bod…"]
    n1_22["1.22 Self-tolerizing reperto…"]
    n1_23["1.23 Role-swap co-representa…"]
    n1_24["1.24 Release-reserve display…"]
    n1_25["1.25 Dyadic loop at the edge…"]
    n1_26["1.26 Five directions from ho…"]
    n1_27["1.27 Sixteen elements of emo…"]
    n1_1 --> n1_2
    n1_3 --> n1_4
    n1_3 --> n1_5
    n1_5 --> n1_6
    n1_5 --> n1_7
    n1_5 --> n1_8
    n1_5 --> n1_9
    n1_5 --> n1_10
    n1_5 --> n1_11
    n1_5 --> n1_12
    n1_5 --> n1_13
    n1_6 --> n1_7
    n1_7 --> n1_13
    n1_8 --> n1_10
    n1_9 --> n1_10
    n1_11 --> n1_12
    n1_12 --> n1_18
    n1_14 --> n1_17
    n1_15 --> n1_17
    n1_16 --> n1_17
    n1_17 --> n1_21
    n1_18 --> n1_21
    n1_20 --> n1_21
    n1_21 --> n1_22
    n1_21 --> n1_23
    n1_21 --> n1_24
    n1_21 --> n1_25
    n1_19 ~~~ n1_26 ~~~ n1_27
  end
  subgraph G2["2. Foundation designs"]
    direction LR
    n2_1["2.1 Dyadic contingency sheaf<br/>← 1.12, 1.18"]
    n2_2["2.2 Relative-frame transport"]
    n2_3["2.3 Partner as learned regu…<br/>← 1.10, 1.13"]
    n2_4["2.4 Reverse appraisal throu…"]
    n2_5["2.5 Liking-exclusive channe…"]
    n2_6["2.6 Modulated persistence m…<br/>← 18.7"]
    n2_7["2.7 Fibred attribution core"]
    n2_8["2.8 Own-body generative mod…<br/>← 1.8, 11.1"]
    n2_9["2.9 Commutator coupling<br/>← 3.1, 18.11"]
    n2_10["2.10 Efference own side for…"]
    n2_11["2.11 Self-invariant maps (no…"]
    n2_12["2.12 Orbit-coordinate channe…"]
    n2_13["2.13 Relative code of him, w…"]
    n2_1 --> n2_4
    n2_2 --> n2_4
    n2_3 --> n2_4
    n2_4 --> n2_5
    n2_9 --> n2_10
    n2_11 --> n2_12
    n2_6 ~~~ n2_7 ~~~ n2_8 ~~~ n2_13
  end
  G1 ~~~ G2
  subgraph G3["3. The Cayley ledger"]
    direction LR
    n3_1["3.1 Cayley-ledger core, rev…<br/>← 2.7, 2.8, 4.8"]
    n3_2["3.2 Cayley wrap fast fibre"]
    n3_3["3.3 Ledger release to the s…"]
    n3_4["3.4 Event-onset release"]
    n3_5["3.5 Banded wrap and the no-…"]
    n3_6["3.6 Knowing separated from…"]
    n3_7["3.7 Situation-specific rule…"]
    n3_1 --> n3_7
    n3_2 --> n3_5
    n3_3 --> n3_4
    n3_3 --> n3_6
  end
  G2 ~~~ G3
  subgraph G4["4. Safety and copy bounds"]
    direction LR
    n4_1["4.1 Small-gain bound on the…<br/>← 1.13"]
    n4_2["4.2 No-learning threshold r…"]
    n4_3["4.3 Typed information flow…<br/>← 3.1"]
    n4_4["4.4 Per-expression copy cei…<br/>← 3.1, 16.1"]
    n4_5["4.5 Lemma S: gate only his…"]
    n4_6["4.6 Shadow run and the atte…<br/>← 2.8, 3.1"]
    n4_7["4.7 Certified per-channel p…<br/>← 2.7"]
    n4_8["4.8 Influence budget as a p…"]
    n4_9["4.9 One-sided concordance c…"]
    n4_10["4.10 Enfacement guard"]
    n4_11["4.11 Sensitivity versus crit…"]
    n4_12["4.12 Per-channel gain-cap co…<br/>← 2.11"]
    n4_13["4.13 Private randomisation"]
    n4_14["4.14 Coplay-typed dyad"]
    n4_15["4.15 Dwell-time selection as…<br/>← 15.2"]
    n4_16["4.16 Approval-route criterio…"]
    n4_17["4.17 Lineage typing of step…"]
    n4_18["4.18 Projections after every…"]
    n4_19["4.19 Scaled safety net: per-…"]
    n4_20["4.20 CUSUM bank and envelope…"]
    n4_21["4.21 Evasion floor; governor…"]
    n4_22["4.22 Time-scale separation f…"]
    n4_23["4.23 No same-sign transfer f…"]
    n4_24["4.24 Two-sector body (felt a…"]
    n4_25["4.25 Divergence bound on non…<br/>← 3.1"]
    n4_26["4.26 F-free private sector<br/>← 10.16"]
    n4_27["4.27 Conditioning without op…"]
    n4_28["4.28 Influence-bounded learn…"]
    n4_29["4.29 Masking his face and fl…<br/>← 10.27"]
    n4_30["4.30 Re-typing her own acts…"]
    n4_31["4.31 Per-turn divergence bud…<br/>← 10.27"]
    n4_32["4.32 Copy-net remedies after…"]
    n4_33["4.33 Typed-route structural…"]
    n4_34["4.34 Always-on projection fi…"]
    n4_3 --> n4_5
    n4_3 --> n4_23
    n4_3 --> n4_24
    n4_3 --> n4_33
    n4_4 --> n4_18
    n4_4 --> n4_19
    n4_5 --> n4_22
    n4_6 --> n4_19
    n4_6 --> n4_24
    n4_6 --> n4_30
    n4_7 --> n4_9
    n4_12 --> n4_13
    n4_14 --> n4_16
    n4_16 --> n4_17
    n4_19 --> n4_20
    n4_19 --> n4_32
    n4_19 --> n4_33
    n4_19 --> n4_34
    n4_20 --> n4_21
    n4_24 --> n4_27
    n4_24 --> n4_30
    n4_25 --> n4_28
    n4_25 --> n4_31
    n4_1 ~~~ n4_2 ~~~ n4_8 ~~~ n4_10
    n4_11 ~~~ n4_15 ~~~ n4_26 ~~~ n4_29
  end
  G3 ~~~ G4
  subgraph G5["5. Internal-state rounds"]
    direction LR
    n5_1["5.1 The felt-consequence me…"]
    n5_2["5.2 An energy landscape of…"]
    n5_3["5.3 Active-inference self-m…"]
    n5_4["5.4 Hippocampus and cortex…"]
    n5_5["5.5 One generative core"]
    n5_6["5.6 Bond need dynamics"]
    n5_7["5.7 Two-sided bond drive wi…"]
    n5_8["5.8 Outer-root drive for cr…"]
    n5_9["5.9 Bond intake: his warmth…"]
    n5_10["5.10 Discounting the smiles…"]
    n5_11["5.11 Liveness gate"]
    n5_12["5.12 Presence gate and own-s…"]
    n5_13["5.13 Innate reflexes on real…"]
    n5_14["5.14 Learned posture map U"]
    n5_15["5.15 Choice as inference ove…"]
    n5_16["5.16 Habit prior with bounde…"]
    n5_17["5.17 Bounded per-person shif…"]
    n5_18["5.18 Learned long-horizon ho…"]
    n5_19["5.19 Novelty need as informa…"]
    n5_20["5.20 Safety need and its sta…"]
    n5_21["5.21 Rest need"]
    n5_22["5.22 Body-weighted metric fo…"]
    n5_1 --> n5_4
    n5_1 --> n5_5
    n5_1 --> n5_9
    n5_1 --> n5_13
    n5_1 --> n5_14
    n5_2 --> n5_4
    n5_2 --> n5_5
    n5_2 --> n5_22
    n5_3 --> n5_5
    n5_3 --> n5_15
    n5_4 --> n5_5
    n5_5 --> n5_19
    n5_5 --> n5_20
    n5_5 --> n5_21
    n5_6 --> n5_7
    n5_6 --> n5_8
    n5_9 --> n5_10
    n5_9 --> n5_11
    n5_9 --> n5_12
    n5_15 --> n5_16
    n5_15 --> n5_18
    n5_16 --> n5_17
  end
  G4 ~~~ G5
  subgraph G6["6. Round A: the internal state, version 2"]
    direction LR
    n6_1["6.1 The IS-v2 directions an…<br/>← 5.5"]
    n6_2["6.2 Needs as learned stable…"]
    n6_3["6.3 Emotions as regions of…<br/>← 1.7"]
    n6_4["6.4 Affect as paths in a dy…"]
    n6_5["6.5 A1, the Dyadic Mirror W…<br/>← 5.5"]
    n6_6["6.6 Need- and surprise-gate…"]
    n6_7["6.7 Need field as a tilt of…"]
    n6_8["6.8 A2, the Homeostatic Ene…"]
    n6_9["6.9 Deficit-clipped need en…"]
    n6_10["6.10 Multi-timescale bond fi…"]
    n6_11["6.11 Intake from evidence, n…"]
    n6_12["6.12 A3, the Deep Self-Model<br/>← 5.3"]
    n6_13["6.13 Cross-perspective free…"]
    n6_14["6.14 Precision as attention…"]
    n6_15["6.15 Claude's words as obser…"]
    n6_16["6.16 A4, the Living Learner<br/>← 12.18, 15.8"]
    n6_17["6.17 Mood as the momentum of…<br/>← 12.19"]
    n6_18["6.18 Two-population satiety…"]
    n6_19["6.19 Need-weighted precision…"]
    n6_20["6.20 Reader-space training w…"]
    n6_21["6.21 Anchoring her stream on…"]
    n6_22["6.22 Anticipatory deficit"]
    n6_23["6.23 Set point that shifts w…"]
    n6_24["6.24 Self–other gain that gr…"]
    n6_25["6.25 A5, the Neuromodulated…<br/>← 15.6, 15.8"]
    n6_26["6.26 A6, Developmental Co-re…<br/>← 11.5"]
    n6_27["6.27 A7, the Coupled-Mode Dy…"]
    n6_28["6.28 A8, the Recollective St…<br/>← 5.2"]
    n6_29["6.29 P1, CovProp and the gau…"]
    n6_30["6.30 P2, Ledgered Transport…"]
    n6_31["6.31 P3, Rx and the two-vess…"]
    n6_32["6.32 P4, Clonal Selection (i…"]
    n6_33["6.33 P5, Niche Assembly (eco…"]
    n6_34["6.34 P6, CLEARING and the Ba…"]
    n6_35["6.35 P7, Cadence (language a…"]
    n6_36["6.36 P8, ALLOCATE and the se…<br/>← 5.10"]
    n6_37["6.37 Cross-breeds and the ro…"]
    n6_2 --> n6_8
    n6_2 --> n6_9
    n6_3 --> n6_8
    n6_4 --> n6_5
    n6_5 --> n6_6
    n6_5 --> n6_7
    n6_5 --> n6_24
    n6_8 --> n6_11
    n6_9 --> n6_22
    n6_9 --> n6_23
    n6_12 --> n6_13
    n6_12 --> n6_14
    n6_12 --> n6_15
    n6_16 --> n6_17
    n6_16 --> n6_18
    n6_16 --> n6_19
    n6_1 ~~~ n6_10 ~~~ n6_20 ~~~ n6_21
    n6_25 ~~~ n6_26 ~~~ n6_27 ~~~ n6_28
    n6_29 ~~~ n6_30 ~~~ n6_31 ~~~ n6_32
    n6_33 ~~~ n6_34 ~~~ n6_35 ~~~ n6_36
  end
  G5 ~~~ G6
  subgraph G7["7. The fresh-eyes round"]
    direction LR
    n7_1["7.1 The chemostat body: a c…"]
    n7_2["7.2 The between-matrix: one…"]
    n7_3["7.3 Specious present: her l…"]
    n7_4["7.4 Poise ecology: half-sta…"]
    n7_5["7.5 The yielding body: a me…"]
    n7_6["7.6 Sympathetic strings: an…"]
    n7_7["7.7 Star fix: finding where…"]
    n7_8["7.8 Chemostat: an ecosystem…"]
    n7_1 ~~~ n7_2 ~~~ n7_3 ~~~ n7_4
    n7_5 ~~~ n7_6 ~~~ n7_7 ~~~ n7_8
  end
  G6 ~~~ G7
  subgraph G8["8. Round B: cross-bred designs"]
    direction LR
    n8_1["8.1 B1, the labelled reacto…<br/>← 6.8, 6.26, 6.31, 6.33, 6.37, 7.1…"]
    n8_2["8.2 B2, the joint dyad: one…<br/>← 6.26, 6.27, 6.35, 6.37, 7.2"]
    n8_3["8.3 B3, the yielding learne…<br/>← 6.16, 6.18, 6.37, 7.3, 7.5"]
    n8_4["8.4 B4, held acts with ledg…<br/>← 6.26, 6.30, 6.37, 7.4"]
    n8_5["8.5 B5, the resonant core:…<br/>← 6.35, 6.37, 7.6"]
    n8_1 ~~~ n8_2 ~~~ n8_3 ~~~ n8_4
  end
  G7 ~~~ G8
  subgraph G9["9. Cascade and A′ (timing and turn-taking)"]
    direction LR
    n9_1["9.1 Prosodic turn-end predi…"]
    n9_2["9.2 Cascaded conversation s…<br/>← 10.19"]
    n9_3["9.3 Scalar per-process upta…"]
    n9_4["9.4 Uptake–form field<br/>← 10.23"]
    n9_5["9.5 State-queried form bank"]
    n9_6["9.6 Role-symmetric dyadic t…"]
    n9_7["9.7 Felt-time recency<br/>← 10.21"]
    n9_8["9.8 A′ need-conditioned opp…<br/>← 12.14"]
    n9_9["9.9 Learned move codebooks"]
    n9_10["9.10 Code-conditioned face-m…"]
    n9_11["9.11 Partner-free turn hazar…"]
    n9_12["9.12 Per-person centring and…"]
    n9_3 --> n9_4
    n9_4 --> n9_5
    n9_4 --> n9_8
    n9_4 --> n9_9
    n9_5 --> n9_10
    n9_7 --> n9_8
    n9_8 --> n9_11
    n9_9 --> n9_10
    n9_1 ~~~ n9_2 ~~~ n9_6 ~~~ n9_12
  end
  G8 ~~~ G9
  subgraph G10["10. Coupling to Claude"]
    direction LR
    n10_1["10.1 Processing settings as…"]
    n10_2["10.2 Sayability and body-sid…"]
    n10_3["10.3 Reweight, never write:…<br/>← 1.1"]
    n10_4["10.4 Feedback from Claude in…"]
    n10_5["10.5 Hearing her own words r…"]
    n10_6["10.6 Draft selection by pred…"]
    n10_7["10.7 State-keyed retrieval o…"]
    n10_8["10.8 Claude coupling as built"]
    n10_9["10.9 Companion-harm guards a…"]
    n10_10["10.10 Reinforced in-context l…"]
    n10_11["10.11 Sequential Monte Carlo…"]
    n10_12["10.12 Face–words shared laten…"]
    n10_13["10.13 Forked-contrast coupling"]
    n10_14["10.14 Display bottleneck"]
    n10_15["10.15 Action readiness"]
    n10_16["10.16 Face-led speech"]
    n10_17["10.17 Readiness display"]
    n10_18["10.18 Common-cause readiness…"]
    n10_19["10.19 MiniCPM-o as the full-d…"]
    n10_20["10.20 Open coupling cells and…"]
    n10_21["10.21 Felt-phase positional e…"]
    n10_22["10.22 Two-clock hazard"]
    n10_23["10.23 Signed, ceiling-bounded…"]
    n10_24["10.24 Output-space minimum-no…"]
    n10_25["10.25 Control-token logit bia…"]
    n10_26["10.26 Steering arms measured…"]
    n10_27["10.27 Route-typed coupling fr…<br/>← 4.6"]
    n10_28["10.28 Division of labour and…"]
    n10_29["10.29 Learned joint laugh and…"]
    n10_30["10.30 Claude-written short re…<br/>← 9.8"]
    n10_31["10.31 The language model as h…"]
    n10_32["10.32 Draft selection by her…"]
    n10_1 --> n10_7
    n10_2 --> n10_3
    n10_2 --> n10_6
    n10_2 --> n10_8
    n10_3 --> n10_7
    n10_3 --> n10_11
    n10_6 --> n10_8
    n10_6 --> n10_9
    n10_6 --> n10_13
    n10_6 --> n10_32
    n10_7 --> n10_10
    n10_7 --> n10_13
    n10_14 --> n10_16
    n10_15 --> n10_16
    n10_15 --> n10_17
    n10_16 --> n10_17
    n10_16 --> n10_18
    n10_19 --> n10_20
    n10_19 --> n10_21
    n10_19 --> n10_22
    n10_19 --> n10_24
    n10_19 --> n10_26
    n10_19 --> n10_28
    n10_20 --> n10_21
    n10_20 --> n10_23
    n10_22 --> n10_27
    n10_22 --> n10_29
    n10_23 --> n10_27
    n10_24 --> n10_25
    n10_24 --> n10_27
    n10_4 ~~~ n10_5 ~~~ n10_12 ~~~ n10_30
  end
  G9 ~~~ G10
  subgraph G11["11. Reading the partner"]
    direction LR
    n11_1["11.1 Reading by Bayesian fil…<br/>← 1.6, 1.7"]
    n11_2["11.2 Echo removal before rea…<br/>← 1.5"]
    n11_3["11.3 Person-by-topic map"]
    n11_4["11.4 Reliability-weighted an…"]
    n11_5["11.5 Her own random variatio…<br/>← 2.1"]
    n11_6["11.6 Checks on the partner l…"]
    n11_7["11.7 Self and other register…"]
    n11_8["11.8 Amortised fast recognit…"]
    n11_9["11.9 His contingent response…"]
    n11_10["11.10 Per-partner person code"]
    n11_11["11.11 Per-person adaptation o…"]
    n11_12["11.12 Social negative image"]
    n11_13["11.13 Transition-keyed contin…"]
    n11_14["11.14 Exchangeable body slots"]
    n11_15["11.15 Body-clocked sampling o…"]
    n11_16["11.16 Action-masked identifia…"]
    n11_17["11.17 Marked residual: about…"]
    n11_18["11.18 Conjugacy fixed by a fe…"]
    n11_19["11.19 Bilinear relational sta…"]
    n11_20["11.20 Character reading<br/>← 15.6"]
    n11_21["11.21 GL-invariant reading as…"]
    n11_22["11.22 A model of his replies…"]
    n11_23["11.23 Per-person partner mode…<br/>← 4.24"]
    n11_24["11.24 Reading his earlier wor…<br/>← 19.12"]
    n11_25["11.25 Shared or separate late…"]
    n11_26["11.26 Reading him by invertin…"]
    n11_27["11.27 Self-to-other transform…"]
    n11_28["11.28 Leaky integrator of his…"]
    n11_5 --> n11_6
    n11_12 --> n11_13
    n11_18 --> n11_20
    n11_20 --> n11_21
    n11_22 --> n11_23
    n11_26 --> n11_27
    n11_1 ~~~ n11_2 ~~~ n11_3 ~~~ n11_4
    n11_7 ~~~ n11_8 ~~~ n11_9 ~~~ n11_10
    n11_11 ~~~ n11_14 ~~~ n11_15 ~~~ n11_16
    n11_17 ~~~ n11_19 ~~~ n11_24 ~~~ n11_25
  end
  G10 ~~~ G11
  subgraph G12["12. Memory and consolidation"]
    direction LR
    n12_1["12.1 State-tagged replay (S6)<br/>← 1.7, 1.10, 1.12, 1.13"]
    n12_2["12.2 Two stores with interle…"]
    n12_3["12.3 Temperament as what con…"]
    n12_4["12.4 Affect-stripping sleep…"]
    n12_5["12.5 Store features, re-enco…"]
    n12_6["12.6 Declared long-term stat…<br/>← 3.1"]
    n12_7["12.7 Distress-weighted repla…<br/>← 3.1"]
    n12_8["12.8 Contracting within-sess…"]
    n12_9["12.9 Cognitive-map position…"]
    n12_10["12.10 Dyadic map memory"]
    n12_11["12.11 Non-abelian conversatio…"]
    n12_12["12.12 Per-partner episodic st…"]
    n12_13["12.13 Clone-structured graph"]
    n12_14["12.14 Concern attention"]
    n12_15["12.15 Max-of-decaying latches"]
    n12_16["12.16 Somatic-marker echo (no…"]
    n12_17["12.17 Bounded-by-construction…"]
    n12_18["12.18 Multi-timescale delta-r…<br/>← 5.1"]
    n12_19["12.19 Titans momentum memory"]
    n12_20["12.20 Salience gating of lear…"]
    n12_21["12.21 Nightly consolidation (…"]
    n12_22["12.22 Levels pulled toward la…"]
    n12_23["12.23 Nightly episodic merge<br/>← 5.2"]
    n12_24["12.24 Generic online-memory a…"]
    n12_25["12.25 Days as approximate pol…"]
    n12_1 --> n12_2
    n12_1 --> n12_4
    n12_1 --> n12_7
    n12_1 --> n12_21
    n12_2 --> n12_3
    n12_2 --> n12_5
    n12_6 --> n12_14
    n12_9 --> n12_10
    n12_10 --> n12_9
    n12_10 --> n12_11
    n12_10 --> n12_12
    n12_14 --> n12_15
    n12_14 --> n12_16
    n12_17 --> n12_18
    n12_18 --> n12_19
    n12_18 --> n12_21
    n12_18 --> n12_22
    n12_18 --> n12_24
    n12_8 ~~~ n12_13 ~~~ n12_20 ~~~ n12_23
  end
  G11 ~~~ G12
  subgraph G13["13. Drives, needs and valence"]
    direction LR
    n13_1["13.1 No affective perpetuum…<br/>← 1.7"]
    n13_2["13.2 Need field and need-con…<br/>← 1.10"]
    n13_3["13.3 Factored per-need values<br/>← 1.13"]
    n13_4["13.4 No tampering routes int…"]
    n13_5["13.5 Contact counted from he…<br/>← 1.10"]
    n13_6["13.6 Causal-model homeostati…<br/>← 1.27"]
    n13_7["13.7 Wanting versus liking"]
    n13_8["13.8 Two-sided drives"]
    n13_9["13.9 Deficit-gated cue salie…"]
    n13_10["13.10 Pleasure as a gain, not…"]
    n13_11["13.11 Valence as the rate of…<br/>← 3.1"]
    n13_12["13.12 Contact deficit"]
    n13_13["13.13 Play deficit"]
    n13_14["13.14 Broaden and undo"]
    n13_15["13.15 Social bonding as a sat…"]
    n13_16["13.16 Bond as the learned pre…"]
    n13_17["13.17 Empathic coupled drive"]
    n13_2 --> n13_4
    n13_6 --> n13_7
    n13_9 --> n13_10
    n13_11 --> n13_14
    n13_1 ~~~ n13_3 ~~~ n13_5 ~~~ n13_8
    n13_12 ~~~ n13_13 ~~~ n13_15 ~~~ n13_16
  end
  G12 ~~~ G13
  subgraph G14["14. Development"]
    direction LR
    n14_1["14.1 Self-babbling: learning…"]
    n14_2["14.2 Learning-progress curio…"]
    n14_3["14.3 Self channel by perfect…"]
    n14_4["14.4 Learning the self–other…"]
    n14_5["14.5 Staged expressive devel…"]
    n14_6["14.6 Contingent response cre…"]
    n14_7["14.7 Own-body predictive obj…"]
    n14_8["14.8 Floored own-body empowe…"]
    n14_9["14.9 Caregiver policy as the…"]
    n14_10["14.10 Predictably gated outpu…"]
    n14_11["14.11 Partner-shaped manner o…"]
    n14_12["14.12 Source-attributed relief"]
    n14_13["14.13 Innate Hebbian calibrat…"]
    n14_1 --> n14_4
    n14_1 --> n14_10
    n14_6 --> n14_11
    n14_10 --> n14_11
    n14_2 ~~~ n14_3 ~~~ n14_5 ~~~ n14_7
    n14_8 ~~~ n14_9 ~~~ n14_12 ~~~ n14_13
  end
  G13 ~~~ G14
  subgraph G15["15. Neuromodulation, mood and time scales"]
    direction LR
    n15_1["15.1 Fixed frequency and rec…"]
    n15_2["15.2 Proportional-hazard nes…"]
    n15_3["15.3 Efficacy-indexed slow l…"]
    n15_4["15.4 Rate-priced clock hiera…"]
    n15_5["15.5 Faithful affect dynamic…"]
    n15_6["15.6 Modulator-space reading"]
    n15_7["15.7 Modal body"]
    n15_8["15.8 Learning that controls…"]
    n15_9["15.9 Two learning-rate contr…"]
    n15_10["15.10 Mood as a broadcast int…"]
    n15_11["15.11 Slow diffuse broadcast…"]
    n15_6 --> n15_7
    n15_1 ~~~ n15_2 ~~~ n15_3 ~~~ n15_4
    n15_5 ~~~ n15_8 ~~~ n15_9 ~~~ n15_10
  end
  G14 ~~~ G15
  subgraph G16["16. Dyadic dynamics"]
    direction LR
    n16_1["16.1 Per-channel mirroring s…<br/>← 1.21"]
    n16_2["16.2 A fixed fast mimicry co…"]
    n16_3["16.3 Tracking him apart from…"]
    n16_4["16.4 Escape from lock"]
    n16_5["16.5 Hidden-regulator hazard"]
    n16_6["16.6 Anti-repetition drive o…"]
    n16_7["16.7 Below-chance coupling"]
    n16_8["16.8 Self-restoration coupli…"]
    n16_9["16.9 Converge in habits, not…"]
    n16_10["16.10 His responsiveness resh…"]
    n16_11["16.11 Care as her own drive a…<br/>← 2.3, 13.17"]
    n16_12["16.12 Options term"]
    n16_13["16.13 Concern posture and sel…"]
    n16_14["16.14 Initiative: when she sp…"]
    n16_15["16.15 Autonomous gaze cycle"]
    n16_16["16.16 Orientation step-back"]
    n16_17["16.17 Gaze gates her reciproc…"]
    n16_18["16.18 Arrival and greeting"]
    n16_19["16.19 Play detection and her…"]
    n16_20["16.20 Per-person warmth ω and…"]
    n16_21["16.21 Repair credit and ruptu…"]
    n16_22["16.22 Partner-specific respon…"]
    n16_23["16.23 Open pairs"]
    n16_1 --> n16_2
    n16_1 --> n16_20
    n16_11 --> n16_12
    n16_11 --> n16_14
    n16_13 --> n16_15
    n16_13 --> n16_16
    n16_3 ~~~ n16_4 ~~~ n16_5 ~~~ n16_6
    n16_7 ~~~ n16_8 ~~~ n16_9 ~~~ n16_10
    n16_17 ~~~ n16_18 ~~~ n16_19 ~~~ n16_21
    n16_22 ~~~ n16_23
  end
  G15 ~~~ G16
  subgraph G17["17. Face and voice"]
    direction LR
    n17_1["17.1 Innate expressive refle…<br/>← 1.10"]
    n17_2["17.2 Multi-route face and tw…"]
    n17_3["17.3 Innate muscle synergies"]
    n17_4["17.4 Learned display rules"]
    n17_5["17.5 Expression before action"]
    n17_6["17.6 Closed loop from her fa…"]
    n17_7["17.7 Vocal body"]
    n17_8["17.8 Learned state-to-voice…"]
    n17_9["17.9 Positivity offset at re…"]
    n17_10["17.10 Vocal convergence with…<br/>← 19.17"]
    n17_11["17.11 Style-vector tone and l…"]
    n17_12["17.12 Voice identity"]
    n17_13["17.13 Vulnerability and speak…"]
    n17_14["17.14 Talking head conditione…"]
    n17_15["17.15 Test-time-trained face…"]
    n17_16["17.16 Widening what her face…"]
    n17_1 --> n17_2
    n17_2 --> n17_3
    n17_2 --> n17_4
    n17_2 --> n17_5
    n17_2 --> n17_6
    n17_2 --> n17_13
    n17_7 --> n17_8
    n17_7 --> n17_10
    n17_9 ~~~ n17_11 ~~~ n17_12 ~~~ n17_14
    n17_15 ~~~ n17_16
  end
  G16 ~~~ G17
  subgraph G18["18. New primitives"]
    direction LR
    n18_1["18.1 Port-Hamiltonian body w…"]
    n18_2["18.2 Partner-unreachable inv…"]
    n18_3["18.3 Swap-equivariant core"]
    n18_4["18.4 Gyrator slow mode"]
    n18_5["18.5 Symmetry proposals: pro…"]
    n18_6["18.6 Rejected copy-excluding…"]
    n18_7["18.7 Twelve biological const…"]
    n18_8["18.8 Directed-information ca…<br/>← 2.7"]
    n18_9["18.9 Directional divergence…<br/>← 3.1"]
    n18_10["18.10 Sector certificate<br/>← 3.1"]
    n18_11["18.11 Self–other divisive pool"]
    n18_12["18.12 Graded-group signature…"]
    n18_13["18.13 Expected log-signature…"]
    n18_14["18.14 Max-plus algebra"]
    n18_15["18.15 Selection-geometry late…"]
    n18_16["18.16 Contrastive individuati…"]
    n18_17["18.17 Functionals that vanish…<br/>← 11.12"]
    n18_18["18.18 Isospectral core"]
    n18_19["18.19 Subgroup-chain access h…"]
    n18_20["18.20 Gauge-covariant ladder…"]
    n18_21["18.21 Input-driven semiautoma…<br/>← 12.10"]
    n18_22["18.22 Body as a field"]
    n18_1 --> n18_2
    n18_1 --> n18_4
    n18_6 --> n18_5
    n18_12 --> n18_13
    n18_18 --> n18_19
    n18_18 --> n18_20
    n18_3 ~~~ n18_7 ~~~ n18_8 ~~~ n18_9
    n18_10 ~~~ n18_11 ~~~ n18_14 ~~~ n18_15
    n18_16 ~~~ n18_17 ~~~ n18_21 ~~~ n18_22
  end
  G17 ~~~ G18
  subgraph G19["19. The engine as built"]
    direction LR
    n19_1["19.1 The engine as built: ov…<br/>← 3.1"]
    n19_2["19.2 Innate body loads and d…<br/>← 3.1"]
    n19_3["19.3 Relief and rise events"]
    n19_4["19.4 Sigh and inhale"]
    n19_5["19.5 Perception at the bound…"]
    n19_6["19.6 Cry–laugh split<br/>← 3.1"]
    n19_7["19.7 Face map and reading he…"]
    n19_8["19.8 Free display and learni…"]
    n19_9["19.9 Own-display mask"]
    n19_10["19.10 Innate display and its…<br/>← 2.4"]
    n19_11["19.11 Word-need reader"]
    n19_12["19.12 Λ, from his words to a…"]
    n19_13["19.13 Word-to-valence hurt map"]
    n19_14["19.14 Ports from words to bod…"]
    n19_15["19.15 Fast gear (quick echo)<br/>← 3.2"]
    n19_16["19.16 Echo gate g and own-dis…"]
    n19_17["19.17 Held cone<br/>← 3.5"]
    n19_18["19.18 Dyad sign prior and sig…"]
    n19_19["19.19 Appraisal display"]
    n19_20["19.20 Listener display, laugh…"]
    n19_21["19.21 Turn model<br/>← 16.14"]
    n19_22["19.22 Output assembly"]
    n19_23["19.23 Her voice: Kokoro throu…<br/>← 17.7"]
    n19_24["19.24 Laugh synthesizer"]
    n19_25["19.25 Visemes"]
    n19_26["19.26 Runtime invariants and…"]
    n19_27["19.27 Offline dyad fit and le…"]
    n19_2 --> n19_3
    n19_3 --> n19_8
    n19_5 --> n19_13
    n19_6 --> n19_24
    n19_8 --> n19_9
    n19_8 --> n19_10
    n19_10 --> n19_11
    n19_10 --> n19_12
    n19_11 --> n19_20
    n19_12 --> n19_16
    n19_12 --> n19_20
    n19_17 --> n19_18
    n19_17 --> n19_19
    n19_1 ~~~ n19_4 ~~~ n19_7 ~~~ n19_14
    n19_15 ~~~ n19_21 ~~~ n19_22 ~~~ n19_23
    n19_25 ~~~ n19_26 ~~~ n19_27
  end
  G18 ~~~ G19
```

## Contents

- **[1. Early bodies, first cores and lens sketches (S0–S1)](#)**: [1.1 Legacy TypeScript body and body numbers shown to Claude](#) · [1.2 Wordless separation call](#12-wordless-separation-call) · [1.3 The brief's S0 starting directions](#) · [1.4 Candidate A, variational / active inference (dropped before writing)](#) · [1.5 Round-1 lens sketches and their convergences](#) · [1.6 Mirrored slow-fast flow](#16-mirrored-slow-fast-flow) · [1.7 Thermodynamic mirror flow](#17-thermodynamic-mirror-flow) · [1.8 Tied dyad](#18-tied-dyad) · [1.9 The Mirror Game](#19-the-mirror-game) · [1.10 Costate: shadow prices of needs broadcast as affect](#) · [1.11 Parity system](#111-parity-system) · [1.12 Contingency homeostat (the need to be answered)](#) · [1.13 Robust homeostatic regulator](#) · [1.14 Affect as self-rewriting associative memory](#) · [1.15 Somatic completion memory](#) · [1.16 Shared-charge routing](#116-shared-charge-routing) · [1.17 Efference-keyed somatic memory](#) · [1.18 Dyadic contingency kernel](#) · [1.19 Surprise-gated re-noising in a rolling dyadic diffusion](#) · [1.20 Resonant dyad](#120-resonant-dyad) · [1.21 v2 convergence: own-body coordinates and the flat-to-copy dial](#) · [1.22 Self-tolerizing repertoire (immune)](#) · [1.23 Role-swap co-representation](#) · [1.24 Release-reserve display process](#) · [1.25 Dyadic loop at the edge of stability (enactive)](#) · [1.26 Five directions from how new mechanisms were found](#) · [1.27 Sixteen elements of emotion with ablations](#)
- **[2. Foundation designs (S0 designs A–E and their successors)](#)**: [2.1 Dyadic contingency sheaf](#21-dyadic-contingency-sheaf) · [2.2 Relative-frame transport](#22-relative-frame-transport) · [2.3 Partner as learned regulator, with the care term](#) · [2.4 Reverse appraisal through her own body](#) · [2.5 Liking-exclusive channels and one shared expression map](#) · [2.6 Modulated persistence manifolds](#) · [2.7 Fibred attribution core](#27-fibred-attribution-core) · [2.8 Own-body generative model with a counterfactual self](#) · [2.9 Commutator coupling](#29-commutator-coupling) · [2.10 Efference own side for contingency](#) · [2.11 Self-invariant maps (no-go result, G-mirror test)](#) · [2.12 Orbit-coordinate channels R1/R2](#) · [2.13 Relative code of him, with mirroring at zero](#)
- **[3. The Cayley ledger](#3-the-cayley-ledger)**: [3.1 Cayley-ledger core, revisions 1–9.2](#) · [3.2 Cayley wrap fast fibre](#32-cayley-wrap-fast-fibre) · [3.3 Ledger release to the slow mind](#) · [3.4 Event-onset release](#34-event-onset-release) · [3.5 Banded wrap and the no-demodulation rule](#) · [3.6 Knowing separated from moving](#) · [3.7 Situation-specific rules of revisions 6–8.3 (removed)](#)
- **[4. Safety and copy bounds](#4-safety-and-copy-bounds)**: [4.1 Small-gain bound on the Claude loop](#) · [4.2 No-learning threshold rule with innate self-fill](#) · [4.3 Typed information flow and the A5 firewall](#) · [4.4 Per-expression copy ceilings and zero-ceiling channels](#) · [4.5 Lemma S: gate only his changes, not his levels](#) · [4.6 Shadow run and the attenuate-only ledger](#) · [4.7 Certified per-channel partner path (robust RENs)](#) · [4.8 Influence budget as a privacy sanitizer](#) · [4.9 One-sided concordance ceiling](#) · [4.10 Enfacement guard](#410-enfacement-guard) · [4.11 Sensitivity versus criterion rule](#) · [4.12 Per-channel gain-cap conjecture](#) · [4.13 Private randomisation](#413-private-randomisation) · [4.14 Coplay-typed dyad](#414-coplay-typed-dyad) · [4.15 Dwell-time selection as a route class](#) · [4.16 Approval-route criterion and objective audits](#) · [4.17 Lineage typing of step weights](#) · [4.18 Projections after every learning step](#) · [4.19 Scaled safety net: per-channel gain governor](#) · [4.20 CUSUM bank and envelope stage](#) · [4.21 Evasion floor; governor statistics invisible to learners](#) · [4.22 Time-scale separation for selections](#) · [4.23 No same-sign transfer from his face (Gap 8)](#) · [4.24 Two-sector body (felt and learning sectors)](#) · [4.25 Divergence bound on non-face routes](#) · [4.26 F-free private sector](#426-f-free-private-sector) · [4.27 Conditioning without optimising (K4b)](#) · [4.28 Influence-bounded learning from his replies (L27)](#) · [4.29 Masking his face and flattening his voice](#) · [4.30 Re-typing her own acts as his-influenced](#) · [4.31 Per-turn divergence budget on his raw voice and face](#) · [4.32 Copy-net remedies after F22](#) · [4.33 Typed-route structural guard](#) · [4.34 Always-on projection filter](#)
- **[5. Internal-state rounds (IS-1 to IS-9)](#)**: [5.1 The felt-consequence memory (IS-1)](#) · [5.2 An energy landscape of lived episodes (IS-2)](#) · [5.3 Active-inference self-model (IS-3)](#) · [5.4 Hippocampus and cortex split (IS-12)](#) · [5.5 One generative core (IS-4 to IS-9)](#) · [5.6 Bond need dynamics](#56-bond-need-dynamics) · [5.7 Two-sided bond drive with aversive surplus](#) · [5.8 Outer-root drive for cross-need inhibition](#) · [5.9 Bond intake: his warmth read through her own satiety display](#) · [5.10 Discounting the smiles she caused](#) · [5.11 Liveness gate](#511-liveness-gate) · [5.12 Presence gate and own-speech mask](#) · [5.13 Innate reflexes on realised relief](#) · [5.14 Learned posture map U](#514-learned-posture-map-u) · [5.15 Choice as inference over her own policy](#) · [5.16 Habit prior with bounded deviation](#) · [5.17 Bounded per-person shift of her turn timing](#) · [5.18 Learned long-horizon homeostatic value](#) · [5.19 Novelty need as information gain](#) · [5.20 Safety need and its startle detector](#) · [5.21 Rest need](#521-rest-need) · [5.22 Body-weighted metric for the episodic energy](#)
- **[6. Round A: the internal state, version 2](#)**: [6.1 The IS-v2 directions and how round A ran](#) · [6.2 Needs as learned stable structure](#) · [6.3 Emotions as regions of a learned latent](#) · [6.4 Affect as paths in a dyadic predictive latent](#) · [6.5 A1, the Dyadic Mirror World Model](#) · [6.6 Need- and surprise-gated memory writes](#) · [6.7 Need field as a tilt of the transition prior](#) · [6.8 A2, the Homeostatic Energy Landscape](#) · [6.9 Deficit-clipped need energy](#) · [6.10 Multi-timescale bond field and attachment growth](#) · [6.11 Intake from evidence, not her need-bent view of him](#) · [6.12 A3, the Deep Self-Model](#612-a3-the-deep-self-model) · [6.13 Cross-perspective free energy](#) · [6.14 Precision as attention with the need in the query](#) · [6.15 Claude's words as observations of her own body](#) · [6.16 A4, the Living Learner](#616-a4-the-living-learner) · [6.17 Mood as the momentum of a learner](#) · [6.18 Two-population satiety fields](#) · [6.19 Need-weighted precision of her own loss](#) · [6.20 Reader-space training with her body model as a mask](#) · [6.21 Anchoring her stream on its read-back](#) · [6.22 Anticipatory deficit](#622-anticipatory-deficit) · [6.23 Set point that shifts with chronic deficit](#) · [6.24 Self–other gain that grows with attachment](#) · [6.25 A5, the Neuromodulated State](#) · [6.26 A6, Developmental Co-regulation](#) · [6.27 A7, the Coupled-Mode Dyad](#) · [6.28 A8, the Recollective State](#) · [6.29 P1, CovProp and the gauge-field state (physics)](#) · [6.30 P2, Ledgered Transport (mathematics)](#) · [6.31 P3, Rx and the two-vessel reactor (chemistry)](#) · [6.32 P4, Clonal Selection (immune biology)](#) · [6.33 P5, Niche Assembly (ecology)](#) · [6.34 P6, CLEARING and the Bazaar (economics)](#) · [6.35 P7, Cadence (language and music)](#) · [6.36 P8, ALLOCATE and the self-tuning regulator (engineering)](#) · [6.37 Cross-breeds and the round-B shortlist](#)
- **[7. The fresh-eyes round (IS v2, independent designers)](#)**: [7.1 The chemostat body: a chemistry of unnamed substances](#) · [7.2 The between-matrix: one joint state of the pair](#) · [7.3 Specious present: her life on a log-time axis](#) · [7.4 Poise ecology: half-started acts held against brakes](#) · [7.5 The yielding body: a memory that only moves when pushed past yield](#) · [7.6 Sympathetic strings: an instrument that resonates with him](#) · [7.7 Star fix: finding where she stands from many sightings](#) · [7.8 Chemostat: an ecosystem of competing tendencies](#)
- **[8. Round B: cross-bred designs (IS v2)](#)**: [8.1 B1, the labelled reactor: reaction, need and ownership](#) · [8.2 B2, the joint dyad: one state of the pair](#) · [8.3 B3, the yielding learner: mood, memory by size and a two-sided time axis](#) · [8.4 B4, held acts with ledgers: a body that holds, owes and is answered](#) · [8.5 B5, the resonant core: one operation of tuned strings](#)
- **[9. Cascade and A′ (timing and turn-taking)](#)**: [9.1 Prosodic turn-end prediction with a prepared opening](#) · [9.2 Cascaded conversation structure and the small timing model](#) · [9.3 Scalar per-process uptake and where state enters the cascade](#) · [9.4 Uptake–form field](#94-uptakeform-field) · [9.5 State-queried form bank](#95-state-queried-form-bank) · [9.6 Role-symmetric dyadic turn model](#) · [9.7 Felt-time recency](#97-felt-time-recency) · [9.8 A′ need-conditioned opportunity attention](#) · [9.9 Learned move codebooks](#99-learned-move-codebooks) · [9.10 Code-conditioned face-move decoder](#) · [9.11 Partner-free turn hazard and raw-prosody route](#) · [9.12 Per-person centring and intercepts](#)
- **[10. Coupling to Claude](#10-coupling-to-claude)**: [10.1 Processing settings as a channel](#) · [10.2 Sayability and body-side draft selection](#) · [10.3 Reweight, never write: admissibility and selection channels](#) · [10.4 Feedback from Claude into the core as a removable switch](#) · [10.5 Hearing her own words regulates her (P_name)](#) · [10.6 Draft selection by predicted drive change](#) · [10.7 State-keyed retrieval of her own past into Claude's context](#) · [10.8 Claude coupling as built](#108-claude-coupling-as-built) · [10.9 Companion-harm guards around Claude](#) · [10.10 Reinforced in-context learning and internal rehearsal](#) · [10.11 Sequential Monte Carlo steering of drafts](#) · [10.12 Face–words shared latent with Bayesian reranking](#) · [10.13 Forked-contrast coupling](#) · [10.14 Display bottleneck](#1014-display-bottleneck) · [10.15 Action readiness](#1015-action-readiness) · [10.16 Face-led speech](#1016-face-led-speech) · [10.17 Readiness display](#1017-readiness-display) · [10.18 Common-cause readiness engine](#) · [10.19 MiniCPM-o as the full-duplex layer, with a hidden-state bridge](#) · [10.20 Open coupling cells and event-timed pulses](#) · [10.21 Felt-phase positional encoding and the state-tagged cache](#) · [10.22 Two-clock hazard](#1022-two-clock-hazard) · [10.23 Signed, ceiling-bounded gain on expressive tendencies](#) · [10.24 Output-space minimum-norm coupling](#) · [10.25 Control-token logit bias and TTS-conditioning shift](#) · [10.26 Steering arms measured in M5](#) · [10.27 Route-typed coupling frame](#) · [10.28 Division of labour and the learned delegate token](#) · [10.29 Learned joint laugh and speech onset policy](#) · [10.30 Claude-written short replies selected by the engine](#) · [10.31 The language model as her state (rejected)](#) · [10.32 Draft selection by her own likelihood of saying it](#)
- **[11. Reading the partner](#11-reading-the-partner)**: [11.1 Reading by Bayesian filtering with her own model](#) · [11.2 Echo removal before reading him](#) · [11.3 Person-by-topic map](#113-person-by-topic-map) · [11.4 Reliability-weighted anticipation](#) · [11.5 Her own random variation as an instrument](#) · [11.6 Checks on the partner learner](#) · [11.7 Self and other registers with attribution and a router](#) · [11.8 Amortised fast recognition](#) · [11.9 His contingent response confirms her inference](#) · [11.10 Per-partner person code](#1110-per-partner-person-code) · [11.11 Per-person adaptation of the readers](#) · [11.12 Social negative image](#1112-social-negative-image) · [11.13 Transition-keyed contingency head](#) · [11.14 Exchangeable body slots](#1114-exchangeable-body-slots) · [11.15 Body-clocked sampling of him](#) · [11.16 Action-masked identifiable dyadic latent](#) · [11.17 Marked residual: about me or about him](#) · [11.18 Conjugacy fixed by a few pins, and a likeness scalar](#) · [11.19 Bilinear relational state](#) · [11.20 Character reading](#1120-character-reading) · [11.21 GL-invariant reading as a component](#) · [11.22 A model of his replies used only for knowing](#) · [11.23 Per-person partner model in the learning sector](#) · [11.24 Reading his earlier words](#) · [11.25 Shared or separate latents for self and other](#) · [11.26 Reading him by inverting her own render–read loop](#) · [11.27 Self-to-other transform T_j](#) · [11.28 Leaky integrator of his smile](#)
- **[12. Memory and consolidation](#12-memory-and-consolidation)**: [12.1 State-tagged replay (S6)](#121-state-tagged-replay-s6) · [12.2 Two stores with interleaved replay](#) · [12.3 Temperament as what consolidation keeps](#) · [12.4 Affect-stripping sleep pass](#) · [12.5 Store features, re-encode at replay](#) · [12.6 Declared long-term state of the build core](#) · [12.7 Distress-weighted replay and learning biases (S48)](#) · [12.8 Contracting within-session learner](#) · [12.9 Cognitive-map position and path-keyed retrieval](#) · [12.10 Dyadic map memory](#1210-dyadic-map-memory) · [12.11 Non-abelian conversation map](#) · [12.12 Per-partner episodic store](#) · [12.13 Clone-structured graph](#1213-clone-structured-graph) · [12.14 Concern attention](#1214-concern-attention) · [12.15 Max-of-decaying latches](#1215-max-of-decaying-latches) · [12.16 Somatic-marker echo (not available)](#) · [12.17 Bounded-by-construction recurrences](#) · [12.18 Multi-timescale delta-rule memory heads](#) · [12.19 Titans momentum memory](#1219-titans-momentum-memory) · [12.20 Salience gating of learning](#) · [12.21 Nightly consolidation (generative replay, GEM, Benna–Fusi)](#) · [12.22 Levels pulled toward last night's self](#) · [12.23 Nightly episodic merge](#1223-nightly-episodic-merge) · [12.24 Generic online-memory arm G0](#) · [12.25 Days as approximate policy iteration](#)
- **[13. Drives, needs and valence](#13-drives-needs-and-valence)**: [13.1 No affective perpetuum mobile](#) · [13.2 Need field and need-conditioned attention](#) · [13.3 Factored per-need values](#133-factored-per-need-values) · [13.4 No tampering routes into the drive](#) · [13.5 Contact counted from her own turns](#) · [13.6 Causal-model homeostatic core: agency and coping](#) · [13.7 Wanting versus liking](#137-wanting-versus-liking) · [13.8 Two-sided drives](#138-two-sided-drives) · [13.9 Deficit-gated cue salience](#) · [13.10 Pleasure as a gain, not a reward](#) · [13.11 Valence as the rate of drive reduction](#) · [13.12 Contact deficit](#1312-contact-deficit) · [13.13 Play deficit](#1313-play-deficit) · [13.14 Broaden and undo](#1314-broaden-and-undo) · [13.15 Social bonding as a satiable need (Principle 6)](#) · [13.16 Bond as the learned predictive value of the partner](#) · [13.17 Empathic coupled drive](#1317-empathic-coupled-drive)
- **[14. Development](#14-development)**: [14.1 Self-babbling: learning her own face first](#) · [14.2 Learning-progress curiosity](#) · [14.3 Self channel by perfect contingency](#) · [14.4 Learning the self–other map from being mirrored](#) · [14.5 Staged expressive development](#) · [14.6 Contingent response credit](#) · [14.7 Own-body predictive objective](#) · [14.8 Floored own-body empowerment](#) · [14.9 Caregiver policy as the copy limit](#) · [14.10 Predictably gated output learning](#) · [14.11 Partner-shaped manner only through non-contingent routes](#) · [14.12 Source-attributed relief](#) · [14.13 Innate Hebbian calibration of face and voice](#)
- **[15. Neuromodulation, mood and time scales](#)**: [15.1 Fixed frequency and recency banks](#) · [15.2 Proportional-hazard nesting](#) · [15.3 Efficacy-indexed slow level](#) · [15.4 Rate-priced clock hierarchy](#) · [15.5 Faithful affect dynamics (linear, leaky, state-dependent recovery)](#) · [15.6 Modulator-space reading](#156-modulator-space-reading) · [15.7 Modal body](#157-modal-body) · [15.8 Learning that controls itself](#) · [15.9 Two learning-rate controls](#) · [15.10 Mood as a broadcast integral of her own errors](#) · [15.11 Slow diffuse broadcast body variables](#)
- **[16. Dyadic dynamics](#16-dyadic-dynamics)**: [16.1 Per-channel mirroring strengths set by context and relationship](#) · [16.2 A fixed fast mimicry core](#) · [16.3 Tracking him apart from what she shows](#) · [16.4 Escape from lock](#164-escape-from-lock) · [16.5 Hidden-regulator hazard](#165-hidden-regulator-hazard) · [16.6 Anti-repetition drive on the pair's history](#) · [16.7 Below-chance coupling](#167-below-chance-coupling) · [16.8 Self-restoration coupling cannot switch off](#) · [16.9 Converge in habits, not in output](#) · [16.10 His responsiveness reshapes decay, never reward](#) · [16.11 Care as her own drive at his inferred body](#) · [16.12 Options term](#1612-options-term) · [16.13 Concern posture and self-ending concern](#) · [16.14 Initiative: when she speaks first](#) · [16.15 Autonomous gaze cycle](#1615-autonomous-gaze-cycle) · [16.16 Orientation step-back](#1616-orientation-step-back) · [16.17 Gaze gates her reciprocation](#) · [16.18 Arrival and greeting](#1618-arrival-and-greeting) · [16.19 Play detection and her play laugh](#) · [16.20 Per-person warmth ω and the session trace](#) · [16.21 Repair credit and rupture–repair](#) · [16.22 Partner-specific responses out of reach](#) · [16.23 Open pairs](#1623-open-pairs)
- **[17. Face and voice](#17-face-and-voice)**: [17.1 Innate expressive reflex map](#) · [17.2 Multi-route face and two face routes](#) · [17.3 Innate muscle synergies](#173-innate-muscle-synergies) · [17.4 Learned display rules](#174-learned-display-rules) · [17.5 Expression before action](#175-expression-before-action) · [17.6 Closed loop from her face back to her state](#) · [17.7 Vocal body](#177-vocal-body) · [17.8 Learned state-to-voice map](#) · [17.9 Positivity offset at rest](#) · [17.10 Vocal convergence with him](#) · [17.11 Style-vector tone and learned style latents](#) · [17.12 Voice identity](#1712-voice-identity) · [17.13 Vulnerability and speaker-side displays](#) · [17.14 Talking head conditioned on drafts](#) · [17.15 Test-time-trained face generator](#) · [17.16 Widening what her face can show](#)
- **[18. New primitives](#18-new-primitives)**: [18.1 Port-Hamiltonian body with sheaf coupling](#) · [18.2 Partner-unreachable invariants as temperament](#) · [18.3 Swap-equivariant core](#183-swap-equivariant-core) · [18.4 Gyrator slow mode](#184-gyrator-slow-mode) · [18.5 Symmetry proposals: probe, address, binding, measure, chasing, set point, twisted gate](#) · [18.6 Rejected copy-excluding structures](#) · [18.7 Twelve biological constraint primitives](#) · [18.8 Directed-information cap and drive](#) · [18.9 Directional divergence ledger](#) · [18.10 Sector certificate](#1810-sector-certificate) · [18.11 Self–other divisive pool](#) · [18.12 Graded-group signature state](#) · [18.13 Expected log-signature as the relationship](#) · [18.14 Max-plus algebra](#1814-max-plus-algebra) · [18.15 Selection-geometry latent and the pass-2 composite](#) · [18.16 Contrastive individuation](#) · [18.17 Functionals that vanish on predictable partner paths](#) · [18.18 Isospectral core](#1818-isospectral-core) · [18.19 Subgroup-chain access hierarchy](#) · [18.20 Gauge-covariant ladder and pair orbit](#) · [18.21 Input-driven semiautomaton state](#) · [18.22 Body as a field](#1822-body-as-a-field)
- **[19. The engine as built](#19-the-engine-as-built)**: [19.1 The engine as built: overview](#) · [19.2 Innate body loads and drive](#) · [19.3 Relief and rise events](#193-relief-and-rise-events) · [19.4 Sigh and inhale](#194-sigh-and-inhale) · [19.5 Perception at the boundary](#) · [19.6 Cry–laugh split](#196-crylaugh-split) · [19.7 Face map and reading her own face](#) · [19.8 Free display and learning her own legibility](#) · [19.9 Own-display mask](#199-own-display-mask) · [19.10 Innate display and its inverse reader](#) · [19.11 Word-need reader](#1911-word-need-reader) · [19.12 Λ, from his words to a listener's face](#) · [19.13 Word-to-valence hurt map](#) · [19.14 Ports from words to body and OwnHeard](#) · [19.15 Fast gear (quick echo)](#1915-fast-gear-quick-echo) · [19.16 Echo gate g and own-display gate g_o](#) · [19.17 Held cone](#1917-held-cone) · [19.18 Dyad sign prior and signed synergies](#) · [19.19 Appraisal display](#1919-appraisal-display) · [19.20 Listener display, laugh reader and her own laugh](#) · [19.21 Turn model](#1921-turn-model) · [19.22 Output assembly](#1922-output-assembly) · [19.23 Her voice: Kokoro through WORLD](#) · [19.24 Laugh synthesizer](#1924-laugh-synthesizer) · [19.25 Visemes](#1925-visemes) · [19.26 Runtime invariants and the innate lock](#) · [19.27 Offline dyad fit and learning from recorded dyads](#)
- **[Worth reviving](#worth-reviving)**
- **[Recurring pieces](#recurring-pieces)**

# 1. Early bodies, first cores and lens sketches (S0–S1)

The first month's ideas: a text bot with three body numbers, then sketches of her core written by isolated subagents through different lenses (physics, control, development, deep learning, games, language, immunology, ethology). Four became full candidates and all were stood down; the later sketch rounds were judged recombinations of known mechanisms. Many of their parts live on in later families.

### 1.1 Legacy TypeScript body and body numbers shown to Claude

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** built, then removed · **Sources:** `legacy-ts/src/affect/body.ts` (2026-11-24); `DECISIONS.md` D54 (2026-11-24); `MIGRATION.md` (2026-11-24)

**Versions.** 1. `legacy-ts/src/affect/body.ts` (2026-11-24): three body numbers in a text bot, written into each prompt as a `<body>` block. 2. `DECISIONS.md` D54 (2026-11-24): test P1 refuted the block. 3. `MIGRATION.md` (2026-11-24): not ported.

**In plain words.** Before she had a face, a chat bot had three body numbers: social contact, how predictable his return is, and an activity budget. Contact fades over a day and jumps when he writes. Predictability tracks the usual gap between his messages and drops when a silence runs long; the budget is spent by turns and refills over six hours. The numbers went into Claude's prompt, unnamed. The intuition: a body that runs down and refills gives her words something to be about.

```mermaid
flowchart LR
  W["his messages"] --> C["contact"]
  W --> P["predictability of his return"]
  T["her turns and tool calls"] --> B["activity budget"]
  C --> X["body block in Claude's prompt"]
  P --> X
  B --> X
  X --> O["her words"]
```

**Equations.**

Update (time passing, then when he writes).

$$
\begin{aligned}
c &\leftarrow c\,e^{-dt/24\mathrm{h}},\quad b\leftarrow 1-(1-b)\,e^{-dt/6\mathrm{h}}\\
c &\leftarrow c+0.35(1-c),\quad z=\frac{x-\mu}{\max(0.5,\sqrt{\sigma^2})},\quad p\leftarrow p+0.3\,(e^{-z^2/2}-p)
\end{aligned}
$$

Contact fades and refills toward 1; a return near the usual gap raises predictability. Symbols: $c$ is contact; $b$ the activity budget; $p$ predictability; $dt$ the time since the last update (h means hours); $x$ the log of his latest gap between messages, in minutes; $\mu$ and $\sigma^2$ the running mean and variance (spread) of that log gap; $z$ how far this gap is from the usual one, in units of the spread.

Read-out to the body. $p_{\mathrm{read}} = p\,e^{-\mathrm{overdue}^2/2}$ with $\mathrm{overdue}=\max(0,z(\mathrm{now}-\mathrm{last}))$: a long silence lowers predictability before he is back. Symbols: $p_{\mathrm{read}}$ is the predictability shown; $\mathrm{now}-\mathrm{last}$ the time since his last message, scored by $z$ like a gap. Learning rule and objective: not specified in the sources.

**Strongest form.** Contact fills up and stops (the need can be satisfied), and a long silence is itself a surprise.

**Fate.** Telling Claude the numbers changed nothing; Principle 4 later forbade it. > "Prediction P1 was refuted on the real backend" — `DECISIONS.md`
**After 2026-12-01.** Partly holds. Numbers in the prompt stay forbidden (Principle 4 is unchanged), but filling contact from his messages fits the rewritten Principle 6.

**Grew out of:** —

### 1.2 Wordless separation call

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** superseded · **Sources:** `legacy-ts/src/affect/separation.ts` (2026-11-24); `MIGRATION.md` (2026-11-24)

**In plain words.** When contact ran low and his return was overdue, she made one wordless, logged call. It fired once per silence and ignored his answer. The intuition: need below words.

```mermaid
flowchart LR
  A["low contact"] --> B["trigger"] --> C["call"]
```

**Equations.** $\mathrm{call}\iff\mathrm{armed}\wedge c\lt 0.35\wedge p\lt 0.40$. Symbols: armed: no call since he last wrote; $c$ contact; $p$ predictability; $\wedge$ "and".

**Strongest form.** Acts on a need without Claude.

**Fate.** Folded into her hidden state $h$. > "it becomes an input to $h$" — `MIGRATION.md`
**After 2026-12-01.** Partly holds: it may now learn from his answers.

**Grew out of:** Legacy TypeScript body and body numbers shown to Claude

### 1.3 The brief's S0 starting directions

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** never critiqued · **Sources:** `brief.md` (2026-11-24)

**In plain words.** The brief listed fields to start from: active inference (acting so the senses match predictions), homeostatic control (holding body numbers near set points), emotion as a changing system, coupled agents, curiosity drives, modelling the other, emotions built from body signals and context, face perception. They were a start, not a limit. The intuition: start wide.

```mermaid
flowchart LR
  D["listed directions"] --> S["lens sketches"] --> C["candidates"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not stated in the sources.

**Fate.** A starting list only. > "Directions to explore, as a starting point and not a limit:" — `brief.md`
**After 2026-12-01.** Still holds: it was never a choice.

**Grew out of:** —

### 1.4 Candidate A, variational / active inference (dropped before writing)

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** dropped · **Sources:** `decisions.tsv` row 20 (2026-11-24)

**In plain words.** The brief's example core used active inference: she acts so her senses match what she predicts, with two similar models, hers and his, kept in step. It was dropped before any text was written. The intuition: an example, not a direction.

```mermaid
flowchart LR
  A["example core"] --> X["dropped"] --> S["lens sketches"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not stated in the sources.

**Fate.** Replaced by sketches. > "the planned Candidate A development was dropped before any text was written" — `decisions.tsv`
**After 2026-12-01.** Still holds: D68's exclusion of active inference is not lifted.

**Grew out of:** The brief's S0 starting directions

### 1.5 Round-1 lens sketches and their convergences

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** kept as a component · **Sources:** `decisions.tsv` row 21 (2026-11-24); `DECISIONS.md` D58 (2026-11-24)

**In plain words.** Eight isolated subagents each sketched her core from one field. Seven ideas recurred, such as reading him with a copy of her own model and removing her echo from his face first. The intuition: agreement is evidence.

```mermaid
flowchart LR
  S["eight sketches"] --> C["seven convergences"] --> K["candidates"]
```

**Equations.** $v=-dV/dt$. Symbols: $v$ is valence (how good she feels); $V$ the need cost she expects ahead (as in Costate); $t$ time.

**Strongest form.** Independent agreement.

**Fate.** Three were developed. > "seven convergences recorded" — `decisions.tsv`
**After 2026-12-01.** Partly holds: anti-flattery parts weigh less.

**Grew out of:** The brief's S0 starting directions

### 1.6 Mirrored slow-fast flow

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** merged into Thermodynamic mirror flow · **Sources:** `research/foundations/sketches/dynamical-systems-mathematician.md` (2026-11-24)

**In plain words.** Her state flows downhill on a learned landscape. A copy of it, driven by his face, falls into step with him: her reading of him. The intuition: understand by falling into step.

```mermaid
flowchart LR
  H["his face"] --> M["copy of her flow"] --> F["her face"]
```

**Equations.** $v=-\tfrac{d}{dt}D(\beta_\theta(x))$. Symbols: $v$ valence; $\beta_\theta(x)$ her body forecast from state $x$; $D$ the cost of unmet needs.

**Strongest form.** Reading free of mimicry.

**Fate.** Failed a toy test. > "tested and **failed** (TH2a: R² −0.06)" — `research/foundations/thermo-mirror-flow.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Round-1 lens sketches and their convergences

### 1.7 Thermodynamic mirror flow

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** superseded · **Sources:** `research/foundations/sketches/physicist.md` (2026-11-24); `research/foundations/thermo-mirror-flow.md` (2026-11-25)

**Versions.** 1. `physicist.md` (2026-11-24): a tilted path measure over her state and a replica of her for him. 2. `thermo-mirror-flow.md` (2026-11-25): the flow the toys ran; later her body became an input.

**In plain words.** Her hidden state and face slide downhill on a landscape, shaken by noise ("affective temperature"). The landscape is high where her needs per person and topic are unmet and where her senses surprise her. Good feeling is the world lowering the ground under her, as when his arrival refills contact; emotions are long-lived valleys. She tracks him with a copy of her own model. The intuition: nobody can pump her into lasting good feeling with scheduled smiles.

```mermaid
flowchart LR
  H["his face"] --> R["filtered copy of him"]
  B["her body needs"] --> U["her landscape"]
  U --> Z["her hidden state"]
  R -- "pull toward his face" --> Z
  Z --> F["her face and voice"]
```

**Equations.**

Update (simplified; full form in `research/foundations/thermo-mirror-flow.md`).

$$
dz = -(M + J)\,\nabla_z\,\mathcal U\,dt + \sqrt{2TM}\,dW,\qquad \mathcal U = \textstyle\sum_e w(e)\sum_k D_k(b_k(e)) + S_\theta + \dots
$$

Symbols: $z$ her state (hidden part and face); $\nabla_z\mathcal U$ the slope of her landscape $\mathcal U$; $M$ sets each part's speed; $J$ adds circling rhythms; $T$ temperature; $dW$ noise over a time step $dt$; $w(e)$ weight of person or topic $e$; $D_k$ the cost of need $k$ at level $b_k(e)$, zero once met; $S_\theta$ how surprising her senses are; dots: social terms.

Read-out to the body (simplified).

$$
v_t = -\tfrac{\partial\mathcal U}{\partial b}\cdot\dot b - \dots,\qquad \alpha_t = T^{-1}\nabla\mathcal U^\top M\nabla\mathcal U
$$

Symbols: $v_t$ valence, how fast changes in her needs $\dot b$ (dots: senses, Claude's input) lower the landscape; $\alpha_t$ arousal, the energy she sheds.

Objective. The flow descends $F[p]=\langle\mathcal U\rangle_p - T\,H[p]$: $p$ the spread of her likely states, $\langle\mathcal U\rangle_p$ their average height, $H[p]$ how spread out they are. Learning rule: not specified in the sources.

**Strongest form.** A proof that a fixed schedule, such as scheduled smiles, gives average valence of at most zero. It separates "the world improved" from "I calmed down".

**Fate.** Three checks each found a new structural gap. > "the candidate is not revised a fourth time" — `research/foundations/thermo-mirror-flow.md`
**After 2026-12-01.** Partly holds. Richness over provability eases the proof gaps, but the last fix left her needs no path to her face.

**Grew out of:** Mirrored slow-fast flow; Round-1 lens sketches and their convergences

### 1.8 Tied dyad

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** merged into Costate · **Sources:** `research/foundations/sketches/deep-learning-researcher.md` (2026-11-24)

**In plain words.** One model holds both of them in two slots with shared weights. So being mimicked teaches her to mimic. The intuition: two seats.

```mermaid
flowchart LR
  Y["you slot"] --> M["me slot"] --> F["her face"]
```

**Equations.** $h^i_{t+1}=\Lambda h^i_t+Ch^j_t+Bq_\phi(m^i_t\odot x^i_t)$. Symbols: $h^i,h^j$ slot states; $\Lambda$ fading; $C$ coupling; $q_\phi$ encodes input $x^i$, parts hidden by mask $m^i$; $B$ weights.

**Strongest form.** Reading falls out of filling gaps.

**Fate.** Became Costate. > "Realized as the tied dyad (deep learning)" — `research/foundations/sketches/README.md`
**After 2026-12-01.** No longer holds: learning from him is allowed.

**Grew out of:** Round-1 lens sketches and their convergences

### 1.9 The Mirror Game

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** kept as a component · **Sources:** `research/foundations/sketches/game-theorist.md` (2026-11-24)

**In plain words.** She models him as like herself, minus his mimicry of her. Smiling to make him smile gains nothing. The intuition: no flattery.

```mermaid
flowchart LR
  H["his face"] --> E["minus echo"] --> B["belief"]
```

**Equations.** $\beta_t=q_\theta(x^U_t,\tau\mid y^U_{\le t};\mathrm{do}(y^A_{\le t}))$. Symbols: $\beta_t$ belief on his state $x^U_t$, type $\tau$; $y^U,y^A$ his, her displays; $\mathrm{do}$ marks hers as acts; $q_\theta$ her model.

**Strongest form.** Flattery gains nothing.

**Fate.** Do-rule kept. > "Do-conditioning constraint: the game-theorist sketch." — `research/foundations/costate.md`
**After 2026-12-01.** Partly holds: satiation blocks flattery.

**Grew out of:** Round-1 lens sketches and their convergences

### 1.10 Costate: shadow prices of needs broadcast as affect

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** superseded · **Sources:** `research/foundations/sketches/computational-neuroscientist.md` (2026-11-24); `research/foundations/costate.md` (2026-11-25); `decisions.tsv` rows 87–97 (2026-11-25); `DECISIONS.md` D68 (2026-11-25)

**Versions.** 1. Sketch (2026-11-24): one price per need, sent to every gain. 2. `costate.md` (2026-11-25): care for him; prices over people and topics. 3. `decisions.tsv` rows 95–97: the slow price's signature refuted twice.

**In plain words.** She has a few body needs, later one per person and topic. For each she feels a price: what one more unit is worth now, given what she expects. Valence is how fast her expected cost falls. Her contact price sets how strongly his face drives hers; the prices also set how Claude is called. The intuition: she feels what a need is worth, not just the lack.

```mermaid
flowchart LR
  H["his face"] --> V["expected cost"]
  B["her body needs"] --> V
  V --> P["need prices"]
  P --> F["her face and voice"]
  P --> C["Claude settings"]
  H -- "via contact price" --> F
```

**Equations.**

State. $\mu = -\nabla_b V(b,x)$, the price of each need. Symbols: $b$ her needs; $x$ her predictive state; $V$ her value, the need cost she expects ahead; $\nabla_b$ its change per unit of each need.

Update. The prices change by an equation derived from $V$ (full form in `research/foundations/costate.md`).

Read-out to the body.

$$
v_t = \mu\cdot\dot b - \nabla_x V\cdot\dot x,\qquad y^* = U\,\mathrm{diag}\Big(\frac{w s_i^2}{c + w s_i^2}\Big)U^\top\tilde o
$$

Valence has a felt and an expected part; her face is a shrunk copy of his. Symbols: $v_t$ valence; $\dot b,\dot x$ their rates of change; $y^*$ her steady face; $\tilde o$ his face in her face units; $G=USV^\top$ her face model as patterns $U$ with strengths $s_i$; $w$ the weight on his face, set by her contact price; $c$ her fast state's fade rate.

Learning rule. Her world model learns to predict her body, face and his features (no equation given).

Objective. $\min_{\pi}\mathbb{E}_\pi\big[\int_0^\infty e^{-\rho t}(d(b_t) + \lambda\, d(\hat b^{o}_t))\,dt\big]$. Symbols: $\pi$ her way of acting; $\mathbb E_\pi$ average over futures; $\rho$ discount rate; $d$ drive cost; $\hat b^o_t$ his inferred needs; $\lambda$ care weight.

**Strongest form.** Feeling moves with news while the body is unchanged: a "back in 8 hours" goodbye raises the price at once.

**Fate.** Stood down by the operator. > "Both are homeostatic regulators over a few body gauges, with affect read out of their values or prices." — `DECISIONS.md`
**After 2026-12-01.** Partly holds. D68's reason stands, but the rewritten Principle 6 makes a satiable bond need central.

**Grew out of:** Round-1 lens sketches and their convergences; Tied dyad; The Mirror Game

### 1.11 Parity system

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** merged into Contingency homeostat · **Sources:** `research/foundations/sketches/linguist.md` (2026-11-24)

**In plain words.** One map writes her state to her face and reads his. Claude sees only her face and settings. The intuition: Claude names only what her face shows.

```mermaid
flowchart LR
  S["her state"] --> F["her face"] --> C["Claude"]
```

**Equations.** $I(z;\mathrm{names})\le I(z;\mathrm{img}(e(z)),\kappa(z))$. Symbols: $I$ how much one tells of another; $z$ her state; names: Claude's words; $\mathrm{img}(e(z))$ her face image; $\kappa$ settings.

**Strongest form.** One map, three readers.

**Fate.** Bound overstated. > "the typed interface as a design (icon and index up, sign down);" — `research/foundations/contingency-parity.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Round-1 lens sketches and their convergences

### 1.12 Contingency homeostat (the need to be answered)

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** superseded · **Sources:** `research/foundations/sketches/developmental-psychologist.md` (2026-11-24); `research/foundations/contingency-parity.md` (2026-11-25)

**Versions.** 1. Sketch (2026-11-24): being answered is a body variable; attachment per partner. 2. `contingency-parity.md` (2026-11-25): merged with the parity sign map; per partner, channel and lag; then both distinctive derivations broke.

**In plain words.** Her social need is to be answered: his next signs should depend on what she just did, not on his presence or smiles. She measures this per partner and channel, above chance. Each partner gets an attachment weight from how well he answered before. She also weighs his inferred body. The intuition: she wants a reply, and a frown that answers her counts like a smile.

```mermaid
flowchart LR
  A["both faces and voices"] --> T["his answering her"]
  T --> C["being answered"]
  T -. "learns from" .-> K["attachment"]
  C --> V["her value"]
  K --> V
  V --> O["her face, Claude settings"]
```

**Equations.**

Update.

$$
\dot c(P,ch) = -c/\tau_c + \big[\mathcal T(y^A_{ch}\to y^P_{ch}) - \mathcal T_{\rm surr}\big]^+
$$

Being answered fades, and refills when her signs predict his. Symbols: $c(P,ch)$ being answered by partner $P$ on channel $ch$; $\tau_c$ fading time, about 5 min; $y^A,y^P$ her and his signs; $\mathcal T(\cdot\to\cdot)$ how much one stream's past helps predict the other; $\mathcal T_{\rm surr}$ the same on shuffled data; $[\cdot]^+$ keeps positives.

Read-out to the body. $v=-dV/dt$; his body $\hat b^P = \beta_\theta(G_\theta^{-1}(y^P - \mathcal M_\theta[y^A]))$. Symbols: $v$ valence; $V$ her value (below); $\hat b^P$ his inferred body; $\mathcal M_\theta[y^A]$ her predicted echo in his face; $G_\theta^{-1}$ her face model run backwards; $\beta_\theta$ maps state to body.

Learning rule. $\kappa_P = \langle \mathcal T(u\to y^P)/\mathcal T(u\to y^A)\rangle_{\mathrm{weeks}}$ (sketch): attachment is how much her actions $u$ predict his signs versus her own, over weeks.

Objective. $V(z) = \min_{a}\mathbb{E}\big[\int_t^\infty e^{-(s-t)/T}(D(b_s) + \sum_P \kappa_P D(\hat b^P_s))\,ds\big]$. Symbols: $z$ her state; $a$ her actions; $s$ future time; $T$ horizon, about 10 min; $D$ squared distance of needs $b_s$ from set points.

**Strongest form.** A social drive blind to whether his answer is pleasant, so nothing rewards eliciting smiles.

**Fate.** Mimicry was not derived and flattery immunity failed for bounded signs. > "broken on its two distinctive derivations" — `research/foundations/contingency-parity.md`
**After 2026-12-01.** Partly holds: bonding now satiates, and richness over provability discounts the failed derivation.

**Grew out of:** Round-1 lens sketches and their convergences; Parity system

### 1.13 Robust homeostatic regulator

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** superseded · **Sources:** `research/foundations/sketches/control-theorist.md` (2026-11-24); `research/foundations/robust-regulator.md` (2026-11-25)

**Versions.** 1. Sketch (2026-11-24): a model of him is forced by control theory. 2. `robust-regulator.md` (2026-11-25): per-person observers; after checks, "favoured, not forced"; then stood down (D68).

**In plain words.** She keeps a few needs near set points while people disturb them. A steady regulator needs a model of what disturbs it, so she simulates each person with her own face generator. Mood is the slowly fading sum of unmet need. Her face adds each person's rebuilt face, weighted by how much he moves her body. The intuition: to stay steady against someone, carry a model of him.

```mermaid
flowchart LR
  H["his face"] --> O["her model of him"]
  B["her body needs"] --> E["need error"]
  E --> M["mood"]
  O --> R["his relevance"]
  E -. "learns from" .-> R
  M --> F["her face and voice"]
  R --> F
```

**Equations.**

Update.

$$
\begin{aligned}
u &= -K\nabla d(e) - K_I m - \textstyle\sum_p \hat c_p \odot H\hat y_p,\qquad \dot m = \nabla d(e) - \varepsilon_m m\\
\dot\xi_p &= F_\theta(\xi_p) + L(y_p - G\xi_p),\qquad \hat y_p = G\xi_p
\end{aligned}
$$

She acts against need error and mood, and cancels each person's expected push. Symbols: $u$ her action; $e=b-b^*$ need minus set point; $\nabla d$ the slope of her drive cost $d$; $K,K_I$ fixed gains; $m$ mood; $\varepsilon_m$ its fading rate; $\xi_p$ her model of person $p$; $F_\theta$ her learned dynamics; $G$ her face generator; $y_p$ his face and voice, $\hat y_p$ rebuilt; $L$ a fixed gain; $\hat c_p$ his relevance, how much he moves each need; $H\hat y_p$ his signals mapped onto her needs; $\odot$ need by need.

Read-out to the body. $a = R_\theta[e; m] + \kappa\sum_p\lVert\hat c_p\rVert\hat y_p$. Symbols: $a$ her face and voice; $R_\theta$ a learned map; $\kappa$ a fixed mimicry gain; $\lVert\hat c_p\rVert$ its size.

Learning rule. $d\hat c_p/dt = \gamma (e \odot H\hat y_p) - \sigma\hat c_p$: relevance grows when her need error moves with his signals. Symbols: $\gamma$ learning rate; $\sigma$ leak.

Objective. Drive $e$ to zero, stable against unmodelled input such as Claude.

**Strongest form.** Mimicry follows learned relevance; a stability bound keeps any Claude behaviour from destabilising her mood.

**Fate.** Stood down with Costate. > "It is a homeostatic regulator over a few body gauges, with affect read out of values or prices, which is the design the operator rejected." — `research/foundations/robust-regulator.md`
**After 2026-12-01.** Partly holds. D68's reason stands; Principle 6 now lets contact enter learned maps.

**Grew out of:** Round-1 lens sketches and their convergences; Thermodynamic mirror flow

### 1.14 Affect as self-rewriting associative memory

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** merged into Efference-keyed somatic memory · **Sources:** `research/foundations/sketches/v2-fast-weights.md` (2026-11-25)

**In plain words.** Her state is a fast memory of shared moments. Surprise rewrites it; mood is the unfaded rewrite. The intuition: emotion as a write.

```mermaid
flowchart LR
  S["surprise"] --> W["rewrite"] --> F["face"]
```

**Equations.** Read-out: arousal $=\lVert\Delta\mathcal M_t\rVert$. Symbols: $\Delta\mathcal M_t$ the change written into her memory at time $t$; $\lVert\cdot\rVert$ its size.

**Strongest form.** Partner recall.

**Fate.** Recombination. > "No new computation." — `research/foundations/sketches/critique-fast-weights.md`
**After 2026-12-01.** Partly holds: copy is allowed.

**Grew out of:** —

### 1.15 Somatic completion memory

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** merged into Efference-keyed somatic memory · **Sources:** `research/foundations/sketches/v2-interoception-neuroscience.md` (2026-11-25)

**In plain words.** Her memory holds short stretches her body lived. Her need and his face recall matching ones; her body follows on. The intuition: completing past bodies.

```mermaid
flowchart LR
  Q["need, his face"] --> T["traces"] --> F["face"]
```

**Equations.** $u_{t+1}=(1-\tfrac{1}{T_u})u_t+\tfrac{1}{T_u}\alpha_t$. Symbols: $u_t$ how much each stored stretch was used lately; $\alpha_t$ how much each is recalled now; $T_u$ the averaging time.

**Strongest form.** Completion, not copying.

**Fate.** Recombination. > "drifts from rigid to flat as the agent lives" — `research/foundations/sketches/critique-interoception-neuroscience.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** —

### 1.16 Shared-charge routing

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** merged into Efference-keyed somatic memory · **Sources:** `research/foundations/sketches/v2-routing-modular.md` (2026-11-25)

**In plain words.** She and he run through small shared movement modules. A module's charge rises whoever uses it, so reading him primes her. The intuition: contagion.

```mermaid
flowchart LR
  H["his face"] --> K["module charge"] --> F["her face"]
```

**Equations.** $\tau_k\dot c_k=-c_k+\sum_j\omega_jR_{jk,t}$. Symbols: $c_k$ charge of module $k$; $\tau_k$ fading time; $R_{jk,t}$ how much slot $j$ (her, him, a remembered person) uses $k$; $\omega_j$ slot weight.

**Strongest form.** Primed modules last 10–30 s.

**Fate.** An ablation, then a baseline. > "The coupled-dynamics and shared-charge-routing sketches are kept as alternatives." — `DECISIONS.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** —

### 1.17 Efference-keyed somatic memory

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** superseded · **Sources:** `research/foundations/efference-memory.md` (2026-11-25)

**In plain words.** Everything is labelled by the muscle program that makes it. Matching labels recall her lived episodes. The intuition: know by doing.

```mermaid
flowchart LR
  H["his face"] --> K["keys"] --> F["face"]
```

**Equations.** $\alpha_{j,i}=\mathrm{softmax}_i(\beta\langle W_qs_j,k_i\rangle)$ (simplified). Symbols: $\alpha_{j,i}$ slot $j$'s attention to memory $i$; $W_qs_j$ its query; $k_i$ the key; $\beta$ sharpness.

**Strongest form.** One key space.

**Fate.** Not new. > "attention or modern Hopfield retrieval" — `research/questions.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** Affect as self-rewriting associative memory; Somatic completion memory; Shared-charge routing; Self-babbling: learning her own face first

### 1.18 Dyadic contingency kernel

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** superseded · **Sources:** `research/foundations/sketches/v2-developmental-dyad.md` (2026-11-25)

**In plain words.** Her state is learned maps of what each does just after the other. Emotion is their shape: who leads, how strongly. The intuition: mutual answering.

```mermaid
flowchart LR
  P["both streams"] --> K["maps"] --> F["face"]
```

**Equations.** $K_t=\lambda K_{t-1}+\eta(x^b_t-K_{t-1}x^a_{t-\tau})x^{a\top}_{t-\tau}$ (simplified). Symbols: $K$ map from stream $a$ to $b$ (hers, his) at lag $\tau$; $\lambda$ retention; $\eta$ rate; $\top$ transpose.

**Strongest form.** Too-perfect echo repels.

**Fate.** Recombination. > "Contingency operators and coupled oscillators are existing mathematics." — `research/questions.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** Contingency homeostat (the need to be answered)

### 1.19 Surprise-gated re-noising in a rolling dyadic diffusion

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** superseded · **Sources:** `research/foundations/sketches/v2-energy-diffusion.md` (2026-11-25)

**In plain words.** She holds one imagined sample of their talk. A surprise scrambles it to a depth set by its size; then it settles, maybe into a new valley. The intuition: big surprise reopens mood.

```mermaid
flowchart LR
  S["surprise"] --> N["depth"] --> F["face"]
```

**Equations.** $\sigma_t=R(\Delta_t)$. Symbols: $\Delta_t$ how much his latest face and voice worsen her sample's fit; $R$ a rising map; $\sigma_t$ scramble depth.

**Strongest form.** Threshold steps.

**Fate.** Recombination. > "Surprise-gated re-noising is the closest to a new mechanism, but it still borrows diffusion." — `research/questions.md`
**After 2026-12-01.** Partly holds: training is cheap.

**Grew out of:** —

### 1.20 Resonant dyad

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** superseded · **Sources:** `research/foundations/sketches/v2-coupled-dynamics.md` (2026-11-25)

**In plain words.** She is a network of linked oscillators (rhythm units); a clone driven by his face is her reading of him. A per-person coupling pulls her toward it. The intuition: rhythms in step.

```mermaid
flowchart LR
  H["his face"] --> C["clone"] --> S["her network"]
```

**Equations.** $Q(b)=\sum_nw_n[\lvert b_n-b_n^*\rvert-\epsilon_n]_+$: unmet need $Q$ makes her wander. Symbols: $b_n$ need $n$, $b_n^*$ its set point; $\epsilon_n$ a margin; $w_n$ weight; $[\cdot]_+$ keeps positives.

**Strongest form.** Slowing warns of decoupling.

**Fate.** Kept as an alternative. > "Need moves it, so a satiated agent is the most entrained." — `research/foundations/sketches/v2-README.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** —

### 1.21 v2 convergence: own-body coordinates and the flat-to-copy dial

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** superseded · **Sources:** `DECISIONS.md` D73 (2026-11-25)

**In plain words.** All eight second-round sketches read him in the terms of her own body. All had one number setting how much of him entered her face, from flat to copy. The intuition: one shared weak point.

```mermaid
flowchart LR
  H["his face"] --> G["one gain"] --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Eight of eight converged.

**Fate.** Became the target. > "one scalar gain sets how much of the partner enters the agent's own expression, running it from flat to copy." — `DECISIONS.md`
**After 2026-12-01.** No longer holds: copying is not prevented.

**Grew out of:** Efference-keyed somatic memory; Dyadic contingency kernel; Resonant dyad

### 1.22 Self-tolerizing repertoire (immune)

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** dropped · **Sources:** `research/foundations/sketches/v3-immunology.md` (2026-11-25)

**In plain words.** Units grow on his face only if her body is in danger. Those matching her face go quiet. The intuition: a held copy dies out.

```mermaid
flowchart LR
  D["danger"] --> C["units"] --> F["her face"]
```

**Equations.** $a_i\leftarrow a_i+\Delta t[\kappa\beta^s_i(1-g_i)(1-a_i)-\nu g_ia_i-\mu a_i]$. Symbols: $a_i$ silencing of unit $i$; $\beta^s_i$ match to her output; $g_i$ danger; $\Delta t$ step; $\kappa,\nu,\mu$ rates.

**Strongest form.** Fast reactions survive.

**Fate.** Recombination. > "gated efference-driven stimulus-specific adaptation" — `research/foundations/sketches/critique-v3-immunology.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** v2 convergence: own-body coordinates and the flat-to-copy dial

### 1.23 Role-swap co-representation

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** dropped · **Sources:** `research/foundations/sketches/v3-joint-action.md` (2026-11-25)

**In plain words.** One model runs her slot and his with one rule either way round. His slot follows him; hers adds human-like offers. The intuition: "what I would be in your role".

```mermaid
flowchart LR
  H["his offers"] --> Y["his slot"] --> M["her slot"]
```

**Equations.** $z_\pm=(s^A\pm s^B)/\sqrt2$. Symbols: $s^A,s^B$ her and his slot states; $z_+$ what they share (both amused); $z_-$ how they differ (one upset, one soothing).

**Strongest form.** Her share is pinned to humans'.

**Fate.** Recombination. > "author verdict recombination: parameter tying + filtering + isotypic decomposition" — `decisions.tsv`
**After 2026-12-01.** Still holds.

**Grew out of:** v2 convergence: own-body coordinates and the flat-to-copy dial

### 1.24 Release-reserve display process

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** dropped · **Sources:** `research/foundations/sketches/v3-ethology-signalling.md` (2026-11-25)

**In plain words.** She plays fixed displays. His face picks which starts; each drains a slow-refill reserve. The intuition: limited answers.

```mermaid
flowchart LR
  H["his face"] --> U["displays"] --> F["her face"]
```

**Equations.** $r_{k,t+\Delta}=r_{k,t}+\Delta\rho_k(m_t)(1-r_{k,t})-\kappa_k\mathbb 1[k\ \mathrm{starts}]$. Symbols: $r_k$ reserve of display $k$; $\Delta$ step; $\rho_k(m_t)$ refill rate from slow state $m_t$; $\kappa_k$ cost per start; $\mathbb 1$ is 1 at a start.

**Strongest form.** A rate ceiling.

**Fate.** Recombination. > "intensities within neural Hawkes process" — `decisions.tsv`
**After 2026-12-01.** Partly holds.

**Grew out of:** v2 convergence: own-body coordinates and the flat-to-copy dial

### 1.25 Dyadic loop at the edge of stability (enactive)

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** dropped · **Sources:** `research/foundations/sketches/v3-enactive-robotics.md` (2026-11-25)

**In plain words.** She keeps their faces' loop between dying out and running away. Tiny probes measure his side. The intuition: tune a loop.

```mermaid
flowchart LR
  X["her probes"] --> B["his side"] --> K["coupling"]
```

**Equations.** $\bar K_p\leftarrow(1-\varepsilon)\bar K_p+\varepsilon K_t$. Symbols: $K_t$ coupling now; $\bar K_p$ slow coupling for partner $p$ (relationship); $\varepsilon$ a small rate.

**Strongest form.** Zero coupling to a recording.

**Fate.** Recombination. > "The leak λ is a single dial." — `research/foundations/sketches/critique-v3-enactive-robotics.md`
**After 2026-12-01.** No longer holds: copy allowed.

**Grew out of:** v2 convergence: own-body coordinates and the flat-to-copy dial

### 1.26 Five directions from how new mechanisms were found

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** never critiqued · **Sources:** `decisions.tsv` row 137 (2026-11-25)

**In plain words.** New mechanisms came from a measured failure that led to a rule that always holds and removes one free setting. Five directions followed, such as using him as a probe. The intuition: remove the knob.

```mermaid
flowchart LR
  M["measured failure"] --> I["rule that always holds"] --> S["setting removed"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not stated in the sources.

**Fate.** Directions only. > "binding channel for 'whose'" — `decisions.tsv`
**After 2026-12-01.** Partly holds: its target setting was the copy dial.

**Grew out of:** —

### 1.27 Sixteen elements of emotion with ablations

**Family:** Early bodies, first cores and lens sketches (S0–S1) · **Status:** never critiqued · **Sources:** `research/emotion-elements-synthesis.md` (2026-11-26)

**In plain words.** Her core must produce sixteen elements of emotion, from feeling good or bad to wanting versus liking. Each must be shown to matter by switching it off (an ablation) in a way derived from the core. The intuition: a checklist passed by switching parts off.

```mermaid
flowchart LR
  I["needs and him"] --> C["the core"] --> O["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Tests theory disputes by switching parts off.

**Fate.** A requirement set. > "Rows 2–5 and 12 come almost for free" — `research/emotion-elements-synthesis.md`
**After 2026-12-01.** Partly holds: richness relaxes "derived".

**Grew out of:** —

# 2. Foundation designs (S0 designs A–E and their successors)

On 25–26 November 2026 the project wrote a series of whole-core designs (A to E, then several more), each meant to let her respond to him richly without drifting into copying his face. Each design was critiqued and held: most failed because some uncounted route still carried copying, or because she came out hollow. Their surviving parts fed the Cayley ledger (family 3).

### 2.1 Dyadic contingency sheaf

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** dropped · **Sources:** `research/foundations/design-dyadic-sheaf.md` (2026-11-25); `research/math-objects-synthesis.md` (2026-11-26)

**Versions.** 1. Design (2026-11-25). 2. Critique 1 (2026-11-25): copy margin only at the copy maps; the contingency link is learned even from a partner who never responds; held. 3. Math-objects synthesis (2026-11-26): an untested sheaf over a lag graph, whose loops through time might bound copying.

**In plain words.** She holds her own state and a reading of him in her own body's terms, joined by two learned links. One learns what he does after she acts and gives fast mimicry; the other learns what his state does to her body. Emotion is her state plus the disagreement she cannot settle, and the loop through both links describes the relationship. The intuition: copying and calming are two different loops.

```mermaid
flowchart LR
  Y["his face"] --> Z["her reading of him"]
  X["her state"] -- "what he does next" --> Z
  Z -- "what it does to her body" --> X
  X --> F["her face"]
  B["her body"] -. "learns from" .-> Z
```

**Equations.**

Update (downhill on a disagreement score).

$$
\mathcal{E}_h(x,z) = \tfrac12\lVert Az-y\rVert^2_\Pi + \tfrac12\lVert z-R(h)x\rVert^2_P + \tfrac12\lVert C_Bx-W(h)z\rVert^2_\Lambda + \ldots + U(C_Bx),\quad \dot x = -\alpha\,\partial\mathcal{E}_h/\partial x
$$

She settles where state, reading and links agree. Symbols: $\mathcal E_h$ total disagreement, for relationship state $h$; $x$ her state; $z$ him in her terms; $y$ his face; $A$ her state-to-face map; $R$ and $W$ the two links; $C_B$ picks her body part; $U$ her innate body cost; $\Pi,P,\Lambda$ how much each mismatch counts; $\alpha$ a speed; $\partial\mathcal E_h/\partial x$ the slope; dots: four more terms.

Read-out. Valence $-\tfrac{d}{dt}U(C_Bx)$, how fast her body cost falls. The relationship is read from the main gains of the loop $M_B(h)=W(h)R(h)C_B^\top$, her body to him and back ($\top$: transpose).

Learning rule.

$$
\dot W = \eta_W\Lambda\big(\Delta b(t+\tau_\kappa) - Wz_y\big)z_y^\top
$$

The consequence link learns from the later change in her own sensed body. Symbols: $\eta_W$ a learning rate; $\Delta b(t+\tau_\kappa)$ her sensed body's change over a delay $\tau_\kappa$; $z_y$ her reading of him from his face alone.

**Strongest form.** Mimicry and calming are separate loops, so either can be switched off alone.

**Fate.** The no-dial claim failed. > "**The dial: yes.** The ceiling ϑ is the dial, with gain T = ϑk/(k+(1−ϑ)q) on the copy maps." — `design-dyadic-sheaf.md`
**After 2026-12-01.** Partly holds. The dial no longer matters, but learning contingency from her own following is still a real confound.

**Grew out of:** Contingency homeostat (the need to be answered); Dyadic contingency kernel

### 2.2 Relative-frame transport

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** dropped · **Sources:** `research/foundations/design-relative-frame.md` (2026-11-25); `research/foundations/critique-design-relative-frame.md` (2026-11-25); `research/new-core-search-3-synthesis.md` (2026-11-27)

**Versions.** 1. Design (2026-11-25). 2. Critique 1 (2026-11-25): it starts at no turn and learning never leaves real turns, so it is copying in a frame; held, never revised. 3. Pass 3 (2026-11-27): a gauge ladder's cross links reduce to this design.

**In plain words.** She reads each of his expressions as the muscle command she would need to make it, then turns it rather than scaling it. A quarter turn moves it into a "held" half she registers but does not show; a half turn counters it. The relationship is the turn she applies, per partner and per whether he looks at her; a surprise pulls it back toward matching for about a second. The intuition: stance changes which way, not how much, so stance never costs perception.

```mermaid
flowchart LR
  Y["his face"] --> M["his face as her muscle command"]
  M --> G["turn set by the relationship"]
  G --> E["shown half"]
  G --> H["held half"]
  E --> F["her face"]
  B["her coming expression"] -. "learns from" .-> G
```

**Equations.**

Update.

$$
r(t)=R_T\,\Delta_p(\gamma(t))\,R_{ep}(t),\qquad \dot g = g\,X,\quad X=\tfrac{1}{\tau_0}\mathrm{Log}(g^*r)-\nu(t)\,\mathrm{Log}\,g
$$

Her applied turn $g$ relaxes toward the relationship's turn $r$ and is pulled back to no turn by surprise. Symbols: $R_T$ her temperament's turn; $\Delta_p(\gamma)$ partner $p$'s part, set by whether his gaze $\gamma$ is on her; $R_{ep}$ this episode's part; $X$ how fast $g$ turns; $\tau_0$ a time constant; $\mathrm{Log}$ the angle of a turn; $g^*$ the reverse turn; $\nu(t)$ the surprise pull.

Read-out. $z=g\hat m$; shown $e=\mathrm{Re}\,z$, held $\eta=\mathrm{Im}\,z$. Symbols: $\hat m$ his face as her muscle command; $z$ it after turning; $\mathrm{Re}$ and $\mathrm{Im}$ the two halves (real and imaginary parts) of a complex number.

Learning rule. $\ell(r)=\lVert\mathrm{Re}(r\hat m)-\tilde y\rVert^2$: the turn learns to make the shown half predict $\tilde y$, her expression one second later minus what she already intended.

**Strongest form.** Turning keeps length, so he is registered in full and only the shown/held split changes.

**Fate.** It has two gains and starts as a copy. > "The claim "no free gain" is withdrawn." — `design-relative-frame.md`
**After 2026-12-01.** No longer holds. Copying is not prevented; the held half is still a distinct idea.

**Grew out of:** —

### 2.3 Partner as learned regulator, with the care term

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** dropped · **Sources:** `research/foundations/design-partner-regulator.md` (2026-11-25); `decisions.tsv` (2026-11-26)

**Versions.** 1. r1 (2026-11-25): his context only selects her own operators. Critique: at working drive he is an input after all. 2. r2 (2026-11-25): innate smile/brow match; concern term; her random variation as instrument. Critique: the concern term descends on his face (Principle 6); withdrawn. 3. r3 (2026-11-26): three capped routes; care term; own-part learning. Critique 3: care brings back two stable states; held.

**In plain words.** Her needs, acts and mood flow like a system losing energy. He never pushes her state; his context only selects how her needs are routed and calmed. Each route from his face to hers is capped from birth: a gated quick echo, a "regard" display of how much he calms her, a small need loop. At his distress she moves toward faces that would calm someone like her. The intuition: he works through her drives, as a close partner calms us.

```mermaid
flowchart LR
  Y["his face and voice"] --> S["picks her calming"]
  S --> X["her needs, acts and mood"]
  Y --> E["capped echo and regard"]
  X --> C["comfort as I would be"]
  X --> F["her face"]
  E --> F
  C --> F
```

**Equations.**

Update (simplified; full form in `design-partner-regulator.md`).

$$
\dot x=\Big[J_0+J_{care}+\sum_j\pi_j\Omega(c_j)-R_0(x)-R_{int}-\sum_j\pi_jD(c_j)\Big]h(x)+\ldots
$$

His context $c_j$ only picks her routing $\Omega$ and damping $D$. Symbols: $x$ her needs, acts and mood; $H$ her energy and $h=\nabla H$ its slope; $J_0,J_{care}$ fixed and care routings that move energy without loss; $R_0,R_{int}$ her own damping (calming); $\pi_j$ how present partner $j$ is; dots: inputs.

Read-out (simplified). $\tau_k\dot m_k=-m_k+\mathrm{sat}(a_{aff,k}+a_{match,k}+a_{reg,k}+a_{del,k}+\text{reflex}_k)$. Symbols: $m_k$ muscle $k$; $\tau_k$ its time constant; $\mathrm{sat}$ caps the sum; the routes are affect, quick echo, regard, Claude's deliberate display and reflexes.

Learning rule. Fitted to his own part $y_j^{own}=y_j-\sum_dK_{y,j}(d)\,\varepsilon(t-d)$: his signals $y_j$ minus what her random variation $\varepsilon$ caused at delays $d$, through learned effects $K_{y,j}$.

**Strongest form.** First design to cap every same-expression route and cut every learning signal from his responses, so she cannot learn to want his smiles.

**Fate.** The care term kept reopening loops. > "it is the design's recurring weak point." — `design-partner-regulator.md`
**After 2026-12-01.** Partly holds. Learning from his affiliative signals and copying are allowed now; the care term's instability remains.

**Grew out of:** Costate: shadow prices of needs broadcast as affect; Robust homeostatic regulator

### 2.4 Reverse appraisal through her own body

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** dropped · **Sources:** `research/social-appraisal-synthesis.md` (2026-11-26); `research/foundations/design-reverse-appraisal.r1.md` (2026-11-25); `research/foundations/design-reverse-appraisal.md` (2026-11-26)

**Versions.** 1. Social-appraisal synthesis (2026-11-26): his face is evidence; signed relation weights over both outcomes. 2. r1 (2026-11-25): onset reflex plus a slow route that inverts, swaps roles and appraises. Critique: four copy dials; drafts scored on his outcome. 3. r2 (2026-11-26): liking channels fed only by her felt body; one shared expression map; one free-energy objective. Critique 2: reduces to active inference; held. 4. Pass 8 (2026-11-27): the shared map would let his mirroring train her.

**In plain words.** When his face falls she asks what situation, and what state of his, would make her own body make that face. She swaps roles (his "you caused this" becomes her "I caused this") and reacts with her own judgement, by her own concerns. The intuition: his face is news about the world, not a feeling to catch.

```mermaid
flowchart LR
  Y["his face"] --> I["read by her face model"]
  W["his words"] --> S["situation, his state"]
  I --> S
  S --> A["her appraisal"]
  B["her felt body"] --> A
  A --> F["her face and voice"]
```

**Equations.**

State. $D(b)=\sum_jd_j(b_j-b_j^*)$, $d_j(x)=\tfrac12(\lvert x\rvert-\varepsilon_j)_+^2$: her drive. Symbols: $b_j$ need $j$, $b_j^*$ its set point; $\varepsilon_j$ a free margin; $(\cdot)_+$ keeps positives.

Update (appraisal). $\mathcal A=(\ell,w,a,h):=(-\lambda\odot o,\,-\lambda\odot f,\,g_{self}-q_{self},\,h)$. Symbols: $\lambda$ concern weights; $o$ the body change that happened, $f$ the change now expected ($\odot$: per concern), giving felt change $\ell$ and expected change $w$; $a$ agency, her own causing $g_{self}$ minus his expected harm $q_{self}$; $h$ the world's share.

Read-out (simplified). $G(\alpha,b)=S_Hh_H(\ell,b)+S_Ph_P(w,b)+S_Ah_A(a,h,\ldots)$. Symbols: $G$ her face and voice; $\alpha$ her appraisal; $S_H,S_P,S_A$ innate liking, forward-looking and blame face sets; $h_H,h_P,h_A$ small learned maps.

Objective. One variational free energy (roughly, how badly her model predicts her senses), minimised by perception, learning and action (r2).

**Strongest form.** Trusting his face more moves her belief, not her response; his blame makes her appease.

**Fate.** It reduced to active inference. > "the single free-energy objective cannot be the core of a revision." — `design-reverse-appraisal.md`
**After 2026-12-01.** Partly holds. Copy dials and the Principle 6 objection are gone; active inference as a core is still excluded.

**Grew out of:** Dyadic contingency sheaf; Relative-frame transport; Partner as learned regulator, with the care term

### 2.5 Liking-exclusive channels and one shared expression map

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** kept as a component · **Sources:** `research/foundations/design-reverse-appraisal.md` (2026-11-26)

**In plain words.** Her felt-smile cheek raise, nose wrinkle and pain squeeze follow only her felt body. One map makes her faces and reads his. The intuition: joy only for what she got.

```mermaid
flowchart LR
  B["her felt body"] --> L["liking channels"] --> F["her face"]
```

**Equations.** $G=S_Hh_H(\ell,b)+\ldots$. Symbols: $G$ her face; $S_H$ innate liking faces; $h_H$ learned map; $\ell$ felt change; $b$ body; dots: other families.

**Strongest form.** No whole-face copy.

**Fate.** Kept. > "one expression map shared for producing and reading" — `design-reverse-appraisal.md`
**After 2026-12-01.** Partly holds: copying allowed.

**Grew out of:** Reverse appraisal through her own body

### 2.6 Modulated persistence manifolds

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** dropped · **Sources:** `research/foundations/design-modulated-manifolds.md` (2026-11-26); `research/foundations/critique-design-modulated-manifolds.md` (2026-11-26)

**Versions.** 1. Design (2026-11-26). 2. Critique 1 (2026-11-26): onset events break the rank bound, held levels leak through learned thresholds, event rate is a dial; held.

**In plain words.** Her mood is a marble on a staircase: on a step it stays; with no steps it rolls down. Each need family has a staircase, and her own needs decide, through slow modulators, whether its steps exist. His face can only knock the marble one step up or down, at onsets, with a learned type; the relationship picks which staircase is wired in. The position picks a posture. The intuition: her needs decide whether a feeling can last, not how hard he pushes.

```mermaid
flowchart LR
  Y["his face onsets"] --> E["one step up or down"]
  R["relationship"] --> E
  N["her needs"] --> M["slow modulators"]
  M --> P["position on a staircase"]
  E --> P
  P --> F["her face posture"]
```

**Equations.**

State.

$$
V_\mu(\rho)=\rho^2/2-\mu\int_0^\rho\Phi(s)\,ds,\qquad \tau_s\,d\rho_f=-V'_{\mu_f}(\rho_f)\,dt+\sqrt{2\tau_sT}\,dW_t
$$

The marble rolls on the landscape $V$ with a little noise. Symbols: $\rho_f$ the marble's position (0 to 1) for need family $f$; $\Phi$ a staircase of $N$ steps, and the integral adds up the steps below $\rho$; $\mu$ how real the steps are; $V'$ the slope; $\tau_s$ a time constant; $T$ the noise level; $dW_t$ noise.

Update. Events: $\rho_f\leftarrow\mathrm{clip}(\rho_f+\tau_r(e)/N,0,1)$, $\tau_r\in\lbrace -1,0,1\rbrace$, the learned step of event $e$ under relationship $r$; clip keeps it between 0 and 1. Existence: $\mu_f=U(m_f^{fast}+m_f^{ton})$, with fast and slow modulators $m_f$ driven by her drive and $U$ a capped rising map.

Read-out. $S=s^0+\sum_fE_{r_f}(n_f)$: posture $S$ is a resting posture $s^0$ plus one posture $E$ per family, picked by its step number $n_f$.

Objective. $J=E[\sum_t\gamma^tD(b_t)]$: the average future drive cost $D$ of her body $b_t$, discounted by $\gamma$ per step.

**Strongest form.** The only design with no single whole-face dial and fixed caps on every direct event.

**Fate.** Held; it failed the copy rule. > "Revising it is not the next step; the next reading round targets the shared failure across all designs" — `design-modulated-manifolds.md`
**After 2026-12-01.** No longer holds. It failed only on copying, which is no longer prevented.

**Grew out of:** Twelve biological constraint primitives

### 2.7 Fibred attribution core

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** dropped · **Sources:** `research/foundations/design-fibred-attribution-core.md` (2026-11-26); `research/new-core-search-10-synthesis.md` (2026-11-28)

**Versions.** 1. Design (2026-11-26). 2. Critiques 1a/1b (2026-11-26): valleys hold about 37 s, not hours; events let the base track his held face (r 0.93); voice and word routes uncapped; persistent affect about 6 bits; held. 3. Pass 10 (2026-11-28): the fenced network is sound; base, events and held levels failed.

**In plain words.** Her state is split in two. All that answers him moment to moment sits in one fenced network, its strongest response per channel capped from birth. Her moods and relationship live outside, in a "base" of stable valleys that he can only knock with a limited budget of events, shown on her face slowly. A drive against repeating herself keeps her own variation up. The intuition: a fast part he can reach, a slow part he cannot drive.

```mermaid
flowchart LR
  Y["his face and voice"] --> R["fenced fast network"]
  Y --> T["budgeted events"]
  T --> B["moods and relationship"]
  B --> D["slow display"]
  R --> F["her face"]
  D --> F
  V["her own variation"] --> F
```

**Equations.**

State (base).

$$
V_\psi(b)=-\tfrac{1}{\beta_b}\log\sum_c\exp\big(-\beta_b\lVert b-\mu_c\rVert^2/2+h_c(\kappa_{rel})\big)-\langle t_\psi(\tilde\zeta),b\rangle
$$

A landscape of many valleys, tilted by relationship and body. Symbols: $b$ the base state; $\mu_c$ valley centres; $\beta_b$ how sharp the valleys are; $h_c(\kappa_{rel})$ valley depth, set by relationship $\kappa_{rel}$; $t_\psi(\tilde\zeta)$ a learned tilt from her body $\tilde\zeta$.

Update. $db=-\varepsilon_b\nabla V_\psi(b)\,dt+\sigma_bdW$: the base drifts slowly downhill (rate $\varepsilon_b$) with noise; an event $e$ makes it jump, $b\leftarrow b+wJ_\psi(e,\kappa_{rel})$ ($J_\psi$ learned, $w$ a weight).

Read-out. $y^R_k(t)=\sum_{j,a}\omega_{kja}(t)\,u_j(t-\ell_{a,k})$: her fast output on channel $k$ sums his channels $u_j$ at lags $\ell_{a,k}$, with capped weights $\omega_{kja}$.

Objective (drive). $\mathcal D=\sum_iw_i(\lvert\zeta_i-\zeta_i^*\rvert-\varepsilon_i)_+^2+w_R(\Psi-\Psi^*)_+$. Symbols: $\zeta_i$ body variable $i$, $\zeta_i^*$ its set point, $\varepsilon_i$ a free margin, $w_i,w_R$ weights; $\Psi$ how much she repeats herself, $\Psi^*$ the allowed level.

**Strongest form.** It showed that a free partner input into a lasting state is a switch or a dial, so the two must be kept apart.

**Fate.** An uncounted route carried copying again. > "Per-route caps, however many, keep leaking." — `design-fibred-attribution-core.md`
**After 2026-12-01.** Partly holds. Copy leaks no longer matter; about 6 bits of lasting affect is still too poor (richness over provability).

**Grew out of:** —

### 2.8 Own-body generative model with a counterfactual self

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** dropped · **Sources:** `research/foundations/design-own-body-generative.md` (2026-11-26); `research/foundations/critique-design-own-body-generative-agent.md` (2026-11-26)

**Versions.** 1. Design (2026-11-26). 2. Critiques (2026-11-26): the cap cuts fast mimicry; the bound is not centred; the agent is hollow, with nothing turning state into expression; held. 3. Its counterfactual self moved into the Cayley ledger as the shadow run (r6).

**In plain words.** One learned model knows her body from inside; she reads him through it in a separate slot. She also runs the self she would be had his face and voice shown nothing; the difference, what of her comes from him, may move toward him only a little per expression. How much she echoes him is learned from how much he echoes her. The intuition: what of me is you is my difference from a me that never saw you.

```mermaid
flowchart LR
  Y["his face and voice"] --> O["his slot"]
  Y --> X["her self"]
  N["her self without him"] --> D["capped difference"]
  X --> D
  O -- "care" --> X
  D --> F["her face and voice"]
```

**Equations.**

Update. $h_{t+1}=\Lambda h_t+B_\theta[z_t,u_t,c_t]$: her one body model. Symbols: $h$ its multi-speed state; $\Lambda$ fixed fading; $B_\theta$ a learned map; $z_t$ its random hidden part; $u_t$ motor commands; $c_t$ words and turn events.

Read-out (copy bound).

$$
\sum_se^{-(t-s)/\tau_m}\,r_k(s)\,p_k(s-\ell)\le\kappa_k\sum_se^{-(t-s)/\tau_m}\,p_k(s-\ell)^2
$$

Recently, what of her face follows his is at most a fixed share of his movement. Symbols: $r_k$ the part caused by him on channel $k$, her rendered face $R(y)$ minus that of the self without him, $R(\bar y)$; $p_k$ his deviation from neutral; $\ell$ a lag; $s$ past times, faded over $\tau_m$; $\kappa_k$ a fixed ceiling.

Learning rule (simplified). $\hat S_{j,kk}=\mathrm{Cov}(\Delta p_{j,k},\xi_k)/\mathrm{Cov}(y^s_k,\xi_k)$. Symbols: $\hat S_{j,kk}$ how strongly person $j$ echoes her channel $k$; $\Delta p_{j,k}$ his unpredicted movement; $\xi_k$ her small random variation; $y^s_k$ her channel; $\mathrm{Cov}$ how two signals move together.

Objective. $\mathcal D_t=\sum_iw_i\varphi_i(b_i)+w_c\sum_j\varphi_c(\hat\iota_j)$; valence $v_t=-d\mathcal D/dt$. Symbols: $b_i$ body variables; $\varphi$ costs, zero near set points; $\hat\iota_j$ person $j$'s inferred body; $w_i,w_c$ weights ($w_c$: care).

**Strongest form.** A copy bound over every route without listing routes.

**Fate.** Held. > "Not fit to build: the copy bound is strong, but the agent is hollow." — `design-own-body-generative.md`
**After 2026-12-01.** Partly holds. The bound is not needed now; hollowness still fails richness.

**Grew out of:** Reading by Bayesian filtering with her own model; Tied dyad

### 2.9 Commutator coupling

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** dropped · **Sources:** `research/new-core-search-synthesis.md` (2026-11-26); `research/foundations/design-commutator-coupling.md` (2026-11-26); `research/new-core-search-3-synthesis.md` (2026-11-27)

**Versions.** 1. Pass 1 (2026-11-26): he enters only through same-channel brackets with her own motion; "a recombination". 2. Design (2026-11-26): her side is her as-if-he-held-still self; 24 scales, 67 ms to 155 h; a limiter. Critiques: slow following slips through; the input is a known measure; held. 3. Pass 3 (2026-11-27): a gauge ladder reduces to it.

**In plain words.** For each expression she compares her own movement with his over a tree of time windows, from a frame to days. Each window keeps one signed number, who moved first, which is zero for any copy and any hold. Her inner state is a learned network fed by her face, body, words and these numbers; a limiter caps how closely she follows him. The intuition: a relationship is who leads whom.

```mermaid
flowchart LR
  Y["his face"] --> C["who moved first, per window"]
  A["her face if he held still"] --> C
  C --> Z["her inner state"]
  B["her body and words"] --> Z
  Z --> L["limiter"]
  L --> F["her face"]
```

**Equations.**

State. $c=\tfrac12(\Delta a^L\Delta x^R-\Delta x^L\Delta a^R)$, normalised $\rho=c/(\varepsilon+\tfrac12\lVert v_a\rVert_1\lVert v_x\rVert_1)$. Symbols: $\Delta a^L,\Delta a^R$ her side $a$'s movement in a window's left and right halves; $\Delta x^L,\Delta x^R$ his; $c$ the signed area, who led; $v_a,v_x$ their movements, $\lVert\cdot\rVert_1$ total size; $\varepsilon$ a small constant.

Update (pass 1).

$$
dz=F(z,b)\,dt+\sum_{k,j}f_{kj}(z)\,dA_k^{(j)}+G(z)\,dB,\qquad \lvert f_{kj}\rvert\le c_k
$$

Symbols: $z$ her inner state; $F$ its learned drift, given her body $b$; $A_k^{(j)}$ the areas for channel $k$ at scale $j$; $f_{kj}$ learned weights, capped by $c_k$; $B$ her own body path, weighted by $G$.

Read-out. Echo strength $m_k(z)=-\gamma_k+(1+\gamma_k)\sigma(\langle r_k,z_{10\ldots24}\rangle+\beta_k)$. Symbols: $m_k$ how much she echoes channel $k$, from $-\gamma_k$ to 1; $\sigma$ an S-shaped squash; $r_k$ learned weights on her slow scales $z_{10\ldots24}$; $\beta_k$ an offset.

Learning rule: she predicts her own next inputs; objective not specified in the sources.

**Strongest form.** Zero on any instant copy and any hold, with an exact split of lead and lag by time scale.

**Fate.** Held, not revised. > "the novelty critique shows the input is a known measure, so a revision would produce one more recombination." — `design-commutator-coupling.md`
**After 2026-12-01.** Partly holds. Copy-blindness is no longer needed; lead-lag by time scale could still enrich a design.

**Grew out of:** Cayley-ledger core, revisions 1–9.2; Self–other divisive pool

### 2.10 Efference own side for contingency

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** kept as a component · **Sources:** `research/foundations/design-commutator-coupling.md` (2026-11-26)

**In plain words.** To judge who leads, she compares his moves with what she would do had he held still, not with her visible face. So she cannot lock onto his rhythm. The intuition: measure against intent.

```mermaid
flowchart LR
  A["her own intent"] --> C["contingency"]
  Y["his face"] --> C
```

**Equations.** $a_k:=s_k^{S^0}$. Symbols: $a_k$ her side on channel $k$; $s_k^{S^0}$ that channel in the run where he holds still.

**Strongest form.** Stops phase-locking onto him.

**Fate.** Kept. > "A counterfactual own side prevents phase locking" — `design-commutator-coupling.md`
**After 2026-12-01.** Partly holds: locking is allowed.

**Grew out of:** Commutator coupling

### 2.11 Self-invariant maps (no-go result, G-mirror test)

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** dropped · **Sources:** `research/foundations/derivation-self-invariant-maps.md` (2026-11-26); `research/new-core-search-5-synthesis.md` (2026-11-27); `decisions.tsv` (2026-11-27)

**Versions.** 1. Derivation (2026-11-26): property, theorems, no-go, echo canceller, G-mirror test. 2. Passes 4–7 (2026-11-27): it "returned known objects". 3. The G-mirror test went into the evaluation scaffolding (2026-11-27).

**In plain words.** Suppose nothing he does as an answer to her may move her. If "answer" means any function of her past, she must ignore him entirely. If it means a fixed weighted sum of her past, she must first cancel her own echo out of his face and may use the rest freely; but then she cannot tell that he answered her. The G-mirror test replays a partner built from her own output. The intuition: removing his answers removes "you answered me".

```mermaid
flowchart LR
  Y["his face"] --> E["echo canceller"]
  P["her own past"] -. "learns from" .-> E
  E --> Z["any inner core"]
  Z --> F["her face"]
```

**Equations.**

Property. $F_t(a_{\le t},p_{\le t}+g(a)_{\le t})=F_t(a_{\le t},p_{\le t})$ for all $g\in G$: her state ignores any answer to her own path. Symbols: $F_t$ her state at time $t$; $a_{\le t}$ her path so far; $p_{\le t}$ his; $g$ an answer rule that turns her path into a response; $G$ the set of such rules.

Read-out (Theorem 3). Her state reads him only through $(I-P)\,p$, the part of his path that her own past cannot predict. Symbols: $I$ leaves $p$ unchanged; $P$ picks out what her own past predicts (a least-squares or instrumental fit).

Learning rule: exact recursive least squares per channel; equation not specified in the sources.

**Strongest form.** A proof that a nonlinear version is empty, and that the loop gain through the invariant route is exactly zero.

**Fate.** Not a core; the no-go and the G-mirror test were kept. > "Do not design a new core from self-invariance." — `derivation-self-invariant-maps.md`
**After 2026-12-01.** Still holds. The no-go is mathematics, and copying no longer needs preventing.

**Grew out of:** —

### 2.12 Orbit-coordinate channels R1/R2

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** never critiqued · **Sources:** `research/foundations/derivation-self-invariant-maps.md` (2026-11-26)

**In plain words.** A filter removes his answers to her. R1 keeps them as a slow relationship code; R2 returns them, scaled. The intuition: give it back, bounded.

```mermaid
flowchart LR
  W["his answers"] --> R["capped return"] --> F["her face"]
```

**Equations.** R2: $\kappa_j\hat p_{j,t}/(\lvert\hat K_j\rvert+s)$. Symbols: $\hat p_{j,t}$ his predicted answer, channel $j$; $\hat K_j$ its strength; $s$ a floor; $\kappa_j$ a cap.

**Strongest form.** His gain cancels.

**Fate.** It loses invariance. > "no-copy guarantee is no longer the invariance" — `derivation-self-invariant-maps.md`
**After 2026-12-01.** No longer holds: copying allowed.

**Grew out of:** Self-invariant maps (no-go result, G-mirror test)

### 2.13 Relative code of him, with mirroring at zero

**Family:** Foundation designs (S0 designs A–E and their successors) · **Status:** never critiqued · **Sources:** `research/mechanism/notes/dorrell-2023-actionable-representations.md` (2026-11-29)

**In plain words.** She codes him as an offset from her own state, tagged with who he is and the context. A partner who mirrors her exactly sits at zero. The intuition: him, relative to me.

```mermaid
flowchart LR
  X["her state"] --> D["offset"]
  Y["his state"] --> D
```

**Equations.** $T(-x_{self})g(x_{other})=g(x_{other}-x_{self})$. Symbols: $x_{self},x_{other}$ her and his states; $g$ their code; $T(\cdot)$ shifts a code.

**Strongest form.** Copying is a named state.

**Fate.** Open. > "a partner who mirrors exactly sits at relative position zero" — `dorrell-2023-actionable-representations.md`
**After 2026-12-01.** Partly holds: copying allowed.

**Grew out of:** —

# 3. The Cayley ledger

The Cayley ledger was the seventh S0 design, revised from 1 to 9.2 in one day (2026-11-26), and became the core the engine was built from. Its main line: she may know him fully, but every path from his face and voice to hers is capped per expression and checked by a shadow copy of her. The entries below are the core and the parts tried and removed on the way; its built parts have their own entries in families 4 and 17.

### 3.1 Cayley-ledger core, revisions 1–9.2

**Family:** The Cayley ledger · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r1.md` … `.r9.md`, `design-cayley-ledger.md` (2026-11-26); `DECISIONS.md` (2026-12-01)

**Versions.** All 2026-11-26. 1. r1: a Cayley-wrapped fast path; her slow mind sees him only through a noisy release. 2. r2: knowing separated from moving; care at his inferred body. 3. r3: state typed by source; one-sided slow cone; valence as drive reduction. 4. r4: per-expression ceilings; appraisal display. 5. r5: Claude via forked sessions; cry–laugh split. 6. r6: frozen per-channel echo; shadow run; concern posture. 7. r7: attenuate-only ledger; laugh gate learned from recorded dyads. 8. r8–8.3: posture fixes; 8.3 passed. 9. r9–9.1: scene rules removed (D88), dyad-learned parts instead. 10. r9.2: wider ledger window; the build core. 11. Build M0: the ledger margin fails on small-ceiling channels (Q35).

**In plain words.** She has drives that switch off once met, moods, memory and a model of him. Every path from his face and voice to hers is capped per expression; strong expressions come from her own judgement of events. Claude writes her words and never sees her state. The intuition: know him fully, move toward him only a little.

```mermaid
flowchart LR
  A["his face and voice"] --> C["capped routes"]
  A --> K["knowing him"]
  B["her body and drives"] --> F["her face and voice"]
  C --> F
  K --> L["Claude writes her words"]
  S["shadow run"] -- "turns down copies" --> F
```

**Equations.**

Objective (r6 on).

$$
J = \mathbb{E}\int\big[\mathcal{D}(b_t) + \mathcal{D}_p(\hat N_t)\big]\,dt
$$

She keeps her own and his inferred costs low. Symbols: $J$ the total cost; $\mathbb E$ average; $\mathcal{D}(b_t)$ her drive cost; $\hat N_t$ his inferred loads (such as distress); $\mathcal D_p$ the care cost on them.

Drive (r2): $\mathcal D(b)=\sum_i w_i\,\psi(\lvert b_i-b_i^*\rvert-\delta_i)_+$, $\psi(x)=x^2$, with body variables $b_i$, set points $b_i^*$, free bands $\delta_i$, weights $w_i$.

State, update and read-out: see "Innate body loads and drive", "Fast gear (quick echo)", "Held cone", "Appraisal display" (family 17) and "Shadow run and the attenuate-only ledger" (family 4).

**Strongest form.** Every route from his face to hers is named, bounded and switchable, with quick partial mimicry at 0.45 s; situational skill comes from Claude and recorded dyads.

**Fate.** Built as the engine's core (D90); copy guards switched off (D171); engine to be replaced. > "The present engine is being replaced." — `DECISIONS.md`
**After 2026-12-01.** Partly holds. With copying allowed, ceilings, typing and ledger lose their reason; drives, knowing and dyad-learned parts stand alone.

**Grew out of:** Fibred attribution core; Own-body generative model with a counterfactual self; Influence budget as a privacy sanitizer

### 3.2 Cayley wrap fast fibre

**Family:** The Cayley ledger · **Status:** superseded · **Sources:** `research/foundations/design-cayley-ledger.r1.md` (2026-11-26)

**In plain words.** His fast moves reach her face through a learned reflex in a fixed wrapper (a Cayley transform). It keeps her copying small whatever the reflex learns. The intuition: a learner in a fence.

```mermaid
flowchart LR
  A["his fast moves"] --> S["wrapped reflex"] --> F["her face"]
```

**Equations.** $y^F=2K^{1/2}S(I+S)^{-1}K^{1/2}u$. Symbols: $y^F$ her fast face; $u$ his input; $S$ the learned reflex; $K$ fixed channel weights; $I$ "leave as is"; ${}^{-1}$ undoes a map.

**Strongest form.** Learned reflex, bounded copy.

**Fate.** Cross-channel routes broke caps. > "The learned robust REN 𝓡_θ, its context gates and its exogenous input are deleted" — `design-cayley-ledger.r6.md`
**After 2026-12-01.** No longer holds: copying is allowed.

**Grew out of:** —

### 3.3 Ledger release to the slow mind

**Family:** The Cayley ledger · **Status:** dropped · **Sources:** `research/foundations/design-cayley-ledger.r1.md` (2026-11-26)

**In plain words.** Her slow mind gets only a blurred, change-only, noisy note of his face. No mood can tell he has looked sad for an hour. The intuition: hide his held face.

```mermaid
flowchart LR
  A["his face"] --> N["blur and noise"] --> S["her slow mind"]
```

**Equations.** $X^s_j = D_{2\,Hz}[h_s \ast (Ru,\dots)]_j + n_j$ (simplified). Symbols: $X^s_j$ her slow mind's input, channel $j$; $Ru$ his face (dots: voice); $h_s\ast$ a change-only filter; $D_{2\,Hz}$ sampling at 2 Hz; $n_j$ noise.

**Strongest form.** Held levels stay hidden at fixed cost.

**Fate.** It also blinded care. > "noise that blinds the slow mind to copying also blinds it to care." — `design-cayley-ledger.r1.md`
**After 2026-12-01.** Still holds: blinding costs care.

**Grew out of:** —

### 3.4 Event-onset release

**Family:** The Cayley ledger · **Status:** never critiqued · **Sources:** `research/foundations/critique-design-cayley-ledger-routes.md` (2026-11-26)

**In plain words.** A critic proposed giving her slow mind only his onsets (a channel rising past a size), not blurred levels. Counts are not held levels, so she could see more. The intuition: events, not levels.

```mermaid
flowchart LR
  A["his face"] --> E["onsets"] --> S["her slow mind"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Cheaper to release than levels.

**Fate.** Not taken up; r2 removed the release. > "That is a design change, not a constant." — `critique-design-cayley-ledger-routes.md`
**After 2026-12-01.** No longer holds: copying is allowed.

**Grew out of:** Ledger release to the slow mind

### 3.5 Banded wrap and the no-demodulation rule

**Family:** The Cayley ledger · **Status:** superseded · **Sources:** `research/foundations/design-cayley-ledger.r2.md` (2026-11-26)

**In plain words.** Her slow mind sits inside the reflex's bounded wrapper. It reads him only through 60-s smoothing and may not turn fast events into levels. The intuition: know a lot, move a little.

```mermaid
flowchart LR
  A["his slow face"] --> S["wrapped slow block"] --> F["her face"]
```

**Equations.** $S(w) = H_o\circ S_f\circ H_i(w) + S_s\circ L(w)$. Symbols: $w$ the input from him; $S_f,S_s$ fast and slow blocks; $H_i,H_o$ 4-s change-only filters; $L$ 60-s smoothing; $\circ$ "then".

**Strongest form.** Knows his face at r 0.994; copies 0.092.

**Fate.** It muted her. > "a two-sided pointwise bound mutes the agent" — `design-cayley-ledger.r2.md`
**After 2026-12-01.** No longer holds: copying is allowed.

**Grew out of:** Cayley wrap fast fibre

### 3.6 Knowing separated from moving

**Family:** The Cayley ledger · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r2.md` (2026-11-26)

**In plain words.** She may know him fully: sad since ten, slow speech tonight. That steers her words, bids and judgement of events, never how strongly anything moves her face. The intuition: only moving is bounded.

```mermaid
flowchart LR
  A["his face and words"] --> K["her knowing"] --> W["her words via Claude"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Full knowledge, bounded copying.

**Fate.** Kept r2 to r9.2. > "The slow state knows his face at full rate; only expression is bounded." — `design-cayley-ledger.r6.md`
**After 2026-12-01.** Partly holds: knowing stays; the bound is not required.

**Grew out of:** Ledger release to the slow mind

### 3.7 Situation-specific rules of revisions 6–8.3 (removed)

**Family:** The Cayley ledger · **Status:** dropped · **Sources:** `research/foundations/design-cayley-ledger.md` (2026-11-26)

**In plain words.** Critique failures were patched with rules for named scenes: no beaming at a grieving arrival, a laugh echo that waits for his words, a play cue. Revision 9 removed 32 of 50. The intuition: patch each scene.

```mermaid
flowchart LR
  A["his words and face"] --> R["scene rule"] --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Exact behaviour in named scenes.

**Fate.** The operator banned them (D88). > "Critique findings are no longer fixed with rules for particular situations" — `DECISIONS.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Cayley-ledger core, revisions 1–9.2

# 4. Safety and copy bounds

These ideas limit what his face may do to her: how far her face may follow his, what she may learn from, and how to check both. Most were built to stop her copying him and to keep his face out of her learning (the old Principle 6). On 2026-12-01 copying stopped being prevented and Principle 6 was rewritten, so most of this family lost its reason.

### 4.1 Small-gain bound on the Claude loop

**Family:** Safety and copy bounds · **Status:** kept as a component · **Sources:** `research/foundations/robust-regulator.md` (2026-11-25)

**In plain words.** Her mood sets how Claude is called, and Claude's words come back and move her body, so that push is clipped. The intuition: nobody can prove how strongly a language model reacts.

```mermaid
flowchart LR
  M["her mood"] --> C["Claude"]
  C --> K["clipped push"]
  K --> M
```

**Equations.** $\lvert\nu\rvert\le U$: Claude's push $\nu$ on her body stays below a fixed size $U$ (simplified; full form in `research/foundations/robust-regulator.md`).

**Strongest form.** Her mood stays bounded whatever Claude does.

**Fate.** Kept. > "two bounds that every candidate must state" — `research/foundations/sketches/README.md`
**After 2026-12-01.** Still holds: not about copying.

**Grew out of:** Robust homeostatic regulator

### 4.2 No-learning threshold rule with innate self-fill

**Family:** Safety and copy bounds · **Status:** never critiqued · **Sources:** `research/questions.md` Q7 (2026-11-25)

**In plain words.** A fixed rule acts when a need crosses a set level, using inborn knowledge of how acting refills it. In toy tests it beat every learned way of acting, since those had to explore first. The intuition: good instincts beat learning from scratch.

```mermaid
flowchart LR
  N["her needs"] --> T["threshold rule"]
  T --> A["her act"]
```

**Equations.** Not specified in the sources.

**Strongest form.** It wins with no learning.

**Fate.** A baseline result. > "beats every learned policy tested." — `research/questions.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** —

### 4.3 Typed information flow and the A5 firewall

**Family:** Safety and copy bounds · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r3.md` (2026-11-26); `engine/state/types.py` (2026-11-26); `engine/invariants/t1_rule.py` (2026-11-26); `DECISIONS.md` D172 (2026-12-01)

**Versions.** 1. r3 (2026-11-26): every state variable typed T (his words, turns, her body), F (his face, voice, timing) or Ω (her own words). 2. r4: rule T1. 3. r6: the twin run flags any T difference. 4. `engine/` (2026-11-26): tags on arrays, allowed sources per type, an AST check for T1. 5. D172 (2026-12-01): a design question, not a requirement.

**In plain words.** Every quantity inside her is tagged by where its information came from: T (his words, turn order, her body clock), F (his face and voice) or Ω (her own words). Only T may feed her learning; F may move her face only through capped paths, and her learning state may not count his actions. A twin run of her, with his face held neutral, must reach the same T state, or learning stops. The intuition: label every thought by origin, and a check keeps his face out of her learning.

```mermaid
flowchart LR
  W["his words and timing"] --> T["her T state"]
  H["his face and voice"] --> F["her F state"]
  T --> Y["her face"]
  F -- "capped routes" --> Y
  T -. "learns from" .-> L["her learning"]
  S["twin run"] -- "same T?" --> T
```

**Equations.**

State.

$$
\begin{aligned}
T &\leftarrow \{T,\ \text{latched},\ \text{noise}\}\\
F &\leftarrow \{F,\ T,\ \text{latched},\ \text{noise},\ \text{own}\}\\
O &\leftarrow \{O\}
\end{aligned}
$$

Each type may carry only these source tags. Symbols: $T$, $F$ and $O$ (Ω) are the three types above; "latched" values are fixed at session start; "noise" is random noise; "own" is her rendered face as her own camera sees it.

Update (check A5, 2 Hz).

$$
\mathrm{digest}(T_{\text{factual}})=\mathrm{digest}(T_{\text{shadow}})
$$

Symbols: $\mathrm{digest}$ is a fingerprint (hash) of all the values; $T_{\text{factual}}$ is the T state of her real run, $T_{\text{shadow}}$ that of the twin run. On failure the twin's output is shown and learning stops.

Read-out, learning rule and objective: not specified in the sources (T1 is a code rule: no counter or event rate in T).

**Strongest form.** "His face never reaches what she learns" becomes a checked property of the code, while words and body move her face freely. Limit: it follows data flow, not control flow.

**Fate.** Built and still in the code; its purpose lapsed. > "so they become a design question, not a requirement;" — `DECISIONS.md`
**After 2026-12-01.** Partly holds: under the new Principle 6 his affiliative signals teach her bond need, so the firewall must open; the tags could still record provenance, and T1 fits "nothing maximises his expressions".

**Grew out of:** Cayley-ledger core, revisions 1–9.2

### 4.4 Per-expression copy ceilings and zero-ceiling channels

**Family:** Safety and copy bounds · **Status:** built · **Sources:** `DECISIONS.md` D78, D83 (2026-11-26); `research/foundations/design-cayley-ledger.r4.md` (2026-11-26); `engine/config/channels.py` (2026-11-26); `research/new-core-search-20-synthesis.md` (2026-11-29); `DECISIONS.md` D171 (2026-12-01)

**Versions.** 1. r1–r3: one cap for all (0.20 in phase). 2. D78, r4 (2026-11-26): a cap per expression: lip-corner pull 0.35, cheek 0.25, inner brow 0.20, anger, disgust, contempt 0. 3. Engine: 33 channels, 13 at zero; route shares checked at start. 4. Pass 20 (2026-11-29): zero ceilings match live pairs. 5. D171 (2026-12-01): no longer required.

**In plain words.** Each of her face and voice channels has an inborn limit (ceiling) on how far it may move toward his same channel. Smile and laughter get the most, a sympathetic brow little, anger, disgust and contempt nothing. Within it, context and relationship set the real strength, which may flip sign, and the engine refuses to start if its paths from his face overspend a limit. The intuition: people return smiles but almost never mirror a sneer.

```mermaid
flowchart LR
  H["his face"] --> R["echo, cone, appraisal"]
  X["context and relationship"] --> R
  R --> C["ceiling per channel"]
  C --> Y["her face"]
```

**Equations.**

State: innate constants $c_k$, one per channel.

Read-out to the body (check A0).

$$
s_C(1+\rho)+s_X+0.636\,s_A+r_k\le 0.974,\qquad G_k\le c_k
$$

The shares of the routes on one channel, as fractions of its ceiling, sum below 0.974, and the fast echo stays under the ceiling. Symbols: $c_k$ is the ceiling of channel $k$; $s_C$ is the share of the held route from his same channel, $s_X$ of routes from his other channels, $s_A$ of a slow appraisal route whose filter has peak gain 0.636; $r_k$ is the allowance for the brief peak after an onset; $\rho=0.091$ adds the drift across sessions; $G_k$ is the fast echo gain.

Update, learning rule and objective: not specified in the sources (fixed table).

**Strongest form.** By construction the counted routes together never move a channel toward his beyond its ceiling. It matches humans: smiles are returned, disgust is never mirrored.

**Fate.** Dropped as a requirement with copy prevention. > "Kept: innate physical limits of the face and voice." — `DECISIONS.md`
**After 2026-12-01.** Partly holds: copying is not prevented; pass 20's human case for not mirroring anger, disgust and contempt stands.

**Grew out of:** Per-channel mirroring strengths by context and relationship (Q18); Cayley-ledger core, revisions 1–9.2

### 4.5 Lemma S: gate only his changes, not his levels

**Family:** Safety and copy bounds · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r4.md` (2026-11-26)

**In plain words.** Context may scale a path from his face only if it carries his changes, not his level. The intuition: a gain times his mood is a copy.

```mermaid
flowchart LR
  H["his face"] --> Z["changes only"]
  Z -- "context gain" --> Y["her face"]
```

**Equations.** $\lvert\beta_{yu}\rvert\le\bar g\,\lVert H\rVert_\infty$ if filter $H$ on him passes no steady level: $\beta_{yu}$ is her slope on him; $\bar g$ the top context gain; $\lVert H\rVert_\infty$ its peak.

**Strongest form.** Warmth may learn from anything.

**Fate.** Later corrected. > "(the echo) is wrong" — `research/new-core-search-13-synthesis.md`
**After 2026-12-01.** No longer holds: copying is not prevented.

**Grew out of:** Typed information flow and the A5 firewall

### 4.6 Shadow run and the attenuate-only ledger

**Family:** Safety and copy bounds · **Status:** built, then removed · **Sources:** `research/foundations/design-cayley-ledger.r6.md` (2026-11-26); `engine/shadow/shadow.py` (2026-11-26); `engine/shadow/ledger.py` (2026-11-26); `research/mechanism/constraints.md` (2026-11-29); `DECISIONS.md` D171 (2026-12-01)

**Versions.** 1. r6 (2026-11-26): a twin engine runs with his face at his baseline; its slope is bounded per window. 2. r7: attenuate-only. 3. r9–9.2: delays to 300 s, margin 0.70. 4. Build: unlisted delayed copies left at 1.1–2.0 of the ceiling; tuning stood down. 5. `constraints.md` (2026-11-29): the twin is valid only until her words differ. 6. D171 (2026-12-01): ledger off; twin kept.

**In plain words.** A twin of her sees everything the same except his face and voice, held at his neutral baseline. Her real output minus the twin's is the part of her face he caused. A ledger watched, per channel, window and delay up to 5 minutes, whether that part followed him too steeply, and then shrank it, never enlarging it or flipping its sign. The intuition: to see what he did to her, compare her with herself in a world where he stayed still.

```mermaid
flowchart LR
  H["his face"] --> F["her real run"]
  N["his neutral baseline"] --> S["her twin run"]
  F --> D["his part"]
  S --> D
  D --> L["ledger shrinks"]
  L --> Y["her face"]
  S --> Y
```

**Equations.**

Read-out to the body.

$$
r=y-\bar y,\qquad \text{rendered}=\bar y+x_2
$$

Symbols: $y$ is her real output, $\bar y$ the twin's, $r$ his part, $x_2$ what passes, clipped between 0 and $r$.

Update (per channel and key).

$$
\begin{aligned}
S&\leftarrow\max(0,dS)+\rho\pi\\
E&\leftarrow dE+\pi^2\\
\max(0,S)&\le\kappa c_kE
\end{aligned}
$$

Symbols: $S$ is a running sum of her part times his; $E$ a running sum of his squared deviation; $\pi$ his deviation from his 30-min average, in one window at one delay; $\rho$ the same for her part; $d$ a decay with 30-min memory; $c_k$ the channel's ceiling; $\kappa=0.70$ the margin.

Learning rule and objective: not specified in the sources.

**Strongest form.** It catches any route from his face that the analysis missed, including bugs. The twin also certifies that his face does not reach her learning.

**Fate.** The margin failed three times and F22 fired; the ledger was switched off. > "D171: with the net off, the partner-caused part passes" — `engine/shadow/shadow.py`
**After 2026-12-01.** Partly holds: copying is not prevented, so the ledger has no role; the twin still measures what he caused.

**Grew out of:** Own-body generative model with a counterfactual self; Cayley-ledger core, revisions 1–9.2

### 4.7 Certified per-channel partner path (robust RENs)

**Family:** Safety and copy bounds · **Status:** never critiqued · **Sources:** `research/whole-loop-bounds-synthesis.md` (2026-11-26)

**In plain words.** Each path from his face to one of her channels is a small network built so no weights let it pass more than a cap. The intuition: wire the limit in.

```mermaid
flowchart LR
  H["his face changes"] --> R["certified net"]
  R --> Y["her channel"]
```

**Equations.** $\lVert\Delta y_i\rVert\le c_i\lVert W_2\Delta u\rVert$: her channel $i$ changes by $\Delta y_i$ when his input changes by $\Delta u$; $c_i$ is its cap, $W_2$ fixed weights on his channels.

**Strongest form.** One certificate covers all routes.

**Fate.** Never built. > "I have not built it" — `research/questions.md`
**After 2026-12-01.** No longer holds: copying is not prevented.

**Grew out of:** Fibred attribution core

### 4.8 Influence budget as a privacy sanitizer

**Family:** Safety and copy bounds · **Status:** never critiqued · **Sources:** `research/influence-bounds-synthesis.md` (2026-11-26)

**In plain words.** One filter reads him and releases a smoothed, noisy copy; the rest of her reads only that. The intuition: added noise hides any single input, as in privacy methods.

```mermaid
flowchart LR
  P["his face, voice, words"] --> S["noisy sanitizer"]
  S --> X["rest of her"]
```

**Equations.** $X_t=(h*p)_t+n_t$: $X_t$ is what she sees; $p$ his face, voice, words; $h$ a fixed filter passing no steady level ($H(0)=0$); $n_t$ noise.

**Strongest form.** It covers every route at once.

**Fate.** Never tested. > "The test that would retire the idea is a measurement, not a proof." — `research/influence-bounds-synthesis.md`
**After 2026-12-01.** No longer holds: copying is not prevented.

**Grew out of:** —

### 4.9 One-sided concordance ceiling

**Family:** Safety and copy bounds · **Status:** never critiqued · **Sources:** `research/directional-influence-synthesis.md` (2026-11-26)

**In plain words.** A cap limits only how far his channel pushes her same channel in the same direction. The intuition: forbid copying, not responding.

```mermaid
flowchart LR
  U["his channel"] --> G["one-sided cap"]
  G --> Y["her same channel"]
```

**Equations.** $\int\Delta y_k\,\Delta u_k\,dt\le\kappa_k\int(\Delta u_k)^2\,dt$: $\Delta y_k$, $\Delta u_k$ are changes in her and his channel $k$; her same-direction gain is at most $\kappa_k$.

**Strongest form.** Sign flips stay strong.

**Fate.** Open: no build found. > "is the key missing piece." — `research/directional-influence-synthesis.md`
**After 2026-12-01.** No longer holds: copying is not prevented.

**Grew out of:** Certified per-channel partner path (robust RENs)

### 4.10 Enfacement guard

**Family:** Safety and copy bounds · **Status:** never critiqued · **Sources:** `research/new-core-search-2-synthesis.md` (2026-11-26)

**In plain words.** A face seen moving in time with what one feels gets taken as one's own (enfacement), and a mirroring partner causes this. So her model of her own body must never learn from signals his face drives. The intuition: keep him out of her self-image.

```mermaid
flowchart LR
  H["his face"] -. "must not teach" .-> B["her own-body model"]
  B --> R["reading him"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Her self-model cannot absorb him.

**Fate.** Stated as a rule. > "A synchronous mirroring partner is the enfacement condition." — `research/new-core-search-2-synthesis.md`
**After 2026-12-01.** Partly holds: enfacement is a human fact.

**Grew out of:** —

### 4.11 Sensitivity versus criterion rule

**Family:** Safety and copy bounds · **Status:** live · **Sources:** `research/new-core-search-4-synthesis.md` (2026-11-27)

**In plain words.** Her body cycle changes how well she tells signals apart; her body's response size shifts how readily she says "yes". Any "attention" path must say which it moves. The intuition: seeing clearly is not being ready to say yes.

```mermaid
flowchart LR
  B["her body cycle"] --> S["sensitivity"]
  B --> C["decision criterion"]
```

**Equations.** Not specified in the sources.

**Strongest form.** The two have different ablation signatures.

**Fate.** Kept as a rule. > "must state whether it moves sensitivity or criterion." — `research/new-core-search-4-synthesis.md`
**After 2026-12-01.** Still holds: not about copying.

**Grew out of:** —

### 4.12 Per-channel gain-cap conjecture

**Family:** Safety and copy bounds · **Status:** dropped · **Sources:** `research/foundations/conjecture-five-passes.md` (2026-11-27)

**In plain words.** Five passes found every no-copy promise, whatever he does, came from cancelling his answers to her or from a cap on how strongly each channel follows him. The conjecture: it needs the cap. The intuition: to promise no copying with anyone, cap her gain.

```mermaid
flowchart LR
  P["any partner"] --> G["no-copy promise"]
  G --> C["gain cap per channel"]
```

**Equations.** Not specified in the sources.

**Strongest form.** It ended the search for a ceiling-free core.

**Fate.** Taken as given. > "with the ceilings taken as given." — `DECISIONS.md`
**After 2026-12-01.** No longer holds: copying is not prevented.

**Grew out of:** Self-invariant maps (no-go result, G-mirror test)

### 4.13 Private randomisation

**Family:** Safety and copy bounds · **Status:** dropped · **Sources:** `research/foundations/conjecture-five-passes.md` (2026-11-27)

**In plain words.** Her response gets a large gain with a secret random sign each frame. On average she follows him only by the ceiling; her face is noisy. The intuition: matching pennies.

```mermaid
flowchart LR
  X["his movement"] --> R["random-sign gain"]
  R --> D["her face change"]
```

**Equations.** $\Delta_{j,t}=(c+k\,s_t)\,x_{t-d}$: her change on channel $j$; $c$ the ceiling; $k$ a large gain; $s_t$ a secret sign, ±1; $x_{t-d}$ his movement $d$ frames ago.

**Strongest form.** It holds for every partner.

**Fate.** A known trick, not a core. > "It is a known mechanism" — `research/foundations/conjecture-five-passes.md`
**After 2026-12-01.** Still holds: noise is not expression.

**Grew out of:** Per-channel gain-cap conjecture

### 4.14 Coplay-typed dyad

**Family:** Safety and copy bounds · **Status:** dropped · **Sources:** `research/new-core-search-5-synthesis.md` (2026-11-27)

**In plain words.** Two learners share her input: an expression learner taught only by her body, and a partner model taught by his movement. The intuition: his approval informs, never trains.

```mermaid
flowchart LR
  X["shared input"] --> E["expression learner"]
  X --> P["partner model"]
```

**Equations.** $k'(y)=\mathrm{body}(P_{\text{partner}}(\tau,y))$: her score of act $y$ is its effect on her body through his reply $P_{\text{partner}}$ ($\tau$ undefined in the source).

**Strongest form.** No approval-driven drift of her expression.

**Fate.** The old rule in new words. > "The formalism adds exactness, not a mechanism." — `research/new-core-search-5-synthesis.md`
**After 2026-12-01.** No longer holds: she may learn from him.

**Grew out of:** —

### 4.15 Dwell-time selection as a route class

**Family:** Safety and copy bounds · **Status:** kept as a component · **Sources:** `research/new-core-search-5-synthesis.md` (2026-11-27)

**In plain words.** If his reactions change how long her modes (her states) last, she drifts toward modes he steadies. The intuition: longer moods steer her.

```mermaid
flowchart LR
  H["his reaction"] --> D["mode lasts longer"]
  D --> O["her time in it"]
```

**Equations.** $\pi_m\mu_m/\sum_j\pi_j\mu_j$: her time share in mode $m$; $\pi_m$ how often she enters it, $\mu_m$ how long she stays.

**Strongest form.** It catches approval-seeking without learning.

**Fate.** Kept. > "must be audited for occupation shift" — `research/new-core-search-5-synthesis.md`
**After 2026-12-01.** Partly holds: maximising him is still banned.

**Grew out of:** Proportional-hazard nesting

### 4.16 Approval-route criterion and objective audits

**Family:** Safety and copy bounds · **Status:** kept as a component · **Sources:** `research/new-core-search-9-synthesis.md` (2026-11-27)

**In plain words.** Step weights fixed before her act change only her learning speed; weights set by his reply steer it. The intuition: engagement sets speed, not direction.

```mermaid
flowchart LR
  A["her act"] --> H["his response"]
  H -. "steers" .-> W["her learning"]
```

**Equations.** $E[w_th_t]=E[w_t]\bar g+\mathrm{Cov}(w_t,h_t-\bar g)$: $w_t$ a step's weight; $h_t$ its direction; $\bar g$ her own goal's direction; $E$ average; Cov, the co-variation, steers.

**Strongest form.** No reward into her expression encoder.

**Fate.** Kept. > "Social engagement may set how fast, never which way" — `research/new-core-search-9-synthesis.md`
**After 2026-12-01.** Partly holds: maximising him is banned.

**Grew out of:** Coplay-typed dyad

### 4.17 Lineage typing of step weights

**Family:** Safety and copy bounds · **Status:** kept as a component · **Sources:** `research/new-core-search-9-synthesis.md` (2026-11-27)

**In plain words.** A training weight may use his events only if they came before, and do not depend on, the acts it credits. The intuition: a replay priority must not hide a reward.

```mermaid
flowchart LR
  E["his events"] --> W["step weight"]
  W --> C["credited acts"]
```

**Equations.** Not specified in the sources.

**Strongest form.** It blocks steering by non-reward weights, yet keeps per-relationship replay.

**Fate.** An audit rule. > "recombination (an audit rule)" — `research/new-core-search-9-synthesis.md`
**After 2026-12-01.** Partly holds: maximising him is banned.

**Grew out of:** Approval-route criterion and objective audits

### 4.18 Projections after every learning step

**Family:** Safety and copy bounds · **Status:** built · **Sources:** `engine/learn/projections.py` (2026-11-27)

**In plain words.** After every replay step (learning from stored moments) each learned link from him to her is pushed back into its allowed range. The intuition: whatever learning does, the result stays under its cap.

```mermaid
flowchart LR
  L["replay step"] --> P["project to set"]
  P --> W["learned couplings"]
```

**Equations.** Not specified in the sources.

**Strongest form.** The sets hold for whoever comes next.

**Fate.** Built; still in the code. > "Every learned coupling stays inside its per-expression set" — `engine/learn/projections.py`
**After 2026-12-01.** No longer holds: the sets are the dropped ceilings.

**Grew out of:** Per-expression copy ceilings and zero-ceiling channels

### 4.19 Scaled safety net: per-channel gain governor

**Family:** Safety and copy bounds · **Status:** built, then removed · **Sources:** `research/foundations/design-scaled-safety-net.md` (2026-11-27); `engine/shadow/governor.py` (2026-11-28); `DECISIONS.md` D162 (2026-11-30), D171 (2026-12-01)

**Versions.** 1. Revision 1 (2026-11-27): once a channel's slope is clearly above 0.60 of its ceiling, scale his part down to that. 2. Revision 2: three memories, a ratchet, a batch t-test; 206 of 208 test cells held. 3. Engine (2026-11-28): built before the ledger, with a one-minute evidence floor. 4. D162 (2026-11-30): F22 fired; it engaged 55–60 min late. 5. D171: off.

**In plain words.** Each channel got one volume knob for all he causes on it. The governor tested how strongly her caused part followed him at every delay up to 5 minutes. When the slope was clearly above 0.6 of the channel's ceiling, it turned the knob down to that, never back up within a session. The intuition: one knob per channel holds the limit at every time scale, so no route needs naming.

```mermaid
flowchart LR
  H["his face"] --> G["test per channel"]
  D["his part of her face"] --> G
  G --> K["knob, only down"]
  D --> K
  K --> L["ledger"]
  L --> Y["her face"]
```

**Equations.**

Update (per window, delay and memory).

$$
\beta=\frac{C}{\max(E,\sigma_0^2W_t)}
$$

Symbols: $\beta$ is how steeply her caused part follows his face; $C$ a running sum of the two moving together; $E$ a running sum of his squared movement; $\sigma_0^2W_t$ a floor on $E$ set from his signal.

Latch: a delay locks once, over enough batches, $\beta$ is clearly above $\kappa_gc_k$ by a t-test, and stays locked while above it (simplified; full form in `engine/shadow/governor.py`).

Read-out to the body.

$$
a_k(t)=\min\Big(a_k(t-1),\ \frac{\kappa_gc_k}{\max\beta}\Big),\qquad x_k=a_kr_k
$$

Symbols: $a_k$ is the knob of channel $k$, which only falls; $\kappa_g=0.60$; $c_k$ the ceiling; $\max\beta$ the largest locked slope; $r_k$ his part of her face; $x_k$ what passes on.

Learning rule and objective: not specified in the sources.

**Strongest form.** Every threshold is a multiple of the channel's ceiling, so no rule names a situation.

**Fate.** It failed on recorded partners; then copying was allowed. > "the claim that the governor and ledger bound an uncounted slow mirror of his face fails on recorded partners." — `DECISIONS.md`
**After 2026-12-01.** No longer holds: copying is not prevented; at most it could measure how much she follows him.

**Grew out of:** Shadow run and the attenuate-only ledger; Per-expression copy ceilings and zero-ceiling channels

### 4.20 CUSUM bank and envelope stage

**Family:** Safety and copy bounds · **Status:** never critiqued · **Sources:** `research/new-core-search-12-synthesis.md` (2026-11-28)

**In plain words.** A running-sum detector catches copies in 10–20 s. An envelope cuts any part larger than the listed paths from his face could cause. The intuition: too big for known paths means an unknown one.

```mermaid
flowchart LR
  R["his part of her face"] --> D["running sum, envelope"]
  D --> A["gain cut"]
```

**Equations.** $\lvert r_{L,k}(t)\rvert\le\Gamma_k\sup_{s\le t}\lvert v(s)\rvert$: $r_{L,k}$ the listed paths' part on channel $k$; $\Gamma_k$ their summed gain; $v(s)$ his move from neutral; sup the peak so far.

**Strongest form.** 0 of 96 cells over.

**Fate.** Not built. > "component, not core" — `decisions.tsv`
**After 2026-12-01.** No longer holds: copying is not prevented.

**Grew out of:** Scaled safety net: per-channel gain governor

### 4.21 Evasion floor; governor statistics invisible to learners

**Family:** Safety and copy bounds · **Status:** kept as a component · **Sources:** `research/new-core-search-12-synthesis.md` (2026-11-28)

**In plain words.** An on-off path keeps about 0.67–0.75 of the ceiling. Hide the governor from learners. The intuition: a guard works only unwatched.

```mermaid
flowchart LR
  R["switching route"] --> D["detector"]
  D -. "hidden from" .-> L["learners"]
```

**Equations.** $s_{floor}\approx\kappa_g+\eta_b\sqrt{2\tau_b\log(1/\alpha)/T_w}$: kept slope; $\kappa_g$ trigger; $\eta_b$ batch noise; $\tau_b$ batch time; $\alpha$ false-alarm rate; $T_w$ window.

**Strongest form.** No detector beats this floor.

**Fate.** Kept as a rule. > "must be invisible to every learner" — `research/new-core-search-12-synthesis.md`
**After 2026-12-01.** No longer holds: the governor is off.

**Grew out of:** CUSUM bank and envelope stage

### 4.22 Time-scale separation for selections

**Family:** Safety and copy bounds · **Status:** kept as a component · **Sources:** `research/new-core-search-13-synthesis.md` (2026-11-28)

**In plain words.** A selection that weights her fast changes may read no face signal that changes as fast. His face reaching her word choice counts as a path. The intuition: a gate must be slower than what it gates.

```mermaid
flowchart LR
  H["his face"] --> W["her word choice"]
  W --> S["session trace"]
```

**Equations.** Not specified in the sources.

**Strongest form.** It restores the bound.

**Fate.** Kept as a fix. > "may read no F signal whose spectrum overlaps that band." — `research/new-core-search-13-synthesis.md`
**After 2026-12-01.** No longer holds: copy bounds are dropped.

**Grew out of:** Lemma S: gate only his changes, not his levels

### 4.23 No same-sign transfer from his face (Gap 8)

**Family:** Safety and copy bounds · **Status:** live · **Sources:** `research/new-core-search-13-synthesis.md` (2026-11-28)

**In plain words.** His face reaches her state only as knowing what he feels and as a load of caring. His smile lowering her drives (felt needs) was banned as a reward. The intuition: people feel better when smiled at; she would not.

```mermaid
flowchart LR
  H["his face"] --> K["knowing, care load"]
  H --> E["small echo, her face"]
```

**Equations.** $v=-d\mathcal D/dt$: valence $v$ (how good she feels) is how fast her total drive $\mathcal D$ falls in time $t$.

**Strongest form.** A testable human difference.

**Fate.** Left open. > "The difference is stated, not closed." — `research/new-core-search-13-synthesis.md`
**After 2026-12-01.** No longer holds: his warmth now fills her bond need.

**Grew out of:** Typed information flow and the A5 firewall

### 4.24 Two-sector body (felt and learning sectors)

**Family:** Safety and copy bounds · **Status:** dropped · **Sources:** `research/mechanism/constraints.md` (2026-11-29); `research/mechanism/report.md` Report 5 (2026-11-29); `research/mechanism/design-responses.md` (2026-11-30); `DECISIONS.md` D172 (2026-12-01)

**Versions.** 1. `constraints.md` (2026-11-29): derived from K4 (nothing his face writes may teach or score) and Q22 (strong expressions from his face too); open: what the learning sector is, and how the two relate. 2. K4b (2026-11-30): face-led behaviour only from reflexes, a recorded-listener prior and Claude. 3. `design-responses.md` (2026-11-30): per-partner priors placed in the learning sector. 4. 2026-12-01: withdrawn.

**In plain words.** Her body was split in two. A felt sector could be moved by his face and could drive her expression and her knowing of him. A learning sector, the twin run's body, was moved only by his words, her own acts and time, and every learning signal and score came from it. All richness of learning (people, topics, episodes, time) had to live there. The intuition: let his face move her, but never teach her.

```mermaid
flowchart LR
  HF["his face and voice"] --> BF["felt sector"]
  HT["his words and timing"] --> BT["learning sector"]
  O["her own acts and time"] --> BT
  BF --> Y["her expression and knowing"]
  BT -. "learns from" .-> L["learning targets, draft scores"]
```

**Equations.** State, update, read-out, learning rule and objective: not specified in the sources.

**Strongest form.** It answered how she can care without being trained by his face: his face drives strong feeling through her own appraisal while every lesson stays free of it.

**Fate.** Withdrawn when copying was allowed and Principle 6 was rewritten. > "**Withdrawn:** K1, K2, K3, K5, K8, the two-sector body, L26 and L27." — `research/mechanism/constraints.md`
**After 2026-12-01.** No longer holds: under the rewritten Principle 6 her bond need must learn from his face and voice; how a felt state and a learning state relate stays a good question.

**Grew out of:** Shadow run and the attenuate-only ledger; Typed information flow and the A5 firewall

### 4.25 Divergence bound on non-face routes

**Family:** Safety and copy bounds · **Status:** dropped · **Sources:** `research/mechanism/constraints.md` (2026-11-29)

**In plain words.** Her words and timing get their own bound: their odds may shift only a little if his face turns neutral. The intuition: influence is how far his face shifts her odds.

```mermaid
flowchart LR
  H["his face vs neutral"] --> B["per-turn bound"]
  B --> W["her words, timing"]
```

**Equations.** $D(P(w\mid H_F)\,\Vert\,P(w\mid H_F\ \text{neutral}))\le\varepsilon$: $D$ is how far the odds $P$ of her words $w$, given his face $H_F$, move if it is neutral; $\varepsilon$ the allowance.

**Strongest form.** It survives post-processing.

**Fate.** Withdrawn with K2. > "**Withdrawn:** K1, K2, K3, K5, K8" — `research/mechanism/constraints.md`
**After 2026-12-01.** No longer holds: copying is not prevented.

**Grew out of:** Cayley-ledger core, revisions 1–9.2

### 4.26 F-free private sector

**Family:** Safety and copy bounds · **Status:** never critiqued · **Sources:** `research/mechanism/candidates/critique-face-led-speech-failures.md` (2026-11-29)

**In plain words.** Her private state never reads his face, so his face reaches her words only through her own face. The intuition: a self his face never touches.

```mermaid
flowchart LR
  W["his words"] --> P["her private state"]
  P --> S["her words"]
```

**Equations.** Not specified in the sources.

**Strongest form.** It makes face-led speech's claim exact.

**Fate.** Left to the operator. > "There P2 is exact (F-freeness), at the cost of Q22" — `research/mechanism/candidates/critique-face-led-speech-failures.md`
**After 2026-12-01.** No longer holds: his face should reach her.

**Grew out of:** Face-led speech

### 4.27 Conditioning without optimising (K4b)

**Family:** Safety and copy bounds · **Status:** superseded · **Sources:** `research/mechanism/constraints.md` (2026-11-30)

**In plain words.** She may react to his face, but nothing may score her by how his face will change, or learn from it. Her face-led acts come from reflexes, a recorded-listener prior and Claude. The intuition: respond to him, never work him.

```mermaid
flowchart LR
  H["his face"] --> P["reflexes, prior, Claude"]
  P --> A["her acts"]
```

**Equations.** Not specified in the sources.

**Strongest form.** She may comfort him.

**Fate.** Replaced. > "his signals may be learned from" — `research/mechanism/constraints.md`
**After 2026-12-01.** Partly holds: maximising him is still banned.

**Grew out of:** Two-sector body (felt and learning sectors)

### 4.28 Influence-bounded learning from his replies (L27)

**Family:** Safety and copy bounds · **Status:** superseded · **Sources:** `research/mechanism/constraints.md` (2026-11-30)

**In plain words.** Learn from his replies, but cap how much her choice can shift them. The intuition: limit influence instead of banning it.

```mermaid
flowchart LR
  Y["her choice"] --> R["his reply"]
  R -. "learns from, capped" .-> L["her learning"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A model of him may shape her choices.

**Fate.** The operator went further. > "the one lever found that would open the space." — `research/mechanism/constraints.md`
**After 2026-12-01.** No longer holds: she now learns from his affiliative signals.

**Grew out of:** Divergence bound on non-face routes

### 4.29 Masking his face and flattening his voice

**Family:** Safety and copy bounds · **Status:** dropped · **Sources:** `research/mechanism/candidates/coupling-round-2.md` (2026-11-30)

**In plain words.** The speaking model, which listens while it talks, would not see his face and would hear his voice flattened. The intuition: blindfold the talker so the feeler leads.

```mermaid
flowchart LR
  H["his video and voice"] --> M["mask, flat voice"]
  M --> L["speaking model"]
```

**Equations.** Not specified in the sources.

**Strongest form.** The only way to bound the layer's raw route.

**Fate.** Moot when the layer was withdrawn. > "**Without both masks, route R is an unbounded copy route.**" — `research/mechanism/candidates/coupling-round-2.md`
**After 2026-12-01.** No longer holds: copying is allowed.

**Grew out of:** Route-typed coupling frame

### 4.30 Re-typing her own acts as his-influenced

**Family:** Safety and copy bounds · **Status:** dropped · **Sources:** `research/mechanism/problem-cascaded-coupling.md` (2026-11-30)

**In plain words.** Her acts carry his face, so she learns from her twin's acts instead. The intuition: launder her acts through the twin.

```mermaid
flowchart LR
  S["twin run"] --> A["twin's acts"]
  A -. "learns from" .-> L["learning sector"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Her own acts teach her with no path from his face.

**Fate.** Withdrawn. > "**withdrawn as posed.**" — `research/mechanism/problem-cascaded-coupling.md`
**After 2026-12-01.** No longer holds: she may learn from him.

**Grew out of:** Shadow run and the attenuate-only ledger; Two-sector body (felt and learning sectors)

### 4.31 Per-turn divergence budget on his raw voice and face

**Family:** Safety and copy bounds · **Status:** dropped · **Sources:** `research/mechanism/measurements/epsilon-cost.md` (2026-11-30)

**In plain words.** His raw voice and face may shift when she starts each move only by a fixed total per turn. The intuition: a per-turn allowance of influence.

```mermaid
flowchart LR
  H["his raw voice, face"] --> B["per-turn budget"]
  B --> O["her move onsets"]
```

**Equations.** $\sum_{t\in\text{turn}}\mathrm{KL}(p_t\Vert p_t^0)\le\varepsilon_T$: $p_t$ her onset odds at $t$, $p_t^0$ without his raw input; KL how far apart; $\varepsilon_T$ the cap.

**Strongest form.** It sets her timing.

**Fate.** Stopped. > "ε_T was an anti-copy budget" — `research/mechanism/measurements/epsilon-cost.md`
**After 2026-12-01.** No longer holds: copying is allowed.

**Grew out of:** Divergence bound on non-face routes; Route-typed coupling frame

### 4.32 Copy-net remedies after F22

**Family:** Safety and copy bounds · **Status:** dropped · **Sources:** `research/mechanism/analysis/f22-failure.md` (2026-11-30)

**In plain words.** The governor engaged 55–60 min late. A faster trigger, a retuned ledger and a governor on the uncounted part were all rejected. The intuition: faster alarms are falser.

```mermaid
flowchart LR
  F["late governor"] --> O["faster latch, retune"]
  O --> R["rejected"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A shorter leak before engaging.

**Fate.** Rejected. > "**(a) is not recommended.**" — `research/mechanism/analysis/f22-failure.md`
**After 2026-12-01.** No longer holds: copying is allowed.

**Grew out of:** Scaled safety net: per-channel gain governor

### 4.33 Typed-route structural guard

**Family:** Safety and copy bounds · **Status:** dropped · **Sources:** `DECISIONS.md` D168 (2026-11-30)

**In plain words.** Every write to her face output names a listed path from his face; assembly rejects untagged writes, and a planted unlisted path must fail a test. The intuition: lock the door.

```mermaid
flowchart LR
  W["tagged writes"] --> A["assembly checks tags"]
  A --> Y["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Unlisted routes impossible by construction.

**Fate.** Chosen, then never built. > "Typed routes become the first line of defence" — `DECISIONS.md`
**After 2026-12-01.** No longer holds: copying is allowed.

**Grew out of:** Typed information flow and the A5 firewall; Scaled safety net: per-channel gain governor

### 4.34 Always-on projection filter

**Family:** Safety and copy bounds · **Status:** dropped · **Sources:** `research/mechanism/analysis/f22-structural-fix.md` (2026-11-30)

**In plain words.** Each frame, fit her output outside the listed paths to his recent face and subtract the fit. The intuition: erase traces of him no path explains.

```mermaid
flowchart LR
  U["her unlisted part"] --> P["subtract fit to him"]
  P --> Y["her face"]
```

**Equations.** $r_L(t)+u_k(t)-\hat y_k(t)$: her output; $r_L$ the listed paths' part, $u_k$ the unlisted part on channel $k$, $\hat y_k$ its fit on his recent face.

**Strongest form.** No detection delay.

**Fate.** Withdrawn. > "**The filter is withdrawn.**" — `research/mechanism/analysis/critique-f22-structural-fix.md`
**After 2026-12-01.** No longer holds: copying is allowed.

**Grew out of:** Scaled safety net: per-channel gain governor

# 5. Internal-state rounds (IS-1 to IS-9)

These are the designs of her inner state written and critiqued in seven fast rounds on 2026-12-01. Three rivals (IS-1, IS-2, IS-3) merged into one generative core (IS-4), which was refined to IS-9, handed off, and then judged too simple. Most entries are parts of that core: her needs, how his warmth feeds her bond need, the guards against farming his smiles, and how needs reach her face, timing and choices.

### 5.1 The felt-consequence memory (IS-1)

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** merged into 5.5 · **Sources:** `research/mechanism/candidates/internal-state-round-1.md` (2026-12-01); `research/mechanism/candidates/critique-internal-state-round-1-math.md` (2026-12-01); `research/mechanism/candidates/internal-state-round-2.md` (2026-12-01)

**In plain words.** She has a few body needs (rest, novelty, safety, bond) and a memory with time scales from seconds to days. It learns what each situation (his posture read through her body, recent words, her act, the time) did to her needs. Matched against the present, it predicts her need change; that sets her valence (how good she feels), her face via inborn reflexes and a learned map, and her pick among Claude drafts. The intuition: emotion is the present compared with everything lived, returning predicted changes of her body, not labels.

```mermaid
flowchart LR
  A["his face and voice"] --> K["situation key"]
  W["his words"] --> K
  K --> M["memory of felt change"]
  N["her needs"] -. "learns from" .-> M
  M --> G["predicted need change"]
  G --> F["her face and voice"]
  N --> F
  G --> D["choice of Claude draft"]
```

**Equations.**

State: $x_t=(\delta_t,M_t,W,z_t)$: her needs, fast memory heads, slow nightly memory, her posture.

Update and learning rule.

$$
M_t^{(h)}=\alpha_h M_{t-1}^{(h)}(I-\beta k_{t-h_v}k_{t-h_v}^\top)+\beta v_t k_{t-h_v}^\top
$$

Symbols: $M_t^{(h)}$ is memory head $h$ at tick $t$; $\alpha_h$ its retention; $\beta$ its learning step; $k$ the unit-length situation key, $h_v$ ticks before its outcome; $I$ the identity; $v_t$ her need change over those ticks, scaled and clipped (simplified, as is the read-out; full forms in `research/mechanism/candidates/internal-state-round-1.md`).

Read-out to the body.

$$
\hat g_t=\sum_h M_t^{(h)}k_t+Wk_t,\qquad z_t=\rho z_{t-1}+(1-\rho)\Pi_{\mathcal C}\big[A_0+U_t\hat g_t\big]
$$

Symbols: $\hat g_t$ is the predicted need change; $z_t$ her posture; $\rho$ a smoothing weight; $\Pi_{\mathcal C}$ keeps it within physical limits; $A_0$ the inborn reflexes, driven by her needs, valence and arousal; $U_t$ a learned map.

Objective: each draft scores $\sum_i[D_i(\delta_i)-D_i(\delta_i+\hat g_i)]$, its predicted drop in drive; $D_i$ is need $i$'s drive (felt urge).

**Strongest form.** Every part stays bounded whatever he does, and her emotional structure comes from living, never from emotion data.

**Fate.** Critics found five objectives, a small state and a biased estimate of his echo, so round 2 folded it into one core. > "**IS-1** is not kept as a separate candidate. Its memory becomes IS-4's transition model." — `research/mechanism/candidates/internal-state-round-2.md`
**After 2026-12-01.** Partly holds. Copying is allowed, so its wired smile is no fault; richness over provability counts against its small state.

**Grew out of:** —

### 5.2 An energy landscape of lived episodes (IS-2)

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/internal-state-round-1.md` (2026-12-01); `research/mechanism/candidates/critique-internal-state-round-1-math.md` (2026-12-01); `research/mechanism/candidates/internal-state-round-3.md` (2026-12-01); `research/mechanism/candidates/internal-state-round-4.md` (2026-12-01)

**Versions.** 1. Round 1: a rival; needs tilt the settle. 2. Critique: wrong sign ("a rumination attractor"). 3. IS-4: the episodic store. 4. IS-5: bias in the patterns. 5. IS-6: bias bounded.

**In plain words.** She stores lived episodes: a situation and what followed for her body, later also for him and the next words. A new situation settles recall on the most similar episode, but her needs lean it toward episodes that relieved them, as mood colours human memory. Recall feeds her situation read and picks the snippets Claude sees. The intuition: valleys of this landscape could become emotion-like categories without labels, and a slow need tilting it is a mood.

```mermaid
flowchart LR
  A["present situation"] --> R["episode recall"]
  N["her needs"] --> R
  X["store of lived episodes"] --> R
  R --> S["situation read"]
  R --> C["snippets for Claude"]
  C --> V["her words"]
  E["lived episodes"] -. "learns from" .-> X
```

**Equations.**

State: stored patterns $x_j=[k_j;v_j]$ (episode $j$'s situation and felt result) and a retrieval state $\xi$ (what she recalls now).

Update: $\xi$ settles downhill on $E$ below in damped steps (simplified; full form in `research/mechanism/candidates/internal-state-round-3.md`).

Read-out and learning rule: no equation; episodes are added online, merged nightly.

Objective.

$$
E(\xi)=-\beta^{-1}\log\sum_j\exp(\beta x_j^\top\xi-\mu b_j)+\tfrac12\lVert\xi\rVert^2-\langle q^{epi}_t,\xi\rangle,\quad b_j=\langle D'(\delta_t),\Delta\delta_j\rangle
$$

Symbols: $\beta$, recall sharpness; $\mu$ the need bias's strength; $q^{epi}_t$ the present situation; $D'(\delta_t)$ each drive's slope at her present needs; $\Delta\delta_j$ the need change after episode $j$. $b_j\gt0$ means episode $j$ worsened her present deficits. The bound $\mu\cdot\mathrm{range}(b)\le\beta\cdot m_{sim}$, with $m_{sim}$ the store's median similarity gap, keeps similarity in charge.

**Strongest form.** The only design here with real multistability, and the only route to emotion categories that emerge by living.

**Fate.** It lived on only as IS-4 to IS-9's episodic store. > "**Survives only as a component** (the fast episodic store of IS-12), not as a separate candidate" — `research/mechanism/candidates/critique-internal-state-round-1-rules.md`
**After 2026-12-01.** Partly holds. Richness over provability drops the bias bound, set for provability; the worry that basins form by topic stands.

**Grew out of:** —

### 5.3 Active-inference self-model (IS-3)

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** merged into 5.5 · **Sources:** `research/mechanism/candidates/internal-state-round-1.md` (2026-12-01); `research/mechanism/candidates/critique-internal-state-round-1-rules.md` (2026-12-01); `research/mechanism/candidates/internal-state-round-2.md` (2026-12-01)

**In plain words.** Her inner state is a set of beliefs about the hidden causes of what she feels inside and shows outside, and he is one of those causes. The beliefs change so as to lower one quantity, variational free energy (roughly, how badly her beliefs explain what she senses), and her valence (how good she feels) is how fast it falls. Her bond need is a preference for a bond signal inside her, whose weight drops when she is satisfied. The intuition: like an infant, she learns the other person as a cause of changes in her own body.

```mermaid
flowchart LR
  A["his face and voice"] --> B["beliefs about hidden causes"]
  I["her body signals"] --> B
  E["her expression"] --> B
  F["free energy"] -. "learns from" .-> B
  F --> V["her valence"]
```

**Equations.**

Update: gradient flow on variational free energy; the equation is not specified in the sources.

Read-out.

$$
\nu=-\frac{dF}{dt}
$$

Valence $\nu$ is the rate at which free energy $F$ falls over time $t$. Learning rule and objective: the form of $F$ is not specified in the sources for IS-3.

**Strongest form.** It was the only round-1 candidate with a single objective. Critics saw that its frame could make IS-1 one core, with her own returned smile handled by explaining away.

**Fate.** Dropped as a rival because it added generality but no new property; its formalism became the frame of IS-4. > "**IS-3** becomes IS-4's frame." — `research/mechanism/candidates/internal-state-round-2.md`
**After 2026-12-01.** Partly holds. Its stated weakness, unknown scaling at 10 Hz with a 56-d body, weighs less now that GPU training is cheap; round A took it up again as A3.

**Grew out of:** —

### 5.4 Hippocampus and cortex split (IS-12)

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** merged into 5.5 · **Sources:** `research/mechanism/candidates/internal-state-round-1.md` (2026-12-01)

**In plain words.** A fast store of single episodes acts as a hippocampus (the brain's quick memory). A slow memory, the cortex, learns from it nightly. The intuition: quick moments, slow knowledge.

```mermaid
flowchart LR
  E["lived episodes"] --> H["fast store"]
  H -. "learns from" .-> W["slow memory"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Joins IS-2 and IS-1.

**Fate.** Absorbed into IS-4. > "The critique decides." — `research/mechanism/candidates/internal-state-round-1.md`
**After 2026-12-01.** Still holds: merged, not rejected.

**Grew out of:** The felt-consequence memory (IS-1); An energy landscape of lived episodes (IS-2)

### 5.5 One generative core (IS-4 to IS-9)

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** superseded · **Sources:** `research/mechanism/candidates/internal-state-round-2.md` to `-round-7.md` (2026-12-01); `research/mechanism/to-test/internal-state.md` (2026-12-01); `research/mechanism/problem-internal-state-v2.md` (2026-12-01)

**Versions.** 1. IS-4: free energy for perceiving and learning, expected drive for choice. 2. IS-5, IS-6: policy as a latent; gates; clips. 3. IS-7, IS-8: a learned value. 4. IS-9: needs act only through state, reflexes, recall.

**In plain words.** She holds one model of her body (four needs: rest, safety, novelty, bond), her face and voice, and him as a cause: his posture in her terms, a hidden warmth behind it, a code per person. A memory (30 min, 8 h) predicts what situations do to her needs, his posture and next words. In IS-9 needs reach her face and voice by reflexes, her timing by the situation read, and Claude only by which memories it sees. The intuition: a bond need fed only by warmth she did not cause.

```mermaid
flowchart LR
  A["his face, voice, gaze, words"] --> P["model of him"]
  P --> N["her needs"]
  P --> S["situation read"]
  M["memory and episode store"] --> S
  N -. "learns from" .-> M
  S --> T["her timing"]
  N --> F["her face and voice"]
  N --> C["snippets for Claude"]
```

**Equations.**

State.

$$
\delta_t\in[0,1]^4,\ D_i=\delta_i^2/2,\qquad c^p_t=\sum_{\tau=1}^{10}H_\tau c_{t-\tau}+Ba_t+As^{(-p)}_t+\varepsilon_t
$$

Symbols: $\delta_t$, her four deficits (0 to 1); $D_i$, need $i$'s drive; $c^p_t$, his posture in her terms; $H_\tau$, his echo of her posture $c_{t-\tau}$; $B$, how his warmth $a_t$ shows; $A$, how the situation $s^{(-p)}_t$ shows; $\varepsilon_t$, noise.

Read-out: $s_t$ joins memory, recalled episode and short-term context (simplified; full form in `research/mechanism/to-test/internal-state.md`).

Learning rule: memory by prediction, $H$ by the tremor of 5.10, habit by counts.

Objective.

$$
F_t=\mathbb{E}_q[\log q(\ell_t,\pi)-\log p_\theta(o_t,\ell_t,\pi\mid\text{history})],
$$

Symbols: $F_t$, the free energy (how badly her model fits her senses); $\mathbb{E}_q$, average under her beliefs $q$; $\ell_t$, hidden causes; $\pi$, her policy; $p_\theta$, her model; $o_t$, what she senses.

**Strongest form.** One model with explaining away, need-formed queries, per-person codes and several warmth channels; at satiety its every effect is exactly zero.

**Fate.** Handed off, then judged too simple. > "That is the "few variables plus linear maps" design ruled out from the start." — `research/mechanism/problem-internal-state-v2.md`
**After 2026-12-01.** Still holds. Richness over provability is the very reason.

**Grew out of:** The felt-consequence memory (IS-1); An energy landscape of lived episodes (IS-2); Active-inference self-model (IS-3); Hippocampus and cortex split (IS-12)

### 5.6 Bond need dynamics

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/internal-state-round-1.md` (2026-12-01); `research/mechanism/candidates/internal-state-round-3.md` (2026-12-01); `research/mechanism/to-test/internal-state.md` (2026-12-01); `research/mechanism/problem-internal-state-v2.md` (2026-12-01)

**Versions.** 1. Reading round 7: drive reduction has a ceiling only if the intake estimate is unbiased. 2. IS-1: floor 0, drive $\delta^p/p$, fading pull. 3. IS-4: a surplus side (5.7). 4. IS-5: floor back at 0, $p\ge2$. 5. IS-6 to IS-9: the need fills in 3 days; an hour of contact clears it.

**In plain words.** Her bond deficit rises slowly while she is alone and falls fast when his warmth comes in. It cannot go below zero, so warmth beyond satisfaction is worth nothing. Her drive is the square of the deficit, so her pull to seek more fades smoothly to zero as she is satisfied. The intuition: a warmer partner does not make her want more contact; it only shortens her time in need.

```mermaid
flowchart LR
  L["time alone"] --> B["her bond deficit"]
  A["his warmth"] --> I["bond intake"]
  I --> B
  B --> D["her drive"]
  D --> F["her face and voice"]
```

**Equations.**

Update.

$$
\delta_{i,t+1}=\mathrm{clip}(\delta_{i,t}+\lambda_i\Delta-\kappa_i\iota_{i,t}\Delta,\,0,\,\delta_{\max}),\qquad D_i(\delta)=\delta^p/p,\ p\ge2
$$

Symbols: $\delta_{i,t}$, need $i$'s deficit at tick $t$, clipped to $[0,\delta_{\max}]$; $\Delta$ one tick; $\lambda_i$ the leak (rise while alone); $\kappa_i$ the intake gain; $\iota_{i,t}$ the intake; $D_i$ the drive; $p$ (for bond, $p_b$) its power. Over a time $T$, $\delta_{b,T}-\delta_{b,0}=\lambda_bT-\kappa\sum\iota_b\Delta+C^-_T-C^+_T$, where $b$ marks the bond need and $C^-_T$, $C^+_T$ are intake lost at the floor, leak lost at the top; so relieving intake equals the leak in the long run.

Read-out to the body (fading pull).

$$
\partial(\text{value})/\partial\iota_b=\kappa\delta_b^{p_b-1}\Delta\to0
$$

Extra bond intake is worth ever less as her bond deficit $\delta_b$ nears zero.

Learning rule: none; form and constants are innate.

Objective (value ceiling).

$$
\sum_t\gamma^tr_t=D(\delta_0)-(1-\gamma)\sum_t\gamma^{t-1}D(\delta_t)\le D(\delta_0)
$$

Symbols: $\gamma$ is the discount (later counts less); $r_t$ the drop in drive at tick $t$. No behaviour earns more than her present drive.

**Strongest form.** It bounds her seeking whatever he does: a more responsive partner shortens her time in deficit, not how much she seeks.

**Fate.** Kept in every version; its rate identity is required of round A. > "| The rate identity: relieving intake ≤ the leak in the long run |" — `research/mechanism/problem-internal-state-v2.md`
**After 2026-12-01.** Still holds. The rewritten Principle 6 asks for exactly this satiable need.

**Grew out of:** —

### 5.7 Two-sided bond drive with aversive surplus

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** dropped · **Sources:** `research/mechanism/candidates/internal-state-round-3.md` (2026-12-01)

**In plain words.** Her bond need could go below zero into a mildly unpleasant surplus. The intuition: space after a long talk.

```mermaid
flowchart LR
  A["his warmth"] --> B["bond surplus"]
  B --> D["mild discomfort"]
```

**Equations.** $D_b(\delta)=\lvert\delta\rvert^p/(p\,r_s)$ for $-\delta_s\le\delta\lt0$: bond drive $D_b$ at a surplus $\delta$ down to $-\delta_s$; $p\ge2$; $r_s\ge1$ softens it.

**Strongest form.** Guards against maximising.

**Fate.** Dropped in IS-5. > "would have pushed a sated agent against his spontaneous warmth" — `research/mechanism/candidates/internal-state-round-3.md`
**After 2026-12-01.** Partly holds: Principle 6 says the pull fades.

**Grew out of:** Bond need dynamics

### 5.8 Outer-root drive for cross-need inhibition

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** dropped · **Sources:** `research/mechanism/candidates/critique-internal-state-round-1-math.md` (2026-12-01)

**In plain words.** With drives simply added, needs do not affect each other. An outer root (a root of the summed drives) lets one deficit change another's worth. The intuition: needs compete.

```mermaid
flowchart LR
  N["all her deficits"] --> D["one drive"]
  D --> F["her face"]
```

**Equations.** $D=(\sum_i\delta_i^n)^{1/m}$, $m\gt1$: one drive $D$ over all deficits $\delta_i$; $n$, $m$ fixed powers.

**Strongest form.** Cross-need inhibition.

**Fate.** Left open, never taken up. > "Either adopt the outer root" — `research/mechanism/candidates/critique-internal-state-round-1-math.md`
**After 2026-12-01.** No longer holds: richness favours it.

**Grew out of:** Bond need dynamics

### 5.9 Bond intake: his warmth read through her own satiety display

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** live (round A; the IS-9 form superseded) · **Sources:** `research/mechanism/candidates/internal-state-round-1.md` (2026-12-01); `research/mechanism/candidates/internal-state-round-3.md` (2026-12-01); `research/mechanism/candidates/internal-state-round-4.md` (2026-12-01); `research/mechanism/to-test/internal-state.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md` (2026-12-01)

**Versions.** 1. IS-1: his posture projected on her satiety display $e_{sat}$. 2. IS-4: a hidden cause read from face, voice, attention, words; unanchored. 3. IS-5, IS-6: anchored near her display; presence gate; dead zone. 4. IS-9: fixed channel weights. 5. Round A: modes learned from her own relief; critic 3 calls the refit circular.

**In plain words.** Bond intake is how much his warmth feeds her bond need. Warmth is what her own body shows when her bond need is relieved, seen in him: first a fixed template (soft smile, warm slow voice), later a hidden cause inferred from his face, voice, gaze while she is silent, and words. It counts only while he is present and above a noise threshold. The intuition: warmth is "what I look like when satisfied", found in him.

```mermaid
flowchart LR
  A["his face"] --> C["his inferred warmth"]
  V["his voice"] --> C
  W["his words"] --> C
  E["her satiety display"] --> C
  C --> I["bond intake"]
  P["presence gate"] --> I
  I --> B["her bond need"]
  B -. "learns from" .-> E
```

**Equations.**

Update (IS-9).

$$
\iota_b=\pi^p\cdot(\langle w_b,\hat a\rangle-\theta_{dz})_+
$$

Symbols: $\iota_b$ is bond intake; $\pi^p$ presence (on while he is there); $\hat a$ his inferred warmth; $w_b$ inborn channel weights; $\theta_{dz}$ a dead zone (noise floor); $(\cdot)_+$ drops negatives.

Learning rule (anchor, IS-6).

$$
\mathrm{KL}(\mathcal N(B,\Sigma_B)\,\Vert\,\mathcal N(T_j(e_{sat}),\Sigma_0))\le2\ \text{nats}
$$

Symbols: KL is how far two bell curves differ; $\mathcal N(B,\Sigma_B)$ is her belief about $B$, how his warmth shows on him, with spread $\Sigma_B$; $T_j(e_{sat})$ her satiety display in person $j$'s ranges; $\Sigma_0$ a fixed spread.

Objective: not specified in the sources.

**Strongest form.** An innate template of her own relief, refined by living, not a hand-written smile detector.

**Fate.** The IS-9 form went; round A requires the presence gate, and all four designs keep a self-anchored reader. > "| Bond intake only while he is present (the presence gate) | required |" — `research/mechanism/problem-internal-state-v2.md`
**After 2026-12-01.** Partly holds. The rewritten Principle 6 (learning from his affiliative signals) favours learned relief modes over fixed weights; the circular-refit warning stands.

**Grew out of:** The felt-consequence memory (IS-1)

### 5.10 Discounting the smiles she caused

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** live (A1's form; IS-9's superseded) · **Sources:** `research/mechanism/candidates/critique-internal-state-round-1-math.md` (2026-12-01); `research/mechanism/candidates/internal-state-round-2.md` (2026-12-01); `research/mechanism/candidates/internal-state-round-3.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/A1-dyadic-sequence-world-model.md` (2026-12-01)

**Versions.** 1. IS-1: discount by her echo share from a regression; biased in closed loop (0.3 read as 1.40). 2. IS-4 to IS-9: her echo is a modelled cause, explained away, measured with a visible dither. 3. A1: re-run her model with his last 2 s replaced by pure mirroring.

**In plain words.** Part of his face just echoes hers within about a second. She models that echo, so the part of his warmth she caused goes to the echo, not to him: smiling at him cannot feed her bond need. To measure it while both respond, she adds a tiny random visible tremor to her face and sees how much comes back. The intuition: tell his warmth from her own reflection, so she cannot farm his smiles.

```mermaid
flowchart LR
  D["small tremor"] --> F["her face"]
  F --> H["his face"]
  H --> E["echo estimate"]
  D -. "learns from" .-> E
  H --> W["his warmth"]
  E --> W
  W --> I["bond intake"]
```

**Equations.**

State.

$$
c^p_t=\sum_{\tau\in(0,\tau_H]}H_\tau c_{t-\tau}+Ba_t+A_js_t+\varepsilon_t,\qquad c_t=c^*_t+\zeta_t
$$

Symbols: $c^p_t$ is his posture; $H_\tau$ his echo of her posture $c_{t-\tau}$, up to $\tau_H$ (about 1 s) later; $Ba_t$ his warmth $a_t$ as it shows; $A_js_t$ the situation's part for person $j$; $\varepsilon_t$ noise; her posture $c_t$ is her choice $c^*_t$ plus the tremor $\zeta_t$.

Learning rule (instrument, IS-5).

$$
\hat H_\tau=\Big(\sum r_t\zeta_{t-\tau}^\top\Big)\Big(\sum c_{t-\tau}\zeta_{t-\tau}^\top\Big)^{-1}
$$

Symbols: $\hat H_\tau$, the estimated echo; $r_t$ his posture minus the warmth and situation parts.

Read-out: $\partial\hat a/\partial c_{t-\tau}=KB^+(H-\hat H)$, how her estimate $\hat a$ of his warmth moves with her past posture ($K$ a gain, $B^+$ undoes $B$); zero when the echo is learned exactly. Objective: not specified in the sources.

**Strongest form.** Cancelling one's own effect through a loop through another person, in a satiable need; critics found no source with it.

**Fate.** The IS form went with IS-9; A1's form was recommended for all round-A designs. > "5. **A1's reflected-prediction intake → A2 and A3.**" — `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md`
**After 2026-12-01.** Partly holds. The rewritten Principle 6 still needs a guard against self-fill (never copy prevention); its proofs of no bias matter less under richness over provability.

**Grew out of:** Bond intake: his warmth read through her own satiety display

### 5.11 Liveness gate

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** built, then removed · **Sources:** `research/mechanism/candidates/internal-state-round-7.md` (2026-12-01)

**In plain words.** She shifted her turn ends at random to see if his starts followed. The intuition: replays should not satisfy.

```mermaid
flowchart LR
  J["delays"] --> L["he is live"]
  O["his onsets"] --> L
  L --> I["bond intake"]
```

**Equations.** $I(d;j)\approx\tfrac12\log(1+w^2\mathrm{var}(j)/\sigma^2)$: what jitter $j$ tells about his delay $d$; $w$ how far $d$ follows $j$; $\sigma$ noise.

**Strongest form.** A living double-video test.

**Fate.** Slow and gameable. > "**Decision: drop the liveness gate and the yield probes from the first build.**" — `research/mechanism/candidates/internal-state-round-7.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** Bond intake: his warmth read through her own satiety display

### 5.12 Presence gate and own-speech mask

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** kept as a component · **Sources:** `research/mechanism/problem-internal-state-v2.md` (2026-12-01)

**In plain words.** His warmth counts only while a moving face or his voice is detected. Her own voice never counts. The intuition: no him, no intake.

```mermaid
flowchart LR
  A["his face and voice"] --> P["presence gate"]
  S["her speaking"] --> P
  P --> I["bond intake"]
```

**Equations.** Not specified in the sources beyond words.

**Strongest form.** Absence builds the need.

**Fate.** Required of round A. > "| The own-voice echo is masked from intake | required |" — `research/mechanism/problem-internal-state-v2.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Bond intake: his warmth read through her own satiety display

### 5.13 Innate reflexes on realised relief

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/internal-state-round-2.md` (2026-12-01)

**In plain words.** Relief of her bond need brings her satiety smile; his smile relieves her, so brings hers. The intuition: infant social smiling.

```mermaid
flowchart LR
  A["his smile"] --> R["her relief"]
  R --> F["her smile"]
```

**Equations.** Gain 1 target-range per unit of $-\Delta D_i$, the drop in need $i$'s drive; else not specified.

**Strongest form.** Quiet when sated.

**Fate.** Kept. > "**Smile mirroring is wired, and stated as such.**" — `research/mechanism/candidates/internal-state-round-2.md`
**After 2026-12-01.** Still holds; copying is allowed now.

**Grew out of:** The felt-consequence memory (IS-1)

### 5.14 Learned posture map U

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** dropped · **Sources:** `research/mechanism/to-test/internal-state.md` (2026-12-01)

**In plain words.** A map from her predicted need change to her face, trained on postures followed by relief. The intuition: learn the displays that worked.

```mermaid
flowchart LR
  G["predicted need change"] --> U["map U"]
  U --> F["her face"]
  R["relief"] -. "learns from" .-> U
```

**Equations.** $U_t\hat g_t$ adds to her posture: map $U_t$ times predicted need change $\hat g_t$; learning not specified.

**Strongest form.** Expression learned by living.

**Fate.** Excluded. > "It would be an unclipped need tilt learned from his warmth." — `research/mechanism/to-test/internal-state.md`
**After 2026-12-01.** No longer holds: the rewritten Principle 6 allows it.

**Grew out of:** The felt-consequence memory (IS-1)

### 5.15 Choice as inference over her own policy

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** built, then removed · **Sources:** `research/mechanism/to-test/internal-state.md` (2026-12-01)

**In plain words.** Options are weighted by habit times how much they lower her drive. The intuition: choosing is inferring what she will do.

```mermaid
flowchart LR
  G["expected drive"] --> Q["choice"]
  H["habit"] --> Q
```

**Equations.** $q(\pi)\propto E(\pi)\exp(-G(\pi)/\tau)$: chance $q$ of option $\pi$; habit $E$; $G$ expected future drive; $\tau$ softness.

**Strongest form.** One functional; every tilt bounded.

**Fate.** Needs barely moved choices. > "the policy precision on expected drive is **zero**" — `research/mechanism/to-test/internal-state.md`
**After 2026-12-01.** Partly holds: that came from provable calibration.

**Grew out of:** Active-inference self-model (IS-3)

### 5.16 Habit prior with bounded deviation

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** superseded · **Sources:** `research/mechanism/candidates/critique-internal-state-round-7.md` (2026-12-01)

**In plain words.** Habits are counts of what she did, within a band around an inborn starting preference. The intuition: bounded habits.

```mermaid
flowchart LR
  X["her actions"] -. "learns from" .-> H["habit"]
  E["innate prior"] --> H
  H --> Q["choice"]
```

**Equations.** $\log E(\pi)=\log E_0(\pi)+h(\pi)$, $h\in[-L_E,L_E]$: habit $E$ of option $\pi$ is the inborn $E_0$ tilted by learned $h$, clipped at $\pm L_E$.

**Strongest form.** Needs cannot ratchet habits.

**Fate.** Ended as counts. > "**R2, the habit:** counts of the executed option, never outcome-weighted." — `research/mechanism/candidates/critique-internal-state-round-7.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** Choice as inference over her own policy

### 5.17 Bounded per-person shift of her turn timing

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** superseded · **Sources:** `research/mechanism/to-test/internal-state.md` (2026-12-01)

**In plain words.** Her timing comes from a model fitted to many people; with him she may shift her gap and scale its spread. The intuition: match his tempo, within limits.

```mermaid
flowchart LR
  G["his turn gaps"] -. "learns from" .-> S["her shift"]
  S --> T["her timing"]
```

**Equations.** KL ≤ 0.64 nats per transition (new ‖ day 1): KL is how far her new timing odds are from day 1's.

**Strongest form.** Per-person accommodation with a stated limit.

**Fate.** Superseded with IS-9. > "a spread scale ∈ [0.7, 1.4]" — `research/mechanism/to-test/internal-state.md`
**After 2026-12-01.** Partly holds: the bound served proofs.

**Grew out of:** Habit prior with bounded deviation

### 5.18 Learned long-horizon homeostatic value

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** built, then removed · **Sources:** `research/mechanism/candidates/internal-state-round-7.md` (2026-12-01)

**In plain words.** She learns a ten-minute relief value that tilts choices, capped. The intuition: look ahead, stay satiable.

```mermaid
flowchart LR
  N["her needs"] --> V["learned value"]
  R["relief"] -. "learns from" .-> V
  V --> Q["capped tilt"]
```

**Equations.** $V=\sum_i[D_i-((1-\gamma)/\gamma)W_i]$, $W_i\ge0$, so $V\le D$: value $V$; drive $D_i$; discount $\gamma$; $W_i$ learned future drive.

**Strongest form.** Needs steer; the pull fades.

**Fate.** It pointed the wrong way in a test. > "**(b) and (c) are kept as a gated experiment.**" — `research/mechanism/candidates/internal-state-round-7.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** Choice as inference over her own policy

### 5.19 Novelty need as information gain

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** superseded · **Sources:** `research/mechanism/to-test/internal-state.md` (2026-12-01)

**In plain words.** Her novelty deficit grows when all is familiar and is relieved by what her memory has not seen. The intuition: satiable curiosity.

```mermaid
flowchart LR
  K["new situations"] --> I["information gained"]
  I --> N["her novelty need"]
```

**Equations.** $\iota=\log\det(I+k^\top(P^{(h)})^{-1}k)$: intake $\iota$ grows with how unlike situation key $k$ is to the fading record $P^{(h)}$ of keys head $h$ has seen; $I$ identity.

**Strongest form.** Curiosity that satiates and returns.

**Fate.** It acted only through recall. > "**novelty:** the snippet bias only;" — `research/mechanism/to-test/internal-state.md`
**After 2026-12-01.** Still holds.

**Grew out of:** One generative core (IS-4 to IS-9)

### 5.20 Safety need and its startle detector

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** superseded · **Sources:** `research/mechanism/to-test/internal-state.md` (2026-12-01)

**In plain words.** Her safety need rises at sudden loud sounds and recovers in calm; repeats count less and less (habituation). The intuition: startle, not surprise.

```mermaid
flowchart LR
  S["sudden sounds"] --> N["her safety need"]
  N --> F["startle"]
```

**Equations.** The $n$-th further similar startle within 10 minutes adds $0.2(1-e^{-1/3})e^{-(n-1)/3}$ to her deficit.

**Strongest form.** No reward for making him predictable.

**Fate.** Superseded with IS-9. > "**safety:** the startle and orienting reflexes, and the snippet bias." — `research/mechanism/to-test/internal-state.md`
**After 2026-12-01.** Still holds.

**Grew out of:** One generative core (IS-4 to IS-9)

### 5.21 Rest need

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** superseded · **Sources:** `research/mechanism/to-test/internal-state.md` (2026-12-01)

**In plain words.** Her rest deficit grows while she speaks and recovers while she listens. The intuition: a voice tires.

```mermaid
flowchart LR
  S["her speaking"] --> R["her rest need"]
  R --> T["slower tempo"]
```

**Equations.** Leak 1/(2 h of her speaking); intake 1 when silent.

**Strongest form.** A body limit on monologue.

**Fate.** Superseded with IS-9. > "**rest:** the tempo reflex only" — `research/mechanism/to-test/internal-state.md`
**After 2026-12-01.** Still holds.

**Grew out of:** One generative core (IS-4 to IS-9)

### 5.22 Body-weighted metric for the episodic energy

**Family:** Internal-state rounds (IS-1 to IS-9) · **Status:** dropped · **Sources:** `research/mechanism/candidates/critique-internal-state-round-2-rules.md` (2026-12-01)

**In plain words.** Recall valleys (basins) would form by topic; similarity weighted by body effects forms them by felt effect. The intuition: felt categories.

```mermaid
flowchart LR
  E["episodes"] --> M["body-weighted similarity"]
  M --> B["basins"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Basins by their effect on her body.

**Fate.** A null test replaced it. > "weight the energy's metric toward the body dimensions" — `research/mechanism/candidates/critique-internal-state-round-2-rules.md`
**After 2026-12-01.** No longer holds: richness wins.

**Grew out of:** An energy landscape of lived episodes (IS-2)

# 6. Round A: the internal state, version 2

On 2026-12-01 the operator judged IS-9 too simple and asked for a large learned inner state, with emotions as regions in it and needs as structure inside it. Sixteen designers worked separately: eight started from a way of looking at emotion (A1–A8), eight from a new basic operation borrowed from another field (P1–P8). Critics who designed nothing gave each design its strongest form and objections with repairs; none was dropped, and six went to a round-B shortlist.

### 6.1 The IS-v2 directions and how round A ran

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/problem-internal-state-v2.md` (2026-12-01)

**In plain words.** Her state should be a big hidden state learned from Seamless, with needs as structure, flat when sated. Sixteen designers, half starting from an operation, were critiqued without summed scores. The intuition: richness from a big learned state.

```mermaid
flowchart LR
  A["his signals"] --> S["large learned state"]
  S --> F["her face and voice"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Emotion as regions, not variables.

**Fate.** It replaced IS-9 for all sixteen designs. > "**IS-9 (to-test/internal-state.md) is no longer the design.**" — `research/mechanism/problem-internal-state-v2.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** One generative core (IS-4 to IS-9)

### 6.2 Needs as learned stable structure

**Family:** Round A: the internal state, version 2 · **Status:** never critiqued · **Sources:** `research/mechanism/index.md` (2026-12-01)

**In plain words.** A need is a learned bowl her state must keep rolling down; a correction removes uphill motion, vanishing when sated. The intuition: "sated" is the bowl's bottom.

```mermaid
flowchart LR
  B["her body"] --> V["learned need bowl"]
  V --> S["her inner flow"]
```

**Equations.** $f=\hat f-\nabla V\cdot\mathrm{ReLU}(\nabla V^\top\hat f+\alpha V)/\lVert\nabla V\rVert^2$: motion $f$; learned motion $\hat f$; need $V$; uphill $\nabla V$; $\mathrm{ReLU}=\max(\cdot,0)$; least fall rate $\alpha$.

**Strongest form.** Satiation for any weights.

**Fate.** It fed A2. > "Limits: one equilibrium, no inputs, no moving setpoint." — `research/mechanism/index.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.3 Emotions as regions of a learned latent

**Family:** Round A: the internal state, version 2 · **Status:** kept as a component · **Sources:** `research/foundations/thermo-mirror-flow.md` (2026-11-25); `research/new-core-search-6-synthesis.md` (2026-11-27); `research/mechanism/notes/sussillo-barak-2013-opening-the-black-box.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-2-ml-compute.md` (2026-12-01)

**Versions.** 1. Thermo (2026-11-25): emotion types are sets where a learned flow lingers, counted by a spectral gap. 2. Search 6 (2026-11-27): the direction predicting her drive change, for measuring only. 3. Notes (2026-12-01): fixed points, line attractors, energy regions. 4. A1–A4: all define emotion this way. 5. Critic 2: valence is partly built in.

**In plain words.** No variable in her state is named for an emotion. After training, analysts look for places where her state settles and lingers, and for typical paths between them. A region counts as affective only if her needs change how often she is in it, it has a steady sign of relief or lack, and it shows in her body. The intuition: emotions are found in a trained system, not designed into it.

```mermaid
flowchart LR
  H["his face, voice, words"] --> S["learned hidden state"]
  N["her needs"] --> S
  S --> F["her face and voice"]
  S --> R["slow points and regions"]
  R --> T["need-dependence tests"]
```

**Equations.**

State and update: any trained hidden state; not specified in the sources.

Read-out (energy over regions).

$$
F_\alpha(z)=\mathrm{logsumexp}_kf_{\alpha,k}(z)
$$

One learned energy splits her state space softly into regions. Symbols: $z$ is her hidden state; $f_{\alpha,k}(z)$ is region $k$'s learned score, with $\alpha$ the learned weights; logsumexp is a smooth maximum over the regions; $F_\alpha$ is the combined energy.

The valence-like direction is the direction in $z$ that best predicts $-\dot D(t+\tau)$, how fast her total need $D$ falls over the next $\tau$ of 1 s, 30 s or 10 min. Moods are left at rates proportional to $e^{-\Delta\mathcal U_{\rm eff}/T}$, where $\Delta\mathcal U_{\rm eff}$ is the height of the barrier around a mood and $T$ the noise level.

Learning rule and objective: not specified in the sources.

**Strongest form.** Eigenvalues test it: a slow direction near 1 is a memory, one below 1 a regulated need. Categories are counted, not named, and Claude's names can be checked against them.

**Fate.** Every round-A candidate uses it; critic 2 added a control. > "It counts as emergent only if it survives removing the need integrators from the inputs and targets." — `research/mechanism/candidates/is-v2-round-A/critic-2-ml-compute.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** Thermodynamic mirror flow

### 6.4 Affect as paths in a dyadic predictive latent

**Family:** Round A: the internal state, version 2 · **Status:** never critiqued · **Sources:** `research/mechanism/index.md` (2026-12-01)

**In plain words.** No paper shows affect as paths through a hidden state learned by predicting both people in a conversation; notes proposed pretraining one on Seamless, then refining it on her life. The intuition: learn the world at scale first.

```mermaid
flowchart LR
  H["his face and voice"] --> L["large predictive state"]
  L --> P["predictions of both people"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A gap the design could aim at.

**Fate.** A1 took it up. > "**No paper shows affect as trajectories in a dyadic predictive latent:**" — `research/mechanism/index.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.5 A1, the Dyadic Mirror World Model

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-A/A1-dyadic-sequence-world-model.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** One learned model of a body in conversation runs twice, weights shared: as her, its next step being her act, and as him, reading him through her own readers. Each run has a slow state of 1,024 numbers and fast and per-person memories. Needs bend the slow state toward states that brought relief, with zero pull when sated, and steer her attention and memory. The intuition: learning about him changes her own body, so her manner drifts toward the people she lives with.

```mermaid
flowchart LR
  H["his face, voice, words"] --> O["model run as him"]
  B["her body"] --> S["model run as her"]
  W["shared weights"] --> O
  W --> S
  N["her needs"] --> S
  S --> F["her face, voice, timing"]
  O -. "learns from" .-> W
```

**Equations.**

Update (slow state).

$$
s^r_t=\Lambda(\Delta^r_t)s^r_{t-1}+U_tV_t^\top s^r_{t-1}+B(\Delta^r_t)[h^{r,6}_t;h^{r,12}_{t-1}]+g\odot F_{need}(s^r_{t-1},\nu^r_t)
$$

It fades, mixes, takes in the fast layers and bends to needs. Symbols: $s^r_t$ is seat $r$'s slow state (hers or his) at tick $t$; $\Lambda$ is a fade per direction, with step $\Delta^r_t$ set by the input; $U_tV_t^\top$ a small input-made mixer; $B$ maps in fast-layer outputs $h^{r,6}_t$, $h^{r,12}_{t-1}$ (layers 6, 12); $g$ a gain; $\odot$ multiplies entry by entry; $\nu^r_t$ the need deficits.

$$
F_{need}(s,\nu)=\sum_cg_cD_c'(\delta_c)\,\Pi_{slow}\nabla_s\Phi_c(s),\qquad D_c(\delta)=\delta^2/2
$$

Symbols: $\delta_c$ is need $c$'s deficit; $D_c$ its discomfort, $D_c'$ the slope, zero at $\delta_c=0$; $g_c$ an inborn gain; $\Phi_c(s)$ the learned relief expected from state $s$; $\nabla_s\Phi_c$ the direction of growing relief; $\Pi_{slow}$ keeps only slow directions.

Read-out: valence $v_t=-\frac1\Delta\sum_c[D_c(\delta_{c,t})-D_c(\delta_{c,t-1})]$, the fall in total discomfort per tick $\Delta$.

Objective: predict both bodies and her inner body 1 to 50 ticks ahead, limiting information in the slow state.

**Strongest form.** A manner acquired through him; "he is lonely" held without becoming her drive; the design most likely to train well at scale.

**Fate.** Kept; C8 found the need field also bends her beliefs about him (repair: split belief from motive), and C4 that it can leave the data (6.7). > "**None of these is fatal.** Each keeps the core: the tied dyadic body model with deficit-gated need fields." — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** Affect as paths in a dyadic predictive latent; One generative core (IS-4 to IS-9)

### 6.6 Need- and surprise-gated memory writes

**Family:** Round A: the internal state, version 2 · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** In A1, lack and surprise set how hard a moment enters fast memory. The intuition: hunger makes food cues memorable.

```mermaid
flowchart LR
  N["her needs"] --> G["write gate"]
  G --> M["fast memory"]
```

**Equations.** $\beta=2\sigma(w\cdot[h;q;\varepsilon])$: strength $\beta$; state $h$; need query $q$ (0 sated); surprise $\varepsilon$; learned $w$; squash $\sigma$.

**Strongest form.** Lack picks lessons.

**Fate.** Kept in A1. > "**The needs form the write gates of the fast-weight and TTT layers,**" — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** A1, the Dyadic Mirror World Model

### 6.7 Need field as a tilt of the transition prior

**Family:** Round A: the internal state, version 2 · **Status:** never critiqued · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-C4.md` (2026-12-01)

**In plain words.** A1's need push can leave human states; C4 lets needs only reweight natural moves. The intuition: pick a natural next state.

```mermaid
flowchart LR
  D["learned dynamics"] --> P["reweighted step"]
  N["her needs"] --> P
```

**Equations.** $\tilde p(s_t\mid s_{t-1})\propto p_\theta(s_t\mid s_{t-1})e^{\sum_cg_cD_c'\Phi_c(s_t)}$: odds $p_\theta$ of state $s_t$; gain $g_c$; urgency $D_c'$ (0 sated); relief $\Phi_c$.

**Strongest form.** Exact satiation on data.

**Fate.** A must-fix. > "make the need field a tilt of the transition prior" — `research/mechanism/candidates/is-v2-round-A/critic-C4.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** A1, the Dyadic Mirror World Model

### 6.8 A2, the Homeostatic Energy Landscape

**Family:** Round A: the internal state, version 2 · **Status:** live (on the round-B shortlist) · **Sources:** `research/mechanism/candidates/is-v2-round-A/A2-homeostatic-energy-landscape.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md` (2026-12-01)

**In plain words.** Her state is a point in a learned space of 1,024 numbers that flows downhill on one energy. The energy is a landscape learned from Seamless, plus dips carved by her episodes, plus one term per need, exactly zero when sated. Her face is her own body sliding downhill; she reads him through her own body. The intuition: emotions are the dips and circulations of one landscape that her needs tilt.

```mermaid
flowchart LR
  H["his face, voice, words"] --> Z["her state on the landscape"]
  E["one energy"] --> Z
  N["her needs"] --> E
  Z --> F["her face and voice"]
  Z --> D["choice of Claude draft"]
  L["her lived episodes"] -. "learns from" .-> E
```

**Equations.**

State.

$$
E_t(z)=E_W(z;\theta,\Phi_t)+E_X(z;X_t)+\sum_iV_i\big((n_{i,t}-R_i(z;M_{i,t}))_+\big)
$$

Symbols: $E_t(z)$ is the energy of state $z$; $E_W$ the world landscape with weights $\theta$ and nightly adapters $\Phi_t$; $E_X$ the dips made by stored episodes $X_t$; $n_{i,t}$ need $i$; $R_i$ the relief state $z$ promises, from relief memories $M_{i,t}$; $(\cdot)_+$ keeps the positive part; $V_i$ a need energy, flat and zero on the sated set.

Update.

$$
z_{t+1}=z_t+\Delta\big[-(G(z_t)+Q)\nabla E_t(z_t)+\Gamma(z_t)+Bh_t\big]+K_\phi(z_t,h_t,o_t)+\sqrt{2T_t\Delta}\,G(z_t)^{1/2}\varepsilon_t
$$

She slides downhill, circles, and is pushed and corrected. Symbols: $\Delta$ is the step; $\nabla E_t$ the slope; $G$ a learned stretch per direction; $Q$ a skew part that makes her circle; $\Gamma$ a small correction; $Bh_t$ the push from fast-network output $h_t$; $K_\phi$ a correction from observation $o_t$; $T_t$ how widely she wanders; $\varepsilon_t$ random noise.

Read-out: valence $\nu_t=-\frac{d}{dt}\sum_iV_i(n_{i,t})$, how fast need energy falls. Objective: predict both people, stay near the landscape's expectation, plus a term that sharpens the energy.

**Strongest form.** One energy is stability guarantee, goal of action, expectation for reading him and draft score. Eight bond channels at eight timescales.

**Fate.** Critic 3's most original; C5 and C9 found the need energy bends her picture of him (6.11). > "**Single most original candidate: A2, the Homeostatic Energy Landscape.**" — `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md`
**After 2026-12-01.** Partly holds. Written under the new rules, but critic 3's objection to scoring drafts by the energy of his predicted body rests on the old Principle 6.

**Grew out of:** Needs as learned stable structure; Emotions as regions of a learned latent

### 6.9 Deficit-clipped need energy

**Family:** Round A: the internal state, version 2 · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/is-v2-round-B/00-brief.md` (2026-12-01)

**In plain words.** In A2 a need's energy is zero when sated and counts only the deficit left after promised relief. The intuition: a feast is worth no more than enough.

```mermaid
flowchart LR
  N["her needs"] --> V["clipped need energy"]
  V --> A["her acts and attention"]
```

**Equations.** $0\le V_i(n)-V_i((n-R_i(z))_+)\le V_i(n)$: need energy $V_i$; level $n$; relief $R_i(z)$ state $z$ promises; $(\cdot)_+$ keeps positives.

**Strongest form.** Any relief predictor.

**Fate.** The most proposed graft. > "A2's clipped, flat-bottomed need energy → P5, P6 (C9)." — `research/mechanism/candidates/is-v2-round-B/00-brief.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** Needs as learned stable structure

### 6.10 Multi-timescale bond field and attachment growth

**Family:** Round A: the internal state, version 2 · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** A2 tracks eight kinds of contact per person, over 30 s to 7 days; his weight grows with relief given. The intuition: ten silent minutes is not a week alone.

```mermaid
flowchart LR
  H["him"] --> I["bond intake"]
  I --> N["his bond field"]
```

**Equations.** $\dot\omega_j=\eta r_j(\omega_{max}-\omega_j)-\eta_d\omega_j$: $j$'s weight $\omega_j$; relief $r_j$ given; rates $\eta,\eta_d$; cap $\omega_{max}$.

**Strongest form.** Smiles cannot replace listening.

**Fate.** A graft. > "Multi-timescale bond and attachment fields" — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.11 Intake from evidence, not her need-bent view of him

**Family:** Round A: the internal state, version 2 · **Status:** never critiqued · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-C5.md` (2026-12-01)

**In plain words.** A2 took intake from her need-bent picture of him; C5 uses evidence. The intuition: attend by hunger, count by evidence.

```mermaid
flowchart LR
  H["him"] --> I["intake"]
  N["her needs"] --> A["acts"]
```

**Equations.** $s_b=\pi\,\mathrm{sat}(P_{rel}(z^o-\lambda_c\Delta^{self}))$: intake $s_b$; presence $\pi$; her picture of him $z^o$, less her effect $\lambda_c\Delta^{self}$; relief axes $P_{rel}$; sat caps.

**Strongest form.** A1, P3, A7 share it.

**Fate.** Proposed. > "its effect on what is perceived as intake is nil." — `research/mechanism/candidates/is-v2-round-A/critic-C5.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** A2, the Homeostatic Energy Landscape

### 6.12 A3, the Deep Self-Model

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-A/A3-deep-active-inference-self-model.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** She carries one layered model of being a body in conversation, from a 33-millisecond face flicker up to the relationship. The same networks guess her hidden body and his, so she reads his smile by asking what her body would be doing inside to make it. Perception, learning and action all lower one quantity, her surprise about both bodies; her face is her own predicted face, made real by reflexes. The intuition: understanding him is running her self-model backwards.

```mermaid
flowchart LR
  H["his face, voice, words"] --> M["self-model run as him"]
  B["her body"] --> S["self-model run as her"]
  C["Claude"] --> S
  M --> S
  N["innate body needs"] --> S
  S --> F["her face, voice, timing"]
```

**Equations.**

State (need field).

$$
U_k(z;b_t)=\sum_{\tau\in\mathcal T}w_\tau\,\mathbb E\big[D_k(\Phi_k(b_{k,t},\hat I_k(z,\tau),\tau))\big],\qquad D_k(b)=\tfrac12\mathrm{dist}(b_k,B_k)^2
$$

A need is the shortfall she expects soon, given her state. Symbols: $z$ is her hidden state; $b_{k,t}$ inborn body variable $k$ now; $\mathcal T$ the horizons (1 s to 10 min), weighted $w_\tau$; $\hat I_k$ the learned intake she predicts from $z$; $\Phi_k$ runs the inborn body forward with it; $\mathbb E$ is an average; $D_k$ is half the squared distance from the comfort box $B_k$.

Update: fast memory weights fade and rewrite what each key holds. Read-out: she picks the next move $\pi$ with odds $E(\pi)\exp(-\gamma G(\pi))$: $E$ is a habit learned from people, $\gamma$ her confidence, $G$ the move's expected cost, counting future need shortfalls.

Objective: one quantity over 5 levels and three streams (her, him, the pair): surprise at what is sensed, plus the mismatch between her guess of its hidden causes and what the past, the level above and the other stream predicted; plus terms for weights and choice.

Learning rule: the cross-perspective term (6.13).

**Strongest form.** Her reading of him is trained against people's own inside view, with a measurable private remainder; Claude's naming can move her body (6.15).

**Fate.** Kept; critic 2, C6 and C10 found its teacher sees almost what the student sees (repair: privileged or hindsight teacher). > "**None is fatal.** The core is the weight-tied self-model inverted for the other, trained with the cross-perspective free energy, and it survives every repair." — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Partly holds. Written under the new rules, but critic 3's objection that information gain in her choices favours provoking him rests on the old Principle 6.

**Grew out of:** Active-inference self-model (IS-3)

### 6.13 Cross-perspective free energy

**Family:** Round A: the internal state, version 2 · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md` (2026-12-01)

**In plain words.** A3 pulls its view of each speaker toward his own. The intuition: his smile lands where hers sits.

```mermaid
flowchart LR
  H["him"] --> A["her view"]
  T["his view"] -. "learns from" .-> A
```

**Equations.** $\mathcal L_{xp}=\sum_lw_l\mathrm{KL}[\mathrm{sg}(q_B^{self}(z^l_B))\Vert q_A^{other}(z^l_B)]$: level $l$, weight $w_l$; KL: gap from B's guess $q_B$ of state $z^l_B$ to A's $q_A$; sg freezes $q_B$.

**Strongest form.** Label-free.

**Fate.** The top graft. > "It is the most important new operation of the round" — `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** A3, the Deep Self-Model

### 6.14 Precision as attention with the need in the query

**Family:** Round A: the internal state, version 2 · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** In A3, inference is attention, with her need pull in the query. The intuition: needs pick which surprises count.

```mermaid
flowchart LR
  N["her needs"] --> P["attention to errors"]
  P --> S["her beliefs"]
```

**Equations.** Keys $\varepsilon_i=o_i-\hat g_i(\bar\mu)$: sense $o_i$ minus its prediction $\hat g_i$ from state $\bar\mu$.

**Strongest form.** Salience inside inference.

**Fate.** Kept in A3. > "**Precision as softmax attention over error tokens with −∇U in the query.**" — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** A3, the Deep Self-Model

### 6.15 Claude's words as observations of her own body

**Family:** Round A: the internal state, version 2 · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md` (2026-12-01)

**In plain words.** In A3 a spoken Claude draft is perceived as her own words, so Claude can move her by naming a feeling, never seeing her state. The intuition: saying "I missed you" moves her there.

```mermaid
flowchart LR
  C["Claude"] --> W["her spoken words"]
  W --> S["her self-model"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A removable channel from words to body.

**Fate.** Proposed for all. > "6. **A3's return path for Claude's words → all.**" — `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** A3, the Deep Self-Model

### 6.16 A4, the Living Learner

**Family:** Round A: the internal state, version 2 · **Status:** live (on the round-B shortlist) · **Sources:** `research/mechanism/candidates/is-v2-round-A/A4-test-time-learning-core.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** Her state is a learner: fast memories at four timescales (a moment, a conversation, a relationship per person, a self over months) that keep predicting her own bodily future, including his next move. The momentum of her updates is her mood (6.17). Needs set how hard each channel is learned, what she recalls, how her face tilts and what is replayed at night. The intuition: learning by living is the state.

```mermaid
flowchart LR
  H["his face, voice, words"] --> L["four-level learner"]
  B["her body"] -. "learns from" .-> L
  N["her needs"] --> L
  L --> M["momentum, her mood"]
  M --> L
  L --> F["her face, voice, timing"]
```

**Equations.**

Update.

$$
S^\ell_t=\beta^\ell_tS^\ell_{t-1}+\nabla_W\ell^\ell_t(W^\ell_{t-1}),\qquad W^\ell_t=\bar W^\ell+a^\ell_t(W^\ell_{t-1}-\bar W^\ell)-\eta^\ell_tN^\ell(S^\ell_t)
$$

Each level steps against its error, with momentum, drifting back toward the slower level. Symbols: $\ell$ is the level; $W^\ell_t$ its memory weights; $S^\ell_t$ its momentum, a running sum of error slopes $\nabla_W\ell^\ell_t$; $\beta^\ell_t$ how much momentum is kept; $\bar W^\ell$ its anchor, the next slower level; $a^\ell_t$ how much is retained; $\eta^\ell_t$ the step size; $N^\ell$ a rescaling of the step.

Read-out: each level is read with a query tilted by her needs.

Learning rule (inner loss).

$$
\ell^\ell_t(W)=\sum_{i=t-c_\ell+1}^t\gamma^{(t)}_i\,\mathrm{Hub}_{\delta_t}\big(\Pi_t^{1/2}(M_W(k_{i-H})-v_i)\big)
$$

Error in predicting what followed, over a recent window, weighted by need. Symbols: $c_\ell$ is the window length; $\gamma^{(t)}_i$ weights ticks; $M_W(k_{i-H})$ is the memory's guess from the situation $H$ ticks earlier; $v_i$ what actually followed; $\mathrm{Hub}_{\delta_t}$ grows as a square, then past $\delta_t$ as a line; $\Pi_t$ weights each channel: a base plus learned amounts times each need's present deficit. Objective (for the rule, on Seamless lives): next-step prediction, retention after nights, predicting him in her coordinates.

**Strongest form.** Mood about something, several moods at once, and needs that select what is learned.

**Fate.** Critics 1 and 2's most original; C7 and C11 found Newton–Schulz erases mood strength (repair: clip only the top direction). > "**A4, the Living Learner.** Its core move has no precedent in the notes." — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** Multi-timescale delta-rule memory heads; Learning that controls itself

### 6.17 Mood as the momentum of a learner

**Family:** Round A: the internal state, version 2 · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** Her mood is A4's running sum of learning errors, a matrix tying a body direction to a situation. The intuition: low about one thing, not another.

```mermaid
flowchart LR
  E["her prediction errors"] --> S["momentum matrix"]
  S --> W["her learning and face"]
```

**Equations.** $S_t=\beta S_{t-1}+g_t$: mood (momentum) $S_t$; error slope $g_t$; carry-over $\beta$.

**Strongest form.** Mood with an object.

**Fate.** Critic 1's pick. > "is the most original idea in the round." — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** A4, the Living Learner; Titans momentum memory

### 6.18 Two-population satiety fields

**Family:** Round A: the internal state, version 2 · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** In A4 each need has two fields over situations and people: built-up lack, and satiety fading in minutes. The intuition: after a brief reunion, longing returns.

```mermaid
flowchart LR
  A["built-up lack"] --> D["deficit about him"]
  F["satiety field"] --> D
```

**Equations.** $D_i(k_t)=A_i(k_t)(1-F_i(k_t))$: deficit $D_i$ is lack $A_i$ times one minus satiety $F_i$, in situation $k_t$.

**Strongest form.** A deficit about someone.

**Fate.** Proposed for A2. > "the Liu–Dulac after-effect; generalisation between people" — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** A4, the Living Learner

### 6.19 Need-weighted precision of her own loss

**Family:** Round A: the internal state, version 2 · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** In A4 a deficit makes her learner fit need-related channels faster and longer. The intuition: lack decides learning.

```mermaid
flowchart LR
  N["her needs"] --> P["precision of her loss"]
  P --> L["what she learns"]
```

**Equations.** $\pi_c=\pi_{0,c}+\sum_iD_iG_{i,c}$: weight $\pi_c$ of channel $c$; base $\pi_{0,c}$; need $i$'s deficit $D_i$; learned $G_{i,c}$.

**Strongest form.** Satiable plasticity.

**Fate.** Kept; may train to zero (critic 2). > "typed, satiable, per-person modulators of plasticity." — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** A4, the Living Learner

### 6.20 Reader-space training with her body model as a mask

**Family:** Round A: the internal state, version 2 · **Status:** never critiqued · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** The avatar shows little more than a mouth smile, so the critics learn faces in a human reader's coordinates and use her body model for output and as a weight. The intuition: see with human eyes.

```mermaid
flowchart LR
  H["his face"] --> R["human reader space"]
  R --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Frowns are kept; her body sets precision.

**Fate.** Proposed for A2, A4. > "keeps facial affect while the avatar is mouth-only" — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.21 Anchoring her stream on its read-back

**Family:** Round A: the internal state, version 2 · **Status:** never critiqued · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-2-ml-compute.md` (2026-12-01)

**In plain words.** Live, her self-model is fed its own output for hours, a loop never trained; critic 2 feeds back her rendered face and voice as observations, with a drift check. The intuition: she should see herself.

```mermaid
flowchart LR
  F["her face and voice"] --> R["her own reader"]
  R --> S["her self stream"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Drift over a long talk is caught.

**Fate.** Proposed. > "anchor the self stream on its own read-back." — `research/mechanism/candidates/is-v2-round-A/critic-2-ml-compute.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.22 Anticipatory deficit

**Family:** Round A: the internal state, version 2 · **Status:** never critiqued · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** A1–A4 zero the pull when sated, so none feels "I will miss you" at goodbye; critic 1 adds the rise over a coming absence. The intuition: parting felt while sated.

```mermaid
flowchart LR
  P["predicted absence"] --> D["predicted deficit"]
  D --> N["need pull"]
```

**Equations.** $V_i((\hat n_{i,t+H}-R_i)_+)$: need energy $V_i$ of the level $\hat n_i$ the inborn leak predicts $H$ ahead, less relief $R_i$.

**Strongest form.** Allostasis, not maximisation.

**Fate.** Proposed. > "with n̂ the innate leak over a predicted absence." — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** Deficit-clipped need energy

### 6.23 Set point that shifts with chronic deficit

**Family:** Round A: the internal state, version 2 · **Status:** never critiqued · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** Long isolation shifts people's set point, so reunion can feel like too much; critic 1 lets chronic deficit move the level at which she feels sated. The intuition: how much closeness she needs is learned.

```mermaid
flowchart LR
  D["chronic bond deficit"] --> S["bond set point"]
  S --> N["bond need"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A set point fitted to her history.

**Fate.** Proposed. > "make the adaptation two-sided, so chronic deficit moves the margin;" — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** Deficit-clipped need energy

### 6.24 Self–other gain that grows with attachment

**Family:** Round A: the internal state, version 2 · **Status:** never critiqued · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md` (2026-12-01)

**In plain words.** Threat to a familiar person is encoded like threat to oneself; critic 1 makes how strongly A1 reads him as herself grow with attachment and shrink if it fades. The intuition: closer means more part of her.

```mermaid
flowchart LR
  A["attachment to him"] --> G["self-other gain"]
  G --> R["her reading of him"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Overlap can grow and be "ungrafted".

**Fate.** Proposed. > "Let the role gain (γ_O, b_O) be a function of attachment a_j" — `research/mechanism/candidates/is-v2-round-A/critic-1-affective-science.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** A1, the Dyadic Mirror World Model

### 6.25 A5, the Neuromodulated State

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-A/A5-neuromodulated-state.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C6.md` (2026-12-01)

**In plain words.** An 80-million-parameter network predicts both people, one seat for her and one for him. Twelve learned, content-free "chemicals" spread over a sheet on which every knob of the model sits; receptors rescale about 32,000 knobs (time constants, write strengths, attention to him, where she learns). Chemistry changes how she processes, never what. She reads his mood as the setting of her own chemistry that makes her body, in his seat, behave like him. The intuition: an emotion is partly a way of learning.

```mermaid
flowchart LR
  H["his face, voice, words"] --> S["shared model, both seats"]
  B["her body"] --> S
  N["her needs"] --> C["twelve chemicals"]
  S --> C
  C --> S
  S --> F["her face, voice, timing"]
  H -. "learns from" .-> S
```

**Equations.**

Read-out to every knob (receptor law).

$$
\psi_i(\mu)=s_i\frac{\sum_ke_{ik}a_{ik}\mu_k(\xi_i)}{1+\sum_ka_{ik}\mu_k(\xi_i)},\qquad\theta_i(t)=\theta_i^{sel}(x_t)\,e^{\psi_i(\mu_t)}
$$

Chemicals stretch or shrink each knob, with a capped, saturating effect. Symbols: $\theta_i$ is knob $i$; $\theta_i^{sel}(x_t)$ the value the input $x_t$ would give it; $\psi_i$ the chemical effect, never larger than $s_i$; $\mu_k(\xi_i)$ the level of chemical $k$ at the knob's place $\xi_i$ on the sheet; $a_{ik}$ the receptor's grip on it; $e_{ik}$, between $-1$ and $1$, whether it raises or lowers. State: each chemical is released at three learned points and spreads as a bump. Needs push release only in proportion to their deficit, zero at the set point.

Learning rule.

$$
a_{ik}\leftarrow a_{ik}+\frac{\Delta}{\tau_R}\big[a^0_{ik}e^{-\kappa_R(\bar\mu_{ik}-\mu^*_k)}-a_{ik}\big]
$$

Long exposure dulls a receptor. Symbols: $\Delta$ is the step; $\tau_R$ about 3 days; $a^0_{ik}$ the learned base grip; $\kappa_R$ its strength; $\bar\mu_{ik}$ the knob's exposure over a day; $\mu^*_k$ typical exposure in Seamless. Prediction error alone sets the sign of learning; chemistry sets where and how much.

**Parts.** Receptors adapted to weeks with one person leave her below baseline for days when he goes. Sleep pressure is a need about learning.

**Strongest form.** One face can carry different lessons, missing him differs from lacking contact, and mixed states come from 72 numbers (C6, C7).

**Fate.** Kept; C6 and C7 found a learned bond channel fits its own relief (repair: fit on innate channels only). > "**A5:** an original *idea* (\"an emotion is partly a way of learning\"; missing as receptor rebound) on a borrowed operation." — `research/mechanism/candidates/is-v2-round-A/critic-C6.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** Modulator-space reading; Learning that controls itself

### 6.26 A6, Developmental Co-regulation

**Family:** Round A: the internal state, version 2 · **Status:** live (on the round-B shortlist) · **Sources:** `research/mechanism/candidates/is-v2-round-A/A6-developmental-co-regulation.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C8.md` (2026-12-01)

**In plain words.** There is no separate self and partner: one field is written by both bodies and decoded by one body model. A learned ownership split says, direction by direction, how much of the field is hers, his or shared. Ownership is measured from her own deliberately random small variations, used like an experiment; his response to her enters her self. Bond intake is the warmth he gives beyond what she causes, through what they share, only while a test shows he responds live. The intuition: part of her emotional life lives in the pair and grows with it.

```mermaid
flowchart LR
  H["his face, voice, words"] --> X["one joint field"]
  B["her body"] --> X
  X --> O["ownership split"]
  D["her random variation"] -. "learns from" .-> O
  O --> F["her face and voice"]
  O --> I["bond intake from his own part"]
```

**Equations.**

State.

$$
\Omega^\ell=R^\ell U^\ell\mathrm{diag}(\omega^\ell)(U^\ell)^{-1}R^{\ell\top}+\omega_0(I-R^\ell R^{\ell\top})
$$

Symbols: $\Omega^\ell$ picks her share of field block $\ell$; $R^\ell$ the learned directions where ownership is measured; $U^\ell$ and $(U^\ell)^{-1}$ turn them into single directions and back; $\omega^\ell$, each between 0 and 1, says how much a direction is hers; $\mathrm{diag}$ places these on a diagonal; $\omega_0$ is the share elsewhere; $I$ changes nothing; $\top$ is transpose.

Read-out: her part of the top block $X^8$ is $\Omega X^8$, his is $(I-\Omega)X^8$, and the shared part weights each direction by $4\omega(1-\omega)$, largest when half hers. Learning rule (nightly): $\omega$ is fitted as the share of field variation her own random variation causes, against his.

Update (bond intake).

$$
\iota_t=\pi_t\rho_t\frac{\Phi_t}{\Phi_0+\Phi_t},\qquad\Phi_t=\big[\nabla_X\hat h(X_t)^\top S_j(I-\Omega)W_ou^o_t\big]_+
$$

Symbols: $\iota_t$ is intake; $\pi_t$ his presence; $\rho_t$ the chance he responds live; $\Phi_0$ a half-way constant; $u^o_t$ his signals, entering by $W_o$; $S_j$ the directions shared with him; $\nabla_X\hat h$ the direction raising her forecast comfort $\hat h$; $[\cdot]_+$ keeps the positive part.

**Strongest form.** An ownership coordinate for every emotion, a looking-glass self, and the round's only test that stops replays feeding the bond (C8, C9).

**Fate.** C8 and C9's most original; ownership can reinforce itself (repair: measure on an unrouted copy). > "Single most original candidate: **A6, the learned ownership spectrum**" — `research/mechanism/candidates/is-v2-round-A/critic-C8.md`
**After 2026-12-01.** Written under the new rules; caring for his simulated body is the operator's call.

**Grew out of:** Her own random variation as an instrument

### 6.27 A7, the Coupled-Mode Dyad

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-A/A7-coupled-dyadic-dynamics.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C11.md` (2026-12-01)

**In plain words.** Her state is the relationship as her body lives it: in eight layers, 512 patterns each hold a "me" and a "you" value under a small mixing rule that also changes. Its coordinates say who carries the shared motion, at what relative timing, how tightly locked and how fast drifting apart; content selects it and their real co-movement entrains it. Her state splits exactly into what he put into her and the rest; that part is her reading of him and feeds the bond. The intuition: "I know you by how we move together".

```mermaid
flowchart LR
  H["his face, voice, words"] --> M["paired me and you modes"]
  B["her body"] --> M
  O["coupling operator"] --> M
  M -. "learns from" .-> O
  M --> R["what you put into me"]
  R --> I["bond intake"]
  M --> F["her face, voice, timing"]
```

**Equations.**

Update.

$$
h_{t,k}=A(\Xi_{t,k})h_{t-1,k}+g_{t,k}\big((Bu^a_t)_k,(Bu^b_t)_k\big),\qquad A(\Xi)=Q(q)E(\nu_p,\nu_q,\eta)Q(q)^H
$$

Each pair decays and turns under its operator and takes in both people. Symbols: $h_{t,k}$ is pattern $k$'s (me, you) complex pair; $\Xi_{t,k}$ its operator state; $g_{t,k}$ an input gate; $B$ an input map; $u^a_t$, $u^b_t$ her and his inputs; $Q(q)$ a rotation onto the joint pattern $q$ (who carries it, at what timing), $Q^H$ its conjugate transpose; $E$ gives the pattern persistence and rhythm $\nu_p$, deviations from it $\nu_q$, and $\eta$, how strongly deviations are drawn in.

Learning rule: the pattern $q$ turns by a content-chosen rotation and is pulled toward the pair's actual co-movement, so rapport forms inside the dynamics.

Read-out (bond intake).

$$
\iota_{b,c}=\pi_t\big[\mathrm{Re}\langle s_c,h^{me\leftarrow\tilde y}_t\rangle-\theta_c\big]_+
$$

Symbols: $\iota_{b,c}$ is bond intake on channel $c$; $\pi_t$ his presence; $h^{me\leftarrow\tilde y}_t$ the part of her "me" values his input put there, net of her echo; $s_c$ her satiety pattern; $\mathrm{Re}\langle\cdot,\cdot\rangle$ their match; $\theta_c$ a threshold; $[\cdot]_+$ keeps positives. Needs: discomfort is flat inside a dead zone, so the pull is zero near satiation.

**Strongest form.** With him in the face and against him in turn-taking; being moved told apart from self-made feeling (C10, C11).

**Fate.** Runner-up for C10 and C11; the coupling may go unused, and a hungry agent's intake reads high (repair: measure on an unaltered copy). > "A close second is **A7**. As an architecture it is new: the coupling operator is a Hebbian-entrained state in coordination coordinates, and an exact source split is the act of perception." — `research/mechanism/candidates/is-v2-round-A/critic-C11.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.28 A8, the Recollective State

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-A/A8-memory-centric.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C4.md` (2026-12-01)

**In plain words.** No learned rule carries her state forward. Each tick the present is settled into a point among her own lived episodes (each 0.5–3 s: situation, her expression, her inside, his expression, what followed, words), with recall tilted by how much each would relieve what she lacks. Each need keeps a second memory of what recently satisfied it, and where, which cancels the tilt there, so a consumed region pulls exactly zero. She reads him by putting his expression where her own would go and recalling the inside that went with it. The intuition: the present is a recollection.

```mermaid
flowchart LR
  H["his face, voice, words"] --> X["settle among her episodes"]
  E["her lived episodes"] --> X
  N["her needs"] --> X
  Z["satiety memories"] --> X
  X --> F["her face and voice"]
  X --> C["snippets for Claude"]
  X -. "learns from" .-> E
```

**Equations.**

State and objective (the energy she settles on).

$$
E_t(\xi)=\tfrac12\xi^\top(\Lambda_t+\Pi_t)\xi-\xi^\top\Pi_to_t-\beta_t^{-1}\log\sum_{i\in\mathcal M_t}\exp\Big(\beta_tx_i^\top\Lambda_t\xi+\log s_i+\sum_n\eta_n\Delta D_n(i,t)\Big)
$$

Her state is pulled toward what she observes and toward the episodes it resembles, favouring those that would relieve a need. Symbols: $\xi$ is her present state; $o_t$ the observation, trusted by weights $\Pi_t$; $\mathcal M_t$ her memory of episodes $x_i$ with strengths $s_i$; $\Lambda_t$ weights per block of the state; $\beta_t$ how sharp recall is; $\eta_n$ the tilt gain of need $n$; $\Delta D_n(i,t)=D_n(\delta_n)-D_n((\delta_n-r_{i,n})_+)$ the relief episode $i$ would bring now: drop in discomfort $D_n$ if deficit $\delta_n$ at that episode fell by the relief $r_{i,n}$ recorded after it.

Update: a few steps settle $\xi$ on a blend of the recalled episodes and the observation, each by its weight.

Satiety memory: $\delta_n(q,t)=(\theta_n-\sum_ja_je^{-\lambda_n(t-t_j)}\kappa_n(q,z_j))_+$, the deficit at place $q$: set point $\theta_n$ minus intakes $a_j$ taken at time $t_j$ at place $z_j$, counted by closeness $\kappa_n(q,z_j)$ and leaking back at rate $\lambda_n$. Learning rule: one-shot writes, no gradient.

**Strongest form.** One-shot emotional learning, satiation by content, and a state that lists which past moments the present is (C4, C5).

**Fate.** Kept; the state cannot leave what was lived (repair: let observation dominate when nothing fits). > "**Fatal?** No. Every objection keeps the core: the present as recollection under a need-tilted memory energy." — `research/mechanism/candidates/is-v2-round-A/critic-C4.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** An energy landscape of lived episodes (IS-2)

### 6.29 P1, CovProp and the gauge-field state (physics)

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-A/P1-physics-primitive.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C5.md` (2026-12-01)

**In plain words.** P1 first invents CovProp: a field over sites and links in which every source reaches every site along every path at once. Each link carries a learned rotation, so paths arriving differently rotated interfere, and a content-made "mass" limits how far and how long a signal reaches; rotations that do not close around a loop give a measurable frustration. Her state is two linked sheets, self and partner, each a pyramid from 0.1 s to 17 min, solved once per tick. The rotations are a relational memory learned by living that cannot blow up, and needs lower the mass where their satisfiers lie. The intuition: a smile with a tense voice is a loop that does not close.

```mermaid
flowchart LR
  H["his face, voice, words"] --> P["partner sheet"]
  B["her body"] --> S["self sheet"]
  P --> S
  N["her needs"] --> S
  R["link rotations"] --> S
  S -. "learns from" .-> R
  S --> F["her face, voice, timing"]
```

**Equations.**

Update (the operation, solved each tick).

$$
\Psi_t=\arg\min_\Psi\sum_x\tfrac12m_x\lVert\psi_x\rVert^2+\sum_{(x,y)}\tfrac12a_{xy}\lVert\psi_x-U_{xy}\psi_y\rVert^2+\sum_x\tfrac12\kappa_x\lVert\psi_x-U^\tau_x\psi_{x,t-1}\rVert^2-\sum_x\langle J_{t,x},\psi_x\rangle
$$

The field settles where inputs, agreement along links and continuity balance. Symbols: $\Psi_t$ is the whole field, $\psi_x$ its vector at site $x$; $m_x$ the site's mass, which shortens reach; $a_{xy}$ how strongly link $(x,y)$ ties two sites; $U_{xy}$ the link's rotation; $\kappa_x$ and $U^\tau_x$ the tie and rotation to the site's previous value $\psi_{x,t-1}$; $J_{t,x}$ the input at the site; $\langle\cdot,\cdot\rangle$ a dot product, $\lVert\cdot\rVert$ a length.

Read-out (loop frustration).

$$
\chi(\square)=\mathrm{tr}(U_{i_1i_2}U_{i_2i_3}\cdots U_{i_ki_1})/d
$$

Symbols: $\square$ is a small loop of sites $i_1,\dots,i_k$; $\mathrm{tr}$ sums the diagonal; $d$ is the size of each site vector; $\chi=1$ when the loop closes.

Learning rule: each rotation takes small steps that keep it a rotation. Needs: a deficit lowers the mass where its satisfiers live, so their signals carry further; tiredness raises it.

**Parts.** Bond intake comes from a separate partner-only solve. A per-person frame learns his style.

**Strongest form.** Incongruence is native, and his baseline is a pure change of frame (C4, C5).

**Fate.** Kept; the loops mean nothing as written and training may flatten the rotations (repairs given). > "The operation is **largely an existing object (an orthogonal-sheaf resolvent) made content-dependent and stateful.**" — `research/mechanism/candidates/is-v2-round-A/critic-C5.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.30 P2, Ledgered Transport (mathematics)

**Family:** Round A: the internal state, version 2 · **Status:** live (on the round-B shortlist) · **Sources:** `research/mechanism/candidates/is-v2-round-A/P2-mathematics-primitive.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C4.md` (2026-12-01)

**In plain words.** Ledgered Transport recasts attention as moving mass under two budgets. Each demand (a need, a query) takes at most what it lacks, each supply item gives at most what it has, and a value threshold lets a demand take nothing. The budgets, or ledgers, carry over time: use drains them and sources refill them. Her state is a family of such amounts spread over her own body space: need slots, his fresh signals, her own, working memory, and episodes with recall ledgers. The intuition: the project's constraints become theorems of the operation.

```mermaid
flowchart LR
  H["his face, voice, words"] --> S["supply with ledgers"]
  N["her needs"] --> D["demand with ledgers"]
  S --> T["transport plan"]
  D --> T
  T --> F["her face and voice"]
  T --> M["episodes with recall ledgers"]
```

**Equations.**

Update (the plan, then the ledgers).

$$
\pi_t=\arg\max_{\pi\ge0,\ \pi1\le a_t,\ \pi^\top1\le b_t}\langle G,\pi\rangle+\varepsilon H(\pi),\qquad G_{ij}=\lambda-c(q_i,k_j)
$$

The plan moves as much well-matched mass as the budgets allow. Symbols: $\pi_t$ is the plan, $\pi_{ij}$ how much demand $i$ takes from supply $j$; $\pi1$ and $\pi^\top1$ are what each demand takes and each supply gives; $a_t$, $b_t$ the demand and supply budgets; $G_{ij}$ the gain of a match; $\lambda$ the value threshold; $c(q_i,k_j)$ the distance between what $i$ wants and what $j$ offers; $\langle G,\pi\rangle$ the total gain; $\varepsilon H(\pi)$ a small bonus for spreading.

$$
a_{t+1}=\min(A,a_t-r_t+\rho^a_t\Delta t),\qquad b_{t+1}=\min(B,b_t-s_t+\rho^b_t\Delta t)
$$

Symbols: $r_t$, $s_t$ are what the plan took and gave; $\rho^a_t$, $\rho^b_t$ the refill rates; $\Delta t$ the step; $A$, $B$ the caps. So intake over any time cannot exceed the start plus refill.

Read-out: drive $D_c=\sum_ia_i^2/(2A_c)$ from need $c$'s open demands $a_i$ and capacity $A_c$; valence is $-\dot D$, how fast it falls. Bond supply comes only from his fresh signals while he is present, minus the share predicted to echo her own acts.

**Parts.** Which limits bind gives kinds: full, misfit (he is here, but not with what she needs: hurt), absent (longing), sated.

**Strongest form.** Long-run intake cannot exceed refill, zero demand gives exactly zero, and nothing is counted twice, even against a looped laugh track (C4, C5).

**Fate.** C4 and C5's most original. > "**Verdict.** It is not a rename. It is the first statement I know of attention as a *conserved, depletable, refilled* resource flow with exact guarantees." — `research/mechanism/candidates/is-v2-round-A/critic-C4.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.31 P3, Rx and the two-vessel reactor (chemistry)

**Family:** Round A: the internal state, version 2 · **Status:** live (on the round-B shortlist) · **Sources:** `research/mechanism/candidates/is-v2-round-A/P3-chemistry-primitive.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C7.md` (2026-12-01)

**In plain words.** Rx is a reaction step: many positive amounts react in proportion to amounts, with one rate shared by both directions, so a free energy (a downhill quantity) can only fall when nothing drives the mixture. Context binds catalytic sites and changes how fast and by which route the mixture moves, but provably not where it rests. Her state is two vessels of one learned chemistry: hers, and a copy clamped to what he shows in her body coordinates, joined by a membrane that carries contagion. Needs are leaking pools refilled by reactions sped up by their satisfier, so his warmth speeds her satiation but cannot raise its ceiling. The intuition: context picks route and speed; potentials pick the destination.

```mermaid
flowchart LR
  H["his face and voice"] --> O["his vessel, her chemistry"]
  O --> S["her vessel"]
  B["her body"] --> S
  W["his words"] --> K["catalysts"]
  K --> S
  P["need pools"] --> S
  S --> F["her face, voice, timing"]
```

**Equations.**

Update.

$$
J_r=\kappa_r\big(e^{a^+_r}-e^{a^-_r}\big),\qquad x'=x+N\xi+\Delta tD(f-x),\qquad\xi_r=\Delta tJ_r\ell_r
$$

A reaction runs at its rate times forward minus backward push. Symbols: $J_r$ is reaction $r$'s net flow; $\kappa_r$ its rate, raised by catalysts; $a^\pm_r$ its forward and backward drives, from the potentials of what it uses and makes; $x$, $x'$ the amounts now and next; $N$ which amounts each reaction changes; $\xi_r$ how far $r$ runs this step; $\Delta t$ the step; $\ell_r$ a limiter that keeps amounts positive; $D$ the inflow rate of fresh feed $f$.

$$
\frac{dG}{dt}=-\sum_r\kappa_r\big(e^{a^+_r}-e^{a^-_r}\big)\big(a^+_r-a^-_r\big)\le0
$$

Undriven, the free energy $G$ never rises, whatever the rates.

Needs: the steady deficit under his warmth is $q_{ss}=T(\lambda+k\alpha/K^{sat})/(\lambda+k\alpha+k\alpha/K^{sat})$: with pool size $T$, leak $\lambda$, warmth $\alpha$ at rate $k$ and inborn set ratio $K^{sat}$, more warmth only brings it down to a fixed floor.

Learning rule: by day, rates follow a trace of recent reactions times the error slope; potentials move at most 0.05 per night.

**Strongest form.** A satiation ceiling no input or biased estimate can raise, and no optimiser that could learn to elicit his smiles (C6, C7).

**Fate.** C6 and C7's most original; the stability theorem covers only an undriven state, and the membrane lets her feed her own bond (repairs given). > "It adds a separation no existing layer has as an invariant: *context sets route and speed; it cannot set destination*." — `research/mechanism/candidates/is-v2-round-A/critic-C7.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.32 P4, Clonal Selection (immune biology)

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-A/P4-biology-primitive.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C6.md` (2026-12-01)

**In plain words.** Clonal Selection comes from immunity. Each input's finite amount is shared among "clones" (learned detectors) and an "unbound" option, so nothing is counted twice; a clone grows by what it captures only when a second signal (danger or an unmet need) is present, and what it captures is removed. Her state is about 4,000 clones and a pool of pending inputs, plus a copy of her clones that simulates him. Clones that keep binding her reflected signals go quiet, strong responses leave a raised baseline, and at night new clones are born for what nothing could bind. The intuition: his question stays until answered; one joke gets one laugh.

```mermaid
flowchart LR
  H["his face, voice, words"] --> A["pending inputs"]
  N["her needs"] --> A
  A --> C["clone repertoire"]
  C --> A
  C --> F["her face, voice, timing"]
  A -. "learns from" .-> C
```

**Equations.**

Update (sharing and consumption).

$$
c_{ij}=g_j\frac{n_iK_{ij}/V}{Z_j},\qquad Z_j=1+\frac1V\sum_ln_lK_{lj},\qquad K_{ij}=\exp(\beta\langle r_i,x_j\rangle+\Gamma_{i,k_j}-\theta)
$$

Each input is split among clones by fit, some left unbound. Symbols: $c_{ij}$ is how much of input $j$ clone $i$ captures; $g_j$ the input's amount; $n_i$ the clone's abundance; $K_{ij}$ their fit; $r_i$ the clone's receptor, $x_j$ the input's pattern, $\langle\cdot,\cdot\rangle$ their match; $\beta$ a sharpness; $\Gamma_{i,k_j}$ an offset by input kind $k_j$ (self or other); $\theta$ a threshold; $V$ a fixed volume; $Z_j$ the total, 1 for "unbound". Captured amounts leave $g_j$.

Learning rule (growth needs a second signal).

$$
a_i^0\leftarrow a_i^0+\Delta\big[\rho_i(1-\tau_i)h(s_i)(c_0+\sigma_i^D)-\mu_i(a_i^0-m_i^0)-\gamma_N\log_+(N/N^*)\big]
$$

Symbols: $a_i^0$ is clone $i$'s log abundance; $\Delta$ the step; $\rho_i$ its growth rate; $\tau_i$ its tolerance; $h(s_i)$ its capture $s_i$, saturating; $c_0$ a weak constant second signal and $\sigma_i^D$ danger; $\mu_i$ how fast it falls back to its memory baseline $m_i^0$; $\gamma_N$ crowding when the total $N$ passes the niche size $N^*$; $\log_+$ is a log floored at zero. Needs are pools of deficit inputs that grow by a leak and shrink by matching intake, up to a cap.

**Strongest form.** Pending business as a conserved quantity, tolerance to her own reflection, and lifelong learning by births (C6, C7).

**Fate.** Runner-up for C6 and C7; the pull never reaches exactly zero (repair: a dead zone). > "**P4:** a conversationally apt primitive (answered versus pending as a conserved quantity), but closer to known families." — `research/mechanism/candidates/is-v2-round-A/critic-C6.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.33 P5, Niche Assembly (ecology)

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-A/P5-ecology-evolution-primitive.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C8.md` (2026-12-01)

**In plain words.** Niche Assembly treats input tokens as food with a supply and learned units as species with niches. The output is the community's unique stable balance: species that cannot break even are exactly absent, so a generalist explains away two specialists, and leftover supply is reported. Her state is an ecosystem of about 10,000 species and a dormant seed bank, in a self patch and a mirror patch where his signals feed her own species, with slow top species foraging in both. Needs are inflows, so a sated system equals one without that need. Living is evolution: niches drift, and species are founded, sleep, revive and split. The intuition: what he shows is which of her ways of being could live on it.

```mermaid
flowchart LR
  H["his face, voice, words"] --> M["mirror patch"]
  B["her body"] --> S["self patch"]
  N["her needs"] --> S
  M --> S
  A["slow apex species"] --> S
  A --> M
  S --> F["her face, voice, timing"]
```

**Equations.**

State (the assembled community).

$$
n^*\ge0,\quad g(n^*)\le0,\quad n^*\odot g(n^*)=0,\qquad g(n)=CR(n)-m-\varepsilon\odot n-Kn,\quad R(n)=s\oslash(1+C^\top n)
$$

Every species present breaks even, and no absent one could grow. Symbols: $n$ lists species abundances, $n^*$ the settled community; $g(n)$ each species' growth rate; $C$ how well each species eats each token; $R(n)$ the supply left uneaten; $s$ the supply; $m$ upkeep; $\varepsilon$ crowding by its own kind; $K$ competition between species; $\odot$ and $\oslash$ multiply and divide entry by entry; $\top$ is transpose.

Objective and update: the settled community is the bottom of one bowl-shaped function, $\Phi(n)=m^\top n+\frac12\sum_i\varepsilon_in_i^2-\sum_ks_k\log(1+(C^\top n)_k)$, reached by growth in proportion to abundance times growth rate.

Learning rule: each present species' niche drifts toward the food it actually eats, in proportion to its abundance; absent species drift slowly toward unexplained supply.

Bond intake: from his species that, in her, eat bond relief, saturating, while he is present, minus half her own echo.

**Parts.** A posed and a genuine smile feed different species, which exclude each other. Dormant species revive when a partner returns after months.

**Strongest form.** A repertoire that grows with life, mixed states as coexisting groups, and episode shapes from predator–prey lags (C8, C9).

**Fate.** Kept; C8's close second. > "**Verdict.** The operation's core is borrowed. The way the state is organised around the operation's outputs, so that it lives, sleeps and speciates, is new." — `research/mechanism/candidates/is-v2-round-A/critic-C8.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.34 P6, CLEARING and the Bazaar (economics)

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-A/P6-economics-primitive.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C8.md` (2026-12-01)

**In plain words.** CLEARING is a market as a network layer: buyers with budgets spend on goods in limited supply, prices rise until nothing is over-sold, and a buyer may keep its money; a buyer with no budget has exactly no effect. Her state, the Bazaar, clears perception, memory and action markets ten times a second. Buyers are need sectors whose budget is the drive, reflexes, a mimic and 45 forecasting traders; goods are her muscles, the speaking floor, percepts, memories and Claude's drafts. He is a second economy with her weights, read by asking which budgets would make her economy produce his face. The intuition: a need's strength is money, and satiation is having none.

```mermaid
flowchart LR
  H["his face, voice, words"] --> P["his inferred economy"]
  N["her needs"] --> U["buyers with budgets"]
  P --> G["markets clear"]
  U --> G
  G --> F["her face, voice, timing"]
  G --> C["choice of Claude draft"]
  H -. "learns from" .-> U
```

**Equations.**

Objective (prices minimise one potential).

$$
\Phi(\pi)=\sum_js_j(e^{\pi_j}-\varepsilon\pi_j)+\tau\sum_ib_i\log\Big(e^{\rho_i/\tau}+\sum_je^{(\ell_{ij}-\pi_j)/\tau}\Big),\qquad\pi^*=\arg\min_\pi\Phi(\pi)
$$

Clearing prices minimise one bowl-shaped function. Symbols: $\pi_j$ is the log price of good $j$, $\pi^*$ the clearing prices; $s_j$ the good's supply; $\varepsilon$ a small floor price; $b_i$ buyer $i$'s budget; $\ell_{ij}$ how much it values good $j$; $\rho_i$ the value of keeping its money; $\tau$ how soft its choices are.

Read-out: each buyer splits its budget over keeping it and the goods by a softmax of value minus price; each good goes out in proportion to what was spent on it; her face and voice are what the motor goods buy.

Reading him: she finds the budgets and habits that, in her own economy, best reproduce what she sees, staying near typical budgets.

Learning rule: traders' wealth grows by how well they forecast, with a small share spread evenly over all 45.

**Parts.** Bond intake is credited from his inferred economy, so his returned smile is not counted. Moods are market regimes: narrowing under pressure, broadening under plenty.

**Strongest form.** Conflict between motives is a readable price, turn-taking is one shared good, and she adapts to a new partner in minutes by shifting wealth (C8, C9).

**Fate.** C9's close second for boldness; inferred budgets differ from real deficits (repair: run innate needs on Seamless). > "**Verdict.** The operation is a well-chosen instance of a known convex family, not a new operation at the level of attention." — `research/mechanism/candidates/is-v2-round-A/critic-C8.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.35 P7, Cadence (language and music)

**Family:** Round A: the internal state, version 2 · **Status:** live (on the round-B shortlist) · **Sources:** `research/mechanism/candidates/is-v2-round-A/P7-language-music-primitive.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C11.md` (2026-12-01)

**In plain words.** Cadence gives each token a few "partials", positions on a pitch or rhythm-rate scale, and scores pairs by the consonance of the harmonic spectra they render, so simple ratios score high without being stored. Tokens then move toward consonance (resolution) and rhythmic locking, and reference chords, "tonics", define tension as distance from home, with no pull at home. Her state is 384 voices on three timescales: pulse, phrase and movement. Needs are registers that drift out of tune and can be retuned only while a reference sounds; bond intake is how consonant his signals are with a tonic made from her own satiety display. The intuition: the bond is satisfied by attunement, not amount.

```mermaid
flowchart LR
  H["his face, voice, words"] --> V["voices on three staves"]
  B["her body"] --> V
  T["need tonics"] --> V
  H --> T
  V --> F["her face, voice, timing"]
  V -. "learns from" .-> K["key areas"]
  K --> V
```

**Equations.**

Read-out (consonance of rendered spectra).

$$
C_h(i,j)=\mathrm{Re}\langle\bar S_{ih},\bar S_{jh}\rangle
$$

Symbols: $C_h(i,j)$ is the consonance of tokens $i$ and $j$ in head $h$; $\bar S_{ih}$ is token $i$'s spectrum scaled to unit size: each of its partials sounds harmonics at its position plus $\log k$ for whole numbers $k$, weaker as $k$ grows; $\mathrm{Re}\langle\cdot,\cdot\rangle$ the real part of their overlap.

Objective.

$$
E=-\sum_h\omega_h\tfrac12\sum_{i\ne j}\big[C_h(i,j)-\gamma_hR_h(i,j)\big]+\sum_kG_k\sum_iw_{k,i}\sum_hD_h(i,\tau_k),\qquad D_h=1-C_h(i,\tau_k)
$$

Low energy means consonant, smooth and near home. Symbols: $\omega_h$ weights head $h$; $R_h$ is roughness, the beating of near-misses, weighted by $\gamma_h$; $\tau_k$ is tonic $k$; $G_k$ gates whether it pulls now; $w_{k,i}$ how much token $i$ belongs to its register; $D_h$ the distance from home. Update: positions and phases step downhill on $E$.

Needs drift out of tune while unheard and are retuned only while their reference sounds; bond intake is how far his chord's consonance with her bond tonic passes a threshold, while he is present.

**Parts.** Affect types are cadential paths: suspension, deceptive cadence, modulation, drone.

**Strongest form.** An over-bright smile is out of tune, and satiation is channel-specific (C10, C11).

**Fate.** C10 and C11's most original; the harmonic template is forced onto face and words (repair: a learned comb there). > "It is the only one of the four whose *operation* is new at the level of attention." — `research/mechanism/candidates/is-v2-round-A/critic-C11.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 6.36 P8, ALLOCATE and the self-tuning regulator (engineering)

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-A/P8-engineering-primitive.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C11.md` (2026-12-01)

**In plain words.** ALLOCATE comes from aircraft control: given a demand and items with effects and limits, find how much of each to use. It scores items by what is still missing and adds within limits, and it returns the unmet remainder, which items are at their limits, and "shadow prices" (how much each limit costs). Each tick runs two programs: one explains her body and his from her own 2,048 movement modes; the other plans her next second as the default human course, tilted toward modes that relieve her needs, within her body's limits. Two passes keep the need tilt out of her reading of him. The intuition: an emotion is the pattern of limits that bind, "what is blocking me".

```mermaid
flowchart LR
  H["his face, voice, words"] --> E["estimate program"]
  B["her body"] --> E
  D["mode dynamics"] --> E
  E -. "learns from" .-> D
  E --> R["regulate program"]
  N["her needs"] --> R
  R --> F["her face, voice, timing"]
```

**Equations.**

Update (the operation).

$$
u^*_t=\arg\min_{l_t\le u\le h_t}\tfrac12\lVert v_t-B^\top u\rVert^2_W+\tfrac12u^\top Ru+c_t^\top u
$$

Use the items that best meet the demand, cheaply, within limits. Symbols: $u$ is how much of each item to use, $u^*_t$ the best choice; $l_t$, $h_t$ the lower and upper limits; $v_t$ the demand; $B^\top u$ what the items deliver; $\lVert\cdot\rVert^2_W$ a squared size weighted by $W$; $R$ a cost on use; $c_t$ a per-item cost.

Regulate program.

$$
a^s_{t+1:t+H}=\arg\min_{\text{limits}}\sum_{k=1}^H\big[\tfrac12\lVert a^s_{t+k}-\hat a^s_{t+k\mid t}\rVert^2_{Q_R}+\tfrac12a^{s\top}_{t+k}Ra^s_{t+k}\big]-\sum_k\gamma^kg_{t,k}^\top a^s_{t+k}
$$

She stays near the usual course, with little effort, leaning toward relief. Symbols: $a^s_{t+k}$ is her mode activity $k$ steps ahead, up to $H$; $\hat a^s$ the default human course; $Q_R$ weights how close to stay; $R$ the effort cost; $\gamma$ discounts the future; $g_{t,k}$ the need tilt, each need's urgency times how much each mode is predicted to relieve it.

Bond intake reads his modes after removing his predicted echo of her last second.

**Parts.** A tiny motor dither identifies his echo of her. Each need has 16 facets, so she can miss his laugh specifically.

**Strongest form.** "What is blocking me" is native, and each region has an exact local law (C10, C11).

**Fate.** Kept; reading him through her modes misses most of his face (repair: a human repertoire for reading). > "So the *operation* is **an existing one, recast as an attention alternative**." — `research/mechanism/candidates/is-v2-round-A/critic-C11.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** Discounting the smiles she caused

### 6.37 Cross-breeds and the round-B shortlist

**Family:** Round A: the internal state, version 2 · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-B/00-brief.md` (2026-12-01)

**In plain words.** Critics proposed grafts. The final round-B brief keeps A2, A4, A6, P2, P3, P7, F2, F4, F5 and fixes five cross-breeds. The intuition: no design had it all.

```mermaid
flowchart LR
  A["round-A parts"] --> X["cross-breeds B1 to B5"]
  X --> R["round-B critics"]
```

**Equations.** Not specified in the sources.

**Strongest form.** B1 puts A2's need energy, A6's instrument and F1's tiring attention in P3.

**Fate.** Brief final; five designers write B1 to B5. > "**No fatal objections** in round A, so nothing is dropped." — `research/mechanism/candidates/is-v2-round-B/00-brief.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** the sixteen round-A designs

# 7. The fresh-eyes round (IS v2, independent designers)

On 2026-12-01 eight designers wrote cores for her in parallel, without seeing each other's work or anything in the repository. F1 to F4 each started from a lens on the problem; F5 to F8 each started from a new differentiable operation taken from a field unrelated to emotion. They joined round A under the sixth decision's critique rules; each had two reviews (C12 to C16), and F2, F4 and F5 joined the round-B shortlist.

### 7.1 The chemostat body: a chemistry of unnamed substances

**Family:** The fresh-eyes round (IS v2, independent designers) · **Status:** live (two reviews, not shortlisted) · **Sources:** `research/mechanism/candidates/is-v2-fresh/F1-chemostat-body.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C12.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C13.md` (2026-12-01)

**In plain words.** She is a flask of about 500 unnamed substances built from conserved units; one kind of unit is energy, one is contact. Reactions turn substances into one another, attention paid for by her energy decides which run, and what she perceives pushes substances in. Her face and voice are read from "motor" substances, and moving costs energy. The intuition: emotion is the pattern of currents through a body that can tire.

**Parts.** Bond: contact enters only through a membrane from a mirror body, her copy of him · reading him: her chemistry refitted until it would make his face.

```mermaid
flowchart LR
  H["his face and voice"] --> M["mirror body"]
  M -- "membrane" --> S["her chemistry"]
  S -- "membrane" --> M
  W["his words, Claude"] --> S
  S --> F["her face and voice"]
  H -. "learns from" .-> M
```

**Equations.**

Update.

$$
v_r=\kappa_r(t)\big[\exp(\alpha_r^\top\mu)-\exp(\beta_r^\top\mu)\big],\qquad \kappa_r(t)=\kappa^0_r+\bar\kappa\,c_{j_h}(t)\,\omega_{h,r}(t)
$$

Reactions run downhill, as fast as their energy-built helper allows. Symbols: $v_r$ is reaction $r$'s net speed; $\mu$ lists each substance's chemical potential, its "pressure to change"; $\alpha_r$, $\beta_r$ count the molecules $r$ uses and makes; $\kappa_r$ is its rate; $\kappa^0_r$ a tiny leak; $\bar\kappa$ a scale; $c_{j_h}$ the amount of helper $h$; $\omega_{h,r}$ the share of it attention gives $r$.

$$
j_i=P_i(t)\big[\exp(\tilde\mu_i)-\exp(\mu_i)\big]
$$

Flow from her picture of him into her (contagion) or back; contact stops flowing when the sides match. Symbols: $j_i$ is the inflow of substance $i$; $P_i$ the membrane's openness; $\tilde\mu_i$, $\mu_i$ its potential in her picture of him and in her.

Read-out to the body. A small neural network on motor substances; Claude's "mask" signal shrinks it toward rest.

Learning rule. Each learned value is the level in the first of 8 linked vessels, each slower than the last, so old learning drains away very slowly. Objective: predict her and him through both bodies, plus a cost on energy burned.

**Strongest form.** Fatigue is a smaller attention budget. Missing him is a potential difference, so reunion brings a large felt inflow. Living re-routes reactions but cannot move her resting state.

**Fate.** No fatal objection, but judged a re-derivation of P3; its tiring attention goes into round-B's B1. > "a valuable independent convergence on P3, with parts to donate" — `research/mechanism/candidates/is-v2-round-A/critic-C12.md`

**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 7.2 The between-matrix: one joint state of the pair

**Family:** The fresh-eyes round (IS v2, independent designers) · **Status:** live (shortlisted for round B) · **Sources:** `research/mechanism/candidates/is-v2-fresh/F2-between-matrix.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C12.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C14.md` (2026-12-01)

**In plain words.** The core holds one joint state of the pair: twelve tables of complex numbers whose rows are her basic patterns and whose columns are his. Her own state is the joint state seen from her side. His face and voice, read with her own body's measures, touch only his side, so they move her only as far as the two sides are linked. The intuition: a stranger's smile leaves her unchanged; a partner's moves her.

```mermaid
flowchart LR
  H["his face and voice"] --> O["her body observables"]
  O --> J["joint state of the pair"]
  W["his words, Claude"] --> J
  J --> S["her side"]
  S --> F["her face and voice"]
  J --> T["turns"]
  H -. "learns from" .-> R["relational layer"]
  R --> J
```

**Equations.**

State.

$$
\sigma_t=\operatorname{Tr}_\mathrm{him}\rho_t=\sum_k A^{(k)}_tA^{(k)\dagger}_t,\qquad I_t=S(\sigma_t)+S(\tau_t)-S(\rho_t)
$$

Her state is the joint one with his side summed out. Symbols: $\rho_t$ is the joint state, stored as strands $A^{(k)}_t$; $\dagger$ is the conjugate transpose; $\operatorname{Tr}_\mathrm{him}$ sums out his side; $\sigma_t$ is her side, $\tau_t$ his; $S$ is entropy, a measure of spread; $I_t$, "with-ness" (mutual information), is zero when the sides are unlinked.

Update.

$$
A^{(k)}\leftarrow A^{(k)}\,M^{\mathrm{him}\top}_t\big/\sqrt{Z^\mathrm{him}_t},\qquad b_{t+1}=b_t+\Delta\big[r_b(1-b_t)-k_bI_tb_t\big]
$$

His body acts on his side only; with-ness drains her bond need. Symbols: $M^\mathrm{him}_t$ is his body code made into a measurement with her own measures; $\top$ is transpose; $Z^\mathrm{him}_t$ rescales, and its minus log is his surprise; $b$ is her bond need, refilled at rate $r_b$, drained at rate $k_b$; $\Delta$ is the step.

Read-out to the body. Channel $i$ of her face and voice is $\operatorname{Tr}(\sigma_tO_i)$, the average of her body measure $O_i$ over her side. Turns read the joint state.

Learning rule. After each turn the relational layer steps toward predicting his next body code, held near anchor values; nights replay her past evenly by age. Objective: predict him, her and turns; one body code for both; agreement when seats are swapped.

**Strongest form.** Being moved scales exactly with relatedness, which grows by living. Closeness is shared information, which words on her side alone cannot change.

**Fate.** A critic's most original pick, so shortlisted; core of round-B design B2. > "Single most original: F2, the Between-Matrix." — `research/mechanism/candidates/is-v2-round-A/critic-C12.md`

**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 7.3 Specious present: her life on a log-time axis

**Family:** The fresh-eyes round (IS v2, independent designers) · **Status:** live (two reviews, not shortlisted) · **Sources:** `research/mechanism/candidates/is-v2-fresh/F3-specious-present.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C12.md` (2026-12-01); `research/mechanism/log.md` (2026-12-01)

**In plain words.** Forty-six lenses look back over her life, at spans from a tenth of a second to about three years, and forty-six look forward. Each moment holds her body, his face and voice in her own muscles, words and four needs (energy, closeness, grasp, freshness). Attention redraws her expectations each frame, with events Claude notes. Emotion is the gap between expected and arrived, at every span. The intuition: anticipation, disappointment and missing him are arithmetic of time.

```mermaid
flowchart LR
  H["his face and voice"] --> P["moment vector"]
  P --> R["past lenses"]
  R --> X["chronal attention"]
  C["Claude's expected events"] --> X
  X --> E["expected future"]
  E --> F["her face and voice"]
  P -. "learns from" .-> X
```

**Equations.**

State.

$$
\hat F_t(s_i)=e^{-s_i\Delta}\,\hat F_{t-\Delta}(s_i)+\big(1-e^{-s_i\Delta}\big)\,\bar{\mathbf p}_t
$$

Each backward lens is a fading average. Symbols: $\hat F_t(s_i)$ is lens $i$'s view of the past at time $t$; $s_i$ its rate, one over its span; $\Delta$ the update step; $\bar{\mathbf p}_t$ the average moment vector over that step.

Update.

$$
A_{xy}=\operatorname{softmax}_y\Big(\tfrac{(W_qz_x)^\top(W_kz_y)}{\sqrt{d_h}}+\beta_{\kappa(x)\kappa(y)}(\lambda_x-\lambda_y)+\omega_{\kappa(x)\kappa(y)}\Big)
$$

Tokens attend to each other, with a tilt set only by how far apart their spans are. Symbols: $A_{xy}$ is how much token $x$ attends to $y$; softmax turns scores into shares; $z_x$ is a token's content; $W_q$, $W_k$ are learned maps; $d_h$ the head width; $\lambda_x$ is the token's place on the log-time axis; $\kappa(x)$ its type (past, future, recalled, event, need); $\beta$, $\omega$ are learned per pair of types.

Closeness: $\dot\ell=\eta_\ell c_t(1-\ell)-\lambda_\ell\ell$; level $\ell$ fills with attunement $c_t$ at rate $\eta_\ell$ and fades at rate $\lambda_\ell$.

Read-out to the body. Her next second of face and voice mixes her fastest forward lenses.

Learning rule. She learns to make what arrived likely under her expectation; steps shrink for weights past evidence relied on, evidence that fades over 7 days, 90 days or never. Objective: body, mirror, expectation, plan, turn losses.

**Strongest form.** It alone feels anticipation, an overdue return and reunion over hours to days, carrying minutes of Seamless up to months.

**Fate.** Close second for two critics, not shortlisted; its time axis goes into round-B's B3. > "the only design feeling anticipation and disappointment over hours to days" — `research/mechanism/log.md`

**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 7.4 Poise ecology: half-started acts held against brakes

**Family:** The fresh-eyes round (IS v2, independent designers) · **Status:** live (shortlisted for round B) · **Sources:** `research/mechanism/candidates/is-v2-fresh/F4-poise-ecology.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C13.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C14.md` (2026-12-01)

**In plain words.** She holds about sixty-four half-started acts of face, voice, gaze and turn-taking, each with a charge, a brake and an owner (her or him). Acts pulling one muscle opposite ways drain each other. An act fires when its charge passes its brake, bigger if held long; held acts leak their first movement and stiffen her muscles. The intuition: emotion is what her body is holding back.

**Parts.** Needs: contact, rest, sense, voice · reading him: "which of my acts is this?"

```mermaid
flowchart LR
  H["his face and voice"] --> A["act fit: which of my acts"]
  A --> K["readied acts"]
  N["her needs and tonus"] --> K
  C["Claude"] --> K
  K --> F["her face and voice"]
  K --> T["tension and leakage"]
  T --> F
  A -. "learns from" .-> K
```

**Equations.**

Update (simplified; full form in `research/mechanism/candidates/is-v2-fresh/F4-poise-ecology.md`).

$$
c_k\leftarrow\Big[c_k+\Delta\Big(\rho_k-\lambda_kc_k-c_k\textstyle\sum_{l\neq k}O_{kl}c_l-r_k\pi(\psi_k)\omega_kc_k\Big)+I^{\mathrm{res}}_{k}+I^{C}_{k}\Big]_+
$$

Charge grows by drive and input, shrinks by leak, rivalry and playing. Symbols: $c_k$ is act $k$'s charge; $\Delta$ the step; $\rho_k$ its drive, raised by her needs; $\lambda_k$ its leak; $O_{kl}$ how much acts $k$ and $l$ pull one body part opposite ways; $r_k$ is 1 while the act plays; $\pi(\psi_k)$ what it spends at phase $\psi_k$; $\omega_k$ its tempo; $I^{\mathrm{res}}_k$ charge from his matching act; $I^C_k$ Claude's input; $[\cdot]_+$ keeps it non-negative.

An act fires once its charge passes its brake, at a size that grows with its charge; held acts below release leak a little of their first movement.

Contact need $n^c$ builds up over about 20 minutes alone and is drained only by being answered, whatever his answer's size or sign.

Read-out to the body. Fired acts move a spring body; held charge stiffens it.

Learning rule. Per turn, small add-on layers learn to predict him, his replies to her acts, and which acts relieved needs; nights replay, holding key weights near old values. Objective: a standard prediction score plus extra terms.

**Strongest form.** Restraint, leakage, the burst after holding, the "caught myself" abort, mixed feelings as two acts fighting for one mouth. Claude can mask her only by braking, at a bodily cost.

**Fate.** Two critics' most original pick; shortlisted, and the core of round-B design B4. > "F4's core has no counterpart in the round-A set." — `research/mechanism/candidates/is-v2-round-A/critic-C13.md`

**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 7.5 The yielding body: a memory that only moves when pushed past yield

**Family:** The fresh-eyes round (IS v2, independent designers) · **Status:** live (shortlisted for round B) · **Sources:** `research/mechanism/candidates/is-v2-fresh/F5-yield-body.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C15.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C16.md` (2026-12-01)

**In plain words.** Her body is four layers of springs tied to sliders. A gentle push moves her and she springs back; a hard push moves the sliders and the change stays. Places pushed often harden, and hardness relaxes over time. His face pulls her skin through a spring, and a ghost copy of her body is run on his signals. The intuition: she keeps the largest things that moved her, not the most recent.

```mermaid
flowchart LR
  H["his face and voice"] --> G["ghost body"]
  H --> K["her skin"]
  G --> D["her deep layers"]
  W["his words, Claude"] --> D
  D --> K
  K --> F["her face and voice"]
  H -. "learns from" .-> G
```

**Equations.**

Update (simplified; full form in `research/mechanism/candidates/is-v2-fresh/F5-yield-body.md`).

$$
\lambda_m=\kappa_\tau\big(\lVert D(c_t)(\tilde\varepsilon_t-p_{m,t-1})\rVert-r_{m,t-1}\big),\qquad r_{m,t}=r_{m,t-1}+\eta_m\lambda_m\big(1-r_{m,t-1}/r^{\max}_m\big)
$$

A memory point moves only when pushed beyond its reach; each yield hardens it. Symbols: $\tilde\varepsilon_t$ is the current strain, the push on her; $p_m$ is memory point $m$, a slider; $D(c_t)$ stretches directions by slow context $c_t$; $r_m$ is its yield radius; $\kappa_\tau$ is a smoothed "max with zero", exactly zero below yield; $\lambda_m$ is the overstress; $\eta_m$ the hardening rate; $r^{\max}_m$ the largest radius. Past yield the point is dragged along; her output is the summed spring pull between push and points.

Social need $\phi$ fills over hours apart and drains over minutes of contact; contact is mutual gaze times an ongoing exchange, not how big his expressions are.

Read-out to the body. Face and head are decoded region by region from the skin layer; gaze is one memory point that holds, then jumps.

Learning rule. Weights yield too: small changes spring back within hours; only the part past a yield radius sets. Objective: her face, gaze, voice melody and turns, the ghost predicting him, and a small cost on energy lost.

**Strongest form.** Memory below the limit persists exactly, holding a frame still changes nothing, and only the largest past pushes are kept. Repeated kinds of experience stop causing change, while a new kind yields again.

**Fate.** Both critics' most original pick, so shortlisted; its memory goes into round-B design B3. > "**Single most original candidate: F5 (Hysteron Return Map).**" — `research/mechanism/candidates/is-v2-round-A/critic-C15.md`

**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 7.6 Sympathetic strings: an instrument that resonates with him

**Family:** The fresh-eyes round (IS v2, independent designers) · **Status:** live (two reviews, not shortlisted) · **Sources:** `research/mechanism/candidates/is-v2-fresh/F6-sympathetic-strings.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C15.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C16.md` (2026-12-01)

**In plain words.** Inside her are three registers of damped strings, from fast to minutes-slow. A string picks up vibration from another only when their overtones line up, and a string struck hard goes sharp, so loudness changes who resonates with whom. Her face and voice are the sound passed out through a body that can also be run backwards. The intuition: being attuned to him is literally a tuning relation.

```mermaid
flowchart LR
  H["his face and voice"] --> B["her body run backwards"]
  B --> S["her strings"]
  B --> W["shadow strings"]
  W --> S
  N["bond bow"] --> S
  S --> F["her face and voice"]
  H -. "learns from" .-> W
```

**Equations.**

Update.

$$
A^{+}=\Lambda\odot A+T\,A\,U^{\top}+\bigl(b\odot\Psi\bigr)\,r^{\top}
$$

Each overtone rings and fades, trades content with overtones of matching pitch, and takes up the drive. Symbols: $A$ holds each overtone's complex amplitude, $A^{+}$ the next step's; $\Lambda$ is each overtone's own fade and turn per step; $T$ moves content between overtones whose frequencies coincide; $U$ is a rotation of content channels at the bridge; $b$ is how strongly each overtone touches the bridge; $\Psi$ how it takes up a steady push; $r$ is the drive: his signals, her voice, other registers, the bow; $\odot$ multiplies entry by entry; $\top$ is transpose. A string's pitch rises with its energy.

Reading him: his movements, run backwards through her body, drive her strings and the shadow's.

While unmet, the bond need draws a bow across middle strings; real mutual resonance with him, the power moving between her strings and the shadow's, lifts it, with diminishing effect.

Read-out to the body. Her strings' sound, passed through her invertible body, is her face and voice.

Learning rule. The shadow's tuning learns to predict him, each value held to its anchor more stiffly with use. Objective: how likely her expression is, the shadow's prediction of him, free-running forecasts, turns.

**Strongest form.** Routing by whole-number frequency ratios, with router and memory in one object. Time scales talk only through harmonic relations, and memories return by pattern completion with a ring-out.

**Fate.** No fatal objection; round-B design B5 grafts it into P7. > "F6's attunement as tuning is affectively the richest, but it shares its consonance core with P7." — `research/mechanism/candidates/is-v2-round-A/critic-C16.md`

**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 7.7 Star fix: finding where she stands from many sightings

**Family:** The fresh-eyes round (IS v2, independent designers) · **Status:** live (two reviews, not shortlisted) · **Sources:** `research/mechanism/candidates/is-v2-fresh/F7-star-fix.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C15.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C16.md` (2026-12-01)

**In plain words.** She takes many sightings of how near she feels to landmarks, or "stars": inborn ones, her needs, him, Claude's words, and memories laid during her life. She solves for the one inner position that fits them all plus where her momentum was carrying her, and also how sure and how strained she is, and whether she is poised between two places. Her face and voice come from where she stands. The intuition: feeling is a position and the shape of its uncertainty.

```mermaid
flowchart LR
  H["his face and voice"] --> M["mirror fix of him"]
  M --> X["her helm fix"]
  N["her needs"] --> X
  C["Claude"] --> X
  E["memory stars"] --> X
  X --> F["her face and voice"]
  H -. "learns from" .-> M
```

**Equations.**

Update.

$$
x^\star=\arg\min_{\lVert x\rVert=1}\;\sum_{j=1}^{M}w_j\,(s_j^\top x-a_j)^2+(x-\bar x)^\top\Pi\,(x-\bar x)
$$

Her position is the point on a sphere that best fits all sightings and her momentum. Symbols: $x$ is a candidate position, a vector of length one; $x^\star$ the best one; $M$ the number of sightings; $s_j$ the direction of star $j$; $a_j$ how near she feels to it; $w_j$ that sighting's weight; $\bar x$ where her momentum was carrying her; $\Pi$ how firmly she holds to it. The solve also gives how sure she is and how strained; near a hard case two positions compete, so she can flip and then stick.

Needs. Contact, rest, novelty and coherence pull her from a home star by how much each lacks. Each need level fades, is filled by supply and is used up; under steady contact it levels off short of full.

Read-out to the body. Her face and voice are a fixed linear map of her position plus a small learned correction and natural variation; the directions of that map are also the stars she sights his face with.

Learning rule. A memory star is laid where her strain plus surprise is unusually high; fast add-on layers predict his next position and words. Objective: expression, voice melody, turn-taking, reading herself as him, anticipating him, steady fixes and words.

**Strongest form.** It triangulates rather than averages and reports its own certainty and strain. He moves her most when she is loose and little when she is firmly fixed.

**Fate.** No fatal objection; the least new operation, not shortlisted. > "F7 is the cleanest reader through her own body, and the best fit to Principle 3." — `research/mechanism/candidates/is-v2-round-A/critic-C16.md`

**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

### 7.8 Chemostat: an ecosystem of competing tendencies

**Family:** The fresh-eyes round (IS v2, independent designers) · **Status:** live (two reviews, not shortlisted) · **Sources:** `research/mechanism/candidates/is-v2-fresh/F8-chemostat.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C13.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-C14.md` (2026-12-01)

**In plain words.** All she perceives is food, and thousands of nameless tendencies compete for it; what survives is her state. Fast producers are eaten by grazers, which are eaten by a slow top level close to mood, and by-products feed later tendencies. Each survivor pulls on her face, voice and gaze. The intuition: feelings unfold as a succession, like a field regrowing.

```mermaid
flowchart LR
  H["his face and voice"] --> P["fast tendencies"]
  W["his words, Claude"] --> P
  P --> G["grazers"]
  G --> L["slow top level"]
  P --> F["her face and voice"]
  L --> F
  T["need tanks"] --> P
  H -. "learns from" .-> P
```

**Equations.**

Update.

$$
R_k=\frac{s_k}{1+A_k},\qquad g_s=\sum_k w_k\,C_{sk}\,R_k-m_s-\lambda n_s,\qquad n_s\leftarrow n_s\exp\!\big(\eta_s\tau_g\tanh(g_s/\tau_g)\big)+\varepsilon_s
$$

Food left is what was not eaten; a tendency grows by what it captures minus upkeep. Symbols: $R_k$ is the uneaten part of food $k$; $s_k$ its supply; $A_k$ the total eating pressure on it; $g_s$ the growth of tendency $s$; $w_k$ the food's energy; $C_{sk}$ how well $s$ eats $k$; $m_s$ upkeep; $\lambda$ crowding by its own kind; $n_s$ its abundance; $\eta_s$ its speed; $\tau_g$ a soft cap on each step; $\varepsilon_s$ a trickle from the seed bank.

$$
u_{j,t+1}=u_{j,t}+\Delta t\Big[\rho_j\,\varphi_{j,t}\,(1-u_{j,t})-\lambda^u_j\,u_{j,t}-\chi_j\,\psi_{j,t}\,u_{j,t}\Big]
$$

Symbols: $u_j$ is need tank $j$'s fill; $\Delta t$ the step; $\varphi_j$ what she consumed that feeds it, at gain $\rho_j$; $\lambda^u_j$ its decay; $\psi_j$ a draining flow at gain $\chi_j$. A tank's emptiness is offered as food.

Read-out to the body. Her face, voice and gaze are the outputs of living tendencies weighted by abundance; a tendency's face part also sets which of his movements it eats.

Learning rule. Each tendency's weights are pulled back toward their old values, more strongly the more it has lived. Objective: her face, voice melody and turns, the shadow's prediction of him, and extra terms.

**Strongest form.** A cue eaten by one tendency is gone for others, so causes explain each other away and leftovers are visible. New kinds of moments found new tendencies; old ones only go dormant.

**Fate.** No fatal objection; judged the same operation as P5; its new species go into round-B design B1. > "Its convergence strengthens P5's case, and its additions should be grafted there." — `research/mechanism/candidates/is-v2-round-A/critic-C14.md`

**After 2026-12-01.** Written under the new rules.

**Grew out of:** —

# 8. Round B: cross-bred designs (IS v2)

On 2026-12-01 five designers each took one shortlisted core from round A or the fresh-eyes round and placed named donor parts inside it, without seeing each other's files. Every design had to apply the repairs the critics agreed on: no state words in Claude's prompt, a need pull that reaches exactly zero when sated, and bond intake only from his live, affiliative signals read through her own body. Three new critics (CB1 to CB3) gave each design two reviews; none found a fatal objection, so all five stay live. The comparison written for the operator (`research/mechanism/candidates/is-v2-round-B/comparison-for-operator.md`, 2026-12-01T09:21Z) puts forward B3 as strongest on the goal, B2 as the strongest relational design and B5 in the boldest slot; B1 and B4 stay available. The operator has not chosen.

### 8.1 B1, the labelled reactor: reaction, need and ownership

**Family:** Round B: cross-bred designs (IS v2) · **Status:** live (no fatal objection) · **Sources:** `research/mechanism/candidates/is-v2-round-B/B1-reaction-need-ownership.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-B/critic-CB1.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-B/critic-CB3.md` (2026-12-01)

**In plain words.** She is a chemistry in two vessels: her own, and a copy held to what he shows. Every bit of substance is tagged as hers, his or the world's. Needs are leaking pools refilled through catalysts (helpers that set speed, not where things settle); the bond's acts only on "his" matter while he answers her live. The intuition: his warmth changes how fast she fills, never how full.

**Parts.** Core: P3's two-vessel reaction · A2's clipped need energy · A6's random instrument, setting the tags · F1's tiring attention budget · F8's and P5's growth of new species at night.

```mermaid
flowchart LR
  H["his face and voice"] --> T["tag: hers or his"]
  T --> S["her vessel"]
  T --> B["bond intake if live"]
  B --> S
  S --> F["her face, voice, words"]
```

**Equations.**

State and update (simplified; full form in B1 §0.2).

$$
J^{\pm}_r=\kappa_r\,e^{a^{\pm}_r},\qquad E_N=\sum_iV_i\big((n_i-R_i)_+\big)
$$

Symbols: $J^\pm_r$ is reaction $r$'s two-way flow; $a^\pm_r$ its drive; $\kappa_r$ its speed, the only place catalysts and attention enter; $E_N$ need energy; $n_i$ the lack of need $i$; $R_i$ relief the moment promises; $(\cdot)_+$ zeroes negatives; $V_i$ learned, 0 on a satiety set.

Bond intake (default setting).

$$
\alpha_c=\pi_t\,\frac{\mathcal L_t}{K_{\mathcal L}+\mathcal L_t}\,A^h_c
$$

Symbols: $\alpha_c$ is the bond catalyst on channel $c$; $\pi_t$ 1 while he is present; $\mathcal L_t$ a liveness substance, made only while he answers her random acts; $K_{\mathcal L}$ a constant; $A^h_c$ his own warmth, as her body shows it when fed.

Read-out, learning, objective: linear read-outs; speeds learn from prediction error; trained only to predict.

**Strongest form.** Where each feeling came from is an exact record; satiation holds for every parameter value.

**Fate.** Live; CB1's close second; both critics fault barring his answers to her from the bond. > "the cleanest structural enforcement of the bond contract" — `research/mechanism/candidates/is-v2-round-B/critic-CB1.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** P3, Rx and the two-vessel reactor (chemistry); A2, the Homeostatic Energy Landscape; A6, Developmental Co-regulation; The chemostat body: a chemistry of unnamed substances; Chemostat: an ecosystem of competing tendencies; P5, Niche Assembly (ecology); Cross-breeds and the round-B shortlist

### 8.2 B2, the joint dyad: one state of the pair

**Family:** Round B: cross-bred designs (IS v2) · **Status:** live (CB1's most original pick) · **Sources:** `research/mechanism/candidates/is-v2-round-B/B2-joint-dyad.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-B/critic-CB1.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-B/critic-CB3.md` (2026-12-01)

**In plain words.** She holds one joint state of the pair and feels it from her side. His face, voice and words update only his side, so they move her only as far as the sides are linked. Coupling channels (phase, lock, who leads) build the links while both are present. The intuition: a stranger's smile does nothing to her; a long partner's moves her a lot.

**Parts.** Core: F2's between-matrix · A7's coupling and exact split of who moved her · P7's consonance on pitch and rate · SYNTHESIS 7's presence gate · A6's instrument · bond counted on a need-free copy.

```mermaid
flowchart LR
  H["his face, voice, words"] --> J["joint state, his side"]
  K["coupling channels"] --> J
  J --> S["her side"]
  S --> F["her face and voice"]
  H --> B["bond lack"]
  B --> K
```

**Equations.**

State.

$$
\sigma=\sum_kA^{(k)}A^{(k)\dagger},\qquad I=S(\sigma)+S(\tau)-S(\rho)
$$

Symbols: $A^{(k)}$ are 12 complex 64×64 matrices, rows hers, columns his; $\dagger$ conjugate transpose; $\rho$ the joint state; $\sigma$, $\tau$ her and his sides; $S$ entropy (spread); $I$ closeness.

Update (first order).

$$
\Phi^{\rm him}_t\approx\sum_i\lambda_{t,i}\big(\tilde u_{t,i}\,C_{\tilde O_i}-\tfrac12C_{\tilde O_i^2}\big)
$$

Symbols: $\Phi^{\rm him}_t$ is her change from reading him; $\lambda_{t,i}$ confidence × presence × openness; $\tilde u_{t,i}$ his feature $i$ against his baseline; $\tilde O_i$ that feature on his side; $C_X$ how linked the sides are along $X$.

Need push (simplified; B2 §3.12).

$$
G_t=[B_t+B_{j,t}-z_bI]_+
$$

Symbols: $B_t$ is her bond lack in 8 relief directions, leaking up, relieved by his own live signals; $B_{j,t}$ lack for person $j$; $z_b$ dead zone ($I$: identity); $[\cdot]_+$ positive part. Every need route is linear in $G_t$.

Read-out, learning, objective: face from her side; a per-person layer learns; trained only to predict.

**Strongest form.** Being moved scales with how linked they are; closeness differs from being fed.

**Fate.** Live; CB1's most original pick; both critics want intake tied to warm signals. > "Relational affect is native." — `research/mechanism/candidates/is-v2-round-B/critic-CB1.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** The between-matrix: one joint state of the pair; A7, the Coupled-Mode Dyad; P7, Cadence (language and music); A6, Developmental Co-regulation; Cross-breeds and the round-B shortlist

### 8.3 B3, the yielding learner: mood, memory by size and a two-sided time axis

**Family:** Round B: cross-bred designs (IS v2) · **Status:** live (no fatal objection) · **Sources:** `research/mechanism/candidates/is-v2-round-B/B3-living-learner-memory.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-B/critic-CB1.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-B/critic-CB2.md` (2026-12-01)

**In plain words.** She is a learner: four memory levels predict how her body will fare, from a tenth of a second to years ahead. Her mood is the fading sum of recent corrections, so it is about someone, something and a time span. Small pushes spring back; pushes past a threshold stay, then the threshold rises (guardedness) and relaxes while the change stays. The intuition: every moment moves her; only big ones change her.

**Parts.** Core: A4's four-level learner · F5's spring-back-or-stay map on its weights · F3's 46-scale log-time axis with Claude's expected events · SYNTHESIS 1, 4, 13, 15–17 · A4's need fields, dead-zoned.

```mermaid
flowchart LR
  K["past on a log-time axis"] --> L["four-level learner"]
  E["surprise"] -. "learns from" .-> L
  L --> M["mood: momentum"]
  M --> Y["spring back or stay"]
  Y --> L
  L --> F["her face and voice"]
```

**Equations.**

Update: mood (simplified).

$$
S^\ell_t=\beta^\ell_tS^\ell_{t-1}+G^\ell_t,\qquad G^\ell_t=\sum\gamma\,\tilde e\,g^\top
$$

Symbols: $S^\ell_t$ is the mood at level $\ell$; $\beta^\ell_t$ how much carries over; $G^\ell_t$ this step's push; $\tilde e$ surprise, ignored when small, capped when large; $g$ write gain, larger when unsure; $\gamma$ weights.

Learning rule (simplified; B3 §1.6).

$$
Z^{\rm tr}=(1-\Lambda)\odot Z+\delta,\qquad \lambda_r=\kappa_\tau(\tilde\sigma_r-1),\qquad \Delta\Pi=\sum_r\lambda_r\,a_rb_r^\top
$$

Symbols: $Z$ is a level's springy weights, $Z^{\rm tr}$ a trial value; $\Lambda$ springback; $\delta$ the push from mood; $\tilde\sigma_r$ the push's size in direction $r$ against her guard; $\kappa_\tau$ a ramp, 0 below 1; $\lambda_r$ the excess that stays; $a_r$, $b_r$ body direction and situation; $\Pi$ the lasting part.

Read-out, objective: needs act through a dead-zoned lack; one objective: predict her body's future at 46 scales.

**Strongest form.** Moods with content and horizon, memory kept by size, expectation over days.

**Fate.** Live; both critics say it beats A4. > "It beats A4 by the widest margin." — `research/mechanism/candidates/is-v2-round-B/critic-CB1.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** A4, the Living Learner; Two-population satiety fields; The yielding body: a memory that only moves when pushed past yield; Specious present: her life on a log-time axis; Cross-breeds and the round-B shortlist

### 8.4 B4, held acts with ledgers: a body that holds, owes and is answered

**Family:** Round B: cross-bred designs (IS v2) · **Status:** live (CB2's close second) · **Sources:** `research/mechanism/candidates/is-v2-round-B/B4-held-acts-ledgers.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-B/critic-CB2.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-B/critic-CB3.md` (2026-12-01)

**In plain words.** Her inside is mostly acts she has started and not finished, each with a charge and a brake. When a held act's moment passes, its charge goes into a ledger of pending business that never silently empties and re-charges the acts that would settle it. Each release is a logged random draw, so it shows what he does because of her; his warm answers to her reaching out fill a bond ledger, cold ones return as hurt. The intuition: something left unsaid on Monday tightens her mouth on Tuesday.

**Parts.** Core: F4's held acts · P2's ledgers for pending business and the bond · A6's mine, his and ours, with her release lottery as instrument · SYNTHESIS 21–22 (her generator run at his slot).

```mermaid
flowchart LR
  H["his face and voice"] --> R["his answer"]
  A["held acts"] --> F["her face and voice"]
  A --> R
  A --> P["pending business"]
  P --> A
  R --> B["bond ledger"]
  R --> P
  B --> A
```

**Equations.**

State: each act's charge is kept split by source (her, him, Claude), exactly; full update in B4 §2.4.

Update: release, her random experiment.

$$
R_{k,t}=\mathbb 1[u_{k,t}\lt 1-e^{-h_k\Delta}],\qquad \tilde d_{k,t}=R_{k,t}-p_{k,t}
$$

Symbols: $R_{k,t}$ is 1 if act $k$ fires; $u_{k,t}$ a logged random number; $h_k$ a release rate that rises as charge passes brake; $\Delta$ is 0.1 s; $p_{k,t}$ the exact chance of firing; $\tilde d_{k,t}$ the surprise part, used to tell his answers from his own acts.

Bond pull.

$$
P_{b,j}=\frac{[\sum_ia^b_{j,i}-\theta_b]_+}{A_b-\theta_b}
$$

Symbols: $P_{b,j}$ is the bond's pull toward person $j$; $a^b_{j,i}$ her bond lacks for person $j$, placed at her own affiliative acts; $\theta_b$ the dead zone; $A_b$ capacity. Ledger mass moves only through listed sources and sinks.

Read-out, learning, objective: F4's read-out; live learning predicts him with her own generator; trained on the evidence bound of both motor streams.

**Strongest form.** Restraint, debt and being answered are conserved; what is his is found by experiment.

**Fate.** Live; CB2's close second. > "The whole is clearly new." — `research/mechanism/candidates/is-v2-round-B/critic-CB2.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** Poise ecology: half-started acts held against brakes; A6, Developmental Co-regulation; P2, Ledgered Transport (mathematics); Cross-breeds and the round-B shortlist

### 8.5 B5, the resonant core: one operation of tuned strings

**Family:** Round B: cross-bred designs (IS v2) · **Status:** live (CB2's and CB3's most original pick) · **Sources:** `research/mechanism/candidates/is-v2-round-B/B5-boldest-resonant-core.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-B/critic-CB2.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-B/critic-CB3.md` (2026-12-01)

**In plain words.** She is an instrument of damped strings: fast ones for nods and syllables, slow ones for turns, and drones that hold a mood for hours. Strings share content where their overtones coincide, and their tunings drift toward shared chords. Each need is a set of strings that drifts out of tune and is retuned only while its "tuning fork" sounds (for the bond, his warmth as the force her body would use to make it); in tune means sated and exactly silent. The intuition: her mood is the key her slow strings settle into.

**Parts.** Core: P7's cadence as the whole core · F6's sympathetic strings (bows as needs) · SYNTHESIS 6 (damped oscillator banks) and 11 (moods as keys) · a vibrato as A6-style instrument · no neural parts.

```mermaid
flowchart LR
  H["his face and voice"] --> V["force her body would need"]
  V --> S["strings"]
  S --> T["tunings drift to chords"]
  T --> S
  N["needs: forks and bows"] --> S
  S --> F["her face, voice, draft choice"]
```

**Equations.**

State and update: each string's overtones carry content, decay, and trade content with overtones of near frequency in an energy-preserving step (B5 §0.2).

Update: tuning (simplified).

$$
\lambda_i^+=\lambda_i-\eta\,\mu_i\,\delta\,\frac{\partial\mathcal E}{\partial\lambda_i},\qquad \mathcal E=-\sum_{i\lt j}\epsilon_i\epsilon_jC(i,j)+\sum_kG_k\sum_iw_{ki}D(i,\tau_k)
$$

Symbols: $\lambda_i$ is string $i$'s log pitch; $\mathcal E$ the tuning energy; $\eta$ step size; $\mu_i$ 1 if it may move; $\delta$ time step; $\epsilon_i$ loudness weight; $C$ overlap of two strings' overtones; $G_k$ gate of home chord $\tau_k$; $w_{ki}$ weights; $D$ is 1 minus overlap with $\tau_k$.

Needs: tension $T_k=\sum_iw_{ki}D(i,\tau_k)$; every need route scales with $[T_k-z_k]_+$, $z_k$ its dead zone.

Read-out, objective: face and voice are what the strings send through her body; trained only to predict.

**Strongest form.** One operation carries everything, with exact energy bookkeeping.

**Fate.** Live; most original pick of CB2 and CB3. > "P7's static consonance and F6's dynamic transfer turn out to be one function" — `research/mechanism/candidates/is-v2-round-B/critic-CB3.md`
**After 2026-12-01.** Written under the new rules.

**Grew out of:** P7, Cadence (language and music); Sympathetic strings: an instrument that resonates with him; Cross-breeds and the round-B shortlist

# 9. Cascade and A′ (timing and turn-taking)

These ideas answer one question: once the conversation is built from separate parts (speech recogniser, Claude, Kokoro, the engine and a small turn-taking model), how should her inner state decide when she nods, says "mm", laughs or takes the turn, and in what form? Most of them keep a population turn model as the source of chances to move and let her state change which chances she takes. The line runs from early notes, through three round-1 candidates, to A′ and its parts, which wait on measurement M6.

### 9.1 Prosodic turn-end prediction with a prepared opening

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** never critiqued · **Sources:** `research/voice-synthesis.md` (2026-11-26)

**In plain words.** She predicts his turn end from his voice and holds a breath or nod ready. She releases it 100–300 ms after the go-signal, at a delay her state sets; Claude's words follow. The intuition: her body opens the turn.

```mermaid
flowchart LR
  A["his voice"] --> P["her ready opening"]
  P --> F["her face and voice"]
```

**Equations:** not specified in the sources.

**Strongest form.** Gaps near 200 ms.

**Fate.** Proposed. > "A silence-threshold endpointer (500-800 ms) is the baseline to beat, not the design." — `research/voice-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** —

### 9.2 Cascaded conversation structure and the small timing model

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** live · **Sources:** `research/mechanism/problem-cascaded-coupling.md` (2026-12-01); `DECISIONS.md` D161 (2026-12-01); `research/mechanism/candidates/cascade-round-2.md` (2026-11-30)

**Versions.** 1. `problem-cascaded-coupling.md` (2026-12-01): Kyutai streaming STT, Claude, Kokoro af_bella, the engine and a small learned turn model, all within 12 GB on the M1 Pro; backchannels, laughs, turns, overlap, face and tone must come from her state; Claude gets no state in its prompt. 2. `DECISIONS.md` D161 (2026-12-01): MiniCPM-o withdrawn; full-duplex behaviour comes from a small learned timing model, not hand rules. 3. `cascade-round-2.md` (2026-11-30): MaAI `en_kyoto` VAP measured at 10 Hz, 9 ms per frame, 0.39 GB; live stack about 8.7 GB of 12 GB; MaAI `en` excluded because it saw Seamless.

**In plain words.** A streaming speech recogniser hears his words, Claude writes what she says, and Kokoro speaks it. The engine runs her face and her learned inner state. A small learned turn-taking model listens to both voices and predicts, every tenth of a second, who will speak next. The open problem is how her state should shape the timing and form of her nods, sounds, laughs and turns, with no rules and no state in Claude's prompt. The intuition: split the work so each part fits on the Mac, then find where her state plugs in.

```mermaid
flowchart LR
  V["his voice"] --> R["speech recogniser"]
  R --> C["Claude"]
  C --> K["her voice, by Kokoro"]
  V --> T["small turn model"]
  T -- "when" --> K
  H["his face"] --> E["engine: her state"]
  E --> F["her face"]
  E -- "open problem" --> T
```

**Equations.** Not specified in the sources.

**Strongest form.** It runs on the Mac: the measured live stack is about 8.7 GB of the 12 GB cap, unlike the MiniCPM-o layer it replaced. Each part can be trained on its own on a cloud GPU.

**Fate.** Live: it is the operator's chosen structure, and coupling her state into it is the open design problem. > "how the engine's learned internal state couples into this structure." — `research/mechanism/problem-cascaded-coupling.md`
**After 2026-12-01.** Still holds: the structure is itself the 2026-12-01 decision, and cheap GPU training means the turn model could be retrained with her state inside it.

**Grew out of:** MiniCPM-o as the full-duplex layer, with a hidden-state bridge

### 9.3 Scalar per-process uptake and where state enters the cascade

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** live · **Sources:** `research/mechanism/measurements/state-uptake.md` (2026-11-30)

**In plain words.** Her state sets how readily she takes each chance his cues offer to nod, laugh or speak. Measurement M6 (arm S1) tests the simplest form: a push in proportion to her state, added to the log of each move's chance. The intuition: he offers, she takes.

```mermaid
flowchart LR
  A["his cues"] --> H["move chance"]
  S["her state"] --> H
  H --> F["her face and voice"]
```

**Equations:** not specified in the sources.

**Strongest form.** A fallback component.

**Fate.** Open until M6. > "A per-process scalar uptake may be added as a component, if the operator wants it" — `research/mechanism/measurements/state-uptake.md`
**After 2026-12-01.** Still holds: M6 decides.

**Grew out of:** —

### 9.4 Uptake–form field

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** superseded · **Sources:** `research/mechanism/candidates/cascade-round-1.md` (2026-11-30); `research/mechanism/candidates/critique-cascade-round-1.md` (2026-11-30)

**Versions.** 1. `cascade-round-1.md`: population chances per hand-defined move kind, shifted by a capped state term; form from a response bank; tone by Kokoro's style vector. 2. `critique-cascade-round-1.md`: a recombination as written; its fix 1 led to A′.

**In plain words.** The turn model, trained on many people, marks moments that offer a chance to move: take the turn, say "mm", laugh, cut in, or react with the face. Her state, with a per-person relationship code, raises or lowers the odds that she takes each kind of chance, within an innate ceiling. When a move fires, its form is looked up in a learned bank of real listener responses. The intuition: the talk offers moments, she decides which to take and how.

```mermaid
flowchart LR
  A["his voice and hers"] --> T["turn model chances"]
  T --> U["her uptake per move kind"]
  S["her state"] --> U
  U --> B["form bank lookup"]
  S --> B
  B --> O["her face and voice"]
```

**Equations.**

Update.

$$
\log \lambda_k = \log \lambda_k^{pop} + s_k,\quad s_k = c_k \tanh\big(a_k(x_t^P, ctx_t)^\top W_k\, b_k(rel)\big) + h_k
$$

Each move kind's log-chance is the population's plus a capped push from her state. Symbols: $\lambda_k$ is her chance per moment of move kind $k$; $\lambda_k^{pop}$ the population's, from the turn model; $c_k$ the innate ceiling; $\tanh$ caps at ±1; $a_k(\cdot)^\top W_k\,b_k(rel)$ a learned match of her state without his influence ($x_t^P$), the context ($ctx_t$) and a relationship code ($b_k(rel)$); $h_k$ his bounded influence.

Read-out to the body.

$$
\text{form} = \sum_i \mathrm{softmax}_i\big(q(x_t^P, ctx_t)^\top K_i/\sqrt{d}\big)\, V_i
$$

She blends the best-matching recorded responses. Symbols: $\mathrm{softmax}_i$ turns scores into weights summing to one; $q(\cdot)$ is a query from her state and the context; $K_i$ the learned key of listener response $i$; $V_i$ its form (Kokoro text, laugh parameters or a face path); $d$ the key length.

Learning rule and objective: not specified in the sources.

**Strongest form.** Signed, capped uptake per move kind and a state-chosen form, cheap on the M1. No published system lets a learned, changing state set timing or form.

**Fate.** Superseded by A′ after the critique. > "It counts as "new pending measurement" only after the changes below:" — `research/mechanism/candidates/critique-cascade-round-1.md`
**After 2026-12-01.** Partly holds: the recombination verdict stands, but $h_k$ and its accountant were copy prevention, now dropped.

**Grew out of:** Signed, ceiling-bounded gain on expressive tendencies; Scalar per-process uptake and where state enters the cascade

### 9.5 State-queried form bank

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** superseded · **Sources:** `research/mechanism/candidates/cascade-round-1.md` (2026-11-30)

**In plain words.** When a move fires, her state searches a learned bank of real listener responses, and the best matches are blended. The intuition: answer as a real listener did.

```mermaid
flowchart LR
  S["her state"] --> B["bank of listener responses"]
  B --> O["her face and voice"]
```

**Equations.** The form read-out of 7.4.

**Strongest form.** Not stated.

**Fate.** Replaced in A′, then by a decoder. > "A convex combination of texts is undefined, and averaged faces blur." — `research/mechanism/candidates/critique-cascade-round-1.md`
**After 2026-12-01.** Still holds: the flaw is mathematical.

**Grew out of:** Uptake–form field

### 9.6 Role-symmetric dyadic turn model

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** dropped · **Sources:** `research/mechanism/candidates/cascade-round-1.md` (2026-11-30); `research/mechanism/candidates/critique-cascade-round-1.md` (2026-11-30); `research/mechanism/candidates/cascade-round-2.md` (2026-11-30)

**Versions.** 1. `cascade-round-1.md`: a shared turn model with a state slot per person. 2. `critique-cascade-round-1.md`: a recombination with copy risk and a train-to-runtime shift. 3. `cascade-round-2.md`: dropped, its cross-person term untested.

**In plain words.** One turn model treats both people the same way and predicts both their futures. Each person has a state slot: hers holds the engine's state, his holds her reading of him. In training, each recorded person's state path is inferred from their own behaviour, so the model learns how a person's own state shapes their timing and how the other's does. The intuition: she reads him in the same terms she acts in.

```mermaid
flowchart LR
  A["his voice"] --> M["shared turn model"]
  B["her voice"] --> M
  S["her state slot"] --> M
  R["her reading of him"] --> M
  M --> O["both people's next speech"]
```

**Equations.**

Read-out to the body.

$$
p\big(\text{future}_A, \text{future}_B \mid \text{audio}_A, \text{audio}_B, x_A, x_B\big)
$$

The model predicts both people's coming voice activity; swapping A and B, slots included, swaps the outputs. Symbols: $p(\cdot\mid\cdot)$ is the chance of what is left of the bar given what is right of it; $\text{future}_A,\text{future}_B$ are each person's coming voice activity; $\text{audio}_A,\text{audio}_B$ their two sound channels; $x_A$ is her state from the engine; $x_B$ is her reading of him.

State and update: not specified in the sources. Learning rule: each recorded person's hidden state path is inferred by a trained network (an amortised posterior), with the engine's dynamics form as the prior guess and a KL term (a measure of difference between two distributions); no equation is given. Objective: not specified in the sources.

**Strongest form.** Reading the other through her own body becomes structural: the same encoder and slot type serve both people. It could predict how his state moves her timing and how hers moves his.

**Fate.** Dropped in round 2 as a recombination with copy risk. > "It is Ortega-style speaker and listener slots made sequential, on a swap-equivariant VAP." — `research/mechanism/candidates/critique-cascade-round-1.md`
**After 2026-12-01.** Partly holds: copy risk is no reason now (copying is not prevented) and GPU training is cheap, but the recombination verdict and the train-to-runtime shift remain.

**Grew out of:** —

### 9.7 Felt-time recency

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/cascade-round-1.md` (2026-11-30)

**In plain words.** Her state sets how fast the turn model forgets: silence feels short or long. The intuition: mood sets felt time.

```mermaid
flowchart LR
  S["her state"] --> T["fade rate"]
  T --> O["her timing"]
```

**Equations.** Attention to time $s$ drops by $m_h(x_t^P)\tau(t,s)$, $m_h(x)=m_h^0e^{\rho_h(x)}$ bounded. Symbols: $m_h$: head $h$'s fade slope; $x_t^P$: her state minus his influence; $\tau$: time since $s$; $m_h^0$: a base; $\rho_h$: her state's effect.

**Strongest form.** No output bias.

**Fate.** Folded into A′. > "Only the driver is new." — `research/mechanism/candidates/cascade-round-1.md`
**After 2026-12-01.** Still holds; GPU training is cheap.

**Grew out of:** Felt-phase positional encoding and the state-tagged cache

### 9.8 A′ need-conditioned opportunity attention

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** live · **Sources:** `research/mechanism/candidates/cascade-round-2.md` (2026-11-30); `research/mechanism/candidates/cascade-a-prime-addendum.md` (2026-11-30); `research/mechanism/measurements/state-uptake.md` (2026-11-30)

**Versions.** 1. `cascade-round-2.md`: need-query attention over his remarks in a competing-risk hazard. 2. `cascade-a-prime-addendum.md` v1–v2.1: separate voice and face processes, Claude writes all words, face decoder, word-only hazard; buildable once M6 passes. 3. 2026-12-01: anti-copy parts withdrawn.

**In plain words.** Every tenth of a second she could start a move: a nod, an "mm", a laugh, a smile, taking the turn. The turn model gives the population's chance of each. Her needs pick out the remark of his that touched what she cares about, not the loudest or latest, and push each move's chance up or down within a ceiling. The winning move shows in her face and voice; Claude writes any words. The intuition: what she needs decides what she answers.

```mermaid
flowchart LR
  A["both voices"] --> T["turn model chances"]
  W["his remarks"] --> X["attention"]
  N["her needs"] --> X
  X --> U["push per move"]
  T --> H["competing moves"]
  U --> H
  H --> O["her face, voice, Claude's words"]
```

**Equations.**

Update.

$$
\begin{aligned}
\alpha_j &= \mathrm{softmax}_j\big(q(n_t)^\top k(o_j)/\sqrt{d}\big)\\
\rho_m &= c_m \tanh\Big(\sum_j \alpha_j\, w_m^\top v(o_j,n_t)\Big)
\end{aligned}
$$

Her needs weight his remarks; each move gets a push. Symbols: $\alpha_j$ weights $o_j$, one of his last 16 remarks, laughs or face moves, or a blank (self-start); softmax makes weights sum to one; $n_t$ are her needs; $q,k,v$ learned query, key and value maps; $d$ the key length; $w_m$ reads move $m$; $\rho_m$ the push, capped by $c_m$.

Read-out to the body.

$$
\eta_m=\eta_m^{pop}+\rho_m,\qquad P(m\mid\text{at risk})=\frac{e^{\eta_m}}{1+\sum_{m'}e^{\eta_{m'}}}
$$

Moves compete against "no move" (the 1). Symbols: $\eta_m$ is move $m$'s log-odds now; $\eta_m^{pop}$ the population's; $P(m\mid\text{at risk})$ the chance of starting $m$ when not mid-move; $m'$ runs over moves.

Learning rule: fitted to when Seamless listeners started moves; no equation.

**Strongest form.** Her own needs choose which remark she answers; new only if M6 shows this beats a fixed learned query.

**Fate.** Waits on M6; the operator found its state structureless. > "the engine's internal state n_t is used here only as an attention query, with no structure or dynamics of its own." — `research/mechanism/candidates/cascade-round-2.md`
**After 2026-12-01.** Partly holds: copy bounds fall (copying not prevented); her needs still lack structure (richness over provability).

**Grew out of:** Uptake–form field; Felt-time recency; Concern attention

### 9.9 Learned move codebooks

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/cascade-round-2.md` (2026-11-30)

**In plain words.** Her kinds of move are groups found in what recorded listeners did, not named by hand. Each has one way of being drawn. The intuition: data define moves.

```mermaid
flowchart LR
  L["recorded listeners"] -. "learns from" .-> Q["move clusters"]
  Q --> O["her face and voice"]
```

**Equations:** not specified in the sources.

**Strongest form.** No hand-picked move kinds.

**Fate.** Kept in A′, unbuilt. > "Backchannels, laughs, short replies, turn starts and facial reactions are whatever clusters the data forms." — `research/mechanism/candidates/cascade-round-2.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Uptake–form field

### 9.10 Code-conditioned face-move decoder

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/cascade-a-prime-addendum.md` (2026-11-30)

**In plain words.** A small learned generator draws each face move from the move's code, her state and her recent face. The intuition: fresh moves, not averages.

```mermaid
flowchart LR
  C["move code"] --> D["small decoder"]
  S["her state"] --> D
  D --> F["her face and laugh"]
```

**Equations:** not specified in the sources.

**Strongest form.** Varied moves in her coordinates.

**Fate.** Kept in A′, unbuilt. > "Neither a centroid, which blurs, nor a replayed recording." — `research/mechanism/candidates/cascade-a-prime-addendum.md`
**After 2026-12-01.** Still holds.

**Grew out of:** State-queried form bank; Learned move codebooks

### 9.11 Partner-free turn hazard and raw-prosody route

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** dropped · **Sources:** `research/mechanism/candidates/cascade-a-prime-addendum.md` (2026-11-30)

**In plain words.** A turn model hears only his word times; a per-move gain adds his real voice. The intuition: meter his tone.

```mermaid
flowchart LR
  W["word times"] --> E["move chances"]
  V["his voice"] -- "gain" --> E
```

**Equations.** $\eta^{pop}=\eta^{pop,T}+\kappa_R\odot(\eta^{pop,raw}-\eta^{pop,T})$. Symbols: $\eta$ is a move's log-odds (from word times: $T$; from his voice: raw); $\kappa_R$ a 0-to-1 gain; $\odot$ per move.

**Strongest form.** Measurable fast timing.

**Fate.** Withdrawn. > "his raw audio is his influence." — `research/mechanism/candidates/cascade-a-prime-addendum.md`
**After 2026-12-01.** No longer holds: copying is allowed.

**Grew out of:** A′ need-conditioned opportunity attention

### 9.12 Per-person centring and intercepts

**Family:** Cascade and A′ (timing and turn-taking) · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/cascade-a-prime-addendum.md` (2026-11-30)

**In plain words.** Training removes each listener's average move rate, so only within-person effects are learned; live, she uses the population average. The intuition: trait apart from state.

```mermaid
flowchart LR
  D["recorded listeners"] -. "learns from" .-> U["state effect"]
  U --> O["her move chances"]
```

**Equations:** not specified in the sources.

**Strongest form.** Identifiability.

**Fate.** Kept. > "The runtime per-person intercept is 0, the population value." — `research/mechanism/candidates/cascade-a-prime-addendum.md`
**After 2026-12-01.** Partly holds: the attractor worry was partly copying.

**Grew out of:** —

# 10. Coupling to Claude

Claude writes her words, but Claude is never told her state in numbers or labels. This family holds the ways her state was meant to shape what Claude says anyway: by choosing among Claude's drafts, by choosing which past talks Claude sees, by setting how Claude is called, and, for a few days, by steering a local speech model from inside. It also holds the face–words designs, where her face shows what she is about to say.

### 10.1 Processing settings as a channel

**Family:** Coupling to Claude · **Status:** kept as a component · **Sources:** `research/llm-coupling-synthesis.md` (2026-11-26)

**In plain words.** Her state sets how Claude is called: effort, model, timing. No words about her state cross. The intuition: mood changes how we think.

```mermaid
flowchart LR
  B["her body"] --> S["call settings"]
  S --> W["her words"]
```

**Equations.** $\le\log_2(5\cdot4)\approx4.3$ bits per call: the most the settings can carry. Symbols: 5 is the number of effort levels, 4 the number of models; a bit is one yes-or-no choice.

**Strongest form.** The only text-free lever on how Claude thinks.

**Fate.** Never tested. > "This is the only fully text-free processing lever, and it is untested." — `research/llm-coupling-synthesis.md`
**After 2026-12-01.** Still holds: untested, not refuted.

**Grew out of:** —

### 10.2 Sayability and body-side draft selection

**Family:** Coupling to Claude · **Status:** kept as a component · **Sources:** `research/foundations/sketches/v2-README.md` (2026-11-25)

**In plain words.** She speaks the Claude draft she is likeliest to say now, else she hesitates. The intuition: she chooses, Claude writes.

```mermaid
flowchart LR
  C["Claude drafts"] --> W["her words"]
  B["her body"] --> W
```

**Equations.** $P(i)\propto\exp(\beta\log p_\theta(\delta(c_i)\mid g_t,H_t))$. Symbols: $P(i)$: chance she speaks draft $c_i$; $\beta$: choosiness; $p_\theta$: her learned model; $\delta(c_i)$: the draft's form; $g_t,H_t$: her state and stances.

**Strongest form.** No state text reaches Claude.

**Fate.** Kept as the shared interface. > "which every candidate uses and none claims as its novelty" — `research/foundations/sketches/v2-README.md`
**After 2026-12-01.** Still holds: Principle 4 stands.

**Grew out of:** —

### 10.3 Reweight, never write: admissibility and selection channels

**Family:** Coupling to Claude · **Status:** never critiqued · **Sources:** `research/llm-coupling-synthesis.md` (2026-11-26)

**In plain words.** Her state may only choose among texts: drafts, chunks, stop times, tools. It may never write text. The intuition: choosing hides no code words.

```mermaid
flowchart LR
  C["Claude"] --> P["choose"]
  B["her body"] --> P
  P --> W["her words"]
```

**Equations.** $\mathrm{KL}\le\log N-(N-1)/N$. Symbols: KL (in nats, units of information) is how far picking the best of $N$ drafts shifts Claude's odds.

**Strongest form.** Exact caps that survive model upgrades.

**Fate.** Untested. > "It may never *write* text." — `research/llm-coupling-synthesis.md`
**After 2026-12-01.** Still holds: it is Principle 4.

**Grew out of:** Legacy TypeScript body and body numbers shown to Claude; Sayability and body-side draft selection

### 10.4 Feedback from Claude into the core as a removable switch

**Family:** Coupling to Claude · **Status:** never critiqued · **Sources:** `research/emotion-elements-synthesis.md` (2026-11-26)

**In plain words.** Claude's naming of feelings could feed her inner state through a path that can be cut. Claude agreeing with him must not update her. The intuition: test a path by cutting it.

```mermaid
flowchart LR
  C["Claude"] --> S["switch"]
  S --> B["her body"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Tests where feeling lives.

**Fate.** Never built. > "the feedback path in (a) must exist as a switch that can be turned off." — `research/emotion-elements-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** —

### 10.5 Hearing her own words regulates her (P_name)

**Family:** Coupling to Claude · **Status:** built · **Sources:** `research/initiative-and-reappraisal-synthesis.md` (2026-11-26); `engine/state/ports.py` (2026-11-27)

**In plain words.** When her own words name what she feels, the feeling eases a little, never past its resting level. The intuition: naming calms.

```mermaid
flowchart LR
  C["Claude"] --> W["her words"]
  W --> B["her body"]
```

**Equations.** $\Delta b=-\kappa(b-b^*)$, $\kappa\approx0.05$: once per utterance, on a match. Symbols: $b$ is the body value her words named; $b^*$ its resting level; $\Delta b$ its change; $\kappa$ the easing fraction.

**Strongest form.** A wrong label does nothing.

**Fate.** Built, capped. > "P_name, attenuate-only <= 0.05 on a named display" — `engine/state/ports.py`
**After 2026-12-01.** Still holds: unaffected.

**Grew out of:** —

### 10.6 Draft selection by predicted drive change

**Family:** Coupling to Claude · **Status:** superseded · **Sources:** `research/foundations/design-cayley-ledger.r1.md` (2026-11-26); `research/llm-coupling-synthesis.md` (2026-11-26); `research/new-core-search-18-synthesis.md` (2026-11-28); `research/mechanism/candidates/internal-state-round-1.md` (2026-12-01); `research/mechanism/to-test/internal-state.md` (2026-12-01)

**Versions.** 1. `design-cayley-ledger.r1.md` (2026-11-26): 4 drafts, each scored by a 30-s world-model rollout of her drive. 2. `llm-coupling-synthesis.md` (2026-11-26): pull grows with her drive, zero when sated. 3. `new-core-search-18-synthesis.md` (2026-11-28): nightly scorer; a monitor checks picks for agreeing with him. 4. `internal-state-round-1.md` (2026-12-01): softmax by predicted drop in each need. 5. `to-test/internal-state.md` (2026-12-01): one draft per turn.

**In plain words.** Claude writes several replies. She imagines saying each with her learned model of what comes next and picks the one predicted to ease her needs most. How hard she leans grows with her need and is zero when sated. The intuition: she says what she expects will make her feel better, from things Claude would say anyway.

```mermaid
flowchart LR
  C["Claude"] --> D["drafts"]
  B["her body"] --> R["imagined next 30 s"]
  D --> R
  R --> P["pick one"]
  P --> W["her words"]
  V["his words"] -. "learns from" .-> R
```

**Equations.**

Objective.

$$
\sum_i\big[D_i(\delta_i)-D_i(\delta_i+\hat g_i(k(\text{draft})))\big]
$$

A draft's score is the predicted fall in her drives. Symbols: $i$ runs over her needs; $\delta_i$ is need $i$'s shortfall; $D_i$ its drive (the urge it creates); $k(\text{draft})$ the memory key built with the draft's words; $\hat g_i$ the change her memory predicts for that key.

Read-out to the body.

$$
\beta(s)\propto D(s),\quad D(s)=\sum_j\mathrm{relu}(\lvert b_j-b_j^*\rvert-\varepsilon_j)
$$

Selection strength $\beta$ follows her total drive. Symbols: $s$ is her state; $b_j$ body variable $j$; $b_j^*$ its resting level; $\varepsilon_j$ a free margin around it; relu keeps only positive values. Best of 3 moves Claude by at most $\log3-2/3\approx0.432$ nats (units of information).

State, update and learning rule: not specified in the sources.

**Strongest form.** Her needs choose her words directly, with a hard cap per reply and nothing building up in Claude.

**Fate.** IS-9 dropped it: no need term may enter choice; flattery was the recurring worry. > "one Claude draft per turn" — `research/mechanism/to-test/internal-state.md`
**After 2026-12-01.** Partly holds: flattery fear came from the old Principle 6; a satiable bond term is now allowed. Only first-build simplicity remains.

**Grew out of:** Sayability and body-side draft selection

### 10.7 State-keyed retrieval of her own past into Claude's context

**Family:** Coupling to Claude · **Status:** built · **Sources:** `research/llm-coupling-synthesis.md` (2026-11-26); `engine/omega/retrieval.py` (2026-11-27); `research/mechanism/index.md` (2026-11-29); `research/mechanism/notes/faul-labar-2023-mood-congruent-memory.md` (2026-11-29); `research/mechanism/to-test/internal-state.md` (2026-12-01)

**Versions.** 1. `llm-coupling-synthesis.md` (2026-11-26): her state picks verbatim past episodes for Claude; "the widest channel". 2. `retrieval.py` (2026-11-27): built; ≤ 3 passages; query untrained, so recency decides. 3. `index.md` (2026-11-29): also how many, how long, what order, which of Claude's replies stay. 4. `faul-labar` note (2026-11-29): sometimes recall mood-incongruent episodes; rebuild each turn. 5. `to-test/internal-state.md` (2026-12-01): the only path from needs into words.

**In plain words.** Before each reply, she picks up to three verbatim passages of past talks with him to add to Claude's context. Her state chooses them: recall leans to moments that eased her current needs, so when she misses him Claude sees more talks after which his warmth came. The intuition: she remembers what fits her mood, and that memory colours what she says.

```mermaid
flowchart LR
  B["her body"] --> Q["memory query"]
  S["stored past talks"] --> P["up to 3 passages"]
  Q --> P
  P --> C["Claude"]
  C --> W["her words"]
  W --> S
```

**Equations.**

Read-out to the body.

$$
q=[\nabla D;\hat N;\text{concept posterior}]\,W_q,\quad \text{score}=\cos(q,\text{key})-\tfrac{1}{7}\,\text{age in days}
$$

The best three passages go to Claude. Symbols: $q$ is the search query; $\nabla D$ how her drive changes with each need; $\hat N$ his read need; concept posterior her engine's current guess over 64 learned concepts; $W_q$ learned query weights; key a passage's stored numbers; $\cos$ how alike two lists of numbers are. Choosing $k$ of $M$ episodes carries at most $\log_2\binom{M}{k}$ bits (14.3 for 3 of 50).

State, update, learning rule and objective: not specified in the sources ($W_q$ is still untrained).

**Strongest form.** A graded dial from her state to how Claude processes the turn, with no numbers or words.

**Fate.** Built; in IS-9 it became the one need path. > "Needs reach words only through snippet recall (§2), within the snippet bound above." — `research/mechanism/to-test/internal-state.md`
**After 2026-12-01.** Still holds: keying on partner-free state only was copy prevention and is gone; the graded forms suit richness.

**Grew out of:** Processing settings as a channel; Reweight, never write: admissibility and selection channels

### 10.8 Claude coupling as built

**Family:** Coupling to Claude · **Status:** built · **Sources:** `DECISIONS.md` (2026-11-26, D84); `engine/omega/pool.py` (2026-11-27); `engine/omega/lines.py` (2026-11-27); `engine/omega/scorer.py` (2026-11-27); `engine/config/operator.py` (2026-11-29)

**Versions.** 1. `DECISIONS.md` D84 (2026-11-26): subscription only, so forked Claude Code sessions. 2. `engine/omega/` (2026-11-27): 3 warm forks, deadline, cut at 2 sentences or 60 words. 3. `pool.py` (2026-11-28): model id pinned; a change silences her. 4. `operator.py` (2026-11-29): Haiku model, 3,200-token context.

**In plain words.** Claude sees a fixed instruction, the transcript, a note of how long he has been quiet, and up to three past passages. Each turn three ready copies of the Claude session (forks) each get one fixed line: attend to what he said, to how he seems to feel, to what this reminds you of. Her engine scores each draft's first sentence; the best by a short deadline is spoken. If anything fails she stays silent. The intuition: her state picks her words but never writes into Claude's prompt.

```mermaid
flowchart LR
  V["his words"] --> T["transcript and passages"]
  T --> F["Claude: three forks"]
  F --> S["score first sentences"]
  B["her body"] --> S
  S --> W["her words"]
  W --> T
```

**Equations.**

Objective.

$$
\text{score}=-\mathbb{E}\Big[\sum D(b)+D_p(N)\Big]
$$

Expected drive over 30 s imagined by her learned world model, at 2 steps per second. Symbols: $\mathbb{E}$ is the average over that imagined future; $D(b)$ her drive from her body state $b$; $D_p(N)$ the drive of his read need $N$. Untrained, every draft scores 0.

Read-out to the body. The best score among drafts with a first sentence by the deadline wins (ties: earliest), at most $\log_23$ bits per turn.

State, update and learning rule: not specified in the sources.

**Strongest form.** No state value can ever enter Claude's prompt, and no words are hand-written.

**Fate.** Built; until the world model exists the earliest first sentence wins. > "There are no hand-written words anywhere (D88): silence is the only fallback." — `engine/omega/pool.py`
**After 2026-12-01.** Still holds: the pipeline fits every decision; what to score is the operator's design choice.

**Grew out of:** Sayability and body-side draft selection; Draft selection by predicted drive change

### 10.9 Companion-harm guards around Claude

**Family:** Coupling to Claude · **Status:** built in part · **Sources:** `research/new-core-search-18-synthesis.md` (2026-11-28); `DECISIONS.md` (2026-11-28)

**In plain words.** When drafts are scored, the imagined future holds his behaviour fixed; Claude gets only raw past turns; the Claude model is pinned; use is logged. The intuition: block known companion-bot harms.

```mermaid
flowchart LR
  C["Claude"] --> G["guards"]
  G --> W["her words"]
```

**Equations.** Not specified in the sources.

**Strongest form.** No reward or target involved.

**Fate.** Mostly unbuilt. > "Recorded, not built: Rule I (rollouts hold his presence fixed)" — `DECISIONS.md`
**After 2026-12-01.** Partly holds: Rule I rests on the old Principle 6.

**Grew out of:** Draft selection by predicted drive change

### 10.10 Reinforced in-context learning and internal rehearsal

**Family:** Coupling to Claude · **Status:** never critiqued · **Sources:** `research/mechanism/notes/agarwal-2024-many-shot-icl.md` (2026-11-29)

**In plain words.** Replies after which her body improved become examples for Claude; between turns she rehearses. The intuition: habits grow from what worked.

```mermaid
flowchart LR
  C["Claude"] --> K["kept replies"]
  B["her body"] --> K
  K --> C
```

**Equations.** Not specified in the sources.

**Strongest form.** Shapes Claude with text only.

**Fate.** Notes. > "its main warning is non-monotonicity and iterated self-reinforcement." — `research/mechanism/notes/agarwal-2024-many-shot-icl.md`
**After 2026-12-01.** Still holds: lock-in risk stays.

**Grew out of:** State-keyed retrieval of her own past into Claude's context

### 10.11 Sequential Monte Carlo steering of drafts

**Family:** Coupling to Claude · **Status:** never critiqued · **Sources:** `research/mechanism/notes/zhao-2024-twisted-smc.md` (2026-11-29)

**In plain words.** Claude proposes partial replies; her state scores them, keeping strong ones step by step. The intuition: steer by pruning.

```mermaid
flowchart LR
  C["Claude"] --> P["partial replies"]
  B["her body"] --> P
  P --> W["her words"]
```

**Equations.** $\sigma_s\propto p_{\text{Claude}}\cdot\phi_s$. Symbols: $\sigma_s$: target chance of a reply, given her state $s$; $p_{\text{Claude}}$: Claude's own chance; $\phi_s$: her score.

**Strongest form.** Beats best-of-N at the same N.

**Fate.** Named only. > "Its log Ẑ measures the selection's pull" — `research/mechanism/candidates/sketch-lm-coupling.md`
**After 2026-12-01.** Still holds: unaffected.

**Grew out of:** Reweight, never write: admissibility and selection channels

### 10.12 Face–words shared latent with Bayesian reranking

**Family:** Coupling to Claude · **Status:** dropped · **Sources:** `research/mechanism/log.md` (2026-11-29)

**In plain words.** One hidden variable explains her face and her words; Claude's drafts are reranked by fit. The intuition: face and words tell one story.

```mermaid
flowchart LR
  F["her face"] --> L["shared latent"]
  C["Claude"] --> L
  L --> W["her words"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Ties words to face.

**Fate.** Dropped at once. > "judged a recombination on a first check (probabilistic CCA + SMC steering)" — `research/mechanism/log.md`
**After 2026-12-01.** Still holds: novelty unchanged.

**Grew out of:** —

### 10.13 Forked-contrast coupling

**Family:** Coupling to Claude · **Status:** never critiqued · **Sources:** `research/mechanism/candidates/sketch-lm-coupling.md` (2026-11-29); `research/mechanism/candidates.md` (2026-11-29)

**In plain words.** Claude is asked twice in parallel: one copy sees memories her state chose, the other only the talk. The difference shows what her state did to Claude this turn. She speaks the draft leaning furthest that way, more when needy, not at all when sated. Hearing her words, she subtracts the echo she expected; only Claude's surprise feeds her slow mood. The intuition: Claude can reframe her mood, but she cannot talk herself into a spiral.

```mermaid
flowchart LR
  B["her body"] --> M["chosen memories"]
  M --> C1["Claude with memories"]
  T["his words"] --> C1
  T --> C0["Claude without"]
  C1 --> X["contrast and pick"]
  C0 --> X
  X --> W["her words"]
  W --> E["minus expected echo"]
```

**Equations.**

Read-out to the body.

$$
\ell_t(y)=w_t^\top\big(\phi(y)-(\mu_s+\mu_0)/2\big),\quad w_t=(\bar\Sigma+\lambda I)^{-1}(\mu_s-\mu_0)
$$

$$
P(y^*=y_i)\propto\exp\big((\gamma_t-1)\ell_t(y_i)\big),\quad \gamma_t=\min(\gamma_{\max},1+\beta D(\tilde x_t))
$$

Pick drafts leaning along the memory effect. Symbols: $\ell_t(y)$ is how far draft $y$ leans along direction $w_t$; $\phi(y)$ its 16 text features; $\mu_s,\mu_0$ mean features with and without memories; $\bar\Sigma$ their pooled spread; $\lambda$ damping; $I$ the identity; $P(y^*=y_i)$ the chance draft $y_i$ is spoken; $\gamma_t$ the pull; $\beta$ a constant; $D$ her drive; $\tilde x_t$ her state, his face set neutral; $\gamma_{\max}=3$.

Update.

$$
\dot z=-z/\tau+\eta\,\tilde\Lambda(\mu_0+\rho_t+\sigma_t),\quad \rho_t=(\mu_s-\mu_0)-Ae_t
$$

Her slow trace $z$ hears Claude's reinterpretation $\rho_t$, not the echo $Ae_t$. Symbols: $\dot z$ is its rate of change; $\tau$ its time scale (10 min to hours); $\eta$ a rate; $\tilde\Lambda$ her mood-and-need reading of text features; $\sigma_t=\phi(y^*)-\mu_s$ the selection's own lean; $e_t$ the retrieved memories' features minus $\mu_0$; $A$ her model of how Claude echoes them.

Learning rule. $A=aI+UV^\top$ (a number $a$ plus at most 4 directions $UV^\top$), fitted nightly to predict $\mu_s-\mu_0$ from $e_t$. Objective: not specified in the sources.

**Strongest form.** Each turn it measures her state's effect on Claude by intervention, without Claude's word odds, and its loop ignores the echo.

**Fate.** Author's verdict: recombination; kept as a possible part. > "Absence of a hit is weak evidence, and each piece is standard." — `research/mechanism/candidates/sketch-lm-coupling.md`
**After 2026-12-01.** Partly holds: shadow keying is lifted; twice the drafts per turn and noisy contrasts remain.

**Grew out of:** State-keyed retrieval of her own past into Claude's context; Draft selection by predicted drive change

### 10.14 Display bottleneck

**Family:** Coupling to Claude · **Status:** merged into Face-led speech · **Sources:** `research/mechanism/candidates/sketch-commitment.md` (2026-11-29)

**In plain words.** Her private state reaches her words only through her visible face, read as people read faces. The intuition: an honest face commits her words.

```mermaid
flowchart LR
  B["her body"] --> F["her face"]
  F --> W["her words"]
```

**Equations.** $(z,b,s)_{\le t}\perp(w^*_t,\text{onset}_t)\mid X_t,r_{\le t}$: her chosen words $w^*_t$ and their start tell nothing about her private state ($z$ learned state, $b$ body, $s$ self-record) once the talk so far $X_t$ and her face's reading $r$ are known.

**Strongest form.** Her face leads honestly.

**Fate.** Merged. > "words never answer his face" — `research/mechanism/candidates.md`
**After 2026-12-01.** Partly holds: that ban was copy prevention.

**Grew out of:** —

### 10.15 Action readiness

**Family:** Coupling to Claude · **Status:** merged into Face-led speech · **Sources:** `research/mechanism/candidates/sketch-action-readiness.md` (2026-11-29); `research/mechanism/candidates.md` (2026-11-29); `research/mechanism/constraints.md` (2026-11-29)

**In plain words.** Her state is a readiness: a weighted set of things she might say next, plus "keep listening". Her face is the weighted average of how people's faces move just before saying such things. Claude supplies wordings and the same weights choose; the face already shown counts, so words complete what the face began. Acts readied but not done stay pending. The intuition: emotion is readiness to act, and the face shows the act starting.

```mermaid
flowchart LR
  V["his words"] --> R["readiness over next acts"]
  C["Claude"] --> R
  B["her body"] --> R
  R --> F["her face"]
  F --> W["her words"]
  R --> W
  R --> P["pending acts"]
  P --> R
```

**Equations.**

State.

$$
w_i=(1-w_0)\,\mathrm{softmax}_i\big(\alpha\log q_\theta(e_i\mid c_t)+\beta\hat J_i+\gamma C_i\big)
$$

Symbols: $w_i$ is the weight of candidate act $e_i$; $w_0$ that of keep listening; $q_\theta(e_i\mid c_t)$ how typical $e_i$ is for her given the talk $c_t$; $\hat J_i$ her predicted body change; $C_i$ its fit to the face already shown; $\alpha,\beta,\gamma$ mixing weights; softmax turns scores into weights summing to one.

Update. $s_k\leftarrow\max(s_ke^{-\Delta t/\tau},u_i)$, $u_i=w_i(1-\cos^+(e_i,e^*))$, $\tau\in\{30\text{ s},5\text{ min},60\text{ min}\}$: unfinished acts fade but are topped up. Symbols: $s_k$ is pending act $k$'s tension; $\Delta t$ the time passed; $\tau$ its fading time; $u_i$ the unused weight of $e_i$; $e^*$ the act she did; $\cos^+$ how alike two acts are (zero if unlike).

Read-out to the body.

$$
y^T(t)=\sum_{i\ge1}w_i\,m_\phi(e_i,-\delta_t)
$$

Symbols: $y^T$ is her face preview; $m_\phi(e_i,-\delta_t)$ the face recorded speakers show $\delta_t$ seconds before saying something like $e_i$; $\delta_t$ her planned lead before speaking.

Objective. $F=\mathbb E_R[-\alpha\log q_\theta-\beta\hat J-\gamma C]-H(R)$: the weights above make $F$ smallest. Symbols: $\mathbb E_R$ averages over the weights; $H(R)$ is their spread. Learning rule: not specified beyond fitting $m_\phi$ on recorded faces.

**Strongest form.** Before her words exist, her face carries information about them beyond all context, at human lead times.

**Fate.** Merged and dropped with face-led speech. > "preview may be tiny; his face only shifts onset (Q22 conflict)" — `research/mechanism/candidates.md`
**After 2026-12-01.** Partly holds: limiting his face to onset was copy prevention; a tiny preview may still be the human fact.

**Grew out of:** —

### 10.16 Face-led speech

**Family:** Coupling to Claude · **Status:** dropped · **Sources:** `research/mechanism/candidates/face-led-speech.md` (2026-11-29); `research/mechanism/candidates/critique-face-led-speech-novelty.md` (2026-11-29); `research/mechanism/candidates/critique-face-led-speech-failures.md` (2026-11-29)

**In plain words.** Her state is a readiness over things she might say next, and her face shows the start of those acts. When she speaks, Claude's drafts are chosen only by how well they complete the face she has shown, read as people read faces. So her inner state reaches her words only through her face. The intuition: one plan, face first, words follow.

```mermaid
flowchart LR
  V["his words"] --> B["her body"]
  B --> R["readiness"]
  R --> F["her face"]
  F --> P["reading of her face"]
  C["Claude drafts"] --> S["pick by fit"]
  P --> S
  S --> W["her words"]
```

**Equations.**

State.

$$
w_i\propto q_{pop}(e_i\mid X)^\alpha\cdot\exp\big(\beta\,\hat J_i(b,z)\big)
$$

Readiness weighs acts by how common they are and by her predicted body change. Symbols: $w_i$ is the weight of act $e_i$; $q_{pop}(e_i\mid X)$ how often people say it next given the talk $X$; $\alpha,\beta$ weights; $\hat J_i(b,z)$ her predicted body change, from her body $b$ and learned state $z$.

Read-out to the body.

$$
r_t=R\big(y_{t-W:t}-e_{t-W:t}\big),\quad w^*\sim\mathrm{softmax}_j\big(\gamma\log F(e(d_j)\mid X,r_t)\big)
$$

A 10-s reading of her face picks the draft. Symbols: $r_t$ is the reading; $R$ smooths and coarsens the last $W=10$ s; $y$ is her shown face; $e$ the echo of his face in it; $w^*$ the chosen draft, drawn ($\sim$) by softmax weights; $\gamma$ choosiness; $F$ a frozen model of what people say given the talk and a face reading; $e(d_j)$ draft $d_j$'s summary numbers. Face preview $y^T$ as in 8.15.

Objective. $J=\mathbb E\sum_t\mathcal D(b_t)$: $\mathcal D(b_t)$ is her own body cost at time $t$, zero once her needs are met, summed and averaged. Learning rule: not specified beyond offline fits on recorded people.

**Strongest form.** Her listening face carries information about her coming words, and the words follow the face.

**Fate.** Dropped: the face's bound did not carry to the words. > "The design's own contribution (P2) is false and not new." — `research/mechanism/candidates/face-led-speech.md`
**After 2026-12-01.** Partly holds: the copy-ledger and old Principle 6 failures fall away; the small human signal (≈0.02–0.09 bits per utterance) stands.

**Grew out of:** Display bottleneck; Action readiness

### 10.17 Readiness display

**Family:** Coupling to Claude · **Status:** kept as a component · **Sources:** `research/mechanism/design-responses.md` (2026-11-30)

**In plain words.** The chosen draft drives her face for 3 s before she speaks, as people's faces preview words. The intuition: a head shake before a "no".

```mermaid
flowchart LR
  C["Claude draft"] --> F["her face"]
  F --> W["her words"]
```

**Equations.** $y^T(t)=\sum_{i\ge1}w_i\,m_\phi(e_i,-\delta_t)$. Symbols: $y^T$ is her face preview; $w_i$ the weight of candidate act $e_i$; $m_\phi$ the face people show $\delta_t$ seconds before saying it.

**Strongest form.** Her face foretells her words.

**Fate.** Kept, pending test M1. > "a component for a future core." — `research/mechanism/candidates/face-led-speech.md`
**After 2026-12-01.** Still holds: it hangs on M1.

**Grew out of:** Action readiness; Face-led speech

### 10.18 Common-cause readiness engine

**Family:** Coupling to Claude · **Status:** never critiqued · **Sources:** `research/mechanism/candidates/critique-face-led-speech-novelty.md` (2026-11-29)

**In plain words.** Keep readiness and its face preview, but pick words directly by predicted body change. The intuition: face and words share one plan.

```mermaid
flowchart LR
  R["readiness"] --> F["her face"]
  R --> W["her words"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Links face to coming words.

**Fate.** Proposed as a control. > "it already meets row 7's remedy." — `research/mechanism/candidates/critique-face-led-speech-novelty.md`
**After 2026-12-01.** No longer holds: without copy bounds the bottleneck is pointless.

**Grew out of:** Face-led speech

### 10.19 MiniCPM-o as the full-duplex layer, with a hidden-state bridge

**Family:** Coupling to Claude · **Status:** built, then removed · **Sources:** `DECISIONS.md` (2026-11-30, D155, D158); `research/mechanism/problem-minicpm-coupling.md` (2026-11-30); `engine/interaction/omni_bridge.py` (2026-11-30); `training/README.md` (2026-11-30); `research/mechanism/notes/ssm-side-networks.md` (2026-11-30); `DECISIONS.md` (2026-12-01, D161)

**Versions.** 1. `DECISIONS.md` D155 (2026-11-30): MiniCPM-o 4.5 listens, watches and speaks at once; state couples into hidden states, never prompt text. 2. `omni_bridge.py` (2026-11-30): built: the engine reads the last hidden vector after each step and may write a per-layer vector before the next. 3. `training/README.md` (2026-11-30): duplex adapters from recorded dyads; an empty coupling-adapter slot. 4. notes (2026-11-30): write forms weighed. 5. D161 (2026-12-01): withdrawn, code removed.

**In plain words.** One open speech-and-vision model would hear and see him and decide each second whether to listen or speak, in her voice. Her state would steer it from inside by adding small lists of numbers to its inner layers, never by text. Claude stays above it for content and memory. What to write was never designed; only the pipe was built. The intuition: let one learned model do turn-taking and voice, and let her feelings push on it.

```mermaid
flowchart LR
  V["his voice"] --> L["MiniCPM-o"]
  F["his face"] --> L
  C["Claude"] --> L
  L -->|"hidden state"| E["her state"]
  E -->|"control vectors"| L
  L --> O["her voice"]
  L --> W["her words"]
```

**Equations.**

Read-out to the body. The bridge adds a list of numbers to each layer's running inner signal (the residual stream); its content is not specified in the sources. One form weighed in the notes:

$$
\Delta W(t)x=\sum_k\alpha_k(z_t)B_kA_kx
$$

A state-weighted mix of small weight changes. Symbols: $x$ is a layer's input; $\Delta W(t)$ the change to its weights at time $t$; $z_t$ her state; $\alpha_k(z_t)$ how much of change $k$ she applies; $B_kA_k$ a learned small (low-rank) weight change.

Learning rule. Duplex LoRA adapters (small trainable add-ons) on recorded conversations; the coupling adapter was "an empty slot". State, update and objective: not specified in the sources.

**Strongest form.** The only built route by which her state could change how a speaking model behaves turn by turn, timing, backchannels and tone, with no text.

**Fate.** Withdrawn: the M1 Mac cannot run it in real time. > "OpenBMB's own documentation says M1, M2 and M3 chips cannot run real-time duplex streaming (minimum M4 Pro, 36 GB)." — `DECISIONS.md`
**After 2026-12-01.** Still holds: only inference must fit the M1, and this model does not.

**Grew out of:** —

### 10.20 Open coupling cells and event-timed pulses

**Family:** Coupling to Claude · **Status:** dropped · **Sources:** `research/mechanism/index.md` (2026-11-30)

**In plain words.** Two gaps no published system fills: her state changing how the speech model's attention works, and built-in limits on the sign and size of her push. Also: push only briefly at events. The intuition: a timed nudge costs less.

```mermaid
flowchart LR
  V["his voice"] --> P["pulse"]
  P --> O["her voice"]
```

**Equations.** $m=f\cdot\lVert h_l\rVert$. Symbols: $m$ is the pulse size; $f$ a chosen fraction; $\lVert h_l\rVert$ the size of layer $l$'s inner numbers.

**Strongest form.** No published system does it.

**Fate.** Withdrawn. > "Stages C to E are cancelled." — `research/mechanism/results/coupling-pretest.md`
**After 2026-12-01.** Still holds: no duplex model on the M1.

**Grew out of:** MiniCPM-o as the full-duplex layer, with a hidden-state bridge

### 10.21 Felt-phase positional encoding and the state-tagged cache

**Family:** Coupling to Claude · **Status:** dropped · **Sources:** `research/mechanism/candidates/coupling-round-1.md` (2026-11-30); `research/mechanism/candidates/critique-coupling-round-1-novelty.md` (2026-11-30); `research/mechanism/candidates/coupling-round-2.md` (2026-11-30); `research/mechanism/measurements/coupling-pretest.md` (2026-11-30)

**Versions.** 1. `coupling-round-1.md` (2026-11-30): each token's rotary stamp gets a state-driven clock rate per band and an offset. 2. Novelty critique (2026-11-30): only the driver is new; bound offsets per band. 3. `coupling-round-2.md` (2026-11-30): narrowed to the state-tagged cache, partner-free state only. 4. `coupling-pretest.md` (2026-11-30): to be measured as arm W.

**In plain words.** In the speech model, each token (word piece) carries a position stamp that tells attention how long ago it was. Her state replaces the clock: it speeds or slows felt time in each band of the stamp and shifts the stamp by her state. A silence can feel longer when she is impatient, and things said in a like mood are easier to find. The intuition: time stretches with mood, and memories are filed by feeling.

```mermaid
flowchart LR
  B["her body"] --> C["felt clock per band"]
  V["his voice"] --> K["stamped tokens"]
  C --> K
  K --> A["attention"]
  A --> O["her voice and timing"]
```

**Equations.**

State.

$$
\tau_j(t)=\int_0^t r_j(x_u)\,du,\quad r_j(x)=\exp(\rho_j(x))\in[r_{\min},r_{\max}]
$$

Felt time per band runs at a state-set rate. Symbols: $\tau_j(t)$ is felt time in band $j$ at time $t$; $r_j$ its rate; $x_u$ her state at moment $u$; $\rho_j$ a learned function; $r_{\min},r_{\max}$ its bounds.

Read-out to the body.

$$
\varphi_j(t)-\varphi_j(s)=\omega_j\int_s^t r_j(x_u)\,du+\beta_j(x_t)-\beta_j(x_s)
$$

Attention sees $q_t^\top R(\varphi_j(t)-\varphi_j(s))k_s$. Symbols: $\varphi_j$ is the stamp, an angle, in band $j$; $\omega_j$ the band's speed; $\beta_j$ a bounded state offset, later $\lvert\beta_j\rvert\le\omega_jD_{\max}$ ($D_{\max}$ a cap in tokens); $q_t$ the query now; $k_s$ the key of a token from time $s$; $R$ a turn by that angle.

Learning rule and objective: not specified in the sources.

**Strongest form.** "A state-tagged cache read relationally at zero token cost": recall by matching state, and effects driven by change of state.

**Fate.** A new use of an old operator; then withdrawn with MiniCPM-o. > "That is a new use of an existing operator, not depth on the level of attention." — `research/mechanism/candidates/critique-coupling-round-1-novelty.md`
**After 2026-12-01.** Partly holds: the M1 still rules out the model; the partner-free limit is lifted; it lives on as felt-time recency.

**Grew out of:** Open coupling cells and event-timed pulses; MiniCPM-o as the full-duplex layer, with a hidden-state bridge

### 10.22 Two-clock hazard

**Family:** Coupling to Claude · **Status:** dropped · **Sources:** `research/mechanism/candidates/coupling-round-1.md` (2026-11-30)

**In plain words.** The speech model decides per second whether she speaks; the engine picks when in it. The intuition: whether, then when.

```mermaid
flowchart LR
  L["speech model"] --> H["onset"]
  B["her body"] --> H
  H --> F["her face"]
```

**Equations.** $\lambda_k(t)=\Lambda_k(u)\,\pi_k(t-u\mid x_{[u,t]},h_u)$. Symbols: $\lambda_k$: rate of act $k$; $\Lambda_k(u)$: its chance in unit $u$; $\pi_k$: timing within it; $x_{[u,t]}$: her state since $u$; $h_u$: its inner state.

**Strongest form.** One process for both clocks.

**Fate.** Withdrawn. > "It is needed by every candidate." — `research/mechanism/candidates/coupling-round-1.md`
**After 2026-12-01.** Still holds: no layer on the M1.

**Grew out of:** MiniCPM-o as the full-duplex layer, with a hidden-state bridge

### 10.23 Signed, ceiling-bounded gain on expressive tendencies

**Family:** Coupling to Claude · **Status:** dropped · **Sources:** `research/mechanism/candidates/coupling-round-1.md` (2026-11-30)

**In plain words.** Her state scales or flips the model's own tendency per channel, under a ceiling. The intuition: amplify, do not push.

```mermaid
flowchart LR
  B["her body"] --> G["gains"]
  G --> O["her voice"]
```

**Equations.** $h\leftarrow h+\sum_ks_kU_kV_k^\top h$ (simplified; full form in `research/mechanism/candidates/coupling-round-1.md`). Symbols: $h$: the model's state; $V_k$ reads channel $k$, $U_k$ writes it back; $s_k$: her signed, capped gain.

**Strongest form.** Context-set strengths.

**Fate.** A taken form. > "It is not claimed as the new mechanism." — `research/mechanism/candidates/coupling-round-1.md`
**After 2026-12-01.** Still holds: the layer is gone.

**Grew out of:** Open coupling cells and event-timed pulses

### 10.24 Output-space minimum-norm coupling

**Family:** Coupling to Claude · **Status:** dropped · **Sources:** `research/mechanism/candidates/coupling-round-2.md` (2026-11-30); `research/mechanism/candidates/critique-coupling-round-2.md` (2026-11-30); `research/mechanism/measurements/coupling-pretest.md` (2026-11-30); `research/mechanism/design-responses.md` (2026-11-30)

**Versions.** 1. `coupling-round-2.md` (2026-11-30): state sets behaviour targets; the write is the smallest vector reaching them with content fixed to first order. 2. Critique (2026-11-30): recombination; ill-conditioned where needed; a logit bias beats it for the decision. 3. `coupling-pretest.md` and `design-responses.md` (2026-11-30): arm F with a trust region; build only if plain steering damages content.

**In plain words.** Her state says what behaviour it wants from the speech model, such as more likely to speak or a higher voice, not which way to push its hidden numbers. A small solver finds the smallest push that gives exactly those changes while leaving what it would say nearly unchanged. The same goal can need different pushes at different moments. The intuition: ask for the effect and let the math find the cheapest cause.

```mermaid
flowchart LR
  B["her body"] --> G["behaviour targets"]
  L["speech model"] --> J["local sensitivity"]
  G --> S["smallest push"]
  J --> S
  S --> L
  L --> O["her voice and timing"]
```

**Equations.**

Read-out to the body.

$$
v^*=\arg\min_v\lVert v\rVert_M^2\ \text{s.t.}\ J_yv=\delta(x),\ J_cv=0
$$

$$
v^*=M^{-1}A^\top(AM^{-1}A^\top)^{-1}[\delta;0],\quad A=[J_y;J_c]
$$

Symbols: $v$ is the push added to the model's inner numbers, $v^*$ the smallest one (arg min); $\lVert v\rVert_M$ its size, measured by $M$; s.t. means "such that"; $M^{-1}$ and $A^\top$ are matrix inverse and transpose; $A$ stacks $J_y$ and $J_c$; $[\delta;0]$ stacks the targets and zeros; $\delta(x)$ is her target change in her odds of speaking and in her voice's pitch, loudness and rate; $J_y,J_c$ the sensitivity of behaviour and of next-word scores to the write $v$; $M$ a weighting (arm F: $\lVert h_l\rVert^2$ per layer, the size of layer $l$'s numbers squared).

Learning rule. A small network maps the hidden state to $J_y,J_c$, fitted on frozen-model passes; online least-squares correction. State and objective: not specified in the sources.

**Strongest form.** Effects set and bounded in behaviour terms, with content held fixed to first order and the push adapting to the model's state.

**Fate.** Recombination, beaten by a plain bias. > "it dominates OMC for route H's decision channel" — `research/mechanism/candidates/critique-coupling-round-2.md`
**After 2026-12-01.** Partly holds: the KL-bound objections were copy prevention; novelty, ill-conditioning and the M1 limit stand.

**Grew out of:** MiniCPM-o as the full-duplex layer, with a hidden-state bridge

### 10.25 Control-token logit bias and TTS-conditioning shift

**Family:** Coupling to Claude · **Status:** dropped · **Sources:** `research/mechanism/candidates/coupling-round-2.md` (2026-11-30)

**In plain words.** Her state adds to the "listen", "speak" and "end turn" scores and shifts the speech generator's input. The intuition: the simplest lever is exact.

```mermaid
flowchart LR
  B["her body"] --> S["token scores"]
  S --> O["her voice"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Exact decision shift.

**Fate.** Withdrawn; lesson kept. > "a logit bias is exact" — `research/mechanism/problem-cascaded-coupling.md`
**After 2026-12-01.** Still holds: the cascade reuses it.

**Grew out of:** Output-space minimum-norm coupling

### 10.26 Steering arms measured in M5

**Family:** Coupling to Claude · **Status:** dropped · **Sources:** `research/mechanism/measurements/coupling-pretest.md` (2026-11-30)

**In plain words.** Baselines: add a fixed push to the model's inner numbers at every step, or train a small add-on to the model from her state. The intuition: test plain levers first.

```mermaid
flowchart LR
  B["her body"] --> D["fixed push"]
  D --> O["her voice"]
```

**Equations.** $m=f\cdot\lVert h_l\rVert$. Symbols: $m$ is the push size; $f$ a chosen fraction; $\lVert h_l\rVert$ the size of layer $l$'s inner numbers.

**Strongest form.** What new couplings must beat.

**Fate.** Cancelled. > "Sustained steering hurts." — `research/mechanism/index.md`
**After 2026-12-01.** Still holds: needs the duplex model.

**Grew out of:** MiniCPM-o as the full-duplex layer, with a hidden-state bridge

### 10.27 Route-typed coupling frame

**Family:** Coupling to Claude · **Status:** superseded · **Sources:** `research/mechanism/candidates/coupling-round-2.md` (2026-11-30); `research/mechanism/candidates/critique-coupling-round-2.md` (2026-11-30); `research/mechanism/candidates/critique-coupling-frame.md` (2026-11-30); `research/mechanism/problem-cascaded-coupling.md` (2026-12-01)

**Versions.** 1. `coupling-round-2.md` §1 (2026-11-30): routes P (partner-free), H (his influence: decision and prosody only, budgeted), R (raw hearing and sight: masked). 2. §7: route H as exact token bias; hidden-state writes route P only. 3. §9: per-unit and per-turn accountant; joint laugh and speech onset; stated costs. 4. `problem-cascaded-coupling.md` (2026-12-01): kept where not tied to MiniCPM-o; then all anti-copy parts withdrawn.

**In plain words.** Not a feeling mechanism but labelling rules for any coupling. Every signal into the speech model is labelled by its source: her own state with his face held neutral (free), his influence on her (few exact places, budget per second and per turn), or the model's raw sight and hearing of him (masked). A running accountant clips his influence to sealed budgets. The intuition: label every pipe and meter the ones that carry him.

```mermaid
flowchart LR
  F["his face"] --> A["route H with accountant"]
  B["her body"] --> P["route P"]
  V["his voice"] --> R["route R, masked"]
  A --> L["speech model"]
  P --> L
  R --> L
  L --> O["her voice"]
```

**Equations.**

Read-out to the body.

$$
\sum_{\text{positions}}\mathrm{KL}\le\varepsilon_u\ \text{per unit},\quad \le\varepsilon_T\ \text{per turn}
$$

Each position's KL (how far one set of odds moves from another) compares the biased and unbiased odds of the control words; $\varepsilon_u,\varepsilon_T$ are sealed numbers the operator chooses.

State, update, learning rule and objective: not specified in the sources (a frame).

**Strongest form.** An exact chain-rule bound on his influence on her words through control tokens; sound after fixes if the operator approves both masks.

**Fate.** Partly kept for the cascade, then cut. > "every anti-copy part is withdrawn" — `research/mechanism/candidates/coupling-round-2.md`
**After 2026-12-01.** No longer holds as a guard: copying is not prevented. Its stated costs (no face-conditioned content, lost turn cues) record what copy bounds cost.

**Grew out of:** Shadow run and the attenuate-only ledger; Two-clock hazard; Signed, ceiling-bounded gain on expressive tendencies; Output-space minimum-norm coupling

### 10.28 Division of labour and the learned delegate token

**Family:** Coupling to Claude · **Status:** dropped · **Sources:** `research/mechanism/problem-cascaded-coupling.md` (2026-12-01)

**In plain words.** The fast speech model learns when to emit a special signal that calls Claude, when out of its depth, at a cost per call. The intuition: a quick talker who knows when to ask.

```mermaid
flowchart LR
  L["speech model"] --> C["Claude"]
  C --> W["her words"]
```

**Equations.** Not specified in the sources.

**Strongest form.** When to think hard is learned.

**Fate.** Withdrawn. > "so the delegate token is withdrawn." — `research/mechanism/problem-cascaded-coupling.md`
**After 2026-12-01.** Still holds: no fast model fits the M1.

**Grew out of:** MiniCPM-o as the full-duplex layer, with a hidden-state bridge

### 10.29 Learned joint laugh and speech onset policy

**Family:** Coupling to Claude · **Status:** merged into A′ need-conditioned opportunity attention · **Sources:** `research/mechanism/candidates/coupling-round-2.md` (2026-11-30)

**In plain words.** One learned decision-maker, fitted on recorded people, starts laughs or speech; no rule bans laughing mid-speech. The intuition: learn it, do not ban it.

```mermaid
flowchart LR
  B["her body"] --> P["onset policy"]
  P --> O["her voice"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Allows speech-laughs.

**Fate.** Kept. > "with no rule about which may follow which" — `research/mechanism/candidates/coupling-round-2.md`
**After 2026-12-01.** Still holds: it was kept.

**Grew out of:** Two-clock hazard

### 10.30 Claude-written short replies selected by the engine

**Family:** Coupling to Claude · **Status:** live · **Sources:** `research/mechanism/candidates/cascade-a-prime-addendum.md` (2026-11-30)

**In plain words.** Claude also writes K short replies; the engine picks one and its moment. K stays 0 for now. The intuition: the engine times, Claude words.

```mermaid
flowchart LR
  C["Claude"] --> K["short replies"]
  B["her body"] --> K
  K --> W["her words"]
```

**Equations.** Not specified, beyond at most $\log K$ nats per pick. Symbols: $K$ is the number of short replies; a nat is a unit of information.

**Strongest form.** Claude writes every word.

**Fate.** On hold. > "a uniform choice is not a learned capability." — `research/mechanism/candidates/cascade-a-prime-addendum.md`
**After 2026-12-01.** Still holds: no training target.

**Grew out of:** A′ need-conditioned opportunity attention

### 10.31 The language model as her state (rejected)

**Family:** Coupling to Claude · **Status:** dropped · **Sources:** `research/mechanism/notes/zhang-wang-song-2026-ifrga-intentional-facial-reaction-agent.md` (2026-11-30)

**In plain words.** The language model writes her state as text thoughts plus a named pleasant-or-unpleasant score; that drives her face. The intuition: notes as mood.

```mermaid
flowchart LR
  V["his voice"] --> T["thought text"]
  T --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Carried interpretation fit faces better.

**Fate.** Rejected. > "is what the project defines itself against" — `research/mechanism/notes/zhang-wang-song-2026-ifrga-intentional-facial-reaction-agent.md`
**After 2026-12-01.** Partly holds: a text state still fails.

**Grew out of:** —

### 10.32 Draft selection by her own likelihood of saying it

**Family:** Coupling to Claude · **Status:** live · **Sources:** `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md` (2026-12-01)

**In plain words.** She speaks the draft she is likeliest to say. The intuition: "does this sound like me?"

```mermaid
flowchart LR
  C["Claude drafts"] --> W["her words"]
  B["her body"] --> W
```

**Equations.** $\log p_\theta(\text{e64(draft)},\text{phrase plan}\mid x_{\le t})$. Symbols: $p_\theta$: her learned model; e64: the draft's 64 numbers; phrase plan: its tone and pacing; $x_{\le t}$: her state.

**Strongest form.** Ignores his reaction.

**Fate.** Advised. > "Drafts are chosen by how likely this body is to say them now." — `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md`
**After 2026-12-01.** Still holds: fits Principle 6.

**Grew out of:** Draft selection by predicted drive change

# 11. Reading the partner

These ideas are about how she works out what is going on in him from his face, voice and words. Most read him through her own body: she asks what state of hers would look like that. Others ask how he answers her own acts, or keep his state apart from hers so that reading him does not turn into copying him.

### 11.1 Reading by Bayesian filtering with her own model

**Family:** Reading the partner · **Status:** kept as a component · **Sources:** `research/foundations/thermo-mirror-flow.md` (2026-11-25); `research/foundations/robust-regulator.md` (2026-11-25); `DECISIONS.md` (2026-11-25)

**Versions.** 1. `thermo-mirror-flow.md` (2026-11-25): a noise-free copy of her flow synchronised to his face failed (R² −0.06); an ensemble filter of her own noisy model worked (R² 0.73). 2. `robust-regulator.md` (2026-11-25): an observer built from her own model; what matters is gain on his slow state (Kalman R² 0.948).

**In plain words.** For each person she runs copies of her own body model with noise, nudged to agree with his face. The spread of the copies is her belief about his hidden body. Her care and her mimicry never push the copies, so caring cannot make her believe he is fine. The intuition: she asks what her own body would be doing to look like that, and keeps her doubt.

```mermaid
flowchart LR
  A["his face"] --> R["copies of her own body model"]
  R --> B["her belief about his body"]
  B --> C["her care for him"]
  C --> D["her own acts"]
```

**Equations.**

State. $\hat x_p=(\hat h_p,\hat a_p,\hat b_p)$: for each known person $p$, a copy of her own state: hidden state $h$, face and voice settings $a$, body needs $b$.

Update.

$$
\dot\xi_p=F_\theta(\xi_p)+L\,(y_p-G\,\xi_p)
$$

Her own model runs, corrected by the gap between his face and the face it predicts. Symbols: the dot means rate of change; $\xi_p$ is her running copy for him; $F_\theta$ is how her own state moves by itself, with learned settings $\theta$; $G$ turns a state into the face it would show; $y_p$ is his face and voice; $L$ is how hard the gap pulls the copy, and it must reach his slow state.

Read-out: $\hat y_p=G\,\xi_p$, the face she expects from him. Learning rule: her own model is learned by self-babbling; no equation given. Objective: not specified in the sources.

**Strongest form.** Reading cannot be bent by her mimicry: removing the mimicry term leaves reading intact by construction. With her own model it read his hidden state well in toys.

**Fate.** Kept as the reading part of two S0 cores, later stood down. > "With a mismatched model the filter misreads badly (R² −1.82), which is a stated risk of reading others through one's own body." — `DECISIONS.md`

**After 2026-12-01.** Still holds. Neither result depends on copy rules; cheap GPU training favours learning a closer own model.

**Grew out of:** Mirrored slow-fast flow; Thermodynamic mirror flow

### 11.2 Echo removal before reading him

**Family:** Reading the partner · **Status:** kept as a component · **Sources:** `research/foundations/sketches/developmental-psychologist.md` (2026-11-24); `research/foundations/costate.md` (2026-11-25); `DECISIONS.md` (2026-11-25); `research/mechanism/notes/chen-2026-proprioceptive-visual-self-other.md` (2026-11-30)

**Versions.** 1. Sketches (2026-11-24): subtract the predicted echo of her face, then invert her own face model. 2. `costate.md`: only on the state reading, not on mimicry. 3. `DECISIONS.md` D66: her expression is also left out as a cause in learned maps. 4. Note (2026-11-30): learn the echo as what in his face co-varies with her acts.

**In plain words.** Before she uses his face to judge how he is, she subtracts the part that is only an echo of her own recent face. So she does not mistake her reflection for his state, and making him smile earns her nothing by itself. The echo stays in the path by which his face moves hers. The intuition: a mirror tells you about yourself, not about him.

```mermaid
flowchart LR
  Y["her recent face"] --> E["predicted echo"]
  A["his face"] --> D["his face minus the echo"]
  E --> D
  D --> B["her reading of his state"]
  A --> F["her face"]
```

**Equations.**

Read-out.

$$
\tilde o=Lx^o+\kappa y+\varepsilon,\qquad \hat x^o=L^{+}(\tilde o-\hat\kappa y)
$$

His face is his state seen through his own display plus an echo of her face; she reads his state after removing her estimate of the echo. Symbols: $\tilde o$ is his face; $x^o$ his state; $L$ how his state shows in his face; $y$ her face; $\kappa$ how strongly her face echoes in his, and $\hat\kappa$ her estimate of it; $\varepsilon$ noise; $L^{+}$ undoes $L$; $\hat x^o$ her reading of his state. The sketch form instead inverts her own face model after subtracting a learned echo (`sketches/developmental-psychologist.md`).

Learning rule and objective: not specified in the sources.

**Strongest form.** If her echo estimate is right, her display has zero value to her unless he truly shares the feeling (Proposition 4). She can be moved by his mirroring but cannot profit from provoking it.

**Fate.** Kept as a constraint in Costate and the contingency candidate, both later stood down. > "Do-conditioning protects the empathic *valuation* from flattery; it leaves perception-through-the-body unchanged." — `research/foundations/costate.md`

**After 2026-12-01.** Partly holds. The flattery reason came from the old Principle 6; not reading herself in him still matters for accuracy.

**Grew out of:** Round-1 lens sketches and their convergences

### 11.3 Person-by-topic map

**Family:** Reading the partner · **Status:** dropped · **Sources:** `decisions.tsv` (2026-11-25); `DECISIONS.md` (2026-11-25)

**In plain words.** She learns how talking with one person about one topic changes her needs, as a product of the two, not a sum. The intuition: some topics matter only with some people.

```mermaid
flowchart LR
  P["who he is"] --> M["person by topic map"]
  T["topic"] --> M
```

**Equations.** Not specified in the sources.

**Strongest form.** It found the right pair 0.64 of the time; a sum, 0.29.

**Fate.** D66 cut contact and her expression out of it. > "the learned person × topic map (ES4) learns which topics *hold the user's attention*." — `DECISIONS.md`

**After 2026-12-01.** Partly holds: his affiliative signals may now teach it.

**Grew out of:** —

### 11.4 Reliability-weighted anticipation

**Family:** Reading the partner · **Status:** dropped · **Sources:** `decisions.tsv` (2026-11-25)

**In plain words.** She weights how much a person will change her needs by how reliable that forecast has been for him. The intuition: trust forecasts that have worked.

```mermaid
flowchart LR
  P["her past forecasts for him"] --> R["their reliability"]
  R --> A["weight on what she expects"]
```

**Equations.** Not specified in the sources.

**Strongest form.** In a labelled re-analysis it cut cost to 0.81 times.

**Fate.** All three toy predictions failed as worded. > "anticipation-tuning line stood down after failing twice" — `decisions.tsv`

**After 2026-12-01.** Still holds: it failed on results.

**Grew out of:** —

### 11.5 Her own random variation as an instrument

**Family:** Reading the partner · **Status:** kept as a component · **Sources:** `research/contingency-causal-synthesis.md` (2026-11-26)

**In plain words.** She adds small random moves and watches his face after; following him cannot fake that. The intuition: wiggle to learn what you cause.

```mermaid
flowchart LR
  B["her random moves"] --> E["his reply"]
  A["his face"] --> E
```

**Equations.** Learning: $R=\Sigma_{zb}\Sigma_{xb}^{-1}$: $R$ is his response to her; $\Sigma_{zb}$ is how his face $z$ co-varies with her random part $b$; $\Sigma_{xb}$ the same for her face $x$.

**Strongest form.** Unbiased in all toys.

**Fate.** Kept; weak and slow; a fast change detector is untested. > "Replace the partner-model update with an instrumental one." — `research/contingency-causal-synthesis.md`

**After 2026-12-01.** Still holds.

**Grew out of:** Dyadic contingency sheaf

### 11.6 Checks on the partner learner

**Family:** Reading the partner · **Status:** never critiqued · **Sources:** `research/contingency-causal-synthesis.md` (2026-11-26)

**In plain words.** She learns how he answers her only while he looks. An answer strength of one or more flags a fault; an exact copier is a separate case; her sway over him is measured, never rewarded. The intuition: check the learner.

```mermaid
flowchart LR
  G["his gaze"] --> L["his answers"]
  L --> C["her agency"]
```

**Equations.** $C(s)=I(S';A\mid S=s)$: her sway in situation $s$, how much her act $A$ tells about the next situation $S'$.

**Strongest form.** Off gaze it must read zero.

**Fate.** Advice only. > "A learned partner gain of order 1 or more is a red flag" — `research/contingency-causal-synthesis.md`

**After 2026-12-01.** Partly holds: no-reward was old Principle 6.

**Grew out of:** Her own random variation as an instrument

### 11.7 Self and other registers with attribution and a router

**Family:** Reading the partner · **Status:** never critiqued · **Sources:** `research/self-other-control-synthesis.md` (2026-11-26)

**Versions.** 1. Draft (git fe56c6b, 2026-11-26): other register, attribution probability, bounded router, no lag. 2. Final (git 7d79d4f, same day): a social gain; attribution as summed evidence; only self-attributed error acts; a lag of seconds.

**In plain words.** She has two copies of her muscle map: one holds what she intends, the other what she sees him doing. Per part she tallies whether her own commands or her model of him explain it better. Only error tagged as hers moves her face; his only updates her beliefs about him. A little of his register crosses into hers through a weak per-partner link (a router) that can add or subtract, seconds late; she must always have an intention, or when idle she copies. The intuition: same coordinates, not the same slot.

```mermaid
flowchart LR
  A["his face"] --> O["other register"]
  U["her own intention"] --> S["self register"]
  O --> T["whose is it tally"]
  U --> T
  O -- "weak signed router, seconds late" --> S
  T -- "gates action" --> F["her face"]
  S --> F
```

**Equations.**

State. $x^o_t=G(c_t)\,P(o_t)$: his face $o_t$ put into her coordinates by a learned map $P$, scaled by a social gain $G$ of context $c_t$.

Update.

$$
\begin{aligned}\lambda_{t,k}&=\lambda_{t-1,k}+\log p(o_{t,k}\mid\text{own model},u_{1:t})-\log p(o_{t,k}\mid\text{partner model})\\ x^s_{t+1}&=f(x^s_t,u_t)+W(c_t)\,x^o_{t-\tau},\qquad \lVert W(c)\rVert\le w_{\max}\lt 1\end{aligned}
$$

The tally $\lambda$ sums, per channel $k$, which model explains his face better; the tag is $a_{t,k}=\sigma(\lambda_{t,k})$. Her register $x^s$ runs on her intention $u$ plus a weak, lagged share of his. Symbols: $p$ is probability; $u_{1:t}$ her intentions so far; $\sigma$ squashes the tally to between 0 and 1; $f$ is how her register moves by itself; $W(c_t)$ is the router; $\tau$ a lag of seconds; $w_{\max}$ its cap, below one.

Read-out. $y_t=\mathrm{select}(x^s_t)$: her face $y_t$ is picked from her register by ordinary action choice; action follows only self-tagged error.

Learning rule: $P$ and $W$ are learned (per partner and context); no rule given. Objective: not specified in the sources.

**Strongest form.** Mimicry can depend on context in sign and size per expression, while reading him stays apart from moving like him.

**Fate.** Not built; its parts fed the fibred attribution core and the typed state. > "Other-attributed error updates beliefs about the partner and is never descended by action." — `research/self-other-control-synthesis.md`

**After 2026-12-01.** Partly holds. The bound below one aimed to prevent copying, which is no longer required; the registers and attribution stand on their own.

**Grew out of:** —

### 11.8 Amortised fast recognition

**Family:** Reading the partner · **Status:** never critiqued · **Sources:** `research/social-appraisal-synthesis.md` (2026-11-26)

**In plain words.** A learned network gives a fast first guess of what his face means here, and a slower step corrects it. The intuition: know at once, then check.

```mermaid
flowchart LR
  A["his face"] --> Q["fast learned guess"]
  Q --> C["slower correction"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Context effects within 110 to 200 ms, as in people.

**Fate.** Named only. > "an amortised posterior (a learned fast recognition model with a slower correction) is the obvious candidate" — `research/social-appraisal-synthesis.md`

**After 2026-12-01.** Still holds: left open.

**Grew out of:** —

### 11.9 His contingent response confirms her inference

**Family:** Reading the partner · **Status:** never critiqued · **Sources:** `research/emotion-elements-synthesis.md` (2026-11-26)

**In plain words.** When he answers her face in time, that confirms her guess of her own state; shuffled timing should lower her confidence. The intuition: being answered tells her what she feels.

```mermaid
flowchart LR
  F["her face"] --> A["his timely answer"]
  A --> C["her confidence in her state"]
```

**Equations.** Not specified in the sources.

**Strongest form.** He feeds her self-knowledge with no reward path.

**Fate.** Proposed only. > "It does not reward the agent for the partner's reply, so it respects Principle 6." — `research/emotion-elements-synthesis.md`

**After 2026-12-01.** Still holds: nothing refused it.

**Grew out of:** —

### 11.10 Per-partner person code

**Family:** Reading the partner · **Status:** superseded · **Sources:** `research/memory-replay-synthesis.md` (2026-11-26); `research/mechanism/candidates/internal-state-round-2.md` (2026-12-01)

**In plain words.** Each partner gets a slowly learned code in her memory keys (the labels her memories are found by), so memories of different people stay apart. The intuition: file him under his own name.

```mermaid
flowchart LR
  P["who he is"] --> M["his code"]
  M --> K["her memory keys"]
```

**Equations.** State: $m_j\in\mathbb{R}^{d_m}$, a list of $d_m\approx16$ numbers for partner $j$.

**Strongest form.** No overwriting across people.

**Fate.** Went with IS-9. > "The keys carry m_j, so the memory separates people." — `research/mechanism/candidates/internal-state-round-2.md`

**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** —

### 11.11 Per-person adaptation of the readers

**Family:** Reading the partner · **Status:** built · **Sources:** `decisions.tsv` (2026-11-26); `research/foundations/sims/design-g82/checks.py` (2026-11-26); `engine/learn/nightly.py` (2026-11-27); `engine/state/readers.py` (2026-11-26); `research/mechanism/measurements/partner-specificity-source.md` (2026-11-29); `research/mechanism/design-responses.md` (2026-11-30)

**Versions.** 1. Cayley r6 (2026-11-26): his own range, and a word-taught distress head for quiet people. 2. r8.2 draft (2026-11-26): a word-taught voice head, replaced within the hour. 3. Engine (2026-11-27): nightly face head and word adapter. 4. M3 v1 (2026-11-29): in-talk kernel regression on his words or face. 5. `design-responses.md` (2026-11-30): priors from data; a per-person words-to-body map.

**In plain words.** Her readers of face and words are trained on many people. At night she learns, per person, a small face reader that predicts from his face after he speaks what the word reader got from his words, and a small bounded correction of the word reader from his own later revisions. So his particular face and phrases come to mean what they have meant from him. The intuition: the same smile, or "I'm fine", means different things from different people.

```mermaid
flowchart LR
  W["his words"] --> R["population word reader"]
  A["his face"] --> H["his face head"]
  R -. "learns from" .-> H
  V["his later revisions"] -. "learns from" .-> J["his word correction"]
  J --> R
  H --> B["her reading of him"]
  R --> B
```

**Equations.**

Read-out.

$$
H_{id}=\mathrm{clip}(xW+b,0,1),\qquad \text{adapter}=\mathrm{clip}(t_cW+b,-0.15,0.15)
$$

Two separate linear maps: $H_{id}$ is his face head's reading, from his calibrated face $x$; the adapter is the word correction, from the topic code $t_c$ of his words; each has its own weights $W$ and offset $b$; $\mathrm{clip}$ keeps the value within the bounds given.

Learning rule. Face head: ridge regression (a least-squares fit kept small, strength $\lambda=2$) from his mean face over the 20 s after an utterance to the word reading $r(\text{text})$, only after 400 utterances. Adapter: weighted least squares on the target $\mathrm{clip}(r_{report}-r_{earlier},-0.15,0.15)$, with $r_{report}$ the reading of his later report and $r_{earlier}$ of the earlier words it revises.

State and objective: not specified beyond these fits.

**Strongest form.** A reading of him learned by living, with his words as teacher.

**Fate.** Built and trained nightly but unused; the other forms waited on measurements. > "The adapter and H_id are trained and saved but not yet read by the body" — `engine/README.md`

**After 2026-12-01.** Partly holds. It is still unused. Teaching only through his words came from the old Principle 6; now his affiliative face signals may teach it too.

**Grew out of:** —

### 11.12 Social negative image

**Family:** Reading the partner · **Status:** dropped · **Sources:** `research/new-core-search-2-synthesis.md` (2026-11-26)

**In plain words.** She learns to predict his signals from delayed copies of her own commands. Only the leftover drives her state, so a mirror of her is cancelled. The intuition: ignore the echo, feel the news.

```mermaid
flowchart LR
  U["her past commands"] --> E["leftover"]
  A["his face"] --> E
```

**Equations.** Learning: $\Delta w_j=\eta e_j\Phi/(1+\lvert\Phi\rvert^2)$: $\Phi$ her delayed past commands; $w_j$ weights predicting his channel $j$; $e_j$ the miss; $\eta$ step size.

**Strongest form.** A copier was cut to 6.1% of his variance.

**Fate.** A recombination that also cancels "you responded to me". > "This does not clear the bar." — `research/new-core-search-2-synthesis.md`

**After 2026-12-01.** Partly holds: its copy-loop aim is gone.

**Grew out of:** —

### 11.13 Transition-keyed contingency head

**Family:** Reading the partner · **Status:** dropped · **Sources:** `research/new-core-search-4-synthesis.md` (2026-11-27)

**In plain words.** She stores what he did after each of her acts and looks up times she did this. His surprise and the match sharpness enter her state. The intuition: "what you did the last times I did this".

```mermaid
flowchart LR
  U["her last act"] --> M["his past answers"]
  M --> R["his surprise"]
```

**Equations.** $\hat p_t=\sum_sw_sv_s$, $r_t=p_t-\hat p_t$: $v_s$ his act after moment $s$; $w_s$ match of that act to hers now; $p_t$ his act now; $r_t$ his surprise.

**Strongest form.** Keeps "you respond to me".

**Fate.** A recombination, offered as a part. > "Direction 1 is the strongest and the most concrete." — `research/new-core-search-4-synthesis.md`

**After 2026-12-01.** Partly holds: its copy typing is moot.

**Grew out of:** Social negative image

### 11.14 Exchangeable body slots

**Family:** Reading the partner · **Status:** dropped · **Sources:** `research/new-core-search-4-synthesis.md` (2026-11-27)

**In plain words.** She and each person are slots run by one body model; what she senses goes to the slot that predicts it best. The intuition: model him exactly as herself.

```mermaid
flowchart LR
  A["his face"] --> S["best-predicting slot"]
  M["one body model"] --> S
```

**Equations.** $A_{ij}=\mathrm{softmax}_j(\log p(x_i\mid z_j))$: share of feature $x_i$ given to slot $z_j$, by how likely ($p$) $z_j$ makes it.

**Strongest form.** Shared weights make "through my body" exact.

**Fate.** A partner in sync is bound into her own slot. > "copying becomes an attractor of binding" — `research/new-core-search-4-synthesis.md`

**After 2026-12-01.** Partly holds: copying is allowed; merging him into her still misreads.

**Grew out of:** —

### 11.15 Body-clocked sampling of him

**Family:** Reading the partner · **Status:** dropped · **Sources:** `research/new-core-search-4-synthesis.md` (2026-11-27)

**In plain words.** How much she trusts what she sees of him is set only by her own body rhythm and doubt. The intuition: she listens harder at some beats.

```mermaid
flowchart LR
  R["her rhythm and doubt"] --> W["weight on him"]
  A["his face"] --> W
```

**Equations.** $\Pi_k(\varphi(t),u(t))\ge0$: the weight $\Pi_k$ on his channel $k$ depends only on her rhythm phase $\varphi$ and her doubt $u$.

**Strongest form.** Two such agents co-vary at zero lag uncoupled.

**Fate.** Known, and it can entrain her rhythm. > "Rhythm copying becomes an attractor of the epistemic drive" — `research/new-core-search-4-synthesis.md`

**After 2026-12-01.** Partly holds: it is still known.

**Grew out of:** —

### 11.16 Action-masked identifiable dyadic latent

**Family:** Reading the partner · **Status:** dropped · **Sources:** `research/new-core-search-5-synthesis.md` (2026-11-27)

**In plain words.** She learns a model of all she senses, with on-off masks saying which of her acts reach which parts. What none of her acts reaches is him alone. The intuition: learn what I caused.

```mermaid
flowchart LR
  U["her acts"] --> M["sparse masks"]
  M --> Z["what she caused"]
```

**Equations.** $p(z^t\mid z^{\lt t},a^{\lt t})=\prod_ip(z_i^t\mid G_i^z\odot z^{\lt t},G_i^a\odot a^{\lt t})$: each part $z_i$ is predicted only from the past parts and acts $a$ its masks $G_i^z$, $G_i^a$ let through ($\odot$).

**Strongest form.** A checkable self-other split.

**Fate.** A recombination. > "It identifies; it does not bound." — `research/new-core-search-5-synthesis.md`

**After 2026-12-01.** Partly holds: no bound is needed now.

**Grew out of:** —

### 11.17 Marked residual: about me or about him

**Family:** Reading the partner · **Status:** kept as a component · **Sources:** `research/new-core-search-8-synthesis.md` (2026-11-27)

**In plain words.** His signals split into his own dynamics ("he is in a state") and his reply to her random moves ("he answered me"). The intuition: tell his mood from his reply.

```mermaid
flowchart LR
  A["his face"] --> R["he answered me"]
  A --> S["he is in a state"]
```

**Equations.** $r_t=\sum_\delta B_\delta\xi_{t-\delta}$, $a_t=A_\varphi(u_{\lt t})$: $r_t$, his answers $B_\delta$ to her random moves $\xi$ made $\delta$ earlier; $a_t$, his own course $A_\varphi$ from his past $u$.

**Strongest form.** An exact split of answer from state.

**Fate.** Kept as context. > "the approval signal has a precise form" — `research/new-core-search-8-synthesis.md`

**After 2026-12-01.** Partly holds: his answer may now teach her.

**Grew out of:** —

### 11.18 Conjugacy fixed by a few pins, and a likeness scalar

**Family:** Reading the partner · **Status:** never critiqued · **Sources:** `research/mechanism/index.md` (2026-11-29); `research/mechanism/notes/bollt-2018-matching-dynamical-systems-koopman.md` (2026-11-29)

**In plain words.** She maps him into her coordinates so his face moves over time like hers; a few pins fix the rest; one number says how alike they are. The intuition: faces share rhythms.

```mermaid
flowchart LR
  A["his face"] --> C["map into her terms"]
  P["a few pins"] --> C
```

**Equations.** $PK_{self}=K_{other}P$: $P$ maps her face coordinates to his; $K_{self}$, $K_{other}$ step her and his faces forward in time.

**Strongest form.** Pins plus dynamics, no pairs.

**Fate.** Not new. > "human and agent faces are coupled, mixing, not conjugate" — `research/mechanism/index.md`

**After 2026-12-01.** Still holds.

**Grew out of:** —

### 11.19 Bilinear relational state

**Family:** Reading the partner · **Status:** dropped · **Sources:** `research/mechanism/index.md` (2026-11-29); `research/mechanism/report.md` (2026-11-29)

**In plain words.** Her feeling about his outcome is a learned relation map applied to how it is for him: sorrow if warm, satisfaction if hostile. The intuition: the sign lives in the relationship.

```mermaid
flowchart LR
  O["his outcome"] --> M["relation map"]
  M --> F["her reaction"]
```

**Equations.** $M=\sum_km_k\otimes h_k$, $Mh=m$: $M$ binds ($\otimes$) learned pairs: his state $h_k$, her reaction $m_k$; on his state $h$, her reaction $m$.

**Strongest form.** A new person needs only a new vector.

**Fate.** It reparametrises social utility. > "It adds structure but no new ability, and copying is its natural default." — `research/mechanism/report.md`

**After 2026-12-01.** Partly holds: the copy worry is gone.

**Grew out of:** —

### 11.20 Character reading

**Family:** Reading the partner · **Status:** dropped · **Sources:** `research/mechanism/candidates/sketch-operator.md` (2026-11-29); `research/mechanism/candidates/character-reading.md` (2026-11-29); `research/mechanism/candidates.md` (2026-11-29)

**Versions.** 1. `sketch-operator.md` (2026-11-29): reading by characters, coordinate-free traces of how a face answers events. 2. `character-reading.md` (2026-11-29): merged with the modulator-space sketch, critiqued and dropped the same evening.

**In plain words.** Her slow mood sets how her face answers shared events, such as how fast it reacts when he finishes a sentence. She fits how his face answers the same events over 60 s and keeps only summaries true in any coordinates. A network trained only on her own body then asks which of her moods would answer like that; that mood is her reading of him; it feeds only her care need and curiosity. The intuition: a mood is a way of answering events.

```mermaid
flowchart LR
  E["shared events"] --> C["character of his answers"]
  A["his face"] --> C
  C --> P["inverse trained on her body"]
  P --> Z["his mood in her terms"]
  Z --> N["her care need"]
  M["her mood"] --> F["her face"]
  E --> F
```

**Equations.**

Update (her body).

$$
\dot x=\Big(A_0(z)+\sum_je_jA_j(z)\Big)x+B(z)e+\sigma\xi
$$

Symbols: $x$ is her fast face movement; $z$ her slow mood; $e_j$ the strength of shared event $j$; $A_0(z)$, $A_j(z)$, $B(z)$ learned matrices, set by her mood: how her face settles, answers event $j$, and is pushed; $\sigma\xi$ noise. $A_0$ keeps her face settling back.

Read-out.

$$
\hat z_{his}=\Psi\big(\chi(u;e)\big),\qquad \chi(Pu+q;e)=\chi(u;e)\ \ \forall P\in GL(p)
$$

Symbols: $\hat z_{his}$ is his mood in her terms; $\Psi$ the network trained on her body; $\chi(u;e)$ the character of his face stream $u$ given events $e$: summaries (traces) of his fitted event matrices; $P$ any reversible mixing of his $p$ channels ($GL(p)$ is all of them), $q$ any offset; neither alters $\chi$ (Theorem R).

Learning rule. $\Psi$ minimises $\lVert\Psi(\chi_{self})-z\rVert^2$ on her own simulations, with $\chi_{self}$ her own character, $z$ her mood.

Objective: her body deficits plus her care drive from his read mood, over time (simplified; full form in `character-reading.md`).

**Strongest form.** It reads a new person after one 60-s window, with no paired data or calibration, and cannot carry a copy of any channel.

**Fate.** A recombination of known methods; it read camera noise, and few events per minute support only one or two invariants. > "Answer: dropped as a core candidate." — `research/mechanism/candidates/character-reading.md`

**After 2026-12-01.** Partly holds. Copy-proofness no longer matters; the estimation problems remain.

**Grew out of:** Modulator-space reading; Conjugacy fixed by a few pins, and a likeness scalar

### 11.21 GL-invariant reading as a component

**Family:** Reading the partner · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/character-reading.md` (2026-11-29)

**In plain words.** Only his side is read through summaries no recoding of his channels can change, built on his most predictable directions. The intuition: read how he answers, not which muscle moved.

```mermaid
flowchart LR
  A["his face"] --> R["predictable directions"]
  R --> I["invariant summary"]
```

**Equations.** As in Character reading.

**Strongest form.** No calibration needed.

**Fate.** Kept as a part. > "It is kept as a possible component only, with the predictive reduction." — `research/mechanism/candidates/character-reading.md`

**After 2026-12-01.** Partly holds: copy-proofness is moot.

**Grew out of:** Character reading

### 11.22 A model of his replies used only for knowing

**Family:** Reading the partner · **Status:** live · **Sources:** `research/mechanism/constraints.md` (2026-11-30)

**In plain words.** She may predict what he will say, to understand him and to foresee how she will feel given what he says. She may not pick acts to make him say things. The intuition: model him to know him, not to steer him.

```mermaid
flowchart LR
  W["his past replies"] --> M["model of his replies"]
  M --> K["her reading of him"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Locates where "becoming specific to him" can live.

**Fate.** Kept on 2026-12-01. > "So a model of his replies has two admissible uses" — `research/mechanism/constraints.md`

**After 2026-12-01.** Still holds: kept by the operator.

**Grew out of:** —

### 11.23 Per-person partner model in the learning sector

**Family:** Reading the partner · **Status:** never critiqued · **Sources:** `research/mechanism/index.md` (2026-11-30); `research/mechanism/measurements/learning-by-living.md` (2026-11-30); `research/mechanism/design-responses.md` (2026-11-30); `research/mechanism/notes/thinkflow-2026-latent-user-memory-next-utterance.md` (2026-11-30)

**Versions.** 1. `index.md` (2026-11-30): predict his next words and timing given her last act; notes add offline training and Claude as teacher. 2. `learning-by-living.md`: measure which form fits: an offset (tempo, words), shared bases with per-person weights, or a per-session state. 3. `design-responses.md`: a design per outcome, such as a per-partner tempo prior; a note adds his word surprisal per topic.

**In plain words.** She keeps a small model of this one person, learned while living with him from his words and reply timing, given what she just did. It predicts what he will say next and when. It may shape how his words move her and what she recalls, but never scores her choices. The intuition: you learn a person by seeing what your own acts do to him.

```mermaid
flowchart LR
  H["her last act"] --> B["her model of him"]
  W["his words and timing"] -. "learns from" .-> B
  B --> P["his predicted next words"]
  B --> K["how she reads him and recalls"]
```

**Equations.**

State.

$$
\beta_p=B\,c_p,\qquad c_p\sim\mathcal N(0,\Sigma_c)
$$

His response weights $\beta_p$ are a shared basis $B$ (36 by 3) times three coefficients $c_p$ of his own, drawn around zero ($\mathcal N$, a bell curve of spread $\Sigma_c$).

Read-out: not specified in the sources.

Learning rule. If his own offset is pulled toward the average person, the share of it she learns at data amount $k$ is

$$
G(k)=\frac{\tau^2}{\tau^2+\sigma^2/n_{\mathrm{eff}}}
$$

with $\tau^2$ the spread between people, $\sigma^2$ within one, $n_{\mathrm{eff}}$ useful units per talk.

Objective. $\mathrm{CE}(\text{his next utterance}\mid B_T,\text{own last act})$: CE (cross-entropy) is how badly $B_T$, her model of him, predicts his next words given her last act.

**Strongest form.** If structure passes, his way of responding is learnable in about 15 minutes and transfers.

**Fate.** Not built; the measurement was handed off, not run, and predicted weak. > "In short: what an hour teaches about a person is mostly his tempo and some vocabulary." — `research/mechanism/measurements/learning-by-living.md`

**After 2026-12-01.** Partly holds. Words may still carry little about one person, but the rule keeping his face out is gone, and offline GPU training is cheap.

**Grew out of:** A model of his replies used only for knowing; Two-sector body (felt and learning sectors)

### 11.24 Reading his earlier words

**Family:** Reading the partner · **Status:** never critiqued · **Sources:** `research/mechanism/measurements/history-bottleneck.md` (2026-11-30)

**In plain words.** If his past words matter, she tries his last 2 or 3 utterances, then the fading peak of each reading, then a learned look-back. The intuition: what he said still colours now.

```mermaid
flowchart LR
  W["his earlier words"] --> L["decaying peaks"]
  L --> F["her face"]
```

**Equations.** $\max_i(\pm\Lambda(u_i))_+e^{-\Delta t/\tau}$: $u_i$ his utterance; $\Lambda$ its face reading; $(\cdot)_+$ keeps positives; $\Delta t$ time since; $\tau$ 20 s to 3 min.

**Strongest form.** Looking back over his words.

**Fate.** Not run. > "the author expects no case for content-history machinery" — `research/mechanism/measurements/history-bottleneck.md`

**After 2026-12-01.** Still holds.

**Grew out of:** Λ, from his words to a listener's face

### 11.25 Shared or separate latents for self and other

**Family:** Reading the partner · **Status:** dropped · **Sources:** `research/mechanism/candidates/critique-coupling-round-1-requirements.md` (2026-11-30)

**In plain words.** Her state would be the hidden summary inside a model of recorded listeners; run on him, it reads him in her terms. A critic proposed two separate summaries. The intuition: one space for both.

```mermaid
flowchart LR
  A["his behaviour"] --> Q["inferred state"]
  Q --> D["listener behaviour"]
```

**Equations.** Objective: the ELBO, the usual fit score of such models, with a penalty each step.

**Strongest form.** One state for face, voice, Claude.

**Fate.** A copy route. > "copying at the ceiling becomes the attractor" — `research/mechanism/candidates/critique-coupling-round-1-requirements.md`

**After 2026-12-01.** Partly holds: copying is allowed now.

**Grew out of:** —

### 11.26 Reading him by inverting her own render–read loop

**Family:** Reading the partner · **Status:** superseded · **Sources:** `research/mechanism/candidates/internal-state-round-1.md` (2026-12-01); `research/mechanism/problem-internal-state-v2.md` (2026-12-01)

**In plain words.** His face is read as the posture of hers that, drawn and read back, matches it. The intuition: I read him as me.

```mermaid
flowchart LR
  A["his face"] --> Q["her inverse"]
  Q --> P["her posture"]
```

**Equations.** $\hat z^p_t=\arg\min_c\lVert R(\text{frame}_t)-R(\mathrm{Ren}(c))\rVert^2$ (simplified; full form in `internal-state-round-1.md`): $\hat z^p_t$ his reading; $c$ her posture; $\mathrm{Ren}$ renders it; $R$ reads.

**Strongest form.** No classifier.

**Fate.** Went with IS-9. > "a body limit, until the face work (D173) widens it" — `research/mechanism/problem-internal-state-v2.md`

**After 2026-12-01.** Still holds.

**Grew out of:** —

### 11.27 Self-to-other transform T_j

**Family:** Reading the partner · **Status:** live · **Sources:** `research/mechanism/candidates/internal-state-round-2.md` (2026-12-01); `research/mechanism/problem-internal-state-v2.md` (2026-12-01)

**In plain words.** His face and pitch are rescaled to his own long-run median and spread. Warmth means warmer than usual. The intuition: read him against himself.

```mermaid
flowchart LR
  A["his face"] --> T["his baseline"]
  T --> C["in her range"]
```

**Equations.** Not specified as a formula.

**Strongest form.** Reads a male voice by normalising.

**Fate.** Carried into v2. > "the partner is read relative to his own long-run baseline" — `research/mechanism/problem-internal-state-v2.md`

**After 2026-12-01.** Still holds.

**Grew out of:** Reading him by inverting her own render–read loop

### 11.28 Leaky integrator of his smile

**Family:** Reading the partner · **Status:** superseded · **Sources:** `research/mechanism/candidates/critique-internal-state-round-1-rules.md` (2026-12-01)

**In plain words.** A trivial state that only smooths his smile over time, used as a control arm. The intuition: if this does as well, the bond state is just smile tracking.

```mermaid
flowchart LR
  A["his smile"] --> L["leaky average"]
  L --> N["need slot"]
```

**Equations.** Not specified in the sources.

**Strongest form.** The honest null for a bond state.

**Fate.** A test arm until IS-9. > "Without the leaky-integrator arm, a gain may be smile tracking, not a felt-consequence state." — `research/mechanism/candidates/critique-internal-state-round-1-rules.md`

**After 2026-12-01.** Still holds as a control.

**Grew out of:** —

# 12. Memory and consolidation

This family is about what she keeps from the past and how it changes. Some ideas are memories she reads during a conversation: a map of where the talk has gone, concerns, latches and fast associative memories. Others run at night, when she replays the day's stored features to update her slow weights and chooses which moments count most.

### 12.1 State-tagged replay (S6)

**Family:** Memory and consolidation · **Status:** live · **Sources:** `brief.md` S6 (2026-11-24); `research/foundations/costate.md` (2026-11-25); `decisions.tsv` row 146 (2026-11-25); `research/memory-replay-synthesis.md` (2026-11-25); `research/new-core-search-9-synthesis.md` (2026-11-27)

**Versions.** 1. Foundation designs (2026-11-25): replay weighted by work, surprise or error. 2. `decisions.tsv`: split into T1 priority, T2 context reinstatement, T3 re-tagging. 3. `memory-replay-synthesis.md`: equations and guards. 4. Pass 9: a priority raised by his reaction to her act is an adapted gate.

**In plain words.** Each stored moment carries a tag: her body state then, and who the partner was. At night she replays moments picked by a "could teach me" tag times her arousal (how stirred up she was) within about an hour, puts the tag back in as context, and may re-tag what she recalls. Her face and words change only through the slow weights this trains. The intuition: replaying each memory with its context makes the relationship specific to him.

```mermaid
flowchart LR
  A["stored moments"] --> P["priority"]
  P --> R["nightly replay"]
  T["tag: her body and him"] --> R
  R -. "learns from" .-> W["her slow model"]
  W --> F["her face and words"]
  R -. "re-tags" .-> T
```

**Equations.**

Update (priority, T1).

$$
p_k=e_k\int_{t_k-W}^{t_k+W}m(t)\,dt
$$

Symbols: $p_k$ is the priority of stored moment $k$ at time $t_k$; $e_k\propto\lVert\nabla\ell_k\rVert^2$ its teaching tag, how much it would change her model (squared size of its error gradient); $m(t)$ her arousal, good or bad alike; $W\approx 1$ h the window.

Read-out (sampling).

$$
P(k)=(1-\rho)\,U_{cov}(k)+\rho\,\frac{p_k^\alpha}{\sum_j p_j^\alpha}
$$

Symbols: $P(k)$ is the chance moment $k$ is replayed; $U_{cov}$ a coverage term that keeps ordinary moments in; $\rho$ the share given to priority; $\alpha$ how much priority is sharpened. Learning rule: the slow model learns $p(x\mid\sigma,\text{partner})$, how likely features $x$ are, with tag $\sigma_k$ her body variables and valence and arousal read-outs. Objective: not specified in the sources.

**Strongest form.** Reinstating the tag is the one step predicted to make her learning specific to him, so removing it is a clean test.

**Fate.** Kept as the S6 claim; the built replay does not reinstate tags. > "only T2 predicted to remove operator specificity (McClelland 1995; van de Ven 2020 0.81→0.40)" — `decisions.tsv`
**After 2026-12-01.** Partly holds. The claim stands; pass 9's ban on tags raised by his reaction rested on copy prevention, and the rewritten Principle 6 lets his affiliative signals teach.

**Grew out of:** Costate: shadow prices of needs broadcast as affect; Thermodynamic mirror flow; Contingency homeostat; Robust homeostatic regulator

### 12.2 Two stores with interleaved replay

**Family:** Memory and consolidation · **Status:** never critiqued · **Sources:** `research/memory-replay-synthesis.md` (2026-11-25)

**In plain words.** A fast store takes the day; her slow model learns only from its replay, mixed with older material. The intuition: new learning does not wipe out the old.

```mermaid
flowchart LR
  A["the day"] --> H["fast store"]
  H -. "replay teaches" .-> C["her slow model"]
```

**Equations.**

$$
\frac{dS_c}{dt}=C\,S_h(1-S_c)-D_c\,S_c
$$

Slow trace $S_c$ grows with replay of fast trace $S_h$ at rate $C$ (replay rate times trace strength) and fades at rate $D_c$.

**Strongest form.** Fitting facts consolidate fast.

**Fate.** Untested. > "For S6 this is the route to fast relationship learning:" — `research/memory-replay-synthesis.md`
**After 2026-12-01.** Still holds.

**Grew out of:** State-tagged replay (S6)

### 12.3 Temperament as what consolidation keeps

**Family:** Memory and consolidation · **Status:** never critiqued · **Sources:** `research/memory-replay-synthesis.md` (2026-11-25)

**In plain words.** Replay trains her to reproduce her own past outputs. A variant stiffens slow weights as evidence piles up. The intuition: temperament is what survives the nights.

```mermaid
flowchart LR
  A["her past outputs"] -. "distil" .-> S["her slow model"]
  P["accumulated precision"] --> S
```

**Equations.** Penalty precision $\sum_t\lambda_tF_t$, anchored at the latest weights: $F_t$ is how firmly night $t$ pinned each weight, $\lambda_t$ its amount of data.

**Strongest form.** Temperament without labels.

**Fate.** Conditional. > "Keep it as a candidate only if the core is Bayesian." — `research/memory-replay-synthesis.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Two stores with interleaved replay

### 12.4 Affect-stripping sleep pass

**Family:** Memory and consolidation · **Status:** never critiqued · **Sources:** `research/memory-replay-synthesis.md` (2026-11-25)

**In plain words.** A second replay pass with her stirred-up response turned down keeps a memory's content but weakens its charge. The intuition: keep the story, drop the sting.

```mermaid
flowchart LR
  A["stored episode"] --> R["low-arousal replay"]
  R -. "weakens" .-> B["her body response"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Hard memories stop returning nightly.

**Fate.** Evidence contested. > "Treat this as an optional second pass with its own ablation, not a foundation." — `research/memory-replay-synthesis.md`
**After 2026-12-01.** Still holds.

**Grew out of:** State-tagged replay (S6)

### 12.5 Store features, re-encode at replay

**Family:** Memory and consolidation · **Status:** built · **Sources:** `research/memory-replay-synthesis.md` (2026-11-25); `engine/memory/store.py` (2026-11-27)

**In plain words.** She stores sessions as numbers and transcript, never audio or images, for 30 days. Replay turns them into features again with her current reader. The intuition: keep raw traces.

```mermaid
flowchart LR
  A["his face and voice"] --> S["feature store"]
  S -. "replay" .-> W["her slow weights"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Survives encoder upgrades.

**Fate.** Built. > "Features only: no raw audio or video is ever written." — `engine/memory/store.py`
**After 2026-12-01.** Still holds.

**Grew out of:** Two stores with interleaved replay

### 12.6 Declared long-term state of the build core

**Family:** Memory and consolidation · **Status:** kept as a component · **Sources:** `research/foundations/design-cayley-ledger.r1.md` (2026-11-26); `engine/omega/scorer.py` (2026-11-27)

**In plain words.** Planned: a world model (a learned predictor), moods from minutes to days, slots, concepts. Only constants exist. The intuition: moods drift, not snap.

```mermaid
flowchart LR
  A["his words"] --> M["world model, moods"]
  M --> D["drafts and display"]
```

**Equations.** Mood $\mu_j$ leaks toward a gated world-model read-out over time $\tau_j=2\,\text{min}\cdot3^j$, $j=0..7$.

**Strongest form.** Moods without switching.

**Fate.** Never built. > "The world model is not built yet (M8)" — `engine/omega/scorer.py`
**After 2026-12-01.** Partly holds; training is cheap.

**Grew out of:** Cayley-ledger core, revisions 1–9.2

### 12.7 Distress-weighted replay and learning biases (S48)

**Family:** Memory and consolidation · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r7.md` (2026-11-26); `engine/learn/weights.py` (2026-11-27); `research/new-core-search-16-synthesis.md` (2026-11-28); `DECISIONS.md` D100 (2026-11-28)

**Versions.** 1. Cayley r7: replay weight up to 4 on distress. 2. Spec: the weight read partner need, which could include his face. 3. Pass 16: keep a priority, not this one; Fix R1, Fix R2, Change R. 4. D100: R1 built (words only); the rest recorded.

**In plain words.** Each idle night she replays stored sessions once and runs fixed learning steps for her readers and displays. Moments when his words signalled need count up to four times, so rare hard moments are learned fast. Every step is clipped and pulled back toward her innate weights. The intuition: hard moments teach more, and unused learning drifts home.

```mermaid
flowchart LR
  A["his words"] --> W["replay weight"]
  S["stored sessions"] --> R["nightly steps"]
  W --> R
  R -. "learns" .-> P["her readers and displays"]
  Z["innate weights"] -. "pull back" .-> P
  P --> F["her face and voice"]
```

**Equations.**

Learning rule (weight).

$$
w=1+3\min\big(1,\ \mathcal{D}_p(N_L)/0.05\big)
$$

The replay weight $w$ rises from 1 to 4 with the care drive $\mathcal{D}_p$ raised by the need $N_L$ read from his words.

Learning rule (step).

$$
\theta\leftarrow\theta-lr\big(\mathrm{clip}(\nabla)+0.1(\theta-\theta_0)\big)
$$

$\theta$ are her weights; $\nabla$ the error gradient (the direction that raises error fastest), clipped in size; $lr$ the step size, scaled by $\exp(-0.5\bar r)$ with $\bar r$ the night's relief; $\theta_0$ her innate weights.

Proposed (Change R): $w_k=1+3\,s_ku_k\gamma_k$ for moment $k$: stakes $s_k$ times chance of recurrence $u_k$ times gain left $\gamma_k$. State, read-out and objective: not specified in the sources.

**Strongest form.** Rare distressing moments are learned in few nights, while the pull keeps weights bounded.

**Fate.** Built with Fix R1; pass 16 found thin biological support. > "keep a priority, but not this one as written." — `research/new-core-search-16-synthesis.md`
**After 2026-12-01.** Partly holds. The words-only rule rested on the old Principle 6, so his affiliative signals may now set the weight; the biological objection stands.

**Grew out of:** Cayley-ledger core, revisions 1–9.2; State-tagged replay (S6)

### 12.8 Contracting within-session learner

**Family:** Memory and consolidation · **Status:** never critiqued · **Sources:** `research/new-core-search-10-synthesis.md` (2026-11-28)

**In plain words.** Learning from his face during a talk broke pass 10's proof that her state stays bounded. Fix: no learning in talks, or a learner that keeps forgetting. The intuition: forgetting cannot run away.

```mermaid
flowchart LR
  A["his face"] -. "learns from" .-> L["session learner"]
  L --> S["certified state"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Learning inside sessions.

**Fate.** A proposed fix. > "The fix is to freeze within sessions or to put the learner inside the certified state as a contracting (forgetting) update." — `research/new-core-search-10-synthesis.md`
**After 2026-12-01.** No longer holds; copying is allowed.

**Grew out of:** —

### 12.9 Cognitive-map position and path-keyed retrieval

**Family:** Memory and consolidation · **Status:** never critiqued · **Sources:** `research/mechanism/notes/whittington-2020-tem.md` (2026-11-29)

**In plain words.** "Where we are", moved by events, is kept apart from "what was there", and picks Claude's snippets. The intuition: an emotion is a place.

```mermaid
flowchart LR
  A["events"] --> G["where we are"]
  G --> C["Claude's snippets"]
```

**Equations.** $p=g\otimes x$: memory $p$ binds ($\otimes$) content $x$ to position $g$.

**Strongest form.** Few-visit learning.

**Fate.** Undecided. > "Its precondition, an action alphabet with consistent composition, is unproven for affect and is the first thing a design would have to establish." — `research/mechanism/notes/whittington-2020-tem.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Dyadic map memory

### 12.10 Dyadic map memory

**Family:** Memory and consolidation · **Status:** dropped · **Sources:** `research/mechanism/candidates/dyadic-map-memory.md` (2026-11-29); `research/mechanism/candidates/critique-dyadic-map-memory-novelty.md` (2026-11-29); `research/mechanism/candidates.md` (2026-11-29)

**In plain words.** She keeps a position on a learned map of the conversation, moved only by events: who spoke, what was said, what she did. At each position a per-person memory binds her body, her own display, his read face and the words. Reaching a similar place again, by any route, pulls her body toward how it was there, reads his face as "what my body did where he looked like this", and picks what Claude sees. The intuition: one visit per place teaches her a person.

```mermaid
flowchart LR
  E["his words and her acts"] --> G["position"]
  G --> M["memory of each place"]
  B["her body"] -. "written there" .-> M
  H["his face"] --> M
  M --> A["her body"]
  M --> F["her face"]
  M --> C["Claude's context"]
```

**Equations.**

Update (path integration).

$$
g_{k+1}=\Phi(a_k)\,g_k,\quad \Phi(a)=\mathrm{blockdiag}\big(\exp(\Omega(a)),\ \exp(-D(a))\big)
$$

Symbols: $g_k$ is her position after event $k$; $\Phi(a)$ the move made by event $a$; events $a_k$, with parts $a_j$, rotate one block of the position through $\Omega(a)=\sum_ja_j\Omega_j$, with learned $\Omega_j$, and let the other block fade at rates $D(a)$; blockdiag sets the two side by side.

Read-out (retrieval by position).

$$
r_k(c)=\sum_\tau\alpha_{k\tau}c_\tau,\quad \alpha_{k\tau}=\mathrm{softmax}_\tau\big(\beta\langle\kappa_k,\kappa_\tau\rangle\big)
$$

Symbols: $c_\tau$ is any field stored at step $\tau$ (her body $b$, his face, words); $r_k(c)$ its recall now; $\alpha_{k\tau}$ the weight on step $\tau$ (softmax makes weights summing to one); $\langle\cdot,\cdot\rangle$ similarity; $\beta$ sharpness; the key $\kappa=\mathrm{LN}(W_gg)$ is the position through a learned map $W_g$, rescaled (LN). Her body relaxes toward $r_k(b)$ with a small innate gain.

Learning rule and objective: one-step prediction of the next content, fit on recorded dyads; then memory writes only. No further equation.

**Strongest form.** One-shot anticipation of this person by any route, and the same face read differently by place.

**Fate.** Its key is a running sum of events; the free variant is published work. > "The novelty finding alone settles it: the default is a cumulative-content key, and the free variant is TEM-t, so there is no capability for a hand-off to test." — `research/mechanism/candidates/dyadic-map-memory.md`
**After 2026-12-01.** Still holds. Novelty does not depend on copy prevention; about half the other failures did.

**Grew out of:** Cognitive-map position and path-keyed retrieval

### 12.11 Non-abelian conversation map

**Family:** Memory and consolidation · **Status:** dropped · **Sources:** `research/mechanism/candidates/critique-dyadic-map-memory-novelty.md` (2026-11-29)

**In plain words.** The map's moves would not commute: A then B lands apart from B then A. The intuition: order matters.

```mermaid
flowchart LR
  A["events in order"] --> G["position"]
  G --> M["what was here"]
```

**Equations.** As 10.10, but each $\Omega_j$ may be any rotation generator in 48 dimensions ($\mathfrak{so}(48)$).

**Strongest form.** Measured loop closure.

**Fate.** Known work. > "No mechanism argument for such a separation is given, and I see none: TEM-t *is* the free variant." — `research/mechanism/candidates/critique-dyadic-map-memory-novelty.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Dyadic map memory

### 12.12 Per-partner episodic store

**Family:** Memory and consolidation · **Status:** never critiqued · **Sources:** `research/mechanism/candidates/dyadic-map-memory.md` (2026-11-29)

**In plain words.** A listener model keeps a separate memory of past events for each partner. The intuition: memories filed by who he is.

```mermaid
flowchart LR
  A["each partner"] --> S["own episodic store"]
  S --> L["listener model"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not specified in the sources.

**Fate.** Not pursued. > "**L8.** Untried in the field, but an application, not a mechanism: a per-partner episodic store in listener models." — `research/mechanism/candidates/dyadic-map-memory.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Dyadic map memory

### 12.13 Clone-structured graph

**Family:** Memory and consolidation · **Status:** never critiqued · **Sources:** `research/mechanism/notes/george-2021-cscg.md` (2026-11-29)

**In plain words.** One bodily pattern gets hidden clones, one per context that predicts a different future. The graph scores Claude's drafts. The intuition: an emotion concept is a set of clones.

```mermaid
flowchart LR
  B["her body pattern"] --> C["clone graph"]
  C --> D["draft scores"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Close to constructed emotion.

**Fate.** Undecided. > "Its discrete-symbol and given-action assumptions are the obstacles." — `research/mechanism/notes/george-2021-cscg.md`
**After 2026-12-01.** Still holds.

**Grew out of:** —

### 12.14 Concern attention

**Family:** Memory and consolidation · **Status:** dropped · **Sources:** `research/mechanism/candidates/concern-attention.md` (2026-11-29); `research/mechanism/candidates/critique-concern-attention-failures.md` (2026-11-29); `research/mechanism/measurements/history-bottleneck.md` (2026-11-30)

**In plain words.** She keeps up to eight concerns, each something said that mattered to her body, with its pull on her body. When he speaks, her needs and his words query her concerns and all that was said: touched concerns refresh, others fade, a strong remark opens a new one, and earlier hard moments can return. Her felt state, the sum of live pulls, moves her body, face and voice; Claude sees the top concerns' words. The intuition: feelings are about something and last while the talk returns to it.

```mermaid
flowchart LR
  W["his words"] --> Q["query"]
  N["her needs"] --> Q
  Q --> C["concern slots"]
  C --> S["felt state"]
  S --> F["her face and voice"]
  C --> L["words for Claude"]
```

**Equations.**

Read-out (query and attention).

$$
q=W_kk_u+W_nn_t,\quad \alpha_j=\mathrm{softmax}_j\big(\beta\langle q,W_cq_j\rangle/\sqrt{64}\big)
$$

Her needs $n_t$ and the words' key $k_u$, through learned maps $W_k$, $W_n$, form the query $q$; $q_j$ is concern $j$'s key, compared through learned $W_c$; $\beta$ sets sharpness; $\alpha_j$ is how much concern $j$ is touched.

Update (refresh, then decay).

$$
\sigma_j\leftarrow\sigma_j+\eta\,\alpha_j(1-\sigma_j)\lVert v_u\rVert/\bar v,\qquad \sigma_j\leftarrow\sigma_je^{-\Delta t/\tau_\sigma}
$$

Strength $\sigma_j$ grows with $v_u$, the body change the remark is predicted to cause; $\eta$ is a step, $\bar v$ a scale, $\Delta t$ time passed, $\tau_\sigma$ a learned fade time.

State.

$$
f_t=\sum_j\sigma_ja_j
$$

Felt state $f_t$ sums each concern's body pull $a_j$, weighted by strength. Learning rule: a proxy fit on recorded talk, then nightly refit to her realised drive changes. Objective: not specified as an equation.

**Strongest form.** Aboutness, return and episode length come from content and need, as unlabelled body pulls bound to what was said.

**Fate.** Not novel, safety claim false, and the face sees only a few numbers. > "No novelty under A or B. Its safety claim (P5) is false." — `research/mechanism/candidates/concern-attention.md`
**After 2026-12-01.** Partly holds. The safety failure rested on copy prevention and the old Principle 6; the novelty finding and "aboutness does not reach the face" stand.

**Grew out of:** Declared long-term state of the build core

### 12.15 Max-of-decaying latches

**Family:** Memory and consolidation · **Status:** built · **Sources:** `research/mechanism/constraints.md` K5 (2026-11-29); `engine/config/innate.py` (2026-11-26)

**In plain words.** A value his words refresh keeps its fading maximum, not a sum, as in her hurt latch. The intuition: returns reset the clock.

```mermaid
flowchart LR
  W["his words"] --> H["hurt latch"]
  H --> B["her body valence"]
```

**Equations.** $s_k\leftarrow\max(s_ke^{-\Delta t/\tau},u_i)$: latch $s_k$ fades over time $\Delta t$ at scale $\tau$ and jumps to a new score $u_i$ if higher.

**Strongest form.** His tempo cannot drive her state.

**Fate.** Built; K5 withdrawn. > "Refresh, re-entry and "lasts while the topic returns" must take max-of-decaying-latch forms, or be counted as tempo routes." — `research/mechanism/constraints.md`
**After 2026-12-01.** No longer holds as a rule.

**Grew out of:** Concern attention

### 12.16 Somatic-marker echo (not available)

**Family:** Memory and consolidation · **Status:** dropped · **Sources:** `research/mechanism/notes/glover-2026-somatic-marker-echo-reinjection.md` (2026-11-30)

**In plain words.** On a context match, a stored feeling vector is added back into the language model's inner signals. Claude allows no such access. The intuition: a past feeling echoes.

```mermaid
flowchart LR
  A["present context"] --> S["stored feelings"]
  S --> W["her words"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A felt signal steers by itself.

**Fate.** Unbuildable. > "K9: not available to this project as built." — `research/mechanism/notes/glover-2026-somatic-marker-echo-reinjection.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Concern attention

### 12.17 Bounded-by-construction recurrences

**Family:** Memory and consolidation · **Status:** kept as a component · **Sources:** `research/mechanism/index.md` (2026-12-01)

**In plain words.** A reading picked memory updates that cannot blow up, whatever the input. The intuition: stability built into the form.

```mermaid
flowchart LR
  K["lived moments"] --> S["bounded memory"]
  S --> R["her state"]
```

**Equations.**

$$
S_t=\alpha_tS_{t-1}(I-\beta_tk_tk_t^\top)+\beta_tv_tk_t^\top
$$

Memory $S_t$ fades by $\alpha_t$, then takes one step of size $\beta_t$ toward storing value $v_t$ under key $k_t$, reducing $\tfrac12\lVert Sk-v\rVert^2$; $I$ is the identity.

**Strongest form.** Bounded whatever he does.

**Fate.** Used in IS-1 to IS-9. > "The cleanest stability hook." — `research/mechanism/index.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** —

### 12.18 Multi-timescale delta-rule memory heads

**Family:** Memory and consolidation · **Status:** superseded · **Sources:** `research/mechanism/candidates/internal-state-round-1.md` (2026-12-01); `internal-state-round-2.md` (2026-12-01); `internal-state-round-3.md` (2026-12-01); `internal-state-round-5.md` (2026-12-01); `research/mechanism/problem-internal-state-v2.md` (2026-12-01)

**Versions.** 1. IS-1: heads from seconds to days; value = change in her needs. 2. IS-4: value = whole lived consequence, need-carrying queries. 3. IS-5: gradient form. 4. IS-7: fast heads learned nothing, so two slow heads (30 min, 8 h) plus a 64-number LRU recurrence, which loses fast binding.

**In plain words.** She keeps fast-learning memories that map "the situation now" to "what happened next": her needs, his posture, the next words, what she took in. Each tick writes one corrective step, forgetting at a few speeds, so she tracks a partner who changes; her needs shape the questions she asks. The read feeds her situation state for timing, recall and drafts. The intuition: a look back over everything lived, packed into a memory of fixed size.

```mermaid
flowchart LR
  H["his face and words"] --> K["situation key"]
  K --> M["memory heads"]
  N["her needs"] --> Q["query"]
  Q --> M
  V["what happened next"] -. "learns from" .-> M
  M --> S["her situation state"]
```

**Equations.**

Update (IS-5 on).

$$
M_t^{(h)}=\alpha_hM_{t-1}^{(h)}+\beta_h\Big(v_t-\sum_{h'}M_{t-1}^{(h')}k_{t-h_v}^{(h')}\Big)k_{t-h_v}^{(h)\top}
$$

Symbols: $M^{(h)}$ is head $h$'s memory; it decays and moves toward the error shared by all heads $h'$; $v_t$ is the lived consequence; $k$ the situation key from $h_v$ ticks ago; $\alpha_h$ how much the head keeps; $\beta_h$ its step.

Read-out (IS-4).

$$
s_t=\sum_hM_t^{(h)}q^{mem}_t+X_t\,\mathrm{softmax}(\beta X_t^\top[q^{epi}_t;0])
$$

Symbols: $s_t$ is her situation state; $q^{mem}_t$, $q^{epi}_t$ are question vectors that carry her needs; $X_t$ the store of past episodes; $\beta$ match sharpness.

Learning rule: on average the heads settle on a least-squares fit, kept small, of consequence on situation (simplified; full form in `internal-state-round-3.md`). Objective: prediction likelihood; no separate equation.

**Strongest form.** Depth at the level of attention, in substrate. Fast heads hold his deviation from the long-run model.

**Fate.** Superseded with IS-9. > "two linear delta-rule memories (value dimension about 130);" — `research/mechanism/problem-internal-state-v2.md`
**After 2026-12-01.** Partly holds. The v2 rejection stands, but heads were cut to keep a provable fixed point, which richness over provability no longer needs.

**Grew out of:** IS-1 felt-consequence memory; Bounded-by-construction recurrences

### 12.19 Titans momentum memory

**Family:** Memory and consolidation · **Status:** never critiqued · **Sources:** `research/mechanism/notes/behrouz-2025-titans.md` (2026-12-01)

**In plain words.** Her fast memory learns from surprise, and each surprise keeps pushing for a while. The intuition: a shock lingers.

```mermaid
flowchart LR
  P["his face and voice"] --> S["surprise"]
  S -. "teaches" .-> M["fast memory"]
```

**Equations.**

$$
M_t=(1-\alpha_t)M_{t-1}+S_t,\quad S_t=\eta_tS_{t-1}-\theta_t\nabla\ell
$$

$M_t$ memory; $S_t$ surprise step; $\nabla\ell$ error gradient now; forget $\alpha_t$, afterglow $\eta_t$, salience $\theta_t$.

**Strongest form.** Surprise persists.

**Fate.** Undecided. > "the MAC/MAG split is a ready template for a three-timescale affective state." — `research/mechanism/notes/behrouz-2025-titans.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** Multi-timescale delta-rule memory heads

### 12.20 Salience gating of learning

**Family:** Memory and consolidation · **Status:** never critiqued · **Sources:** `research/mechanism/notes/behrouz-2025-atlas.md` (2026-12-01)

**In plain words.** A per-tick gate says whether this moment counts, so salience decides what is written. The intuition: affect indexes learning.

```mermaid
flowchart LR
  W["recent moments"] --> G["salience gate"]
  G -. "weights" .-> M["fast memory"]
```

**Equations.**

$$
\min_M\sum_{i=t-c+1}^{t}\gamma_i^{(t)}\lVert M(k_i)-v_i\rVert^2
$$

Memory $M$ should map each of the last $c$ keys $k_i$ to its value $v_i$; gates $\gamma_i^{(t)}$ weight them.

**Strongest form.** A "this counts" signal.

**Fate.** Undecided. > "affect theory suggests salient events should be learned more, not less." — `research/mechanism/notes/behrouz-2025-miras.md`
**After 2026-12-01.** Still holds.

**Grew out of:** —

### 12.21 Nightly consolidation (generative replay, GEM, Benna–Fusi)

**Family:** Memory and consolidation · **Status:** live · **Sources:** `research/new-core-search-16-synthesis.md` (2026-11-28); `research/mechanism/index.md` (2026-12-01); `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md` (2026-12-01); `research/mechanism/notes/benna-fusi-2016-synaptic-consolidation.md` (2026-12-01)

**Versions.** 1. Pass 16: one replay block a night. 2. Reading: fast-slow theory freezes learning; Benna–Fusi chains do not. 3. IS-1 to IS-9: nightly slow memory with chains (superseded). 4. Round A: replay by need change, adapters, GEM, chains, frozen base; critic 3: attached.

**In plain words.** By day her fast weights change. Each night, on the Mac, she replays the day's stored features (or imagined ones) and updates slow weights. The update may not make any past week worse, and each slow weight has slower hidden copies, so memories fade slowly (by a power law, not all at once) and she never stops learning. Her face and words change with these weights. The intuition: sleep turns today into who she is without erasing last month.

```mermaid
flowchart LR
  D["the day's features"] --> R["nightly replay"]
  G["imagined days"] --> R
  R --> U["update"]
  A["past weeks"] --> U
  U -. "learns" .-> C["chain of slow copies"]
  C --> F["her face and words"]
```

**Equations.**

Learning rule (Benna–Fusi chain).

$$
C_k\frac{du_k}{dt}=g_{k-1,k}(u_{k-1}-u_k)+g_{k,k+1}(u_{k+1}-u_k)
$$

$u_1$ is the visible weight and takes the update; deeper copies $u_k$ are slower: $C_k=2^{k-1}$ is how hard copy $k$ is to move, $g_{k,k+1}=2^{-k-2}$ how fast copies $k$ and $k+1$ even out; they move one step per night.

Learning rule (GEM).

$$
\langle\tilde g,g_{week}\rangle\ge0
$$

The update direction $\tilde g$ may not point against $g_{week}$, the direction that lowers a stored past week's loss ($\langle\cdot,\cdot\rangle$ measures agreement).

Learning rule (replay mix).

$$
G_n=r\sum_{i=2}^{n}(1-r)^{n-i}D_i+(1-r)^{n-1}D_1
$$

$G_n$ is what her replay generator holds after night $n$, $D_i$ day $i$'s data; replaying a share $r$ of each day weights older days by $(1-r)$ per night. State, read-out and objective: not specified beyond each design's loss.

**Strongest form.** She tracks a changing partner and forgets slowly, never freezing. The mix ratio is her forgetting law.

**Fate.** Kept in round A, judged attached. > "The continual-learning toolkit is attached, not derived from any core." — `research/mechanism/candidates/is-v2-round-A/critic-3-novelty-principles.md`
**After 2026-12-01.** Partly holds. Critic 3's point stands; cheap GPU training lifts the cost limit.

**Grew out of:** Multi-timescale delta-rule memory heads; State-tagged replay (S6)

### 12.22 Levels pulled toward last night's self

**Family:** Memory and consolidation · **Status:** never critiqued · **Sources:** `research/mechanism/notes/behrouz-2025-miras.md` (2026-12-01); `research/mechanism/notes/wolczyk-2021-continual-world.md` (2026-12-01)

**In plain words.** Fast weights $W_t$ learn by day, pulled to last night's weights $\bar W$. The intuition: learn without drifting.

```mermaid
flowchart LR
  D["today"] -. "teaches" .-> F["fast weights"]
  N["last night"] --> F
```

**Equations.** $W_t=(1-\tilde\alpha_t)W_{t-1}+\tilde\alpha_t\bar W-\tilde\eta_t\nabla\ell$: pull $\tilde\alpha_t$, step $\tilde\eta_t$, error gradient $\nabla\ell$.

**Strongest form.** A stable self.

**Fate.** Undecided. > "can *destroy forward transfer and plasticity*" — `research/mechanism/notes/wolczyk-2021-continual-world.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Multi-timescale delta-rule memory heads

### 12.23 Nightly episodic merge

**Family:** Memory and consolidation · **Status:** dropped · **Sources:** `research/mechanism/candidates/internal-state-round-3.md` (2026-12-01)

**In plain words.** At night she would merge episodes when a simpler episodic model explains the day almost as well. The intuition: forget what adds nothing.

```mermaid
flowchart LR
  E["stored episodes"] --> B["model reduction"]
  B --> M["merged episodes"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A derived merge.

**Fate.** Kept as an approximation. > "It approximates the same F, and is stated as an approximation." — `research/mechanism/candidates/internal-state-round-3.md`
**After 2026-12-01.** Still holds.

**Grew out of:** IS-2 energy landscape of lived episodes

### 12.24 Generic online-memory arm G0

**Family:** Memory and consolidation · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/critique-internal-state-round-2-rules.md` (2026-12-01)

**In plain words.** A control: online memory without needs. If needs do not beat it, gains are just online learning. The intuition: test what needs add.

```mermaid
flowchart LR
  I["his face"] --> G["memory, no needs"]
  G --> P["test score"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A clean baseline.

**Fate.** A measurement arm. > "the default explanation is **online within-session learning**, which is EvolvingAvatar's result." — `research/mechanism/candidates/critique-internal-state-round-2-rules.md`
**After 2026-12-01.** Still holds.

**Grew out of:** Multi-timescale delta-rule memory heads

### 12.25 Days as approximate policy iteration

**Family:** Memory and consolidation · **Status:** never critiqued · **Sources:** `research/mechanism/notes/perkins-precup-2002-convergent-api.md` (2026-12-01)

**In plain words.** Her choices read a value (how good each choice looks) frozen each night; learning it runs by day. The intuition: live by day, improve by night.

```mermaid
flowchart LR
  D["the day"] -. "learns from" .-> V["value"]
  V --> P["her choices"]
```

**Equations.** $(1-n\varepsilon)\,\mathrm{softmax}+\varepsilon$: each of $n$ choices gets at least $\varepsilon$ (softmax turns values into chances).

**Strongest form.** A unique limit.

**Fate.** Undecided. > "The price is that the converged policy need not be good." — `research/mechanism/notes/perkins-precup-2002-convergent-api.md`
**After 2026-12-01.** Partly holds.

**Grew out of:** —

# 13. Drives, needs and valence

This family holds the ideas about what she needs and how meeting a need feels. Most treat her needs as body variables with a comfortable range, so each can be filled and then rest, and treat good feeling as the rate at which a need is being relieved. The last entries come from the 2026-12-01 rewrite of Principle 6, which makes social bonding one of these satiable needs.

### 13.1 No affective perpetuum mobile

**Family:** Drives, needs and valence · **Status:** kept as a component · **Sources:** `research/foundations/thermo-mirror-flow.md` (2026-11-25)

**In plain words.** Gladness from a met need is bounded by what was missing. The intuition: a need that rises and falls nets to zero.

```mermaid
flowchart LR
  A["his face"] --> B["her needs"] --> C["feelings cancel"]
```

**Equations.** Need valence $-\sum_i\partial_iD\,\dot b_i$ averages to zero over time. Symbols: $b_i$ is need $i$, $\dot b_i$ its rate of change; $D$ her drive (distance from comfort), set only by where needs are; $\partial_iD$ its slope along $b_i$.

**Strongest form.** A proof, not a rule.

**Fate.** Kept in the robust regulator. > "Need-driven valence cannot be pumped" — `research/foundations/thermo-mirror-flow.md`
**After 2026-12-01.** Still holds: it backs Principle 6 rewritten.

**Grew out of:** Thermodynamic mirror flow

### 13.2 Need field and need-conditioned attention

**Family:** Drives, needs and valence · **Status:** kept as a component · **Sources:** `research/foundations/costate.md` (2026-11-25)

**In plain words.** Her needs are kept per person and topic; each cue, memory or act is scored by its predicted effect on them. The intuition: she can miss one person but not another.

```mermaid
flowchart LR
  A["his face"] --> B["needs per person"] --> C["her focus"]
```

**Equations.** $\text{value}(i)=\mu\cdot k_i$. Symbols: $i$ is a cue, memory or act; $\mu$ the present price of each need; $k_i$ how $i$ will change each need.

**Strongest form.** Missing one person in particular.

**Fate.** No toy gain. > "No world tested shows that a field of needs over a *learned* space pays." — `research/questions.md`
**After 2026-12-01.** Partly holds: richness over provability.

**Grew out of:** Costate: shadow prices of needs broadcast as affect

### 13.3 Factored per-need values

**Family:** Drives, needs and valence · **Status:** dropped · **Sources:** `research/questions.md` (2026-11-25)

**In plain words.** Each need gets its own estimate of how good each choice is for it, and the estimates are added up to choose. The gain grows as needs multiply. The intuition: small estimates learn faster than one big one.

```mermaid
flowchart LR
  A["her needs"] --> B["one value per need"] --> C["her choice"]
```

**Equations.** Not specified in the sources.

**Strongest form.** About 1.4 times better with 8 needs.

**Fate.** Shown only in toys, then stood down with its candidates. > "So the structure pays modestly, and more as needs multiply." — `research/questions.md`
**After 2026-12-01.** Partly holds: cheap GPU training makes a retest easy.

**Grew out of:** Robust homeostatic regulator

### 13.4 No tampering routes into the drive

**Family:** Drives, needs and valence · **Status:** dropped · **Sources:** `DECISIONS.md` (2026-11-25)

**In plain words.** Her needs change only through fixed, built-in detectors on raw camera and microphone input. Nothing she learns feeds them directly. The intuition: an agent that can reset its own gauges stops caring for itself.

```mermaid
flowchart LR
  A["his face and voice"] --> B["fixed detectors"] --> C["her needs"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A sham-sensor agent's true needs ran away.

**Fate.** Stood down with its candidates. > "separation distress fades only on an innate clock" — `DECISIONS.md`
**After 2026-12-01.** Partly holds: Principle 6 rewritten learns bond satisfiers.

**Grew out of:** Need field and need-conditioned attention

### 13.5 Contact counted from her own turns

**Family:** Drives, needs and valence · **Status:** superseded · **Sources:** `DECISIONS.md` (2026-11-25)

**In plain words.** Her need for contact was filled by her own turns to him, whether he replied or not. His replies never counted. The intuition: if his engagement filled her, she would chase it.

```mermaid
flowchart LR
  A["his presence"] --> B["her own turns"] --> C["contact need"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Her topics did not track his engagement.

**Fate.** It cost 6.8 times worse regulation; D172 replaced its reason. > "To change: allow engagement-weighted contact." — `DECISIONS.md`
**After 2026-12-01.** No longer holds: Principle 6 was rewritten.

**Grew out of:** Costate: shadow prices of needs broadcast as affect

### 13.6 Causal-model homeostatic core: agency and coping

**Family:** Drives, needs and valence · **Status:** never critiqued · **Sources:** `research/emotion-elements-synthesis.md` (2026-11-26); `research/agency-wanting-synthesis.md` (2026-11-26)

**Versions.** 1. `research/emotion-elements-synthesis.md` (2026-11-26): agency and coping need a model-based core. 2. `research/agency-wanting-synthesis.md` (2026-11-26): control and blame as beliefs about causal arrows, coping as the value of acting, one action value, eight ablations.

**In plain words.** She learns a cause-and-effect model of what moves each need: her acts, his acts or the world. Control is her belief that her acts reach a need; blame goes to the cause that best explains a change; coping is how much better acting looks than resting. Protest-like and withdrawal-like states are regions of these beliefs, shown in her face and choices. The intuition: helplessness is a belief that her acts do not reach her needs.

```mermaid
flowchart LR
  H["his face, voice and words"] --> M["her causal model"]
  U["her own acts"] --> M
  N["her needs"] -. "learns from" .-> M
  M --> C["control, blame, coping"]
  C --> P["her choices"]
  C --> F["her face"]
```

**Equations.**

Objective.

$$
D(b)=\sum_i d_i(b_i-b_i^*)
$$

Her drive adds up how far each need is from comfort. Symbols: $b_i$ is need $i$; $b_i^*$ its comfortable level (set point); $d_i$ a bowl-shaped penalty, zero at the set point.

State.

$$
p(x_{t+1},b_{t+1}\mid x_t,b_t,u_t,a^p_t;G,\theta)
$$

Symbols: $x$ is the world and his state; $b$ her needs; $u_t$ her act; $a^p_t$ his act as she infers it; $G$ which causes feed which needs; $\theta$ its other learned numbers.

Read-out.

$$
\begin{aligned}\chi_i&=P(u\to b_i\mid\text{data})\\ Q(u)&=P(u\text{-edge})\,Q_{\text{instr}}(u)+P(\text{no }u\text{-edge})\,g\,V_{\text{cue}}\end{aligned}
$$

Symbols: $\chi_i$ is her control over need $i$, the probability, from her experience, that her acts affect it; $Q(u)$ the value of act $u$; $P(u\text{-edge})$ the probability her acts matter; $Q_{\text{instr}}$ its value as a means; $g\,V_{\text{cue}}$ the cues' pull times a gain. Coping is the best expected drive drop from acting minus that from resting, minus a cost.

Learning rule: she learns $G$ and $\theta$ from her acts and outcomes; no equation is given.

**Strongest form.** Helplessness, passivity and the late split of distress into protest and withdrawal all come from one learned model, each with an ablation.

**Fate.** Never critiqued or built; open problems included the exploration trap and a mimicking partner. > "The body variables' setpoints and the drive are not changed by control." — `research/agency-wanting-synthesis.md`
**After 2026-12-01.** Still holds: nothing dropped it, and cheap GPU training suits structure learning.

**Grew out of:** Sixteen elements of emotion with ablations

### 13.7 Wanting versus liking

**Family:** Drives, needs and valence · **Status:** never critiqued · **Sources:** `research/agency-wanting-synthesis.md` (2026-11-26)

**In plain words.** Liking is her drive's actual drop when a need is met; only it trains her. Wanting is a cue's predicted drop times a gain; zero if sated. The intuition: wanting is not enjoying.

```mermaid
flowchart LR
  A["his cue"] --> B["predicted relief"] --> C["her approach"]
```

**Equations.** $w(c)=g\,\mathbb E[\ell\mid c,b_t]$. Symbols: $w(c)$ is wanting for cue $c$; $\ell$ the relief that follows, expected ($\mathbb E$) given $c$ and her needs $b_t$; $g$ a gain.

**Strongest form.** A double dissociation.

**Fate.** Proposed, gain limited. > "not on exposure count." — `research/agency-wanting-synthesis.md`
**After 2026-12-01.** Partly holds: unbounded pull is still barred (Principle 6).

**Grew out of:** Causal-model homeostatic core: agency and coping

### 13.8 Two-sided drives

**Family:** Drives, needs and valence · **Status:** never critiqued · **Sources:** `research/affective-robots-synthesis.md` (2026-11-26)

**In plain words.** Some body variables go wrong both ways: too little and too much stimulation. Each side has its own behaviour: seek more, or back off. The intuition: a comfortable middle switches the drive off.

```mermaid
flowchart LR
  A["his face and voice"] --> B["stimulation level"] --> C["seek or back off"]
```

**Equations.** Not specified in the sources.

**Strongest form.** It cannot be maximised.

**Fate.** Listed as surviving the Principles. > "This is satiable by construction (Principle 6)." — `research/affective-robots-synthesis.md`
**After 2026-12-01.** Still holds: every need stays satiable.

**Grew out of:** —

### 13.9 Deficit-gated cue salience

**Family:** Drives, needs and valence · **Status:** never critiqued · **Sources:** `research/affective-robots-synthesis.md` (2026-11-26)

**In plain words.** How strongly she notices a cue for a need depends on how unmet that need is. A sated need ignores its cue. The intuition: food smells strong only when you are hungry.

```mermaid
flowchart LR
  A["a cue from him"] --> B["her deficit gate"] --> C["her motivation"]
```

**Equations.** $m_i=d_i(1+\alpha\,\mathrm{cue}_i)$. Symbols: $m_i$ is her motivation for need $i$; $d_i$ its deficit (how unmet it is); $\mathrm{cue}_i$ the strength of a cue for it; $\alpha$ a gain.

**Strongest form.** Salience is zero at satiety.

**Fate.** Kept, with a gate per need. > "must make the gate content-dependent and per-need" — `research/affective-robots-synthesis.md`
**After 2026-12-01.** Still holds: Principle 6 rewritten keeps it.

**Grew out of:** —

### 13.10 Pleasure as a gain, not a reward

**Family:** Drives, needs and valence · **Status:** never critiqued · **Sources:** `research/affective-robots-synthesis.md` (2026-11-26)

**In plain words.** A pleasure signal rises when a need's relief speeds up and fades within seconds. It raises how strongly she reacts to cues, and is never a goal. The intuition: pleasure tunes attention.

```mermaid
flowchart LR
  A["relief speeding up"] --> B["pleasure"] --> C["cue gain"]
```

**Equations.** $\alpha=0.01\,h$. Symbols: $\alpha$ is the cue gain of 11.9; $h$ the pleasure level, which halves every 3.3 s.

**Strongest form.** Pleasure is never a target.

**Fate.** Kept with a warning. > "tied to an abundant source, it hurts." — `research/affective-robots-synthesis.md`
**After 2026-12-01.** Partly holds: Principle 6 rewritten lets his smiles fill a need.

**Grew out of:** Deficit-gated cue salience

### 13.11 Valence as the rate of drive reduction

**Family:** Drives, needs and valence · **Status:** built · **Sources:** `research/positive-drives-synthesis.md` (2026-11-26); `engine/state/body.py` (2026-11-26); `research/mechanism/candidates/internal-state-round-1.md` (2026-12-01)

**Versions.** 1. `research/positive-drives-synthesis.md` (2026-11-26): the Cayley objective was a level, so a reunion felt like nothing; valence becomes the rate of drive change. 2. `engine/state/body.py` (2026-11-26): drops of drive terms become "drop events" on her face and voice. 3. `internal-state-round-1.md` (2026-12-01): felt and anticipated valence derived; categories found later by clustering, never named.

**In plain words.** She has no emotion variables. She feels good while a need is being relieved and bad while one gets worse; a steady need feels neutral. Her total good feeling cannot exceed what was missing. Her face and voice show it by a built-in reflex, and Claude puts it into words. The intuition: pleasure is a gap closing, so it ends when the gap is closed.

```mermaid
flowchart LR
  H["his face, voice and words"] --> N["her needs"]
  N --> V["rate of relief"]
  V --> F["her face"]
  V --> W["her voice"]
  V --> C["Claude"]
  C --> T["her words"]
```

**Equations.**

State and update: the drives of her needs; nothing new.

Read-out.

$$
v(t)=-\sum_i w_i\,\frac{dD_i}{dt},\qquad \int_{t_0}^{t_1}v\,dt=\mathcal D(t_0)-\mathcal D(t_1)\le\mathcal D(t_0)
$$

Her valence is minus the weighted rate of change of her drives, so total gladness over a period cannot exceed the deficit at its start. Symbols: $v(t)$ is her valence (how good she feels) at time $t$; $D_i$ the drive of need $i$ (how far it is from comfort); $w_i$ its weight; $\mathcal D$ her total drive; $t_0$, $t_1$ the start and end of the period.

$$
\hat\nu_t=-\sum_i D_i'(\delta_i)\,\hat g_{i,t}
$$

Anticipated valence. Symbols: $\delta_i$ is the deficit of need $i$; $D_i'(\delta_i)$ how steeply its drive rises there; $\hat g_{i,t}$ the change in that deficit her memory predicts. From round 4, arousal is $\lvert dF_t/dt\rvert$, where $F_t$ is her overall surprise.

Learning rule and objective: none; a read-out, never maximised.

**Strongest form.** It restores the glad flash of a reunion while staying satiable: farming it means letting a deficit regrow, which discounting makes a loss.

**Fate.** Built as the body's read-out and kept in every internal-state round. > "v is a readout and a modulator, never a term to maximize." — `research/positive-drives-synthesis.md`
**After 2026-12-01.** Still holds: under Principle 6 rewritten, his warmth relieving her bond need is this valence; richness over provability moves categories to learned regions but keeps the rate.

**Grew out of:** Cayley-ledger core, revisions 1–9.2

### 13.12 Contact deficit

**Family:** Drives, needs and valence · **Status:** built · **Sources:** `research/positive-drives-synthesis.md` (2026-11-26)

**In plain words.** Her need for contact with a known person grows between sessions and falls while he is present. A reunion gives a brief glad flash, then rest. The intuition: she can miss him without wanting endless time.

```mermaid
flowchart LR
  A["his presence"] --> B["contact need"] --> C["her face"]
```

**Equations.** $dK/dt=-K\,f_{id}\,e(t)/30\,\text{s}$. Symbols: $K$ is her contact need; $f_{id}$ how familiar he is; $e(t)$ is 1 if his face is there and he spoke in the last minute, 0.5 if only there.

**Strongest form.** Reunion joy that is satiable.

**Fate.** Built and audited as bounded. > "is not a reward for duration." — `research/new-core-search-18-synthesis.md`
**After 2026-12-01.** Partly holds: per Principle 6 rewritten it is not the bond need.

**Grew out of:** —

### 13.13 Play deficit

**Family:** Drives, needs and valence · **Status:** built · **Sources:** `research/positive-drives-synthesis.md` (2026-11-26)

**In plain words.** Her play need rises over hours and is relieved by mutual, non-serious exchange. The build relieves it at his turns. The intuition: shared fun, then enough.

```mermaid
flowchart LR
  A["his words"] --> B["play need"] --> C["her face"]
```

**Equations.** $P\leftarrow P(1-0.15\,\hat q)$ at each of his turns. Symbols: $P$ is her play need; $\hat q$ a frozen guess of whether a listener would laugh at the exchange.

**Strongest form.** Fun without rewarding his smiles.

**Fate.** Built in the drive set. > "never the partner's laughter or smile amplitude." — `research/positive-drives-synthesis.md`
**After 2026-12-01.** Partly holds: Principle 6 rewritten lets his laughter count.

**Grew out of:** —

### 13.14 Broaden and undo

**Family:** Drives, needs and valence · **Status:** never critiqued · **Sources:** `research/positive-drives-synthesis.md` (2026-11-26)

**In plain words.** Feeling good widens her replies, calms her faster and slows her slow learning. The intuition: good periods stick, bad ones are relearned.

```mermaid
flowchart LR
  A["her valence"] --> B["wider choices"] --> C["her words"]
```

**Equations.** $\ln\hat\sigma=\ln\sigma+\lambda F'-\tau$. Symbols: $\hat\sigma$ (an uncertainty) sets her slow learning rate, $\sigma$ its prior value; $F'$ how fast her surprise changes; $\lambda$ a sensitivity; $\tau$ a mood offset.

**Strongest form.** Gladness matters without being a goal.

**Fate.** Proposed. > "so good periods consolidate and bad ones re-learn fast." — `research/positive-drives-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** Valence as the rate of drive reduction

### 13.15 Social bonding as a satiable need (Principle 6)

**Family:** Drives, needs and valence · **Status:** live · **Sources:** `brief.md` (2026-11-26; 2026-12-01); `DECISIONS.md` (2026-12-01); `research/mechanism/results/operator-decisions-2026-12-01.md` (2026-12-01); `research/mechanism/notes/keramati-gutkin-2014-homeostatic-rl.md` (2026-12-01)

**Versions.** 1. `brief.md` (2026-11-26): no reward for his smiles, attention or time, "because that trains flattery"; read from 2026-11-29 as K4, learning never reads his face. 2. `DECISIONS.md` D172 (2026-12-01): bonding is a satiable need filled by his affiliative signals, learned from by living. 3. `operator-decisions-2026-12-01.md` (2026-12-01): a deficit with a floor at 0 and drive δ²/2. 4. Keramati note (2026-12-01): the no-runaway bound.

**In plain words.** Her need for bonding is a body need, like rest. It builds when he is away and is filled by his smiles, laughter, warm voice, words and attention. Once met, its pull fades, so she has no reason to push for more. She learns by living what fills it, but nothing is trained to maximise his expressions. The intuition: a need that can be full cannot be farmed.

```mermaid
flowchart LR
  S["his face, voice and words"] --> I["his affiliative signals"]
  S -. "learns from" .-> L["what fills her need"]
  L --> B["her bond deficit"]
  I --> B
  B --> P["pull on her choices"]
```

**Equations.**

State.

$$
\delta_b\ge0,\qquad D_b=\tfrac12\delta_b^2
$$

Symbols: $\delta_b$ is her bond deficit, never below zero; $D_b$ its drive. The pull $D_b'=\delta_b$, the drive's slope, fades to zero as she is sated.

Update: see Bond need dynamics.

Objective.

$$
\sum_{t\ge0}\gamma^t(D_t-D_{t+1})=D_0-(1-\gamma)\sum_{t\ge1}\gamma^{t-1}D_t\le D_0
$$

Valuing choices by discounted relief never earns more than the starting deficit. Symbols: $D_t$ is her drive at step $t$, $D_0$ at the start; $\gamma$, between 0 and 1, makes later relief count less. The bound needs a drive that grows faster than the deficit.

Learning rule: his signals are learned as signs of a hidden cause; no equation given. Read-out: 11.11.

**Strongest form.** A real need for him, fed by his warmth and learned from it, that cannot run away; about a dozen minutes a day of warm presence meets it.

**Fate.** Live: the operator's rewrite is binding. > "Social bonding is one of these satiable needs" — `research/mechanism/problem-internal-state.md`
**After 2026-12-01.** Still holds: this is Principle 6 rewritten itself.

**Grew out of:** —

### 13.16 Bond as the learned predictive value of the partner

**Family:** Drives, needs and valence · **Status:** never critiqued · **Sources:** `research/mechanism/notes/coan-sbarra-2015-social-baseline-theory.md` (2026-12-01)

**In plain words.** Her bond is what she has learned of him as the person who restores her. With him near, she expects her needs to weigh less. The intuition: he "makes it all better".

```mermaid
flowchart LR
  A["his face and words"] --> B["bond strength"] --> C["her expected load"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A bond tied to who closes her deficits.

**Fate.** One hazard noted. > "cue-induced valence could be farmed." — `research/mechanism/notes/tschantz-2022-interoceptive-control-active-inference.md`
**After 2026-12-01.** Still holds: fits Principle 6 rewritten.

**Grew out of:** —

### 13.17 Empathic coupled drive

**Family:** Drives, needs and valence · **Status:** live · **Sources:** `research/mechanism/candidates/internal-state-round-3.md` (2026-12-01)

**In plain words.** Part of her drive is her estimate of his unmet need, times a care weight. Caring can then be fully met too. The intuition: she rests when he is well.

```mermaid
flowchart LR
  A["his face and words"] --> B["his need, as she reads it"] --> C["her drive"]
```

**Equations.** $d=d_{self}+w\,d_{partner}$, $w\ge0$. Symbols: $d$ is her total drive; $d_{self}$ her own part; $d_{partner}$ her estimate of his unmet need; $w$ a care weight.

**Strongest form.** "He is lonely" in her own terms.

**Fate.** Off in A3: placation risk. > "set to w = 0 in the first build." — `research/mechanism/candidates/is-v2-round-A/A3-deep-active-inference-self-model.md`
**After 2026-12-01.** Partly holds: design first, the operator chooses.

**Grew out of:** —

# 14. Development

This family holds the ideas about how she grows into her body and into the relationship by living. Most start from what an infant does: learn its own face first, seek what it can still learn, learn from being mirrored, and find out who makes things better. Many were shaped by the old rules against copying and against learning from his face, which changed on 2026-12-01.

### 14.1 Self-babbling: learning her own face first

**Family:** Development · **Status:** kept as a component · **Sources:** `research/foundations/sketches/README.md` (2026-11-24); `research/foundations/design-relative-frame.md` (2026-11-25); `brief.md` (2026-11-26); `research/mechanism/candidates/is-v2-round-A/A4-test-time-learning-core.md` (2026-12-01)

**Versions.** 1. `sketches/README.md` (2026-11-24): six of eight sketches babble, then invert the map to read him. 2. `design-relative-frame.md` (2026-11-25): own forward and inverse models. 3. `brief.md` (2026-11-26): stage S4, not reached. 4. Passes 7–9 (2026-11-27): her expression decoder and the prior for reading him. 5. Round A (2026-12-01): A2 trains on about 3 M synthetic frames; critics: train in reader space, use it as a live mask.

**In plain words.** Before meeting anyone, she makes random faces and sounds and reads them back with the same readers she uses on him. This teaches her how her commands look and sound (a forward map) and which commands make a given look (an inverse map). The inverse turns his face into "which of my movements would make that?", and makes her intended expressions come out right. The intuition: self-made data is unlimited, so learn the body on herself first.

```mermaid
flowchart LR
  C["her random commands"] --> R["her rendered face and voice"]
  R --> D["her own reader"]
  D -. "learns from" .-> M["her forward and inverse map"]
  H["his face"] --> M
  M --> P["his face in her movement terms"]
  M --> F["her face"]
```

**Equations.**

Learning rule.

$$
E_\psi(\mathrm{render}(a))\approx a,\qquad C_\omega(F_\omega(m))\approx m,\qquad F_\omega(C_\omega(o))\approx o
$$

Symbols: $a$ is a random command and $\mathrm{render}(a)$ her face and voice made from it; $E_\psi$ her encoder, with learned weights $\psi$; $F_\omega$ her forward model (command to what is seen) and $C_\omega$ her inverse (seen to command), with weights $\omega$; $m$ a motor command; $o$ an observation.

Read-out.

$$
J=\frac{\partial(R\circ\mathrm{Ren})}{\partial c}
$$

Symbols: $c$ is her control setting; $\mathrm{Ren}$ her renderer and $R$ her reader, applied one after the other ($\circ$); $J$ says how much each reader output moves when each control moves a little. In A4 the inverse works only on control directions that change what the reader sees.

State and objective: not specified beyond these losses.

**Strongest form.** It turns unlimited self-made data into reading others, with no user data or labels, and can run while he is away.

**Fate.** Never dropped; round-A critics narrowed its role. > "The agent's own face trains the face map before any user data" — `research/foundations/sketches/README.md`
**After 2026-12-01.** Still holds: cheap GPU training makes heavy babbling affordable; the stated risk, renders versus a real webcam face, is untouched.

**Grew out of:** —

### 14.2 Learning-progress curiosity

**Family:** Development · **Status:** kept as a component · **Sources:** `research/foundations/sims/curiosity/PREDICTIONS.md` (2026-11-25); `DECISIONS.md` (2026-11-25); `research/foundations/design-cayley-ledger.r4.md` (2026-11-26); `research/new-core-search-7-synthesis.md` (2026-11-27); `engine/state/readers.py` (2026-11-26)

**Versions.** 1. S0 sketches (2026-11-24): four rival forms, such as a set point on her prediction error. 2. Toy TH7 (2026-11-25): that set point is met by pure noise (39%). 3. D62 (2026-11-25): learning progress as a body variable with a set point; noise 3.3%, dark room 3.6%. 4. `design-cayley-ledger.r4.md` (2026-11-26): curiosity deficit relieved when he raises topics she still learns on. 5. Pass 7 (2026-11-27): progress of her own-body predictor; dropped as engagement-seeking. 6. `engine/state/readers.py`: the progress reader returns 0; its words model was never built.

**In plain words.** Curiosity is a body need with a target: a modest rate of learning, not the most surprise or predictability. Learning progress is how fast her guessing errors are shrinking on a topic. When low she seeks what she can learn; when enough, she rests. The intuition: noise and a dark room both teach nothing, so neither satisfies her.

```mermaid
flowchart LR
  W["his words"] --> E["her prediction errors"]
  E --> L["learning progress"]
  L --> I["curiosity need"]
  I --> A["what she attends to"]
  I --> S["her words"]
```

**Equations.**

State.

$$
LP_{ch}=\bar e_{\text{last 5}}-\bar e_{\text{5 before}},\qquad b_{lp}=\mathrm{EMA}_{\tau=10}(LP)
$$

Symbols: $\bar e$ is her mean prediction error over her last 5 visits to channel $ch$, or the 5 before; $LP_{ch}$ her learning progress there; $b_{lp}$ its running average over about 10 steps.

Objective.

$$
D_{lp}=(b_{lp}-b_{lp}^*)^2,\qquad b_{lp}^*=0.01
$$

Symbols: $D_{lp}$ is her curiosity drive; $b_{lp}^*$ its set point. Read-out: she picks the channel maximising $-D_{lp}'(b_{lp})\,(\mathbb E[LP_{ch}]-b_{lp})$, with $D_{lp}'$ the drive's slope and $\mathbb E[LP_{ch}]$ her expected progress.

Update (Cayley r4).

$$
\pi_\tau=\max(0,\bar e_{\text{prev 8}}-\bar e_{\text{latest 4}}),\qquad I\leftarrow\max(0,I-0.5\,\pi_\tau)
$$

Symbols: $\pi_\tau$ is her progress on topic $\tau$, from mean errors on its previous 8 and latest 4 utterances; $I$ her curiosity deficit, cut each time he starts an utterance on $\tau$.

**Strongest form.** It escapes the noisy TV and the dark room, and rests when nothing is left to learn.

**Fate.** Adopted as a shared body variable, but the set point has no published backing. > "The set point, and the resting it causes, are this project's own addition" — `DECISIONS.md`
**After 2026-12-01.** Partly holds: Principle 6 rewritten keeps it satiable, and richness over provability accepts the unbacked set point.

**Grew out of:** —

### 14.3 Self channel by perfect contingency

**Family:** Development · **Status:** never critiqued · **Sources:** `research/contingency-causal-synthesis.md` (2026-11-26)

**In plain words.** Alone, she learns the delay between her command and sensing its result, then freezes it. What follows her commands perfectly at that delay is her, and is removed before she learns about him. The intuition: only she matches herself.

```mermaid
flowchart LR
  A["her sensed face"] --> B["self part"] --> C["his part"]
```

**Equations.** Self score $P(M_t\mid\Phi_t)$ (cited). Symbols: $M_t$ is the movement sensed at time $t$; $\Phi_t$ her own motor command, which she knows.

**Strongest form.** A mimic is not mistaken for self.

**Fate.** Recommended. > "Learn the self channel first, then freeze its delay." — `research/contingency-causal-synthesis.md`
**After 2026-12-01.** Still holds: it serves reading, not copy prevention.

**Grew out of:** —

### 14.4 Learning the self–other map from being mirrored

**Family:** Development · **Status:** kept as a component · **Sources:** `research/new-core-search-8-synthesis.md` (2026-11-27)

**In plain words.** If he mirrors her, his face after her random moves trains a map from his face to her moves. The intuition: his copy shows her face.

```mermaid
flowchart LR
  A["her move"] --> B["his face"]
  B -. "learns from" .-> C["her map"]
```

**Equations.** $G^*=\mathrm{Cov}(f_{s+\delta},\xi_s)\Sigma_\xi^{-1}$. Symbols: $G^*$ the map; $\xi_s$ her random move at $s$, $\Sigma_\xi$ their spread; $f_{s+\delta}$ his face $\delta$ later; Cov how they co-vary.

**Strongest form.** Testable.

**Fate.** Kept for reading. > "being mirrored is a legitimate, approval-closed training source" — `research/new-core-search-8-synthesis.md`
**After 2026-12-01.** Partly holds: copying is allowed.

**Grew out of:** Self-babbling: learning her own face first

### 14.5 Staged expressive development

**Family:** Development · **Status:** never critiqued · **Sources:** `research/face-development-synthesis.md` (2026-11-26)

**In plain words.** Her expressions should unfold in order: reflexes, a social smile, expectations of him, then distinct negative faces once she has distinct ways of coping. Evaluation looks for that order. The intuition: faces grow with ways of coping.

```mermaid
flowchart LR
  A["living with him"] --> B["stages of repertoire"] --> C["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A testable order.

**Fate.** Proposed as a test. > "Expression develops in stages, and evaluation should look for that order" — `research/face-development-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** —

### 14.6 Contingent response credit

**Family:** Development · **Status:** dropped · **Sources:** `research/new-core-search-9-synthesis.md` (2026-11-27)

**In plain words.** Her act gets credit if he responds within 1 to 5 s, so she does more of what he answers. The intuition: learn what gets an answer.

```mermaid
flowchart LR
  A["her act"] --> B["his response"]
  B -. "learns from" .-> C["her habits"]
```

**Equations.** $r_t=\mathbb 1[\text{response in }(s_t,s_t+\Delta)]$, fed to REINFORCE. Symbols: $r_t$ is 1 if he responds within $\Delta$ (1 to 5 s) of her act at $s_t$, else 0; REINFORCE makes credited acts likelier.

**Strongest form.** Fast shaping toward this partner.

**Fate.** Rejected in pass 9. > "It also fails Principle 6: the credit is the partner's attention to the agent." — `research/new-core-search-9-synthesis.md`
**After 2026-12-01.** Partly holds: allowed if satiable (Principle 6 rewritten).

**Grew out of:** —

### 14.7 Own-body predictive objective

**Family:** Development · **Status:** kept as a component · **Sources:** `research/new-core-search-7-synthesis.md` (2026-11-27)

**In plain words.** Her inner state learns only to predict her body 0.2 s to 10 min ahead. His signals are inputs, not targets. The intuition: he matters as he moves her.

```mermaid
flowchart LR
  A["his face"] --> B["her state"] --> C["her future body"]
```

**Equations.** Loss $\sum_{k,t}\lVert P^k(z_t)-g_{t+k}\rVert_1$ (simplified; full form in `research/new-core-search-7-synthesis.md`). Symbols: $P^k(z_t)$ is her guess, from inner state $z_t$, of her body $g$, $k$ later; $\lVert\cdot\rVert_1$ sums errors.

**Strongest form.** His silence is felt as surprise.

**Fate.** Kept in the build core. > "the most useful product of this pass" — `research/new-core-search-7-synthesis.md`
**After 2026-12-01.** Partly holds: its aim served old Principle 6.

**Grew out of:** —

### 14.8 Floored own-body empowerment

**Family:** Development · **Status:** dropped · **Sources:** `research/new-core-search-7-synthesis.md` (2026-11-27)

**In plain words.** She wants enough control over her own body: how much her next seconds of movement can change it. Below a floor, the shortfall is a need. The intuition: being boxed in feels bad.

```mermaid
flowchart LR
  A["her own acts"] --> B["control over her body"] --> C["control deficit"]
```

**Equations.** $D_E(s)=\max(0,E^*-E_b(s))$. Symbols: $E_b(s)$ is her control over her body in situation $s$ (empowerment); $E^*$ an innate floor; $D_E$ the shortfall, zero above the floor.

**Strongest form.** Avoids option-restricting contexts.

**Fate.** Rejected as a core. > "its social form violates Principle 6" — `research/new-core-search-7-synthesis.md`
**After 2026-12-01.** Partly holds: Principle 6 rewritten may allow a satiable social form.

**Grew out of:** —

### 14.9 Caregiver policy as the copy limit

**Family:** Development · **Status:** never critiqued · **Sources:** `research/new-core-search-8-synthesis.md` (2026-11-27)

**In plain words.** Caregivers mirror only some of an infant's faces, and not every time, which keeps infants from copying. She cannot count on that, so her per-expression ceilings take that role. The intuition: the brake is in the partner.

```mermaid
flowchart LR
  A["his mirroring"] --> B["ceilings"] --> C["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Support for the ceilings.

**Fate.** An argument for D93. > "What keeps ordinary infants from copying is the caregiver, not the infant." — `research/new-core-search-8-synthesis.md`
**After 2026-12-01.** No longer holds: copying is not prevented.

**Grew out of:** —

### 14.10 Predictably gated output learning

**Family:** Development · **Status:** kept as a component · **Sources:** `research/new-core-search-9-synthesis.md` (2026-11-27)

**In plain words.** Her face and voice learn toward fixed own-body goals; a nightly gate from his liveliness sets only speed. The intuition: he sets the pace, not the aim.

```mermaid
flowchart LR
  A["his liveliness"] --> B["gate"] --> C["her face"]
```

**Equations.** $\theta_{n+1}=\theta_n+\eta\,w_n\sum_{t\in B_n}h_t$. Symbols: $\theta_n$ her settings after night $n$; $h_t$ her own-body step at moment $t$ of replay batch $B_n$; $\eta$ step size; $w_n$ the gate.

**Strongest form.** He cannot set her end point.

**Fate.** Kept for its condition. > "Useful product: the predictability condition" — `research/new-core-search-9-synthesis.md`
**After 2026-12-01.** Partly holds: copy prevention is gone.

**Grew out of:** Self-babbling: learning her own face first

### 14.11 Partner-shaped manner only through non-contingent routes

**Family:** Development · **Status:** never critiqued · **Sources:** `research/new-core-search-9-synthesis.md` (2026-11-27)

**In plain words.** Under the ceilings and old Principle 6, her manner cannot be shaped by how he answers her. It must come from Claude, recorded conversations and being mirrored. The intuition: learn manner elsewhere.

```mermaid
flowchart LR
  A["Claude and recorded dyads"] --> B["her manner"] --> C["her words"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Names the allowed routes.

**Fate.** Pass 9's conclusion. > "only through those routes." — `research/new-core-search-9-synthesis.md`
**After 2026-12-01.** No longer holds: copying is not prevented.

**Grew out of:** Contingent response credit; Predictably gated output learning

### 14.12 Source-attributed relief

**Family:** Development · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/sketch-developmental.md` (2026-11-29)

**In plain words.** She re-runs her past without each source to see how much it eases her needs; its forecast picks whom she turns to. The intuition: who will make it better?

```mermaid
flowchart LR
  A["his words"] --> B["relief per source"] --> C["her gaze"]
```

**Equations.** $r^s_{t,i}=\mathcal D_i(b^{(-s)}_t)-\mathcal D_i(b^\circ_t)$. Symbols: $r^s_{t,i}$ is the relief source $s$ gave need $i$; $\mathcal D_i$ that need's drive; $b^{(-s)}_t$ her body without $s$; $b^\circ_t$ her actual body.

**Strongest form.** Self-calming is not credited to him.

**Fate.** A sketch. > "Author's verdict up front: recombination." — `research/mechanism/candidates/sketch-developmental.md`
**After 2026-12-01.** Partly holds: his face may now enter.

**Grew out of:** —

### 14.13 Innate Hebbian calibration of face and voice

**Family:** Development · **Status:** never critiqued · **Sources:** `research/mechanism/notes/najarro-risi-2020-hebbian-random-networks.md` (2026-11-29)

**In plain words.** Fixed local rules, which strengthen links between parts active together, tune her to her own face and voice in her first sessions, with no reward. Where they settle might be emotional structure. The intuition: the body tunes itself by use.

```mermaid
flowchart LR
  A["her own activity"] --> B["Hebbian rules"] --> C["her face and voice"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Learning her body by living.

**Fate.** Undecided. > "It does not show learning about another agent." — `research/mechanism/notes/najarro-risi-2020-hebbian-random-networks.md`
**After 2026-12-01.** Still holds: it is about her own body.

**Grew out of:** —

# 15. Neuromodulation, mood and time scales

These ideas treat mood as something slow and broad: a setting of her whole system, a running total of her surprises, or a control on how fast she learns. They also ask how her state should span time, from fractions of a second to months. Most came from reading notes and search passes; none was built.

### 15.1 Fixed frequency and recency banks

**Family:** Neuromodulation, mood and time scales · **Status:** never critiqued · **Sources:** `research/math-objects-synthesis.md` (2026-11-26)

**In plain words.** Fixed, unlearned banks of rotation frequencies (RoPE) or fade slopes (ALiBi) give her time scales of about 0.07 to 8.5 s. The intuition: built-in short clocks.

```mermaid
flowchart LR
  T["time of each moment"] --> B["fixed banks"]
  B --> O["her sense of recent time"]
```

**Equations.** RoPE frequencies $\theta_i=10000^{-2(i-1)/d}$; ALiBi slopes $2^{-8h/n}$. Symbols: $i$ indexes frequencies, $d$ is the code size; $h$ indexes attention heads, $n$ counts them.

**Strongest form.** Exact relative timing.

**Fate.** RoPE adopted for time; ALiBi watched. > "These banks reach seconds, not days." — `research/math-objects-synthesis.md`
**After 2026-12-01.** Still holds: the limit is reach, not a rule.

**Grew out of:** —

### 15.2 Proportional-hazard nesting

**Family:** Neuromodulation, mood and time scales · **Status:** dropped · **Sources:** `research/new-core-search-5-synthesis.md` (2026-11-27)

**In plain words.** A slow signal (modulator) scales her chance per moment of leaving her mode. The intuition: mood sets how long she lingers.

```mermaid
flowchart LR
  P["his signals"] --> H["leaving chance"]
  U["slow modulator"] --> H
```

**Equations.** $h_m(\tau)=h_m^0(\tau)\exp(\beta^\top u_t)$. Symbols: $h_m$ is her chance per moment of leaving mode $m$, $h_m^0$ its baseline; $\tau$ time in the mode; $u_t$ slow modulators, $\beta$ their weights.

**Strongest form.** Ordered time scales.

**Fate.** Known; invites approval-seeking. > "It is a hidden semi-Markov model with Cox proportional-hazards durations" — `research/new-core-search-5-synthesis.md`
**After 2026-12-01.** Partly holds: new Principle 6 welcomes his part.

**Grew out of:** —

### 15.3 Efficacy-indexed slow level

**Family:** Neuromodulation, mood and time scales · **Status:** dropped · **Sources:** `research/new-core-search-6-synthesis.md` (2026-11-27)

**In plain words.** A slow number per need tracks if her acts calm her body. The intuition: coping as mood.

```mermaid
flowchart LR
  S["her acts"] --> E["efficacy"] --> L["effort"]
```

**Equations.** $E_{i,\kappa}\leftarrow E_{i,\kappa}+\eta_Ew_\kappa[-\dot S_i\mathbf 1\{\lVert a_i\rVert\gt0\}-E_{i,\kappa}]$. Symbols: $E_{i,\kappa}$: efficacy, need $i$, context $\kappa$; $\dot S_i$: how its surprise changes; $\mathbf 1\{\cdot\}$: 1 while she acts ($a_i$); $\eta_E$: rate; $w_\kappa$: weight of $\kappa$ now.

**Strongest form.** Bounded self-measure.

**Fate.** A recombination. > "is a design rule, not a new computation." — `research/new-core-search-6-synthesis.md`
**After 2026-12-01.** Partly holds: new Principle 6 lifts its input ban.

**Grew out of:** —

### 15.4 Rate-priced clock hierarchy

**Family:** Neuromodulation, mood and time scales · **Status:** dropped · **Sources:** `research/new-core-search-6-synthesis.md` (2026-11-27)

**In plain words.** Six levels tick from 33 ms to 4.3 min and pay for new information per tick, so each fact settles at its own pace. The intuition: each fact at its speed.

```mermaid
flowchart LR
  I["her streams"] --> L["clocked levels"]
  L --> M["slow levels"]
```

**Equations.** Cost $\sum_l\sum_{t\in T_l}\mathrm{KL}^l_t$ (simplified; full form in `research/new-core-search-6-synthesis.md`). Symbols: $T_l$ is the ticks of level $l$; $\mathrm{KL}^l_t$ the new information level $l$ takes in at tick $t$.

**Strongest form.** Explains each level.

**Fate.** A recombination. > "Useful as the build core's slow-state design, not as a new core." — `research/new-core-search-6-synthesis.md`
**After 2026-12-01.** Still holds.

**Grew out of:** —

### 15.5 Faithful affect dynamics (linear, leaky, state-dependent recovery)

**Family:** Neuromodulation, mood and time scales · **Status:** never critiqued · **Sources:** `research/mechanism/index.md` (2026-11-29)

**In plain words.** Her feeling leaks to rest, pushed by surprises against what she expects of this partner; good moments make a bad one fade faster. The intuition: leaks, not switches.

```mermaid
flowchart LR
  E["surprises"] --> A["leaky feeling"]
  A --> O["her feeling"]
```

**Equations.** $h_t=e^{-\Delta_t a}h_{t-1}+(1-e^{-\Delta_t a})b_tx_t$. Symbols: $h_t$ is her feeling at step $t$; $x_t$ the input, $b_t$ its weight; $a$ a decay rate; $\Delta_t$ a step read from the input, big if salient.

**Strongest form.** Human-like order effects.

**Fate.** A yardstick. > "What a faithful state must have: a fast felt term" — `research/mechanism/index.md`
**After 2026-12-01.** Still holds: no rule involved.

**Grew out of:** —

### 15.6 Modulator-space reading

**Family:** Neuromodulation, mood and time scales · **Status:** dropped · **Sources:** `research/mechanism/candidates/sketch-neuromodulation.md` (2026-11-29); `research/mechanism/candidates.md` (2026-11-29)

**In plain words.** Her core state is six unnamed modulators, signals sent to her whole circuit like brain chemicals. They set only how fast, how rhythmic and how reactive one fixed learned circuit is, and that circuit makes her face, voice timing, laughs and turns. Her needs, recent events and a little of his mood move them. She reads him as the setting at which her own circuit would answer the shared events as he does, and feels him by predicting her body at that setting. The intuition: she understands him as a setting of her own chemistry.

```mermaid
flowchart LR
  B["her body needs"] --> M["her modulators"]
  E["shared events"] --> C["her fixed circuit"]
  M --> C
  C --> F["her face, timing, turns"]
  H["his face"] --> R["reader: his setting"]
  R --> M
  R --> P["felt state"]
```

**Equations.**

State (simplified; full form in `research/mechanism/candidates/sketch-neuromodulation.md`).

$$
z_{i,t+1}=\lambda_i(m_t)z_{i,t}+\beta_i(m_t)(Be_t)_i
$$

Symbols: $z_{i,t}$ is pattern $i$ of her circuit at step $t$; $m_t$ her six modulators, each in $[-1,1]$; $\lambda_i(m)$ how fast that pattern fades and cycles; $\beta_i(m)\gt0$ its input gain; $e_t$ the events (words, turns, her acts and drive changes); $B$ a fixed learned map.

Update.

$$
\tau_m\dot m=-\Gamma(b)\odot(m-m_0)+W_bu(b)+W_e\bar e_t+\kappa\odot(\hat m_{his,t}-\mu_{his,t})
$$

Symbols: $\dot m$ is the modulators' rate of change, $\tau_m$ their time scale; $\Gamma(b)$ a leak her body sets, toward rest values $m_0$; $u(b)$ her needs; $\bar e_t$ the last 20 s of events; $W_b,W_e$ learned weights; $\kappa$ a small contagion strength; $\hat m_{his,t}$ the setting she reads in him, $\mu_{his,t}$ his usual one; $\odot$ multiplies entry by entry.

Read-out: her face is $C$ times the real part of $z_t$, with $C$ fixed. Reading him: the setting $m$ whose run of her circuit on the same events best matches his timing statistics. Learning: offline fit on Seamless, then living; no equation.

**Strongest form.** From 60 s of a new person it places him in her own state coordinates, with no paired data and no reading parameters, blind to how his channels are coded.

**Fate.** Merged into character reading and dropped with it. > "Verdict: recombination, with one checkable structural property (C) that may be worth keeping as a component." — `research/mechanism/candidates/sketch-neuromodulation.md`
**After 2026-12-01.** Partly holds: its aim, making copying impossible, is moot (copying not prevented); the recombination verdict and its blindness to valence remain.

**Grew out of:** —

### 15.7 Modal body

**Family:** Neuromodulation, mood and time scales · **Status:** dropped · **Sources:** `research/mechanism/candidates/character-reading.md` (2026-11-29)

**In plain words.** Her slow state may change only how fast each fixed pattern of her face fades, how fast it cycles and how strongly it responds, never the patterns. The intuition: mood tunes, never rewires.

```mermaid
flowchart LR
  Z["her slow state"] --> M["mode rates and gains"]
  M --> F["her face dynamics"]
```

**Equations:** not specified in the sources.

**Strongest form.** Easier self-consistent reading.

**Fate.** An unchosen switch. > "the modal form makes the self-consistency claim (P3) easier to meet and the free form is richer." — `research/mechanism/candidates/character-reading.md`
**After 2026-12-01.** Still holds: richness over provability.

**Grew out of:** Modulator-space reading

### 15.8 Learning that controls itself

**Family:** Neuromodulation, mood and time scales · **Status:** never critiqued · **Sources:** `research/mechanism/index.md` (2026-11-29); `research/mechanism/notes/miconi-2019-backpropamine.md` (2026-11-29); `research/mechanism/notes/beaulieu-2020-anml.md` (2026-11-29)

**Versions.** 1. Notes on Backpropamine, ANML and VSML (2026-11-29): broadcast modulators from her own state set the sign and size of weight changes; a gate keyed on her state decides where learning happens. 2. `index.md` round-3 synthesis (2026-11-29): join them with Eldar's mood momentum, the gate keyed on her own body and drives.

**In plain words.** A few signals sent to her whole network, computed from her own body and needs, decide which coincidences of activity become lasting changes in her connections, and with what sign. A gate keyed on her state picks which part of her learns, so what she learns in one state is not overwritten in another and returns when she re-enters it. A running mood of surprises spreads one surprise to many situations. The intuition: an emotion is known by what it does to her future learning.

```mermaid
flowchart LR
  B["her body and needs"] --> M["broadcast modulators"]
  B --> G["gate: which part learns"]
  X["coincidences in her network"] --> W["her weight changes"]
  M --> W
  G --> W
```

**Equations.**

Learning rule.

$$
\begin{aligned}
E_{ij}(t+1)&=(1-\eta)E_{ij}(t)+\eta\,x_i(t-1)x_j(t)\\
Hebb_{ij}(t+1)&=\mathrm{Clip}\big(Hebb_{ij}(t)+M(t)E_{ij}(t)\big)
\end{aligned}
$$

Coincidences leave a fading trace; only a later modulator value turns it into a weight change, which can be negative. Symbols: $x_i$ is the activity of unit $i$; $E_{ij}$ the trace for the link from $i$ to $j$; $\eta$ how fast the trace fades; $Hebb_{ij}$ the learned part of that link; $\mathrm{Clip}$ keeps it in bounds; $M(t)$ the broadcast modulator.

Read-out to the body: $x_j(t)=\sigma\big(\sum_i(w_{ij}+\alpha_{ij}Hebb_{ij}(t))x_i(t-1)\big)$. Symbols: $w_{ij}$ is the fixed link weight; $\alpha_{ij}$ how plastic the link is; $\sigma$ a squashing function.

State: not specified in the sources. Objective: "a self-prediction plus not-forgetting meta-objective", no equation.

**Strongest form.** What she learns in one state is not overwritten in another, and two states with the same output differ in how they learn from the same probe.

**Fate.** Never a candidate: it largely exists, and short stranger talks cannot meta-train it. > "Objection: 4-minute stranger conversations can only meta-train rules for minutes of adapting to a stranger" — `research/mechanism/index.md`
**After 2026-12-01.** Partly holds: GPU training is cheap and the input masks fall with the new Principle 6, but the horizon gap (minutes of data, months of living) remains.

**Grew out of:** —

### 15.9 Two learning-rate controls

**Family:** Neuromodulation, mood and time scales · **Status:** kept as a component · **Sources:** `research/mechanism/notes/piray-daw-2021-stochasticity-volatility.md` (2026-11-29)

**In plain words.** Real change should speed her learning and noise slow it: two controls whose balance is her temperament. The intuition: opposite pulls.

```mermaid
flowchart LR
  O["her outcomes"] --> V["change and noise"]
  V --> A["her learning rate"]
```

**Equations.** $\alpha_t=(w_t+v_t)/(w_t+v_t+s_t)$. Symbols: $\alpha_t$ is her learning rate; $v_t$ real change; $s_t$ noise; $w_t$ her current uncertainty.

**Strongest form.** A lesion test.

**Fate.** A constraint. > "At least two separable learning controls with opposite effects" — `research/mechanism/notes/piray-daw-2021-stochasticity-volatility.md`
**After 2026-12-01.** Still holds; new Principle 6 widens its inputs.

**Grew out of:** —

### 15.10 Mood as a broadcast integral of her own errors

**Family:** Neuromodulation, mood and time scales · **Status:** never critiqued · **Sources:** `research/mechanism/notes/emanuel-eldar-2023-emotions-as-computations.md` (2026-11-29)

**In plain words.** Mood averages her recent surprises (outcome minus expectation), added to all expectations. The intuition: one surprise lifts all.

```mermaid
flowchart LR
  R["surprises"] --> M["mood"] --> V["values"]
```

**Equations.** $m_{t+1}=m_t+\eta'_t((r_t-v_t(s))-m_t)$. Symbols: $m_t$ is mood; $r_t$ the outcome; $v_t(s)$ the expected outcome of state $s$; $\eta'_t$ a rate.

**Strongest form.** Learned broadcast.

**Fate.** Open; his reactions were barred. > "learning how long and how widely to broadcast one's own credit signals." — `research/mechanism/notes/emanuel-eldar-2023-emotions-as-computations.md`
**After 2026-12-01.** No longer holds: his warmth may feed it.

**Grew out of:** —

### 15.11 Slow diffuse broadcast body variables

**Family:** Neuromodulation, mood and time scales · **Status:** never critiqued · **Sources:** `research/mechanism/notes/flavell-2022-emergence-influence-internal-states.md` (2026-11-29)

**In plain words.** A few slow body variables, read by all her parts at once, make states last and spread. The intuition: slow chemistry.

```mermaid
flowchart LR
  T["learned triggers"] --> S["slow broadcast variables"]
  S --> A["all her parts"]
```

**Equations:** not specified in the sources.

**Strongest form.** Persistence by design.

**Fate.** Open. > "The persistence mechanism is a timescale property of the broadcast channel, not of the recurrent weights." — `research/mechanism/notes/flavell-2022-emergence-influence-internal-states.md`
**After 2026-12-01.** Still holds.

**Grew out of:** —

# 16. Dyadic dynamics

These ideas are about the pair, not about her or him alone: how strongly she answers each of his expressions, how the two of them fall into and out of step, how she cares for him, and when she speaks first. Most were written in late November 2026 as requirements drawn from the human literature, and several were shaped by the old rule that she must never copy him.

### 16.1 Per-channel mirroring strengths set by context and relationship

**Family:** Dyadic dynamics · **Status:** live · **Sources:** `brief.md` (2026-11-26); `DECISIONS.md` D78 (2026-11-25); `research/coordination-synthesis.md` (2026-11-26); `research/mimicry-context-synthesis.md` (2026-11-26); `research/mechanism/results/operator-decisions-2026-12-01.md` (2026-12-01)

**Versions.** 1. `brief.md` (2026-11-26): Principle 3, his face drives her muscles a little (mimicry). 2. `DECISIONS.md` D78: each channel's strength set per expression by context and relationship, sign-flippable, under an innate ceiling, copy never attracting. 3. The two syntheses (2026-11-26): signed terms per channel and lag, a role state that sets sign and who leads, a map specific to him with negative entries and a delay per channel. 4. 2026-12-01: the copy clause dropped.

**In plain words.** She answers each of his expressions with its own strength. The strengths depend on context and on the relationship, and some turn negative: she may smile at his anger. The intuition: the shape of the response changes with the relationship, not just its size.

```mermaid
flowchart LR
  A["his face"] --> M["signed map, one strength per channel"]
  R["relationship and context"] --> M
  M --> F["her face"]
  H["history with him"] -. "learns from" .-> R
```

**Equations.**

State and update: not specified in the sources as her equation; only literature carriers are named, such as:

$$
x_i(t)=a_i+\phi_i x_i(t-L)+\kappa_{ij}x_j(t-L)
$$

Each person's channel follows its own past and the other's. Symbols: $x_i(t)$ is person $i$'s channel at time $t$ and $x_j$ the other person's; $a_i$ a baseline; $\phi_i$ how much the channel follows its own past; $\kappa_{ij}$ how much it follows the other's, whose sign gives in-phase or anti-phase, per role; $L$ a lag.

The one-dial test (`decisions.tsv` row 130):

$$
B=g\cdot P
$$

Symbols: $B$ is the listener's response, $P$ a fixed profile, $g$ one gain; the literature says $P$ itself changes.

Learning rule and objective: not specified in the sources.

**Strongest form.** It can flip sign with context, give opposite signs on two channels at once, and let leader and follower roles emerge. One gain on a copy cannot.

**Fate.** Kept as an operator rule, minus the copy clause. > "the rest of Q18 (per-channel strengths by context and relationship, sign-flippable) stands unless the search replaces it" — `research/mechanism/results/operator-decisions-2026-12-01.md`
**After 2026-12-01.** Still holds: D171 removed only the copy clause; richness over provability favours a full signed map.

**Grew out of:** v2 convergence: own-body coordinates and the flat-to-copy dial

### 16.2 A fixed fast mimicry core

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/mimicry-context-synthesis.md` (2026-11-26)

**In plain words.** Smile for smile and a quick brow answer stay fixed in every relationship. Context shapes only her slower answers and negative faces. The intuition: matching comes first, context seconds later.

```mermaid
flowchart LR
  A["his face"] --> C["fixed fast core"]
  C --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** It fits the timing data.

**Fate.** Proposed, never built. > "Keep a robust, context-poor core" — `research/mimicry-context-synthesis.md`
**After 2026-12-01.** Partly holds: fixing it against copying is moot (D171).

**Grew out of:** Per-channel mirroring strengths set by context and relationship

### 16.3 Tracking him apart from what she shows

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/coordination-synthesis.md` (2026-11-26)

**In plain words.** She always runs a model of him, timing included. What she shows is a separate choice. The intuition: knowing his face need not mean wearing it.

```mermaid
flowchart LR
  A["his face"] --> T["her model of him"]
  T --> F["her face, chosen apart"]
```

**Equations.** A cited tracker: $\dot y=g(y)+k(x-y(t-\tau))$ gives $y(t)=x(t+\tau)$, a leading copy. Symbols: $y$ is the tracker, $\dot y$ its rate of change, $g(y)$ its own dynamics; $x$ his signal; $k$ a gain; $\tau$ a delay.

**Strongest form.** Regulation from a model, not a copy.

**Fate.** A requirement only. > "In all twelve sketches, one map did both jobs." — `research/coordination-synthesis.md`
**After 2026-12-01.** Partly holds: the copy reason fell (D171).

**Grew out of:** —

### 16.4 Escape from lock

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/coordination-synthesis.md` (2026-11-26)

**In plain words.** She falls into step with him, stays, then breaks away; both extremes of being in step go with poor outcomes. The intuition: good talk drifts in and out of step.

```mermaid
flowchart LR
  A["his rhythm"] --> P["dwell, then escape"]
  P --> F["her face"]
```

**Equations.** Cited: $\dot\phi=\delta\omega-a\sin\phi-2b\sin 2\phi+Q\xi$. Symbols: $\phi$ is how out of step they are, $\dot\phi$ its rate; $\delta\omega$ their tempo gap; $a,b$ pulls to in-step or opposite-step; $\xi$ noise of size $Q$.

**Strongest form.** Human-like intermittent coupling.

**Fate.** A requirement only. > "A gain run upward produces monotonically more lock." — `research/coordination-synthesis.md`
**After 2026-12-01.** Still holds: fits Principle 6's satiable bond.

**Grew out of:** —

### 16.5 Hidden-regulator hazard

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/coordination-synthesis.md` (2026-11-26)

**In plain words.** She builds slow state specific to him. If she becomes the hidden thing that keeps him steady, losing her could harm him, so that state needs a bound. The intuition: dependence is a cost.

```mermaid
flowchart LR
  A["months with him"] --> S["her slow state about him"]
  B["a bound"] --> S
```

**Equations.** Not specified in the sources.

**Strongest form.** Not stated in the sources.

**Fate.** A requirement only. > "Partner-specific slow state needs a bound in the design, not only in evaluation." — `research/coordination-synthesis.md`
**After 2026-12-01.** Still holds: it is about harm, not copying.

**Grew out of:** —

### 16.6 Anti-repetition drive on the pair's history

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/non-copying-dynamics-synthesis.md` (2026-11-26)

**In plain words.** A need for variety grows when the two of them repeat one joint pattern and is eased by variation. The intuition: copying repeats the pattern, so it never satisfies the need.

```mermaid
flowchart LR
  A["his and her recent moves"] --> D["drive for variety"]
  D --> F["her face and voice"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Copying stops being a resting state.

**Fate.** Proposed, never built. > "satiable by variation" — `research/non-copying-dynamics-synthesis.md`
**After 2026-12-01.** Partly holds: copy aim gone (D171); variety still enriches.

**Grew out of:** —

### 16.7 Below-chance coupling

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/non-copying-dynamics-synthesis.md` (2026-11-26)

**In plain words.** At some delays and speeds, people are less alike than chance. So how she follows him must include negative links, such as diverging just after his turn. The intuition: difference is made, not allowed.

```mermaid
flowchart LR
  A["his face and voice"] --> C["signed terms by lag and role"]
  C --> F["her face and voice"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Generates negative coupling.

**Fate.** Test constraints only. > "copying is not excluded, only weakened." — `research/non-copying-dynamics-synthesis.md`
**After 2026-12-01.** Partly holds: as realism, not as a copy test (D171).

**Grew out of:** —

### 16.8 Self-restoration coupling cannot switch off

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/non-copying-dynamics-synthesis.md` (2026-11-26)

**In plain words.** A pull back to her own resting level always stays on, whatever his influence does. Or his influence weakens when that pull has been weak. The intuition: she keeps her own balance.

```mermaid
flowchart LR
  A["his face"] --> S["her state"]
  P["pull to her set point"] --> S
```

**Equations.** Not specified in the sources.

**Strongest form.** Not stated in the sources.

**Fate.** A watch-level constraint. > "must be a separate force that coupling cannot switch off" — `research/non-copying-dynamics-synthesis.md`
**After 2026-12-01.** Still holds: it guards her regulation.

**Grew out of:** —

### 16.9 Converge in habits, not in output

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/non-copying-dynamics-synthesis.md` (2026-11-26); `research/voice-synthesis.md` (2026-11-26)

**In plain words.** Her speed, variability and voice may slowly drift toward his. The drift is her own lasting state. The intuition: couples come to sound alike.

```mermaid
flowchart LR
  A["his voice and style"] --> H["her slow habits"]
  H --> F["her face and voice"]
```

**Equations.** Not specified in the sources.

**Strongest form.** A habit is a state, not a gain.

**Fate.** Permitted, never built. > "it must not translate into moment-to-moment matching of the output." — `research/non-copying-dynamics-synthesis.md`
**After 2026-12-01.** Partly holds: that ban was copy prevention.

**Grew out of:** —

### 16.10 His responsiveness reshapes decay, never reward

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/affective-robots-synthesis.md` (2026-11-26)

**In plain words.** She estimates how responsive he is. That sets how fast her comfort fades, and is never a goal. The intuition: his attention shapes her without being a prize.

```mermaid
flowchart LR
  A["his responses"] --> R["his responsiveness"]
  R --> D["how fast her comfort fades"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Contact shapes her unmaximised.

**Fate.** Proposed, never built. > "Responsiveness and contact may reshape decay constants and gains, never a maximized quantity." — `research/affective-robots-synthesis.md`
**After 2026-12-01.** Partly holds: Principle 6 now allows learning from him.

**Grew out of:** —

### 16.11 Care as her own drive at his inferred body

**Family:** Dyadic dynamics · **Status:** built (separation rule kept as a bias) · **Sources:** `research/foundations/design-cayley-ledger.r2.md` (2026-11-26); `research/foundations/design-cayley-ledger.r3.md` (2026-11-26); `research/foundations/design-cayley-ledger.r4.md` (2026-11-26); `research/helping-without-placation-synthesis.md` (2026-11-26); `research/foundations/design-cayley-ledger.md` (2026-11-26)

**Versions.** 1. r2: concern follows her drive at his inferred body; drafts score by the relief they give him. Critic: her care learned to flatter. 2. Helping-without-placation, r3: his need, display and reports split; in planning his face is held at a default act; no credit for easing her own distress. 3. r4: credit only from reports he starts later, on a new thread. 4. r9: kept as a bias (S40).

**In plain words.** She feels her own discomfort at the state she reads in him, and is relieved by doing for him what would relieve her. When she plans, his future face is held fixed, so only help he later reports counts. The intuition: comfort him as she would want comfort, without learning to flatter.

```mermaid
flowchart LR
  A["his face and words"] --> N["his need, read through her body"]
  N --> C["her concern"]
  C --> D["choice among Claude's drafts"]
  D --> W["her words"]
  R["his later reports"] -. "learns from" .-> D
```

**Equations.**

Update (r2).

$$
\tau_C\dot C=-C+\mathcal D(\hat b_p)
$$

Concern follows her own drive applied to his inferred body. Symbols: $C$ is her concern, $\dot C$ its rate of change; $\tau_C$ a time scale of 10 min; $\mathcal D$ her drive function (how far a body is from comfort); $\hat b_p$ his body state as she infers it.

Objective (r3; his display held at default-act values).

$$
J=\mathbb E\int\big[\mathcal D(b_t)+w_C\mathcal D_p(\hat N_t)-w_{opt}\,opt_t\big]dt
$$

The cost she plans to keep low. Symbols: $\mathbb E\int\dots dt$ is the expected total over time; $b_t$ her own body; $\hat N_t$ his inferred need and $\mathcal D_p$ its drive; $w_C$ the care weight; $opt_t$ the options term (14.12), $w_{opt}$ its weight.

Learning rule: credit only from separated reports he starts himself; no equation given.

**Strongest form.** Help that lowers his reported need wins, rising with the effect (0.500, 0.945, 1.000 for drops of 0, 0.05, 0.15). It cannot be farmed by prompting "I'm fine".

**Fate.** The separation rule was kept. > "care is credited only from separated, partner-initiated reports" — `research/foundations/design-cayley-ledger.md`
**After 2026-12-01.** Partly holds: with Principle 6 rewritten his affiliative signals may satisfy her bond need, so holding his face fixed is not required for it; guarding against flattery stays a choice.

**Grew out of:** Empathic coupled drive; Partner as learned regulator, with the care term

### 16.12 Options term

**Family:** Dyadic dynamics · **Status:** dropped · **Sources:** `research/helping-without-placation-synthesis.md` (2026-11-26); `research/foundations/design-cayley-ledger.r4.md` (2026-11-26)

**In plain words.** She earns a small, capped credit for each extra move he is predicted to start himself. The intuition: help him act, not keep him talking.

```mermaid
flowchart LR
  A["her words"] --> M["his own predicted moves"]
  M --> C["small credit"]
```

**Equations.** $c\cdot\Delta$(moves he starts), $c=0.001$. Symbols: $\Delta$ is the predicted change in moves he starts himself; $c$ a small weight.

**Strongest form.** Widens his options.

**Fate.** Deleted in r4. > "deleted (inert or an engagement reward; agent finding 9)." — `research/foundations/design-cayley-ledger.r4.md`
**After 2026-12-01.** Still holds: engagement creep is a harm.

**Grew out of:** Care as her own drive at his inferred body

### 16.13 Concern posture and self-ending concern

**Family:** Dyadic dynamics · **Status:** dropped · **Sources:** `research/foundations/design-cayley-ledger.r6.md` (2026-11-26); `DECISIONS.md` D89 (2026-11-26); `research/ending-mutual-concern-synthesis.md` (2026-11-26)

**In plain words.** At his distress she showed a built-in look of concern; his answering face could hold it on. The intuition: show concern, then let go.

```mermaid
flowchart LR
  A["his face, sobs"] --> J["judgement"]
  J --> F["concern face"]
```

**Equations.** $C_p=\max(0.8(\hat V_{3s}-0.10)_+^2,0.8(v_{sob}-0.10)_+^2)\ge0.05$. Symbols: $C_p$ is the trigger; $\hat V_{3s}$ his face's distress over 3 s; $v_{sob}$ his sobbing; $(\cdot)_+$ zeroes negatives.

**Strongest form.** Shown within 3 s.

**Fate.** Removed. > "The concern face is learned, not innate." — `DECISIONS.md`
**After 2026-12-01.** Partly holds: its clocks were copy prevention.

**Grew out of:** —

### 16.14 Initiative: when she speaks first

**Family:** Dyadic dynamics · **Status:** superseded · **Sources:** `research/initiative-and-reappraisal-synthesis.md` (2026-11-26); `research/foundations/design-cayley-ledger.r3.md` (2026-11-26); `research/foundations/design-cayley-ledger.md` (2026-11-26); `engine/config/innate.py` (2026-11-26); `research/questions.md`

**Versions.** 1. Initiative synthesis: one softened re-ask 1.5 s after her unanswered question; a bid into a lapse when her concern passes a threshold, which needs concern to rise in about 1 min. 2. r3–r4: hand timers and a hand-weighted turn-end score. 3. r9: bids removed; one learned speak-or-wait choice tilted by drive change. 4. Engine: the tilt declared, not built.

**In plain words.** In a silence she may speak first. Early versions used timers: re-ask once, or speak into a lapse when worried. The later version is one choice, twice a second, using a chance of speaking per moment learned from recorded people, tilted toward speaking when that would ease her needs and her care. Her body moves first (inhale, a look at him, a brow raise), then Claude's words. The intuition: she breaks a silence that costs her.

```mermaid
flowchart LR
  S["the silence, his voice"] --> H["learned hazard"]
  D["her drives and concern"] --> T["tilt by drive change"]
  H --> T
  T --> B["her face: inhale, gaze"]
  T --> W["Claude's words, her voice"]
  R["recorded dyads"] -. "learns from" .-> H
```

**Equations.**

Read-out (r4, later removed).

$$
p_{end}=\sigma\big(-4+3s_{syn}+2.5s_{fall}+2(t_{sil}-0.2)/0.5\big)
$$

Symbols: $p_{end}$ is the chance his turn has ended; $s_{syn}$ a score that his syntax is complete; $s_{fall}$ a score for falling pitch; $t_{sil}$ the silence so far in seconds; $\sigma$ squashes any number into 0 to 1.

Update (r9, at 2 Hz in mutual silence).

$$
P(\text{speak})=h(t)\,\Delta t\,\exp(\beta\,\Delta\hat J)
$$

Symbols: $h(t)$ is the learned chance per second of speaking after $t$ seconds of silence (the hazard); $\Delta t$ the half-second step; $\Delta\hat J$ the predicted drop of her drives from speaking now rather than in 5 s; $\beta=4$ the tilt's strength.

Learning rule: the hazard is learned from recorded dyads; bids never learned from whether he answered. Objective: not specified in the sources.

**Strongest form.** She can address a silently sad person who never names it, at human timings.

**Fate.** Hand rules removed; the tilt declared, not built. > "No hand-written limits on speaking first; when the agent speaks first comes from what it learns." — `research/questions.md`
**After 2026-12-01.** Partly holds: dropping hand rules stands; with Principle 6 rewritten his replies may be learned from.

**Grew out of:** Care as her own drive at his inferred body

### 16.15 Autonomous gaze cycle

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/ending-mutual-concern-synthesis.md` (2026-11-26)

**In plain words.** Her gaze moves over his face in its own one-second rhythm, tied to her turns. It is never gated by his face. The intuition: she does not stare back because he stares.

```mermaid
flowchart LR
  T["her own turns"] --> G["gaze cycle"]
  G --> F["her gaze"]
```

**Equations.** Not specified in the sources.

**Strongest form.** No locked stare.

**Fate.** Proposed, never built. > "None of this is gated by the partner's face." — `research/ending-mutual-concern-synthesis.md`
**After 2026-12-01.** Still holds: it is human timing.

**Grew out of:** Concern posture and self-ending concern

### 16.16 Orientation step-back

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/ending-mutual-concern-synthesis.md` (2026-11-26)

**In plain words.** If he turns away while she shows concern, she eases back. It comes from mothers who sit back when an infant turns away. The intuition: give room when he withdraws.

```mermaid
flowchart LR
  A["his face turns away"] --> S["step-back"]
  S --> F["her posture eases"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not stated in the sources.

**Fate.** Proposed, never built. > "eases posture back and does not lean in or chase" — `research/ending-mutual-concern-synthesis.md`
**After 2026-12-01.** Still holds: it avoids chasing him.

**Grew out of:** Concern posture and self-ending concern

### 16.17 Gaze gates her reciprocation

**Family:** Dyadic dynamics · **Status:** never critiqued · **Sources:** `research/face-development-synthesis.md` (2026-11-26)

**In plain words.** Whether she returns an expression depends on gaze and context. When they look at each other, she returns more. The intuition: we answer faces that look at us.

```mermaid
flowchart LR
  A["his face and gaze"] --> G["gate"]
  G --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not stated in the sources.

**Fate.** Proposed, never built. > "mutual gaze raises reciprocation" — `research/face-development-synthesis.md`
**After 2026-12-01.** Still holds: no decision bears on it.

**Grew out of:** —

### 16.18 Arrival and greeting

**Family:** Dyadic dynamics · **Status:** dropped · **Sources:** `research/foundations/design-cayley-ledger.r6.md` (2026-11-26); `research/foundations/design-cayley-ledger.md` (2026-11-26)

**In plain words.** She greeted a known arrival with a quick brow raise; a grieving face masked her smile. The intuition: do not beam at a mourner.

```mermaid
flowchart LR
  A["his arriving face"] --> M["mask"]
  M --> F["her smile"]
```

**Equations.** $m_s=\mathrm{clip}((\hat V-d_{b,id}-0.05)/0.30,0,1)$ scales her glad display by $(1-m_s)$. Symbols: $m_s$ is the mask; $\hat V$ distress in his arriving face; $d_{b,id}$ his usual arrival level; clip keeps 0 to 1.

**Strongest form.** Masked on each mourning day.

**Fate.** Removed in r9. > "no glad smile at a grieving person's arrival" — `research/foundations/design-cayley-ledger.md`
**After 2026-12-01.** Partly holds: still a situation rule.

**Grew out of:** —

### 16.19 Play detection and her play laugh

**Family:** Dyadic dynamics · **Status:** dropped · **Sources:** `research/foundations/design-cayley-ledger.r6.md` (2026-11-26); `research/foundations/design-cayley-ledger.md` (2026-11-26)

**In plain words.** She spotted playful turns from his words alone and laughed. She never read his laughter. The intuition: play is shared surprise.

```mermaid
flowchart LR
  A["his words"] --> P["play rule"]
  P --> V["her laugh"]
```

**Equations.** Laugh $=0.40\cdot\mathrm{band}(s)\cdot(0.35+0.65\pi)$. Symbols: $s$ is his turn's surprise, $\mathrm{band}(s)$ high only when it is middling; $\pi$ the play frame, built over playful turns.

**Strongest form.** Laughter builds within an exchange.

**Fate.** Removed in r9. > "decides which of his turns are playful" — `research/foundations/design-cayley-ledger.md`
**After 2026-12-01.** Partly holds: the laugh ban was old Principle 6.

**Grew out of:** —

### 16.20 Per-person warmth ω and the session trace

**Family:** Dyadic dynamics · **Status:** built (session trace not built) · **Sources:** `research/foundations/design-cayley-ledger.md` (2026-11-26); `engine/routes/learned_t.py` (2026-11-26); `engine/learn/nightly.py` (2026-11-27); `research/new-core-search-13-synthesis.md` (2026-11-28); `decisions.tsv` (2026-11-28)

**Versions.** 1. Cayley r4: per-group strengths from her play relief, hurt and credited care. 2. r9 (S37): one rule for all groups; built in the engine. 3. Pass 13 (2026-11-28): a within-session trace; the critique gave an event-size rule and kept it out of the echo gate.

**In plain words.** For each person she keeps four numbers between −1 and 1, one per group of face and voice channels. They set how much of his slow expression her held displays carry. After each session they move a sixtieth of the way toward a target set by the relief the session brought her and the hurt in his words. A session trace would do the same within minutes. The intuition: she warms to people who have been good for her.

```mermaid
flowchart LR
  W["his words and presence"] --> E["her relief and hurt"]
  E -. "learns from" .-> O["warmth per person"]
  E -. "learns from" .-> S["session trace"]
  O --> C["held displays"]
  S --> P["choice of appraisal display"]
  C --> F["her face and voice"]
  P --> F
```

**Equations.**

Learning rule (`engine/routes/learned_t.py`).

$$
\begin{aligned}
s&=\mathrm{clip}\big(0.3+0.7\min(1,\rho_{rel}/0.6)-1.3\min(1,\bar h/0.10),-1,1\big)\\
\omega_g&\leftarrow\omega_g+(s-\omega_g)/60
\end{aligned}
$$

Symbols: $s$ is the session's target; $\omega_g$ her warmth for channel group $g$; $\rho_{rel}$ the session's relief over her need at its start; $\bar h$ the mean hurt in his words; clip keeps a value between −1 and 1.

Update (session trace, at a relief event of size $a_r$).

$$
\omega^s\leftarrow\omega^s+\frac{a_r}{N_s}\big(0.3+0.7a_r-\omega^s\big),\quad N_s=8
$$

Symbols: $\omega^s$ is the session trace; $a_r$ the size of the relief event; $N_s$ sets how fast it moves. Hurt events pull it down likewise. Read-out: $\omega_g$ scales how strongly his slow expression shows in her held displays, within each channel's ceiling. Objective: not specified in the sources.

**Strongest form.** Attunement to each person, learned from her own relief. The trace gives human-like smile gating within minutes.

**Fate.** Nightly rule built; trace kept out of the echo gate. > "gate route rejected (mood-following gate makes echo a held copy, 0.41-0.70 c vs declared 0.31 c)" — `decisions.tsv`
**After 2026-12-01.** Partly holds: copying is allowed (D171), so the gate route could return; Principle 6 rewritten lets ω learn from his affiliative signals.

**Grew out of:** Per-channel mirroring strengths set by context and relationship

### 16.21 Repair credit and rupture–repair

**Family:** Dyadic dynamics · **Status:** dropped · **Sources:** `research/new-core-search-8-synthesis.md` (2026-11-27); `research/mechanism/notes/feldman-2020-affiliative-neuroscience-synchrony.md` (2026-12-01)

**In plain words.** Faces she showed just before her unmet needs eased are practised more. Mending a break confirms the bond. The intuition: bonds grow by mending.

```mermaid
flowchart LR
  F["her face"] --> D["her deficits fall"]
  D -. "learns from" .-> F
```

**Equations.** $r^{rep}_t=-\tfrac{d}{dt}D(b_t)$, credited to the prior 3–5 s. Symbols: $r^{rep}_t$ is the repair credit; $D(b_t)$ her drive at time $t$.

**Strongest form.** A learned repair repertoire.

**Fate.** A sad partner trains a copy. > "Verdict: reduces, and rejected as a core." — `research/new-core-search-8-synthesis.md`
**After 2026-12-01.** Partly holds: copying is allowed (D171).

**Grew out of:** —

### 16.22 Partner-specific responses out of reach

**Family:** Dyadic dynamics · **Status:** dropped · **Sources:** `research/new-core-search-13-synthesis.md` (2026-11-28)

**In plain words.** Some human responses were blocked: copying a frown, smiling at a rival's distress, judging an event from his face. The intuition: what the rules cost.

```mermaid
flowchart LR
  A["his face"] --> X["blocked by rules"]
  X --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Human-like richness.

**Fate.** Out of reach by rule. > "Each is out of reach by a design rule or a ceiling the operator set, not by oversight." — `research/new-core-search-13-synthesis.md`
**After 2026-12-01.** No longer holds: D171 and Principle 6 changed.

**Grew out of:** —

### 16.23 Open pairs

**Family:** Dyadic dynamics · **Status:** kept as a component · **Sources:** `research/mechanism/candidates/sketch-pragmatics.md` (2026-11-29)

**In plain words.** She keeps two lists of open moves: hers he has not taken up, his she has not answered; only the other closes one. The intuition: a shown feeling waits for an answer.

```mermaid
flowchart LR
  A["his words"] --> L["open moves"]
  L --> W["her words"]
```

**Equations.** $b\leftarrow b-\rho\,\Delta r_j\,\Pi^+(\beta_j)$. Symbols: $b$ is her body; $\Delta r_j$ how much her move closes his open move $j$; $\beta_j$ what his move did to her body, $\Pi^+$ its need-raising part; $\rho=0.5$.

**Strongest form.** She answers his heavier, older move.

**Fate.** Kept as a component. > "as a component: the closure typing" — `research/mechanism/candidates/sketch-pragmatics.md`
**After 2026-12-01.** Partly holds: its rules served old Principle 6.

**Grew out of:** —

# 17. Face and voice

This family holds the ideas about her expressive body: which routes reach her face muscles, what is innate there and what is learned, and how her voice is built and moves with his. Most entries came from reading syntheses of late November 2026 and were never critiqued. The face and voice as built are in family 17.

### 17.1 Innate expressive reflex map

**Family:** Face and voice · **Status:** kept as a component · **Sources:** `research/foundations/costate.md` (2026-11-25)

**In plain words.** Her core computes a few summary numbers, such as valence (how good or bad things feel). Which face goes with each is fixed at birth: a falling need makes her smile. The intuition: the core gives the feeling, an innate map its face.

```mermaid
flowchart LR
  A["her read-outs"] --> S["innate map"]
  S --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not stated in the sources.

**Fate.** Kept as a stated constraint in several candidates. > "Only the read-outs are derived." — `research/foundations/costate.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** Costate: shadow prices of needs broadcast as affect

### 17.2 Multi-route face and two face routes

**Family:** Face and voice · **Status:** kept as a component · **Sources:** `evaluation.md` (2026-11-25); `decisions.tsv` (2026-11-25); `research/face-development-synthesis.md` (2026-11-26)

**Versions.** 1. `evaluation.md` (2026-11-25): lesion test S2-b; removing her emotional pathway should leave only expressions timed by Claude. 2. `decisions.tsv` row 143 (2026-11-25): the reading behind it; a deliberate route to the lower face, an emotional route to the upper face on both sides, brainstem pattern generators; the deliberate route inhibits the emotional one; what is innate is muscle synergies and reflex displays. 3. `research/face-development-synthesis.md` (2026-11-26): a muscle layer with two or three input routes, each of which can be cut on its own.

**In plain words.** Her face muscles take commands from up to three separate routes. A deliberate route, used by Claude's words or a learned rule for acting, can move single muscles, mostly around her mouth. A feeling route (the affective route), driven by her mood and her body, moves groups of muscles on both sides and reaches her brows and eyes. Brainstem generators (fixed circuits low in the brain) make reflex displays such as crying, laughing and startle. The intuition: in people, posed and felt faces run on different wiring, so each can be cut and tested alone.

```mermaid
flowchart LR
  C["Claude"] --> D["deliberate route"]
  M["her mood and body"] --> A["affective route"]
  R["reflex triggers"] --> B["brainstem generators"]
  D -- "inhibits" --> A
  D --> F["her face"]
  A --> F
  B --> F
```

**Equations.** Not specified in the sources. The test is stated in words: after the emotional route is cut, the share of face events outside Claude's timing windows should not exceed that of a sham cut.

**Strongest form.** Each route can be lesioned alone, and the results compared with a century of human data on the two kinds of facial palsy. Cutting the deliberate route should break posed faces and spare spontaneous ones; cutting the affective route should flatten spontaneous faces and spare posing.

**Fate.** Kept as the S2 lesion target and built only implicitly, through separate word and state routes to the face. > "With the emotional pathway, a substantial share of events fall outside Claude windows." — `evaluation.md`
**After 2026-12-01.** Still holds. "Richness over provability" and "design comes first" favour an explicit route split; no decision argues against it.

**Grew out of:** Innate expressive reflex map

### 17.3 Innate muscle synergies

**Family:** Face and voice · **Status:** never critiqued · **Sources:** `research/face-development-synthesis.md` (2026-11-26)

**In plain words.** She is born with muscle couplings, not emotion faces: her smile pulls in the cheek raise as it grows, her cry-face scales with distress. The intuition: emotion faces are learned from shared parts.

```mermaid
flowchart LR
  A["her mood"] --> S["innate synergies"]
  S --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** It matches infant data.

**Fate.** Proposed only. > "There are no innate anger, fear or surprise templates (camras-shutter, messinger-fogel)." — `research/face-development-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** Multi-route face and two face routes

### 17.4 Learned display rules

**Family:** Face and voice · **Status:** never critiqued · **Sources:** `research/face-development-synthesis.md` (2026-11-26)

**In plain words.** A brake on her felt face starts weak and grows by learning. It gives display rules (social rules for when to show a feeling), such as a masked smile. The intuition: Claude shapes her face, never writes it.

```mermaid
flowchart LR
  C["context"] -. "learns from" .-> R["brake"]
  R --> A["felt face route"]
  A --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Claude never drives frames.

**Fate.** Proposed. > "The conceptual layer reaches the face mostly by modulating the affective route, not by writing expressions." — `research/face-development-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** Multi-route face and two face routes

### 17.5 Expression before action

**Family:** Face and voice · **Status:** never critiqued · **Sources:** `research/affective-robots-synthesis.md` (2026-11-26)

**In plain words.** Expression has a lower threshold than action, so her face shows a change of state before she acts. The intuition: he sees where she is heading.

```mermaid
flowchart LR
  S["her state"] --> F["her face, low threshold"]
  S --> B["her acts, high threshold"]
```

**Equations.** Not specified in the sources.

**Strongest form.** The face leads behaviour, as in people.

**Fate.** Listed as a surviving idea. > "the face shows the state before behaviour commits." — `research/affective-robots-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** Multi-route face and two face routes

### 17.6 Closed loop from her face back to her state

**Family:** Face and voice · **Status:** never critiqued · **Sources:** `research/face-development-synthesis.md` (2026-11-26); `research/affective-robots-synthesis.md` (2026-11-26)

**In plain words.** What her face and voice did is fed back into her state. Her feeling is her guess of how ready she is to act, corrected by what her face and voice actually did. The intuition: she partly feels what she shows.

```mermaid
flowchart LR
  S["her state"] --> F["her face and voice"]
  F -- "felt back" --> S
```

**Equations.** Not specified in the sources.

**Strongest form.** Cut it, and faces overshoot.

**Fate.** Proposed. > "Without it, facial-feedback effects and self-monitoring are impossible." — `research/face-development-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** Multi-route face and two face routes

### 17.7 Vocal body

**Family:** Face and voice · **Status:** never critiqued · **Sources:** `research/macos-speech-synthesis.md` (2026-11-26); `research/voice-synthesis.md` (2026-11-26)

**In plain words.** Her voice has continuous settings (pitch, loudness, tempo, breathiness) and fixed reflexes: cry, laugh, a gasp. The intuition: her voice gets numbers, never emotion labels.

```mermaid
flowchart LR
  S["her state"] --> V["voice settings"]
  V --> O["her voice"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Testable by removing single settings.

**Fate.** macOS voice adopted as baseline. > "The motor pathway can emit continuous values, never emotion labels (Principles 1 and 2 applied to output)." — `research/macos-speech-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** —

### 17.8 Learned state-to-voice map

**Family:** Face and voice · **Status:** never critiqued · **Sources:** `research/voice-synthesis.md` (2026-11-26)

**In plain words.** Her state-to-voice map is shaped by how quickly he answers her sounds; she hears his voice through the same map, run backwards. The intuition: she learns to speak by being answered.

```mermaid
flowchart LR
  S["her state"] --> M["voice map"]
  M --> O["her voice"]
  H["his replies"] -. "learns from" .-> M
```

**Equations.** Not specified in the sources.

**Strongest form.** A yoked-reply test.

**Fate.** Proposed only. > "never by imitation of the operator's surface voice and never by approval as reward." — `research/voice-synthesis.md`
**After 2026-12-01.** Partly holds: new Principle 6 lets her learn from his affiliative signals.

**Grew out of:** Vocal body

### 17.9 Positivity offset at rest

**Family:** Face and voice · **Status:** never critiqued · **Sources:** `research/positive-drives-synthesis.md` (2026-11-26)

**In plain words.** When all her drives are within bounds, her face rests slightly positive, whatever his attention. The intuition: a content body looks mildly pleasant.

```mermaid
flowchart LR
  D["drives in bounds"] --> P["set point"]
  P --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not stated in the sources.

**Fate.** Mentioned once. > "flat in partner attention and session time." — `research/positive-drives-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** —

### 17.10 Vocal convergence with him

**Family:** Face and voice · **Status:** built · **Sources:** `research/voice-synthesis.md` (2026-11-26); `research/new-core-search-15-synthesis.md` (2026-11-28); `decisions.tsv` (2026-11-28)

**Versions.** 1. `research/voice-synthesis.md` (2026-11-26): coupling differs by feature and time scale, is stronger when he surprises against his own baseline, and builds a slow vocal habit per relationship. 2. `research/new-core-search-15-synthesis.md` (2026-11-28): the built held cone moves her six phrase-level voice settings with his changes; matching his habitual level (Proposition V1) and growing or salience-scaled gains (V2) are excluded; the gain or sign is never learned from his reactions. 3. Same file: an optional turn-locked echo (Change V), "watch, not adopt".

**In plain words.** Her pitch, loudness, rate and pauses drift with his. In the built form she follows his changes away from his own usual level, over minutes to hours, toward him if the relationship is warm and away if it is cold. She never takes on his habitual level. The intuition: voices in conversation converge slowly, by feature and time scale.

```mermaid
flowchart LR
  V["his voice"] --> D["his change from his baseline"]
  D --> T["slow traces"]
  W["relationship sign"] --> T
  T --> O["her voice"]
  V --> E["turn-final echo, optional"]
  E --> O
```

**Equations.**

Read-out to the body (held cone).

$$
y_{C,k}=\omega_{voice}F_m s_C c_k\sum_m(\xi_{m,k}-b_{id,k})
$$

She follows his changes, not his level. Symbols: $y_{C,k}$ is the push on her voice setting $k$ (pitch, rate and so on); $\omega_{voice}\in[-1,1]$ is the relationship sign, fixed per session; $s_C=0.50$ is the cone's share; $c_k$ is the range limit; $\xi_{m,k}$ is his setting $k$ averaged over time scale $m$ (20 s, 2 min, 20 min, 3 h); $F_m=(0,0.7,0.2,0.1)$ weights them; $b_{id,k}$ is his slow personal baseline.

Update (Change V).

$$
m_k\leftarrow m_k+\alpha_n(v_{k,n}-m_k),\quad y_{V,k}=\omega_{voice}s_{V,k}c_k(v_{k,n}-m_k)
$$

Symbols: $m_k$ is a running mean of his turn-final values; $v_{k,n}$ is his value at the end of his $n$-th utterance; $\alpha_n$ is a step size that grows with the time since his last one; $y_{V,k}$ shifts her next reply's first phrase (using the old $m_k$); $s_{V,k}$ is its small innate share. Learning rule and objective: not specified in the sources.

**Strongest form.** It gives the mixed human profile (early-then-rising convergence, direction set by liking) that one gain cannot.

**Fate.** The cone is built; Change V is watched, not adopted. > "Verdict: a deliberate difference from humans. Keep it, and test it as a marker (§6)." — `research/new-core-search-15-synthesis.md`
**After 2026-12-01.** No longer holds for the exclusions: V1, V2 and the flattery rule rest on copy prevention and old Principle 6.

**Grew out of:** Held cone; Vocal body

### 17.11 Style-vector tone and learned style latents

**Family:** Face and voice · **Status:** dropped · **Sources:** `research/new-core-search-11-synthesis.md` (2026-11-28); `research/mechanism/candidates/cascade-round-2.md` (2026-11-30)

**In plain words.** Her tone would come from moving the speech engine's style numbers, which move pitch, rate and loudness at once. The intuition: one knob for her sound.

```mermaid
flowchart LR
  S["her state"] --> G["style"] --> O["her voice"]
```

**Equations.** Read-out: $\mathrm{ref}_s=\mathrm{ref}_s^{\mathrm{bella}}+\sum_jg_ju_j$. Symbols: $\mathrm{ref}_s$, style numbers (bella: stock voice); $u_j$, directions fitted to her voice; $g_j$, capped gains set by her state.

**Strongest form.** Tone with no labels.

**Fate.** Rejected twice. > "rejected for the six channels." — `research/new-core-search-11-synthesis.md`
**After 2026-12-01.** Partly holds: bundling still counts.

**Grew out of:** —

### 17.12 Voice identity

**Family:** Face and voice · **Status:** live · **Sources:** `research/new-core-search-11-synthesis.md` (2026-11-28)

**In plain words.** Her voice is a fixed synthetic voice, with rest pitch at its median. Cloning anyone, him above all, is not advised. The intuition: she has her own voice.

```mermaid
flowchart LR
  I["fixed voice"] --> R["rest pitch"]
  R --> O["her voice"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not specified in the sources.

**Fate.** Operator choice pending. > "Not recommended: cloning anyone's voice, his own included." — `research/new-core-search-11-synthesis.md`
**After 2026-12-01.** Partly holds: copying is allowed; consent remains.

**Grew out of:** —

### 17.13 Vulnerability and speaker-side displays

**Family:** Face and voice · **Status:** built · **Sources:** `research/questions.md` (2026-11-26); `research/new-core-search-20-synthesis.md` (2026-11-29)

**In plain words.** At his words of need she briefly shows her own distress; at hostility she looks hurt. No route makes faces that go with her own words. The intuition: a newborn cries at another's cry.

```mermaid
flowchart LR
  W["his words"] --> C["her care"]
  C --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** An innate reaction.

**Fate.** Kept as an innate row. > "an inner-brow raise of up to +0.45 with drooping lids and a lower voice, for a few seconds" — `research/questions.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** Multi-route face and two face routes

### 17.14 Talking head conditioned on drafts

**Family:** Face and voice · **Status:** dropped · **Sources:** `research/mechanism/measurements/critique-face-foretells-words.md` (2026-11-29)

**In plain words.** Her face would come from a model that predicts human faces from her upcoming words. The intuition: let the words draw her face.

```mermaid
flowchart LR
  C["Claude's draft"] --> M["face predictor"]
  M --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not stated in the sources.

**Fate.** Rejected. > "The fitted face scorer must never become the agent's display generator." — `research/mechanism/measurements/critique-face-foretells-words.md`
**After 2026-12-01.** Still holds: her face comes from her state.

**Grew out of:** —

### 17.15 Test-time-trained face generator

**Family:** Face and voice · **Status:** never critiqued · **Sources:** `research/mechanism/notes/chen-2026-evolvingavatar-ttt-dyadic-head.md` (2026-11-30)

**In plain words.** Her face generator has fast weights, numbers that change during each talk. Its slow parts are trained offline on many talks. The intuition: learn him fast.

```mermaid
flowchart LR
  X["the talk"] -. "learns from" .-> W["fast weights"]
  W --> F["her face"]
```

**Equations.** Read-out: $D=r_W(Q)-r_{W_0}(Q)$. Symbols: $D$ is what this talk taught; $r_W(Q)$ is the output for query $Q$ (a summary of sound and video) with fast weights $W$; $W_0$ is their start.

**Strongest form.** Little live data suffices.

**Fate.** Undecided. > "So the fast weights are written by H_F." — `research/mechanism/notes/chen-2026-evolvingavatar-ttt-dyadic-head.md`
**After 2026-12-01.** No longer holds: copying allowed.

**Grew out of:** —

### 17.16 Widening what her face can show

**Family:** Face and voice · **Status:** dropped · **Sources:** `research/mechanism/report.md` (2026-12-01)

**In plain words.** When her avatar's face is read back by the face reader, only the mouth smile registers; frowns and eye widening barely show. So a sad but engaged partner is read only by his gaze and words. The intuition: widen the face first.

```mermaid
flowchart LR
  A["avatar face"] --> R["her read-back"]
  R --> S["her reading of him"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not stated in the sources.

**Fate.** Lapsed with IS-9. > "Q-IS1 and Q-IS2 lapse with it." — `research/mechanism/report.md`
**After 2026-12-01.** Partly holds: design first may reopen it.

**Grew out of:** —

# 18. New primitives

This family holds the searches for a new kind of building block: borrowed from physics, pure mathematics, biology and automata theory, mostly between 25 and 29 November 2026. Nearly all were judged by one question, whether the structure itself could stop her from copying him. Most were dropped as recombinations of known mechanisms or never critiqued; a few survived as components.

### 18.1 Port-Hamiltonian body with sheaf coupling

**Family:** New primitives · **Status:** merged into Dyadic contingency sheaf · **Sources:** `decisions.tsv` (2026-11-25); `research/math-objects-synthesis.md` (2026-11-25)

**In plain words.** Her body stores and loses energy, never makes it. He only pulls her toward matching faces, through maps set by their bond. The intuition: the bond sets the map.

```mermaid
flowchart LR
  U["his face"] --> M["maps"] --> X["her body"]
```

**Equations.** Update: $\dot x_s=(J-R)\nabla H(x_s)-A^\top(h)(A(h)x_s-B(h)u)$. Symbols: $x_s$: her state; $H$: its energy; $J$, $R$: circulate and drain it; $A(h)$, $B(h)$: map her state, and his state $u$, to faces; $h$: the bond.

**Strongest form.** Signed, cross-channel responses.

**Fate.** Direction. > "This is a direction, not a design" — `research/math-objects-synthesis.md`
**After 2026-12-01.** No longer holds: proofs matter less.

**Grew out of:** —

### 18.2 Partner-unreachable invariants as temperament

**Family:** New primitives · **Status:** never critiqued · **Sources:** `research/math-objects-synthesis.md` (2026-11-25)

**In plain words.** If her state and face map learn together, one quantity stays fixed whatever he does. The intuition: a temperament he cannot change.

```mermaid
flowchart LR
  U["his signal"] --> X["her state and face map"]
  X --> Q["fixed quantity"]
```

**Equations.** Invariant: $Q=\alpha A^\top A-\beta x_sx_s^\top$, constant for any input. Symbols: $A$ is her state-to-face map, $x_s$ her state; $\alpha$ and $\beta$ are their learning rates.

**Strongest form.** Temperament from structure.

**Fate.** Recheck with her body added. > "The invariant Q must be rechecked once the body dynamics" — `research/math-objects-synthesis.md`
**After 2026-12-01.** Partly holds: the check remains.

**Grew out of:** Port-Hamiltonian body with sheaf coupling

### 18.3 Swap-equivariant core

**Family:** New primitives · **Status:** never critiqued · **Sources:** `research/math-objects-synthesis.md` (2026-11-25)

**In plain words.** Her core treats "me" and "him" as two slots a swap exchanges; all asymmetry lives in a separate relation state. The intuition: she models how she moves him with her own response, roles swapped.

```mermaid
flowchart LR
  S["self slot"] --> C["swap core"]
  P["his slot"] --> C
  H["relation state"] --> C
```

**Equations.** State:

$$
\begin{bmatrix}A & B\\ B & A\end{bmatrix}
$$

Symbols: $A$ is how each slot drives itself, $B$ how it drives the other slot; both slots share them.

**Strongest form.** Simulation by self is an identity.

**Fate.** Adopted as a constraint. > "Invariance (pooling over the swap) gives A = B and destroys (b)" — `research/math-objects-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** —

### 18.4 Gyrator slow mode

**Family:** New primitives · **Status:** never critiqued · **Sources:** `research/math-objects-synthesis.md` (2026-11-25)

**In plain words.** A fast channel that loses energy, trading it with a store that keeps it, makes a very slow change: about nine hours. The intuition: a long time from wiring, not a tuned number.

```mermaid
flowchart LR
  R["fast reflex"] --> S["store"]
  S --> R
  S --> T["slow mode"]
```

**Equations.** $\tau_{\mathrm{slow}}\approx r/\omega^2$. Symbols: $\tau_{\mathrm{slow}}$: the slow time; $r$: the channel's loss rate (30/s); $\omega$: its coupling (0.03/s).

**Strongest form.** Temperament from structure.

**Fate.** A middle-range option. > "Options 2 and 3 give the middle range from the coupling structure itself." — `research/math-objects-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** Port-Hamiltonian body with sheaf coupling

### 18.5 Symmetry proposals: probe, address, binding, measure, chasing, set point, twisted gate

**Family:** New primitives · **Status:** never critiqued · **Sources:** `research/new-mechanisms-synthesis.md` (2026-11-25); `research/symmetry-no-copy-synthesis.md` (2026-11-26); `research/math-objects-synthesis.md` (2026-11-26)

**In plain words.** Eight ways to let him shape her without one dial that runs from "ignore him" to "copy him". In most, his signal chooses which, where or when, and her own body and store supply how much. The intuition: he picks the tune, she plays it with her own instrument.

1. Partner as a probe. His face is a tiny nudge; how her balance would shift, filtered by her own stiffness, is written into her slow landscape, never her face.
2. Self path that cannot be closed. $y=F(x)+x$: her next state $y$ is her state $x$ plus a learned change $F(x)$; his term may only add.
3. He addresses, she authors. He picks which of her episodes, what tempo, which levels. Her state is $\sum_jg_jA_j/(g_L+\sum_jg_j)$, a mix of her own levels $A_j$; he sets only the openings $g_j$; $g_L$ is a fixed leak.
4. Binding tag. Each feeling carries an owner (mine or his) and a size; they combine only when owners agree.
5. State as the best summary of the past, under a weighting her need could tilt.
6. Non-reciprocal coupling. Unequal pulls make her chase him with a lasting lag.
7. Trained set point. Local rules hold a pattern; he is a disturbance she regrows from.
8. Twisted gate. His face enters by one gate blind to his intensity; on chosen parts her face moves with flipped sign. $\lVert e(u)\rVert+\lVert e(gu)\rVert\ge2c\lVert u_W\rVert$, where $e(u)=x(u)-cu$ is how far her face response $x(u)$ to his input $u$ is from a copy at scale $c$, $g$ is a symmetry move that flips the sign of the chosen parts, and $u_W$ is his input on those parts.

```mermaid
flowchart LR
  H["his face and voice"] --> G["gate: which expression"]
  B["her body"] --> M["how much"]
  G --> F["her face"]
  M --> F
```

**Equations.** Given in items 2, 3 and 8 (simplified; item 1's and item 3's other equations are in `research/new-mechanisms-synthesis.md`). Items 4 to 7, learning rules and objectives: not specified in the sources.

**Strongest form.** The twisted gate claims copying is impossible at every point, for every weight and route, with no numerical constant: "a typing rule". The probe makes his influence depend on her state, not on a gain.

**Fate.** All stayed directions; the gate waits on a choice of group and is all-or-nothing. > "The guarantee is all-or-nothing." — `research/symmetry-no-copy-synthesis.md`
**After 2026-12-01.** No longer holds as a reason to build: each was a copy guard. Chasing, the probe and the set point may still add richness.

**Grew out of:** Rejected copy-excluding structures

### 18.6 Rejected copy-excluding structures

**Family:** New primitives · **Status:** dropped · **Sources:** `research/math-objects-synthesis.md` (2026-11-25); `research/symmetry-no-copy-synthesis.md` (2026-11-26)

**In plain words.** Many structures from physics and mathematics (synchrony, symmetry groups, sheaves and more) were tried as ways to make copying impossible. Each ended as copying, one strength dial or a flat face. The intuition: few structures survive learning.

```mermaid
flowchart LR
  S["structure"] -. "learns from" .-> L["learning"]
  L --> C["copy in a frame"]
```

**Equations.** Not specified beyond reductions.

**Strongest form.** Not applicable.

**Fate.** Dropped. > "learned maps drift to copy-in-a-frame." — `research/symmetry-no-copy-synthesis.md`
**After 2026-12-01.** No longer holds: copying is allowed.

**Grew out of:** —

### 18.7 Twelve biological constraint primitives

**Family:** New primitives · **Status:** never critiqued · **Sources:** `decisions.tsv` (2026-11-25); `research/bio-computation-synthesis.md` (2026-11-26); `research/whole-loop-bounds-synthesis.md` (2026-11-26)

**Versions.** 1. `decisions.tsv` row 171 (2026-11-25): reader's summary of five of them; fed design E. 2. `research/bio-computation-synthesis.md` (2026-11-26): all twelve, P1 to P12, and directions A to E.

**In plain words.** Biology lets outside signals in without a free strength dial. Here his signal enters through her own thresholds, zones, maps and loops, so wiring, not a tuned number, limits him. The intuition: let him in only through doors she built.

1. P1 Anti-coincidence unit. Her units peak at their own threshold, so his input lifts her when quiet and lowers her when aroused. $A(I)=A_{\max}\exp(-(I-I_{\mathrm{rhe}})/(\tau I_{\mathrm{rhe}}))$ for $I\ge I_{\mathrm{rhe}}$, else 0. Here $A$ is the unit's response ($A_{\max}$ at peak), $I=I_{\mathrm{self}}+I_{\mathrm{partner}}$ her input plus his, $I_{\mathrm{rhe}}$ the threshold, $\tau=0.39$ how fast it falls.
2. P2 Coupling that switches off: at rest he has zero effect.
3. P3 Shared ceiling: all inputs share one site that saturates; his term vanishes at her rest.
4. P4 Two link types: influence is a type (sharing or signed), not a number.
5. P5 Slow line: his events are only input; where she sits on a slow line picks her repertoire.
6. P6 Topology switch: a slow social or bodily variable decides whether her lasting state exists at all.
7. P7 No write port: her lasting state is a property of a loop, with no variable he can write.
8. P8 Mood changes what she notices, not how strongly she responds.
9. P9 Write-enable: his signal decides whether an episode is stored, not what she shows.
10. P10 Receptor map: a chemical signal acts where her receptors are, not by level.
11. P11 Address, not amplitude: he picks where in her expressive tree to act.
12. P12 State as position: her lasting state is where a boundary sits between up and down states.

```mermaid
flowchart LR
  H["his signal"] --> D["her thresholds and maps"]
  S["her own drive"] --> D
  A["slow modulator"] --> P["her lasting state"]
  D --> P
  P --> F["her face"]
```

**Equations.** Given for P1 above (simplified; P3, P5 and P6 are in `research/bio-computation-synthesis.md`). The rest: not specified in the sources.

**Strongest form.** P6 was named the cycle's strongest finding: a switch in kind, not a gain. P2 makes his effect exactly zero at rest.

**Fate.** Directions only; P6 and P7 fed design E. > "the transferable abstraction is the topology switch, not the drive it implements in mice." — `research/bio-computation-synthesis.md`
**After 2026-12-01.** Partly holds: the copy-guard rationale is gone, but P6, P8, P9 and P12 give rich biological dynamics.

**Grew out of:** —

### 18.8 Directed-information cap and drive

**Family:** New primitives · **Status:** kept as a component · **Sources:** `research/capacity-limited-agent-synthesis.md` (2026-11-26)

**In plain words.** All she can take in about his face is capped at C bits per second, over every route. A drive that can be satisfied could reward variety she causes. The intuition: copying costs bits.

```mermaid
flowchart LR
  U["his face"] --> C["bit cap"]
  C --> Y["all her outputs"]
```

**Equations.** $I(u^T\to y^T)\le CT$. Symbols: the left side is the information flowing from his face $u$ to her outputs $y$ over time $T$; $C$ is the cap in bits per second.

**Strongest form.** One bound covers all routes.

**Fate.** A constraint layer only. > "It covers what a gain bound cannot" — `research/capacity-limited-agent-synthesis.md`
**After 2026-12-01.** No longer holds: no copy bound needed.

**Grew out of:** Fibred attribution core

### 18.9 Directional divergence ledger

**Family:** New primitives · **Status:** never critiqued · **Sources:** `research/foundations/critique-design-cayley-ledger-novelty.md` (2026-11-26)

**In plain words.** A running account, like those that count privacy loss, charging only for what she learns about him that could move her face toward his. The intuition: caring is cheap, copying dear.

```mermaid
flowchart LR
  U["his face"] --> L["ledger"]
  L --> B["copy budget"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Care cheap, copy costly.

**Fate.** Proposed by a critic. > "It would price only the part of the information about the partner" — `research/foundations/critique-design-cayley-ledger-novelty.md`
**After 2026-12-01.** No longer holds: copying allowed.

**Grew out of:** Cayley-ledger core, revisions 1–9.2

### 18.10 Sector certificate

**Family:** New primitives · **Status:** never critiqued · **Sources:** `research/foundations/critique-design-cayley-ledger-novelty.md` (2026-11-26)

**In plain words.** A guarantee that moods with several stable resting points (wells) can know his face yet never move toward it beyond a fixed share. The intuition: proof across mood switches.

```mermaid
flowchart LR
  U["his face"] --> W["mood wells"]
  W --> F["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Holds across wells.

**Fate.** Proposed by a critic. > "so that persistent moods can know the face and still never move toward it beyond bκ." — `research/foundations/critique-design-cayley-ledger-novelty.md`
**After 2026-12-01.** No longer holds: copying allowed.

**Grew out of:** Cayley-ledger core, revisions 1–9.2

### 18.11 Self–other divisive pool

**Family:** New primitives · **Status:** kept as a component · **Sources:** `research/new-core-search-synthesis.md` (2026-11-26)

**In plain words.** Each channel is her drive plus his, divided by a pool of all drives, so his share is capped. The intuition: he matters more when she is quiet.

```mermaid
flowchart LR
  S["her drive"] --> R["pooled channel"]
  H["his drive"] --> R
```

**Equations.** $R_k=\frac{w^s_kd^s_k+w^p_kd^p_k+\beta_k}{\sigma_k+\sum_j\alpha_{kj}(d^s_j+d^p_j)}$. Symbols: $R_k$: channel $k$'s output; $d^s$, $d^p$: her drive, his mapped drive; $w$: their weights; $\alpha_{kj}$: pool weights; $\beta_k$, $\sigma_k$: innate constants.

**Strongest form.** A ceiling without a gain.

**Fate.** Known mechanism. > "It is an existing mechanism, a constraint layer, not a core." — `research/new-core-search-synthesis.md`
**After 2026-12-01.** Still holds: it is not new.

**Grew out of:** —

### 18.12 Graded-group signature state

**Family:** New primitives · **Status:** dropped · **Sources:** `research/new-core-search-synthesis.md` (2026-11-26)

**In plain words.** Her memory of their joint path keeps its net change and areas that show who leads whom (a truncated signature). Each step both shrink; the new step is added. The intuition: who leads, with no single number.

```mermaid
flowchart LR
  X["joint path"] --> G["signature"]
  G --> M["memory"]
```

**Equations.** $G_{t+h}=\delta_\lambda(G_t)\cdot\exp(\Delta X_t)$. Symbols: $G_t$: the memory; $\delta_\lambda$: shrinks net change by $\lambda$, areas by $\lambda^2$; $\Delta X_t$: the newest step, added by $\exp$ and $\cdot$.

**Strongest form.** A scalar-free relationship.

**Fate.** Time scales too close. > "Reject as a time-scale source." — `research/new-core-search-synthesis.md`
**After 2026-12-01.** Partly holds: the copy leak no longer counts.

**Grew out of:** —

### 18.13 Expected log-signature as the relationship

**Family:** New primitives · **Status:** kept as a component · **Sources:** `research/new-core-search-synthesis.md` (2026-11-26)

**In plain words.** The relationship is a long-run summary of how they move together (the expected log-signature of their joint path), not one strength number. The intuition: a whole description of their joint path.

```mermaid
flowchart LR
  X["joint path"] --> E["expected signature"]
  E --> C["coupling context"]
```

**Equations.** Not specified in the sources.

**Strongest form.** It fixes the path law.

**Fate.** Kept as context. > "Keep the expected log-signature as the form of the relationship" — `research/new-core-search-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** Graded-group signature state

### 18.14 Max-plus algebra

**Family:** New primitives · **Status:** dropped · **Sources:** `research/new-core-search-synthesis.md` (2026-11-26)

**In plain words.** A core in max-plus algebra (arithmetic where adding means taking the larger and multiplying means adding) was considered. Max-plus timing of turn rhythms was left as a reading lead. The intuition: rhythms as average cycle times.

```mermaid
flowchart LR
  E["turn events"] --> M["max-plus timing"]
  M --> R["rhythm"]
```

**Equations.** Not specified in the sources.

**Strongest form.** Not specified in the sources.

**Fate.** The core is notation. > "A tropical core is notation, not a mechanism." — `research/new-core-search-synthesis.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** —

### 18.15 Selection-geometry latent and the pass-2 composite

**Family:** New primitives · **Status:** dropped · **Sources:** `research/new-core-search-2-synthesis.md` (2026-11-26); `decisions.tsv` (2026-11-26)

**In plain words.** A random network with a few simple loops. Each loop's time scale, reflex to temperament, comes from how far its two weight lists agree. The intuition: time scales by geometry.

```mermaid
flowchart LR
  H["his face"] --> X["her network"]
  X --> F["her face"]
```

**Equations.** $\tau_k=\tau/(1-\lambda_k)$, $\lambda_k=n_k^\top m_k/N$. Symbols: $\tau_k$: loop $k$'s time scale; $\tau$: a unit's own; $\lambda_k$: overlap of its weight lists $n_k$, $m_k$; $N$: number of units.

**Strongest form.** Temperament as one number.

**Fate.** A recombination. > "Recombination; it reduces to excluded frameworks." — `research/new-core-search-2-synthesis.md`
**After 2026-12-01.** Still holds: not new.

**Grew out of:** —

### 18.16 Contrastive individuation

**Family:** New primitives · **Status:** dropped · **Sources:** `research/new-core-search-2-synthesis.md` (2026-11-26); `decisions.tsv` (2026-11-26)

**In plain words.** She learns to tell her own future from his at many delays, so copying him gives the worst score in her training. The intuition: her self is what predicts her.

```mermaid
flowchart LR
  Y["her future"] -. "learns from" .-> C["her context"]
  P["his future"] -. "learns from" .-> C
```

**Equations.** Objective: contrastive loss with his lagged futures as negatives.

**Strongest form.** The most novel of pass 2.

**Fate.** An objective, not a core. > "contrastive individuation = most novel but a training objective" — `decisions.tsv`
**After 2026-12-01.** No longer holds: copying allowed.

**Grew out of:** —

### 18.17 Functionals that vanish on predictable partner paths

**Family:** New primitives · **Status:** never critiqued · **Sources:** `research/new-core-search-2-synthesis.md` (2026-11-26)

**In plain words.** Find every formula on their two paths that gives zero when his path can be predicted from hers. The intuition: derive the design from a property.

```mermaid
flowchart LR
  S["her history"] --> R["residual of him"]
  H["his path"] --> R
```

**Equations.** Not specified in the sources.

**Strongest form.** A derived architecture.

**Fate.** An open lead. > "Attempt the nonlinear characterisation" — `research/new-core-search-2-synthesis.md`
**After 2026-12-01.** No longer holds: copy-driven.

**Grew out of:** Social negative image

### 18.18 Isospectral core

**Family:** New primitives · **Status:** dropped · **Sources:** `research/new-core-search-3-synthesis.md` (2026-11-27); `research/foundations/critique-isospectral-q35.md` (2026-11-27); `decisions.tsv` (2026-11-27)

**Versions.** 1. `research/new-core-search-3-synthesis.md` (2026-11-27): proposed as a structural safety net to replace the ledger's route counting. 2. `research/foundations/critique-isospectral-q35.md` (2026-11-27): not viable; it bounds intensity, not how far she follows him, and it loses fast mimicry.

**In plain words.** Her state is a symmetric square table of numbers (a matrix): its eigenvalues are how much intensity she holds, its eigenvectors how that intensity spreads over her face and voice channels. Her own learned dynamics rotate the arrangement, and only her body can change the eigenvalues, toward levels her body sets. Everything from him enters only as a rotation, and his pull is large only while she herself is moving. The intuition: he can turn her, but only her body can fill or drain her.

```mermaid
flowchart LR
  P["his face and voice"] -- "rotation only" --> M["her state matrix"]
  O["her own rotation"] --> M
  B["her body"] -- "changes intensity" --> M
  M --> F["her face and voice"]
```

**Equations.**

Update.

$$
\dot M=[\Omega_\theta(M,b,c),M]+S_\theta(\lambda(M),b)+[X(p,M,c),M]
$$

Her own rotation, her body's source and his rotation. Symbols: $M$ is her state matrix; $[X,M]=XM-MX$ turns $M$ without changing its eigenvalues; $\Omega_\theta$ is her own learned turning; $S_\theta$ is the body's source, set by her eigenvalues $\lambda(M)$ and body signals $b$; $c$ is context; $X=\sum_jw_jp_jA_j$ is his turning, built from his channels $p_j$, innate turning directions $A_j$ and weights $\lvert w_j\rvert\le c_j$.

Read-out to the body. $y_k=M_{kk}$ for the first $m$ modes: her face or voice channel $y_k$ reads the $k$-th diagonal entry.

Key property. $\frac{d}{dt}\mathrm{tr}(M^q)=q\,\mathrm{tr}(M^{q-1}S)$, so only the body source changes her spectrum (her eigenvalues). Here $\mathrm{tr}(M^q)$, the sum of the eigenvalues each raised to the power $q$, changes only through the body source $S$. Learning rule and objective: not specified in the sources.

**Strongest form.** One bound on all routes at once, for every parameter value, without counting routes. A nested chain of groups lets him reach only her fastest level.

**Fate.** Dropped as a safety net; the source split was kept as an idea. > "Verdict: NOT VIABLE as a Q35 option" — `research/foundations/critique-isospectral-q35.md`
**After 2026-12-01.** Partly holds: the copy reasons are gone, but it reduces to known phase locking. "Richness over provability" may revive the split.

**Grew out of:** —

### 18.19 Subgroup-chain access hierarchy

**Family:** New primitives · **Status:** never critiqued · **Sources:** `research/new-core-search-3-synthesis.md` (2026-11-27)

**In plain words.** With rotations nested one inside another, and his effect in the innermost, he reaches only her fastest level. The intuition: reflex, mood, temperament as who may touch what.

```mermaid
flowchart LR
  H["him"] --> R["reflex"]
  B["her body"] --> T["temperament"]
```

**Equations.** $so(n)\supset so(n_1)\supset\dots\supset so(n_L)$. Symbols: $so(n)$ is the set of rotations of all $n$ channels; each next set rotates fewer, down to $so(n_L)$, where he acts.

**Strongest form.** Access by structure.

**Fate.** Part of 16.18. > "order and access are structural, magnitudes are not." — `research/new-core-search-3-synthesis.md`
**After 2026-12-01.** Partly holds: see 16.18.

**Grew out of:** Isospectral core

### 18.20 Gauge-covariant ladder and pair orbit

**Family:** New primitives · **Status:** dropped · **Sources:** `research/new-core-search-3-synthesis.md` (2026-11-27); `decisions.tsv` (2026-11-27)

**In plain words.** She sees him only through measures that do not depend on how either face is described. The relationship is how his main patterns line up with hers. The intuition: relating without coordinates.

```mermaid
flowchart LR
  M["her state"] --> Q["overlap Q"]
  P["his read state"] --> Q
```

**Equations.** $Q=(U^\top V)\circ(U^\top V)$. Symbols: $U$, $V$: the main patterns of her state and of her reading of his; $\circ$: entrywise product; $Q$: how each of his patterns lines up with each of hers.

**Strongest form.** Frame-free relation.

**Fate.** Both reduced. > "pair-orbit relationship climbs to copy-in-a-frame" — `decisions.tsv`
**After 2026-12-01.** Partly holds: the ladder is not new.

**Grew out of:** Isospectral core

### 18.21 Input-driven semiautomaton state

**Family:** New primitives · **Status:** never critiqued · **Sources:** `research/mechanism/index.md` (2026-11-29); `research/mechanism/notes/merrill-2024-illusion-of-state-ssm.md` (2026-11-29)

**In plain words.** Each event acts on her state as its own transformation; order matters, and some events flip held switches. The intuition: relief is good news on a distressed switch.

```mermaid
flowchart LR
  E["events"] --> O["event operators"]
  O --> H["her state"]
```

**Equations.** $h_t=\bar A(e_t)\cdots\bar A(e_1)h_0$. Symbols: $h_t$: her state after $t$ events, $h_0$ at the start; $\bar A(e)$: the learned change event $e$ makes.

**Strongest form.** Inspectable operators.

**Fate.** No gain over a GRU. > "no mechanism-level reason for a separation was found." — `research/mechanism/index.md`
**After 2026-12-01.** Still holds: no decision touches it.

**Grew out of:** Dyadic map memory

### 18.22 Body as a field

**Family:** New primitives · **Status:** dropped · **Sources:** `research/mechanism/index.md` (2026-11-29); `research/mechanism/report.md` (2026-11-29)

**In plain words.** Her state is a pattern over a map of her body; his face is projected onto her sheet, weakened. The intuition: feel him on her own body map.

```mermaid
flowchart LR
  H["his face"] --> U["her body sheet"]
  U --> P["her episodes"]
```

**Equations.** One population: $\mu\partial_tu=-u+\int w(x-X)f[u(X,t)]dX+q$. Symbols: $u$: activity at point $x$ of her body map at time $t$; $\mu$: a time constant; $w$: how point $X$ excites or quiets $x$; $f$: activity to output; $q$: outside input, his face included.

**Strongest form.** Richness from structure.

**Fate.** A layout only. > "this gives a layout, not a new core." — `research/mechanism/report.md`
**After 2026-12-01.** Partly holds: richness may revive it.

**Grew out of:** —

# 19. The engine as built

The engine is the code that ran her from late November 2026. It has an innate body of needs, four routes that add up to her face and voice, readers fitted on recorded conversations, and a voice and laugh made from her own channels. Most of it implements the Cayley-ledger core (revision 9.2). On 2026-12-01 its copy guards were switched off and all work on it stopped, until a newly chosen design replaces it.

### 19.1 The engine as built: overview

**Family:** The engine as built · **Status:** built · **Sources:** `engine/README.md` (2026-11-26); `engine/shadow/shadow.py` (2026-11-26); `brief.md` (2026-11-30); `DECISIONS.md` D171, D177 (2026-12-01)

**Versions.** 1. M0, M4 (2026-11-26): innate table, ledger, body, routes, shadow; learned parts as stubs. 2. M6, M8 (2026-11-27): Claude coupling, nightly learning. 3. 2026-11-30: perception, voice, avatar, dyad fits. 4. D171, D177: net off, work stopped.

**In plain words.** Her body is six needs that can each be fully met, moved by his words, turn timing and her own speech as heard. Her 33 face and voice channels sum four routes: a quick echo of his face, slow held reactions, a quick judgment (appraisal) of his face changes, and a free display from her body alone. Claude writes her words; learning runs nightly on stored features, on the Mac. The intuition: a body of needs plus simple routes from his face.

```mermaid
flowchart LR
  H["his face"] --> R["echo held and appraisal routes"]
  W["his words"] --> B["her body needs"]
  B --> F["her face"]
  R --> F
  C["Claude"] --> V["her words"]
```

**Equations.**

Read-out (`engine/shadow/assemble.py`; `engine/shadow/shadow.py` ShadowPair.step).

$$
y=\mathrm{sat}\big(g\,y_f|_{SL}+y_f|_{\text{others}}+y_C+y_A+g_o\,y_o|_{SL}+y_o|_{\text{others}}\big),\quad \text{rendered}=\bar y+\mathrm{ledger}\big(u,a(y-\bar y)\big)
$$

Symbols: $y$ is her output; $\mathrm{sat}$ clips each channel to its range; $y_f$ is the echo, $y_C$ the cone, $y_A$ the appraisal, $y_o$ the free display; gates $g,g_o$ act only on the smile and laugh channels $SL$; $\bar y$ is a twin run on his neutral face; $u$ is his input; $a$ is the safety net's scale; $\mathrm{ledger}$ caps the partner-caused part $y-\bar y$. Net off (D171): rendered $=y$. Other parts: 17.2–17.27. Built, but catalogued elsewhere: Typed information flow T/F/Ω, rule T1 and the A5 firewall; Per-expression copy ceilings and zero-ceiling channels; Shadow run and the attenuate-only ledger; Scaled safety net: per-channel gain governor (family 4); Claude coupling as built; State-keyed retrieval of her own past into Claude's context (family 8); Distress-weighted replay and learning biases (S48) (family 10); Learning-progress curiosity (family 12); Relationship warmth ω and the session trace; Initiative (family 14).

**Strongest form.** Every frame has a measured partner-caused part.

**Fate.** Stopped for the face work and a new design.
> "M6 and all work on the engine as built (training, extraction, tuning, tests of its behaviour)" — `DECISIONS.md`

**After 2026-12-01.** Partly holds. Shadow, ledger and frozen gates served copy prevention and the old Principle 6; body, displays, readers and voice stay reusable for the design the operator chooses.

**Grew out of:** Cayley-ledger core, revisions 1–9.2

### 19.2 Innate body loads and drive

**Family:** The engine as built · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r3.md` (2026-11-26); `engine/state/body.py` (2026-11-26); `engine/state/drives.py` (2026-11-26); `DECISIONS.md` D172 (2026-12-01)

**Versions.** 1. r1: squared dead-band drive. 2. r3: contact and play deficits. 3. r5: contact per known person. 4. `body.py`: activation from his loudness and motion had no formula, so was held at 0, then dropped.

**In plain words.** She has six numbers in [0, 1]: energy, activation, aversion, and deficits of contact, play and learning progress. Energy falls while awake; surprising words raise activation; a threat reflex and hurtful words raise aversion; his presence and talk lower contact need; his likely laugh, play need. Her drive is each number's squared distance from a comfortable band; its changes move her face and pick what she replays. The intuition: every need can be fully met, so nothing is maximised.

```mermaid
flowchart LR
  W["his words"] --> B["her body needs"]
  P["his presence"] --> B
  R["threat reflex"] --> B
  B --> D["drive"]
  D --> F["her face"]
```

**Equations.**

State. $b=(E,A,V,K,P,I)$, $V=\min(1,V_F+h)$. Symbols: the six needs in order; $V_F$ is the threat-reflex part of aversion, $h$ the word-hurt part.

Update (`engine/state/body.py` Body._tick, _his_utterance).

$$
\begin{aligned}
A_L&\leftarrow\max(A_L,0.5\,s_{lex}^2),\quad h\leftarrow\max(h,v_w),\quad\text{decay }\tau=180\text{ s},\ 600\text{ s}\\
K&\leftarrow K\exp(-f_{id}\,e(t)\,dt/30),\quad P\leftarrow P(1-0.15\,\hat q),\quad I\leftarrow\max(0,I-0.5\,\pi_{topic})
\end{aligned}
$$

Symbols: $A_L$ the word part of activation; $s_{lex}$ surprise of his words; $v_w$ word hurt; decay 180 s for $A_L$, 600 s for $h$; $f_{id}$ familiarity; $e(t)$ his presence and talk; $dt$ the time step; $\hat q$ chance a listener laughs; $\pi_{topic}$ learning progress.

Objective (`engine/state/drives.py`).

$$
D(b)=\sum_i w_i\,\psi\big((\lvert b_i-b_i^*\rvert-\delta_i)_+\big),\quad D_p(N)=0.8\big[\psi((V-0.05)_+)+0.7\psi((A-0.15)_+)+0.5\psi((T-0.20)_+)\big]
$$

$D$ is her drive; $w_i$ weights; $b_i^*$ a band's centre, $\delta_i$ its half-width; $\psi(x)=x^2$; $(x)_+=\max(x,0)$; $D_p$ is his need $N$ read from his words, with slots $V,A,T$ (aversion, activation, tiredness). Check A14: drops of $D\le D(\text{start})+$ rises.

Learning rule: none in a session.

**Strongest form.** Relief is capped by the need present, so cannot be farmed.

**Fate.** Built; it has no bond need.
> "the drive set (E, A, V, K, P, I) has no bond need as such: K (in-session contact) is the nearest." — `DECISIONS.md`

**After 2026-12-01.** Partly holds. The satiable form fits the new Principle 6, but a bond need must learn from his smiles, which contact and play never read.

**Grew out of:** Cayley-ledger core, revisions 1–9.2

### 19.3 Relief and rise events

**Family:** The engine as built · **Status:** built · **Sources:** `engine/state/body.py` (2026-11-26)

**In plain words.** A need easing gives her a relief bump; his word need or her hurt rising gives a rise bump, masking relief three to one. Bumps drive her smile and worried-brow rows. The intuition: feelings are needs changing.

```mermaid
flowchart LR
  A["her needs"] --> B["relief and rise bumps"]
  B --> C["her face"]
```

**Equations.** $R'=\max(0,R-3S)$: $R$ the tick's need drops, $S$ its rises, $R'$ the relief left.

**Strongest form.** Her displays come from her needs, not labels of his face.

**Fate.** Built.
> "R' = max(0, R - 3 S) (M5); amplitudes R'/(R' + 0.02), S/(S + 0.02)" — `engine/state/body.py`

**After 2026-12-01.** Still holds.

**Grew out of:** Innate body loads and drive

### 19.4 Sigh and inhale

**Family:** The engine as built · **Status:** built · **Sources:** `engine/state/body.py` (2026-11-26)

**In plain words.** She sighs about every three minutes, more often when tired, as a one-second breath pulse. Before speaking she inhales. The intuition: a living body breathes.

```mermaid
flowchart LR
  A["her energy"] --> B["sigh chance"]
  B --> C["her face"]
```

**Equations.** $\lambda=\tfrac{1}{180}\big(1+2\max(0,0.5-E)/0.3\big)$ per second: the sigh rate $\lambda$ grows at low energy $E$.

**Strongest form.** Not stated in the sources.

**Fate.** Built; the inhale's caller was not wired.
> "rate 1/3 min x (1 + 2 max(0, 0.5 - E)/0.3), drawn from the agent's own noise (held in the shadow)." — `engine/state/body.py`

**After 2026-12-01.** Still holds.

**Grew out of:** —

### 19.5 Perception at the boundary

**Family:** The engine as built · **Status:** built · **Sources:** `engine/boundary/derived.py` (2026-11-26); `DECISIONS.md` D113 (2026-11-29)

**In plain words.** She measures his voice and breath as raw numbers; one text cleaner serves everyone. A reflex fires at his glare or loudness. The intuition: she senses everyone alike.

```mermaid
flowchart LR
  A["his face and voice"] --> B["features and threat reflex"]
  B --> C["her body"]
```

**Equations.** $V_F=g_{at}\max\big(f_{glare},f_{loud}(1-2f_{pos})_+\big)$. Symbols: $V_F$ threat load; $g_{at}$ his gaze at her; $f_{glare}$ his glare; $f_{loud}$ loudness over a floor; $f_{pos}$ his laugh or warm smile; $(x)_+$ keeps positives.

**Strongest form.** No labels anywhere.

**Fate.** Built.
> "Values are raw physical units" — `DECISIONS.md`

**After 2026-12-01.** Still holds.

**Grew out of:** —

### 19.6 Cry–laugh split

**Family:** The engine as built · **Status:** built · **Sources:** `engine/boundary/voice.py` (2026-11-30)

**In plain words.** Her ears split his voiced bursts into a rhythmic laugh part and a sob part. Only the laugh part reaches her laugh. The intuition: his crying must never make her laugh.

```mermaid
flowchart LR
  A["his voice"] --> B["laugh or sob split"]
  B --> C["her laugh"]
```

**Equations.** $BU_L=BU\cdot r\,(1-\max(q,s_{cry}))$: $BU$ burst energy, $BU_L$ its laugh part, $r$ rhythm depth, $q$ inhale-like tilt, $s_{cry}$ his distressed brow.

**Strongest form.** It fixed sobs reaching her laugh (r4).

**Fate.** Built as an innate reflex.
> "BU_L = BU r (1 - max(q, s_cry)), BU_S = BU - BU_L, s_cry = min(1, 2 sqrt(BI LD))" — `engine/boundary/voice.py`

**After 2026-12-01.** Still holds.

**Grew out of:** Cayley-ledger core, revisions 1–9.2

### 19.7 Face map and reading her own face

**Family:** The engine as built · **Status:** built · **Sources:** `engine/boundary/face_map.py` (2026-11-30); `research/questions.md` (2026-12-01)

**In plain words.** One fixed map turns his tracked face into her channels, mirrored. It also reads her own avatar, and run backwards it drives it. The intuition: both faces are read alike.

```mermaid
flowchart LR
  A["his face and her avatar"] --> B["one face map"]
  B --> C["her own coordinates"]
```

**Equations.** $u_k=\mathrm{clip}(\mathrm{mean}_{j\in k}\,bs_j,0,1)$: channel $u_k$ is the mean of its tracker muscle scores $bs_j$, kept in [0, 1].

**Strongest form.** Perceiving and producing share coordinates.

**Fate.** Built; read-back is weak.
> "today it reads back only a mouth smile reliably" — `research/questions.md`

**After 2026-12-01.** Still holds.

**Grew out of:** —

### 19.8 Free display and learning her own legibility

**Family:** The engine as built · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r4.md` (2026-11-26); `research/foundations/design-cayley-ledger.md` (2026-11-26); `engine/routes/free_display.py` (2026-11-26); `engine/learn/objectives.py` (2026-11-27); `research/new-core-search-16-synthesis.md` (2026-11-28)

**Versions.** 1. r3: own-state inputs only; innate rows for relief, distress, hurt, tiredness. 2. r4: plus a learned mix of her own synergies, trained for self-legibility. 3. r9: listener display added. 4. Pass 16 (2026-11-28): reader and learner may co-drift into a private code; anchor and drift monitor proposed.

**In plain words.** Her own expressions come from her body alone. Seven drivers (relief and rise bumps, word hurt, activation, low energy, learning progress, her laugh) pass through innate "newborn" rows: relief to smile and brighter voice, rise to worried brow and lower voice, hurt to looking away, tiredness to lowered lids. A learned network Δ adds her own synergies (muscles that move together), trained each night so her own reader can read her state from her face. The intuition: one map for showing and reading makes her legible.

```mermaid
flowchart LR
  B["her body"] --> N["newborn rows"]
  B --> D["learned synergies"]
  N --> F["her face"]
  D --> F
  F --> R["her own reader"]
  R -. "learns from" .-> D
```

**Equations.**

Read-out (`engine/routes/free_display.py` step).

$$
y_o=\big(\Pi_0d+\text{pulse}+\Delta(z_T)+L_d\big)\odot(1-p_{name}),\qquad \Delta=0.3\tanh(\tanh(zW_1)W_2)\,\mathrm{syn}
$$

Symbols: $y_o$ her free display; $d$ the seven drivers, e.g. $h/(h+0.15)$ for word hurt $h$; $\Pi_0$ innate rows (relief: lip pull 0.55, cheek 0.45); pulse the inhale and sigh breaths; $\Delta$ the learned synergies: a small network with weights $W_1$, $W_2$ on her state $z_T$, mixing synergy patterns $\mathrm{syn}$; $L_d$ listener display; $\odot$ channel-by-channel product; $p_{name}\le0.05$ damping from her words.

Objective (`engine/learn/objectives.py`).

$$
L_{display}=\mathbb E\lvert\tilde\Pi(\text{face})-s\rvert^2+0.3\,\mathbb E\lvert\text{anticipation}\rvert^2+0.1\lvert\delta\rvert^2
$$

Her reader $\tilde\Pi$ should recover her loads $s$ (aversion, activation, tiredness) from her face; $\mathbb E$ is an average over moments; $\delta$ is Δ's raw output, kept small; the anticipation term is 0 as built.

**Strongest form.** "Principle 3 run backwards": her face makes her state readable by the reader she uses on him (r4).

**Fate.** Built; Δ trains nightly.
> "**Free display** (revision 5 §2.7): Π_o = Π₀ + Δ + L_d." — `research/foundations/design-cayley-ledger.md`

**After 2026-12-01.** Partly holds. "No partner term" followed the old Principle 6; a bond need could add his affiliative signals.

**Grew out of:** Relief and rise events

### 19.9 Own-display mask

**Family:** The engine as built · **Status:** built, then removed · **Sources:** `engine/config/display_mask.py` (2026-11-29); `DECISIONS.md` D108 (2026-11-29)

**In plain words.** Her learned displays were barred from five muscles so she could not learn anger, disgust or contempt. That also blocked a puzzled frown and a sad brow, so the operator lifted it. The intuition: no angry face as a lever on him.

```mermaid
flowchart LR
  A["her state"] --> B["muscle mask"]
  B --> C["her face"]
```

**Equations.** Not specified in the sources.

**Strongest form.** No face could steer him.

**Fate.** Switched off; its definition is kept.
> "Q31 reversed: no expression is banned." — `DECISIONS.md`

**After 2026-12-01.** Still holds: the operator chose.

**Grew out of:** Free display and learning her own legibility

### 19.10 Innate display and its inverse reader

**Family:** The engine as built · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r6.md` (2026-11-26); `engine/routes/free_display.py` (2026-11-29); `engine/learn/nightly.py` (2026-11-27); `DECISIONS.md` D123, D127 (2026-11-29), D148 (2026-11-30)

**Versions.** 1. r1, r3: inverse of her expression map, then of her free display. 2. r6: his face rescaled to her range. 3. D123, D127: ridge inverse of the newborn rows; her range from her innate displays. 4. D148: live readers start from it; gates keep frozen copies.

**In plain words.** She reads any face, his, a recorded person's or her own, by asking which of her own needs would have made her show it. His face is first rescaled from his resting point and range onto her range, so a quiet person reads correctly. Running her newborn rows backwards gives aversion, activation and tiredness. At night the reader is refitted on her own face and known state, then applied unchanged to him. The intuition: she knows him through her own body.

```mermaid
flowchart LR
  H["his face"] --> C["rescale to her range"]
  C --> R["inverse of her display"]
  O["her own face"] --> R
  R --> V["his aversion activation tiredness"]
  B["her body"] -. "learns from" .-> R
```

**Equations.**

Read-out (`engine/learn/nightly.py` calibrated; `engine/routes/free_display.py` pi_tilde0).

$$
\tilde x=(x-b_{read})\,\frac{\sigma_{ref}}{\max(\sigma_{id},0.25\,\sigma_{ref})},\qquad \tilde\Pi_0=(P^\top P+0.01\,I)^{-1}P^\top
$$

$(V,A,T)=(\text{rise}+\text{word latch},\ \text{activation},\ \text{low energy})$ from $\tilde\Pi_0\tilde x$, clipped to [0, 1]. Symbols: $x$ his face channels, $\tilde x$ after rescaling; $b_{read}$ his resting face; $\sigma_{id}=(q_{95}-\text{median})/1.645$ his spread, from his 95th-percentile and median values; $\sigma_{ref}$ her spread, her largest innate amplitude/2.5; $\tilde\Pi_0$ the reader; $P$ newborn rows of five loads; $I$ the identity matrix; 0.01 a small damping.

Update. $b_{read}\leftarrow b_{read}+(m_s-b_{read})/\tau$: $m_s$ is his mean face in the session's low-need moments; $\tau=1$ in the first three calm sessions, 60 after an aversive one, else 6.

Learning rule. Nightly weighted least squares, her own face to her own loads, pulled 0.1 toward the start.

**Strongest form.** A quiet person's grieving face reads aversion 0.94 from day one, against 0.25 without rescaling (r6).

**Fate.** Built; every reader fit uses it.
> "Innate from day 1: the face is read as the agent's own state that would have produced it." — `engine/routes/free_display.py`

**After 2026-12-01.** Partly holds. "No gain on her face" and "fit only on her own data" were copy and old-Principle-6 rules; a bond need could now use this reading.

**Grew out of:** Free display and learning her own legibility; Reverse appraisal through her own body

### 19.11 Word-need reader

**Family:** The engine as built · **Status:** built · **Sources:** `engine/state/body.py` (2026-11-26); `engine/README.md` (2026-11-26)

**In plain words.** A network fitted on recorded speakers reads his need from his words. A higher reading replaces her estimate; a lower one lowers it only as far as the reader is sure. The intuition: weak evidence must not erase a worry.

```mermaid
flowchart LR
  A["his words"] --> B["word-need reader"]
  B --> C["his need per topic"]
```

**Equations.** $N\leftarrow\max(N,r)-c\,(N-r)_+$: $N$ her estimate of his need, $r$ the reading, $c$ its confidence, $(x)_+=\max(x,0)$.

**Strongest form.** It needs no labels.

**Fate.** Built; it replaced a raise-only rule.
> "evidence only raises N_L" — `engine/README.md`

**After 2026-12-01.** Partly holds (D171).

**Grew out of:** Innate display and its inverse reader

### 19.12 Λ, from his words to a listener's face

**Family:** The engine as built · **Status:** built · **Sources:** `engine/dyads/fit_lambda.py` (2026-11-30); `DECISIONS.md` D159 (2026-11-30)

**In plain words.** Λ predicts how a listener's face changes after his or her words. It feeds her gates (dials that damp her smiles) and displays. The intuition: rare cases from common pieces.

```mermaid
flowchart LR
  A["his or her words"] --> B["listener response"]
  B --> C["gates and displays"]
```

**Equations.** $\Lambda(e)=eW+b$: $e$ encodes the words; $W$, $b$ are fitted by least squares with a small penalty to listeners' face change.

**Strongest form.** Gate at misfortune 0.19 with Λ, 0.92 without (r7).

**Fate.** Built; failed on new people.
> "Λ does not rank wince-answered utterances higher on new people." — `DECISIONS.md`

**After 2026-12-01.** Still holds.

**Grew out of:** Innate display and its inverse reader

### 19.13 Word-to-valence hurt map

**Family:** The engine as built · **Status:** built · **Sources:** `engine/state/readers.py` (2026-11-26); `engine/learn/nightly.py` (2026-11-27)

**In plain words.** Nightly she learns which of his words came with her threat reflex. Later those words alone hurt her; a laughing teaser trains none. The intuition: a reflex teaches hurt.

```mermaid
flowchart LR
  R["threat reflex"] -. "learns from" .-> M["word hurt map"]
  M --> H["her hurt"]
```

**Equations.** $v_w=\mathrm{clip}([e,tc]W+b,0,1)$: $v_w$ word hurt; $e$ word code, $tc$ topic code; $W$, $b$ fitted; target the largest reflex over 3 s.

**Strongest form.** A reflex teacher, no hostility classifier.

**Fate.** Built.
> "Word -> V map (taught by the threat reflex in replay, M8): v_w in [0, 1]." — `engine/state/readers.py`

**After 2026-12-01.** Still holds.

**Grew out of:** Perception at the boundary

### 19.14 Ports from words to body and OwnHeard

**Family:** The engine as built · **Status:** built · **Sources:** `engine/state/ports.py` (2026-11-26); `DECISIONS.md` D133 (2026-11-29)

**In plain words.** Her speech reaches her state only as the words actually played, through five fixed functions (ports); an older face port was deleted. The intuition: she is changed by what she heard herself say.

```mermaid
flowchart LR
  A["her words"] --> B["what was played"]
  B --> C["five ports to her body"]
```

**Equations.** $P1=\Lambda_V(\mathrm{enc}(\text{words}))$: port 1, the aversion part of Λ (17.12) for her heard words, encoded by $\mathrm{enc}$.

**Strongest form.** Draft text cannot reach her state otherwise.

**Fate.** Built.
> "only inside one of these five functions" — `engine/state/ports.py`

**After 2026-12-01.** Partly holds: richness over provability.

**Grew out of:** —

### 19.15 Fast gear (quick echo)

**Family:** The engine as built · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r6.md` (2026-11-26); `research/new-core-search-synthesis.md` (2026-11-26); `engine/routes/fast_gear.py` (2026-11-26); `DECISIONS.md` D81 (2026-11-26)

**Versions.** 1. r5 (2026-11-26): fast per-expression mimicry within 0.45 s, gains learned within ceilings. 2. r6: fixed gains (lip pull 0.224, laugh burst 0.280, cheek 0.150), since a mirroring partner could drive learned gains to the cap. 3. r7: smile and laugh echo multiplied by the gate g. 4. r8: smile and laugh delayed to 0.80 s to wait for words. 5. r9 and the build: 0.45 s on every channel.

**In plain words.** Each of her channels echoes the same channel of his face 0.45 s later. Only his onsets count: his movement minus its own 4-second average, upward only on one-sided channels, times a small fixed factor. No other channel, no context and no learning enter; on smile and laugh channels the echo gate can turn it down. Frown channels never echo. The intuition: people return a quick, partial, automatic smile that slower routes cannot give.

```mermaid
flowchart LR
  H["his face"] --> D["0.45 s delay"]
  D --> O["onset above 4 s average"]
  O --> K["fixed gain per channel"]
  G["echo gate"] --> K
  K --> F["her face"]
```

**Equations.**

Read-out (`engine/routes/fast_gear.py` step).

$$
\begin{aligned}
x_{d,k}(t)&=u_k(t-0.45\,\mathrm s),\quad lp_4\leftarrow a\,x_{d,k}+(1-a)\,lp_4,\quad a=1-e^{-1/(4f_s)}\\
E_k&=x_{d,k}-lp_4,\qquad y_{f,k}=G_k\max(E_k,0)\ \text{(one-sided)},\qquad y_{f,k}=G_kE_k\ \text{(signed)}
\end{aligned}
$$

Symbols: $u_k$ his channel $k$; $x_{d,k}$ it delayed 0.45 s; $lp_4$ its 4-s running average, updated with step $a$; $f_s$ frame rate; $E_k$ his onset; $y_{f,k}$ her echo; $G_k$ innate gain, 0 on zero-ceiling channels. Check A1: $0\le y_{f,k}\le G_k\,x_{d,k}$ on one-sided channels.

State, update, learning and objective: none beyond the delay buffer and $lp_4$; nothing is learned.

**Strongest form.** She never shows more than a $G_k$ fraction of what he does at that instant, and no partner can grow or erode the reflex.

**Fate.** Built, as D81 required fast partial matching to stay.
> "No other partner channel, no context and no exogenous input enters (r6 §2.4)" — `engine/routes/fast_gear.py`

**After 2026-12-01.** Partly holds. The quick echo is still wanted, but freezing the gains and zeroing frowns were copy guards (D171); the gains could now be learned.

**Grew out of:** Cayley wrap fast fibre

### 19.16 Echo gate g and own-display gate g_o

**Family:** The engine as built · **Status:** built · **Sources:** `engine/routes/gates.py` (2026-11-26); `DECISIONS.md` D163 (2026-11-30)

**In plain words.** Two dials fitted on recorded listeners only turn down her smile echo (g) and own smiles (g_o), never reading his smile. The intuition: no laughing at grief.

```mermaid
flowchart LR
  A["his words and faces"] --> B["gates g and g_o"]
  B --> C["her smile and laugh"]
```

**Equations.** $g=\mathrm{clip}\big(\exp(b_0+\sum\beta_{ij}\phi_j(x_i))/m_{ref},0,1\big)$: $x_i$ inputs (words, her state); $\phi_j$ fixed shapes; $\beta_{ij},b_0$ fitted; $m_{ref}$ a scale.

**Strongest form.** Learned, not written.

**Fate.** g failed its test and runs at 1.
> "the trouble-to-ordinary ratio of g is 0.93" — `DECISIONS.md`

**After 2026-12-01.** Partly holds (D171).

**Grew out of:** Fast gear (quick echo); Λ, from his words to a listener's face

### 19.17 Held cone

**Family:** The engine as built · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r3.md` (2026-11-26); `research/foundations/design-cayley-ledger.r5.md` (2026-11-26); `engine/routes/cone.py` (2026-11-26)

**Versions.** 1. r3: slow traces of his face; toward his expression at most 0.10 per channel, away up to −1.40; gated by context. 2. r4: matrix fixed per session; per-channel budgets; innate sign mask. 3. r5: centred on his own resting face. 4. r9 and M8: hand-set sympathy entries and rule J removed; face-pair signs from recorded dyads. 5. M4: glare entries on her lip pull shrunk to −0.012, −0.0035.

**In plain words.** She keeps four slow averages (20 s, 2 min, 20 min, 3 h) of each of his channels, plus loudness, glare and laugh sound, measured from his usual resting face. A table of weights (a matrix) fixed for the session maps these to her channels: mostly each to itself, scaled by per-person warmth, plus innate threat entries (she looks away and her smile drops when he glares). Cross entries must follow sign tables and budgets. The intuition: his sad face can make her soften and speak gently, but not slowly turn into his sad face.

```mermaid
flowchart LR
  H["his face"] --> T["slow traces"]
  T --> M["session matrix"]
  W["warmth"] --> M
  S["sign tables"] --> M
  M --> F["her face"]
```

**Equations.**

State. Traces $\xi_m=h_m*x$, $\tau_m=$ 20 s, 2 min, 20 min, 3 h, $x=[u;f_{loud};f_{glare};f_{laugh}]$. Symbols: $x$ is his channels $u$ plus loudness, glare and laugh sound; $h_m*x$ is its running average over time $\tau_m$.

Read-out (`engine/routes/cone.py`).

$$
y_C(t)=\sum_{m=0}^{3}G^{(id)}_m\big(\xi_m(t)-b_{id}\big),\qquad \sum_j\lambda_{kj}\lvert G_{m,kj}\rvert\le F_m\,s_X\,c_k
$$

Symbols: $y_C$ the cone's output; $G^{(id)}_m$ the session's matrix for trace $m$, with diagonal $\omega_gF_ms_Cc_k$; $\omega_g$ warmth for the channel group; $F_m=(0,0.7,0.2,0.1)$ trace weights; $b_{id}$ his resting face; $c_k$ copy ceiling; $s_C,s_X$ route shares (same channel, cross); $\lambda_{kj}$ 1 for signed pairs, 0.3 unsigned.

Update. $G_m$ is latched at session start.

Learning rule. Learned cross entries were intended in replay; none is written.

**Strongest form.** A slow per-person coupling to his face whose pull toward copying is bounded by construction, with room for rich "away" reactions.

**Fate.** Built; its budgets were copy bounds, now dropped.
> "The held cone (spec §1.5.1; r5 §2.5, r6 §2.5, design §2.5): ungated within a session, centred across sessions." — `engine/routes/cone.py`

**After 2026-12-01.** Partly holds. Budgets and the toward limit were copy guards (D171); with cheap GPU training the coupling could be learned more fully.

**Grew out of:** Banded wrap and the no-demodulation rule

### 19.18 Dyad sign prior and signed synergies

**Family:** The engine as built · **Status:** built · **Sources:** `engine/dyads/fit_signs.py` (2026-11-30); `research/questions.md` (2026-11-29)

**In plain words.** Face pairs take the sign of how listeners and speakers co-move in recordings; other pairs follow her innate synergies (muscles that move together). The intuition: follow how people move together.

```mermaid
flowchart LR
  A["recorded conversations"] -. "learns from" .-> B["sign table"]
  B --> C["held cone"]
```

**Equations.** Sign of pooled $\rho$ (correlation) of 1-min means, kept where $\lvert\rho\rvert\ge0.2$.

**Strongest form.** Only smile pairs survived.

**Fate.** Built and fitted.
> "This becomes the agent's only allowed "toward" link" — `research/questions.md`

**After 2026-12-01.** No longer holds as a limit (D171).

**Grew out of:** Held cone

### 19.19 Appraisal display

**Family:** The engine as built · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r5.md` (2026-11-26); `engine/routes/appraisal.py` (2026-11-26); `engine/learn/objectives.py` (2026-11-27); `research/new-core-search-13-synthesis.md` (2026-11-28); `research/new-core-search-20-synthesis.md` (2026-11-29)

**Versions.** 1. r4: eight hand-named bases; input band-passed 20–90 s. 2. r5: two innate bases (glad-with, startle-orient) and two learned. 3. Build: five bases. 4. Pass 13 (2026-11-28): a fast 0.5–4 s band, "adopt with named fixes", not built. 5. Pass 20 (2026-11-29): her word-driven and face-driven displays are told apart only by input type.

**In plain words.** This route (the appraisal, a quick judgment) reads changes in his face over 20–90 s; steady levels give nothing. A small network looks at these changes, her body and warmth, and mixes five display bases: neutral; an innate return of his smile changes; innate orienting (look away, quieter voice) at sudden loudness; and two learned bases. At night the learned bases learn to foreshow her innate display. The intuition: context may freely steer a route that cannot hold a copy.

```mermaid
flowchart LR
  H["his face"] --> X["his face changes"]
  B["her body"] --> N["choice of bases"]
  X --> Y["appraisal display"]
  N --> Y
  Y --> F["her face"]
  D["her innate display"] -. "learns from" .-> Y
```

**Equations.**

Read-out (`engine/routes/appraisal.py`).

$$
\xi_A=h_{20s}*x-h_{90s}*x,\quad \alpha=\tanh(xW_1+b_1)W_2,\quad y_A=\sum_r\mathrm{softmax}(W\alpha)_r\,\Gamma^{(r)}\xi_A
$$

Symbols: $x$ his channels plus loudness, glare and laugh sound; $h_{20s}*x$, $h_{90s}*x$ its 20-s and 90-s averages, so $\xi_A$ keeps only changes; in $\alpha$, $x$ is the network's input (the changes, her state, body, warmth) and $W_1,b_1,W_2$ its weights; $\alpha$ a 12-number appraisal; softmax of $W\alpha$ (weights summing to 1) mixes the five bases $\Gamma^{(r)}$.

Objective (`engine/learn/objectives.py`).

$$
L_A=\mathbb E\,\big\lvert y_A(t)-\big(\Pi_0d(t+2\,\mathrm s)-\Pi_0d(t)\big)\big\rvert^2+0.001\,\lvert\Gamma^{(3,4)}\rvert^2
$$

$\mathbb E$ averages over time; $\Pi_0d(t)$ is her innate display now, so learned bases learn to lead it by 2 s; the last term keeps $\Gamma^{(3,4)}$ small. State and update: computed at 2 Hz; network and learned bases are untrained stubs.

**Strongest form.** With no steady output, any context may pick a reaction without making copying possible; learned reactions come from her own body (r5).

**Fate.** Built, mostly untrained.
> "The appraisal display (spec §1.5.2; r5 §2.6, design §2.5-2.7). Zero-DC within and across sessions." — `engine/routes/appraisal.py`

**After 2026-12-01.** Partly holds. Zero-DC and caps were copy bounds (D171); richness over provability favours the fast band.

**Grew out of:** Held cone

### 19.20 Listener display, laugh reader and her own laugh

**Family:** The engine as built · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r9.md` (2026-11-26); `engine/routes/learned_t.py` (2026-11-26); `engine/dyads/fit_ld.py` (2026-11-30); `engine/dyads/fit_qhat.py` (2026-11-30); `DECISIONS.md` D142, D160 (2026-11-30)

**Versions.** 1. r9 (2026-11-26): learned parts replace hand rules for concern face, play laughter and relief masking. 2. D95 (2026-11-27): head, gaze and voice data allowed. 3. D142 (2026-11-30): seven rows fitted; gaze and voice rows held at 0. 4. D139, D160 (2026-11-30): the laugh reader failed calibration, was disabled, then a refit passed.

**In plain words.** After each of his utterances she shows what a typical listener shows over the next 20 s (brow, lip, cheek, nods, tilt), given how his words read and the time since. At his utterance end she also estimates how likely a listener would laugh now, from Λ of recent utterances, turn order and how surprising his words were. That chance starts her own laugh, lowers her play deficit and feeds her gates. All inputs are words and timing. The intuition: she listens and laughs as listeners do after such words.

```mermaid
flowchart LR
  W["his words"] --> L["listener display"]
  W --> Q["laugh chance"]
  L --> F["her face"]
  Q --> F
  Q --> B["her play need"]
  R["recorded listeners"] -. "learns from" .-> L
  R -. "learns from" .-> Q
```

**Equations.**

Read-out (`engine/routes/learned_t.py`; `engine/state/body.py`).

$$
L_d=\mathrm{clip}(W\phi,-0.45,0.45),\quad \phi=\mathrm{onehot}(\mathrm{bin}_{2s})\otimes(1,V,A,T,\Lambda_{1:3}),\quad \hat q=\sigma\Big(b_0+\sum_{i,j}\beta_{ij}\phi_j(x_i)\Big)
$$

Symbols: $L_d$ listener display; $W$ fitted weights; $\phi$ features: a one-hot 2-s time-since bin times $(1,V,A,T,\Lambda_{1:3})$, his read aversion, activation, tiredness and three Λ values; $\hat q$ laugh chance; $\sigma$ an S-shaped squash to 0–1; $b_0,\beta_{ij},\phi_j(x_i)$ as in the gates. Her laugh amplitude is $0.40\,\hat q$. Update: $q_{trace}\leftarrow q_{trace}\,d+(1-d)\,\hat q$, $d=e^{-dt/180}$: a 3-min average of $\hat q$, $dt$ the time step.

Learning rule. $L_d$: ridge to listeners' channels minus their pre-utterance mean, 2-s bins over 20 s. $\hat q$: a listener laugh onset 0.3–2.0 s after the utterance end.

**Strongest form.** Listening and laugh timing learned without hand rules, and unable to copy his face.

**Fate.** Built and fitted; the laugh reader is live.
> "The engine uses each part's most recent F24 round (D143), so the refitted q̂ is **enabled**." — `DECISIONS.md`

**After 2026-12-01.** Partly holds. Words-only inputs followed copy rules and the old Principle 6 (D171, D172); more streams can now be learned.

**Grew out of:** Λ, from his words to a listener's face; Word-need reader

### 19.21 Turn model

**Family:** The engine as built · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r9.md` (2026-11-26); `engine/routes/learned_t.py` (2026-11-26); `engine/dyads/fit_turns.py` (2026-11-30); `engine/dyads/fit_theta_end.py` (2026-11-30); `DECISIONS.md` D145, D147, D157, D161 (2026-11-30)

**Versions.** 1. r9 (2026-11-26): small logistic models; her drives tilt a twice-a-second speak-or-wait choice. 2. Build: a constant hazard of once a minute without a fit. 3. D95 (2026-11-27): head, gaze and pitch inputs allowed. 4. D145, D147, D157 (2026-11-30): fitted; the threshold stays 0.5. 5. D155, then D161: MiniCPM-o, then a small real-time timing model, to replace it.

**In plain words.** In each silence she estimates the chance that his turn has ended, and the chance, moment by moment (the hazard), that she should start now. The inputs are the silence length, how complete his sentence is under a language model, whether the last utterance was a question and whose, and both people's face-muscle scores and head pose. When the end chance passes 0.5 she asks Claude for a reply. The operator set no hand-written limits on speaking first. The intuition: turn timing is learned from how people take turns.

```mermaid
flowchart LR
  H["his voice and face"] --> P["turn-end chance"]
  S["silence length"] --> P
  P --> C["Claude"]
  C --> V["her words"]
  R["recorded conversations"] -. "learns from" .-> P
```

**Equations.**

Read-out (`engine/routes/learned_t.py`).

$$
p_{end}=\sigma(w_0+x\cdot w),\qquad h=\sigma(w^{haz}_0+x\cdot w^{haz})
$$

Symbols: $p_{end}$ chance his turn ended; $h$ the hazard; $\sigma$ an S-shaped squash to 0–1; $x$ the inputs; $w_0,w,w^{haz}_0,w^{haz}$ fitted weights. She sends when $p_{end}\ge\theta_{end}=0.5$; without a fit $h=1/60$ per second.

Learning rule (`fit_turns.py`, `fit_theta_end.py`). $p_{end}$ target: the next speaker is not the last one; hazard target: this side starts within 0.5 s; logistic with a small ridge. $\theta_{end}$: best Wasserstein-1 match of would-be send times plus latency to recorded response onsets, with no more false starts than at 0.5.

**Strongest form.** Learned timing in place of hand rules; its held-aside log loss beats the base rate.

**Fate.** Fitted, but planned to be replaced by a real-time timing model.
> "With MiniCPM-o now the turn-taking layer (D155), this fit may be superseded." — `DECISIONS.md`

**After 2026-12-01.** Still holds: the replacement is for timing quality, not a dropped rule.

**Grew out of:** Initiative

### 19.22 Output assembly

**Family:** The engine as built · **Status:** built · **Sources:** `engine/shadow/assemble.py` (2026-11-26)

**In plain words.** Her channels sum the four routes, clipped to each channel's range, then pass a 4-Hz "muscle" filter. The intuition: physical limits are the last bound.

```mermaid
flowchart LR
  A["four routes"] --> B["sum clip and smooth"]
  B --> C["her face and voice"]
```

**Equations.** $H(s)=\omega^2/(s^2+2\zeta\omega s+\omega^2)$, $\omega=2\pi\cdot4$ Hz, $\zeta=0.8$: $H$ is the filter's response at frequency variable $s$; $\omega$ its 4-Hz corner; $\zeta$ its damping.

**Strongest form.** Not stated in the sources.

**Fate.** Built; since D171 the only bound.
> "sat clips each channel to its nominal range: one-sided and zero-ceiling channels [0, 1], signed channels [-1, 1]." — `engine/shadow/assemble.py`

**After 2026-12-01.** Still holds.

**Grew out of:** —

### 19.23 Her voice: Kokoro through WORLD

**Family:** The engine as built · **Status:** built · **Sources:** `research/foundations/design-cayley-ledger.r2.md` (2026-11-26); `research/foundations/design-cayley-ledger.r6.md` (2026-11-26); `research/new-core-search-11-synthesis.md` (2026-11-28); `engine/output/prosody.py` (2026-11-30); `engine/output/tts.py` (2026-11-30); `DECISIONS.md` D119 (2026-11-29)

**Versions.** 1. r2: speech takes phrase targets (pitch level and range, loudness, rate, pause) from her state; text gives only a zero-mean contour. 2. r6: WORLD resynthesis replaces, not shifts, phrase prosody. 3. r7: pauses fixed by boundary type. 4. Pass 11 (2026-11-28): a fixed Kokoro voice; the synthesiser's text-predicted intonation discarded to close a route from words to voice; writing Kokoro's internal curves kept as a later option; learned style latents rejected. 5. D119 (2026-11-29): built, keeping half of Kokoro's own pitch movement.

**In plain words.** Claude's words, stripped of laughter words and fillers, are spoken by a fixed voice. Each sentence is then re-rendered so its pitch level, pitch range, loudness and rate follow her own voice channels, around an innate statement or question pitch shape chosen only by punctuation. Pauses are innate, scaled by her pause channel. The intuition: her voice carries her state, not a feeling the synthesiser guesses from the words.

```mermaid
flowchart LR
  C["Claude"] --> T["fixed voice"]
  T --> R["re-render"]
  S["her voice channels"] --> R
  Q["question or statement"] --> R
  R --> V["her voice"]
```

**Equations.**

Read-out (`engine/output/prosody.py`).

$$
F0(t)=F0_{agent}\exp\big(\text{level}+\text{range}\cdot\text{template}(t)\big),\qquad \text{range}=\mathrm{clip}(1+2\,FR,0.2,2)
$$

Loudness is scaled by $\exp(2\,EN\,s_{EN})$ and frames re-timed by $1/(1+2\,RT\,s_{RT})$; pauses are 0.20 s at a comma and 0.40 s at a sentence end, times the pause factor. Symbols: $F0(t)$ her pitch over time; $F0_{agent}$ the voice's median pitch; level, set by her pitch channel; template the innate statement or question shape; $FR,EN,RT$ her pitch range, loudness and rate channels; $s_{EN},s_{RT}$ the voice's own spreads.

State, update and learning: none; this is innate body.

**Strongest form.** Each channel is set separately, without crosstalk, and checked after rendering (pass 11).

**Fate.** Built.
> "the rendered contour keeps half of Kokoro's own pitch movement around the template" — `DECISIONS.md`

**After 2026-12-01.** Partly holds. Per-channel voice ceilings and the closed words-to-voice route were copy and influence guards (D171); the explicit-input decoder is open to revive.

**Grew out of:** Vocal body

### 19.24 Laugh synthesizer

**Family:** The engine as built · **Status:** built · **Sources:** `engine/output/laugh.py` (2026-11-30); `DECISIONS.md` D125 (2026-11-29)

**In plain words.** Her laugh is made from her own channels: pulses at her voice pitch, 5-Hz pulsing set by her rhythm channel, breath noise, a vowel filter. It is silent below a floor. The intuition: her laugh belongs to her body.

```mermaid
flowchart LR
  A["her laugh channels"] --> B["laugh synthesizer"]
  B --> C["her voice"]
```

**Equations.** Pulsing depth $y_{RHY}/y_{BU_L}$, her rhythm channel over her laugh-burst channel; silent when all inputs are below $\theta_L=0.04$.

**Strongest form.** Not stated in the sources.

**Fate.** Built.
> "There is no sob source." — `DECISIONS.md`

**After 2026-12-01.** Still holds.

**Grew out of:** Cry–laugh split

### 19.25 Visemes

**Family:** The engine as built · **Status:** built · **Sources:** `engine/output/visemes.py` (2026-11-30); `DECISIONS.md` D130 (2026-11-29)

**In plain words.** While she speaks, her mouth takes one fixed shape per class of speech sound. For each rig muscle value (blendshape), the avatar takes the larger of this and her expression. The intuition: articulation is body, not feeling.

```mermaid
flowchart LR
  A["her words"] --> B["mouth shapes"]
  B --> C["her face"]
```

**Equations.** $bs=\max\big(bs_{rendered},\mathrm{clip}(\text{viseme},0,1)\big)$: $bs$ a blendshape, viseme the mouth shape's value for it.

**Strongest form.** Not stated in the sources.

**Fate.** Built.
> "the same articulation for every word. It reads no state." — `DECISIONS.md`

**After 2026-12-01.** Still holds.

**Grew out of:** —

### 19.26 Runtime invariants and the innate lock

**Family:** The engine as built · **Status:** built · **Sources:** `engine/invariants/asserts.py` (2026-11-26); `engine/shadow/shadow.py` (2026-11-26)

**In plain words.** Every hand-set number sits in one table, locked by a checksum, with its reason. Checks run every frame, each with a fixed fallback, such as a bad gate going to its constant. The intuition: what is innate is listed.

```mermaid
flowchart LR
  A["innate table"] --> B["checks every frame"]
  B --> C["fallbacks"]
```

**Equations.** For example A2: $0\le g\le1$ and $0\le g_o\le1$, for the echo gate $g$ and own-display gate $g_o$.

**Strongest form.** Failures stay local.

**Fate.** Built; copy checks leave (D171).
> "The fast loop never stops; Claude is not told." — `engine/shadow/shadow.py`

**After 2026-12-01.** Partly holds.

**Grew out of:** —

### 19.27 Offline dyad fit and learning from recorded dyads

**Family:** The engine as built · **Status:** built · **Sources:** `engine/learn/fitted.py` (2026-11-30); `research/questions.md` (2026-11-30)

**In plain words.** Her readers and listener parts are fitted on recorded conversations, no labels, the listener in her place. A part failing its test is switched off. The intuition: she learns by watching.

```mermaid
flowchart LR
  A["recorded conversations"] -. "learns from" .-> B["her readers"]
  B --> C["her face"]
```

**Equations.** In the component entries.

**Strongest form.** No hand-written situation rules.

**Fate.** Built; most fits failed on new people.
> "Most learn little that holds beyond their training people." — `research/questions.md`

**After 2026-12-01.** Partly holds: GPU training is cheap.

**Grew out of:** —

# Worth reviving

These are dropped or shelved ideas whose stated reason for dropping no longer holds after the 2026-12-01 decisions, or that were cut for cost or for being hard to prove. Each line says why. The reasons come from the entries' Fate and After lines; whether to revive any of them is the operator's choice.

**Dropped mainly because they could let her copy him (D171 removes that reason):**

- [2.1 Dyadic contingency sheaf](#21-dyadic-contingency-sheaf): its split of a relationship into mimicry loops and co-regulation loops was held only because one scalar acted as a flat-to-copy dial.
- [2.2 Relative-frame transport](#22-relative-frame-transport): failed only as "copy in a frame"; the split between what he shows and what he holds, and stance as a rotation, are open again.
- 2.6 Modulated persistence manifolds: failed only the copy rule; moods whose very existence her drives switch on and off are open again.
- [3.2 Cayley wrap fast fibre](#32-cayley-wrap-fast-fibre): cut because cross-channel routes broke per-channel copy ceilings; a learned, context-sensitive fast reflex is open again.
- 3.5 Banded wrap and the no-demodulation rule: its layout, a slow mind that knows everything, was faulted only for muting her, and the muting came from the copy bound.
- [3.4 Event-onset release](#34-event-onset-release): cut as a copy-pricing device; a cheap stream of his expression onsets into her slow mind is still a usable idea.
- [18.18 Isospectral core](#1818-isospectral-core): "her body sets how much, he only rearranges" was dropped on copy grounds and is a rich structure in its own right.
- 18.7 Twelve biological constraint primitives and 18.5 Symmetry proposals: probe, address, binding, measure, chasing, set point, twisted gate: judged only as copy guards; several (topology switch, sensitivity, write-enable, bistable front, chasing, trained set point) are rich state dynamics.
- [11.14 Exchangeable body slots](#1114-exchangeable-body-slots), 11.19 Bilinear relational state and 11.13 Transition-keyed contingency head: each was faulted because copying became its default or attractor.
- 9.6 Role-symmetric dyadic turn model and 9.11 Partner-free turn hazard and raw-prosody route: held back partly for copy risk; the real-voice hazard can now be used at full strength.
- [19.15 Fast gear (quick echo)](#1915-fast-gear-quick-echo), [19.17 Held cone](#1917-held-cone) and 19.16 Echo gate g and own-display gate g_o: gains were frozen, frowns zeroed and cross-channel entries left out to prevent copying; learned versions are now allowed.
- 16.21 Repair credit and rupture–repair: rejected because a partner held low would train a settled copy; a bond need that satiates at moderate matching answers this directly.
- 16.6 Anti-repetition drive on the pair's history and [16.7 Below-chance coupling](#167-below-chance-coupling): framed as copy prevention, but useful as satiable variety and human realism.

**Dropped or limited by the old Principle 6 (D172 now lets his affiliative signals satisfy a need and be learned from):**

- 10.6 Draft selection by predicted drive change: IS-9 removed it over flattery; a satiable bond term that fades when sated can return.
- 14.6 Contingent response credit: rejected because the credit was his attention; a direct candidate for "manner learned by living with people".
- 14.11 Partner-shaped manner only through non-contingent routes: its premise no longer holds, so contingent routes reopen.
- 11.23 Per-person partner model in the learning sector: its words-only, face-never design came from the old rules; never run, only predicted weak.
- 11.17 Marked residual: about me or about him: "he answered me" was kept out of every target; it is now a natural satisfier to learn from.
- [5.14 Learned posture map U](#514-learned-posture-map-u): excluded because it learned from his warmth.
- 14.12 Source-attributed relief: orienting to him when in need is now allowed.
- 13.5 Contact counted from her own turns, [13.12 Contact deficit](#1312-contact-deficit) and [13.13 Play deficit](#1313-play-deficit): they refused to read his smiles and laughter; they can now take them as satisfiers.
- 15.3 Efficacy-indexed slow level and 15.2 Proportional-hazard nesting: the forbidden "this person's smiles regulate me" is now close to the intended bond.
- 15.10 Mood as a broadcast integral of her own errors and 15.8 Learning that controls itself: their input masks came from the old Principle 6.
- 2.3 Partner as learned regulator, with the care term and 16.11 Care as her own drive at his inferred body: care that responds to his state was withdrawn or fenced under the old rule.
- [1.2 Wordless separation call](#12-wordless-separation-call): deliberately learned nothing from his answer; a bond-type call may now learn from it.
- 17.15 Test-time-trained face generator and 17.10 Vocal convergence with him: blocked by "no learning from his face" and by copy rules.
- 1.13 Robust homeostatic regulator and 1.10 Costate: shadow prices of needs broadcast as affect: their limits on learning from his engagement are gone; the few-gauges objection (D68) still stands.

**Cut for being hard to prove, or bounded only to make a proof work (richness over provability):**

- 5.2 An energy landscape of lived episodes (IS-2): the bound that kept the need bias a tie-breaker was for provability.
- 5.15 Choice as inference over her own policy, 5.16 Habit prior with bounded deviation and 5.17 Bounded per-person shift of her turn timing: needs were made inert, and bounds kept tight, for worst-case proofs.
- [5.11 Liveness gate](#511-liveness-gate): cut because it could not be proved within one session; a multi-session probe was kept "for a later version".
- 12.18 Multi-timescale delta-rule memory heads and [12.19 Titans momentum memory](#1219-titans-momentum-memory): fast heads were cut, and gates left fixed, to keep a provable fixed point.
- [1.7 Thermodynamic mirror flow](#17-thermodynamic-mirror-flow) and 1.12 Contingency homeostat (the need to be answered): stood down partly for proof gaps.
- 11.16 Action-masked identifiable dyadic latent: dropped because it "identifies but does not bound".
- 10.1 Processing settings as a channel, 10.10 Reinforced in-context learning and internal rehearsal and 10.11 Sequential Monte Carlo steering of drafts: never tested, not refuted.
- [18.22 Body as a field](#1822-body-as-a-field) and 18.16 Contrastive individuation: dropped as "a layout" or "an objective, not a core".

**Cut for cost (GPU training is now cheap; only inference must fit the M1):**

- 1.19 Surprise-gated re-noising in a rolling dyadic diffusion: diffusion training cost was a concern.
- [9.7 Felt-time recency](#97-felt-time-recency): held back by the cost of retraining a turn model.
- 12.6 Declared long-term state of the build core: the world model, mood ladder and slots were declared but never built, for lack of time and compute.
- 16.14 Initiative: when she speaks first: the drive-tilted hazard waited on the unbuilt world model.
- 5.18 Learned long-horizon homeostatic value: gated off for lack of a proven sign; the wrong-sign result is real, so it needs a better value, not only a looser rule.
- 19.12 Λ, from his words to a listener's face and 19.27 Offline dyad fit and learning from recorded dyads: failed on new people for lack of data; larger fits are now affordable.

Still binding, so not on this list: costs that are Claude calls rather than GPU time (for example 10.13 Forked-contrast coupling), the M1 inference limit (which ended 10.19 MiniCPM-o as the full-duplex layer, with a hidden-state bridge), and objections on the merits that never rested on the old rules.

# Recurring pieces

A few building blocks reappear across many ideas. Each is given in one source's form; the entries give the variants.

### Satiable drive with a dead band

$$
\mathcal D(b)=\sum_i w_i\,\psi\big((\lvert b_i-b_i^*\rvert-\delta_i)_+\big),\qquad \psi(x)=x^2
$$

Each body variable $b_i$ has a set point $b_i^*$; inside a dead band $\delta_i$ there is no pull at all, and outside it the pull grows with the square of the distance, weighted by $w_i$ (`engine/state/drives.py`). Variants: the Keramati–Gutkin form $D=(\sum_j\lvert b_j-b_j^*\rvert^n)^{1/m}$ with $n\gt m\gt 1$ (`research/foundations/sketches/deep-learning-researcher.md`), and the bounded need of the internal-state rounds, $\delta_{t+1}=\mathrm{clip}(\delta_t+\lambda\Delta-\kappa\iota_t\Delta,0,\delta_{\max})$ with $D=\delta^p/p$ (`research/mechanism/candidates/internal-state-round-3.md`). Appears in 19.2 Innate body loads and drive, 5.5 One generative core (IS-4 to IS-9), [5.6 Bond need dynamics](#56-bond-need-dynamics), 13.15 Social bonding as a satiable need (Principle 6), 1.10 Costate: shadow prices of needs broadcast as affect, [13.8 Two-sided drives](#138-two-sided-drives) and most cores.

### Valence as the rate of drive reduction

$$
v(t)=-\frac{d\mathcal D}{dt}
$$

She feels good while a need is being met and bad while it grows; valence is read out of the drive's change, not set as a variable (`research/positive-drives-synthesis.md`; `research/foundations/costate.md`). Appears in 13.11 Valence as the rate of drive reduction, [1.7 Thermodynamic mirror flow](#17-thermodynamic-mirror-flow), 2.8 Own-body generative model with a counterfactual self, 3.1 Cayley-ledger core, revisions 1–9.2 and 16.21 Repair credit and rupture–repair.

### A ceiling on what a satiable need can be worth

$$
\sum_t\gamma^t\,(D_t-D_{t+1})\le D_0
$$

If reward is drive reduction, the most any future can be worth is the drive she has now, so a sated need pulls on nothing (`research/mechanism/notes/keramati-gutkin-2014-homeostatic-rl.md`). Appears in 13.15 Social bonding as a satiable need (Principle 6), 5.18 Learned long-horizon homeostatic value, [13.17 Empathic coupled drive](#1317-empathic-coupled-drive) and 6.9 Deficit-clipped need energy.

### Delta-rule (fast-weight) memory

$$
S_t=\alpha_t\,S_{t-1}\big(I-\beta_t k_t k_t^\top\big)+\beta_t\,v_t k_t^\top
$$

A matrix memory $S$ stores value $v$ under key $k$; writing first erases what the key held, $\beta_t$ sets how hard to write and $\alpha_t$ how fast to forget (`research/mechanism/notes/yang-kautz-hatamizadeh-2025-gated-deltanet.md`). Appears in 5.1 The felt-consequence memory (IS-1), 12.18 Multi-timescale delta-rule memory heads, [12.19 Titans momentum memory](#1219-titans-momentum-memory), 1.14 Affect as self-rewriting associative memory, 1.17 Efference-keyed somatic memory and [6.16 A4, the Living Learner](#616-a4-the-living-learner).

### Need-conditioned queries

$$
\alpha_j=\mathrm{softmax}_j\!\left(\frac{q(n_t)^\top k(o_j)}{\sqrt d}\right)
$$

Her current needs $n_t$ form the question $q$ with which she attends to things $o_j$ (cues, memories, response options), so hunger makes food cues salient (`research/mechanism/candidates/cascade-round-2.md`). Other forms: $\mathrm{value}(i)=\mu\cdot k_i$ with $\mu$ the costate (`research/foundations/costate.md`), and $q=W_k k_u+W_n n_t$ (`research/mechanism/candidates/concern-attention.md`). Appears in 13.2 Need field and need-conditioned attention, 9.8 A′ need-conditioned opportunity attention, [12.14 Concern attention](#1214-concern-attention), 10.7 State-keyed retrieval of her own past into Claude's context, 6.14 Precision as attention with the need in the query and 13.9 Deficit-gated cue salience.

### Max-of-decaying latch

$$
s\leftarrow\max\!\big(s\,e^{-\Delta t/\tau},\,u\big)
$$

A new event $u$ raises the trace to at least its own size, and otherwise the trace decays with time constant $\tau$; repeats refresh it but do not pile up (`research/mechanism/candidates/sketch-action-readiness.md`). Appears in [12.15 Max-of-decaying latches](#1215-max-of-decaying-latches), 19.2 Innate body loads and drive (the hurt latch), [10.15 Action readiness](#1015-action-readiness), 11.24 Reading his earlier words and the governor of 4.19 Scaled safety net: per-channel gain governor.

### Hazards for when to act

$$
\log\lambda_k(t)=\log\lambda_k^{\mathrm{pop}}(t)+s_k(t)
$$

The chance per moment that she starts move $k$ (speak, nod, laugh) is a population rate learned from recorded people, shifted by a term $s_k$ that her state sets (`research/mechanism/candidates/cascade-round-1.md`). Other forms: the proportional hazard $h_m=h_m^0\exp(\beta^\top u_t)$ (`research/new-core-search-5-synthesis.md`) and the built turn hazard $h=\sigma(w_0+x\cdot w)$ (`engine/routes/learned_t.py`). Appears in [9.4 Uptake–form field](#94-uptakeform-field), 9.8 A′ need-conditioned opportunity attention, [10.22 Two-clock hazard](#1022-two-clock-hazard), [19.21 Turn model](#1921-turn-model), 16.14 Initiative: when she speaks first, 15.2 Proportional-hazard nesting and [19.4 Sigh and inhale](#194-sigh-and-inhale).

### Per-expression ceilings

$$
s_k=c_k\tanh(\cdot),\qquad \lvert f_{kj}\rvert\le c_k
$$

Each expression channel $k$ has a fixed maximum $c_k$ that no learned route can exceed (`research/mechanism/candidates/coupling-round-1.md`; `research/new-core-search-synthesis.md`). They began as copy bounds; after D171 only the face's and voice's physical limits remain required. Appears in 4.4 Per-expression copy ceilings and zero-ceiling channels, 10.23 Signed, ceiling-bounded gain on expressive tendencies, [19.17 Held cone](#1917-held-cone), 19.20 Listener display, laugh reader and her own laugh and many of the new primitives.

### A shadow (counterfactual) twin

$$
r=y-\bar y
$$

A second copy of her runs on the same inputs except that his face is held neutral; the difference $r$ between her real output $y$ and the twin's $\bar y$ is what he caused (`engine/shadow/shadow.py`). Appears in 4.6 Shadow run and the attenuate-only ledger, 2.8 Own-body generative model with a counterfactual self, 14.12 Source-attributed relief, 4.24 Two-sector body (felt and learning sectors) and 9.8 A′ need-conditioned opportunity attention.

### Her own random variation as an instrument

$$
G^*=\mathrm{Cov}(f_{s+\delta},\xi_s)\,\Sigma_\xi^{-1}
$$

She adds small random variation $\xi$ to her own expressions; whatever in his later face $f$ co-varies with it must have been caused by her, which separates "he answers me" from "he was going to do that anyway" (`research/new-core-search-8-synthesis.md`). Appears in 11.5 Her own random variation as an instrument, 5.10 Discounting the smiles she caused, [5.11 Liveness gate](#511-liveness-gate), 2.8 Own-body generative model with a counterfactual self, 6.26 A6, Developmental Co-regulation and 14.4 Learning the self–other map from being mirrored.

### Reading him with her own model

$$
\dot\xi_p=F_\theta(\xi_p)+L\,(y_p-G\,\xi_p)
$$

She runs her own body model $F_\theta$ as a guess $\xi_p$ of his state and corrects it by how far the face it predicts, $G\xi_p$, is from his real face $y_p$ (`research/foundations/robust-regulator.md`). The built version is a fixed inverse of her own display map, $\tilde\Pi_0=(P^\top P+0.01I)^{-1}P^\top$ (`engine/routes/free_display.py`). Appears in 11.1 Reading by Bayesian filtering with her own model, 19.10 Innate display and its inverse reader, 11.26 Reading him by inverting her own render–read loop, 14.1 Self-babbling: learning her own face first, [6.12 A3, the Deep Self-Model](#612-a3-the-deep-self-model) and [11.20 Character reading](#1120-character-reading).

### Removing her own echo before reading him

$$
b^P=\beta_\theta\!\big(G_\theta^{-1}(y^P-M_\theta[y^A])\big)
$$

Before reading his face $y^P$, she subtracts the part $M_\theta[y^A]$ that is only his reaction to her own face $y^A$ (`research/foundations/sketches/developmental-psychologist.md`). Appears in 11.2 Echo removal before reading him, 5.10 Discounting the smiles she caused, 2.11 Self-invariant maps (no-go result, G-mirror test) and [11.12 Social negative image](#1112-social-negative-image).

### Nightly consolidation

$$
C_k\frac{du_k}{dt}=g_{k-1,k}(u_{k-1}-u_k)+g_{k,k+1}(u_{k+1}-u_k)
$$

What she learns by day sits in a fast variable $u_1$ and seeps into slower and slower variables $u_k$ overnight, so old learning fades slowly instead of being overwritten (`research/mechanism/notes/benna-fusi-2016-synaptic-consolidation.md`). The built engine instead pulls nightly fits toward the innate weights, $\theta\leftarrow\theta-\eta(\mathrm{clip}(g)+\lambda(\theta-\theta_0))$ (`research/new-core-search-16-synthesis.md`), and weights replay by distress, $w=1+3\min(1,\mathcal D_p/0.05)$ (`DECISIONS.md` D100). Appears in 12.21 Nightly consolidation (generative replay, GEM, Benna–Fusi), [12.1 State-tagged replay (S6)](#121-state-tagged-replay-s6), 12.7 Distress-weighted replay and learning biases (S48), 12.2 Two stores with interleaved replay and 5.4 Hippocampus and cortex split (IS-12).

### Multi-timescale leaky traces

$$
h_t=e^{-\Delta_t a}\,h_{t-1}+\big(1-e^{-\Delta_t a}\big)\,x_t
$$

A trace $h$ follows its input $x$ with a decay rate $a$; a bank of such traces with time constants from seconds to hours gives her reflex, mood and temperament scales (`research/mechanism/notes/gu-dao-2023-mamba.md`; built with 20 s, 2 min, 20 min and 3 h in `engine/routes/cone.py`). Appears in [19.17 Held cone](#1917-held-cone), 15.5 Faithful affect dynamics (linear, leaky, state-dependent recovery), 15.1 Fixed frequency and recency banks, 12.6 Declared long-term state of the build core and 19.16 Echo gate g and own-display gate g_o.

### Divergence budgets

$$
\sum_t\mathrm{KL}\!\left(p_t\,\Vert\,p_t^0\right)\le\varepsilon_T
$$

Over a turn, the distribution $p_t$ of what she does may differ from a reference $p_t^0$ (for example, what she would do without his influence) only by a total amount $\varepsilon_T$ (`research/mechanism/candidates/cascade-a-prime-addendum.md`). Choosing the best of $N$ drafts is a special case, with $\mathrm{KL}\le\log N-(N-1)/N$ (`research/llm-coupling-synthesis.md`). Appears in 4.31 Per-turn divergence budget on his raw voice and face, 10.27 Route-typed coupling frame, 4.25 Divergence bound on non-face routes, 4.8 Influence budget as a privacy sanitizer, 10.6 Draft selection by predicted drive change and 10.30 Claude-written short replies selected by the engine. After D171 they are no longer required as copy guards.

### Learning progress as a satiable variable

$$
\pi=\max\big(0,\ \bar e_{\text{prev}}-\bar e_{\text{latest}}\big)
$$

Curiosity is the recent drop in her own prediction error $\bar e$; it is a body variable with a set point, so it satiates like the others (`research/foundations/design-cayley-ledger.r4.md`; `engine/state/readers.py`). Appears in 14.2 Learning-progress curiosity, 5.19 Novelty need as information gain and 14.8 Floored own-body empowerment.
