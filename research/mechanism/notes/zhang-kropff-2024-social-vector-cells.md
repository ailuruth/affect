# Multiplexed representation of others in the hippocampal CA1 subfield of female mice (Zhang, Cao, Gao, Chen, Cheng, Li, Zhou, Liu, Hao, Kropff & Miao 2024)

Citation: X. Zhang, Q. Cao, K. Gao, C. Chen, S. Cheng, A. Li, Y. Zhou, R. Liu, J. Hao, E. Kropff, C. Miao. "Multiplexed representation of others in the hippocampal CA1 subfield of female mice." *Nature Communications* 15, 2024 (article number not recorded in the BioC record). doi:10.1038/s41467-024-47453-8. PMC11065873. (Author order taken from the BioC metadata, which lists Kropff twice, once as corresponding author; check against the publisher page before citing the order.)

Why this source: see forli-yartsev-2023-bat-collective-hippocampus.md. Danjo et al. 2018 and Omer et al. 2018 could not be read (paywalled, not in PMC, author copies blocked by this session's network). This paper is open, primary, and tests directly whether the other is coded in the environment's frame or in the self's frame, which those two studies could not.

What I read: PMC full text via the NCBI BioC API, in full: Abstract, Introduction, all Results, Discussion, figure captions; Methods skimmed (cell classification by spatial information against 1,000 temporal shuffles, overlap index, Bayesian decoding). Supplementary figures not seen.

## The design
- Miniscope calcium imaging (GCaMP6s) of CA1 in 18 female mice (2,162 cells) foraging freely for 10 min in a 70-cm circular arena with a cage mate; further experiments with two partners (identity), familiar vs unfamiliar partners over 10 days, three contexts (size, shape), and a new pursuit task (follow a conspecific around an annular track for reward).
- Four spatial maps per cell: self position (selfPC), other's position in room coordinates (socialPC), other's position relative to self in room-fixed axes (alloSVC) or in head-centred axes rotating with the mouse (egoSVC, "egocentric social-vector cell"). Relative maps cover an "effective arena" twice the width of the room.

## Key results
- **Prevalence**: selfPC 42.7%, egoSVC 13.1%, alloSVC 11.1% (partly false positives from border place cells), **socialPC 2.3%**. In free interaction, coding the other's position in the room's frame is marginal; coding it relative to self is common. Overlap between selfPC and egoSVC is at chance.
- Decoding error below shuffle for all four frames, best for selfPC, then egoSVC.
- **Identity**: many egoSVCs code one partner only; maps correlate more within the same partner; cross-partner decoding works but worse than same-partner (limited generalisation across individuals).
- **Familiarity**: interaction time higher with unfamiliar mice (no adaptation over 10 days), but egoSVC information slightly higher for the familiar partner.
- **Context**: egoSVCs remap across room size and shape with no generalisation (overlap indexes not above 1), unlike object-vector cells, which generalise.
- **Learning**: training on the pursuit task did not change the number of egoSVCs but sharpened them (higher information, fewer and smaller fields) and lowered decoding error of the partner's relative position; sharpening continued after the behavioural transition.
- The authors' conclusion: "a strong asymmetry in the way in which the hippocampus treats the self and others, differentiating it from a mirror-like system".

## What it offers the emotion engine
- **What the state is.** The partner is represented **as a vector from the self**, conjunctive with identity and context, not as a second position on a shared allocentric map. In the engine's terms: a self-anchored relational code ("where he is relative to where I am"), bound per person and per context.
- **How emotion could form in it.** Not addressed.
- **Reading the other through one's own body.** This is the most informative result for the hypothesis "partner located on the same map by the same machinery": in freely interacting mice the brain mostly does *not* do that. It codes the other relative to self. Formally, in an actionable code (dorrell-2023-actionable-representations.md) a relative code is g(x_o − x_s) = T(x_s)⁻¹ g(x_o): it uses the self's own transformation, so it is still "through one's own machinery", but it is not a copy of the self's state. For a face dyad the analogue would be coding his expression state as a displacement from the agent's own, which makes exact mirroring the zero vector, an explicit and checkable configuration.
- **Coupling to a frozen LM.** None.
- **Learning from little data.** Social-vector tuning sharpens with task experience over sessions; the population size is fixed. Per-partner codes form within single 10-min sessions.

## What it cannot do
- Mice, locomotor space, calcium imaging at coarse resolution; female mice only. The relative frame is positional, not affective; whether anything like it exists for expressions or feelings is untested.
- The context-specificity (no generalisation across rooms) cuts against "structural generalisation" for the social code: what generalises in mice is the object-vector code, not the social-vector code.

## Relation to existing repo notes
- **lanillos-2020-robot-self-other-distinction.md**, **banissy-ward-2013-mirror-touch-self-other.md**, **self-other-control-synthesis.md**: a self-referenced code of the other is a representational form of self-other distinction; mirror-touch is what a failure of it looks like.
- **locatello-2020-slot-attention.md** (the enfacement hazard of symmetric slots): the mouse data suggest the brain avoids symmetric self/other slots in favour of a relative code.
- The build core's ledger and per-channel ceilings (research/foundations/design-cayley-ledger.md) bound copying of his face; a relative code would make "copying" a named quantity (zero displacement) rather than something detected after the fact.

## Verdict
watch, high relevance as evidence against the strong form of the hypothesis. Others are coded relative to self, conjunctively with identity and context, and that code remaps across contexts.
