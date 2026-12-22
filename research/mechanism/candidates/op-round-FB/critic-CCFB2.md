# Critique CCFB2: would training ever lead there? (round FB)

Critic CCFB2, 2026-12-22. Angle: trainability in principle, meaning learning and not hardware. All algebra is by hand and shown. Numbers marked "example" illustrate a formula and are not evidence.

## The answer in short

1. **No design is out.** Each can be repaired within three equations.
2. **Nothing now stops training from holding by slowness (FB1), and no honest forecast would.** During a hidden stretch nothing pushes her, so standing still costs nothing. This does not hurt the forecast. It does hurt three claims made for strength (§2, FB1).
3. **The best new idea about learning is FB5's: hide one person, not both.** The visible one goes on pushing with real behaviour, so a frozen state fails the question. It helps every design.
4. **The portrait has a hole in every design that uses one.** Where nothing is known of who a person is, the state is paid for being a portrait. There is a repair that covers people seen only once: the *other recordings of the same session* (§1.2).
5. **One objective can serve four designs fully and FB6 in part.** It is one equation (§1.3). It still pays for no stay longer than a recording, and it does not prefer strength to slowness.

### Count

| Design | Equations | Assignments, honest | Against FA5 (3 equations, 4 assignments) |
|---|---|---|---|
| FB1 | 3 | 4: pull, speed, state, read | same number, less inside them: **shorter** |
| FB3 | 3 | 6: m, K, c, f, r, read | longer by two |
| FB4 | 3 | 7: e, m, L, c, P, N, read (z is in prose) | longer by three |
| FB5 | 3 | 7: its own six, and the running total n | longer by three |
| FB6 | 3 | 7: k̄, r, attraction, L, c, M, read | longer by three |

---

## 1. The objective

### 1.1 What it pays for

For the best read, the loss is H(Y | η) − I(state ; Y | η). The state earns what it tells about later beyond η, *whatever that is*. Everything therefore depends on what η contains.

- **η is empty:** the state is paid for who the person is, how they are today, the scene, and what just happened, all alike.
- **η comes from other sessions:** it is still paid for the rest of who they are, for today and for the scene.
- **η comes from other recordings of the same session:** it is paid for the scene and for what happened in this recording.

CCFA2 (my predecessor) left η out in a share of cases, and FB1 inherits this. **That share reopens the hole,** because the same law of the state is trained by all cases.

### 1.2 Two sources nobody used fully

- **The rest of the session.** A session has a median of nine recordings. Leave out the one being asked about, and the others give an order-free summary of "who, today, with this partner". It exists for nearly everyone, *including people seen in one session only*. FB5 uses these recordings for its influence a, but not as a control.
- **The same prompt with other people.** The notes say that 1,206 of 1,292 prompts recur in more than one session. So what a scene does to people in general can be learned from others and given. That removes much of the shared cause behind FB5's main confusion.

*Rule:* **where neither source exists, the case teaches the read and the portrait, but not the law of the state.**

### 1.3 One equation for all five

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\Big[-\log p\big(Y^{r}_{t,h}\ \big|\ \Phi_h\big(s_t;\,x_{\setminus H}\big)^{r},\ \eta_E\big)\Big]
$$

- **r** is the person asked about. **Y** is how r is over the half-minute that begins h later.
- **Φ_h** is the operation's own run over the time h. It sees everything except **H**, the hidden part. Hidden is marked "there but unseen".
- **η_E** is an order-free learned summary of evidence E: r's other sessions, other recordings of this session, or other people on the same prompt. E is never silently empty (§1.2).
- **The read sees r's own state and η_E,** never the visible partner's features. Otherwise it learns "he smiles, so she smiles" and the state earns nothing (FB5's point).
- Where Y lies in another recording of the session, order and time are unknown, and Φ leaves the state as it is.

| Question | What is chosen | Which design it teaches |
|---|---|---|
| Both hidden | H = both | FB1's handing over, FB3's courses run by time |
| One hidden | H = r only | FB5's influence; holding against real pushes; FB3's courses run by what he does |
| Nothing seen yet | t = 0, E = other sessions | FB4's portrait |
| Another recording | no step, E = other sessions | FB4's "today" |
| Both hidden, then a cue | the first second of the return is shown and is not itself scored | FB6's memory |

**What stays a choice:** how often each question is asked. That is five ratios inside one equation. The ordinary 2–30 s forecast is the case "nothing hidden".

**What it cannot do for any design:** teach a stay longer than a recording, teach what an absence does, prove cause between two people, or prefer strength to slowness.

---

## 2. The designs

### FB1: hold and hand over

**Strongest form.** The shortest design of the round. One free matrix holds places and moves between them, and both of its parts get a first-order gradient at birth. What it learned can be read from the matrix.

**1. In a hidden stretch, slowness is free.** FB1 says real behaviour supplies the noise that makes strength pay. That is true while people are seen. In a hidden stretch the input is only a mark and a constant, so there is *no* noise. The speed there is one number per pool, set by the mark alone, so freezing it costs nothing elsewhere. Near the even split a trace shrinks by e^{−x} over a stretch T, with

  x = ρT(1 − w/5).

Halving x takes either half the speed, or raising w from 0 to 2.5. And the lesson for strength is ∂x/∂w = −ρT/5, which goes to zero with ρ. **Once a pool is slow, strength is no longer taught in hidden time at all.**
*Repair:* hide one person, not both, and give each person's row a speed that reads only that person. A hidden row then has one fixed speed. It must be above zero, or his visible behaviour cannot move her. And it cannot tell the telling moment from the irrelevant one. That is exactly the case in which FB1 says strength can win. No floor and no push is needed.

**2. Even then, strength is paid only under a condition.** Suppose people really are in one of two conditions and change between them unseen at rate λ. The best forecaster holds a *belief*. From p′ = λ(1 − 2p), its lead y = ln(p/(1 − p)) obeys

  dy/dt = evidence − 2λ sinh y.

This has one resting state, y = 0, and holds nothing by strength. The belief stands by itself only as λ → 0. **So strength is paid as far as people's changes of condition are explained by what can be seen, and where they are not, a slowly fading belief is better.** Below the threshold the two cannot even be told apart: only ρ(1 − w/5) and the gain on the push matter.
*Repair:* say this as the condition for the claim. Do not add a preference for strength.

**Does slowness matter?** For the forecast, no. For her, in three ways:
- *Handing over needs movement.* A pool at speed zero never gives way. So holding by slowness and handing over cannot be learned in one pool. Eight pools leave room for both.
- *A slow state is kept, not defended.* What returns with the first moments after a gap writes over it like anything else.
- *A slow state adds up.* Many small contrary moments weigh as much as one large one. A strong state resists the first and yields to the second.

The guarantee over an absence (§3.5 there) is then mostly not needed: the first row of that table, speed zero, applies. Hidden time is not absence, though. The absence speed is untrained and stays with `own.time`.

**3. "Zero is an ordinary value it can reach" is not quite so.** With ρ = Δt(Uξ)², the slope in U is 2Δt(Uξ)ξ, which is zero when Uξ is zero. Training approaches zero ever more slowly and leaves it just as slowly.
*Repair:* call zero a limit. With one person visible, Uξ varies from moment to moment, and the gradient stays alive.

**4. Birth speeds are not stated.** If every pool begins near one per second, a minute carries a gradient of about e^{−60}.
*Repair:* spread the birth speeds over the pools, from about a second to a few minutes.

**5. What leads where is learned late.** Inside a place, the memory of how she got there fades at about rate ρ. *What a place is like* is taught at every moment; *which past leads there* only by streams near a border, few of them with large gradients.
*Repair:* one visible person brings more border cases, because real pushes go on.

**Ruling: stays.** The best form to build on. Its holding claim is not yet paid for as written.

### FB3: until its course has run

**Strongest form.** What is held carries how much of it is spent, and the clock of that spending may stop. The start is well thought out: plain fatigue pays at first order, and ending is its continuation.

**1. Conditions that outlast a recording are taught falsely, not merely left open.** A condition still standing at the end of a recording teaches only "not over yet". The gradient lengthens its course until it survives the recording. After that nothing pushes further. **So a condition that in life lasts hours would be trained to end shortly after the longest recording, a matter of minutes, for no reason found in people.** Calling this "extrapolated by the form" is too kind.
*Repair:* say which courses were seen to end in training. For the others the length is unknown, and it must be learned by living, where time is not cut. Until then, what they do is form and should be named as such. A state that knows it was cut off would help (§5).

**2. The start of a recording is cut too.** Something may have been running before it. The trace then begins at the wrong value.
*Repair:* learn the trace's starting value from the first seconds, and score endings only for conditions that began in view.

**3. Joining recordings teaches the trace to do nothing.** The state passes as it stands to another recording in unknown order, with a new prompt. How spent something was in the first says nothing reliable about the second. The best Ψ for that question is zero.
*Repair:* carry c over a join, not f. Courses are asked about only inside one recording.

**4. The half-minute window blurs the ending.** A course of 40 seconds seen through a window of 30 is hardly sharper than ordinary fading.
*Repair:* leave the timing of short courses to the ordinary forecast, and use the window for whether something is over.

**5. Fatigue works against holding while it is learned.** Where the trace is fast against conversion, f ≈ c, and the pull is GᵀG − Ψ. So the early reward for fatigue lowers the strength that later has to be passed.
*Repair:* begin with traces slower than conversion, as its spread nearly does.

**6. Exact waiting is possible, not taught.** In a pause P a small speed r costs an error of about rP. For P = 5 s and a five-minute clock that is under 2 %. Training gets near the edge of zero and no pressure takes it inside.
*Repair:* claim waiting over minutes as learned, and longer waiting as form. The rectifier is less of a problem than FB3 fears: U is shared by all moments, so it learns as long as some moments run the clock.

**The simpler solution:** a slow pool that carries "this began a while ago", and a read that turns it into "over by now". With no speed floor it is open, and it earns most of the pay.

**Ruling: stays, claiming courses of seconds to about a minute.**

### FB4: portrait and condition

**Strongest form.** It takes the control out of the objective and puts it into her: the operation itself knows who he is, and the state is paid for the rest. The portrait has the best gradient of the round. It is an average, so every past meeting is reached with nearly equal weight, and question A pays from the first step.

**1. People seen once turn conditions into kinds of people.** With no other session, P is empty, and B and C pay the condition for everything about the person. A condition has only a few resting places, so it will learn *types of person*, and W will describe them. This is not a small leak. By FB4's own formula, what is still unknown about who someone is after m other sessions is VD/(mV + D). Example, with people differing four times as much as days (V = 4D):

| Other sessions | Unknown about who | Against D, how days differ |
|---|---|---|
| 0 | 4 D | four to one |
| 1 | 0.8 D | nearly equal |
| 3 | 0.31 D | a third |

So even one other session leaves nearly half of C's pay to the portrait's job. The average of three sessions per person hides how many have one; the notes do not say.
*Repair:* ask C only where other sessions exist. For people seen once, ask B with the portrait built from the *rest of the same session*. B then pays strictly for what happened in this recording. Claim "today, beyond who he is" only from the first group.

**2. The separation result is about a limit nobody trains.** Result B speaks of long steady company. Recordings last minutes and change scene. Its reward, "a held condition keeps today out of the portrait", reaches training only through question A about another session, by way of a condition, W and an average.
*Repair:* call it what the form gives. The claim that learned conditions *do* separate days needs people with several sessions.

**3. Unusual days may be unusual in each person's own way.** FB4 says so itself. Then shared conditions explain nothing, and D goes to the portrait.
*Repair:* let U and G carry what is common in *how a day departs*, and claim no more.

**4. The portrait learns the partner.** Naturalistic pairs in the main release never repeat, so "with her" and "that day" cannot be separated.
*Repair:* say it. In a life with one person it does not matter.

**The simpler solution:** a large N₀ and a slow graded condition, as FB4 says. With repair 1 it is a fair result.

**Ruling: stays.** The portrait is the part I am most sure would be learned.

### FB5: two people, one law

**Strongest form.** Its question can be answered only by the ability it claims. A portrait of her earns nothing, and a frozen row misses what is asked. Each recording teaches two directions, each at first order. I checked this: with her hidden, what moves *him* reaches her only by way of his row and back, so it enters as a product of the two influences.

**1. The shared prompt looks like influence, and hiding makes it worse.** His visible course tells where the scene is, and so how she will be, without his moving her. The objective pays the same for both.
*Repair, three steps:*
- Give the summary of the same prompt from other people (§1.2). What the scene does in general is then paid to no one.
- Read influence only as the difference between "both hidden" and "she hidden". That is what his course *during the stretch* adds, not what was already so.
- What the two alone share, such as a noise in the room, remains. Keep FB5's word: predictive influence.

**2. An unknown pair is taken to have no influence.** The average starts at a = 0 and is held there by n₀. FB5 calls this "the average pair", but it is a pair that does not touch. No training could show that strangers move each other from the first minute.
*Repair:* start from a learned value a₀ instead of zero. No assignment is added. It also helps learning greatly: a₀ gets a first-order gradient from every recording, before ψ knows how to tell pairs apart.

**3. The smuggled portrait.** The read of her is given who *she* is. Who *he* is still earns pay through a.
*Repair:* give both summaries, η^∘ and η^•. How she usually is with someone like him is then known.

**4. The pair or the day?** a comes from the same session, so it holds the day too, and most pairs meet once.
*Repair:* say "these two, that day".

**5. Turn-taking comes first.** His silence says that she is speaking.
*Repair:* score the influence on the half-minute window only, as FB5 mostly does.

**The simpler solution:** his row becomes a good reader of the scene, and passes that on. Repair 1 removes most of its pay.

**Ruling: stays.** The strongest reason to learn in the round. Its results on holding between two people (§4 there) still depend on strength, so FB1's objection 2 applies.

### FB6: memory of what mattered

**Strongest form.** What is written is her change, with no flag. Below its bound the memory is simply kept, so a gradient reaches any earlier moment of the recording without fading.

**1. The need for moments that return.** M earns only when a kind of moment comes twice with an effect that can be foretold. If a kind comes on average q times in a recording and q is small, the share of recordings with a return is about q²/2. Example: q = 0.2 gives 2 %. So M is taught by the commonest things: starting to speak, a nod, a laugh.
*Repair, two parts:*
- *What is the same each time* can be asked across the recordings of one session. That gives some nine times the material.
- *What changes with repetition* needs order, so it stays inside one recording. There, ask more often where the present resembles an earlier moment, by her own key, and weight those questions down by the same factor. What is rewarded is then unchanged, and there is more to learn from.

**2. What the first part pays for is a portrait.** "When he does this, she goes that way", the same each time, is what FB4's portrait holds in its seven answering columns. Only a *change* in how a kind of moment moves her is FB6's own.
*Repair:* give the summary of the rest of the session. M then earns only what this recording changed.

**3. "Mattered" is not what the objective pays for.** The weighting by how easily she was moved (result C) is a gift of the form. By result D it differs from surprise only on a state that holds by strength. If training holds by slowness, C is empty. **FB6 therefore stands or falls with FB1's question.** A frozen pool also writes nothing.
*Repair:* say that C is form, and that its use depends on held conditions having been learned.

**4. M is the easiest way to hold.** It neither fades nor needs strength. FB6 saw this and measures it.
*Repair:* take its own repair, a key with its recent mean removed, and not the diagnostic alone.

**Ruling: stays as an ingredient.** Rest it until conditions are shown to form.

---

## 3. Most promising and boldest

- **Most promising: FB5.** It is the only design whose question cannot be answered by a portrait or by standing still. Its way of asking also repairs FB1 and FB3.
- **Boldest: FB3.** A condition that ends when its own course is spent, by a clock that can stop, is the deepest claim of the round and the one the recordings can least teach.

FB1 is the form I would write them in. FB4's portrait is the surest thing to be learned.

---

## 4. The best join: FB1's movement, FB5's rows, FB4's portrait

For each person r, with r̄ the other:

$$
\textbf{(1)}\quad e^r=v^r\big(\xi^r-P^rz^r-Vc^r\big),\qquad m^r=B\,e^r+U\,v^rP^rz^r+W\,c^r+A\,c^{\bar r}
$$
$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{softmax}\big(e^{-\rho^r}\log c^r+(1-e^{-\rho^r})\,m^r\big),\quad \rho^r=\Delta t\,(S\xi^r)^2,\quad P^r\leftarrow P^r+\tfrac{v^r\Delta t}{N_0+N^r}\,e^r z^{r\top}
$$
$$
\textbf{(3)}\quad p\big(Y^r_{t,h}\big)=D\big(c^r,\ P^r,\ h\big)
$$

**Seven assignments:** e, m, c, ρ, P, the time seen N, the read. The right-hand sides use the values from the step before. v is 1 when r is seen; ξ^r carries the mark for hidden or absent; z^r is a learned reading of the other person. V, B, U, W, A and S are free and the same for both people. A is FB5's influence as it is in the average pair. What is special to a pair is left out for now.

**Why training would find its parts.**
- P is paid at once, by the question asked before anything is seen.
- A gets a first-order gradient from every recording in which one person is hidden.
- W is taught in the same question, because a hidden row has one fixed speed and must be selective by strength.
- In training, P is built from other sessions, or from the rest of the session for people seen once. So η is no longer an outside aid.

**What carries over by hand.**
- With r hidden, v = 0, and he can reach her only through A.
- With both hidden, P stands still. The rows then move by FB1's law with the matrix made of W and A, so FB1's results 3.1 to 3.3 apply.
- *At rest in company, with U = 0, she is in a condition she could hold with nobody seen* (while P can still move, z ≠ 0). *Proof.* P rests only if e = 0. Then m = Wc^r + Ac^{r̄}, the pull with both unseen, and c = softmax(m). ∎ This is the resting half of FB4's result B. The stable half needs B in proportion to Vᵀ and mutual influence, and is open here.

**Do the ideas carry over to FB1's form?** Both movements rest at c = softmax(m). So every statement about *where* she can rest carries over. Statements about *the way there* must be proved again.

| Idea | Carries over? | Lost | Gained |
|---|---|---|---|
| **FB3** | Yes: add −Ψf to the pull, keep the trace | the energy at every step length for any influence; FB1 needs its mutual part to have no eigenvalue below −2 | succession already lies in W, so the trace is needed only where a stay must be *counted*. A cleaner question |
| **FB4** | Yes, as above | one energy, unless B follows V and influence is mutual | influence need not be equal |
| **FB5** | Yes: FB1 already has two rows and two blocks | the any-length energy for unequal size | freedom from size without a special energy. Weight row r's divergence by 1/α_r in FB1's identity, and only the mutual part of the *rescaled* matrix is left |
| **FB6** | Yes, and it becomes clearer | nothing that I see | the change is exactly (1 − e^{−ρ})(m − log c), centred in each pool: *speed times the pull not yet followed*. Tiny quantities stay bounded where the pull is. It shows at once that a slow pool remembers nothing |

---

## 5. Ideas for round FC (operations only)

**For six designers**
1. **The join of §4 in depth.** When does a free W with A separate a day from a person? Is the resting half enough?
2. **Strength as a belief that has become certain.** One law that fades like a belief where changes come unexplained and holds where they are explained, so that how firmly she holds is learned and not chosen between two designs.
3. **A state that knows it was cut off.** FB3's course with "how long at least" as part of what is held, so that living can lengthen it and a recording cannot falsely end it.
4. **What a pair adds to the average pair.** Influence as a learned common part and a small departure that grows with time together. When may it be called theirs?
5. **The change of a response.** FB4's portrait says how she usually answers. FB6 says what moved her. Is there one form in which the portrait's *own change* is what is remembered?
6. **FB2, still unwritten:** a need whose object is what is held, in FB1's form. First question: what in a forecast of two people would pay for a need, when a held condition already forecasts as well?

**For two designers and one critic**
1. The join of §4, in full.
2. Idea 2, joined with idea 3: how firmly, and for how long at least.

The critic asks first: which question can a slow graded state *not* answer?

## 6. What I read

**Read in full:** the common instructions; brief.md; the round's brief; problem-core-operation.md; the five FB designs; FA5; FA2; CCFA2; Report 152; research/seamless-interaction.md.
**Not read:** the other critiques of round FA and of this round; FA1, FA3, FA4 and FA6, which I know only through CCFA2 and the FB files; earlier rounds; the cited papers. I made no web search.
**Not checked:** the proofs outside my angle (FB1 §3.2 to 3.5, FB3 T3, FB4 C, FB5 §4.2 to 4.4, FB6 C and E); any claim of novelty; the counts in the data notes against the release. How many people have only one session, and whether the two people of a scene receive different prompts, are not in the notes I read.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
