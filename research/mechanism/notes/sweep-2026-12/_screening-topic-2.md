# Screening, topic 2: Fast weights and test-time training (models that learn while they run)

Written 2026-12-01 for sweep-2026-12. Scope agreed with the coordinator: the *learning-while-running* side, meaning test-time training of whole models or agents, weight updates during deployment, hypernetwork-generated adapters, plasticity rules, and stability over long streams. Sequence-layer primitives (Mamba-3, Kimi Linear, MesaNet, log-linear attention, EBTs, HRM/TRM) belong to topic 1 and are only cross-referenced here.

Markers: **[read]** = methods read in the original and a note written in this folder. **[abs]** = judged from the arXiv abstract only. **[title]** = judged from the title only. **[repo: file]** = already noted in the repo (found by grepping research/ for the arXiv id) or noted in this sweep by another topic agent. Nothing marked [abs] or [title] is described as having been read.

## Method
- Source: the arXiv API (export.arxiv.org/api/query), `abs:`/`ti:`/`au:` fields, filtered to `submittedDate:[202501010000 TO 202612312359]`, 40 results per query, relevance-sorted unless marked "newest". There was a 3.5 s pause between requests. 53 queries returned 379 unique records. All titles were screened, about 110 abstracts were read, and 14 papers were read in their methods sections, each with a note.
- Several targeted queries returned 0 hits because the API does not stem quoted words (e.g. "neuromodulat", "differentiable plasticity", "self-referential weight matrix"). They were re-run with plainer terms.
- Repo check: each candidate id was grepped in research/ before writing. Text-to-LoRA, LaCT, Titans/ATLAS/MIRAS/HOPE, TTT layers (Sun 2024), test-time regression, Irie–Kirsch self-referential weight matrix, differentiable plasticity/backpropamine and EvolvingAvatar were already in the repo.

## Queries run
- `abs:"test-time training" AND abs:video`
- `abs:"test-time training" AND abs:"world model"`
- `abs:"self-adapting" AND abs:"language model"`
- `abs:"test-time training" AND abs:ARC`
- `abs:"test-time training" AND abs:"in-context learning"`
- `abs:"fast weight" AND abs:programmer`
- `abs:"fast weights" AND abs:"continual learning"`
- `abs:"test-time training" AND abs:agent`
- `abs:"sleep-time compute"`
- `abs:"test-time training" AND abs:robot`
- `abs:"Doc-to-LoRA" OR abs:"document to LoRA" OR ti:"Doc-to-LoRA"`
- `abs:hypernetwork AND abs:LoRA AND abs:"context"`
- `abs:"Hebbian" AND abs:"neuromodulat" AND abs:recurrent` (0)
- `abs:"differentiable plasticity"` (0)
- `abs:"self-referential" AND abs:"weight matrix"` (0)
- `abs:"metalearning" AND abs:"continual learning" AND abs:"in-context"` (0)
- `abs:"in-context reinforcement learning" AND abs:"fast weights"` (0)
- `abs:"test-time training" AND abs:"vision transformer"`
- `abs:"test-time training" AND abs:personalization`
- `abs:"learning to learn at test time"` (0)
- `abs:"test-time training" AND abs:"long context" AND abs:"language model"`
- `abs:"test-time memorization"`
- `abs:"continual learning" AND abs:"test-time training" AND abs:stream`
- `au:Irie_K` (0), then `au:Irie`
- `abs:Hebbian AND abs:neuromodulation AND abs:plasticity`
- `abs:"synaptic plasticity" AND abs:"meta-learning" AND abs:"recurrent"`
- `abs:"plastic" AND abs:"in-context reinforcement learning"` (0)
- `abs:"in-context learning" AND abs:"continual learning" AND abs:"meta-learn"` (0)
- `abs:"test-time training" AND abs:"next-token prediction"`
- `abs:"self-edit" AND abs:"weight update"`
- `abs:"continual learning" AND abs:"language model" AND abs:"self-distillation" AND abs:"context"`
- `abs:"test-time" AND abs:"weight update" AND abs:"reasoning" AND abs:"reinforcement learning"`
- `abs:"test-time reinforcement learning"`
- `abs:"Titans" AND abs:agent AND abs:memory`
- `abs:"fast weights" AND abs:"reinforcement learning"`
- `abs:"test-time training"` (newest first)
- `abs:"neuromodulated" AND abs:plasticity AND abs:"meta-learn"`
- `abs:"Hebbian" AND abs:"in-context"`
- `abs:"continual pretraining" AND abs:"personal"`
- `abs:"test-time training" AND abs:audio`; `... AND abs:speech`; `... AND abs:"catastrophic forgetting"`; `... AND abs:stability AND abs:"long" AND abs:stream` (0); `abs:"lifelong" AND abs:"test-time training"`; `abs:"surprising effectiveness of test-time training"` (0)
- `abs:"in-context reinforcement learning" AND abs:memory`
- `abs:"self-referential" AND abs:"meta-learning"`
- `abs:"fast weights" AND abs:"Hebbian"`
- `abs:"test-time training" AND abs:"emotion"`; `... AND abs:dialogue`
- `abs:"parametric memory" AND abs:"continual" AND abs:"conversation"`
- `abs:"fast weights"` (newest first)

## Read in full (notes in this folder)
- Tandon, Dalal et al. 2025, *End-to-End Test-Time Training for Long Context* (2512.23675) **[read]** → tandon-2025-ttt-e2e-long-context.md. Whole-network next-token TTT on the last 1/4 of MLPs with a meta-learned initialisation; long-context scaling like full attention at constant latency.
- Zweiger, Pari et al. 2025, *Self-Adapting Language Models (SEAL)* (2506.10943) **[read]** → zweiger-2025-seal-self-adapting-llms.md. The model writes its own fine-tuning data; RL on post-update accuracy; forgetting under sequential edits.
- Dalal, Koceja et al. 2025, *One-Minute Video Generation with TTT* (2504.05298) **[read]** → dalal-2025-one-minute-video-ttt.md. MLP-valued fast-weight layers grafted onto a frozen video DiT with a tanh gate.
- Charakorn et al. 2026, *Doc-to-LoRA* (2602.15902) **[read]** → charakorn-2026-doc-to-lora.md. Hypernetwork amortises context distillation; <1 s document→LoRA; rank-concatenation for long inputs.
- Feng, Luo et al. 2026, *In-Place Test-Time Training* (2604.06169) **[read]** → feng-2026-in-place-ttt.md. Down-projection of MLPs as fast weights; Hebbian outer product with a next-token target; drop-in for pre-trained LLMs.
- Liu, Elflein et al. 2026, *TTT with KV Binding Is Secretly Linear Attention* (2602.21204) **[read]** → liu-2026-ttt-kv-binding-is-linear-attention.md. Inner-loop "memorisation" in TTT layers is not what they do; they unroll to learned linear attention.
- Han, Li et al. 2025, *ViT³* (2512.01643) **[read]** → han-2025-vit3-test-time-training-vision.md. Six design rules for vision TTT layers; wide-shallow inner models, depthwise-conv inner model.
- Lin, Snell et al. 2025, *Sleep-time Compute* (2504.13171) **[read]** → lin-2025-sleep-time-compute.md. Idle-time re-representation of context; 5× less test-time compute; benefit scales with query predictability.
- Ma, Yu et al. 2026, *Fast Spatial Memory with Elastic TTT* (2604.07350) **[read]** → ma-2026-elastic-ttt-fast-spatial-memory.md. EWC-style consolidation of fast weights toward an EMA anchor with update-magnitude importance; makes multi-chunk TTT stable.
- Niu, Chen et al. 2026, *What TTT Corrects in Latent World Models? A Slow-Fast Approach* (2611.29453) **[read]** → niu-2026-slow-fast-ttt-latent-world-models.md. Offset vs action-dependent error; fast learner reset per episode, slow LoRA with replay kept.
- Wu, Li et al. 2026, *World-T3* (2610.17434) **[read]** → wu-2026-world-t3-rls-ttt-memory.md. Pose-keyed fast-weight memory written by recursive least squares (whitened, order-invariant).
- Chaudhary 2025, *Hebbian and Gradient-Based Plasticity in Transformers* (2510.21908) **[read]** → chaudhary-2025-hebbian-gradient-plastic-transformers.md. Neuromodulated Hebbian vs self-generated-gradient plasticity; sparse learned gating; small-scale.
- Park et al. 2026, *ProTTT* (2609.32564) **[read]** → park-2026-prottt-semantic-user-memory.md. Per-user low-rank memory built by chunked next-token TTT, with an initialisation meta-learned through profile generation. (Listed as [abs] in arxiv-sweep-2025-2026.md; now read.)
- Jiang, Chebotar et al. 2026, *RoboTTT* (2607.15275) **[read]** → jiang-2026-robottt-context-scaling-robot-policies.md. 8K-step fast-weight history in a VLA at 30 Hz; DAgger Distillation of failure→correction into fast weights.

## Already in the repo (not redone)
- Charakorn et al. 2025, *Text-to-LoRA* (2506.06105) [repo: lora-and-hyperlora.md].
- Zhang et al. 2025, *LaCT / Test-Time Training Done Right* (2505.23884) [repo: zhang-2025-lact-large-chunk-ttt.md].
- Wang, Shi & Fox 2025, *Test-time regression* (2501.12352) [repo: wang-shi-fox-2025-test-time-regression.md].
- Behrouz et al., Titans / ATLAS / MIRAS / Nested Learning [repo: behrouz-2025-*.md]; Sun et al. 2024 TTT layers [repo: sun-2024-ttt-layers.md].
- Irie & Kirsch 2022 self-referential weight matrix [repo: research/irie-kirsch-2022-self-referential-weight-matrix.md]; Schlag–Irie–Schmidhuber 2021 [repo]; Miconi 2018/2019 [repo]; Najarro & Risi 2020 [repo]; Kirsch VSML / GPICL [repo].
- Chen et al. 2026, *EvolvingAvatar* (2609.35616) [repo: chen-2026-evolvingavatar-ttt-dyadic-head.md].
- Zhang et al. 2026, *JEPA-TTT: persistent TTT of latent world models* (2610.00722) [repo: sweep-2026-12/zhang-2026-jepa-ttt-persistent-test-time-training.md, written by the topic-4 agent]. Also the persistent baseline in the sft-JEPA note.
- von Oswald et al. 2025, *MesaNet* (2506.05233) [repo: sweep-2026-12/von-oswald-2025-mesanet.md, topic 1].
- Behrouz et al. 2026, *Language Models Need Sleep* (2606.03979) [repo: sweep-2026-12/behrouz-2026-language-models-need-sleep.md, topic 1]. Directly complementary to sleep-time compute and SEAL.
- Shenfeld et al. 2026, *Self-Distillation Enables Continual Learning* (2601.19897) and Lin et al. 2025, *Sparse Memory Finetuning* (2510.15103) [repo: sweep-2026-12, topic 3].

## Screened, abstract only (most relevant first)

### Whole-model / LLM test-time training and self-modification
- *Test-Time Meta-Adaptation with Self-Synthesis (MASS)* (2603.03524) [abs]. SEAL-like self-generated data with meta-gradients through the inner update (bilevel) instead of RL; math reasoning.
- *Self-Consolidating Language Models (SCoL)* (2605.07076) [abs]. The LLM writes instructions saying *which of its own layers* to update; meta-RL over an evolving model state; improves acquisition and retention. Strong candidate for a later read.
- *Learning, Fast and Slow: Towards LLMs That Adapt Continually (FST)* (2605.12484) [abs]. Optimised context as fast weights, parameters as slow weights; up to 3× sample efficiency over RL alone, less forgetting.
- *Learning What to Remember: TTT via Context Distillation (TTCD)* (2608.01672) [abs]. A long-window teacher supervises in-place fast weights of a short-window student; the target is future utility.
- *Select-TTT: query-conditioned selective fast-weight updates* (2610.36794) [abs]. Follow-up to In-Place TTT.
- *Test-Time Training with Next-Token Prediction* (2606.21803) [abs]. Next-token inner loss on pretrained long-context LLMs without TTT-aware pretraining.
- *Reinforced Fast Weights via Next-Sequence Prediction (ReFINE)* (2602.16704) [abs]. GRPO on multi-token rollouts from the fast-weight state; trains memory for sequence-level futures.
- *Delayed Supervision for Test-Time Language Models* (2609.32312) [abs]. Asks questions after long unrelated intervals during post-training so fast memories must persist. Relevant to stability.
- *Beyond Perplexity: Behavioural Evaluation for Deployment-Memory Claims in LLM TTT* (2607.00368) [abs]. An evidence ladder: perplexity gains ≠ later recall, retention, locality. Use when evaluating any "learning by living" claim.
- *Error Correction in Trained TTT Layers* (2610.16268) [abs]. In released TTT-Linear/MLP the prediction-error term nearly cancels at initialisation; dot-product objectives have no error residual. Consistent with the Liu et al. note.
- *Transformer-Squared: Self-adaptive LLMs* (2501.06252) [abs]. Two-pass adaptation by mixing singular-value "expert vectors"; no gradient at test time.
- *Search over Self-Edit Strategies for LLM Adaptation* (2601.14532) [abs]. SEAL follow-up: the LLM searches over update strategies.
- *Agentic-TTT: training a test-time policy for TTT* (2610.12002) [abs]. Learns when TTT helps.
- *No Time Like the Present: Agentic TTT for LLM Agents* (2607.03441) [abs]; *ASCENT: online TTT of long-horizon agents via self-distillation of verified experience* (2610.05303) [abs]; *ReTTT: reflection-driven TTT* (2610.23942) [abs]; *TIMA: test-time internalization for agentic memory* (2611.35707) [abs]; *SIA: harness & weight updates* (2605.27276) [title]. Agent-level TTT with verifier/reflection signals; rewards are task success, not prediction.
- *Test-time reinforcement learning* family (TTRL variants, ~40 hits: e.g. ETTRL 2508.11356, SPINE 2511.17938, Hi-TTRL 2608.03545, "Majority-vote pseudo-label reliability" 2611.09872) [title/abs]. Majority-vote self-rewards on reasoning; off the project's needs (no continuous stream), though "spurious signal amplification" (2604.21327) [abs] warns about self-reinforcing updates.
- *Gozeten et al., TTT provably improves transformers as in-context learners* (2503.11842) [abs]; *TTT enhances ICL of nonlinear functions* (2509.25741) [abs]. Theory for single-step TTT on linear/nonlinear regression.
- *Lifelong ICL with Transformers Requires Parametric Forms of Attention* (2606.25342) [abs]. Position paper for parametric (fast-weight) attention as the route to lifelong ICL.
- *Context Tuning* (2507.04221) [abs]; *MiGrATe* (2508.08641) [title]; *ARC Is a Vision Problem!* (2511.14761) [title]; *Pretraining and TTT budgets matter for ARC* (2610.13660) [title]. ARC-TTT line; the root, Akyürek et al. 2024 "The Surprising Effectiveness of TTT for Few-Shot Learning" (2411.07279), is not in the repo and was not read (known here only via SEAL's use of its protocol).

### Hypernetwork-generated adapters (context → weights without backprop)
- *SHINE: scalable in-context hypernetwork, context → LoRA in one pass* (2602.06358) [abs]. Reuses the frozen LLM's own parameters as the hypernetwork.
- *Doc-to-LoRA Analysis: query conditioning, wrong facts, distractor interference* (2611.30825) [abs]. D2L loses accuracy versus ICL and suffers cross-document interference in a user-memory pipeline. Important caveat to the D2L note.
- *The Override Gap* (2604.23750) [abs]. Hypernetwork adapters fail when the document contradicts strong priors (65% → 16% accuracy from weakest to strongest prior quartile); layer boosting helps.
- *Latent Merger: composing hypernetwork-generated LoRAs* (2611.33048) [abs]; *Doc-to-Atom* (2606.12400) [abs]. Composition and merging for streams of documents.
- *LoRA-generating hypernetworks for on-device personalization* (2609.24979) [abs]. User context tokens → LoRA on phones. Close to the project's single-device constraint.
- *Memory as Weights (MaLoW): recurrent hypernetwork consolidating streaming video into fixed-size LoRA* (2610.22070) [abs]. Streaming, recurrent version of D2L for video. Candidate for a later read.
- *Frames2LoRA* (2606.04351), *Omni2LoRA* (2608.09227), *Internalizer* (2610.11715), *In-context adapter generation for audio LMs* (2610.34413), *LatentSkill* (2606.06087), *Parametric Skills* (2606.30015), *Encode Once, Answer Many* (2610.38356), *Code2LoRA* (2606.06492), *Compliance2LoRA* (2607.27594), *Zhyper* (2510.19733), *TC-LoRA* (2510.09561), *Amortized LoRA for model-based RL* (2609.12278) [abs/title]. Same operation applied to other modalities or content.
- *Using Context Is Not Enough: TTT for Personalized Reward Modeling (P-TTT)* (2609.35109) [abs]. Sequence-level update/apply of user-specific fast weights from preference pairs.

### TTT in video / world models / robots
- *JEPA-TTT* (2610.00722): see repo list above. *AdaJEPA* is known only through the sft-JEPA paper.
- *LoCo-WAM: TTT as long context for world-action models* (2611.26853) [abs]. LoRA in the video expert updated on newly observed frames, reset per episode. A 2.4 s history matches a 9.6 s-history model.
- *SReWAM: JEPA-written TTT memory for one-step WAMs* (2611.36798) [abs]; *Mem-TTT: recall-supervised plug-in memory for VLAs* (2611.35793) [abs]; *T²Mem* (2609.36720) [abs]; *TTT as Residual Memory for robot policies* (2610.04701) [abs]; *TTT in VLA models with human demonstrations* (2610.32094) [abs]; *NavTTT* (2611.27219) [abs]; *M²AdaptVLA* (2611.34560) [abs]; *VANE: reliable TTT for VLAs* (2608.09448) [abs]; *EVOLVE-VLA* (2512.14666) [abs]; *WAM-TTT: steering by watching human play* (2607.06988) [abs]; *WorldAgen* (2609.08162) [abs]; *TTT-Parkour* (2602.02331) [abs]; *METTA: memory-enhanced TTA for meta-RL* (2610.31656) [abs]. The robotics wave after RoboTTT. Mem-TTT and TTT-RM explicitly address overwriting of early cues (retention supervision; residual-only memory).
- *Spatial-TTT* (2603.12255) [abs]; *Forget, Anticipate and Adapt: TTT for long videos* (2606.26515) [abs]; *Memory internalization via TTT for long-video understanding* (2610.26910) [abs]; *LongVU-TTT* (2608.25729) [title]; *video-SALMONN S* (2510.11129) [abs]; *Remembering by Reconstructing: domain-incremental TTT on video streams* (2605.31108) [abs]; *LoGeR*, *Mem3R*, *SceneBound*, *Info3R*, *Online Neural Space-Time Memory* [title]. Streaming 3D/video memories; SceneBound (2611.00756) asks "how much should a streaming model remember?" [title].
- *How Many Exposures Does a World Model Need?* (2611.12324) [abs]. Per-mechanic learning curves at test time (ARC-AGI-3 games).
- *LeMémoire: memory-conditioned JEPA world models* (2611.38780) [title].

### Fast-weight programmers, plasticity, Hebbian rules
- Irie et al. 2025, *Fast weight programming and linear transformers: from ML to neurobiology* (2508.08435) [abs]. Review linking 2D-state RNNs to synaptic plasticity. Background, no new operation.
- Irie et al. 2025, *Blending complementary memory systems in hybrid quadratic-linear transformers* (2506.00744) [abs]. KV-memory + fast-weight memory blends; sequence-layer level (topic 1 territory).
- *AutoHebb: self-modifying networks that zero-shot infer and continually learn* (2610.40757) [abs]. Hebbian networks with an internally generated global neuromodulatory signal controlling learning. Candidate for a later read.
- *Meta-learning three-factor plasticity rules for structured credit assignment with sparse feedback* (2512.09366) [abs]. Local neo-Hebbian updates; outer loop by tangent propagation through learning; delayed rewards.
- *Where to Bind Matters: Hebbian fast weights in ViTs* (2605.02920) [abs]; *Adaptive Hebbian memory routing in ViTs* (2606.24756) [abs]; *HeLa-Mem: Hebbian associative memory for LLM agents* (2604.16839) [abs]; *Hebbian learning with global direction* (2601.21367) [abs]; *Backprop-free feedback-Hebbian network for continual learning* (2601.06758) [title].
- *Fast Weight Attention for Continual Learning* (2608.27763) [abs]. Prefix-aligned (read-after-write) fast-memory examples and normalised first-order updates. Sequence-layer theory.
- *Fast Weights Recurrent Transformer* (2611.36210) [abs]; *Universal TTT: one memory shared across depth* (2610.05484) [abs]; *ParaTTT* (2610.38255) [abs]; *TNT* (2511.07343) [abs]; *DeltaNet-PC: test-time memory without BPTT* (2610.15185) [abs]; *Fast-weight Product Key Memory* (2601.00671) [abs]; *MoNe: modular neural memory for frozen transformers* (2608.17616) [abs]; *Titan-Llama* (2610.19210) [abs]; *AllMem* (2602.13680) [abs]; *Anchor* (2611.04327) [abs]; *Second erase direction for linear attention* (2608.13668) [abs]. Sequence-layer primitives, left to topic 1.
- Quantum fast-weight programmer papers (2606.24933, 2606.27821, 2605.06734, 2607.02363, 2608.29093, 2607.27945) [title]. Off-scope.

### In-context RL / memory for RL
- *From Memories to Maps: mechanisms of in-context RL in transformers* (2506.19686) [abs]; *Remember Less, Adapt Longer: bounded-state ICRL with recurrent summary memory* (2610.25758) [abs]; *Scalable ICRL with recurrent algorithm distillation* (2609.35333) [title]; *Imitation dominates reinforcement in direct ICRL* (2610.11152) [title]; *ICRL under non-stationarity: survey* (2607.11906) [title]. No 2025–26 paper found that combines in-context RL with explicit fast weights beyond RoboTTT's DAgger Distillation (read).

### Vision TTT
- *Vision-TTT* (2603.00518) [abs]; *VisionHOPE: visual backbones as self-modifying learning systems* (2609.33325) [abs]; *Recurrent Point Transformer via TTT* (2611.29059) [title]; *ViT3Flow* (2609.05579) [title].

### Off-topic hits (examples, not exhaustive)
Fake-news TTT (2507.20286), medical image TTT (2502.02341, 2504.20362), EEG TTT (2509.26301, 2606.28202), speech enhancement/editing TTT (2508.01847, 2506.13295), anomaly detection, hyperspectral, remote sensing, GUI grounding, self-adaptive software/robotics uncertainty papers matched on "self-adaptive", and all `au:Irie` hits other than Kazuki Irie's two papers.
