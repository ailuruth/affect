# CI6: The one-box tick. The line written as one map on one box: persons are a port swap of it, time scales are a clock subordination of it, every learned block is written by one estimating-function step whose precision is the ledger, and the act, both passing "off" forms, the K4 shadow and replay are calls of the same tick under different handlings

Designer CI6, round CI (widening round; the one deepening slot), 2026-12-14. Slot (00-brief.md, CI6 row): *the line as one box. CCH3's reduction applied with every round-CH repair: one box; persons as a port swap; time scales as clock subordination (CH4's tying); one write rule for every block with the ledger as temperature; the act, the two "off" forms that pass the no-effect test, one K4 shadow and replay as four actions on one tick; CCH1's joint forgetting bound across heads; CH6's identification for a hidden state; slow coordinates on world time where the world moves. Nothing new added.*

**Binding sources read.** Round CI's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 84 and the open-questions list in report.md; CH1 in full through §6 and its switch table; CH2 §§0–3; CH3 §§0–3; CH4 §§0–4 and §7; CH5 §§0–3 and Theorem H, Prop. N; CH6 §§0–5; critic-CCH1.md, critic-CCH2.md and critic-CCH3.md in full (every section on CH1–CH6, the cross-cutting findings and the slot proposals). constraints.md K4/K4b by the lines the designs quote.

**No validation was run.** No simulation of behaviour, no scripted partner, no gate, no benchmark. Two short equation checks are in /tmp/claude-0/ci6/g_latent.py (§15): the hidden-state identification identity of Prop. U5 on a two-dimensional linear system with exact impulse responses, and the one-certificate bound of Prop. U4 against an exact negative-binomial sum.

**Independence.** I read no other round-CI design.

**What "nothing new" means here.** Every object below is CH1's, CH2's, CH3's, CH4's, CH5's or CH6's, or a repair a round-CH critic named. Where a part does not reduce to the one tick, it is either re-derived as an instance (with the derivation shown: Props. U1, U4, U5) or dropped (with what is lost: §9.3). The one structural input the critics asked to be argued (world phase as a sensed context coordinate, CCH3 CH4-S1(b)) is argued in §3.3 and is not a new mechanism: it is two coordinates of the context port the box already has.

---

## 0. The operation in one paragraph

There is **one box** B_θ (CH1's: heads of items, each item a content on four typed port blocks, a stalk with a two-port law, sheaf relations among stalks, per-head chains of conjugate rows, a habit map) and **one map** on it, the tick 𝔗. The state has two layers of the same kind of thing: **fast stalks** (the items' dynamic parts, carried as CH3's joint beam of Gaussian components) and **parameter stalks** (every learned block, carried as a Gaussian or conjugate posterior in its natural coordinates). The tick does three things to both layers. **Predict:** fast stalks move by their law run on their head's clock, a negative-binomial subordination of the fine law (CH4's tying, now inside the box); parameter stalks move by their learned drift. **Condition:** fast stalks by Bayes on the world-caused coordinates (one emission for every head and scale, so evidence is counted once); parameter stalks by **one write rule**, a Gauss–Newton step on an unbiased estimating function whose site precision is the certified information (CH2's ledger as the temperature; CH4's and CH5's decision-time instrument as the estimating function where her own draw reaches the block, CH2's prediction-error score elsewhere). **Intervene:** her command is the posterior of a policy node whose prior is her habit and whose pseudo-likelihood is the need cost, caution and probing computed by rolling the same tick forward under do(u) (CH5's act, read as planning as inference). The two symmetries of the box are a **port swap** (her, her read of him, his read of her: CH1's levels, parameters tied θ + Δ_b and pooled by her own evidence) and a **clock subordination** (scales: the same box on slower random clocks, parameters tied by a learned law in scale). Everything else the line computes is the same tick called under a different **handling** w = (port permutation, clock, channel mask, intervention, data source): the act's rollouts (intervention do(u)), the two "off" forms that pass the no-effect test (the separable split of her command wire, and the coupled habit world), the K4 shadow (a channel mask), and replay (stored stretches as the data source, with site replacement). Stability is CH3's account on the joint beam with CCH1's sharpenings: per head, forgetting paced by evidence; across heads, the sum of per-head products.

**The one-line form.**

  X_{t+1} = 𝔗_{w}(X_t; o_{t+1}),  𝔗_w = Π ∘ 𝒞^{χ}_{s} ∘ 𝒫^{σ, b}_{ι},  X = (F, Θ),  u_t ~ p*_t = 𝒞_{policy}[π_hab(· | F_t, Θ_t); 𝔗_{do(·)}],   (O)

with F the fast layer, Θ the parameter layer, 𝒫 predict, 𝒞 condition, Π the one named projection, and w = (σ, b, χ, ι, s) the handling: σ a port permutation (level), b a clock (scale), χ a channel mask (K4 reading), ι an intervention (none, do(u), the split wire, the coupled habit world), s a data source (the live observation, a stored stretch, or none). Live life is w₀ = (all levels, all scales, χ_R for the operator's K4 reading R, ι = none, s = live). **The write rule** (the condition step on Θ) is, for every block b,

  Λ_b = Λ⁰_b + C_b,  m_b = Λ_b⁻¹(Λ⁰_b m⁰_b + C_b θ̂_b),  θ̂_b = θ^lin_b + T_b⁻¹ 𝒢_b,  C_b = 𝒦_b(T_b),   (W)

where 𝒢_b and T_b are the discounted window sums of one estimating function's increments g_{b,t} = Z_{b,t}S_{b,t}⁻¹(y_{b,t} − ŷ_{b,t}) and of its information Z_{b,t}S_{b,t}⁻¹Z_{b,t}ᵀ (closed stretches replaced by their observed information), and 𝒦_b is CH2's certification map (window-sum projection, cross-block deflation, world check). One site per block per window; replay replaces sites, never adds them.

---

## 0.1 Objection ledger: every serious objection of round CH, answered or repaired

Thirty-three serious objections were raised against CH1–CH6 (CCH1: 7; CCH2: 14; CCH3: 12). Each row says what this design does and where.

### Against CH1

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCH1 CH1-S1:** Prop. 3's diagonal is the floor rate Lemma 0 condemns; the ε_act rule buys no theorem | The message is CH3's **joint beam** (not the per-head Boyen–Koller product), and the per-head diagonal is the evidence-paced Dobrushin coefficient δ(R^h_t) ≤ 1/(1 + ε_hβ^h_{j*}Λ^h_t). Distances are TV. The ε_act rule is **dropped**: her command may modulate every head; the act's entry sits in the gain matrix against 1 − δ^h_t and the stability statement is conditional, as CH3's Theorem J | Prop. U3 |
| **CCH1 CH1-S2:** the per-tick Kronecker scalar α_t is generically 0, so laws on latent stalks earn no awake credit | No per-tick projection. Information is summed over the open window first (Z₁ᵀS⁻¹Z₁ + …, always PSD) and projected once, at close or when read, by CH2's Π_b. The open site of a law block is held as a full (low-rank-plus-diagonal) precision, not in Kronecker shape | (W), §2.2, Prop. U1(d) |
| **CCH1 CH1-S3; CCH2 CH1-S2:** (IR) omits her later commands' feedback and needs an observed state; it is the joint input–output method / LP-IV / TCA | (IR) is replaced by the hidden-state identity of Prop. U5, which carries BΨ^u at every lag, holds her A and B at their lived posteriors (A from her laws, B from the instrument), and solves only for G. The rank condition is on one linear map of G, not a reference count. Check: exact recovery; dropping the feedback term gives (1.22, −2.48) against (0.6, −0.3). Cited and narrowed (Forssell–Ljung; Stock–Watson; Plagborg-Møller–Wolf; Wegner et al.; Dufour–Wang) | Prop. U5, §8 |
| **CCH2 CH1-S1:** cH is the natural direct effect; its null property is Miles's; its representation dependence is cross-world non-identifiability | Named as such (Pearl 2001; Robins–Greenland 1992; Avin–Shpitser–Pearl 2005; Miles 2023). The coupling is a stated structural choice: shared Gaussian innovations, and the maximal synchronous coupling for chain jumps, with Oberst–Sontag 2019 as the precedent for choosing a coupling by a stated property; the interval over couplings is a read beside it | Prop. U6 |
| **CCH2 CH1-S3:** Prop. 3 misreads van Handel and reports floor rates as rates | Withdrawn. Rates are CH3's evidence-paced ones with CCH1's saturation; van Handel cited as qualitative; silent-world times labelled silent | Prop. U3 |
| **CCH2 CH1-S4:** pooling by prequential evidence is empirical-Bayes power and commensurate priors | Cited (Ibrahim–Chen 2000; Hobbs et al. 2011; Gravestock–Held 2017; Dawid 1984). The pooling strength τ_b is now an instance of (W): a hyperparameter block whose estimating function is the score of the run predictive in τ_b (the prequential score's derivative). The claim is narrowed to the per-block split of the port-swapped copy, with K4 zeroing blocks by mask | §3.1, §8 |
| **CCH3 CH1-S1:** one operation in name, a system of modules in fact (about twelve write rules, five kinds of state) | The whole design is the answer: one box, one tick, one write rule, two state layers of one kind, handlings for every other part. §4 lists every one of CCH3's §8.1 rows with the handling or instance it becomes; §7 says in what exact sense this is one operation and what still does not reduce | §§4, 7 |
| **CCH3 CH1-S2:** the ε_act rule keeps her acts out of slow heads, so she cannot regulate a lasting state by acting | Dropped (above). Slow heads carry command columns and row modulations from zero-mean priors, learned by the instrument's estimating function. Where the gain-matrix condition fails, the statement is conditional; the projection (M) clips the act's entry like a law's | Prop. U3(e) |
| **CCH3 CH1-S3:** the K4 table erases the word route | Every his-to-her coefficient is split by channel type (face lift, word lift); masks zero only the face part under readings (ii) and (iii); the word part of the node lives under every reading; under (iii) it learns on the face-free run | §6 |

### Against CH2

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCH1 CH2-S1; CCH1 CH5-S1 (Z6):** "credited = valued" fails once projection, deflation and world check act, and the plug-in E inside ΔΣ over-values | Value is the expected **post-map** credit: the act calls the write's own certification map 𝒦_b on predicted increments, with δ_𝒞 and ρ_b frozen at decision time, and takes the expectation outside the inverse. Then valued = expected credited is an identity of definitions, not an inequality between two formulas | Prop. U2 |
| **CCH2 CH2-S1:** a certainty state against the filter run is Ljung's prediction-error framework | Cited (Ljung 1978; Ljung–Caines 1979; Ljung 1999 ch. 8–9). Narrowed to: one agent-wide, pathwise, memoized ledger, now used as the write's own precision | §8 |
| **CCH2 CH2-S2:** "credit and value by one formula" is identification for control | Cited (Gevers–Ljung 1986; Hjalmarsson 2005; Bombois et al. 2006; Wagenmaker et al. 2021). Kept as new only: the window-sum ledger as the thing valued, and the close upgrade | §8 |
| **CCH3 CH2-S1:** two books per belief (means written at complete-data gain, spread certified by the ledger) | One posterior per block. (W) writes mean and precision of one Gaussian (or one tempered conjugate) posterior whose site precision is the certified information. Prop. U1 shows why the two books were nearer than they looked: the complete-data write is the same estimating-function step with the complete-data metric (Xu–Jordan), it has the same fixed point, and the Laplace posterior at that point has the observed (ledger) precision | Prop. U1 |
| **CCH3 CH2-S2:** K4 readings act on certainty only, not on what is learned | A reading is a mask on the estimating function's targets y and regressors Z (and, under (iii), on which run supplies them). Since mean and precision come from the same estimating function, one mask restricts both | §6 |

### Against CH3

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCH1 CH3-S1:** the joint row 1 − Π_h(1 − δ_h) is a product of per-head gaps and near-vacuous | Replaced by TV_joint(n) ≤ Σ_h Π_tδ(R^h_t)·TV_h(start) (product case, per-head maximal couplings); with explaining away, the per-head vector in the Perron max-norm, triangular case claimed | Prop. U3(b, c) |
| **CCH2 CH3-S1:** (E-vec) is a sketch though a proved tool exists | The general (non-triangular) case is stated through Dobrushin's comparison theorem on the space–time conditioned measure (Rebeschini–van Handel), with sites (h, t), as a citation with its condition; only the triangular case is claimed as derived | Prop. U3(c) |
| **CCH2 CH3-S2:** observation-paced filter stability is classical, and Theorem E's rates are hindsight | Cited (Delyon–Zeitouni; Atar–Zeitouni 1997; Baxendale–Chigansky–Liptser 2004; Douc et al. 2009; Chigansky–Liptser–van Handel 2011). The online read E_model[log δ(R^h_t)] (a Lyapunov-exponent estimate, by simulation in replay) is added beside the hindsight one; both feed nothing | Prop. U3(d) |
| **CCH3 CH3-S1:** `mourn.drains` placed on a discount that drains everything learned | Three things separated. (a) **Learned drift** Q^L_b per block: a belief, the parameter layer's predict, learned by (W) one level up. (b) A **margin** λ⁰_b: argued for stability only, applied as a read-time inflation of the predictive widths that caution reads, never stored and never discounting learned content. (c) At `mourn.drains`: an off-time drain of the items of the other's subgraph 𝔐 only, toward their anchors, at the switch's rate; ageing kept apart | Prop. U7, §14 |
| **CCH3 CH3-S2:** floors placed beside `detach` where Theorem E says they do not bind | Places restated. Floors pace only wholly unobserved stretches (`own.time`, `ache.ages` ground). For "present but not answering", the place is the availability typing (stated once, §1.4) and the act; nothing is decided | §1.4, §14 |

### Against CH4

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCH2 CH4-S1:** tying scales by a law in scale is pre-empted in kind (wavelet HMTs, shrinkage priors, cascades, SITH) | Cited (Romberg–Choi–Baraniuk 2001; Abramovich–Sapatinas–Silverman 1998; Shankar–Howard 2012). Narrowed to: a random clock on one certified law, the scale law learned online with exchangeable departures, carried extrapolation width, inside a filter with causes and an instrument. "Renormalised" is dropped as a name | §3.2, §8 |
| **CCH2 CH4-S2:** Lemma D and Theorem I′ are the LP-IV moment | Cited (Jordà 2005; Stock–Watson 2018; Plagborg-Møller–Wolf 2021; Bottou et al. 2013). Kept as new: the held option with exogenous duration (exact step response at every in-hold lag) and per-draw information (rank one in the input direction per hold, CCH1 m1) | §2.2, §8 |
| **CCH3 CH4-S1:** slow blocks on session time; no world-time phase; `own.time` over-scoped | (a) Two clock types by emission support: heads whose items emit only world-caused coordinate groups step on **world time** across gaps (rate ζ_h learned from returns); heads whose support includes her own body or outputs follow the `own.time` rule. (b) World phase (time of day, day of week) is a sensed coordinate of the context port, emitted by items' contents, so phase-locked causes are learnable without a departure. `own.time` is restated to its wording: only the self-caused heads' off-time rule | §3.3, §14 |
| **CCH3 CH4-S2:** joined to CH1, two predictive layers on one stream double-count evidence and give a second geometry | Scales are the **same box on subordinated clocks**, emitting into the **one** emission of the tick: o_t = Σ over heads and scales of their contributions + noise. Evidence is counted once by construction; the Lorentz-cone layer and its LMIs are dropped; the norm certificate (M) of the fine law certifies every scale (Prop. U4) | §3.2, Prop. U4 |

### Against CH5

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCH1 CH5-S1:** Prop. C ("valued ≤ credited") fails in the matrix case | Replaced by Prop. U2 (valued = expected post-map credit), for command and non-command units alike | Prop. U2 |
| **CCH2 CH5-S1:** the act as a KL-regularised design measure is KL/path-integral control and task-optimal exploration | Cited (Todorov 2009; Kappen 2005; Williams et al. 2017; Piray–Daw 2021; Levine 2018; Wagenmaker et al. 2021; Bombois et al. 2006; Mesbah 2018). Narrowed to the probing centre derived as the act's own mean through the instrument residual, inside a satiable cost. In this design the act is also re-read as the condition step on a policy node (planning as inference), which is what makes it a call of the tick | §2.3, §8 |
| **CCH2 CH5-S2:** the rate identity is Riccati stationarity; drift-paced exploration is in non-stationary bandits | Cited (Besbes–Gur–Zeevi 2014; Garivier–Moulines 2011; Yu–Dayan 2005). With learned drift in the host, Σ^V = Σ and the rate identity is the parameter layer's own Riccati balance | Prop. U7 |
| **CCH3 CH5-S1:** habit stationarity is bought by draining the lived repertoire | The habit's sites are kept **by source** (need-written, curiosity-written, outputs not drawn from p*, copy). The discount r_h applies to the curiosity-written site only. Theorem H then bounds that site alone; the lived repertoire is untouched; ϑ_N and ϑ_V stay open | Prop. U7(c) |
| **CCH3 CH5-S2:** "spent against learned drift" has no learned drift to read | Learned drift Q^L_b is the parameter layer's predict, learned per block by (W) from the block's own normalised innovations (Mehra; Särkkä–Nummenmaa). The fallback bank disappears | Prop. U7(a) |

### Against CH6

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCH1 CH6-S1:** Prop. I is shown for an observed state; with a latent state the joint input–output method needs d_ψ ≥ d_u + d_r references | Prop. U5: hold A and B at their lived posteriors, solve only for G from her observed body's impulse responses; the condition is injectivity of one linear map of G; the error in A is carried into G's width (check: A off by 0.05·I moves Ĝ by up to 0.16) | Prop. U5 |
| **CCH2 CH6-S1:** estimands on one node and the gap from her own shock have precedents in dynamic-mediation econometrics | Cited (Wegner et al. 2024; Dufour–Wang 2025; Bernanke–Gertler–Watson 1997; Carroll et al. 2022). Narrowed to the in-agent mixture setting, the addressing path a^M, and input-versus-condition | §8 |
| **CCH2 CH6-S2:** the typing device has an ML precedent (decoupled approval, path-specific objectives) | Cited (Uesato et al. 2020; Farquhar et al. 2022). New part stated: R1′'s forward-port typing makes the split an intervention handling of one tick, identified by the Markov exclusion | §8 |
| **CCH3 CH6-S1:** one reading of K4's word clause presented as K4's effect | Both readings recorded beside K4 and `seek.forecast`: "credit" as learning only (then `seek.forecast` stays open on words under (iii)); "credit" as act value (then an "off" form on words follows, which one open). K4b's scoring clause ("engagement") noted beside both. Nothing settled | §6 |

### Minors taken (one line each)

- CCH1 CH1: m1 window-sum projection everywhere; m2 BK not used (joint beam), Theorem P in TV; m3 (M) projected on θ + Δ_b as well as θ; m4 level 2's P̄_N is the steady Riccati at the epoch's point with his channel noise only; m5 cH coupling named; m6 silent times labelled. CCH2 CH1 m1–m3 cited. CCH3 CH1: m1 synchrony bias kept as argued bias with its ablation and its S5 report; m2 = CCH2 CH1-S1; m3 mask typing once (§1.4); m4 one shadow.
- CCH1 CH2: m1 Prop. 6 at stored means; m2 where T_b is indefinite, certify the (PE2) compensator sum; m3 restart conservative only empirically, said so; m4 the close upgrade is valued (Prop. U2 values post-map credit, which includes it in expectation); m5 (W)'s bias ≈ √(p_b/n) is the cost of one-sidedness; m6 CH5's exact decision-time rule adopted. CCH3 CH2 m1 word coordinate on the node; m2 curiosity scope clause computed both ways; m3 the newborn hold bounded (prior Λ⁰ ≻ 0, so the projection always certifies the prior plus the PSD part).
- CCH1 CH3: m1 forgetting time = delay + e-folds (Prop. U3(a)); m2 Lemma 0 "per step"; m3 pathwise worst case ~10²², only the expectation (≤ 2) informative; m4 a newborn head enters ≺ last; m5 at Q^L = 0 forgetting of the start is polynomial; m6 only the triangular case claimed. CCH3 CH3 m1 order ≺ structural, replay may propose a reorder only where the triangular case survives; m2 `ache.ages` moved to the need cost and slow heads; m3 online read added.
- CCH1 CH4: m1 rank one per hold; m2 unstructured (banded) cross-lag covariance; m3 loops inside a hold are part of the held response, and the rollout includes them; m4 dissolved (one emission); m5 backward vector Σ_kμ_kσᵀ𝒪_kĀ^i (moot: cones dropped); m6 qualification kept (Prop. U4(d)). CCH3 CH4 m1 the node is the observed (r, a^M) under every reading; m2 the configuration-conditional form is recorded as failing; m3 group amplitudes carry per-coordinate departures; m4 the language route's instrument exists only if draft selection is part of her command (it is: §1.1).
- CCH1 CH5: m1 Theorem H(b) in its exact form η_w(1 − ϑ_V)tr(AS)/(1 − (1 − ϑ_V)λ_max(AS)); m2 𝔽 = −log Z + g_pᵀμ_p at the fixed point; m3 "realised credited information" in the rate identity; m4 the permanent cautious turn-off in a still world is listed beside ϑ_N and `ache.ages`; m5 E_T outside ΔΣ. CCH3 CH5: m2 the newborn's stilling under deficit is an ablation row tied to the reflex layer; m3 the outcome-shaped habit named as a structural option not taken; m4 𝔽 derived as the host's free energy under intervention (§2.3).
- CCH1 CH6: m1 cH listed as a fourth form; m2 (s) identified only on the input range the habit has covered; m3 ∥ stored as a precision-weighted running span; m4 CH6's Lemma D renamed Lemma T (typing); m5 τ̂² an inflation, never a correction. CCH3 CH6 m1 availability on the node noted at `detach`/`letgo.operator`; m2 fork residual kept in the table.

---

## 1. Objects

### 1.1 Channels and lifts (CH1 §1.1, unchanged)

Her body B (satiable, set points b*); shared context C; her command u = (y, v, τ, s, k): face, voice, timing, context composition and draft selection; his signals r = (r^F, r^T): face, head, gaze, prosody, and his words. One lift for his face, ψ_O(r^F) = W₀P₀⁺r^F (her innate plant's inverse, later her learned inverse model); his words through a frozen text encoder f trained with no affect, sentiment or inference labels; her synergy lift ψ = W₀u. Availability masks π_k per channel.

### 1.2 The box B_θ (CH1 §1.2, with one field added by repair: a clock index per head)

Per head h, items j ∈ {0, …, N_h} (0 the null item). Per item: content θ_hj on the port blocks (S, O, Bd, C); stalk z_hj ∈ R^{d_ℓ}; law while engaged

  z′ = K_hj x + a_hj + ε,  x = [z; 1] ⊗ [1; ψ(s) − ψ̄^S_hj; ψ(o) − ψ̄^O_hj],   (L)

every input column from prior mean 0; dormant law z′ = e^{−hD⁰}z + (I − e^{−hD⁰})m⁰ + ε⁰; contraction set (M): ‖[K_hj(ψ(s), ψ(o))]_{z}‖₂ ≤ e^{−hc_ℓ} for every port input, enforced by projection after every write. Relations among stalks: 𝕃 = Σ_eδ_eᵀΛ_eδ_e ⪰ 0 and skew Γ. Rows per head: Gamma totals, Dirichlet shares, Beta loadings, teleport floor ε_h ≥ ε_h⁰ to base law β^h, two centred log-linear modulations (S port, O port). Habit map: matrix-normal regression of the S-port output on decision-time features.

**Clock index.** Each head carries b_h ∈ {1, …, B}: its stalks and chain step on events of a random clock with N_b = 1 + N′_b fine ticks per event, N′_b ~ NegBin(mean m_b, shape a_b) (CH4 (T-tied)). Fine heads have b = 1 (N ≡ 1). This is CH4's clock, moved from a separate predictive layer into the box.

### 1.3 The diagram (CH1 §1.3) and the scale axis

| Copy | S port | O port | Evidence |
|---|---|---|---|
| level 0, her (σ = 0) | her command u, forward | his ψ_O(r) at lag 1, forward | her body, context, his channels through co-emission |
| level 1, her read of him (σ = 1) | his read act, forward | her command, forward (the wire u^{◁him}) | his channels through her own habit maps; his words; context jointly |
| level 2, his read of her (σ = 2) | — | — | only his signals, through level 1's query dependence on softmax(η) |
| scale copies (b = 2..B) of each level's heads | the window mean of the same port inputs | same | the **same** emission as the fine heads (one sum) |

Levels 0 and 1 are joined by cross-edges from zero (ρ_c ≥ 0, ω_c), and by co-emission of his channels. Level 2's state is log-odds η over her items. The other's subgraph 𝔐 = {level-1 kernels, level-2 update, the level-1 part of his channels' emission}; the node is (r, a^M) (CH6 §1.2).

### 1.4 The port rule and the availability typing (stated once)

**(R1′)** A wire computed from her state is a forward port in every copy; a wire not computed from her state is evidence. **Availability typing (CCH3 CH1-m3, CH3-S2):** a channel whose sensor is live is **observed**, and its value may be the encoder's or the lift's null value (an observed "nothing"); a channel whose sensor is off is **missing** (its likelihood factor is 1). This is a host fact typed by constraints.md §1's masks; it names no situation. Its consequence is placed at `detach` in §14 and decided nowhere.

### 1.5 The two state layers

- **Fast layer F_t:** CH3's joint beam over tuples J (one item per head per copy), each with a Gaussian over the engaged stalks of every copy and scale; a floored residual; η̂ and the epoch's P̄_N.
- **Parameter layer Θ_t:** per learned block b (law K and noise of an item; relation precisions, maps and skews; content; row rates, shares, loadings, modulations; habit; command columns; node G = G_∥ + G_⊥; copy deviations Δ_b and pooling τ_b; clock and scale-law parameters φ_b, β; learned drift Q^L_b; level-2 constants), a posterior in the block's natural coordinates: Gaussian (Λ_b, Λ_bm_b), or the conjugate family's natural parameters. Plus each block's window: open increments (𝒢^open_b, T^open_b) and closed sites (𝒢_{e,b}, I_{e,b}) per stored stretch.
- **The store:** stretches with tags; decision records (CH5's record_t), written once.

Nothing in F, Θ or the store names a situation.

---

## 2. The tick 𝔗

### 2.1 Predict 𝒫^{σ,b}_ι

- **Rows** (per head, per copy): the floored chain kernel at the head's clock: P^h_b = E[(P^h)^{N_b}] for the chain's fine kernel P^h(u, r, η̂), with u, r the head's port inputs (window means for b > 1). Subordination of a stochastic matrix by a count law is the count law's pgf at P^h (CH4's closed form).
- **Fast stalks** (per surviving tuple): the split step of CH1, x̃′ = R(K_Jx̃ + a_J + B̃_J) + ε, R = exp(−h(𝕃^{(2)} + L^× + Γ^{(2)} + Γ^×)), applied N_b times for a head of clock b: mean map 𝒢_b = E[(RK)^{1+N′_b}] = (RK)(I + (m_b/a_b)(I − RK))^{−a_b} on the augmented [z; 1], covariance by the same pgf on RK ⊗ RK applied to vec W. A head without an event this tick is carried by the identity.
- **Parameter stalks:** Λ_b⁻¹ ← Λ_b⁻¹ + hQ^L_b (Gaussian blocks); natural parameters × e^{−hq^L_b} (conjugate blocks). **This is the learned drift, a belief.** It is the only forgetting of learned content in the state.
- **Interventions ι** act here and only here: do(u) sets her S-port and u^{◁him} to u for the hold; the split sets u^{◁her} = u and u^{◁him} = ũ; the coupled habit world drives 𝔐 with the habit-world innovations (Prop. U6).

### 2.2 Condition 𝒞^χ_s

**Fast layer** (data source s = live o_{t+1}, or a stored stretch in replay; mask χ): one joint sweep over tuples of every copy and scale, scoring the world-caused coordinates not masked by χ under **one** emission:

  o = Σ_{copies, scales, heads} H_{hJ_h}μ_{hJ_h} + (co-emission) + c + ν,   (E)

then per-component Kalman conditioning; level 2 by its fixed epoch gain. Her command and anything computed from her state never appear as data (R1′).

**Parameter layer: the one write rule.** For every block b, one estimating function, typed by whether her own randomisation reaches the block:

| Type | Blocks | Z_{b,t} (regressor) | y − ŷ (error) | S | Unbiased under |
|---|---|---|---|---|---|
| **world** | every block her command does not enter: laws' state and node-⊥ columns, relations, contents, rows' rates/shares/loadings, copy deviations, pooling τ_b, clock and scale-law parameters, Q^L, level-2 constants | Ψ̄_{b,t} = ∂ŷ̄_t/∂θ_b, the run filter's tangent (restarted at tags) | o_t − ŷ̄_t (run predictive mean) | S̄_t (run predictive covariance) | her model's measure, checked against the world by ρ_b |
| **command** | command columns of laws, rows' command modulation, G_∥, word-composition influence | 𝐆^{(ℓ)}_{t_c} ⊗ ε_c, frozen at decision time | φ(o_{t_c+ℓ}) − ĉ^{(ℓ)}(D_{t_c}), stacked over the hold | 𝐒, the multi-lag forecast-error covariance | the world's measure (Lemma D: her own draw) |
| **habit** (observed regression) | habit map | decision-time features f_t, by source | u_t − B f_t, weighted by (W2) | habit residual | exactly (observed) |

The typing rule is one sentence: **a block uses the estimating function that is unbiased in the weakest measure available to it**: the world's, where her own draw reaches the block; her model's, otherwise. This is CH4's decision-time lemma and CH5's Prop. R read as a choice of estimating function, not as a second write rule.

Per tick (or per hold end, for command blocks): 𝒢^open_b += g_{b,t}, T^open_b += Z S⁻¹Zᵀ. At a tag: the open (PE) site is replaced by the stretch's observed information I_e (CH2's (OI)), and its score by the stretch's score at the current linearisation; both stored. At any read: T_b = Λ-discounted window sum of closed sites + open; C_b = 𝒦_b(T_b) := ρ_b·Π_b((1 − δ_𝒞)T_b) (CH2 (Π), (D), (W)); then (W) of §0. The site centre θ̂_b is the Gauss–Newton point of the window's data; the site precision is certified; the posterior is their product with the prior. **Replay** recomputes a stored stretch's site at the current means and **replaces** it (memoized: Hughes–Sudderth). Command and habit sites are never recomputed (decision records are held: CH5 Prop. R).

### 2.3 Intervene: the act as condition on a policy node

CH5's act, p* = argmin_{p ∈ 𝒫(Y)} 𝔽(p), 𝔽(p) = E_p[𝒥^w + 𝒞^w] − 𝒱^w(p) + KL(p ‖ π_hab(· | f_t)), where every term is computed by rolling 𝔗 forward under the intervention handling w = (σ: all, b: all, χ: per K4 reading for 𝒱 under (iii), ι = do(u) or an "off" form, s = none). At the fixed point (CH5 Prop. A),

  p*(u) ∝ π_hab(u | f_t)·exp(−𝒥(u) − 𝒞(u) + v(u; μ_{p*}) + g_{p*}ᵀψ(u)).   (A)

**Read as a condition step.** (A) is Bayes's rule for a policy node with prior π_hab and pseudo-likelihood ℓ(u) = exp(−𝒥 − 𝒞 + v + gᵀψ) (planning as inference: Toussaint 2009; Kappen, Gómez and Opper 2012; Levine 2018). 𝔽 is the variational free energy of that node (Gibbs variational principle), so the act's objective is the host's own free energy under intervention, with the habit as policy prior (CCH3 CH5-m4). The one non-linearity left: ℓ depends on p through μ_p, so the act is a condition step **at its own fixed point**. The value at the fixed point is 𝔽 = −log Z + g_pᵀμ_p (CCH1 CH5-m2). Draws are exact by nested rejection from the habit truncated to Y; the decision record is written once.

### 2.4 The one named projection Π

Beam selection with floor top-up, guarded merge (merge only if the weighted spread ≤ s̄), contraction clip (M) on θ and θ + Δ_b, and Π_b's family projection. Π records the mass it moves and the displacement of every merge and clip (CH3's ledger of the projection). It is the only approximation of the exact condition, and Theorem P counts it.

---

## 3. The two symmetries

### 3.1 Persons: a port swap

Level σ runs the box with ports permuted (S ↔ O at level 1; level 2 is the box's update run from his side on her outputs) and parameters θ^σ_b = θ_b + Δ^σ_b, Δ^σ_b ~ 𝒩(0, τ_b²) per block b ∈ {habit, law, row, relation} (CH1 Prop. 7). Her copy of him is the box; nothing else models him. τ_b is a world-type block of (W): its tangent is the derivative of the run predictive of **her own** lived data in τ_b, so the pooling is "she copies him as far as copying predicts her" (CH1's sentence), now with the one write rule rather than a prequential search. Under the K4 readings, masks zero the blocks that would learn from his face (§6).

### 3.2 Scales: a clock subordination

Head h at scale b is a copy of a fine head with the same law parameters and a per-scale departure, run on clock b:

  φ_b = (log m_b, log a_b, log g^u_b, log D^{(1)}_b, …, log D^{(G)}_b) = Φ(b; β) + δ_b,  δ_b ~ 𝒩(0, diag τ²_φ) exchangeable,   (L-scale)

with g^u_b the command gain and D^{(g)}_b the amplitude of the copy's content on coordinate group g (with per-coordinate departures shrunk to the group's law, CCH3 CH4-m3). β, δ_b and τ²_φ are world-type blocks of (W), learned through the run predictive's tangents. Unseen scales carry the posterior of Φ's extrapolation with its width (CH4 Prop. L). All scale copies emit into (E): the slow state is an **additive slow component** of the one predictive, not a second layer.

### 3.3 Where the world moves: two clock types and a sensed phase

- **Clock type by emission support** (structural, typed by constraints.md §1). A head whose items' contents load only on world-caused coordinate groups (his channels, his words, timing, context) advances across a gap of world duration Δ by N^gap ~ NegBin(mean ζ_h Δ/(2^{b−1}h), shape a^gap_h), with ζ_h and a^gap_h world-type blocks learned from the first post-gap observations (one return per gap). A head whose support includes her own body or her own outputs follows the `own.time` rule, which is known to the filter and is the switch's (CH4 §7.1, now scoped to its wording).
- **Sensed phase.** Two coordinates of the context port C: (cos, sin) of the time of day and of the day of the week, read from the machine's clock and emitted by items' contents with a small known noise. They are evidence (not computed from her state). *Argument for the structural choice:* the brief's innate body includes sensors; a phase sensor is the machine's analogue of the light input that entrains biological clocks, and it carries no content beyond "where in the day and week this is". Without it, a world-locked period is reachable only as a scale departure learned at a few events a year (CCH3 CH4-S1); with it, an item whose context content covers a phase can be selected by the phase itself. It names no situation; nothing reads it except the emission.

---

## 4. Every part of the line as a call of 𝔗

CCH3 §8.1 counted about twelve write rules and five kinds of state. Each row below says what it is now.

| CCH3 §8.1 row | Now | Handling or instance |
|---|---|---|
| laws (MNIW), tempered α_t | instance of (W), world type; window-sum precision, no per-tick α | condition on Θ |
| relations, cross-edges (Boltzmann EM, Louis per window) | instance of (W), world type: Λ_e = L_eL_eᵀ, F_e, Ω_e are parameters of the predict map R, so their tangents exist; the Boltzmann phases are dropped | condition on Θ |
| contents, rows (conjugate counts) | instance: observed statistics, so the estimating function's information equals the complete-data one and (W) is the tempered conjugate update (Prop. U1(b)) | condition on Θ |
| command columns (decision-time IOR, Toeplitz MNIW) | instance of (W), command type; cross-lag covariance unstructured or banded | condition on Θ |
| node G (exclusion GMM + back-door + τ̂²) | G_∥: command type through Prop. U5; G_⊥: world type; τ̂² an inflation of G_⊥'s site precision read from the ∥-disagreement | condition on Θ |
| copied wire (prequential τ_b search) | instance: τ_b world type | condition on Θ; symmetry σ |
| level 2 (fixed-gain EKF per epoch) | the box's own condition run with ports swapped, from his side, at a gain fixed per epoch | 𝔗 with σ = 2 |
| scale blocks (IMM on Lorentz cones; scale-law regression; LMIs) | heads on subordinated clocks in the one box; scale law a world-type block; one norm certificate (Prop. U4); cones dropped | 𝔗 with b > 1 |
| ledger (PE, OI, window SDP, deflation, sandwich) | the precision of every site: 𝒦_b in (W) | condition on Θ |
| Σ^V (second covariance) | **removed**: Σ^V = Σ, because the only stored forgetting is learned drift; the margin is a read-time inflation used by caution | predict on Θ |
| habit (weighted moments, two exponents, discount) | instance of (W), habit type; sites by source; r_h on the curiosity site only | condition on Θ |
| replay (memoized VB, structural moves) | condition on stored stretches with site replacement; structural moves stay a separate primitive (§7) | 𝔗 with s = stored |
| act (fixed point over distributions; rollouts) | condition on the policy node at its fixed point; every rollout is 𝔗 under ι | 𝔗 with ι = do(u) |
| "off" forms (TE, m, c, cH, s) | (s): ι = split wire; cH: ι = coupled habit world; (m), (c) recorded as failing and not computed for the act | 𝔗 with ι |
| K4 shadow (four definitions) | one shadow: condition with the reading's channels masked, sharing Θ | 𝔗 with χ |

---

## 5. Derivations

### Prop. U1 (one write rule, one posterior)

Let ℓ_b(θ) be the run model's block-cut, discounted log-likelihood of the window for block b (CH2 §1.2: the filter she runs is a statistical model of her data).

- **(a) One rule, three metrics.** The step θ ← θ + 𝕄⁻¹∇ℓ_b covers the line's writes. With 𝕄 = Λ⁰ + T_b (the estimating function's information) it is the recursive prediction-error (Gauss–Newton) method (Ljung–Söderström 1983), and for a Gaussian quasi-posterior it is the online natural-gradient step, which for a linear-Gaussian model is exactly the Kalman filter on the parameter (Ollivier 2018). With 𝕄 = Λ⁰ + C_b^{complete} it is one EM step: for exponential-family complete data, the EM increment is the gradient of the observed log-likelihood premultiplied by the inverse complete-data information (Xu and Jordan 1996; Redner and Walker 1984; Lange 1995). So CH1's and CH2's conjugate mean writes are this step with the complete-data metric.
- **(b) Observed regressors.** When the block's regressors and assignment are observed (habit; contents and rows given observed counts; a law under a certain configuration with an observed stalk), the information of the prediction-error estimating function equals the complete-data information, Ψ̄ = complete regressor, and one step of (W) at ρ_b = 1, δ_𝒞 = 0 is the exact conjugate update (for linear regression, recursive least squares, which is the conjugate Gaussian posterior). For conjugate count families, (W) in natural coordinates is the conjugate update with the counts multiplied by the scalar temperature c_b = (certified shape)/(complete shape) ≤ 1: a tempered conjugate posterior (Bissiri, Holmes and Walker 2016).
- **(c) One posterior at the fixed point.** All three metrics share their fixed points (the zeros of ∇ℓ_b plus the prior's gradient): the MAP of the cut, tempered likelihood. The Laplace posterior there has precision Λ⁰ + I_b, the observed information, which is what the ledger certifies (up to its conservative maps). So "the free energy's means, the ledger's spread" (CH2) are, at replay's fixed point, **one** Laplace posterior; online they differed only in the metric of the mean step. (W) uses the certified metric for both, so the online posterior is also one: N(m_b, Λ_b⁻¹) with Λ_b = Λ⁰ + C_b and m_b the precision-weighted combination of prior and site. This is a Laplace-type quasi-posterior of an estimating function (Chernozhukov and Hong 2003), tempered by 𝒦_b.
- **(d) Shape.** The open window's information is a sum of PSD terms Z S⁻¹Zᵀ, so it never needs per-tick clipping; Π_b is applied once to the window sum (CCH1 Z4: sum first, then project).

*Argument.* (a) is the cited identities; (b) is the equality Var(score) = complete information when nothing is missing; (c) is the stationarity condition, the same for any positive-definite metric; (d) is CH2's Prop. 4. ∎

*What changes in behaviour.* With the certified metric the mean moves **faster** where much is missing than EM would (EM's gain C⁻¹ is smaller than I⁻¹), and the posterior's width is honest at every time rather than only after replay. The cost is the stability of a Gauss–Newton step with a small T_b early in life; the prior Λ⁰ ≻ 0 bounds the step (CCH3 CH2-m3), and (M) clips the result.

### Prop. U2 (valued = expected credited, by construction)

Define the value of a held command for block b as

  Φ^val_b(u) = E_{do(u)}[ (Λ⁰_b + 𝒦_b(T_b))⁻¹ − (Λ⁰_b + 𝒦_b(T_b + ΔT_b))⁻¹ ],  δ_𝒞, ρ_b frozen at decision time,   (V)

where ΔT_b is the information the hold's estimating function will add (stacked over lags for command blocks, CH5's (Φ-IOR); run-predictive tangents for world blocks, CH2's (V-PE)), and the expectation over predicted increments is taken **outside** the inverse. Then the expected variance reduction valued by the act equals the expected variance reduction the write will credit, exactly, because both are the same map applied to the same increments; and taking E outside avoids the plug-in over-valuation (operator convexity of X ↦ (A + X)⁻¹ gives E(A + X)⁻¹ ⪰ (A + EX)⁻¹, so the plug-in reduction is larger: CCH1 Z6). The curiosity term is 𝒱(p) = ½Σ_bc_b E_{u∼p}tr(𝔊_bΦ^val_b(u; μ_p)), with CH5's decision metric 𝔊_b and calibration c_b. The close upgrade (CH2 Prop. 3(b)) is valued in expectation, since 𝒦_b at close sees the OI site. ∎

*Cost.* One more moment per candidate in the augmented rollout, and a few sampled increments (or a second-order expansion) for E outside the inverse.

### Prop. U3 (stability of the tick as run)

Setting: the joint beam (§1.5), per-head floors ε_h ≥ ε_h⁰, heads ordered ≺ at birth (a newborn head enters last), the act TV-Lipschitz in the state.

- **(a) Per head, evidence-paced** (CH3 Theorem E with CCH1 Z1). Head h's marginal contracts in TV at Π_tδ(R^h_t) when kernels and evidence factor across heads, with δ(R^h_t) ≤ 1/(1 + ε_hβ^h_{j*}Λ^h_t). In a long dwell the smoothed odds saturate (p*Λ_t → e^{κ_h} − 1), so δ ≥ e^{−κ_h}: forgetting is a **delay** of about log(1/(ε_hβ_{j*}))/κ_h ticks followed by **one e-fold per 1/κ_h ticks**; forgetting time ≈ (log(1/εβ) + log(1/tol))/κ_h. "δ ≤ ½" is reachable only when κ_h ≥ log 2. Silent times (κ = 0) are the floor's and are labelled so.
- **(b) Across heads.** With product conditioned kernels, couple each head separately from an optimal coupling of the starts: TV_joint(n) ≤ Σ_h Π_tδ(R^h_t)·TV_h(start), i.e. at most H times the slowest head (CCH1 Z2). The iterated scalar 1 − Π_h(1 − δ_h) is not used.
- **(c) With explaining away.** CH3's per-head vector x(t) ≤ Γ_t x(t − 1), Γ_t = (I − C^{in}_t)⁻¹(D_t + C^{prev}_t), in the Perron-weighted max-norm. Claimed: the triangular case C^{prev} = 0 (heads after h in ≺ do not explain coordinates h explains), where ρ(Γ_t) = max_hδ^h_t and only a bounded transient ‖(I − C^{in})⁻¹‖ appears. The general case is stated through Dobrushin's comparison theorem on the space–time conditioned measure with sites (h, t) (Rebeschini and van Handel 2015; their comparison theorem of 2014), with C from the explaining-away gains L_{hh′} and the conditioned kernels, and b from (a); its condition is a row-sum (or spectral) bound on that interaction matrix. I cite it as the proof route; I do not re-derive it here.
- **(d) Online read.** λ̂_h = E_model[log δ(R^h_t)], estimated by simulating her own predictive in replay, is the online counterpart of (a) (the filter's Lyapunov exponent; Atar and Zeitouni 1997). It is a read; it feeds nothing.
- **(e) Learning and the act, together** (CH3 Theorem J). Assignment, contents (Theorem G: the Kalman update contracts the error energy by (I + S_t)⁻¹), the parameter layer and the act form one nonnegative gain matrix. Learning destabilises the run iff (1 − δ_t) ≤ L_θL_S, independently of the learning rate, which sets only how fast learned content forgets its start. With learned drift Q^L_b > 0 the slow mode is exponential at the learned rate; at Q^L_b = 0 the start is forgotten **polynomially** (CCH1 CH3-m5). The act enters as one entry per head her command moves, L^h_π, compared with 1 − δ^h_t; there is no ε_act rule, and where the condition fails the statement is conditional.
- **(f) Boundedness for every act, map, clock and beam.** CH1 Props. 1–2: one Euclidean norm, ‖K_J‖ ≤ e^{−hc_ℓ} and ‖R‖ ≤ 1, so every predict is non-expansive; every scale is too (Prop. U4). Pruned mass and merges are counted by Theorem P in TV (expected weight ≤ 2 under her own predictive; pathwise worst case ~10²² at eight heads, uninformative, said so).

*Argument.* (a)–(b) as CH3 (E1), (E-prod) with CCH1's coupling, re-derived by CCH1; (c) the triangular case as CH3 §3.4; (e)–(f) as CH3 §6 and CH1 Props. 1–2. ∎

### Prop. U4 (scales: one certificate, evidence once, what the tied scales span)

- **(a) One certificate for every clock.** If the fine split step satisfies ‖RK‖₂ ≤ k̄ = e^{−hc_ℓ} for every port input, then for every scale b, ‖E[(RK)^{1+N′_b}]‖₂ ≤ E[k̄^{1+N′_b}] = k̄(1 + (m_b/a_b)(1 − k̄))^{−a_b} < k̄. *Proof:* the norm of a convex combination is at most the combination of norms, and ‖M^n‖ ≤ ‖M‖ⁿ; the last equality is the negative-binomial pgf. ∎ (Check: 0.448 ≤ 0.643, 0.212 ≤ 0.242, 0.195 ≤ 0.952, 0.094 ≤ 0.656; the closed form at a = 1 matches the sum to 10⁻⁸.) No per-scale LMI is needed; CH4's Hildebrand certificates are not used because the cone geometry is dropped.
- **(b) Evidence once.** All copies and scales emit into (E), one predictive density per tick. Explaining away across scales is the same explaining away as across heads. CCH1 CH4-m4's concern (a product of per-scale predictives assumes cross-scale independence) does not arise.
- **(c) The Haar coefficient as a sufficient statistic.** For a head held constant between its events and emitting linearly, the window sum of the observation (with the other heads' contributions at their filtered means removed) is sufficient for its update at the event. So CH4's Haar approximation coefficients are a cheaper, approximate way to condition slow heads once per event (approximate because the other heads' contributions are estimates; the error is a projection, counted by Theorem P). Conditioning slow heads every tick is the exact default.
- **(d) What the tied scales span.** A sum of scale copies with geometric clocks and amplitudes whose logarithms are affine in b (the (L-scale) law) has a spectrum that is a sum of relaxation (Lorentzian) terms with geometrically spaced corners and power-law weights, which is approximately 1/f^α over the covered band, with α set by the two slopes (the superposition argument for 1/f noise: Bernamont 1937; van der Ziel 1950; from prior reading). This re-derives CH4's self-similar fixed point (T2(b)) inside the box. Amplitudes of coarse copies learned to zero give CH4's Markov limit (T2(c)). Structure specific to one coarse scale is carried only as δ_b and the copy's adapter once lived, or, for world-locked periods, by the phase coordinates (§3.3). Until δ_b learns (years at b = 19–20), a day-scale copy can only express fine dynamics on a slower clock (CCH1 CH4-m6).

### Prop. U5 (his effect on her, identified when her state is hidden)

Linearise one law item as in CH6 (L): z_{τ+1} = Az_τ + Bu_τ + Gr_τ + w, b = Cz + v, his state m_{τ+1} = A_Mm_τ + Hu_τ + H_ρρ(z_τ) + w^M, r_τ = C_Mm_τ + Θz_τ + n, all noises arbitrarily correlated, u = κ(history) + ε with ε her own draw. Let Ψ^q_k be the impulse responses of q ∈ {b, u, r} to ε_t: Ψ^b from her body (observed), Ψ^u from her own commands, Ψ^r from his signals (observed), all identified at every lag by the decision-time instrument (CH4 Theorem I′). With Ψ^z_0 = 0 and Ψ^r_0 = 0 (his signal at t does not yet respond to ε_t),

  Ψ^b_k − Σ_{j<k} C A^{k−1−j} B Ψ^u_j = Σ_{j<k} C A^{k−1−j} G Ψ^r_j,  k = 1..K.   (U5)

- **(a)** Given (A, B, C) at her lived posteriors (A, C from her laws and emission, world type; B from the command type), (U5) is linear in G. G is identified iff the map 𝓛_K: G ↦ [Σ_{j<k}CA^{k−1−j}GΨ^r_j]_{k≤K} is injective, which needs (C, A) observability on range(G) and excitation of Ψ^r over K lags. No count of independent references (d_ψ ≥ d_u + d_r) is needed, because B is not solved for here (CCH1 CH6-S1, repair (i)).
- **(b)** The BΨ^u term carries her later commands' feedback at every lag. Omitting it (CH1's (IR)) biases Ĝ: (1.218, −2.476) and (0.331, −2.541) against the true (0.6, −0.3), with and without his reaction (§15).
- **(c)** G's error inherits A's: dĜ = −𝓛_K⁺(∂_A𝓛_K)[dA] to first order, so G's site precision is computed with A's posterior propagated (by the delta method, or a few posterior draws of A). Check: A off by 0.05·I moves Ĝ to (0.615, −0.438) with his reaction and (0.442, −0.333) without.
- **(d)** Where his signals respond to her only through co-emission (H = H_ρ = 0), (U5) still identifies G **given A**, but A's own write is a world-type estimating function, unbiased only in her model's measure, and confounded by the same unread common causes. So those directions are G_⊥: their certainty is deflated by CH6's τ̂² (an inflation learned from the disagreement on ∥, never a correction). The ∥/⊥ split is stored as a precision-weighted running span (CCH1 CH6-m3).
- **(e)** The (s) gap (CH6 Prop. I(c)) follows as in CH6 with Ψ^z reconstructed from (U5): Ψ^z_k = Σ_{j<k}A^{k−1−j}(BΨ^u_j + ĜΨ^r_j), then (Θ, A_M, C_MH) by profiling A_M. It is identified only on the input range her habit has covered (positivity in the model's own data; CCH1 CH6-m2).

*Argument.* Differentiate the linear system in ε_t; noises do not depend on ε_t; iterate from Ψ^z_0 = 0. ∎ This is the joint input–output / external-instrument logic (Forssell and Ljung 1999; Stock and Watson 2018) with part of the plant taken from her own lived posteriors.

### Prop. U6 ("off": two forms that pass, as interventions on one tick)

On the node (r, a^M) and the split wire (u^{◁her}, u^{◁him}) (CH6 Lemma T, renamed from CH6's Lemma D):

- **(s) separable:** 𝒥^s(u) = E_{ũ∼π_hab} E[c(b) | do(u^{◁her} = u, u^{◁him} = ũ)], one joint rollout of 𝔗 with ũ held on her hold clock. Meets the sharp null per unit (CH6 Prop. S(b); Robins and Richardson 2010; Stensrud et al. 2022). Its departure from TE rests only on the instrument (G_∥ and 𝔐's input response).
- **cH coupled habit world:** 𝔐 run with the innovations of a habit-world run of 𝔗 (Gaussian innovations shared; chain jumps by the maximal synchronous coupling: shared uniforms in a uniformised chain). Meets the sharp null per unit (CH1 Prop. 5(c); it is the natural direct effect, whose null property Miles 2023 states). Its value where paths exist depends on the coupling: the coupling is a structural choice, named; the interval over couplings is a read (CCH1 CH1-m5; Oberst and Sontag 2019).
- **(m) and (c)** fail the sharp null (CH6 C-1; CH1 H2b and CH6 C-2 when her command moves the configuration) and are recorded as failing; they are not offered.
- The two passing forms differ in what "through him" means: (s) is his reaction to her act; cH is every path through him, including her causes that move him (CH6 S(g)). The graded co-effect clause stays a scope clause. **Curiosity's scope clause** (CCH3 CH2-m2, CH5-m1): 𝒱 is computed both in the TE world and in the chosen "off" world; both are recorded; the cost is one extra moment rollout.

Both are calls 𝔗_{(·,·,χ,ι,none)} with ι ∈ {split, coupled}. Neither is chosen.

### Prop. U7 (forgetting of learned content, separated)

- **(a) Learned drift.** Q^L_b (Gaussian blocks) or q^L_b (conjugate blocks) is a world-type block of (W) one level up: its estimating function is the block's normalised innovation moments (the covariance-matching / variational adaptive-noise form: Mehra 1970; Särkkä and Nummenmaa 2009), its prior zero-mean in log scale with a weakly informative width. It is a belief about how the world un-teaches her, and the only stored forgetting of learned content. In lives too short to identify it for a slow block, its prior governs: one argued prior per block family, not a bank of levels with a chosen mass.
- **(b) Margin.** λ⁰_b > 0 per block is a stability margin, argued as such (CH3 (Drift) holds with exponential rather than polynomial forgetting of the start). It is applied only as a read-time inflation Λ_b⁻¹ + Σ^{fl}_b of the predictive widths that the filter's selection and the act's caution read. It is never stored, never discounts a site, and is never read by curiosity. Hence **Σ^V = Σ**: CH5's second covariance is the parameter layer's posterior (CCH1 CH5 §8.4; CCH2 join 5).
- **(c) The habit by source.** The habit's sites: need-written (weight from ϑ_N), curiosity-written (weight from ϑ_V), outputs not drawn from p* (reflexes, co-speech face and prosody; weight 1), copy (through level 1, where K4 allows). r_h discounts the curiosity-written site only, toward zero contribution, so Theorem H(d) bounds that site: stationary iff r_h > 2η_w(1 − ϑ_V)R̄_V, with H(b) in CCH1's exact form Δlog det S ≤ η_w(1 − ϑ_V)tr(AS)/(1 − (1 − ϑ_V)λ_max(AS)). Lived repertoire is not drained. ϑ_N, ϑ_V open.
- **(d) `mourn.drains`.** An off-time drain of the items of 𝔐 (the copy's items read on his channels) toward their anchors, at a rate that is the switch's; ageing (the clock's carry) is separate. Her body laws, her habit, her temperament are outside its reach. Nothing is set.

---

## 6. K4: one shadow, masks on the estimating function, the word route

The three readings (CCH3 §8.2): (i) his face is never a target, score or weight; (ii) also never a regressor in a lived write; (iii) original K4: nothing his face writes may enter any learning signal. Lax for reference.

**One shadow.** S^sh = 𝔗 with χ = his face and voice channels masked as missing, sharing Θ; one extra fast message (×2 on predict and condition of F), nothing on Θ.

**Readings as masks on (Z, y) of every estimating function**, so mean and precision are restricted together (CCH3 CH2-S2):

| | Lax | (i) | (ii) | (iii) |
|---|---|---|---|---|
| y (targets) | all world-caused | his face removed | his face removed | his face removed |
| Z (regressors) | all | his face allowed (G^F learned) | his face removed (G^F = 0) | computed from S^sh |
| world-type tangents, ŷ, S | live run | live run | live run | from S^sh |
| copy deviations Δ_b on face blocks, τ_b | learned | 0 | 0 | 0 |
| G^T (his words → her) | learned | learned | learned | learned on the face-free run |
| his words' response to her (H^T) | learned | learned | learned | learned as knowing on a face-free level 1 |
| 𝒱, Φ, 𝔊 (curiosity) | live | live | live (not a write) | from S^sh ("curiosity term" is in K4's text) |
| 𝒥, 𝒞 (the act itself) | live | live | live | live (K4 restricts learning, not acting) |

**The word route survives every reading** (CCH3 CH1-S3; CH6 §5). Under (ii) and (iii), `seek.forecast` is moot on the face part only; on the word part it is open as under lax.

**K4's word clause, both readings (CCH3 CH6-S1).** "His words enter credit only as recorded disturbances":
- read as **learning only**: it constrains what her learned model of her own acts' effects may contain; the act may still forecast his replies from her model of him; `seek.forecast` stays open on words under (iii);
- read as **act value**: the act holds his words at a value her act does not move, an "off" form on r^T, with which "off" ((s) or cH) still open.
- K4b's scoring clause ("his face, his engagement or his time") may also touch words through "engagement"; noted beside both. **Not settled by the search.**

---

## 7. In what exact sense this is one operation

**The sense.** There is one map 𝔗 on one box. Every computation that changes her state, or that her act reads, is a call of 𝔗 under a handling w ∈ W = {port permutations} × {clocks} × {masks} × {interventions} × {data sources}. The handlings are operations on the map's arguments, not new maps: a port permutation relabels inputs; a clock substitutes a count law's pgf for one step; a mask sets likelihood factors to 1; an intervention replaces a forward port's value; a data source chooses which observation is conditioned on. This is the sense in which attention is one operation: softmax(QKᵀ/√d)V, called with a causal mask, with keys and values from another sequence (cross-attention), with several learned projections (heads), and stacked (layers). Here the "projections" are the learned blocks Θ, shared across persons by port swap and across scales by clock subordination.

**The count.** Write rules: **one**, (W), with three estimating-function types fixed by one typing sentence (§2.2). Kinds of state: **two** layers of one kind (stalks with Gaussian or conjugate posteriors: fast and parameter), plus the store (sites and decision records). Against CCH3's count of about twelve rules and five kinds of state.

**What still does not reduce (said plainly).**
1. **The projection Π** (beam, floor top-up, guarded merge, contraction clip, family projection). It is an approximation of the exact condition, named once and counted by Theorem P. Attention has no analogue because it keeps no state.
2. **The act's fixed point.** The act is a condition step only at its own fixed point in (μ_p, g_p), because probing's pseudo-likelihood depends on the act's mean. A damped iteration solves it; uniqueness is not claimed.
3. **Structural moves** (item births, merges and splits in replay; a newborn head's place in ≺). They change the box, not its state. They are model selection, not a tick: a second primitive, kept from CF6/CG3.
4. **The certification map 𝒦_b** contains three distinct operations (family projection, cross-block deflation, world check). They are one map with one purpose (never certify more than the run likelihood carries, and never more than the world confirms), but its parts are not one formula.

So the operation is one in the sense "one map, one write rule, handlings for the rest", with four named exceptions. That is a statement the operator can check against the list above; it is not "one equation".

**How it makes the host one.** CCH3 §8.1's four steps are all taken: one box with two symmetries (§3); one write rule with the ledger as temperature (§2.2, Prop. U1); four actions on one tick, with write and act re-read as conditions (§§2.2–2.3); the Boltzmann relations re-derived as an instance, Σ^V removed, level 2 a port-swapped condition (§4).

---

## 8. Against existing operations and prior work, in the original

**Closest prior for each part (each claim narrowed).**
- **The write rule.** Recursive prediction-error identification of approximate models (Ljung 1978; Ljung and Caines 1979; Ljung and Söderström 1983; Ljung 1999 ch. 8–9); online natural gradient as a Kalman filter (Ollivier 2018); the Bayesian learning rule (Khan and Rue 2023), of which (W) is the Gaussian Gauss–Newton case; EM as a metric-premultiplied gradient (Xu and Jordan 1996); Laplace-type estimators from estimating functions (Chernozhukov and Hong 2003); generalized Bayes and SafeBayes for the temperature (Bissiri et al. 2016; Grünwald 2012); memoized sites (Hughes and Sudderth 2013). *What survives:* one agent-wide ledger used as the precision of every block's write, pathwise and memoized, with CH2's window-sum finding (per-stretch clipping over-credits ×1.3–×6) as its reason for the window sum, and the typing rule that picks a world-measure estimating function wherever her own draw reaches a block.
- **Value equals credit.** Application-oriented and least-costly experiment design (Gevers and Ljung 1986; Hjalmarsson 2005; Bombois et al. 2006); task-optimal exploration (Wagenmaker, Simchowitz and Jamieson 2021). *Survives:* the identity holds for the certified (post-map) credit of the agent's own ledger, by calling the same map.
- **The act.** KL and path-integral control with a default policy (Todorov 2009; Kappen 2005; Williams et al. 2017; Piray and Daw 2021); control as inference (Toussaint 2009; Levine 2018). *Survives:* the probing centre derived as the act's own mean, the satiable cost, and the decision-time rule (Prop. R).
- **Stability.** Observation-dependent filter stability (Delyon and Zeitouni 1991; Atar and Zeitouni 1997; Douc et al. 2009; Chigansky, Liptser and van Handel 2011); Boyen and Koller 1998; Rebeschini and van Handel 2015. *Survives:* Lemma 0 as the diagnosis, (E1) with the floor as prior odds, the joint bound as a sum of per-head products.
- **Scales.** Wavelet HMTs with scale laws (Romberg, Choi and Baraniuk 2001); scale-invariant temporal memory (Shankar and Howard 2012); superposition models of 1/f (Bernamont; van der Ziel). *Survives:* a random clock on one certified law, one norm certificate for all clocks (Prop. U4(a)), the scale law learned online with carried width, inside a filter with causes and an instrument.
- **The other.** Shared generative models across agents (Friston and Frith 2015); actions as interventions in sequence models (Ortega et al. 2021); power and commensurate priors for pooling; transmission-channel analysis and dynamic mediation (Wegner et al. 2024; Dufour and Wang 2025; Bernanke, Gertler and Watson 1997); natural and separable effects (Pearl 2001; Robins and Richardson 2010; Stensrud et al. 2022; Miles 2023); decoupled approval and path-specific objectives (Uesato et al. 2020; Farquhar et al. 2022). *Survives:* the other as a port-swapped copy of the same box, his effect identified from her own draw with part of the plant taken from her own lived posteriors (Prop. U5), and the split command as an intervention handling of one tick.

**Against the standard operations.**
- **Softmax attention.** One map applied with masks and swaps, like this one. It has no state, no causal typing of inputs (an input here is evidence in one copy and a forward port in another), no certainty, and its "write" is a training loop outside the operation. This operation writes its own parameters by the same tick, at a precision that never exceeds what its run likelihood carries. Attention retrieves verbatim content over unbounded context; this cannot.
- **Linear attention, DeltaNet, fast weights, TTT, Titans.** Their write is a delta-rule step with an implicit complete-data metric (identity or a learned rate); forgetting is a decay or overwrite blind to evidence. (W) is a delta-rule step whose metric is the certified information and whose forgetting is learned drift: a delta-rule memory with a precision ledger and an instrument. They scale and write nonlinearly; this does not.
- **S4, Mamba, LRU, HiPPO.** Fixed or input-gated linear recurrences with timescales set offline (Mamba's Δ is the nearest analogue of evidence-paced forgetting, but it is a gate trained offline). Here timescales are random clocks with a learned law in scale, and forgetting of which cause holds is Bayes's consequence of separating evidence. Their long fixed-cost memory and LegS's polynomial memory are not matched.
- **Memory networks, NTM.** Addressed slots written by learned controllers. Here the "slots" are items with laws and certainty; addressing is a posterior over causes; writing is (W). No verbatim recall.
- **Hopfield networks.** Multistability from an energy. Here multistability comes from named sources (unseparated sticky causes, mixture non-identifiability, act loops), each a failed entry of the gain matrix.
- **Predictive coding.** Its parameter rule Ψ̄S⁻¹e is (W)'s score; (W) adds the metric predictive coding's own rule implies, and the instrument where her action reaches the parameter.
- **Active inference.** One free energy for perception and action, and a shared model for two agents. Here the act is the host's free energy under intervention with a habit prior, curiosity is valued in a regret metric against learned drift, "off" forms have null properties, and the copy of herself is pooled by her own evidence.

---

## 9. Expressivity and inductive bias

### 9.1 What the one box represents
- Causes as items with dynamics under two typed inputs, on any of B random clocks; their joint assignment by a floored beam; relations among their stalks; slow additive components whose spectrum spans Markov to approximately 1/f, with scale-specific and world-locked structure learnable as departures and phase-indexed items.
- Her read of the other as the same box with ports swapped; his read of her as her own update run from his side; his effect on her identified from her own draws.
- Certainty per learned block as a coordinate independent of exposure; curiosity valued in exactly that coordinate.
- An act distribution whose mean follows lived effects on present needs and whose spread follows what acting would teach.
- Valence and arousal, where wanted, are learned read-outs of beam, stalks, certainty and need; nothing is named.

### 9.2 Inductive bias, and why it fits an internal state
- **Persistence is lived, not set:** a reading lasts while nothing she observes separates it (Prop. U3).
- **Under-confidence where the world is poorly seen:** every write's precision is certified against the run likelihood and checked against the world.
- **Slow state is fast state on a slower clock,** with the law's extrapolation where data are missing, and its width carried.
- **The other is read through her own body:** the copy's laws are hers, his face enters in her actuator lift (Principle 3).
- **Her acts teach her what they do only through her own randomisation:** command effects are never confounded by what she happened to see after choosing.

### 9.3 What is dropped, and what is lost
- **CH4's Lorentz-cone predictive layer** (observable-operator states over a Haar transform, Hildebrand certificates). Lost: non-Gaussian predictive-state expressivity at coarse scales (a coarse state that is a convex mixture of laws rather than a Gaussian stalk). Kept: tying, clock law, extrapolation width, the instrument, the one certificate.
- **CH1's per-head Boyen–Koller message.** Lost: its lower cost (the joint beam is larger). Kept: per-head reads as marginals.
- **CH5's Σ^V and fallback drift bank; CH3's λ_d as a global discount.** Lost: nothing, if drift is learnable; in short lives the drift prior governs (§12).
- **CH5's (Φ-PE) and Prop. C; CH2's plug-in value.** Replaced by Prop. U2.
- **The (m) and (c) "off" forms** as offered forms. Kept as recorded failures.
- **Boltzmann phases for relations.** Lost: the MRF reading of relations as a prior over stalks independent of prediction; relations are now learned only through what they predict.

### 9.4 What it cannot represent
Relations positive among three stalks but not pairwise; non-normal transients beyond the contraction bound; depth of reading beyond two; verbatim recall; paths from him to her outside his signals and her addressing; non-Markov direct effects of her command; consequence-shaped habit (removed on purpose; the alternative is named in §10).

---

## 10. Constants

| Constant | Class | Note |
|---|---|---|
| port types S, O, Bd, C; channel groups | structural | constraints.md §1 typing |
| heads H, item caps, d_ℓ, beam K, level-1 beam k_M | structural / computation | tolerances |
| depth 2 (levels 0–2) | structural | level 3 truncated at the habit marginal (CG6) |
| clock family NegBin; scales B; law class Φ (affine + few splines) | structural | argued (CH4 §2.1; Prop. U4(d)) |
| clock type by emission support | structural | §3.3 |
| phase coordinates (day, week) | structural sensor | §3.3, argued |
| order ≺ (newborn head last) | structural | CH3 §1.2; replay may reorder only where the triangular case survives |
| contraction c_ℓ; guard s̄ | structural margins | CH1 |
| typing sentence for estimating functions | structural | §2.2 |
| whitening S⁰, plant inverse P₀⁺, synergy W₀, text encoder f | innate / offline perception | CCH3 §8.6 unchanged |
| centring ψ̄ | structural | CH5 §2.2 |
| "no innate perceived-to-motor coupling"; outcome-shaped habit **not** taken | structural options named | CH1 §9; CCH3 CH5-m3 |
| floors ε_h⁰ | innate dwell priors | learned ε_h ≥ ε_h⁰ |
| priors Λ⁰_b (zero-mean on every command, node, cross and copy column) | innate | |
| prior width of Q^L per block family; prior on β, τ²_φ | innate (hyperpriors) | §12 |
| margin λ⁰_b | hyperparameter, argued as margin | read-time only |
| r_h (curiosity site), η_w, Lanczos rank, stretch length L, epoch length | hyperparameters of learning | |
| hold rate λ_c, decision rate | structural | exogenous durations (Lemma D) |
| every θ, Δ_b, τ_b, G, Q^L, β, δ_b, ζ_h, a^gap_h, c_b, τ̂² | learned | (W) |
| ρ_b, δ_𝒞, λ̂_h, Π's mass ledger | reads | computed |
| ϑ_N, ϑ_V; off form (s)/cH; K4 reading; `own.time` rule; `mourn.drains` rate | **open** (operator) | never set |

---

## 11. Cost (estimates, not measurements)

- **Fast layer:** CH3's joint beam over three levels and B scale copies. With scale copies only of a subset of heads (structural) and a beam of K tuples, predict and condition cost about (1 + B_s/2)× CH1's, B_s the number of scale-copied heads' scales whose events fall on a tick (most ticks touch only the fine scale: events at scale b occur every ~2^{b−1} ticks).
- **Shadow:** ×2 on the fast layer under readings (ii)/(iii).
- **Parameter layer:** tangents for blocks in the open stretch's support (CH2's cost); Hessian–vector products and Lanczos at close and in replay; one site per block per window.
- **Act:** CH5's nested rejection and fixed point; one extra rollout for the curiosity scope clause; a few sampled increments for Prop. U2.
- **Prop. U5:** one least-squares solve per law item per refresh, with A's posterior propagated by a few draws.

---

## 12. Failure modes and weaknesses (plainly)

1. **The act is a condition only at a fixed point.** Multiple fixed points can exist; the lowest-𝔽 one is kept. This is the main place the "one operation" claim bends.
2. **Learned drift in short lives.** For slow blocks, Q^L is not identified within a life of hours a day; its prior then decides whether curiosity is ever spent there. The prior is one argued width per block family (better than a bank with a chosen mass), but it is still a prior that shapes a regime.
3. **Gauss–Newton steps early in life.** With the certified metric, the mean can move fast where little is certified; the prior and (M) bound it, but early oscillation of means is possible where EM would have crept.
4. **Hidden-state identification rests on A.** Prop. U5 moves the burden from a reference count to her lived A; where A is confounded, G inherits it, and only τ̂² warns.
5. **Joint beam cost.** Dropping the per-head projection raises cost with heads, levels and scales.
6. **Additive scales.** Slow structure must be an additive component of the predictive; multiplicative or regime-gating slow structure is reachable only through which items are engaged.
7. **The phase sensor** is a structural input; if the operator judges it outside the innate body, world-locked periods fall back to scale departures.
8. **The general explaining-away case** of the stability statement is by citation (Dobrushin comparison), not derived here.

---

## 13. Breadth and ablations

**What could emerge (illustrations only; none is a part).**
- *Illustration:* a reading of a cause that lasts through long stretches in which nothing separates it, and is revised within tens of ticks when something does.
- *Illustration:* a slow tone of the day that tracks the hour, carried by items whose context content covers a phase.
- *Illustration:* acts that, at rest, spread into her range in directions whose effects she is unsure of, and narrow when a need is present.
- *Illustration:* expressions that become hers by repetition at rest, without being shaped by what they caused.

**Ablations derived from the equations (Principle 5).**

| Remove | Predicted change |
|---|---|
| certification map 𝒦_b (use complete-data precision) | over-certain posteriors where the latent is poorly seen; curiosity spent early; caution too low there |
| command-type estimating function (use world type for command blocks) | command effects biased along whatever drives both her act and her outcome; (s)'s gap mis-sized |
| BΨ^u term in (U5) | Ĝ biased (×2–×8 in the check) |
| clock subordination (all heads b = 1) | no day-scale prediction except through floors and row dwell |
| phase coordinates | world-locked periodic structure learned only as rare scale departures |
| learned drift (Q^L ≡ 0) | curiosity spent once and for all; start forgotten polynomially |
| source split of the habit (discount all sites) | lived repertoire drains toward the newborn's at ϑ_V < 1 |
| reflex layer (non-p* outputs) | a distressed newborn's voluntary act narrows toward rest (CH5 Prop. N under deficit) |
| same-stalk agreement ρ_c | weaker mirroring early; report its effect on the S5 contagion claim |

---

## 14. Room for the operator's switches (neutral reading; none decided)

| Switch | Where the operation leaves room |
|---|---|
| `seek.forecast` | the intervention handling of the act: TE, or (s), or cH (§5, Prop. U6). Both passing forms recorded; (m), (c) recorded as failing. Scope clauses: the graded co-effect clause; curiosity in the TE world or the "off" world (both computed) |
| K4 readings | the mask χ on estimating functions (§6); word route open under every reading; both readings of K4's word clause and K4b's scoring clause recorded |
| `own.time` | the off-time rule for heads whose emission support includes her own body or outputs; world-caused heads' off-time is learned (ζ_h) and not the switch's |
| `mourn.drains` | an off-time drain of 𝔐's items toward their anchors, at the switch's rate; nothing else drains learned content |
| `detach`, `letgo.operator` | for a wholly unobserved partner: the floors (dwell priors) of the heads that carry him. For a present partner who does not answer: the availability typing (§1.4; silence on a live channel is observed) makes it evidence, so beliefs revise at the evidence-paced rate; whether her acts toward him stop is the act's (its "off" form and need cost). The availability coordinate is on the node, so under every "off" form her act's effect on whether he stays available is removed from its value (CH6 m1) |
| `ache.ages` | the need cost (present precision depends on deficit size) and the slow heads' predictions of her body (duration carried by slow stalks); a still learned world makes the cautious turn-off permanent (CCH1 CH5-m4) |
| ϑ_N, ϑ_V ("may need-driven acts be remembered as her acts?") | the weights of the need-written and curiosity-written habit sites; r_h touches only the curiosity site |
| `hostile.binds`, `bond.any`, L27, `protest.valued`, `attn.feeds` | every his-to-her coefficient starts at zero on every direction; nothing signed; no objective values his channels; under (ii)/(iii) the face part has no lived route and the word part does |
| K9/Q36 | the interface options of CH6 §6, unchanged: (a) frozen encoder built; (b) the fork and (c) the drafts beside it |

---

## 15. Checks run (/tmp/claude-0/ci6/g_latent.py; equations only)

| Check | What | Result |
|---|---|---|
| U5 identity | z ∈ R², b = Cz, u = κz + ε, his state m with reaction H, r = C_Mm + Θz; exact impulse responses over 12 lags; (U5) solved for G with A, B, C known | Ĝ = (0.6000, −0.3000) = true, at H = 0.8 and at H = 0 (rank 2 both) |
| U5 without feedback term | CH1's (IR) form (only the lag-0 command term) | Ĝ = (1.218, −2.476) at H = 0.8; (0.331, −2.541) at H = 0 |
| U5 with A misspecified | A + 0.05·I in the solve | Ĝ = (0.615, −0.438) at H = 0.8; (0.442, −0.333) at H = 0 |
| U4 certificate | random 3×3 K with ‖K‖ = k̄, NegBin sum to 4000 terms | ‖E[K^{1+N′}]‖ ≤ k̄(1 + (m/a)(1 − k̄))^{−a}: 0.448 ≤ 0.643; 0.212 ≤ 0.242; 0.195 ≤ 0.952; 0.094 ≤ 0.656; closed form at a = 1 equals the sum to 10⁻⁸ |

---

## 16. Sources

Read in the line's designs and critiques this round, and cited as there: Ljung 1978; Ljung and Caines 1979; Ljung and Söderström 1983; Forssell and Ljung 1999; Gevers and Ljung 1986; Hjalmarsson 2005; Bombois et al. 2006; Wagenmaker, Simchowitz and Jamieson 2021; Atar and Zeitouni 1997; Delyon and Zeitouni 1991; Douc, Fort, Moulines and Priouret 2009; Chigansky, Liptser and van Handel 2011; Rebeschini and van Handel 2015; Boyen and Koller 1998; Romberg, Choi and Baraniuk 2001; Shankar and Howard 2012; Abramovich, Sapatinas and Silverman 1998; Jordà 2005; Stock and Watson 2018; Plagborg-Møller and Wolf 2021; Wegner, Lieb, Smeekes and Wilms 2024; Dufour and Wang 2025; Bernanke, Gertler and Watson 1997; Miles 2023; Pearl 2001; Robins and Greenland 1992; Avin, Shpitser and Pearl 2005; Robins and Richardson 2010; Stensrud et al. 2022; Oberst and Sontag 2019; Todorov 2009; Kappen 2005; Piray and Daw 2021; Uesato et al. 2020; Farquhar et al. 2022; Ortega et al. 2021; Friston and Frith 2015; Hughes and Sudderth 2013; Bissiri, Holmes and Walker 2016; Ibrahim and Chen 2000; Hobbs et al. 2011; Mehra 1970; Särkkä and Nummenmaa 2009.

From prior reading, not re-read this round (bibliographic records only): Ollivier, "Online natural gradient as a Kalman filter", Electron. J. Stat. 12 (2018); Khan and Rue, "The Bayesian learning rule", JMLR 24 (2023); Xu and Jordan, "On convergence properties of the EM algorithm for Gaussian mixtures", Neural Comput. 8 (1996); Redner and Walker, SIAM Rev. 26 (1984); Lange, "A gradient algorithm locally equivalent to the EM algorithm", JRSS B 57 (1995); Chernozhukov and Hong, "An MCMC approach to classical estimation", J. Econometrics 115 (2003); Toussaint, "Robot trajectory optimization using approximate inference", ICML 2009; Kappen, Gómez and Opper, Mach. Learn. 87 (2012); Levine, arXiv 1805.00909 (2018); Bernamont, Ann. Phys. 7 (1937); van der Ziel, Physica 16 (1950); Besbes, Gur and Zeevi 2014; Garivier and Moulines 2011; Yu and Dayan 2005.

---

## Hand-back

- **The operation in one sentence:** one box run by one tick, predict–condition–intervene on two layers of stalks (fast causes and learned parameters), in which persons are a port swap, time scales are a negative-binomial clock subordination, every learned block is written by one estimating-function step whose precision is the certified ledger, and the act, both passing "off" forms, the K4 shadow and replay are calls of that tick under different handlings.
- **What is new:** nothing added to the mechanism. Re-derived: the write rule as one posterior (Prop. U1: EM, conjugate and Kalman writes are one step under three metrics with one fixed point); value = expected post-map credit by construction (U2); scales as subordinated heads in one emission with one norm certificate (U4); his effect identified with her state hidden (U5). Dropped: CH4's cone layer, CH1's per-head message and ε_act rule, CH5's Σ^V and drift bank, Boltzmann relation learning.
- **The serious objections:** all 33 answered in §0.1, mostly by the joins the critics named (joint beam with per-head evidence-paced rates and the sum-of-products joint bound; window-sum precision; feedback-carrying hidden-state identity; post-map value; three kinds of forgetting separated; habit sites by source; world clocks and a phase sensor; one shadow by masks on estimating functions; both readings of K4's word clause), and the prior-work ones by citation and narrowing.
- **One operation in this sense:** one map 𝔗 on one box; every state change is 𝔗 under a handling (port permutation, clock, mask, intervention, data source); one write rule; two state layers of one kind. Four named exceptions: the projection Π, the act's fixed point, structural moves, and the three-part certification map.
- **Weakest point:** the act is a condition step only at its own fixed point, and learned drift for slow blocks is not identified within a short life, so its prior still governs whether curiosity is spent there.
