# Grimbly et al. 2026: "Two Routes to Interoceptive Prioritisation: Dissociating Likelihood Precision and Preference Reweighting in Active Inference"
Citation: St John Grimbly, Nicolas Kuske, Evert A. Boonstra, Charel van Hoof, Rowan Hodson, Benjamin Rosman, Ryan Smith, Mark Solms, Jonathan P. Shock. "Two Routes to Interoceptive Prioritisation: Dissociating Likelihood Precision and Preference Reweighting in Active Inference." arXiv:2610.18617v1 (13 Oct 2026; IWAI 2026). Link: https://arxiv.org/abs/2610.18617
Read: arXiv v1 HTML, §1–6 in full (Eqs. 1–3, Tables 1–3). Supplement (exact κ-allocation rule, constants) not read; code at github.com/sgrimbly/interoceptive-prioritisation-iwai2026-snapshot.
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference

## Idea in plain words
A discrete active-inference forager in "AffectWorld" (6×6 grid, hunger, thirst and oxygen, each lethal at a floor; drinking restores thirst but drowns oxygen) has to decide which need to serve. There are two knobs to make one need "count more". (1) **Likelihood precision (κ-routing)**: raise the reliability of the interoceptive channel of the most-deficient need, under a fixed total precision budget, so the other channels get blurrier. (2) **Preference reweighting (dynamic C)**: rewrite the log-preferences for food and water from the posterior deficits, so plans toward the needed resource score better. The agent learns its interoceptive likelihood A online with Dirichlet counts. The finding is that the two knobs do different things even when survival looks similar: precision sharpens the body posterior; preference keeps the body further from its lethal limits but narrows the range of body states the agent ever visits, so it learns a body model that is good only on the states it lives in. Together they are super-additive for survival (+0.114 interaction over 72 layouts). It is the successor of Grimbly 2026 interoceptive attention [repo: grimbly-2026-interoceptive-attention.md].

## Core equations
Generative model (Eq. 1) and expected free energy (Eq. 2):
$$P(o_{1:T},s_{1:T},\pi)=P(\pi)P(s_1)\prod_{t}P(o_t\mid s_t)\prod_{t\ge2}P(s_t\mid s_{t-1},\pi),\qquad P(o\mid s)=\mathrm{Cat}(A),\ P(s_t\mid s_{t-1},\pi)=\mathrm{Cat}(B)$$
$$G(\pi)=D_{\mathrm{KL}}\big[Q(o\mid\pi)\,\|\,P_C(o)\big]+\mathbb{E}_{Q(s\mid\pi)}\big[H[P(o\mid s)]\big],\qquad P_C=\sigma(C),\quad P(\pi)=\sigma(-\gamma G(\pi))$$
$s$ hidden states (position, a context factor, the level of each of $M=3$ needs); $o$ observations (exact position, resource cue at 0.95 accuracy, one noisy ordinal interoceptive reading per need); $A=\{A^{(m)}\}$ per-channel interoceptive likelihood (the only learned part); $B$ transitions (given); $C$ raw log-preferences; $Q(o\mid\pi)=\sum_s A\,Q(s\mid\pi)$; $\gamma$ policy precision. Equivalently $-G=\mathbb{E}_{Q(o|\pi)}[C(o)]+I_Q(s;o\mid\pi)$: C enters expected utility only, A enters predictions and state information gain. Policies are enumerated to horizon 3; parameter information gain is deliberately omitted.

Online body-model learning (Eq. 3):
$$\mathbf{a}^{(m)}\ \mathrel{+}=\ \eta\,\big(\mathbf{o}^{(m)}\otimes q(s^{(m)})\big)$$
$\mathbf{a}^{(m)}$ Dirichlet counts over $A^{(m)}$; $\mathbf{o}^{(m)}$ one-hot observation on channel $m$; $q(s^{(m)})$ posterior over that need's level; $\eta$ learning rate.

The two interventions (described in words in the paper; exact allocation in the supplement):
- κ-routing: $\kappa_m$ = diagonal probability mass of $A^{(m)}$, with $\sum_m\kappa_m=K=M\bar\kappa$ fixed; more κ goes to the channel with the largest expected deficit. It changes the body's emitted observations *and* the likelihood used for inference, planning and the Dirichlet update. A "belief-only" variant (emission kept uniform) also helped (+0.33 on 6 layouts).
- dynamic-C: $C_{\text{food}},C_{\text{water}}$ rewritten as increasing functions of the posterior hunger/thirst deficits; past a critical deficit the alternative resource and empty tiles get a large penalty. C never enters Eq. 3.

Diagnostics: posterior entropy $\bar H=\langle-\sum_s q(s^{(m)})\ln q(s^{(m)})\rangle$; learned-model quality $p_\star^{(m)}=\langle\hat A^{(m)}[\arg\max_o A^{(m)}_{o,s},s]\rangle_s$ over all vs visited levels; minimum headroom $b=\langle\min_m s^{(m)}_t/L_m\rangle_t$ from true levels.

## What it can do that earlier methods could not
- Separates two mechanisms that behavioural fits cannot separate (degeneracy): on 11 layouts κ-routing +0.27 survival [0.12, 0.44], dynamic-C +0.11 (n.s.), both +0.38 [0.18, 0.56] over a uniform baseline at 0.56. On 72 fresh layouts: precision +0.111, preference +0.080, interaction +0.114 (all p ≤ 0.002); the preregistered "preference helps on hard layouts" prediction failed (−0.008).
- Shows *how* a motivational setting shapes what is learned about the body: dynamic-C raises minimum headroom (+0.05; combined +0.11) but lowers all-level likelihood quality and raises quality on visited levels, because it visits fewer levels. Earlier HRRL (Keramati-Gutkin) and the authors' prior κ-only model did not measure this coupling of motivation → experience → body-model.
- Gives an operational, measurable signature for each route: precision → posterior entropy; preference → headroom and state coverage.

## Compute at inference
Tabular: per step, fixed-point posterior over a few small categorical factors plus enumeration of all horizon-3 action sequences (|actions|³ policies, each a few matrix–vector products). Microseconds to milliseconds; constant memory (Dirichlet counts, size Σ_m |o_m|×|s_m|). No backprop. The deep-network analogue of κ-routing is a per-channel gain on the interoceptive encoder's likelihood under a fixed total; of dynamic-C a state-dependent reward weight.

## Relevance here
- Rich internal state: a concrete, testable split between "attend more to need m" (precision/gain on the channel) and "want m more" (preference weight). Our affect state could expose both as separate variables; the paper says they are complementary, not redundant.
- Learning by living: a warning that a strongly need-driven agent narrows its own experience and learns a body/partner model that is accurate only where it lives. For a companion living with one person this is the mechanism by which a strongly preferring agent stops learning the partner's rarer states; an epistemic term (omitted here on purpose) is what would counter it.
- Reading the partner through its own body: if partner simulation runs through our own interoceptive likelihood, κ-routing on the "partner channel" is a cheap attention operation with a budget constraint.
- Caveats: three needs, gridworld, given transitions, only the likelihood is learned; oxygen is passive so the comparison is asymmetric; difficulty prediction did not replicate.
