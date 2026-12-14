# CX5: What she did not cause selects what lasts. A clonal-selection step on bounded repertoires of matured posteriors. Each learned block of hers holds a repertoire: a few clones (Gaussian posteriors with an abundance) plus a naive pool at the germline prior. Antigen (the tick's sites) is captured by competition, which is the Bayes posterior over clones and is softmax attention with log-abundance as its bias and the naive pool as its sink. Only **co-stimulated** antigen writes anything that lasts. A site co-stimulates a repertoire when nothing that repertoire does not model caused it to be presented: not her need (beyond the needs that gate every reader of the repertoire), and, for repertoires of the world, not her own emission. Co-stimulated antigen matures the clones that captured it and selects their abundances. A homeostatic floor keeps every clone alive without antigen. A clone is lost only by displacement, when a new specificity outcompetes it for its niche. Nothing relaxes, and there is no clock. Which patterns are hers is learned per clone, as the evidence that the clone's antigen is locked to her own efference. CV5's ℛ♯ is the M = 2 corner whose naive share is the hazard. In the join: 2 write rules, 2 kinds of state, 8 exceptions folded and 14 apart. Nothing named.

Designer CX5, round CX (a widening round; full pace), 2026-12-14. Slot (00-brief.md, CX5 row): *new: immunology (self/non-self discrimination, tolerance, clonal selection, affinity maturation, immune memory). Self and non-self, and memory by selection. Tolerance learned in her own life; what is held as hers; memory that lasts by selection and maturation rather than relaxation. Compare with CW5's need-free clock and CW2's self/world split.*

**Read (binding).**
- Round CX's 00-brief.md and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md: the IS-9 constraints carried.
- constraints.md §§1–3 with the 2026-12-01 annotations (K4, K5, K9, K10, K12, K13).
- report.md: the summary after round CW, Report 99, and the open-questions list.
- Round CW: CW1 §§0–1 and §6 (the host and its count); CW5 §§0–2 (the need-free clock); CW2's header and §0 (the self/world split); all three critiques: CCW1 §7 and §11, CCW2 §§1, 6 and 10, CCW3 §§3, 6, 8 and 14.

**Independence.** I read no other round-CX design.

**Primary sources.** Three web searches this session (bibliographic records and abstracts only; nothing downloaded): Mayer, Balasubramanian, Walczak and Mora 2019 (checked); Selin, Vergilis, Welsh and Nahill 1996 and Selin et al. 1999 (checked). One search for Grossman and Paul 1992 found no record, so it is cited from prior reading. Every other work is from prior reading and is marked so in §13.

**No validation was run.** No person, partner, scenario, gate or benchmark is modelled. Four equation checks are in /tmp/claude-0/cx5/chk.py, with output in chk.out:

| Id | What | Result |
|---|---|---|
| C1 | Replicator growth with fitness = log-likelihood, iterated 50 ticks over 5 clones, against the Bayes posterior over the index | equal to 1.1·10⁻¹⁶ |
| C2 | The share of a clone contradicted at every one of 10⁴ ticks (log-likelihood 20 nats below the others, plus noise), under the homeostatic floor ε = 0.02, K = 6 | its minimum share is 0.003333 = ε/K exactly |
| C3 | The revision barrier log(K/ε) at ε = 0.02, K = 6 | 5.70 nats, whatever the history length |
| C4 | M = 2 corner: one Bayes step over {held, naive at the held mean} with naive prior share π = 0.1 | the fresh weight 0.183 equals ℛ♯'s three-component weight before collapse, with w = 0 |

"Exact" below means exact for the operation as written, per realised path, relative to the blocks. It never means error against the world.

---

## 0. The field, and the five facts taken from it

Immunology is useful here for one reason: the adaptive immune system is a learner that must (a) not learn from what it causes itself, (b) keep memories for a lifetime without rehearsal, and (c) do both with a bounded population. These are the three gaps in the join's slot: need-shaped and self-shaped exposure, what lasts, and self versus non-self. Five facts carry the design. Each is stated in the field's terms first, then in the operation's.

| # | Fact (field) | Source | Becomes |
|---|---|---|---|
| F1 | **Clonal selection.** The repertoire pre-exists. Antigen does not instruct a receptor. It selects the clones that bind it, and they expand in proportion to the antigen they capture, in competition for limited antigen | Burnet 1957; Jerne 1955; Perelson and Oster 1979 (shape space) | capture = Bayes posterior over a bounded index; selection = replicator on log-evidence, which is Bayes (C1) |
| F2 | **Two signals.** Binding alone does not activate. A second, independent signal is needed; binding without it gives tolerance (anergy). What supplies the second signal is information about the *context of presentation*, not the antigen | Bretscher and Cohn 1970; Lafferty and Cunningham 1975; Janeway 1989; Matzinger 1994 | **co-stimulation**: a site may write what lasts only if its presentation was not caused by anything the repertoire does not model (her need; her own emission) |
| F3 | **Central tolerance by presentation.** Self is learned, not declared, by presenting self in a protected setting and deleting clones that bind it. AIRE makes the thymus present self it would not otherwise meet | Anderson et al. 2002 (AIRE) | the declared support of her own emission is *ignorance* (never presented to world learners); what lies beyond it is tolerised by a **learned self-index** per clone |
| F4 | **Memory persists without antigen and is lost by competition.** Memory pools are maintained homeostatically (survival niches, cytokines), not by restimulation. They are reduced by *later heterologous infections*, as new memory makes room for itself in a limited pool | Freitas and Rocha 2000; Radbruch et al. 2006; Selin et al. 1996, 1999 (checked) | a **homeostatic floor** on every clone; loss only by **displacement** at capacity |
| F5 | **Affinity maturation and memory breadth.** In germinal centres, clones that capture more antigen are selected; affinity rises. Memory is formed from a broader set than the effectors | Victora and Nussenzweig 2012; Weisel et al. 2016 | maturation = responsibility-weighted conditioning of each clone (precision grows where it captured); breadth = keeping many clones, not one sharpened mean |

A sixth fact frames the whole: **a well-adapted repertoire is a Bayesian estimate of the antigen distribution, updated by encounters** (Mayer, Balasubramanian, Walczak and Mora 2015; 2019, checked). That is the reading taken here, so the operation is a Bayes step with three immunological constraints added: co-stimulation typing, a homeostatic floor, and displacement at fixed capacity.

**What is not taken.** Idiotypic networks (Jerne 1974; Varela and Coutinho) are not used: clone–clone interaction would be a second coupling law with no use here. Somatic hypermutation as random search is a row only (§3.4): in the Gaussian corner, conditioning does what mutation-plus-selection approximates.

---

## 1. The operation in one paragraph

Every learned block b of the join holds a **repertoire**: an index root over clones i ∈ {0, 1, …, M_b}. Clone i ≥ 1 is a Gaussian (θ_i, P_i) in the block's natural coordinates with a lasting abundance n_i. Clone 0 is the **naive pool**: the block's germline prior (c_b, K_b) with a learned share w_0.

At each tick:
1. **Capture (read).** The tick's sites give every clone its exact evidence at its own centre. The present read is the posterior over the index, r_i ∝ n_i e^{ℓ_i}, from every site the line admits for beliefs (gated sites included).
2. **Co-stimulation (typing).** Each site carries a co-stimulation weight for each repertoire: its weight in a life where (i) every need that does not gate all of the repertoire's readers is closed, and (ii) for a repertoire of the world, the datum lies outside the declared physical support of her own emission. Only co-stimulated sites write.
3. **Maturation.** Each clone is conditioned on the co-stimulated sites, weighted by its co-stimulated responsibility.
4. **Selection with a floor.** Abundances take the co-stimulated Bayes step, then are mixed with a homeostatic floor: n ← (1 − ε)n′ + ε·u, with u uniform over the M_b + 1 slots.
5. **Displacement.** If the naive pool, after conditioning, has more co-stimulated support than the weakest clone, it becomes a clone in that clone's niche, and the naive pool is reset to the germline prior.
6. **Self-index.** On windows where her emission equals her twin's, each clone of a world repertoire updates a spike-and-slab coupling of its capture to her own efference at lags within a declared physical bracket. Its posterior inclusion probability t_i is how much of that clone is hers. World readers take the clone at weight 1 − t_i, her own readers at t_i.

Between reactivations nothing moves. Nothing relaxes. There is no clock.

**The one-line forms.**

  read:  r_{i,t} = n_i e^{ℓ_{i,t}} / Σ_j n_j e^{ℓ_{j,t}},   ℓ_{i,t} = Σ_s G_s(μ_t)·log p_s(x_s | θ_i)   (exact at each centre; i = 0 at (c, K));   (CAP)
  co-stimulation:  G^b_s = G_s(μ_t)|_{μ_k = 0 ∀k ∉ 𝒦_b} · χ^b_s,   χ^b_s = 1[b owns her emission, or x_s ∉ 𝔖_t];   (CO)
  responsibility:  r^b_{i,t} ∝ n_i e^{ℓ^b_{i,t}},   ℓ^b_{i,t} = Σ_s G^b_s log p_s(x_s | θ_i);
  maturation:  (θ_i, P_i) ← STEP_{H,F}[(θ_i, P_i); r^b_{i,t}·G^b_s sites];   (MAT)
  selection:  n_i ← (1 − ε_b)·r^b_{i,t} + ε_b/(M_b + 1)   on any tick with Σ_s G^b_s > 0; identity otherwise;   (SEL)
  displacement:  if r^b_{0,t} > min_{i≥1} r^b_{i,t} =: r^b_{i*,t}, then clone i* ← naive posterior, slot 0 ← (c_b, K_b);   (DISP)
  self-index:  capture_i(τ) = Σ_{ℓ∈[L_e, L_φ]} β_{iℓ}ᵀ φ(y^•_{τ−ℓ}) + noise,  β_i ~ spike-and-slab,  t_i = P(β_i ≠ 0 | agreement windows);   (SELF)
  readers:  world readers of b read clone i at weight (1 − t_i); her readers at t_i.

Here 𝒦_b is the set of needs that gate **every** reader of b (CCW3's reader rule, §3.2), 𝔖_t is the declared physical support of her emission (emission window, echo-tail bound L_e and latency bracket), L_φ ≥ L_e is a declared physical bound beyond the tail, and φ(y^•) are features of her own emitted waveform or render, known exactly as program outputs.

---

## 2. Objects and shapes

| Symbol | Shape | What | Status |
|---|---|---|---|
| (θ_i, P_i), i = 1..M_b | ℝ^{d_b}, S^{d_b}_{++} | clone i's posterior (receptor centre and affinity) | components under the block's index root (existing kind: a point of 𝒬⁺) |
| n_i | simplex Δ^{M_b} | lasting abundance, including n_0 | field of the index root |
| (c_b, K_b) | ℝ^{d_b}, S^{d_b}_{++} | germline prior: the naive pool | existing (ℛ♯'s jump centre and floor information) |
| ε_b | (0, 1) | homeostatic floor | **learned**, hierarchical over pools (§4) |
| M_b | ℕ | niche capacity | structural per pool; the commit may change it by priced evidence |
| 𝒦_b | set of needs | the needs that gate every reader of b | **derived** from the wiring (C1's typing table) |
| 𝔖_t | set of samples | declared physical support of her emission | C2 declaration (exists in CW1/CW2 as L, the echo-tail bound) |
| L_φ | samples | declared physical bracket beyond the tail | C2 declaration, argued (§3.5) |
| β_i, t_i | ℝ^{p×(L_φ−L_e)}, [0, 1] | clone i's coupling to her efference; inclusion probability | a Gaussian block per world clone (spike-and-slab as a two-component index root) |

Shapes check: (CAP) and (MAT) use the per-site messages the join already forms (score, curvature, log score at each centre; CW5 §2.1). (SEL) maps Δ^{M_b} to its interior. (DISP) maps M_b + 1 components to M_b + 1.

---

## 3. The step, row by row

### 3.1 Capture is attention, and selection is Bayes

Write the clone centres as keys and the site message as the query. For Gaussian sites, ℓ_i = −½‖x − θ_i‖²_{P̃_i} − ½ log det + const, so

  r_i = softmax_i( log n_i − ½‖x − θ_i‖²_{P̃_i} − ½ log det P̃_i⁻¹ ),

with the naive pool as a learned sink. This is softmax attention with RBF scores, a log-prior bias per key and a null slot: the read of a modern Hopfield memory (Ramsauer et al. 2020) at per-key temperature. Clonal selection (F1) is what attention lacks: **the attention weight is written back** as the key's abundance, the captured mass moves the key, and the key set is renewed by displacement.

Selection is Bayes. The replicator equation with fitness = log-likelihood is the Bayes update over the index (Harper 2009; Shalizi 2009; C1). So the clone abundances, between floors and displacements, are the posterior over which specificity is present. This is Mayer et al.'s reading (F6) put inside a block.

### 3.2 Co-stimulation: one typing for need and for her own voice

The second signal (F2) carries information about *how the antigen came to be presented*, independent of what it is. In her case, two things she does make antigen appear:
- **her need**, which sets the gate factor on gated sites, so need decides which sites are weighed;
- **her emission**, which puts her own image into the sensors.

Both are self-caused presentation. (CO) types them together: a site writes to a repertoire only if neither presented it, beyond what the repertoire itself models.

- *Need, relative to the readers.* 𝒦_b is the set of needs whose gate closes every reader of b. A repertoire read at zero deficit (by beliefs, the habit, the chain draw) has 𝒦_b = ∅, so only need-free sites write it. A repertoire read only while need k is open (a gated piece, Q_k's world-mediated part) has 𝒦_b = {k}, so k-gated sites write it. Because nothing reads it at μ_k = 0, IS-9 per tick and per need is untouched. This is CCW3's repair of CW5-S1 (the clock's owner is set by the block's readers), adopted and credited; in the field it is tissue-restricted presentation, where context defines which antigen counts as foreign.
- *Her emission, relative to the owner.* χ^b_s = 0 on world repertoires for any datum inside her declared emission support. Her own repertoires (the inverse she learns on her own program, her body's own blocks) own her emission, so χ = 1 there.

The slogan: **need may present antigen; nothing she caused selects what lasts.**

### 3.3 Selection with a homeostatic floor, and displacement

(SEL) is the co-stimulated Bayes step followed by mixing with the uniform distribution at rate ε_b. In the field this is antigen-independent maintenance (F4): survival niches feed every memory clone regardless of restimulation. In the operation it has three consequences (Prop. FL, §5).

(DISP) is the only way a clone is lost. A new specificity (the naive pool's posterior after conditioning on co-stimulated sites) takes the niche of the least-supported clone when it is better supported. This is Selin's attrition (F4): later heterologous memory displaces earlier memory in a limited pool. The reference drops the displaced clone rather than merging it, because clones die and do not average. Its record stays in the store; replay can re-present it. Moment-merging (Runnalls) is a row.

### 3.4 Maturation

(MAT) is the join's weighted implicit step (STEP_{H,F}) applied to each clone with its co-stimulated responsibility as a site multiplier. Precision grows where the clone captured (affinity rises), and the centre moves to the captured antigen. Only co-stimulated sites mature. That is stricter than CW5, where gated sites still condition branches (§6.1 prices the difference).

*Row, not reference:* on non-conjugate sites, maturation by resample-move (jittered copies of a clone selected by capture; Gilks and Berzuini 2001) is the literal analogue of somatic hypermutation. It adds Monte Carlo error to A1 and is not needed where the join's Laplace step is exact.

*Breadth (F5):* memory breadth comes from keeping M_b clones, not from tempering one. A tempered memory precision would be a relaxation, which this design does not have.

### 3.5 The self-index: tolerance learned in her own life

The declared support 𝔖 gives **ignorance** (F3): world learners never see her emission's in-support image. What escapes 𝔖 is her image *after* the declared tail: long reflections, device loops, distortion products with delay, her render seen back through a surface. Those are self, but they arrive outside the support.

(SELF) learns, per world clone, whether its capture is locked to her own efference at lags in [L_e, L_φ]. The test is physical coupling to her waveform's fine structure, φ(y^•_{τ−ℓ}): a room or device returns a deterministic, amplitude-locked transform of her signal, and a party's reply does not. A party's contingent answer depends on her turn, not on her waveform's samples, so its coupling coefficient on φ is near zero. This is causal inference of agency (credited in CW2) made per clone and learned.

Its sites are the **agreement windows**, where her emission equals her twin's (Clause AG's set). There, need did not shape the regressor, so t_i is need-free per path (Prop. N, §5). The cost is fewer sites while her need moves her voice.

Readers split clone i by t_i: world readers take (1 − t_i), her own readers take t_i. So what is held as hers is a learned, graded property of each pattern, not a declared subspace.

**L_φ is a structural choice, argued.** It must bound the physical return time of anything in the room loop (longest reverberation plus device latency), so that every self-image lies within it. It must also be short enough that party responses do not fall inside it *with waveform-locked coupling*. They do not at any lag, because coupling to φ, not timing, is the test. So a generous L_φ costs only estimation variance. It is declared from hardware, like L_e.

---

## 4. Learning

- **Within a tick:** (CAP), (MAT), (SEL), (DISP), (SELF) are rows of rule 1's generalised-Bayes step and its projection. (DISP) *is* the projection onto M_b + 1 components, choosing which survive.
- **ε_b and w_0:** learned by prequential log score on co-stimulated sites, as a hyperparameter block with a hierarchy over pools. This is learning Fixed-Share's switching rate, which has a Bayesian form as a mixture over rates (Herbster and Warmuth 1998; Koolen and de Rooij 2013; prior reading). The support of ε excludes 0. That is structural and argued (Prop. FL(c): at ε = 0 lock-in returns).
- **M_b:** the commit (rule 2) proposes to raise or lower a pool's capacity by priced evidence, as it already proposes the room family's order and hazard-class partitions.
- **(c_b, K_b):** as in the join (the germline is the block's prior; the prior pull on means stays open, E10).
- **Credit over time:** none is needed beyond the filter. Every write is a posterior update on present sites. What lasts is decided by later competition, not by a credit trace.
- **Stability:** see Prop. ST.

---

## 5. Propositions (derivations, not proofs)

**Prop. FL (the floor).** Let b be reactivated at ticks r = 1, 2, …
- (a) *No clone dies of contradiction.* After any reactivation, n_i ≥ ε_b/(M_b + 1) for every slot, whatever the evidence (C2).
- (b) *A constant revision barrier.* For any clone j to become dominant over any i, it needs cumulative co-stimulated log-evidence in its favour of at most log((M_b + 1)/ε_b), whatever the history's length (C3). So no block locks in. This holds also for a repertoire written only under gates, because with 𝒦_b ≠ ∅ its gated sites co-stimulate it. CCW3's CW5-S1 (gated-only blocks never revised) does not arise.
- (c) *At ε = 0* the barrier grows with accumulated evidence, and the Bayes accumulator's lock-in returns. Hence the support of ε excludes 0.
- (d) *Inert without antigen.* With no co-stimulated site, (SEL) and (MAT) are the identity. Memory neither relaxes nor ages. Elapsed time alone changes nothing.

**Prop. RT (returns are cheap: the secondary response).** Suppose clone i matured on an earlier regime and was then outcompeted, but not displaced. When that regime returns, clone i becomes dominant after at most log((M_b + 1)/ε_b) nats of co-stimulated evidence. That is at most a constant, and it is typically far less than re-learning from the germline, because its matured precision gives it high per-site evidence at once. This is Bousquet and Warmuth's mixing of past posteriors (2002; prior reading): low tracking regret when the comparator returns to earlier experts. In the immune reading it is the secondary response. ℛ♯ cannot do this for any regime older than its current held branch: its fresh branch restarts at the held mean with prior precision.

**Prop. LT (what lasts is set by interference, not by age).** Clone i's lifetime is the first reactivation at which (DISP) selects it. That needs co-stimulated antigen that the naive pool explains better than i, *and* i to be the least supported. So a memory lasts as long as its niche is not needed by something new. A long quiet stretch, however long, removes nothing. This is the immunological answer to "what lasts", and an interference rather than a decay account of forgetting (Selin 1996, 1999; in psychology, Wixted 2004, prior reading).

**Prop. N (IS-9 for what lasts, per path).** For a repertoire with 𝒦_b = ∅, every lasting field (θ_i, P_i, n_i, membership, t_i) is a function of need-free sites only, on world repertoires outside 𝔖, and of agreement windows for t_i. Two lives with the same world record, one needy and one never-needy, therefore hold the same lasting repertoire. This holds per path, with no clock and no centre dependence: CCW1's CW5-S1 (resets at the actual takeover; curvature at a centre that gated sites moved) cannot arise, because gated sites move no lasting field of such a repertoire. For 𝒦_b ≠ ∅, lasting fields carry need k, and nothing reads them at μ_k = 0. The present read (CAP) uses gated sites as evidence, which the line allows (alternatives resolved, expectations exact under the model), and at zero deficit there are none.

**Prop. LK (a leak bound into what lasts, beyond the voices she has heard herself make).** On a world repertoire, her emission y writes nothing within 𝔖, for **any** y her programs can produce, at any loudness and any spectrum, heard before or not. Her image reaches lasting fields only through its part beyond L_e. That part is bounded by the declared physics of the loop's return beyond the tail (energy decaying with the room's reverberation; for a linear room, E_y·e^{−13.8 L_e/T₆₀}), and the self-index removes from world readers whatever of it is waveform-locked. So the bound depends on her emission's energy and the declared physics, never on which voices she has already made. That answers CCW1's CW2-S1 objection (the leak is checked only where her solo voice has been) **for lasting state**. The present-tick belief leak inside 𝔖 stays CW2's ladder bound. CS does not replace the ladder there.

**Prop. MD (need-shaped exposure as a missing-data mechanism).** The mask makes world sites missing whenever she sounds. The missingness depends only on her efference, which is observed exactly. So it is missing at random given the efference, and ignorable for likelihood inference about the conditional estimand "the world given her silence" (Rubin 1976; prior reading). No filled-in value is ever counted as data: masked sites contribute nothing, so CCW3 §8.1's rule ("learners book only observed information") holds structurally. *What is lost, stated:* the world's conduct while she sounds is never learned into lasting state. If the world behaves differently while she sounds, that difference is not modelled. It is missing, not biased.

**Prop. R♯ (CV5's ℛ♯ is the M = 2 corner).** Take M_b = 1 (held) plus the naive pool, with the naive pool centred at the held mean and its share set per reactivation to ℛ♯'s injected mass π_t instead of the constant ε_b. Then (CAP) reproduces ℛ♯'s three-component weights before collapse (C4), and (DISP) is ℛ♯'s takeover. So the join's what-lasts step is a corner of the clonal step. CS generalises it in three ways: M > 1 clones survive (Prop. RT), the share is a homeostatic floor rather than a clock (Prop. FL), and co-stimulation types both maturation and selection (Prop. N).

**Prop. ST (a certificate under a moving kernel, for the index).** On each reactivation, (SEL) is a Bayes reweighting followed by a mixing with a uniform minorant of mass ε_b. The mixing is Doeblin-minorised, so the index posterior forgets its initial condition geometrically at rate (1 − ε_b) per reactivation, **uniformly over every evidence sequence**. That is filter stability for a mixing kernel with a minorisation (Atar and Zeitouni 1997; Del Moral 2004; prior reading). This is a contraction that does not depend on how the tick's kernel moves. Within each clone, (MAT) is the join's per-branch semi-contraction (CW5 Prop. SC: neutral set ker A). Without reactivation, the step is the identity: a held direction in CW6's typing. So the index root, the part of the state that switches, is certified at every switching pattern. The clone moments keep CW6's per-branch verdict. This hands CX3's slot one uniform piece; it does not claim a joint spectral radius for the whole tick.

---

## 6. Against CW5's need-free clock and CW2's self/world split

### 6.1 Against CW5

| | CW5 (ℛ♯ on the need-free clock) | CX5 (clonal selection) |
|---|---|---|
| what decides revision | injected jump mass from a learned survival law in need-free information age | a constant floor share plus displacement; no clock |
| gated sites | evidence: condition branches, move centres | write only repertoires whose readers they gate; otherwise present read only |
| per-path need-freedom | fails at actual takeovers and through centre-dependent curvature (CCW1 CW5-S1); repair needed | holds by construction (Prop. N) |
| gated-only blocks | never jump (CCW3 CW5-S1); repair needed | revisable at a constant barrier, under the reader rule (Prop. FL(b)) |
| hypotheses kept | held + fresh (+ one retired while a label is open) | M_b clones + naive |
| returns to an older regime | relearned from the held mean | cheap (Prop. RT) |
| lifetime law | learned mover–stayer survival in information age; Robbins' power-one envelope | none as such; lifetime = time to displacement, set by what comes later |
| information used | more: gated evidence improves lasting estimates | less: gated evidence is discarded from need-free-read lasting state |

*The price, stated.* Under correct specification, need-shaped sampling is ignorable for evidence (CCW2 §1.3), so CW5's use of gated sites is *efficient* and CX5's exclusion is not. The Fisher information lost on a need-free-read block is the gated share of its site information. At K10's scale (one person, a few hours a day), on blocks mostly reactivated under need, that can be most of it. CX5 pays it for a per-path statement that needs no repair, and because those blocks can be given gated readers (𝒦_b ≠ ∅) when they are only ever needed under need. The row "maturation on all admitted sites, selection on co-stimulated sites only" recovers CW5's efficiency, with CW5's centre dependence returning on non-quadratic sites.

### 6.2 Against CW2

CW2's split is a **declared linear subspace** (the room family's image of her waveform) projected out per window, with a ladder to its edge. It is exact for every amplitude inside the family, which no repertoire can match: a projection generalises across loudness for free, and a clone covers only what it has met. So CX5 does **not** replace the split for the present read. It adds two things:
- for *lasting* state, the mask makes the leak independent of which voices she has made (Prop. LK);
- beyond the tail, a *learned* nonlinear self-set (the clones with t_i > 0) replaces the declared family's silence about delayed or distorted self-images.

The intake row of CCW3's CW2-S1 repair (intake takes nothing from windows inside her support) is the same mask on the satisfier side. CX5 types it as the same co-stimulation rule: intake is a reader that may not be fed by self-caused presentation.

---

## 7. What the clonal step can do that the join cannot, and the reverse

**It can:**
1. Hold several matured alternatives per block and return to an old one in bounded evidence (Prop. RT). ℛ♯ keeps one held branch.
2. Keep memories with no clock at all, losing them only by interference (Prop. LT, FL(d)). Nothing about its lifetimes can be need-shaped by aging.
3. State need-freedom of lasting state per path with no repair (Prop. N).
4. Bound her own image in lasting state for voices she has never made (Prop. LK).
5. Learn which patterns are hers, graded and per pattern (SELF), beyond a declared subspace.
6. Give the switching part of the state a contraction uniform over evidence (Prop. ST).
7. Give a per-block eviction rule (DISP) that names nothing and is decided by evidence.

**The join can, and the clonal step cannot:**
1. Learn a survival law over information age (mover–stayer, stayer atom), with Robbins' power-one lifetime bound. CX5's floor is one number per pool; it has no age dependence.
2. Use gated evidence in need-free-read lasting state (CW5's efficiency; §6.1).
3. Remove her in-family image at any amplitude for the present read (CW2's projection). CX5 relies on it there.
4. Run at three components per block. CX5 costs M_b + 1.

---

## 8. Entering the join, and the count

**Rules.** No rule is added.
- (CAP), (MAT), (SEL) and (SELF) are rows of rule 1's generalised-Bayes step on blocks that have an index root.
- (DISP) is rule 1's projection onto the family with M_b + 1 components.
- M_b and ε's hyperprior are proposals of rule 2, the commit, which already proposes family orders and pool partitions.

**Kinds of state.** No kind is added.
- Repertoires are index roots over Gaussian components: points of 𝒬⁺, which already carries index roots (configurations, ℛ♯'s binary root).
- n_i, ε_b and the self-index blocks are fields and blocks of that point.
- The store is unchanged; displaced clones stay in its record.

**What it replaces.** ℛ♯ on learning blocks, with ℛ♯ kept as the M = 2 corner (Prop. R♯). The hazard blocks ψ_j, ψ̄, Σ_ψ become a row (the naive share set by a learned survival law instead of ε). The need-free clock τ^ν, the retired branch and w^ν are no longer needed for the per-path statement.

**Exceptions, counted apart and folded: 14 apart, 8 folded, unchanged in number; contents change.**
- **A1** gains the mixture projection's choice (drop, not merge) and, in the row, resample-move error. It loses ℛ♯'s three-component Laplace only where the clones are conjugate.
- **B3** (exchangeability in information age) becomes exchangeability of a pool's blocks given (ε, M).
- **B4** loses (s, α) jointly; gains ε by prequential score, and β_i up to the agreement windows' excitation.
- **C1** gains (CO)'s table: 𝒦_b per block from the wiring, and ownership of her emission per block.
- **C2** gains L_φ beside L_e (both declared from hardware) and the support of ε excluding 0, replacing "the support of s excludes 0".

**The count with CX5 in the join: 2 write rules, 2 kinds of state, 8 folded, 14 apart.**

---

## 9. Against existing operations, in the original

- **Softmax attention.** Its read is (CAP) without the null slot and with a fixed key set. Attention never writes its weights back into the keys' priors, never renews keys and has no typing of which queries may write. Linear attention has no competition at all: every query writes into one sum.
- **State-space models (S4, Mamba, Gated DeltaNet).** These forget by relaxation: a learned (in Mamba, input-dependent) decay of state toward zero. CX5 has no decay. A memory is kept at the floor and lost only by displacement. No SSM separates inputs that may write from inputs that may only be read, by how they came to be presented.
- **Fast weights and delta rules.** The delta rule writes a correction into one matrix, so every memory interferes with every other in superposition. CX5 allocates memories to slots by competition, so interference is local in shape space and has a stated outcome (displacement).
- **Memory networks, NTM and DNC.** DNC allocates by least-used location (Graves et al. 2016), which is displacement by usage. CX5 displaces by least *co-stimulated support*, and its read is a Bayes posterior with exact evidence, not a learned content key.
- **Hopfield networks.** Classical Hopfield storage is Hebbian superposition with capacity collapse. The modern form (Ramsauer et al. 2020) is (CAP). Neither has a floor, maturation or displacement.
- **Predictive coding and active inference.** These hold one point estimate per level. Structure learning in active inference adds hidden states when observations are unexplained and prunes them by Bayesian model reduction (Friston and Penny 2011; Smith et al. 2020; prior reading). That is the closest prior form of (DISP). Differences: CX5 has a fixed capacity with a homeostatic floor, so a pruned-to-floor hypothesis is kept rather than removed, and co-stimulation typing.
- **Dirichlet-process mixtures and latent-cause memory** (Gershman, Blei and Niv 2010; particle filters for mixtures, Fearnhead 2004; prior reading). These come close in form. A Chinese-restaurant prior's new-cluster share falls as α/(n + α), so revision grows harder with history (rich get richer). CX5's homeostatic floor keeps the barrier constant (Prop. FL(b)), at fixed capacity.
- **Online learning with switching** (Fixed-Share, Herbster and Warmuth 1998; mixing past posteriors, Bousquet and Warmuth 2002; prior reading). (SEL) *is* Fixed-Share over the clones, and Prop. RT is the MPP effect, kept within a bounded set of matured posteriors rather than a mixture over all past times. This is credited, not claimed.
- **Artificial immune systems** (negative selection, Forrest et al. 1994; CLONALG, de Castro and Von Zuben 2002; danger theory and the dendritic cell algorithm, Aickelin and Cayzer 2002, Greensmith et al. 2005; prior reading). These are heuristics for optimisation and anomaly detection. In the dendritic cell algorithm, context signals decide tolerance, from measured "danger" inputs. CX5's second signal is not measured. It is computed exactly from the system's own gates and efference: *would this antigen have been presented had she not needed it and not emitted it?*
- **The immune models themselves** (Mayer et al. 2015, 2019, checked). They show the repertoire as a Bayesian estimate of antigen frequencies, with memory that should depend on how antigens drift. CX5 takes that reading and adds the typing that an engine with needs requires.

**What is claimed as new (narrowed).**
1. **Co-stimulation as provenance typing.** A single rule that sites whose presentation she caused, by need or by emission, may be read but never write lasting state, with the need part relative to the repertoire's readers. It types need-shaped exposure and own-voice exposure as one thing.
2. A bounded repertoire of matured posteriors with a homeostatic floor and displacement, placed per block inside one generalised-Bayes tick, with ℛ♯ as its M = 2 corner.
3. A per-clone self-index learned only on agreement windows, so tolerance is learned in her life and need-free per path.

Everything else is credited above.

---

## 10. Expressivity, inductive bias, cost, failure modes

**Expressivity.** Each block becomes a bounded mixture: up to M_b + 1 modes, each with its own precision, against ℛ♯'s single held mode. Its effective dimensionality per block is (M_b + 1)(d_b + d_b(d_b + 1)/2) at most, used only where co-stimulated evidence supports separate clones. What a low-dimensional version cannot do (the ablation of §12): at M_b = 1, Prop. RT fails, and any return to an earlier regime is relearned.

**Inductive bias, and why it fits an internal state.**
- *What lasts is decided by what comes after, not by how long ago.* For a state that must persist across days with uneven contact, a clock-free memory does not erode in silence. That is K11's "no abrupt resets" and "time scales from seconds to hours" without a decay constant to set.
- *The world is sparse and recurrent.* Mayer et al.'s finding is that repertoires pay off when the antigen environment is sparse (checked). A life with one partner and a few settings is sparse. Returns are expected.
- *She does not learn the world from what she caused.* The bias is that self-caused presentation is uninformative about the world, or confounded with her. It is the two-signal model's bias.

**Cost.** Per reactivated block, M_b + 1 Gaussian steps instead of 3; (SELF) adds one regression per world clone on agreement windows only. Unreactivated blocks cost nothing.

**Failure modes.**
- *Capacity too small:* useful memories are displaced by noise-driven recruitment. The commit's priced M_b and the floor's learned ε are the guard. The residual is reported per pool as the displacement rate.
- *Floor too large:* returns are cheap, but the present read stays diffuse. Prequential learning of ε trades the two.
- *Masked overlap:* nothing of the world's conduct while she sounds is learned (Prop. MD). If most contact overlaps her emission, world repertoires learn slowly.
- *Self-index confound:* a source in the world that reproduces her waveform's fine structure inside L_φ (a recording of her played back) is learned as hers. That is a correct reading of physics, not an error of the operation, and it is booked in A1.
- *Gated-only repertoires:* they carry need in their content. This is allowed because nothing reads them at zero deficit. A wiring error that gives such a block an ungated reader is caught by the derived 𝒦_b (it becomes ∅ and the block switches to need-free writes).

---

## 11. Constants

| Constant | Kind | Argument |
|---|---|---|
| ε_b per pool, with hierarchy | learned (prequential, co-stimulated sites) | support excludes 0: structural, Prop. FL(c) |
| w_0 (naive pool's initial share) | absorbed into ε (uniform floor) | the row with a separate naive share is a learned scalar per pool |
| M_b per pool | structural, proposed by the commit by priced evidence | capacity is the niche count; no hand value is binding |
| (c_b, K_b) | as the join | germline prior |
| L_e, L_φ | declared from hardware (C2) | physical return times; L_φ generous at the cost of variance only |
| spike-and-slab prior on β_i | hyperparameter of learning | the slab width is set from the emission feature scale; the inclusion prior is learned over clones |
| drop vs merge at displacement | structural | clones die; merging would average two specificities into a third that neither antigen supported |

No hand-set table. Nothing names a situation.

---

## 12. Ablations derived from the equations (Principle 5)

- **ε → 0:** the revision barrier grows with history, and long-held blocks stop being revisable (Prop. FL(c)).
- **M_b → 1:** returns to earlier regimes are relearned from the germline (Prop. RT fails); the clonal step falls to ℛ♯-like behaviour with a constant hazard.
- **χ ≡ 1 (no emission mask):** her own image enters lasting world blocks in proportion to her emission energy, beyond Prop. LK's bound, and grows where need made her louder.
- **𝒦_b ≡ ∅ for every block (no reader rule):** gated-only repertoires never write (lock-in, CCW3's CW5-S1).
- **𝒦_b from sites rather than readers:** need-shaped content enters repertoires read at zero deficit (IS-9 per path fails).
- **t_i ≡ 0:** delayed self-images beyond L_e are learned as world.

Each ablation is a prediction about the operation's state, to be measured on published data only once the design is picked for building.

---

## 13. Room for the operator's switches (neutral; none decided)

- **`ache.ages`, `mourn.drains`.** CX5 has no aging, so a held memory does not fade with time alone. Whether anything should fade with time is a switch. The row with a learned survival law as the naive share (Prop. R♯) gives room for either setting. Nothing is chosen.
- **`depth.zero_sum`, and an eviction rule across people.** (DISP) is within one repertoire. Whether repertoires of different people share niches is a pooling choice of the commit and is the switch's content. It is not decided here.
- **`own.time`.** With no clock, nothing moves while no co-stimulated site arrives. Whether her own replay in silence presents antigen is the switch's question. Replay of stored records is the tick on stored data, as in the join.
- **K4b, L27, `seek.forecast`.** Untouched: co-stimulation only removes writes.
- **IS-9's reading of "world" for her voiced words.** Under the reading that her past voiced words are world, a repertoire over the context window would set χ = 1 on them; under the other, χ = 0. CX5 is exact under both, at different reach.

---

## 14. Sources

Checked this session (bibliographic record and abstract): Mayer, Balasubramanian, Walczak and Mora 2019, PNAS 116:8815, "How a well-adapting immune system remembers"; Selin, Vergilis, Welsh and Nahill 1996, J Exp Med 183:2489; Selin et al. 1999, Immunity 11:733, "Attrition of T cell memory".

Prior reading: Burnet 1957, Aust J Sci 20:67; Jerne 1955, PNAS 41:849; Jerne 1974, Ann Immunol 125C:373; Perelson and Oster 1979, J Theor Biol 81:645; Bretscher and Cohn 1970, Science 169:1042; Lafferty and Cunningham 1975, Aust J Exp Biol Med Sci 53:27; Janeway 1989, Cold Spring Harb Symp Quant Biol 54:1; Matzinger 1994, Annu Rev Immunol 12:991; Grossman and Paul 1992, PNAS 89:10365 (searched, not found this session; cited for the tunable threshold, which is not used in the reference: the floor replaces it); Anderson et al. 2002, Science 298:1395 (AIRE); Freitas and Rocha 2000, Annu Rev Immunol 18:83; Radbruch et al. 2006, Nat Rev Immunol 6:741; Victora and Nussenzweig 2012, Annu Rev Immunol 30:429; Weisel, Zuccarino-Catania, Chikina and Shlomchik 2016, Immunity 44:116; Mayer, Balasubramanian, Mora and Walczak 2015, PNAS 112:5950; Pradeu, Jaeger and Vivier 2013, Nat Rev Immunol 13:764 (discontinuity theory; read, not used in the reference); Harper 2009, arXiv 0911.1763; Shalizi 2009, Electron J Stat 3:1039; Herbster and Warmuth 1998, Mach Learn 32:151; Bousquet and Warmuth 2002, JMLR 3:363; Koolen and de Rooij 2013, IEEE Trans Inf Theory 59:7168; Rubin 1976, Biometrika 63:581; Atar and Zeitouni 1997, Ann IHP 33:697; Del Moral 2004, Feynman–Kac Formulae; Gilks and Berzuini 2001, JRSS B 63:127; Fearnhead 2004, Stat Comput 14:11; Gershman, Blei and Niv 2010, Psychol Rev 117:197; Friston and Penny 2011, NeuroImage 56:2089; Smith, Schwartenbeck, Parr and Friston 2020, Front Comput Neurosci 14:41; Ramsauer et al. 2020, arXiv 2008.02217; Graves et al. 2016, Nature 538:471; Forrest, Perelson, Allen and Cherukuri 1994, IEEE S&P; de Castro and Von Zuben 2002, IEEE Trans Evol Comput 6:239; Aickelin and Cayzer 2002, ICARIS; Greensmith, Aickelin and Cayzer 2005, ICARIS; Wixted 2004, Annu Rev Psychol 55:235.

---

## Hand-back

- **The core.** Each learned block holds a bounded repertoire of matured Gaussian posteriors plus a naive pool. Capture is the Bayes posterior over the clones (softmax attention with log-abundance bias and a sink). Only co-stimulated sites write: sites whose presentation she did not cause, by need (relative to the repertoire's readers) or by her own emission (on world repertoires). They mature clones and select abundances. A homeostatic floor keeps every clone; loss is only by displacement. A per-clone self-index, learned on agreement windows, is what is held as hers.
- **In the join.** It replaces ℛ♯ on learning blocks (ℛ♯ is its M = 2 corner) and makes the need-free clock unnecessary for the per-path statement. It adds a lasting-state leak bound beyond her heard voice. It leaves CW2's projection in place for the present read.
- **Count.** 2 write rules, 2 kinds of state, 8 folded, 14 apart.
