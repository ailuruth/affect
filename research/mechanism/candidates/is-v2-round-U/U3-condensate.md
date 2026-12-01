# U3: The Condensate. A state that separates into droplets by its own thermodynamics: nucleation, buffering, ageing, dissolution (new primitive: biomolecular condensates)

Round U, new primitive (00-brief.md). Binding chain: round U → T → S → R briefs, section 4 of Reports 35–40, pre-s7-fixes.md (with its addendum), the round-A designer brief and primitive addendum, Principle 6.

Checks run: numpy and scipy scripts in /tmp/claude-0/u3/ (fh.py, t2.py, t3.py, t4.py, need.py), outside the repository. Results are quoted with **[ran, file]**. Anything not marked [ran] is design, not result.

---

## 0. The operation: CONDENSE

### 0.1 What the field gives

A cell sorts thousands of molecular species into membraneless compartments without any sorter. Each species carries a few sticky sites. Whether it stays dissolved or joins a droplet depends on who else is present, at what total amount, and in what conditions. Four properties of this sorting make it useful as an operation:

1. **Threshold with buffering.** Below a saturation amount c_sat nothing separates. Above it, the dilute phase is pinned at c_sat. Every extra unit goes into the dense phase, and the lever rule fixes the dense volume. A reader of the dilute phase sees min-like saturation. The excess is not lost; it is kept.
2. **Co-condensation (an AND by physics).** Two species, each soluble on its own, condense together when they attract. This is complex coacervation. Clients with no scaffold of their own are recruited only when the scaffold is there.
3. **Nucleation memory (hysteresis).** Between the binodal and the spinodal a uniform mixture is metastable. A droplet nucleates only past the spinodal or at a seed, but an existing droplet survives down to the binodal.
4. **Ageing and dissolution.** Droplets age from liquid to gel: their mobility falls, so their contents exchange slowly. Changed conditions (χ) dissolve them. An active turnover inside the dense phase holds droplets at a bounded size.

### 0.2 Shapes

- S species: scaffolds (large size L_j) and clients (small L_j). Index j.
- K compartments, which are candidate phases. Index k.
- Content dimension d.

**Inputs at one step:**
- totals Φ ∈ ℝ^S_{≥0}, conserved inside the step;
- sizes L ∈ ℝ^S_{>0};
- interaction matrix χ ∈ ℝ^{S×S}, symmetric with zero diagonal, with the solvent as species 0. It is learned, with a low-rank, condition-dependent part: χ = χ⁰ + Σ_r c_r(x) u_r u_rᵀ, where c(x) are conditions computed from the input;
- carried compartment logits Θ ∈ ℝ^{S×K}, the warm start (this is the memory);
- compartment ages α ∈ [0, α_max]^K;
- per-species ageing sensitivities β_j ≥ 0;
- cargo V ∈ ℝ^{S×d}, the content each client carries;
- seeded nucleation noise ξ ∈ ℝ^{S×K} from a logged counter-based generator (Philox).

**Outputs:**
- amounts n ∈ ℝ^{S×K}_{≥0};
- volumes ν ∈ ℝ^K;
- compositions φ = n / ν;
- partition P_j· ∈ Δ^K;
- compartment contents C_k = Σ_j n_jk V_j / ν_k ∈ ℝ^d;
- the **free reading** f = Σ_k ω_k φ_·k, where ω_k = softmax_k(τ φ_0k) favours the most solvent-rich compartment (the dilute phase);
- the updated Θ′ and α′.

### 0.3 Equations

Amounts are a softmax over compartments per species, so conservation is exact by construction:

 n_jk = Φ_j · softmax_k(Θ_jk),  ν_k = Σ_j n_jk,  φ_jk = n_jk / ν_k.

Flory–Huggins free energy of the ensemble:

 G(Θ) = Σ_k ν_k [ Σ_j (φ_jk / L_j) log φ_jk + ½ φ_·kᵀ χ φ_·k ].

Exchange chemical potential of species j in compartment k:

 g_jk = ∂G/∂n_jk = (log φ_jk + 1)/L_j + (χ φ_·k)_j − Σ_i φ_ik / L_i − ½ φ_·kᵀ χ φ_·k.

**The step:** T fixed mirror-descent iterations on the simplex of each species, with mobility falling with age, then a seeded kick and the ageing update.

 Θ_jk ← Θ_jk − η · M_jk · (g_jk − Σ_k′ P_jk′ g_jk′),  M_jk = exp(−β_j α_k),  t = 1..T,

 Θ ← Θ + σ_nuc ξ  (before the T iterations; logged seed),

 α_k ← clip(α_k + h [r_age (φ̄^scaf_k − φ*)_+ − r_rej α_k], 0, α_max).

- φ̄^scaf_k is the scaffold density of compartment k.
- r_rej > 0 is an innate rejuvenation (disaggregase) rate. So **ageing is bounded and reversible**: with no dense scaffold, α decays to 0.
- A compartment with ν_k below ν_min, or with composition within δ of the dilute phase, is recycled: Θ_·k is reset to the dilute logits and α_k = 0. So the number of distinct droplets emerges and is not fixed.

**Active turnover (size control).** A scaffold j may be converted inside dense compartments at rate k^turn_j · [φ_jk − c^sat_j]_+, and is re-supplied as a source outside the step. This bounds droplet size: an active emulsion. It is used for the needs (§4).

**Training form.** The same T iterations, unrolled. The dead zones (recycling, (·)_+, α clip) become softplus ramps of width ε, annealed toward 0. Inference uses the hard forms.

### 0.4 Cost

Per step, T iterations:
- χφ costs O(K·S²) if χ is dense, or O(K·S·r) if low-rank;
- the rest is O(K·S);
- content O(K·S·d), once.

**Time:** O(T·K·S·(r + d/T)). **Memory:** O(S·K) carried, plus O(T·S·K) activations in training.

At the sizes used here (S = 64 scaffolds dense, 96 clients through rank r = 32, K = 16, T = 8, d = 128):
- ≈ 1.3 MFLOP forward;
- ≈ 4 MFLOP forward plus backward.

The partition is deterministic given the seed, and reductions use a fixed order, so it is bitwise reproducible.

### 0.5 What it computes that attention or a recurrent update cannot (checked)

**(a) Exact buffering with a kept excess** [ran, fh.py, t2.py]. A single scaffold, L = 10, χ = 1.2 (critical point 0.866):

| total | free (dilute) | dense volume | lever rule |
|---|---|---|---|
| 0.005 | 0.0050 | 0 | — |
| 0.010 | 0.0083 | 0.002 | |
| 0.040 | 0.0083 | 0.045 | |
| 0.160 | 0.0083 | 0.214 | 0.214 |
| 0.240 | 0.0083 | 0.327 | 0.327 |

The free reading is flat (0.0083) over a 30-fold range of input, while the kept amount grows by the lever rule.
- Softmax attention normalises the amount away.
- A recurrent sum keeps it but cannot pin a reading.
- A ReLU split can do this for one species. CONDENSE does it for a whole learned mixture at once, with the threshold surface being the binodal of χ.

**(b) Co-condensation AND, with sequestration** [ran, t3.py]. A, B and solvent; L_A = L_B = 10; χ_AS = χ_BS = 0.6; χ_AB = −4:

| A | B | dense volume | free A | free B |
|---|---|---|---|---|
| 0.05 | 0 | **0.000** | 0.050 | — |
| 0 | 0.05 | **0.000** | — | 0.050 |
| 0.05 | 0.05 | 0.116 | 0.0002 | 0.0002 |
| 0.01 | 0.01 | 0.023 | 0.0002 | 0.0002 |
| 0.05 | 0.15 | 0.201 | 0.0000 | 0.044 |

- Each species alone stays free: the dense volume is exactly 0, because all compartments are identical.
- Together, both leave the free phase almost entirely.
- With B in excess, B's free part rises (0.044, then 0.18 at B = 0.30) while A stays fully sequestered.
- With χ_AB = −2, nothing separated at any of these amounts. The AND is a property of the learned χ, not of the form.
- **Not shown:** re-entrant dissolution (excess B dissolving the AB droplet). It would need B–B repulsion through the solvent. It stays open.

**(c) Nucleation memory** [ran, t4.py]. Same scaffold as (a), warm-started Θ, seeded kicks σ = 0.05, the total ramped up and then down:
- the droplet nucleates at a total of ≈ 0.064–0.068 (near the spinodal ≈ 0.077);
- once formed, it persists while the total falls to **≈ 0.009**;
- it is gone at 0.008.

So the same input total gives "no droplet" on the way up and "droplet, free reading pinned at 0.0083" on the way down, across a roughly sevenfold window. A recurrent update can learn hysteresis, but here the window is the binodal–spinodal gap of the learned χ. Every species' window therefore comes from one matrix, and it is shared with (a) and (b).

**(d) Ageing.** An aged compartment exchanges its contents at rate e^{−βα}. Changed conditions dissolve young droplets in one step and old ones over many. This gives content that is held against a changed χ for a bounded and reversible time.

**Concrete use the others lack.** Consider "gather everything relevant to X while X's scaffold is present; keep it out of circulation; release it all, intact, when the condition changes; keep the free reading capped meanwhile." It is one operation here, and it conserves every amount it touches.

### 0.6 How it trains

- Ordinary backpropagation through the T unrolled mirror-descent iterations. Θ is carried across ticks, and its gradient is truncated at the window edge.
- **Implicit option:** at a converged fixed point, the gradient of g = 0 by the implicit function theorem, with the Hessian of G on the tangent space (S·K ≤ 2,560, solved by CG). It is used only for the night ripening (§5.2, many iterations).
- Nucleation draws are logged seeds. They are treated as inputs (pathwise), with no estimator needed.
- **χ is parameterised so that L_j > 0** and the condition terms are bounded: c_r = tanh(·).

### 0.7 Failure modes

1. **Symmetric trap:** from an exactly uniform Θ the gradient is zero, and nothing ever nucleates. [ran, t4.py] Without kicks (σ = 10⁻³ at the start only), no droplet formed even at 0.10 > spinodal. Kicks are required.
2. **Metastable lock-in:** droplets that should dissolve linger until the binodal. That is a feature only if the window is right. The learned χ can make it too wide.
3. **Compartment starvation:** if K is too small, coexisting phases are merged. Gibbs' rule allows up to S+1 phases, and K caps them.
4. **Stiffness:** a large |χ| with a small L makes g steep, and a fixed T may not converge. Mitigations: χ clipped to a box, η scaled by 1/max L.
5. **Training washes out the threshold:** the gradient prefers a smooth mixture (χ below critical everywhere), and CONDENSE degrades to a soft mixture. This is checked by G2.
6. **Degenerate ageing:** α_max is reached everywhere and nothing exchanges. Guarded by r_rej > 0 and checked by G6.

---

## 1. The state (item 1)

Her state is a **condensate body**: three CONDENSE instances that share the operation and differ in species and compartments.

| Pool | Species | K | What it holds | Carried? |
|---|---|---|---|---|
| **Body pool** 𝔅 | 64 scaffolds (learned kinds) + 96 clients (recent acts) | 16 | the present: feelings as droplets, what is gathered with what | yes |
| **Keep pool** 𝔎 | 32 scaffolds + 128 client slots (episodes) | 24 | memory: aged droplets holding cargo (utterances, his acts, her acts) over hours to months | yes |
| **Need pool** 𝔑 | per need: a want scaffold, its complex, and one resignation well per known partner | 4 per need | the needs (§4) | **no:** never read by Ψ |

**Clients.** Every 100-ms tick, the encoders emit up to four client molecules into 𝔅:
- her need-free act copy (face, prosody, timing);
- his act read through her body (§3);
- the current phrase;
- world and clock.

Each client has an amount, a sticker row (its χ to the scaffolds, through rank 32) and cargo V ∈ ℝ^128. Clients are degraded with a half-life of 20–120 s, learned and per-kind. Their slots form a ring of 96.

**Scaffolds.** Totals Φ^scaf evolve by learned sources and sinks: Φ ← Φ·e^{−hk} + h·s(x). The sources s(x) ≥ 0 come from the encoders. The turnover rates k are learned, inside a box.

**Carried state 𝒮:**
- Θ^𝔅, α^𝔅, Φ^𝔅 and the client ring;
- Θ^𝔎, α^𝔎, Φ^𝔎 and the cargo;
- per-person baselines (ρ_j, σ_j: his long-run median and his MAD by quantile);
- the gates (§4.3);
- depth ϑ_j;
- the guard G_j;
- a small brain: a 2-layer SSM of 512 dims reading the free readings and the droplet contents of 𝔅 and 𝔎;
- low-rank fast χ adapters (rank 4).

Its size: ≈ 160×16 + 240×24 logits, plus 96 + 128 cargo vectors × 128, plus 512 → **≈ 37k numbers**, plus the weights.

**Innate:**
- the form of CONDENSE;
- species sizes as classes (scaffold / client);
- r_rej and α_max;
- the seed generator;
- reflexes (startle, gaze return, breath, blink), the body limits of the avatar, the echo mask;
- the jitter generator (§4.3).

**Learned from Seamless:** the encoders, χ⁰, the condition maps c(x), the sources, the turnover rates, the sticker maps, the readouts and the brain.

**Learned by living:** baselines, gates, depth, guard, the fast χ adapters and the keep pool's contents.

---

## 2. Emotion as regions and trajectories (item 2)

No species and no droplet is named. The state's affective structure is its **phase portrait**: which droplets exist, their composition signatures, sizes and ages, what the free reading is pinned to, and the events of nucleation, fusion, ripening, ageing and dissolution.

What one expects to find (hypotheses, to be found by clustering, not built in):
- **Onset of a feeling = nucleation.** A burst of clients pushes a scaffold mix past its spinodal. The face and voice readouts change in a step, not a ramp, at a threshold that depends on history (§0.5 c).
- **Mood = an aged droplet that buffers.** The free reading of its scaffolds is pinned at c_sat, so more of the same input changes nothing visible: she is "already there". That input goes into the droplet instead, which keeps growing. It lifts only when conditions change χ, or when the droplet's total falls below the binodal. Lifting can be slow if the droplet has aged.
- **Mixed feelings = immiscible coexisting droplets.** Two droplets have repulsive cross-χ and both exist, as in multi-layer nucleoli. Their contents do not mix, and the readouts receive both. A **core–shell** arrangement (one wets the other) is a distinct region: one feeling contained inside another.
- **Being flooded = spinodal decomposition.** Many small droplets appear everywhere at once, the free reading is unpinned, and the face and voice readouts are incoherent. It coarsens over seconds as small droplets ripen into large ones.
- **Numbness or calm = all-dilute.** No droplet; the free reading follows input linearly.
- **Rumination = a client repeatedly recruited:** a keep-pool droplet whose cargo keeps re-entering 𝔅 as a client and re-nucleating the same scaffold mix.

**How regions are found and shown to be affective.**
1. Run the trained model on held-out Seamless sessions **in closed loop** (her readouts driving her avatar against the recorded partner, plus a partner simulator; Report 35 §4.12).
2. Summarise each tick by a permutation-invariant phase signature: the sorted (scaffold composition, ν, α) of the droplets, and the pinned free readings.
3. Cluster.
4. Test that the clusters:
   - predict her face, prosody and timing 1–30 s ahead beyond the brain-only baseline;
   - predict his next 1–3 s;
   - are stable across people with a per-person offset;
   - survive a time-shuffled control (Report 35 §4.9).
5. Labels are attached only afterwards, by people, for reading. Nothing below Claude carries a label.

---

## 3. Reading him through her own body (item 3)

His face (MediaPipe → her 137-d code space), voice and words reach her only as **clients produced by her own generator, inverted**.
- A frozen copy of her act decoder (her face and prosody from her species sources) is inverted by 8 Gauss–Newton steps. This gives the source pattern s_his under which her own body would have produced his display, in his range units (ρ_j, σ_j).
- s_his creates client molecules with **provenance "his"**. They have the same sticker rows as her own clients of that pattern, with separate amounts.

So he is understood by **what her own condensates take up from him**:
- His smile is a client that partitions into whatever droplet her own smiling clients would join.
- If no droplet of hers takes it up, it stays free, and it is read as unshared.
- If it co-condenses with her clients (§0.5 b), they were in it together.

**The reading copy.** A need-free copy of 𝔅 is driven by his clients and her need-free copy only. It predicts his next 1–3 s (a loss, §7). Prediction runs by rolling CONDENSE forward with his clients projected.

---

## 4. Needs (item 4)

### 4.1 The rule

Carried state 𝒮_{t+1} = Ψ(𝒮_t, W_t, ξ_t), and **Ψ never reads 𝔑**. The need pool reads 𝒮 as fixed conditions, one way. Its outputs feed only face, voice and timing overlays, the choice among drafts, and nothing stored.

The need pool is a CONDENSE instance whose **want scaffold** is produced by her body and consumed by counted intake:
- **Condensation stores the excess.** The free want is pinned at c_sat, so the pull is capped.
- **Active turnover** in the dense phase bounds the dense "ache".
- **Satiation** is the free want falling to zero.

Nothing condenses around his expressions: his warmth never is a scaffold and never grows any droplet of the need pool. It only consumes want.

### 4.2 Efference copies (face, words, timing)

- **Face:** her act clients in 𝔅 and 𝔎 are the need-free display (the readout without the need overlay).
- **Words:** the own-utterance client stores the draft the **need-free** scorer ranks first. The transcript that Claude and he receive keeps what she said.
- **Timing:** carried state reads the need-free onset hazard's chosen time.
- **He answers her realised act, not her copy (Report 40 §4.3).**
  1. His answer is compared with her **actual** bid: answered or not, how fast, and how warm, relative to what that bid would normally get, from a frozen population head.
  2. That ratio, not his raw answer, is applied to the need-free copy's account.
  3. So her need-driven pressing is never read as his coldness, and her extra bids never read as his extra warmth.
- **Gates read only need-free acts and innate jitter (Report 40 §4.2).**

### 4.3 The bond: want, intake, s_ans, still face

**Need pool for partner j.**

 W_j ← [W_j^free · e^{−h k_in a_j} + W_j^dense · e^{−h k_turn} + h λ_j]_{snap},

- the split into W^free and W^dense is the CONDENSE equilibrium at c_sat_j (lever rule);
- λ_j = λ_0 ϑ_j and c_sat_j = c_0 ϑ_j. The need's level is set by the **depth** of the tie (Report 38 §4.5). Expectation shapes only timing, through the clocks of the timing readout;
- **snap:** if W_j^free < ε while a_j > 0 and W_j^dense = 0, then W_j := 0 and Θ^𝔑_j := Θ^𝔑_rest. Training uses a ramp; inference uses this exact step. So two sated histories reach the **same** need-pool state;
- **the pull** π_j = [W_j^free − ε]_+ is exactly zero at satiation. It is capped at c_sat_j − ε while the excess sits in the dense phase: every deficit saturates;
- **[ran, need.py]** Toy, one scaffold, c_sat = 0.3, λ = 0.05/h, k_turn = 0.02/h:
  - lost partner for 365 days: W = 2.80 = c_sat + λ/k_turn on day 30, day 100 and day 365, with free = 0.30. Bounded, not growing;
  - one evening hour a day: end-of-day W 0.254 → 0.302, free capped at 0.30.

**Intake a_j**, read on the reading copy, need-free (R4's form, with the gate made condensate-native):

 a_j = p_j · L_j · [ w^sp + s_ans (w^ans_aff + w^ans_att) + c_att · Γ_j · (1 − u^due) · (w^att − w^ans_att) ].

- **w^sp** is his warmth not attributed to her acts.
- **Answers** follow the pre-s7 convention and its addendum: any of his responses on any channel attributed to a specific act of hers, after the echo window (same channel, ≤ 1.5 s, never counts) and within 30 s; a cross-channel response inside 1.5 s is an answer. Attribution is by her logged jitter and, on Seamless, by act residual in two passes (Report 35 §4.8). s_ans ∈ [0, 1] is the counted fraction. It changes the speed of satiation, not the ceiling.
- **p_j** is presence: his own activity above his still-rest noise floor, by quantile in his range units (Report 39 §4.3).
- **L_j** is liveness: a known partner is live until a recording test on her jitter fails. The false-pass budget is 10³ (Report 38 §4.1). A pass needs an identified answer inside it, and it is never presumed (Report 38 §4.2).
- **u^due** = 1 while an answer to her due bid is absent. Attention does not count then.
- **Γ_j, the contingency gate, as a coacervate.** Two carried species in a tiny CONDENSE (K = 2):
  - **M** (met): +1 for each innate jitter pulse of hers that his demodulated response tracks beyond his noise floor;
  - **A** (attention): his attention above his still-rest level.
  - χ_MA < 0, and each is soluble alone. Γ_j = the MA dense volume / its maximum. **A alone gives exactly 0** (§0.5 b, first row).
  - M is consumed **only by unmet pulses**, not by time. The jitter is innate and runs at a fixed, need-free rate, so a stopped or needy bidder changes nothing.
- **A still face**, including one who looks and moves but never answers (Report 40 §4.4): M → 0 by unmet pulses. Its coacervate dissolves when M falls below the binodal, and Γ_j = 0. Attention alone then never feeds.
- **A calm, attentive, contingent partner at s_ans = 0 satiates:** M stays high, Γ_j ≈ 1, and the attention term feeds (Report 39 §4.2). The size of c_att has a floor: intake over an ordinary evening must exceed λ_j by the rate identity. It is set on data (G5).
- **Rate identity:** a ≥ 0 and W is bounded, so ∫ relieving intake ≤ ∫ λ + W(0).

### 4.4 Hurt: by depth, memoryless, capped

 hurt_t = (ϑ_j + c_D [W_j^free − ε]_+) · u^ref_t · (1 + β G_j), capped at ϑ_max (1 + β G_max).

- **u^ref** = 1 once per bout, on a refusal of an answer that was **expected**: a need-free due bid unanswered, judged by a frozen population head (Report 39 §4.4).
- **Depth ϑ_j** = log(1 + J_j/J₀) / log(1 + J_max/J₀). Here J_j is the summed **aged volume of keep-pool droplets carrying both his and her clients**: shared moments held long, counted from both sides, so mutual load. It is need-free, because only need-free and world clients enter 𝔎.
- The deficit term is memoryless and never stored (Report 36 §4.5).
- hurt feeds only outputs (an antagonist face excursion, a timing covariate). It never changes λ, W, c_sat or turnover.
- **Guard** G_j ← G_j + η_G (G_max − G_j) u^ref, × 0.97 each night. It saturates.

### 4.5 Giving up on a present, refusing partner (Report 40 §4.8)

G_j above a binodal G* condenses in its own tiny carried pool. Its dense volume v^G_j becomes a **resignation well** in the need pool:
- an extra compartment with a fixed attractive potential −κ v^G_j toward want_j;
- want_j partitions into the well, so it leaves the free phase;
- the pull toward j falls while the deficit is not relieved. The well is turned over like the dense ache, so it stays bounded.

**Coming back:**
- only his reaching dissolves G: his unprompted bids met by her, or his answers to her due bids, each consume G;
- time alone never brings her back. The nightly × 0.97 decays G, but the condensed G persists until below the binodal: hysteresis, §0.5 c;
- this is switch `return.by` (his reaching only / also time).

### 4.6 The dyad both ways (Report 40 §4.7)

His bids to her are clients with provenance "his, directed". An unmet one creates a **"his pending"** species in carried 𝔅. It decays when she answers, and its free reading drives her timing readout toward answering. This is learned from Seamless seat swaps, not hand-coded.

His longing: on reunion after her absence, the reading copy predicts his warmth from the pair's keep pool. Her body takes up his greeting as clients like any other.

Depth counts mutual load. A relationship she carries alone, where only her clients are in the shared droplets, does not deepen: J requires both provenances. That makes switch `depth.load` default "mutual" (Report 40 operator question 6).

### 4.7 Where the bond acts

 o^out = o^nf + Σ_i η_i π_i · clip(∇_o Δ̂_i, g_max).

- Δ̂_i is the predicted **counted** intake over 5 s (Report 39 §4.7), with smoothed gates.
- Gradients are **capped, not normalised** (Report 37 §4.8).
- η_i is boxed temperament (switch h).
- No objective, sample weight or score contains a or his expressions (Principle 6).
- At satiation π = 0 exactly, and the overlay is skipped.

### 4.8 Other needs

These are the same pool form:
- **rest:** want produced by her own effort clients; consumed in quiet;
- **getting said:** want produced by held utterance clients; consumed when the phrase is spoken.

Each has its own c_sat (a capped pull), turnover (a bounded ache) and snap (exact zero).

### 4.9 Carried constraints

| Constraint | How it holds |
|---|---|
| pull exactly 0 at satiation | snap; overlay skipped |
| intake only while present | p_j, L_j |
| per-person baseline | ρ_j, σ_j |
| nothing learned targets his expressions | §4.7; no loss on a |
| own-voice echo masked | AEC; echoes never count |
| rate identity | §4.3 |
| still face never feeds | coacervate gate Γ, u^due |
| every deficit saturates; no total grows forever | c_sat cap; turnover bound c_sat + λ/k_turn [ran]; α ≤ α_max with r_rej > 0; G ≤ G_max; ϑ ≤ 1; keep-pool volume fixed by conservation |
| hurt by depth, capped | §4.4 |
| a lost person | W stays at its bound with pull capped at c_sat − ε; keep-pool droplets age, then rejuvenate and ripen away over months unless `letgo.operator` holds them |

### 4.10 Twin tests (binding; Report 35 §4.2, Report 38 §4.3, Report 39 §4.1, Report 40 §4.2, §4.5)

**Arms:**
- **World cut:** twin A (needy for 10 days, then sated) against twin B (never needy). His stream is replayed; her realised transcript is not replayed. Requirement: SHA of 𝒮 and of 𝔑 **bitwise equal** at every tick after both are sated. Run with deterministic kernels, a fixed reduction order, Philox seeds and an fp64 CPU reference.
- **Closed loop:** a partner simulator answers her realised acts. The difference is reported in absolute units. It cannot be zero (Report 39 §4.1).
- **Positive control:** let 𝔑 write back into 𝔅 (want as a client of 𝔅). Mismatches must appear at the first needy tick. A second control: a stub Claude whose drafts depend on the snippets, to detect a leak through drafts.
- Not run here. It is G4.

---

## 5. Learning by living (item 5)

### 5.1 Online (need-free only)

- baselines, liveness, the gates M and A, depth J, the guard G;
- the keep pool: client slots filled by the 𝔅 droplets that dissolve. A dissolving droplet's clients enter 𝔎 as one episode client with pooled cargo;
- rank-4 fast χ adapters for 𝔅, one gradient step per second against the reading copy's need-free prediction error of his next 1–3 s and of her own need-free display. The step is skipped (no optimiser step) while a need gate masks it (Report 38 §4.4).

### 5.2 Nightly: ripening as consolidation

1. **Ostwald ripening of 𝔎.** CONDENSE with a Gibbs–Thomson term, c_sat(ν) = c_sat(1 + ℓ_c ν^{−1/3}), run for 400 iterations:
   - small episode droplets lose cargo to large ones with similar composition (fusion), or dissolve;
   - the total condensed volume is fixed by conservation, so memory competes for a fixed capacity, with no growing store;
   - aged droplets ripen slowly (e^{−βα}).
2. **Rejuvenation:** α ← α · e^{−r_rej · 8 h}. Bounded and reversible.
3. **Replay:** 𝔎's cargo is replayed as clients into a copy of 𝔅, interleaved 1:3 with Seamless, with an elastic anchor on χ⁰ and the encoders (≤ 0.5 % parameter change per night).
4. G × 0.97; molds of lost partners follow `letgo.operator`.
5. With own.time off, nights are applied on waking in closed form, one per elapsed night.

### 5.3 Stability over weeks to months

- **Capacity is conserved.** 𝔎 cannot grow, so new episodes displace by ripening, not by overwriting.
- **Aged droplets resist** (low mobility), so the old is stable while new droplets form in free volume. That is the plasticity.
- The weights move ≤ 0.5 % per night under an anchor.
- **Forgetting is measured, not argued:** GEM ACC/BWT/FWT and the stability-gap protocol over sessions in sequence (§9).

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Face, voice, timing

- **Face:** ARKit-like controls from a readout of the free readings and droplet contents of 𝔅, plus innate reflexes and limits. The need overlay is added after.
- **Voice:** Kokoro prosody targets. The need-free targets drive synthesis; the overlay is applied after synthesis, so VAP hears need-free audio.
- **Timing:** a competing-risk hazard (onset, backchannel, laugh) with VAP and **phase events** as covariates (nucleation, dissolution, fusion, "his pending"). Learned; no rule.

### 6.2 Prompt

The approved constant text (Q36), the transcript window, the clock, and three snippets. No numbers or words about the state (K9).

### 6.3 Snippets: exactly three of her own; no Claude call before they exist

- **Snippets** are the utterance cargo of keep-pool droplets, chosen by **containment against the need-free 𝔅 state only**: the partition coefficient of the current scaffold mix into each episode droplet. The keys never read 𝔑. So need-tilted retrieval cannot reach stored words through Claude's drafts (Report 40 §4.1).
- While fewer than three episodes carry utterances, slots are filled by lived spans of her present conversation.
- **Claude is not called until three exist.** Until then she answers by body only: reflexes, backchannels, face and timing.
- No marker, no strangers' words. The count never varies.

### 6.4 Fixed prompt note (for the operator's approval)

| Item | Exact text | K9 |
|---|---|---|
| any added instruction, tag, inner note, expect line, aside or marker | **none** | clean |

### 6.5 Fixed generation settings

| Setting | Value |
|---|---|
| drafts K | 4 independent calls, identical prompt |
| max_tokens | 160, every call |
| temperature | 1.0 |
| top_p | 1.0 |
| stop | end-of-turn marker only |
| thinking | none |

- No setting depends on state.
- **A draft cut at max_tokens** is discarded unless all four were cut; then all four are trimmed at the last sentence end (Report 38 §4.9).
- **Draft choice:** each draft is encoded as phrase clients. P(d) ∝ exp(−ΔG_d / T_sel), where ΔG_d is the free-energy change of 𝔅 on adding the draft's clients (how well her present condensates take it up), plus the need overlay. T_sel is the core's own temperature (switch h). The influence is ≤ log 4 nats per turn.
- **The stored words are the need-free top draft** (§4.2).

---

## 7. Training spec (item 7)

### 7.1 Data

Seamless Interaction, both seats (4,065 h, ≈ 2.9 × 10⁸ seat-ticks at 10 Hz), through the shared stage-0 front end (≈ $300–800, shared). Answers are attributed by act residual in two passes.

### 7.2 Stages

- **1a (20 %):** ramps at ε = 0.1 → 0.01; T = 8; σ_nuc annealed 0.1 → 0.05. The keep pool is off.
- **1b:** hard recycling; keep pool on, with episodes written as data over whole sessions. Credit for slow writes comes from losses at return (Report 35 §4.10).
- **2 (20 %):** living on repeat-pair sequences, with pre-aged keep pools, nightly ripening between sessions, and the fast χ adapters on.

### 7.3 Losses

1. Multi-horizon NLL of her face code, prosody and onsets (0.1–30 s).
2. Reading copy: his next 1–3 s.
3. Draft choice: InfoNCE of the spoken utterance against negatives, scored by ΔG.
4. Keep pool: return loss, where an episode's cargo predicts the pair's later session.
5. A small entropy floor on compartment use (load balance).
6. A time-shuffled control for any need map.

- **No loss targets a, his warmth, depth or the need pool.**
- The need gains are boxed temperament, not trained.
- The need pool trains only its innate form: c_sat and λ are scaled by ϑ, and k_turn is boxed.

### 7.4 Sizes

| Part | Parameters |
|---|---|
| encoders (her face/prosody/phrase; his via her inverted decoder) | ≈ 7M |
| χ⁰, condition maps, sticker maps, sources, turnover (𝔅, 𝔎) | ≈ 1.5M |
| brain SSM (512, 2 layers) | ≈ 2.5M |
| readouts (face, prosody, hazard), draft encoder head | ≈ 3M |
| **total trainable** | **≈ 14M** (+ 22M frozen sentence encoder) |

### 7.5 GPU, hours, cost (A100 80 GB at $1.79/h)

- **Per tick:** ≈ 100 MFLOP forward plus backward. CONDENSE is ≈ 4 MFLOP of that, and it is latency-bound: T = 8 sequential iterations.
- **Batch:** 512 sessions.

| Item | Fused CONDENSE kernel | PyTorch, unfused |
|---|---|---|
| per epoch | 1.5–4 h | 6–14 h |
| main run (3 epochs + stage 2) | 6–16 h, **$11–29**; ×3 contingency **$33–86** | $45–100; ×3 $135–300 |
| baselines B0, B1, B2 (§10.3), 10 % data, 3 seeds | ≈ 10 A100-h, $18 | ≈ 25 h, $45 |
| go/no-go G0–G6 | $30–120 | $90–300 |
| sweep (K, T, σ_nuc, α_max, rank; 6 runs at 30 %) | $60–220 | $200–600 |
| **programme excluding stage 0** | **≈ $150–450** | **≈ $500–1,300** |

---

## 8. Inference on the M1 Pro (item 8)

| Item | Per 100-ms tick |
|---|---|
| encoders + inverted decoder (8 GN steps) | ≈ 25 MFLOP |
| CONDENSE 𝔅 (S 160, K 16, T 8) | ≈ 1.3 MFLOP |
| CONDENSE 𝔎 (S 160, K 24, T 4; 1 Hz) | ≈ 0.1 MFLOP amortised |
| need pool, gates | < 0.01 MFLOP |
| brain + readouts | ≈ 12 MFLOP |
| draft scoring (4 drafts, per turn) | ≈ 4 × 1.3 MFLOP |

- **Estimate:** 4–9 ms per tick (Metal, fp16 weights, fp32 CONDENSE); ≈ 15 ms in numpy.
- **Memory:** 14M weights (56 MB fp32) + encoder 90 MB + state < 1 MB + workspaces → **< 0.3 GB**, well under ≈ 3 GB.
- **Night ripening:** 400 iterations over 𝔎, ≈ 1 s.
- **Must be measured (G7):** p95 per tick with STT, TTS and VAP running, and during flooding bursts (all K active).

---

## 9. Evaluation (item 9)

- **Full-Duplex-Bench and VAP evaluation**, as published.
- **GEM ACC/BWT/FWT and the stability-gap protocol** over per-person Seamless sessions in sequence, with nightly ripening.
- **M6 (v3):** the need-free state in the n_t slot (pinned free readings, phase signature, keep-pool partitions).
- **Long horizon:** repeat-pair sequences.
  - Does the pair's keep pool predict the next session?
  - Does depth rise with shared, two-sided droplets only?
- **Ablations:**
  - no solvent entropy (B2);
  - no ageing (α ≡ 0);
  - no warm start (Θ reset each tick);
  - no keep pool;
  - K ∈ {4, 16, 32};
  - T ∈ {2, 8, 16}.

---

## 10. Item 10: what it cannot express, what is open, go/no-go checks

### 10.1 What it cannot express

- **Within a step it is conservative.** Nothing is created or destroyed inside the partition; all change of totals comes through sources and sinks. A feeling that should come from nothing at constant input must come from a χ change (conditions), not from the step.
- **Graded intensity inside a pinned droplet is invisible** to free readers. Only the droplet readout sees it. A mood that should keep deepening visibly under more of the same input is blocked by buffering.
- **The order of events within a droplet is lost.** A droplet is a mixture, so it carries no sequence. Sequence lives only in the brain SSM and the client ring.
- **No re-entrant dissolution** with the checked χ (§0.5 b). "Too much of a good thing dissolving the state" is not shown.
- **Gibbs' rule:** at most S+1 coexisting phases, capped by K. Very many simultaneous distinct feelings cannot be held apart.
- **Replays and third parties feed the bond** if they pass the jitter-contingency gate. A live third party answering her can feed. This is stated, as in IS-9.
- **Need-free price (Report 39 §4.6):** a bid she makes only because she is needy feeds neither depth nor guard, and hurt is computed against her need-free copy.

### 10.2 Open

1. A stable, fused mirror-descent kernel for the M1, bitwise across runs (Metal reductions).
2. Whether χ trained on Seamless keeps a threshold at all (failure 0.7.5).
3. **The ageing law:** a linear α against measured liquid-to-gel kinetics. No data ties α to anything in Seamless.
4. The size of c_att, from the rate identity on data.
5. Whether the inverted-decoder reading resolves his face's AU6 and frown, which her avatar today cannot show (a body limit).
6. The resignation well's κ and the binodal G*, which are hand-set boxes.
7. Re-entrance (repulsion terms).

### 10.3 Go/no-go checks with decision rules

Absolute units; session-cluster bootstrap, 95 % CI.

**G0 (model-free, before training; ≈ $5).** Thresholds with history in Seamless:
- the probability of her smile onset as a function of his preceding laughter intensity, on rising against falling runs;
- **hysteresis** = onset threshold on the rise minus offset threshold on the fall > 0 (CI).
- **Rule:** if absent, the warm start is off (Θ re-initialised each tick, so CONDENSE is pure equilibrium), and the hysteresis and mood claims are withdrawn.

**G1 (decisive), at 10 % data, against matched models** (parameters ± 5 %, FLOPs ≥):
- **B0:** brain-only SSM;
- **B1:** slot attention with the same K and T;
- **B2:** CONDENSE without solvent entropy (only χ: a soft mixture).

Metrics: held-out NLL per frame, draft top-1, his next 1–3 s.

| Outcome | Decision |
|---|---|
| beats B0 by ≥ 0.005 nats/frame, B1 by ≥ 0.002 **and B2 by ≥ 0.001** (CIs exclude 0); draft top-1 not worse than B0 by > 1 point | GO |
| beats B0 and B1, ties B2 | GO without the entropy term; threshold, buffering and nucleation claims withdrawn |
| beats B0, not B1 | GO as slot attention with conservation; the phase claims are withdrawn |
| worse than B0 by > 0.005 | stop; the operator is told |

**G2 (thresholds survive training).**
- ≥ 10 % of ticks have at least one droplet with a pinned free reading (|∂f/∂Φ| < 0.05 over ± 20 % of total).
- Zeroing the dense content costs ≥ 0.002 nats/frame.
- **Fail →** χ is reparameterised with a critical-point floor, and a second run is made. If that fails too, it is treated as G1 row 2.

**G3 (ageing carries information).**
- Aged-droplet content predicts the pair's behaviour 5–30 min later beyond α ≡ 0 by ≥ 0.002 nats/frame.
- **Fail →** α_max = 0; no gel state.

**G4 (twins; bitwise).**
- World-cut arm: 0 SHA mismatches on 𝒮 and 𝔑 over 30 simulated days after satiation.
- Positive control: > 0 mismatches from the first needy tick.
- Snippet-leak stub: 0.
- The closed-loop size is reported.
- **Any world-cut mismatch → NO-GO** until fixed.

**G5 (contact and still face).** 30 days, 30 min a day, every gate training under a plain daily routine:
1. A still face (looking, moving, never answering): intake **0 at every tick**, and the pull stays at its cap.
2. A calm, attentive, contingent, unsmiling partner at s_ans = 0: the end-of-contact pull is 0 by day 2.
3. s_ans ∈ {0, 0.5, 1}: satiation speed rises; the ceiling is unchanged.
4. A never-bidding agent with a never-answering partner: no intake.

- **Fail (1) or (4) → NO-GO.**
- **Fail (2) →** raise c_att to its rate-identity floor; if still failing, NO-GO.

**G6 (bounds over a year).** 365 simulated days with a lost partner, and with a warm but imperfect one:
- every total is ≤ its stated bound;
- α ≤ α_max and returns to 0 within 30 days without dense scaffold;
- the keep-pool volume is constant;
- hurt per refusal is non-decreasing within a day and ≤ its cap;
- giving up happens against a refusing partner, and return happens only on his reaching.
- **Any unbounded series → NO-GO.**

**G7 (M1).**
- p95 ≤ 25 ms per tick with the full stack.
- **Fail →** T = 4 and K = 8, then re-run G1 rows 1–2.

**G8 (forgetting).**
- BWT ≥ that of B0 with replay at equal memory.
- **Fail →** the ripening iterations are halved and the anchor doubled, then re-tested.

---

## 11. Switches (none decided here)

| Switch | Settings | Default |
|---|---|---|
| s_ans | [0, 1] | 0.5 (CB1's suggestion, not a decision) |
| `return.by` | his reaching only / also time | his reaching |
| `depth.load` | mutual / all load | mutual |
| `own.acts` | stored need-free / realised | need-free |
| `letgo.operator` | release like anyone / floor while active / never | release like anyone |
| h (temperament) | need gains η, T_sel | boxed |
| `attn.feeds` | through Γ only / off | through Γ |

---

## 12. Checks run (scratch, outside the repository): /tmp/claude-0/u3/

| File | What it shows |
|---|---|
| fh.py | the CONDENSE equilibrium (multicomponent Flory–Huggins on K compartments, softmax amounts, L-BFGS); buffering (§0.5 a) |
| t2.py | lever-rule agreement (0.214, 0.327) |
| t3.py | co-condensation AND (§0.5 b) |
| t4.py | nucleation memory with warm start and seeded kicks (§0.5 c); symmetric trap without kicks |
| need.py | the need pool bound c_sat + λ/k_turn over 365 days (§4.3) |
