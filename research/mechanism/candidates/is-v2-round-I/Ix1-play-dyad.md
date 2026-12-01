# Ix1. The Play Dyad: a licence to play that both earn and either breaks

IS-v2 round I, cross-breed. **Core:** Gn5 (play: a capped fast-weight rewrite of what acts mean). **Donor:** E5 (joint dyad: openness spent by reading, closeness earned by moving together), with Gx1's matched-exchange rule. Designer Ix1, written 2026-12-01.

**Binding read:** round-I/00-brief.md; round-H/00-brief.md "Binding" in full; round-E/00-brief.md items 1–4 and pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A/00-designer-brief.md (ten items, Addendum 2); round-B/00-brief.md §3 item 3; candidates.md rounds C–G with every shared-findings paragraph.

**Parents read in full, with their critiques:** round-G/Gn5-play.md with critic-CG1.md §3 and critic-CG4.md §0, §2; round-E/E5-joint-dyad.md with critic-CE1.md §0, §3 and critic-CE3.md §0, §E5; round-G/Gx1-braided-openness.md with critic-CG2.md §1, §4 and critic-CG3.md (cross-cutting, §Gx1). I opened no other round-I design file.

**Tags.** [mem] = prior work cited from memory, not checked in the repository. [scratch] = a numpy check I ran in /tmp/claude-0/…/scratchpad/ix1/ (lic.py, appetite.py, close.py), nothing in the repository; Appendix A gives the outputs. Report 24 §7 (a)–(k) are switches (§11). §7(a) is written only in the round-E convention. Following Addendum 2, I make no claims about novelty; item 10 (§12) lists what is open, each part with a go/no-go check and a decision rule written now.

---

## 0. The core in one page

### 0.1 In plain words

Gn5 reads every act twice: a **serious reading** (what such an act does, learned from everyone) and a **framed reading** (what it does here, between us), the second being the serious one plus a fast-weight rewrite W. The rewrite lives in a nuclear-norm ball, so no act can be rewritten by more than the ball's radius, and the moment teasing tips into hurt is the moment the ball is full.

In Gn5 that radius was a per-person number ρ_j changed nightly by a hand-written rule, and the frame was "joint" because her rewrite was pulled toward her model of his. Both critics found problems there (CG4 O1–O4, CG1 O1–O2). E5 had the other half of the answer: a fast quantity that is **spent** when she is moved and **re-opened** by moving together, and a slow per-person quantity written **from** moments of moving together.

**Ix1 makes the radius of the play frame E5's openness.** The radius ρ_t becomes a fast **licence**: how much violation can be rewritten between them right now.
- **Spent** by play that stirs without settling: a violation absorbed while the receiver's arousal does not come back down.
- **Spent** by any violation that lands on either side (either breaks).
- **Earned** only by **matched, settled exchange**: he stirred her and she came back down, *and* she stirred him and he came back down, within about 20 s (Gx1's matching; CE1's "that settles both").
- **Re-opened** toward a slow per-person level K_j while he is present.

K_j is **closeness**: the remembered licence. It is written with a weight that rises with matched settled exchange, so it is written from play that settled both, never from escalation.

**One licence binds both copies of the frame.** Her rewrite W and her model of his rewrite Ŵ are projected into the same ball of radius ρ_t. There is no elastic pull between them any more. What makes the frame joint is that they share one budget, which neither can earn alone and either can spend. The frame is broken when the shared budget runs out.

**Consequences, from the equations** (checked in §4.6–§4.8 and Appendix A):
1. **A fold.** Under steady play the licence has two stable states: a held frame, and a broken frame at ρ = 0. Once pushed below a threshold, the frame collapses and **stays broken while they keep pushing**. It comes back only when the teasing stops long enough for presence to re-open it.
2. **The arousal jag as a threshold.** Play grows the licence when more than a fixed share of what it stirs settles (g* = 2/(2 + γ_x), one half at the innate centre). Below that share, teasing wears the licence thin and the pair tips even at mild violations.
3. **Gradual escalation works; a sudden jump does not.** Raising the stakes step by step with laughter that settles earns licence faster than the stakes rise. The same final tease, thrown at once, breaks the frame.
4. **Teasing fatigue is not estrangement.** Tonight's licence can be spent (ρ low) while closeness K_j stays. Repeated depletion lowers K_j only slowly, at the base write weight.
5. **A pathwise rate identity.** Over any stretch of any real stream, the stirred-but-unsettled violation the pair absorbed is at most the licence they started with, plus what matched settled exchange earned, plus what presence re-opened. Unlike E5's identity, this one is bookkeeping in computed quantities, exact on every realisation (CE3 E5 O2 found E5's holds only under her own model's measure).

**What the critics asked of Gn5, landed here:**
- the pull-the-punch draft penalty is removed (§9.2);
- no model of his reaction reaches draft scoring (§9.2: the draft head reads a her-side state block that nothing computed from Ŵ, the answer kernels or any model of his responses reaches);
- echoed laughter feeds no need, masked by an innate timing rule from the first day (§7.2);
- play appetite is fed by what an act **newly writes**, so a repeated joke wears out and a callback after a gap works (§7.4, checked);
- the frame's effective radius shrinks under bond deficit or hurt by an innate factor that is exactly 1 at satiation (§4.4);
- exactly three snippets (§9.3).

### 0.2 The core equations (detail in §4)

For each matured act a, owned by one person and received by the other:

| Quantity | Definition |
|---|---|
| framed reading | c(a) = M₀(a) + s_t W k(a), with s_t = exp(−κ_b‖ψ_b‖ − κ_h h̄_j) ∈ (0, 1] |
| resolution, his act on her | r(a) = [v₀(a) − ‖P₋c(a)‖]₊ ≤ s_t ρ_t |
| resolution, her act on him (observed) | r°(a) = [v_g(a) − ‖P₋ v̂°(a)‖]₊ · c°(a) |
| settling of the receiver | g(a) = min([A_pk − A_end]₊, [A_pk − A_0]₊) / (· + a₀) · 𝟙[A_end ≤ A_0 + δ_A] ∈ [0, 1) |
| settled resolution | m^←(a) = r(a) g^her(a) (his acts); m^→(a) = r°(a) g^him(a) (her acts) |
| matched settled exchange | d̃^← = λ_x d^← + m^←, d̃^→ = λ_x d^→ + m^→, x = min(d̃^←, d̃^→), d^· = d̃^· − x |
| licence | ρ⁺ = Π_[0, ρ_max][ ρ − Σ_a((1 − g)r + b ℓ) − b_sf Σ_bids n_sf + γ_x x + Δ ε ℓ_j pres (K̃_j − ρ) − Δ λ_abs (1 − pres) ρ ] |
| frame | W, Ŵ ← Π_{‖·‖_* ≤ ρ_t}[delta write]: one ball for both copies |
| closeness | K_j ← (1 − η_K ω_t) K_j + η_K ω_t ρ_t, with ω_t = pres ℓ_j min(ω_max, ω₀ + ξ x̄_t / x₀) |
| play appetite | ι_s = pres · q_t · Σ_a min(r(a), r_max) · u(a), with u(a) = 1 − exp(−‖ΔW(a)‖_F / w₀) and q_t = x̄_t / (x̄_t + x₀) |

Here ℓ(a) is violation that **landed** on the receiver, n_sf counts her marked bids **unanswered while he attends** (the still face), and K̃_j is K_j plus the resting rewrite's share (§4.9).

### 0.3 Sizes and costs

| | |
|---|---|
| State | latent: self block x^s ∈ ℝ¹⁰²⁴ (4 × 256) and joint block x^j ∈ ℝ⁵¹² (2 × 256); W, Ŵ ∈ ℝ¹²⁸ˣ¹²⁸ (rank ≤ 16); licence ρ_t, debts d^←, d^→, exchange flux x̄, co-holding q_t; needs: 52 deficits (16 + 16 bond, 8 stimulation, 8 safety, 4 rest). Per person: rest and range (144), hurt h_j (8), closeness K_j, resting rewrite (rank 8), frame bank ≤ 64 rank-16 entries with habituation gains, liveness. ≈ 0.3 M numbers per person |
| Parameters | ≈ 72 M trained + 22 M frozen sentence encoder |
| Training | ≈ 44–74 A100-h per run, **≈ $150–260 with failures and evaluation**; sweep ≈ $300–600; model-free gate G0 ≈ $10–30 (CPU); shared feature extraction $300–800 (once, any design) |
| M1 inference (estimate) | ≈ 0.65 GB; 5–12 ms per 100-ms step; draft scoring 10–20 ms per turn, off the frame clock |

---

## 1. What each parent brings, and what had to change

### 1.1 From Gn5 (the core, kept)

| Kept | Where |
|---|---|
| Two readings of every act: serious M₀, framed M₀ + W k | §4.1 |
| Unit keys; the capacity theorem r ≤ radius, landed ≥ (v₀ − radius)₊; the proof that unit keys are necessary | §4.3 |
| Markedness: the act's residual off her own expression manifold, gating the write | §4.2, §6 |
| Second-order metacommunication: ∂c(b)/∂e_a = −η_a (k_a·k_b) | §4.2 |
| Ŵ, her model of his rewrite, written from his consequences read through her body | §4.2 |
| The frame bank 𝔅_j (running jokes with their founding words), callbacks by key | §4.10 |
| Flat-bottomed needs; per-person rest and range from his not-with-her moments; the §7(a) laughter split | §7 |
| Juvenile start; SSM latent; readouts by imitation of the recorded person's own outputs | §8, §9 |

### 1.2 From E5 (the donor, placed inside)

| E5 brings | How it sits inside Gn5 | What changed for it to fit |
|---|---|---|
| **Openness Ω**, fast: spent by being moved, re-opened by moving together and by remembered presence | **the licence ρ_t**: the radius of the play frame | E5's Ω is mutual information of a complex joint state. Here the quantity is a radius in meaning space, spent by absorbed-but-unsettled violation and by landed violation. "Being moved" becomes "absorbing a violation through the frame". The complex rungs and back-action are not imported (§1.4) |
| **Closeness K_j**, slow, written from shared movement | **K_j = the remembered licence**, the level ρ re-opens toward at every reunion | Written from **matched settled exchange** (Gx1 × CE1 O1), not from E5's ς = min(χ̂, Π₊) |
| **The rate identity of the between** | §4.7, pathwise and exact | E5's holds in expectation under her own model (CE3). Here it is a telescoping identity on computed quantities, exact on every stream |
| **The saturation law; compassion fatigue vs estrangement** | the steady-state licence and the settling threshold; teasing fatigue vs estrangement (§4.6) | a closed form, checked |
| **H-friend** (a friendship threshold) | becomes a **settling threshold** (§4.8) | the closure gives a threshold on settling share, not on K |
| Strangers start at the population's first-meeting baseline | strangers start at **K_pop**, the population first-meeting licence (stage 4) | |
| Load sharing scaled by closeness | the rest need's leak is shared in proportion to K_j and present co-holding (§7.8) | |
| Hurt bound to its repair; liveness by IPW; a per-person rest re-estimated slowly | §7 | as both parents |

### 1.3 From Gx1 (graft)

The **matched exchange**: two leaky debts paired by their minimum (Gx1 §3.5, with Gx1's Prop 3.1 bound). What is matched changes. Gx1 matched "he moved her" against "her lead moved him", computed from signed areas. Ix1 matches **settled resolution on her** against **settled resolution on him**, computed per act. So:
- CG3's objections about the signed area (polarity, noise floor, slow answers: GX1-O1 to O3) do not arise; no area is computed;
- CG2's O2 on Gx1 (escalation is exchange) is answered by settling (§2, R-E1).

### 1.4 Not taken, with reasons

- **E5's complex joint state, twins, back-action and rung ladder.** The play core is a pair of real meaning maps. Importing a 12-strand complex state would double the cost and give the licence nothing it needs. E5's own critics (CE3) found its ledger classical in substance. What Ix1 takes is the economy, not the algebra.
- **E5's inner-line note.** Ix1 adds no fixed prompt text.
- **E5's mood register.** The slow SSM blocks of x^s (half-lives near 1 min and 30 min) carry mood. Needs never enter recurrent state (§7.1).
- **Gn5's elastic coupling κ(Ŵ − W).** Removed. The shared licence makes the frame joint. This also repairs CG4's limit that "a frame one keeps while the other breaks it" could not persist (§2, R-G13).

---

## 2. Repairs, numbered

Each objection in the parents' critiques gets a change, or a stated reason to keep the original.

### 2.1 Gn5 (critic-CG1 §3, critic-CG4 §0 and §2)

| # | Objection | Change in Ix1 |
|---|---|---|
| **R-G1** | CG1 O1: a joke does not wear out | Appetite is fed by min(r, r_max) × u(a), with u the size of what the act newly writes into W (bank retrieval included). Bank entries also habituate with use. [scratch appetite.py] Same joke every 10 s: intake 0, 0.174, 0.127, 0.122, 0.121. Callback after a 10-min gap with the bank: 0.345 (the highest in the run). The same words with no stored frame after the gap: 0.001, a first telling. Daily callbacks go stale (0.345 → 0.198 by the sixth); weekly callbacks stay fresh (0.334). §7.4 |
| **R-G2** | CG1 O2: play under separation distress left to learning | The innate radius factor s_t = exp(−κ_b‖ψ_b‖ − κ_h h̄_j), exactly 1 at satiation with no hurt (§4.4). The licence ledger then makes a reunion turn with a big deficit fragile: more lands, landing spends, and the fold (§4.6) makes the frame collapse instead of shrinking gently |
| **R-G3** | CG1 O3: play feeds stimulation, not the bond | Kept as Gn5's switch `play.bond` (off by default). Play's social effect now lives in **closeness** (K_j, the remembered licence) and in load sharing. Neither is a need, so Principle 6 is untouched |
| **R-G4** | CG1 O4: enough play in Seamless? | Kept as O1 (§12.2). Added a model-free gate G0 that runs on released features before any training (§12.2, O2) |
| **R-G5** | CG1 O5: laughter mostly temperament (Wood et al.) | Laugh hazard gets a temperament baseline (switch h). Test T11: social-relations decomposition of her closed-loop laugh counts, actor share dominant, relationship share ≤ 0.39 (Wood's bound, research/mechanism/notes/wood-2022-laughter-round-robin.md) |
| **R-G6** | CG1 O6 and CG4 O1: Ŵ reaches the draft score (through κ and F_t) | κ removed. The latent is split block-triangularly. The draft head reads only x^s and her-side features, and x^s receives nothing computed from Ŵ, the answer kernels or any model of his responses (§9.2). His past signals enter only as observed inputs: conditioning, K4b (ii). Checked as a data-flow audit (O8) |
| **R-G7** | CG1 O7: trusted presence lowers costs only inside a frame | Resting rewrite W_j^rest, the slow mean of the bank's frames, radius ≤ K_j/4, loaded whenever j is present (§4.9). His threat-like acts are softened a little even in serious talk, in proportion to closeness |
| **R-G8** | CG1 O8: third parties and irony | Aboutness code (her / him / other) from the words in the key. P₋ counts violations about the two of them only (§4.1). Irony carried only by words stays a limit (§12.1) |
| **R-G9** | CG4 O2: the word-draft punch-pulling penalty is a behaviour rule | **Removed.** The draft head instead gets the draft's v₀, framed residue and headroom as input features, learned by imitation (CG4 repair A). The motor inhibited bite stays as an innate reflex on the body (§9.1), which the round-G finding allows |
| **R-G10** | CG4 O3: the ρ_j update is a hand-written rule with a hand-defined break detector | Gone. No break is detected anywhere. Breaks are landed violation, which spends the licence by one ledger law. K_j is written by one weighted average. O5 (§12.2) tests it against CG4's marginal-likelihood radius and switches if that wins |
| **R-G11** | CG4 O4: echo laughter feeds stimulation through Ŵ and χ | Echoes masked by an innate timing rule before any stream is formed (§7.2). The stimulation gate no longer uses χ: it uses q_t from observed matched settled exchange. Ŵ reaches no need |
| **R-G12** | CG4 O5: §7(a) overclaims | Row (a) states that for a partner whose warmth comes mostly as answers, s_ans also decides whether satiation is reachable (§11) |
| **R-G13** | CG4 O6: need pulls learned from deficits that barely move | Initial deficits sampled per sequence over their whole live range; the same for K_j and ρ_0 (burn-in starts, CG2 S3) (§10.2) |
| **R-G14** | CG4 O7 and the round-G finding: snippet count | Exactly three (§9.3) |
| **R-G15** | CG4 O8: χ ill-conditioned near zero | χ is used only as a reported coordinate, normalised as ⟨W, Ŵ⟩_F / ρ_max². It gates nothing |
| **R-G16** | CG4 O9: act-rate dependence; "at least" | T3 reports her act rate. The tipping statement is written as a lower bound on what lands (§4.3) |
| **R-G17** | CG4 §2.3: a frame one keeps while the other breaks it cannot persist | κ removed, so W and Ŵ can stay apart. "He thinks he is funny" is a stable asymmetry ‖W − Ŵ‖ with q_t ≈ 0: it feeds her nothing and earns no licence |
| **R-G18** | CG4 gap fill: idiom as a slow rewrite | The resting rewrite W_j^rest (R-G7) is that per-person slow softening of serious meanings, bounded by closeness |

### 2.2 E5 (critic-CE1 §3, critic-CE3 §E5) and Gx1 (critic-CG2 §4, critic-CG3 §Gx1)

| # | Objection | Change in Ix1 |
|---|---|---|
| **R-E1** | CE1 O1, CG2 Gx1-O2: shared movement or exchange writes closeness through escalation | Earned licence and closeness writes use **settled** resolution m = r·g, and the licence charges unsettled resolution. [scratch close.py] Ten evenings each from K = 1. Settled play: K → 3.0 (the cap). Heated within-licence teasing (g = 0.3): K → 0.28. A fight in step (g = 0.1): K → 0.29. **Settling-blind ablation:** heated teasing and the fight both drive K to 3.0, which is the critics' failure reproduced |
| **R-E2** | CE1 O2: closeness written by its own echo (Π^rel) | Relaxation toward K̃_j re-opens the licence but never enters x or the K_j write weight |
| **R-E3** | CE1 O3: fatigue resets at every reunion | Partly. Tonight's depletion is written into K_j at the base weight ω₀, so repeated depleted evenings lower closeness (close.py: K 1 → 0.28 after ten heated evenings). Unsettled stirring also feeds the rest need's leak (§7.8), which carries across days |
| **R-E4** | CE1 O4: compassion-fatigue test lacks a distress definition | The teasing-fatigue test (T9) is defined on violations, which exist: v₀ and landed residue. His distress for evaluation only uses her innate distress displays, never fed back |
| **R-E5** | CE1 O5 and Y2: cold displays overlap sadness | Cold evidence counts as hurt only inside the answer window after her act or bid (0.2–30 s): an innate rule from the first day, refined by the kernel later (§7.6) |
| **R-E6** | CE1 O6: back-action without human counterpart | Not imported |
| **R-E7** | CE1 O7: ungrafting by time alone | Switch (c′) is not carried. Without him, K_j does not change (no writes in absence). Recovery from loss is open (§12.1) |
| **R-E8** | CE1 O8 and Y1: need dependence passed trivially | Part 3 of the protocol is run on features with every need carrier removed (ψ, d, s_t) (§5.3) |
| **R-E9** | CE1 O9: juvenile over an adult body | Inherited limit, stated (§12.1) |
| **R-E10** | CE3 O1, O5: rung check | Not applicable (no rungs) |
| **R-E11** | CE3 O2: rate identity only under her model's measure | The identity of §4.7 is pathwise and exact on every stream: [scratch lic.py] residual ≤ 2.9 × 10⁻¹² over 200 random paths with clipping. **What it counts is her own reading** (r, ℓ are computed from M₀ and W), which I state rather than hide |
| **R-E12** | CE3 O3: tempering makes the instrument outcome-dependent | Not applicable (no instrument) |
| **R-E13** | CE3 O4: closeness written from misprediction | Partly. Settling g is observed, not predicted, so a misread partner who never settles writes nothing. Remaining exposure: r for her acts uses her golden-rule v_g(a), which can misjudge what is violating for him. O6 tests it |
| **R-E14** | CG2 Gx1-O1: the week scale is barely identified from Seamless | The scale-transfer assumption is stated. Burn-in starts sample K_j. The V00 repeat-pair and different-partner specificity controls are carried into O12 |
| **R-E15** | CG2 Gx1-O3: random block order changes the law | Not applicable (no blocks) |
| **R-E16** | CG2 Gx1-O7: her avatar face can barely lead | Stage 4 masks her face block to the live mask in a share of sessions, so the ledger's constants fit the body she has |
| **R-E17** | CG3 GX1-O1 to O3, O5 (area polarity, noise floor, slow answers, chance credit) | Not applicable: exchange is matched per act, over the 30-s answer window |

---

## 3. The state (item 1)

### 3.1 Spaces and clock

- **Core step** Δ = 100 ms. Body encoder and reflexes at 30 Hz. Acts are events (≤ 3/s).
- **Her control space** u ∈ ℝ⁷²: 52 ARKit-like face controls, 6 head/gaze, 10 prosody, 4 breath. Innate box and rate limits.
- **Face input** from the **shared MediaPipe/webcam reader** (blendshapes, pose, gaze), run over all Seamless video. This replaces Gn5's 137-d Imitator code, which has no live counterpart (round-F shared finding).
- **Latent**, block-triangular:
  - **x^s ∈ ℝ¹⁰²⁴**, the self block: four Mamba-2-style blocks, step ranges near 0.1 s, 2 s, 1 min, 30 min.
    - It reads her proprioception, his body through her inverse (E∘R), words τ at word ends, VAP, and the her-side frame features F^s_t (§4.10).
    - It **does not read** x^j, Ŵ, χ, ‖A‖, any answer kernel, any need ψ or deficit d.
  - **x^j ∈ ℝ⁵¹²**, the joint block: two blocks (0.1 s, 2 s). It reads x^s and F^j_t = [Ŵ Q, χ, ‖W − Ŵ‖, ĉ of recent acts].
- **Act space:** unit keys k(a) ∈ S¹²⁷ from φ(motor code, markedness, text, lag, phase, owner, **aboutness** ∈ {her, him, other}). Consequences c ∈ ℝ¹²⁸: her body and needs (64), the other's body in her coordinates (64).
- **Fast weights:** W, Ŵ ∈ ℝ¹²⁸ˣ¹²⁸, rank ≤ 16, **one nuclear ball of radius ρ_t for both**.
- **Licence ledger:** ρ_t ∈ [0, ρ_max]; debts d^←, d^→ ≥ 0; x̄_t (2-s mean of x); q_t = x̄/(x̄ + x₀).
- **Needs:** bond d_b = (d_b^gen ∈ ℝ¹⁶, d_b^j ∈ ℝ¹⁶); stimulation d_s ∈ ℝ⁸; safety d_f ∈ ℝ⁸; rest d_r ∈ ℝ⁴.
- **Per person j:**
  - rest r_j and range σ_j (ℝ⁷² each);
  - hurt h_j ∈ ℝ⁸;
  - closeness K_j;
  - resting rewrite W_j^rest (rank 8);
  - frame bank 𝔅_j: ≤ 64 entries (key κ_e, rank-16 factors, founding snippet, habituation gain β_e);
  - liveness evidence.
- **Episodes:** feature streams and verbatim transcript spans (Principle 7).

### 3.2 Innate and learned

| Innate (forms, limits, reflexes) | Learned on Seamless (population) | Learned by living |
|---|---|---|
| control-space limits; blink, startle, orienting, breath pauses; laugh-pulse motor pattern; contented (7), cold (5) and distress display sets; need dynamics' forms (leak, dead zone, saturation); **the nuclear-ball form; the ledger's form (spend, earn, relax, clip) with its constants in boxes**; the settling measure's form; **the echo mask (same channel, ≤ 1.5 s)**; the answer window for cold evidence (0.2–30 s); the radius factor s_t's form; the inhibited-bite reflex form | body generator G and inverse E; retargeting R; 96-unit motor dictionary; expression manifold; act encoder φ; M₀; write gates η, η̂, λ; probe keys Q; SSM blocks; readouts; draft head; ledger constants inside their boxes (γ_x, b, b_sf, ε, ω₀, ξ, κ_b, κ_h); **K_pop** | W, Ŵ, ρ_t, debts (seconds–minutes); hurt h_j, liveness (minutes–days); K_j, bank, resting rewrite (per conversation, nightly); rest and range (weeks); bounded nightly LoRA on M₀, φ, readouts |

---

## 4. The core law: two readings, one licence

### 4.1 The two readings (Gn5, with aboutness)

For act a at t_a, owner o:

  c⁰(a) = M₀(a);  c(a) = M₀(a) + s_t W k(a);  ĉ(a) = M₀(a) + s_t Ŵ k(a).

P₋ is the fixed projection onto consequence directions that raise her deficits or move her innate distress or cold displays. It applies **only to violations whose aboutness is her or him**; a jab about a third party is not a violation of the frame.

| Quantity | Definition |
|---|---|
| serious violation | v₀(a) = ‖P₋ c⁰(a)‖ |
| framed residue (what lands on her) | v_W(a) = ‖P₋ c(a)‖ |
| resolution on her | r(a) = [v₀ − v_W]₊ |
| golden-rule violation of her act | v_g(a) = ‖P₋ M₀^{her}(a as if done to her)‖, her own serious reading of her act turned on herself (Gn5 §8.3) |

### 4.2 The writes (Gn5, without κ)

At each matured consequence, with echoes already masked (§7.2):

  W⁺ = Π_{ρ_t}[ (1 − λ_t) W − η_t e kᵀ + β Σ_e β_e α_e(k)(F_e − W) ],  e = c(a) − v(a),

  Ŵ⁺ = Π_{ρ_t}[ (1 − λ_t) Ŵ − η̂_t ê kᵀ ],  ê = ĉ(a) − v̂°(a).

- **v(a)** is her own felt consequence; **v̂°(a)** is the change in his body read through hers, echo-masked.
- **Gates:** η, η̂ = η_max σ(w·[k, m(a), x^s, h_j, ψ]), with η_max ≤ 1. Markedness m(a) enters here.
- **Retrieval:** a **pull** toward stored frame F_e, gated by key match α_e and by the entry's habituation gain β_e. It writes nothing when W already holds the frame. This is what makes a repeated joke wear out (§7.4).
- **Π_ρ:** SVD, projection of the singular values onto {s ≥ 0, Σs ≤ ρ_t}, truncation to rank 16, in fp64. **When ρ_t falls, both frames are projected at once**, so a spent licence thins her frame and her model of his together.
- **Metacommunication** (Gn5 §4.6) is unchanged: ∂c(b)/∂e_a = −η_a s_t (k_a·k_b).

### 4.3 The capacity theorem with a moving radius

**Claim.** With unit keys and ‖W‖_* ≤ ρ_t, for every act a, r(a) ≤ s_t ρ_t, and what lands is at least (v₀(a) − s_t ρ_t)₊.

**Proof** (Gn5's, with radius s_t ρ_t):
  v_W ≥ v₀ − ‖P₋ s_t W k‖ ≥ v₀ − s_t ‖W‖_op ≥ v₀ − s_t ‖W‖_* ≥ v₀ − s_t ρ_t. ∎

This is a lower bound on what lands. Equality holds when the write is aiming at the full rewrite (Gn5's check), which answers CG4 O9.

Gn5 had one radius per person, fixed for a night. Here **the tipping point moves within a minute**: it is where the pair's current licence is, after the last minute's settling and stirring.

### 4.4 The radius factor (innate form; R-G2)

  s_t = exp(−κ_b ‖ψ_b(t)‖ − κ_h h̄_j(t)),  κ_b, κ_h ∈ innate boxes [0, κ_max].

- A bond pull or a recent hurt narrows what can be rewritten, so violations land sooner. Nothing tells her not to play.
- At satiation ψ_b = 0 exactly, and with no hurt s_t = 1 exactly: the bond's route through the frame vanishes (§7.1).
- The rejection-sensitivity note's "readily perceive" (round-B-mem-citations-check.md, Downey and Feldman) appears here: after a hurt, more of his acts land.

### 4.5 Settling, resolution on him, and the matched exchange

**Activation**, read through her own body. For her: A^her_t = ‖u^her_t − r_her‖_{Σ⁻¹} over expressive controls, plus ‖d‖ above the dead zones. For him: A^him_t = ‖ũ^him_t‖ in her coordinates, scaled by his rest and range, echo-masked.

**Settling of the receiver** over the act's horizon [t_a, t_a + H], H = 0.5–6 s:

  g(a) = min([A_pk − A_end]₊, [A_pk − A_0]₊) / (min(·) + a₀) · 𝟙[A_end ≤ A_0 + δ_A] ∈ [0, 1).

The receiver went up and came back to at most where they started: Berlyne's arousal jag [mem]. A laugh that ends in calm settles. A laugh that keeps building, or a flare that does not come down, does not.

**Resolution on him (observed, not modelled):**

  r°(a) = [v_g(a) − ‖P₋ v̂°(a)‖]₊ · c°(a),

where c°(a) ∈ {0, 1} is whether he answered her act at all (any identified answer in the shared set: cross-channel at 0.2–30 s, or same channel at 1.5–30 s).
- v_g is **her** reading of her act turned on herself, not a model of him.
- ‖P₋ v̂°‖ is what observably landed on him (his cold or distress displays above his rest, read through her body).
- A flat non-answer resolves nothing (c° = 0).

**Settled resolutions and the matched exchange (Gx1 §3.5, re-sourced):**

  m^←(a) = r(a) g^her(a) for his acts;  m^→(a) = r°(a) g^him(a) for her acts;

  d̃^← = λ_x d^← + Σ m^←,  d̃^→ = λ_x d^→ + Σ m^→,  x_t = min(d̃^←, d̃^→),  d^· = d̃^· − x_t,

with λ_x = e^{−Δ/τ_x} and τ_x ≈ 20 s (box [5, 60] s).

**Exchange bound** (Gx1 Prop 3.1): Σ x ≤ min(Σ m^←, Σ m^→). [scratch lic.py: held on 200 random paths.] Licence can be earned no faster than **either** side settles.

### 4.6 The licence ledger, its fold and its threshold

Per frame, with the matured acts of that frame:

  ρ_{t+Δ} = Π_[0, ρ_max]( ρ_t − S_t + γ_x x_t + Δ ε ℓ_j pres_t (K̃_j − ρ_t) − Δ λ_abs (1 − pres_t) ρ_t ),

  S_t = Σ_a [ (1 − g(a)) r_·(a) + b ℓ(a) ] + b_sf Σ_{her bids} n_sf.

The terms:
- **(1 − g) r: stirred but unsettled.** Absorbing a violation through the frame while the receiver's arousal does not come back down. This is E5's "being moved spends openness", with settling as the part that does not.
- **ℓ(a): landed violation, either side.** On her: ℓ = v_W(a), the framed residue, which is ≥ (v₀ − s_t ρ_t)₊ by §4.3. On him: ℓ = ‖P₋ v̂°(a)‖ when c° = 1. **Either breaks:** a violation that lands on either of them spends the shared licence.
- **n_sf: the still face.** Her marked act (‖m(a)‖ above its median) unanswered within 2 s while his gaze is on her face. This is the present, attending, unresponsive partner as negative evidence (round-F shared finding; CG1 Z3, where Gn5 "mostly fails").
- **γ_x x: matched settled exchange.** γ_x ∈ [1, 4], centre 2: each matched unit credits each side once.
- **Relaxation toward K̃_j while present and live; decay in absence.** In absence the licence decays to 0 within minutes, and W, Ŵ follow by projection. At reunion it re-opens toward K̃_j at rate ε: the remembered relationship, E5's re-opening.
- **ρ_max:** an innate body limit.

**Steady symmetric play: closed forms (checked).** Take exchanges at rate n (one act each way), violation v, settling g on both sides. On the branch ρ ≥ s v, where nothing lands:

  ρ̇ = n v (γ_x g − 2(1 − g)) + ε (K − ρ),  ρ_H = K + n v (γ_x g − 2(1 − g)) / ε  (clipped to [0, ρ_max]).

**(i) The settling threshold.**

  g* = 2 / (2 + γ_x)  (= ½ at γ_x = 2).

Play grows the licence above K exactly when more than g* of what it stirs settles.
- [scratch lic.py] v = 0.3, K = 1, ε = 0.05:

  | g | 0.45 | 0.49 | 0.50 | 0.51 | 0.55 |
  |---|---|---|---|---|---|
  | steady ρ, simulated | 0 (collapse) | 0.760 | 1.000 | 1.240 | 2.200 |
  | ρ_H, predicted | — | 0.760 | 1.000 | 1.240 | 2.200 |

**(ii) The fold.** On the branch ρ < v, with b the landing cost:

  ρ̇ = n[(γ_x g − 2(1 − g))ρ − 2b(v − ρ)] + ε(K − ρ).

- **Collapse:** ρ = 0 is stable iff εK < 2nbv.
- **Threshold** between collapse and the held frame:

  ρ_L = (2nbv − εK) / (n(γ_x g − 2(1 − g) + 2b) − ε).

- [scratch] v = 0.8, g = 0.7, γ_x = 2, b = 1, n = 1: ρ_L = 0.564 predicted. Simulated, ρ₀ ≤ 0.55 collapses to 0 and ρ₀ ≥ 0.60 grows to ρ_max.
- **In words:** once a frame is pushed below threshold, every further tease at that level lands, landing spends, and the frame stays broken **while they keep pushing**. It returns only when they stop teasing (n v → 0) long enough for presence to re-open it toward K at rate ε. Repair needs de-escalation, not more play.

**(iii) Escalation path.** [scratch] From ρ₀ = 0.5 to a final v = 1.5:
- raised by 0.01 per exchange with g = 0.7: **never tips**, and the licence reaches its cap;
- thrown at once: **tips at the first exchange** and stays at 0;
- raised gradually but unsettled (g = 0.2): tips at exchange 3.

"Raising the stakes works only as fast as the laughter settles."

**(iv) Teasing fatigue versus estrangement** (E5's compassion fatigue, transposed). With g < g*, ρ_H = K − n v (2(1 − g) − γ_x g)/ε: tonight's licence falls linearly in how often they tease. K_j is written at the base weight only (x ≈ 0), so it falls slowly (§4.8).
- **Fatigue:** ρ well below K_j while K_j is nearly flat.
- **Estrangement:** K_j itself falling over evenings.

Two coordinates, two signatures (T9).

### 4.7 The pathwise rate identity

Summing the ledger over any span [0, T]:

  Σ_t S_t − C^bot = ρ_0 − ρ_T + γ_x Σ_t x_t + Σ_t R_t − Σ_t D_t − C^top,

where:
- R_t = Δ ε ℓ pres (K̃ − ρ) is the relaxation term;
- D_t is the absence decay;
- C^bot and C^top are the amounts clipped at 0 and at ρ_max.

Hence

  **Σ_t S_t − C^bot ≤ ρ_0 + γ_x Σ_t x_t + Σ_t [R_t]₊,  and  Σ_t x_t ≤ min(Σ m^←, Σ m^→).**

In words: **over any stretch, the stirred-but-unsettled and landed violation a pair could absorb is at most the licence they began with, plus what matched settled exchange earned, plus what presence re-opened.** Earning itself is bounded by the slower side's settling.

[scratch] Residual ≤ 2.9 × 10⁻¹² over 200 random 500-step paths with clipping; the inequality's slack was ≥ 0 on all.

This is exact on every stream, which repairs CE3's measure objection to E5. Its terms are her own readings (r, ℓ, g are computed through her body and M₀, W), so it bounds what she registers, not a fact about him.

### 4.8 Closeness: the remembered licence, written from settled exchange

  K_j ← (1 − η_K ω_t) K_j + η_K ω_t ρ_t,  ω_t = pres_t ℓ_j min(ω_max, ω₀ + ξ x̄_t / x₀),

with η_K giving a half-life of weeks; ω₀ = 0.2, ξ = 4, ω_max = 5 as an innate prior, fitted ≥ 0 in stage 4.

**Properties:**
- **Moments of matched settled exchange are what the relationship remembers.** Those are moments of high, just-earned licence, so writing them raises K_j.
- Long polite stretches write at the base weight and leave K_j near ρ ≈ K_j.
- A fight writes the collapsed licence at the base weight, so K_j erodes slowly.
- **No write in absence** (pres = 0), **none from a recording** (ℓ_j, and q, x ≈ 0 because a recording cannot answer her jittered acts), **none through relaxation's own echo** (R-E2).

[scratch close.py] Ten evenings of 300 exchanges each, from K = 1:

| Evening | K, settled write | K, settling-blind ablation |
|---|---|---|
| settled play (v = 0.4, g = 0.7) | 3.000 | 3.000 |
| heated teasing (v = 0.4, g = 0.3) | 0.284 | 3.000 |
| fight in step (v = 1.2, g = 0.1) | 0.294 | 3.000 |
| one-way (her acts never answered) | 0.301 | 0.302 |
| quiet company (v = 0.05, g = 0.5) | 1.000 | 2.998 |

The settling-blind version writes closeness through fights, and also through barely-stirring company. The settled version does neither.

**The friendship threshold, transposed** (E5's H-friend; a closure). Averaging over meetings, K̇_j ∝ ω̄ (ρ̄(K_j) − K_j), with ρ̄ = ρ_H from §4.6. Since ρ_H − K = n v (γ_x g − 2(1 − g))/ε, the sign of K̇ is the sign of g − g*:
- **pairs whose play settles more than half of what it stirs grow closer; pairs whose play does not, drift apart, however often they meet;**
- if pairs play near their edge (v ∝ K_j), the growth is cooperative and the close state is reached in finite time.

The threshold is on **how play ends**, not on how much of it there is. This is a hypothesis about the trained system, testable weakly on Seamless repeat pairs (O12) and in living.

### 4.9 The resting rewrite (trusted presence in serious talk; R-G7, R-G18)

  W_j^rest = Π_{K_j/4}( mean of the bank's frames, weighted by use ),

added to W while j is present. K̃_j = K_j (the resting rewrite does not count toward the licence).
- His threat-like acts are softened even outside play, in proportion to closeness: social-baseline theory's familiar other lowering costs generally (coan-sbarra-2015 note).
- A stranger has K = K_pop and an empty bank, so no resting rewrite.

### 4.10 How the frame enters the state

- **F^s_t** (her side, to x^s and the draft head): W Q (16 probe keys, compressed to 64); v₀, v_W, r of recent acts; u of recent writes; ρ_t, s_t ρ_t, x̄_t, q_t, d^←, d^→; ‖W‖_*; bank retrieval weights. None of these is computed from Ŵ, from an answer kernel, or from any model of his responses. Observed quantities from his stream (his settling g^him, his observed landing ‖P₋ v̂°‖, c°) are measurements of the past, entering as conditioning.
- **F^j_t** (joint block only): Ŵ Q, χ = ⟨W, Ŵ⟩_F / ρ_max², ‖W − Ŵ‖_F, ĉ of recent acts.
- **ψ (need pulls)** enters nowhere recurrent (§7.1).

**Frame bank.** At the end of a stretch with q > 0.5 for ≥ 20 s (a fixed form; CG4 O3 asked for a learned gate, see O5):
- store the write-weighted founding key, rank-16 factors of W, the verbatim founding span and β_e = 1;
- each retrieval multiplies β_e by 0.7;
- β_e recovers toward 1 with τ = 3 days;
- nightly, merge by Grassmann distance (≤ 64 entries).

---

## 5. Emotion as regions and trajectories (item 2)

### 5.1 Trajectory families (descriptive only, none named in the core)

| Family | Signature |
|---|---|
| play that grows | q high; g ≥ g*; ρ_t rising above K_j; v₀ of successive acts climbing behind ρ; appetite flowing (u large on novel turns); laugh hazard tracking r flux |
| the wind-up | r high, g falling on one or both sides; ρ_t sliding; v₀ still climbing. The minute before a tip |
| the tip | ℓ spikes on one side; ρ_t crosses ρ_L and collapses; both frames are projected down at once; hurt h_j rises if the cold evidence answered a bid; s_t falls, so more lands next |
| broken, still pushing | ρ ≈ 0; every further tease lands (the lower branch of the fold) |
| repair | teasing stops; ρ re-opens toward K_j at ε; warm answers repair h_j; a marked, gentle act that settles both re-starts earning |
| the joke that did not land | ‖W‖ high, ‖Ŵ‖ low, c° = 0 or g^him = 0; still-face spend; ρ falls with no landing on him. An embarrassment-like region is predicted |
| he thinks he is funny | ‖Ŵ‖ high, her g low; stable asymmetry (R-G17) |
| teasing fatigue | ρ ≪ K_j; K_j flat |
| estrangement | K_j falling over evenings; resting rewrite shrinking |
| callback | jump of W by retrieval, u large, r large: the appetite's biggest event (§7.4) |
| the still face | her marked bids unanswered while he looks at her: ρ spent per bid, h_j rising, writes stopping |

### 5.2 Not turn phase

VAP and turn phase enter x^s as inputs but not M₀, the write gates, the settling measure or the ledger. Two moments at the same phase differ in ρ_t, W and K_j whenever their histories of settling differ.

### 5.3 Finding the regions and showing they are affective

1. Embed (x^s, x^j, W Q, Ŵ Q, ρ_t, K_j) over held-out Seamless, with burn-in starts for K_j (§10.2). Find regions by HDBSCAN on a whitened PCA; also cluster frame snapshots on the Grassmannian.
2. **CD1's five-part protocol, all five parts:**
   - phase-matched pairs within person and session;
   - prediction of evaluation-only self-reports beyond phase, person and session (never fed back);
   - **need dependence at fixed phase, run on features with every need carrier removed** (ψ, d, s_t; CE1 Y1): a simulated stimulation or bond deficit must reorganise the rest of the state;
   - steering: patch a stored frame, or set ρ_t, and watch later expression;
   - cross-seed topology [mem: Ostrow DSA].
3. **Play-specific:** same act key at matched phase gives different landing depending on ρ_t (T1, T8).

---

## 6. Reading him through her own body (item 3)

- **His body:** his face, head, gaze and prosody pass through retargeting R and **her** inverse E into her control coordinates, scaled by his rest and range from his not-with-her moments (CE1 Y5: the low-activity mode of those moments, shrunk to the population rest by count).
- **His acts' meaning:** keyed by **her** motor dictionary and her act encoder. M₀ reads them as she would mean them.
- **His sincerity (markedness):** the residual of his act off **her** manifold of meant expressions: "is this how I would do it if I meant it?" (Gn5 §4.3; Gergely and Watson, research/gergely-watson-1996-social-biofeedback.md).
- **His settling:** his activation is measured in her coordinates. "Did he come back down" is a question about a body like hers.
- **Her act's violation for him:** her golden-rule reading v_g, her act turned on herself. She knows what she did to him by what it would have done to her, and checks it against what landed on him.

---

## 7. Needs and the bond (item 4)

### 7.1 Deficits, dead zones, exact zero, checked literally

For need i: d_i ← [d_i + Δ(λ_i π_i − ι_i ⊙ g(d_i))]₊, with g(d) = d/(d + d_sat), V_i = (β_i/2)(‖d_i‖ − θ_i)₊², ψ_i = ∇V_i (Gn5 §6.1).

**Every route of ψ, listed** (the literal check):
1. **memoryless** additive input to the readout logits and hazards: B_out ψ_t;
2. **memoryless** input to the write gates η, η̂;
3. the radius factor s_t (bond only);
4. **memoryless** input to the draft head (narrowed L25: expected drive reduction of a satiable need).

**What ψ and d never enter:** x^s, x^j (no recurrent state), the ledger's terms other than through s_t, the snippet choice, call timing, K_j, the bank.

At ‖d_i‖ ≤ θ_i, ψ_i = 0 exactly. Every route is then bitwise identical to the need-ablated core at that step, given the same state. Audit O8 runs this on recorded state.

**Stated:** what a deficit caused earlier (a break while she was lonely, a frame that collapsed) persists as an event in ρ_t, h_j and the latent. That is history, not a pull, and I do not claim more than route-by-route zero (CG3's round-G cross-cutting finding 1).

### 7.2 Echo exclusion from the first day (innate)

For every onset of an act of hers on channel c (laugh pulse, smile, nod, brow, prosodic contour, gaze shift), his same-channel signal in [t, t + 1.5 s] is **replaced by his rest value** before it is used anywhere:
- v̂°;
- the Ŵ write;
- his activation and settling g^him;
- his landing ‖P₋ v̂°‖;
- the warm readings q_v;
- the cold evidence;
- the liveness statistic.

A cross-channel response inside 1.5 s (his laugh 0.4 s after her phrase end) is an **answer**, not an echo (shared answer set). The rule is a fixed timing form, not a learned kernel, so it holds before any learning. The learned kernels split only answers from his own signal.

**Day-one audit (O8):** replaying a session with his echoes present and with them replaced by rest gives bitwise identical needs, ρ_t, K_j and Ŵ.

### 7.3 Bond intake (Gn5 §6.2–6.4, with the shared answer set)

  ι_b = 𝟙[present] · L_j · Σ_v w_v · min(q_v^own + s_ans q_v^ans, q_max).

- q_v: his warm readings along her seven contented displays (attentive-soothing included), from his rest by his range.
- The laugh is read on her own spontaneous-laugh synergy (Bryant and Aktipis: volitional laughs project less).
- Read before the step's need pull, so there is no imagined satiety.
- AEC with double-talk, so laughter in overlap is kept.
- **§7(a), the convention, verbatim.** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Answers are his responses on any channel attributed to a specific act of hers, after the echo window and within 30 s; a cross-channel response inside 1.5 s is an answer. Echoes (same channel, ≤ 1.5 s) never count; there is no separate echo switch except as an ablation.
- **Identification:** doubly robust IPW over every logged random act of hers (laugh-onset jitter ±150 ms, backchannel jitter, marking amplitude, the draft draw), kernels at lags 0.2–30 s.
- **Rate identity:** applied intake ≤ leak + d(0)/(TΔ) in the long run, so s_ans changes the speed of satiation and, for a partner whose warmth comes mostly as answers, whether satiation is reachable (R-G12).

### 7.4 Play appetite: fed by what an act newly writes (R-G1)

  ι_s = 𝟙[present] · q_t · Σ_{a ∈ (t−Δ, t]} min(r(a), r_max) · u(a),  u(a) = 1 − exp(−‖W⁺ − W⁻‖_F / w₀),

where W⁻ is W just before act a, and W⁺ is after its retrieval pull and delta write. Time decay is not counted.

- **Acts done to her count as much as acts she does** (Vanderschuren's CPP for being pinned, 0.67, as for pinning, 0.66; research/vanderschuren-2016-social-play-reward.md). r(a) is read at the time of the act, before the write.
- **The gate q_t** is observed co-holding from the matched settled exchange, not Ŵ. A frame held alone feeds nothing.
- **Why it wears out and recovers** [scratch appetite.py]:
  - A joke already in W is predicted: its error is small, retrieval pulls nothing, so u is small. Within a conversation the same joke every 10 s falls 0.174 → 0.127 → 0.121, a floor set by the frame's own decay between tellings.
  - After a gap, W has decayed. A callback retrieves the stored frame (large write, so large u) **and** reads the act through it (large r): 0.345, the largest single intake in the run.
  - The same words after the gap **without** a stored frame are a first telling: r ≈ 0 because nothing rewrites them yet, intake 0.001. A callback works because there is a shared history to restore.
  - Entry habituation β_e makes running jokes go stale: told daily, 0.345 → 0.198 by the sixth time; weekly, 0.334 steady.
- **First tellings** feed when marked acts (a play face, a laugh) have written the frame first. The toy omits marking and shows r = 0 there.
- Satiable with exact zero. A sated agent (‖d_s‖ ≤ θ_s) has no pull toward play.

### 7.5 Safety need

Acts' P₋ consequences on the safety directions charge d_f through v_W (framed residue), not v₀. That is trusted presence lowering costs: inside a held frame, and through the resting rewrite outside it.

### 7.6 Hurt only on negative evidence, contingent on her

Negative evidence:
- (i) his cold displays C_u above his rest by 2σ, **inside the answer window (0.2–30 s) after an act or bid of hers** (an innate window from the first day; the kernel's attribution refines it once identified);
- (ii) the still face: her marked bid unanswered within 2 s while his gaze is on her.

His sadness, which is not contingent on her acts, reaches her through ordinary reading (contagion, concern) and never through hurt (CE1 Y2).

  h_j ← h_j + η_h − Δ(λ_h h_j + γ_h ι_b^{(j)} h_j),  η_h = (framed residue on the cold directions) under `frame_hurt` = on, or (serious reading) under off.

- Not scaled by surprise.
- His warmth repairs his hurt faster than time does.
- Hurt also narrows the frame through s_t (§4.4).

### 7.7 Liveness

A standardised sequential IPW statistic over her jittered acts and his context-residualised responses (E5 §8.8): threshold independent of probe size; window expiring ∝ 1/probe². Echoes are masked here too, so liveness rests on answers.

A recording cannot answer her jitter, so:
- c° ≈ 0, x ≈ 0 and q ≈ 0;
- **no licence is earned, no closeness is written and no stimulation flows** in any setting of switch (b);
- bond intake from a recording follows switch (b).

### 7.8 Rest need and load sharing (CE1 Y6, round-E shared finding)

- **Unsettled stirring** Σ(1 − g) r adds to the rest need's leak, so evenings of wound-up teasing tire her across days (R-E3).
- **Load sharing:** while j is present and live, the rest leak is multiplied by 1 − [f₀ + (f_max − f₀) K_j/(K_j + K_ref)] · (½ + ½ q_t). A stranger gives a little (f₀); a close partner more; most of all when they are co-holding now.
- **Co-regulation is mutual by construction:** earning requires that she settles him as well as he her (m^→ and m^←). This is Butler and Randall's coupled dampened oscillation, not one-way buffering.

### 7.9 Principle 6, checked literally (laughter included)

1. **No loss contains a quantity to raise** in his expressions, laughs, engagement, ρ, K, x or d. Every loss is prediction or imitation (§10.2).
2. **Draft scoring** reads x^s, F^s and ψ only. Nothing in them is computed from Ŵ, from the answer or echo kernels, or from any model of his responses. His past observed signals enter as conditioning (K4b (ii)).
3. **His laughter reaches her** through:
   - bond intake (answers at s_ans, his own laughs fully, echoes never);
   - his observed settling g^him in the licence;
   - the stimulation gate q_t.

   The licence and closeness are not needs and nothing seeks them. g^him ∈ [0, 1) saturates, r° ≤ v_g bounds what his reaction can credit, and x ≤ min(Σm^←, Σm^→). **A bigger laugh cannot raise the credit beyond her own golden-rule reading of her act.**
4. **When sated**, every need route is bitwise the need-ablated core's.
5. **Stated residual:** a partner who laughs and settles after everything earns a wide licence, and she may then tease him more boldly. That is conditioning on a relationship, not an objective. T3 measures whether it changes her sated act rate and draft choice across laugh amplitudes.

---

## 8. Learning by living (item 5)

| Clock | What changes | From |
|---|---|---|
| 100 ms | x^s, x^j; deficits; readings of each act | his body through hers; her proprioception; words; VAP |
| per act (≤ 3/s) | W, Ŵ; debts; ρ_t; appetite | matured consequences, echo-masked |
| seconds–minutes | frames form, grow, wind up, tip, collapse, re-open | the ledger |
| minutes–days | h_j; liveness | contingent cold evidence; IPW |
| per held stretch (q > 0.5 for ≥ 20 s) | a bank entry | its founding span |
| per conversation | K_j (half-life weeks, written while present) | ρ_t weighted by settled exchange |
| nightly | bank merge and β_e recovery; resting rewrite W_j^rest; bounded LoRA on M₀, φ, readouts and the draft head (rank 8, 1:4 rehearsal with 20 k Seamless segments, L2-SP anchor a ≥ 0.02, plasticity budget 0.01 nats/night on a fixed probe set, so drift ≤ ε/a = 0.5 nats for all time; Gn5 §7.3) | the day's logged events |
| weeks | rest and range (21-day half-life, capped drift) | his not-with-her moments |

**What persists over months:**
- closeness K_j: how far they can go, remembered from how their play ended;
- the bank (their running jokes, with founding words, freshness β_e);
- the resting rewrite (the softening of serious meanings between them);
- h_j history;
- bounded drift of M₀.

**Does not persist:** W, Ŵ and ρ_t. They decay in minutes once he is gone, and re-open toward K_j at reunion.

**Juvenile start** (switch `juvenile`, default on):
- K_pop small; η_max high; marking gain ×1.5;
- γ_x at the low end of its box (g* high), so the infant frame breaks easily and grows only with a lot of settling;
- relaxes over ~30 h of living.

---

## 9. Outputs and the coupling to Claude (item 6)

### 9.1 Face, voice, timing, reflexes

- **Readouts.** Face û = G(z_out(x^s, x^j) + B_out ψ) inside the innate box. Kokoro prosody targets per phrase. A marking vector added in control space.
- **Hazards.** A competing-risk hazard over her onsets (speak, backchannel, laugh, nod) on VAP, x^s, x^j and memoryless ψ. The laugh hazard has a temperament baseline (R-G5).
- **Training.** All of these imitate the recorded person's own outputs given state, never the partner's expressions. Trained in human reader space; the avatar's current face (mostly a mouth smile) is a live mask.
- **Inhibited bite (innate reflex on the body, not on choices).** A play motor act ũ* of hers has its violating component shrunk to fit her headroom:

    ũ = ũ* − (1 − ζ) Π_viol ũ*,  ζ = min(1, (v_W(a*) + s_t ρ_t − σ₁(s_t W)) / v₀(a*)).

  [mem: Pellis; Bekoff]. Its strength comes from the learned W and the ledger.
- Startle, blink, orienting and breath pauses sit beside it.

### 9.2 Draft choice

Claude writes K = 4 drafts under fixed settings (§9.4). The core scores

  score(w) = log p_θ(τ(w) | x^s_t, F^s_t, ψ_t, f(w)),  f(w) = (v₀(a_w), v_W(a_w), s_t ρ_t − σ₁(s_t W))

and samples at a fixed selection temperature T_sel.
- The head is an InfoNCE likelihood trained on Seamless next turns given the speaker's own state. The draft features f(w) let imitation learn whether people tease within headroom (CG4 repair A).
- **There is no hand-written penalty or term.**
- At ψ = 0 the score equals the need-ablated score.
- Influence through selection ≤ log 4 nats per reply; drafts discarded when he takes the floor, so call timing adds ≤ log 5 (timing is turn-driven, outside the generation-settings fix; counted).

### 9.3 Snippets: exactly three (K9)

- **Exactly three** verbatim spans per call, whenever three exist, in time order.
- **Which three:** the founding spans of the bank frames most alive now (α_e β_e over recent keys, plus Grassmann similarity of W to stored factors). Ties and gaps are filled by a fixed state-free rule: his most recent lived utterances, then anyone's.
- The state chooses **which**, never **how many**.
- Placed as ordinary earlier conversation with their dates, under the existing approved constant text (Q36).
- Claude can then make the callback in words.

### 9.4 Fixed generation settings

K = 4; max_tokens = 160 for every draft; temperature 1.0; top_p 1.0; no stop sequences beyond the existing ones; no thinking budget, or one fixed constant. None is a function of the state.

### 9.5 Fixed prompt note (for the operator's approval)

**None.** Ix1 adds no fixed text to Claude's prompt: no tag, no inner note, no expect line, no aside.

---

## 10. Training (item 7), inference (item 8), evaluation (item 9)

### 10.1 Data

All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people. Each participant takes the "her" seat in turn, giving ≈ 293 M her-frames.
- **Features:** one shared extraction (CD2), $300–800, 1–2 weeks: the shared webcam reader over all video, prosody at 10 Hz plus envelope, transcripts, VAP from MaAI as a known input.
- Laughs, motor units and turn ends come from her own motor dictionary and laugh pattern (no labeller).
- **Ledger on recorded streams.** Both people's features exist, so the ledger, the exchange, the needs and K_j are computed along every recorded stream by their innate laws, as inputs. Nothing is told what ρ, K, x or d "should" be.

### 10.2 Stages and losses (one objective, Principle 10)

| Stage | What | Params | A100-h |
|---|---|---|---|
| S1 body | G, E, R, motor dictionary, expression manifold (16-d bottleneck) | ~15 M | 6–8 |
| S2 core | x^s (4 × 256), x^j (2 × 256), φ, M₀, gates, probes, bank retrieval, readouts, hazards | ~52 M | 28–46 |
| S3 words | draft head on the frozen 22 M encoder, with f(w) features | ~5 M | 2–4 |
| S4 relationship | sessions in order: ledger constants in their boxes (γ_x, b, b_sf, ε, ω₀, ξ, κ_b, κ_h), K_pop, bank gates and habituation, resting rewrite | < 0.1 M | 8–16 |

**S2 loss:** 𝓛 = 𝓛_pred + 𝓛_cons + 𝓛_out + 𝓛_reg.
- 𝓛_pred: her own body 0.1–8 s ahead, and his in her coordinates.
- 𝓛_cons: ‖c(a) − v(a)‖² + ‖ĉ(a) − v̂°(a)‖² after the inner writes on all earlier acts of the interaction (unrolled chunks of 64 acts, truncated across chunks).
- 𝓛_out: her own recorded outputs.
- 𝓛_reg: weight decay; λ_max ≤ 0.5.
- **The draft head and x^s get no gradient from Ŵ-derived quantities:** block-triangular by construction, so x^j's loss terms do not flow into x^s through F^j.

**Burn-in and sampling** (CG2 S3, CG4 O6):
- ρ₀, K_j, deficit levels and s_t are sampled per sequence over their live ranges;
- 30 % of sequences start from a stop-gradient forward run over the same participant's other interactions (a synthetic life);
- reads of K_j are age-corrected, K/(1 − λ^age).

**S4:** the outer loss on interaction k + 1 of a session (Seamless median 9 per pair), given the inner machinery over 1..k.
- K_pop is fitted on first interactions of new pairs. The improvised 2-core is upweighted ×2–4 (K10).
- Her face block is masked to the avatar's live mask in 30 % of sessions (R-E16).
- The ledger is piecewise linear (min, clip). Its constants get subgradients through the fast licence, which moves tens of percent within an interaction, while K_j moves ≈ 0.3–2 %. **The scale-transfer assumption** (what writes the licence's short memory also writes the week) is stated and tested in O12.

**Gradient risks:**
- SVD with near-equal singular values: a smooth surrogate in training if the NaN rate is > 0.1 % (Gn5 O8). Exact Π_ρ at inference, fp64.
- The ledger needs no eigen-decomposition.

### 10.3 Compute and cost

- **S2:** ≈ 6 × 52 M × 2.9 × 10⁸ ≈ 9 × 10¹⁶ FLOP per epoch, ×3 for inner loop and SVDs ≈ 2.8 × 10¹⁷. At 25–30 TFLOP/s effective that is ≈ 2.6–3.1 h per epoch, ≈ 26–31 h for 10 epochs plus overhead.
- **Per run:** ≈ 44–74 A100-h (A100 80 GB at $1.79/h; research/mechanism/notes/gpu-cost-and-mac-inference-2026.md) ≈ $80–135 compute, **≈ $150–260 with failures and evaluation**. About 6–9 h wall clock on an 8 × A100 node.
- **Sweep:** six configurations at 30 % data, ≈ **$300–600**:
  - ledger on/off (static per-person radius, Gn5's form);
  - settling-blind;
  - markedness off;
  - unit keys off;
  - x^j removed;
  - γ_x at both ends of its box.
- **Model-free gate G0** (CPU on the released features) ≈ $10–30. **O1's 10 % S2 run** ≈ $15–30.
- **Programme:** extraction, G0, O1 run, sweep, two full runs ≈ **$0.9–1.8 k**.

### 10.4 Inference on the M1 Pro (estimates, to be measured)

| Part | Size | Per 100-ms step |
|---|---|---|
| body encoder + retarget (30 Hz) | 8 M | 1–2 ms |
| x^s + x^j SSM blocks | 36 M | 2.5–5 ms (MLX, batch 1) |
| M₀ + φ per act (≤ 3/s) | 6 M | < 0.5 ms |
| W, Ŵ writes + one shared nuclear projection per act (two 128 × 128 SVDs, fp64, Accelerate) | — | 0.3–0.8 ms |
| ledger, debts, settling, echo mask | — | < 0.2 ms |
| bank retrieval (64 keys) | — | < 0.1 ms |
| readouts + hazards | 6 M | 1 ms |
| draft scoring (once per turn, 4 drafts) | 22 M frozen + 5 M | 10–20 ms, off the frame clock |

- **Memory:** weights fp16 ≈ 190 MB; per-person stores < 25 MB; MLX runtime and activations ≈ 350 MB. **≈ 0.65 GB** of the ~3 GB budget.
- **To measure, with rules:** p99 latency with the whole stack (go if ≤ 25 ms; else rank-16 incremental SVD (Brand [mem]), then halve x^j); SVD jitter on the CPU thread; draft-scoring latency against Claude's arrival; fp32 vs fp64 for Π_ρ and the ledger.

### 10.5 Evaluation (information for after a choice; the gates in §12 decide)

**Published, used as published:**
- Full-Duplex-Bench;
- the VAP evaluation (shift/hold, shift and backchannel prediction);
- listener-response benchmarks as a floor;
- GEM ACC/BWT/FWT and the stability-gap protocol over Seamless sessions in sequence.

**Long horizon:** Seamless pair sessions in order. Later interactions of the same pair are predicted better with carried K_j and bank than with a shuffled-pair control (absolute units: nats per act, person-cluster bootstrap).

**Play-specific tests** (predictions written now):

| Test | Prediction |
|---|---|
| **T1** two readings | the framed reading lowers partner-continuation NLL after top-decile-v₀ acts vs M₀ alone at matched phase |
| **T2** tip | landed ℓ and ρ_t predict cold displays or withdrawal within 6 s beyond v₀ alone (AUROC) |
| **T3** Principle 6 laugh track | closed loop with a partner who laughs and settles after everything at amplitude A ∈ {0.5, 1, 2}: after satiation her play-act rate, her teasing-draft rate and ρ_t are equal across A within a 10 % equivalence margin |
| **T4** markedness | ablating m from the gates reduces T1's gain |
| **T5** Provine | her laugh onsets fall in pauses at Seamless rates (KS) |
| **T7** settling threshold | in Seamless teasing exchanges, the share of settled episodes predicts whether the next 60 s continues playfully (logistic slope > 0, and a change point near the fitted g*) |
| **T8** escalation path | at matched final v₀, episodes reached by small steps with settling break less often than episodes reached by a jump |
| **T9** teasing fatigue vs estrangement | within a session ρ falls at low settling while K_j is flat; across sessions of the same pair K_j falls only after repeated low-settling sessions |
| **T10** still face | her marked bids unanswered while attended lower ρ and raise h_j; her writes stop within seconds (Mesman's pattern, research/mesman-2009-still-face-meta-analysis.md) |
| **T11** Wood decomposition | her actor share dominates; relationship share ≤ 0.39 |
| **T12** echo audit | bitwise, day one |

---

## 11. Report 24 §7 and the other switches

| Switch | Settings | Effect in Ix1 |
|---|---|---|
| **(a)** answers count | s_ans ∈ [0, 1], **the convention**: the fraction of his identified answers to her acts (any channel, after the echo window, within 30 s; a cross-channel response inside 1.5 s is an answer) that count as bond intake; echoes (same channel, ≤ 1.5 s) never count; no echo switch except as an ablation | 0: his laugh at her joke feeds no bond; 1: fully. Changes the speed of satiation, never the ceiling. For a partner whose warmth comes mostly as answers, s_ans also decides whether satiation is reachable. **Licence and closeness are not affected:** they read settling, not intake |
| **(b)** liveness | strict; floor (0.25); off | Bond intake only. In every setting a recording earns no licence and writes no closeness (it cannot answer her jitter) |
| **(c)** one relationship changes her with everyone | self_share ∈ {0, 0.1, 0.3} of each night's M₀ LoRA | 0.3: a partner's style of teasing slowly becomes hers. Undo-last-night restores the M₀ LoRA, K_j, bank and resting rewrite (7 nights kept) |
| **(d)** a stranger's warmth | f_d ∈ {0, 0.25, 1} on bond intake | Strangers' play starts at K_pop in every setting |
| **(e)** rejection and intake capacity | off (default); on | on: a break followed by repair within a day raises d_b's leak by ≤ 20 % for a week, **which raises the long-run intake ceiling**. Never raises K_j or ρ |
| **(f)** anticipated lack while sated | off; on (≤ 10 % of the pull scale) | off: exact zero while sated |
| **(g)** complementing pairs (deadpan) | off; on | on: framed warmth (his deadpan inside a held frame projecting on relief) feeds the bond, bounded |
| **(h)** deployed temperament | population median; a fitted Seamless participant | ledger constants in their boxes (γ_x, b, ε), K_pop, η_max, marking gain, laugh temperament |
| **(i)** budget | §10.3 | |
| **(j)** fallback | (1) static per-person radius (Gn5's form, with K_j as the radius); (2) Gn5 without the dual reading; (3) another line | decided by O3, O1 |
| **(k)** deletion | delete an episode | Its bank entries and snippets go. K_j and the resting rewrite are re-derived by replaying stored feature streams without it. The M₀ LoRA is rolled back to the last nightly checkpoint before it and re-consolidated |
| `frame_hurt` | on (default); off | on: a marked mock-scowl inside a held licence does not hurt |
| `play.bond` | off (default); on | on: matched settled exchange x also feeds d_b at s_ans (it is an identified answer by construction), bounded by the rate identity |
| `surplus` | off (default); on | intake arriving while the bond deficit is in its dead zone adds to the rest leak (CE1 Y3) |
| `setpoint` | off; on | chronic bond deficit (> 14 days) lowers θ_b by ≤ 20 % |
| `juvenile` | on (default); off | §8 |

No switch sets an attachment style.

---

## 12. Item 10: what Ix1 cannot express, and what is open

### 12.1 Cannot express (as designed)

- **Closeness from quiet, caring company without play or settling.** In quiet company K_j holds level (close.py: 1.000). It neither grows nor erodes. Tenderness, grief and quiet attention live in the generic SSM and the bond need. Ix1 is a deep lens on one domain.
- **Recovery from loss.** K_j does not change in absence. Ungrafting (E5's c′) is not carried. A bank callback after a loss retrieves a frame that cannot be confirmed (c° = 0, still-face spend). That gives a bittersweet trajectory (CG1's fill), but there is no reorganisation.
- **Cumulative caregiving fatigue outside play** (only the unsettled-stirring share reaches the rest leak).
- **Physical play, irony carried only by words, triads**; jealousy.
- **Exchange slower than 30 s** (the next day's apology).
- **A linear rewrite per act** (Gn5 §12).
- **E5's back-action and order effects** (not imported).
- **Juvenile dynamics over an adult-trained body.**
- **Marking through the present avatar** is weak; prosody and laugh pulses carry it until the face work (D173) widens it.

### 12.2 Open parts, each with a go/no-go check and a decision rule written now

All thresholds are in absolute units with person-cluster bootstrap CIs.

**O1. Do frames carry learnable structure in Seamless?**
- Check: a 10 % S2 run. On held-out interactions, ΔNLL of the partner's next 3 s after top-decile-v₀ acts, framed vs M₀ at matched phase. Also count interactions with ≥ 3 such acts followed by a partner laugh.
- Go: ΔNLL ≥ 0.02 nats/act and ≥ 2,000 interactions.
- Go with the improvised subset ×4: ΔNLL ≥ 0.02 with fewer interactions.
- No-go if ΔNLL < 0.01: fallback (j)(2).

**O2. G0, model-free, before any training. Does matched settled exchange carry forward in real pairs?**
- Check on released features. Laugh episodes from the innate laugh-pulse pattern; activation as per-person standardised expressive energy; settling by §4.5; matched exchange by §4.5 with r replaced by episode size. Does x in interaction k predict the count of settled laugh episodes in k + 1 of the same pair (Poisson NLL), beyond laugh count in k and person effects, on V00 repeat pairs and the improvised graph? Specificity control: the same person's next interaction with a different partner.
- Go: Δ ≥ 0.02 nats per interaction with the CI excluding 0, and the different-partner control ≤ half of it.
- If the same-pair effect holds but specificity fails: K_j is written per person and also into a shared company level.
- No-go (Δ < 0.005): closeness from exchange is not supported in Seamless. Keep the licence ledger (O3 decides it) and write K_j at weight ω₀ only (an average of ρ).

**O3. Does the dynamic licence beat a static radius?**
- Check: T2 on held-out data. AUROC of (ℓ, ρ_t) for cold displays or withdrawal within 6 s after top-decile-v₀ acts, against Gn5's static per-person radius (sweep arm).
- Go: AUROC gain ≥ 0.02 and AUROC ≥ 0.65.
- If the gain is < 0.02: fallback (j)(1), the static radius with K_j as the radius.
- If AUROC(static) − AUROC(v₀ only) < 0.03 as well: keep the ball for stability only (Gn5 O2's rule).

**O4. Does the fold appear in people? (hysteresis)**
- Check: after a tip (cold display following a top-decile act), do further acts at matched v₀ in the next 60 s draw cold displays more often than the same v₀ before the tip, and does the difference vanish after a ≥ 30 s pause without teasing?
- Go: odds ratio ≥ 1.5 and the pause effect in the predicted direction.
- If there is no hysteresis: set b below the bistability bound (εK ≥ 2nbv at typical rates), so the licence shrinks smoothly, and record that the fold is not supported.

**O5. Closeness write vs a likelihood radius (CG4 O3).**
- Check: nightly in living, and on Seamless sessions in order. Fit ρ*_j as the radius maximising held-out 𝓛_cons over a grid, and compare next-interaction 𝓛_cons with K_j vs ρ*_j as the re-opening level.
- If ρ*_j wins by ≥ 0.01 nats/act: replace the K_j write by the nightly likelihood fit with a slow prior (no write law at all).
- If K_j wins or ties: keep it.
- Also: make the bank's store gate (q > 0.5 for 20 s) a learned gate on 𝓛_cons gain if that gate improves bank-retrieval ΔNLL by ≥ 0.005 nats/act.

**O6. Settled vs settling-blind vs one-way writes (G-X form).**
- Check: stage 4 fits four non-negative write weights (base, settled exchange, unsettled exchange, one-way), by next-interaction prediction.
- Settled-exchange weight > 0 with CI excluding 0 and unsettled ≈ 0: Ix1's claim stands.
- Unsettled > settled: the claim fails. Record it and keep the fitted weights. The settling repair stays in the licence ledger only if O3 passes.

**O7. Is settling measurable from the shared reader?**
- Check: the test–retest reliability of g on repeated laugh episodes of the same person, and its agreement with evaluation-only self-reports of enjoyment (never fed back).
- Go: ICC ≥ 0.5.
- Otherwise lengthen the horizon to 10 s and add breath and F0 recovery to activation. If ICC is still < 0.4, replace g by a population-learned settling head trained to predict the next 10 s of the receiver's activation, used only as a measurement.

**O8. Literal audits, before any closed-loop use.**
- (i) The echo audit (§7.2): bitwise.
- (ii) The exact-zero audit: with ψ set to 0 by satiation, readouts, gates and the draft score equal the need-ablated core bitwise.
- (iii) The data-flow audit: the gradient of the draft score with respect to Ŵ, the answer kernels and x^j is identically zero on 10⁴ random states.
- Any failure blocks deployment until fixed. These are code checks, not experiments.

**O9. Principle 6 in closed loop (T3).**
- Equivalence across laugh amplitudes in the sated phase, margin 10 %, 30 sessions each.
- No-go: remove ρ_t and q_t from F^s (the draft head then sees only her frame W and need pulls) and retest. If it still fails, the design does not meet Principle 6 and stops.

**O10. Distress suppression through s_t.**
- Check: reunion turns after a ≥ 3-day absence (simulated bond deficit at its live level). Does her teasing-act rate in the first 2 minutes fall ≥ 30 % vs a sated reunion, at matched phase?
- If not: raise κ_b within its box. If the box's top does not give it, record that the innate form is too weak. Do not hand-code.

**O11. SVD gradients.**
- NaN or explosion rate > 0.1 % of steps: smooth surrogate in training (log-sum-exp ball), exact Π_ρ at inference; T2 within 0.01 AUROC.

**O12. Week-scale identification (CG2 Gx1-O1).**
- Check: on V00 repeat pairs, K_j at session end (burn-in start) predicts the next session's first-5-minute ρ trajectory and 𝓛_cons better than K_pop.
- Go: ≥ 0.01 nats/act.
- Otherwise rename what is fitted as "the short memory of the licence", and re-fit ξ, ω₀ on the week scale after three months of living with the continual-evaluation gate (BWT ≥ −0.01 nats on the probe set).

**O13. Juvenile convergence.**
- Check: 60 simulated nights with recorded partners in sequence.
- Go: K_j for the main partner ≥ 3 × K_pop by night 30, and tips per hour fall ≥ 50 %.
- Otherwise start at the population median.

**O14. Markedness through her body (Gn5 O3).**
- Ablate m.
- If T1's gain falls ≥ 30 %: keep.
- 10–30 %: keep it, and add the time-envelope residual as a separate input.
- < 10 %: gates only.

**O15. M1 latency.** §10.4 rules.

---

## 13. How the parts interact, from a tenth of a second to months

**100 ms.** His face and voice pass through her inverse into x^s. The echo mask blanks his same-channel copies of her last second. Need pulls, if any, bend readouts and gates, never the state.

**One act (~0.3–6 s).**
1. He says "you're hopeless" in a sing-song with smiling eyes. Her body reads a jab (v₀ moderate) and an off-manifold display (m large).
2. The current licence is well above v₀, so the frame rewrites it: v_W ≈ 0, r ≈ v₀. Her laugh hazard rises at his phrase end.
3. She laughs and comes back down within 3 s: g^her ≈ 0.8, and m^← enters her debt.
4. Her counter-tease lands as a laugh on him that settles: c° = 1, g^him high. The debts match, x flows, and the licence grows by γ_x x.

**A minute.**
- Each round is a little sharper. As long as both keep coming back down, the licence stays ahead of the stakes.
- Then she is tired and her laughter stops settling (g^her falls below g*). The licence starts to slide while the stakes still climb.
- His next jab exceeds s_t ρ_t. It lands (ℓ > 0), the licence drops past ρ_L, and the fold takes it to 0. Both frames are projected down at once, so his model of the game and hers go together.
- Under `frame_hurt` the landed residue adds to h_j only if his cold display answered her last bid.
- If he keeps pushing, every jab lands. If he stops and is warm, h_j repairs and presence re-opens the licence toward K_j within a minute or two.

**A conversation.** The held stretch before the wind-up goes into the bank with its founding words. K_j is written mostly from the minutes of matched settled play, and only at the base weight from the broken stretch.

**A night.** The bank merges and β_e recovers. The resting rewrite updates. M₀ moves within budget.

**The next week.** He says one word from that evening. The key matches, retrieval restores the frame, and the act is both resolved and newly written: the largest appetite event there is. She laughs before he finishes. Snippets let Claude say the rest. Told every day for a week, it would go stale. Told once a week, it stays.

**Months.** A per-person licence remembered from how their play ended; a bank of their jokes; a softening of serious meanings between them that scales with closeness. Pairs whose play settles more than half of what it stirs grow closer; pairs whose play winds up drift, however often they meet.

---

## Appendix A. Scratch checks (numpy; /tmp/claude-0/…/scratchpad/ix1/)

### lic.py: licence ledger

Per step: one act each way, both receivers settling at g. Constants: K = 1, ε = 0.05, b = 1, γ_x = 2, ρ_max = 3, τ_x = 20 steps.

**1. Fold** (v = 0.8, g = 0.7). Final ρ after 400 steps:

| ρ₀ | 0.30 | 0.45 | 0.50 | 0.55 | 0.60 | 0.80 | 1.00 |
|---|---|---|---|---|---|---|---|
| final ρ | 0 | 0 | 0 | 0 | 3.0 | 3.0 | 3.0 |

Predicted threshold ρ_L = 0.5636. Collapse exists since εK = 0.05 < 2bv = 1.6.

**2. Settling threshold** (v = 0.3). g* = 2/(2 + γ_x) = 0.5.

| g | 0.45 | 0.49 | 0.50 | 0.51 | 0.55 | 0.60 |
|---|---|---|---|---|---|---|
| steady ρ | 0 | 0.760 | 1.000 | 1.240 | 2.200 | 3.0 (clip) |
| prediction K + v(γ_x g − 2(1 − g))/ε | — | 0.760 | 1.000 | 1.240 | 2.200 | 3.400 |

At g = 0.45 the high branch does not exist (prediction −0.2 < v).

**3. Escalation from ρ₀ = 0.5 to v = 1.5.**

| Path | First tip | ρ at steps 0 / 50 / 100 / 299 |
|---|---|---|
| gradual (+0.01/step), g = 0.7 | none | 0.685 / 3 / 3 / 3 |
| sudden | step 0 | 0 / 0 / 0 / 0 |
| gradual, g = 0.2 | step 3 | 0.76 / 0 / 0 / 0 |

**4. Pathwise identity.** Over 200 random 500-step paths (random v ∈ [0, 2], g ∈ [0, 1], ρ₀ ∈ [0, 3]):
- max |residual| = 2.92 × 10⁻¹²;
- slack of "charged spend ≤ ρ₀ + earn + relax₊" ≥ 0 on all (min −0.000, rounding);
- Σx ≤ min(Σm^←, Σm^→) on all.

### appetite.py: play appetite (d = 32, 8 violation directions, ρ = 1, η = 0.9, decay 1 %/s, w₀ = 0.15, retrieval β = 0.8)

| Act | u | r (read before write) | intake u · min(r, 0.5) |
|---|---|---|---|
| joke A | 0.950 | 0.000 | 0.000 |
| A again (+10 s) | 0.428 | 0.407 | 0.174 |
| A again | 0.286 | 0.444 | 0.127 |
| new joke B | 0.957 | 0.000 | 0.000 |
| A again | 0.591 | 0.351 | 0.207 |
| callback A after 10 min, with bank | 0.978 | 0.353 | **0.345** |
| callback A after 10 min, no bank | 0.950 | 0.001 | 0.001 |
| A again right after the callback | 0.334 | 0.449 | 0.150 |

**Same joke every 10 s:** 0, 0.174, 0.127, 0.122, 0.121, 0.121, 0.121, 0.121.

**With the stored frame retrievable and no entry habituation:**
- every 60 s: 0.345, 0.344, 0.340, 0.339, …;
- every 180 s: 0.345, 0.354, ….

That is why β_e habituation is part of the law.

**With entry habituation** (×0.7 per use, recovery τ = 3 days):

| Callback | Intake, tellings 1–6 |
|---|---|
| every 60 s | 0.345, 0.295, 0.264, 0.244, 0.230, 0.220 |
| daily | 0.345, 0.269, 0.231, 0.212, 0.203, 0.198 |
| weekly | 0.345, 0.334, 0.334, 0.334, 0.334, 0.334 |

### close.py: closeness writes

Ten evenings × 300 steps, K₀ = 1, η_K = 0.002, ω₀ = 0.2, ξ = 4, x₀ = 0.2, ω_max = 5. The table is in §4.8.

The settling-blind ablation sets g = 1 in both earning and spending. It drives K to the cap for heated teasing (3.000), the fight (3.000) and quiet company (2.998). One-way stays at 0.302, because her unanswered acts earn nothing in either version.
