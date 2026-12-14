# CQ2: The self slot made exact. Her manner is her own slot in one party-slotted act law, the law through which she reads every party. It is learned only from other parties' emissions, read through her own production maps. Four changes make it exact. (1) The act on timing improves a policy computed from present costs only, so IS-9 holds on every tick and for every need separately, not just at full satiation. (2) Need is kept out of what she learns by a design weight that covers acts, timing paths and speech, and covers sensing by typing; its window is cut by a predictable cost budget, so its second moment is bounded whatever her life. (3) The share of his manner she adopts is learned by type-II likelihood across the many coordinates of one partner's manner, against the population's between-person spread. (4) Stability is stated by conditions that suffice: one polytopic certificate on the contracting subspace for the fast pair, and a block max-norm small gain, ‖SK‖·‖D‖ < 1, for the slow loop under any per-learner gain path. Nothing named. 2 write rules, 2 kinds of state, 8 exceptions folded (14 apart)

Designer CQ2, round CQ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CQ2 row): *the mirror slot made exact. IS-9 at the first satiated tick (reset to the habit whenever no cost is open, or better); a design weight with bounded variance that also covers speech and sensing; the copying strength (adopted share) learned, not set; a sufficient stability condition for the fast loop; what range of manner could emerge, and from whom (neutral on `mourn.drains`, guests and K4); credit to round CH's Prop. 7 and to imitation-learning work.* Deepens CP5.

**Read.** Round CQ's 00-brief.md (binding); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (the decision and the constraints carried from IS-9); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K9, K12, K13); report.md (the summary after round CP, Report 92, the open-questions list with its round-CO and round-CP context notes). Round CP: CP5 in full (my parent); CP1 §§0–1, 2.9–2.10, 5.4, 5.7, 6 (the host: the grammar, the act, the habit, Prop. H, Prop. F, the count); CP4 §2.5 (the production ratio L_σ); critic-CCP1.md, critic-CCP2.md and critic-CCP3.md for CP5 in full, with their cross-design findings (CCP1 Y1, Y6–Y8, Y10–Y11; CCP2 §1, §8; CCP3 §§8–9) and their CQ slots. Round CH: CH1 Prop. 7 (the copied wire pooled by her own evidence), for credit.

**Primary sources.**
- *Checked this session (bibliographic record or abstract):*
  - Rao, Shon and Meltzoff, "A Bayesian model of imitation in infants and robots", in Nehaniv and Dautenhahn (eds.), *Imitation and Social Learning in Robots, Humans and Animals*, Cambridge University Press 2007, pp. 217–247. Imitation as inference of the action behind a teacher's observed outcome, through a forward model the learner gets by body babbling.
  - Raileanu, Denton, Szlam and Fergus, "Modeling Others using Oneself in Multi-Agent Reinforcement Learning", ICML 2018, PMLR 80:4257–4266 (arXiv 1802.09640). Self Other-Modelling: the agent runs its own policy with the other's hidden goal in the goal slot, and infers that goal online.
  - Keysers and Gazzola, "Hebbian learning and predictive mirror neurons for actions, sensations and emotions", *Phil. Trans. R. Soc. B* 369:20130175, 2014. Spike-timing-dependent plasticity with self-generated sensory feedback predicts mirror neurons with predictive properties.
  - Hallak and Mannor, "Consistent On-Line Off-Policy Evaluation", ICML 2017, PMLR 70:1372–1383 (arXiv 1702.07121). The mismatch between the behaviour and target stationary distributions is corrected by a learned ratio (COP-TD).
- *From prior reading, not re-checked this session:*
  - Imitation and correspondence: Torabi, Warnell and Stone 2018 (BCO, arXiv 1805.01954); Liu, Gupta, Abbeel and Levine 2018; Stadie, Abbeel and Sutskever 2017; Grimes, Rashid and Rao 2007 (dynamic Bayesian imitation); Baker, Saxe and Tenenbaum 2009 (inverse planning); Meltzoff 2007 ("like me"); Meltzoff and Moore 1997; Oostenbroek et al. 2016; Heyes 2001; Ray and Heyes 2011; Wolpert, Doya and Kawato 2003 (MOSAIC); Demiris and Khadhouri 2006 (HAMMER); Kilner, Friston and Frith 2007; Dautenhahn and Nehaniv 2002.
  - Imitation under covariate shift: Pomerleau 1989; Ross and Bagnell 2010; Ross, Gordon and Bagnell 2011 (DAgger).
  - Conventions and alignment: Hawkins et al. (CHAI); Pickering and Garrod 2004; Giles (accommodation); Levitan and Hirschberg 2011; Griffiths and Kalish 2007; Clark and Brennan 1991 (common ground).
  - Empirical Bayes: James and Stein 1961; Efron and Morris 1973, 1975; MacKay 1992 (evidence for hyperparameters).
  - Importance weighting: Shimodaira 2000 (covariate shift; the flattened weight w^λ); Precup, Sutton and Singh 2000 (per-decision importance sampling); Ionides 2008 (truncated importance sampling); Liu, Li, Tang and Zhou 2018 ("breaking the curse of horizon"); Nachum et al. 2019 (DualDICE); Gelada and Bellemare 2019; Rubin 1976.
  - Modular inference: Plummer 2015 (cuts in Bayesian graphical models); Jacob, Murray, Holmes and Robert 2017.
  - Exact simulation: Wagner 1987; Beskos, Papaspiliopoulos and Roberts 2006; Fearnhead, Papaspiliopoulos and Roberts 2008.
  - Control: Haarnoja et al. 2018 (soft policy iteration); Levine 2018; Ziebart 2010; Todorov 2009 and Kappen 2005 (linearly solvable control, and why it does not apply under a causal restriction).
  - Stability: Costa, Fragoso and Marques 2005; Liberzon 2003; Zames 1966; Bertsekas and Tsitsiklis 1989 (contractions in a weighted max norm under asynchronous updates); Kokotović, Khalil and O'Reilly 1986 (singular perturbation); Birkhoff 1957 and Hilbert's projective metric (for the filter, via CCP1 Y1); Meyn and Tweedie 2009; Hairer and Mattingly 2011.
  - Round CH: CH1 Prop. 7.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Six equation checks (C1–C6, §11) are in /tmp/claude-0/cq2/checks.py, with output in checks.out. Each evaluates an estimator identity, a bound or a closed form on fixed or random numbers. None models her or anyone.

**Independence.** I read no other round-CQ design.

---

## 0. The operation in one paragraph

**What it is.** CP5's operation, kept: one act law with a party slot,

  Λ_θ(du | a, X_t),  a ∈ 𝒫_t (0 is her; each person copy c present is a party).

It is read three ways:
1. **Produce:** her habit is its self slot, π_hab(u | X_t) := Λ_θ(u | 0, X_t).
2. **Forecast and read:** another party's act law is the same law at that party's slot.
3. **Learn:** the law's only living sites are the other parties' emissions, scored as marginal likelihoods through her own production maps:

  ℓ_{a,t}(θ) = log ∫ 𝔓_self(o^a_{(t,t+h]} | u; a) Λ_θ(du | a, X_t),  a ≠ 0.

Her own draws are tape. In the mechanism I call it **the self slot of the party law** (CCP3 m2). "Mirror" stays in prose, because mirroring is neither built nor prevented (D171).

**What this design changes, and why each change is needed.**

| CP5 defect (critic) | Change here | Result |
|---|---|---|
| The act lags need after satiation, geometrically (CCP1 S3, CCP3 S1). The proposed reset at full satiation still leaves a closed need in the act while another need is open (C1: 0.793 against 0.691) | **Present-cost improvement (PCI).** Each tick, the timing policy is one exact soft improvement of a **start computed from present costs only**, not of the previous tick's policy | IS-9 holds **per tick and per need**. The reset is the special case at γ ≡ 0 (M2′) |
| (DW)'s variance explodes with the window (CCP3 S2: 1.4·10⁴); it skips speech and sensing (CCP1 S2) | **Budgeted design weight (BDW).** A per-tick factor for acts, timing paths (now exact, Wagner's estimator) and speech (CP4's L_σ); sensing covered by typing (every feature and every γ ≡ 0 emission reads need-free state). The window is cut where a predictable log-second-moment budget v̄ runs out | E ρ̂² ≤ W_max·e^{v̄} for any life (C3: 1.02 against 3.08 for the full window, max 3.0 against 348). The window and the weight equal 1 at satiation, and the leak beyond the window is bounded by mixing (M3′) |
| The adopted share is set by a ratio of prior widths (CCP1 S4, CCP2 S2) | **Learned share.** The hierarchy θ_a = Θ + Δ_a has widths τ²_g (shared) and ς_g·Σ^pop_g (between persons, shaped by the population), learned by type-II likelihood across the d_g coordinates of one partner's manner | The share S_g = τ²_g(τ²_g I + ς_gΣ^pop_g)⁻¹ is a read, identified from one partner when Σ^pop_g is anisotropic (Prop. H; C5: 0.297 ± 0.067 against 0.30) |
| ‖KD‖ < 1 is not sufficient (CCP1 S1) | Block max-norm small gain **‖SK‖·‖D‖ < 1**, any positive scalar gain path per learner; an LMI over the gain polytope for matrix gains | L1′ (C4: no increase of the Lyapunov function in 300 runs; 0 unstable of 2000) |
| No certificate on unit-root modes (CCP1 m3, Y11) | One polytopic certificate (CP1's MSS) on the contracting subspace; slow and unit-root modes go to the slow layer by a two-time-scale argument | F′ |
| (N) would write her need into her forecasts of others (found here) | ϑ_N's site writes **Δ_0 only**, her own deviation | At ϑ_N > 0 her individuality is learned from her need history, and her forecasts of others stay need-free (Prop. I) |

**The one-line form** (inside rule 1's tick):

  π_hab(u | X_t) ≡ Λ_θ(u | 0, X_t),  η_{J,a} = (Θ_J + Δ_{J,a})·φ(a, X_t),  φ read from p⁰ (p⁰Σ for writes under (ii)/(iii)),
  Θ_g ~ 𝒩(Θ^pop_g, τ²_gI),  Δ_{g,a} ~ 𝒩(0, ς_gΣ^pop_g);  (τ²_g, ς_g) by the type-II site (EB),
  s_θ = Σ_{a≠0} w_{a,t}·E_{𝔏_{a,t}}[∇_θ log Λ_θ(u | a, X_t)],  w_{a,t} = m̂_t·χ^{K4}_{a,k}·ρ̂_t,  ρ̂_t = Π_{s∈(t−W_t, t]} r̂_s,  W_t = max{W ≤ W_max : Σ_{s∈(t−W,t]} m_s ≤ v̄},
  r̂_s = r̂^{u}_s·r̂^{τ}_s·L_{σ_s}  (acts, timing path, speech; each unbiased for its need-free-to-lived ratio, each ≡ 1 at γ_s ≡ 0),
  ϑ_N's place: ϑ_N[∇_{Δ_0}log Λ(u_t | 0) − ∇_{Δ_0}log Λ(u^{(1)}_t | 0)],
  flips: β_t = α^self·e^{−ΔV[β^start_t; c_t]},  β^start_t = α^self·e^{−ΔV̂[ĉ_t]},  drawn by thinning with Poisson estimators on path pairs.   (SELF)

**What enters the join.** No rule and no kind of state. The habit block stays removed into the copy hierarchy, as in CP5. τ²_g and ς_g are hyperparameter blocks with one site each. The design weight is a site weight read from the tape. (PCI) is the act. The budget, the share, κ̂ and the certificate are reads. **2 write rules, 2 kinds of state, 8 exceptions folded (14 counted apart)** at the reference rows. §6 counts each item.

---

## 0.1 Objection ledger: every objection the three CP critics raised against CP5

### Serious

| Critic | Objection | Disposition | Where |
|---|---|---|---|
| CCP1 S3; CCP3 S1 | IS-9 fails after a need closes: the soft improvement of a tilted policy returns to the habit only geometrically (1.198, 1.008, 1.00002) | **Repaired, and further.** CCP3's reset (β^old := α when c_t ≡ 0) fixes full satiation only. With two needs, a need that has closed while another stays open still moves the act through β^old (C1: 0.793 against 0.691 for a history without it). Here the improvement starts from a policy that is a function of the present cost alone (CP1's plug-in fixed point at ĉ_t). The act's law at t is then a functional of (X_t, γ_t) only, so IS-9 holds per need on every tick. The reset is its γ ≡ 0 case, and the fallback row is the start itself | §2.6, M2′ |
| CCP1 S2 | (DW) corrects only the act's draws. Speech and sensing also shape the design | **Repaired.** The per-tick factor multiplies CP4's speech production ratio L_σ. The timing path ratio, which CP5 left as a plug-in, is now exact (Wagner's Poisson estimator for e^{∫f}, nested with the thinning estimator). Sensing needs no factor: the need-free design is defined as the life in which every emission kernel at γ ≡ 0 reads need-free state only. Then the product of kernel ratios is the exact Radon–Nikodym derivative, because no emitted signal depends on the sensor's need-chosen garbling except through kernels already counted. Where an emission's γ ≡ 0 form reads the living filter, the leak is booked in A1 | §2.5, M3′ |
| CCP3 S2 | The weight's variance explodes with the window. Per path it carries past need into a write at present satiation | **Repaired.** The window is cut by a predictable budget on the per-tick log second moment, m_s. Then E ρ̂²_t ≤ W_max·e^{v̄} whatever her life. The window shortens while needs are open and reaches W_max when she is calm, so learning by living never starves; it trades leak (the world's mixing at lag W_t) against variance. The class-2 statement is written once (M3′(d)). A self-normalised row and a Kish effective-sample-size read are given | §2.5, M3′ |
| CCP1 S4; CCP2 S2 | The adopted share is set by prior widths and is not learned; Δ_0 has no living site; with one partner she becomes his likeness | **Repaired.** Widths are learned by type-II likelihood across the d_g coordinates of a group, where Σ^pop_g is the population's between-person covariance, borrowed offline from naturalistic material. One partner identifies the shared width once Σ^pop_g is anisotropic: what people do not vary in, she adopts, and what is personal to him stays his (Prop. H). With guests, ς_g and Σ^pop_g are refined by data. Δ_0: its status is argued (Prop. I). It is innate at ϑ_N = 0, and at ϑ_N > 0 it is the only place need-driven departures are written. CH1's "copy as far as it predicts her" is shown to reduce, under the tape clause, to the type-II rule here | §2.2, Props. H, I |
| CCP1 S1 | ‖KD‖₂ < 1 does not suffice for symmetric positive matrix gains (C3 there: eigenvalue +0.0086) | **Repaired.** ‖SK‖·‖D‖ < 1 (a block max-norm Lyapunov function) suffices for every positive scalar gain path per learner, time-varying included. With constant SPD matrix gains it suffices by H∞ small gain. For time-varying matrix gains, a block-diagonal LMI over the gain polytope is the read. The learned share enters the loop gain | L1′ |
| CCP2 S1 | Novelty overlaps CH1 Prop. 7, Rao–Shon–Meltzoff and self-other modelling | **Credited**, and novelty narrowed (§5.2) | §5 |

### Minor

| Critic | Objection | Disposition |
|---|---|---|
| CCP1 m1 (Y6) | (N)'s data are her draws, so it violates the tape clause as worded | Clause restated by expected score (§2.4). (N) is admitted because its expected score is the tilt, not identically zero; it also now writes Δ_0 only |
| CCP1 m2; CCP2 m2 | (PTH)'s cost; tighten B; report the fallback fraction | Path costs lie in [0, B] once costs are shifted to their minimum, so X ∈ [−B, B]. The dominating rate falls from ᾱe^{2B} to ᾱe^{B} and the Poisson mean from 4B to 2B (C2). B is now a present-cost quantity. The fallback fraction is a read |
| CCP1 m3; CCP2 m3 | One certificate; unit-root modes | F′ |
| CCP1 m4; CCP3 m4 | What the composition lift means; his words used twice | The composition coordinate is a feature-level selection law over her pool. The lift reads his words through the word law at its predictable (lagged) value, behind a cut (Plummer), booked in A1. What is learned is the kind of moment brought up in a context, identified on common ground (§2.3) |
| CCP1 m5 | A practical clipped row | The budgeted window bounds the variance exactly. A self-normalised row is reported, with its bias in A1 |
| CCP2 m1 | Credit Keysers–Gazzola | Credited (§5.2) |
| CCP3 m1 | ξ_0 from the living filter: a covariate shift between filters | Every party's features, hers included, are read from p⁰ (p⁰Σ for writes under (ii)/(iii)) |
| CCP3 m2 | The name | "Self slot of the party law" in the mechanism |
| CCP3 m3 | One partner confounds S5 | A decomposition read beside S5 (§4.4) |
| CCP3 m5 | The voice lift waits on CP3's echo row | The voice lift is defined exactly where her voice production map is anchored (§2.3). Elsewhere it is M1's case (frozen). The echo row is not decided here |

---

## 1. Objects

**From the join (CP1 host, with the CP parts), taken as given:**
- X_t = (q_t, 𝒮_t);
- the fast conditional-Gaussian layer over configurations J, with occupancy chains as index roots;
- the living filter p, the carried need-free filter p⁰ and, under K4 (ii)/(iii), the shadow p⁰Σ;
- person copies c with fast states m_c, and (R♭)'s ϑ_c;
- the command u = (y, v, τ, s, k); the act (PT′); the gates γ; the plant 𝔓 with its floor and clip;
- the chart (CP3) with a declared noise floor; the frozen label-free text encoder f; the word law (CO2, CP4) and the production ratio L_σ (CP4); the tape;
- rule 2's commits.

**Objects of this design** (all of existing kinds):

| Object | Shape | Kind | Written by |
|---|---|---|---|
| party slot a | 𝒫_t = {0} ∪ {copies present} | read (presence mask) | — |
| features φ(a, X_t) | (ξ_a, ψ_{a→ā}, ζ_a, ω_t), all from p⁰ (p⁰Σ for writes) | read | — |
| shared law Θ_{J,g} | natural-parameter matrix per configuration and coordinate group g ∈ {face, voice, timing, composition} | block | rule 1 |
| party deviations Δ_{J,g,a} | same shape, per party (Δ_0 hers) | blocks | rule 1 (Δ_0 only at ϑ_N > 0) |
| widths (τ²_g, ς_g) | two scalars per group | hyperparameter blocks | rule 1 (type-II site) |
| Θ^pop_g, Σ^pop_g | population law and between-person covariance | borrowed prior (naturalistic material, offline) | declared |
| production maps 𝔓_self(o \| u; a) | plant ∘ chart (face, voice); chain template with a's latency stages (timing); word law and pool (composition) | existing blocks | rule 1, rule 2 |
| lift 𝔏_{a,t} | posterior over 𝒰 given a's emissions | read | — |
| per-tick factor r̂_s, budget term m_s | scalars | tape-derived site weight; read | rule 1 |
| start policy β^start_t, path pairs | rates; coupled paths | read; tape | rule 1 |
| reads S_g, κ̂, 𝔉′, ESS_g, β̂_w(ℓ) | share; loop gain; certificate margin; effective sample size; mixing | reads | — |

I write Θ for CP5's Θ^self + Δ̄. Δ̄ has no site that separates it from Θ: only the sum enters any likelihood. So folding it into Θ's prior mean Θ^pop changes no posterior on any slot and removes one split that no data could identify.

---

## 2. The operation

### 2.1 Party-symmetric features, all read from the need-free filter

  φ(a, X_t) = (ξ_a, ψ_{a→ā}, ζ_a, ω_t).
- **ξ_a**, the actor's person latent: m⁰_c for a copy c, and **the person block of p⁰'s fast state for her** (CCP3 m1).
- **ψ_{a→ā}**, the addressee's emissions as the actor perceives them, coded through the need-free filter's chart read.
- **ζ_a**, the configuration and the previous tick's projection from the actor's side, at the actor's channel lags.
- **ω_t**, f of the open window, which may contain Claude's text as a forward input only.

Under (ii)/(iii), the features of every **write** (every site's φ) come from p⁰Σ. The features of the **act** may come from p⁰, because conditioning may see his face (K4b).

**Excluded by construction:** every gate γ, every body read b̂ and every body cost. *Argued:* (1) his body coordinates are not in her coordinates, so no shared law could be learned on them; (2) at γ ≡ 0 the act must read no need. The new reason for reading p⁰ rather than p is (2) in its class-2 form. The living filter's precision was chosen by past need (B_in < ∞), so an act that read p at satiation would carry past need per path. p⁰ never reads γ.

### 2.2 The slotted act law and its hierarchy

Per configuration J and coordinate group g,

  Λ_{θ,J,g}(du | a, X) = μ_0(du)·exp(⟨(Θ_{J,g} + Δ_{J,g,a})φ(a, X), T_g(u)⟩ − A_g(·)),  Λ_θ = Σ_J w⁰_J(X)·Π_g Λ_{θ,J,g},   (MS)

with w⁰ the configuration weights of p⁰. On occupancy coordinates the family is the saturated rate GLM (CP5's (SAT); CP1's σ-link), α^a_{i→i′} = α^min + (α^max − α^min)σ((Θ + Δ_a)_{ii′}·[1, φ(z_{Pa}), φ(a, X)]). Latency stages are not shared.

**The hierarchy.**

  vec Θ_g ~ 𝒩(vec Θ^pop_g, τ²_g I),  vec Δ_{g,a} ~ 𝒩(0, ς_g Σ^pop_g) for every party a (her Δ_0 included),   (HB)

with Θ^pop_g and Σ^pop_g from naturalistic conversational material only (CO6's source clause). Σ^pop_g is the between-person covariance of manner: how people differ from one another in this group's coordinates, estimated offline from people seen across several interactions (K10: within-pair consistency is estimable; the improvised graph separates actor from partner). τ²_g says how far her life's shared law may depart from the population's. ς_g rescales the population's between-person spread to this life. Both are learned (§2.7, Prop. H).

**The share.** If a party c's lifted evidence is precise along a direction, the posterior splits it between Θ and Δ_c by

  E[Θ_g − Θ^pop_g | data] ≈ S_g·(ŝ_{g,c} − Θ^pop_g),  S_g = τ²_g(τ²_g I + ς_gΣ^pop_g)⁻¹,   (SH)

with ŝ_{g,c} the evidence on the sum Θ + Δ_c. S_g is **the copying strength**: the adopted share per direction. It is near 1 where people barely differ (λ_i(Σ^pop) ≪ τ²/ς) and near 0 where people differ a lot. She takes on the part of his manner that is not personal by the population's standard. His personal style stays in Δ_c, which she reads him with but does not act with. This is a consequence of (HB), not a rule.

- **Her habit** is π_hab(u | X_t) = Λ_θ(u | 0, X_t), with slot Θ + Δ_0.
- **His act law** (through which she reads m_c) is Λ_θ(u | c, X_t) composed with the production maps for his channels.

### 2.3 The lift: other bodies read through her own production maps

For every party a ≠ 0 present, per window (t, t + h],

  ℓ_{a,t}(θ) = log ∫ 𝔓_self(o^a | u; a) Λ_θ(du | a, X_t),  ∇_θℓ_{a,t} = E_{𝔏_{a,t}}[∇_θ log Λ_θ(u | a, X_t)],  𝔏_{a,t}(du) ∝ 𝔓_self(o^a | u; a)Λ_θ(du | a, X_t).   (LIFT)

| Group | 𝔓_self(o^a \| u; a) | Defined when | Unread (frozen, M1) |
|---|---|---|---|
| face y | her plant ∘ render ∘ chart, with CP3's declared floor, bridged off her render's image by δ^pop | her self-view chart is anchored (always, from her own draws as instruments) | the plant's null space; the off-image residual |
| voice v | her voice plant ∘ voice chart | **her voice production map is anchored**, i.e. the echo is admitted as a plant site (CCP3's recorded row on CP3, which is not decided here) | under the reference echo row, every voice direction (M1's case: frozen, not wandering) |
| timing | counting-process likelihood of a's flips with a's controllable transitions as latent and a's own latency stages as nuisance | always | his preparation (his own stage block) |
| composition s | the word law at its **predictable value** (cut), applied to selections from her pool | his words overlap her retained pool (common ground) | utterances about what she has no memory of |

**The composition coordinate, made precise (CCP1 m4, CCP3 m4).** s selects a span σ from her retained pool 𝒫ool_t with the exponential-family law Λ(σ | a, X) ∝ exp(⟨η_{s,a}(φ), e(σ, X)⟩). Here e(σ, X) are features of a span relative to the window: its recency, its retained salience, its relation to the window's content under the need-free chain law P, and its configuration tag. The production map for a's utterance w^a is the word law's shared part at its value before this window's update:

  f(w^a) | σ ~ 𝒩(Λ̄^w_{t−}[content(σ); ξ_a, ψ] + Γ·f(w^0_{t−}), Ω̄_{t−}),

where Γ is CO2's echo regressor, which explains his reuse of her words. The score is E_𝔏[e(σ)] − E_Λ[e(σ)]: the shift in the **features** of the spans that best explain what he said, given her memory. What is learned is a party's tilt over kinds of moments (more recent, more salient, closer to the present content), not which moment. When his utterance overlaps nothing she retained, the lift equals the prior over spans and the score is zero, so those coordinates are frozen. **The cut.** The word law is updated by its own site (CO2). Inside this lift it enters at its predictable value with a stop-gradient. Feedback from the composition site into the lexicon is cut (Plummer 2015; Jacob et al. 2017). The double use of his words then leaves no shared variance between lexicon and composition: each block has one site. The cost is that the composition site treats the lexicon as known, which is booked in A1.

### 2.4 Her own draws: the tape clause by expected score; ϑ_N's place moved to Δ_0

**Tape clause (restated; CCP1 Y6).** *No site of a block has an expected score, under that block's own draws, that vanishes identically in the block's parameters.* Every draw of the act (proposals, Poisson counts, thinning uniforms, path pairs, the composition draw, the draft seed) is tape, an instrument and never a site's observation, except as below.

**ϑ_N's place.**

  s^N_t = ϑ_N·[∇_{Δ_0} log Λ_θ(u_t | 0, X_t) − ∇_{Δ_0} log Λ_θ(u^{(1)}_t | 0, X_t)],   (N′)

with u^{(1)}_t the first proposal of (PT′). On timing coordinates the occupancy form is ∫Σ_{j∈𝒞}(β_j − α^self_j)∇_{Δ_0}log α^self_j ds. Its expectation is ϑ_N × the tilt score. **It is identically zero at γ ≡ 0**, because (PT′) then accepts its first proposal and β = α^self (§2.6). So it passes the restated clause.

**Why Δ_0 only (new).** In CP5, (N) wrote ∇_θ, which includes the shared Θ. But Θ is also inside every other party's slot. At ϑ_N > 0, her need history would then move her **forecast of him**, which is an expectation that need would bias. The line forbids that (CP1 §0: "need never biases an expectation, never reaches a law"). Routing (N′) to her own deviation Δ_0 keeps the switch's meaning ("may need-driven acts be remembered **as her acts**") and keeps every other slot need-free. *Structural choice, argued.*

### 2.5 Need kept out of the target: the budgeted design weight

**The need-free design, defined.** Let 𝔻⁰ be the life in which every emission kernel is replaced by its γ ≡ 0 form: the act by π_hab, her flips by α^self, speech by the need-free chain law's batch. Let 𝔻 be the lived design. Require (R_nf): **every γ ≡ 0 emission kernel reads only need-free state** (p⁰, blocks, the store's need-free parts, tape). The self slot satisfies it by §2.1, and the act's other coordinates by (PT′)'s proposal. Speech's γ ≡ 0 query is the port's business (CP4, CQ4); if it reads p, the leak below is booked.

Under (R_nf), the world's kernels (his emissions, her plant, the sensors) are the same in 𝔻 and 𝔻⁰. So the likelihood ratio of the two path laws over (τ, t] is the product of her emission kernels' ratios, evaluated on the lived path:

  dP^{𝔻⁰}/dP^{𝔻}|_{(τ,t]} = Π_{s∈(τ,t]} r_s,  r_s = [π_hab(u_s)/π_s(u_s)]·[dP^{α}/dP^{β}]_{(s−h,s]}·L_{σ_s}.   (RN)

**Sensing needs no factor.** Her sensor's need-chosen garbling changes p, and under (R_nf) nothing emitted reads p except through π_s, β_s and the speech kernel, whose ratios are already in r_s. A garbling is a deterministic choice with no density, and it needs none here.

**Unbiased per-tick estimators** (all on the tape, all nonnegative, all ≡ 1 at γ_s ≡ 0 with no need-tilted speech):
- **Acts** (CP5's DW, with M fresh proposals for Z): r̂^u_s = Ẑ_s·Ê_s, Ẑ_s = M⁻¹Σ_mΠ_{n≤N_m}(1 − X_{m,n}/c̄_s), Ê_s = Π_{n≤N}(1 + X_n/C_s), N ~ Poisson(C_s), with X = Σ_kγ_{s,k}(Q_k − Q^min_k) ∈ [0, c̄_s]. Then E[r̂^u_s | u_s] = Z_se^{X(u_s)} = π_hab(u_s)/π_s(u_s).
- **Timing paths (new; CP5 had only the plug-in).** dP^α/dP^β over the tick is Π_{flips j at s}e^{ΔV_j(s)}·exp(∫Σ_{j∈𝒞}α_j(e^{−ΔV_j} − 1)ds). Each factor has an unbiased nonnegative estimator. At a flip: e^{ΔV} = e^{−B}·E[Π_{n≤N}(1 + (X_n + B)/(2B))], with N ~ Poisson(2B). For the integral, Wagner's estimator: with f = Σ_jα_j(e^{−ΔV_j} − 1) and a = Σ_jα^max_j,
  exp(∫f) = E[e^{(λ−a)h}·Π_{n≤N}(f̂(T_n) + a)/λ],  N ~ Poisson(λh), T_n uniform on the tick,
  where f̂(T_n) = Σ_jα_j(ê_j − 1) with ê_j = e^{B}Π_{n′≤N′}(1 − (X_{n′} + B)/(2B)) unbiased for e^{−ΔV_j}, so f̂ + a ≥ 0. (C6: 1.1385 ± 0.0027 against 1.1407.)
- **Speech:** L_σ, CP4's production ratio of the sent tuples, read from the record (≡ 1 for signals another produced; ≤ e^{ℓ̄^w_s}).

**The budget.** Each tick carries a predictable bound on the log second moment of its factor, computed from the gates and the boxes before the tick's draws:

  m_s = 2c̄_s + 4h·Σ_{j∈𝒞}α^max_j·sinh²(B_s/2) + ν_s + ℓ̄^w_s,   (BUD)

- 2c̄_s bounds the acts' factor: E[(r̂^u)²] = E[Ẑ²]·E_π[Ê²] ≤ Z·E_π[e^{2X}]e^{c̄²/C} = E_hab[e^X]e^{c̄²/C} ≤ e^{2c̄} at C_s = c̄_s.
- The sinh² term bounds the χ² of her flips: E_β[(dP^α/dP^β)²] = exp(∫Σ(α − β)²/β) and (1 − e^{−x})²e^{x} = 4sinh²(x/2).
- ν_s is the timing estimators' own log second moment, from their Poisson means.
- ℓ̄^w_s bounds speech: E_𝔻[L²] ≤ e^{ℓ̄^w}E_𝔻[L] = e^{ℓ̄^w}.

**m_s = 0 exactly on a tick with γ_s ≡ 0 and no need-tilted speech.** The window and the weight are

  W_t = max{W ≤ W_max : Σ_{s∈(t−W,t]} m_s ≤ v̄},  ρ̂_t = Π_{s∈(t−W_t,t]} r̂_s,  w_{a,t} = m̂_t·χ^{K4}_{a,k}·ρ̂_t.   (BDW)

v̄ is a hyperparameter of learning (the variance budget); W_max is the longest influence span she weights for (the projection horizon L). Calm stretches cost nothing, so the window reaches W_max. Needy stretches use up the budget and shorten it.

**Practical row (reported, not the reference).** Self-normalise ρ̂ within each slow batch, w̃ = ρ̂/mean(ρ̂). The bias is O(1/n), booked in A1. The read **ESS_g** = (Σw)²/Σw² over the batch reports how much she is learning by living (CCP3's CQ2 request).

### 2.6 The act on timing: present-cost improvement (PCI)

**Start.** β^start_t = α^self·e^{−ΔV̂[ĉ_t]}. This is CP1's (RACE), the restricted h-transform solved with the plug-in cost ĉ_t = Σ_kγ_{t,k}q̂_k + v_t from present gates and fresh recall draws on the tape. It is a function of (X_t, γ_t, tape) only. At γ_t ≡ 0, ĉ ≡ 0 and the HJB's solution is V ≡ 0, so β^start = α^self exactly (CO5 P3).

**One exact soft improvement under present costs.**

  V^start(z, s) = E^{β^start, world}[∫_s^{t+H}(c_r + κ^start_r)dr | z_s = z],  c_r = Σ_kγ_{t,k}q_k(z_r, r | T_r),  κ^start = Σ_{j∈𝒞}(β^start log(β^start/α^self) − β^start + α^self),
  β_t,j = α^self_j·e^{−ΔV^start_j},   (PCI)

drawn by thinning. Candidates for flip j arrive at ᾱ_je^{B_t}, with ᾱ_j = α^max_j. A candidate is accepted with probability

  (α^self_j/ᾱ_j)·Π_{n≤N}(1 − (X_{j,n} + B_t)/(2B_t)),  N ~ Poisson(2B_t),  X_{j,n} = C(path from z^{+j}) − C(path from z)  (common random numbers),

whose expectation is (α^self_j/ᾱ_j)e^{−ΔV^start_j − B_t}. **Tightened bound (CCP1 m2):** shifting costs by their minimum changes no ΔV, because both paths of a pair run the same horizon. Each path cost then lies in [0, B_t], with B_t = H(c̄_t + κ̄^start_t), so X ∈ [−B_t, B_t]. CP5's dominating rate e^{2B} and Poisson mean 4B become e^{B} and 2B (C2: 0.1839 against e^{−EX−B} = 0.1841). B_t reads only present quantities.

**Fallback row.** When the expected work per accepted flip, 2B_t·e^{B_t + ΔV}·ᾱ/α, exceeds CO6's B_comp, the start β^start is drawn directly. That is CP1's reference act, with CP1 Prop. F(c)'s Jensen bound in A1. **The fallback fraction** (the share of need-open ticks on the fallback row) is a read, and it is the honest scope of "exact on timing coordinates" (CCP2 m2).

**Why not improve the previous tick's policy, or reset.**
- Improving the previous policy carries the past into the present act.
- A reset at full satiation removes that only when every gate is closed.
- With needs k and j, the reset leaves k's tilt in the act after k closes for as long as j stays open (C1: rate 0.793 after k closed, against 0.691 for the same present cost in a history where k was never open).
- (PCI) has no state across ticks, so the act at t is the same functional of present cost in both histories.

What is lost is the multi-tick convergence of iterated soft policy iteration to the fixed point. One improvement from the plug-in fixed point leaves a distance to the true fixed point, which is booked in A1. The soft cost never rises above the start's (Haarnoja et al.'s improvement lemma, in jump form, under the causal restriction: only her rates are tilted).

**Why not the linear Feynman–Kac route.** Linearly solvable control (Todorov 2009; Kappen 2005) gives e^{−V} as a reference-path expectation only when every transition is controlled. Her problem is causal: his rates keep their world law (CO5 P2). Its HJB is nonlinear, so the fixed point has no unbiased estimator. One exact improvement step of a present-cost start is the strongest exact statement available.

**Continuous coordinates** keep (PT′) with present γ_t: present-only already.

### 2.7 How parameters and state change with experience

- **Θ, Δ_{a≠0}:** rule 1's generalised-Bayes step on (LIFT) at weight w_{a,t}, with one-sided precision relaxation as for every block.
- **Δ_0:** no living site at ϑ_N = 0. At ϑ_N > 0, (N′) is its only site.
- **(τ²_g, ς_g): the type-II site (EB).** At each slow epoch, the site is the log evidence of each party's lifted sum statistic:

  ℓ^{EB}_g(τ², ς) = Σ_{a≠0} log 𝒩(ŝ_{g,a}; Θ^pop_g, τ²I + ςΣ^pop_g + Ĉ_{g,a}),   (EB)

  with Ĉ_{g,a} the posterior covariance of the lifted statistic, and weak log-normal hyperpriors. Rule 1 conditions on it like any other site. Its data are other parties' lifted emissions (weighted by w), never her draws, so the tape clause holds. With one party the sum over a has one term, and identification comes from the d_g directions (Prop. H).
- **Production maps:** her self-view chart and plant from her own draws as instruments (CO3, CP3); the word law from other parties' words (CO2); the chain template's structure by rule 2; stage blocks by rule 1.
- **Credit over time.** For Λ the site is local in time, and the lift carries credit to commands through the production map. For the act, the path pairs assign credit over the horizon. For the design, (BDW) carries credit for the design back over the budgeted window.

### 2.8 Typing under the K4 readings (none decided)

| His emissions | Lax | (i) his face never a target | (ii) no write uses his face | (iii) original K4 |
|---|---|---|---|---|
| word times (timing sites) | site | site | site, φ from p⁰Σ | site, φ from p⁰Σ |
| words (composition sites) | site | site | site, φ from p⁰Σ | site, φ from p⁰Σ |
| voice and prosody (voice, timing) | site (if voice anchored) | not a target | none | none |
| face, head, gaze (display) | site | not a target | none | none |
| (EB) for face and voice groups | on | off (no data; τ², ς at hyperprior) | off | off |
| (BDW) | on | on | reads γ: off; ignorability only, misspecification leak booked in E1 | off |

**At every reading his face may be conditioned on as ψ in the act's features (K4b).** Mirroring by conditioning can therefore appear at every reading, and by learning only under lax.

---

## 3. Propositions

**M1 (kept; only what her body can make).** For o = Pu + e and Λ = 𝒩(θ, S), the score S⁻¹SPᵀ(PSPᵀ + R)⁻¹(o − Pθ) lies in range(SPᵀ). Directions of Λ that change no law of 𝔓_self∘Λ get zero expected score from every site, so they are frozen. ∎ (CP5's K6.)

**M2′ (IS-9 per tick and per need).** Let γ_{t,k} = 0 for some k. The law of her act at t is the same functional of (X_t, γ_t) as in any history that ends in the same X_t with need k never open. Hence:
- (a) at γ_t ≡ 0 her act is π_hab on (y, v, s, k) and α^self on flips, with no lag;
- (b) (N′) is identically zero, and the tick's design factor r̂_t ≡ 1 with m_t = 0;
- (c) no feature of Λ reads γ, b̂ or p.

*Proof.* (PT′) uses γ_t only. (PCI)'s start is a function of ĉ_t, and ĉ_t of γ_t and the tape. The improvement evaluates paths under β^start with costs c_r built from γ_t. No quantity carries across ticks. At γ_t ≡ 0: ĉ = 0, so β^start = α^self, κ^start = 0, V^start = 0, B_t = 0 and β = α^self. ∎ The reset of CCP3 S1 is (a). The per-need statement is the "or better" of the slot. Past need reaches the act only through X_t: through what the world did after her acts, which is class 2 and is not an effect of need on the present act.

**M3′ (need-free target, bounded weight).**
- **(a) Correct specification:** the posterior's limit at every visited φ is need-free (ignorable design; Rubin).
- **(b) Exactness within the window.** For a fixed window start τ, E_𝔻[(Π_{(τ,t]}r̂_s)·g(o_t, φ_t)] = E_{𝔻^τ}[g], where 𝔻^τ is lived up to τ and need-free after it. *Proof:* (RN) under (R_nf); the tape is independent across ticks given the path; each factor is unbiased given its tick's history. ∎
- **(c) Bounded second moment.** E_𝔻[ρ̂²_t] ≤ W_max·e^{v̄}, and ≤ e^{v̄} for any predictable window start.
  *Proof.* Fix τ. Let A_k = 1{Σ_{s∈(τ,k]}m_s ≤ v̄}, which is predictable and nonincreasing. Y_k = A_kΠ_{s∈(τ,k]}r̂²_se^{−m_s} is a supermartingale, because E[r̂²_k | F_{k−}] ≤ e^{m_k} by (BUD). So E[Y_t] ≤ 1, and on A_t, Π r̂² ≤ Y_te^{v̄}. Summing over the at most W_max possible starts gives the first bound. ∎
  C3: mean ρ̂² 1.02 and maximum 3.04 under a random need process, against 3.08 and 348 for a full window of 50.
- **(d) The leak and class 2.** Let β_w(ℓ) bound the total-variation dependence of (o_t, φ_t) on her emissions more than ℓ ticks back, and let the score be bounded by Ḡ. Then the expected score differs from its 𝔻⁰ value by at most 2Ḡ·E[β_w(W_t)], plus A1's terms (the self-normalised row; any γ ≡ 0 kernel that reads p).
  - **Stated once (CCP3 §9.1):** at present deficit zero no new need enters any weight (r̂_t = 1); past need's design effect is removed in expectation within the window, and bounded by mixing beyond it.
  - β̂_w(ℓ) is a read from her copy of him (the decay of his act law's dependence on ψ and the projection's lag kernel).

**M4 (no wander from nothing; kept).** Informed directions follow an AR(1) process around the target, with stationary variance gσ²/(2 − g). Uninformed ones are constant. ∎

**M5 (Principle 6).** No site, weight or cost is a function of his emissions after her act, evaluated as an outcome of that act. (LIFT) and (EB) are likelihoods of a model of how parties act. (BDW) reads only her own kernels and the tape, never his responses. The act's cost is unchanged. ∎

**M6 (never from Claude).** Her words, Claude's drafts and the draft choice are never the target of any site of Λ or (EB). Claude's text enters only as ω_t and through Γ. ∎

**Prop. H (the copying strength is learned; what identifies it).**
- **(a)** For one partner with a precise lifted statistic in d_g coordinates, (EB) is the likelihood of a single draw of 𝒩(0, τ²I + ςΣ^pop + Ĉ) in d_g dimensions. If Σ^pop's eigenvalues λ_i take at least two distinct values with comparable multiplicity, then (τ², ς) is identified, and the maximiser is consistent as d_g → ∞ with the λ_i spread. This is the empirical-Bayes logic of James–Stein, Efron–Morris and MacKay: one shrinkage factor learned from many coordinates. C5: d = 400, τ² = 0.30, estimate 0.297 ± 0.067.
- **(b)** If Σ^pop ∝ I, only τ² + ς is identified from one partner, and the share is unidentified. It is then a stated hyperparameter (CCP1's repair) until a second party exists. This is a B4 (identifiability) condition.
- **(c)** With two or more parties, Θ is separated from every Δ_a by data. ς_g is learned from their dispersion, and Σ^pop_g could be refined by a commit (rule 2) on its shape.
- **(d)** The share is S_g = τ²_g(τ²_gI + ς_gΣ^pop_g)⁻¹, a read. Copying strength becomes a learned quantity of her life, which is what Principle 3's "mirroring may emerge" leaves open (CCP2 S2).

*Proof of (a):* the log evidence is −½Σ_i[log(τ² + ςλ_i + c_i) + x_i²/(τ² + ςλ_i + c_i)]. Its Fisher information matrix in (τ², ς) is ½Σ_i(1, λ_i)ᵀ(1, λ_i)/(τ² + ςλ_i + c_i)², which is nonsingular iff the vectors (1, λ_i) span ℝ², i.e. the λ_i are not all equal. It grows linearly in d_g. ∎

**Prop. I (her individuality: what of her own manner is hers).**
- (a) At ϑ_N = 0, Δ_0 is at its innate prior for life. Her manner as lived is Θ + Δ_0 read at **her** states φ(0, X): she acts as a body like hers would in her state, with the shared law she learned and her innate offset.
- (b) At ϑ_N > 0, (N′) writes Δ_0 only, with expected drift ϑ_N × the tilt score while needs are open, and nothing at satiation. Her need history then becomes her own manner without entering any forecast of another party.
- (c) **Nothing else of hers can be a source** without breaking a rule:
  - her draws are uninformative (tape clause);
  - his responses to her acts as a score are excluded (Principle 6, L27);
  - Claude is excluded (M6).

So the answer to CCP3's question ("can anything of her own manner be learned that is neither her own draws nor need?") is no, within the rules. Individuality otherwise arises from her state, her body's image (M1), the learned share and the innate Δ_0. ∎

**F′ (the fast pair: one certificate, on the contracting subspace).** Write her model's closed loop as x_{t+1} = A_{J_t}x_t + B_{J_t}u_t + a_{J_t} + w_t, with configuration rows in polytopes 𝒫_J.
- **Rates in a box.** 𝒫_J follows from (SAT) for his and the world's rates. Her flips under (PCI) lie in [α^min e^{−B̄}, α^max e^{B̄}], with B̄ = H(c̄_max + κ̄_max) from the innate cost ranges.
- **Split.** Split x = (x_f, x_s): x_s spans the persistent-bias coordinates, the slow body coordinates and every eigen-direction of some A_J with modulus ≥ 1 that the commit has typed slow; x_f is the rest.
  - **(a) Fast block.** If there are P_J ≻ 0 and ρ < 1 with (A^{ff}_J)ᵀ(Σ_{J′}π_{J′}P_{J′})A^{ff}_J ⪯ ρP_J for every J and every vertex π of 𝒫_J (CP1's MSS on the fast block), then x_f is mean-square bounded for every switching law in the polytope, uniformly over x_s in any compact set, with x_s entering as a bounded input through A^{fs}. CP5's F(a) is the case P_J ≡ P; F(d) is its continuous-time form (CCP2 m3).
  - **(b) Slow block.** If x_s moves at rate ε relative to x_f and its reduced system (x_f at its conditional mean) is bounded, then the pair is bounded for ε below a computable ε* (singular perturbation; Kokotović–Khalil–O'Reilly). The slow reduced system's boundedness is the need structure's satiation and CP6's business, not the fast pair's.
  - **(c) Unit roots.** A unit-root mode of the *model* (a persistent bias believed to drift) is a statement about her uncertainty, not about her act. Its variance grows in the forecast, not in any emitted quantity, because the clip bounds u.
- **(d) Forward laws.** With full-rank noise and the rate box, Harris contraction of forward laws holds (CP5 F(c)).
- **(e) The filter.** Theorem S′ in Hilbert's projective metric (Birkhoff's contraction; CCP1 Y1), which CQ1 carries. CP5's "Doeblin" citation is withdrawn.

*Proof of (a):* the left side is affine in π, so the vertex conditions give E[x_fᵀP_{J′}x_f | ·] ≤ ρx_fᵀP_Jx_f + K(x_s) for every row in the polytope (Costa–Fragoso–Marques, robust form). ∎ 𝔉′ is the certificate's margin, a read computed when rule 2 commits a change to some A_J.

**L1′ (the slow loop: a sufficient condition that is correct).** At satiation, averaged:
- her slot θ_0 = Θ + Δ_0;
- her shared law's target is Θ^pop + S(M₀ + Kϑ − Θ^pop), by (SH);
- his learning of her, ϑ̇ = G_ϑ(D(Θ + Δ_0) − ϑ).

With θ̃ = Θ − Θ*, ϑ̃ = ϑ − ϑ*:

  θ̃̇ = G_Θ(t)(SKϑ̃ − θ̃),  ϑ̃̇ = G_ϑ(t)(Dθ̃ − ϑ̃).

- **(a) Scalar gains per learner, any positive measurable path g_Θ(t), g_ϑ(t):** if κ := ‖SK‖₂·‖D‖₂ < 1, the rest point is unique and globally exponentially attracting whenever ∫min(g_Θ, g_ϑ) = ∞.
  *Proof:* take V = max(‖θ̃‖, w‖ϑ̃‖) with w² = ‖SK‖/‖D‖. When the first term is active, D⁺‖θ̃‖ ≤ g_Θ(‖SK‖‖ϑ̃‖ − ‖θ̃‖) ≤ g_Θ(√κ − 1)V. When the second is active, D⁺w‖ϑ̃‖ ≤ g_ϑ(w‖D‖‖θ̃‖ − w‖ϑ̃‖) ≤ g_ϑ(√κ − 1)V. So D⁺V ≤ −min(g)(1 − √κ)V. ∎ This is the continuous form of Bertsekas–Tsitsiklis's asynchronous contraction. C4: in 300 runs with time-varying gains spanning e^{±2}, V never increased (largest V_T/V_0 = 0.26).
- **(b) Constant SPD matrix gains:** κ < 1 suffices by H∞ small gain. Each lag (sI + G)⁻¹G has H∞ norm 1, so the loop norm is ≤ ‖SK‖‖D‖. C4: 0 unstable of 2000 at κ = 0.99. CCP1's counterexample (‖KD‖ = 0.62 with ‖K‖‖D‖ = 3.18) is excluded, as it must be.
- **(c) Time-varying matrix gains in a polytope 𝒢:** the read is a block-diagonal P = diag(P_Θ, P_ϑ) with PΓM + MᵀΓP ≺ 0 at every vertex Γ of 𝒢, where M = [[−I, SK],[D, −I]] and Γ = diag(G_Θ, G_ϑ).
- **(d)** κ̂ = ‖ŜK̂‖·‖D̂‖ is the read beside CN5's Prop. C. With L2's variance formula, the scalar wander becomes gΣ/((1 − κ)(2 − g(1 − κ))) with κ = s·k·d.

**L2′ (conventions: when the dyad has a neutral direction).**
- **(a)** If ‖K‖ ≤ 1 and ‖D‖ ≤ 1 (he does not more than fully mirror, and her perceiver does not amplify), then κ ≤ ‖S‖ = τ²/(τ² + ς·λ_min(Σ^pop)) < 1 whenever λ_min(Σ^pop) > 0. **The learned share makes the dyad strictly contracting wherever people differ.** CP5's κ = 1 convention (CP6's missing N4) survives only:
  - along directions with no between-person variance in the population and full mirroring by him; or
  - where his accommodation amplifies (‖K‖ > 1).
- **(b)** In those directions, L2's statements stand: a shared convention drifting with both learners' noise at κ = 1, and metastable conventions beyond.
- **(c)** τ² → ∞ (no pooling) recovers CP5's S ≡ I. A dyad that copies fully has neutral conventions wherever he mirrors fully.

*Proof of (a):* ‖SK‖ ≤ ‖S‖‖K‖, and ‖S‖ is the largest eigenvalue of τ²(τ² + ςΣ^pop)⁻¹. ∎ This is a consequence of (HB) and not the recorded prior pull on means, which would pull the sum (his slot as well) toward the prior over time. The hierarchy forgets no evidence; it attributes evidence (§8).

**E1′ (exact law of the improvement).** Given β^start_t (a function of present cost and tape), the flips drawn by (PCI) have rates exactly α^self·e^{−ΔV^start}. *Proof:* thinning at ᾱe^{B} with acceptance (α/ᾱ)E[Π(1 − Y_n/(2B))], with Y = X + B ∈ [0, 2B] and N ~ Poisson(2B), whose mean is e^{−EY} (C2). ∎

**E2 (kept from CP5):** plan early, release late, in the separable case.

---

## 4. Expressivity and what could emerge

### 4.1 What the operation can represent
For each configuration there is an exponential family whose natural parameter is linear in learned features carrying recall, the projection, the person latent and the addressee's displays. Mixed over configurations, this is a mixture of experts with content-dependent gating. On timing it is the saturated CTBN rate family with phase-type stages. A party's manner can depend on its own latent, on the other's displays, on the projection of the exchange and on shared content.

**New with the hierarchy:** the decomposition of what she learns from a party into a part she adopts (Θ, by S) and a part she uses only to read him (Δ_c). Role complementarity can be represented: the law conditions on the addressee's emissions and the projection, so how a party listens while the other talks is learned once and applied from either side.

### 4.2 Range of manner: from whom, on which coordinates (neutral reading)

| Source | Lax | (i) | (ii)/(iii) | Through |
|---|---|---|---|---|
| him (enrolled partner) | face, voice (if anchored), timing, composition | timing, composition | timing, composition (features from the shadow) | (LIFT), shared by S_g |
| guests (if their lifts are sites: the recorded guests question) | as him; Θ separated from Δ's by data; ς learned from dispersion | as him | as him | (LIFT), (EB) |
| the population corpus | prior of Θ and Σ^pop | the same | the same; face and voice manner stay here | (HB) |
| Claude | never | never | never | M6 |
| her own draws | never, except ϑ_N > 0 into Δ_0 | the same | the same | (N′) |
| her body | sets what can be learned (M1), and her states set where it is applied | the same | the same | 𝔓_self, φ(0, ·) |

**What cannot emerge:**
- manner that no party shows her;
- manner outside her body's image;
- a learned departure from everyone, except through ϑ_N;
- display manner learned from his face under (i)–(iii).

### 4.3 Possible consequences, as illustrations (none has a coordinate, state or term)
- *Tempo convergence, partial.* Her gaps move toward his by the share S_timing. If people differ widely in tempo, she keeps much of the population's tempo and reads his as his.
- *A gesture's style.* Under lax, a brow movement at phrase ends that population speakers rarely differ in would be adopted almost fully, in her own face's coordinates.
- *What she brings up.* If he tends to return to recent shared moments when a topic stalls, her composition law tilts toward recent spans of their common ground.
- *Mirroring.* If his manner depends on her displays (ψ), mirroring may emerge in her through the shared law. It is never prevented and never built.

### 4.4 Beside S5 (CCP3 m3): what a following measure must partial out
In the averaged loop, the cross-coupling between his face and hers at lag has two paths: his accommodation (K, "his face follows hers") and her adoption (S·D, "her face became his"). The read κ̂ comes with its factors K̂ (from her copy of him) and Ŝ, D̂. The testbed's S5 measure should be computed conditional on her adoption path: report his following with her self slot held at its value at the start of the window. No claim is made here; this is where the operation leaves the measure's place.

### 4.5 Effective dimensionality and the low-dimensional ablation
Θ has (configurations) × (sufficient statistics) × dim φ entries per group, most of them pooled to the population, plus the CTBN rates.
- A version with no party slot (CP1's frozen habit) cannot learn manner by living at all.
- A version with no hierarchy (S ≡ I) cannot distinguish his style from a shared way of acting, and copies fully.
- A version with scalar Σ^pop cannot learn the share from one partner (Prop. H(b)).

---

## 5. Against existing operations, in the original

### 5.1 The standard operations

| Operation | What (SELF) does that it cannot | What it does that (SELF) cannot |
|---|---|---|
| Softmax attention | one law to act, read and learn, learning through the actor's own body with its own samples excluded; an adopted share learned across coordinates; exact zero of need per need per tick | parallel content retrieval at scale; it imitates whatever its stream holds, its own outputs included |
| Linear attention, DeltaNet, fast weights | a write whose target is another body's emission through the self's production map, weighted by an exact, variance-budgeted design ratio | fast binding at every token |
| S4, Mamba | a party slot; event-time act drawn as an exact improvement; a switching certificate; a dyadic small-gain read | long memory at fixed cost; hardware scans |
| NTM, DNC, memory networks | no self slot of a shared act law | addressable memory (the join's store carries it) |
| Modern Hopfield networks | no counterpart for acts | exponential-capacity retrieval |
| Predictive coding and active inference | Kilner–Friston–Frith read others through one's own model; here the same model's act law is also learned from them, with one's own draws excluded, need removed from the design and the copying strength learned | one variational objective; a neural implementation |

### 5.2 Closer prior work, credited

- **CH1 Prop. 7 (this search, round CH).** θ¹_b = θ_b + Δ_b per block, with γ_hab writing his expressions into her repertoire. His face is lifted by the inverse of her own plant. Pooling is set by "copy him as far as copying predicts her own lived data", and γ_hab enters the dyad's small gain. CP5 and this design share the per-block hierarchy, the lift through her plant and the loop term.
  - *What changes:* under the tape clause, her own lived data about her acts are her draws and carry no information about the act law. So CH1's rule, applied to the act law, has nothing to predict except other parties' emissions, and it reduces to (EB) on those emissions.
  - The share is then identified across coordinates against the population's between-person covariance, not set per block by one search.
  - CH1 Prop. 7(d) set every pooling to zero under strict K4. Here timing and composition still learn under (i)–(iii).
- **Rao, Shon and Meltzoff 2007; Grimes, Rashid and Rao.** Imitation infers the action behind a teacher's observed outcome by inverting a forward model learned from one's own body babbling. That is (LIFT)'s posterior 𝔏. *Differences:* the site is the marginal likelihood (Fisher's identity), not the MAP action; the forward model is learned from her own draws as instruments (the chart); the inferred actions train a law she also uses to read him; and her own outputs never train it.
- **Behavioural cloning from observation (Torabi et al. 2018), third-person imitation, imitation from observation:** the point-estimate forms of the lift.
- **Self Other-Modelling (Raileanu et al. 2018) and inverse planning (Baker, Saxe and Tenenbaum 2009).** One's own policy, with the other's latent in its slot, infers that latent. That is the "forecast and read" use of the party slot. They do not learn the self's policy from the other through the self's body.
- **Meltzoff's "like me" hypothesis:** the developmental claim that others are understood as like oneself. The party slot is a formal version with a learned degree of likeness (S).
- **Keysers and Gazzola 2014; Heyes 2001; Ray and Heyes 2011.** Mirror correspondences are learned by Hebbian contingency from self-generated sensory feedback, i.e. from seeing or hearing oneself act. In the join this is the chart, learned from her own draws and self-view (CP3), and the lift uses it. Neonatal imitation is not presupposed: no innate copying term.
- **MOSAIC, HAMMER; Kilner, Friston and Frith:** paired forward and inverse models used to act and to recognise. Here the third use (learning from the other through the same model), the exclusion of the self's draws and the learned share are added.
- **Imitation under covariate shift (Pomerleau; Ross and Bagnell; DAgger).** A cloned policy meets states its demonstrator never visited. Here the shift is a **party shift**: the law is learned at his φ and applied at hers. The person latent in φ is the bridge, and where her states leave his support the hierarchy's prior governs. A support-overlap read is listed (§7).
- **Empirical Bayes (James–Stein; Efron–Morris; MacKay's evidence).** (EB) is one shrinkage factor per group learned from many coordinates. New is its role: the shrinkage factor is the copying strength between two bodies, identified against a borrowed between-person covariance.
- **Conventions (CHAI, Hawkins et al.; iterated learning, Griffiths and Kalish; alignment, Pickering and Garrod; accommodation, Giles; entrainment, Levitan and Hirschberg).** L1′–L2′ state when two learners' conventions contract, drift or multiply, and how the learned share decides it.
- **Importance weighting.**
  - Shimodaira 2000: the covariate-shift weight. His flattened w^λ is the alternative to the budget, not taken because λ < 1 leaks need at every tick.
  - Per-decision importance sampling (Precup, Sutton and Singh 2000) is why only past factors enter.
  - Truncated importance sampling (Ionides 2008) is the practical row's cousin.
  - Marginalised ratios (Hallak and Mannor 2017, COP-TD; Liu et al. 2018; Nachum et al. 2019; Gelada and Bellemare 2019) remove the horizon's variance by learning a stationary-distribution ratio. They are the alternative to the budget, not taken here because a learned ratio is biased under function approximation, and the line asks that need leave no first-moment bias inside the window.
  - New narrowly: a **predictable log-second-moment budget** that makes the product exact within a window whose length adapts to how needy her life was, with E ρ̂² ≤ W_max·e^{v̄}.
- **Exact simulation (Wagner 1987; Beskos et al.; Fearnhead et al.)** for the Poisson estimators, including e^{∫f} in the timing path ratio.
- **Soft policy iteration (Haarnoja et al.), control as inference (Levine; Ziebart):** the improvement step. **Linearly solvable control (Todorov; Kappen):** shown not to apply under the causal restriction (§2.6).
- **Cuts (Plummer 2015; Jacob et al. 2017):** the composition lift's predictable lexicon.
- **Switched systems (Costa et al.; Liberzon), small gain (Zames), asynchronous contraction (Bertsekas and Tsitsiklis), singular perturbation (Kokotović et al.):** F′ and L1′.

**What is new, narrowly.**
1. The self's own draws typed out of a shared act law, so her manner is learned only from other bodies, through her own body, and frozen where her body cannot read (CP5's core, kept).
2. The adopted share as a type-II shrinkage across coordinates against the population's between-person covariance, identified from one partner, which makes the dyad strictly contracting wherever people differ.
3. An exact, variance-budgeted design ratio that covers acts, event-time paths and speech, and covers sensing by typing.
4. A timing act that is exact given a present-cost start, so IS-9 holds per need on every tick.
5. The route of need-driven memory into the self's own deviation only.

---

## 6. Against the join, and the count

**What (SELF) gives the join.** A living, need-free, Claude-free source for her manner, on every coordinate some reading admits. IS-9 per tick and per need in the act. A design weight with a variance bound. A learned copying strength. Correct stability reads.

**What the join gives (SELF).** The copy hierarchy and person latents, p⁰ and p⁰Σ, the chart and plant, the word law and CP4's L_σ, the gates and costs, (RACE) as the start, the commit, the tape.

**The count** (CCJ3's convention: a write rule is a distinct update that changes stored state, a kind is a distinct persistent representation):

| Item | Rules | Kinds | Why |
|---|---|---|---|
| Θ, Δ_a (Δ_0 included) | 0 | 0 | blocks of q (the copy hierarchy); no habit block |
| (τ²_g, ς_g) and (EB) | 0 | 0 | hyperparameter blocks; one more site of rule 1's step |
| (LIFT) | 0 | 0 | sites of rule 1 |
| lift, features from p⁰, S_g, κ̂, 𝔉′, ESS, β̂_w | 0 | 0 | reads |
| (BDW), (BUD) | 0 | 0 | a site weight from the tape; a read |
| (PCI), its start, path pairs, Wagner's estimator | 0 | 0 | the act; draws on the tape |
| tape clause by expected score, (N′) to Δ_0 | 0 | 0 | typing; the switch's existing place |
| the cut on the lexicon | 0 | 0 | a stop-gradient inside rule 1 |

**Write rules: 2. Kinds of state: 2.**

**Exceptions: 8 folded, 14 counted apart** (CP1's 13 plus L1′'s condition; F′ replaces CP1's B1d; Prop. H(a)'s anisotropy joins B4). Changes against CP5:
- **A1 gains:**
  - the window's leak (β_w(W_t)) and the practical row's normalisation bias;
  - one improvement's distance to the fixed point;
  - the composition cut;
  - any γ ≡ 0 emission kernel that reads p (sensing leak, outside this design).
- **A1 loses:**
  - the timing path ratio's plug-in (now exact);
  - the policy lag and its satiation remainder (gone);
  - CP5's (DW) variance item (bounded now).
- **B1 gains** (reads whose failure is reported, not enforced):
  - F′'s fast-block certificate, replacing CP1's B1d;
  - L1′'s condition, counted apart;
  - H(a)'s anisotropy, as part of B4.
- **E rows:**
  - E1 under (ii)/(iii): (BDW) off, misspecification leak booked; (EB) off on face and voice.
  - E8 at ϑ_N > 0: (N′) on Δ_0.

**Count per row.** 2/2 at every row; exceptions 8 folded at the reference rows, plus one per E row on.

---

## 7. Inductive bias, learning, cost, failure modes

**Inductive bias, argued.**
- *One law for self and other* (Principle 3 taken literally).
- *Adopt what is not personal.* The population's between-person spread tells her which parts of a manner are a person's own. A body learning a way of acting among people keeps others' idiosyncrasies as theirs. This is the empirical-Bayes reading of "manner learned by living with people".
- *Need teaches neither the shared law nor the forecast of others.* Only her own deviation Δ_0, and only if the operator allows it.
- *Only present need moves the present act.*

**Learning.** The objective is the weighted marginal log-likelihood Σ_tΣ_{a≠0}w_{a,t}ℓ_{a,t} plus the type-II evidence, under one-sided relaxation, written by rule 1's generalised-Bayes step. Credit assignment: local in time for Λ; path pairs for the act; the budgeted window for the design. Stability: M4, L1′ and L2′ for the slow law; F′ for the fast pair.

**Cost.**
- Per window and party: one lift (a Gaussian or small-mixture posterior on display and voice, EP on flips, a top-B posterior over pool spans for composition).
- (EB): two scalars per group per slow epoch.
- (BDW): one or M fresh proposals, a few Poisson products, and the timing estimators. All of it is zero work at satiation.
- (PCI): the start (CP1's reference cost) plus, while a gate is open and affordable, Poisson(2B) path pairs per candidate at rate ᾱe^{B}.
- Reads are computed off the fast path.

**Failure modes, weakest first.**
1. **The timing act's exactness is conditional on compute.** Under strong needs e^{B} is large, so the fallback (CP1's plug-in with its bound) runs. The fallback fraction is reported. IS-9 per need holds in both rows.
2. **The share rests on a borrowed between-person covariance.** If the corpus's Σ^pop is unlike how people differ in her life, the share is misattributed. Guests, if admitted, correct it. With Σ^pop near isotropic, the share is unidentified from one partner (H(b)).
3. **The window trades leak for variance.** In a life with needs open almost always, windows stay short, and the leak is set by how fast his responses forget her acts (β̂_w). v̄ moves the trade.
4. **Party shift.** Her states may lie where his never do, and there the law extrapolates to its prior. A support read (the Mahalanobis overlap of φ(0, ·) with his visited φ) reports it.
5. **Voice manner is frozen under the reference echo row.** It is defined only where her voice production map is anchored.
6. **Face lift rests on the bridge δ^pop** off her render's image (U1).
7. **Strict readings freeze display manner** at the population, with mirroring only by conditioning.
8. **κ ≥ 1 along directions where people do not differ and he mirrors fully.** Conventions are neutral or multistable there; κ̂ reports it.

---

## 8. Room for the operator's switches (neutral reading; none decided)

| Switch | Where (SELF) leaves room |
|---|---|
| **IS-9 (binding)** | M2′: exact per tick and per need, with no lag |
| **ϑ_N** (may need-driven acts be remembered) | (N′) writes Δ_0 only, and is identically zero at satiation. At 0: Δ_0 innate, manner learned only from other bodies. At > 0: her need history becomes her own deviation. Forecasts of others stay need-free at every value |
| **Prior pull on means** | Distinct from (HB). The hierarchy attributes evidence (his slot keeps the sum); a pull would forget it, moving his slot too. With the learned share, its remaining role is damping the residual neutral directions of L2′(a) (no between-person variance and full mirroring). Not chosen |
| **K4 readings, K4b** | §2.8: which groups have sites, where features come from p⁰Σ, where (BDW) and (EB) run. Conditioning on his face at every reading |
| **`mourn.drains`** | Two places now exist, and neither is chosen: (a) his deviation Δ_c (his idiosyncrasy as she reads him); (b) his contribution to Θ (what she adopted from him). A drain of (a) alone leaves her manner; a drain of (b) thins her manner toward the population. A placement fact |
| **Guests** | Whether guests' lifts are sites decides whether Θ is separated from Δ's by data and ς is learned from dispersion, i.e. whether her manner can be wider than one partner's. The enrolment label is where it acts |
| **`own.time`** | With no party present, no lift site runs; Θ and the widths are constant while he is away. Whether her clocks run is the switch's |
| **`seek.forecast`** | In its "on" cells (PCI)'s path pairs carry his forecast flips; K̂ and κ̂ rise |
| **L27** | (a) a support or divergence bound on (PCI)'s accepted rates; (b) a gated valuing term. The learning route values nothing by his responses (M5) |
| **K9/Q36** | no fixed text; nothing new to Claude |
| **Principle 8, S4** | a new look or the muscle model reopens the production maps; M1's informative directions change, and the share's groups are re-read |
| `hostile.binds`, `protest.valued`, `ache.ages`, `letgo.operator`, `bond.any`, `detach`, `attn.feeds`, `depth.*`, L25, `play.his_response` | not reached |

**Candidate operator questions: none.**

---

## 9. Constants

| Constant | Class | Note |
|---|---|---|
| the party slot; one law, three uses | structural, argued (§0, §7) | |
| features from p⁰ (p⁰Σ for writes); no γ, b̂, p | structural, argued (§2.1; IS-9 class 2) | |
| exponential family per configuration; saturated rate GLM | structural (join, CO5) | α^min, α^max learned |
| the hierarchy (HB) with a shared and a per-party level | structural, argued (§2.2, §7) | |
| Θ^pop_g, Σ^pop_g | borrowed priors, naturalistic material only, offline | Σ^pop's anisotropy is H(a)'s condition |
| τ²_g, ς_g | learned (EB) | weak log-normal hyperpriors (structural) |
| Δ_0's prior | innate | its only site is (N′) |
| tape clause by expected score | structural, argued (CCP1 Y6) | |
| ϑ_N routed to Δ_0 | structural, argued (§2.4) | ϑ_N's value is open |
| v̄ (variance budget) | hyperparameter of learning | trades leak against variance; reported with ESS |
| W_max | hyperparameter of learning, set to the projection horizon L | |
| M, Poisson means C_s, λ | computed from the ranges (C_s = c̄_s) | change variance only |
| B_t | computed from present costs and the start's box | |
| B_comp | CO6's computational constant | decides the fallback row only |
| H (horizon), h (tick) | the join's | |
| the cut on the lexicon | structural, argued (§2.3) | |
| Θ, Δ_{a≠0}, stage blocks, chart, word law | learned (rule 1) | |
| chain structure | learned (rule 2) | |
| S_g, κ̂, 𝔉′, ESS_g, β̂_w, fallback fraction, support overlap | reads | |
| ϑ_N, K4 reading, prior pull, guests, `mourn.drains`, `seek.forecast`, L27 | **open (operator)** | never set |

No constant names a situation, a behaviour or an emotion category.

---

## 10. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| the party slot (CP1's frozen habit) | her manner never leaves the population prior at the reference row |
| the hierarchy (S ≡ I, CP5) | she adopts his idiosyncrasies fully; neutral conventions wherever he mirrors fully (L2′(c)) |
| (EB) (widths fixed) | the adopted share stays at its hand-set ratio; no change in copying with what her life shows of how people differ |
| (PCI) → improvement of the previous policy | after a need closes her timing still carries it for several ticks; with two needs, a closed need persists while the other is open |
| (PCI) → the start alone (fallback) | flip rates carry CP1's plug-in Jensen bias under open needs; no change at satiation |
| the budget (full window) | the design weight's variance grows geometrically with the window under open needs; manner learns mainly after calm spells |
| the speech factor L_σ | under misspecification, her past need-tilted speech shapes where his emissions fall, and her manner carries a trace of it |
| features from p (not p⁰) | at satiation her act carries past need-chosen sensor precision per path |
| (N′) on Θ (CP5's form) | at ϑ_N > 0 her forecasts of him move with her need history |
| the lexicon cut | lexicon and composition compete for the same variance in his words |
| the person latent ξ in φ | she learns his average manner and cannot apply it at her own states |

---

## 11. Checks run (/tmp/claude-0/cq2/checks.py; output in checks.out; equations only)

| Check | What | Result |
|---|---|---|
| C1 | Two-state chain; two needs open for six improvement steps, then one closes while the other stays open. The previous-policy improvement compared with the same present cost in a history without the closed need | 0.79306 against 0.69122 (the reset at full satiation does not give per-need IS-9). The present-cost start at zero cost gives rate exactly 1.0 = α |
| C2 | Tightened thinning: E Π(1 − (X + B)/(2B)), N ~ Poisson(2B), X ∈ [−B, B] | 0.1839 against e^{−EX−B} = 0.1841 |
| C3 | Budgeted window (v̄ = 1, W_max = 50) on random need costs against a full window | mean ρ² 1.019, max 3.04 (≤ e^{2v̄} = 7.39); full window mean 3.08, max 348 |
| C4 | Slow loop with ‖K‖‖D‖ < 1: time-varying scalar gains (block max-norm V); constant random SPD matrix gains | V never increased in 300 runs (max V_T/V_0 0.26); 0 unstable of 2000 |
| C5 | Type-II width from one d = 400 draw against an anisotropic Σ^pop | τ² 0.30: estimate 0.297 ± 0.067 |
| C6 | Wagner's estimator of exp(∫f) with noisy unbiased f̂ | 1.1385 ± 0.0027 against 1.1407; all values nonnegative |

---

## 12. Sources

- **Checked this session (record):** Rao, Shon and Meltzoff 2007 (Cambridge University Press, pp. 217–247); Raileanu, Denton, Szlam and Fergus 2018 (ICML, PMLR 80:4257–4266); Keysers and Gazzola 2014 (*Phil. Trans. R. Soc. B* 369:20130175); Hallak and Mannor 2017 (ICML, PMLR 70:1372–1383).
- **From prior reading:** Torabi, Warnell and Stone 2018; Liu, Gupta, Abbeel and Levine 2018; Stadie, Abbeel and Sutskever 2017; Grimes, Rashid and Rao 2007; Baker, Saxe and Tenenbaum 2009; Meltzoff 2007; Meltzoff and Moore 1997; Oostenbroek et al. 2016; Heyes 2001; Ray and Heyes 2011; Wolpert, Doya and Kawato 2003; Demiris and Khadhouri 2006; Kilner, Friston and Frith 2007; Dautenhahn and Nehaniv 2002; Pomerleau 1989; Ross and Bagnell 2010; Ross, Gordon and Bagnell 2011; Hawkins et al. (CHAI); Pickering and Garrod 2004; Giles; Levitan and Hirschberg 2011; Griffiths and Kalish 2007; Clark and Brennan 1991; James and Stein 1961; Efron and Morris 1973, 1975; MacKay 1992; Shimodaira 2000; Precup, Sutton and Singh 2000; Ionides 2008; Liu, Li, Tang and Zhou 2018; Nachum et al. 2019; Gelada and Bellemare 2019; Rubin 1976; Plummer 2015; Jacob, Murray, Holmes and Robert 2017; Wagner 1987; Beskos, Papaspiliopoulos and Roberts 2006; Fearnhead, Papaspiliopoulos and Roberts 2008; Haarnoja et al. 2018; Levine 2018; Ziebart 2010; Todorov 2009; Kappen 2005; Costa, Fragoso and Marques 2005; Liberzon 2003; Zames 1966; Bertsekas and Tsitsiklis 1989; Kokotović, Khalil and O'Reilly 1986; Birkhoff 1957; Meyn and Tweedie 2009; Hairer and Mattingly 2011.
- **Repository:** round CP's CP1, CP4, CP5 and the three critiques; round CH's CH1.

---

## Hand-back

- **The operation in one sentence:** her manner is her own slot in one party-slotted act law, the law through which she reads every party. It is learned only from other parties' emissions, scored as marginal likelihoods through her own production maps, with:
  - an adopted share learned by type-II likelihood against the population's between-person spread;
  - need kept out by an exact design ratio over acts, timing paths and speech, whose window a predictable variance budget cuts;
  - a timing act that is one exact soft improvement of a present-cost start, so IS-9 holds on every tick and for every need.
- **Derived:** M2′ (IS-9 per need, no lag); M3′ (need-free target within the window, E ρ̂² ≤ W_max e^{v̄}, leak bounded by mixing, class 2 stated); H (share identified from one partner when Σ^pop is anisotropic); I (individuality: Δ_0 innate, or from need via ϑ_N only); F′ (one certificate on the contracting subspace); L1′ (‖SK‖‖D‖ < 1 for any scalar gain path); L2′ (the learned share removes neutral conventions wherever people differ); E1′.
- **Join:** 2 write rules, 2 kinds of state, 8 exceptions folded (14 apart); the habit block stays removed.
- **Unmet here:** the voice anchor (CP3's echo row); the face bridge δ^pop; whether speech's γ ≡ 0 query reads only need-free state (CQ4's port).
