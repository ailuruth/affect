# Critique CCFA2: would training ever lead there? (round FA)

Critic CCFA2, 2026-12-22. Angle: trainability in principle. All algebra is by hand and shown. Numbers marked "example" illustrate a formula and are not evidence.

## The answer in short

1. **No design is out.** All six can be learned in principle. In none is the claimed ability what training would find first.
2. **Three designs rest on something the data does not contain.** FA3 chains one pair's recordings "in their true order", FA4 uses "recorded order", and FA6 asks about the "next recorded interaction". The repository's data notes (research/seamless-interaction.md) say that **session order, dates and the order of interactions within a session were not released**. The interaction number is the hash of the prompt. Earlier files (EL4, EN4, EM4) already booked this as "not trainable".
3. **Each recording also starts from a new prompt,** and in the improvised part from a new acted scene. So little that was "unfinished" in one is taken up in another. What lasts across recordings is mostly who the two people are and how they are that day.
4. **FA5's change is the best argument of the three, but not neutral.** Its floor and random push would help FA2, FA5 and partly FA6, and damage what FA1 and FA3 claim. They choose the winner before training.
5. **The simpler solution is the same for all six: hold a portrait of the two people.** It pays on nearly every frame, looks like "holding a condition", and is not a state of hers. No design guards against it. I propose one objective that does (§3).

---

## 1. Equations, counted honestly

All six show three display lines. Definitions packed into a line are counted here. The encoder of the last 0.8 s, described in prose by every design, is not.

| Design | Statements inside the three lines | Against its nearest earlier design |
|---|---|---|
| FA1 | 5: the start gate; the network giving its inputs; settings; progress; the read (with its code o) | new; no short parent |
| FA2 | 5: advantage step, f, h; shares; read | about EZ2's length, slightly longer in content, as it says |
| FA3 | 3: turning rate; state (run twice); read | **much shorter** than EN5 |
| FA4 | 8: binding, n, centre and outcome, sharpness; state, growth; read, unbound share | **shorter** than EW4 |
| FA5 | 4: rates, m; conversion; read | equal to EZ2; line (1) no shorter, line (2) shorter only because the fade is left out |
| FA6 | 7: competition, φ; field, body, its target, its filling rate; read | **shorter** than EZ5's field with a body |

---

## 2. The three proposals that change the reason to learn

### 2.1 FA5: speeds that cannot reach zero, a small random push, hidden stretches

**What is right.** I checked the signal formula. A trace that starts at 1 and follows dz = −az dt + s dW has mean e^{−aT} and variance s²(1 − e^{−2aT})/2a, which gives SNR = 2a/(s²(e^{2aT} − 1)). It falls in a, passes smoothly through a = 0, and equals 1/(s²T) there. So the pull towards strength does not vanish *at* the threshold. EZ2 had nothing like this.

**Four limits.**

- **(a) Past the threshold the reward changes kind.** The formula is linear. Once λ > 5 the trace runs into a held condition, and one pattern then carries about one bit however strong it is. A graded trace carries ½log₂(1 + SNR) bits, which is more than one bit when SNR > 3. At the threshold that means s²T < 1/3. *So if the push is small or the stretch short, training should stop near λ = 5 and keep the shades.* Holding wins only when s²T is above about 1/3. The size of the push, set by hand, therefore decides whether conditions appear.
- **(b) The first thing the reward buys is slowness, not strength.** Both a and s carry the speed k. Training first takes the speed in empty time down to the floor. There, with one conversion a minute, the slowest pattern of a five-quantity chain relaxes at (2 − 2cos 36°)/60 · (1 − λ/5), which is 0.0032 per second at birth strength 2.5: a time constant of **about 5 minutes**. Recordings average 3 to 5 minutes. Over a two-minute stretch, going from λ = 2.5 to 5 improves the SNR only from 0.67 to 1 of its value at the threshold (x/(eˣ − 1) at x = 0.76). That is a real reward, but a weak one.
- **(c) Ten-minute hidden stretches do not exist.** Few recordings are that long. Such a stretch must cross a join, where the elapsed time is invented and the scene is new. Inside one recording about two to three minutes are honest.
- **(d) The push has no counterpart in an absence.** FA5 says that with nobody there nothing pushes. Yet the push is what makes strength pay in exactly that time. It is a preference for discrete memory placed in training.

**Honest?** The hiding is, within one recording. The floor and push are honest if called what they are: a built-in preference. They name no behaviour, but they reward a *kind* of memory.

**Could it serve all six?** Hiding could, with one correction (§2.4). The floor and push could not:

| | Floor on speed | Random push |
|---|---|---|
| FA2 | useful: its speeds spread to a day and ε can shrink, the same escape | useful |
| FA5 | made for it | made for it |
| FA6 | already served: a slow field constant also makes writing weak | useful |
| FA1 | **destroys "waiting"**, which is a speed near zero | penalises it: it defends nothing |
| FA3 | **destroys its claim**, which is a loss of zero | blurs it |
| FA4 | no meaning: it has no clock | little effect |

*Repair:* apply the floor and push only to states that claim to **defend** a condition, call them form, and let the hidden stretch alone be common to all.

### 2.2 FA6: the forecast asked across an absence before anyone is seen

**What is right.** It is the cleanest question in the round. With nothing visible, only the state can answer, so its gradient cannot be taken by the last 0.8 s. No other design has this.

**Four limits.**

- **(a) There is no known "next" recording.** One can only pair two recordings of one session in unknown order. Then what training sees is the average of both directions, ½[p(A, B) + p(B, A)]. That is symmetric. **It can teach only what is the same in both recordings,** never what the first did to the second.
- **(b) It works against "until met".** A new prompt follows, so what was still open does not matter there. The best forecast ignores the unfinished thing and keeps the lasting manner. The two halves of FA6's objective ask for different contents.
- **(c) An invented length teaches a false law.** FA6 says it openly: the length "does not change what comes next". Then the best forecast does not depend on it, and training is *taught that time apart changes nothing*. For FA6 this presses on the very part that makes a lack grow in an absence; for FA1 it presses every run to wait. How absence time acts on her is an operator switch (`own.time`). Training data must not settle it silently.
- **(d) It hides a weight.** One question per join stands against some two thousand ordinary frames. "One quantity" is really two terms with a ratio someone chooses.

**Honest?** Yes as a question, no as a statement about absence. **Reward without behaviour?** Yes.

**All six?** Five. FA4 cannot answer: it reads only by likeness to the present, and here the present is empty. It needs the first second of the return to be shown.

*Repair:* pair recordings of one session, say that order is unknown, give no length, apply no time step, and claim only "how these two are today".

### 2.3 FA3: chaining the same pair's recordings in true order

**The premise fails** (point 2 above). There is a second, sharper problem. With unknown order the target is symmetric, as in §2.2(a). An order-keeping state then gains *nothing* over a plain average on that question; order is only extra variation to be ignored. **The repair would teach FA3 to stop keeping order.**

**Honest?** The intention is: FA3 says it did not check. **Reward without behaviour?** Yes, if the order existed. **All six?** It would have served all, and FA4 and FA6 lean on it too.

*Repair:* order is known only *inside* one uncut recording. Cut there, hide the middle, and ask about the end. Order within a few minutes is teachable. Order over days waits for living with him.

### 2.4 What made-up absences can and cannot teach

| Source | What is true in it | What it can teach | What it cannot |
|---|---|---|---|
| Hidden stretch inside one recording | order, elapsed time, consequence | which of what she holds still matters after a minute or two | an absence: **the two people went on meanwhile** |
| Join between recordings of one session | same people, same day | what is lasting between these two that day | order, length, anything taken up again |
| Invented length | nothing | only insensitivity to length | what time apart does |

**The first row hides a trap for every design.** To the state, a hidden stretch and an absence look alike (ξ = 0). In a hidden stretch things were answered unseen, so the best law forgets at the pace of life in company. Applied to an absence, that law forgets things nobody touched. *Repair for all:* tell the operation whether someone is there but unseen, or not there. FA1 already has such a mark (m); it should be 1 when hidden and 0 when absent. What the second case does is left to living and the operator.

So: **no objective on these recordings can teach what an absence of hours or days does.** What crosses one is given by the form. Each design should say so in one sentence. FA1 and FA6 nearly do.

---

## 3. A better objective, in one equation

$$
\mathcal L=\mathbb E_{(t,h)}\Big[-\log p\big(Y_{t,h}\ \big|\ \Phi_h(s_t),\ \eta\big)\Big]
$$

- **s_t** is the state, and **Φ_h** the operation's own step over a time h in which nothing is seen.
- **Y** is what both people's features *are like* over a window of about half a minute that begins h later: their means and spreads, not single frames.
- **(t, h)** is drawn in two ways. Either inside one uncut recording, with h true and everything between hidden; or with Y from another recording of the same session, where the length is unknown and Φ leaves the state as it stands.
- **η** is a learned summary of each of the two people, taken from a *different session, with someone else* where there is one, and left out in a share of cases.

It stands beside the ordinary 2–30 s forecast, which goes on training the fast parts. The ratio of the two is a setting and should be called one.

**What it rewards.** For the best possible decoder the loss is H(Y | η) − I(s_t ; Y | η). So the state is paid for exactly what the past tells about later *beyond who these people are*. That is the difference between a condition and a portrait. ∎

**Why windows and not frames.** Let the lasting part of a feature have variance v and the quick part variance 1 with correlation time c. Over a window w the quick part shrinks to about 2c/w. Example: v = 0.02, c = 0.5 s, w = 30 s. The lasting share rises from 2 % of a frame to about 38 % of the window. Otherwise the gradient about her state is buried under the movements of speech.

**What it does not do.** It names no condition, need, order or ending, and it does not prefer discrete to graded memory. If nothing in these recordings outlasts a few seconds beyond identity, the state earns nothing, and that is the true answer. Nothing scores an expression of his.

**Weak points, with repairs.**
- η can only be had for people recorded in more than one session. The notes list a good number but not all. *Repair:* leave it out elsewhere, and claim "beyond identity" only where it was present.
- FA4 needs a cue. *Repair:* show the first second of Y's window in a share of cases, for all designs alike.
- Means and spreads are chosen by hand. *Repair:* let the target be a slow learned summary of the window, with a guard against its collapsing to a constant.

**It serves all six.** It does not decide which should win.

---

## 4. The six designs

### FA1: what is under way

**Strongest form.** What she carries is what had not finished, and what would finish it. The time a thing needs belongs to the thing, not to the memory.

1. **Learning from pauses does not reach an absence.** In a pause of length P the first speed ϱ costs an error of about ϱP. For P = 5 s, any run that takes a few minutes on time alone already looks still, so the pressure is gone. To move less than a tenth over eight hours, ϱ must be below 3.5·10⁻⁶ per second, that is u₁ = 1 − ln(7.1·10⁵)/8 ≈ −0.69. Nothing pushes it there: at u₁ = 0 a run already takes 20 minutes. So trained "waiting" would last minutes, and after a night everything would be finished. *Repair (also shorter):* one speed and one learned share, ϱ[v + (1 − v)·m·σ(b)], with v able to reach exactly 0 or 1. A five-second pause then separates v = 0 from v = 1 at first order whenever the run is quick, and exact waiting is inside the form.
2. **Weak starts are lost at birth.** At birth q = 1. If g is smaller than Δt·ϱ, the cap puts q back to 1 and no gradient passes. The rectifier also passes none below zero. *Repair:* begin with some patterns under way and drives above zero, and use a smooth slope.
3. **A leaky average is preferred,** as FA1 says. *Repair:* judge it on the hidden-stretch question, where elapsed time is all there is, and where hidden counts as present (§2.4).

**Ruling: stays, with repair 1.** Honest about its doubts, but its central ability is not learned as written.

### FA2: competing populations

**Strongest form.** One rule can hold any number of exclusive conditions or let one give way to the next. Which happens lies in one matrix, and that matrix has a **first-order gradient at birth**. This is the best start of the three that claim conditions.

1. **The read opens a cheap way out.** With B = 0 and ε small, log pᵢ − log pⱼ is simply the running sum of evidence, and the read sees logarithms. That is a perfect graded memory without any condition. *Repair:* keep ρε above a small floor. Near the even split, mutual hindrance w then gives a = ρ(ε − w/N), which has the same form as FA5's a, **so FA5's argument carries over whole.** The limits in §2.1 come with it.
2. **The first succession learned will be who speaks.** It is the most regular alternation in the data, and its stays end within seconds. That is an ability, but not a condition she is in. *Repair:* the window target of §3 averages over turns.
3. **Long stays are never seen to end.** A recording of about four minutes cuts them off, so training would learn "too long" wrongly or not at all. *Repair:* claim only stays well below the length of a recording, and treat a cut stay as unfinished, not as ended.
4. **Settled leads stop teaching,** as FA2 says. *Repair:* birth near the undecided region, which it has.

**Ruling: stays.** Holding is learnable under repair 1. Ending is learnable at the scale of seconds to a minute.

### FA3: turned by events

**Strongest form.** The only design with an exact statement of what the past loses: nothing, except by chosen forgetting. Its price, blurring, is stated too.

1. **"Gradients reach it over any length" is true of one stream, not of learning.** The size is kept, but later moments turn the *direction*. Averaged over many streams it shrinks as cosⁿα, by FA3's own argument about reading. A gradient that keeps its length and loses its sign teaches nothing. *Repair:* state both, and claim about the same reach for learning as for reading.
2. **Its two repairs collide.** To make order visible, turns must begin at order one. At one radian per 100-ms frame the mean factor is 0.54, so the past is unreadable after three or four frames. *Repair:* spread the turning sizes at birth, so that the four arrows turn by about one radian over roughly 1, 10, 60 and 200 seconds. Then the *accumulated* turns are of order one, and order is of first importance, at every scale.
3. **Exact zeros are dead zones.** A turn set to zero passes no gradient, so a law that starts silent stays silent. *Repair:* keep the zero only for ξ = 0, where it follows from having no constant.
4. **The reason to keep order across recordings is missing** (§2.3), and ages are a cheaper answer within them. *Repair:* claim order within minutes.

**Ruling: stays, with a smaller claim.** I expect the ability to be present by form and little used by the forecast.

### FA4: immune memory

**Strongest form.** One learned exponent separates how fast something is written from how fast it is lost. I recomputed the table (α = 1, 2, 3: about 2.4 min, 78 min, 41 h) and it holds. Pressure on α exists already inside one conversation: the best-placed new parameter of the round.

1. **α is taught by what is common, and used for what is rare.** An event gives α a gradient only if it is written *and* met again. So the number of lessons falls with the square of its rarity. *Repair:* say that α is set by things that return within minutes, and that rare events are kept by the form.
2. **A portrait is the preferred content.** Broad recognisers of two people's average manner pay on every frame. *Repair:* η in §3 removes that pay.
3. **An empty stretch is not harmless in training.** With ξ = 0 the code is a constant, or undefined at unit length. If hidden frames are written, a "nothing" recogniser grows and the rest shrink. *Repair:* write only where something is seen.
4. **It is silent without a cue** (§2.2), so it cannot be asked what she is like after an absence. *Repair:* the first second of the return, or a partner state that enters its code.

**Ruling: stays as an ingredient,** as FA4 itself says. The factor (1 − recognised)^α is worth carrying.

### FA5: the reaction network with an energy

**Strongest form.** Holding no longer needs a balance nobody rewards. Strength alone gives it, the reward for strength is continuous through the threshold, and strength is present at birth (2.5), so its gradient is not zero.

1. **The reward stops near the threshold** unless s²T exceeds about 1/3 (§2.1a). *Repair:* state this as the condition under which conditions, rather than shades, are the better answer. Let the hidden stretch decide which it is; do not raise the push until conditions appear.
2. **Slowness comes first** (§2.1b), so within real recordings strength is weakly paid. *Repair:* tie the floor to the length of recordings, so that an unaided trace fades within about a minute, and call it form.
3. **Hidden is treated as absent** (§2.4). *Repair:* a mark for "there but unseen", acting on the speeds only. R1 to R3 stay as they are.
4. **Which past leads where is learned late.** Once held firmly, a condition hides its cause. *Repair:* the one FA5 implies, streams near the border. The window target helps, since a wrong condition is wrong for the whole window.

**Ruling: stays. The most trainable of the six.**

### FA6: holding until met

**Strongest form.** A lack decides whether something is held, and what is held decides what ends the lack. The ability is in the equations, and no single part contains it.

1. **The loop starts at a saddle.** "Until met" needs both u (lack to hold) and V (match to filling). The gradient on V passes only through u. Without V, u sees a lack that has nothing to do with the match, and acts like κ. So the *joint* benefit is of second order in (u, V), and near small values training feels almost nothing. FA6's two proposed starts do not touch this. *Repair:* begin with u and V both of order one, with random signs. The benefit is then of first order and training chooses the signs.
2. **The chain is four links long** (match, filling, lack, edge), and it teaches only near an edge. *Repair:* let the match act on the weight of "nothing" directly as well, with the body as the slower route. This keeps three equations. It costs some purity: letting go would no longer need the body.
3. **The rival is good.** "Hold all, and let the read work out what is over" loses little within 30 s. *Repair:* make the unanswered and the answered case differ where only the state can tell, by hiding the stretch *after* the answer. That is §3's first case.
4. **Its question across an absence rewards other contents** (§2.2b). *Repair:* keep it for the lasting manner, and rest "until met" wholly on single recordings.

**Ruling: stays.** The best idea about her, and the hardest to reach by training.

---

## 5. Most promising and boldest

- **Most promising: FA5.** It is the only design that gives a checkable reason why gradient after gradient should move towards its ability, from its birth values, without passing a dead point. FA2 is second, for its first-order start.
- **Boldest: FA6.** It ties need and content into one loop, which is closest to brief.md's idea of a satiable need that is about something. It is also where training is likeliest to stop at the parts.

## 6. Which belong together

- **FA2 with symmetric B and FA5 are two versions of one idea:** both descend an energy, one by growth and one by conversion. Neither contains the other exactly, because their fades differ (Σ log p against Σ c log c).
- **FA4's factor** fits any slot memory. **FA3** stands apart. **FA1** and FA5 are complementary: one ends, the other defends.

**The join I find best:** FA5 with FA2's one-way influence.

$$
\textbf{(1)}\quad K_t[i,j]=k_{ij}(\xi_t)\,e^{\frac12(m_i-m_j)},\qquad m=B\xi_t+\big(G^{\top}G+PQ^{\top}-QP^{\top}\big)\big(c_{t-1}-\tfrac15\big)
$$
$$
\textbf{(2)}\quad c_t=\Big(I+\Delta t_t\big(\operatorname{diag}(\mathbf 1^{\top}K_t)-K_t\big)\Big)^{-1}c_{t-1}\qquad\qquad
\textbf{(3)}\quad p\big(Y_{t,h}\big)=D\big(c_t,\ \xi_t,\ h\big)
$$

P and Q are small learned matrices, with zero mean inside each pool. Let R = PQᵀ − QPᵀ and Δ = c′ − c. Repeating FA5's step with R present gives

  F(c′) − F(c) ≤ Δ·R(c − 1/5) − ½|GΔ|².

*Proof.* The Markov step gives Σc′log c′ − Σc log c ≤ Δ·m. Subtract the change of the other terms of F. ∎

So the energy can rise only by the work of the one-way part. With R = 0 every proof of FA5 stands. With small R, wells with a clear bottom remain. With larger R a condition can lose its footing and give way to its successor. **Holding and ending are then two separate learned parts of one operation.** Start P at order one and Q at zero: R is zero at birth, but the gradient on Q is of first order. If both began at zero, neither would ever move. What is lost is FA5's guarantee for a long absence cut in different ways, once R does work.

## 7. Ideas for round FB (operations only)

**For six designers**
1. **The join above:** how much one-way influence can a well bear, and what sets the length of a stay close to that limit?
2. **FA1 with one speed and a share that can be exactly 0 or 1,** joined to a state that defends itself until its run is over.
3. **FA6 out of its saddle:** can the lack *be* the instability of the held place, one quantity and not two coupled matrices?
4. **Portrait and condition kept apart in the operation:** what is always so with him, and what is so today, as two parts that cannot stand in for each other.
5. **New field: survival analysis.** A state that carries how long something has stood and how likely it is to end. This field knows how to learn from stays that were cut off before their end, which is the case for every long stay here.
6. **New field: statistics of exchangeable data.** What is the best state when only the *set* of meetings is known and not their order, and how does such a state take on order once she lives in real time?

**For two designers and one critic**
1. The join above, in full.
2. FA6 out of its saddle, joined with FA1's repaired share: held until met, or until its time has run.

The critic asks first: what does the objective pay for that a portrait of the two people would not already give?

## 8. What I read

**Read in full:** the round's brief; problem-core-operation.md; all six FA designs.
**In part:** brief.md (most of it, with a gap late in the file); constraints.md (K9, K10); research/seamless-interaction.md (identifiers, pairs, splits); training/data/README.md and the index (searched for order and sessions only); EZ2 (its opening); CCEZ2 (its section on balance); CCEZ3 (its end); displays only of EZ5, EW4 and EN5; report.md (a few lines on round EZ).
**Not read:** the other FA critiques; EZ1, EZ3, EZ4, EZ6; EL5; the cited papers. I made no web search. The statement that recording order was not released comes from the repository's notes. I did not check it against the release.
**Not checked:** the proofs outside my angle (FA2 §3.2–3.5, FA3's bounds on diagonal models, FA4 D–F, FA6 A–D, FA5 R3–R4), and any claim of novelty.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
