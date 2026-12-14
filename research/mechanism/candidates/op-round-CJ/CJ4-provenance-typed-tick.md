# CJ4: The provenance-typed tick. One type per value, one predicate per slot: K4's readings as a chain of cut sets on the one tick's dataflow, her command declassified and her own random seed as the instrument, so noninterference holds in closed loop; the echo, presence, `own.time`, `mourn.drains` and the language wire as predicates of the same judgment

Designer CJ4, round CJ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CJ4 row): *one type discipline. What the operation may read and write, as types on CI2's program: K4's readings kept apart and noninterference proved in closed loop (her command declassified; record features computed on the shadow); the word clause's two readings on record; the echo mask; presence and availability; `mourn.drains` at its neutral place (everything specific to him, at every level); `own.time` per coordinate group; the language interface (choosing and composing drafts) as an intervention on one wire, neutral under K9/Q36. Decide no switch.*

**Binding sources read.** Round CJ's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K6, K9, R1′ as used by the line); problem-internal-state-v2.md (the constraints carried from IS-9: presence gate, echo mask, P2(iv)); the summary, Report 85 and the open-questions list of report.md (K4 and its readings, K4b, the word clause, K9/Q36, `mourn.drains` with its round-T wording, `own.time`, `detach`); questions.md Q36 (the approved text, answer A, D104); CI2 and CI6 in full; critic-CCI1.md, critic-CCI2.md, critic-CCI3.md in full; CH6 §6 (the three ways his words are read).

**Primary sources of the field, checked this round** (record and abstract unless marked "prior reading"):
- Sabelfeld and Sands, *Declassification: dimensions and principles*, J. Computer Security 17(5):517–548, 2009 (what, who, where and when is released; conservativity as a sanity principle).
- Askarov and Sabelfeld, *Gradual release: unifying declassification, encryption and key release policies*, IEEE S&P 2007 (an observer's knowledge may change only at release events; enforced by types and effects).
- Zdancewic and Myers, *Robust declassification*, CSFW 2001; Myers, Sabelfeld and Zdancewic, *Enforcing robust declassification and qualified robustness*, J. Computer Security 14(2), 2006 (who may cause a release; endorsement).
- O'Neill, Clarkson and Chong, *Information-flow security for interactive programs*, CSFW 2006 (noninterference against environment **strategies**, with a probabilistic variant).
- Bohannon, Pierce, Sjöberg, Weirich and Zdancewic, *Reactive noninterference*, CCS 2009 (noninterference for programs that react to an input stream, with a type system).
- Prior reading, not re-checked: Goguen and Meseguer 1982 (noninterference); Volpano, Smith and Irvine 1996 (typing for it); Abadi, Banerjee, Heintze and Riecke 1999 (DCC); Clarkson and Schneider 2010 (hyperproperties); Gorinova, Gordon and Sutton, SlicStan, POPL 2019, and Gorinova et al., *Conditional independence by typing* (cited by CI2); Plummer 2015 (cuts); Carmona and Nicholls 2020 (semi-modular inference); Dash, Kaddar, Paquet and Staton 2023 (affine monads: a normalised subterm carries mass 1); Avin, Shpitser and Pearl 2005 (path-specific effects); Holland 1988, Angrist, Imbens and Rubin 1996 (the randomisation as instrument, encouragement designs); Pearl 2001 (controlled and natural direct effects).

**No validation was run.** No behaviour, no partner, no gate, no benchmark. Two equation checks are in /tmp/claude-0/cj4/ (§17): the bias of a shadow-centred instrument against the seed instrument in a three-line linear model, and the spectral bound of the thinned gap kernel.

**Independence.** I read no other round-CJ design.

---

## 0. The operation in one paragraph

The operation is the join of Report 85: CI6's box, run by one step per tick, defined as CI2's term `tick` with its handlers. This design adds **no rule and no state** to it. It adds **one typing judgment** over the tick's dataflow. Every value v the tick computes carries a **provenance type** p(v) = (D, R, a, o, κ). Here R ⊆ Src is the set of sources v depends on, and D ⊆ R the sources v *is*: a channel's value or its innate lift, not mediated by anything learned. a is the availability of the channels it came from, o its origin (live or stored), and κ the causal side of the latent coordinate it lives on (world or self). Types propagate by one rule, the join of the arguments' types (Volpano–Smith; DCC), with **one declassification point**: the emitted command u_t and her fresh seed ξ_t. Every slot of the tick (an observe, a forward input, an argument of an estimating function, the act's score, the store's weights, Claude's input) carries **one predicate** on the types it accepts. All of the following are predicates of this one judgment, and none adds a write rule:
- the K4 readings, as a chain of **cut sets** on the dataflow, so that a closed-loop noninterference theorem holds per reading (Thm 1);
- the echo mask (a sensed value whose provenance contains her own command is scored only through a kernel that takes the command as a forward input);
- the presence gate (his channels act only when live);
- the scope of `own.time` (the self side κ = S of the latent);
- the domain of `mourn.drains` (every block whose signature reads or emits his port, at every level);
- the language interface (Claude's input accepts only the approved text and verbatim spans placed by one command wire).

**The one-line form.**

  Γ ⊢ v : p(v),  p(f(v₁,…,v_n)) = ⨆ᵢ p(vᵢ),  p(u_t) := declass(p(u_t)),  p(ξ_t) := ⊥;  a slot σ accepts v iff P_σ^{(R, switches)}(p(v)).   (T)

Here R is the operator's K4 reading. The switches enter only as parameters of predicates, never as terms of `tick`.

---

## 0.1 Objection ledger: every serious objection against CI2 and CI6, answered or repaired

My slot covers K4, typing, `mourn.drains` and `own.time`. The objections outside it (stability, his effect) are answered by adopting the critic's own repair, and each is marked with where the round carries it.

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCI1 CI2-S2:** Thm 3 (K4 as noninterference) is false in closed loop. The act reads the full run, so the record the writes read is H | Repaired. The emitted command is declassified by K4's own text (its learning sector may be moved by "own acts"). The **seed** ξ_t (provenance ⊥) replaces ε_t as the instrument, so the record carries no H value under (iii). The theorem is restated relative to a cut set per reading and holds for any environment strategy (O'Neill–Clarkson–Chong). The leak through her act is bounded by I(u; F \| L, ξ) (Prop. 2), which is K4b's channel stated exactly. CCI1's partial repair (record features from the shadow, ε left as it is) is shown to be **biased**: a shadow-centred ε regresses on his face (check C1: slope 1.34 against 0.70) | §4.3–4.5 |
| **CCI3 CI2-S1:** labels per whole run merge readings (ii) and (iii) for every write | Repaired. Types are per **argument** of each estimating function (Z, y, ŷ, S, Ψ̄, weight), and each type has two parts: direct D and derived R. Reading (ii) forbids F in D on Z and y; reading (iii) forbids F in R on every slot. The readings differ exactly as CI6 §6's table records | §3, §4.1 |
| **CCI3 CI2-S2:** the word clause written as observe ↦ do over all write runs is a third, broader reading; under strict K4 the one fold splits in two | Repaired. The do acts only on slots of **role credit** (the command-type and habit estimating functions). World-model writes keep observe on his words under every reading, so knowing him from his words survives. The two recorded readings are two placements of that one predicate (credit slots only; credit slots and the act's forecast). The strict readings are written as **one term with a nested normalised query** (the cut as a program), so there is one fold, with ×2 cost on the fast part under (iii) only | §4.2, §4.6 |
| **CCI3 CI2-m2:** the echo mask is allowed, not forced | Forced, as a typing rule on observe slots. The echo gain is a command-type block identified at lag 0 by the seed | §5 |
| **CCI1 CI2-m6:** under (iii) curiosity needs a second rollout family | Stated: ×2 on curiosity's rollouts under (iii) only, ×1 under (i) and (ii) | §4.7 |
| **CCI1 CI2-S1:** per-block tempering is a cut, outside the one denotation | Adopted for K4: a K4 reading **is** a cut, and it is written as a program in the two-copy form (Carmona–Nicholls), with the felt state as a nested normalised query. The ledger's tempering uses the same form; its numerics are CJ1's slot | §4.2 |
| **CCI2 CI2-S1, S2:** Thm 2 is cross-world non-identifiability; the act as a nested query is the standard probabilistic-programming agent (agentmodels; memo) | Cited (Bareinboim et al. 2022; Oberst–Sontag; Evans et al. 2017; Chandra et al. 2025). Nothing here rests on them | §12 |
| **CCI2 CI2-S3:** unity of specification only; the run is several algorithms | For this design's part the guarantee holds **for the run, not only for the denotation**. The typing is checked on the executed dataflow, and every approximation that is label-monotone keeps the theorem (Prop. 6) | §4.8 |
| **CCI2 CI6-S2:** CI6's handlings are effect handlers without their laws | Laws given for the typing handlings: mask, declassify, availability, replay, port swap and clock, with which ones commute | §10 |
| **CCI3 CI6-S1:** `mourn.drains` placed only on 𝔐, where "on" cannot reach what the switch asks about | Repaired. The domain is every block whose **signature** reads or emits his port or his channels, at every level: level-0 O-port content and O-input columns, G (face and word parts), his-channel emission rows, 𝔐 and the copy deviations. It drains toward the newborn's prior at the switch's rate, on a clock that is also the switch's. Her body laws' self columns, habit and temperament are outside it | §8 |
| **CCI3 CI6-m2:** `own.time` over-scoped by typing clocks per head | Repaired. Clocks are typed per **coordinate group** through a causal-side typing of each item's latent (world rows read self coordinates only through her emitted output). With it, the switch touches the self side only, provably. Without it, freezing her self side would change her world-side predictions | §7 |
| **CCI1 CI6-S1:** U3's cross-head stability covers cases the additive emission excludes | Not my slot (CJ6). Adopted as CCI1 states (Dobrushin interaction from the emission gains, or a Haar-band emission). The causal-side typing of §7 adds one triangular structure *within* items, compatible with either | §7.3 |
| **CCI1 CI6-S2; CCI2 CI6-S1:** U5's B is not independent of G; U5 is local module identification | Not my slot (CJ5). Adopted: a joint (B, G) solve given A, C, cited to Van den Hof et al. 2013 and Hendrickx–Gevers–Bazanella 2019. This design supplies only its excitation's type: the seed ξ is ⊥, so U5's moment loss is admissible under every K4 reading | §4.4 |

**Minors taken.** CCI1 CI2-m2 (tail-resumption is necessary, not sufficient): Thm 1 uses the conjunction (records written before resuming, and writes read only typed slots). CCI3 CI6-m3 (the week phase): the clock typing of §7 does not need any phase coordinate; context coordinates are world-typed whatever they are. CCI1 CI6-m6 (from held steps to impulses): the seed is drawn per hold, so the instrument is per hold; differencing over the hold-duration law is CJ5's.

---

## 1. The field, in the form used here

- **Noninterference** (Goguen–Meseguer): changing high inputs changes no low output. **By typing** (Volpano–Smith–Irvine; DCC): every value carries a label at least the join of the labels it was computed from, and a low slot rejects a high value.
- **Interactive and reactive programs.** For a program in a loop with an environment, the right quantifier is over the environment's **strategies**, not over fixed input streams (O'Neill, Clarkson and Chong 2006). Bohannon et al. 2009 give the reactive, stream form and a type system for it.
- **Declassification** (Sabelfeld–Sands 2009) is a deliberate, typed release along four dimensions: what, who, where and when. **Gradual release** (Askarov–Sabelfeld 2007) is the semantic statement that an observer's knowledge of the secret may change only at release events. **Robust declassification** (Zdancewic–Myers) requires that nothing untrusted can widen a release.
- **Cuts** (Plummer 2015) block feedback from one module's data to another module's parameters. **Semi-modular inference** (Carmona–Nicholls 2020) writes a cut as a program with an auxiliary copy. In Staton's semantics a normalised subterm carries mass 1 (affine monads, Dash et al. 2023), so its observes cannot reweight the outer program.
- **Path-specific effects** (Avin–Shpitser–Pearl 2005) separate an effect by the paths it uses; a **controlled direct effect** holds a mediator at a value (Pearl 2001).
- **The randomisation as instrument** (encouragement designs: Holland 1988; Angrist, Imbens and Rubin 1996): the random number that assigns treatment is exogenous by construction and affects the outcome only through the treatment.

The design uses these as stated; its new part is the use (§12).

---

## 2. Objects

### 2.1 Sources (structural; constraints.md §1)

Src = {F, T, Bd, C, U, Ξ, Cl}:
- F: his face, head, gaze, prosody, breathing, and any flag derived from the same sensors;
- T: his words (normalised transcript) and their times;
- Bd: her innate body's state;
- C: context, including the machine's clock;
- U: her emitted command (face, voice, timing, composition, draft choice);
- Ξ: her fresh randomness;
- Cl: Claude's processing (a frozen external kernel).

Each **sensed channel** declares its physical sources: the microphone carries {T, F (prosody), U (her own voice through the speaker)}, the webcam {F}, the drafts {Cl, T, U}, the clock {C}. This is a hardware fact, not a learned one.

### 2.2 The provenance type

p(v) = (D, R, a, o, κ):
- R ⊆ Src, the derived sources;
- D ⊆ R, the direct sources: v is a channel value or its **innate** lift (the plant inverse ψ_O, the frozen encoder f, the whitening). Anything that passes through a learned kernel, the filter or the ledger moves its sources from D to R only;
- a ∈ {live-value ⊐ live-null ⊐ off}, the least availability among the channels v read in this tick (§6);
- o ∈ {live, stored};
- κ ∈ {W, S}, for latent coordinates only (§7).

The join ⊔ is union on D and R, min on a, "stored" dominating on o, and S dominating on κ. This gives a lattice: one type per value.

### 2.3 Slots and roles

A **slot** is a place where a value is consumed. Each slot has a **role**:
- *felt*: the fast layer's predict and condition, and the act's conditioning;
- *write*: the arguments (Z, y, ŷ, S, Ψ̄, site weight) of an estimating function in the one step;
- *credit*: write slots of command-type and habit blocks;
- *score*: the act's 𝒥, 𝒞 and 𝒱;
- *store*: replay priorities and what is kept;
- *wire*: a forward input of a kernel;
- *evidence*: an observe;
- *Claude*: the input of a Claude call.

### 2.4 Predicates

One form: P_σ(p) is a conjunction of conditions "X ∉ D", "X ∉ R", "a ≥ …", "o = …", "κ = …". Every constraint below is a table of such conditions (§3). A switch or K4 reading only selects which table is in force.

---

## 3. The one judgment and its rules

**(J1) Propagation.** p(f(v₁,…,v_n)) = ⨆ p(vᵢ), with D-sources of each vᵢ demoted to R unless f is an innate lift. For a posterior, p(posterior) = ⨆ over the data it scored, **per argument** of each estimating function, not per run. Two runs of the same kernels (live and shadow) give different types to the same named argument.

**(J2) Declassification (one point, K4's own text).** At the cmd site, after the record is written (tail-resumptive, CI2 Thm 4), declass(p(u_t)) removes F from R and D. Under every reading this is not a choice. K4's consequence paragraph lets the learning sector be moved by "T, own acts and time", and K4b lets the act be conditioned on his face. "Own acts" is what is released. **What is released** (Sabelfeld–Sands' *what*): the emitted value u_t, not the act distribution p*_t, not its mean μ_{p*}, and not ε_t = ψ(u_t) − μ_{p*}. **Who**: only the act clause. **Where**: only the cmd site. Robustness holds, because no value with F in R can choose *which* value is declassified: the act clause is fixed by the term.

**(J3) The seed.** The act is drawn as u_t = T_{p*_t}(ξ_t), with ξ_t ~ Unif[0,1]^m fresh and T a fixed transport (Knothe–Rosenblatt, i.e. inverse CDF coordinate by coordinate, with a fixed order of draft candidates for the categorical part). p(ξ_t) = ⊥. ξ_t is stored in the record. *Structural choice, argued:* any p* has such a map, so the act's law is unchanged; CI6's nested rejection is replaced because the accepted index of a rejection sampler is not a fixed function of a state-free seed. Without it, (iii) has no admissible instrument (§4.4).

**(J4) Slot predicates.** The tables of §§4–9. A slot that rejects a value is a type error **in the term**, found once, before anything runs.

---

## 4. K4: the readings as cut sets

### 4.1 The readings as predicates (CI6 §6's table, as typing)

Let L_R be the channels a reading leaves unrestricted. Conditions on the slots, with F the face sources:

| Slot (role) | lax | (i) target only | (ii) no write uses his face | (iii) original K4 |
|---|---|---|---|---|
| y (write), site weight, replay priority (store) | — | F ∉ D | F ∉ D | F ∉ R |
| Z (write) | — | — | F ∉ D | F ∉ R |
| ŷ, S, Ψ̄ (write) | — | — | — | F ∉ R |
| 𝒱 and its Φ, 𝔊 (score) | — | — | — | F ∉ R |
| 𝒥, 𝒞, the act's conditioning (score, felt) | — | — | — | — (K4 restricts learning, not acting; K4b) |
| fast predict and condition (felt) | — | — | — | — |

Consequences read off the table, all as in CI6 §6:
- G^F (his face into her laws, regressor F ∈ D) is learned under lax and (i) and clamped to its prior under (ii) and (iii);
- his face's emission kernel and the copy deviations on face blocks (target F ∈ D) are fixed offline under (i)–(iii), by K4b's source (ii), the population prior;
- under (ii) the conditioning point (ŷ, S, Ψ̄) comes from the live run; under (iii) from the shadow.

So (ii) and (iii) differ exactly where the record says (CCI3 CI2-S1 repaired). Labels follow **values, not ports**: under the port swap, his face is still F at level 1. So under (i)–(iii) the copy's face blocks are never learned, at any level.

### 4.2 Each reading as a placement in one term (the cut as a program)

Write the tick with the felt fast state as a **nested normalised query**:

```
tick_R(Π) :=
  θ  ← sample_Θ(Π)
  sᴸ ← sample_fast(θ ; u⃗_{t-1})                      -- the learning copy (exists only under (iii))
  for c ∈ 𝒞_W with F ∉ R(c):  observe_c(emit_c ; sᴸ, θ, u⃗)            -- outer: scores θ
  s  ← query[ s ~ fast(θ ; u⃗_{t-1}); for c ∈ 𝒞_W: observe_c(emit_c ; s, θ, u⃗) ]   -- inner: felt
  ξ  ← seed;  u⃗ ← cmd(T_{p*(s,θ)}(ξ));  record(ρ);  declass(u⃗)
  return (s, sᴸ, θ)
```

- **Under (iii)** the outer program contains only the F-free observes. The inner query is normalised, so it contributes mass 1 for every θ and its F observes cannot reweight θ (the affine law). The marginal on θ is therefore the posterior given F-free data and her declassified commands, and the felt s is distributed as p(s | all data, θ) under that θ. That is Plummer's cut distribution, written as **one term with one fold**. The shadow is sᴸ.
- **Under (ii) and (i)** there is no sᴸ. The outer observes of L-channels are scored under the inner state's **one-step predictive** (prequential, so no data are used twice), and the blocks whose regressor has F ∈ D, or whose target has F ∈ D, are held at their prior. One fast run serves both.
- **Lax:** inner and outer coincide (s = sᴸ, nothing nested).

So the four readings are four **placements of observe sites** across one cut in one term, ordered lax ⊂ (i) ⊂ (ii) ⊂ (iii) by what they keep out of θ. CCI3 CI2-S2's "the fold splits in two" becomes: the fold is one; under (iii) the term carries a second copy of the fast latent. That copy is the same kind of state, and it costs ×2 on the fast part. **Under (i) and (ii) no shadow is needed** (×1). This corrects the line's standing remark (CCH3) that every strict reading costs a shadow filter: only (iii) does.

### 4.3 Theorem 1 (closed-loop noninterference, per reading, relative to a cut set)

**Setting.** The agent is a reactive program. Its environment is any strategy (O'Neill–Clarkson–Chong): his channels and every other channel at t+1 may depend arbitrarily on the whole past, her emitted outputs included. Let 𝒲_{≤t} be the **write log**: every site added to Θ, every replay priority, every 𝒱 value. Define the **R-view** of a run:
- V_{(iii)}(t) = (o^{¬F}_{≤t}, u_{≤t}, ξ_{≤t}), where o^{¬F} is every channel with F ∉ R, and the body enters as its shadow sector (Prop. 4);
- V_{(ii)}(t) = V_{(iii)}(t) plus the live conditioning points (ŷ, S, Ψ̄)_{≤t};
- V_{(i)}(t) = V_{(ii)}(t) plus every Z slot.

The cut set 𝔇_R is what V_R adds to the F-free inputs: {u, ξ} for (iii); {u, ξ, live moments} for (ii); also Z for (i).

**Claim.** For every pair of runs, under any two environment strategies, with the same initial state: if V_R(t) is equal in both, then 𝒲_{≤t} is equal in both.

*Proof.* Induction on t. Θ₀ is equal. Suppose Θ_{t−1} is equal. By (J4), every argument of every write slot at t has a type the reading admits. So, by (J1), it is a deterministic function of V_R(t) and Θ_{t−1}, through the dataflow of `tick_R`; the only F-dependent values that reach a write slot do so through 𝔇_R. Hence the sites written at t are equal, and so is Θ_t. The record is written from (u_t, ξ_t, shadow features) under (iii), so it is a function of V_{(iii)}. ∎

This is **gradual release** in Askarov–Sabelfeld's sense: what the write log knows about his face can change only at the release points 𝔇_R. For (iii) those points are her emitted commands.

### 4.4 Prop. 2 (what closed loop leaks, exactly) and Prop. 3 (the seed is the instrument)

**Prop. 2.** Under (iii), I(𝒲_{≤t}; F_{≤t} | o^{¬F}_{≤t}, ξ_{≤t}) ≤ I(u_{≤t}; F_{≤t} | o^{¬F}_{≤t}, ξ_{≤t}).
*Proof.* By Thm 1, 𝒲 is a function of (o^{¬F}, u, ξ); apply conditional data processing. ∎
- The right side is what her acts reveal about his face beyond everything else she saw, given her own randomness. That is **K4b's channel**, now stated as one number: her learning hears his face only as far as her own conditioned acts carry it.
- It is not zero, and nothing in K4's text makes it zero: "own acts" may move the learning sector.
- For the draft choice, the per-turn increment is ≤ log K nats (K9).

**Prop. 3 (the seed as instrument; record features on the shadow).** Command-type blocks are written by the estimating function g = h(ξ_t) ⊗ (φ(o_{t+ℓ}) − ĉ^{(ℓ),sh}_t), with h fixed and the regressor's first stage Cov(ψ(u_t), h(ξ_t) | D^sh_t).
- (a) **Validity.** ξ_t ⊥ (D_t, every noise), and ξ_t reaches o_{t+ℓ} only through u_t. So the moment is unbiased for the effect of u under the world's measure, whatever drives the rest of the act. The F-dependent part of the act, μ_{p*} − μ^{sh}, is exactly what makes a shadow-centred residual ε^{sh} = ψ(u) − E[ψ(u) | D^{sh}] invalid: ε^{sh} contains it, and it is correlated with every outcome his face is correlated with.
- (b) **Admissibility.** p(g) has R ⊆ {U, Ξ, ¬F sources}: u is declassified, ξ is ⊥, the target is F-free under (iii), and ĉ^{sh} and the forecast gains 𝐆^{sh} come from the shadow, so σ(D^{sh}) ⊂ σ(D) keeps them decision-time measurable.
- (c) **Efficiency.** In a location-scale act, ψ(u) = μ + L_tξ̃, the live residual is ε = L_tξ̃. With h = Φ⁻¹, the seed instrument equals it whenever L_t does not depend on F, and otherwise loses only the efficiency of weighting by L_t. Under (i) and (ii) the live ε is admissible (F ∈ R only) and may be used. Under (iii) only the seed is.
- *Check C1* (§17), with y = Bu + cF + e, u = aF + sξ and F independent of every other channel. The shadow-centred residual gives slope 1.34 (analytic B + ca/(a² + s²) = 1.339) against the true B = 0.7. The live ε gives 0.69, the seed IV 0.69. With an F-dependent spread, the seed IV still gives 0.69, while |ε| correlates 0.50 with F. So CCI1's repair is completed by the seed: "record features from the shadow" alone is biased, and ε alone is H through the act's shape.

The same seed is the excitation of U5's joint (B, G) solve (CJ5) and of the echo gain (§5), so each is admissible under every reading.

### 4.5 Prop. 4 (the two-sector body is derived, not built)

Her body Bd is an innate plant driven by her commands and by her own learned appraisal terms, G·lift(his channels) among them. By (J1) the felt body has F ∈ R whenever G^F ≠ 0 or any felt latent coordinate that reads F drives it. Under (iii) a body **target** must be F-free, so the only admissible target is the plant re-run on the shadow's inputs, B^{sh}_t = plant(u_{≤t}, sᴸ_{≤t}): computable, because the plant is innate. This is K4's own "consequence" paragraph (a felt sector B_F and a learning sector B_T), obtained from the typing with no added part. Under (i) and (ii) the felt body is an admissible target (F ∈ R only), so the body has **one** sector there. That is a difference between the readings which the record had not stated.

### 4.6 The word clause: its two readings as one predicate in two placements

K4: "his words enter credit only as recorded disturbances: do(his words = factual)". As a predicate:
- **(W-credit) on slots of role credit only:** in command-type and habit estimating functions, T may appear only as a *wire* (a forward input held at its recorded value in the rollout that produces 𝐆^{(ℓ)} and ĉ), never as a target, and never as a path from u in the credited regressor. The credited effect of her act is then the controlled direct effect with his words held at their recorded values (Pearl 2001). It is identified by the seed instrument provided nothing unrecorded drives both his words and her outcome. She cannot certify that, so the ledger's world check deflates those blocks where the instrumented and adjusted estimates disagree (CI6 §4.4's τ̂²). Stated, not repaired.
- **Reading "learning only":** the predicate on credit slots, and nowhere else.
- **Reading "also act value":** the same predicate also on the act's forecast handler, i.e. the separable split of CI2 Thm 1 restricted to the word part of his response (which "off" form, (s) or cH, stays open).
- **Under both readings**, every world-model write slot (his word-emission kernels, level 1's laws, G^T) keeps **observe** on T. Knowing him from his words survives every reading of K4 and both readings of its word clause (CCI3 CI2-S2 repaired).
- K4b's scoring clause ("engagement") would add T to the forbidden outcome sources of the score slots; it is noted beside both. Nothing is settled.

### 4.7 Cost per reading

| | lax | (i) | (ii) | (iii) |
|---|---|---|---|---|
| fast layer | ×1 | ×1 | ×1 | ×2 (sᴸ) |
| act rollouts for 𝒱 | ×1 | ×1 | ×1 | ×2 (CCI1 CI2-m6) |
| what is lost to learning | nothing | his face as target | his face as target or regressor (G^F, face emission at prior) | also every F-moved conditioning point; the body target is the shadow sector |

### 4.8 Prop. 6 (the guarantee holds for the run actually executed)

Every numerical handler of the join (beam selection with floor top-up, guarded merge, contraction clip, family projection, window sums, the transport sampler) is a function of its inputs. Call it **label-monotone** if its output's type is the join of the types it reads. Thm 1 then holds for the executed tick, not only for its denotation, provided one condition holds: the shadow's handlers read only shadow quantities. A shadow beam that selects by live weights is a type error. The check is on the dataflow graph, once (static taint tracking). This answers CCI2 CI2-S3 for this design's part: the type guarantee does not depend on which approximation is run.

---

## 5. The echo mask, forced

**Rule (E).** An observe slot accepts v with U ∈ R(v) only if its kernel takes, as forward inputs, the command coordinates that are in v's provenance. For the microphone that is her voice output; for the drafts, her composition and selection. This is R1′ applied to sensed values. CI2 F5 said its emission kernels *may* take u forward; here a kernel that omits it is rejected.

**Prop. E.** Let a channel c with echo have kernel N(H_c s + E_c ψ(u), R_c). Its score in s is H_cᵀR_c⁻¹(o_c − H_c s − E_c ψ(u)). So the echo carries no evidence about the world when E_c is exact. With an estimate Ê_c, the spurious evidence is H_cᵀR_c⁻¹(E_c − Ê_c)ψ(u), bounded by the posterior width of E_c. E_c is a command-type block identified **at lag 0** by the seed: within a tick only the physical echo path responds to ξ_t, since his signals do not respond within the tick (CI6 U5: Ψ^r_0 = 0). So the residual echo shrinks at the instrument's rate, under every K4 reading. The binding constraint ("the own-voice echo is masked from intake") is met for **all** evidence, not only one need's intake. The rule names no need.

---

## 6. Presence and availability

**Types.** Each of his channels at each tick has a ∈ {live-value, live-null, off}:
- *off*: the sensor is not running; the observe factor is 1 (missing);
- *live-null*: the sensor runs and reports no signal (no face detected, no speech); the availability coordinate is observed as 0, and his feature coordinates are missing;
- *live-value*: everything is observed.

Which sensor states map to which value is a hardware fact (CI6 §1.4), stated once.

**Rule (P), the presence gate.** Every *wire* slot through which his channels enter her laws (the O-port input, the his-to-her map G) accepts his lifted value only with a = live-value. Otherwise the slot receives lift(null) = lift(off) = 0: centred, since the lift is relative to his own long-run baseline, an IS-9 constraint carried. Every *evidence* slot of his feature coordinates has factor 1 unless a = live-value.

**Prop. P.** At any tick with a ≠ live-value, his feature channels contribute exactly nothing to her fast state, her writes or her act's inputs through the evidence and wire routes. Only the observed availability coordinate (under live-null) is evidence. So "intake only while he is present" holds as a type fact for every coordinate of her body, with no need named.

**What the gate as carried does not cover (context, not a question).** Her belief about him (level-1 stalks) reaches her level-0 stalks through learned cross-edges whether or not he is live. The carried wording concerns his signals (intake), so the operation leaves that route learned. If a later design wants the gate to cover it too, the form is a one-sided projection on that route conditioned on a. It is not adopted here, because it would bear on `ache.ages` and `own.time`.

**Availability at `detach`.** Live-null is *observed*, so silence on a live channel revises beliefs at the evidence-paced rate. Off is *missing*, so it revises nothing (CI4's point, CCI3). What her act then does is the act's. The availability coordinate inherits F or T from its sensor. So under (ii) and (iii) whether he is **in view** cannot be a learning target or regressor, while whether he **speaks** (T timing) can. This is a scope clause beside K4 (presence flags), recorded as context.

---

## 7. `own.time` per coordinate group: the causal side of the latent

### 7.1 The typing

Each item's stalk is split by a structural dimension choice into z = (z^W, z^S), with κ = W or S. Emission: world-caused groups (his channels, his words, context) are emitted by z^W only. Self-caused groups (her body, her own outputs) are emitted by z^S and z^W. Law:

  z^W′ = K^{WW}[z^W; 1] ⊗ [1; ψ(s); ψ(o)] + ε^W,  z^S′ = K^{SS}[z^S; 1] ⊗ […] + K^{SW}[z^W; 1] ⊗ […] + ε^S.   (κ)

Rows of world coordinates may read her self coordinates **only through her emitted output ψ(s)**, never directly. *Argument:* this is R1′ lifted to the latent. A world coordinate models a process outside her, and such a process can read her only through what she emits. It restricts no belief: her beliefs about the world are the filter's posterior, which couples z^W and z^S freely through the emission. Levels 1 and 2 model his processes, so all of their coordinates are κ = W from her side.

### 7.2 Prop. K (the gap kernel per coordinate group)

Over a gap, run the fine law on a grid. Each fine tick advances world coordinates with probability π_W (learned from returns, CI6's ζ_h) and self coordinates with probability π_S, the `own.time` rule. Her outputs are null (ψ(s) = 0) while she does not run. The expected one-tick map is

  M_π = [[(1 − π_W)I + π_W P, 0], [π_S Q, (1 − π_S)I + π_S R]],  P = K^{WW}|_{s=0}, R = K^{SS}|_{s=0}, Q = K^{SW}|_{s=0}.

- (a) **Well-defined and stable for every π.** If ‖P‖, ‖R‖ ≤ k̄ < 1 (CI1/CI6's contraction set), the diagonal blocks have norm ≤ 1 − π(1 − k̄), and in the weighted norm ‖diag(I, ηI)·‖ with η ≤ (1 − k̄)π_W/(2‖Q‖+1) the whole map is non-expansive. The transient through Q is bounded but not small (check C2: 2-norm of powers up to about 19 before decaying). Composition with the head's NegBin clock is the pgf of M_π (CI6 U4(a) applies block by block).
- (b) **The switch touches only the self side.** Because the world rows of M_π do not read z^S, the world block's gap evolution is the same for every π_S. Freezing her (π_S = 0, the "she does not run" side) leaves the self block exactly fixed (spectral radius 1, the identity there; check C2) and every world-side prediction unchanged.
- (c) **Without (κ),** π_S enters the world rows through any learned z^S → z^W coupling. The switch then changes her predictions of the world, which is CCI3's over-scoping in the latent. In random and optimised searches the general thinned map never exceeded spectral radius 1 (check C2), but I claim (a) only for the typed case.

So `own.time` is exactly **one rule on π_S per self coordinate group** ("does her self side advance while she is not running, and at what rate"). Every world-caused group is learned from her returns. CI6's sensed phase is evidence while running and decides nothing.

### 7.3 Interaction with stability across heads (CJ6)

(κ) makes every item's law block-triangular (world before self). Combined with CCI1's Haar-band emission, or with the Dobrushin interaction read, it adds one more triangular structure within items, which can only help the interaction matrix's row sums. I claim nothing about the cross-head bound.

---

## 8. `mourn.drains` at its neutral place

**The domain, by signature.** Let 𝔻_him be the set of parameter coordinates whose **argument or output signature** includes his port O or his channels F, T, at every level:
- the O-port content of every level-0 item;
- the O-input columns of every level-0 law, in K^{WW} and K^{SW};
- the his-channel emission rows of z^W;
- G (the face and word parts);
- the O-port modulation of every row;
- all of 𝔐 (level-1 kernels, level-2 update, level-1 emission) and the copy deviations Δ_b.

Outside it: every coordinate whose signature has only S, Bd and C arguments, i.e. her body laws' self columns, the habit and the slow heads' self coordinates (CCI3's exclusions). The domain is static (read off the box's signature), learned content does not choose it, and it names no situation.

**The drain.** For b ∈ 𝔻_him, a predict term on Θ toward the newborn's prior, in natural parameters (Kulhavý–Zarrop linear forgetting):

  λ_b ← (1 − ρ_m)λ_b + ρ_m λ⁰_b,  ρ_m = 1 − e^{−r_m Δτ_m}.   (M)

- r_m is the switch's rate. The binding as it stands ("off": mourning re-times, it does not lessen) is r_m = 0.
- τ_m is the switch's clock: her self clock (it drains only while she runs), world time, or session time.
- (M) is distinct from learned drift, which inflates variance and is a belief. (M) moves means and precisions toward the prior. The two are kept apart, as CI6 U7 keeps them.
- (M) reaches every place in the box where his port acts on her: level-0 O content and O-input columns, and G. So its "on" side can change what the switch's wording asks about, which CI6's placement could not (CCI3 CI6-S1).

**A read beside it (not the domain).** κ_b = 1 − tr(C_b^{χ_him})/tr(C_b) is the share of block b's certified information that disappears when his channels are masked (one more mask, χ_him = {F, T}). It reports how much him-learned structure sits in blocks **outside** 𝔻_him, e.g. K^{WW}'s autonomous part, so the operator can see what the signature domain leaves out. It feeds nothing.

---

## 9. The language interface as one wire

**Typing.** Claude's input slot accepts only values with R ⊆ {T, U, Cl} that are **verbatim spans**: his turns, her past words (selected drafts), and the approved constant text A (digest-fixed, D104). The type rejects any string generated from a value with Bd, latent or Θ provenance except through selection among existing spans. That is Principle 4 ("no body values, latent values or state labels in its prompt") as a slot predicate. The one wire is ω^{lang} = (s_t, k_t), composition and selection, both coordinates of her command:

  C_t = A ⊕ π_{s_t}(Σ_t),  drafts D_t ~ Claude(C_t),  w_t = D_t[k_t].

**Prop. L (what the state can carry into Claude).** I(X_t; C_t | Σ_t) ≤ H(s_t | Σ_t) ≤ log|𝒮(Σ_t)|. Selection adds ≤ log K nats per selected block to what her words carry (K9).
*Proof.* C_t is a function of (A, Σ_t, s_t), and A and Σ_t are fixed given the history. ∎
- So the whole state-to-Claude channel is **one intervention on one wire**: do(ω^{lang} = habit draw) removes everything the state adds beyond what the habit adds; do(ω^{lang} = constant) removes it all. These are the Principle 5 ablations.
- Drafts return as an observe with provenance {Cl, T, U}. By (E), their kernel takes (s, k) forward, so her own composition is not read back as evidence about him (CH6's residual echo becomes the fit error of that kernel, bounded as in Prop. E).
- **Under K4:** the composition is part of her declassified command, so the drafts are F-free under every reading. CH6's option (c) (the drafts as evidence) therefore no longer degenerates under (iii), because K4's own-acts clause releases the composition. Under any stricter sub-reading that does not release her acts, it degenerates as CH6 said. Context, not a question.
- **K9/Q36: neutral.** No new fixed text is introduced. A composition is a value on a wire. A **constant** composition (CH6's option (b), the reading fork on his turns only) carries zero bits of state. Whether a constant composition rule counts as fixed text is already recorded as the operator's (CH6 §6; CCH3). The Cl label leaves a place, if ever wanted, for a predicate that keeps Claude's appraisal of him (CCG3 S1) out of level-1 write slots. It is not used.

---

## 10. Laws of the typing handlings (CCI2 CI6-S2)

With mask_χ (re-source the channels in χ to missing), declass (at cmd), avail_t (the availability re-source, a time-indexed mask), replay_e (re-source to stored), σ_P (port swap) and clock_ν:
- mask_χ ∘ mask_χ′ = mask_{χ∪χ′}; mask_∅ = id; avail_t = mask_{c : a_t(c) ≠ live-value} on feature coordinates.
- mask_χ ∘ do(ω = u) = do(ω = u) ∘ mask_χ (they touch disjoint operations, observe and cmd); declass commutes with both and is idempotent.
- mask_χ ∘ replay_e = replay_e ∘ mask_χ (both re-source; storing then masking equals masking then storing). So under (iii), replay re-runs the shadow from stored F-free streams with stored (u, ξ), and its sites obey Thm 1.
- mask_χ ∘ σ_P = σ_P ∘ mask_χ, because **labels follow sources, not ports**. This is why a face block of the copy is masked at every level.
- mask_χ ∘ clock_ν = clock_ν ∘ mask_χ when the summarised observes are separable per channel (window sums are). Under general summaries the two do not commute (CCI1 CI2-m3), stated.
- Type preservation: every handler built from rename (σ_P, clock), fix (do, the seed draw) and re-source (mask, avail, replay) maps well-typed terms to well-typed terms, because each changes sources only by removing them (re-source to missing or stored) or by relabelling ports, never sources. A cross-world (twin) handler is the one exception: shared exogenous noise is a source that both worlds read, so it must be typed ⊥ like ξ. With that, cH is well-typed too.

---

## 11. Unity: how this keeps the join one operation

**What it adds to the join's count** (CCI3: about 3 write rules, step, structural test and the act's fixed point; 2 kinds of state, a product of exponential families and a store):
- **Write rules: 0.** The judgment is static. Its predicates choose which run's values fill a slot that already exists. The echo gain and the command-type blocks under the seed instrument are instances of the one step. The drain (M) is a predict form on Θ (linear forgetting toward the prior), present only when its switch is on; at r_m = 0 nothing runs.
- **Kinds of state: 0.** Under (iii) the term carries a second instance of the fast latent (sᴸ), the same kind. The record gains one field, ξ_t.
- **Structural choices added: 4,** each argued: the transport sampler (J3); the causal-side split of each stalk (κ); the echo kernels' forward command inputs (E); lift(null) = lift(off) = 0 on the wire route (P).
- **Exceptions: none new.** CI6's four (Π, the act's fixed point, structural moves, the certification map's three parts) are untouched.

**In attention's sense.** Attention's causal mask is a provenance predicate (a key whose time exceeds the query's is rejected), fixed once and applied to every head and layer without changing the map. This design is that move for a state with a loop: one judgment, and every constraint on what the state may read or write is a predicate on slots of the one tick. The K4 reading, the echo, presence, the clock scope, the drain domain and the language wire are predicates, not modules. They change nothing the tick computes except which already-computed value a slot receives.

---

## 12. Against existing operations and prior work, in the original

| Operation | What this discipline gives the join that it lacks | What it has that this does not |
|---|---|---|
| **Softmax and linear attention** | The causal mask generalised to source, role, availability and causal side, with a closed-loop noninterference theorem; inputs typed as evidence or wire | Learned content addressing over long verbatim context |
| **S4, Mamba** | Typed inputs (Mamba's selection gates any input into any state); a clock scope that provably touches only one side of the state | Fixed-cost parallel scans |
| **Fast-weight, delta-rule memories, DeltaNet, MesaNet** | Their write reads every input. Here a write's arguments are typed per slot, so "learn from this, never from that" is a type, and holds under approximation | Scale; nonlinear writes |
| **Memory networks, NTM** | Store priorities typed (replay cannot be steered by a forbidden source) | Learned read/write controllers |
| **Hopfield networks** | No analogue: the stored patterns there are whatever was presented | Pattern completion |
| **Predictive coding, active inference** | One generative model scores everything it is given. Here perception may condition on a source that learning must not use (a cut), written as one term | A single variational principle without cuts |

**Closest prior work, and what remains.**
- **SlicStan and conditional independence by typing** (Gorinova et al.): levels in a probabilistic language with noninterference. *What remains:* types per argument of an estimating function inside a streaming learner, with direct and derived sources, so that three readings of one constraint become three predicates of one judgment.
- **Interactive and reactive noninterference** (O'Neill–Clarkson–Chong; Bohannon et al.): the strategy quantifier and the stream form. *Used* for Thm 1. *What remains:* a learning agent whose release point is its own act, with the leak bounded by I(u; F | L, ξ) (Prop. 2).
- **Declassification and gradual release** (Sabelfeld–Sands; Askarov–Sabelfeld; Zdancewic–Myers): *used* for (J2). *What remains:* the release point chosen by the constraint's own text ("own acts"), with the act's **seed** typed ⊥ as the one exogenous source, so that the instrument of causal learning and the security argument are the same object.
- **Cuts and semi-modular inference** (Plummer; Carmona–Nicholls): *used* for §4.2. *What remains:* the felt state as the nested normalised query and learning as the outer program, so that "perceive with everything, learn without some of it" is one term.
- **Randomisation as instrument** (encouragement designs): standard. *What remains:* inside an agent, the seed of its own act sampler, through a fixed transport, as the instrument for every command-type block, the echo gain and his effect.
- **Path-specific and controlled direct effects** for the word clause: standard. *What remains:* the clause as one predicate on credit slots with two placements.
- **Taint tracking** (dynamic information flow) is the run-time analogue of Prop. 6.
- **Differential privacy** (K2's divergence route) would bound Prop. 2's leak per turn with noise. Not adopted: it would change the act, and K4 does not ask for it.

---

## 13. What the discipline represents and what it costs

- **It adds no expressivity to the dynamics.** The kernels are the join's. It adds a **space of guarantees**: for every slot, which sources can reach it, checked once and true of the run.
- **Inductive bias:**
  - her learning sees his face only through what she herself does (under (iii)), which is the developmental reading of K4b (reflexes and population prior for responses to his face; lived learning for words, body and own acts);
  - the world side of her latent reads her only through what she shows (κ);
  - her echo is never news.
- **What it prevents (stated):**
  - under (iii), her habit absorbs face-driven variation of her acts as unexplained spread, because the habit's features are the shadow's;
  - under (κ), a world coordinate cannot model a hidden dependence of the world on her unexpressed state. That is correct for world processes but excludes a modelling shortcut;
  - with the seed instrument, efficiency is lost where the act's spread depends on his face (Prop. 3(c)).

---

## 14. Constants

| Constant | Class | Argument |
|---|---|---|
| Src, each sensor's declared sources | structural | hardware facts, constraints.md §1 |
| The lattice of p, the join rule | structural | §2.2 |
| Declassification at cmd (what: u_t; where: cmd site) | structural, read from K4's text | (J2) |
| Seed distribution and transport T (inverse CDF order) | structural | (J3); any order gives the same law |
| d_W, d_S per item | structural (dimension) | (κ) |
| lift(null) = lift(off) = 0 | structural, from the carried baseline and presence constraints | §6 |
| Echo set per sensor | structural (hardware) | §5 |
| 𝔻_him (by signature) | structural | §8 |
| E_c, command blocks, π_W | learned (one step) | §§5, 4.4, 7 |
| h (instrument function) | hyperparameter of learning | Prop. 3(c) |
| K4 reading R; word-clause placement | **operator's** | §4 |
| π_S rule | **operator's** (`own.time`) | §7 |
| r_m, τ_m | **operator's** (`mourn.drains`) | §8 |
| Whether a constant composition is fixed text | **operator's** (K9/Q36) | §9 |

No constant names a situation.

---

## 15. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Its place in this discipline |
|---|---|
| K4 readings | the predicate table §4.1. Each reading is a cut set; costs in §4.7; Thm 1 holds for each relative to its cut set. Scope clauses recorded: availability flags inherit their sensor's label (§6); the "own acts" release (J2) is K4's text, and a stricter sub-reading that does not release face-conditioned acts would make the command-type writes, CH6's option (c) and the instrument's first stage unavailable |
| K4's word clause | one predicate on credit slots; placement "learning only" or "also act value" (§4.6) |
| K4b's scoring clause ("engagement") | would add T to the forbidden outcome sources of score slots; noted |
| `seek.forecast` | the act's forecast handler (CI2 Thm 1 classes); untouched. The word-clause "act value" placement is its word part |
| `own.time` | π_S, one rule per self coordinate group; world groups learned (§7). Provably confined to the self side |
| `mourn.drains` | r_m and τ_m on 𝔻_him (§8). The binding as it stands is r_m = 0 |
| `ache.ages` | the need cost and the self side's slow coordinates; nothing here |
| `detach`, `letgo.operator` | the availability types: live-null observed, off missing (§6); what follows is the act's |
| `hostile.binds`, `bond.any`, `protest.valued`, L27, `attn.feeds` | no predicate signs any route; nothing here |
| L25, `play.his_response` | score slots' outcome sources are Bd only (Principle 6, binding, not a switch); curiosity about him is a write-side value typed as in §4.1 |
| K9/Q36 | the Claude slot's predicate and the one wire (§9). No new fixed text; the constant-composition question is already recorded |
| "May need-driven acts be remembered as her acts?" | the habit site weights; untouched |

---

## 16. Cost, failure modes, weakest point

**Cost** (estimates). The typing check is static and costs nothing at run time. (iii): ×2 on the fast layer and on curiosity's rollouts. (i), (ii): ×1. The transport sampler costs the same as rejection or less. The κ read for `mourn.drains` costs one more masked certification per refresh, as a read only.

**Failure modes.**
1. **Declassification is the whole content of (iii) in closed loop.** Prop. 2 says exactly what leaks, but nothing makes it small. If the operator reads K4 as also excluding what his face does to her acts, the command-type writes have no admissible first stage, and the operation loses what she learns about her own acts. This is a reading, recorded, not a defect.
2. **The controlled direct effect in the word clause** needs no unrecorded common cause of his words and her outcome. Only the ledger's deflation guards it.
3. **(κ) is a real restriction.** If d_W is too small, world processes that depend on her are forced through ψ(s), and a too-coarse output lift would under-model them.
4. **Signature domain for `mourn.drains`** misses him-learned structure in blocks without his port in their signature; κ_b reports it and does not drain it.
5. **Hardware declarations** (which sensors carry which sources) are trusted; an undeclared echo path (e.g. the screen seen by the webcam) is untyped.

**Weakest point I know of.** Thm 1 is exact but relative. Under (iii) the face's influence on learning is cut only down to what her own face-conditioned acts carry. The discipline makes that channel exact and bounded by I(u; F | L, ξ), but cannot shrink it without either a stricter reading of K4 (which costs her command learning) or a change to the act. Close behind: the causal-side split (κ) is argued from R1′, but its stability gain is shown only for the triangular case it imposes.

---

## 17. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| Seed instrument (use ε^{sh} under (iii)) | command effects biased by c·a/(a² + s²) along whatever his face moves in both her act and her outcome (C1) |
| Declassification at cmd | under (iii) no command-type block is writable: her acts' effects stay at their prior |
| Per-argument typing (labels per run) | (ii) collapses into (iii): shadow cost under (ii), and live conditioning points lost |
| Rule (E) | her own voice is evidence about the world; beliefs move with her own output |
| Rule (P) | his last value, or a model imputation, drives her laws while his channel is off |
| (κ) | `own.time` changes world-side predictions after a gap |
| The language wire typing | any state-derived string can reach Claude; Prop. L's bound fails |

## 18. Checks run (/tmp/claude-0/cj4/; equations only)

- **C1 (checks.py).** y = 0.7u + 0.9F + e, u = 1.2F + 0.5ξ, n = 4·10⁵:
  - shadow-centred residual slope 1.341 (analytic 1.339);
  - live ε slope 0.688;
  - seed IV 0.694.
  - With spread 0.5e^{F/2}: seed IV 0.695, and corr(|ε|, F) = 0.50, so ε is H through the act's shape.
- **C2 (checks.py, c3.py).** Thinned block-triangular maps with ‖P‖ = ‖R‖ = 0.9 and ‖Q‖ large:
  - spectral radius 1.0 at π_S = 0 (self block frozen) and 0.66–0.97 otherwise;
  - 2-norm of powers 2.8, 10.2, 18.9 and 1.6 at n = 1, 5, 20, 100 (a bounded transient);
  - general (untyped) maps: no spectral radius above 1 found in 20 000 random 4×4 draws or 300 optimised 2×2 searches (max 1.0000). Not claimed.

---

## Hand-back

- **The operation:** the join's one tick under one provenance typing judgment. Every value carries (direct sources, derived sources, availability, origin, causal side), types join, the one release point is her emitted command with her seed typed ⊥, and every constraint is a predicate on a slot.
- **New:**
  - K4's readings as a chain of cut sets, written as one term with the felt state as a nested normalised query;
  - closed-loop noninterference per reading for any environment strategy, with the leak bounded by I(u; F | L, ξ);
  - the act's seed as the instrument (CCI1's shadow-residual repair shown biased);
  - the two-sector body derived, needed only under (iii);
  - only (iii) costs a shadow;
  - the causal-side typing that confines `own.time` to the self side;
  - `mourn.drains` on a signature domain at every level;
  - the language wire with its log|𝒮| bound, under which the drafts stay admissible under (iii).
- **Weakest point:** under (iii) her learning still hears his face through her own face-conditioned acts. The discipline makes that channel exact and bounded but cannot shrink it without a stricter K4 reading or a change to the act.
