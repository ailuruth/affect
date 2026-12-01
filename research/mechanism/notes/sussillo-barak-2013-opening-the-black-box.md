# Sussillo & Barak 2013: "Opening the Black Box: Low-Dimensional Dynamics in High-Dimensional Recurrent Neural Networks" (NOT READ: no copy reachable from this session)

Citation: D. Sussillo, O. Barak. "Opening the Black Box: Low-Dimensional Dynamics in High-Dimensional Recurrent Neural Networks." *Neural Computation* 25(3):626–649, 2013. DOI 10.1162/NECO_a_00409. PubMed 23272922.

Why not read: the paper is not on arXiv; Semantic Scholar lists it as closed access. The author-hosted PDF (barak.net.technion.ac.il), a mirror on github.io and direct.mit.edu were all refused by this session's network proxy (HTTP 403 / host not allowed). Nothing below comes from the paper itself. To read it, the host barak.net.technion.ac.il would have to be allowed in the session's network settings.

## What it is (as restated by papers I did read; secondhand)
- The method these papers attribute to it: find points where a trained RNN's state does not change (fixed points) or changes very slowly (slow points) by **numerically minimising a speed function over the hidden state**, then **linearise the dynamics around each point** and read the computation off the linear systems.
  - Maheswaranathan et al. 2019 (sentiment) restate the loss as q = (1/N)‖h − F(h, 0)‖₂², minimised from many initial states sampled from the states the trained network visits, citing this paper as [16].
  - Smith, Linderman & Sussillo 2021 write L(h) = ‖h − F(h, u*; θ)‖₂² for a static input u*, and say Sussillo and Barak "proposed reverse engineering a trained RNN by using numerical optimization to find the RNN's fixed and slow points".
  - The search result abstract (seen only as a snippet) says fixed points, stable and unstable, and the linearised dynamics around them "can reveal crucial aspects of how RNNs implement their computations", and that linearisation is useful also around points "that are not true fixed points but merely points of very slow movement".
- Tasks attributed to it by Maheswaranathan et al. 2019 (Universality): the 3-bit flip-flop (8 stable fixed points plus saddles), the frequency-cued sine-wave generator. The 2019 paper says these tasks are run "Following [33]", i.e. this paper.

## Results
Not read. Do not cite results from this note.

## Relevance to the internal-state design
- This is the founding reference for the procedure the design needs to *find* emotion regions in a learned latent after training: minimise speed, cluster the slow/fixed points, classify them by the eigenvalues of the local Jacobian (stable, saddle with k unstable directions, marginal/line). The procedure as actually used and reported is in maheswaranathan-2019-line-attractor-sentiment.md, maheswaranathan-2019-universality-individuality.md and smith-linderman-sussillo-2021-jslds.md (this folder), all read.

## Sources
- Not read. Secondhand: arXiv:1906.10720, arXiv:1907.08549, arXiv:2111.01256 (all read in the original, see sibling notes).
