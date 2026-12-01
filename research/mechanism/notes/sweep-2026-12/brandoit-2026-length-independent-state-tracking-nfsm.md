# Brandoit et al. 2026: "Length-Independent State Tracking Under a Parallel Scan" (Neural Finite-State Machine)
Citation: Julien Brandoit, Arthur Fyon, Thomas Braipson, Tom Clara, Florent De Geeter, Pierre Sacré, Damien Ernst, Guillaume Drion. "Length-Independent State Tracking Under a Parallel Scan." arXiv:2609.32447v1 (26 Sep 2026). Link: https://arxiv.org/abs/2609.32447
Read: arXiv v1 HTML: abstract, §1, §3 (Theorem 3.3), §4 (Theorem 4.1, multistability), §5 (Def. 5.1, Prop. 5.2), §6 (NFSM, Eq. 6), §7 (Table 1), §8. Proofs (App. F) not read.
Topic: 1 — new sequence and memory primitives beyond softmax attention (expressivity / state tracking)

## Idea in plain words
Theory papers say some linear RNNs and SSMs can track any finite automaton, but trained models fail a little beyond their training length. The authors locate a cause that training cannot remove: finite numerical precision (including the error introduced by the parallel scan itself). To keep tracking forever at fixed precision, one update step must do two opposite things at once: contract (squash small numerical errors) and separate (keep different discrete states apart). An affine recurrence h ← A h + b has a single rate A for both, so at any finite precision it can only realise "definite" automata — whose state depends on a bounded window of recent inputs — i.e. it has an undeclared context window. The fix is multistability: a nonaffine map with one attractor per discrete state, such that each input jumps from attractor to attractor and snaps errors back. Their Neural Finite-State Machine stores the state as a one-hot vector, applies an input-dependent matrix and takes the argmax again; each input is thus a lookup table over states, and lookup tables compose exactly, so it still trains with a parallel scan.

## Core equations
Affine recurrences have one rate (Eq. 5):
$$\Phi_w(h)-\Phi_w(h')=A_w(h-h'),\qquad A_w=A_{x_{|w|}}\cdots A_{x_1}$$
Theorem 4.1: if $\rho(A_w)\ge1$ for some word $w$, perturbations accumulate and no automaton is realised length-independently; if $\rho(A_w)<1$ for all words, at most a definite automaton is realised at any precision $\eta>0$ (any width, any depth of stacked affine layers — Theorem F.25).

NFSM head (Eq. 6):
$$\Phi_x(h)=\mathrm{rd}\big(\theta_x\,\mathrm{rd}(h)\big),\qquad \mathrm{rd}(h)=\mathbf 1_{\arg\max_jh_j},\qquad \sigma_x(k)=\arg\max_j(\theta_x)_{jk}$$
$h_t\in\mathbb{R}^d$ state (one-hot on a trajectory); $\theta_x\in\mathbb{R}^{d\times d}$ logit matrix produced by a learned map of input $x$; $\mathrm{rd}$ "restore" to the nearest basis vector (the restoring organ); $\sigma_x$ the transition table the head implements on its $d$ attractors. Composition for the scan is exact: $(\sigma_y\circ\sigma_x)(k)=\sigma_y(\sigma_x(k))$. Trained with straight-through Gumbel-softmax. Several heads ("memory channels") track several quantities; stacking handles dependent factors.

## What it can do that earlier methods could not
- Proven length independence: correct state tracking at every length at a fixed precision, with trained transition tables readable from the weights (so correctness is certified, not extrapolated).
- Table 1 (trained at L=64): one NFSM layer is perfect up to ≥1M steps on $\mathbb Z_2$, $\mathbb Z_{16}$, $S_3$, $S_4$, $A_5$, flip-flop and definite flip-flop (≥32k on $M_{11}$), 5/5 seeds; affine baselines (Mamba with negative eigenvalues, AUSSM, PD-SSM; 4 layers × 256) fail on the nondefinite tasks within roughly 80–4,400 steps or do not learn some tasks at all (e.g. $M_{11}$); the contracting baselines hold only the definite flip-flop (as Theorem 4.1 predicts). On textual Tracking-Shuffled-Objects (trained at L=256) a 2-layer NFSM keeps perfect accuracy to ≥128k–1M steps; baselines fail or reach ~300–1,900.
- Clarifies a general fact: any contracting (stable) linear recurrence forgets geometrically, so "mode" information older than its horizon is lost silently.

## Compute at inference
Recurrent; state is an index per head (d attractors, d up to tens). Per step per head: one column lookup / argmax over $d$ logits after computing $\theta_x$ (a learned map of the input; with direct column computation $O(d)$ per head, or $O(d^2)$ if the full matrix is produced). Trivial on a Mac at 10 Hz. No backprop at test time.

## Relevance here
- Rich internal state: argues that the discrete parts of an affective internal state (e.g. relationship mode, interaction phase, "who has the floor", a rupture-not-yet-repaired flag) should live in a multistable, attractor-based component, not in a stable linear SSM — a linear state will silently lose such a mode after its decay horizon. Complements line-attractor notes in the repo (nair-2023, mountoufaris-2024) with a formal reason.
- Interpretability: transition tables are readable — one can inspect which partner signals switch which mode.
- Caveats: only finite-state tracking; no graded intensities or counts (unbounded counting is explicitly out of scope); learning through argmax needs Gumbel-softmax tricks; tests are synthetic.
