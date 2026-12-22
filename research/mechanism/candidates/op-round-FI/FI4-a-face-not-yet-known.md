# FI4: a face not yet known

Designer FI4, round FI, 2026-12-22. Builds on FH4 §3.3, FG6 §3.1 and §3.5, and point 3 or 2 on FH4 in CCFH2 and CCFH3. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** She meets a man whose mouth corners hang. Either he is low today and usually looks brighter, or he is as always and this is his face. The operation has one number for his resting face, so it cannot hold both answers. I let the table keep a few **candidates for who he is**, each with its own z. A candidate is a part that never moves.

**What comes out**
- **Today every look is counted too much.** After ν times the looks needed to learn his face, the truth allows ν/(1 + ν) and the operation hears ln(1 + ν). Once she leans, it gets worse: his face is then fitted to her opinion (§3.1).
- **Putting the doubt into D does not cure it.** Widening D does almost nothing. Shrinking the difference between places makes her deaf to change (§3.2).
- **A resting face for each arrangement is not the right cure either.** It fails when he moves. The doubt belongs to what never moves (§3.3).
- **Getting to know someone goes by his changes and by further meetings, not by minutes.** What she took for his mood can turn, in one moment, into his face (§3.5).
- **If the resting face drifts,** a change is noticed only for a limited time. After that she remembers it but no longer sees it (§3.6).

## 1. The operation

s = (s₁, …, s₄) as before, and **j** is one of five candidates. The table is c^r(s, j). s′ is s with one part moved, at the same j. Entries that would change j are zero.

$$
\textbf{(1)}\quad \Lambda^r_j[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot(g^r_j\odot Q^{\top}\xi^{\bar r})}\sum_{\bar s,\,\bar\jmath}c^{\bar r}(\bar s,\bar\jmath)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r_j\leftarrow z^r_j+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r(\cdot\,|\,j),c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_{s,\,j} c^r(s,j)\,D^r_{s,j}(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y\sim\begin{cases}D^\circ_{s^\circ,j^\circ}&\text{her own look, in living}\\ p&\text{a hidden look, in recordings only}\end{cases}
$$

**Count.** Three equations and six assignments, as in the brief: Λ, c, z, read, her place, the look. The change is one index. With a single candidate the brief's operation comes back.

- **D** is the brief's bell curve, with b, l taken from z_j. norm runs over s and j together, so there is no separate weight for a candidate. Its share is w_j = Σ_s c(s, j).
- **z_j is written as if j were true:** ψ reads the shares inside j, not multiplied by w_j. Otherwise a candidate that is losing would also stop learning.
- **Marks.** *Seen:* D weighs the look. *Hidden, in recordings only:* the look is drawn from p; each course has its own table and its own z_j. *Not seen while together, in living:* nothing is drawn, D is 1, he pushes nothing. *Absent:* the same, and σ is untrained (`own.time`). j stands still under all marks.
- **A share of j means *how sure* she is** that this is who he is. It never says how much of something he is.

**Nothing of his is drawn in living.** The candidates are learned starts, not draws.

## 2. What is learned

- **State.** Per person 3,125 shares in place of 625, and five z in place of one.
- **New parameters, about 100.** z needs a start for each candidate: eight numbers each for b (along the directions of P), l and g. That is 24 for each of four further candidates, and four starting shares. The part of the resting face that lies outside P has one common start, because no place can imitate it. ℓ, L, M, Q, D and ψ are unchanged and shared by all candidates.
- **How firmly each z starts** (its evidence at the start, one value per direction) is already in z.
- **At birth** the five starts are unequal. Equal starts would be a still point: five identical candidates get identical slopes and never part.
- **In living** only the states and his five z change. Her own z_j keep their start.
- **From one recording to the next** a person's w_j and z_j go on, and s starts anew.

*Her own candidate.* She is one of the five, j°. Her table keeps a doubt about it, because he too meets a face he does not know. If j° is drawn once from the starting shares, her place still has exactly the law of her table: the proof of FG6 §3.2 holds with j° as one more part, and her z_j never move. How j° is really set is open, and I decide nothing about it.

## 3. What can be shown by hand

**Setting.** One direction of showing. Two places, A and B, whose looks lie δ apart, B higher. His resting face b is spread with variance V₀ around the ordinary one. One independent look measures the level with variance r. He holds one place, and n looks have been seen. Let n₀ = r/V₀ be the looks needed to learn his face half, and **ν = n/n₀.** x is how far his true level lies above the middle between what A and B would show on an ordinary face.

### 3.1 Too sure, and by how much

*The truth.* The average look has spread V₀ + r/n around its centre. The log-odds of B against A are, on average over the noise,

> (δx/V₀) · **ν/(1 + ν).**

They stop growing. FH4's ceiling, ½δ²/V₀, is half the variance of this end value across people.

*Today.* The common b̂ follows the level with the right gain, 1/(n + n₀). While she is undecided, the leftover error is x·n₀/(n + n₀), and each look adds δ/r times that error. The sum is

> (δx/V₀) · **ln(1 + ν).** ∎

So the two agree at first sight and part later. The direction is right and the strength is wrong.

*Example,* δ = 1, r = 1, V₀ = ¼, x = ½:

| | after 4 looks | after a minute (32) | after an hour (1,900) |
|---|---|---|---|
| truth, log-odds | 1.0 | 1.8 | 2.0 |
| today | 1.4 | 4.4 | **12** |

After an hour the truth allows seven to one. Today's operation says two hundred thousand to one, about a man who has not once changed his face.

**It is worse once she leans.** Let m be her lean towards B, with b̂ settled. She now expects the middle at δm/2 above b̂, so b̂ sits that much too low. Every further look then speaks for B by δ²m/(2r), *whatever level he shows*. If places are left at rate λ, and looks come at rate ρ, half the log-odds grow from a small lean when

> **δ²ρ/(4r) > 2λ,** and they stop at m² = 1 − 8λr/(δ²ρ). ∎

This is FG6's threshold again, with the resting face as the second slow pool. The table cured that fault between parts and left it between a part and z. *Example,* the same δ and r, half a look a second: every place that lasts longer than about 16 seconds hardens. At 50 seconds the end is about ten to one, where the truth may be even. *First impressions confirm themselves, because the face is explained by the opinion.*

(The limit of m holds for a b̂ that has caught up. Since its gain falls with n, the way there is slower than exponential.)

### 3.2 Why D cannot do it with one resting face

**Widening D by the doubt.** The variance of a forecast becomes r + V₀/(1 + ν) = r·(1 + 1/(n + n₀)). So each look counts less by at most the factor 1 + 1/n₀. *Example,* n₀ = 4: a fifth less at the first look, 3 % less after a minute. The error is not that single looks are noisy. All looks share *one* error, and a wider curve treats it as new each time. ∎

**Shrinking the difference between places.** The exact forecast of two places held since the meeting differs by δ/(1 + ν), since each would have its own idea of his face. One could write this into D. But then:

> **Claim.** Let D read the place, the last look, and one resting face with its doubt, in any way at all. If it is honest about *which*, it is deaf to *change*.
> *Proof.* He has held one place for long, and the evidence between A and B has ceased. So the rows of A and B foretell the same looks. Now the level rises by δ. With only these two places this means: he was at A, his face is the higher one, and he is now at B. But equal rows weigh every look equally, also this one. The table learns nothing. ∎

With the shrunken difference a real move is heard at 1/(1 + ν)² of its strength: *example,* one part in 81 after a minute. CCFH1 saw the point in words: a quiet face cannot tell *what*, but it can tell *that it changed*. A single resting face cannot give both.

### 3.3 Why not a resting face for each arrangement

This is the known way (a bell curve per arrangement, mixed at every move). It costs no learned number, and I expected to propose it. It fails at the same point.

When he goes from A to B, he takes his face along. But row B already holds the face he would have *if he had been at B all along*. A row has one face, so the two are averaged. In one window only a share of about λΔt arrives, *example* 0.2 %. So row B goes on expecting the old level, and so does row A. The rise by δ is foreseen by nobody. ∎ (Wider curves per row soften this and do not remove it.)

> **Reason.** Whatever is kept *per arrangement* is mixed whenever the arrangement changes. His face does not change then. **So the doubt about it must hang on something that never moves.**

> **Claim.** If his b, l and g are one of finitely many fixed triples, then the lines of §1, with z_j held at them, give the exact law of everything: who he is, where he is, and what he will show, given all that was shown.
> *Proof.* j is a part with speed zero. FG6 §3.2 holds for any parts and any D. ∎

So the answer to the row's question is: *yes, D can use the doubt without a resting face for each arrangement, and it should.*

### 3.4 What the candidates do

Take candidate 1, "low today, brighter by nature" (at A, high face), and candidate 2, "as always" (at B, low face).

**While he stays, their odds stop where they should.** Suppose the places inside each are clear. Candidate j starts with a face that is off by e_j and with variance V₁ around it. Its error at look t is e_j·n₁/(n₁ + t), with n₁ = r/V₁. So it loses

> Σ e_j²n₁²/(2r(n₁ + t)²) → e_j²n₁/(2r) = **e_j²/(2V₁)** for large n₁. ∎

This is a constant, however long he stays, and it is what an ordinary bell curve of width V₁ would charge for a face so unusual. D needs no widening for this. *The evidence that z already keeps does the work, once rival opinions no longer have to share one face.*

**When he moves, both hear it fully.** Inside each candidate the places keep their whole distance δ. Candidate 1 says "from A to B". Candidate 2 has no place above B. It must call the look an accident and loses ½δ²/r at every look until its face has followed. With further places above B it is not refuted at once, and the odds change only by how likely each one's move was. This is FG6 §3.5: one change needs a name, and a second, different change tests the name.

**The same table holds the other two confusions,** at no further cost:
- *quiet by nature and much moved,* or *lively and little moved* (l);
- *easily moved by her,* or *struck by something else* (g). This is only as good as L, which cannot say "something else" (FI2's subject).

**People who differ, people who change.** CCFH1 asks of each sign whether a mixture of people would show it. Here the mixture is in the table: j is *who differs* and s is *what changes*. Both are weighed by the same looks. Within one recording, a place that is never left and a candidate are the same thing. **Only a second recording parts them,** since j goes on and s starts anew. For this the unknown order does not matter: what never moves multiplies up in any order (FH6 §2).

### 3.5 What getting to know someone looks like

1. **First looks.** The truth and today's operation agree. She sees a face and takes it, within its ordinary spread, as half mood and half person.
2. **He goes on as he is.** She learns nothing more about *which*. Today's operation becomes sure here.
3. **He changes for the first time.** Candidates that have no place for the new look lose. Suppose a share Δw passes from candidate 2 to candidate 1. Then her idea of his resting face moves by Δw·δ and his mood moves by the same amount the other way, **in one moment and without any learning rate.** Today b̂ would move by 1/(n + n₀) per look: slower, the longer she has known him. *"He was not cool at all. That is just his face."*
4. **Further meetings.** In each he may hold another place. If the held places spread the level by variance S, N meetings leave V₀ in the ratio 1/(1 + N·V₀/S) (rough: independent places, one level per meeting). Five meetings of five minutes tell more than one of an hour.
5. **Someone well known.** One candidate holds nearly all the share. Then the same stillness says at once what it could not say before.

What she has lived through is not undone. When an opinion turns, her rates read the new one from then on. Until it turns, her rates average over the candidates, last, as for every guess. So she is moved by a stranger's faint sign less than by a friend's. No line says so, and it is not caution: she is simply less sure what the sign means.

### 3.6 When the resting face itself drifts

Tiredness, light, a turned chair. Let b wander with variance q per second, and let looks measure the level with noise r_c = r/ρ per second.

- **She never knows his face better than √(q·r_c),** and her idea of it follows him at rate k = √(q/r_c).
- **A change of place by δ is then heard for about 1/k seconds and no longer.** The unexpected part of the look fades as e^{−kt}. All it can ever tell is ½δ²/r_c·∫e^{−2kt}dt, which is

> **δ²/(4√(q·r_c)) nat,** and then nothing more. ∎

- **A change that takes a time T much longer than 1/k** tells only δ²/(2qT), less by the factor 2/(kT). It is heard as a new face and not as a new state.

*Example.* δ = 1, r_c = 1.9, and a face that wanders by 0.3 in four minutes. A sudden change tells up to 9 nats, so it is plain. It is visible as a difference for about 70 seconds.

**What is left is therefore the table.** After that minute the look no longer shows the changed state. She still *holds* it, by its own rates and by what the other parts say. A quick turn is remembered, and a slow slide goes unnoticed. This may be true of people too.

**I leave the drift out of the lines.** In the form, each candidate's face stands still, and its gain falls as 1/n. A wandering face will therefore be booked as slow places, or as a change of candidate. Eight numbers q would free this. But then training could book *every* slow thing as drift, more cheaply than as a place, and little would be held. *The sign to wait for:* in a trained operation, what is left over after places and candidates still goes together over minutes. The price for living is real: after months her idea of his face hardly moves any more. The recordings, a few minutes each, cannot teach how fast it should. It belongs with the other questions about long time.

## 4. Training data and objective

**Data.** Seamless Interaction, single recordings, both people every 100 ms, never joined in time. Other recordings of the same person set w_j and z_j, in random order. In some questions both are held at their start, so that the model meets strangers.

**Objective.** CCFB2's equation in CCFD2's chained form, unchanged:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(s_t;x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

(Here j numbers the scored pieces, as in the earlier files.) Nothing rewards being unsure.

**What pays, and when**

| What | Pay |
|---|---|
| a level that is held | **nothing.** Both opinions foretell the same look |
| the usual faces of the crowd | from birth, but little: if resting faces form one cloud, one start is as good as five |
| the first plain change | *example:* the right candidate foretells the change three times better than the wrong one. Being ten to one sure of an even matter then costs 0.10 nat more than being honest. One such moment in every fourth of 43,000 recordings gives about 1,000 nats, for 100 numbers |
| the start of another recording | the candidates foretell different usual faces; one b̂ foretells the wrong one or the middle. No figure |

*By tool 2 it pays, though not richly.* The example assumes that places are plain and that their rates differ threefold. It is paid only after places show, so it comes after steps 1 to 3 of CCFH2's order. Its first use is the opening of a second recording.

**Is it paid by the square or the fourth power?** Which face someone has must be inferred. But the inference uses plain looks and not faint effects, and unequal starts give it a slope at once. In faint directions it is worth nothing, and does no harm.

**Beyond a portrait and a slow graded state.** A portrait has one face for him. A slow graded state has one level. Neither can say "either his face or his mood", and be right about both when he moves.

**What training would rather do with a candidate.** Three rivals:
1. *Cameras and faces.* Sitting positions and tracking errors differ between recordings of one person. The candidates may sort these.
2. *Actors.* The improvised part has roles, and one actor is several people in turn.
3. *Kinds of talker.* g and l may take the candidates for pace and liveliness. That is the same idea, put to another use.

None of these takes one of the twenty places, and that is the advantage over a slow part that never moves.

**A real absence, in one sentence:** the form says that who he is stands still while he is away, and nothing in the recordings teaches whether that is right.

**Removal (Principle 5).** *Keep one candidate:* on the first evening she becomes as sure of his state as she is of an old friend's, and a first impression no longer turns over when he first changes; it is worn away slowly.

## 5. What could no training result ever show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that she doubts whether it is his face or his mood | **freed here** |
| more than five opinions about who he is | **size,** and the main weakness (§6) |
| that a person's resting face, loudness or pace changes while they talk | **law;** only by z's shrinking gain. Eight numbers q would free the face |
| that he differs from all candidates in how his parts hold each other | **law** (FH6's firmness; j would be its natural home) |
| that she avoids or seeks someone *because* she does not know him | **law:** doubt acts only through averages |
| that she looks more closely at a stranger | the same |

## 6. How it differs, and the doubt

- **Attention** over the whole past can form both opinions, but has no part that says which of its two answers is the same across meetings.
- **A state-space model** with a linear read keeps face and mood as two amounts with a correlation. That is right for faint signs. It cannot say "one or the other", and a jump does not decide anything.
- **Memory networks** could store faces. Here a candidate is not looked up. It is weighed by how well it foretold.
- **FG6** cured the split between parts. This is the same cure for the last thing outside the table. **FH6** already had a place that never moves, and a proof that its order does not matter. New here is that such a place carries its own z.

**Relatives, plainly.** Running one filter for each possible value of a fixed unknown, and weighing them, is *multiple model adaptive estimation* (Magill 1965). The rejected way of §3.3 is close to the *interacting multiple model* filter (Blom and Bar-Shalom 1988), made for modes that switch. Mixtures of kinds of people with a hidden Markov chain are common in statistics. In psychology, Said, Sebe and Todorov (2009) report that neutral faces which slightly resemble an expression are judged accordingly. That is §3.1's x. **What may be new,** in small steps: ln(1 + ν) against ν/(1 + ν); the self-confirming threshold; and the two proofs that neither a wider D nor a face per arrangement will do. I found nothing that joins these for faces, in three searches, which is weak evidence.

**The main doubt: five candidates may all settle on one opinion.** Inside a candidate §3.1 still holds. Each hardens to the reading nearest its start. If all starts fall on one side, she is as falsely sure as before. The cure thus holds *as far as the learned starts straddle the rival opinions,* in eight directions, for this man. I have not shown that they will, and nothing in the objective asks for it directly. *Repair in reserve:* starts drawn from a learned spread, one set per acquaintance. That restores the exact answer with many candidates, but adds a draw.

**Is it needed?** If he is often plain and changes often, one b̂ is enough, since the thresholds of §3.1 are not reached for places left within some 15 seconds. The candidates matter for lasting places, for first meetings, and for quiet people. These are the ones a relationship is made of, and the recordings hold least of them.

**Verdict.** It changes the operation by one index and no assignment. If the round finds 3,125 shares too many for an unproven gain, the finding to keep is §3.1 with §3.2: *no change inside D will cure this, so until j is there, she should not be called honest about someone new.*

**Open**
1. How many candidates suffice when many directions move together.
2. §3.1 is shown for one direction and two places, equal strengths, faint lean. The scatter along P changes r and not the form of the result.
3. Whether firmness and pace should sit on j. That would make one index the home of all lasting differences between people. It bears on FI3, which I have not seen.
4. Loudness in doubt: §3.4 covers it by candidates, but I have not worked out its ceiling.

## Sources and what was read

**In the repository, in full:** the common instructions, problem-core-operation.md (the last three decisions), the FI brief, Report 159, FH1, FH4, FG6 and the three critiques of round FH. **In part:** brief.md (Goal, Principles, part of the foundations section), FH6 (to §3.2), CCFB2 §1.3, extracts of CCFD2, CCFE2 and CCFG2, seamless-interaction.md (search hits). **Not read:** other earlier designs, except through critics; the other files of this round. A word search of rounds D to F for several candidates of a person was made, and its hits were not followed up.

**On the web, search extracts only, no paper opened:** [lecture chapter on multiple models](https://webee.technion.ac.il/people/shimkin/Estimation09/ch9_multimodel.pdf) and [an overview of the interacting multiple model filter](https://filelist.tudelft.nl/LR/Organisatie/Afdelingen/Department_of_Control_and_Operations/ATO/News/IEEE_AESM_IMM%20%283%29.pdf), for Magill and for Blom and Bar-Shalom; [Said, Sebe and Todorov 2009](https://pubmed.ncbi.nlm.nih.gov/19348537/). A search for studies on how knowing someone's usual face changes the reading of their expressions found none. **From memory:** the steady gain of a filter for a wandering level (§3.6), and mixed hidden Markov models.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
