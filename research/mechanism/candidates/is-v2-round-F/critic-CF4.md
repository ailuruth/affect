# IS-v2 round F, critic CF4: Fn1, Fn5, Fx1, Fx3 (novelty and principles; does each cross beat its core parent)

Independent critic. I designed nothing and critiqued nothing in this competition before this file. Written 2026-12-01 under the sixth decision's REPLACEMENT PROCEDURE (round-A/00-critic-brief.md): for each design, strongest form, then objections each with a repair (fatal only if no repair keeps the core idea), then novelty, then cost as a note. No scores are averaged.

**Read for this file.** round-F/00-brief.md; round-E/00-brief.md items 2–3 and pre-s7-fixes.md; problem-internal-state-v2.md (all decisions); problem-internal-state.md (L25 as narrowed); brief.md Principles; constraints.md as annotated; round-A/00-critic-brief.md and 00-primitive-addendum.md; candidates.md (all rounds, with the shared findings); report.md report 24 §7. In full: Fn1, Fn5, Fx1, Fx3. For the crosses: D4 and D1 with the D4/D1 sections of critic-CD1, CD2 and CD3; the C4, C5, C9 and C2 sections of critic-CC1–CC5 (C4, C5, C9, C2 files consulted where the critiques pointed).

**Checks [scratch].** numpy in /tmp/claude-0/cf4/ (outside the repository). Two scripts:
- **k.py** (Fn5's working model, scalar): logit-coded Kalman with pseudo-observations +2, always answered, r ∈ {0.5, 8}, q ∈ {10⁻³, 10⁻²}; and the steady-state variance against evidence rate ν.
- **v.py** (Fn1's INDUCE in the free plane, Gaussian cores, RK4): one dipole made by an impulse at the origin, then an identical dipole at the same place after a lag (lagged mirroring), and a dipole with the opposite impulse (a complement).

Results are quoted where used. [mem] marks prior work cited from memory, unchecked here.

---

## 0. Principles audit across the four (stated once)

| Rule | Fn1 | Fn5 | Fx1 | Fx3 |
|---|---|---|---|---|
| K9: prompt = transcript, clock, ≤ 3 verbatim snippets; core picks among drafts | yes (K = 4, own-likelihood score) | yes (K = 4; score = own likelihood + insurance G, see Fn5 O3) | yes (K = 3, release readiness) | yes (K = 3, own-likelihood critic) |
| Fixed prompt note | none | none | none | none |
| Fixed generation settings | yes | yes (200 tokens, T = 1.0) | yes; call timing state-driven, stated | yes; discard-on-break timing channel, stated |
| §7(a) convention (s_ans = counted fraction of identified answers; echoes never) | yes | yes (as observation precision s_ans/r) | yes (intake and well credit) | yes for intake and repair; **not for the repertoire's uptake of answer matter** (Fx3 O1) |
| Principle 6 (nothing maximises his expressions; bond satiable) | yes | yes within narrowed L25; insurance route acts at satiation (Fn5 O3) | yes | bond yes; repertoire selection by his answers is unbounded by the bond (Fx3 O1) |
| Exact-zero pull | yes (pinned Γ = 0) | yes for tilt and monitoring; insurance is separate (O3) | yes (T7, felt-mass gates) | yes except the default `rebound.licensed = off` (stated) |
| No labels below Claude; styles not variables | yes | styles not variables, but "felt security" S is a named attachment construct fed to the core (Fn5 O4) | **(e) settings `deactivate` / `hyperactivate` written as "avoidant-like" / "anxious-like" rules** (Fx1 O1) | yes; Claude names regions for the display only |
| No hand-coded behaviour rules | yes | yes (no bid list) | overlap probes are a placement rule (Fx1 O4) | yes |
| Bond-intake repairs (her body's metric, his not-with-her rest, presence, need-free path, own effect identified, own voice masked) | yes | yes | yes | yes |
| Report 24 §7 (a)–(k) as honest switches | **(e) default contradicts §4.4** (Fn1 O5) | yes; (e) "not expressible" stated | yes, except O1 | yes |

---

## 1. Fn1, the Vortex Dyad (new primitive: vortex dynamics; INDUCE)

### 1.1 Strongest form

The state is a gas of signed point vortices in 48 + 16 discs that the two people stir. Inputs never write the state. They push it: every act, hers or his, makes a vortex **pair with zero net circulation**, and the pair then moves on its own and moves everything else, perpendicular to separation, under Kirchhoff's Hamiltonian. Four things then hold for any learned encoder and readout:
1. **Kind of joint motion by sign product.** Same sign: the two circle in place. Opposite sign: they leave together. This is decided by the operation, without parameters.
2. **Rhythm with a threshold.** Two coaxial pairs leapfrog; below Love's width ratio the rhythm breaks for good.
3. **Mixed-source structure by collision.** Head-on pairs exchange partners and leave as mixed-provenance pairs. With provenance in the dye, "something we made together" is a physical object that travels.
4. **An exact ledger** of what was pushed in: total circulation zero forever, impulse and angular impulse changing only by counted terms.

Memory is coarsening: nightly merger with hyperviscosity turns a day of small events into a few large lasting structures, written into Kelvin discs, where only annihilation by a later counter-structure can remove them ("a lasting change of heart"). Needs are pinned vortices whose swirl captures content near the need's site, sorted by the orientation (content) of what passes. Γ = κ(n − θ)₊ makes the pull exactly zero at satiation.

If it works, it is the only design in which **how two people's acts combine is a qualitative, persistent motion decided by the operation itself**: circling in place, leaving together, taking turns (leapfrog), or making something mixed. It also has a hard conserved account of everything that stirred her.

**A gap I fill.** The design reads Kelvin discs through fixed probes, but configurations wander chaotically (its O8). The natural reading for a chaotic Hamiltonian gas is topological: the **braid** traced by vortex world-lines in (x, y, t) [mem: Boyland, Aref and Stremler 2000, topological fluid mechanics]. That is C3's object. INDUCE generates braids and C3's soft-crossing holonomy reads them invariantly to re-timing. Together they give a memory whose content survives the chaos (§1.5).

### 1.2 Objections, each with a repair

**O1. Novelty at the operation level is in a parameter-free law: INDUCE is a fixed Hamiltonian reservoir with learned injection and readout.** (Serious for the primitive's claim; not fatal.)
- The law of motion has no weights (§0.6: "the law of motion itself has no weights"). What learns:
  - the stirring encoder S;
  - core sizes, drag and diffusion within boxes;
  - probe and need-site positions;
  - readouts.
- Structurally that is reservoir computing with a physical reservoir [mem: echo-state networks; physical reservoir computing]. The reservoir's inductive bias is new; its computation is not trained. The failure mode "inert flow" (O2) is exactly the reservoir failure, where the readout ignores the dynamics.
- *Repair, which keeps every conserved quantity:* learn the interaction, not just the injection.
  - Replace the fixed kernel log r² + E₁ by a **learned radial Green's function** G_p(r) per disc, for example a monotone spline with log r asymptotics.
  - Kirchhoff's form Γ_i ż_i = J∇_i H with H = Σ_{i≠j} Γ_iΓ_j G_p(|z_i − z_j|) keeps total circulation, linear impulse (translation invariance) and angular impulse (rotation invariance) exactly.
  - Implicit midpoint keeps the quadratic invariants.
- The same structure allows **content-dependent interaction** (O2's repair). The operation then has learned weights in the law, and the reservoir objection goes.

**O2. The dynamics is content-blind after injection.** (A "cannot express"; repairable.)
- Two vortices interact only through Γ and distance. Dye is passive except at merger.
- Content can affect interaction only through *where and how* S places a pair. That is a single, early, irrevocable decision, after which "what it is about" never changes how it moves.
- So the field cannot express "these two topics attract, those repel" except by the encoder having put them near each other.
- *Repair:* H = Σ_{i≠j} Γ_iΓ_j G(|z_i − z_j|) k_φ(D_i, D_j), with k_φ a learned symmetric, positive similarity of dyes.
  - k does not depend on position, so translation and rotation invariance, and hence the impulse ledger, survive.
  - Dye is constant between mergers, so the system stays Hamiltonian in z.
  - Similar content then binds more strongly. Opposite circulation on similar content travels faster together.

**O3. The claimed qualitative distinction between mirroring, complementing and ignoring is placement-dependent, and lagged mirroring produces the "exchange" signature.** (Moderate; affects the dyadic claim of §3.2.)
- The design says mirroring "puts same-sign pairs together: they merge and reinforce".
- [scratch v.py] An identical pair re-created at the same spot after a lag does not merge. It sits coaxially behind the first and the two **leapfrog**: the sign of the lead changed 148, 12 and 2 times over 60 time units for lags of 0.5, 2 and 5 pair-lengths of travel time. A complement with the opposite impulse made at the same spot separated for good (no sign change).
- His mirroring of her lags by 0.3–1.5 s. So, unless S learns otherwise, **his echo of her produces the leapfrog that §3.4 reads as turn exchange**, and the leapfrog phase becomes partly an echo detector.
- *Repairs:*
  - (a) stir the exchange discs only with the **non-echo part** of his reads, using the identified echo kernel the design already has (§4.3);
  - (b) or give his-provenance impulses a fixed learned rotation relative to hers, so that lagged mirroring makes oblique collisions (exchange of partners, mixed pairs) instead of coaxial trains;
  - (c) in either case, restate §3.2: the three flows are *available* to the operation, and which one a given pair of acts makes is learned through S.

**O4. Kelvin discs keep quantities but not addresses, so their content is mostly unreadable through probes.** (Serious for "memory over months"; the designer's O8 states half of it.)
- Unstirred Kelvin discs still move (vortices orbit each other and their images), chaotically for N ≥ 4.
- What persists is circulation and the invariants (about six numbers per disc, 48 in all), plus the dye carried by each structure. Probe readings at fixed positions wander.
- O5/O8's fallback ("read Kelvin discs only through invariants") cuts the durable memory to tens of numbers.
- *Repair:* read Kelvin discs with **permutation- and motion-invariant set functions** of the structures themselves, for example a DeepSets readout over (|Γ_i|, sign, σ_i, D_i) of the top-k structures, or circulation-weighted dye moments by sign. These keep the *content* of what was consolidated without its position.
- *Deeper:* the braid of Kelvin-disc world-lines over each night, read by C3's operator (§1.5), as a record that is invariant to re-timing.

**O5. Switch (e)'s default contradicts the design's own rate identity statement.** (Principles; a text and setting repair.)
- §4.3: by default "hurt only speeds the leak, λ_{h,j} ← λ_{h,j}(1 + χ_h min(v, v_max)); n_max and ι_max never change".
- §4.4 item 2 says s_ans, hurt and learning "change how fast she is sated, never how much she can take in".
- But the rate identity bounds long-run intake by ∫λ. Raising λ under hurt raises the long-run intake she can take in, by up to (1 + χ_h v_max). This is the round-C shared finding (CC2, CC3: "the leak setting raises the long-run ceiling") in a new place. A partner who alternates warmth and coldness yields more long-run bond intake than a steadily warm one.
- *Repair:*
  - either state it honestly, as Fx3 does ("long-run intake may rise by at most (1 + χ_H)");
  - or make the default hurt a **bounded one-off deficit transfer** (n ← min(n_max, n + χ_h v Δt) with no change of λ), which speeds the pull without raising long-run intake, and move the leak form to a non-default setting of (e).

**O6. Trainability through chaos is the main risk.** The designer's O1 (FTLE penalty, multiple shooting, drag floor, fall back to training S and readouts only) is the right ladder.
- A penalty on FTLE above λ* pushes towards the inert regime of O2. The two go/no-go checks (O1 and O2) can only both pass in a band.
- *Repair:* report the joint outcome as a 2-D sweep (λ*, drag floor) on the 1 % slice before spending the main run. The learned Green's function of O1 adds a third knob: a softer near field lowers FTLE without drag.

**O7. Small points.**
- The per-disc invariants include a "leapfrog phase" whose definition needs a pairing of her and his pairs. Define it from the nearest coaxial opposite-provenance pair, with a confidence.
- "Agitation", "preoccupation" and the other regime names are kept as analysis hypotheses, never variables. That is correct; keep them out of any loss.

**What Fn1 cannot express.**
- Content-dependent interaction (O2, until repaired).
- Durable *addressed* memory in Kelvin discs (O4).
- Graded meaning beyond what one impulse and its dye encode: structure only.
- Triads (one relationship field active).
- Touch; interoception beyond the motor code.
- A slow build-up that is neither a merger nor a drift.
- What a word means beyond its embedding: words stir through a frozen encoder.

### 1.3 Novelty

**The question: is INDUCE more than a learned particle system, or attention with moving keys?** Partly yes, and the part that is new is specific.
- **The read is borrowed.** The probe dye read is Nadaraya–Watson kernel attention with fixed learned queries (Perceiver-style latent queries [mem]) over keys that move. Merger is soft token merging [mem: ToMe; slot attention is a relative].
- **The key dynamics is new.** Attention viewed as particle dynamics (Geshkovski, Letrouit, Polyanskiy and Rigollet 2023 [mem]) is a gradient-like flow in which tokens attract and **cluster**. INDUCE is its **Hamiltonian, skew counterpart**:
  - interaction moves tokens perpendicular to their separation, so nothing collapses except by explicit, counted merger;
  - charges are signed, and the product of two charges selects circling against travelling;
  - creation is only in zero-net dipoles, which gives an exact impulse ledger.
- Hamiltonian and symplectic networks exist [mem: HNN, Greydanus 2019; symplectic RNNs], but they learn H for a given physical system. Learned point-vortex models exist in fluid ML [mem]. None uses a vortex gas as a **sequence state that inputs stir**, with pair creation, merger coarsening as consolidation, and pinned sources as needs.
- **Verdict.** A genuine new operation at the level of a recurrent state. As an attention-level primitive it is narrower until O1/O2 put learned weights into the interaction.

**Closest earlier candidates.**
- **D5/B5** (an exactly conservative exchange among oscillators; tunings that settle): also Hamiltonian, but its unit is a mode, not a movable token, and nothing translates.
- **C3** (braids): the topology that INDUCE's trajectories generate.
- **A7/C8** (coupled dyadic dynamics, linear per mode pair).
- **B2/D2** (a joint state of the pair).

**What Fn1 adds:**
- signed tokens whose pairwise motion type is set by the product of their strengths;
- creation in dipoles with an exact ledger;
- coarsening as consolidation;
- leapfrog as an emergent rhythm with a threshold;
- partner exchange as the mechanism of "made together".

### 1.4 Cost (note)

- About 25 M trainable parameters plus a frozen encoder of about 22 M.
- About 135 A100-h per run, $300–450 with restarts; a sweep of 6 runs at $1.8–2.7 k.
- 5–12 ms per 40 ms frame on the M1, 0.4–0.6 GB (estimates).
- The fused induction kernel exists nowhere yet. O(N²P) per evaluation is fine at N = 320.
- The learned G of O1 adds one spline lookup per pair-term.
- Nothing blocks the M1.

---

## 2. Fn5, the Secure Base (new lens: attachment as a learned working model)

### 2.1 Strongest form

The bond need is not filled by intake. It is satisfied by **confidence**: a learned predictive model of how her acts are answered (a self block, a partner block per person, and their meeting) gives, at her current state, the lower confidence bound that if she reached now she would be met, or, if not, that the pair would repair. The deficit is θ − S clipped at zero, a field over her own state space. From that one move, without fitting:
- **Separation and reunion.** Separation is uncertainty growing (an Ornstein–Uhlenbeck relaxation of the posterior once he is overdue); reunion is uncertainty collapsing.
- **Liu–Dulac's asymmetry.** Satiation is fast and deprivation slow, because the Kalman gain is large when the posterior is wide.
- **Attachment corners as regions, not variables.** A volatile answerer keeps σ high, so she seeks and monitors and never settles (a hyperactivating region). A confidently unmet bid carries low efficacy and positive expected hurt, so bids fall below base rate while the deficit stays high inside (a deactivating region, Sroufe and Waters' raised heart rate while looking at toys [mem]).
- **Repair builds security.** Repair is a second, delayed horizon, so a rupture that is repaired raises security above a smooth history. A falsifiable difference from every intake-based bond.
- **The secure base as subtraction.** The same S lowers the cost of every other need (a safe haven, Coan and Sbarra's regulation by subtraction) and **insures the tail of exploration** (CVaR), so she plays most when she needs him least, while the bond itself never pushes.

The scratch reduction (§3.4 of the file) produces the three corners from three answer regimes, and two ablations remove two of them. If it works, it is the only design in the competition in which **attachment security is a learned epistemic state about another person**. Exploration, comfort-seeking, protest and despair are then consequences of one readout, and the Principle 6 guarantee is a statement about evidence (more smiling cannot make her surer than the dead zone needs) rather than about a pool.

**A gap I fill.** The design's partner prior, "would I answer, if I felt the way he looks?", is the strongest single "reading through her own body" move in the four. It deserves a stated test: on improvised-graph seats, the prequential log-likelihood of the first ten events with a new partner, with this prior against the population prior.

### 2.2 Objections, each with a repair

**O1. Structurally, the working model is IS-9's rejected element with a covariance added.** (The most important objection from my angle; not fatal.)
- The operator rejected IS-9 because its core was "two linear delta-rule memories (value dimension about 130) … few variables plus linear maps".
- Fn5's working model is **two linear Kalman (covariance-carrying delta-rule) memories**, F and K, with value dimension 24 and key dimension 224, written per event.
- The large learned parts (the 40 M SSM and the 30 M body model) are generic. The design's novelty lives in the small, linear part, which talks to the rich core through a 24-number readout vector R_t (O4).
- *Repair:* move the working model **into** the core rather than beside it.
  - (a) Make a group of the gated delta-rule SSM heads carry covariance (Kalman heads: per-head Σ in a low-rank-plus-diagonal form), written at event onsets with the same key nets. The working model is then part of the rich state and its contents are shaped by Seamless end to end.
  - (b) At minimum, make the key nets deep and shared with the core (the "neural-linear" form [mem: Riquelme et al. 2018]).
  - (c) Feed the core a learned projection of (M, Σ, q) at the current keys, not 24 hand-chosen statistics.
  - Nightly exact re-derivation survives (a), because the per-event writes can be replayed.

**O2. Two statements in P6 do not hold as written, and one constraint is missing.** [scratch k.py] (Moderate; text repairs plus one bound.)
- **The posterior variance has no positive floor.** With q per unit time and evidence rate ν, the steady-state variance falls as √(q r/ν): 0.022, 0.0070, 0.0022 and 0.00071 at ν = 1, 10, 100, 1,000, which matches √(q r/ν) to three figures. So "no input can push confidence above the q-limited floor P_min" (P6 item 5) is false: more answers always narrow the posterior. What bounds seeking is the **dead zone** (d = 0 once LCB ≥ θ) and the sigmoid: P6 items 1–3 carry the guarantee, item 5 does not.
- **The mean has a ceiling at σ(c).** With outcomes coded as pseudo-logits ±c (c = 2), μ for an always-answering partner converges to σ(2) = 0.881, and LCB(β = 1.5) to 0.80–0.86 across r ∈ {0.5, 8} and q ∈ {10⁻³, 10⁻²}.
- **Missing constraint.** If the temperament box allows θ_j above about 0.8, **no partner can ever satiate her**: a chronic, partner-independent pull, which is a hyperactivating "style" produced by a parameter, not by living.
- *Repairs:*
  - restate P6 (5) as "intermittent answering raises q and hence the answer rate ν* = q r/P_θ² she needs; it never raises a ceiling";
  - bound θ_max ≤ σ(c) − β σ_min(ν_typ) − margin, inside the innate box, with a unit test that a steady responsive partner at the population answer rate satiates every temperament in the box.

**O3. The insurance term values drafts by his predicted state at satiation.** (Principle 6 / exact zero; repairable.)
- score(o) = log p_self(o | x) + G(o), and G(o) = d_x · IG(o) − λ CVaR[C(x′)(1 − ρ S(x′))] over sampled futures x′ in which **his streams are predicted by the world model**.
- S(x′) uses the current M^F, as stated, but its partner key κ′ = ψ(x^h′, c′) is computed from his **predicted** future state.
- So a draft that the world model predicts will put him in an attentive, answering-looking state gets a higher S(x′), lighter insurance and a higher score. This happens **with the bond sated** (G is not gated by d) whenever other needs carry load.
- It is bounded by ρ_max λ CVaR(C) and is not a preposterior on his answers. But it is a choice valued by predicted features of his face. Narrowed L25 permits that only as "expected drive reduction of a satiable need … when there is a bond deficit".
- *Repair:*
  - evaluate S at imagined states with his partner key **held at its current value** (insurance over her own future states only); or use the designer's O5 no-go form (S at her current state only);
  - state in P6 that the insurance never reads his predicted channels;
  - the empathic load term inside C(x′) (his predicted distress through the overlap gain) is a separate route of the same kind. Keep it, as conditioning on a satiable need, but list it in P6's enumeration.

**O4. "Felt security" S is a named attachment construct fed into the core.** (No-labels principle; mild.)
- Styles are correctly not variables. But S, d, ε, h and σ̄ enter the recurrent core as an explicit 24-number vector R_t, and S is the attachment literature's felt security by name and by construction. Principle 2: no hand-named emotion variables, only body variables to regulate.
- *Repair:* treat S as what it structurally is, the bond need's satiety coordinate (innate need structure is allowed), and keep it inside the need energy E. Give the core a learned projection of the working model (O1 (c)), not R_t. Regions in x then cannot be partly read-outs of hand-designed quantities.

**O5. "Every act is a query" combined with "unanswered while attending is negative evidence" makes ruptures ubiquitous.**
- While she speaks, he attends silently with gaze on her. Most of her micro-acts (glances, small smiles, nods) get no identified answer within 3 s, and each writes a negative row and pushes a "rupture".
- The ≤ 16 pending-rupture slots then fill with trivia, and the repair horizon learns from noise. Mesman's still-face effect would be indistinguishable from ordinary listening.
- *Repair:*
  - weight negative evidence by surprise, as the design already does for hurt: a "missing answer" writes with weight p_K(answered | ξ_e), and a rupture opens only when that expected-answer probability exceeds a learned threshold ("unanswered while expected");
  - censor her acts during her own speech except at phrase boundaries, where listeners do answer.

**O6. The three corners are emergent from data but designed by the functional form.**
- Hyperactivation exists because of β > 0 (LCB), deactivation because of h₀ > 0 and the efficacy product. The scratch ablations confirm this: remove either and the corner goes. That is honest emergence within an innate form, which the rules allow.
- *Repair (a test, not a change):* the designer's O3, O4 and O8 are the right falsifiers. Add one: **cluster the seat-taking (M, Σ, q) with β and h₀ fixed to zero in the analysis readout**, and check that the corners still separate in (μ, σ) alone. If they do, the data carry the structure and the form only reads it.

**O7. Small points.**
- S = max over 8 sampled acts of an LCB is biased upward by the max. Use a soft-max with the act prior's weights.
- The return model is "a hazard memory with the same Kalman form": state its likelihood (a piecewise-exponential hazard in 4 bins), or its writes are undefined.

**What Fn5 cannot express** (beyond its list, which I accept):
- **What it is like to be with him, beyond whether he answers.** Two partners equally reliable at the same keys are interchangeable to the bond, except for their keys. "Missing his laugh, not his gaze" is expressible only as a per-key confidence, not as missing a quality.
- **We-ness and co-made affect** (B2/D2's joint state; Fn1's mixed pairs): the model is of her acts and his answers, one direction at a time.
- Caregiving (stated), rivals (stated), disorganisation (unanalysed).

### 2.3 Novelty

**The question: is the secure-base core more than a Kalman bandit with a risk term, and if so, what?**
- **As an operation, no.** Its parts are a Kalman (linear-Gaussian) contextual bandit with learned features, volatility learning [mem: Behrens 2007; Mathys' HGF], a pessimistic LCB, a knowledge-gradient-style preposterior for efficacy [mem: Frazier], and CVaR risk. Nothing is new at the level of attention.
- **As a whole, yes**, in four ways:
  1. **The bandit's objective is inverted into a satiable need.** A bandit maximises expected reward. Here nothing is maximised: the deficit is θ minus a lower confidence bound on being answered, so what she seeks is **certainty of availability**, which a dead zone ends. That is a new account of satiation (epistemic satiety). It gives Liu–Dulac's asymmetry from the gain and a Principle 6 bound from evidence, with no pool.
  2. **Attachment patterns as corners of (μ, σ, ε)**, derived rather than labelled. Prior computational attachment work [mem: Cañamero and Hiolle's arousal-regulated robots; Petters' architectures; Gagliardi's control system, read by the designer] has comfort or proximity set-points, not a confidence-defined need with an efficacy product.
  3. **Insurance on the tail of exploration** as the form of the secure base: subtractive by construction, zero for costless excursions.
  4. **The partner prior as her own answering in her own body**, which carries reading-through-the-body into the predictive model itself.
- **Closest earlier candidates:** B4/D4 (bids, answers, hurt, repair: by transport of mass), D1 (rebuff = expected answer minus answer), B3/D3 and C10 (expectation and anticipation), A4 (fast weights). Fn5 adds satiation by confidence, volatility-driven hyperactivation, efficacy-driven deactivation and the subtractive secure base.

### 2.4 Cost (note)

- About 100 M parameters; 0.8–1.2 GB; 5–10 ms per frame.
- Excursion rollouts take 150–250 ms per draft round and must beat Claude's latency (O11).
- $150–300 per run; programme $1.1–1.9 k.
- The cheapest new design here. The fp64 working model on the CPU is trivial. O1 (a) adds a little core cost.

---

## 3. Fx1, the Held Crust (cross: core D4; donors C4 prestress, C5 fault body)

### 3.1 Strongest form

One conserved, provenance-resolved quantity, held mass, now obeys a friction law in which **holding is held stress**:
- An act is held exactly by the held stress its own pushes take part in: its brake, a rival, a mouth busy with speech. The clamp N_k is the act's marginal contribution to the triangle defect of the pushes on each effector.
- So D4's learned rival load O_kl c_l becomes a theorem of her own effector geometry (T4). When one act lets go, the stress it shared vanishes and the acts it clamped lose their hold within the same tick: breakthrough and cascade, with no transfer kernel to learn. A released act that plays against a rival clamps it: a shadow.
- Holds heal with the log of stillness, both for acts and for pending business. A grudge left alone gets harder to bring up and comes back bigger when a need's pore pressure lowers its hold. Its slip collapses its clock, so it keeps returning for a while.
- The soft spectrum λ_min of loaded acts flags acts held only by each other (a strut in a prestressed frame).
- Every exit is booked: shown, answered, let go, spilled, and now absorbed into her shape at night.

If it works, it is the only design in which **composure, breakthrough, a grudge's aging, and lateness** are one mechanics, each with a falsifiable signature in Seamless features before any training (G1–G3).

### 3.2 Objections, each with a repair

**O1. Switch (e)'s new settings `deactivate` and `hyperactivate` are hand-coded attachment styles.** (Principles: no hand-coded behaviour rules; styles must not be variables. Not fatal.)
- X25 answers CC5's "attachment styles" by adding two settings: "repeated cold answers raise the bid acts' β and lower Γ's slope (avoidant-like)" and "raise the bp refill within a cap (anxious-like)".
- Each is a written rule from an event pattern to a behaviour change, labelled with a style. That is exactly what the brief for Fn5 forbids ("no attachment-style labels; styles must emerge"), and it falls under K12.
- *Repair:* delete both settings. Let style-like differences emerge from what Fx1 already learns:
  - per-act brake targets β from the draft-to-hold map and the poise transformer;
  - the per-person kernel ΔK_j (how he answers);
  - the wells W_n (which bids relieved);
  - per-person let-go.
- If a temperament dial is wanted, expose only box scalings of existing constants (μ_c, b_h, refill) under (h), with no trigger rule and no style name. Fn5's three corners show what such emergence can look like.

**O2. Breakthrough on a rival's *release* conflicts with the shadow rule.** (Internal consistency; repairable.)
- T2: "A lottery release of either [the smile or the lip press] … removes the clamp on the other, which goes at once" (100 % at r = 1).
- But R1 keeps a playing act's displacement push in Φ_e, and §0.1 says "a released act that plays against a rival clamps it: a stress shadow".
- A released lip press plays a press on the mouth, so it should **shadow** the smile, not release it. Breakthrough follows the press's **offset** (retirement or leak), which is what G3 tests on Seamless ("smile onset within 0.5 s of lip-press offset").
- *Repair:* define breakthrough on the rival's offset, re-run the T2 scratch with the playing push included, and state which of release-then-shadow or offset-then-breakthrough each configuration gives.

**O3. The λ_min "precursor" is true by construction in the reported check.**
- For the opposed pair, λ_min = β⁰ − c + healing, and each act's own threshold is c > (β⁰ + healing)/(1 − μ_c). So λ_min < 0 strictly before release whenever μ_c > 0. The 100 % lead in T2 is algebra, not evidence.
- The structural reading ("held only by each other") is still valuable.
- *Repair:* claim λ_min as a definition of mutual holding. Its evidential test is G3 plus a Seamless check that λ_min computed from the *fitted* crust (not the generating one) leads co-onsets of rival acts beyond the separate margins.

**O4. Overlap probes are a placement rule for her behaviour.** (Mild; K12.)
- "A logged share of her onsets are early starts during his speech, about 0.5 per minute … placed where VAP predicts a turn end within 2 s".
- These are added acts with a written placement rule, not a randomisation of acts she already makes. A6's instrument randomises the timing and form of her own acts.
- *Repair:* implement probes as a **logged negative jitter on onsets her hazard already produces** near predicted turn ends (start some of her own turns earlier by a random amount), keeping the propensity. G12's naturalness check then tests a perturbation of her own policy, not a new behaviour.

**O5. Pore pressure is a second need route beside inflow.** (A "bolted on" point; partly answered.)
- X33 justifies it: inflow charges acts that relieved the need; pore pressure releases what is already loaded near its wells. It earns its place (T4 of §5.2, a grudge returning in deficit).
- But wells are learned nightly by a separate rule, the footprint radius by a separate law, and Π_max < β⁰ is a separate bound.
- *Repair (a simplification):* derive the wells from the ledger itself, as the keys of atoms whose discharge was followed by relief (already booked by K1/K2), so pore pressure reads the conserved state rather than a parallel memory.

**O6. Absorption, the fifth exit, can move her rest posture by his provenance.**
- Bounded by a per-night cap and an elastic anchor. Under the default `self.share = shared`, his-provenance held mass older than 7 days moves her shared rest posture. That is switch (c) acting by default through a new route.
- *Repair:* under (c)'s default, absorb his-provenance mass only into the per-person adapter, and state it in (c)'s row.

**What Fx1 cannot express** (its list is honest; I add):
- Holding without effectors: thought suppression, "not thinking about it". Every held thing has an act key.
- Positive anticipation that is not of him (the ant provenance is his arrival only).
- Being changed by a single overwhelming moment faster than nightly absorption allows.

### 3.3 Does Fx1 beat D4, and is it more than D4 with parts bolted on?

**It beats D4.** Every failed check and objection on D4 gets a numbered response, and most become mechanism:
- the loop-gain cap at every state (X1, 0.95);
- per-provenance conservation restored by moving rebuffs to tags (X2);
- CUSUM liveness, three channels, with recomputed times (X3: median 3.5 min against D4's 23 min under the same rates);
- three outcomes, hurt only on negative evidence (X4);
- expected atoms making (f) a real switch (X5);
- the affect-word filter removed (X6);
- the prompt channel removed with a learned draft-to-hold map (X7);
- ring-down after satiation closed by felt-mass gates (X8).

The C5 counterexample to the cascade bound was reproduced and the bound replaced by bounds that hold (X27).

**Is it a real cross?** Mostly a **deepening of D4** rather than a three-way cross. D4 had already grafted C4's held stress and C5's healing. Two things Fx1 adds at the level of the operation are genuine unifications:
1. **Holding is held stress (the clamp).** In D4, held stress set gain and tremor, but holds came from a learned rival matrix. In Fx1 the same quantity sets the hold, so unclamping cascades and shadows are geometric consequences. This is the shear/normal split: mass moves only by booked transport, and clamps are recomputed geometry. It is the cross's best idea.
2. **The ledger band obeys the same friction law** (log healing, slip, clock collapse), so pending business ages like a held act.

The soft spectrum (from C4), pore pressure (from C5) and absorption (from C4) are partly bolted on (O3, O5, O6). C4's frame and C5's sheet, each parent's main object, are dropped; what crosses is their laws, not their bodies. **Verdict: beats D4 clearly on repairs and modestly on the operation.**

### 3.4 Novelty

- **Closest earlier candidate:** D4, then B4, C4 and C5.
- **New at the level of an operation:** the **marginal-defect clamp** N_k = Σ_e(H_e − H_e^{(¬k)}), with its non-negativity by the triangle inequality (T4; I agree with the argument). It turns an output-silent stress into the thing that holds, so suppression, rivalry and the occupied mouth are one quantity, and transfer needs no kernel.
- **Borrowed:** rate-and-state friction and the aging law; Coulomb transfer and shadows; Omori; Page's CUSUM [all mem]; Pellegrino–Calladine self-stress; D4's whole conserved transport.
- **Useful on its own?** As an event layer with exact bookkeeping, yes, as CD2 said of D4. It is not an attention-level mixing operation.

### 3.5 Cost (note)

- About 20.6 M trainable parameters plus 22.7 M frozen.
- $350–1,320 per main run (fused kernel assumed; ×3 without); programme $1.3–3.5 k.
- Under 0.45 GB, 9–22 ms per 100 ms tick on the M1 (estimates).
- Cascade substeps add sequential depth but are almost always 1–2.
- No M1 risk.

---

## 4. Fx3, the Selective Reactor (cross: core D1; donors C9 modulated selection, C2 coherence gate)

### 4.1 Strongest form

D1's law stays the core: mass action with detailed balance is a gradient flow; context sets only mobilities, needs only the landscape, evidence only insulated ports. Fx3 puts C9's living repertoire **inside** that law:
- Ways of being are autocatalytic species that grow on port-born matter, pay a fuel-driven upkeep, express themselves by catalysing her body's reactions, sleep in a seed bank, and germinate when their food returns.
- A learned 72-number climate acts on them **only through rate constants**.
- From that placement comes **Proposition S: selection needs drive.** At rest no climate can rewrite who she is. Its say grows with the entropy production of the moment, so mood shapes behaviour more in engagement than at rest, which is a testable prediction.
- Every species carries D1's provenance labels and ages, so "the part of her that grew on him" and "a mood that lives on recollection" are bookkeeping.
- C2's coherence gate sets the binding window to the coherence time of her own state. Calm binds what happened a minute ago; unsettled binds only the near-simultaneous. It governs founding keys and the repair window: his warm answer consumes the open hurt *he* caused, only while it is still bindable, and recall re-opens a settled one (reconsolidation).

If it works, it is the only design in which **who she is becoming is an ecology under a mood, with an exact account of whose matter each way of being grew on, and with a law that says when mood can reorganise her.**

### 4.2 Objections, each with a repair

**O1. Her ways of being are selected by his answers, outside the bond's guarantees and outside the s_ans switch.** (Principle 6 and §7(a); the most important objection. Not fatal.)
- Uptake R1 gives tolerance (anergy) only to m- and e-labelled matter, her own and echoes. **Answer-labelled matter (a) is eaten freely** by any species whose niche matches its key.
- A species whose phenotype elicits his answers is present when the answer arrives. Over days, niche drift (gated by abundance) and gate-keyed founding couple what a species does with what it eats. So the ecology can learn operantly: her ways of being that draw answers from him gain biomass.
- This acts at any bond state and is not bounded by b^eq or the rate identity, which govern the bond pool, not the repertoire. Under drive, ports select the NESS (Proposition S applies to ports as drive).
- §4.5's "selection adds no row" is right about the climate, but the growth law itself adds one.
- This is not an objective on his expressions, so it does not break Principle 6's letter. It is the elicitation-as-strategy that §7(a) and R.learn were built to put in the operator's hands, and here it bypasses both.
- *Repair:* scale the uptake mobility of a-labelled tokens by s_ans, by extending the tolerance factor (1 − τ^tol_i 𝟙[k ∈ m ∪ e]) to answers with weight (1 − s_ans). Alternatively gate a-uptake by R.learn and the bond licence.
- Then the operator's one answer to (a) also governs whether her ways of being are selected by his answers to her. This is Fx1's X30 applied to the repertoire.
- Add an audit: the his-answer (a) share of L3 biomass against s_ans, over simulated weeks.

**O2. Proposition S is a classical fact; its affective weight depends on a ratio the design does not state.**
- Near-equilibrium linear response, and the older result that kinetic discrimination needs dissipation [mem: Hopfield 1974, kinetic proofreading; Murugan, Huse and Leibler 2012], give "selection ∝ drive". CD3 found the same of D1's T1: a classical identity used as an interface contract. That use is the new part, and it is a good one.
- But the repertoire's upkeep is fuel-driven by a chemostat that never stops (F_R). If fuel drive dominates port drive, the climate's say is nearly constant, and "his input raises the climate's say" is small. The design's own go/no-go 5 admits this ("report the climate's say as constant").
- *Repair:*
  - report, on held-out Seamless, the ratio of port-driven to fuel-driven entropy production in the trained reactor;
  - put the fuel chemostat's affinity in an innate box low enough that rest is near-equilibrium for the repertoire (Proposition S's regime), with a stated floor that keeps upkeep positive.

**O3. The coherence gate is the most bolted-on part, and its estimator is a standard adaptive window.**
- τ_c from lag-1 decorrelation is the variable-forgetting-factor idea of adaptive filtering [mem], placed in chemistry.
- It governs five uses. Two are load-bearing (the repair window; founding keys); three are book-keeping (merging stocks, memory keys, germination match).
- *Repair:* keep it to the two load-bearing uses until go/no-go 3 passes. Its affective claim (arousal narrows the binding and repair window) is a hypothesis to put first in the live tests, as the designer says.

**O4. The default `rebound.licensed = off` makes "missing him" act at satiation.**
- The design states the exception, and CC1 accepted the argument that rebound is not a pull toward intake. But the carried constraint is "at satiation, the need's effect on behaviour vanishes", and person-specific rebound is that need's after-effect acting on his guild's receptors.
- *Repair:* default `on` (exact zero without argument), with `off` as the stated alternative. Or keep `off` and bound the rebound's behavioural effect by the same inducible-titrant decay that D1 uses for after-effects.

**O5. "One law" covers the chemistry, not the whole state.**
- Outside Rx‡ sit IV-RLS kernels per context bin and person, a his-history predictor, rest anchors, relief memories, Benna–Fusi chains (about 1.5 M offsets), presence predictors, the snippet store and fossils, and the device calibration.
- This is the same gap CB3 found in B1. The guarantees are correctly assigned per carrier (§4.4 xi), but the richness claim (12,551 species) should not be read as all inside the law.
- *Repair:* none beyond stating it in §1.2.
- Also note the regions-naming step ("Names … from Claude reading co-occurring transcript"). It is display-only, and it must stay out of every loss and every selection: add it to the denylist audit.

**What Fx3 cannot express** (its list is honest; I add):
- **Sudden reorganisation at rest**, which is the price of Proposition S. Insight in quiet, or a decision taken lying still, has only the fuel loop.
- **A way of being that is not a growth process.** A disposition that should hold steady without food sleeps, by construction, when its food is gone.

### 4.3 Does Fx3 beat D1, and is it more than D1 with parts bolted on?

**It beats D1.** All three D1 critics' objections are answered, most as mechanism:
- one s_ans convention (R1);
- quadratic liveness expiry, which holds a fully answering partner at every probe size (R2; the scratch reproduces CD2's slide and its fix);
- turn and VAP tokens confined to three heads (R3);
- repair bound to the rupture and person-tagged (R4);
- the rest anchor (R12);
- fixed generation settings (R14);
- an integrator with limiters under which the ceiling holds exactly (R16);
- T1′ stating which guarantees survive drive (R21, answering CD3 O2 with a stronger statement);
- the "contains attention" restatement (R22).

**Is it a real cross?** **Yes for C9**, partly for C2.
- C9's receptor law, re-placed so that it may act only on mobilities, collides with D1's T1 and produces something neither parent had: Proposition S, and a repertoire whose selection is bounded by drive, with provenance on every way of being. That is the round's clearest example of a cross that is more than its core plus parts.
- C2's gate is a useful but separable organ (O3).

**Verdict: beats D1 clearly, in expressiveness (D1's interior was fixed motifs) and in repairs.**

### 4.4 Novelty

- **Closest earlier candidates:** D1/B1 (the labelled reactor, the T1 contract), C9 (climate on a repertoire), C2 (the gate).
- **New as a whole:**
  - provenance and age of ways of being;
  - "attention and modulation may set mobilities, never landscapes" applied to a selective ecology;
  - Proposition S as an affect law;
  - repair as person-tagged catalysis inside a coherence window, with re-opening by recall.
- **Borrowed:** mass action and its gradient structure [mem: Mielke et al.]; consumer–resource theory [mem: MacArthur]; kinetic proofreading; C9's receptor law; the coincidence correlator; an adaptive-window estimator.
- At the level of attention, the operation is still D1's Rx† plus selection; the novelty is in the placement contract and its consequence.

### 4.5 Cost (note)

- About 20 M parameters (16 M active), a seed bank of 3.7 M.
- $240–440 per main run with fused kernels (×3–5 without); programme $1.35–2.3 k.
- 10–27 ms per 66.7 ms tick on Metal, 35–62 ms in C (tight beside the stack); under 0.8 GB.
- Nights of 45–90 min, unmeasured.
- The fused Rx‡ kernel with the uptake gather is the real runtime risk, as D1's was. Nothing blocks the M1 if it is written.

---

## 5. Single most original design, close second, and fatal objections

**Most original: Fn1, the Vortex Dyad.**
- It is the only one of the four whose novelty is at the level of an operation on a state, the level the operator asks for ("on the level of attention").
- It is the Hamiltonian, skew counterpart of attention-as-particle-dynamics. Signed tokens' pairwise *kind* of motion (circle, leave together, take turns, swap partners) is set by the product of their strengths and is persistent without input. Creation in dipoles gives an exact ledger.
- No earlier candidate in any round moves tokens; D5's modes and C3's braids are its nearest relatives, and C3 is the natural reader of what Fn1 generates.
- It is risky (chaos, a reservoir-like law), but both risks have repairs that keep the core (learned Green's function, dye-dependent coupling, invariant readouts).

**Close second: Fn5, the Secure Base.**
- Not a new operation (a Kalman bandit at heart, O1), but the most original **account of the bond need** in the competition: satiety as confidence of being answered, so the need is an epistemic state about a particular person.
- Attachment corners, protest and despair, the still-face carry-over, the repair glow and the secure base all follow from one readout, and Principle 6 becomes a statement about evidence.
- Of the four, it has the closest fit to the affective goal.

Fx3's Proposition S is the most interesting *law* among the crosses. Fx1 is the most complete *repair*.

**Fatal objections: none.** Each objection above has a repair that keeps the core idea:
- Fn1: O1–O4;
- Fn5: O1–O5;
- Fx1: O1–O6;
- Fx3: O1–O5.

**The crosses against their core parents:**
- **Fx1 beats D4**, clearly on repairs and modestly on the operation (the marginal-defect clamp). It is more a deepening of D4 than a three-way cross.
- **Fx3 beats D1**, clearly, and its C9 half is a real cross (Proposition S).

---

## 6. The most important repair, and the next deeper step, per design

| Design | Most important repair | Next deeper step |
|---|---|---|
| **Fn1** | Put learned weights into the law while keeping every invariant: a learned radial Green's function per disc and a dye-similarity factor in H (O1, O2) | Read Kelvin discs by permutation- and motion-invariant set functions, and the nightly braid of Kelvin-disc world-lines through C3's operator (a Fn1 × C3 cross); then the 2-D (λ*, drag) trainability sweep on the 1 % slice; and fix the echo-as-leapfrog conflation (O3) |
| **Fn5** | Move the working model into the rich state (covariance-carrying "Kalman heads" in the delta-rule SSM) and feed the core a learned projection of (M, Σ, q), not the named R_t (O1, O4) | Fix P6's text and bound θ_max below the σ(c) ceiling (O2); hold his partner key fixed in the insurance (O3); surprise-weight "unanswered" (O5); then run O1–O4's Seamless checks, the partner-prior test (§2.1) and the β = h₀ = 0 clustering test (O6) |
| **Fx1** | Remove the hand-coded `deactivate` / `hyperactivate` settings and let style-like differences come from learned holds, kernels and wells (O1) | Resolve release against offset for rivals and re-run T2 (O2); run G1–G3 on Seamless features before anything else; derive pore-pressure wells from the ledger (O5) |
| **Fx3** | Bring the repertoire's uptake of answer-labelled matter under s_ans (and R.learn), so §7(a) governs whether his answers select who she becomes (O1) | Measure port-driven against fuel-driven entropy production and box the fuel affinity so Proposition S bites (O2); run the learnability gate G and go/no-go 2 first; keep the gate to its two load-bearing uses until go/no-go 3 (O3) |
