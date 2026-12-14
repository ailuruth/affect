# CX4: The tropical frontier. Timing is the tick at zero temperature. The tick's development of features gains its max-plus member. Each coordinate a copy already reads carries a bank of max-plus latches, H ← (−δ) ⊗ H ⊕ v, and each latch carries its witness, the time it was last refreshed. The latch bank is exactly the upper hull of the past in the plane of recency and strength, sampled at learned slopes: a Legendre transform of the record. Repeating an input refreshes it but never accumulates (idempotency). Refreshes are events. Arcs between events carry Gaussian holding times, and they are blocks the tick already conditions. Which antecedent released an event is an index root, and its posterior is an attention whose query is a time. As the holding-time noise goes to zero, that posterior becomes the max-plus forward map (Maslov dequantization read as the Laplace principle). Cycle times, critical circuits and phase offsets are tropical eigen-reads of the learned arcs, computed by Karp's algorithm and never stored. The same algebra gives a necessary test for the join's certificate that costs only polynomial time, and it brackets the joint spectral radius of a moving kernel. 2 write rules, 2 kinds of state, 8 exceptions folded and 14 apart. Nothing named.

Designer CX4, round CX (widening; full pace), 2026-12-14. Slot (00-brief.md, CX4 row): *new field, max-plus (tropical) systems. Timing as its own algebra: onsets, turns, latencies and silences as max-plus dynamics inside the one tick. Cycle times learned in her own life; how timing composes with the join's conditioning. Name no specific situation.*

**Read (binding).**
- Round CX's 00-brief.md and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md, with the constraints carried from IS-9.
- constraints.md §1–3 with the 2026-12-01 annotations. Note that K5 (tempo; "max-of-decaying-latch forms") is **withdrawn** by those annotations. It is used below only as history: the record once imposed latches, and here they are offered as one member of a learned development, not as a constraint.
- report.md: the summary after round CW, Report 99, and the open-questions list.
- Round CW:
  - CW1 §§0–2.10, 4.1, 6 (the host);
  - CW5's header and §§0–1 (the need-free clock);
  - CW6's header and Props WK and LW (max-separable storage; onsets in labels);
  - all three critiques, each with its CX slots. CCW1 proposes this slot as "latches, timing and held states as tropical eigenvectors"; CCW2 proposes it as "timing as a linear system in the max-plus semiring … contraction in Hilbert's projective metric".

**Independence.** I read no other round-CX design.

**Primary sources.** Four web searches this session, with records and abstracts seen:
- Hashemi, Pasque et al., *Tropical Attention* (arXiv 2505.17190, NeurIPS 2025);
- J. E. Smith, *(Newtonian) Space-Time Algebra* (arXiv 2001.04242) and *Spacetime computation and the neocortex* (IEEE Micro 37(1), 2017);
- Gaubert, *Performance evaluation of (max,+) automata* (IEEE TAC 40(12), 1995). Its bibliographic record was seen; for the max-plus joint spectral radius I rely on later work that cites it (arXiv 1612.02647; arXiv 1705.02008);
- Beck et al., *xLSTM* (arXiv 2405.04517), for the max stabiliser state.

Every other work is cited from prior reading (§15). Nothing was downloaded.

**No validation was run.** Short equation checks are in /tmp/claude-0/cx4/chk.py, with output in chk.out (§14). Each evaluates a max-plus identity, an eigenvalue or a bound on random matrices. None models her, a partner or a scenario.

---

## What this design is, in eight statements

1. **The field's object, placed in the tick.** A max-plus linear system is x(k+1) = A ⊗ x(k) ⊕ B ⊗ u(k), where (A ⊗ x)_i = max_j (A_ij + x_j) and ⊕ = max. It is linear in a semiring whose addition is idempotent (a ⊕ a = a) and has no inverse. Timed event graphs are its canonical models. In them, an event waits for the latest of its antecedents (max), and then a holding time is added (+). The tropical eigenvalue λ(A), the largest mean weight of a circuit, is the asymptotic period: x(k)/k → λ. This design places that object in the join **as the zero-temperature member of the tick's own development**, not beside the tick.
2. **The frontier.** For each coordinate a copy already reads, and each of M learned slopes δ_m, the tick carries a max-plus latch H and its witness W:
   - H_{e,m}(t) = max_{s≤t}[v_e(s) − δ_m(t − s)];
   - W_{e,m}(t) is the s that attains the max, i.e. the time of the last refresh.

   The update is max-plus linear: H ← (−δ_m) ⊗ H ⊕ v. The bank is the Legendre (slope) transform of the past, sampled at the δ_m. So it keeps exactly the occurrences that are not dominated in both recency and strength (Prop. HULL).
3. **Idempotency is the new capability.** The same input repeated refreshes a latch but never accumulates (Prop. ID). No (+,×)-linear filter with a nonnegative kernel can do this, and Bayesian evidence by construction does the opposite. The act reads both members, the join's (+,×) fading members and the tropical latches, and its learned read weights decide which matters. The choice between counting and refreshing is therefore learned, not imposed (K5 imposed it, and K5 is withdrawn).
4. **Events are refreshes, so no threshold is needed.** Latch (e, m) *fires* at t when v_e(t) ≥ H_{e,m}(t−1) − δ_m, that is, when the input beats the decayed memory. This detects onsets by self-normalising peak-hold, at M learned sensitivities. No level is set by hand.
5. **Arcs are blocks; synchronisation is an index root.**
   - Each refresh of a target node i is explained by arcs from antecedent nodes j, with Gaussian holding times d_ij ∼ 𝒩(θ_ij, P_ij⁻¹). The node's type is AND (max) or OR (min).
   - Which antecedent released the refresh is an index root c_i ∈ {∅} ∪ pa(i). Its exact posterior is a softmax over antecedents, scored by the holding-time density at the observed gap and the survival of the others. This is an attention whose query is the event's time.
   - Non-critical arcs are censored by the max, and the censoring is exact.
   - Targets are only accountable channels: coordinates whose observation her act law did not produce (Clause ♮‴). Her own channels are antecedents only, and her own timing comes from the act.
6. **Dequantization joins the two algebras (Prop. DQ).** As the holding-time noise σ → 0, the index-root posterior tends to the hard argmax, and the predicted release tends to the max-plus forward map R = Θ ⊗ W. The join's (+,×) step on timing is the positive-temperature version of max-plus timing. The two are one operation at two temperatures, not two operations.
7. **Reads, never stored.** From the learned arc means Θ:
   - the cycle time λ(Θ) on each strongly connected class (Karp, O(nm));
   - the critical circuit, meaning which loop sets the pace;
   - the tropical eigenvector, meaning stationary phase offsets between channels;
   - the transient and cyclicity;
   - the stochastic period γ ≥ λ(Θ), where noise only slows loops (Prop. LY);
   - lateness o_i(t) = t − R̂_i(t) and each target's next-tick hazard;
   - for occluded events, the interval of consistent times by residuation.

   The act reads these through its existing learned read weights.
8. **The certificate gains a tropical side.**
   - CW6's max-separable storage is a tropical linear form, and every max-plus block of the frontier is sup-norm nonexpansive with no condition (Prop. NX).
   - λ_⊗(log N̄_𝔈𝔈) ≥ 0 is a polynomial-time, witnessed *necessary* failure test for the excited part.
   - For a kernel that moves over any set of patterns, exp λ_⊗(log N̂) ≤ JSR ≤ ρ(N̂) ≤ ρ(pattern N̂)·exp λ_⊗(log N̂), where N̂ is the entrywise max over the set (Prop. SW). This is offered to CX3's slot as an interface, not claimed as its answer.

---

## 0. The operation in one paragraph

Her state is the host's X_t = (q_t, 𝒮_t). Nothing is added outside it.
- **The frontier.** For each copy π ∈ {•, ♮} (actual and twin; the parties' lifted runs where present), the frontier F^π_t = (H^π_t, W^π_t) is a carried statistic of that copy's readable coordinates, like the host's fading members. It is a point of 𝒬⁺ and has no sites.
- **The arc blocks.** (θ_ij, P_ij), one per arc into an accountable node, are blocks. They are conditioned by the tick's generalised-Bayes step and forgotten by ℛ♯ on the need-free clock.
- **The critical roots.** c_i at each refresh of an accountable node are index roots, projected after conditioning like every other root.
- **The commit** proposes arcs, node types (AND/OR) and the slope grid by priced evidence.
- **The act** reads F^♮, lateness and hazards computed from (F^♮, Θ), and the eigen-reads of Θ.

So the tick's "develop the features" row gains its ε → 0 member. Its "generalised Bayes over every typed site" row gains the arc sites. The commit's grammar already admits blocks, roots and structural edits.

**The one-line forms.**

  latch: H^π_{e,m}(t) = (−δ_m) ⊗ H^π_{e,m}(t−1) ⊕ v^π_e(t),  W^π_{e,m}(t) = t if v^π_e(t) ≥ H^π_{e,m}(t−1) − δ_m, else W^π_{e,m}(t−1);   (LATCH)
  release (AND): R_i = ⊕_{j∈pa(i)} (W_j ⊗ d_ij) = max_j (W_j + d_ij);  (OR): R_i = min_j (W_j + d_ij);   (REL)
  refresh likelihood (AND): p(t_i | W) = ω_∅ g_i(t_i) + Σ_j ω_j f_ij(t_i − W_j) Π_{l≠j} F_il(t_i − W_l);  (OR): F ↦ 1 − F;   (SYNC)
  critical root: Pr(c_i = j | t_i, W) ∝ ω_j f_ij(t_i − W_j) Π_{l≠j} F_il(t_i − W_l);   (CRIT)
  arc site: on c_i = j, d_ij = t_i − W_j (exact); on c_i = l ≠ j, d_ij ≤ t_i − W_j (AND) or d_ij ≥ t_i − W_j (OR);   (CENS)
  forget: (θ_ij, P_ij) by ℛ♯ in need-free information age; a site is need-free iff W^•_l = W^♮_l for every antecedent l in its term;   (AGE)
  reads: λ(Θ) = max_circuits mean weight;  o_i(t) = t − R̂_i(t);  h_i(t) = Pr(t_i = t+1 | t_i > t, W);  (A ⧵ y)_j = min_i (y_i − Θ_ij).   (READ)

---

## 1. Why this field, and what the slot needs from it

The brief lists as a gap: "the timing of turns and silences has no algebra of its own." What the join has now:
- **Time enters the join in three ways:**
  - as the tick index;
  - as elapsed time booked in Δ at the next reactivation (CW1 §2.10);
  - as onsets compared against the twin (Clause AG; CW6's labels f_r = (sel_r, on_r)).
- **What a (+,×) family can say about time.** Its fading members are exponential moving averages, which accumulate: n equal inputs give n-fold mass, saturating at 1/(1 − a). Its Bayesian steps also accumulate: n equal observations give n-fold evidence.
- **What it lacks:** an operation in which waiting for the latest of several things is linear, in which repetition is not accumulation, and whose spectral theory returns a *period* rather than a growth factor.

That is exactly what max-plus algebra supplies (Baccelli, Cohen, Olsder and Quadrat 1992, chs. 2–3; Heidergott, Olsder and van der Woude 2006). Its three structural facts do the work below:
- **(F1) Idempotency.** a ⊕ a = a. A max-plus module cannot count.
- **(F2) Homogeneity and monotonicity.** A ⊗ (c + x) = c + A ⊗ x, and x ≤ y ⇒ A ⊗ x ≤ A ⊗ y. Max-plus maps are *topical* (Gunawardena and Keane 1995), and so nonexpansive in the sup norm and in Hilbert's projective (tropical) metric (Crandall and Tartar 1980).
- **(F3) Spectral theory.** For irreducible A there is a unique eigenvalue λ, the maximal circuit mean. The orbit x(k) becomes periodic up to the shift kλ after a finite transient (the cyclicity theorem of Cohen, Dubois, Quadrat and Viot 1985). λ is computed by Karp's algorithm (1978) or by Howard's policy iteration (Cochet-Terrasson, Cohen, Gaubert, McGettrick and Quadrat 1998).

Two duals matter. Min-plus is the algebra of first arrival (OR); combined with max-plus it gives the min-max functions, whose cycle time is given by the Duality Theorem of Gaubert and Gunawardena (1998). Daters (time of the k-th event) are max-plus, and counters (events by time t) are min-plus (Baccelli et al., ch. 5). The join ticks in time, so the frontier is written in time, and its witnesses are daters.

---

## 2. Objects

| Object | Shape | Kind (host's convention) | Learned? |
|---|---|---|---|
| Channels 𝔼^π | the coordinates the readers of copy π may read: emission envelopes from program runs, the data shares ζ̌ of others' parts (OBS), chart features, twin body on 𝒞 (copy ♮ only), wire arrival events | a declaration (C2); never a class by content | the set is structural; the chart that produces v is learned (host) |
| Input v^π_e(t) | ℝ ∪ {−∞}: the log-amplitude of coordinate e above its per-person baseline (IS-9's baseline, kept) | formula | baselines are host blocks |
| Slopes δ_1 < … < δ_M | ℝ_{>0}, per tick | structural count M; values are blocks proposed by the commit | yes, at commits |
| Latch values H^π | ℝ^{|𝔼|×M} | point of 𝒬⁺ (carried statistic, no sites) | no: a function of the record |
| Witnesses W^π | ℕ^{|𝔼|×M} (times) | the same | no |
| Accountable nodes 𝔄 ⊆ 𝔼^• × [M] | channels whose observation her act law did not produce | typing (C1) | — |
| Arcs pa(i), node type τ_i ∈ {AND, OR} | a graph on nodes | structural blocks the commit edits | yes, at commits |
| Holding-time blocks (θ_ij, P_ij) | Gaussian, scalar per arc (natural coordinates) | blocks | yes, every tick by (CENS) under ℛ♯ |
| Unexplained-refresh weight ω_∅ and law g_i | a mixture weight and a broad density per node | block | yes |
| Critical root c_i at a refresh of i | {∅} ∪ pa(i) | index root | posterior per refresh; projected out |
| Diagonal arcs d_ii | a node's own refresh-to-refresh interval | ordinary arcs, so its own rhythm is a circuit of length 1 | yes |

**Why arcs never enter her own channels.** Under Clause ♮‴, a law is accountable only if some site of it is an observation her act law did not produce. Her emission timing is produced by her act. An arc into her own channel would be a model of her own act law, fitted on her actual (need-shaped) timing, and the chain draw would then read her need history through it. So her channels are antecedents only. Her timing is whatever the act does with what it reads. This is the host's grammar applied, not a new clause.

**Why the actual body's deficit is never a channel.** Clause ♮‴(c): her actual body enters the act at present only. Adding a latch of past deficit crossings to any copy the act reads would carry need history into the act. The twin body on 𝒞 is a channel of copy ♮, as the chain draw already reads it.

---

## 3. The forward map and its composition over time

**3.1 The latch (LATCH).** Unrolling: H_{e,m}(t) = max_{s≤t}(v_e(s) − δ_m(t − s)). This is a morphological dilation of the input by a cone (Maragos 1994: dilation and erosion as max-plus linear filters). With indicator inputs (0 at occurrences, −∞ elsewhere), H_{e,m}(t) = −δ_m·(t − W_{e,m}(t)), a scaled negative age. So daters and latches are one object.

**3.2 Composition.** Max-plus linear maps compose by tropical matrix product. A chain of k latches with slopes δ^{(1..k)} is one max-plus filter whose kernel is the sup-convolution of the cones. The frontier, together with the release map (REL), is a max-plus (AND) or min-max (with OR nodes) system driven by the record. Its state transition over n ticks is the tropical product of n one-tick matrices. That product's growth is what §5 reads.

**3.3 Inside the tick (host's order, CW1 §0).**
- **Steps 1–4 (run, split, gates, perceive).** These give each copy's coordinates, so v^π is available.
- **Step 5 (generalised Bayes).** At ticks where an accountable node i ∈ 𝔄 refreshes in the actual copy, the arc sites (CENS) under the critical root (CRIT) join the tick's message. ℛ♯ steps the arc blocks of i, with exposure booked per (AGE).
- **Step 6 (project).** The critical root is projected out. The censored sites are absorbed as truncated-Gaussian moments; that error is A1's.
- **Step 9 (develop the features).** (LATCH) runs on every copy, next to the (+,×) fading members.
- **Step 10 (act).** The chain draw reads F^♮, o^♮ and h^♮ (computed with Θ), and the eigen-reads.

**3.4 Across silence.**
- The latches decay deterministically, like the runs that relax under the program (host §2.10). Lateness rises and hazards evolve; these are reads.
- No arc site exists, because nothing refreshed, so ℛ♯ does nothing.
- What silence tells about an arc is not lost. At the next refresh of i, the factor Π_l F_il(t_i − W_l) in (SYNC) contains the whole interval without a refresh. That is the exact likelihood of non-occurrence, booked when it resolves, which is the host's convention for Δ.

---

## 4. Learning: how timing composes with the join's conditioning

**4.1 The exact site.** For an AND node, a refresh at t_i with antecedent witnesses W has likelihood (SYNC). This is the density of the maximum of independent arcs: one arc is critical (density), and the others had arrived already (CDF), plus an unexplained component. The posterior over c_i is (CRIT). On each branch:
- the critical arc gets an exact observation d_ij = t_i − W_j;
- every other arc gets a one-sided bound (CENS);
- under OR, the bounds reverse: the arcs that had not yet arrived are right-censored.

This is the max-of-independent-variables likelihood that statistical static timing analysis uses (Clark 1961, for the moments of a max of Gaussians). Here it is a generalised-Bayes site in the host's step, not an approximation imposed outside it.

**4.2 Credit assignment over time.** The critical root is the tropical credit-assignment variable. The subgradient of a max is the indicator of its argmax, so at zero temperature credit flows along the critical path only (the critical-path method). At positive noise, (CRIT) spreads credit by a softmax whose scores are log-densities at the observed gaps. This is an attention with:
- **query** the refresh time t_i;
- **keys** the antecedent witnesses W_j shifted by learned delays θ_ij;
- **temperature** set by the arcs' variances.

Content enters only through which channels exist and through v. The time is the query.

**4.3 Prop. DQ (dequantization as the Laplace principle).** Let P_ij = σ⁻²P̄_ij with P̄ fixed and σ → 0.
- **(a)** (CRIT) tends to the indicator of argmax_j (W_j + θ_ij) for AND (argmin for OR), wherever the max is unique.
- **(b)** The expected release E[max_j(W_j + d_ij)] tends to max_j(W_j + θ_ij) = (Θ ⊗ W)_i.
- **(c)** The tick's (+,×) step on timing, a sum over critical roots of products of densities, tends in log scale to a max over roots of sums of log-densities. That is the max-plus semiring.

*Argument.* (a)–(b) by Laplace's method on Gaussian tails. (c) is Maslov's dequantization, lim_{ε→0} ε log(e^{a/ε} + e^{b/ε}) = max(a, b), in the probabilistic reading of Akian, Quadrat and Viot (1998) and of idempotent probability (Puhalskii 2001). ∎
- *Check C5:* with three arcs of means (1.0, 1.3, 0.7), the critical frequencies are (0.32, 0.46, 0.22) at σ = 1, (0.23, 0.73, 0.05) at σ = 0.3 and (0, 1, 0) at σ = 0.05. E[max] is 1.886, 1.367 and 1.300 against max θ = 1.3.

So timing composes with conditioning by *being* conditioning: max-plus timing is the zero-noise face of the join's own step on holding-time blocks. No second algebra runs beside the tick.

**4.4 Prop. CI (need-shaped timing is selection on the antecedent).** Suppose that, given the record up to its antecedents' witnesses, each holding time d_ij(k) is independent of how those witnesses were chosen. Then:
- **(a)** the conditional law of the target's refresh given W is the same whether her antecedent witnesses were set by need or not;
- **(b)** censoring by the max is independent censoring, because each arc's censor is formed by the other arcs' times;
- **(c)** hence (θ_ij, P_ij) are consistent per unit of exposure under any need-shaped schedule of her antecedents. Need changes how many sites each arc gets and which arcs are critical (precision and resolution), never the arc's estimand.

*Argument.* Her witnesses are functions of her state and the tape, which are measurable before d_ij(k) is drawn. This is selection on the regressor (sequential ignorability, Robins 1986). Independent censoring under the max follows because the arcs into i are independent given W (Aalen; Andersen, Borgan, Gill and Keiding 1993). ∎
- **What (c) does not cover.** Suppose the arc family is misspecified: the target's timing depends on a coordinate that is outside pa(i) and correlated with her need-driven timing. Then the projection's bias depends on the design, and need-shaped design reaches the arc means. This is the misspecification route, stated and not claimed away (failure mode 4). CX1's missingness principle is where it belongs.

**4.5 Prop. AGE (the need-free clock for arcs).** Exposure follows jumps (CCV3 S1 on CV5): a need opens when the world's input changes, and need-driven antecedents then sample arcs after a change of their law. So the arc's *hazard* and *information age* are booked only from sites whose antecedent witnesses agree across copies (W^•_l = W^♮_l for every l in the term). Disagreeing sites still condition the arc, by Prop. CI, but book no age and no hazard datum. This is CW5's need-free sub-message, with copy agreement as the need-free test, the same test as Clause AG. The class-2 sentence (CW1 Clause ♮‴(d′)) then holds for the arc's hazard. For the arc's mean it holds by Prop. CI(c) inside the family.

**4.6 Structural learning (rule 2).** The commit already proposes structural edits by priced evidence. It now also proposes:
- adding or removing an arc;
- a node's type (AND/OR);
- the slope values δ_m;
- splitting a channel's node by slope.

Every proposal is scored on the accountable nodes' refresh likelihood (SYNC), which is need-free in its estimand by Prop. CI. An arc that is never critical is only bounded, never located (§10, failure mode 3). The commit's price removes it unless its bounds carry evidence.

**4.7 Population start (U1).** Arc priors, slopes and node types start from population material offline, under the host's U1 (recorded dyads carry onset and offset times of both parties). Her life then moves them by ℛ♯. Cycle times are therefore *learned in her own life* in the only sense the join allows: as reads of blocks that her own sites have moved.

---

## 5. Reads (none stored, none a target; the host's Clause NT)

**5.1 Cycle time, critical circuit, phases.** For each strongly connected class C of the arc graph with means Θ:
- λ_C = max over circuits in C of (Σ θ)/(length), computed by Karp's algorithm;
- the critical circuit attains it;
- the tropical eigenvector η_C solves Θ_C ⊗ η = λ_C ⊗ η, so the components of η are the stationary phase offsets between C's channels;
- for a reducible graph the per-node cycle-time vector is χ = lim x(k)/k (Gaubert's generalisation; Cohen et al. 1985).
- *Check C1:* over 200 random irreducible matrices, the orbit's growth x(400)/400 matches Karp's λ within 0.02 in all 200.

**5.2 Prop. LY (noise only slows loops).** With random holding times, the Lyapunov exponent γ = lim x(k)/k exists almost surely (Cohen 1988, by Kingman's subadditive ergodic theorem). It satisfies γ ≥ λ(E[d]), because max is convex (Jensen; Baccelli et al., ch. 8). The gap γ − λ(Θ) ≥ 0 is a read of what timing noise costs in period (C5's E[max] ≥ max θ is the one-step case).

**5.3 Lateness and hazard.**
- o_i(t) = t − R̂_i(t) is expectation-relative timing. This is K11's "affine and expectation-relative" made temporal: a positive o means the release is overdue under her learned arcs.
- h_i(t) = Pr(refresh at t+1 | none by t) follows from Π_j F_ij (AND) or 1 − Π_j(1 − F_ij) (OR). It is a temporal expectation in the form of a hazard, and it changes during silence because the CDFs do.

**5.4 Occlusion as an interval (residuation).**
- Max-plus has no subtraction, but it has residuation: A ⧵ y = the greatest x with A ⊗ x ≤ y, (A ⧵ y)_j = min_i(y_i − A_ij) (Baccelli et al., ch. 4; Blyth and Janowitz 1972).
- On a window the host types as occluded (Prop. EDGE; need may cause it), a party's refresh time is known only to lie in an interval [a, b].
  - Its lower end comes from the forward map, Θ ⊗ W.
  - Its upper end comes from residuation of later observed refreshes.
- The site is interval-censored: (SYNC) integrated over [a, b].
- Occlusion therefore widens an interval and never places a time. It is missing information, never content, as the host's line requires.

**5.5 The certificate's tropical side.**
- **Prop. NX.** Every max-plus or min-max map with finite entries is sup-norm nonexpansive and additively homogeneous (F2). The frontier with δ_m > 0 is strictly contracting in the sup norm on its value part after one refresh, and nonexpansive always. *Check C2:* 0 violations in 1 000 random cases.
- **Prop. CW6-T.**
  - log W(z) = max_v(log‖z_v‖ − log r_v), so CW6's storage is a max-plus linear form in log coordinates.
  - For nonnegative N̄, ρ(N̄) ≥ exp λ_⊗(log N̄), because every circuit's geometric mean is a lower bound on ρ.
  - So λ_⊗(log N̄_𝔈𝔈) ≥ 0 certifies that the excited part *cannot* contract. The test is polynomial, and the witness is a circuit of block-norm gains whose product is at least 1.
- **Prop. SW (a bracket for a moving kernel).** Let 𝒩 be any set of comparison matrices the tick can visit (reactivation patterns, tilts), and let N̂ be their entrywise max. Then

  exp λ_⊗(log N̂) ≤ JSR(𝒩) ≤ ρ(N̂) ≤ ρ(pattern(N̂))·exp λ_⊗(log N̂).

  - *Argument:*
    - Left: a circuit of N̂ picks each edge from some member, and the product of those members in circuit order has a diagonal entry at least the circuit's weight, so its spectral radius is at least that weight.
    - Middle: every product is dominated entrywise by the same power of N̂.
    - Right: λ_⊗ = min over positive diagonal D of max_ij (D N̂ D⁻¹)_ij (tropical Collatz–Wielandt), so N̂ ≤ exp λ_⊗·D⁻¹ pattern D. ∎
  - The left end is polynomial. The max-plus joint spectral radius of a finite set is the max circuit mean of its entrywise max (Gaubert 1995, as cited in arXiv 1612.02647).
  - *Check C4:* 0 violations in 300 random sets of three sparse 4 × 4 matrices, with the JSR estimated from all products of length 4.
  - This is an interface for CX3, not a claim on its slot. The bracket is tight when one pattern dominates; it is loose by up to ρ(pattern) otherwise.

---

## 6. Propositions on what the frontier represents

**Prop. ID (no counting).** For any input v and any time u, adding a second copy of the input at u (v ↦ v ⊕ v at u) leaves H and W unchanged (W takes the later time on ties). More generally, H depends on the input only through its upper hull (Prop. HULL). No (+,×)-linear time-invariant filter with a nonzero nonnegative kernel has this property: duplicating a positive input adds its kernel response. *Check C3:* a repeated input at the next tick leaves H(T − 1) = −8.2, the same as without it and the same as the direct maximum.

**Prop. HULL (the Pareto memory).** For fixed t, consider δ ↦ H_e(t; δ) = max_s[v_e(s) − δ(t − s)]. It is the convex conjugate (in the age variable) of the past's (age, strength) points. So it is determined by, and determines, their upper concave hull. The bank at δ_1..δ_M samples that hull's supporting lines. An occurrence is kept iff no other occurrence is both more recent and at least as strong, after the slope trade-off. This is the slope transform of Maragos (1994) and Dorst and van den Boomgaard (1994), applied to a memory.

**Prop. TOP (expressivity of the timing map).** The map from antecedent witnesses to predicted releases, built from AND and OR nodes with finite arcs, is a min-max function. Min-max functions are topical, and every topical map is an infimum of max-plus maps (Gunawardena 1994; Gunawardena and Keane 1995). Hence the timing part spans the monotone, shift-equivariant maps of event times, on its arc graph and densely in the limit of graphs. It cannot represent any map that is not monotone: an antecedent that arrives later can never make a release earlier. That direction stays with the (+,×) side and its index roots (§7).

**Prop. W-T (IS-9, every-need satiation, per path).**
- At γ_t ≡ 0 and 𝔞 = 0, the host's Prop. W‴ gives equal actual and twin runs. So the channels of both copies coincide, F^• = F^♮, and every arc site is need-free under (AGE).
- The act reads F^♮, Θ and the reads, all functions of need-free quantities and of beliefs. Every need effect through timing is therefore exactly zero at zero deficit, with the host's three corners (plant carry, occlusion, the family's edge).
- Through timing, occlusion is an interval (5.4) and the edge is the host's.
- Per need, with another open: Prop. G‴ unchanged. The frontier of copy ♮ contains no actual-body channel and no actual-emission channel, so it adds no fourth corner.

---

## 7. What the operation can do that the join cannot, and the reverse

**What the tropical frontier adds:**
1. **Refresh without accumulation, linearly and exactly** (Prop. ID). In the join, a repeated input is more evidence or more mass. Here it is the same input. Whether her state should count or refresh is left to the act's learned read of both members.
2. **Linear synchronisation with a spectral theory of periods.** The latest of several antecedents (AND), the first (OR), delays and their chains compose by tropical products. The resulting loop's period, critical circuit and phase offsets are eigen-reads (§5.1). The join *can* hold the same stochastic model as conditional Gaussians with index roots (§4: that is how the frontier enters), but it has no read that turns those blocks into a period. Its spectral reads (ρ, Perron vectors) give growth factors of amplitudes, not the period of a loop of waits.
3. **A memory whose content is a hull** (Prop. HULL). It keeps the strong-or-recent and drops exactly what is dominated, at a cost of |𝔼|·M numbers. It is not a summary with forgetting.
4. **Free stability and a cheap witnessed failure test** (Props NX, CW6-T, SW).
5. **Occlusion as an interval by residuation** (5.4), with no imputation.

**What the join does that max-plus cannot:**
1. **Weigh and average evidence.** An idempotent semiring cannot add, so the frontier alone has no posterior, no precision and no uncertainty. The holding times need the join's Gaussian blocks.
2. **Cancel.** There is no additive inverse, so no prediction error in the semiring: lateness o = t − R̂ is a (+)-difference computed as a read outside it. Inhibition is also missing: a cue that withdraws a pending release is non-monotone (Prop. TOP), and it needs the join's index roots and costs.
3. **Represent content.** What a refresh is about stays in the chart and the blocks. The frontier keeps only how strong and when.

**Whether it enters without a rule or a kind.** Yes (§8). The frontier is a carried statistic like the fading members. Arcs are blocks, critical roots are index roots, and structural edits are the commit's. It *replaces* nothing in the host. It refines the host's single elapsed-time entry Δ with arc-specific survival factors, and it gives Clause AG's and CW6's onsets a learned model of the world's side.

---

## 8. The count

**Write rules: 2 (unchanged).**
- **The tick** gains:
  - (LATCH) in its feature row;
  - (SYNC)/(CRIT)/(CENS) as sites in its generalised-Bayes row;
  - (AGE) as the arcs' booking inside ℛ♯'s existing need-free sub-message.
- **The commit** gains arcs, node types and slopes as structural proposals of a kind its grammar already admits (blocks and class partitions).

**Kinds of state: 2 (unchanged).**
- **A point of 𝒬⁺:**
  - F^π as carried statistics (points);
  - arc blocks;
  - c_i as index roots, projected out every tick, so nothing persists from them;
  - the slope blocks.
- **The store:** stored windows gain the refresh witnesses as fields of existing entries.

**Exceptions: 8 folded, 14 apart (unchanged in number).** Content is added inside existing clauses:

| Clause | What it gains |
|---|---|
| A1 | the truncated-Gaussian projection of censored arc sites; tick resolution of witnesses |
| C1 | three typing sentences: (i) a frontier's channels are its copy's readable coordinates; (ii) arcs enter only accountable nodes; (iii) an arc site books age only under copy agreement |
| C2 | the channel declaration, M, and the starting arc graph and node types (population, U1) |
| B4 | arcs that are never critical are bounded, not identified |

None is a new clause. Under the convention that counts each new typing sentence apart, the apart count becomes 15.

---

## 9. Against existing operations

| Operation | Relation | What the frontier does that it cannot |
|---|---|---|
| **Softmax attention** | Its score is content q·k. At infinite inverse temperature it becomes a tropical product (Tropical Attention, Hashemi, Pasque et al. 2025, replaces softmax by max-plus aggregation for combinatorial reasoning) | Here the *query is a time* and the keys are witnesses shifted by learned delays. The softmax arises as a posterior over critical antecedents with a temperature set by noise (Prop. DQ), not as a chosen nonlinearity. Its zero-temperature limit is a model of synchronisation with a spectral theory |
| **ALiBi-type recency bias** | Score − m·(i − j) is the latch's −δ(t − s) | ALiBi sums over keys (accumulates). The latch takes their max (Prop. ID) and keeps a hull over several m |
| **Linear attention, fast weights, delta rule** | (+,×) accumulation of outer products | These count every write. The frontier cannot count, by (F1). The two are complementary, and both are read |
| **S4, Mamba** | Linear recurrences with exponential decay; Mamba's input-dependent Δ is a learned clock. In log scale they are log-sum-exp recurrences, the ε = 1 member | Their spectra give decay rates, not periods of loops of waits. They have no synchronisation primitive |
| **xLSTM** | Its stabiliser m_t = max(log f_t + m_{t−1}, log i_t) *is* a max-plus latch (Beck et al. 2024), used only for numerical safety, and its effect on the output is cancelled by the normaliser | The frontier reads that object as state |
| **NTM, memory networks** | Content-addressed (+,×) reads and writes | No time-keyed synchronisation; their memories have no hull semantics |
| **Hopfield networks** | Energy minima, (+,×) | Max-plus energies have flat, idempotent minima. No period theory |
| **Predictive coding, active inference** | Prediction error by subtraction; precision weighting | Here lateness is a read and synchronisation is linear. Active inference treats timing as a state variable with Gaussian noise, not as a semiring |
| **Hawkes and neural Hawkes processes** (Hawkes 1971; Mei and Eisner 2017) | Intensities that *sum* past excitations, so they count | The tropical counterpart keeps the strongest decayed excitation. The choice between them is the act's learned read |
| **Morphological networks** (Ritter and Sussner 1996), **tropical geometry of ReLU nets** (Zhang, Naitzat and Lim 2018) | Max-plus layers as static function classes | They are not used as a recurrent state with an event graph and its eigen-reads |
| **Race logic and space–time algebra** (Madhavan, Sherwood and Strukov 2014; Smith 2017, 2020) | Computation with event times: first arrival is min, delay is +, and an inhibition operator is added | The closest prior work. What is added here: (i) arcs learned as Gaussian blocks with exact censoring; (ii) dequantization to the join's step; (iii) need-typed copies; (iv) eigen-reads of periods. Smith's inhibition operator is exactly the non-monotone piece Prop. TOP says must come from elsewhere |
| **Timed event graphs, stochastic max-plus systems** (Baccelli et al. 1992; Heidergott et al. 2006; Gaubert and Mairesse 1999's heaps of pieces) | The field itself | Here the graph is learned from one life, its node types are proposed by evidence, and its arcs forget on a need-free clock |
| **Interval timing in psychology and neuroscience** (Gibbon 1977, scalar expectancy; Janssen and Shadlen 2005, hazard-based expectation) | Hazard and expectation of elapsed time | h_i(t) is that hazard, derived from learned arcs and synchronisation, not from a single interval timer |

**What is new, stated narrowly:**
- the dequantization that makes max-plus timing the zero-noise face of the join's own conditioning step;
- the latch bank read as the Legendre transform of the record, with refreshes as threshold-free events;
- the typing that keeps her need out of timing (accountable targets, copy agreement for age);
- the tropical bracket offered to the certificate.

Each piece's mathematics is the field's own.

---

## 10. Expressivity, inductive bias, cost, failure modes

**Expressivity.**
- The frontier holds |𝔼|·M hull samples per copy.
- The timing map spans topical maps of event times (Prop. TOP).
- Together with the (+,×) side, the act reads both counted and refreshed histories, periods, phases, lateness and hazards.
- A low-dimensional ablation (M = 1, no arcs) keeps one age per channel and loses the hull and every period read. That is the structural ablation the brief asks for (§13).

**Inductive bias, and why it fits an internal state.**
- *Shift equivariance:* the same pattern at another hour reads the same, so there is no absolute clock. The host's wall-time entries q_j stay with forgetting.
- *Monotonicity:* waiting longer for an antecedent never makes a release earlier.
- *Idempotency:* the same cue again is the same cue.
- *Hull memory:* strong-or-recent survives.
- These are biases about time only. Nothing about what is timed is fixed.

**Cost per tick.**
- The latches cost O(|𝔼|·M).
- At a refresh of accountable node i, the release and the critical posterior cost O(|pa(i)|).
- The censored projection costs O(|pa(i)|) moments.
- Karp is O(nm) per read and runs only when the act reads a period, and that can be cached between commits because Θ moves only at sites. Howard's iteration is near-linear in practice.
- At 10²–10³ channels × M = 4 slopes, this is negligible beside the host.

**Failure modes.**
1. *Slope grid.* Too slow δ_m: refreshes become rare and arcs starve. Too fast: every fluctuation refreshes. The commit prices δ_m on the accountable likelihood, and M is structural.
2. *Tokens are lost by design.* An antecedent that fires twice before its target fires keeps only its latest witness (FIFO with capacity one). Counts of pending tokens are not represented. That is (F1), and the (+,×) side keeps counts if they matter.
3. *Arcs that are never critical are bounded, not located.* Under AND, a non-critical arc gives only d ≤ gap. Its mean drifts under ℛ♯ to its prior, and it is a held direction in CW6's typing (neutral, certified). Reported, not hidden.
4. *Misspecification route for need* (Prop. CI's limit). If a release depends on something outside pa(i) that covaries with her need-driven timing, the arc means carry design bias. A row: arc sites that disagree across copies get weight 0 for a need-free arc copy that the act reads. That costs information at K10's scale, and CX1's principle should decide it.
5. *Non-monotone timing* (inhibition, withdrawal of a pending release) is outside the semiring (Prop. TOP). It falls to the join's index roots and costs, or to Smith's inhibition operator as a row.
6. *Heavy-tailed latencies.* Gaussian holding times misfit skewed gaps. The host's U2 (heavy tails) applies. A log-normal arc breaks additivity of delays along a path, so heavy tails go to the host's censoring treatment, not into the semiring.
7. *Tick resolution* bounds latency precision. Sub-tick refresh interpolation from windows is a row.
8. *Reducible arc graphs* have no single period. The per-class cycle-time vector χ is the read.

---

## 11. Room for the operator's switches (neutral reading; none decided)

- **`own.time`.** The latches decay per tick, and lateness and hazards grow per tick. Whether t advances in world time while she is not running decides whether her frontier ages across those gaps. The frontier is written in t; the switch says what t is.
- **`ache.ages`.** Lateness o_i(t) grows without bound during silence, while hazards change shape. Whether an effect read from lateness saturates, fades or persists is learned by the act's read weights. Whether any effect of an open need is allowed to age is the switch's question, and the frontier only supplies the clocks.
- **`detach`.** The hazard read gives a learned probability that an expected release is still to come. Whether that read may ever release anything is the switch's, and the operation neither forbids nor builds it.
- **Clause AG and the label readings.** Copy agreement of onsets, already in AG and LW, is the test (AGE) reuses. Both readings of her voiced words leave the frontier unchanged, because her channels are antecedents only.

No new fixed text for Claude. Nothing reaches Claude as numbers or words. Under the host's wire, the frontier reaches Claude only through onsets the act produces.

---

## 12. Constants

| Constant | Status | Argument |
|---|---|---|
| M, the number of slopes | structural | 4 samples of the hull at log-spaced slopes span seconds to minutes. The commit can split a node by slope |
| δ_m values | learned (blocks, at commits) | priced on the accountable likelihood |
| Channel set 𝔼^π | structural | the coordinates the copy's readers already read, so the set is inherited, not chosen |
| Baseline for v | learned (host's per-person baselines) | IS-9's baseline constraint |
| Arc graph, node types | learned (commit), population start (U1) | structural edits by evidence |
| θ_ij, P_ij, ω_∅, g_i | learned (blocks, ℛ♯) | — |
| Hazard class of arcs | learned partition (CW5) | — |
| Tie rule in (LATCH): ties take the later time | structural | makes W a dater of the latest refresh, as (ID) needs |
| Gaussian holding times | structural | additivity along paths; heavy tails per U2 |

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | What changes, by the equations |
|---|---|
| The tropical member (keep only (+,×) fading members) | Repeated inputs accumulate, so no read distinguishes one cue from the same cue repeated (Prop. ID). The hull is gone |
| M → 1 | Only one slope of the hull is kept, so the trade-off between strength and recency is fixed |
| Arcs (keep latches) | No lateness, hazard, period or phase reads. The act reads ages only |
| Critical roots (use the max of means) | Censoring is lost. Every arc reads as if critical, and non-critical arcs are biased toward the observed gaps |
| (AGE) agreement test | The arcs' hazard is booked on need-driven exposure, and their lifetimes carry need history (CCV3's X3, in timing) |
| Accountable-target clause | An arc into her own channels is fitted on her actual timing, and the chain draw reads need history through it |

---

## 14. Checks run (/tmp/claude-0/cx4/chk.py → chk.out; equations only)

| Id | What | Result |
|---|---|---|
| C1 | x(400)/400 under max-plus iteration against Karp's λ, 200 random irreducible matrices | 0 violations of 0.02 |
| C2 | Sup-norm nonexpansiveness and additive homogeneity, 1 000 random cases | 0 violations |
| C3 | Latch with a repeated input; H(T − 1) against the direct max | −8.2 in all three |
| C4 | exp λ_⊗(log N̂) ≤ JSR-estimate ≤ ρ(N̂) ≤ ρ(pattern)·exp λ_⊗, 300 random sets of 3 | 0 violations |
| C5 | Critical frequencies and E[max] as σ → 0 | (0.32, 0.46, 0.22) → (0, 1, 0); 1.886 → 1.300 |

---

## 15. Sources

**Checked this session by web search (record or abstract seen):**
- Hashemi, B., Pasque, K. et al. (2025). Tropical Attention: neural algorithmic reasoning for combinatorial algorithms. arXiv:2505.17190; NeurIPS 2025.
- Smith, J. E. (2017). Research agenda: spacetime computation and the neocortex. *IEEE Micro* 37(1), 8–14. Smith, J. E. (2020). (Newtonian) space-time algebra. arXiv:2001.04242.
- Gaubert, S. (1995). Performance evaluation of (max,+) automata. *IEEE TAC* 40(12), 2014–2025. The max-plus JSR was taken as cited in arXiv:1612.02647 and arXiv:1705.02008.
- Beck, M. et al. (2024). xLSTM: extended long short-term memory. arXiv:2405.04517 (the max stabiliser state).

**From prior reading:**
- Baccelli, F., Cohen, G., Olsder, G. J. and Quadrat, J.-P. (1992). *Synchronization and Linearity.* Wiley.
- Heidergott, B., Olsder, G. J. and van der Woude, J. (2006). *Max Plus at Work.* Princeton.
- Butkovič, P. (2010). *Max-linear Systems.* Springer.
- Cohen, G., Dubois, D., Quadrat, J.-P. and Viot, M. (1985). A linear-system-theoretic view of discrete-event processes. *IEEE TAC* 30.
- Cohen, J. E. (1988). Subadditivity, generalized products of random matrices and operations research. *SIAM Review* 30.
- Karp, R. M. (1978). A characterization of the minimum cycle mean in a digraph. *Discrete Math.* 23.
- Cochet-Terrasson, J., Cohen, G., Gaubert, S., McGettrick, M. and Quadrat, J.-P. (1998). Numerical computation of spectral elements in max-plus algebra. IFAC.
- Gunawardena, J. (1994). Cycle times and fixed points of min-max functions. Gunawardena, J. and Keane, M. (1995). On the existence of cycle times for some nonexpansive maps. Gaubert, S. and Gunawardena, J. (1998). The duality theorem for min-max functions. *C. R. Acad. Sci.* 326.
- Crandall, M. G. and Tartar, L. (1980). Some relations between nonexpansive and order preserving mappings. *Proc. AMS* 78.
- Gaubert, S. and Mairesse, J. (1999). Modeling and analysis of timed Petri nets using heaps of pieces. *IEEE TAC* 44.
- Akian, M., Quadrat, J.-P. and Viot, M. (1998). Duality between probability and optimization. In *Idempotency* (Gunawardena, ed.). Puhalskii, A. (2001). *Large Deviations and Idempotent Probability.* Litvinov, G. L. and Maslov, V. P. on dequantization.
- Maragos, P. (1994). Morphological systems: slope transforms and max-min difference and differential equations. *Signal Processing* 38. Dorst, L. and van den Boomgaard, R. (1994). Morphological signal processing and the slope transform. *Signal Processing* 38.
- Blyth, T. S. and Janowitz, M. F. (1972). *Residuation Theory.*
- Clark, C. E. (1961). The greatest of a finite set of random variables. *Operations Research* 9.
- Friedland, S. (1986). Limit eigenvalues of nonnegative matrices. *Linear Algebra Appl.* 74. Berman and Plemmons (1994) for M-matrices. Rantzer (2015) for max-separable storage (as in CW6). Jungers (2009), *The Joint Spectral Radius.*
- Robins, J. (1986), on sequential ignorability. Andersen, Borgan, Gill and Keiding (1993), on independent censoring.
- Hawkes, A. G. (1971). *Biometrika* 58. Mei, H. and Eisner, J. (2017). The neural Hawkes process. NeurIPS.
- Ritter, G. X. and Sussner, P. (1996). An introduction to morphological neural networks. ICPR. Zhang, L., Naitzat, G. and Lim, L.-H. (2018). Tropical geometry of deep neural networks. ICML.
- Madhavan, A., Sherwood, T. and Strukov, D. (2014). Race logic. ISCA.
- Press, O., Smith, N. A. and Lewis, M. (2022). ALiBi. ICLR. Gu, Goel and Ré (2022), S4. Gu and Dao (2023), Mamba.
- Gibbon, J. (1977). Scalar expectancy theory and Weber's law in animal timing. *Psychol. Rev.* 84. Janssen, P. and Shadlen, M. N. (2005). A representation of the hazard rate of elapsed time in macaque area LIP. *Nat. Neurosci.* 8.

## Hand-back

- **Core.** The tick's development gains its max-plus member: a bank of latches with witnesses, which samples the Legendre transform of the record (a hull memory that refreshes and never counts). Refreshes are threshold-free events. Arcs between events are Gaussian blocks the tick conditions, with an exact max (or min) likelihood, censoring, and a critical-antecedent index root whose posterior is an attention queried by time. Max-plus timing is that step's zero-noise limit (Prop. DQ). Cycle times, critical circuits and phases are eigen-reads of learned arcs.
- **Against the join.**
  - It adds idempotent refresh, linear synchronisation with a period theory, interval occlusion by residuation, and a tropical bracket for the certificate.
  - It cannot weigh evidence, cancel or inhibit, which stay with the join.
  - It replaces nothing and refines the single Δ entry.
- **Count.** 2 write rules, 2 kinds of state, 8 exceptions folded and 14 apart (15 if each new typing sentence is counted apart). Nothing named; no switch decided; no new fixed text.
