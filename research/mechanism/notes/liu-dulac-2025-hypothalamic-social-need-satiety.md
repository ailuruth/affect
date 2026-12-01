# Liu, Rahman, … Dulac 2025: "A hypothalamic circuit underlying the dynamic control of social homeostasis" (read in the original, 2026-12-01)

Ding Liu, Mostafizur Rahman, … Naoshige Uchida, Mitsuko Watabe-Uchida, Catherine Dulac (18 authors). *Nature* 640(8060):1000–1010, 2025. doi:10.1038/s41586-025-08617-8. PMC12018270. A bioRxiv preprint version exists: doi:10.1101/2023.05.19.540391 (not read).
URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC12018270/

What was read: the full PMC text through the NCBI BioC service. That covers the abstract, all main-text Results sections, the Discussion, the figure legends and the Methods headers. Extended Data figures were not seen, and statistics are given only as the legends state them.

## What it is / claims (exact)
- Abstract: "The observed rebound in social interaction triggered by isolation suggests a homeostatic process underlying the control of social need, similar to physiological drives such as hunger, thirst or sleep." The authors found "two previously uncharacterized neuronal populations in the hypothalamic preoptic nucleus that are activated during either social isolation or social rebound and orchestrate the behaviour display of social need and social satiety, respectively", and showed "that mice require touch to assess the presence of others and fulfil their social need."
- Homeostasis principle restated: "The intensity of the restoring behaviour matches the amount of deprivation, leading to satiation when the organism’s needs are fulfilled."
- Bounded accumulation: "No further increase in social rebound was observed past day 5 (Extended Data Fig. 1f), indicating limits in accumulation of social need".
- Satiation is fast: "rebound behaviour declined over time during reunion, indicating a gradual satiation of social need (Fig. 1j), with 1 h of reunion satiating the need accumulated by 5 days of isolation (Extended Data Fig. 1l)."
- MPN-Isolation neurons: "neurons active during social isolation were inhibited promptly upon social reunion and re-activated upon removal of the social partner".
- Slow return of the need state: "The trajectory did not return immediately to the initial isolation (baseline) state after removal of the social partner (Fig. 2g,h), but drifted back over minutes, with a faster return in the cohort of animals with high social rebound, indicating that social satiety was not reached during a brief reunion".
- Circuit model (from the Discussion figure legend): "Gentle touch associated with social interaction leads to activation of MPNReunion neurons, recruitment of social reward circuits, inhibition of MPNIsolation neurons and social satiety. Conversely, absence of social touch during isolation inactivates MPNReunion neurons and in turn dis-inhibits (activates) MPNIsolation neurons, which induces social drive, negative valence and modulation of other physiological functions".
- Analogy: "the opposite functions and mutual interactions between MPNReunion and MPNIsolation neurons share a striking similarity with the organization of hypothalamic circuits underlying physiological homeostasis, for example ArcAgRP and ArcPOMC neurons controlling appetite".
- Sensory channel: "signals crossing the divider—auditory and olfactory cues—are not sufficient to fulfil social need." Also: "touch is a key sensory modality for mice to perceive social environment, with lack of touch sensation leading to the emergence of social need, and its presence providing social satiety."

## Results and conditions
- **Paradigm.** Adult female sibling cagemates were singly housed for up to 5 days, then reunited for 10 min. Six strains all showed rebound: weak in BALB/c and DBA, moderate in C57BL/6J, C3H/HeJ and SWR/J, strong in FVB/NJ. Rebound strength was "unrelated to the reported stress sensitivity for that strain". It was not explained by vision (sighted and blind FVB were similar), oestrous stage, age, object investigation or anxiety. Isolated mice preferred a 3-mouse chamber over a 1-mouse chamber and showed reduced preference for new encounters.
- **Deprivation dynamics.**
  - Interaction time, bout number and bout duration rose steadily with isolation length, from 1–12 h up to 5 days, and partner distance fell.
  - The rebound plateaued after day 5.
  - During reunion it declined, and 1 h of reunion satiated 5 days of need.
- **MPN-Isolation neurons.**
  - Identity: glutamatergic (Slc17a6+), enriched in Mc4r, Cartpt, Creb3l1 and C1ql2; MERFISH cluster E8.
  - Recruitment: the number of active neurons increased in the first hours of isolation, and a subset ramped up.
  - Scaling: their activity strength correlated with rebound intensity in both strains, while cell number tracked rebound in FVB only.
  - Specificity: they were selective for isolation versus food, a stranger female, pups, a castrated male and tail suspension. A 5-min isolation then reunion produced transient inhibition.
- **Causal tests on MPN-Isolation.**
  - Activation in group-housed ("satiated") mice induced social interaction and raised three-chamber social preference.
  - Activation before reunion produced a later rebound "that scaled with the duration of activation".
  - Activation caused real-time place avoidance (negative valence).
  - Inhibition (iC++) reduced rebound and post-isolation social preference.
- **Outputs of MPN-Isolation.**
  - PVN oxytocin: chemogenetic activation during isolation increased the later rebound, and inhibition decreased it. An oxytocin-receptor antagonist given during isolation reduced the rebound.
  - LHb projection: stimulation caused avoidance only.
  - Arc projection: stimulation suppressed eating without valence, matching the body-weight loss in isolation ("inhibition of hunger by social need").
- **MPN-Reunion neurons.**
  - Identity: about 80% GABAergic, Trhr+; cluster I11. They synapse directly onto MPN-Isolation neurons.
  - Activation had no effect in group-housed mice but reduced rebound in isolated mice, and it was place-preferred (positive valence).
  - Inhibition did not increase rebound. The authors suggest incomplete TRAP capture or other satiation routes.
- **Reward loop.** MPN-Reunion projects to VTA. NAc dopamine (GRAB-DA2m) rose at reunion. A dopamine-transporter inhibitor infused into NAc increased rebound.
- **Touch.**
  - With a perforated divider (auditory and olfactory cues pass), rebound after 3 days matched that of singly housed mice.
  - Trpc2−/− mice (no vomeronasal pheromone sensing) had normal rebound and satiation.
  - Peripheral isoguvacine "showed prolonged social rebound", which delays satiation.
  - Ablating Mrgprb4-lineage or Nav1.8+ neurons reduced rebound.
  - Isolated FVB mice preferred a cloth tunnel over a naked one; group-housed mice did not.
  - 30 cloth-tunnel crossings reduced rebound, and so did co-housing with a cloth tunnel.
  - Soft touch "inhibited more than 90% of MPNIsolation neurons and excited roughly 35% of MPNReunion neurons".
  - C57 mice showed no touch preference, so the touch channel is strain-dependent.

## Relevance to the internal-state design
- **(a) Bond-need dynamics and satiation. This is the most direct data source found.**
  1. **Bounded integrator.** Need grows with time apart and saturates; in mice it plateaus after about 5 days. A form consistent with this is dn/dt = k_dep·(n_max − n) when the partner's satiating input is absent.
  2. **Asymmetric time constants.** Satiation is much faster than deprivation (1 h against 5 days). This suggests dn/dt = −k_sat·s(t)·n with k_sat ≫ k_dep, where s is the satiating input. This is a fitted-shape suggestion from the reported numbers, not the authors' equation.
  3. **Two opponent populations.** A need population carries negative valence and drives seeking. A satiety population carries positive valence and inhibits it, and is recruited only by the satiating signal. Satiety activation does nothing when there is no need (no effect in group-housed mice). That is the formal signature of drive reduction, not reward maximisation: the positive signal has behavioural effect only in proportion to an existing deficit.
  4. **Persistence.** The need state "drifted back over minutes" after brief contact. The need variable has its own slow dynamics and is not a direct readout of current input.
- **The satiating channel is modality-specific.** Perceiving that the partner is present (sound and smell across the divider) did not satiate, while touch did. For the agent, it must be decided which of the partner's signals are satiating "contact" as opposed to merely informative. The paper is evidence that presence alone is not enough. It does not say what the human or conversational analogue of touch is (warm voice? smiles? attention?). That stays an open design question.
- **Proxy satiation is real.** A cloth tunnel partly satiated the need. A satiable need can be satisfied by a surrogate, which is the mirror image of the "maximise the partner's expressions" failure. Design must state what counts as genuine satiation, or the need can be satiated by surrogates.
- **Need suppresses other needs.** The isolation population inhibits feeding via Arc. Bond need and other needs interact through direct cross-inhibition, not only through a shared arbiter.
- **Dopamine amplifies but does not define satiety.** Boosting NAc DA increased rebound, so reward circuitry adds vigour downstream of the satiety signal. In design terms, a reward or learning signal can ride on drive reduction without becoming the regulated variable.
- **(b) Reading through one's own body.** This study gives indirect support. Social need is sensed through the animal's own body surface (mechanoreceptors, the parabrachial nucleus), not through a dedicated social classifier: the satiating "social signal" is the interoceptive/somatosensory consequence of the other on one's own body.
- **Limits.** The data come from female mice (to avoid aggression and mating), from strains with very different touch dependence, and from isolation lasting days. Rodent touch-based satiation may not map to human expressive signals. There is no computational model.

## Sources
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12018270/ (text via https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC12018270/unicode)
