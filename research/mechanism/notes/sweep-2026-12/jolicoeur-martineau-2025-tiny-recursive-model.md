# Jolicoeur-Martineau 2025: "Less is More: Recursive Reasoning with Tiny Networks" (Tiny Recursive Model, TRM; with HRM as its root)
Citation: Alexia Jolicoeur-Martineau. "Less is More: Recursive Reasoning with Tiny Networks." arXiv:2510.04871v1 (6 Oct 2025). Link: https://arxiv.org/abs/2510.04871. Root: Guan Wang, Jin Li, Yuhao Sun, Xing Chen, Changling Liu, Yue Wu, Meng Lu, Sen Song, Yasin Abbasi Yadkori. "Hierarchical Reasoning Model." arXiv:2506.21734 (26 Jun 2025; v4 30 Sep 2026) — read here only through TRM's §2 summary.
Read: TRM arXiv v1 HTML: abstract, §2 (HRM recap: two-frequency recursion, 1-step gradient, deep supervision, ACT), §3, §4.1–4.8 (Tables 1–3), §5 (Tables 4–5). HRM original not read directly.
Topic: 1 — new sequence and memory primitives beyond softmax attention (recurrent depth)

## Idea in plain words
HRM solved hard puzzles (Sudoku, mazes, ARC) with a 27M-parameter model by running two small networks in a loop at two speeds — a fast "low-level" latent updated several times per slow "high-level" update — and by "deep supervision": the latents from one attempt are carried into the next attempt and each attempt is trained to improve the answer. TRM shows the hierarchy and the biological story are unnecessary. It keeps just two carried variables: the current answer y and a latent "scratchpad" z. One tiny 2-layer network repeatedly refines z from (question, answer, z) and then rewrites the answer from (answer, z). Several refinement cycles run without gradients, one with full backprop, and the (y, z) pair is carried across up to 16 supervised improvement steps. Smaller networks with more recursion generalised better from ~1000 examples.

## Core equations
HRM forward pass (as summarised in TRM §2.2), $n=2$ low-level steps per high-level step:
$$z_L\leftarrow f_L(z_L+z_H+x)\ \ (\times n),\qquad z_H\leftarrow f_H(z_L+z_H),\qquad \hat y=\arg\max f_O(z_H)$$
repeated $T$ times; only the last $f_L,f_H$ call gets gradients (1-step implicit-function-theorem approximation).

TRM full recursion process (§4.1–4.3), one shared network $f$:
$$z\leftarrow f(x+y+z)\ \ (\times n),\qquad y\leftarrow f(y+z)$$
$x$ embedded question; $y$ embedded current answer (formerly $z_H$); $z$ latent reasoning state (formerly $z_L$). The presence or absence of $x$ in the input tells the shared network which of the two jobs it is doing. Run $T-1$ processes without gradients, then one with backprop through all $n+1$ calls. Deep supervision: carry detached $(y,z)$ to the next supervision step, up to $N_{sup}=16$; a halting head trained with binary cross-entropy (has the answer become correct?) stops early.

Effective depth per supervision step = $T(n+1)\,n_{layers}$ (TRM default $T=3,n=6$, 2 layers → 42).

## What it can do that earlier methods could not
- Large effective depth from a tiny network without backprop through all of it: 7M parameters, ~1K training examples (with heavy augmentation).
- Results (test accuracy): Sudoku-Extreme 87.4% (TRM-MLP, 5M) vs HRM 55.0% (27M) vs 0% for direct prediction and for large LLMs listed; Maze-Hard 85.3% (TRM-Att) vs HRM 74.5%; ARC-AGI-1 44.6% and ARC-AGI-2 7.8% (TRM-Att, 7M) vs HRM 40.3% / 5.0%.
- Ablations (Sudoku, Table 1): 1-step gradient instead of full-process backprop 56.5% (vs 87.4%); separate $f_H,f_L$ 82.4%; 4 layers 79.5%; no EMA of weights 79.9%. Keeping exactly two carried features (y,z) beats one (71.9%) or many (77.6%).
- Follow-ups exist in 2026 (probabilistic TRM 2605.19943, Mamba-2 hybrid TRM 2602.12078, test-time adaptation of TRM 2511.02886, HRM mechanistic critiques 2510.00355 / 2601.10679; titles/abstracts only).

## Compute at inference
Per supervision step: $T(n+1)$ calls of a 2-layer network (≈21 calls for T=3, n=6); up to 16 steps (fewer with halting). Memory = the two carried tensors $(y,z)$, constant. No backprop at test time. Cost per call ≈ 2 × (parameters) FLOPs per position (standard dense-network estimate, not a number from the paper); for a small internal-state vector rather than a 30×30 grid, many refinement calls fit inside one 100 ms tick.

## Relevance here
- Rich internal state: the (answer y, scratchpad z) split is a minimal template for an internal state that is both a current "reading" (e.g. what the partner feels; what I feel) and a hidden working variable that keeps how I got there, iteratively refined while new input arrives. Carrying (y, z) across ticks makes the refinement anytime: each 10 Hz tick can do a few refinement calls starting from last tick's (y, z).
- Learning by living: deep supervision = training each refinement step to improve on the last, which matches online self-correction; halting = learned "settled / not settled" signal.
- Caveats: demonstrated on static puzzles with fixed inputs, not on streams; training needs backprop through a full recursion (memory-heavy); 1K examples + 1000× augmentation is a very different regime from one-person online data.
