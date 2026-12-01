# Khan & Cañamero 2022: "The Long-Term Efficacy of “Social Buffering” in Artificial Social Agents: Contextual Affective Perception Matters" (read in the original, 2026-12-01)

Imran Khan, Lola Cañamero. *Frontiers in Robotics and AI* 9:699573, 2022. doi:10.3389/frobt.2022.699573. PMC9520257 (CC BY 4.0).
URL: https://www.frontiersin.org/articles/10.3389/frobt.2022.699573/full

What was read: the full text through the NCBI BioC service (all sections, including Discussion and Limitations). Equations were taken from the Frontiers PDF via pdftotext. The extraction drops "=" signs, so the equations below restore "=" where the text shows a gap. The left-hand part of Eq. 8 is garbled and is not reproduced. Results tables were only partly read.

The existing note `canamero-attachment-robotics.md` (research root) covered only this paper's abstract and limitations. This note covers the model and results.

## What it is / claims (exact)
- Abstract: "oxytocin has been implicated in mediating these effects in at least two ways: by improving social appraisals and reducing the short-term release of stress hormones (i.e., cortisol), and adapting an agent’s long-term stress tolerance." Results: "long-term behavioural and physiological adaptation is determined by the contextual perception of affective social bonds, which is influenced by early-stage interactions between affective social bond partners as well as the degree of the physical and social challenges."
- Two homeostatic needs: "Energy and SocialNeed. ... SocialNeed, is akin to a “psychological” (as well as physiological) need for tactile social contact. Both internal needs remain in the range 0–1, with an “ideal” set point of the upper limit (1)."
- Equations (from the PDF):
  - (1) v_{n,t} = v_{n,t−1} − γ_v, with γ_SocialNeed = 0.003 per step, and γ_Energy = 0.003 × 2 × Speed_t.
  - (2) d_{v,t} = D − v_{n,t}, the deficit from the ideal D.
  - (3a) m_t = d_t + (d_t × S_i), the cue-deficit model of McFarland & Spier 1997, with S_i the perceived relevant stimulus. (3b) M_t = max(m_H, m_L), winner-take-all between Hungry and Lonely.
  - (5) ΔK(AB) = K_A − K_B, the rank difference. (6) χ_B = ΔK(AB) + Ξ_AB × ϒ_AB × OT_A: partner value is rank plus bond flag × bond strength × own oxytocin.
  - (7) CT_t = CT_{t−1} + γ_CT, where γ_CT combines mean internal deficit and perceived external availability (Eq. 8), with w = 0.005.
  - (10a) Speed_t = Speed_0 × (1 + CT); (10b) γ_E = γ_E0 × 2 × Speed_t.
  - (11) TactInt = b_Touch × CT. (12) v_2 = v_{2,t−1} + TactInt × c. (13) CT_t = CT_t − TactInt (actor).
  - Bond strength: ϒ_AR ± TactInt × i for groom (+) or aggression (−), decaying by μ_ϒ = 0.9997 per step without interaction. "in absence of any social interaction that reinforces or strengthens a bond, social bonds between agents become “weaker”."
  - (14) OT_t = OT_{t−1} − μ_OT + TactInt_A, with μ_OT = 0.005; OT is secreted in actor and recipient after grooming.
  - (15) Θ_ST,t = Θ_ST0 × (0.5 + OT_t), with default 0.5, so the range is 0.25–0.75.
  - Stress: when CT ≥ θ_ST, Touch can become Aggression toward low-value partners; otherwise all Touch is Groom.
  - Constants: c = 0.1, o = 0.3, i = 0.5.

## Results and conditions
- **Setup.**
  - A NetLogo 99 × 99 world with six agents: three bonded, three unbonded, ranks 1–6.
  - Three model types: Control; BV, where OT modulates bond valence; and BV+ST, where OT additionally buffers stress tolerance.
  - Three world types of food availability, from static to seasonal to extreme, plus three social conditions.
- **Viability.** Both OT mechanisms improved viability over Control. BV+ST significantly outperformed BV "across all viability-related metrics". This went against the authors' prediction that valence modulation would matter more.
- **Early interactions predict the long run.** Long-term perception of support and life length "strongly correlated with early-stage positive social interaction (Grooming) between bond partners". This held only in BV+ST.
- **BV vs BV+ST in figures.**
  - OT: BV 0.37–0.51, BV+ST 0.40–0.74.
  - CT: 0.28–0.66 vs 0.22–0.60.
  - Intra-bond Aggression: 810 vs 296.
- **Anticipatory buffering.** OT accumulated in good periods raised stress tolerance before scarcity. Bonded agents then kept grooming ("tend-and-befriend") rather than turning aggressive ("fight-or-flight"). The authors call this "a type of low-level, affect-based anticipatory adaptation".
- **No dopamine needed.** The positive feedback loop emerged "in absence of such [reward-based dopaminergic] systems".
- **Stated limits.**
  - Parameters were tuned empirically "may suffer from overfitting the experimental paradigm".
  - Only two needs and two behaviours.
  - Six agents only, and scaling to larger groups is unknown.
  - Bonds are pre-existing Boolean flags, not formed.

## Relevance to the internal-state design
- **(a) A working homeostatic social-need model, with its limits shown.**
  - SocialNeed decays linearly, the deficit drives a cue-gated motivation, and contact refills the need.
  - The set point is the ceiling (D = 1). So the need is satiable by construction: once v_2 = 1 the Lonely motivation is zero whatever social stimuli are present, since m = d·(1 + S).
  - This is the simplest concrete instance of "satiable, not maximised": the cue S multiplies the deficit and has no effect at zero deficit.
- **Bond strength separate from need.** The DSI ϒ is a learned, decaying, interaction-strengthened relation variable, separate from the momentary SocialNeed. That separation (need versus bond) is useful. But here the bond is pre-assigned rather than formed by living, a gap for the design.
- **Hormone-like slow variables as "embodied memory".** OT integrates the history of positive contact and reshapes the stress threshold. Early experience shapes long-term outcome, which is learning by living without explicit learning rules. The design can borrow the idea: a slow body variable fed by satiating partner contact that changes the agent's tolerance and appraisal of the partner.
- **Two risks the paper exposes.**
  - (i) Tactile intensity is proportional to cortisol (Eq. 11), so stressed agents get more need-filling per touch. That is a coupling that could, in another setting, reward being stressed.
  - (ii) Behaviour is WTA over hand-set thresholds, not learned.
- **Limits.** Simulation only, with no partner expressions. "Touch" is a symbolic event, and nothing here concerns reading a partner through one's own body.

## Sources
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9520257/ (text via https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC9520257/unicode)
- https://www.frontiersin.org/articles/10.3389/frobt.2022.699573/pdf (equations)
