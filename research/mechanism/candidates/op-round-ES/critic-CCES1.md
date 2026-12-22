# Critic CCES1, round ES: mathematics and depth

Critic CCES1, 2026-12-22. This review covers ES1–ES6 against op-round-ES/00-brief.md, bullet by bullet of its Critique section. Every objection carries a repair. A design is out only if no repair keeps it at most three equations, learned and unnamed. I decide no operator switch, label no default as chosen, and rank no training set.

**Read:** the ES brief; problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (summary, the open list with its context notes, Report 143); CCER1, CCER2 and CCER3 in full; ES1–ES6 in full where they touch mathematics, counts, interfaces and prices; the ER parents where an ES file builds on them (ER1–ER6); EO1 and EP1's `map_step` (for ES5's premise about v10's contexts). No data was opened; training/data was not reopened (every shape used here was checked by CCER1 and CCER2).

**Private files** in /tmp/claude-0/CCES1/. None of this is evidence.
- len.py, len2.py: CCEH1's script, copied unchanged from /tmp/claude-0/CCEH1/ (byte-identical to CCER1's copy), run over every display block of ES1–ES6 and ER1–ER6.
- surr.py: the gradient that ES2's backward surrogate delivers to θ_v as a function of the distance above the level.
- gh.py: Gauss–Hermite centring of a sigmoid under truncated and clipped draws (ES6's J-ct-a-c), with and without a moment-matched node scale; weight normalisation.
- A numpy check of ES2's P2, P3′ (monotone in intake and load under the full step with the outer ramp) and P1 on 20,000 random parameter draws: 0 violations.
- Arithmetic of the band-limited autocorrelation's half-width (ES3's correction of CCER1) and of the jitter factors; the set sums of §8.

**Web:** none this round. Literature named below is from memory and said so where it carries a claim.

---

## Equation count first, and longer or shorter

**Footing.** CCEH1's script, run unchanged by me over every display block, labels included. CCEB1's convention as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6. Both R footings: "R sym." (R as a symbol) and "R wr." (R's block written once: +79 on the ER1/EN4 footing; EQ6-type rows carry strong = weak + 20 and R wr. = weak + 103 on their filed footing, as CCER1 accepted). The state-rule column is CCER1's R-R1 (context, not a test).

| Design (setting) | Lines (my run) | Weak / R sym. / R wr. | ER parent (same footing) | **Longer or shorter** | State rules | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|---|
| **ES1** v10.4 + harness v18 | (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156 | **2,954** (all 28 blocks) | ER5 2,954 | **same (0 %)**; the shown blocks reproduce ER5's to the token | S 2, C 2 | 1 | 5 | no |
| **ES2** satiable body, full step | (1·h) 219, (2·s) 129, (3·r) 120 | — / **468 / 547** | ER1 447 / 526 | **longer, +21 (+4.7 % / +4.0 %)** | 1 (h) | 1 | 4 | no |
| ES2's J-allo-a, draws written | (1·h) 219, (2·s-a) 157, (3·r-a) 149 | — / 525 / 604 | — | transparency print; binding count is the hosted 468 / 547 | 1 | | | |
| **ES3** J-vp | (1) 145, (2) 167, (3) 60; (1s) 103 | **372 / 392 / 475** | ER2 361 / 381 / 464 | **longer, +11 (+3.0 % / +2.9 % / +2.4 %)**; still −33.6 % / −32.4 % / −28.4 % against EQ6 main | 2 (h, M) | 0 | 4 | no |
| ES3 arm `fresh` | (2·f) 197 | 402 / 422 / 505 | — | +30 over ES3 main | 2 | | | |
| ES3's **J-vp-tc** | (1·vt) 302, (2·vt) 322, (3·vt) 245 | **869 / 889 / 972** | EQ6 main 560 / 580 / 663 | +55.2 % / +53.3 % / +46.6 % | 5 (ξ̄, s, v, C, M) | | | |
| **ES4** Setting E = **J-tc-a-e** | (1·e) 180, (2·E) 430, (3·E) 512 | **1,122 / 1,142 / 1,225** | ER6's J-tc-a 935 / 955 / 1,038 | **longer, +187 (+20.0 % / +19.6 % / +18.0 %)**; +37 over CCER1's estimate; the longest setting in the record | 4 (ξ̄, s, C, 𝓜) | 0 | 5 | no |
| **ES4** Setting I (bank operational) | (1·e) 180, (2·I) 370, (3·I) 339 | **889 / 909 / 992** | ER3 838 / 858 / 941 | **longer, +51 (+6.1 % / +5.9 % / +5.4 %)** | 4 | | | |
| **ES5** main (ER4 final) | (1·rp) 128, (2·rp) 206, (3·rp) 127 | — / **461 / 461** (R not displayed) | ER4 461 | **same (0 %)** | 3 (membership, u, M) | 0 | 4 | no |
| ES5's **J-rp-hq** | (1·rp-b) 313, (2·rp) 206, (3·rp-n) 179 | — / **698 / 777** | ER4 461 | +51.4 % (R sym.); +68.5 % (R wr.) | 4 (+ b) | | | |
| ES5's **J-rp-ta** | (1·rp-ta) 316, (2s·rp) 172, (3·rp-ta) 430 | — / 839 / 918 | EQ2 J-ta″ 644 / 723 | +30.3 % / +27.0 % | 3 (membership, u, W) | | | |
| **ES6** J-tc-a frozen | (1·tc-a) 183, (2·tc-a) 256, (3·tc-a) 503 | **942 / 962 / 1,045** | ER6's J-tc-a 935 / 955 / 1,038 | **longer, +7 (+0.7 %)** (the displayed K-mean) | 3 | 0 | 4 | no |
| ES6's **J-ct-ag** | (1·ct-ag) 256, EQ4's (2·ct-a) 133, (3·ct-ag) 237 | 626 / 705 | EQ4's J-ct-a 638 / 717 | **shorter, −12 (−1.9 % / −1.7 %)** | as J-ct-a | | | |
| ES6's **J-ct-a-c** | (1·ct-c) 298, 133, 234 | 665 / 744 | EQ4's J-ct-a 638 / 717 | longer, +27 (+4.2 % / +3.8 %) | as J-ct-a | | | |

**Verdicts on the count:**
- **None is out.** Every setting offered keeps three display lines, each one assignment. No repair in this review adds a line; the largest token change I propose is about +10 (ES4-m4, optional).
- **Every designer's own figure agrees with my run to the token** (ES2 219 / 129 / 120 and the act print 157 / 149; ES3 145 / 167 / 60 and 302 / 322 / 245; ES4 180 / 430 / 512 and 370 / 339; ES5 128 / 206 / 127, 313 / 179, 316 / 172 / 430; ES6 183 / 256 / 503, 256 / 237, 298).
- **Shorter:** only ES6's J-ct-ag (−12 against EQ4's J-ct-a). **Same:** ES1 and ES5 main. **Longer:** ES2 (+4.7 %), ES3 (+3.0 %), ES6 (+0.7 %), ES4 (+6.1 % in I, +20.0 % in E). This is the first deepening round in which every main line moved by less than 7 % except the new join.
- **R-R1, ruling R-S1 on ES3's question (it changes no figure).** A tuple line whose components are independent recurrences (J-vp-tc's (1·vt) carries EQ6's change record and J-vp's v; (2·vt) carries C and M, neither reading the other) is admitted as one line by the EP precedent. But it should carry the flag **"independent components"** beside its state-rule count (5), because the operator's "three equations" then counts display lines, not mechanisms. A join earns the word "join" in the record only where at least one component reads another's state; J-vp-tc does not (ES3 says so), so it is a **co-hosting** of two families in three lines. Its admission rule (the complementarity cell) is the right one for exactly that reason.

---

## The checks the brief names, in one place

| Check | Verdict | Where |
|---|---|---|
| **ES1: G_f from the typed source declaration** | ✓ in design: G_f derived by the harness, `realised` checked by a value test, `own_cf` registered, T3 mandatory for moment priors. ✗ **coverage is a forward-tangent trace, which is blind to every hard threshold and discrete selection** (EQ6's and J-tc-a's change indicator, ES3's majority bits, ES5's top-R and top-N, the keep flag's threshold). A leaf reached from her draw only through such a step has a zero tangent and escapes the "every leaf typed" check (ES1-S1). Count priors (C̄₀'s 𝓗 rows) are not in `source` (ES1-m3, found by ES6) | §1 |
| **ES1: the transparent stop-gradient in both modes** | ✓ mathematically (identity value, vjp and jvp). Two implementation points for phase 0b: `jacfwd`/`jacrev` run through `vmap`, so the Function needs a vmap rule; and returning `x.detach()` from `forward` returns a view of the input (ES1-m1) | §1 |
| **ES1: the gap sub-step against every family as filed** | ✓ for every `substep` row. ✗ **the ER1 row says `fold` is exact; ER1 as filed reads the first real frame with the gap flag set** (ES2 §3.4 and its I-14 say so), so `slot.conform.gap_fold` fails on [P-ER1] as filed (ES1-m2) | §1 |
| **ES2: the full-step value s = [Ψ(ĥ) − Ψ(𝒮_{τ_c}(ĥ; P g_i, 0))]₊, P0–P2 for every parameter value** | ✓ **P0, P1, P2, P3′ (monotone: rising in intake, falling in load; saturating), P5 and P7 hold for every parameter value**, re-derived by hand (∂F/∂k ≥ 0 and ∂F/∂ℓ ≤ 0 both reduce to e^a ≥ 1 + a) and checked on 20,000 random draws (0 violations). P4 first order, as filed. **The outer ramp is needed:** without it, at satiation s = −Ψ(F_i) ≤ 0, so P1 (bit-equal to the need-free read) and P2's lower bound both fail for any record whose step drains a satisfied variable below its level | §2 |
| **ES2: the backward surrogate's reach** | ✗ **overstated by about three orders of magnitude.** The gradient to θ_v decays like e^{−4β_s d} (the cubic of the softplus deficit times the sigmoid), not e^{−β_s d}: at d = 0.15 it is 5·10⁻⁵ of its value at the level, not e^{−3} ≈ 0.05 (surr.py). A2 is built on the wrong reach (ES2-S1) | §2 |
| **ES2: J-allo-a** | ✓ three lines; ϑ_N's argument exactly 0 when her seat was satiated at the act's frame and without acts; the act and twin pass through the same ĝ° map (CCER1's ER1-m2 repaired, not only labelled) | §2 |
| **ES3: the peak-anchored leak rule; the correction of CCER1's ≤ 30 ms half-width test** | ✓ **ES3 is right and CCER1 was wrong:** the 2–8 Hz band's own autocorrelation, cos(2π·5ℓ)·sinc(6ℓ), has a half-width at half maximum of 32.1 ms for an ideal band (my arithmetic), ≈ 40 ms on a 100-Hz grid with real filters, so an exact copy fails "≤ 30 ms". The jitter factors e^{−2π²f²σ²} are right (0.95 / 0.82 / 0.64 at 5 Hz for σ = 10 / 20 / 30 ms; 7-Hz over 3-Hz ratio 0.49 at 30 ms). ✗ **V2″'s criterion (c), a coherence-magnitude ratio ≥ 0.8, is confounded by the leak's signal-to-noise tilt:** an attenuated leak with lower SNR at 6–8 Hz than at 2–4 Hz fails (c) without any jitter (ES3-m1) | §3 |
| **ES3: "the projected step never raises its loss" under spectral normalisation** | ✓ **for the fresh step at the current memory with the decay off, and for the formed step at M_{s−1}**, as ES3 says: CE_s is convex in M with an L-Lipschitz gradient, L ≤ ½‖U_r‖₂², and m_s ≤ 1. **Sharper than filed:** non-increase needs only m_s ≤ 2/L, i.e. ‖U_r‖₂ ≤ 2, so the power iteration's underestimate of ‖Ũ_r‖₂ is harmless by a factor 2. **Not claimed and not true in general:** monotonicity of the step as applied (to the decayed point, with a gradient taken elsewhere) (ES3-m2) | §3 |
| **ES4: the capped restart weight** | ✓ ω_i = ω_max σ(w) with ω_max = 19/36,000; ARL to log 20 ≥ (1/α − 1)/ω = 36,000 steps = one lived hour. **But at the cap the bound is attained by the restart mass alone** (e^𝓜 ≈ 1 + ωt when stakes are small), so decision rule (iii), "false crossings at or below the bound", is near its boundary under a calibrated null and has little power against a miscalibrated one (ES4-m1) | §4 |
| **ES4: Proposition G (expected log-growth ≤ 0 live under "her draw does not move him", for any null model)** | ✓ **the proof is right** within its six scope rows (live; keep and singular-evening off; the rate, c•, s, ã and his mark's law from his own view; fixed times; her draw, not her act). Two precisions: (i) H₀^d is a **total-effect** null on each draw (it also excludes the draw moving him through her later deterministic acts, since her rendered draw re-enters her code), so G-6's "her deterministic part may move him freely" must say "only through what does not carry her past draws" (ES4-m2); (ii) **G needs only equal conditional means of draw and ghost, so it holds with the K-ghost mean**, which settles the interface clash with ES6 (§4, §6) | §4 |
| **ES4: the unwritten newest-pair swap form** | ✓ **exact, with one clause to add:** the swap increment 2q(o | X)/(q(o | X) + q(o | Y)) is a test-martingale factor w.r.t. the filtration 𝒢 ∨ σ(her frames ≤ t − δ − 1, pairs ≤ t − δ − 1), **provided q itself reads nothing of her after frame t − δ − 1** (otherwise her later frames label the rendered member of the pair and exchangeability is lost) (ES4-m3) | §4 |
| **ES5: J-rp-hq's Propositions 2 and 3** | ✓ **Proposition 2 (no write, selection, retention or body step depends on (θ, T_a, W_d)) holds by the stated induction, for fixed other parameters, acts off;** Proposition 3 (read = need-free twin bit for bit at d̂ = 0, whatever the need was before) follows, including signed zeros. **Its premise is false as worded but true as needed:** v10's contexts do read outputs of a read (`build_x` takes the map read's `kb` and the key `kp` from t − 1), but no context reads the replay read `mread` or anything formed from it while `acts_allowed = False` (ES5-m1) | §5 |
| **ES5: the refusal of a need-biased selection** | ✓ sound on the brief's criterion; the three escape forms are correctly refused. One label owed: what Proposition 2 shows is invariance in the need's parameters at fixed others; the selection reads the body **level** b, and the lack is a monotone function of b for the trained θ, so training can still teach χ a function that tracks the lack (ES5-m2) | §5 |
| **ES6: the ghost-law repair** | ✓ **right and new:** the training implied draw is clipped (point masses at ±ε_max), the live draw truncated; the ghost must follow the regime's law. ES1's iterator still draws a truncated ghost in both regimes (ES1-m4) | §6 |
| **ES6: the prior tie** | ✓ C̄₀'s ghost rows ≡ its draw rows removes the inherited population contrast at every (pull, floor) cell; the population's her → him contingency stays in both rows. A good catch | §6 |
| **ES6: J-ct-ag and J-ct-a-c (Gauss–Hermite under truncation)** | ✓ J-ct-ag exactly centred at count level live for any draw law, within §3.4's scope. J-ct-a-c: **the weights must be normalised (ϖ_j = w_j/√π, Σϖ = 1; the raw 20-node weights sum to √π)**; the truncation bias is real (up to 2.5·10⁻² at ε_max = 2 on my random draws) and **a moment-matched node scale ζ_j = √(2v)·x_j, with v the regime's per-coordinate variance (0.774 truncated, 0.921 clipped, at ε_max = 2), cuts it about five-fold at 0 tokens** (ES6-m1, m2) | §6 |
| **ES6: count-level exactness of the draw-minus-ghost contrast** | ✓ the proposition and its scope (keep off, ς off, **pull off**) are right; the pull-on gap (the decay reads h^χ, which reads her re-entered frames) is new and correct. **ES4's own-view rate closes it** (a join, §7) | §6 |
| **Every join written this round** | J-allo-a ✓; J-vp-tc ✓ (co-hosting, R-S1); J-tc-a-e ✓; J-rp-hq ✓; J-rp-ta ✓ (counted); J-ct-ag ✓, J-ct-a-c ✓ | §7 |

---

## 1. ES1: code base v10.4 and harness v18

### Strongest form
**v10's 2,954 tokens unchanged, with every ER family admitted by typed interfaces rather than by new lines.** G_f is no longer declared but derived from a traced, typed source declaration (`source`, `realised`, `own_cf`); the realised class is checked by a value test with re-entry off; never-rendered acts of hers (ghost, twin) must be registered routes; T3 is mandatory wherever a moment prior has a her block. The stop-gradient is transparent in value, vjp and jvp. Gaps are a per-family sub-step under one host branch, with a three-part `nest.v17_1` that pins every EQ result to the form its owner filed. One V2 rule (`V2.pk`) is fixed before R's pre-fit. Eleven sets re-summed on CCEQ2's κ footing, with the cut-order label.

### Serious objection
- **ES1-S1. The coverage trace uses forward tangents, which cannot see dependence through hard thresholds or discrete selection; the "non-empty, covering" guarantee is therefore not a guarantee for half the families.**
  - `guard.source_coverage` lists "every state leaf with a non-zero tangent at t + 1 … t + 20" after perturbing her draw at t. A tangent through 𝟙[‖u‖² ≥ 1] (EQ6, J-tc-a, ES4), through ES3's majority bits, through ES5's top-R and top-N membership, or through the keep flag's threshold is zero almost everywhere.
  - So a leaf that depends on her draw only through such a step is never listed and never required to be typed. Example: in J-tc-a, her re-entered act moves her change indicator ε°, hence her age s° and her marks, only through the threshold. Those leaves are typed `realised` by ES6, so the family passes; but the trace would not have caught them if they were left untyped, which is what the coverage check exists to do.
  - *Repair (harness, 0 tokens):* **value coverage beside tangent coverage.** Resample her draw at t (a fresh ε from the same counter key with a different sub-key) and compare every state leaf at t + 1 … t + 20 bit for bit; a leaf whose value changes must be typed. Run both; the union is the covered set. Keep the tangent trace for the smooth leaves (it localises them per coordinate). The value form also covers `realised_paths` as filed.

### Minor objections
- **ES1-m1. The transparent Function, two implementation points (from memory of torch.func's documentation; to be confirmed by `num.sg_transparent_jvp` in phase 0b).** `jacfwd` and `jacrev` are built on `vmap`, so a custom `autograd.Function` used under them needs `generate_vmap_rule = True` (or a `vmap` staticmethod). And `forward` returning `x.detach()` returns a view of an input. *Repair:* set `generate_vmap_rule = True`; return `x.view_as(x)` (or a clone); extend the test to `jacfwd` and `jacrev` explicitly.
- **ES1-m2. The ER1 row of v10.4-2.** ER1 as filed folds the gap into one affine step that reads the real frame with γ = 1. The fold is exact as an affine composition, but it composes the wrong two steps, so `slot.conform.gap_fold` (folded loop = unfolded absence rows) fails on gap frames for [P-ER1] as filed. *Repair:* the row reads "`fold` by composition of two steps (absence at x = ∅, γ = 1, duration κ_u(Δ)(1 − 𝟙^held); then the frame at γ = 0); [P-ER1] as filed fails gap_fold on gap frames and is superseded by [P-ES2] §3.4".
- **ES1-m3. Count priors in G_f (found by ES6 §5.2).** `SourceDecl.moment_prior_her_block` covers moment priors only. J-tc-a's C̄₀ has draw and ghost rows; substitution of the prior's 𝓗 entries belongs in G_f by the same argument as T3. *Repair:* rename the flag `prior_her_rows` and apply it to count states (C̄₀'s 𝓗 rows join `source`); ES6's "passes by construction" (entrywise decay) is then the test's expected outcome.
- **ES1-m4. The ghost's law.** v10.4-3 draws a truncated normal in both regimes. ES6 shows the training implied draw is clipped, so in training the ghost must be clip(𝒩(0, I), ±ε_max). *Repair:* `inp.ghost` takes the regime's law; `acts.ghost_law_matches_draw` joins the 0b group.
- **ES1-m5. One V2 rule.** V2.pk (sharpness as peak minus side band beyond 150 ms, stability as the share of interactions with anchor MAD ≤ 20 ms, L2 at each span's anchor) avoids CCER1's 30-ms half-width trap. Two refinements from ES3 belong in it: (i) **stability against a line, not a constant** (Theil–Sen over each interaction's spans), because two free-running recorders drift (tens of ms over a long interaction at ordinary crystal tolerances, from memory), and a constant-offset MAD test would keep a drifting leak; (ii) **L2 at the interaction's fitted lag**, not each span's own anchor, which is one noisy argmax. Leave out ES3's coherence ratio (ES3-m1). Note for the record: the band's side lobe near ±190 ms is ≈ 0.16 of the peak for a white envelope, larger for rhythmic speech, so σ_c of a true leak is well below |r(ℓ̂)|; the placebo comparison is what makes σ_c usable.

### Expressivity and depth
Unchanged from v10 (Kalman fast weights with certainty, a per-block softmax read). What v10.4 adds mathematically is the right form of the guard: invariance under a group derived from typed leaves, with a value certificate for the realised class.

---

## 2. ES2: the satiable body, run-ready, with J-allo-a

### Strongest form
**The record's value is now the drive drop under the body's own transition operator, exactly.** One function 𝒮 moves the body in (1·h) and prices every remembered moment in (2·s): s_i = [D(ĥ) − D(𝒮_{τ_c}(ĥ; moment i))]₊. For every parameter value: the body stays in (0, 1)⁸; a satiated seat reads exactly as the need-free twin; a moment is worth at most the present drive and nothing if its full step would not lower it; more intake is worth more and more load less. ϑ_N's site is live on the twin draw and exactly zero at satiation. The serious ER objection is answered on the main line at +21 tokens, with the intake form kept as a Rule-A arm.

Re-derived: P0 (convex combination); P1 (exact zeros, signed zero absorbed by addition); P2 (with the box maximum at (k, ℓ) = (r_b, r_lo) by P3′); P3′ (∂F/∂k = (1/c)[a e^{−a}(h* − ĥ) + (1 − h*)(1 − e^{−a})] ≥ ((1 − h*)/c)[1 − e^{−a} − a e^{−a}] ≥ 0, and the mirror for ℓ); P7; the composed gap step (a_f a_g, a_f b_g + b_f). The ramp is necessary for P1 and for s ≥ 0.

### Serious objection
- **ES2-S1. The surrogate's revival reach is overstated about a thousand-fold, so the revival claim and alive condition A2 rest on a wrong number.**
  - ES2 says the gradient to a variable above its level decays "like e^{−β_s(ĥ_v − θ_v)}" and reaches "about 3/β_s = 0.15". But the surrogate enters through Ψ(ũ), whose derivative in ũ_v is 2ω_v⁴ũ_v³/Ψ(ũ), times ∂ũ_v/∂θ_v = σ(β_s(θ_v − ĥ_v)). With ũ_v ≈ e^{−β_s d}/β_s for d = ĥ_v − θ_v > 0, the product decays like **e^{−4β_s d}** (e^{−2β_s d} when every other variable is satiated too, since Ψ(ũ) then shrinks with ũ_v).
  - On surr.py at β_s = 20 and ω = 1: relative to its value at the level, the gradient is 6.9·10⁻² at d = 0.05, 2.1·10⁻³ at 0.10, **4.6·10⁻⁵ at 0.15** (another variable at deficit 0.3: 5·10⁻², 1.5·10⁻³, 3.3·10⁻⁵). A variable 0.15 above its level is, for Adam with ε = 10⁻¹², still nominally revivable, but its update competes with sign noise: "reach 0.15" is not a fact about this surrogate.
  - *Repair (either; 0 tokens):*
    - **(a) restate:** "the surrogate's gradient falls by e^{−4β_s d} above the level (e^{−2β_s d} when all variables are satiated); its useful reach is about 1/β_s = 0.05 (≥ 5 % of its value at the level)", and set A2's band at ĥ_v − θ_v ≤ 1/β_s;
    - **(b) a per-variable surrogate on the drive term** that keeps the reach: in the backward only, replace ∂(ω_v u_v)⁴/∂u_v by 4ω_v⁴ max(u_v, ũ_v)³ evaluated with ũ_v at β_s/4 (reach ≈ 3/β_s again, bias ≤ 4·log 2/β_s on the cube's argument), pre-registered, never chosen by loss. (a) is the honest minimum; (b) is what CCER2's T2 asked for.

### Minor objections
- **ES2-m1. The straight-through code is not parenthesised.** §3.2 writes sg(x) + (y − sg(y)), which is bit-equal to x for finite y; the code line `sg(Psi(...)) + Psi(sp(...)) − sg(Psi(sp(...)))` evaluates as (sg(x) + y) − sg(y), which is bit-equal to x only when x = 0 (so P1 survives) but not in general (`allo.surrogate_forward_equal` would fail off satiation). *Repair:* parenthesise in `psi_st` and `ramp_st` (ES5's `ramp_st` likewise).
- **ES2-m2. The display and the gap sub-step.** (1·h) and ĥ in (2·s) show one application with 𝟙^gap_t, while §3.4 applies the line twice on a folded frame (absence at γ = 1, then the frame at γ = 0). That is a schedule fact, as ES3 states its "order step 0". *Repair (wording, where-list):* "on a folded frame the line is applied twice, the second time with 𝟙^gap = 0; ĥ reads the second application's load".
- **ES2-m3. Leaf typing.** The record's her-half is one tensor holding a `realised` part (ĝ°) minus an `own_cf` part (the share). A per-leaf type cannot split a sum. *Repair:* store the share as its own ring field (65 × 600 fp16 per stream, ≈ 78 kB) and subtract at the read; then `guard.realised_paths` and `allo.theta_site_only` test separate leaves. ES2's I-4 types map onto ES1's (`draw_to_her_own` = `own_cf`, `draw_to_his` = `source`).
- **ES2-m4. P2's bound with acts.** The record is priced on the subtracted moment at ϑ < 1 (P3″ says so). The bound s ≤ Ψ(ĥ) is unaffected; the label "a moment is never worth more than what she lacks" holds for the subtracted moment, not the lived one. *Repair (wording, §6).*

### Expressivity, special cases, literature
- **Against attention:** a per-key additive logit bias computed by running the model's own state transition on the key's content, then differencing a convex functional. No attention variant computes a key's bias as a one-step rollout of the carried state; none guarantees the bias vanishes exactly past a learned level.
- **Against SSMs:** (1·h) is a zero-order-hold diagonal selective SSM in a box; new is evaluating the SSM's transition on remembered inputs (a one-step "imagined" update, in the spirit of Dyna-style model-based valuation, from memory) without a separate model.
- **Against linear attention, fast weights, memory networks, Kalman fast weights:** no outer-product memory, no allocation, no uncertainty; the ring is FIFO for a minute.
- **Special cases:** β = 0 is the twin; `incentive = intake` is ER1 (nest exact except gap frames); `incentive = linear` is Keramati and Gutkin's first-order form with the net outcome. Not a special case of EN4's J-b1.
- **Originality:** the tie "the same operator fills the body and prices memory" is new in the record and, as far as I can place it, in sequence-model layers.

---

## 3. ES3: the turn-taking projection, run-ready

### Strongest form
**The field's own objective as the state, now bounded and with a clock-free leak rule.** A 256-way joint projection of both persons' voice activity over 2 s from a gated linear recurrence, tilted by a dyad memory in a Frobenius ball of radius 8, written once a moment's future closes by one stale step of the self-labelled cross-entropy whose step size, keys and lifetime are trained by L_VAP through the carried writes (the inner/outer split of test-time training, honestly stated). With U_r spectrally normalised, the fresh projected step never raises its own loss and the tilt's logits are bounded by 8 nats for every life length. The VAP citations are corrected against the primary sources, and CCER1's half-width test is corrected with the right arithmetic.

### Serious objection
None.

### Minor objections
- **ES3-m1. V2″'s criterion (c) tests coherence magnitude, which an attenuated leak fails without any jitter.** For a copy plus independent noise, coherence² = SNR/(1 + SNR) per band. Speech envelopes carry less power at 6–8 Hz than at 2–4 Hz, while her channel's own noise floor is flatter, so a leak at 0 dB in the low band and −6 dB in the high band has |C| ≈ 0.71 and 0.45, a ratio of 0.63 < 0.8: (c) keeps a pure fixed-path leak. *Repair:* drop the magnitude ratio from the firing rule; keep (c) as **linear phase only** (the residual phase SD after removing 2πfℓ̂, weighted by coherence), which is unbiased under SNR; print κ_I. With (a) and (b) the rule stays clock-free. (V2″ is offered to ES1, which took V2.pk; see ES1-m5 for what to merge.)
- **ES3-m2. Monotonicity of the write, stated at its true scope.** What holds: CE_s(clip(M − m∇CE_s(M))) ≤ CE_s(M) for M in the ball and m ≤ 2/L. The main write applies a gradient taken at M_{s−1} to the decayed M_{t−1}; neither the formed nor the fresh write as applied is a descent step on any one function. *Repair (wording, §1.2):* "for every parameter value, each write is a projected descent step on its own label's loss at the point where its gradient is taken, with the decay off; as applied it is a stale (formed) or current (fresh) step on a decayed point, bounded in norm by m_s√2". Add the sharper constant: non-increase needs only ‖U_r‖₂ ≤ 2.
- **ES3-m3. The stale bound uses the ℓ₂ Lipschitz constant ½ of softmax** (Jacobian diag(π) − ππᵀ, norm ≤ ½) ✓, but ‖M_{t−1} − M_{s−1}‖_F includes the decay's change, which is not a write. *Repair (wording):* "at most half of how far the memory moved, by decay and writes, during the window".
- **ES3-m4. J-vp-tc is co-hosting, not a join** (R-S1). *Repair (label):* "two independent states read together; neither writes or reads the other"; its complementarity rule stays the admission test.

### Expressivity, special cases, literature
- **Against attention, SSMs:** a linear recurrence with a 256-way joint head; the memory is a fast weight on the logits.
- **Against fast weights and EQ2:** test-time training with a horizon-exact delayed self-label and a ball constraint; the LMS rung (no certainty), beside v10's Kalman rung.
- **Literature (from memory unless ES3 checked it):** VAP (Ekstedt and Skantze 2022, checked by ES3), its stereo successors (2024, checked), dynamic evaluation (Krause et al. 2018), TTT layers (Sun et al. 2024), spectral normalisation (Miyato et al. 2018), projected gradient descent with step ≤ 2/L, phase-slope index (Nolte et al. 2008).
- **Special cases:** ρ_M → ∞ with Ũ_r unnormalised and the mean-probability bin rule is ER2; M ≡ M₀ is a VAP head on a gated linear recurrence.
- **Originality:** moderate in form; high in placement (a persistent, bounded, partner-specific tilt carried across sessions).

---

## 4. ES4: the evidence bank operational, and J-tc-a-e

### Strongest form
**Two settings that each carry a stated invariant for every parameter value.** Setting I: ER3's bank with a Granger null read from his own view, predictable presence, a capped restart weight that gives the e-detector a lived-time run length (≥ one lived hour to log 20 per bettor), a bounded read and stacked views. Setting E (J-tc-a-e): the bank bets on the draw-minus-ghost trace of her randomised act against his own-view null, and **Proposition G**: live, under "her draw does not move him", the conditional expected log-growth of every bettor is ≤ 0 **whatever his null law is, calibrated or not**. P1′ and G are complementary (one needs calibration and holds at stopping times; the other needs none and holds at fixed times), and ES4 says exactly which six scope conditions G needs.

Re-derived: P1′'s four steps with ν now F_{t−1}-measurable; G's four steps (exchangeability → centred trace difference → centred θ given 𝒢 → Jensen on log-sum-exp with c• on the simplex); the second-order term −½θᵀ(diag c − ccᵀ)θ; the scope rows G-1 to G-6 (each is necessary: I traced each read of h^{χ•}).

### Serious objection
None.

### Minor objections
- **ES4-m1. At the cap the run-length bound is attained by restart mass alone, so decision rule (iii) has little power.**
  - With small stakes, e^{𝓜_t} ≈ 1 + ωt (ã ≈ 1), which crosses 1/α = 20 at t = 19/ω: exactly the bound. Under a calibrated null the false-crossing rate is therefore ≈ the bound, not well below it; a mildly miscalibrated null also stays "within the bootstrap interval".
  - The same mass makes the read carry a lived-time clock: tanh(𝓜/10) for a slow bettor rises like log(1 + ωt) whatever he does (ES4 §3.4 labels the live level log(ω/(1 − ã)), ≈ 7.5 nats for the slow half-life at the cap).
  - *Repair (0 tokens for the rule; about +10 for the read, optional):* rule (iii) compares the crossing rate on shifted dyads with a **drift-only reference**, the same bank run with every stake at zero (equivalently the ghost bank on Seamless's shifted dyads), and fires on an excess; the bound stays a printed ceiling. Optionally the read becomes tanh((𝓜 − 𝓜⁰)/𝓜̄), 𝓜⁰ the drift-only recursion (64 scalars, F_{t−1}-measurable), which removes the clock from what Π sees.
- **ES4-m2. H₀^d is a total-effect null.** Live, ε_s re-enters her inputs and moves her later code and mean acts; if those move him, his record depends on ε_s and H₀^d is false. So the corollary's "her randomised act moves him" includes moves through her later deterministic acts. *Repair (wording, G-6):* "her deterministic part may move him only through what does not carry her past draws; any effect of a draw on him, direct or through her later acts, is outside H₀^d".
- **ES4-m3. The newest-pair swap form needs a measurability clause.** The factor E_t = 2q(o_t | X)/(q(o_t | X) + q(o_t | Y)), X and Y the newest pair's change rows, has conditional mean exactly 1 given 𝒢 ∨ σ(her frames ≤ t − δ − 1, pairs ≤ t − δ − 1) **only if q, as a function, reads nothing of her after t − δ − 1**. If q reads h, h^χ or her lived frames through t − 1, those frames reveal which member was rendered. *Repair (§14 wording):* "q is formed from his own view and her frames through t − δ − 1 only". With that clause the product is a test martingale with no null to calibrate, as ES4 says; its power sits at the dead-time lag only.
- **ES4-m4. ES4 and ES6 disagree on the ghost source, and both are partly right.** Proposition G uses only E[X_s | Z_s, 𝒢] = 0, which holds for the draw against the K-ghost mean (equal conditional means). So **G holds at `ghost_k = 4`**, contrary to ES6 §3.2's "needs one ghost". Exchangeability in law (CCER2's E[e^g] = 1 form and the swap form) does need a single ghost of the same law. *Repair (interface):* the bank may read the K-mean for G; the swap form, if written, reads ghost 1.
- **ES4-m5. Length.** E is +187 on J-tc-a, of which the act head is ≈ 170 of the total and the bank ≈ 181 of line (2). Nothing to repair; print the bank's share beside the count, as ES4 prints the head's.

### Expressivity, special cases, literature
- **Against every trained layer:** a state whose expected log-growth has a sign under a stated null for every parameter value is new in the record; Setting E's version needs no calibration live. I know of no sequence layer with either property.
- **Literature (from memory):** testing by betting (Shafer; Grünwald, de Heide and Koolen), e-detectors and the decayed Shiryaev–Roberts procedure (Shin, Ramdas and Rinaldo), randomisation inference and negative-control exposures (Lipsitch, Tchetgen Tchetgen and Cohen 2010), exchangeability martingales (Vovk). Proposition G is, in effect, a sequential randomisation test with a log-optimal bet whose null distribution comes from her own randomiser.
- **Special cases:** Setting I at `null_view = her_comp`, ω uncapped and the raw read is ER3; λ_G = 0, B = 0 is J-tc-inn with inert bettors; Setting E with the bank off is J-tc-a with the rate from his own view.
- **Originality:** high.

---

## 5. ES5: replay final, with need-conditioned replay (J-rp-hq)

### Strongest form
**ER4 final at 0 tokens, and the first need-conditioned join that is history-exact.** Every ER4 repair is a label, test, log or harness item; Proposition 1 is restated conditional on the selection. J-rp-hq adds ER1's body to the store (as part of each item's tag) and a need port W_d d̂ on the map read's query only, with the tag source taken from the need-free read. Writes, selection, retention, eviction and the body are invariant in the need's parameters for every value of the others; at any frame where nothing is short, the read equals the need-free twin's bit for bit **whatever the need was before**, which the need-biased forms (J-rp-allo, J-rb) lack because their need's pull is stored in the map. The refusal of a need-biased selection is argued on the brief's own criterion, with three escape forms tried and refused.

### Serious objection
None.

### Minor objections
- **ES5-m1. The premise of Proposition 2 is false as worded and true as needed.** "v10's contexts c, and the heads that read them, read no output of the read": in `map_step`, `build_x` reads `kb` (the block masses of the map read at t − 1) and `kp` (the key), both outputs of v10's own read path, so the contexts do read a read. What Proposition 2 needs is narrower and holds: **no context, key, keep flag or tracker reads `mread` (the replay read) or anything formed from it**, while `acts_allowed = False` (`cd_her` reaches only the forecasts; the keep tracker uses `hd.mu01`). *Repair (wording, item 11 and `rp.ctx_read_free`):* "no input of `build_x`, `read_key`, `keep.flag` or `trk.update` is formed from `mread`'s output"; and add the clause "given the input stream: with acts on, her rendered acts re-enter, so the need reaches writes through lived frames (ϑ_N's realised route)".
- **ES5-m2. What "need-blind writes" means after training.** Proposition 2 is an invariance in ν = (θ, T_a, W_d) at fixed other parameters. The selection reads the body level b (in the tag), and the lack is d̂ = [θ − b̂]₊, a monotone function of b for the trained θ; A, W_ζ are trained jointly with ν through the read of M. So χ can learn to track the lack. *Repair (label beside the join; the L-bχ lesion already tests it):* "writes read her body's level, never its lack; the selection may learn a function of the level that tracks the lack for the trained levels; Proposition 2 is invariance in the need's parameters, not independence of what selection learns"; print, read by nothing, the R² of χ's body component on d̂ against on b.
- **ES5-m3. The body's gap step reads the last real frame.** `forget` calls `self.body(Z.b, Z.x_prev, gap, …)`, so the absence relaxes toward the last pre-gap frame's balance with the gap flag. ES2 (and ER1's birth) use the absent frame x = ∅, γ = 1. *Repair:* use the absent frame, as ES2 §3.4; one body law across [P-ES2] and [P-ES5] (`nest.body_shared`).
- **ES5-m4. The Mattar–Daw note is right** (their "need" is expected future occupancy, a successor-representation quantity, not a deficit; from memory), and so CCER1's phrase "turns Mattar and Daw's need into a satiable term" conflated the two. Accepted; no repair.

### Expressivity, special cases, literature
- **Against attention:** the need is a query term, the brief's "needs form the query over memories" in its most literal form, but only a single linear tilt (W_d ∈ ℝ^{64×8}) of one read key, normalised: it selects a direction of recall, it does not price items. ES5 says what it gives up.
- **Against linear attention and DeltaNet:** the age-0 corner is gated DeltaNet with multiple writes; replay adds a learned, tag-keyed schedule.
- **Against Kalman fast weights:** LMS, no certainty.
- **Special cases:** W_d ≡ 0 is CCER3's J-rp-h with the body in the tag; the body is ER1's (1·h) and equals ES2's 𝒮 (ES5-m3 aside).
- **Originality:** "need keys the read and never the write, history-exact" is new in the record.

---

## 6. ES6: J-tc-a frozen

### Strongest form
**J-tc-a at +7 tokens, with three exactness gaps found and closed.** (i) The ghost's law must follow the regime's draw law (clipped in training, truncated live), which holds even under a calibrated head. (ii) The population prior C̄₀ learned on recorded people would put an inherited draw-minus-ghost contrast into every life; tying its ghost rows to its draw rows makes the contrast formed in this life only, at every (pull, floor) cell. (iii) At pull on the table's decay reads h^χ, which reads her re-entered frames, so count-level exactness needs pull off as well as keep and level off. `ghost_k`'s rule reads no metric formed from 𝓗 (CCER1's held-out-L_pred rule correctly refused). J-ct-ag gives J-ct-a an exact ghost form at equal state and −12 tokens.

### Serious objection
None.

### Minor objections
- **ES6-m1. Gauss–Hermite weights.** With 20 physicists' nodes x_j and weights w_j, E[σ(a + bε)] = Σ_j (w_j/√π) σ(a + b√2 x_j). The raw weights sum to √π ≈ 1.772. *Repair (where-list):* "ϖ_j = w_j/√π (Σϖ = 1)".
- **ES6-m2. The truncation bias has a free second-order repair.** Replacing ζ_j = √2 x_j by **ζ_j = √(2v) x_j**, v the regime's per-coordinate variance (truncated at ε_max = 2: v = 1 − 2ε_max φ(ε_max)/(2Φ(ε_max) − 1) = 0.774; clipped: 0.921), matches the projection's variance. On gh.py (40 random units, d = 32, 4·10⁵ Monte-Carlo draws, MC error ≈ 10⁻³) the largest centring error fell from 2.5·10⁻² to 5·10⁻³ under truncation and from 1.1·10⁻² to 7·10⁻³ under clipping. *Repair (where-list, 0 tokens):* regime-specific ζ_j; `ctg.centre_bias` printed as before.
- **ES6-m3. The sign of the K > 1 log-lift bias.** E log(C + γ̄) ≈ log(C̄ + γ̄) − ½Var/(C̄ + γ̄)², so the draw row (larger variance) has the lower expected log: the draw-minus-ghost log-lift is biased **negative**, i.e. a spurious "her draw lowers his rate". *Repair (wording, §3.2):* state the sign; rule (ii) unchanged.
- **ES6-m4. "The bank needs one ghost" is too strong** (ES4-m4): Proposition G holds with the K-mean; only the law-exchangeability forms need ghost 1.

### Expressivity, special cases, literature
- **An intention-to-treat contingency table with a negative-control exposure** (CCER1's reading, kept); the K-ghost mean is a Monte-Carlo control variate (antithetic in spirit) for the compensator.
- **Special cases:** `ghost_k = 1`, `tc.c0_tie = off` is ER6 (`nest.er6_tca`); J-ct-ag at K → ∞ and J-ct-a-c meet (Monte-Carlo vs quadrature centring of the same expectation); J-ct-ag in training ≈ EQ4 main's her rows plus a noise row.
- **Originality:** the prior tie and the regime-matched ghost are new; the operation is ER6's.

---

## 7. Joins and special cases (each at most three equations)

**Special cases, in one list:** ES5 main = ER4 (bit for bit); ES2 at `incentive = intake` = ER1 (except gap frames); ES3 at ρ_M → ∞, unnormalised U_r and the mean rule = ER2; ES4 I at ER3's views and raw ω = ER3; ES6 at K = 1, tie off = ER6; J-rp-hq at W_d ≡ 0 = J-rp-h; J-ct-ag (K → ∞) ≈ J-ct-a-c; EQ6 main ⊂ J-tc-inn ⊂ ES4-I (at λ_G = 0, B = 0).

**Joins written this round, checked:** J-allo-a 468 / 547 ✓; J-vp-tc 869 / 889 / 972 ✓ (co-hosting, R-S1); J-tc-a-e 1,122 / 1,142 / 1,225 ✓; J-rp-hq 698 / 777 ✓; J-rp-ta 839 / 918 ✓; J-ct-ag 626 / 705 ✓; J-ct-a-c 665 / 744 ✓.

**Joins proposed for ET (estimates from the filed lines on this script):**
- **J-tc-a-h: ES6's frozen J-tc-a with ES4's own-view rate** (a^C from h^{χ•}). ES4's generic three-view form of (3) costs about what it saves (ES4: about −40 for the generic form against the third view's mask): ≈ **945–965 weak**. Property: ES6's count-level proposition then holds at **pull on** as well (the decay is a function of his record, independent of ε_t given F_{t−1} under H₀^d), and J-tc-a-e's G-3 holds by construction. Cost: the table forgets without seeing her rows (power, not validity; ES4 already pays it).
- **J-vp-n: ES3's projection with ES5's need port and the shared body law** (ES2's 𝒮). (1) the tuple (π, h, b): ES3's line (1) plus the body; (2) ES3's memory, unchanged; (3) ES3's read with M_tᵀ nrm(k_t + W_d d̂_t), d̂_t = [θ − b_t ⊙ e^{−T_a ⊙ ℓ_t}]₊. ≈ 372 + ≈ 185 + ≈ 40 ≈ **600 weak; ≈ 620 R sym.; ≈ 700 R wr.** (4 state rules: h, M, b, and the ring as primitive). By ES5's Proposition-2 argument the writes (π_s, k_s, M) are invariant in (θ, T_a, W_d), and at d̂ = 0 the read equals the need-free read bit for bit (the twin defined by the same expression at d̂ = 0, since re-normalising a unit vector is not bit-exact). It puts the brief's "need forms the query" on the shortest state in the record and gives the body a training signal through turn-taking.
- **J-tc-a-e with ES6's frozen line (2):** the K-mean ghost row and the prior tie in ES4's E: +7 → **1,129 / 1,149 / 1,232**. G holds at K = 4 (ES4-m4).

**Refused (each would need four lines or breaks a property):** ES2's full-step incentive inside ES5's χ (the deficit would select what is written; ES5's criterion); ES2's incentive on ES3's read (a second state with its own read beside a two-state family: four lines); ES4's bank on ES3's projection (J-vp has no law of his change times, so no null to bet against; the 256-way projection could serve as one only for vocal onsets, a new design, not a join).

---

## 8. Most promising and boldest

- **Most promising: ES2.** It is the first operation whose Principle-6 properties are theorems for every parameter value **and** whose recall value is now exact (the same operator fills and prices), at +4.7 %. Its objections are a restatement or a backward-only form (S1) and three code-level labels; its lean is 0.95 day on a 4090 with ϑ_N live for 4.5 more data-centre hours. It also supplies the body law that ES5's join and my J-vp-n reuse.
- **Boldest: ES4's J-tc-a-e.** A trained state whose live evidence cannot grow on average from a wrong model of him, only from her randomised act moving him; with the swap form (one clause added), it is one step from an anytime-valid randomisation test carried inside a sequence model. It pays with the longest setting in the record (1,225 R wr.).

Noted beside the picks: ES5's J-rp-hq is the cleanest need-conditioned memory (history-exact satiation); ES3 remains the shortest new state; ES6's prior tie is the round's most consequential small catch.

---

## 9. For the home desktop (proposed, not decided; the final set is the operator's)

**Three designs from rounds EA–ES: EQ6 (timed contingency; the shared base), ES2 (the satiable body with J-allo-a's acts), and ES4's Setting I (the evidence bank).** All on the shared anchor (v10.2's map family with EH2, plus EN2 lean: 146.9 + 20.75) with EQ6 lean 15.7 and the readings cache 0.75 once: **shared base 184.10**.

**Blocks (central, net of phase 0b):** ES2 lean 13.7; ES2 acts adder 4.5; ES4 Setting I adder (with EQ6 in the set) ≈ 13.0; ES3 J-vp with EQ6 9.67 (filed) or 6.24 (chunk-batched); ES5 J-rp-hq 38.4; ES4 Setting E 14.85; ES6 J-tc-a adder 10.86. Data-centre = A100-80G-class GPU-h; home = one 24-GB card at κ 1.3 / 1.6 / 2.0. Planning priors, not measured; phase 0a's profile replaces every home figure.

| Proposal (not a ranking) | Blocks | Data-centre (central) | **Home days at κ 1.3 / 1.6 / 2.0** |
|---|---|---|---|
| **Q1: base + ES2 lean + J-allo-a acts + ES4 Setting I** | 184.10 + 13.7 + 4.5 + 13.0 | **215.30** | **11.66 / 14.35 / 17.94** |
| **Q2: base + ES2 lean + ES3 (J-vp, filed footing)** | 184.10 + 13.7 + 9.67 | **207.47** | **11.24 / 13.83 / 17.29** |
| **Q3: base + ES5 J-rp-hq** (replay and need in one family) | 184.10 + 38.4 | **222.50** | **12.05 / 14.83 / 18.54** |
| for scale: Q2 with ES3 chunk-batched | 184.10 + 13.7 + 6.24 | 204.04 | 11.05 / 13.60 / 17.00 |
| for scale: base + ES4 Setting E (J-tc-a-e) | 184.10 + 14.85 | 198.95 | 10.78 / 13.26 / 16.58 |
| for scale: base + ES6 J-tc-a | 184.10 + 10.86 | 194.96 | 10.56 / 13.00 / 16.25 |

**What each adds:** Q1, the body with ϑ_N live (proxy on Seamless) and the only state with a lived-time run-length invariant; Q2, the body beside the field's own turn-taking state (ϑ_N's site without effect, no acts); Q3, replay as the write with history-exact need-keyed recall. **Prices only. Which set is trained is the operator's. No cut order selects among these.**

---

## 10. Slots for round ET (a deepening round)

ET is due to start before 2026-12-23 03:00 KST on the present pace, so the six-designer version applies; the two-designer version follows for the case that it starts after.

**Six designers (all deepening):**

| Slot | Deepens | What it does |
|---|---|---|
| ET1 | ES1 | **v10.5 and harness v19, filling [P-ES2] to [P-ES6]:** value coverage beside tangent coverage (ES1-S1); the vmap rule and view-safe transparent Function (m1); [P-ER1]'s gap row (m2); count priors in G_f (m3); the regime-matched ghost law (m4); V2.pk with drift-allowed stability and per-interaction L2 (m5); `rp.ctx_read_free` narrowed (ES5-m1); the ES blocks re-summed, none ranked |
| ET2 | ES2 | **The satiable body final:** the surrogate's reach restated or the per-variable surrogate (S1); parenthesised straight-through (m1); the folded-frame wording (m2); the share as its own ring field (m3); one body law shared with [P-ES5] |
| ET3 | ES3 | **J-vp final and J-vp-n written:** phase-only criterion (m1); the write's monotonicity at its true scope (m2, m3); J-vp-n (need port on M's read, ES2's body) written and counted, with Propositions 2–3 restated for it |
| ET4 | ES4 + ES6 | **J-tc-a-e final:** J-tc-a-h (ES4's own-view rate in J-tc-a, count-level exactness at pull on); the K-mean ghost and prior tie in E; rule (iii) against the drift-only bank, optional 𝓜 − 𝓜⁰ read (ES4-m1); the total-effect wording (m2); the newest-pair swap form written and counted as an arm with the measurability clause (m3) |
| ET5 | ES5 | **J-rp-hq final:** the narrowed premise and the input-stream clause (m1); the level-not-lack label and probe (m2); the absent-frame gap step (m3); whether the need port should be per read window (W_d per h), counted |
| ET6 | ES6 | **J-ct-a's ghost form for EQ4's owner:** normalised GH weights and the moment-matched node scale (m1, m2); the sign of the K > 1 bias (m3); J-ct-ag with the prior tie as EQ4's frozen source if its owner reopens it |

**Two designers (one critic covering mathematics, trainability and principles):**

| Slot | Deepens | What it does |
|---|---|---|
| ET1 | ES1 (+ ES4/ES6 hosting items) | **v10.5 and harness v19:** ES1-S1 and m1–m5; [P-ES2]–[P-ES6] filled from the filed ES designs with this review's repairs as their owners' wording (regime ghost law, K-mean for G, own-view rate, `rp.ctx_read_free` narrowed); the ES blocks re-summed on CCEQ2's κ footing, none ranked, with the cut-order label |
| ET2 | ES2 + ES5 | **The need family final in one file:** ES2's body with the surrogate repaired, J-allo-a, and J-rp-hq on the same body law (ES5-m1 to m3), each three lines and counted on both footings; J-vp-n written as a third setting if it stays three lines |

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
