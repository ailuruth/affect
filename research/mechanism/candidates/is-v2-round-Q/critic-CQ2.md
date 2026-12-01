# Critic CQ2, round Q: mathematics, ML training, novelty, principles, M1 budget

Critic CQ2, 2026-12-01. I designed and critiqued nothing else in this competition. I reviewed Q1 (Arbor, deeper), Q2 (Face Morphogen, fourth form), Q3 (Plasmodium, new primitive) and Q4 (Looking Glass, new lens) under the sixth decision's REPLACEMENT PROCEDURE: strongest form, objections each with a repair, novelty, cost last. There is no ranking and no averaging. I wrote these reviews before opening critic-CQ1.md.

**My checks.** Scratch numpy/scipy scripts are in /tmp/claude-0/cq2/ (never in the repository). They are toy checks of the designs' own claims, not results about people.
- `q1latch.py`: Q1's bistable bands, the plateau hold, and the surrogate gradient.
- `twin_cl.py`: world-cut and closed-loop twins with different deficit histories, keyed on actual acts and on need-free acts.
- `q3phase.py`: Q3's phase-resolved tubes.
- `q3solve.py`: Q3's Laplacian factor and solve cost, conservation, and stale-factor determinism.
- `q4p6.py`: Q4's approval-up-to-enough selection against Principle 6.

---

## Cross-cutting findings (apply to more than one design)

**X1. Exact zero holds only under a world cut, and only when stored events are keyed on her need-free acts.** `twin_cl.py` sets up two twins with different deficit histories, both sated later. His response stream is the same for both, and the shared noise keys are the same.
- If stored event channels (answer, unanswered-while-attending, depth, the answer forecast) are keyed on her **actual** acts, the twins' stored depth and forecast differ after satiation by 0.30 (world cut) and 0.32 (closed loop).
- Keyed on her **need-free** acts (the same uniforms drawn against the need-free hazard), the world-cut difference is **0** and the closed-loop difference is **0.008**.

So no design can be exactly zero in closed loop, because his replies to her need-driven acts are real experience. The honest target is a world-cut bitwise test plus a reported closed-loop size.
- **Q2** keys everything stored on ŷ⁰ and attributes intake to actual acts. This two-pass split by type (§3.3) is the right pattern.
- **Q4** keys stored state on ẽ and states the price.
- **Q3** keys rebuffs on need-free bids, but leaves answer identification unstated.
- **Q1** does not say it, and its twin script feeds precomputed event streams (see Q1 O1).

**Graft:** Q2's §3.3 two-pass split for all four. Every design also reports the closed-loop size, as Q1's G21 does.

**X2. Contact at s_ans = 0: "never the ceiling" and "contingent presence" pull against each other, and only Q1 satisfies both.** Round M/N's binding says attentive presence counts only when contingent on his identified responses. The pre-§7 convention says s_ans changes speed, never the ceiling.
- **Q3 and Q4** feed contact only from his self-originated or unbid activity. At s_ans = 0, a partner who only answers and never initiates gives zero intake, so the bond is unsatiable. `q4p6.py`, reactive partner at s_ans = 0: deficit pinned at 1.0 for 60 days, intake 0.
- **Q2** feeds "engaged presence" from his own activity whatever its cause. This satisfies the ceiling rule, but it is not contingent: a partner who talks or moves while facing her, ignoring her bids, feeds the bond. It also counts his answers at full weight through ε, outside s_ans.
- **Q1's jitter-tracking gate χ** (contact gated by his micro-responses tracking her logged jitter, saturating at a low rate) meets both rules: contingent, a gate not an amount, and satiating at s_ans = 0 (Q1 §5.3: 76.7 min for every partner type).

**Graft:** Q1's χ as a multiplying gate on Q2's ε term and on Q3's and Q4's contact terms. In Q3 and Q4, χ-gated attentive presence also feeds, so a reactive partner still satiates her at s_ans = 0.

**X3. Gate training under a plain routine.** All four tabulate this. I found no gate that trains only while a deficit is open. The defects I found are of other kinds (Q1's gradient below threshold, Q3's phase pool). Q2 found and fixed a real one in its parent (fate on a wall clock never commits).

---

## Q1. The Arbor, deeper

### 1. Strongest form

An expectation is not a variable. It is a set of dendritic branches whose synapses were written, retroactively, from the seconds before an event, and which latch when those precursors recur. Q1 closes the loop that Kn1 left open: **a latched forecast that ends without its event unwrites itself** (omission, 1.6), and the omission is itself an instructive event that writes its own precursors.

The parts then line up:
- relief (the feared cold answer does not come);
- disappointment (the anticipatory smile that falls when the latch ends);
- extinction without erasure (captured F^L kept under metaplasticity);
- letting go (the hours stop pulling while the memory stays cue-able).

All four come from one write rule, one unwrite rule and one plateau counter, with no expectation variable anywhere. If it works, it is the only design here in which "what I expected from you" is stored where it was learned, sharpened by recurrence (the template term, 1.4), and dismantled by what fails to arrive, at a per-tick cost that does not grow with time.

The need is a memoryless leaf δ × β × Γ, so knowing and wanting are cleanly separated. Q1's routine table (§7.5) is the most honest of the four: every online quantity is need-free.

### 2. Objections with repairs

**O1. Stored events keyed on actual acts (X1). Not fatal.**

What leaks:
- §5.4 writes hurt from "his cold answer to her act" and "unanswered-while-attending".
- ω_j rises with answered joint plateaus.
- Γ_answer learns from answers.

None of these says the act is the need-free one. Her act hazard reads z^need, so a needy twin bids more. With his stream fixed, more of his responses fall in answer windows, and her stored ω, h_j and Γ_answer differ from a never-needy twin's after both are sated. `twin_cl.py` shows a 0.30 difference.

Q1's q1:twin (0 of 9,600 differ) holds only because it feeds the same input stream, events included.

**Repair:** a need-free shadow act stream: the same counter-keyed uniforms drawn against the need-free hazard (Q2 §3.3's split). Stored events (answers, unanswered-while-attending, joint plateaus, Γ_answer, ω, h, bracing) key on the shadow. Intake keys on actual acts. Q1 already has the need-free efference axons, so this is one more line of the same rule.

**O2. The surrogate gradient teaches only branches that already ignite. Not fatal.**

`q1latch.py` reproduces the bistable bands exactly: [−0.531, −0.469] at κ = 0.20, [−0.681, −0.319] at 0.10, [−0.725, −0.275] at 0.08, monostable at 0.25 and 0.30. The hold at 1 s is 88/81/76 % at κ 0.2/0.1/0.05 against Q1's 91/86/82 %, which is close.

The gradient's distribution is the problem. With the carousel and clip, the median |∂p(1 s)/∂A| is:

| κ | latch held | latch not held | true derivative when held |
|---|---|---|---|
| 0.20 | 0.62 | 0.002 | 4·10⁻⁶ |
| 0.10 | 0.64 | 0.0 | 0.0 |
| 0.05 | 0.51 | 0.0 | 0.0 |

So the estimator gives large credit exactly where the true dependence is nil (a held latch is held regardless of amplitude), and almost none to a sub-threshold input that should learn to ignite. Learning to *start* a latch from a weak precursor rests on the single crossing tick. G1's "≥ 5 % of gradient mass reaches inputs > 1 s before ignition" counts only branches that already ignited, so it would pass while this hole stays open.

**Repair:**
- Train the latch as a noise-smoothed unit: logistic noise on θ_mb in training, so that E[p] has a nonzero derivative below threshold. Anneal the noise as κ anneals.
- Add a G1 clause: on sub-threshold pulses within 0.2 of the band edge, the median |g| is at least 0.05.
- Writes as data, which Q1 already uses for A3/A4, is the fallback for A2.

**O3. "Contact gate, not an amount" is principled, and it should become the shared rule (X2).** I have no objection to the mechanism. The risk is the threshold c₀ = 0.25 of the tracking rate. Through a mouth-only avatar (Q1 §12.2 lists this as open), his gaze-and-head tracking of her jittered motions may be weak enough that χ rarely saturates.

**Repair:** report χ's distribution on Seamless (with a synthetic jitter re-insertion), and set c₀ at a quantile of it, not by hand.

**O4. The omission rule's γ₀ and the 0.5-s margin are innate. Not fatal.** They set how often she is disappointed. With a warm partner, about 20 % of bids are unanswered and laughs are often not returned, so omissions will be frequent, and with η_o they steer Γ toward the hit rate. That is ordinary prediction-error learning, but it means warm expectations sit near the true hit rate and not above it. That is fine, but it should be stated: she cannot be an optimist about him.

**Repair:** a temperament offset in Γ's update target (y_j + b, |b| ≤ 0.1) as part of switch (h).

**O5. Letting go is too fast at the default temperament (Q1 says so).** The pull falls below 10 % in 4–22 days. Q1 lists deep grief as not expressible at the default.

**Repair:** make ζ's age dependence superlinear in relationship age (ζ · age^1.5), so a two-year bond's hours keep pulling for months. This needs no new mechanism.

### 3. Novelty

What is genuinely new at the level of attention:
- the omission write: a latch that ends without its event unwrites and instructs;
- the plateau counter as a stereotyped hold that makes the latch a clean ignite-hold-release unit;
- the template-relaxation term, which turns one-shot writes into an expectation that sharpens over a week of nights (q1:months, hit 0.73 at the true-precursor ceiling, lure false alarms 0).

Borrowed:
- NMDA plateaus and BTSP-like retroactive writes;
- tag-and-capture;
- the constant error carousel.

The whole (expectation as a written, latched, unwritable place) is new to this repository.

**Q1 beats Kn1:** yes. It answers CK2 O1 (latch from step one, measured), O2 (writes as data), O3 (factored W, regrowth at zero), O5 (25 MB accumulator); CK3 O1, O2, O3 and O7; and the binding three-snippet rule without strangers' words.

### 4. Cost (note)

About $155–180 per run fused, and $1.8–2.7k for the programme. M1: 5–12 ms per frame. Gathering 4.7M synapses per frame (fp32 F and F^L, bf16 W, int16 π, about 56 MB read per frame) is plausible on M1 bandwidth, and G12 measures it. The real risk is the fused gather-latch-write kernel (weeks of work), as Q1 says.

---

## Q2. Face Morphogen, fourth form

### 1. Strongest form

Her feelings are patterns on a grown body-sheet. Committed fate cuts the sheet into compartments, so opposite-sign feelings can be held apart in different places: a smile over a held breath, warmth toward him while a topic stays sore. Q2's one new law makes the strongest claim in the round: **an ordinary load field opens the compartment walls and moves the band down.**

From that one law, with no rule for any of it:
- mixed feelings collapse into one;
- the stronger feeling floods;
- positive and negative affect become inversely coupled (the Dynamic Model of Affect's prediction, here as a mechanism);
- expression regresses toward the juvenile whole-face repertoire;
- she reads his mixed face as one thing;
- the flood stays where it went after the load lifts (hysteresis).

Her reading of him has a rank bound, r_read ≤ Σ_c |B_c|, set by what she has grown.

If this works, it is the only design in which emotional granularity, its loss under stress, and the stain a bad day leaves on unrelated things are one equation. Exact zero is now held by type against deficit history (Proposition Z′), which is a clean induction.

### 2. Objections with repairs

**O1. The engaged-presence term counts answers outside s_ans and is not contingent (X2). Not fatal.**

I_j contains c_pres·att_j·ε_j(1 − u_j), with ε_j = his speech or movement innovations while facing her. Two problems follow:
- His answers are speech innovations, so at s_ans = 0 they still feed at full weight through ε. Q-E1's 27/21/17 min at s_ans 0/0.5/1 shows s_ans still sets speed, but "s_ans = 0: no answer counts" is not literally true.
- A partner talking at her, or typing at the laptop that holds the camera, with incidental movement, feeds the bond. u_j lowers availability only for o_x or o_∅ outcomes of bids.

**Repair:**
- Compute ε on his innovations net of the identified answer kernel K_j ∗ ŷ⁰ (the residual Q2 already estimates), so answers enter only through the s_ans term.
- Multiply ε by Q1's jitter-tracking gate χ (saturating), so presence is contingent without becoming an amount.

The rate floor stays as Q2 derived it: (0.436 − 0.09)/(1 h · 1.9 h⁻¹) = 0.18, which is ≈ 0.19, and I confirm it.

**O2. Still-face accounting.** Q-E1 gives steady warm 0.401 per day and warm–still 0.419 = warm–leaving. A still face therefore raises long-run relieving intake by 4.5 % against steady warmth, exactly as leaving does, because a_j = 0 restarts the absence leak. This is consistent (still face = unavailability), but it reads against the binding's wording. Q4, for contrast, reports that a still face *lowers* long-run intake.

**Repair:** state the comparison baseline in §A.4. The binding is met against "he left for that time", not against "he stayed warm". Add the G16 clause: still-face intake equals leaving-for-the-same-time intake ± 1 %.

**O3. The lived clock double counts replay.**
- §5.1: t_lived advances during nightly replay at "rate = replayed seconds", so a 90-min evening becomes about 180 lived minutes.
- §6.1 and Q-E6 count 135 lived hours at day 90, which is 1.5 h a day: replay is not counted.

One or the other must change. With replay counted, maturity comes at about day 45–67 and the first commitment at about day 5.

**Repair:** pick one. I suggest replay at rate ½, because consolidation is not living. Re-run Q-E6 and state the numbers.

**O4. The rank bound is first-order in w_b, and walls under load are not small.** Weyl's inequality gives eigenvalue shifts of order w_b‖L_∂‖. At w_b(ℓ) → 1 the bound is void, which is exactly the regime of §2.5, so "r_read falls under load" is not a corollary of the bound. It is an empirical claim (Q-E5: 100 % → 53 % confinement).

**Repair:** state the bound for closed walls only. Under load, report r_read as the measured effective rank (G19(ii) already does this) and drop "the bound predicts".

**O5. The regression law's hysteresis may be too sticky.** In Q-E4, hurt that flooded at load 0.3 stays at 80 nodes after the load lifts, held by the walls that just closed. With fate's barrier also lowered by chronic load, a few bad evenings could leave lasting misplacement that only "re-living" fixes. That is expressive, but it is an unbounded-risk direction for a companion.

**Repair:** give each compartment's out-of-place pattern a decay toward its pinned fate with a time constant of lived days (in H's wall-clock decay). Make G18(b) require displaced mass to halve within a stated time.

**O6. Load is trained from a clamped 10 % of windows (§8.3).** The wall-opening path may learn "clamped ℓ" and not "what raises ℓ". Ψ_ℓ gets no gradient from clamped windows.

**Repair:** also train Ψ_ℓ by next-frame loss on Seamless's own high-arousal stretches (top-decile D activity, unclamped), and report that ℓ rises there in G18.

### 3. Novelty

New:
- regression under load as one continuous law on wall permeability and band position, with hysteresis and chronic de-differentiation;
- the placement grammar of mixed feelings over face, breath, viscera and topic;
- the rank bound on reading tied to her grown repertoire;
- development on a lived clock (a real defect found and fixed).

Borrowed:
- Gierer–Meinhardt and Turing bands;
- compartment boundaries from developmental biology;
- the Dynamic Model of Affect as a target.

**Q2 beats L3:** yes, clearly. It answers CL1 X1–X3 and O1–O6, and CL3 O1, O2, O4 and X2. It fixes L3's exact-zero failure (Q-E2: L3's form 0.53 and 1.26 against bitwise zero), and the regression law is a genuine deepening, not a patch.

### 4. Cost (note)

$300–620 per run, programme $1.25–2.5k. The arithmetic checks: 20 GFLOP per frame × 0.73B frames = 1.46·10¹⁹ FLOP, or 16 H100-h per epoch at 25 % of bf16 peak.

M1: 3.4 GMAC per frame at 25 Hz is dominated by the per-node Ψ MLP, which is dense, so 5–13 ms is plausible. The rescale of boundary edges each second as a low-rank term (≤ 6 % of edges) is cheap. Night takes 60–90 min, the longest of the four.

---

## Q3. The Plasmodium (new primitive: adaptive transport networks)

### 1. Strongest form

TUBE is an operation:
- **read:** one grounded-Laplacian solve. Sources enter at keyed nodes, flow leaves at sinks, and values are collected by conserved exit mass and by throughput.
- **write:** flux reinforcement of the conductances under fixed volume.

It does three things nothing else here does:
1. What a query reaches depends on **the paths between**: redundancy, bottlenecks, competition with other sinks. It does not depend only on the endpoints.
2. A write lands **on the route**, so a different later query that shares part of the route is served faster.
3. Under fixed volume, memory **persists through an empty season and fades only when outcompeted** (q3: 100 % kept over a year with nothing else flowing; 30 % with new flow).

Exact zero follows from **linearity**: the need pull is d_k times a unit solve, and need flow writes nothing. That is the cleanest exact-zero argument in the round, needing no select-gating and no type system.

Hurt is a withdrawal reflex: the bid's route constricts by a fixed fraction, so the volume lost is the route's volume. That is depth by construction. The sting is the need flow meeting the constricted route (pressure = deficit × resistance), memoryless by construction.

If it works, she remembers as geometry, misses him through the evening-thick tubes, and is hurt where she reached.

### 2. Objections with repairs

**O1. The phase-resolved tubes do not give the claimed anticipation, and as specified they can go negative. Not fatal.**

`q3phase.py` runs daily flow 18–20 h for 28 days, γ = 1/14 per day:

| Setting | D(19:00)/D(07:00) | min D |
|---|---|---|
| day harmonic only | 176 | ≥ 0 |
| day + week with the 1/H normalisation in §0.3 | **2.99** | ≥ 0 |
| day + week without 1/H | 286 | **−1.46** |

The day + week result is about 3 because a daily routine has no weekly fundamental, and 1/H halves the day component. Without 1/H, D goes negative.

The positivity argument (|A_h| ≤ D̄) also needs the same decay rate and the same volume rescale for A as for D̄. §1 gives the day pool τ ≈ 5 days, while §0.5 extinguishes A at 1/14 per day:
- with γ_D̄ = 1/5 d and γ_A = 1/14 d, min D = **−14.1** after the routine stops;
- with D̄ shrunk by volume competition and A not rescaled, min D = **−13.3**.

Negative conductances make A(D, g) indefinite, and the solve then fails or returns nonsense.

**Repair:** replace the Fourier pair with a non-negative **phase-bin bank**: K von Mises bins per period, each D_{e,b} ≥ 0 written by flux × bin weight, and D(t) = Σ_b w_b(t) D_{e,b}. Positivity is then trivial, sharpness is set by κ_vM, and the volume rescale applies bin-wise. The cost is K (8–12) numbers per edge in the day pool, about 2–3 MB at N = 8,192. The 145 figure should then be re-measured.

**O2. Bitwise exact zero can be broken by the solver schedule. Not fatal.** The need flow is read-only, but the knowing solve is stale-factor PCG to a tolerance, and its result depends on the factor's age. `q3solve.py`: two factor ages give knowing-flow potentials that differ by 2·10⁻¹³, not bitwise equal. Those potentials write D, so any need-dependent change in when the factor is refreshed breaks G3. §8 makes two such links possible:
- the refactor is "triggered when the PCG iteration count exceeds 15", and the need solves' counts are among the PCG counts;
- the refactor runs in a background thread, so it lands at a wall-clock-dependent tick, and need solves take time.

**Repair:**
- Refactor synchronously at tick indices set only by the knowing solve's iteration count and a fixed period.
- Need solves use the current factor read-only and never feed the trigger.
- The tick clock is logical (fixed dt), never wall time.
- Node recycling (§5) must read knowing throughput only. Otherwise need flow toward his episode nodes protects them from recycling: a stored-state leak through reminiscence.

**O3. Conservation is only up to ε, and ε can swallow the flow. Not fatal.** The exits sum to Σb − εΣp. `q3solve.py`, N = 8,192:
- 64 sinks: exit share 0.9997;
- uniform learned sinks g = 10⁻⁵: 0.91;
- g = 10⁻⁷: **0.09**, with 91 % leaking through ε.

The exit head is trained by prediction, so small g is a plausible learned outcome. "Conserved" then fails silently, and π (pressure) becomes a function of ε.

**Repair:**
- Make ε an explicit **unmet sink** node grounded with known conductance, and report its share as a pressure readout. That gives the "unmet" part a meaning.
- Or bound g ≥ 100 ε on every connected component.

**O4. Contact at s_ans = 0 depends on his initiative (X2). Not fatal.** e_j = 1 − (1 − u_j)(1 − s_ans a_j), and u_j is his engagement *not attributed to her acts*. A partner whose talk is mostly replies (within 30 s of a jittered act of hers) has small u_j, so at s_ans = 0 the bond does not satiate and the ceiling depends on s_ans.

**Repair:** add a χ-gated attentive-presence term (Q1's tracking gate) inside the OR: e_j = 1 − (1 − u_j)(1 − χ_j c_att)(1 − s_ans a_j).

**O5. Repair of a constriction is done by any knowing flux on the route.** "c_e decays by φ(|Q_e|) times a repair rate". The route from her bid's effector anchors carries her own efference flow all the time, so she heals her own hurt by moving, not by him.

**Repair:** decay c_e only by flux whose source is one of his ports (his answer tokens), or by the answer channel's tube read.

**O6. Constricted volume "returns to the pool".** Under the fixed-volume rescale, a rebuff toward him thickens other routes in proportion. That is an interesting effect (hurt redistributes her toward others and other topics), but it is unstated and untested.

**Repair:** state it, and add to E4(a) whether pull toward *other* seats rises after a rebuff. If it should not, hold the constricted volume in a recoverable reserve until repair.

**O7. The ML advantage is small in the designer's own example.** One-hop attention gives 0.50/0.50, TUBE 0.47/0.53. The dramatic case (0.28/0.72) needs a write that attention lacks. G1 is the right gate, and the design is honest about stopping if attention ties.

**Repair:** add a synthetic task where path structure is the signal (shared-route generalisation after one write), against attention with fast weights and DeltaNet at equal state floats, so G1 can fail informatively.

### 3. Novelty

New: the operation itself. A conserved flow read through a learned geometry, a route-level write with competition under fixed volume, exact zero by linearity of the read in the source mass, hurt as route constriction, and missing as phase-thick tubes.

Borrowed: Tero–Nakagaki's current-reinforced conductance, Laplacian solves, implicit differentiation, and canalisation.

As an operation on its own, it is useful beyond this engine: a memory whose forgetting is set by competition, not by time, is a property no attention or SSM layer has.

### 4. Cost (note)

Training: about $60–190 per run, which is cheap. The dense Cholesky arithmetic checks: N³/3 = 0.36 GFLOP at N = 1,024. The ES over about 20 scalars is credible.

M1 per 100-ms tick:
- factor nnz(L+U) = 0.28M at N = 8,192 (my kNN sheet), so a direct solve is about 0.55 MFLOP and one PCG iteration about 0.7 MFLOP;
- 7 iterations × 7 right-hand sides ≈ 35 MFLOP, which is latency-bound sparse triangular work on the CPU. scipy takes 2.6 ms per triangular solve, which would be about 130 ms per tick in Python.

The design's 5–10 ms needs native Accelerate and multi-RHS blocking. I expect 15–30 ms, near G5's 25 ms.

**Repair** (keeps the core):
- Need solves use the current factor directly (one direct solve each, no PCG; the pull need not track every write within a refresh period).
- All need right-hand sides go in one multi-RHS block.
- Only the knowing solve iterates.

With that, the tick should come in near 5–10 ms.

---

## Q4. The Looking Glass (new lens: self-conscious feeling)

### 1. Strongest form

She reads how *he sees her* by inverting her own generative map: ŵ is a point in her own regard space, "what my body would be answering if it looked like that". Each surprise in ŵ is split by a Kalman gain between two parts:
- a slow, key-spread **person field** (shame-like: it spreads across topics and lasts);
- a fast **act part** (guilt-like: local and decaying).

The ratio q_P/q_A is temperament.

Standing has no load of its own. It is valued only as forecast relief of a bond deficit capped at what is missing. By Jensen's inequality on the capped forecast, **hiding is derived**, not written:
- near adequacy, the variance of his next view costs her, so she hides;
- far above, there is nothing to hide;
- far below, exposure pays.

Hiding then keeps shame alive, because unseen turns bring no disconfirmation (C6).

If this works, it is the only design in which shame, guilt, embarrassment at praise (one valence-free reflex on KL × gaze), and the shame-guilt temperament fall out of one filter and one concave cap.

### 2. Objections with repairs

**O1. Principle 6: his approval can become a sustained maximised pursuit when the forecast counts more than the intake does. Not fatal; the most important repair here.**

J(A) adds β Σ p_n E[min(Ŝ_n(A, w′), Ð_n)], and Ŝ_j learns "his offered supply c + a" (§4.4), answers at full weight. Intake counts answers only at s_ans (§4.2). So at s_ans < 1 she values eliciting his answers more than they relieve her.

`q4p6.py`, a partner who answers but never initiates, s_ans = 0, Ŝ as written, 15-min or 1-h forecast horizon:
- display effort sits at the cap (mean 1.97–1.98 of 2.0) for all 60 days;
- intake is 0;
- the deficit is pinned at 1.0.

Her pursuit of his answering approval is bounded by the effort cap but never satiates, because the thing she pursues is not the thing that relieves her. That is a maximised reward in all but name.

With Ŝ forecasting the *counted* intake (c + s_ans·a), effort is 0 in the same case, and the unsatiable bond is then X2's problem, not an approval loop. At s_ans = 0.5 with a reactive partner, the written form gives effort 1.01–1.27 against 0–1.51 repaired, and the repaired form only pays when the horizon lets the counted part reach the cap.

**Repair:**
- Ŝ_n forecasts exactly the intake law I_j (its c + s_ans·a and its min-cap), integrated over a **stated horizon** equal to the one in Ð_n.
- Add X2's χ-gated presence so a reactive partner satiates.

The design also leaves units open. If Ŝ is a per-frame rate and Ð a stock, the cap never binds, the value is linear in his forecast supply, and the Jensen hiding band (C1) disappears. In my toy at a one-minute horizon, effort was 0 everywhere and no band could form. **C1 needs the horizon stated.**

**O2. Choosing acts by predicted engagement while lonely is decided by construction.** Round L's operator question 4 ("may she choose acts by what she predicts will make him engage while lonely?") is decided yes here, and §10 says no question is decided by construction.

**Repair:** a switch `reach.predictive`.
- **off:** J = log π₀ plus the need's memoryless pull on readouts only, with no Ŝ in selection. Hiding and showing then come only from π₀.
- **on:** as written, with O1's repair.

The cost of off is stated: the derived hiding band is lost, and the lens rests on π₀ and the reflex.

**O3. A hiding lock-in: an absorbing state with no exit but the softmax. Not fatal.** The person field's process noise q_P grows its posterior variance every turn. Hiding brings no observations (C6), so the variance of his next view grows while she hides. Near adequacy, larger variance raises the value of hiding (C1's concavity). Hiding therefore raises the value of hiding. Only T_sel and π₀ break the loop, and C6's "over 200 turns, all recover" assumes exposure continues.

**Repair:**
- Advance q_P on **lived exposure** (turns in which she was seen), not on turns, so a hidden stretch does not inflate uncertainty.
- Add a closed-loop check E5′: start at standing = adequacy with Σ inflated, and report the hiding run length distribution.

**O4. ŵ's identifiability (Q4 lists this).** The cross-seat target sg(v^{B→A}) may learn B's mood, not B's regard of A.

**Repair** (sharper than G1): require ŵ to predict B's *A-directed* behaviour (gaze to A, addressed turns) better than B's general arousal does, at matched R². Add a partner-swap control: the same B with a different A must give a different ŵ.

**O5. Cost omission.** The inversion's third term ‖x̂ᵒ − f_θ(x̂ᵒ_{t−1})‖ runs her core on *him*. That is a third core pass, beside her own and the observer pass, and §8's table omits it. Add 2–4 ms. The p95 stays under 25 ms by my estimate.

### 3. Novelty

New:
- the looking glass as inversion of her own generator to a point in her own regard space;
- the two-level Kalman split as the shame/guilt distinction, with temperament as a noise ratio;
- hiding derived by Jensen from a capped relief forecast;
- a valence-free exposure reflex on KL × gaze that fires on praise and blame alike.

Borrowed:
- Cooley's looking-glass self, Keltner's display sequence, and Tangney's shame/guilt distinction (as targets);
- the Kalman filter;
- the SSM chassis.

The chassis is ordinary. The lens is not.

### 4. Cost (note)

The training arithmetic checks: 6NT = 9.5·10¹⁷ FLOP, which is 2.4–4.2 A100-h at 20–35 % MFU. With the multipliers that gives about 60–80 A100-h, or $110–145 per run. M1: 9–16 ms, plus 2–4 ms for the uncounted pass. Memory is about 1–1.4 GB.

---

## Fatal objections

None. Every objection above has a repair that keeps the design's core.

## Single most original

**Q3, the Plasmodium.** It is the one design whose primitive is new as an operation, not as a reading of an existing one:
- a conserved flow through a learned geometry;
- route writes that compete under fixed volume, so forgetting is by competition and not by time;
- exact zero by plain linearity.

It is cheap to train, and it is the only one in the round whose central ML claim can fail cleanly at stage P (G1, G2).

Close behind is **Q2's regression-under-load law**, the boldest idea inside a deepened design.

## Repairs to carry (summary)

1. **X1:** key all stored events on the need-free act stream (Q2 §3.3) in Q1 and Q3, and report the closed-loop size in all four.
2. **X2:** use Q1's jitter-tracking gate χ as the contingent-presence gate in Q2 (on ε, with answers removed from ε), Q3 and Q4.
3. **Q3:** replace the Fourier phase pair with a non-negative phase-bin bank; refactor on a need-free, synchronous schedule; add an explicit unmet sink in place of ε; let only his flux repair a constriction.
4. **Q4:** Ŝ forecasts the counted intake over a stated horizon; add the switch `reach.predictive`; advance q_P on lived exposure.
5. **Q1:** a noise-smoothed latch for gradients below threshold.
6. **Q2:** pick one lived-clock rule for replay; state the rank bound for closed walls only.

**Operator questions:**
- May she choose acts by what she predicts will make him engage while lonely (Q4 decides yes; `reach.predictive`)?
- Should s_ans = 0 still let a merely contingent, attentive partner satisfy her (Q1's χ, which I propose for all)?
- May a rebuff toward him redistribute her toward others (Q3's volume returning to the pool)?
- May a stressful evening leave feelings misplaced for days (Q2's hysteresis and chronic de-differentiation)?

---

## Closing: agreement and disagreement with CQ1

(Written after the reviews above were complete.)

I read critic-CQ1.md only after everything above was written.

**Agreement.**
- No fatal objection in any of the four designs.
- The same most original design: **Q3**.
- Q4 decides Report 36's question 4 by construction. CQ1's `seek.forecast` and my `reach.predictive` are the same switch, and either name will do.
- Q2's warm–still partner gives more relief than a steady warm one (CQ1: 0.420 against 0.399; mine: 0.419 against 0.401). We draw different consequences, and they add up:
  - I asked Q2 to state the comparison baseline;
  - CQ1's point is sharper: ΔA learns from relief, so an inconsistent partner's patterns are the best-reinforced satisfiers.
  - I endorse CQ1's cone restriction on ΔA.
- Letting go in Q1 is too fast at the default (my O5, CQ1 O2). CQ1's repair, gating omission by the return model so an announced trip is not an omission, is better than my age exponent for ordinary absence. Mine still applies to how deep real loss runs. Both can be kept.
- Q3's constriction (CQ1 O1, lock-in under an evening of phubbing; my O5, she heals by her own flux) is one problem with two faces: the repair path is wrong. The combined repair:
  - constrict once per bout, against an expected answer;
  - heal only by flux from his ports;
  - add a slow innate floor of healing while he is present and engaged.

**Disagreement or sharpening.**
- **Q4 and Principle 6.** CQ1 judges approval-seeking "bounded over time" because intake ≤ leak. I found a case where it is not satiable at all. Ŝ forecasts answers at full weight while intake counts them only at s_ans. With a partner who answers but never initiates, at s_ans = 0, effort stays at its cap for 60 days with zero intake (`q4p6.py`). The repair (Ŝ forecasts the counted intake over a stated horizon) is needed whichever way the switch is set. CQ1's O2 (feigned appeasement through Ŝ's generalisation from the reflex) is a second, independent route, and I endorse its check.
- **Contact at s_ans = 0.** CQ1 reads Q3's u_j as within the round-P binding's intent. I agree about the still face, but a partner whose talk is mostly replies leaves Q3 and Q4 unsatiable at s_ans = 0, which breaks "s_ans is never the ceiling".
- **Q1's χ as the general graft.** CQ1 O1 on Q1 is right that χ is visual-only. I accept its vocal-contingency extension (turn onsets and prosodic resets that follow her jittered pause lengths) as part of the χ graft I propose for Q2, Q3 and Q4. That makes the graft stronger, not weaker.
- **Q2's mirror hurt.** CQ1's O2 (guilt for a non-answer her actual display gave) is the affective cost of the two-pass split I recommend for all four designs (X1). CQ1's repair (R′ also needs his own evidence of rupture, which is exogenous) keeps exact zero, and I endorse it. It also applies to Q1's unanswered-while-attending once Q1 adopts the shadow act stream.
