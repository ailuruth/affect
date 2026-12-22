# Critic CCFA3, round FA: consistency and hand-coding

2026-12-22. All six designs were read in full. Algebra is by hand.

**Main findings**
- **No design names a situation as its mechanism, and none rewards his expressions.** All six stay, with repairs.
- **Hand-coding has moved to four quieter places:** fixed ranges of time (FA1, FA5), fixed signs (FA4), tied weights (FA6), and exits closed to training so that it finds what the designer wants (FA5).
- **One law about people enters through the data, not the equations.** Made-up absences teach that time apart changes nothing (§2, "All six").
- **Two claims contradict their own equations.** FA1's runs cannot "wait": time alone finishes every run within about 41 days. FA6's released content does not stay gone: a long absence can bring it back.

## 1. Counting the equations

"Formulas" are the separate definitions inside the three display lines.

| Design | Lines | Formulas, counted honestly | Against its nearest earlier design |
|---|---|---|---|
| FA1 | 3 | 6: gate, start law; settings, progress; features read, forecast | No short parent; I did not compare its length with DI4 or DJ2 |
| FA2 | 3 | 5: advantage, f, speed; shares (∝ hides a normaliser); read | Slightly longer than EZ2, as it says |
| FA3 | 3 | 3, applied to two copies. A rule that sets small turns to zero stands only in the words | Clearly shorter than EL5 |
| FA4 | 3 | 8: bind, abundance, centre, sharpness; update, growth; read, unbound share | Shorter than EW4, but the fullest here |
| FA5 | 3 | 4: rates, attraction; conversion; read | About EZ2's length. Part of the saving is that the encoder moved into the words |
| FA6 | 3 | 7: competition, waves; field, body, resting level, filling; read | Much shorter than nf·𝒮, as it says |

## 2. The designs

**The test I use.** Attention's softmax says *how* things compete, not *what* wins. That is structure. A form is a **law about people** when it fixes, for every possible training result, something that could have been otherwise between two people.

### All six: two shared points

**S1. Made-up absences teach a law.** Several designs chain recordings with gaps of drawn length. FA6 says it most openly: the length "does not change what comes next". Forecasting across such gaps rewards a state for being the same after a minute and after a day. That is a statement about people, made by whoever drew the gaps.
*Repair:* let the forecast cross only real breaks between recordings of one pair, in true order. Our own notes (constraints.md, K10) give a median of nine interactions per pair, about thirty minutes in all. What longer time apart does then belongs openly to the form and to the operator's `own.time`.

**S2. Nothing rewards his expressions.** I checked each objective. All are the likelihood of both people's features, in which he is forecast and not steered. FA6 lets his behaviour fill a level, which Principle 6 allows. One gap: no design says what happens if the same likelihood goes on training while she acts. She could then lower the error by making him easier to predict.
*Repair, one sentence for every design:* the likelihood never trains her acts through his response.

### FA1: a state of what is under way

**Strongest form.** A few learned courses run in both people under one law. Each stores how far it has come and how it will go on. The length of forgetting belongs to the thing remembered, not to the memory.

**1. "Waiting" does not exist in the equations.** The slowest speed is 2.5·e⁻¹⁶ ≈ 2.8·10⁻⁷ per second. Since q grows by at least D times that, *every* unfinished run has finished after about 41 days, whatever was learned. So these sentences are false as written: "Time does not finish it; only being together does", and "the absences add nothing, however long they are". The slowest run a finite weight can write is a little faster still.
- *Kind:* **a law.** Nothing between two people may stay open for six weeks.

**2. The two speeds are a hand-made division.** One setting is declared to be the clock and the other the shared activity.
- *Kind:* half structure, half law. Keeping two clocks is structure. That exactly these two carry everything forward is a claim about how matters end.
- *Repair for 1 and 2, and shorter:* one speed, chosen by the settings from learned features χ of the moment:

  q_t = min(1, (1 − g_t) q_{t−1} + Δt [e^{⟨u_t, χ(ξ°_t, ξ•_t)⟩} − 1]₊).

  Where the product is ≤ 0 the run stands exactly still, for any length of time. An empty moment is just another moment, χ(0, 0). Training decides whether time alone finishes something, and u and χ need no hand-set range. The price is that a waiting run gives its speed no gradient, as the rectified start already does.

**3. The absence result assumes that she is absent too.** The proof needs m° = 0. When he leaves, she may still be there. Then her row can start patterns and move them on, and q(D) no longer holds.
- *Repair:* say that the result is for "nobody observed". Whether she counts as present while alone belongs to `own.time`.

**4. Small.** With both speeds on, a run lasts 0.2 s, not 0.4 s.

**Principles.** Serves 1, 2 and best of all 3: two rows, one law. Leaves 6 unserved, and says so ("Unfinished does not mean wanted").

**Ruling: stays,** with the one-speed form. As written, its main sentence is contradicted by its own constant.

### FA2: competing populations

**Strongest form.** Unnamed kinds share a fixed total, and what is large changes who does well. Holding and giving way are two regions of one learned matrix. The design puts in neither.

**1. Do conditions that end by themselves amount to a law? No.** B starts at zero and has no fixed sign, order or symmetry. I checked the holding margin (ε ≤ (3 − 2√2)w/(N − 1)), the example (15 to 48 s) and the repelling even split ((b₂ − b₁)/6); all agree with the equations. Exclusion inside a population is form, as in a softmax.
- *Kind:* **structure**, the cleanest case in this round.

**2. "A step valid at any duration" is claimed too widely.** The table in §5 lists it as an advantage. §3.5 says that after a long absence *which* condition of a succession she returns in "is not meaningful". The claim holds for held conditions and fails for the ability that is new. The state after a month would depend on how the month was cut.
- *Repair:* claim it for holding only. For succession, tie the cut to the content: no single step may be longer than a fraction of the population's own time 1/ρ.

**3. The speeds "from a second to a day" are a range set by hand,** mentioned in passing.
- *Repair:* learn a positive speed without the band, or list the band as a choice.

**4. Principle 3 is claimed more than served.** One joint state holds the pair. "His conduct can move hers" is influence, not reading him through herself. There is no "hers" in the state at all. It also makes clearing his part impossible, which narrows what the operator can choose.
- *Repair:* two rows under one law, with a cross part of B whose two directions are free. The design mentions this itself; it should be the main form.

**5. A lead that ends with nobody there has no cause between them.** The file rightly says this is not satiation.
- *Repair:* none in the form. Say plainly that it is the consequence if the operator lets her time run.

**Principles.** Serves 1, 2 and 10 well. 3 weakly, 6 not at all.

**Ruling: stays.** It assumes least about people.

### FA3: order kept by rotations

**Strongest form.** What a moment does depends on where earlier ones left her, and this costs the older past nothing. The distance between two pasts is exact, and the real cost, blurring by later movement, is stated.

**1. The second copy is a device for one occasion.** The only reason given for copy 0 is that he can be taken out. The file adds that the same doubling works for any state whose inputs act without reading the state, so it says nothing about rotations. It also doubles the state.
- *Kind:* the arithmetic is structure. The reason for including it is a situation, a parting followed by a draining. This is hand-coding in mild disguise. The copy also gives a cleaner answer than the truth: her own moments were shaped by him and remain.
- *Repair:* take it out of the operation and mention it in one sentence as a possibility if the operator chooses draining. Or earn it: keep it only if the forecast gains from comparing "with him" to "hers alone".

**2. The rule about stillness is hidden, and it conflicts with another sentence.** "Small turning rates are set exactly to zero, so stillness leaves the state exactly still." The rule is missing from line (1). It covers turning only, so any loss still moves the state. And §6 says that a held expression, which is stillness too, "goes on turning her".
- *Kind:* a small law: little things count for nothing.
- *Repair:* drop the threshold and constrain only the empty moment, ω(0) = 0. Whether faint movement counts is then learned. If the threshold stays, it belongs in line (1).

**3. He acts through a separate law.** ω′ has its own outputs, so his smile and hers need have nothing in common in what they do to her. That weakens Principle 3.
- *Repair:* use one law with a learned linear map between, ω′(ξ) = M ω(ξ), where M may be anything. That also shortens the design.

**4. "Draws an arrow back towards B̄" is true only without turning.** With loss r and turning v the resting point is r(r − v)⁻¹B̄, shorter than B̄ and turned away from it.
- *Repair:* correct the words.

**Principles.** Serves 1 and 2, with 3 weakened. Section 4 argues from a past that "leaves her somewhere", which fits the Goal. No need and no settling, and it says so.

**Ruling: stays as an ingredient,** with one copy and one law.

### FA4: immune memory

**Strongest form.** One factor, (1 − recognised)^α, lets a bounded memory write in a second and keep for hours, without a separate decision to keep.

**1. "Rare things are kept" is fixed by a sign.** α is learned, but only in α ≥ 0. So for every training result an unfamiliar moment is written at least as strongly as a familiar one. A life in which what repeats goes deepest cannot be learned by this factor. The file's caution, "it keeps what is rare, not what matters", is honest, but it treats this as a limit rather than as an assumption put in.
- *Kind:* **a law about memory** as written. With a free sign it becomes structure, like a temperature.
- *Repair:* allow any real α. The bound N keeps the state finite for either sign. At negative α the familiar would strengthen itself, and the results in §4 and §5 would then apply only where training chose α > 0.

**2. What matters has no way in.** Only the code e could tell an odd noise from a turning point, and the code does not see her state.
- *Repair, same length:* let e read a held state beside it, as §7 suggests. Also measure coverage on the moment together with what followed, [e; f]. A moment that looked ordinary but was followed by something new would then be kept. This still favours the unusual, but no longer only the unusual to look at.

**3. "Five seconds" decides what a consequence is.** h is called an engineering bound. It decides that what follows a moment is what happens in the next five seconds. N likewise sets how long everything lasts, since the half-life is proportional to N.
- *Repair:* learn a weighting over several delays. Present N as part of her capacity to remember, not as a neutral bound.

**4. A small special rule for "a parting".** The average runs over the frames that exist.
- *Repair:* say it for every end of observation, and drop the word.

The arithmetic agrees: Γ = g·s/(1+s)^{1+α}, the four half-lives at s = 31, and the sign in D.

**Principles.** Serves 1 and 2. Serves 3 at the input only: his features pass through her body map, but his moments and hers share one code. 6 not at all. "Recognition, not a standing mood" is a fair verdict.

**Ruling: stays as an ingredient,** with the sign freed.

### FA5: the energy

**Strongest form.** The state asks a softmax what it should be and moves there in real time. Every step lowers one energy. Holding then needs strength, not balance, and a held condition does not depend on how an absence is cut. I rechecked R2: F(c′) − F(c) equals the change in divergence minus ½|GΔ|². It is correct, and the best proof of the round.

**1. Equal influence both ways.**
- *Inside her state* it is **structure**, as in a Hopfield network.
- *Between her row and his* it is **a law about people**: her condition moves her model of him exactly as strongly as his moves her. Relationships are often not like that. The file labels it as form but keeps it.
- *Repair:* add one learned part that is not reciprocal, m = Bξ + (GᵀG + S)(c − 1/5) with S = −Sᵀ, across the rows only. R2 and R3 hold when S = 0. Training then says whether equal influence is true, instead of the form saying it.

**2. GᵀG also fixes a sign.** A Gram matrix can only support what is held, never tire of it. With the energy, no condition can end while the input is steady. The file says so.
- *Kind:* a law if this is her whole state, structure if something slower stands beside it.
- *Repair:* the join in §4.

**3. Closing the "cheap way out" is the plainest hand-coding here.** Training would rather slow a pool down than hold by strength. So speeds have a floor of about one conversion a minute, and a random push is added so that strength pays. The designer has chosen the answer and removed the alternative. A result showing strength would then say little about people.
- The floor has a consequence the file does not draw. With λ > 5 the even split repels. If her time runs, **a faint leaning at goodbye grows, within minutes to hours, into a full condition while nobody is there.** Shades cannot survive an absence and extremes must. That is a law of feeling, produced by a constant.
- *Repair:* let the speeds go to zero. Keep the hidden stretches, which are ordinary masked prediction, as the only pressure. If training prefers slowness, that is a finding. The file's fourth open question already allows some slow pools; I would allow all.

**4. "Exclusion is free" has a limit.** Five equal conditions in one pool take four patterns, because each pattern has mean zero inside a pool. Sixteen patterns therefore give full exclusion in at most four of the eight pools.
- *Repair:* say so.

**5. One claim still leans on a script.** The bound α ≤ 32/49 for EZ2 is called exact "by hand", but the derivation is not shown and a numerical check is cited. The last step is right (√(1+α) = 9/7), but the inequality before it is only stated.
- *Repair:* show it or delete it. FA5 does not need it.

**Principles.** Serves 1, 2 and 10 (one energy). Serves 3 well in the per-person form. 6 not served.

**Ruling: stays,** with the floor removed and S allowed between the rows.

### FA6: holding until met

**Strongest form.** Two known things are closed on each other. A level that can be satisfied sets how firmly something is held, and what is held decides what satisfies the level. It is the only design here that touches Principle 6.

**Is it general, or a behavioural law?** Both, and they can be separated.

*General.* A slow bounded quantity sets the stability of a fast state, and the fast state sets how that quantity fills. Since u and V may have either sign, "until met" is one region of what it can do. That is structure. That a level can be satisfied at all is Principle 6, the operator's own decision.

*Law.* Three fixed choices say more than that:

**1. What meets a need must resemble it.** The match ⟨z, Wξ⟩ uses the same W that writes the field. So a level can be filled only by inputs that push towards the held place or, with negative V, away from it. But an answer is not like its question, nor comfort like distress. The tie also works against itself: the input that meets the need strengthens the very place about to be released.
- *Repair:* a separate learned map in the match, ⟨z, W′ξ⟩, with no new equation. The file offers this only as a cure for slow release. It should be the main form, because it turns the law into structure.

**2. "A need with nothing held is silent."** The read is denied the body, so she can never show want without an object. That is a position about feeling, not a learned result. It also disagrees with line (1), where a lack with an empty field still makes the next thing easier to take up.
- *Repair:* let the read see [θ − b]₊. Training may ignore it.

**3. A need may be unsatisfiable.** b is always below 1, since β = ι/(ι + ℓ). θ is only said to be positive. If training puts θ ≥ 1, the lack never ends, against Principle 6 and against "a met need has no pull".
- *Repair:* keep θ between 0 and 1.

**4. "Released" does not mean gone.** Consequence E says that if the lack returns after the trace is gone, "the next input decides". But with nobody there a trace shrinks and never reaches zero, and by the file's own table any trace grows again below the lower edge, at its old place. So if a full lack puts ρ below that edge, a long enough absence brings back what was already met. "Held until met" becomes "until met, or until long apart".
- *Repair:* state this. Whether a full lack crosses the lower edge can be read from κ − uᵀθ. If it should never cross, the lack must act only between the two edges; but then nothing can arise by itself, which is again a choice to be named.

**5. The title says more than the form.** "A field whose hold is a need" is one learned outcome.
- *Repair:* "a hold whose firmness a satiable level can set".

I rechecked the two edges: the moments 2c², 3c³ and 13.5c⁴, and 1.18 against 1.125. They are right, for a body held fixed.

**Principles.** Serves 1 and 2, and part of 6: satiation is there, regulation is not, since nothing yet makes her act on a lack. 3 only through a shared encoder; the field is joint.

**Ruling: stays,** with W′, the read opened and θ bounded.

### Principles at a glance

| | 1, 2: no labels, no named variables | 3: he is read through her | 6: satiable needs | 10: one objective |
|---|---|---|---|---|
| FA1 | yes | **yes, best** | no | yes |
| FA2 | yes | weak: one joint state | no | yes |
| FA3 | yes | weak: separate law for him | no | yes |
| FA4 | yes | input only | no | yes |
| FA5 | yes | yes, per person | no | **yes, best** |
| FA6 | yes | weak: joint field | **partly** | yes, after repair 4 |

4 holds in all: nothing goes to Claude. 5 is nearly met by FA2, FA3 and FA6, which say what removal would show. FA1 gives signs of failure; FA4 and FA5 give no such prediction and should. 7, 8 and 9 are not touched.

A shared tension with the Goal: every design learns by forecasting recorded people. By itself that yields the statistics of human motion. The claim that the state is *hers* rests on what the state does, never on the objective.

### Do any claims rest on private scripts?

I judged this from the files only.
- **FA1, FA2:** scripts are disclosed, and no claim uses them.
- **FA3:** none disclosed in the file. Every number follows by hand (800 frames, 2¹⁵ places, three quarters of the past). The first version's fault of applying the operation twice leaves no trace.
- **FA5:** one claim still cites a script, the 32/49 bound.
- **FA6:** none disclosed in the file. Its numbers follow by hand.
- *Repair:* FA3 and FA6 should add one line of disclosure, as FA1 and FA2 did.

## 3. Most promising and boldest

**Most promising: FA2.** It is the only design in which holding, giving way and doing neither are all open to training, with the sign, symmetry and starting point left free. Its faults are repairable without a new equation. FA5 has the stronger proofs, but gets them by fixing more.

**Boldest: FA6.** It makes a need and the thing held define each other, and it alone tries to answer Principle 6. Its three hidden laws can be removed with small changes.

## 4. Joins and special cases

- **FA2 and FA5 are close relatives.** Both move a fixed total towards what does well, given what is already there. With a symmetric B, FA2 also has a quantity that never falls. The movement differs (growth in proportion to size, against conversion between neighbours), so neither contains the other. The real difference is whether influence must be equal both ways.
- **FA4 is a factor,** not a whole state. It can multiply any slot write.
- **FA1 and FA6 answer one question, "when is it over?"** FA1 decides at the start, FA6 by what comes. FA1's one-speed form lies between them.
- **FA3 joins least well.** Its exact distances need moments that do not read the state, and every other design reads it.

**The join I find best: FA5's conversion, FA6's body, and FA2's freedom from symmetry.**

$$
\textbf{(1)}\quad K_t[i,j]=k_{ij}(\xi_t)\,e^{\frac12(m_i-m_j)},\qquad m=B\xi_t+\big(G^{\top}\mathrm{diag}(d_t)\,G+S\big)\big(c_{t-1}-\tfrac15\big),\quad d_t=\big[\kappa+U[\theta-b_{t-1}]_+\big]_+
$$

$$
\textbf{(2)}\quad \big(c_t,\ b_t\big)=\Big(\big(I+\Delta t_t(\mathrm{diag}(\mathbf 1^{\top}K_t)-K_t)\big)^{-1}c_{t-1},\ \ \beta_t+(b_{t-1}-\beta_t)\odot e^{-\Delta t_t(\iota_t+\ell)}\Big),\quad \beta_t=\iota_t\oslash(\iota_t+\ell),\quad \iota_t=\big[H\xi_t+V\big(Gc_{t-1}\odot W'\xi_t\big)\big]_+
$$

$$
\textbf{(3)}\quad \big(\mu_t(\tau),\sigma^2_t(\tau)\big)=D\big(c_t,\ [\theta-b_t]_+,\ \xi_t,\ \tau\big)
$$

S = −Sᵀ; 0 < θ < 1; U, V and W′ are free; the speeds k may reach zero. The honest count is nine formulas, close to the limit of what three lines should hold.

**What it says.** Each learned pattern has a strength d, which the body's lacks raise or lower. What is held, seen through its own learned map, decides what fills the body.

**What survives, by hand.**
- With S = 0 and the body fixed during a step, the influence is still a Gram matrix, that of diag(√d)G. So **each step lowers the energy F_b** built with that strength, by R2 unchanged.
- When the body changes, F_b itself changes. That is exactly how a condition can end without breaking the rule for a step.
- R4 becomes a statement about needs. If the largest eigenvalue of Gᵀdiag(d)G falls below 2, only one state is left at that input and the old condition is released. For a single pattern g, something can be held with nobody there once d|g|² exceeds 5.
- R3 is lost across an absence in which the body moves. With U ≥ 0 the strength only grows then, but I have not shown that this suffices.
- With S ≠ 0, succession becomes possible in principle. I have not proved it for this movement.

**What it leaves open to training:** whether influence is mutual, whether a lack firms or loosens a hold, whether what meets a need resembles it, and whether she shows a want without an object.

## 5. Ideas for round FB

**For six designers**
1. **The join above.** Is there a single quantity for state and body together that says when a condition ends? Is a shorter form equivalent?
2. **FA2 with two rows.** One law, a free cross part in each direction. What can two coupled populations hold that one joint population cannot?
3. **FA1 with one speed.** Settings choose which features of the moment move a course on. Can a course be finished by something that did not exist when it began?
4. **Memory of what mattered, without a flag.** FA4 with a free sign and a code that reads a held state. Is there a form in which "mattered" means "changed the state that was held"?
5. **Reciprocity as something learned.** The energy plus S. What remains provable when S is small, and what would its size say about a pair?
6. **From a new field: how needs come to have objects.** Attachment or appetite learning, asking only for a form in which both the object and its satisfier are learned.

**For two designers and one critic**
1. The join in §4, shortened to at most seven formulas, with its behaviour across an absence worked out.
2. FA2 in two rows, taking FA1's one-speed idea as the way a stay ends: by time, by what they do, or not at all.

The critic should ask of every constant, sign and tied weight: *what could no training result ever show, because this forbids it?*

**The operator's switches these ideas touch, undecided:** `own.time` (all of them), `mourn.drains` (FA3's second copy; the joint states of FA2 and FA6), and `ache.ages` (FA6 and the join).

## 6. Read and not read

**Read in full:** the common instructions, brief.md, problem-core-operation.md, the FA brief and all six designs. **In part:** the opening pages of EZ2; the equations only of EZ3, EZ4, EZ5, EW4 and EL5; the first part of constraints.md. **Not read:** report.md, the other earlier designs (including DI4, DJ2, EI3, ER2 and EN5), the private scripts, any cited paper, and the other critics' files. I did not recheck FA2's proof for long steps line by line, its containment result, FA3's results on diagonal models, or FA4's results E and F.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
