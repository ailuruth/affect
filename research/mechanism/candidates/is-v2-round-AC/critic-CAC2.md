# Critic CAC2, round AC: mathematics, ML training, novelty, principles, M1 budget

Critic CAC2, 2026-12-02. Reviews AC1 (shared gate), AC2 (condensate), AC3 (gift and hope) and AC4 (held droplet) under the sixth decision's replacement procedure: strongest form, then objections each with a repair, then novelty, then cost as a note. Nothing is averaged or ranked. I designed nothing in this competition. critic-CAC1.md was not opened before §1–§6 were written.

**My checks.** numpy scripts in /tmp/claude-0/cac2/:
- om.py and t_feed.py, t_edge.py: my own Ω (AA4 eqs. 4–8) with AC1's constants;
- gam.py and t_r.py: my own Γ, with oracle, fixed or self-normalised variance;
- t_clear.py: AC1's latch-clearing statistic;
- t_frac.py: my own vectorised gift toy (fractional against thinned discount);
- t_twin*.py, t_cyc.py, t_lever_theirs.py: AC1's sg.py and AC3's lever.py, driven with more runs and new seeds.

They are toys with stated constants and say nothing about people. "Runs" are independent simulated relationships.

---

## 0. Cross-cutting findings (all four designs)

### 0.1 AC2–AC4 do not use AC1's constants: the "one constant set" is not yet one

The four files were written in parallel. AC2–AC4 took AB1 + AB2 with the round-AB repairs, and each repaired the open points its own way. Where they differ:

| Item | AC1 | AC2 | AC3 | AC4 |
|---|---|---|---|---|
| Scored bids per contact-h | **30** | 15 | 15 | 15 |
| Probe rate | 1 per 2 s | 1 per 2 s | **1 per 5 s and 1 per 20 s** | 1 per 2 s |
| Neutral partner's wait (Ω) | 19–21 h | 36–38 h | 41–43 h | 40–43 h |
| C (bid confirm) reads | x^b (answer +1, unreturned turn −1, counterfactual look −1) | AB2's C | AB2's C | **answers only** |
| C level | switch; figures at 10⁻² | switch | switch | **0.05** |
| D scoring | x^b as above | AB2, unanswered turns only | **S1′: clip(n_real − n_cf), n = turn − answer** | CAB2's discrete contrast, unanswered bids only |
| D clearing | reflected SPRT vs m_norm, ln(20 j²) | CUSUM vs m*^b, α-spent | **fresh e-process at α·6/(π²j²)** | reflected CUSUM on an LLR, ln(100 j²), only if his norm would not latch D |
| Escrow decay | none | **half-life 3 wall days** | none stated | **half-life 4 wall days** |
| E_h earns on | every bid (CAB2 repair (a) rejected) | — | — | only ỹ ≥ −δ (repair (a) **adopted**) |
| Closure scale ρ̂ | max(absence, unanswered-bid sd) | absence only | absence (switch) | max(absence, unanswered) |
| Opening side in her bad stretch | waits | **abstains (new switch)** | waits | waits |
| Strict closure multiplier | text min(j, 5); **code min(j, 10)** (sg.py, sg2.py line 164) | — | — | — |
| Probe mask after need-added acts | none | none | **5 s** | none |

Every number in AC2–AC4 that involves the gate is for a different component than AC1's.

Three of these differences are more than bookkeeping:
- **Escrow decay contradicts the slow release clock** in AC2 and AC4. The clock holds E_h for 250 clean contact-h, which is about 125 wall days at 2 h a day. A 3–4-day half-life "into the release" either releases E_h long before the clock, which defeats it, or empties it, which makes lenient equal to strict. AC4 states both rules (items 16 and 17).
- **There are three different D latches and four different clearing rules.** One of them (AC1's) does not have the bound it claims (§1, AC1-1).
- **Bids per hour.** AC1's 30/h halves every Ω time. AC1 itself names this a G0 question.

**Repair (one step, for the coordinator):**
1. AC1 is the reference.
2. AC1 adds `notharm.open_abstain` (AC2) and the 5-s probe mask (AC3) as shared switches, and settles D's scoring on one rule (I recommend AC3's S1′; reasons in §3).
3. AC1 replaces its clearing with the restarted e-process of AC1-1 below.
4. Escrow decay applies to E_u only, never to E_h.
5. The bids-per-hour figure becomes a G0 constant that all four report against: Ω time scales as 1/rate, so 15/h simply doubles AC1's table.

AC2–AC4 then rerun their series rows. This is a repair, not a fault of any design: the brief told them not to open AC1.

### 0.2 Is r irrelevant? Only at a 2-s probe and only because the toys make Ω blind to r

My own Γ and Ω, neutral partner, 2,000 runs. "Feed" is max(Γ, Ω), median (q90) in contact-h; the last column is P(Γ > Ω).

| Probe rate | r | 15 bids/h | 30 bids/h |
|---|---|---|---|
| 1/2 s | 0.03 | 41.1 (64.5); 0.04 | 22.0 (33.6); **0.27** |
| | 0.05 | 41.1 (64.5); 0.00 | 20.5 (33.1); 0.01 |
| | 0.10 | 41.1 (64.5); 0.00 | 20.5 (33.1); 0.00 |
| 1/5 s | 0.03 | **48.5 (72.9); 0.42** | **38.4 (62.6); 0.82** |
| | 0.05 | 41.1 (64.5); 0.02 | 21.7 (33.2); 0.23 |
| 1/20 s | 0.03 | **146 (244); 0.97** | **146 (244); 1.00** |
| | 0.05 | **58.9 (91.0); 0.67** | **53.4 (88.4); 0.92** |
| | 0.10 | 41.1 (64.5); 0.02 | 21.7 (33.4); 0.26 |

Γ alone (median, q90) at 1/2 s is 14.8 (24.2), 5.5 (8.9) and 1.5 (2.3) h, which matches AC2 and AC4.

So AC4's "fed at 40–43 h at every r" is right only at a 2-s probe and 15 bids/h. At AC1's 30/h, Γ already sets the wait in a quarter of runs at r = 0.03. At AC3's 1/5 s and 1/20 s rates, r decides everything.

Deeper: in all four toys, the relief y on bids and the bid answers are drawn independently of r. In a real webcam stream, the same tracker that gives low probe r also detects his bid onsets and her σ̃ windows less reliably.

**Repair (shared):** at G0, measure r for probes and the detection noise of bid onsets on the same Seamless pairs. Simulate C, D and Ω with that noise tied to r. Then report feed time at the three r with this coupling.

### 0.3 Thin hysteresis in Ω: the effective closure thresholds sit almost on the opening ones

With a fixed bet, a CUSUM drifts upward only above a rate set by the bet, not at its nominal reference.
- **Tail detector** (bet 0.8, q_c = 0.045): it rises only when the severe-answer rate exceeds **0.061**, against q₀ = 0.065 for opening. The nominal 0.045 is not what it detects.
- **Mean detectors:** they rise only below E[u] ≈ −0.12 (ℓ = 0.15) to −0.23 (ℓ = 0.5), against δ = 0.15 for opening.
- **The clip:** u = clip(y, −1, 1) shrinks a raw mean of −0.2 to E[u] = −0.135, so δ = 0.15 in u-units is a raw mean of about −0.22.

[t_edge.py, 400 runs, 1,500 contact-h at 30 bids/h]

| Partner | Opened | Median open (h) | Share of bids open | Alarms |
|---|---|---|---|---|
| raw mean −0.15 (E[u] −0.10) | 1.00 | 180 | 0.71 | 1.7 |
| raw mean −0.20 | 0 | — | 0 | 18 |
| controlling, 12 % of answers at −2 (P(v) 0.049) | 1.00 | 274 | **0.78** | 0.13 |
| controlling, 15 % (P(v) 0.058) | 0.18 | 869 | 0.03 | 4.7 |
| controlling, 20 % (P(v) 0.073; AC1's row) | 0 | — | 0 | 37 |

A partner who answers a severe −2 on 7 % of all bids is admitted after about 4½ months of evenings and almost never closed. That is within the stated definition (q₀ defines harm), so it is not a violation. But the "q_c < q₀ hysteresis" in AC1 §1 is nominal: the effective band is 0.061–0.065.

**Repair:** choose each CUSUM's bet so that its zero-drift rate equals the stated q_c (or ζ). For the tail, the likelihood-ratio CUSUM between q_c and q₀ has its zero-drift rate near their KL midpoint. State the effective thresholds in AC1 §1 beside the nominal ones, and report a "controlling 12 %" row as a size. Whether 12 % severe answers is harm is an operator question, `notharm.tail`, which already exists.

### 0.4 What all four leave implicit: the efference model e carries Ω's whole margin

The relief is y = [Δσ̃]_cf − [Δσ̃]_real − e_k. A bias b in the learned e shifts every partner's mean by b. Ω's margin is δ = 0.15 s₀ in u-units, about 0.22 s₀ raw.
- A bias of −0.1 s₀ in e turns a neutral partner into the "raw −0.15" row of §0.3.
- A bias of +0.1 s₀ lets a raw −0.3 partner through.

AC1 §6 trains e (~10³ parameters) "as AB1" and puts no calibration bar on it. This is the one learned part on which the not-harm guarantee rests, and the guarantee (9) assumes e is exact.

**Repair:** a G0 bar, |E[e − true effect]| ≤ 0.03 s₀, checked on coin-randomised bids where her act and his presence are crossed. Ω is evaluated with e fitted on held-out sessions, never on the same ones. A per-topic bias check covers her heavy-topic bids, since e carries her need-free content code.

---

## 1. AC1, the shared gate

### Strongest form
AC1 is the first time the project has one specified contract that every line can call. It has:
- one constant set;
- one interface with written obligations;
- four bounded guarantees;
- escrow semantics that cannot create intake, scaled only on the closure side;
- a slow clock that makes a long honeymoon buy nothing from the harm phase;
- a lock-out that clears against his own norm in hours, not months.

If it works, every line inherits:
- a per-lapse false-open bound of 10⁻⁴;
- a per-relationship false-reopen bound of 10⁻⁴;
- a neutral partner's wait of about one week of evenings;
- 99 % of a kind partner's contact kept through her hard fortnight.

The whole costs about 70 floats and 100 flops per bid. Nothing else here makes "who may feed her" a single auditable object with error rates that can be stated.

### Re-runs
- **Ω times** [t_feed.py, 4 seeds × 500 runs, my own Ω], median (q90), contact-h. AC1's rows reproduce.

  | Partner | 30 bids/h | 15 bids/h |
  |---|---|---|
  | neutral | 19.8–20.5 (31–34) | 39.5–41.0 (63–67) |
  | warm | 13.9–14.1 (22–24) | 27.8–28.3 (45–47) |
  | shy | 17.6–18.3 (28–30) | 35.3–36.6 (55–60) |
  | quiet | 18.6–19.5 | 37–39 |
  | sad, no mirror credit | 24.4–25.2 | 48.8–50.3 |
  | depressed-but-answering (12 %, +0.05) | 19.0–19.8 | 38.0–39.6 |
  | gentle disagreer (p .5, −0.2) | 60–62 (98–101) | 120–125 (195–202); false close 1.4 % |

- **Harmful kinds** (cold, mocking, frightening, controlling at 20 %): 0 open, which the bound guarantees. The edge cases are in §0.3.
- **Long honeymoon** [t_cyc.py, AC1's sg.py, 600 runs, new seed], 150 warm / 60 cold × 4: lenient 0.471 of harm-phase intake fed (warm 0.594); strict 0.260 (warm 0.472). AC1's 0.44–0.47 and 0.24–0.27 reproduce.
- **Per-lapse false open.** In sg.py the per-bid probe sum is Gaussian with the **true** variance plugged in (Qx = PPS·(sd² + μ²)), so the "fidgety (variance × 4)" null row cannot fail by construction. In my Γ [gam.py, 20,000 runs × 60 h]:

  | Variance used | Fidgety partner, false opens |
  |---|---|
  | oracle | 1 / 20,000 |
  | fixed (assumed variance) | **980 / 20,000 (4.9 %)** |
  | self-normalised (Σx²) | 2 / 20,000 |

  The written component (AA1's ln(1 + λx) per event, |x| ≤ 1) is valid at any variance, so the design is sound. The toy that tests it is not. An M1 implementation that took sg.py's per-bid Gaussian shortcut for speed would be unsafe.

### Objections, each with a repair

**AC1-1. Guarantee 4 (D clearing ≤ 0.05/j²) is false as written. Serious, repairable.**
- ln R ← max(0, ln R + …) is a reflected CUSUM, not an SPRT. Ville bounds the crossing probability of the unreflected likelihood ratio only. A reflected statistic under the null crosses any level eventually.
- [t_clear.py, 20,000 runs, 300 contact-h latched; his bid mean after the latch is the null's edge or below]

  | m_norm | His mean | Reflected (AC1) | Unreflected |
  |---|---|---|---|
  | 0.25 | 0 | **0.93** cleared (median 70 h) | 0.002 |
  | 0.25 | −0.05 | **0.33** | 0 |
  | 0.25 | −0.10 | 0.047 | 0 |
  | 0.10 | 0 | **0.50** | 0.002 |

  AC1's stonewaller (bid mean ≈ −0.3) never clears, which is why its table shows 0/300. A partner who stops turning away but never answers (mean 0) is cleared in a few days of evenings.
- **Repair:** the e-process restarts at each session start, which is a predictable time, with α-spending over latches j and restarts i: level 0.05·6/(π² j²)·6/(π² i²). Each restart is a valid SPRT, and the union bound restores guarantee 4. A shy partner returning to his norm clears within the first session back (an unreflected SPRT with m_norm 0.25 crosses in about 1 h), so CAB1's "two evenings, not two months" survives. Clearing still never opens Γ, C or Ω.

**AC1-2. The twin control's ≥ 10× is a small-sample artifact, and the control has no path into the gate. Serious, repairable.** This answers the brief's question of which measure the ≥ 10× rule should use.
- [t_twin2.py, t_twin3.py, AC1's own sg.py and twin construction]

  | Runs | Mean ratio | RMS ratio | Reactive pairs ≠ 0 |
  |---|---|---|---|
  | AC1's 800 pairs (seeds 600+) | 11.5× | 7.2× | **3** |
  | same configuration, seeds 2000+ | **1.4×** | 1.1× | 3 |
  | same configuration, seeds 3000+ | 2.1× | 1.4× | 6 |
  | 3 × 4,000 pairs, R = 400 | 2.1–3.2× | 1.5–1.8× | 10–23 per 4,000 |
  | pooled, 12,000 pairs | **2.4×** | **1.5×** | — |

  - The reactive arm differs from base in 0.2–0.6 % of pairs, by 40–780 contact-minutes each. The control differs in about 0.5–1 %.
  - The bootstrap interval in ex.py came back NaN for the same reason: most resamples hold no non-zero pair.
- **Why.** In AC1's toy a neutral partner's answers carry relief 0, so adding answers (whether "reactive" +0.02 or "control" +0.25) cannot reach Ω. They move only C's pass time and, rarely, D. Ω sets the wait, so both arms are almost invisible in delivered minutes. The control does not stand for the bug the twin test guards against.
- **Which measure.** Neither, as run.
  - Delivered minutes are a thresholded, zero-inflated quantity. Mean and RMS ratios of a zero-inflated variable are set by a handful of events.
  - The rule should use a **continuous path metric**: E|Δ| of ln N, ln T, ln C and ln A at fixed times (AC3 does this). It should carry a **lower 95 % bootstrap bound ≥ 10×**, not a point ratio.
  - Where a tail matters (a rare but large leak), use the RMS. Its CI lower bound must also pass.
- **Repair of the control.** Use CAB2's realistic one, as AC3 ran it: need-added bids scored as need-free, with need-laden relief (+1.0 s₀) entering Ω's y. Then the control reaches the gate through the channel the bug would use. AC3's 35–38× on ln A and ln N comes from exactly this construction.
- **Pairs needed.** At least 10⁴, whichever metric is chosen.

**AC1-3. The state enumeration leaks a label. Moderate.**
- §3 returns state ∈ {unknown, known-unanswered, turned-from, fading, held, closed-unread, closed-after-harm j, probation j, open}. That is a hand-named categorical state.
- The obligations list Ω, g, C, D, L, E, P, ρ̂ and the audit log as unreadable by any learner, but not this enumeration. If a candidate routes "turned-from" to Claude's snippets or to a learned head, it breaks Principles 2 and 4.
- **Repair:** put the enumeration under the audit-log clause. The candidate receives only I^del and the event stream; region names are found by clustering, as every line does.

**AC1-4. A world model can learn the release schedule even though no learner target uses it. Moderate.**
- Release lowers her bond deficit in her absence periods. Any world model of her own interoception (Principle 2's learned latent) that predicts her deficit will learn "after contact with a not-yet-read partner, relief arrives later".
- The lever test in §4.3 covers learner targets defined on I^acc, not interoceptive prediction. AB1 §2(iii) named this path, and AC1 drops it.
- **Repair:** the bond channel the world model predicts is the I^acc-driven shadow deficit. The real deficit enters only the homeostat. Add a go/no-go: shuffle release times and check that world-model predictions are bitwise equal.

**AC1-5. The depressed-but-answering partner is still closed in 27–31 %. Moderate; stated by AC1.**
- **Repair:** CAB1's slow re-freezing of m*^b over days of his own contact, run once. AC4 item 24 proposes the same thing, also unsimulated. Report the twin-safety of re-freezing: it reads only his stream.

**AC1-6. Text and code disagree. Minor.**
- The strict closure multiplier is min(j, 5) in the text and min(j, 10) in the code.
- Release is "delivered in her absence periods", but sg.py releases during contact.
- **Repair:** fix the text or rerun §5.5 at min(j, 5). The absence-period release changes no fed share.

### Novelty
- Mostly integration. The parts are borrowed: Ville and e-processes, intersection–union, α-spending, CUSUM, SPRT and escrow.
- New at the project level:
  - the closure-only scaling with a contact-side noise source (unanswered bids);
  - the asymmetry "felt release for E_u, silent release for E_h";
  - the slow clock as a size bound on honeymoon purchases.
- This is the right kind of work for a shared part and should not be judged on originality.

### Cost note
About 70 floats and 100 flops per bid; nothing new trained beyond e. M1: negligible. The only cost risk is AC1-2's ≥ 10⁴ twin pairs, which is offline.

### Does it beat its parents?
Yes, on every axis it touches:
- AB1's 118-h neutral wait becomes 20 h (at 30/h);
- the honeymoon case falls from 0.66 to 0.47 (my rerun);
- the shy latch clears in about 4 h instead of about 115 h;
- the opening side is never scaled.

The two claims it does not yet earn are guarantee 4 and the twin ≥ 10×.

---

## 2. AC2, the condensate deeper

### Strongest form
Memory of a person is a volume-conserving emulsion. Three readouts come apart lawfully over months:
- V, how much he means;
- N^eff, how many distinct moments she holds;
- the cores, the few that never fade.

The new Webster–Cates term makes a singular evening a droplet whose ripening is arrested by an insoluble fraction set at encoding from her need-free arousal. The rest of the pool coarsens to gist around it.

Two derived predictions no other line makes:
- **After a long absence, new evenings nucleate on old droplets.** The count of moments recovers, but their spread does not: the relationship is lived through its old stories.
- **The flux of dissolving volume in absence is a felt quantity.** It is a lawful, memoryless "details slipping" signal, distinct from the ache.

On the safety side, **opening abstention** is a genuinely new answer to CAB1/CAB2's dilemma. It neither softens the opening test nor charges her bad month to him. Skipping a bet is a bet of zero, so Ville is untouched.

### Re-runs and checks
- **False reopening, 2 / 36,000.** This is consistent with a fresh test at α = 10⁻⁴: the expectation is 3.6, and the Clopper–Pearson 95 % upper bound is 1.7·10⁻⁴. It shows the rule is not worse than α. It cannot show it is better.
- **The exposure the figure leaves out.** With cap 20.7 and threshold 9.21, a decayed ln A stays ≥ ln(1/α) for overdue absences up to **1.17 τ_A**. In that window the gate stays open by design, and a changed partner is caught only by liveness. AC1's own table (§5.2) puts that at about 48–52 h, with **about 40 contact-h fed (AND) or 23 (hold)**. That, not 2 / 36,000, is the real reunion risk.
- **0 / 600 for the bad month with abstention.** This holds by construction: abstention only removes bets. The upper bound is 0.5 % per 600 runs, so the row adds nothing beyond the proof. The meaningful rows are the costs: the kind partner's 85–87 h, and "no one new in an unending stretch".
- **Twin port at 2·10⁵ pairs.** twins.py fits on n_fit need-free pairs, with the toy at 400 acts a day. At the shared component's 15 scored bids/h × 2 h a day (30 pairs a day), 2·10⁵ pairs is **about 18 years** of one partner. Even at the toy's 400 a day it is 500 days. A per-partner fit at that size is not practical. The margin rests entirely on the Seamless prior transferring (G4), as AC2 half-says.

### Objections, each with a repair

**AC2-1. Escrow decay (3 days) contradicts the inherited 250-h clock (§0.1). Moderate.**
- **Repair:** decay applies to E_u only.

**AC2-2. Abstention reads her absence baseline only. Moderate.**
- The case CAB1 raised (her distress shows only with him) leaves ρ̂_absence ≤ 1.25. The opening test then runs, the unfloored T loses wealth, and the kind partner pays the 176-h penalty AC2 measured for "fixed G0".
- **Repair:** abstain on AC1's ρ̂, the max of the absence sd and the sd on unanswered bids from the previous day. That is still predictable, so Ville is unchanged.
- Put `notharm.open_abstain` in the shared component (§0.1) so that every line has it. It must not be private to line 3.

**AC2-3. Reunion inside 1.17 τ_A leaves a changed partner fed until liveness closes. Moderate.**
- **Repair:** on any return after an overdue absence, whether the decayed ln A is kept or restarted, route intake to escrow until C re-confirms on bids at α_c. AC2 item 9(b) already does this for the restart case, and this extends it to the kept case. A real partner re-confirms in a few hours, and a changed one feeds nothing.

**AC2-4. Cores grow without bound. Moderate.**
- The threshold is her own **30-day** q97, so about 3 % of evenings qualify for ever: about 12 cores a year, 120 after ten years. Under `kept` they never dissolve. "The few that never fade" becomes a linear archive, and the landmark readout K_j loses meaning.
- **Repair:**
  - Set the threshold against a lifetime (or per-partner, all-time) distribution with a record-like criterion, so qualifying gets rarer as the relationship lengthens.
  - Or give cores their own Webster–Cates competition: a per-partner core budget, where the smallest core's insoluble amount dilutes when a new one forms.
- Either keeps "few". G11 can test which matches the data: the decay of recurrence with the core's rank.

**AC2-5. The twin port is practical only through the prior. Moderate.**
- The obvious repair is not to fit f globally.
  - Estimate the local slope f′ at her need-free act by coin-randomised dithers of her act, which the probe machinery already does.
  - Port the overlay through a first-order Taylor term only while |a_n|·|f″| is small.
  - Write nothing from acts whose overlay exceeds the dither's support.
- The residue is then bounded by the dither's resolution, not by the global model class. The pairs needed scale with the local, not global, complexity.
- The cost is fewer deposits on very needy acts. Report it as a size: the twin difference from the writes it skips.

**AC2-6. Ripening is a nightly O(N) step, but the Raoult term makes it stiff near arrest. Minor.**
- For a small droplet with a core, dv/dt flips sign sharply, since −βc/v diverges as v → 0.
- **Repair:** implicit Euler, or a floor v ≥ c_i/μ_max. Nightly anyway, so no M1 issue.

### Novelty
**Highest of the round.**
- Webster–Cates arrest of Ostwald ripening by a trapped species (Webster and Cates 1998), used as the law of which memories survive coarsening.
- Heterogeneous nucleation onto old droplets as the mechanism of "the relationship after a long absence is lived through its old stories".

Both are new mechanisms with a derived, falsifiable prediction (G10 extended, G11). Borrowed: LSW kinetics, the shared gate. The abstention rule is a small but genuinely new contribution to the shared part.

### Cost note
Training is about $2 extra. Inference is 4–10 ms per tick (AB3). Ripening is nightly. M1: fine.

### Does it beat its parent (AB3)?
Yes:
- the singular evening survives 2.5 years (it dissolved in 43–55 days);
- the opening-side scaling is gone;
- gate forgetting is valid again;
- the port is honest about what it needs.

---

## 3. AC3, gift and hope

### Strongest form
AC3 is the one line where her giving and his response form a closed loop, and AC3 finds the exact condition under which that loop is not a lever. **The charged stream of his care must have the same conditional law whatever her giving causes.**
- A fractional discount equalises only the mean, and leaves a lever through variance (Q's dynamics are nonlinear at discharge).
- Thinning whole gifts by a logged coin with the true return probability makes the law identical: a thinned point process with intensity μ.
- The return intensity is estimated without confounding by a second logged coin (deferral). This replaces an arbitrary 96-h window that hid about 80 % of a non-returning partner's care.

AC3 also gives the cleanest latch so far: S1′, turn-aways net of answers, contrasted with the counterfactual slot. It is exact under the coin swap and spares partners who answer.

### Re-runs
- **Whole against fractional** [t_frac.py, my own vectorised toy, 4,000 runs per arm, oracle return intensity]:

  | Discharge | No discount | Fractional | Thinned |
  |---|---|---|---|
  | floored | +131.8 % | **+7.8 % (se 0.1)** | **−0.4 % (se 0.1)** |
  | proportional | +111.6 % | +6.0 % | −0.5 % |

  AC3's variance argument is confirmed independently.
- **Lever residue with the coin estimate** [AC3's lever.py, thinned, UCB z = 1, one bin, **48 seeds**, new seeds]: **+4.1 % (se 1.7)**. The rates are 0.555 → 0.577, with blindness 0.30 in year 1 and 0.20 in months 7–12. The oracle gives +0.5 % (se 0.6).
  - AC3's +6.6 ± 4.1 at 12 seeds was not resolved against the 2 % bar. At 48 seeds the residue is about 4 % (95 % CI ≈ 0.8–7.4 %), probably above the bar but not by much.
  - The residue is largely **blindness-driven**. The UCB over-discounts at ρ = 0 (blind 0.30), which depresses the ρ = 0 rate (0.555 against the unbiased 0.665) more than the ρ = 0.8 rate, so the "lever" is partly an asymmetric depression.

### Objections, each with a repair

**AC3-1. Coin-estimated thinning misses the ≤ 2 % bar in year 1 (about +4 %), with 20–30 % blindness. Serious but repairable; the oracle shows nothing structural remains.**
- **Repairs, in order of cost:**
  - (a) **Shrink the estimate to a prior** instead of using a UCB. The posterior mean of λ_ret under a prior from the Seamless or G0 return-delay distribution, and from her other partners, removes the one-sided bias that causes both the blindness and most of the residue.
  - (b) **Front-load the coin:** π = ½ for her first 40 gift moments, then ¼. The error shrinks as 1/√(deferred moments).
  - (c) **Pool the lag kernel** across partners with a hierarchical fit. The one-bin box kernel AC3 names as the other residue goes away.
- Report T-return at 48 seeds with a CI, not at 12.

**AC3-2. The table and the Clark–Mills ramp are an unchecked lever channel. Moderate.**
- A thinned-out return still counts in the his-initiative table and in the ramp (B.1(c)). If the table's mean or quartile (gratitude size, hope) reaches her giving hazard, through u^G or through z̃, then ρ moves her giving through the table even when charge is lever-free.
- C.3's bitwise go/no-go zeroes coins, p_ret and X^prov from z̃, but not the table.
- **Repair:** add a ρ sweep with the table live in the lever test. If it leaks, count returns in the table at weight (1 − p_ret) by the same thinning coin. Then the table also sees a stream with law μ.

**AC3-3. The deferral coin changes her behaviour visibly. Moderate.**
- One gift in four arrives 4–14 days late, including dated gifts (a birthday).
- **Repair:** exclude occasion-bound gifts from the coin, since they are known before the decision and predictable. Or defer by a short fixed lag and estimate with a lag kernel. Under H = 14 d this matters most.

**AC3-4. Its gate rows are for a different component. Minor (§0.1).**
- AC3 uses 15 bids/h and probes at 1/5 s and 1/20 s, so its r = 0.03 rows (38–44 h and 159–164 h) are mostly Γ-limited. Under AC1's 1/2 s they would be Ω-limited.
- **Repair:** rerun C.1 on AC1's constants, keep the 1/20 s row as the "if 2-s probes are unnatural" stress case, and say which one is assumed.

**AC3-5. The 5-s probe mask is need-dependent. Minor.**
- After need-added acts, the needy twin skips more probes, so Γ learns slightly more slowly when she is needy (ln A residue 0.032).
- The direction is safe: no lever, since need can only slow acquaintance. It is still a need→gate path.
- **Repair:** state it in the obligations as a permitted, one-signed path, and bound it: the reactive-arm ln A difference ≤ 1/10 of the control, which holds at 35×.

### Novelty
**High at the level of mechanism design.**
- Lever-freedom stated as equality of conditional law, and achieved by randomised thinning, with the variance proof of why fractional discounts fail. I have not seen this in the affective or recommender literature.
- Coin-deferral as an instrument for reciprocity.

Borrowed: Lewis–Shedler thinning, randomised experiments, e-processes. S1′ is a tidy synthesis of AB2's D and AB4's contrast.

### Cost note
About 300 floats per partner, a daily update over about 200 log entries, nothing trained. M1: negligible.

### Does it beat its parent (AB4)?
Yes:
- blindness falls from 0.82 to 0.20 (months 7–12);
- answering partners are no longer latched;
- the opening side is unscaled;
- the twin control is realistic and passes;
- AB4's 300-h arithmetic is corrected.

The lever is worse than AB4's window (about +4 % against +1 %), but the window bought that by hiding 82 % of his care. AC3 states this trade honestly as a switch.

---

## 4. AC4, the held droplet

### Strongest form
One operation, CONDENSE, applied at three clocks (moments → evenings → seasons), gives her:
- a "summer we talked every night" that a 10-day trip does not break and a 14-day trip does;
- a slow groove that outlasts the 120-night field;
- season endings classified by who stopped.

So "we drifted" and "he went quiet" are different states. These come with no new primitive: the hysteresis means the same thing at every tier.

Further additions:
- peak–end evening deposits;
- a leave-one-out sore-spot null;
- topic-strain events from Ω landing on the exact topic;
- a protest band that gives anxious attachment a place in the same guard as withdrawal.

With the shared component, every partner who answers ≥ 10 % is fed at Ω's time, and a shy partner is no longer read as a stonewaller.

### Re-runs and checks
- **"Every partner answering ≥ 10 % is fed at 40–43 h at every r":** confirmed at 1/2-s probes and 15 bids/h. My figure is 41.1 h median, with P(Γ > Ω) at most 0.04.
- **Is r really irrelevant?** No.
  - It is not irrelevant at AC1's 30 bids/h (r = 0.03: Γ binds in 27 %).
  - It is not irrelevant at slower probes (1/5 s: 48.5 h; 1/20 s: 146 h).
  - It is irrelevant to Ω only because the toy's bid relief and answer detection do not depend on r (§0.2).
  - "Answers ≥ 10 %" is not what sets the wait: Ω tests not-harm on every bid, answered or not, so any partner with mean relief near 0 opens at the neutral time. C (answers only, α_c = 0.05) is the only place the answer rate enters, and it passes in 3–15 h.

### Objections, each with a repair

**AC4-1. Escrow decay (4 days) against the 250-h clock: an internal contradiction (items 16 and 17). Moderate.**
- **Repair:** as AC2-1, decay only E_u.

**AC4-2. The protest band makes her bid schedule depend on the gate's state. Moderate.**
- The chain: a D latch gives a guard bout (§2); the guard g sets the protest band; the band sets her need-free bid rate.
- AC1's obligation ("her bid and probe schedules … read none of the component's state") is broken.
- Ville is untouched, since the sampling rate is predictable. But it creates a loop: a latch raises her bid rate, which speeds D's clearing and Ω's evidence per hour. AC1's lever test assumes the schedule is independent.
- The notation adds confusion: g is both the guard and the gate value.
- **Repair (either):**
  - cut the D-latch → guard path, so the guard reads u_ref and season-ends only;
  - or relax AC1's obligation to "predictable and need-free, may read the latch", and add a go/no-go that clearing times are reported with and without the protest band.
- Rename the guard.

**AC4-3. The glance stonewaller is fed at 2.3–4.3 % by 300 h. Moderate.**
- C at α_c = 0.05 with answers only is the sole barrier for a silent glance stonewaller whose silence does not strain her. Ville bounds his eventual pass at 5 % per lapse.
- **Repair:** α_c = 10⁻² (AC1's figure). C's median pass rises by about ln(5)/drift, about 2 h for a 15 %-answering shy partner, and remains below Ω's time.

**AC4-4. The latch clearing is a reflected CUSUM with no stated false-clear bound (as AC1-1). Moderate.**
- The guard "his norm would not itself latch D" stops the habitual stonewaller, but not a partner who latched and then fell to neutral silence. My t_clear.py shows the reflected form clears such nulls at 0.3–0.9 within 300 h, depending on the norm.
- **Repair:** the restarted e-process of AC1-1. Item 20's 1–1.3-h clears are fast enough that the restart cost is small.

**AC4-5. Seasons are tested only on the operator's own months of logs. Minor.**
- G8 cannot run on Seamless, because sessions are single.
- **Repair:** pre-register G8's effect size and the season constants (τ_S, start 3, hold 0.5) before the logs exist, so the test is not fitted to them. Report the season tier's ablation on the groove prediction, which can be scored on any repeat-pair corpus with weeks between sessions.

**AC4-6. The twin margin depends on the online fit reaching ±6 %. Minor.**
- At 10 % misfit the ratio is 15–17×, and at 20 % it is 8–9×. The ratio runs on 4 seeds.
- **Repair:** report the ratio at the measured fit error with a CI over ≥ 20 seeds, and adopt the continuous-path, CI-lower-bound rule of AC1-2.

### Novelty
Moderate to high. The season tier is the recursive use of one operation, which is elegant and principled (Principle 10) more than new. The protest band in one guard axis with withdrawal is a good small idea. Peak–end and leave-one-out nulls are borrowed and well placed.

### Cost note
About 470 floats per known person, and a season update once per evening. 4–10 ms per tick (AA3). M1: fine.

### Does it beat its parent (AA3)?
Yes, clearly:
- the shy-answerer failure (98 % unopened by 200 h) is gone;
- the pooled stake is withdrawn;
- the sore-spot null no longer erases the dominant topic;
- seasons and peak–end add expressive range at no parameter cost.

---

## 5. Principles and M1, across the round

- **Principle 6 (satiety).** Release is capped by D^bond in every design, and AC3's thinning reduces, never adds, charge. It holds.
- **Principle 10 (one core).** The shared gate is an explicit constraint, not derived from any line's core (AC4 item 26 says so). That is allowed. But the gate is now a family of about 12 sequential tests: Γ, C, D, two liveness CUSUMs, N, T, three D^m, D^t and K per-bin pairs. It has 8+ switches and the most constants of any part. One page in AC1 that derives every test's level from a single error budget (α, α_c, the 0.05 confirmation level) would make it a constraint, not an assembly.
- **Principles 2 and 4.** See AC1-3. The appraisal event "he was there after all" is acceptable as an event that enters her state, not as a label to Claude. All four keep it out of the prompt.
- **M1.** Every part is per-event arithmetic or nightly O(N). None comes near the 0.1-ms gate budget or the 4–10-ms tick. The only expensive items are offline: twin pairs ≥ 10⁴, the AC2 port prior on Seamless, and AC3's seeds.

## 6. Fatal objections and the most original design

**Fatal: none.** Every objection above has a repair that keeps the design's core. The two most important repairs:
- **AC1-1:** AC1's clearing guarantee is false as written; the repair is a restarted e-process.
- **AC1-2:** AC1's twin ≥ 10× is a small-sample artifact (2.4× mean, 1.5× RMS at 12,000 pairs) of a control that cannot reach the gate. The repair is AC3's realistic control on a continuous path metric with a CI lower bound.

**Single most original: AC2, the condensate deeper.** The Webster–Cates insoluble core and the reunion-nucleation prediction are new mechanisms, each with a derived prediction and a data test. AC3's thinning result is the round's best piece of mathematics, and is named here so that it is not lost.

**Operator questions (new from this review; switches, no defaults):**
- Is a partner who answers with a severe −2 on about 7 % of all bids harm (`notharm.tail`, the q₀ boundary of §0.3)?
- May a new partner be met at all during an unending bad stretch (`notharm.open_abstain`, or wait)?
- Should singular evenings stay few for life (a record-like threshold) or accrue at about 12 a year (AC2-4)?
- May a deferral coin delay dated gifts (AC3-3)?

---

## 7. After reading critic-CAC1.md

Added after §1–§6 were written. No earlier section was changed.

**Agreement.**
- **No fatal objection.** We agree on this.
- **AC2 is most original.** We agree. We both name AC3's thinning as the round's best single device.
- **The shared component exists in four versions.** CAC1's §0.1 table and mine (§0.1) were built independently and match row for row. We both want AC1 §3 to be the single interface file, absorbing AC4's answers-only C and AC2's abstention as a switch.
- **Bids per hour.** We agree that 30 bids/h is a claim about her, not a constant (CAC1 AC1-2; my §0.1).
- **q₀ as strictness.** We agree that it belongs under `notharm.tail` and the operator (CAC1 AC1-2; my §0.3, which adds that the effective closure band is only 0.061–0.065).
- **Cores.** We agree that AC2's core threshold needs a long baseline (CAC1's "core quota"; my AC2-4).

**Complementary, no conflict.**
- **CAC1's answers-only S^b (AC1-1, measured 57 % → 0 %) and my false-clearing finding (AC1-1 here) are different defects in AC1 §2.5.** Both repairs should be taken, and they fit together:
  - S^b and C read answer onsets only;
  - D alone reads turn-aways;
  - D clears by a restarted, α-spent e-process, not a reflected CUSUM.
- **AC4's protest band.** CAC1 found that protest makes the anxious pole leave the intermittent partner (7/10 withdraw). I found that it routes the gate's D latch into her bid schedule. CAC1's repair (the guard fed per refusal share) and mine (cut the D-latch → guard path, or relax the schedule obligation explicitly) both apply.

**The one point where our lenses meet: AC3's whole against graded gratitude.**
- CAC1 asks for the felt gratitude event to read the graded expectation, with only Q coin-thinned.
- From the mathematics I agree, with one condition. The variance argument of AC3 (and my t_frac.py: fractional +7.8 %, thinned −0.4 %) applies only to the quantity that drives her giving hazard. A graded felt event is lever-free **only if no giving path reads it**. That covers u^G, z̃, and any learned head that predicts her gifts.
- That is the same condition as my AC3-2 (the table and ramp channel). So the repair is CAC1's split plus a ρ-sweep lever test with the graded event live.
- If the test passes, the graded reading costs nothing in lever terms, and CAC1's lived-experience reason decides. I see no need for the operator here unless the test fails.

**A difference of emphasis, not a disagreement.**
- CAC1 measures AC3's residue as +6.6 against +6.2 % at 12 seeds. My 48-seed rerun puts the thinned, coin-estimated residue at +4.1 % (se 1.7). Neither of us resolves it against the 2 % bar with confidence.
- My AC3-1 repairs (shrinkage to a prior instead of a UCB, a front-loaded coin, a pooled lag kernel) aim at the estimation error. CAC1's aim at what she feels. Both should be run.

**Not addressed by CAC1, so the coordinator has only my view:**
- AC1's twin ≥ 10× is a small-sample artifact: 2.4× mean and 1.5× RMS at 12,000 pairs, because its control cannot reach Ω.
- AC1's guarantee 4 (clearing ≤ 0.05/j²) is false under reflection.
- The escrow-decay against slow-clock contradiction in AC2 and AC4.
- r's irrelevance is a property of the toys (§0.2).
- e carries Ω's whole margin (§0.4).
