# Doya 2002: Metalearning and neuromodulation (NOT READ: unreachable)

K. Doya. "Metalearning and neuromodulation." *Neural Networks* 15(4–6):495–506, 2002. doi:10.1016/S0893-6080(02)00044-8. PubMed 12371507.

**What I read: nothing of the paper itself.** On 2026-11-29 every route failed:
- **ScienceDirect** (publisher): HTTP 403.
- **Semantic Scholar API**: openAccessPdf status CLOSED.
- **A course copy at people.sissa.it** (found by web search): CONNECT refused by the agent proxy, and the host does not resolve for the fetch tool.
- **pdfs.semanticscholar.org**: does not resolve.
- **web.archive.org** (for the older ATR author copy): did not connect.

To read it, one of people.sissa.it, pdfs.semanticscholar.org or web.archive.org has to be allowed in this session's network settings, or the operator can supply the PDF.

## What is known without reading it (not to be cited as Doya's claims)

- The task brief and the repository's moerland-2018-emotion-rl-survey.md state the mapping commonly attributed to this paper: dopamine ↔ TD error, serotonin ↔ discount factor, noradrenaline ↔ inverse temperature (exploration), acetylcholine ↔ learning rate. moerland-2018 itself reports it second-hand ("Doya's mapping … used by Shi et al. … and von Haugwitz et al."). The web-search result page also repeats it. **I have not verified the paper's equations, its proposed metalearning algorithms or any simulation.**
- candidates/sketch-neuromodulation.md already cites "Doya-style metaparameter control" as prior work for its release dynamics, also without reading the paper.

## Why it matters for this direction (reader's reasoning, not Doya's)

If Doya's proposal is as summarised, it is the earliest statement of "neuromodulators are the brain's control of its own learning". The difference from Backpropamine and ANML (both read) would be that Doya assigns each modulator a *named* algorithmic role. The project's rule (no named emotion variables) puts it closer to Backpropamine, where the modulators' roles are learned and differ between runs (miconi-2019-backpropamine.md, A.4). A reader who reaches the paper should check:
1. whether Doya gives update rules for the metaparameters themselves (how serotonin, i.e. γ, is adjusted from reward averages at different time scales);
2. whether any emotion or mood claim is made.

## Verdict

**Unread; no claim rests on it.** Re-read when a host is allowed.
