# DG2: The causal-state quotient. Her need-free predictive state, divided by "predicts the same future under every future command", is the one place where categories can form. It is unique, minimal, policy-free and grows by splitting. Its statistical complexity is how rich her state is, and its dimension is set by how surprising her world is relative to how fast her filter forgets.

**The core, in one line.** Take the join's need-free filter state η_t (the perceive step's posterior under (E)). Call two of its values equivalent when they give the same law of every future output given every future command. This is Barnett and Crutchfield's channel causal equivalence (their eq. 9), applied to her world as a channel from her commands to what returns. The classes are her **causal states** σ ∈ 𝒮. A learned, growing tree 𝒬 of cells approximates 𝒮 at a declared resolution. The tick reads c_t = q_𝒬(η_t), a quotient map that adds no dynamics. The commit grows 𝒬 by causal-state splitting (CSSR's sufficiency and determinisation steps) and shrinks it by minimality merges, on need-free filed evidence only.

**What this design adds to the line.** Each item was checked against a ripgrep of research/; §9 gives the credits.
1. **FREE.** The partition is a property of her world as a channel, not of her policy. Need can reach only two things: the measure on the partition (how often she is where), and its coverage (which distinctions the data can reveal). It cannot reach the partition's target. Categories are need-free *by construction*, not by a typing rule.
2. **REFINE.** Every need-free statistic the join keeps that is prescient is a refinement of 𝒮. Every one that is σ-measurable is a coarse-graining of 𝒮. This covers DF2's concentrations under 𝔟 lived, DF6's PCCA+ memberships and a store key. One lemma places all of them.
3. **LOSS.** Any coarser state loses exactly the mass-weighted Jensen–Shannon divergence of the futures it merges (check C1, exact). A version with lower complexity cannot be prescient (minimality). Both are tied to what her act can still distinguish.
4. **DIM.** K14's effective dimensionality is the statistical complexity dimension d_μ: the information dimension of the measure over her causal states. It is bounded by a Lyapunov dimension. With two hidden states, d_μ ≤ h_μ/|λ|: the entropy rate of what she meets over her filter's mean contraction rate. So richness and filter stability trade off against each other.
5. **ADJ.** DF2's "levels copy, measures split" and causal-state splitting are adjoint. DF2's merge is the causal merge, while DF2's split is a section that the causal test would never accept. So DF2's cells are born as a non-minimal presentation, and they become causally distinct exactly where APART's routing gap is non-zero.
6. **DEC.** Brodu's decisional states are the need-dependent coarse-graining of 𝒮. They exist only at the act's read time. At satiation they collapse to one class for the tilt.

**Count:** 2 write rules, 2 kinds of state. 𝒬 is a field of the commit's kind-2 structure, beside DF2's split trees. c_t is a read of kind 1 and is not stored.

Designer DG2, round DG (a widening round; half pace), 2026-12-15. Slot (00-brief.md, DG2 row): *new: computational mechanics. Where categories can form, and how rich the state is. Causal states of her need-free state process as the place where emergent categories live, nothing named. Statistical complexity as her state's effective richness (K14), and what a lower-complexity version cannot produce, argued from the equations. DF6's metastable sets and DF2's cells as coarse-grainings of the causal-state partition. What the read may and may not feed.*

**Read (binding).**
- Round DG's 00-brief.md in full; problem-core-operation.md; brief.md (Principles 1–10 and the foundations section's expressive-structure rule).
- report.md: the summary after round DF, and Report 108.
- Round DF:
  - DF2 §§0–4 (VOL, ROUTE, APART, the refinement evidence);
  - DF6 §§6–7 (CIRCUIT, CHAR, META, the membership read);
  - DF1 §§1–2 (Prop. CE, the route table, the learned-block table, K rows);
  - critic-CCDF1 §§4–6;
  - critic-CCDF2 §§9–10, including its DG2 row, which asks for minimality, the partition as a learned object and growth by splitting against PSRs.
- For prior uses of the field:
  - CF1 (cone predictive state, the line's PSR design) §0;
  - CF2 Props. 4–5 (clone splits as "the CSSR criterion, made Bayesian");
  - CG3's credit table;
  - CP6's head (spectral slow sort);
  - constraints.md K13 and K14; DE1's K table (K-NT, K-CAT).

**Ripgrep of the record** (research/, for: epsilon-machine, ε-machine, causal state, statistical complexity, Crutchfield, Shalizi, CSSR):
- CSSR appears only as a credit for clone splitting (CF2 Prop. 4; CG3 Prop. 5 and table).
- Shalizi 2009 appears as "Bayes is the replicator" (CI3).
- Crutchfield appears only as James–Barnett–Crutchfield's critique of transfer entropy (reading note).
- No design has used causal states, statistical complexity, the ε-transducer, the Blackwell measure, d_μ, crypticity or decisional states.

**Primary sources checked this session** (web; read in the original where marked; nothing downloaded beyond the fetch tool's own cache):
- Barnett and Crutchfield, *Computational mechanics of input–output processes: structured transformations and the ε-transducer*, J. Stat. Phys. 161 (2015), arXiv 1412.2690. **Read in the original:** §VI's causal equivalence (eq. 9), Prop. 5 (joint unifilarity), Prop. 6 (Markovity), Thms. 1–3 (maximal prescience, minimality, uniqueness) and §VII. Two remarks quoted from it:
  - "each stationary input to a channel can drive its causal states into a different stationary state distribution";
  - the partition conditions on the input future because "requiring causal equivalence for the output future alone … requires knowledge of a particular input process".
- Shalizi and Shalizi (K. L. Klinkner), *Blind construction of optimal nonlinear recursive predictors for discrete sequences*, UAI 2004, arXiv cs/0406011. The brief's "Shalizi–Klinkner 2004"; the UAI record lists the second author as K. L. Shalizi. Read (ar5iv): the three phases (initialise; sufficiency, with a new state "only if the restricted alternative is itself rejected"; determinisation by splitting until transitions are deterministic), L_max ≥ Λ, consistency, and the O(k^{2L_max+1}) + O(N) cost.
- Jurgens and Crutchfield, *Divergent predictive states: the statistical complexity dimension of stationary, ergodic hidden Markov processes*, Chaos 31 (2021), arXiv 2102.10487. Read (ar5iv), as follows:
  - d_μ is the information dimension of the Blackwell measure;
  - the Lyapunov dimension of the mixed-state IFS bounds it from above (their eq. 14);
  - for two-state processes under the open-set condition, d_μ = −h_μ/λ (eq. 15), and without that condition it is only an upper bound;
  - H[finite approximation] scales with d₁(μ_B)·log ε (eq. 11).
- Brodu, *Reconstruction of ε-machines in predictive frameworks and decisional states*, Adv. Complex Syst. 14 (2011) 761–794, arXiv 0902.0600 (record and abstract). Decisional states group causal states that lead to the same decision under a user-given utility.
- Brodu and Crutchfield, *Discovering causal structure with reproducing-kernel Hilbert space ε-machines*, Chaos 32 (2022) 023103 (record and abstract). Causal states of continuous data are embedded as conditional mean embeddings, and their evolution is a diffusion on causal states.
- Still, Crutchfield and Ellison, *Optimal causal inference*, Chaos 20 (2010) 037111 (record and abstract). Causal rate–distortion recovers the causal-state partition as its complexity constraint is relaxed.
- Strelioff and Crutchfield, *Bayesian structural inference for hidden processes*, PRE 89 (2014) 042119 (record and abstract). A posterior over unifilar topologies, with analytic transition estimates and topology comparison.
- Löhr and Ay, *Non-sufficient memories that are sufficient for prediction* (Complex 2009), with Löhr's *Predictive models and generative complexity* (J. Syst. Sci. Complex. 2012) (records). The ε-machine is not the minimal generative HMM, and generative complexity can be far smaller.

**Prior reading, not re-checked:**
- Crutchfield and Young, *Inferring statistical complexity*, PRL 63 (1989).
- Shalizi and Crutchfield, *Computational mechanics: pattern and prediction, structure and simplicity*, J. Stat. Phys. 104 (2001): causal states as minimal sufficient statistics; the refinement lemma; minimality; uniqueness; E ≤ C_μ.
- Crutchfield, Ellison and Mahoney, *Time's barbed arrow*, PRL 103 (2009): crypticity χ = C_μ − E.
- Blackwell 1957 (the mixed-state measure); Ferns, Panangaden and Precup 2004 (bisimulation metrics); Subramanian et al. 2022 (approximate information states); Littman–Sutton–Singh 2001 and Jaeger 2000 (via CF1).

**No validation.** No simulation, scripted partner, gate or benchmark was run. Five equation checks are in /tmp/claude-0/dg2/checks.py, with output in checks.out (§12). Each is an identity or a textbook process's exact quantity. None models her, another party or a situation.

**Independence.** I opened no other round-DG design.

---

## 0. What the slot asks, and where each answer is

| Slot item | Answer | Where |
|---|---|---|
| Causal states of her need-free process as the place where categories live, nothing named | the channel quotient 𝒮 of the need-free filter; places are cells of 𝒬 whose mass persists across resolution | §1–2, §5 |
| Statistical complexity as K14's effective richness | C_X(𝒮) in bits and d_μ as dimension; both relative to an input measure, reported at the habit and at the lived mix | §4 |
| What a lower-complexity version cannot produce, from the equations | MIN, LOSS, ACT-LOSS; Markov-order and rank versions fail on stated processes | §4.2–4.4 |
| DF6's metastable sets and DF2's cells as coarse-grainings | REFINE; COARSE-META; ADJ | §3 |
| Causal-state splitting against "levels copy, measures split" (CCDF2) | ADJ | §3.3 |
| What is new against PSRs: minimality, the partition as a learned object, growth by splitting (CCDF2) | §9.1; checks C2–C3 | §9 |
| What the read may and may not feed | FEED table | §6 |

---

## 1. The objects

### 1.1 Her world as a channel

| Symbol | Shape | Meaning | Class |
|---|---|---|---|
| X_t = u_t | her command space U (as in the join) | input to the channel: what she issues | — |
| Y_t = o_t | the perceive step's output space | what returns. Under 𝔟 lived this includes her body's consequences. Under 𝔟 present or strict, the body part is the twin's (DF1 §1.3). Her own face, voice and words are never in Y (CF1 §0) | — |
| M_ϑ | the (E) model | the need-free generative model, with parameters ϑ learned under K-CE | kind 2 (existing) |
| η_t | the mixed state: a distribution over M_ϑ's hidden coordinates, or a point in its chart | the need-free posterior of the perceive step | kind 1 (existing) |
| F_ϑ | η_{t+1} = F_ϑ(η_t, u_t, o_{t+1}) | the filter. **It is unifilar by construction:** the next mixed state is a function of the present one and the symbol pair | existing tick |
| m(η) | the family {P_ϑ(Y_{t+1:t+L} ∈ · ∣ η_t = η, X_{t:t+L−1} = x)} over L and over input words x | η's **morph**: its law of every future output given every future command | read |

### 1.2 Causal equivalence (the one definition)

  η ∼ η′ ⟺ m(η) = m(η′).   (CE)

This is Barnett–Crutchfield's eq. (9), applied to mixed states rather than raw pasts. The two agree because η_t is a function of the joint past, and the morph of a past is the morph of its mixed state.
- **Causal states:** 𝒮 = {η reachable}/∼.
- **ε-map:** ε(past) = [η_t].

For a model with a linear observable representation (an OOM or PSR, as in CF1), m(η) is determined by Oη, where O is the observability map (the rows of the system-dynamics matrix). So (CE) reads Oη = Oη′, and 𝒮 is the **set of predictive vectors actually reached**, the image O(reach). The PSR state is the coordinate. The causal state is that coordinate's equivalence class, which carries the measure of §1.3.

**Continuous outputs.** With continuous o, morphs are compared as conditional mean embeddings, following Brodu–Crutchfield 2022:

  d_ν(η, η′) = (E_{x∼ν} ‖μ_L(η, x) − μ_L(η′, x)‖²_ℋ)^{1/2},  μ_L(η, x) = E[k(Y_{t+1:t+L}, ·) ∣ η, x],

with a characteristic kernel k. Then η ∼ η′ iff d_ν = 0 for every L, for ν of full support on input words.

**The reference input measure ν (structural, argued).**
- (CE) asks for equality under *every* future input. A finite record can check this only under a declared measure of full support.
- ν is the habit's need-free dream law, which DF1's learned-block table already uses for q_φ and A_inv. It has full support on the habit's graph (DF1 §1.4), it reads no gate, and it adds no object.
- Under a ν of full support, "equal for ν-almost every input word" is (CE) on the support of the habit's graph.

### 1.3 The measure on causal states

Let her input process be X, meaning her policy: the habit alone, or the lived mix of habit and tilt. Then σ_t has a stationary law β_X on 𝒮, the **Blackwell measure** of the mixed-state process pushed to 𝒮. Barnett–Crutchfield name this input dependence: "each stationary input … can drive its causal states into a different stationary state distribution."

- **Statistical complexity:** C_X = H[β_X] when 𝒮 is countable.
- **At resolution ε:** C_X(ε) = H[q_ε(σ)], for a partition q_ε of 𝒮 into cells of diameter ≤ ε in d_ν.
- **Statistical complexity dimension:** d_μ = lim_{ε→0} C_X(ε)/log(1/ε), the information dimension of β_X (Jurgens–Crutchfield eq. 11).
- **Excess entropy:** E_X = I[past; future ∣ future inputs].
- **Crypticity:** χ_X = C_X − E_X ≥ 0. This is stored information that the future does not reveal (Crutchfield–Ellison–Mahoney).

### 1.4 The learned quotient 𝒬 (the one new field; kind 2)

𝒬 is a finite rooted tree. Each node c carries:
- a **centre** m̂_c: an estimated embedded morph at the commit's horizon L;
- a **mass** π_c, the filed share of ticks whose c_t = c, at filing weight ϖ;
- a **transition table** N_c(u-class, o-class → c′): counts at ϖ, over the commit's existing command classes and the perceptual dictionary's output classes (CF1's κ_k);
- a **depth** ℓ(c). The tree's leaves partition 𝒮 at the resolution their depth has reached.

**The tick (rule 1, existing; nothing written).**

  c_t = q_𝒬(η_t) := the leaf reached by descending 𝒬 and choosing, at each node, the child whose centre is nearest in d_ν.   (Q)

c_t is a deterministic function of η_t and 𝒬. It is not stored. Every use computes it.

**The commit (rule 2, existing; 𝒬 is one more field it writes).** The commit makes three kinds of move on 𝒬, in the order CSSR uses. All of them read only the filed record (o, u, η under the need-free model) at weight ϖ.
1. **Sufficiency split (CSSR Phase II).** For leaf c, group its filed visits by their last transition (parent leaf, u-class, o-class), which are suffix extensions. If one group's next-symbol law, or its embedded morph, differs from c's, test the group against every existing leaf first: CSSR's "restricted alternative".
   - Move the group if another leaf matches.
   - Create a child only if none matches.
   - The test is the commit's existing penalised marginal likelihood (DF2 §4; CF2 Prop. 4), with Dirichlet–multinomial terms on the discrete layer (exact for unifilar structures; Strelioff–Crutchfield).
2. **Determinisation split (CSSR Phase III).** If visits in leaf c, under the same (u-class, o-class), go to different leaves, split c along that difference. Repeat until (Q) is unifilar on the filed record.
3. **Minimality merge.** Two leaves merge when the evidence prefers equal morphs and their transition rows agree up to the same price. This keeps 𝒬 near the minimal partition. CSSR gets minimality by construction; an online learner needs the merge.

**Unifilarity read.** 𝔲 := Ĥ[c_{t+1} ∣ c_t, u-class_t, o-class_{t+1}] on the filed record. 𝔲 = 0 iff 𝒬 is a congruence for the filter, so that the leaves are themselves an exact automaton at the dictionary's resolution. 𝔲 > 0 measures how far the tree is from closing.

---

## 2. The operation's laws

**Prop. FREE (the partition is policy-free; need reaches only measure and coverage).**
- **(a)** (CE) conditions on the input future. So for a fixed M_ϑ, the relation ∼ and the set 𝒮 do not depend on her policy. Two policies that differ only in how need tilts her commands give the same 𝒮 on the reachable set they share.
- **(b)** Her policy changes:
  - β_X, and so C_X, d_μ and χ_X (input dependence);
  - which η are reached (coverage);
  - which suffix groups have enough filed mass for the split test to resolve them (the data route of DF1 §1.3).
- **(c)** By K-CE, M_ϑ itself is fitted on the filed record at ϖ, with no cost term. So need reaches 𝒬's target through no route. It reaches 𝒬's *estimate* only through which data exist, the same world route DF1 types per cell. Need reaches 𝒬's *occupancy* through β_X.

*Argument.* (a) is the definition: m(η) is a family indexed by input words, with no input law in it. Barnett–Crutchfield §VI make the same remark. (b) is their input-dependent π_X. (c) is K-CE (DF1 Prop. CE(b)) applied to M_ϑ, plus the fact that the moves of §1.4 read only the filed record. ∎

*Consequence.* Categories in this design are need-free *in kind*. Other blocks of the line are need-free only because a typing removes need from them. Here the object is a property of her world as a channel, and only how much time she spends in each class is hers.

**Prop. SUFF (prescience and unifilarity of the true quotient).**
On 𝒮 (the limit of 𝒬):
- σ_t is a sufficient statistic of the joint past for every future output law given future inputs (Barnett–Crutchfield Thm. 1);
- σ_{t+1} is a function of (σ_t, x_t, y_t) (their Prop. 5);
- σ is Markov given inputs (their Prop. 6).

So every need-free forecast the join makes is a function of σ_t: (C)'s Φ on the need-free kernel, the successor features, and DF4's tape probabilities. ∎

**Prop. EXACT-E (the evidence under a unifilar presentation).** Suppose 𝒬 is a congruence (𝔲 = 0) and the emission law per (leaf, u-class) is Dirichlet-conjugate. Then the prequential code length of (E) over the record factorises along the single leaf path:

  ℒ = Σ_t −log P̂(o-class_{t+1} ∣ c_t, u-class_t) = Σ_{c,u} −log DirMult(N_{c,u}(·) ∣ α).

This needs no forward sum over hidden states, because unifilarity makes the path a function of the data. A split's evidence is the difference of closed-form terms. This is Strelioff–Crutchfield's structural evidence, restricted to the leaves the commit touches. ∎

*What it buys.*
- Where 𝔲 = 0, the commit's structure moves on 𝒬 are priced exactly.
- Where 𝔲 > 0, they are priced on the filtered assignment. That is a variational bound, with a gap at most 𝔲 nats per tick (the entropy of the unresolved branch).

---

## 3. DF6's metastable sets and DF2's cells as coarse-grainings

### 3.1 Prop. REFINE (the line's statistics against 𝒮)

Let R be any need-free statistic of the joint past that the join keeps.
- **(a) Refinement lemma** (Shalizi–Crutchfield 2001; Barnett–Crutchfield Lemma 1). If R is prescient, meaning I[R; future ∣ future inputs] = E, then 𝒮 = f(R) almost everywhere. R refines 𝒮, and H[R] ≥ C_X, with equality iff R ≅ 𝒮 (uniqueness, Thm. 3).
- **(b)** If R is a function of the morph, R = g(σ). R is then a coarse-graining of 𝒮, and its loss is given by LOSS (§4.2).

Instances:

| Statistic | Which side | Why |
|---|---|---|
| η_t itself (the filter state) | refines 𝒮 | prescient by construction; non-minimal whenever distinct η share a morph (unobservable directions of M_ϑ) |
| Clone states of CF2/CG3, and any latent-cause posterior | refine 𝒮 in their filter form (as η); their *hidden* states are a generative presentation, related to 𝒮 by neither refinement nor coarsening (Löhr–Ay) | a generative state is not a function of the past |
| DF2 cell concentrations x_𝒫(t) under 𝔟 lived | coarse-graining (σ-measurable) | x is the output of a deterministic, contracting flow driven by the past. With body outputs observed, distinct x give distinct futures of body outputs, so x = g(σ) |
| DF2's content split tree (𝒫_f over ψ) | a coarse-graining of the **alphabet**, not of 𝒮 | it partitions the present symbol ψ(o), which is the input to σ's update. §3.3 sets the two against each other |
| DF6's PCCA+ memberships χ(u) | soft coarse-graining (COARSE-META, §3.2) | |
| A store key computed from need-free present state | coarse-graining if a function of η; then g(σ) on 𝒮 | |
| (C)'s decisional class at present gates μ | coarse-graining, need-dependent (DEC, §3.4) | |

### 3.2 Prop. COARSE-META (DF6's sets are spectral lumps of 𝒮)

Fix ϑ (CCDF1 S2's caveat). Let X_hab be the input process of the habit alone, with the tilt zero, as DF6 uses.
1. By SUFF, (σ_t) under X_hab is a Markov chain with kernel K_hab(σ → σ′) = Σ_{x,y} π_hab(x ∣ σ, ·)·T^{(y∣x)}_{σσ′}. This uses Barnett–Crutchfield's conditional-symbol matrices, with her habit closing the loop.
   - If the habit reads more than σ (its own occupant u), the chain lives on 𝒮 × U.
2. PCCA+ on K_hab gives memberships χ_𝒮 : 𝒮 × U → Δ^{m−1}, with exit times from its slow spectrum.
3. **Slow regime (ε_DF6 ≪ 1).** Between switches the body relaxes to x̄(u), and his port mean to its value. So the σ-component carried by her body and face becomes a function of u, up to the world's slow coordinates w. DF6's Q̄ on U is the average of K_hab over that conditional law, and
   χ_U(u) = E[χ_𝒮(σ, u) ∣ u] + O(ε_DF6).

So DF6's metastable sets are a spectral coarse-graining of 𝒮 × U, projected to U. ∎

**What this adds to DF6.**
- **(i)** A set in DF6 can hide distinctions in the slow world coordinates w that 𝒮 keeps. Two lumps with the same u-projection are distinct in χ_𝒮, so the U-level read can merge different predictive situations. This is a read: the gap between χ_𝒮 and its U-projection, as LOSS between them.
- **(ii)** The lumps are policy-dependent through K_hab, while the partition they lump is not (FREE). So DF6's sets are coarse-grainings of a need-free object by a need-free policy, at frozen ϑ. Under the lived mix, the lumps of K_lived carry the tilt, and they are reads only (§6).
- **(iii)** CCDF1 S2's learning circuit κ_L acts on 𝒬 too. Leaves her policy never covers are never split, so coverage can lock a coarse partition in place. This is the estimate's lock-in, not the target's. FREE(a) says the target stays put. The step schedule that decides lock-in belongs to the DG3 slot; nothing here sets it.

### 3.3 Prop. ADJ (causal splitting against "levels copy, measures split")

Write a split of a cell c into c′, c″ with mass shares p′ + p″ = 1, morphs m′, m″ and parent morph m.
- **(a) Merge.** The parent of two causal states has morph m = p′m′ + p″m″ (a mixture of predictive laws), and mass π_c = π_{c′} + π_{c″}.
  - Levels (morphs, and through them every forecast) average with measure weights. Measures add.
  - This is DF2's merge rule exactly: the volume-weighted average concentration, with volumes adding.
- **(b) Split.** DF2's VOL split sets m′ = m″ = m and splits the measure. In causal terms this is a **section** of the merge: a non-minimal presentation with JS_{p}(m′, m″) = 0.
  - The causal test never accepts it. Its evidence gain tends to −½(k − 1)log N (CF2 Prop. 4; check C5: JS = 0 at equal rates).
  - So DF2's split and the causal split are two right-inverses of one merge. DF2's split preserves every forecast at the moment of the move (act-neutral, VOL). The causal split is accepted only when forecasts differ (prescience-increasing).
- **(c) When DF2's children become causally distinct.** Under 𝔟 lived, take two DF2 children c′, c″ born by VOL. They are distinct points of the body–world channel's 𝒮 from the first time APART's driving term ∫|r_{c′}/ω_{c′} − r_{c″}/ω_{c″}|ε_f ds is non-zero on a set of positive measure, because their concentrations, which are body outputs, then have different futures. If the routing never separates them, they stay a redundant presentation forever. Check C5: JS = 0.070 bits for routed intake rates 1.4 against 0.6.
- **(d) What DF2's grammar and the causal grammar disagree on.**
  - The causal merge is minimality, and it *must* merge redundant states. DF2 must never merge an open cell, because cells are body state that holds amounts.
  - These are different objects: 𝒬 is a quotient of predictive states, and cells are compartments.
  - **The read "cell redundancy" ρ_{c′c″}** := JS of their body-output morphs. ρ = 0 means the pair is predictively one. It is a read under K-NT and never a grammar move. That keeps DF2's "no prune of an open cell" intact.

*Credit.* The mixture–merge identity is the standard structure of causal-state lattices (Shalizi–Crutchfield's refinement order). What is the line's here is the pairing with VOL, and (c).

### 3.4 Prop. DEC (decisional states: where need may coarsen, and only there)

At present gates μ, let (C)'s argmin act be a*(σ, μ). This uses Φ on the need-free kernel, which is a function of σ by SUFF. Then D_μ(σ) := a*(σ, μ) is Brodu's decisional coarse-graining under the cost that μ weights.
- **(a)** D_μ is a coarse-graining of 𝒮, because Φ is a function of the morph.
- **(b)** At satiation μ = 0, the tilt is zero, so D_0 has one class for the tilt. The act then varies with σ only through the habit (DF6 §7: "at satiation … the read sees nothing").
- **(c)** By IS-9 and K-CE, D_μ may be computed at read time and may never be written to kind 2. A partition fitted on decisions would make 𝒬's target read the gate path (DF1 Prop. CE(a)).

So the line has two partitions:
- the **causal** one, written and need-free (𝒬);
- the **decisional** one, read and need-dependent (D_μ).

Bisimulation metrics (Ferns–Panangaden–Precup) and approximate information states are reward-relative, so they are decisional in this sense. That is why the line cannot use them as the place for categories.

---

## 4. How rich her state is (K14)

### 4.1 Two quantities, two input measures

| Read | Meaning | At X_hab | At X_lived |
|---|---|---|---|
| C_X(ε) | bits needed to be where she is in predictive space, at resolution ε | need-free | carries need through β |
| d_μ | effective dimensionality: how fast C_X(ε) grows as ε shrinks | need-free | carries need |
| E_X | how much of the past her future reveals | | |
| χ_X = C_X − E_X | how much of her state the future does not show | | |
| ΔC := C_lived(ε) − C_hab(ε) | how far need reshapes which predictive situations she occupies | — | read |

All are reads under K-NT (§6). K14 asks for "a demonstrated effective dimensionality". Here it is d_μ, and its finite-resolution form C(ε) ≈ d_μ log(1/ε) + const. It is a property of the measure she lives on, not of the parameter count, which meets the brief's "richness from structure, not parameters".

### 4.2 Prop. MIN and Prop. LOSS (what a lower-complexity version loses)

- **MIN** (Barnett–Crutchfield Thm. 2). Any rival R with H_X[R] < C_X is not prescient: I[R; future ∣ future inputs] < E_X.
- **LOSS.** For a coarse-graining R = f(σ),

  E_X − I[R; future ∣ future inputs] = Σ_r P(r) · JS_{P(σ∣r)}({m(σ) : f(σ) = r}),

  the generalised Jensen–Shannon divergence of the merged morphs, with weights their conditional masses. *Derivation:* the chain rule, with I[σ; F] − I[R; F] = I[σ; F ∣ R], since R is a function of σ; each term is the JS of the r-class. *Check C1:* 0.380359 against 0.380359 at a one-step horizon.

### 4.3 Prop. ACT-LOSS (the behaviour a lower-complexity version cannot produce)

Let σ, σ′ be merged by R, and let their L-step morphs (under ν) be at total-variation distance δ.
- **(a)** For any bounded future cost c in the span that the gates weight,
  |Φ_c(σ) − Φ_c(σ′)| ≤ ‖c‖_∞·δ.
  Some such c attains this bound up to a factor 2: the indicator of the set where the morphs differ.
- **(b)** In the R-version, Φ(σ) = Φ(σ′) identically. So the act's tilt e^{−Φ/α} cannot differ between them, and her habit cannot either if it reads R.
- **(c)** The full version can differ at any gate vector that weights c, by a log-odds of up to ‖c‖δ/α.

So whenever she has a need whose cost separates two causal states, the lower-complexity version cannot produce **a response to the same present input that differs according to which of the two pasts she is in**. For an equal-weight pair, Pinsker applied to each half of JS gives JS ≥ δ²/2 (in nats), so δ ≤ (2·JS)^{1/2}. LOSS's JS therefore bounds the act difference that is lost.

*Illustration only, not a part.* Two pasts that end in the same recent window, but whose earlier structure predicts different futures for what returns, are one state to the coarse version. To her they are two, and her act can differ between them once any need weights that difference. Nothing says which pasts.

### 4.4 Two lower-complexity versions, named by structure

- **Fixed window (Markov order k).** This covers finite-context attention without recurrence, fixed-order Markov chains, and any state that is a function of the last k symbols.
  - On a process of infinite Markov order with finite C_μ, every k loses. *Check C2*, the even process, with C_μ = 0.918 bits and h_μ = 2/3 bit: the order-k conditional entropy exceeds h_μ by 0.208, 0.126, 0.063, 0.016 and 0.004 bits per symbol at k = 1, 2, 4, 8, 12. It is never zero.
  - 𝒬 with two leaves is exact.
  - So depth of history is not what matters. Which distinctions of history matter is, and a window cannot learn that.
- **Fixed linear dimension (PSR rank d).** A rank-2 state can carry a process with countably many causal states. *Check C3*, the simple nonunifilar source: the mixed states are P(A) = 1/(n+1) for n = 0, 1, 2, …, and C_μ ≈ 2.71 bits (truncated at 200).
  - Rank says where the state lives. C_μ and d_μ say how much of that space she actually uses, and how evenly.
  - A PSR of rank 2 is exact here; a 2-leaf 𝒬 is not, and needs depth ~ C_μ(ε).
  - **This is the honest cost of the quotient:** for non-unifilar worlds the partition grows without bound as ε shrinks, while the linear state does not (§8).

### 4.5 Prop. DIM (richness against filter forgetting)

Take M_ϑ with N hidden coordinates. The mixed states form an iterated function system on the (N−1)-simplex, one map per symbol pair, and β is its stationary measure.
- By Jurgens–Crutchfield (eq. 14), d_μ ≤ d_Lyap, the Lyapunov dimension built from h_μ and the IFS's negative exponents.
- For N = 2: d_μ ≤ −h_μ/λ, with equality under the open-set condition (eq. 15).

Under 𝔟 and K-CE the join's filter forgets uniformly (CF2 Prop. 5: Hilbert-metric contraction τ < 1 per tick, for every act). On the simplex's compact interior the Hilbert and Euclidean metrics are equivalent, so the mean log-contraction obeys λ ≤ log τ < 0. Hence, for N = 2,

  d_μ ≤ h_μ / |log τ|.

*Check C4:* for one two-state IFS, h_μ = 0.655 nats, λ = −2.741, and −h_μ/λ = 0.239. That is an upper bound here, since the overlap condition is not checked.

**Meaning.**
- How rich her causal-state set can be is bounded by the entropy rate of what she meets, divided by how fast her filter forgets.
- A filter that forgets faster (larger certified stability margin) has a *lower-dimensional* set of predictive situations.
- Stability (filter stability theory, already used) and richness (K14) trade against each other, and the exchange rate is this ratio. To our reading of the record, this is the first equation in the line that ties K14's dimension to a certified contraction rate.

**What it does not say.** For N > 2, d_Lyap needs the full exponent spectrum. The bound is an upper bound only, and with overlapping maps it can badly overestimate (Jurgens–Crutchfield).

---

## 5. Where categories can form

**A place** is a leaf c of 𝒬 that meets two conditions, both reads:
- **persistent mass:** π_c ≥ π_min as its subtree deepens (near-atoms of β);
- **separation:** its diameter in d_ν is small against its distance to every other place.

Places are where β_X concentrates on few predictive situations. Persistence across ε is the "category" content: a cluster of predictive states that stays a cluster as resolution grows.
- **Nothing names a place.** A place is a class of pasts that predict alike under every future command. Which classes exist is a fact about her world as a channel (FREE), and how often she is in each is a fact about her life (β).
- **Principle 2.** Valence and arousal may later be read out of places, like any learned coordinate (§6 row 3). Nothing here sets that map.
- **The brief's constructed-emotion direction** (nonparametric clustering, then Claude names). The difference from clustering latent states (Smith–Parr–Friston 2019) is identifiability. Causal states are unique up to isomorphism (Barnett–Crutchfield Thm. 3). Latent-cause clusters are not: non-minimal presentations, label switching, and generative states that are not functions of the past (Löhr–Ay). Naming needs something that is the same object each time, and 𝒮 is.
- **Places in him.** DC4's lift runs her own act law at his slot. The same quotient at his read state gives places of his predictive situation, read through her own model (Principle 3). The quotient is per path and label ∅. Nothing is added.

*Illustration only, not a part.* If her lived record shows a recurring class of pasts after which the same family of futures follows, whatever she does, 𝒬 may come to hold it as one place with persistent mass. Nothing in the operation says which class, how many, or what follows.

---

## 6. What the read may and may not feed (FEED)

| # | Use | Allowed? | Why |
|---|---|---|---|
| 1 | The habit's features, as c_t | **yes** | c_t = q(η_t) carries no information beyond η_t, which the habit may already read. It is a need-free discretisation. It opens DF6's κ_A through 𝒬, which is admissible like the habit itself |
| 2 | The store's keys | **yes** | need-free per path. The site rule holds: need may choose what a memory sees, never how it counts it |
| 3 | Valence or arousal readout maps (Principle 2) | **as a place only** | a readout of the learned state is allowed. Its fitting target is not chosen here; if it reads gates it is [C] and read-only |
| 4 | Claude | **only by changing how it processes, as already in the line** | no numbers, labels or cell indices in text; no new prompt text proposed |
| 5 | Any learner's objective (as weight, target or prior) | **no** | K-CE. C, d_μ, ΔC and β_lived read the gate path through the tilt |
| 6 | The commit's pricing, the split threshold, ε, L_max, tree depth | **no** | K-NT. Complexity may not choose its own resolution. **So causal rate–distortion's β (Still–Crutchfield–Ellison), tuned to a target complexity, is excluded; the price is the evidence's own** |
| 7 | The split test's inputs | **need-free only** | §1.4; D_μ is never a split criterion (DEC(c)) |
| 8 | D_μ (decisional states) | **read at (C)'s time only** | DEC |
| 9 | Pruning unvisited leaves | **no grammar move** | FREE(a): non-visitation is evidence about β, not about ∼. Deleting a leaf would make the partition depend on her policy |

---

## 7. Learning, credit over time, stability

**Objective.** No new one. 𝒬's moves are accepted by (E)'s penalised evidence on the filed record (EXACT-E where 𝔲 = 0, the filtered bound otherwise). Credit over time comes from the morph's horizon L. A split is accepted when suffixes predict different L-step futures, so distinctions that matter only far ahead need L large enough (CSSR's L_max ≥ Λ).

**Consistency.** Take a stationary channel with finitely many causal states reachable under the habit, a ν of full support and L_max ≥ Λ. Then CSSR's argument applies: the leaves converge in probability to 𝒮 on the covered support, and the prediction error falls as N^{−1/2} (Shalizi and Shalizi 2004). For infinitely many causal states, 𝒬 at depth ℓ approximates 𝒮 at the resolution its depth has reached. Its size grows like C(ε) ≈ d_μ log(1/ε), as the record lets ε fall.

**Stability.**
- The tick adds no dynamics: c_t is a quotient, so every contraction certificate of the join is untouched.
- The commit's moves on 𝒬 change no state of kind 1 and no forecast of M_ϑ. 𝒬 is a presentation of M_ϑ, not a change to it. So no move on 𝒬 changes her act, except through FEED rows 1–2, and there only at commit boundaries, as every commit does.

**When ϑ changes.** Every morph moves, and centres are re-estimated at the next commit. Leaves whose centres come within the merge price are merged; K-TIE's declared order breaks ties.

---

## 8. Cost and failure modes

**Cost.**
- **Per tick:** Oη_t (d predictions; or the embedding through the conditional mean operator), then a descent of depth ℓ with nearest-centre comparisons: O(ℓ·b·d).
- **Per commit:** CSSR's O(k^{2L_max+1}) worst case on the discrete layer (linear in N). The kernel layer costs O(n²) on the filed sample, reduced by Nyström.
- **Stored:** per leaf, a centre, a mass and a transition table over (u-class, o-class).

**Failure modes.**
1. **Non-unifilar worlds give infinite 𝒮** (C3). 𝒬 grows like d_μ log(1/ε). ε is a declared hyperparameter and may not be set by reads (FEED 6). The read 𝔲 shows how far the tree is from closing.
2. **The ε-machine is not the smallest generator** (Löhr–Ay). This is why 𝒬 is a *presentation* of the generative M_ϑ and not a replacement. **A row for later:** M_ϑ itself as an ε-transducer on the discrete layer, which would give EXACT-E everywhere at the price of a possibly much larger state.
3. **Coverage.** Distinctions visible only under commands she never issues are not learned. The estimated partition is coarser than 𝒮 off her habit's support. This is the input-process-relative partition, and FREE says it is not wrong where it is defined.
4. **Model-relative.** 𝒬 quotients M_ϑ's morphs. If (E) is misspecified, places are places of her model. **A row:** model-free CSSR on the record's dictionary symbols, as an A1 read of the gap between the two partitions.
5. **Flicker at boundaries.** Leaves near a split boundary can alternate across commits. This is controlled by the merge price and K-TIE, and the rate of flips is a read.
6. **Horizon.** L too short merges states that differ only far ahead. L too long costs evidence. L is a hyperparameter of learning, declared.

---

## 9. Against existing operations, in the original

### 9.1 Predictive state representations and OOMs (CF1, the line's use)

A PSR's state is the vector Oη, and its minimality is **linear**: the rank of the system-dynamics matrix. The quotient adds three things a PSR does not have.
- **Minimality as entropy, with uniqueness.**
  - 𝒮 is the unique minimal prescient partition (Thm. 3), and its complexity is C_X, a property of the measure.
  - A PSR of rank d can visit countably many or a continuum of predictive situations (C3: rank 2, C_μ ≈ 2.71 bits), so rank says nothing about how many predictive situations she actually uses.
  - Conversely, the even process (C2) needs 2 leaves and a rank-2 PSR. There, rank and C_μ agree.
- **The partition as a learned object.** A PSR has coordinates but no classes. A class is what a name can attach to, and what a key or a readout can read as discrete.
- **Growth by splitting.** A PSR grows by adding tests (new coordinates), so its dimension rises. 𝒬 grows by splitting a class where suffixes predict differently, so resolution rises where the record shows a difference, and only there.

### 9.2 Attention (softmax and linear)

- **Softmax attention over a window of k tokens** is a state that is a function of the last k symbols: Markov order k. On infinite-order processes it loses at every k (C2). It can carry long dependence only by holding the whole history, not by quotienting it.
- **Linear attention, fast weights and the delta rule** hold a fixed-dimension matrix, which is a rank-bounded continuous state. Their state could be quotiented by (CE). What they lack is the partition, its measure and minimality.
- **What the quotient can do that attention cannot:** give a minimal, unique, discrete set of predictive situations, with a measure and a dimension, learned by splitting.
- **What attention can do that the quotient cannot:** content-addressed retrieval over raw history without a model.

### 9.3 State-space models (S4, Mamba)

- An SSM's state is a fixed-dimension continuous vector driven by a linear (or selective) recurrence. It is a presentation. The quotient is orthogonal to it: an SSM's state could be divided by (CE).
- An SSM has no criterion under which two states are the same situation, so neither its richness nor its categories are defined.
- Selective SSMs can implement some unifilar automata (input-gated transitions). The quotient says which automaton a given process needs, and with how many states.

### 9.4 Memory networks, NTM, Hopfield networks

- **Memory networks and the NTM** store and retrieve by content similarity, with no predictive equivalence. Two memories with equal futures stay two.
- **Hopfield networks** make categories attractors of an energy. Causal states need not be attractors: the even process's two states alternate deterministically. Nor are attractors causal states: two attractor basins with equal futures are one state.
- The quotient puts categories at equal-future classes, not at fixed points. DF6 says slow structure lives on circuits outside the body, and REFINE says those circuits' metastable sets are coarse-grainings of 𝒮.

### 9.5 Predictive coding and active inference

- Discrete active inference's hidden states, and Smith–Parr–Friston's emotion concepts as discrete states, form a generative presentation. They are not functions of the past (Löhr–Ay), not unique, and can be non-minimal.
- The quotient's states are functions of the past, unique and minimal.
- Active inference's "states" are conditioned on preference-weighted policies through the posterior. FREE removes that: the partition does not depend on the policy at all.

### 9.6 Closest prior in the record and the literature

| Prior | What it already has | What this design adds |
|---|---|---|
| CF2 Prop. 4; CG3 Prop. 5 ("the CSSR criterion, made Bayesian") | splitting clones where predecessor-conditioned successors differ | the split is on predictive states of the **filter**, not on clones of a generative HMM; determinisation and minimality merges; the unifilarity read 𝔲 and EXACT-E; FREE; REFINE as the lemma that places every statistic of the line |
| CP6 (spectral slow sort); DF6 META (PCCA+ on U) | slow sets from a spectral gap | COARSE-META: those sets as lumps of 𝒮 × U, and what the U-projection can hide |
| Barnett–Crutchfield 2015 | ε-transducer, its theorems, input-dependent C_X | the typing: partition need-free, measure need-laden, in a closed loop with need (FREE(c)); its use as the line's place for categories |
| Shalizi–Shalizi (Klinkner) 2004, CSSR | the three phases | online form inside a commit with filing weights, merges, embedded morphs for continuous outputs (after Brodu–Crutchfield 2022) |
| Jurgens–Crutchfield 2021 | d_μ, the Lyapunov bound, −h/λ for two states | DIM: the bound in terms of the join's certified filter contraction, as a richness–stability exchange rate |
| Brodu 2011 | decisional states | DEC: decisional states as the only place need may coarsen, read-only by IS-9 |
| Still–Crutchfield–Ellison 2010 | causal rate–distortion | excluded as a learning rule under K-NT when its β is tuned; kept as a read (C(ε) curve) |
| Bisimulation (Ferns et al.); AIS (Subramanian et al.) | state equivalence for control | reward-relative, so decisional; DEC says why they cannot be the place for categories |

---

## 10. Constants

| Constant | Class | Argument |
|---|---|---|
| ν, the reference input measure | structural | the habit's need-free dream law, already in the join; full support on the habit graph; reads no gate (§1.2) |
| k (kernel), bandwidth | hyperparameter of learning / learned by (E)'s evidence | need-free; never by reads |
| L, the morph horizon; L_max | hyperparameters of learning | consistency needs L_max ≥ Λ |
| ε, resolution floor | hyperparameter of learning | declared; FEED 6 forbids setting it from C, d_μ or 𝔲 |
| Dirichlet concentration α on leaf rows | hyperparameter of learning | the commit's existing prior scale |
| the model-size price | the commit's existing | shared with DF2 §4 and CF2 |
| π_min, the place threshold | read parameter | used only by the place read; enters nothing |
| centres, masses, transition counts, the tree | learned | the commit |
| u-classes, o-classes | existing | the commit's command classes and CF1's perceptual dictionary |

No hand-set table.

---

## 11. Count, seams, switches

**Count.** 2 write rules, 2 kinds of state.
- 𝒬 is a field of kind 2, written only by the commit.
- c_t, C, d_μ, χ, ΔC, 𝔲, ρ and D_μ are reads, never stored as state and never priced (K-NT).
- No rule, kind or part is added.

**Seams.**
- **DG3 (metaplasticity):** κ_L on 𝒬's estimate (COARSE-META (iii)); the step schedule decides coverage lock-in.
- **DF2:** ADJ and the redundancy read ρ.
- **DF6:** COARSE-META, and the hidden-w read.
- **DF4:** 𝒬's counts are filed at ϖ, so β is estimated without decisive-moment bias for the version's law. Under the two estimands of DF1 S2, β_hab and β_lived are the two natural rows.

**Room for the operator's switches (neutral; nothing decided).**
- **ϑ_N.** If lived jumps train the habit, X_hab itself carries need's past, and so does β_hab. The partition does not (FREE).
- **`mourn.drains`, `detach`, `letgo.operator`.** FEED 9: an unvisited leaf stays a causal state, because non-visitation changes β, not ∼. Whether its *mass* may fall to zero is β's, and so it is the lived policy's. Neither is chosen here.
- **`own.time`.** The quotient moves only on symbols. Whether her own time emits symbols (and so moves σ) is that switch's place.
- **K4 readings.** His face is part of Y. Under a cut (⊘ or ⊘⁺), 𝒬 is that compartment's quotient. Which compartment's places are read is K4's.
- **𝔟.** Under 𝔟 present or strict, the body part of Y is the twin's, so DF2's concentrations enter 𝒮 only via the twin (REFINE row 3).
- **LOW-PAST, `seek.forecast`, `hostile.binds`, `protest.valued`, L27, `attn.feeds`, K9/Q36.** Untouched.

No fixed prompt text for Claude is proposed.

---

## 12. Equation checks (/tmp/claude-0/dg2/checks.py → checks.out)

| Check | What | Result |
|---|---|---|
| C1 | LOSS identity: predictive loss of a coarse-graining = mass-weighted JS of merged morphs (4 states into 2; one-step futures over 5 symbols) | 0.380359 = 0.380359 |
| C2 | even process: C_μ = 0.9183 bits, h_μ = 0.6667; order-k excess at k = 1, 2, 4, 8, 12 | 0.2075, 0.1258, 0.0629, 0.0157, 0.0039; never 0 |
| C3 | simple nonunifilar source: mixed states P(A) = 1, 1/2, 1/3, 1/4, …; C_μ (truncated at 200) | 2.7115 bits; 2 hidden states (rank ≤ 2) |
| C4 | two-state IFS: h_μ, λ, −h_μ/λ (upper bound on d_μ) | 0.655 nats, −2.741, 0.239 |
| C5 | DF2 split: JS of children's one-step morphs at equal and unequal routed rates | 0.0 at (1, 1); 0.0701 bits at (1.4, 0.6) |

None models her, another party or a situation.

---

## 13. Sources

**Checked this session (web):**
- [Barnett and Crutchfield, arXiv 1412.2690](https://arxiv.org/abs/1412.2690), read in the original (§VI eq. 9; Props. 5–6; Thms. 1–3; §VII).
- [Shalizi and Shalizi, CSSR, arXiv cs/0406011](https://ar5iv.arxiv.org/html/cs/0406011), read.
- [Jurgens and Crutchfield, arXiv 2102.10487](https://ar5iv.labs.arxiv.org/html/2102.10487), read (eqs. 11, 13–15).
- [Brodu, arXiv 0902.0600](https://arxiv.org/abs/0902.0600), abstract and record.
- [Brodu and Crutchfield, arXiv 2011.14821](https://arxiv.org/abs/2011.14821), abstract and record.
- [Still, Crutchfield and Ellison, arXiv 0708.1580](https://arxiv.org/abs/0708.1580), abstract.
- [Strelioff and Crutchfield, arXiv 1309.1392](https://arxiv.org/abs/1309.1392), abstract.
- Löhr and Ay 2009 and Löhr 2012, records.

**Prior reading:** Crutchfield and Young 1989; Shalizi and Crutchfield 2001; Crutchfield, Ellison and Mahoney 2009; Blackwell 1957; Ferns, Panangaden and Precup 2004; Subramanian et al. 2022; Smith, Parr and Friston 2019.

**In the record:** CF1, CF2, CG3, CP6, DE1, DF1, DF2, DF4, DF6, critic-CCDF1, critic-CCDF2, deuflhard-weber-2005-pcca-plus.md.

No dataset or code was downloaded. No experiment was run.
