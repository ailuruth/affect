# GPU rental costs and Apple-silicon inference, as of 2026-12-01 (fact sheet)

Collected 2026-12-01. Every figure gives its source and the date it was read. Tags:

- **[read]**: I opened the source and read the figure myself.
- **[catalog]**: a machine-readable price file that a third party (SkyPilot's bot) refreshes from the provider's API. It is not the provider's own page.
- **[search-only]**: the figure came from a web-search summary of third-party pages that I could not open. Treat it as **unverified**.
- **[derived]**: my own arithmetic from sourced numbers.

The session's network blocked runpod.io, lambda.ai, vast.ai, coreweave.com, paperspace.com, ai.meta.com, ml-explore.github.io and pytorch.org, so no provider's own pricing page was read.

## 1. On-demand GPU rental prices (USD per GPU-hour)

### RunPod (Secure Cloud, on-demand, 1 GPU) [catalog]

Source: SkyPilot catalog, `catalogs/v8/runpod/vms.csv`, https://raw.githubusercontent.com/skypilot-org/skypilot-catalog/master/catalogs/v8/runpod/vms.csv. The file was last refreshed by the bot on 2026-11-10, according to the commit list at https://github.com/skypilot-org/skypilot-catalog/commits/master/catalogs/v8/runpod. Read 2026-12-01.

| GPU | $/GPU-h |
|---|---|
| A100 80GB (PCIe and SXM both listed) | 1.79 |
| H100 80GB PCIe | 2.89 |
| H100 NVL | 3.19 |
| H100 SXM | 3.99 |
| L40S | 1.09 |
| RTX 4090 | 0.89 |
| A40 | 0.59 |
| RTX A6000 | 0.59 |
| (H200 SXM) | 5.29 |
| (B200) | 7.99 |
| (RTX 5090) | 1.19 |

Multi-GPU pods cost exactly n times these rates. The catalog lists Secure Cloud only.

RunPod Community Cloud [search-only, unverified]: search summaries read 2026-12-01 give RTX 4090 $0.34, L40S $0.79, A100 SXM 80GB $1.39, H100 SXM $2.69 and A40 $0.35. Their sources were https://www.thundercompute.com/blog/runpod-pricing-vs-thunder-compute, https://neroengine.com/runpod-pricing and https://gpuhosted.com/en/runpod-pricing-guide/. The aggregators disagree with each other: A100 Secure is quoted anywhere from $1.59 to $2.19, and H100 SXM Secure from $3.99 to $4.39.

### Lambda (on-demand)

**Current catalog [catalog]:** `catalogs/v8/lambda/vms.csv`, https://raw.githubusercontent.com/skypilot-org/skypilot-catalog/master/catalogs/v8/lambda/vms.csv. The bot refreshed it on 2026-11-30 (https://github.com/skypilot-org/skypilot-catalog/commits/master/catalogs/v8/lambda). Read 2026-12-01. It lists only two GPU types:

- 1× H100 PCIe at **$3.79**;
- 8× H100 SXM at $36.72 per node, which is **$4.59/GPU-h** [derived].

**Older list [catalog, probably superseded]:** the v7 file in the same repository, `catalogs/v7/lambda/vms.csv`, still lists:

| Instance | $/GPU-h |
|---|---|
| 1× A100 (40GB) and 1× A100 SXM4 | 1.99 |
| 8× A100 80GB SXM4 | 22.32 per node = 2.79 [derived] |
| 1× H100 PCIe | 3.29 |
| 1× H100 SXM | 4.29 |
| 8× H100 SXM | 31.92 per node = 3.99 [derived] |
| 1× A6000 | 1.09 |
| 1× A10 | 1.29 |
| 1× GH200 | 2.29 |
| 1× B200 | 6.99 |

**Evidence of a November 2026 price rise [search-only]:** a change-tracker, https://pricingsaas.com/companies/lambdalabs/diffs/2026W46 (search summary, read 2026-12-01), reports "Lambda Labs raises on-demand GPU prices, with H100 up to $4.59/hr" for 2–9 Nov 2026. That matches the v8 per-GPU price. The tracker page also has internal inconsistencies, and I did not open it.

Lambda does not list L40S, RTX 4090 or A40 in either catalog.

### Vast.ai (marketplace; prices set per host)

**November 2026 [search-only, unverified]:** search summaries read 2026-12-01 cite https://markaicode.com/pricing/vast-ai-pricing/ ("November 2026") and https://gpueconomy.com/providers/vast-ai. Both domains were blocked, so I could not open either.

| GPU | Floor $/GPU-h | Median $/GPU-h |
|---|---|---|
| RTX 4090 | ≈ 0.27–0.39 | ≈ 0.50 |
| A100 SXM4 | ≈ 0.35 | ≈ 0.84 |
| H100 SXM | ≈ 1.73 | ≈ 1.93 |
| L40S | ≈ 0.47 | ≈ 0.80 |
| RTX A6000 | from ≈ 0.49 | — |

**October 2025 [catalog, stale]:** `catalogs/v8/vast/vms.csv`, https://raw.githubusercontent.com/skypilot-org/skypilot-catalog/master/catalogs/v8/vast/vms.csv. The last bot refresh was **2025-10-27**. Read 2026-12-01. Listed prices:

| GPU | $/GPU-h |
|---|---|
| 1× H100 SXM | 1.80 |
| 1× H100 NVL | 1.98 |
| 1× A100 SXM4 | 0.93 |
| 2× A100 PCIe | 0.67 |
| 1× L40S | 0.60 |
| 1× RTX 4090 | 0.40 |
| 2× RTX A6000 | 0.40 |

### Paperspace [catalog, stale]

Source: `catalogs/v8/paperspace/vms.csv`, https://raw.githubusercontent.com/skypilot-org/skypilot-catalog/master/catalogs/v8/paperspace/vms.csv. It was added on 2025-09-11 and has had no later commits. Read 2026-12-01.

- A100 80GB: **$3.18**;
- H100: **$5.95**.

### CoreWeave

Not verified, because coreweave.com was blocked.

### Range summary, on-demand, per GPU-hour

| GPU | Range | Low end | High end |
|---|---|---|---|
| **A100 80GB** | ≈ **$0.84–3.18** | Vast median, Nov 2026 [search-only] | Paperspace, 2025 |
| **H100 80GB** | ≈ **$1.93–5.95** | Vast median | Paperspace |
| **L40S** | ≈ **$0.80–1.09** | Vast median | RunPod |
| **RTX 4090** | ≈ **$0.34–0.89** | RunPod Community / Vast median ≈ $0.50 | RunPod Secure |
| **A40 / RTX A6000** | ≈ **$0.35–1.09** | RunPod Community A40 [search-only] / Vast | Lambda A6000 (v7) |

Prices from mainstream providers checked within the last month:

- RunPod Secure: A100 $1.79, H100 SXM $3.99, L40S $1.09, 4090 $0.89, A40/A6000 $0.59;
- Lambda: H100 $3.79–4.59.

## 2. Training throughput reference points

| Source | Hardware | Model | Reported figure | Per-GPU throughput |
|---|---|---|---|---|
| nanoGPT README and `config/train_gpt2.py`, https://raw.githubusercontent.com/karpathy/nanoGPT/master/README.md, read 2026-12-01 [read] | 8× A100 40GB | GPT-2 124M | "about 4 days" for 300B tokens (0.49M-token batch × 600k iters) | ≈ **108k tokens/s** [derived] |
| llm.c discussion #481, https://github.com/karpathy/llm.c/discussions/481, read 2026-12-01 [read via page summary] | 8× A100 80GB SXM | GPT-2 124M on 10B tokens | "~90 minutes", "~60%" MFU, about $20 at "~$14/hr" | ≈ **231k tokens/s** [derived] |
| Same post, single-GPU example | 1× A100 40GB PCIe | GPT-2 124M | "177968 tok/s", 49% MFU, 2.95 s per step | 178k tokens/s |
| Same thread, a commenter | 8× H100 | GPT-2 124M | "~4M tokens/s", about 40 min | ≈ **490k tokens/s** [derived] |
| Same thread, a commenter | RTX 4080 Super | GPT-2 124M | "73666 tok/s" | 74k tokens/s |
| Same thread, the author | 8× A100 80GB | 350M | 820 ms per iteration, about 14 h, about $200 | — |
| LRU paper (Orvieto et al. 2023), Table 4, https://arxiv.org/html/2303.06349, read 2026-12-01 [read] | 1× A100 | Deep linear-recurrent model: 6 layers, H 512, N 384 (a few M params; count not stated) | 15.9 training steps/s on sCIFAR at batch 50, sequence 1024 | ≈ **814k timesteps/s** [derived] |
| Mamba paper, §4.5 and E.5, https://arxiv.org/html/2312.00752, read 2026-12-01 [read] | A100 80GB PCIe | Mamba (fused scan) | No tokens/s for training. The fused scan is "up to 20-40× faster than a standard scan implementation in PyTorch", and the 125M model's training memory is measured on 1× A100 80GB | — |

Further notes on the rows above:

- **LRU paper:** the same table gives 2.0 steps/s for a tanh RNN, so the parallel scan is 8× faster than a nonlinear RNN.
- **Mamba paper:** a recurrent or SSM model written as a plain PyTorch loop or scan can be one to two orders of magnitude slower than one with a fused kernel.

**Planning rule [derived]:** take **≈ 100k–300k frames/s on one A100** and **≈ 2× that on one H100** for a 20–200M-parameter transformer or SSM with a fused or parallel scan. Frames play the role of tokens here. Lower it by 10× or more for an unfused, sequential RNN loop. Throughput per token for a 50M model should be at least that of the 124M runs. Small models reach lower MFU, so I did not scale the figure up.

## 3. Seamless Interaction: size

### Paper

Agrawal et al. 2025, arXiv:2506.22554v2, Table 3, https://arxiv.org/html/2506.22554v2. Read 2026-12-01 [read, from the HTML text].

| Part | Hours | Interactions | Sessions | Participants | Prompts |
|---|---|---|---|---|---|
| Overall | **4,065.04** | **64,739** | **5,098** | **4,284** | 1,283 |
| Naturalistic | 2,745.43 | 47,333 | 3,363 | 3,525 | 675 |
| Improvised | 1,319.61 | 17,406 | 1,735 | 1,011 | 845 |

- **Table 6, by interaction type:** IPC conversation 3,464.16 h and 53,938 interactions; Language & Gesture 379.12 h; collaborative story-telling 146.89 h; Silent Charades 74.87 h.
- **Text §2.1:** "nearly 70,000 short, 2-10 min long interactions", cut from "1-hr long" sessions. The mean interaction is ≈ 3.8 min [derived: 4,065 h ÷ 64,739].

### Other official pages

- **GitHub README** (https://github.com/facebookresearch/seamless_interaction, read 2026-12-01) [read]:
  - "over 4,000 hours … from more than 4,000 participants";
  - the full download is "~27TB";
  - movement features ("Imitator") are at 30 Hz, VAD at 100 Hz, audio at 48 kHz.
- **Hugging Face card** (https://huggingface.co/datasets/facebook/seamless-interaction, read 2026-12-01) [read]: total "25.6 TB".
- **Meta project page:** a search summary says it gives "65,000" interactions and "5,000+" annotated samples [search-only]. ai.meta.com was blocked.

### What the local notes say

**Neither local source states the dataset's total hours, interaction count or participant count.**

- `research/build/` mentions Seamless often but gives only the project's own subset:
  - "22,624 planned files", "≈ 16.6 GB transferred, ≈ 1.5 GB kept" (spec.md §6);
  - test-side valid hours of 51.1 on splits_v3 (m3-data-check.md).
- `research/mechanism/notes/mac-m3-measured-dyad-facts.md` gives:
  - 22,624 planned files;
  - 4,462 complete conversations from 9,233 reduced files;
  - sessions with a median of 9 interactions over about 30 min;
  - naturalistic interactions of about 208 s on average.

**The project's subset is much smaller than the corpus [derived, unverified].** m3-events.md gives 9,233 files for 4,462 conversations, which is about 2 files per conversation. On that basis, 22,624 files ≈ 11,300 interactions, or **≈ 17 % of the 64,739**. At ≈ 3.8 min each, that is about **700 dyad-hours**, not 4,000.

## 4. Inference on Apple M1 Pro (16 GB)

The operator's Mac is an M1 Pro: research/build/week0.md, env_check row, "macOS 27.2.1; Apple M1 Pro; arm64".

### Measured on this Mac [read, local]

Source: research/build/timing-model.md, 2026-11-30.

- **MaAI's incremental VAP** (a CPC encoder plus a transformer with cached state; parameter count not stated) takes **9.1–9.3 ms median compute per 100-ms frame on CPU**, p95 11.7–12.6 ms. That is a real-time factor of about 0.09 at 10 Hz. Peak memory was 0.37–0.41 GB.
- **VAP as released, which recomputes its whole 20-s context at every step:**
  - 180 ms per step on MPS (real-time factor 1.8);
  - 296 ms per step on CPU (real-time factor 3.0).
- **The lesson:** run the model in step mode with a carried state, not by re-running the context window.

### Memory-bandwidth reference

Source: llama.cpp Apple-silicon benchmark, https://github.com/ggml-org/llama.cpp/discussions/4167, read 2026-12-01 [read via page summary].

- The M1 Pro has a **200 GB/s** memory bandwidth, with 14 or 16 GPU cores.
- LLaMA-7B at batch 1 (tg128) generates:

| Weights | Size | 14-core GPU | 16-core GPU |
|---|---|---|---|
| F16 | 12.55 GiB | 12.75 tok/s | 12.75 tok/s |
| Q8_0 | 6.67 GiB | 21.95 tok/s | 22.34 tok/s |
| Q4_0 | 3.56 GiB | 35.52 tok/s | 36.41 tok/s |

- The effective weight-read rate is ≈ 160 GiB/s [derived: 12.55 GiB × 12.75 per s].

### Small SSM under MLX

Source: mamba.py's MLX README, https://raw.githubusercontent.com/alxndrTL/mamba.py/main/mlx/README.md, read 2026-12-01 [read].

- "On an M2 Pro (16GB), the 790M model runs at ~30tok/s", in fp32 at batch 1 with a recurrent step. That is ≈ 33 ms per step.
- The M2 Pro also has 200 GB/s of memory bandwidth, but that figure is not verified here.

### MLX against PyTorch MPS on M1 Pro (16 GB, MLX 0.5.0)

Source: mlx-benchmark, https://raw.githubusercontent.com/TristanBilot/mlx-benchmark/main/benchmarks/average_benchmark.md, read 2026-12-01 [read].

Average time per op on large test tensors (not batch-1 model steps):

| Op | MLX GPU | MPS |
|---|---|---|
| Linear | 9.57 ms | 33.21 ms |
| MatMul | 10.52 ms | 22.76 ms |

So MLX is 2–3.5× faster than MPS on dense ops on this chip.

### Not found

I found no published batch-1 tokens/s or ms/step for a 10–100M-parameter transformer or SSM on an M1 Pro, nor any per-kernel MPS dispatch overhead figure.

### Is a 50M-parameter recurrent or SSM model at 10 Hz, batch 1, comfortably real-time? Yes, on the evidence [derived]

1. **Weight reads.** The weights are 200 MB in fp32 (100 MB in fp16). At ≈ 160 GiB/s that is about **1.2 ms per step** (0.6 ms in fp16).
2. **Scaling from Mamba-790M.** Scaled linearly, its 33 ms per step gives ≈ **2 ms per step** for 50M.
3. **The local measurement.** A comparable incremental model already runs at 9 ms per frame on this Mac's CPU.
4. **Budget.** Even at 5–10× those estimates for dispatch overhead, a step takes ≈ 2–20 ms against a 100-ms budget. That is a real-time factor of about 0.02–0.2. At 30 Hz the budget is 33 ms, which still fits.
5. **Conditions:**
   - the model runs one step per frame with carried state;
   - it shares the GPU and memory with the engine's other loads (about 8.2–8.7 GB in all, timing-model.md);
   - this should be measured on the Mac before relying on it.

## Use in the internal-state design

### Data volume

These figures are [derived] from the Seamless figures in §3.

**Whole Seamless corpus (4,065 h):**

| Rate | Frames per epoch |
|---|---|
| 10 Hz | 4,065 × 3,600 × 10 = **146 M dyad-frames** |
| 30 Hz | **439 M** |

If each interaction is trained from both people's sides, the counts double, to 293 M at 10 Hz and 878 M at 30 Hz.

**The Mac's subset (≈ 700 h, §3):** about 25 M frames per epoch at 10 Hz.

### Compute for a ~50M-parameter sequence model, 5 epochs, whole corpus, both sides

**At 30 Hz:** 4.4 B frames.

| GPU | Assumed throughput | GPU-hours |
|---|---|---|
| A100 80GB | 300k frames/s (≈ llm.c 124M rate, scaled conservatively) | ≈ **4** |
| A100 80GB | 100k frames/s (nanoGPT-era rate, or a less efficient scan) | ≈ **12** |
| H100 | ≈ 2× A100 | ≈ 2–6 |
| RTX 4090 | ≈ 74k–100k frames/s (by analogy with the 4080 Super's 74k tok/s) | ≈ 12–17 |

**At 10 Hz:** a third of the 30-Hz figures, about 1.5–4 GPU-h on an A100.

**An unfused sequential RNN** (10× slower) would need ≈ 40–120 GPU-h on an A100.

### Cost per full training run, at RunPod Secure prices from §1

| GPU and setting | Cost |
|---|---|
| A100 80GB at $1.79 | ≈ **$7–22** at 30 Hz; ≈ $3–7 at 10 Hz |
| H100 SXM at $3.99 | ≈ $8–24, about the same as the A100 |
| RTX 4090 at $0.89 | ≈ **$11–15**; the model and batch fit easily in 24 GB |
| Unfused RNN on an A100 | ≈ $70–215 |

### Budget

The training compute is trivial. A sweep of ≈ 20 configurations costs ≈ **$150–450** on A100s. The real costs lie elsewhere:

- **Feature extraction and transfer.** The full corpus is ~27 TB raw, and the features alone are a small fraction of that. A cloud machine near the Hugging Face host avoids moving raw video.
- **Data loading.**
- **Experimenter time.**

Leave ≈ 2× headroom for evaluation and restarts. Using the project's ≈ 700-h subset instead cuts every figure above by ≈ 6×.

**Recommended default:** one A100 80GB or one RTX 4090 on RunPod. Expect under 1 day of wall-clock and under $50 for the first full run. Write the model with a parallel or fused scan for training and a recurrent step for inference on the M1 Pro (§4).

### Open items

These figures are not verified:

- all Vast.ai November 2026 prices and RunPod Community prices;
- the Lambda price rise (corroborated only by the catalog);
- CoreWeave (no data);
- any batch-1 MPS or MLX figure for a 10–100M model on an M1 Pro;
- the parameter count of the MaAI and VAP model measured locally;
- the project's own subset hours (≈ 700 h is derived, not counted).
