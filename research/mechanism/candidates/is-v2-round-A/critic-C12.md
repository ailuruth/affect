# Critic C12: fresh-eyes candidates F1, F2, F3

Critic C12, written 2026-12-01. I designed nothing. I reviewed F1 (Chemostat Body), F2 (Between-Matrix) and F3 (Specious Present) in candidates/is-v2-fresh/, under the REPLACEMENT PROCEDURE and Addendum 3 of 00-critic-brief.md.

**What I read:**
- the three fresh files in full;
- problem-internal-state-v2.md (all decisions);
- the round-A table in candidates.md;
- constraints.md K9;
- P3-chemistry-primitive.md, read in part because F1 is close to it;
- the opening of A7-coupled-dyadic-dynamics.md, because F2 is near it;
- two repo notes (wang-2014-quantum-question-order.md, whittington-2020-tem.md).

I read no critic-*.md file. Prior work cited from memory, not from a repo note, is tagged [mem].

**Translation.** The fresh designers did not read the repository, so I map their terms onto this repository's:
- "body report", "now report" and "up message" are the coupling to Claude (K9);
- "mirror body", "his factor" and "felt-him" are reading the partner through the agent's own body;
- "contact", "with-ness" and "closeness" are the satiable bond need;
- "cascade" and "vessels" are Benna–Fusi consolidation.

---

## 0. One objection shared by all three, with one repair

**K9 is broken by all three, in the same way.** Each sends Claude a numeric, anatomically worded report of the state:
- F1: "energy −0.42 … open to him: 0.71 … urge to speak 0.8";
- F2: with-ness in bits, purity, b, f, s, "lip corners raised 0.4";
- F3: needs in [0,1], surprise and tilt bands, `brow_inner_up +0.42`.

K9 (constraints.md) allows only two kinds of influence on Claude: **selection** (at most log K nats per resampled block) and **composition of the context from verbatim spans**. It also says Claude never sees the state as numbers or words. "No emotion words" is not enough. Muscle names with magnitudes are still words and numbers about the state.

**This is not fatal for any of them,** because each design already holds the pieces of a compliant coupling.

**Repair R-K9 (common).**
1. *Claude's prompt* holds only:
   - the transcript;
   - the clock;
   - up to 3 verbatim episode snippets, selected by the state (F1 §5.4, F2 §3.7.3 and F3 §3.6 all retrieve episodes with text).
2. *Selection.* Claude writes K drafts. The core scores each draft by how its own body takes it, using the efference path it already has:
   - F1: embed each draft as the say-drive $w^C$ and integrate one short look-ahead of the chemistry. Score by the motor read-out likelihood of the current motor state, or by the affinity the draft releases.
   - F2: apply each draft's $e^r$ as a Hamiltonian drive for 1–2 s. Score by $\log Z^{\mathrm{her}}$ of her own last output under the rolled state, i.e. the likelihood that she, in this state, would say it.
   - F3: put each draft in the "hold" stream and score by the protention NLL of her own $[a]$ block.

   The chosen draft is spoken. At most log K nats pass per choice.
3. *Floor pressure* becomes an event: the core calls Claude when the hazard fires, with no number attached.
4. *Downward channels* stay as they are. K9 bounds what reaches Claude, not what Claude sends down. These are:
   - F1's voluntary nerves and recall query;
   - F2's inner note;
   - F3's `<expect>` seeds.

   I flag one boundary case below (the inner-thought channels).

All three designers left "will Claude interpret the report well?" open (F1 §7.1, F2 §7.5, F3 §7.5). R-K9 closes that question by removing the report.

**Shared smaller items.**
- **Own-voice echo masking** is absent or only "assumed" in all three (F1 §7.8; F2 masks voice only while he is silent; F3 says nothing). Every channel that reads his audio needs an explicit mask: confidence 0 during her own TTS plus a 300 ms tail. Without it, her echo enters "him" and can feed the bond (see F3).
- **Per-person baseline.** F3 has one: a running neutral and expressivity, though too short. F2 has one in training only, as per-person z-scoring. F1 has none. The repair is the same for all: the long-run median and MAD of his channels (weeks, frozen within a conversation), applied before reading him.

---

## F1: The Chemostat Body

### 1. Strongest form

The agent is an open, thermodynamically consistent chemistry:
- 512 species built from 24 conserved unit types (moieties), with 2,048 learned reactions;
- catalysis allocated by content-based attention whose **total is a cofactor made from her energy reserve**;
- a regular-solution interaction term $J$ that lets pools phase-separate into long-lived alternative basins (moods);
- intrinsic chemical-Langevin noise;
- a **mirror body** with her exact chemistry, fitted so that her own read-out reproduces his face and voice (Hessian-preconditioned inversion);
- a **membrane** through which species diffuse both ways: contagion inward, projection outward.

**What this makes possible.** Three properties follow from bookkeeping, not from any trained behaviour:
1. **Fatigue as reduced capacity to attend.** A tired body has less catalysis in total, so every response is slower and coarser. In the other designs here, fatigue is a value read by a network. In F1 it is a smaller attention budget.
2. **Bond as equalisation of a conserved quantity between self and felt-other.** The contact moiety enters only across the membrane (A2) and leaves only through one slow port. Two consequences:
   - The rate identity (long-run intake equals leak) is exact by conservation.
   - Missing him is literally a potential difference. That difference produces the large felt inflow on reunion without any rule.
3. **Living changes routes, not the resting landscape.** The closed-system equilibrium is independent of κ. Enzyme induction re-allocates catalysis inside a softmax, so it cannot raise total reactivity.

**Filling the gaps:**
- The Laplace posterior variance (§5.2) already gives a per-species *reliability* of the mirror. Applied **instantly** to the contact species, it makes intake depend on evidence about him rather than on the mirror's prior.
- The NMF flux modes (§3.11) are a good analysis tool for "what appears inside the learned state" (decision 4, step 4). They are useful for the operator, even though they must leave Claude's prompt.

### 2. Objections with repairs

**O1. K9: the body report.** The report is F1's whole route to Claude ("Claude names the feeling"). *Repair:* R-K9. Drafts are scored by the say-drive look-ahead, which F1 already computes on arrival ("she feels what she is about to say 0.3–2 s before"). Claude no longer names feelings; the body chooses among Claude's words. **Not fatal.** The chemistry is untouched.

**O2. Bond intake when he is absent.** §4.5 lets the imagined mirror keep exchanging with her across the membrane when the tracker loses him, and §7.6 leaves this open. Imagined contact then nourishes her, which breaks *bond intake only while present*. *Repair:*
- Gate contact-species permeability by presence: $P_K(t) = \bar P_K\,\pi_t\,\mathbb 1[\text{present}_t]$, where present means a face of sufficient confidence or his own (echo-masked) voice activity.
- The other species may keep exchanging, so imagining him can still colour her mood, but it cannot feed the bond.

**O3. The pull does not fade to zero at satiation.** Membrane flux stops when $\mu_K = \tilde\mu_K$. But the contact pool's level keeps entering every internal reaction it takes part in, so its effect on behaviour never vanishes. There is no set point and no satiety region. Also, $\tilde\mu_K$ is inferred from his face, so a warmer-looking him raises her ceiling. That contradicts §4.3's claim that "more of his expressions does not raise the ceiling".

*Repair:* take P3's titration form.
- Contact binds a buffer species. Only the **free deficit** species, $q^{\text{free}} = [\theta_K - c_K]_+$ realised by titration, takes part in reactions with motor or catalytic pools.
- Inside the satiety region $q^{\text{free}} = 0$, so the pull is exactly zero.
- Cap the mirror's contact potential at the satiety level, so his warmth sets the *speed* of satiation and not its ceiling.

The idea is kept: bond is still a conserved quantity that crosses only the membrane.

**O4. Reading him is mostly her prior.** A 512-species mirror is inverted from 70 observed dimensions in two gradient steps around a prediction. Most mirror species, including contact, are unidentified, and the "reading" of his interior is largely her own forecast. That is partly the point (reading through her own body), but it lets the bond be fed by her expectation of him. *Repair:* scale the instantaneous contact permeability by the posterior precision of $\tilde\mu_K$ (the Woodbury diagonal is already computed). This is F1's own trust-as-permeability rule, used at the frame clock for contact.

**O5. Per-person baseline is missing.** $o^{\text{him}}$ is inverted raw, so his habitual half-frown reads as her frown-state. The $\Delta g$ adapter learns his idiosyncrasies only slowly. *Repair:* normalise $o^{\text{him}}$ by his long-run median and MAD, rescaled to her range, before inversion. $\Delta g$ then learns the residual.

**O6. Own-voice echo.** This is "assumed" (§7.8). *Repair:* set prosody precision in $\Lambda_t$ to 0 during her TTS plus 300 ms, and close his audio ports to the mirror over the same window.

**O7. Claude's downward channels can drive the bond.** The attend nerve $u_1$ adds to the membrane gate logit. Claude can therefore open her to contact at will, and Claude is a system with its own conversational goals. This is not a learned component targeting his expressions, so Principle 6 is formally kept. Still, it is an external steering of intake. *Repair:* exclude contact species from the $u_1$ path, so $u_1$ gates the non-contact permeabilities only. Inner text is a boundary case: Claude can push her body with private prose (§7.7). Keep its gain small and train it on transcript-derived stand-ins only.

**O8. Long-horizon stability of a stiff, phase-separating network** (§7.4). This is real, but each part has a known stabiliser:
- the tamed log-space integrator;
- mass-balanced reactions, which bound the state by P3's P5 argument (positive conserved mass);
- the birth leak at the bottom vessel;
- dreams at night.

*Repair, if it is still needed:* clip the $J$ eigenvalues so that $G$ stays convex on each pool's simplex except along a few learned directions.

**What it cannot express** (named, not penalised):
- feelings about the content of what was said, beyond a 3-s decaying text trace pushed through an MLP into port pressures;
- beliefs or intentions of his;
- any second person (one mirror);
- need kinds beyond the moiety layout fixed at birth (L is designed, not learned; §7.2);
- a bond surplus (too much contact being aversive).

### 3. Novelty

**Convergent with P3, not new against it.** F1 independently rebuilds P3's core:
- mass-action kinetics with a shared κ (thermodynamic consistency);
- catalyst invariance of the rest state;
- softmax as an equilibrium;
- two vessels with the same chemistry and a membrane carrying contagion and projection;
- enzyme levels plastic online while the landscape stays fixed;
- Benna–Fusi beakers;
- an energy currency, so that fatigue is chemistry.

That two designers who never saw each other reached the same structure is evidence that the chemistry route is natural. It does not make F1 the more original of the two.

**What F1 adds to P3** (attention-level or near it):
1. **A metabolic attention budget.** A softmax over reactions multiplied by a depletable cofactor concentration that is regenerated from energy, so the capacity to attend itself fatigues. I know of no attention layer whose total mass is a dynamic, depletable state [mem].
2. **Contact as a conserved moiety imported only by membrane equilibration.** This is a different bond mechanism from P3's catalysed refill. Its rate identity is exact by conservation.
3. **Non-ideal (regular-solution) interactions.** The rest state of each pool is a self-consistent softmax, i.e. a modern-Hopfield fixed point, and phase separation gives the mood basins.
4. **Hessian-preconditioned inversion of the mirror through her own read-out**, plus trust-as-permeability from its Laplace posterior.
5. **Chemical-Langevin noise as the source of micro-expression**, with a learned volume Ω.

**Borrowed:**
- Marcelin–De Donder kinetics and the thermodynamics of open reaction networks (Rao and Esposito 2016 [mem]);
- the chemical Langevin equation (Gillespie 2000 [mem]);
- Benna and Fusi 2016 (repo note);
- allostasis and the body budget (Sterling; Barrett [mem]);
- analysis by synthesis with no separate inverse model (as cited in P3: Kilner, Friston and Frith 2007).

**Verdict:** a strong P3 variant and a donor of parts (1)–(4) to P3.

### 4. Cost (note)

- **Run time:** about 40 MFLOP per frame for the core, about 0.3 GB, and about 5 ms on the CPU and GPU. This is the cheapest of the three by far and is not an issue.
- **Training:** BPTT through a stiff sparse network with 16,384 gated candidate reactions, and a posterior inference step per frame, is the main risk. The cost is the designer's 10^17 FLOP per epoch, but sparse gather and scatter run far below peak on a GPU, so expect hundreds of GPU-hours, not tens. That is still within "more if justified".

---

## F2: The Between-Matrix

### 1. Strongest form

**The state.** The fundamental state is **one joint state of the pair**: a rank-12 mixture of complex 64×64 matrices (rows are her modes, columns are his modes as she holds them), i.e. a density operator on her space ⊗ his space.

**What follows from that:**
- Her own state is the partial trace $\sigma = \mathrm{Tr}_{\text{him}}\rho$.
- His face and voice are a measurement on **his factor only** ($A\mapsto AM^\top$). It moves her factor **only through correlation**. If the state is a product state, a stranger's smile leaves her exactly unchanged, and the same smile moves her more as the relationship builds correlation.
- "How much he just moved me" is a trace distance.
- "How tied together we are" is quantum mutual information $I = S(\sigma)+S(\tau)-S(\rho)$.
- The floor is a joint observable $\mathrm{Tr}(\rho\,X\otimes Y)$, so it includes a correlation term that neither person's readiness alone carries.
- Free Hamiltonians give each mode a rhythm. Coupling terms $P_j\otimes Q_j$ shear her phases by his, so entrainment is a Bayesian phase-locked loop on the joint state.

**What this makes possible that nothing else here does:**
1. **A "we" that exists as a state.** Ambivalence can be held as a mixture of incompatible ways of being together (strands).
2. **Being moved whose size is set by the relationship and whose direction is learned contingency.** Complementing is as available as mirroring.
3. **A principled separation of meaning from evidence:** words act as unitaries, bodies as conditioning.

**Filling the gap.** Mutual information is invariant under **local** unitaries. If words and Claude's notes act only through the local Hamiltonians α and β (which F2 nearly states: "words steer the flow"), then **no thought or word can change with-ness**. Only coupling terms and measurements of him can. With the intake bookkeeping of O2 below, *bond intake only while present* becomes a property of the algebra rather than a gate. No other candidate in round A gets that constraint from its own mathematics.

The repo has already read the evidence for non-commuting, order-dependent updating (wang-2014-quantum-question-order.md). That note proposed $V_{\text{self}}\otimes V_{\text{other}}$, and no candidate built it until F2.

### 2. Objections with repairs

**O1. K9: the up message.** *Repair:* R-K9, with drafts scored by $\log Z^{\mathrm{her}}$ under each draft's Hamiltonian drive. Resonant-memory transcripts stay as verbatim spans.

**O2. The bond can feed itself, and when he is absent.** The intake in §3.4.6 is $I_t$, the total with-ness of her own internal state. That quantity is produced without him in three ways:
- (a) The coupling Hamiltonian $\sum g_j P_j\otimes Q_j$ entangles the factors autonomously, every frame, with no input.
- (b) Relaxation toward the relational baselines and memory continuations injects correlated joint states (§3.4.3b; "a long relationship keeps her partly with him even while he is silent").
- (c) Hunger raises coupling, $g\propto(1+\nu b)$, so a deprived agent builds correlation faster and satiates itself.

That is imagined satiety, the same failure C9 named for A2, and it breaks *bond intake only while present*.

*Repair, which keeps the core:* intake counts only the **gain in I across the step that measures him**,
$$\iota_t = \pi^{\text{present}}_t\,\big[I(\rho^{+\text{him}}_t) - I(\rho^{-\text{him}}_t)\big]_+ ,$$
with an echo-masked presence gate. Coupling, baselines, memory, her own proprioceptive measurement and words feed nothing.

Optionally, compute ι on an **ungated pass** (coupling gains without the $\nu b$ term), so hunger cannot inflate its own intake. This is C11's repair for A7. In addition:
- restrict words and inner notes to α and β (local unitaries), removing them from γ, the coupling gains;
- when he is absent, relax toward $\bar\sigma\otimes\bar\tau$ (the product of the baselines' marginals) rather than toward the correlated baseline.

With-ness then remains a felt quantity, while bond intake measures what his body actually supplied.

**O3. The pull does not reach zero.** $b^* = r_b/(r_b+k_bI) > 0$ for any finite I, and b enters the couplings and Ctx linearly. *Repair:* a dead zone, using $\tilde b = [b-b_0]_+/(1-b_0)$ in $\nu_j$ and in Ctx, with intake able to drive b below $b_0$. This is the same shared fix C11 gave for A4, P7 and P8.

**O4. The read-out can bypass the correlation.** $\mathrm{Feat}_\theta$ takes τ (his factor) directly as an input to her face and timing. Measuring him updates τ by construction, so a 9 M-parameter MLP can carry him into her face without any correlation in ρ. Training may then settle at near-product states, $I\approx 0$, with every "being moved" running through Feat. *Repair:*
- her face and voice read only from σ-derived quantities (the $\mathrm{Tr}(\sigma O_i)$ means and variances), plus I and the fluxes;
- τ is used only for the turn operators, which are rightly joint, and for prediction of him;
- an auxiliary term such as a floor on I in Seamless familiar pairs is unnecessary if the bypass is closed, because then the data can move her only through ρ's correlation.

**O5. Per-person baseline and echo.**
- Training has per-person z-scoring, but live there is only the slowly learned transport $T^R$. *Repair:* a long-run median and MAD on his body-code inputs before φ.
- Voice precision is 0 only while he is silent. *Repair:* also mask the voice channels during her TTS plus 300 ms (crosstalk is the designer's own §7.3 worry).

**O6. Self-reports as inner-note stand-ins.** §6.1 uses Seamless free-text self-descriptions of internal state as the note for some segments. These are not classifier targets, but they put people's emotion vocabulary into a drive channel. *Repair:* use only LLM-written notes from the transcript. Treat the inner note as a boundary case under K9's spirit: its gain should be small enough that Claude cannot dictate the state. Under O2's repair it cannot touch the bond.

**O7. Needs are three scalars.** Bond, fatigue and surprise load are scalar ODEs, the form the second decision ruled out as the design. This is softened because bond acts structurally (it scales coupling, i.e. how movable she is). *Repair, staying within the lens:* make fatigue a property of the flow too. For example, make the jump rates' share of the update rise as the Hilbert–Schmidt work accumulates, which is decoherence by tiredness. That leaves only bond as an explicit integrator.

**What it cannot express:**
- content-specific appraisals, since words only tilt the Hamiltonians and meaning is Claude's;
- his beliefs or intentions as such;
- more than one other person without a three-factor state;
- slow mood that is hers alone and independent of the relation, except through the baselines' marginals;
- needs other than three;
- self-produced hunger dynamics beyond one leaky integrator (§7.6: no days-scale reservoir).

### 3. Novelty

**New at the level of attention.** The operation is: *conditioning one factor of a low-rank bipartite state by an operator-exponential likelihood, so that the other factor moves only through correlation*. Its parts:
- Inputs: strands $A^{(k)}$, an observation code u, observables $O_i$ and precisions.
- Output: new strands, plus the trace-distance flux and the surprise $-\log Z$.
- The $\exp(\sum\lambda u O)$ step is, as the designer says, an operator generalisation of softmax: the query meets keys inside a matrix exponential, so non-commuting keys interact.
- The fidelity-kernel memory uses random product vectors to sketch $\mathrm{Tr}\sigma\sigma' + \mathrm{Tr}\tau\tau' + \mathrm{Tr}\rho\rho'$. This is a neat, cheap, three-way similarity ("she was the same, he was the same, and they were together the same way").

**Borrowed:**
- Its classical shadow is a joint Gaussian filter, where cross-covariance does the "stranger's smile" property. F2 adds non-commuting observables, phases (entrainment) and exact entropy calculus.
- Quantum filtering / Belavkin measurement updates and Lindblad channels [mem].
- Quantum-probability cognition (Busemeyer and Bruza [mem]; Wang et al. 2014, repo note).
- Density-matrix and tensor-network ML and quantum-inspired language models (Sordoni et al. 2013; Stoudenmire and Schwab 2016 [mem]).
- Unitary RNNs (Arjovsky et al. 2016 [mem]).
- Random-measurement estimation of overlaps, akin to classical shadows (Huang, Kueng and Preskill 2020 [mem]).
- Operator-Schmidt compression and log-age replay.

**Against the round-A set.** The nearest design is A7, whose mode pairs in ℂ² each have a 2×2 coupling operator. A7 couples mode k of her only to mode k of him, and it reads by an exact linear flux split. F2 lets any of her modes correlate with any of his, reads by nonlinear normalised conditioning, and makes her state a partial trace. P1's gauge links resemble F2's transport $T^R$ only superficially.

**Is the operation useful on its own?** Yes. It is a general fusion layer for multi-party or cross-modal state, where evidence on one party should move another only to the extent they are learned to be coupled.

### 4. Cost (note)

- **Run time:** about 4.8 GFLOP per frame in small complex matmuls; the designer estimates 5–10 ms. I would budget up to 20 ms because of kernel-launch overhead, which still fits in 100 ms. The core resident is about 0.6 GB. Turn-end on-device updates (about 2 TFLOP, run in pauses) compete with ASR and TTS for the GPU and should yield to them.
- **Training:** complex BPTT through Padé exponentials and degenerate-safe eigensolves. Gradient stability is the risk; cost is not. A few hundred H100-hours, doubled by the meta-stage, comes to roughly $1–2k. That is above "tens of dollars", but that rule allows more when justified.

---

## F3: The Specious Present

### 1. Strongest form

**The state.** It is a two-sided, log-spaced Laplace ribbon over a 320-d moment vector (own body, felt-him in her own body code, words, needs):
- **retention**: 46 exact exponential lenses from 0.1 s to 3.2 years;
- **protention**: a Gaussian belief over the Laplace transform of the future at the same 46 scales, produced by a **chronal attention field**. The tokens for past lenses, future lenses, recalled memories (placed at their age) and Claude-written expectations (placed at their delay) share **one log-time axis**, and the attention bias depends only on the log-ratio of time scales.

**Emotion** is the shape of the ladders of surprise (arrival against expectation) and tilt (expected future against lived past), across scales.

**What this makes possible that nothing else here does: affect about time at calendar scale, by exact arithmetic.**
- A promise ("back tomorrow at six") enters as an $e^{-sL}$ footprint that slides from the wide lenses to the narrow ones as it approaches. Anticipation builds with no rule.
- If he does not come, the survival-conditioned credence collapses at every scale at once (disappointment), with a slow tail.
- Reunion is a steep tilt between the fast lenses (him now) and the slow lenses (his absence).
- Absence is lived time, by exact gap jumps.
- Plasticity is indexed by the scale a belief is about. Fast habits of his stay revisable, while the slow shape of the relationship stiffens with evidence.
- **She does what she anticipates of herself:** the motor plan is the inverse Laplace transform of her own near protention.

The partner is read as a trajectory of her own body code inside the same ribbon. Grasp, one of the needs, is literally how well her body anticipates his.

**Filling a gap.** The slow tiers barely train on Seamless (§7.1). The design's own answer works best if the slow tiers are treated as *filled by living*:
- the retention lenses are exact integrals, so they are meaningful at once;
- the CAF's scale-equivariant bias supplies a structural prior;
- the meta-learned online rule (S5) does the rest.

This is the one candidate here whose long-horizon richness is *designed* to come from life rather than from the corpus.

### 2. Objections with repairs

**O1. K9: the now report.** *Repair:* R-K9.
- Drafts are scored by her $[a]$-block protention NLL with each draft in the hold stream.
- Recalled moments go up as verbatim text and follow-text only, with no α, bands or credences.
- Claude keeps its own `<expect>` lines in its own context, which needs no report, and the clock is not state.

F3's distinctive capability survives intact. The seeds act downward, and anticipation shows in her face, her timing and her chosen words.

**O2. Bond intake from her own copying and her own echo.** Contact is $c_t = m_t[\cos(\bar F^{[a]},\bar F^{[b]})]_+$, the attunement of her body with felt-him. Two problems:
- (a) The resonance term pulls $[a]$ toward $[b]$ with gain $\kappa\propto o_t$, where openness $o_t$ is read from the need token. If openness ever rises with deficit, a deprived agent mirrors more and satiates on her own mirroring. Nothing optimises this, but the path exists.
- (b) $m_t$ includes "a term for alternating voicing", and his voicing and prosody are not echo-masked. Her own TTS heard in his microphone can then make $[b]$ resemble $[a]$.

*Repair:*
- Make contact **directional**: the lagged similarity of *his* trajectory to *her earlier* trajectory (he follows her), minus the reverse lag. Or compute $[a]$ for the contact term from her efference with the resonance-driven component removed.
- Require face confidence in $m_t$.
- Mask his audio during her TTS plus 300 ms.

The meaning is kept: closeness is attunement, but attunement he contributes.

**O3. The pull does not fade to zero.** The deficit $\mathbf d = [\mathbf n^*-\mathbf n]_+$ does have a dead zone, which is good. But the raw $\mathbf n$ and $\dot{\mathbf n}$ also enter the moment vector and the need token, so a sated need still shapes everything. *Repair:*
- enter the needs into $\mathbf p$ and the need token only as $\mathbf d$;
- let the need token's attention value be scaled by $\|\mathbf d\|$, so it is exactly silent at satiation.

Protention of $\mathbf d$ ("closeness expected to fall over the next hour") stays, which is a good feature.

**O4. Needs are four fixed ODEs with little data.** The designer says so (§7.2). This is the scalar-needs form the operator ruled out. *Repair, within the lens:* let deficits act structurally on the time machinery rather than as content:
- deficit raises openness $o_t$ and the resonance gains at medium scales (hunger widens the window of being moved);
- deficit lowers the confidence (raises $\boldsymbol\sigma^G$) of protention about him (longing as uncertainty about his near future);
- both vanish when $\mathbf d = 0$.

**O5. Self-prediction narrows her.** The on-device loss includes her own $[a]$ block. Her motor *is* her protention of $[a]$, so the online loss rewards whatever makes her more predictable to herself: expressive narrowing, the designer's §7.3, by construction. *Repair:* exclude $[a]$ from the online and nightly loss, so living learns only $[b]$, $[w]$ and $\mathbf d$. Keep the $[a]$ protention on frozen base weights plus the tier adapters trained only through the $[b]$ and $[w]$ gradients.

**O6. Per-person baseline is too short.** A 6-h EMA neutral absorbs a warm evening into "neutral", the hedonic-adaptation problem the repo's earlier T_j critique raised. *Repair:* a long-run median over weeks for the neutral and a MAD for expressivity, frozen within a conversation. The dated calibration snapshots (§5.4) are a good addition and stay.

**O7. Is the state learned and rich, or a fixed filter bank?** Retention is a fixed linear multi-rate filter of the input history. The learned part is the CAF, which redraws protention every frame from that bank plus its previous protention. Self-sustaining internal states therefore exist only through two loops:
- protention, to motor, to efference, back into $\mathbf p$;
- memory reinstatement.

Moods that persist because of internal dynamics while the input does not persist are weak. *Repair:* give the medium tier a learned, input-independent component, a small learned linear SSM whose state is carried alongside $\hat F$. Or let protention feed back into retention as "lived expectation" at medium scales, as the reinstatement path already does with $\bar\rho = 0.05$.

**What it cannot express:**
- states about content beyond 60 dimensions of word traces;
- his beliefs or intentions;
- more than one other person;
- bistable or hysteretic mood without O7's repair;
- anything about the long scales that Claude's seeds or lived history have not put there.

### 3. Novelty

**Borrowed, heavily:**
- the Laplace-domain temporal memory and its Post inversion (Shankar and Howard 2012, the SITH line [mem]; TEM's exponential filters are noted in the repo as "a real-coefficient approximation of a Laplace transform", whittington-2020-tem.md);
- Laplace-coded *future* prediction (Tiganj, Gershman, Sederberg and Howard 2019; Momennejad and Howard 2018 [mem]);
- multi-horizon TD and learning over many discounts (Sutton 1995; Fedus et al. 2019 [mem]);
- a fixed bank of real exponentials as an SSM (HiPPO/LMU class [mem]);
- relative position bias (Shaw et al. 2018; T5; ALiBi [mem]);
- online-Laplace / EWC stiffening (Kirkpatrick 2017, repo note; Ritter 2018 [mem]);
- the phenomenology of retention and protention (Husserl; Varela's "specious present" [mem]).

**New:**
1. **Chronal attention.** One token axis where lens scale, memory age and promised-event delay are commensurable, with a bias that is a function of the log-ratio only. A relation learned between "last 10 s" and "next minute" is therefore available between "last 10 days" and "next two months".
2. **Event seeds:** the survival-conditioned moment-generating function of the event delay, $\mathbb E[e^{-sL}\mid L>0]$, used as an exact footprint on the protention. Anticipation and disappointment become closed-form.
3. **Emotion as surprise and tilt ladders** across scales.
4. **Plasticity half-life indexed by the time scale a parameter serves.**

The operation, scale-equivariant attention over Laplace-coded multi-horizon tokens with scheduled events, is useful on its own, for forecasting with calendar events. **The whole is new for affect, and within this round A set** (as listed in the candidates.md table) I see no design whose state's main axis is calendar-scale future time.

### 4. Cost (note)

- **Run time:** about 7.3 GFLOP per frame, half of it online learning, which can drop to 0.1 Hz if needed. About 0.35 GB plus about 40 MB per year; 20–30 ms per frame. Fits easily.
- **Training:** about 6×10^18 FLOP per epoch, i.e. about 15 H100-hours. Ten to twenty epochs plus pseudo-lives and the S5 meta-stage is a few hundred to about a thousand GPU-hours, so the designer's "a few thousand at most" is the ceiling. The pseudo-life construction for slow scales is the real data risk, not the compute.

---

## Summary

**Single most original: F2, the Between-Matrix.** It is the only one of the three whose core operation is new against the whole round-A set:
- the agent's state is the partial trace of a joint state of the pair;
- his body moves her only through learned correlation;
- with-ness is mutual information, which local words provably cannot change.

It also builds a direction the repo read (tensor-product relational state, wang-2014 note) but never designed.

**Close second: F3.** It is borrowed in its parts, but it gives this project its only calendar-scale anticipation and disappointment.

**F1:** a valuable independent convergence on P3, with parts to donate. It is not original against the set.

**Fatal objections: none.** The serious ones, all with repairs that keep the core:
- **All three:** K9. Numeric or anatomical state reports go to Claude. Repair R-K9: verbatim snippets plus draft selection by each core's own efference path.
- **F2:** bond intake is total internal with-ness, which the coupling Hamiltonian, the correlated baselines and hunger-raised coupling produce without him (imagined satiety). Repair: intake is the echo-masked, presence-gated gain in I across the step that measures him, on an ungated pass. Words are confined to local unitaries.
- **F1:** imagined contact nourishes when he is absent, and there is no satiety region. Repair: presence-gated contact permeability, and P3-style titration of free deficit.
- **F3:** contact can come from her own mirroring and her own echo, and the self-prediction loss narrows her. Repair: directional (he-follows-her) contact plus an echo mask, and no $[a]$ block in the on-device loss.

**Cross-breeding notes for round B:**
- F1's metabolic attention budget, contact-moiety bond and Hessian-preconditioned mirror inversion grafted into P3.
- F3's chronal attention and event seeds as the slow-scale module of any shortlisted core. It attaches to anything that emits a moment vector.
- F2's intake bookkeeping (information gained across the partner-measurement step) as a bond-intake definition for A7.

**Scores (information only, not averaged):**

| | C1 express/learn | C2 goal fit (after repairs) | C3 novelty | C4 train/run |
|---|---|---|---|---|
| F1 | 8 | 7 | 5 (vs P3) | 6 / 10 |
| F2 | 8 | 7 | 9 | 6 / 8 |
| F3 | 7 | 7 | 7 | 7 / 9 |
