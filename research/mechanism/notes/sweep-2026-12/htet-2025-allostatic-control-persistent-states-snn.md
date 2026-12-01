# Htet et al. 2025: "Allostatic Control of Persistent States in Spiking Neural Networks for perception and computation"
Citation: Aung Htet, Alejandro Rodriguez Jimenez, Sarah Hamburg, Alessandro Di Nuovo. "Allostatic Control of Persistent States in Spiking Neural Networks for perception and computation (AlloNet)." arXiv:2503.16085v1 (20 Mar 2025). Link: https://arxiv.org/abs/2503.16085
Read: arXiv v1 HTML, §1–5 in full (Eqs. 1–6, Table 1).
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference

## Idea in plain words
A ring attractor of 100 integrate-and-fire neurons holds a bump of activity whose position is the agent's current belief (here, a number from 1 to 4). A four-neuron thermoregulation circuit (the Hammel model: a temperature-insensitive and a temperature-sensitive neuron feeding "heat on" and "heat off" effectors) is repurposed as a comparator between the external input rate and a readout of where the bump is. The two effectors drive two rows of gain-modulation neurons that sit beside the ring; each fires only when its effector *and* its ring neighbour are active, and then inhibits the next (or previous) ring neuron. This breaks the ring's symmetry and walks the bump left or right until the readout matches the input, i.e. a set-point controller moves a persistent internal state. Applied to subitising, reaction times and error rates qualitatively resemble human data, but the dynamics are much slower than human reaction times. Nothing is learned; everything is hand-tuned in NEST.

## Core equations
Ring connectivity (Eq. 1; difference of Gaussians, local excitation, surround inhibition):
$$w_{ij}=\frac{\sigma_2\,e^{-d_{ij}^2/2\sigma_1^2}-\sigma_1\,e^{-d_{ij}^2/2\sigma_2^2}}{\sigma_2-\sigma_1},\qquad \sigma_n=\delta_n\,100/N$$
$d_{ij}$ ring distance between neurons $i,j$; $N=100$; $\sigma_1=10,\sigma_2=5$ (paper's values).

Gain-modulation neurons (Eqs. 2–4): inputs to the $i$-th left/right gain neuron
$$I^{i}_{\mathrm{syn}}=I^{i-1}_{\mathrm{ring}}+I_{HL},\qquad I^{i}_{\mathrm{syn}}=I^{i+1}_{\mathrm{ring}}+I_{HH},\qquad V_m(I_{\mathrm{ring}})\approx V_m(I_{HH})=V_{th}-h<V_m(I_{\mathrm{ring}}+I_{HH})$$
$I_{HL},I_{HH}$ outputs of the Hammel "low"/"high" effectors; $V_{th}$ threshold; $h$ small margin — a coincidence (AND) gate, so the gain neuron fires only where the bump is *and* the controller demands a shift, and its inhibition of the adjacent ring neuron pushes the bump one way.

## What it can do that earlier methods could not
- Moves a persistent attractor state under closed-loop set-point control, using a biological homeostat as the comparator, without asymmetric "rotation" weights wired for a specific velocity input (the usual way to shift a ring-attractor bump, Zhang 1996). The authors present it as a neuromorphic version of active inference ("perception as self-regulation").
- No learning, no comparison with learned models; time constants of the gain synapses (900–1250 ms) trade speed for stability, and the bump wanders off after long delays.

## Compute at inference
~110 LIF neurons, NEST simulation at 1 ms steps; trivial cost but very slow settling (seconds of simulated time). Not trainable as published.

## Relevance here
- Low direct relevance (spiking, hand-tuned, numerosity task). The transferable operation is "set-point error × location gate → local inhibition → drift of a persistent state": an internal mood/affect coordinate held by an attractor can be moved by a homeostatic comparator rather than overwritten, which keeps it persistent between corrections.
- Same first author as the repo's coupled-oscillator attachment note [repo: htet-2024-coupled-oscillator-attachment-robots.md].
