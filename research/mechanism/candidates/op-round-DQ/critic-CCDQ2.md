# Critic CCDQ2 on round DQ: the goal, the Principles, hand-coding, breadth, seams (DQ1–DQ2)

Critic CCDQ2, round DQ (a deepening round, the last at half pace), 2026-12-15. Angle (00-brief.md, CCDQ2 row):
- **Hand-coding.** Anything that names a situation or behaviour counts, and so does any emotion category. Checked closely, as asked:
  - DQ1's deficit-tilt-averaged command prior (§6.1), and its two cells D-marg ‖ D-read beside IS-9's 𝔟 cell and K4b (§6.2);
  - DQ1's guest component (the Dirichlet-process identity prior with a not-enrolled component, §7);
  - both designs' "from him" rules (DQ1's Rule FROM, §8; DQ2's FROM-F, §7).
- **Breadth** of what could emerge.
- **Fit to brief.md's Principles:**
  - emotion from a rich learned state (P2);
  - reading the other through her own body (P3), including DQ1's "she reads no finer than she makes";
  - learning by living;
  - whether DQ2's remaining held-push cost still dulls her.
- **Seams** between DQ1 and DQ2. Above all: each wrote its own "from him" rule (Aumann–Shapley shares in DQ1, a per-increment counterfactual in DQ2). Do they agree, and does either choice decide a switch such as `mourn.drains`?
- **Switches.** Whether a design silently decides an operator switch. Every placement is listed in §6 as context only: `mourn.drains`, guests' templates, K4 and K4b, IS-9's 𝔟 cell and `own.time` among them. None is decided here.
- **Claude.** Whether any design proposes new fixed prompt text for Claude.

IS-9 is read as before: every effect of a need is exactly zero when its present deficit is zero, per tick, per need and per path. No K4 reading, no cell of the world reading (𝔡, 𝔳, 𝔟) and no switch is decided here.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DQ1 one continuous reading on a stratified stationarity atlas | 3 | 5 | no |
| DQ2 depth as width on pooled evidence, one counterfactual for him | 3 | 3 | no |

One serious objection is the same seam seen from each side: the two "from him" rules disagree. It is counted once on each design, because each design offers its rule as the one shared rule (S3 in both; §4).

**Most original: DQ2.** It moves consequence from the gain to the place where the dead zone acts.
- **The move.** The size prior's seminorm is ‖Π_bQs‖ with Q² = I − σ(L), where σ(L) is the posterior probability that variation along a direction carried anything. Signal and noise are not separated by size, as in every dead-zone, send-on-delta and shrinkage scheme in the line. They are separated by what followed.
- **What the move buys.** Two theorems hold at once that DP2 could only trade against each other. GAIN′: the write never amplifies (Brascamp–Lieb with Tweedie). WIDTH: no deviation loses more than a bounded width, at any size and any depth.
- **The evidence fix.** The evidence is pooled into one leaky regression, so the bar for keeping a direction falls as √(log N/N) to a floor set by the leak. Its own check reproduces CCDP1's −82.8 summed against +45.4 pooled.
- **Runner-up:** DQ1's "she reads no finer than she makes". Her own making spread goes into the likelihood, so the read's gain is bounded by a body number per version instead of by sensor noise.

**Boldest: DQ1.** It makes one reading of everything outside continuous, complete and loop-safe.
- **One construction for three things.** A single stationarity manifold, stratified by the box's faces and the habit's sheet edges, certifies:
  - where her reading changes its count of interpretations;
  - where her own buffered state map loses stability (fold, flip, Neimark–Sacker);
  - the branches that come from her state and from the prior mixture.
- **Two loops closed.** The proposal's components are born and die with weight and derivative zero. The read's gain is checked per registered reader against its share of the loop budget.
- **Two of CCDP2's demands taken at once:** need-shaped displays readable with no present need, and identity inferred per frame. Both carry a price this critique finds (S1, S2).

**Read.**
- Round DQ's 00-brief.md (Rules, Designs, Critique); problem-core-operation.md.
- /home/user/affect/brief.md: Principles 1–10.
- report.md: the summary after round DP, with the open-questions list and its context notes through round DP; Report 118.
- DQ1 and DQ2 in full.
- Round DP: critic-CCDP2.md (format, and the objections both designs answer).
- By ripgrep:
  - round DO's 00-brief.md ("Fields used so far");
  - DO1 §9 (G-same ‖ G-struct ‖ G-own);
  - DB4 (π^∅ as "CP5's party-slotted act law … with the slot set to b … never her need-tilted act law");
  - DO3 (Σ_u is her command spread, learned from her efference law, EXEC);
  - constraints.md K4b ("Conditioning is allowed; optimising and learning are not … Nothing his face writes may be a learning target").

**No validation, no simulation, no benchmark, no download.** The only numbers below are arithmetic on the designs' own fixed example functions (DQ1's C8 polynomial, DQ2's C3 table). One web search was made (§8).

---

## 1. Summary

### 1.1 Hand-coding: the verdicts asked of this critique

**No mechanism in either design names a situation, a behaviour or an emotion category.**

**DQ1's deficit-tilt-averaged prior names nothing.**
- **What it is.** π^ref(dû | z) = ∫ habit_v(dû | z, d, slot)·ν_ref(dd | z). It is her own act law under every deficit configuration she could be in at the reference law. d ranges over configurations of her innate body variables' deficits (P2's innate regulated set), not over situations or emotions.
- **No category.** No region of d or û is labelled, and d is integrated out of the posterior. The tilt family enters as a parameter (how her acts change under deficit), never as a value.
- **IS-9 holds for the reading.** Prop. NEED-FREE: ∂𝓡_v/∂(present deficit_k) = 0, because nothing in 𝓡_v depends on her present state. I re-read the definition and agree: ν_ref, the tilt family, W_mk and the identity components are all frozen per version.
- **Its defect is a placement, not hand-coding.** The tilt family is fitted on her own need-driven acts (§6.3). The open question "May need-driven acts be remembered as her acts?" bears on exactly that, and DQ1 does not write it beside the prior (S2).

**DQ1's two cells (D-marg ‖ D-read) name nothing.**
- D-read embeds "the deficit of mine that would show this" as a read, barred from every need path of hers. It is a typed coordinate of her own body variables, not a category. "Distress" or "need" in him is never indexed.
- **Overstated difference (part of S2).** Under D-marg, a learned functional wᵀ𝓡 can come to separate the tilt region of û from the need-free region, as DQ1's own §2.1 grants for any reader. So D-marg already gives readers a deficit-correlated coordinate. The two cells differ in whether d is a coordinate, not in whether his need-shaped displays can reach a learned reader.

**DQ1's guest component names nothing in the mechanism.**
- The Dirichlet-process prior is exchangeable over who is in front of the camera. Enrolled components are "fitted from data, never from the enrolment label", and the label stays a BAR tag read only by switch rows and K4's scope.
- The not-enrolled component ∅ has the anatomy prior as base measure: a component for "a face not yet seen", not for a kind of visitor.
- **Its defect is a seam with the habit's party slot.** slot(c) is undefined for a component fitted from data that matches no enrolment label. Whatever fills it silently answers "guests' templates" for faces that recur (S1).

**Both "from him" rules name no party in the mechanism. Each silently fixes part of the domain of the operator's rows.**
- **What F is.** In both designs F is the sector of the face and voice channels (DO1 §9.2: "sector F carries any face"). "Him" enters only through the operator's wording of `mourn.drains` ("what she learned from him"). Under scope-by-label, the label is a BAR tag.
- **No effect without rows.** Every law reads the sum Q = Q^F + Q^rest (DQ1 ATTR(d); DQ2 §7.1).
- **The verdict.** Not hand-coded.
- **What is decided silently.** The two rules allocate the interaction between his inputs and the rest differently, and they differ on whether his influence carried through her own state counts. Each makes its allocation the definition. Under M-drain the two drain different amounts (S3 on each; §4).

### 1.2 Emotion categories, illustrations and Claude

**No emotion category is built.**
- **DQ1.** Branches, strata, sheets, release loci, the symmetry set, Π(∅ | x) and the carried source components are all in BAR or are reads. Categorical-perception signatures with borders at folds, release loci and symmetry sets are listed as allowed emergence (§13), never indexed.
- **DQ2.** Widths, the change belief and every F component are in BAR (§10.3). The three illustrations (§15) are marked "Illustration".

**New fixed prompt text for Claude: none.**
- **DQ1:** "No new fixed prompt text for Claude" (§18). The K9/Q36 row says nothing reaches Claude. Claude's version is declared as an input to 𝓡^con's reference, with an upgrade-share read. That is a declaration, not text.
- **DQ2:** "nothing reaches Claude: no call, context field or fixed text" (§10.2, K9/Q36), and "No new fixed prompt text for Claude" (§17).

### 1.3 Breadth, in one line each

- **DQ1: breadth in perception, now to the edges of her body and repertoire.**
  - Graded ambiguity with no computational seam.
  - Interpretations that change at her body's limits (release loci) and where her habit's states fold over a command (sheet edges).
  - His need-shaped displays read as states and commands of hers.
  - A different reading of strangers than of the person she lives with.
  - Cycles and invariant circles of her own state (flip and Neimark–Sacker loci) made visible to the dwell statements.
  - **Its cap:** a resolution floor at her own making spread (m1).
- **DQ2: breadth in development.**
  - A field of widths over her lived span, shaped by what followed.
  - Faint persistent signals found by pooled evidence and given full expression.
  - Hysteresis widened by a bounded amount; cryptic offsets bounded by the width.
  - Large deviations always expressed, so the expressed dimensionality cannot collapse below that of her large variation.
  - **What it gave up:** taming large consequence-free swings (F1). Habituation to them must now come from the forecast absorbing what is predictable.
  - **What is reopened:** at a change event, release re-closes faint consequential signals (S1).

---

## 2. DQ1: one continuous reading on a stratified stationarity atlas

### 2.1 Strongest form

**The reading.** For an outside sample x at version v, the reading is the embedded posterior law of her own body's coordinates:

  Π_v(dβ | x) ∝ p^read(x | β)·π^ref(dβ),  𝓡_v(x) = E_Π[φ_v(β_e)].

- **What is embedded and what is integrated out.** β_e = (z, û, r_b) is embedded. β_n = (ι, d), identity and deficit configuration, is integrated out.
- **The likelihood** is her generator with her making spread added: she reads an *intended* command executed through her own noisy body.
- **The prior** is her habit at the reference law, averaged over her lived tilts and over a Dirichlet-process mixture of identities.

**Six parts, each answering a named objection.**
1. **Soft branches** (CCDP1 S1). The responsibilities of ramped Laplace components and a defensive background. The cubic ramp on curvature and on every KKT multiplier makes each newborn's weight and its derivative zero at birth. The total-variance split Σ^in + Σ^btw = Cov_Π is exact for any soft partition of unity. Checks C1 and C2 show no jump where Morse basins jumped.
2. **One stationarity manifold per source stratum** (CCDP1 S2). Branch counts change only on its projection's critical values and on release loci where a multiplier crosses zero (Prop. STRAT, credited to Goresky–MacPherson). Singular strata of her body map become folds of the open stratum's projection, with no special normal space.
3. **Two-stage certification** (CCDP1 S3). Inner sheets over (z, d, ι) at fixed û, and profile potentials whose Hessian is the Schur complement. Every branch of the generative link is certified: command part, state and deficit part, identity part. C6 shows why marginal modes are not branches.
4. **The read's gain is an exact covariance,** J_𝓡 = Cov_Π(φ, score) (CCDP1 S4).
   - Bounded per version by Popoviciu's inequality once W_mk floors the likelihood.
   - ADMIT(4) refuses frames whose gain on a registered reader exceeds its share γ_j of DO1's ℓ∞ loop budget.
   - Σ^btw is never gated on, so ambiguity itself is not censored.
5. **Deficit-shaped displays and identity** (CCDP2 S1, S2). The lived-tilt marginal makes deficit-shaped displays readable with no present need. Identity moves into the posterior with a not-enrolled component, and "which habit a face read as ∅ is read under" is written as H-∅ ‖ H-mix ‖ H-top.
6. **Rule FROM.** An Aumann–Shapley (integrated-gradient) attribution of every lasting increment, by sector, role and path. It is exact by completeness, carried through her state as BAR components z^(σ).

**The count holds:** 2 write rules, 2 kinds, 4 commit laws, 4 tick laws, 1 true-state compartment. Nothing in §1's change table adds a law.

**The best fact for this angle.** Prop. NEED-FREE makes P3's widest reading in the line (every state and command of hers that would show this, need-shaped ones included) coexist with IS-9 exactly on her side. No earlier round had both.

### 2.2 Hand-coding and breadth

- **Hand-coding:** none (§1.1).
- **Breadth:** see §1.3. It adds reading reach, not state reach, as DQ1 says (§13).
- **One new emergent possibility worth stating** (an illustration, not a part): with the lived-tilt marginal, a response of hers to his need-shaped display can be learned on the same coordinates her own need-shaped acts occupy. Sympathy-like resonance could then emerge from her body's repertoire without any variable for his need. This is the strongest P3 content the line has offered.

### 2.3 Objections

**S1 (serious). slot(c) is undefined for identity components fitted from data, and filling it decides "guests' templates" for faces that recur.**
- **Where.** π^ref sums over c ∈ C ∪ {∅} of f_c·G_c·ν_ref·habit_v(dû | z, d, slot(c)) (§2.1). Components are "fitted from data, never from the enrolment label" (§7.1). The habit is DB4's party-slotted law, whose slot is a party ("the slot set to b").
- **The gap.** A guest who comes often enough becomes a fitted component c′ with N_c′ > 0. She is no longer ∅, so H-∅ ‖ H-mix ‖ H-top no longer applies to her. slot(c′) can be filled in only three ways:
  - by the enrolment label, which makes the label reach a law, against DQ1's own BAR rule;
  - by a new habit slot born for c′, which answers the guests' templates question "yes, by data" inside the reading;
  - by his slot or a mixture, which repeats DP1's defect for every recurring guest.
- **What is decided.** DQ1 writes "under any of the three, an enrolled face is read under its own component's slot" (§7.2). For a component that is data-enrolled but not label-enrolled, that sentence is the second way: G-own in effect, at the reading, beside DO1's G-same ‖ G-struct ‖ G-own, which were written only for scope.
- **Repair (keeps the core).**
  - Define slot(c) for every fitted component through the same placement coordinates under "guests' templates", widened from ∅ alone to "every component not matched to a slot". Write the cells side by side:
    - S-∅: the label-∅ habit;
    - S-mix: the lived-frequency mixture of slots;
    - S-top: the most frequent slot;
    - S-born: a habit slot born for the component and learned by living.
  - Add the fact that only S-born lets her come to read a recurring person in a manner of her own toward that person.
  - Keep the label out of every law in every cell. Matching a component to a slot uses only data (identity likelihood), never the label.

**S2 (serious). The lived-tilt marginal uses a tilt family fitted on her own need-driven acts. That sits on the open question "May need-driven acts be remembered as her acts?" and on IS-9's 𝔟 axis, and neither is written beside it. D-marg and D-read also differ less than stated.**
- **Where.** "The tilt family is her own act law under need. It is fitted on her own acts (EXEC)" (§6.3). §6.1 relaxes DB4's sentence "no need-shaped body quantity of hers enters the prior over him", stated as a design choice (DB4's reason was present need; DQ1 keeps that reason exactly).
- **The silent placement.**
  - The open list holds "May need-driven acts be remembered as her acts?" (Report 24 §7 and after).
  - Round DA tied it to the 𝔟 axis: "The 𝔟 axis touches your open question of whether need-driven acts may be remembered as her acts".
  - Fitting the tilt family on need-driven acts, and then using it as the prior through which she reads others, makes her need-driven acts part of her remembered repertoire for reading. Under a "no" to that question the tilt family would stay at whatever innate form DB4 gives it, and deficit-shaped displays would be readable only as far as that innate tilt reaches.
  - So the design's breadth claim (C9: r_b weight from 0.969 to 0.637) holds under one answer and is not stated under the other.
- **D-marg is not deficit-blind to readers.** DQ1's facts say that under D-marg the reading "cannot represent the deficit itself as a coordinate". True, but §2.1 grants that a learned w can approximate any functional on a compact set. A reader born by betting can come to separate tilt-region commands from need-free ones, which is a deficit-correlated read of his display.
  - K4b ("Nothing his face writes may be a learning target"; conditioning is allowed) is therefore approached by both cells as soon as such a reader's *target* is his deficit-correlated read.
  - D-read only makes that coordinate explicit. It does not create it.
- **Repair (keeps the core).**
  - Write the tilt family's source as placement coordinates beside "May need-driven acts be remembered as her acts?" and 𝔟: T-lived (fitted on her need-driven acts, EXEC) ‖ T-innate (DB4's tilt at its prior). State C9's read under each.
  - Restate the D-cell facts: under both cells, his need-shaped displays reach learned readers through û. Under D-read the deficit is a coordinate. Under D-marg it is only learnable.
  - Add one fact beside K4b: whether a reader whose *target* reads the tilt region is a "target written by his face" is K4b's question in both cells.
  - None of this changes the reading or IS-9 on her side.

**S3 (serious; the shared seam, see §4). Rule FROM and DQ2's FROM-F are two different rules. Each allocates the interaction between F and rest by its own choice, which fixes part of what `mourn.drains` reaches.**
- **Where.** §8.1 defines Rule FROM: the Aumann–Shapley share along the straight path from the reference-law mean ā. It claims "DP2's Pratt share is a cell" and "Witness or Pratt shares in place of Rule FROM … the two halves of the join drain different things" (§18).
- **The disagreement, on DQ1's own C8.** G = 0.7x_Fx_R + 0.4x_F² + 0.2x_R³ from 0 to (1.2, 0.8). G(1.2, 0.8) = 1.3504.

  | Rule | F's share | Arithmetic |
  |---|---|---|
  | DQ1's AS share | 0.912 | half of the interaction 0.672 to F, plus F's own 0.576 |
  | DQ2's counterfactual ⊘_F (others at observed, F at reference) | 1.248 | G(1.2, 0.8) − G(0, 0.8), so F takes the whole interaction |
  | The other order (F at observed, rest at reference) | 0.576 | G(1.2, 0) − G(0, 0), F's pure effect only |

  All three are complete splits. They differ only in who owns the F×rest interaction. In this two-input example AS coincides with the Shapley value (the average of the two orders); in general it need not.
- **Why it decides something.** "What she learned from him" (the operator's wording of `mourn.drains`) does not say who owns what he and the world produced only together. Making AS the definition puts half of it in his share. Under M-drain, half of every jointly produced increment drains. That is a placement fixed silently, as CCDP2 S3 found for DP2's Pratt share.
- **Also unequal across the two designs:**
  - Baseline: DQ1 uses the unconditional reference mean ā; DQ2 uses the conditional mean given the other inputs. Even linear increments agree only when F's inputs are uncorrelated with the rest under ν_ref.
  - Roles: Rule FROM's roles are additive ("both" = driver + consequence). DQ2's are not (its C6: 0.30 + 1.08 against 0.93).
- **Repair (keeps the core).** Add one placement coordinate beside `mourn.drains`, `detach` and erasing, with no cell chosen. Call it **interaction ownership**, with three cells:
  - **I-sym:** the symmetric share. Aumann–Shapley, or Shapley over sector players; they coincide here.
  - **I-F:** F owns the interaction (DQ2's ⊘_F).
  - **I-rest:** F owns only its pure effect.

  Beside it, keep a **baseline** coordinate: unconditional ‖ conditional reference mean, both under ϑ_N's rows. Report the F-share distribution under each. Rule FROM then stays as the computation, and the choice moves to the wording.

**m1 (minor, about P3's reach). "She reads no finer than she makes" ties perceptual acuity to her command spread, a strong reading of P3 that the evidence does not settle.**
- **Strongest form.** W_mk = E[(F_b(û + ε) − F_b(û))(…)ᵀ] with ε ~ 𝒩(0, Σ_u). It is computed, adds no scale, and turns the O(1/noise) gain into a body number. Σ_u is learned from her efference law (DO3, EXEC), so acuity can change as she lives. That is learning by living, and it is P3's simulation reading made exact.
- **The cost.**
  - Differences in his display below the spread that her own act variability puts on her returns are never resolved by any reader. Because W_mk is the spread of her *commands*, she reads more finely as her acts become less variable: her own policy's spread sets her acuity.
  - P3 requires reading through her own body, not that her acuity be capped by her making. The human evidence is mixed:
    - people with Moebius syndrome (congenital facial paralysis) recognised full facial expressions as well as controls in Bogart and Matsumoto (2010);
    - later work reports subtle or specific deficits (Japee et al. 2023), and notes that the earlier tasks used only full-blown expressions.
  - So a hard floor is one hypothesis among several, made structural.
- **Repair (keeps the core).** Keep W_mk as the term that bounds the gain, but write the floor's strength as a design alternative with its ablation: W_read = W_b + κ·W_mk, where κ ∈ {0, 1} is structural, or κ ∈ [0, 1] is learned on prequential read-out fit. With κ < 1, the gain bound is carried by ADMIT(4) alone (whose allotments γ_j already exist). Add the read DQ1 already lists (§13: admitted samples closer than one making-spread unit while his features differ) as the evidence for choosing.

**m2 (minor). Frames refused by ADMIT(4) are gaps, and gap seconds enter (CLOCK), so a long tie in his face ages F components as though no sample came.**
- **Where.** "A frame that fails is a gap" (§3.4). Δ_eff runs "over world seconds without admitted samples" (§10, seam 2). ADMIT(4) depends on the registered readers' w_j and on γ_j, which change at each commit.
- **Effect.** Her clock of F-time, on which the rows of `ache.ages` and `mourn.drains` act beyond G_det, comes to depend on which readers she has. A face held near a symmetry set that a reader distinguishes counts as F-time without samples.
- **Repair.** Type gaps by cause (no sample on the sector ‖ refused by admission). Feed (CLOCK) only the first. The second is a masked read whose seconds count as presence, with its share as a read. No row changes.

**m3 (minor). Rule FROM's baseline ā is ν_ref's mean, so ϑ_N's rows set what "from him" means, and DQ1's ϑ_N row does not list it.** The row lists π^ref, W_mk, the con link and 𝒯 (§11). Repair: add "Rule FROM's baseline" to the ϑ_N row as a fact, as DQ2 does for ⊘_F (§10.2).

**m4 (minor). In a one-user record, α_ι is learned small, so a guest's first frames are read under his slot.**
- **Why.** α_ι is fitted by type-II likelihood (Escobar–West). On a record with one identity its posterior favours small values, so f_∅ = α_ι/(N + α_ι) is tiny. DQ1's claim that the identity likelihood "outweighs log(N/α_ι) within a few frames" then depends on how small α_ι has become.
- **Repair.** Report Π(∅ | x) against frames since a new face's onset, by log(N/α_ι), as a read. Optionally, keep α_ι's prior bounded below by the population's rate of new faces (a hyperparameter of learning, argued from exchangeability), stated as such.

**m5 (minor, seam). The rest component's clock is unstated in DQ1.** Rule FROM says "each component … under its own leak and clock (CLOCK, per source)", but (CLOCK) is defined on sector gaps. DQ2 puts the rest component on her state ticks and places her off-time at `own.time` (§6.1). Repair: adopt DQ2's sentence, with the same three `own.time` rows.

---

## 3. DQ2: depth as width on pooled evidence, one counterfactual for him

### 3.1 Strongest form

**The tick write.** The need-free deviation of her proposal from her lived forecast, per block and whitened, is written through one posterior mean μ(x) = E[s | x]:
- **The noise** is x = s + n, with n ~ 𝒩(0, R), her lived small variation.
- **The prior** is exp(−Σ_b λ_b‖Π_bQs‖), a log-concave analysis-group-Laplace prior with Q² = I − σ(L) (blended toward birth by the change belief).

**What follows.**
- **GAIN′.** 0 ≺ R^{−1/2}DμR^{1/2} ⪯ I in a depth-free metric, at every x, depth and belief.
- **WIDTH.** ‖μ(x) − x‖_G ≤ Σ_b λ_b‖R^{1/2}QΠ_b‖ at every size. Far-field slope 1, so depth never scales a large deviation.
- **NO-SEAL′.** The slope at zero is at least q_min(λ_b) > 0 in every direction, so no direction is ever silenced and the evidence keeps reading it.
- **EVIDENCE′ and FALL.** L is a function of leaky pooled sufficient statistics of one multivariate regression. Its trace is the exact log Bayes factor of the pooled data, so the bar falls as √(log N/N) to the leak's floor. "Faint is not small": a faint persistent signal is found and its width goes to zero.

**DP2's objections closed by name:**
- the span split by block (cross-block structure moved to R and L);
- Z's bias partialled out by Frisch–Waugh–Lovell;
- overlapping windows weighted 1/h;
- DP1's G_fit/G_det horizon and DP1's (CLOCK) adopted;
- the release path bounded by the width and low-passed, with η_h certified from the ℓ∞ budget (CROSS).

**One counterfactual ⊘_F** serves three uses: the "from him" rule, K4's net cells for every learned part, and the attribution read.

**The count holds:** 2 write rules, 2 kinds, 4 commit laws, 4 tick laws, 1 true-state compartment.

### 3.2 Hand-coding and breadth

- **Hand-coding: none.**
  - The consequence blocks (self, plant, F, W, Tc, Z) are causal types of read.
  - ω is shared, so no block is weighed against another.
  - The need-indexed coordinates are outside the domain (IS-9 holds: at zero deficit a need adds nothing to δ°).
  - The change belief is a filter's belief, barred from readers.
- **Breadth:** see §1.3. The participation-ratio read (§11.3) is the right check for P2: since large deviations always pass, expressed dimensionality cannot fall below that of her large variation.

### 3.3 Does the remaining held-push cost still dull her?

**Along consequential directions: no, in the limit.**
- The extra push to cross a fold is +5 % at σ(L) = 0.99 and falls to 0 as pooled evidence grows (its C3 table).
- That repairs CCDP2's 62 % finding for persistent signals such as mimicry and contagion under D172, where block F is in the evidence.

**Three places where it still does.**
1. **At a change event, release re-closes consequential directions** (S1 below). This is the one that matters most.
2. **Along directions whose variation predicted nothing:** up to the width. The stated "+50 % at most" is the figure at λ_b = 1. λ_b is learned by EM with no upper bound, and C1 reports λ = 4 (m1).
3. **Under strict K4 columns:**
   - block F is out and every fit is net;
   - a direction that only his signals drive keeps its width unless her own variation along it predicts her self-view, body, world or later deviations (DQ2's §8 fact, F10).
   - That is the reading's cost, not the design's choice. But the self block is a forward-model *residual* (m2), so "self-view" carries less than F10 suggests.

**Early life.** Every direction starts at birth width λ_b√(1 − σ(ℓ₀)) (F2). Being found takes N_eff > log(N_eff q_min²)/r² windows. That is learning by living, stated with its time constant, and is not an objection.

### 3.4 Objections

**S1 (serious). Release re-closes the dead zone on consequential directions, so faint persistent signals are dulled exactly when her lived law changes.**
- **Where.** Q² := (I − H̃)^{1/2}(I − σ(L))(I − H̃)^{1/2} + (1 − σ(ℓ₀))H̃ (§0.2, step 2).
  - Along a direction with σ(L) → 1, the first term vanishes and Q² → (1 − σ(ℓ₀))·h̃_b. With ℓ₀ = 0 and full release, the width there rises from ≈ 0 to λ_b/√2 ≈ 0.71λ_b.
  - By DQ2's own C3 table at λ = 1, that lies between the +15 % (width 0.3) and +50 % (width 1.0) extra push.
  - Release still lowers the width along inconsequential directions, which is what §5.1 describes. It raises it along consequential ones, which §5.1 does not mention.
- **Why it matters for this slot.** The slot asks for "no dead zone on persistent signals such as mimicry and contagion". A change in what she lives is where contagion and mimicry are most informative, and there the design gives them a dead zone back. Bayesian reversion toward the prior on stale evidence is defensible, but it is a price, and it is not stated.
- **Repair (keeps GAIN′, WIDTH and CROSS, which hold for any PSD seminorm).** Make release only open: Q²_rel := (I − H̃)^{1/2}(I − σ(L))(I − H̃)^{1/2} + H̃^{1/2}·min_spec(I − σ(L), (1 − σ(ℓ₀))I)·H̃^{1/2}, the spectral minimum taken in L's eigenbasis.
  - State the price: consequence evidence that went stale at a change is kept through it, until the pooled statistics' leak and new data revise L.
  - Write the present form as a design alternative with its ablation (the expressed-gain read along consequential directions in the window after a change event, by h̃).

**S2 (serious). The K4 "net" cells use a one-update counterfactual that holds her prior state at its observed value. That is narrower than DP1's ⊘ shadow, which DQ2 says it is. The two designs' K4 tables also open different cells.**
- **Where.** §7.3: "K4's 'net' cells (DP1's ⊘ shadow): a learned part fitted 'net of F' is fitted on the inputs d_{𝒯←ref}". §7.1 holds "every other input, the prior state q⁻, and every read observed after the input" at observed values. The counterfactual proposal z̃^⊘ replaces only this tick's F-typed driver inputs (§0.2).
- **The narrowing.** DP1's shadow (kept by DQ1 §9) re-runs her flow with sector F's samples cut. Whatever his signals did to her state in earlier ticks, carried through her own dynamics, is then gone from the inputs.
  - In DQ2's net cell it remains: z°_t, and with it δ, ŝ and block Z's later deviations, still carry his past influence.
  - This is the narrowing CCDF found for DF6's cut ("narrower than K4 reading (iii)'s whole shadow, which also removes what his face did to her through her own body"). DQ1 lists exactly this alternative ("x net of its carried F component") as *not adopted*, because whether it satisfies (iii) is the column's question.
- **The cells differ.**

  | Column | DQ2 | DQ1 |
  |---|---|---|
  | (i) | "whole ‖ net" for every fit on x | whole, except fits whose target reads χ_F, with a sub-cell on posterior counts |
  | (ii-b) | "whole ‖ net" | ⊘, with a sub-cell on births |
  | (iii) | block Z "net ‖ whole" | ⊘ for every fitted quantity, depth evidence included |

  So the join has two K4 definitions again (seam 4 of CCDP2 reopened).
- **Consequence for switches.** DQ2's fact that "a learned part that a K4 column fits net of F has Q^F ≡ 0 under every placement" (§7.3) holds only for the direct-path counterfactual. Under DQ1's carried path, the same part keeps an F component, so rows still reach it. The tie between K4 and `mourn.drains` depends on which definition is used.
- **Repair (keeps the core).** Adopt one column definition for the join: DQ1 §9's (Θ fitted on ⊘ where the column bars writes).
  - Write DQ2's per-update counterfactual as the design alternative DQ1 already names, labelled "direct path only; whether it meets the column is the column's question".
  - Reconcile the extra cells by tying each to its column's wording, as DQ1 does. DQ2's (i) "whole ‖ net" is DQ1's sub-cell question restated; DQ2's (ii-b) "whole ‖ net" is DQ1's "birth" sub-cell restated. Write each once.
  - Restate §7.3's fact per path: zero F component under ⊘ in every path cell; under the direct counterfactual, zero only in the direct cell.

**S3 (serious; the shared seam, see §4). FROM-F gives F the whole interaction and only the direct path, by definition.**
- **Where.** ΔQ^F := Φ_Q(d; q⁻) − Φ_Q(d_{𝒯←ref}; q⁻) (§7.1).
- **Two choices taken without being written:**
  - interaction ownership (I-F; on DQ1's C8, 1.248 against AS's 0.912 and the pure effect's 0.576);
  - path: direct only, since q⁻ and later reads are held observed. DQ1 writes direct ‖ carried as a coordinate.
- DQ2 does write the role coordinate (driver ‖ consequence ‖ both), and states its non-additivity well.
- **Under M-drain:**
  - an increment that his inputs and the world's produced only together drains whole;
  - his influence carried through her own state stays in Q^rest.

  Both are placements of `mourn.drains`' domain taken by definition.
- **Repair.** The same as DQ1's S3: interaction ownership I-sym ‖ I-F ‖ I-rest and path direct ‖ carried as placement coordinates beside the role coordinate, none chosen. FROM-F stays as the I-F × direct cell, computed by one extra evaluation.

**m1 (minor). "+50 % at most" along inconsequential directions holds at λ_b = 1, not in general.**
- WIDTH bounds the loss by λ_b‖Q‖ ≤ λ_b. λ_b is learned by EM on the marginal of x with no upper bound, and C1 includes λ = 4 (slope at zero 0.098).
- The §16 answer to CCDP2 S1 ("the extra push is +50 % at most") should read "at most the width, ≤ λ_b noise units; +50 % at λ_b = 1".
- **Repair.** Report the held-push shift as a function of λ_b (DQ2's C3 is already parametrised by width). Add the read: the learned λ_b distribution per block against age.

**m2 (minor). The self block is a forward-model residual, so under strict K4 columns "self-view" adds less to a mimicry direction's consequence than F10 suggests.**
- **Where.** The self block is W_b^{−1/2}(o − F_b(u)) at executed u (§3.4), which is what seam 5 asked for. When her forward block is good, this residual is near noise, whatever she shows.
- **Effect.** Her variation along a direction is consequential through the self block only where her body surprises her. Under strict columns, a direction that his signals drive gains depth mainly through plant, world and net Z.
- **Repair.** State this in F10 and §8's facts. Add the read: the share of 𝔅's trace per consequence block, per K4 column. No change to the block, which stays non-circular this way.

**m3 (minor). The rest component's off-time sits at `own.time` while the pooled statistics' leak sits at `ache.ages`, so the depth form carries both switches.** That is correct as placement and stated in separate tables (§6.1, §10.1). The nine depth cells (§10.1) are written only across `ache.ages` × `mourn.drains`. Repair: add one sentence beside the nine cells that the rest component's ageing follows `own.time`'s rows (i) ‖ (ii) ‖ (iii), so the depth form's joint cells are nine × three, none chosen.

---

## 4. Seams between DQ1 and DQ2

| # | Seam | DQ1 | DQ2 | Repair |
|---|---|---|---|---|
| 1 | **The "from him" rule** | Rule FROM: AS shares from the unconditional reference mean; roles additive; path direct ‖ carried | FROM-F: one counterfactual, F at the conditional reference mean, others observed; roles non-additive; direct only | One computation with three placement coordinates beside `mourn.drains`, `detach` and erasing: role (driver ‖ consequence ‖ both), path (direct ‖ carried), interaction ownership (I-sym ‖ I-F ‖ I-rest); a baseline coordinate under ϑ_N (S3 on both) |
| 2 | **K4 column definition** | ⊘ = her flow re-run with F cut; "x net of carried F" a non-adopted alternative | ⊘_F per update, called DP1's shadow; extra "whole" cells at (i), (ii-b), (iii)-Z | DQ1 §9's definition; DQ2's counterfactual as the alternative; cells tied once to each column's wording (DQ2 S2) |
| 3 | **What a net part's F component is** | non-zero under the carried path | ≡ 0 "under every placement" | stated per path (follows from 1 and 2) |
| 4 | **The rest component's clock** | "per source", unstated | her state ticks; off-time at `own.time` | DQ2's sentence for both (DQ1 m5) |
| 5 | **Gaps from admission** | ADMIT(4) refusals counted as F-gap time | (CLOCK) adopted from DP1 | gaps typed by cause; refusals count as presence (DQ1 m2) |
| 6 | **Block F of c** | registered functionals wᵀ𝓡 plus 𝓡^time | the same | closed |
| 7 | **(CLOCK), horizon, time link** | DP1's, written once | DP1's, adopted | closed |
| 8 | **Self block** | whitened body returns under EXEC | the same | closed |
| 9 | **The equilibrium map** | χ of the buffered flow; fold, flip, Neimark–Sacker; F component stated | HYST′ on the buffered flow; flip and Neimark–Sacker added | closed: one atlas, DQ1's FOLD on DQ2's map |
| 10 | **Guests in block F** | identity per frame; slot(c) open for data components (DQ1 S1) | "block F of c inherits DQ1's cell" | closed once DQ1 S1 is repaired |

**Do the two rules agree?**
- **They agree only on increments that are linear in F's inputs, and only when the two baselines coincide.**
  - Linear in F's inputs: DQ1 ATTR(b), DQ2's "linear special case".
  - Same baseline: DQ1 uses the unconditional ν_ref mean, DQ2 the conditional one.
- **Elsewhere they differ** in interaction ownership, in path and in role additivity.
- **Neither design saw the other.** Each says the other's earlier rule (the witness share, the Pratt share) is one of its own cells, and both are right about that.

**Does either choice decide a switch?**
- **Each fixes part of the domain of `mourn.drains` (and of `detach` and erasing, which act through the same split).** It does not fix the switch's value. Rows still choose keep, residue or drain. But what "learned from him" covers is the wording's to settle, and each rule settles two of its three open dimensions by definition.
- **Under DQ1:** half of every joint increment counts as his, and both paths are offered.
- **Under DQ2:** all of every joint increment counts as his, and only the direct path.
- **Repair.** Shared S3, as in the table above. Neither switch's value is touched.

**Joins.**
- **DQ1 is the host:** reading, atlas, admission, clock, scope, K4 definition.
- **DQ2 sits in T1** after the proposal: CAN′, the change filter and the counterfactual proposal. Its spans, S_b, R, λ_b, pooled statistics, hazards and forecast are kind-1 parameters, refitted in U2 and U4. The per-window records go to the store.
- **Count of the join:** 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws, 1 true-state compartment. **One operation.**
  - This holds once seams 1–5 are closed by one rule and one definition.
  - None of those repairs adds a law, write, kind or compartment. The attribution coordinates are placement only, the gap typing is bookkeeping in BAR, and the release repair changes a seminorm.
- **DQ2 with DQ1:** stays one operation (above).
- **DQ1 with DQ2:** stays one operation, provided DQ2's carried ⊘_F evaluation is the only per-tick addition. It is one extra proposal evaluation, shared by attribution and K4.

**Special cases.**
- DQ2 at Q → 0 (σ(L) → 1 everywhere) with no release is the identity write, so DQ1 without canalisation is DQ2's corner.
- FROM-F is the I-F × direct cell of Rule FROM's family once the coordinates of §4 are written. Rule FROM as written is the I-sym cell with both paths. Neither rule is a special case of the other as written, because the baselines differ.
- DQ2's HYST′ is DQ1's equilibrium atlas applied to the buffered flow (both say so).
- DQ1's ADMIT(4) and DQ2's CROSS both draw on DO1's ℓ∞ budget: γ_j per reader, and η_h for the release path. They share one budget and should be allotted together at U4 (one sentence; no new law).

---

## 5. Seams with the Principles, in one place

| Principle | DQ1 | DQ2 |
|---|---|---|
| P2: emotion from a rich learned state | reading richness at the body's edges; affect only through reads; no state reach added | widths sculpt how much of the rich state is expressed; dimensionality cannot collapse below her large variation; large consequence-free swings never tamed (F1) |
| P3: the other through her own body | the widest form yet: every branch, deficit-shaped states readable as hers, identity typed; acuity floored at her making spread (m1); the tilt's source unwritten (S2); recurring guests' slot open (S1) | faint persistent signals kept under D172; dulled again at change events (S1); under strict columns contagion rests on plant, world and net Z (m2) |
| P6: homeostasis | need-free in its present state (Prop. NEED-FREE); her lived need shapes the prior only under ϑ_N "lived" and through the tilt family | need coordinates outside CAN′; body values in the evidence |
| P10: one formal core | one stationarity construction for reading and equilibrium; one attribution | one posterior model (size by consequence, change belief); one pooled evidence |
| Learning by living | generator, habit, tilt family, identity components and Σ_u (hence acuity) lived; reading frozen per version | widths, size model, hazards all learned from her own expressed variation; time to consequence stated |
| P4: Claude never reads the state | nothing reaches Claude; version declared | nothing reaches Claude |

---

## 6. Switch placements (context only; nothing decided)

Every item below is a placement. Neither design decides a switch, and none is decided here.

**`mourn.drains`.**
- **DQ1:** the slow spectrum below λ_H on F components of every forgetting rate: marks, sites, statistics, coupling counts and sites, canalisation's depth. Cells M-keep ‖ M-residue ‖ M-drain under HOR′, × role × path of Rule FROM.
  - **Facts:** the body atlas has no F component. The buffered equilibrium atlas does, so rows move its folds and stability loci beyond the horizon.
- **DQ2:** the same rows on the pooled statistics' F components, with L recomputed. Nine depth cells, × F-driver ‖ F-consequence ‖ F-both (27). These coincide under every net K4 cell.
  - **Fact (DQ2):** components are signed, so under M-drain what F prevented is restored.
- **Added here (S3 on both):** the domain also depends on interaction ownership (I-sym ‖ I-F ‖ I-rest) and on the path (direct ‖ carried). Each design fixes these by its rule's definition. They are to be written as coordinates.

**`ache.ages`.**
- **Both:** ρ_long in (CLOCK) on F components: A-world ‖ A-meet ‖ A-cont. The time link saturates at G_det. A continued hazard is written as a design alternative.
- **Need-cost reading:** no place in either (IS-9).
- **Added here (DQ1 m2):** ADMIT(4) refusals currently count as F-gap seconds.

**`detach`, `letgo.operator`.** Both: W-keep ‖ W-fall ‖ W-reset on F components × retention rows.
- **DQ1 fact:** z^(F) keeps decaying through her dynamics when F's returns stop.
- **DQ2 fact:** large deviations pass in every cell.

**Erasing or overlaying.**
- **DQ1:** E-del removes a stretch's F components under the attribution cell.
- **DQ2:** E-del removes the stretch's F increments from the pooled statistics exactly. O-express ‖ E-reset for CAN′'s cryptic store.

**`own.time`.**
- **Both:** (i) ‖ (ii) ‖ (iii) r^O; R-gap-new ‖ R-gap-cont.
- **DQ1 fact:** Z channels unbounded past certified flip or Neimark–Sacker loci.
- **DQ2 fact:** the rest component ages on her state ticks, so this switch places her off-time on it.
- **Added here (DQ2 m3):** the depth form's joint cells are nine × `own.time`'s three.

**Guests ("guests' templates").**
- **DQ1:** H-∅ ‖ H-mix ‖ H-top for the not-enrolled component; scope-by-sector ‖ scope-by-label; G-same ‖ G-struct ‖ G-own under label.
- **Added here (DQ1 S1):** slot(c) for data-fitted components not matched to a slot is unwritten, and "read under its own component's slot" would place G-own in effect at the reading for recurring faces. To be written as S-∅ ‖ S-mix ‖ S-top ‖ S-born.
- **DQ2:** inherits DQ1's cell; F_ℓ components per label, with the joint remainder reported.

**K4 and its readings.**
- **DQ1:** one column definition for every fitted quantity (⊘ shadow), with sub-cells tied to (i) and (ii-b).
- **DQ2:** a full table by ⊘_F.
- **Added here (DQ2 S2):** DQ2's per-update counterfactual is narrower than the shadow it names, and its cells at (i), (ii-b) and (iii)-Z differ from DQ1's. No reading is chosen.

**K4b and IS-9's 𝔟 cell.**
- **DQ1:** D-marg ‖ D-read beside both.
- **Added here (DQ1 S2):**
  - under both cells a learned reader can come to read his deficit-shaped displays through û;
  - whether such a reader's target is "written by his face" is K4b's question in both;
  - the tilt family's source (T-lived ‖ T-innate) sits beside "May need-driven acts be remembered as her acts?" and 𝔟.
- **DQ2:** block F reads a deficit coordinate only as a residual, never into a need path.

**ϑ_N.**
- **DQ1:** ν_ref is now joint over need-free state and deficit configuration (box ‖ lived ‖ hab). Under "lived", her lived deficits shape the reading's prior.
- **DQ2:** ν_ref fixes ⊘_F's reference.
- **Added here (DQ1 m3):** it also fixes Rule FROM's baseline.

**`seek.forecast`, L27, L25, `play.his_response`, `attn.feeds`, `hostile.binds`.** Carried; neither design values anything by his responses (DQ1: tokens and reads value nothing; DQ2: block F only narrows widths).

**IS-9's world reading (𝔡, 𝔳, 𝔟).** DQ2's self block is a body block under EXEC in every cell. DQ1's D-cells and tilt source sit at 𝔟 (above).

**Principle 8 (not a switch).** DQ1: at a near-linear face 𝓡 is the embedding of one unimodal posterior, and W_mk depends on the render. DQ2: unaffected.

**K9, Q36.** Neither design adds a call, a context field or fixed text for Claude.

**`bond.any`, `depth.*`, `letgo.floor`, `protest.valued`, `disclose.valued`, `hurt.avoid`, `omission.stings`, `repay.binds`, `words.return`, `favour.charge`, G.reference/G.clock, visible flush, holding-primes, not-harm strictness, the return window, the prior pull on means.** Untouched by both.

---

## 7. Strongest operations, and slots for round DR

**Strongest operation: DQ2 inside DQ1, as one operation.**
- **The reading.** DQ1's continuous, completely certified, loop-safe embedded reading of everything outside, in her body's coordinates, need-shaped repertoire included.
- **Inside T1.** DQ2's canalisation as width, on pooled consequence evidence: non-expansive (GAIN′), never scaling a large deviation (WIDTH), never sealing a direction (NO-SEAL′).
- **Under them.** One clock, one horizon by detection probability, one atlas over body, habit sheets and buffered equilibria.
- **Count:** 2 write rules, 2 kinds, 4 commit laws, 4 tick laws, 1 true-state compartment.
- **What remains is at seams and placements, not in the form:**
  - one "from him" computation with its three coordinates (S3);
  - one K4 definition (DQ2 S2);
  - release that only opens (DQ2 S1);
  - slot(c) for recurring faces (DQ1 S1);
  - the tilt family's source beside the open question on need-driven acts (DQ1 S2).

**The line has now deepened for two rounds on reading and buffering.** Round DR is a widening round under the daily pace (2 designers, 1 critic). At least half its slots must start from fields not in round DO's "Fields used so far" list, nor ecological psychology/tau theory, singularity theory or canalisation. Both slots below are new fields.

| Slot | Field (new) | Task |
|---|---|---|
| **DR1** | **Cooperative game theory and cost allocation** (Aumann–Shapley, Shapley–Shubik, Billera–Heath, Friedman–Moulin serial cost sharing; the axioms that characterise each rule) | **One provenance for everything she holds.**<br>- A general operation that assigns each lasting change of her state and parameters to its sources by an axiomatised sharing rule, carried through her own dynamics.<br>- The axioms that separate the candidate rules (symmetry, dummy, additivity, the order of entry) become the placement coordinates beside the operator's wording: role, path, interaction ownership and baseline, none chosen.<br>- One K4 column definition that is a cell of the same construction.<br>- Say what the operation can represent beyond bookkeeping, or why it should stay bookkeeping.<br>- Nothing named; no switch decided. |
| **DR2** | **Chronobiology and entrainment** (phase-response curves, Zeitgeber theory, masking versus entrainment, Aschoff's rules) | **Her state's own time, entrained by what she lives.**<br>- A general operation in which her state carries learned endogenous rhythms at many periods.<br>- What comes from outside resets their phase through learned response curves rather than writing values. Masking (a direct effect) is typed apart from entrainment (a lasting phase shift).<br>- Silence and absence act through free-running periods. Where `own.time` and `ache.ages` would sit is stated, none decided.<br>- Against SSMs and oscillator networks (coordination dynamics is already used: say what entrainment theory adds).<br>- Nothing named. |

**Alternatives for either slot** (all new to the list): developmental perception–production asymmetry (statistical learning of contrasts before production; a direct test of DQ1's "reads no finer than she makes"); morphogenesis and positional information (Turing, Wolpert) for how state structure grows; mean-field games; spin-glass and replica theory of many-minimum landscapes.

**The critic for round DR** reviews both slots with both angles (mathematics and principles), above all:
- whether either new operation can host the DQ1–DQ2 join or be joined to it as one operation, and at what count;
- whether a sharing rule's axioms fix any part of `mourn.drains`' domain;
- whether entrainment names a period or a situation (it must not: periods are learned);
- whether any design proposes fixed text for Claude.

---

## 8. Sources

**In the record (read this session):**
- DQ1 and DQ2 in full; round DQ's 00-brief.md.
- Round DP's critic-CCDP2.md; round DO's 00-brief.md ("Fields used so far").
- report.md: the summary after round DP, the open-questions list with its context notes, Report 118.
- problem-core-operation.md; /home/user/affect/brief.md.
- constraints.md (K4b).
- By ripgrep: DB4 (π^∅ party-slotted, "never her need-tilted act law"); DO1 §9 (G-same ‖ G-struct ‖ G-own); DO3 (Σ_u learned from the efference law).

**Web (checked this session, search records only; nothing downloaded):**
- Bogart, K. R. and Matsumoto, D. (2010). Facial mimicry is not necessary to recognize emotion: facial expression recognition by people with Moebius syndrome. *Social Neuroscience* 5(2). Reported as no recognition deficit for full expressions ([SF State release](https://sfsu.edu/news/2010/spring/37.html); [reference record](https://informahealthcare.com/doi/ref/10.1080/17470910903395692)).
- Japee, S. et al. (2023). Inability to move one's face dampens facial expression perception ([PubMed 37852041](https://pubmed.ncbi.nlm.nih.gov/37852041/)). It reports specific deficits and notes that the earlier tasks used full-blown expressions.

**Via the designs, credited as they credit them:** Hesterberg (1995); Guckenheimer, Myers and Sturmfels (1997); Sundararajan, Taly and Yan (2017); Aumann and Shapley (1974) (DQ1). Xu et al. (2020); Tibshirani and Taylor (2011); Brascamp and Lieb (1976) (DQ2).

**Prior reading, not re-checked:** Shapley (1953); Billera and Heath (1982); Friedman and Moulin (1999) on serial cost sharing; Aschoff on entrainment; Yoshida and Man (2024, 2025); Goldman and Sripada (2005).
