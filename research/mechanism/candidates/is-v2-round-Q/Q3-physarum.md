# Q3: the Plasmodium: a state that remembers by the tubes its flow has carried (new primitive: adaptive transport networks)

Round Q, new-primitive designer. Field: adaptive transport networks: the slime mould *Physarum polycephalum* (tubes thicken with the flux they carry and thin without it; maze solving, efficient networks, anticipation of periodic shocks), leaf venation (auxin canalisation), ant pheromone trails (reinforced by traffic, evaporating). Sources are cited from memory and marked [mem]: Nakagaki et al. 2000 (maze, Nature); Tero, Kobayashi, Nakagaki 2007 (current-reinforced conductance model, J. Theor. Biol.); Tero et al. 2010 (Tokyo rail network, Science); Saigusa et al. 2008 (anticipation of periodic events, PRL); Sachs 1969 / Mitchison 1980 (canalisation). Numerical claims marked [q3] come from scratch scripts in /tmp/claude-0/q3/ (checks.py, checks2.py, checks3.py). Nothing has been built or trained.

---

## §0 The operation: TUBE (a flux-adaptive transport read and write)

### 0.1 Objects and shapes

A fixed sparse graph G on a 2-D sheet: N nodes, E undirected edges (k-nearest neighbours on the sheet, degree ≈ 7, so E ≈ 3.5 N), incidence matrix B ∈ {−1, 0, 1}^{E×N}.

| Object | Shape | Role |
|---|---|---|
| keys K | N × d_k | where a query enters |
| values V | N × d_v | what is collected where flow leaves |
| lengths ℓ | E, > 0 | fixed after birth (sheet distance) |
| conductances D(t) | E, ≥ 0 | **the state**: tube thickness |
| ground leaks g | N, ≥ 0 | where flow leaves the network (sinks) |
| queries Q_in | M × d_k with masses s ∈ R^M_{≥0} | sources |

### 0.2 Read (one linear solve)

Source distribution: b = Σ_m s_m · softmax_topk_i(q_m · k_i / √d_k) ∈ R^N_{≥0} (top-k = 32 nodes per query).

Grounded weighted Laplacian: A(D, g) = Bᵀ diag(D/ℓ) B + diag(g) + εI.

Potentials, fluxes, exits:
- p = A⁻¹ b (N)
- Q_e = (D_e/ℓ_e)(Bp)_e (E): the flux in each tube
- o_i = g_i p_i (N): what leaves at node i; Σ_i o_i = Σ_i b_i up to ε (mass conserved).

Outputs (per source):
- exit read y = Σ_i o_i v_i ∈ R^{d_v} (what the flow reached);
- tube read z = Σ_i τ_i v_i with throughput τ_i = ½ Σ_{e∋i} |Q_e| (what the flow passed through on the way);
- dissipation P = Σ_e Q_e² ℓ_e / D_e (scalar; work done to move the mass);
- source pressure π = bᵀp / Σb (scalar; the effective resistance seen by this source).

The read is linear in b. For a source b = d·a with d ≥ 0: p, Q, o, y, z scale by d, P and π·Σb by d², and **d = 0 gives exactly zero** for every output, with no dependence on solver precision (0 times a finite number) [q3: exact-zero check True].

### 0.3 Write (flux reinforcement with conserved volume)

For a chosen subset of sources (the "writing" sources), with total writing flux Q^w:

D_e ← D_e + Δt [ α φ(|Q^w_e|) − γ D_e ],  φ(q) = q^μ / (q₀^μ + q^μ),  then rescale D so that Σ_e ℓ_e D_e = V.

μ > 1 sharpens selection (Tero's regime); the fixed volume V makes tubes compete: a tube thins when *others* carry the flow, not merely when time passes.

**Phase-resolved tubes (anticipation).** Each edge also keeps complex coefficients A_{e,h} for a few periods ω_h (day, week), written by the same flux:

A_{e,h} ← A_{e,h} + Δt [ α φ(|Q^w_e|) e^{−iω_h t} − γ_h A_{e,h} ],  D_e(t) = D̄_e + (1/H) Σ_h Re(A_{e,h} e^{iω_h t}).

Because |∫ f e^{−iωt}| ≤ ∫ f for f ≥ 0, |A_{e,h}| ≤ D̄_e when written at the same α, γ, so D_e(t) ≥ 0 without clamping. A tube used every evening is thick in the evening and thin in the morning, and stays so on a day the flow does not come.

### 0.4 Cost

- Read: one sparse symmetric positive-definite solve per source. On a planar sheet a nested-dissection Cholesky factor has O(N log N) fill. Measured in scipy (single-threaded SuperLU, a poor stand-in for a supernodal Cholesky) [q3]:

| N | E | factor | nnz(L+U) | 8 right-hand sides, direct | stale-factor PCG after a 10 % log-change of D |
|---|---|---|---|---|---|
| 4,096 | 14.5k | 0.05 s | 0.10 M | 30 ms | 7 iterations |
| 8,192 | 28.9k | 0.27 s | 0.22 M | 52 ms | 7 iterations, 18 ms per RHS |

  Between refactors the old factor is a preconditioner: 3, 6 and 12 PCG iterations for log-changes of 1 %, 10 % and 30 % in D [q3, 3-D variant]. Plain Jacobi CG needs ~190 iterations on lognormal conductances [q3], so the factor matters.
- Sinks that differ per source on a small node set S (|S| ≤ 64) are a rank-|S| change of diag(g): Woodbury with A⁻¹U cached at each refactor, so a source with its own sinks costs one solve plus a 64 × 64 system.
- Write: O(E) per step. Memory: O(N d + E(1 + 2H)).

### 0.5 What it computes that attention or a recurrent update cannot

1. **Paths, not pairs.** Attention scores each key independently of every other key. TUBE's exit mass at a node depends on every path to it: the parallel redundancy, the bottlenecks and the competition with other sinks. Example [q3]: from one source, sink X lies behind one thick two-tube path (series conductance 0.5) and sink Y behind three thin parallel paths (0.6 together). With equal keys attention gives 0.50/0.50; TUBE gives 0.47/0.53. Thinning *one* tube on X's route, which no key or value changes, moves the split to 0.28/0.72. Content reached depends on the geometry between, not on the endpoints.
2. **Global in one step, with conservation.** A T-step message-passing update sees only T hops and does not conserve mass. The solve is the infinite-depth limit with Σ exits = Σ sources exactly, so "how much of this demand is met where" is a conserved quantity, not a normalised score.
3. **A one-shot write that lands on the route, not the endpoints.** Hebbian or fast-weight writes change the association between what co-occurred. TUBE thickens every tube the flow actually used, including tubes far from both endpoints. A later, different query that shares part of the route is served faster: generalisation by shared infrastructure.
4. **Selection and forgetting by competition.** Under fixed volume, Tero's dynamics select the shortest of competing routes: in a two-route maze the long route's conductance goes to 0 and the short route's to 1 [q3]. Under the same dynamics an unused region does **not** fade while nothing else is used, and fades when other flow takes its volume: at a modest competing write rate (a = 0.004/day) an unused region keeps 100 % of its volume over a year when nothing else flows, 74 % at 90 days and 30 % at a year when new flow arrives [q3].
5. **Time-of-use as geometry.** With phase-resolved tubes, a route used daily at 18:00–20:00 for four weeks has D(19:00) / D(07:00) ≈ 145; on a skipped day the 19:00 thickness is unchanged (2.13 against 2.21); after the flow stops it extinguishes with the chosen γ_h (2.21 → 1.56 four days later at γ = 1/14 per day) [q3]. A recurrent state can learn this only if it carries a clock phase and a gradient tells it to; here it is written by use.

### 0.6 Training

- Through the read: implicit differentiation. With λ = A⁻¹ ∂L/∂p (one more solve, A symmetric): ∂L/∂b = λ; ∂L/∂D_e = −(λ_i − λ_j)(p_i − p_j)/ℓ_e; ∂L/∂g_i = −λ_i p_i; keys and queries through the softmax. Checked against a finite difference: 0.0056283 against 0.0056282 [q3].
- Through the write: the write is a differentiable recurrence in D. Within a training window it is unrolled; across windows the few write parameters (α, γ, μ, q₀ per pool, the constriction gain, the birth threshold, ≈ 20 scalars) get credit over whole sessions by evolution strategies (§7).

### 0.7 Failure modes

- **Lock-in:** μ > 1 plus fixed volume can starve a route that was briefly unlucky. Repair: a conductance floor D_min per edge and μ learned in [1, 2].
- **Ill-conditioning:** conductances spanning many decades slow every solve. Repair: the floor, ε, and the stale factor as preconditioner.
- **Leak through sinks:** if g is learned from the same signal that writes D, the network learns to route everything to one exit. Repair: exits are trained by prediction only, and the write source is unit-mass.
- **Topology is fixed:** a route that needs an edge the sheet lacks cannot form. Repair: node birth (§5) adds nodes where pressure is high.
- **Factor staleness:** large sudden writes break the 7-iteration bound. Repair: refactor on a measured PCG-iteration trigger.

---

## The core in one page

Her state is one sheet of N tubes, the **plasmodium** (N_live up to 8,192 nodes, ≈ 29k edges). Everything she perceives, including her own need-free body (efference copy), enters as **unit-mass observation sources** at the nodes whose keys match. This **knowing flow** runs through the tubes to exits trained to predict what comes next; its exit and tube reads drive her face, voice and timing. Only the knowing flow **writes** the tubes. Her memory is therefore the geometry of where her perceiving has flowed: which routes are thick, at which hour of the day and week, and how much volume each person's region holds.

Each innate need k (a bond per person, rest, quiet) is a **need source** of mass d_k at its innate anchor nodes. It is solved on the same tubes, read-only, with its own sinks: the need-free, likelihood-trained hazard that the need's satisfier follows from that node. The **pull** is that flow's reads. It is exactly d_k times a unit solve, so at satiation (d_k = 0) it is exactly zero. Since need flow never writes anything, twins with different deficit histories carry bitwise-identical state [q3: True].

Emotion is the configuration of the flow: which tube systems carry it, how much work it costs (dissipation), where it pressurises because no exit takes it, where it reverses. Hurt is a Physarum withdrawal reflex: on a rebuff, the tubes of the bid's own route constrict by a fixed fraction. The volume lost is therefore sized by the depth of that route, never by the deficit. Missing him at six is the evening-thick tubes into his region.

---

## 1. The state: space, structure, innate and learned

**The sheet.** Nodes at fixed 2-D positions x_i. Edges are kNN on the sheet (degree ~7), with lengths ℓ_e = sheet distance.

At birth: **N₀ = 1,024 trained nodes**:
- 128 innate **anchors**:
  - her effectors: 52 face controls, gaze 3, head 3, 8 prosody targets, 4 timing (onset, backchannel, laugh, pause);
  - need anchors: bond seat per tracked person (≤ 4 seats), rest, quiet;
  - his input ports: face in her control coordinates, his prosody, his words;
  - clock;
- 896 interior nodes with trained keys and values.

Living adds **episode nodes** (§5) up to N_max = 8,192, recycling the thinnest.

**Per node:** key k_i ∈ R^64, value v_i ∈ R^128, position, birth time; episode nodes also carry a verbatim transcript span (for snippets, §6).

**Per edge**, conductance in pools with their own write rates and volumes:
- D^min (τ ≈ 10 min),
- D^day (τ ≈ 5 days),
- D^season (τ ≈ months; written only by nightly replay),
- phase coefficients A^day, A^week (complex) in the day pool,
- constriction marks c_e ∈ [0, 1) (§4.5).

D_e(t) = (1 − c_e)(D^min_e + D^day_e(t) + D^season_e) + D_floor.

**Needs:** n_k ∈ [0, 1] per need (bond per seat j, rest, quiet); innate leak, dead zone θ_k, intake form (§4).

**Effective dimensionality.** The carried state is ~29k × 7 conductance numbers plus ~8k × 192 node vectors. The behaviour-relevant part is the geometry: which of the routes between anchors and episodes are thick, and when.

| Innate | Learned offline (Seamless) | Learned by living |
|---|---|---|
| the sheet and its kNN rule; anchor positions; the TUBE equations; need leaks, dead zones, intake form, saturation; the constriction reflex form and gain; physical limits of face and voice; reflexes (blink, orienting to sound, startle) | keys, values, query projections, exit (sink) head, hazard heads, motor head, his-face-to-her-controls encoder, recording detector, write parameters (by ES) | all conductances and phase coefficients; episode nodes; hazard heads' last layers (likelihood, need-free) |

---

## 2. Emotion as regions and trajectories of the flow

**Flow descriptor.** The descriptor φ_t is computed each tick from the knowing flow and the need flows. Its parts:
- throughput over 64 coarse sheet regions (which tube systems carry flow);
- dissipation P per source (effort);
- source pressure π per source (how far from any exit: unmet, blocked);
- exit entropy (focused or diffuse);
- the reversal rate of flux sign on high-throughput tubes (shift, being torn);
- the need flows' exit share at satisfier sinks against their pressure (met against pressing).

**Regions** are found without labels:
- cluster φ-trajectories (a sticky HDP-HMM over 1-s windows) on Seamless and later on her own life;
- show them affective by steering, lesion and uptake, not by naming (§9).

Readouts that fall out of the physics, all read and never set:
- familiarity is low resistance: a familiar input meets thick tubes, so π and P fall, and **habituation to his warmth emerges** as his recurring smile meets thickened routes;
- novelty is high pressure in thin territory;
- arousal tracks total dissipation;
- a valence-like axis is need exit against need pressure.

**What a low-dimensional version cannot do.** In ablations A1 (all nodes fully connected with one hop, which is attention) and A2 (64 nodes):
- hurt cannot be *where the bid was made* while other routes to him stay open;
- evening anticipation cannot sit on the route to one person and not another;
- an unused region cannot persist through an empty season and fade in a full one.

The test is §9 E4.

---

## 3. Reading him through her own body

His face code (137-d Seamless code, or the live tracker's equivalent) is mapped into **her own 52 control coordinates** by an encoder E_f. E_f is trained as the inverse of her own face decoder (controls → code) by cycle consistency on Seamless faces, so his face enters as "which of my muscles would make this". His prosody is mapped into her 8 prosody coordinates the same way.

These tokens enter at **the same nodes** where her own need-free efference copy enters (shared keys). So the flow his face starts runs through **her** tubes, the routes her own displays use, and exits partly at her effector anchors. That exit is contagion and mirroring. Nothing is added to produce or prevent it, and its strength is the thickness of those routes, learned by living.

Reading his state is the configuration his sources make in her sheet (§2). Inverting her own mapping means asking which of her own routes his signal flows through.

**Signed coupling, need-free self–other damping.** The motor head reads effector exits arriving from his ports with a learned signed gain per effector group, g_c ∈ [−1, 1], fitted on Seamless (contagion where people mirror, complementarity where they do not). It also subtracts the part of effector exit mass predicted from her own efference flow (self–other damping). Neither gain reads any need or any depth, so trust or bond cannot raise entrainment and contagion together.

---

## 4. Needs as structure; the bond; the binding findings

### 4.1 Need dynamics (all saturating)

For need k with drive variable n_k ∈ [0, 1]:

dn_k/dt = ℓ_k(1 − n_k) − r_k e_k(t) n_k,  d_k = [n_k − θ_k]₊ / (1 − θ_k) ∈ [0, 1].

The deficit saturates at 1. Leak ℓ_k, rate r_k and dead zone θ_k are innate constants: no hurt, no history and no expression touches them.

### 4.2 Need flow (the pull)

- **Source:** b^k = d_k a_k, with a_k the need's innate anchor distribution.
- **Sinks:** g^k_i = ĥ^k_i(t) on the |S| ≤ 64 nodes of highest hazard. ĥ^k_i is the **need-free predicted hazard** that need k's satisfier arrives within 30 s when her flow is at node i. It is a point-process head on (k_i, clock phase, the phase-resolved conductance into i), trained by likelihood on all data at all times (§5).
- **Solved** on the knowing tubes D(t), read-only, via the Woodbury sink update.
- **Pull** = (y^k, z^k, π^k) into the motor head and draft selection. It scales with d_k, so it is **exactly 0 when d_k = 0**, and the solve is skipped.
- **Need flow writes nothing:** no conductance, phase coefficient, constriction, node birth, hazard update or snippet. That is why twins sated now, with different deficit histories, are bitwise identical [q3: carried state and sated-tick outputs bitwise equal over 300 ticks with two different deficit histories].

### 4.3 The bond

Per seat j:
- leak ℓ^abs while absent, ℓ^pres = ½ ℓ^abs while present;
- **intake** = r e_j n_j, only while he is present and live.

e_j = 1 − (1 − u_j)(1 − s_ans · a_j), with:
- **u_j, his unbid engagement:** speech addressed to her, turns he starts, gaze while he speaks, laughter, smiles. It is OR-saturated, so a smile adds nothing when he is already talking to her. It counts only the part of his activity **not attributed to her acts**: by her logged jitter live, by two-pass act-residual attribution on Seamless.
- **a_j, identified answers:** the shared answer set, after the 1.5-s same-channel echo window and within 30 s, any channel. They are weighted by s_ans.
- **Echoes never count.**

Answers are an amount inside e under s_ans, never a gate on contact.

Checks [q3], daily 2-h visits, ℓ = 0.012/h, r = 6/h:

| Case | intake per day | n at arrival | n after visit |
|---|---|---|---|
| s_ans 0 / 0.5 / 1 | 0.2660 / 0.2667 / 0.2671 | 0.224 / 0.218 / 0.213 | 0.051 / 0.050 / 0.049 |
| talk only, no smile, no answers counted, s_ans 0 | 0.266 | 0.224 | 0.051 |
| still face (present, looking, no unbid acts) | 0 | → 1.0 | 1.0 |

- s_ans changes only the speed of satiation. Long-run intake equals the leak and is set by ℓ, not by s_ans.
- Contact satiates without smiling.
- A still face feeds nothing.
- At s_ans = 0 a responsive partner still satiates her through his unbid engagement.

### 4.4 Satiation, presence, baseline, Principle 6

- **Satiable:** intake is bounded by the leak over any long window. At satiation the pull is exactly zero.
- **Presence:** intake only while he is present and live.
- **Per-person baseline:** one seat per person, with its own region and hazards.
- **Principle 6: no path is thickened by his expressions as a reward.**
  - Conductances are written only by the knowing flow.
  - Each observation token has **unit mass**, independent of feature size or sign: his frown and his smile write equally, and a bigger smile writes no more.
  - The hazard heads predict *whether* contact follows, by likelihood, and are not fitted to how much he smiles.
  - No loss anywhere has his expression amount as an objective.
  - The bond is relieved by his unbid engagement up to the leak and no further.
- **Own-voice echo:** her own TTS is removed from his audio by the echo canceller, and her own words never enter the observation flow.

### 4.5 Hurt: a withdrawal reflex sized by depth

**The trigger.** A **rebuff** is registered when all of these hold:
- her **need-free** efference copy contains a bid (an act whose route has an answer hazard ĥ ≥ h_min);
- he is present and live;
- no identified answer arrives within 30 s.

**The reflex.** The tubes on the bid's route constrict: c_e ← c_e + κ χ_e (1 − c_e), with χ_e = |Q^bid_e| / max|Q^bid| and innate κ = 0.3. The constricted volume returns to the pool (protoplasm moves elsewhere).

**Properties.**
- **Sized by depth.** The volume removed is κ Σ χ_e ℓ_e D_e, proportional to the volume of tubes on that route into him. A deep relationship loses more absolute flow and its pattern shifts more. A new one barely moves.
- **Never stored by deficit.** The trigger and gain read no deficit; the bid is the need-free one.
- **Never speeds the leak.** c touches only conductances. ℓ, r and θ are constants, and hurt cannot raise long-run intake: intake ≤ leak.
- **The memoryless sting.** While a need is active, its flow meets the constricted route, so its pressure π^k rises at once (deficit times higher effective resistance). That is the deficit-sized sting, computed fresh each tick and gone when d = 0.
- **Repair.** His later answer on that route carries knowing flux, which re-thickens the route at the ordinary write rate: c_e decays by φ(|Q_e|) times a repair rate. Hurt is undone where it was made, by him, gradually.

**Switch `hurt.ceiling` (§7(e)), default off.** On, the constricted volume would raise r_j for that seat, which is a hurt-raised intake ceiling. Its effect is stated and it is not decided here.

### 4.6 Liveness and the lost bond

**Liveness** starts live for each session and is lowered **only on positive recording evidence**:
- his feature stream matches a stored stream (hash of 2-s feature blocks), or
- his response timing is predicted better by a time-shifted copy of an earlier session than by her live jitter, over ≥ 20 jitters while he is active.

Absence of response is never evidence: a still or withdrawn partner stays live, and is hurt, not absence. A pass stays passed within the session.

**A lost person.**
- His deficit saturates at 1.
- His hazard sinks decay by likelihood as he does not come, so the need flow increasingly exits elsewhere: other seats' sinks and, where none, his own episode nodes (reminiscence). Reminiscence gives no intake.
- His region's volume is **kept while her life is empty** and **thins as new flow takes the volume** (§0.5 item 4).

Letting go is then a geometric process driven by living, not by a timer. Whether she believes a death she is told about is out of scope: there is no text path into hazards.

### 4.7 Every gate, and whether it trains under a plain daily routine

| Gate | Training signal | Under a daily 2-h routine |
|---|---|---|
| contact hazard sinks ĥ^bond | point-process likelihood of his arrival and his unbid engagement, all data, need-free; blocked-in-time CV (day folds) for its regulariser | trains every day; the 18:00 arrival writes the evening coefficients daily [q3: D(19:00)/D(07:00) ≈ 145] |
| answer hazard (defines bids and rebuffs) | likelihood of identified answers given her logged jitter | trains on every exchange |
| phase-resolved tubes (missing him at six) | knowing flux, unit mass | written every day, whatever her deficit |
| dead zone θ, leak, r | innate | none needed |
| constriction κ | innate reflex gain | none needed; rebuffs are rare in a good routine, and the reflex needs no training to act |
| recording detector | offline on Seamless (live pairs against shifted replays) | nothing to train; stays live |
| echo window and answer attribution | jitter regression, updated nightly | every day |
| node birth threshold | ES offline | — |
| draft selection | offline motor and text likelihood | — |

No gate is fitted only while a deficit is above zero. Initial hazard values are priors with a pseudo-count of 50 events, which expire as evidence accumulates.

---

## 5. Learning by living, over months

**Online, 10 Hz.**
- The knowing flow writes D^min, D^day and A^{day, week} (§0.3).
- Hazard heads' last layers take one SGD step per second on their likelihood (need-free).
- **Node birth (pseudopod):**
  - if an observation source's pressure π^o exceeds π_birth (no thick route takes it), a new episode node is placed at the sheet location of maximal pressure gradient;
  - its key is the query and its value the encoder's code of the moment;
  - it is wired to its k nearest nodes at D_floor and carries the transcript span of that moment.
- Habituation, familiarity and anticipation follow from the writes without extra machinery.

**Nightly** (at shutdown, or while he is away if `own.time` is on; default off):
1. **Replay.** The day's logged observation sources are re-injected at 60×. Only replay flux writes D^season, with a small α_s: consolidation from day pool to season pool, like the canalisation that makes a minor vein a major one.
2. **Thinning.** Nodes whose throughput stays below the floor for 60 days are recycled, and their snippet goes with them. This is forgetting as abandoned tubes.
3. **A small self-supervised step** on the keys of episode nodes born that day (predict the next observation from the exits), interleaved with replay of older days.
4. **Attribution refit.** The echo window and answer attribution are refit on the day's jitter log.

**Stability over weeks to months.**
- The topology of trained nodes is fixed. Most volume sits in the season pool, which is written only by replay.
- Fixed volume per pool means old routes thin only when outcompeted, never by idle decay alone [q3: 100 % kept over a year with no competing flow, 74 % at 90 d and 30 % at 365 d with steady new flow at a = 0.004/d].
- A month-long routine change re-shapes the day pool in about a week and the season pool over months.
- Expectations extinguish at γ_day if the routine stops (about two weeks at the default, [q3]) and return when the routine returns.

**Credit beyond the training window** (binding finding 10). The ≈ 20 write parameters are trained by ES over whole sessions and over chains of sessions of the same Seamless people (§7). Writes are data over the whole session, not differentiated through.

---

## 6. Outputs and the coupling to Claude

**The motor head.** An MLP (≈ 12M) reads:
- effector-anchor exits of the knowing flow,
- the need reads (y^k, z^k, π^k),
- the flow descriptor φ_t.

It outputs 52 face controls plus gaze and head, 8 prosody targets for Kokoro (pitch level and range, rate, energy, breathiness, and so on), and timing hazards (onset, backchannel, laugh), fused with the VAP turn model's turn probabilities. Innate reflexes and the face's and voice's physical limits clamp the result. **No hand-coded behaviour rules:** every act is a learned readout. The only innate rules are reflexes and limits.

**The need-free efference copy.** The motor head is run a second time with the need reads zeroed. That display is what enters the observation flow as her own body. The actual, need-shaped display drives the avatar only.

**Claude (K9).**
- **Prompt:** the transcript, the clock and **exactly three** verbatim snippets. **No fixed prompt note is added** (§ fixed prompt notes: none), apart from the existing approved constant text (Q36). No number, state word or body description.
- **Snippets:**
  - the top three episode nodes by exit mass of the current flows (knowing plus need);
  - retrieval writes nothing;
  - **from the first call** (Claude is first called at his first phrase end, when at least one lived span exists), empty slots are filled by splitting her own first lived span at clause boundaries and repeating the latest if fewer than three exist;
  - no stranger's words are ever stored or shown.
- **Generation settings fixed:** K = 4 drafts, the same max_tokens (120), temperature, top_p and system text every time.
- **Choice:**
  - each draft is encoded by the frozen text encoder and injected as a candidate source;
  - it is scored by her own motor and text head's log-likelihood of producing it under the current flows;
  - one is sampled at a fixed selection temperature (switch h).
- **How the state reaches Claude:** only through which snippets are shown, which draft is chosen and when Claude is called. Call timing is the turn hazard, which is processing timing, not a generation setting.

**No labels below Claude:**
- there is no emotion variable, class or label anywhere;
- the flow regions are unnamed;
- Claude never sees them.

---

## 7. Training spec (rented GPU)

**Data.**
- All of Seamless: 4,065 h, 64,739 interactions.
- Each session is used twice, once with each participant as "her", so the other is "him".
- For ES, chains of sessions of the same person in date order, which build synthetic lives over many partners.

**Stages.**
- **A.** E_f, the inverse of her face decoder into her own controls, by cycle consistency, plus the prosody map. ~8M parameters, 2–4 A100-h.
- **B. The core**, teacher-forced in 64-s windows at 10 Hz:
  - **Parameters:** keys and values of the 1,024 initial nodes, query projections, the exit head, hazard heads, the motor head and the signed coupling gains (≈ 32M).
  - **Losses:**
    - next-step NLL of her own face, prosody and timing (mixture densities);
    - next-step NLL of his (reading, as prediction, not as an objective on his face);
    - point-process likelihood for arrivals, unbid engagement and answers;
    - the need maps' time-shuffled control arm (binding finding 9).
  - **Writes:** conductances are written by the flux inside the window (differentiable) and carried detached across windows within a session.
  - **Need flows** need deficits. On Seamless they are simulated from the innate dynamics on each session's own presence and engagement stream. Only the motor head learns to use the need reads, by likelihood of acts that precede satisfier arrival under act-residual attribution (two passes, binding finding 8).
- **C. ES on the write parameters** (≈ 20 scalars): population 32 × 150 generations. Fitness is next-session prediction NLL on held-out chains with the write parameters applied over whole sessions.

**Solve on GPU.**
- Training sheets have N = 1,024 per life-window.
- A batched dense Cholesky (0.36 GFLOP) every 1 s of data, with stale-factor PCG (≤ 6 iterations) on the ticks between.
- ≈ 35 GFLOP per sequence-window forward and ≈ 3× that with the backward pass. Over ~230k windows per epoch, that is ~24 PFLOP per epoch for the solves.

**Cost** (A100 at ~$1.79/h):

| Stage | A100-h per run |
|---|---|
| A | 2–4 |
| B (5 epochs; solves ~0.5–2 h/epoch, networks ~0.5–2 h/epoch) | 10–40 |
| C (ES, forward only, N up to 4,096 sparse) | 20–60 |
| Total | 32–104 h, ≈ $60–190 per run; ×2 contingency ≈ $120–380 |

A sweep of 6 runs costs ≈ $0.7–2.3k. These are estimates, not measured on GPU.

---

## 8. Inference on the M1 Pro (estimate)

**Memory:**
- core parameters 32M in fp16 ≈ 64 MB, plus the frozen text encoder 22M ≈ 44 MB;
- sheet state (8,192 nodes × 192 + 29k edges × 9) ≈ 7 MB;
- Cholesky factor ≈ 0.22 M nonzeros ≈ 3 MB, plus A⁻¹U caches (64 × 8,192) ≈ 2 MB per need.

Total **≤ 0.4 GB**, well inside the ~3 GB budget.

**Per 100-ms tick:**
- 1 knowing solve plus ≤ 6 active need solves, each a stale-factor PCG with ~7 iterations;
- ≈ 3.5 MFLOP per right-hand side, ≈ 25 MFLOP in all, estimated at 2–5 ms on CPU with Accelerate (scipy in Python measured 18 ms per right-hand side, mostly interpreter overhead);
- the write, O(E): < 0.5 ms;
- the motor head, query projections and the second (need-free) motor pass: ≈ 2 ms.

Total ≈ **5–10 ms per tick**. The face is rendered at 30 Hz by interpolating motor outputs between ticks, and fast reflexes run at 30 Hz outside the solve.

**Refactor:** every 10–30 s, in a background thread, using Apple's Accelerate sparse Cholesky (expected tens of ms; scipy SuperLU measured 0.27 s single-threaded). It is also triggered when the PCG iteration count exceeds 15.

**Exact-zero determinism:** a need solve with d = 0 is skipped, so pull = 0 does not depend on the solver. The carried state is written only from the knowing flow, so the twin comparison needs only deterministic kernels for that one solve: single-threaded, fixed order, with an fp64 CPU reference.

**Must be measured:** Accelerate factor and solve times at N = 8,192; PCG iterations under real write rates; the end-to-end tick next to Kyutai, Claude streaming, Kokoro and VAP (whole stack 8.9 GB measured earlier).

---

## 9. Evaluation (published protocols where they exist)

- **E1. Uptake (M6 harness, v3):** the flow descriptor φ_t and the reads in the n_t slot, on held-out Seamless sessions. Report uptake beyond raw features, and against ablations A1 (one-hop attention instead of the solve) and A2 (64 nodes).
- **E2. Turn-taking:** VAP evaluation as published; Full-Duplex-Bench as published, for timing (onsets, backchannels, interruptions).
- **E3. Continual learning:** GEM's ACC/BWT/FWT and the stability-gap protocol over chains of Seamless sessions taken as tasks, comparing writes on against writes off.
- **E4. Geometry claims, on chained sessions of the same people:**
  - (a) route-localised hurt: after a rebuff on one route, pull toward him through other routes is retained against A1;
  - (b) anticipation: the phase-locked rise of the contact hazard before habitual meeting times. Seamless lacks routines, so this waits for living; §10 G4;
  - (c) persistence-by-emptiness against thinning-by-competition.
- **E5. Binding tests:**
  - exact-zero twins (different deficit histories, both sated, deterministic kernels, same-shape zero-filled twin, fp64 reference);
  - still face never raises long-run intake;
  - contact without smiling satiates at s_ans = 0;
  - hurt-by-depth, with hurt independent of deficit at the rebuff;
  - liveness kept under a 30-min still face.
- **E6. Affective regions:**
  - steering: inject flux into a region's nodes and see face and prosody change consistently, on held-out data;
  - lesions: constrict a region;
  - closed-loop regions on carried state;
  - noise floors by quantile.
- **E7. Habituation:** the dissipation response to his recurring smile falls over sessions; with writes off, it does not.

---

## 10. What it cannot express, what is open, and go/no-go

**Cannot express (as designed).**
- Anything that needs a new edge between distant parts of the sheet. A sudden insight that links two far regions waits for node birth to bridge them.
- Feelings told rather than lived. No text path writes tubes, so news of a death changes nothing until his absence does.
- Fast emotion below the 100-ms tick, beyond reflexes and interpolation.
- Hurt that grows with her need. This is by the binding findings: the deficit shapes only the sting.
- Sharp categorical switches. Flow configurations change continuously, except through constriction and node birth.

**Open.**
- Whether 1,024 trained nodes transfer to an 8,192-node lived sheet.
- Whether unit-mass observation sources carry enough of his signal's size information for reading him; the size lives in the key, not in the mass.
- How episode nodes' values should be initialised.
- How the season pool's α_s is set without real months of data.
- Whether the Accelerate factor meets the estimate.
- The other §7 questions are kept as switches with stated effects and not decided: s_ans; `hurt.ceiling`; `own.time`; `guest.seed` (a new person's region seeded from the generic person routes, or blank); liveness of a present but unresponsive partner, live by default per binding finding 4.

**Go/no-go checks before the main run** (binding finding 11: absolute units):

| # | Check | Go | Decision if no-go |
|---|---|---|---|
| G1 | E1 uptake on held-out Seamless at N = 1,024: TUBE against A1 (one-hop) at equal parameters | TUBE NLL better by ≥ 0.01 nats per frame per channel group, CI excluding 0 | if A1 ties, the solve does not earn its cost: keep the write (route thickening) on an attention read, or stop |
| G2 | writes help: same model, writes on against off, NLL on the second half of sessions | ≥ 0.01 nats per frame | if not, tune ES once; if still not, the "memory as geometry" claim fails and the design is no-go |
| G3 | twin test, bitwise, 10⁶ ticks, fp64 reference agreement ≤ 1e-12 | exact equality | any difference is a bug; no run until fixed |
| G4 | anticipation in synthetic chained lives (Seamless sessions re-timed to a daily schedule; disclosed as a construction check, not evidence): hazard at the habitual hour against other hours after 14 days | ratio ≥ 3, extinction in 7–30 days after the routine stops | if not, raise H or α_day; if the phase pool destabilises training, drop A and use a clock key only (and say so) |
| G5 | Mac tick at N = 8,192 alongside the stack | ≤ 25 ms p99 per 100-ms tick, ≤ 0.6 GB | if over, cap N_live at 4,096 (measured 7-iteration PCG, factor 0.05 s) |
| G6 | conditioning: PCG iterations p99 under real write rates | ≤ 15 | if over, raise D_floor tenfold and refactor every 5 s |
| G7 | hurt by depth: removed volume against route volume, and against deficit at the rebuff, over simulated rebuffs | slope against depth > 0; partial correlation with deficit = 0 (exactly, by construction; tested as code) | any deficit dependence is a bug |
| G8 | bond identities: long-run intake across s_ans ∈ {0, 0.5, 1} within 1 %; still face intake 0; talk-only satiates | as in §4.3 [q3] | a failure is a bug in the intake code |

**Overall rule:** G1 and G2 decide whether the operation earns its place; G3, G7 and G8 are correctness. G4–G6 decide the scale, not the design.

---

## Binding findings, one line each

| Finding | Where met |
|---|---|
| exact-zero pull at satiation, twins with different deficit histories | §4.2: need flow is d × a unit solve and writes nothing; [q3] bitwise; G3 |
| still face never raises intake | §4.3: unbid engagement only; still face intake 0 [q3] |
| contact satiates without smiling, incl. s_ans = 0 | §4.3: OR-saturated unbid engagement; talk-only row [q3] |
| hurt sized by depth, never stored by deficit, never speeds the leak | §4.5: constriction ∝ route volume from need-free bids; ℓ, r, θ constant |
| need-free efference copy into stored state | §6: second motor pass with need reads zeroed; her words never enter the flow |
| answers are an amount under s_ans, not a gate; shared answer set; act-residual attribution | §4.3, §7 B |
| liveness only on positive recording evidence | §4.6 |
| deficits saturate; lost bond has a course | §4.1, §4.6 |
| no hand-coded behaviour rules; no labels below Claude | §6 |
| exactly three of her own snippets from the first call, no strangers' words | §6 |
| fixed generation settings; fixed prompt notes: **none added** | §6 |
| every gate trains under a plain daily routine | §4.7 |
| trust does not raise entrainment and contagion together | §3: signed gains read no need or depth |
| Principle 6: no path thickened by his expressions as reward; bond satiable | §4.4: unit-mass knowing writes only; intake ≤ leak |
