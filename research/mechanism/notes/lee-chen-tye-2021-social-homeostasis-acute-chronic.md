# Lee, Chen & Tye 2021: "The neural circuitry of social homeostasis: Consequences of acute versus chronic social isolation" (read in the original, 2026-12-01)

Christopher R. Lee, Alon Chen, Kay M. Tye. *Cell* 184(6):1500–1516, 2021. doi:10.1016/j.cell.2021.02.028. PMID 33691140. PMC8580010 (NIH author manuscript).
URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC8580010/

What was read: the full author-manuscript text through the NCBI BioC service. That covers the summary, all sections, the figure legends and the glossary (Table 1). The figures themselves and the references were not read. This is a review and builds on Matthews & Tye 2019 (`matthews-tye-2019-social-homeostasis.md`).

## What it is / claims (exact)
- Summary: "Social homeostasis is the ability of individuals to detect the quantity and quality of social contact, compare it to an established set-point in a command center, and adjust the effort expended to seek the optimal social contact expressed via an effector system. Social contact becomes a positive or negative valence stimulus when it is deficient or in excess, respectively. Chronic deficits lead to set-point adaptations such that reintroduction to the previous optimum is experienced as a surplus."
- **Social utility** is a product, and quantity has an optimum: "We conceptualize the overall detected social interaction—which we operationally define as social utility—as the product of both social quantity and quality, where the preferred quality of social interactions monotonically increases while the preferred quantity increases to an optimal point and then declines when there is a surplus". The illustrative cases: very low quality gives low utility "even if there is the optimal or very high quantity"; high quality with low quantity is low; "If the quantity is very high, even if the quality is high, there is a surplus that reduces the social utility."
- Glossary: "Homeostatic set-point: An individual’s ideal level of social utility." "Loneliness: State of distress or discomfort that results when one perceives a gap between one’s desires for social connection and actual experiences of it."
- The regulated signal is high-dimensional: unlike temperature or osmolality, "For social homeostasis, it would be the perceived social environment—which is a high-dimensional state (including factors such as group size, relative rank, hierarchical structure, individual pairwise relationships, and observational learning), where subjective factors including previous experience and preference are paramount."
- Control-center requirements: "(1) it receives input from detector systems, (2) it stores information about the homeostatic set-point, (3) it computes the delta between the received input and the stored set-point, and (4) it sends information about any deviation from the set-point to a downstream effector system."
- Effector requirement: "(2) activation of the effector system must be able to drive behavior or physiological adaptation independent of the individual’s homeostatic need state."
- Identity is learned: for unfamiliar individuals, features "act as a heuristic"; "With familiarization, the learned identity of the individual carries more weight in determining the quality of a specific interaction".
- Acute and chronic isolation have opposite effects. With acute isolation (about 24 h) animals show "a rebound of social interaction, increased affiliative behaviors". With chronic isolation, "flies, rodents, and humans display antisocial behaviors (aggression, avoidance, social anxiety)".
- Set-point adaptation hypothesis: "with sustained effort toward correcting this deficit, animals will eventually switch from an active coping strategy to a passive coping strategy and that the homeostatic set-point will be adjusted to the new baseline of social contact".
- Trigger for the shift: "We postulate that the transition occurs due to either (1) time or (2) correction effort by the social homeostatic effector system". Alternatively, the transition "may be triggered by a threshold of effort exerted to correct the surplus or deficit".
- Mechanistic speculation: "the chronic homeostatic correction effort expended by the DRN dopamine neurons may indeed induce downstream plasticity that is ultimately responsible for the shift from prosocial to antisocial behaviors."

## Results and conditions
- No fitted model. The utility function is verbal: U = quantity-term × quality-term, where the quality term is monotone increasing and the quantity term is unimodal (Fig. 2 callout).
- Timescales they cite:
  - Adult mice become more aggressive after 48 h of isolation, not after 24 h. Aggression rises for weeks and plateaus at about 4 weeks.
  - In rats, affiliative behavior is raised for up to 7 days.
  - Siamese fighting fish become aggressive within about 15 min.
- Crowding: 8 mice per cage raises corticosterone at 1 and 7 days, but not at 14 days. "an acute stress response to social crowding that diminishes with chronic exposure."
- Need competition: food deprivation or AgRP activation shifts preference from social partners to food, and "the intensity of food deprivation determines the magnitude of preference of food over social interaction."
- Caveats in the paper: "acute" and "chronic" are relative. The shift "may be mechanistically linked to a parameter other than time, including effort expended, number of rejected attempts, and social consequences".

## Relevance to the internal-state design
- **A formal handle against maximisation.** The paper explicitly makes social utility non-monotone in quantity: surplus contact is negative valence. If the bond need is regulated toward a set point on such a utility, more partner expression beyond the optimum lowers utility. Within this framing, a homeostatic agent cannot simply maximise the partner's signals. A derivation can use U(q, n) = Q(q)·N(n), with Q increasing and N unimodal, and a drive equal to the distance of U from the set point U*. Caveat: the paper gives no functional forms. The multiplicative form and the unimodal N are the authors' conceptual assumptions, not fitted results.
- **Quality and quantity are separate inputs.** For the agent, "quality" is the affiliative warmth registered (through the agent's own body model). "Quantity" is the amount of interaction or contact. Their product, not either alone, feeds the need.
- **Set-point plasticity is driven by unrewarded effort.** "Number of rejected attempts" or a correction-effort threshold is a concrete, implementable trigger for lowering the set point after repeated failure. This is a learned-by-living variable. It is also a risk to design for: a long silence followed by reunion is "experienced as a surplus".
- **Familiarity reweights detection.** Features act as a heuristic first, and partner-specific learned identity dominates later. This matches a bond that is partner-specific and accrues with history.
- **Limits.** The paper is a review with speculative circuitry, mostly from rodents and isolation paradigms. Nothing in it concerns facial or vocal affiliative signals or embodied reading.

## Sources
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8580010/ (text via https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC8580010/unicode)
