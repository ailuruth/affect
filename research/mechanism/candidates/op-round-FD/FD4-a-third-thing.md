# FD4: a third thing

Designer FD4, round FD, 2026-12-22. New fields: common ground in conversation, and traces left in a shared place.

**The idea.** Between two people there is one table that belongs to neither. It says **what a look, given by one of them, does to the other.** Each time one gives a sign and the other answers, the table is corrected by the part of the answer that nothing had foretold. Both people are then moved through the same table. So what a sign has come to mean when he gives it can already hold when she gives it.

**The answers to my row, first.**
- *What can it hold that two rows and numbers for the pair cannot?* **As information, nothing** (§3.1). Two copies, one per person, would do the same. What it adds is that the two copies are one. That makes a single new ability possible: **what is learned in one direction is known in the other, as far as training finds that this is true of people** (§3.2).
- *Can a sign come to mean something special to these two?* Yes, by use alone, and it keeps that meaning while unused (§3.3). Whether the recordings contain enough of this to pay for it is my main doubt (§4).
- *Not expected:* it gives her own half a teacher, which CCFC3 found missing in all of round FC (§3.4). This rests on the reading of one rule, which I leave open.

## 1. The operation

r is a person, r̄ the other. The movement of the rows is FC2's. The place G and its reading are new.

$$
\textbf{(1) sign and rates}\quad q^r\leftarrow e^{-\beta\Delta t}\odot q^r+\Delta t\,K(\xi^{\bar r},\eta^{\bar r}),\qquad \Lambda^r[k,i]=\exp\big(L_{ki}\cdot\chi^r\big),\ \ \chi^r=\big(1,\omega^r,\xi^r,\xi^{\bar r},c^r,c^{\bar r},\,G\,q^r\big)
$$

$$
\textbf{(2) state}\quad c^r\leftarrow\mathrm{softmax}\Big(\log\big(c^r e^{\sigma^r\Delta t\,\Lambda^r}\big)+\Delta t\,E\,[\xi^r;\xi^{\bar r}]\Big)
$$

$$
\textbf{(3) place and read}\quad G\leftarrow G+v^{\circ}v^{\bullet}\Delta t\sum_{r}\big(S\,e^r+S'G\,q^r\big)\,q^{r\top},\quad e^r=\xi^r-V[c^r;\eta^r],\qquad p(Y^r)=D(c^r,\eta^r)
$$

Line (3) uses e, q and c from the step before the new look is weighed in: a sign is credited only with what comes after it. The diagonal of Λ makes each row sum to zero.

**Seven assignments:** q, χ, Λ, c, e, G, read. By CCFC3's stricter rule the diagonal is an eighth. That is two more than FC2 by the same count.

**In words.** q^r is the sign that r has just been given, fading over a few seconds. Gq^r is what such signs have come to do between these two. It enters the rates at which r changes, as one more thing that moves r. When r's next look departs from what r's state foretold, the departure is written into G under the sign that came before it. Both directions are written into one G and read from one G.

**The three marks.** They are kept per person.

| | ξ | σ (does the row's clock run?) | v (is the place written?) |
|---|---|---|---|
| r is seen | r's look | 1 | 1 |
| r is hidden | 0 | 1 | 0 |
| r is absent | 0 | σ_a, untrained | 0 |

The place is written only while both are seen, because half of an exchange says nothing about what a sign does. It is still *read* while one is hidden. When he is away there is no sign from him, and G stands exactly. Her own row may stay *seen*.

**What the numbers mean.** A share in c says *how sure*. A number in G says *how much* a sign does. G does not say how sure that number is.

## 2. What is learned

- **State.** c: for each person four pools of five shares. q: 16 numbers per person, short-lived. **G: 8 × 16, one table for the pair**, kept for good.
- **Input.** ξ^r: 32 numbers for r's last 0.8 s of face, head and voice. η^r: who r is, from r's recordings *with other partners* (§4). ω^r: the mark.
- **Shared by everyone:**
  - K, a small network from a look and its giver to 16 numbers: which looks count as the same sign.
  - β, 16 fading speeds, spread at birth from half a second to some ten seconds.
  - L, FC2's table of change, with eight more inputs for Gq.
  - E, what a look tells. V, what a state looks like. D, the read.
  - S (8 × 32) and S′ (8 × 8): how a surprise is written, and how much old meaning is given up with each use.
  - **G₀, the starting table:** what signs do between people in general.
- **At birth** S = S′ = 0, so every pair is the average pair. G₀ and L's columns for Gq start small and unequal, not at zero. Then S has a first-order gradient from the first step, and nothing starts dead.

## 3. What can be shown by hand

For §3.2 to §3.4 I use a **simplified reading**: near a given state, the look that follows a sign is foretold as (what the state gives) + HGq, with H a fixed matrix. The true road from Gq to a look goes through Λ and c, so these are first-order statements.

### 3.1 As information, the third thing adds nothing

**Claim.** Give each person a private copy of G, started alike and written by line (3). Every forecast is then the same as with one G.

*Proof.* Everything line (3) uses is common to both copies: both looks, both rows, both signs. Copies that start equal stay equal. ∎

So "belongs to neither" is not a new *kind* of memory. FC1's pair numbers, FC4's two tables and this place are all functions of the same shared past. A large enough gated network could imitate each. What differs is what is tied to what, and therefore what must be experienced before it is known.

It also says what G is in her: *her* picture of the common ground. He has his own, which she never sees.

### 3.2 What the tie buys: a sign that works both ways

**Claim.** After one use of a sign with key q and surprise e, the effect of any later sign with key q′, *given by either person*, has changed by S e (q·q′), if S′ = 0. *Proof.* Line (3) adds S e qᵀ to G. Multiply by q′. ∎

So everything turns on one number, q·q′. K reads both the look and its giver, and so decides how much his look and the same look from her are one sign:
- **q·q′ = |q|²:** fully shared. The meaning belongs to the pair.
- **q·q′ = 0:** two separate tables, one per direction, *as a special case inside the one place*.

**When is sharing right?** Let a sign's special effect in one direction vary between pairs with variance τ², and let the effects in the two directions have correlation ϱ across pairs. Suppose one direction was seen n times, each time with noise R. For the direction *never seen*, the uncertainty falls by

> ϱ²τ² · nτ²/(nτ² + R).

*Proof.* The best guess for the seen direction shrinks its average ȳ by τ²/(τ² + R/n). The guess for the other is ϱ times that. The variance removed is ϱ²τ⁴/(τ² + R/n). ∎

And keys of equal length with q·q′ = ϱ|q|² express exactly this: a table whose entries vary independently between pairs gives effects Gq and Gq′ with correlation ϱ. So **ϱ is learned as the angle between two keys.** If ϱ = 0, training will pull the keys apart, and the answer is that people have no third thing of this kind. That is a result the design can deliver.

This is the property that conventions are said to have. In the studies of language, learning to use towards another what was used towards oneself is called *role reversal*. Carpenter, Tomasello and Striano (2005) found forms of it at 12 and 18 months, related to language at 18 months.

### 3.3 Special by use, and kept while unused

**1. Meaning can turn round.** The place enters Λ through L_ki·Gq. If use turns Gq into its negative, the same look now favours the opposite change. FC2's rows do this only in a narrower way:

> log(Λ[k,i]/Λ[k,i′]) = (L_ki − L_ki′)·χ is a sum with one term for the look and one for the rows.

So in one step, *another pool can add a leaning of its own, but it can never change what the look itself contributes to the choice between i and i′.* Only the quantity k being held can. Over several steps, a pool can be spent on it: two meanings times "just given or not" takes four of five quantities. Four pools would then hold at most four such signs, and hold nothing else. The product Gq removes this price.

FC1's pair numbers are such a product too: P(a ⊙ Qᵀ…). With eight numbers a pair can strengthen, weaken or flip eight fixed links from sign to effect. To link any of n signs to any of n effects it needs n² links, and is then a table like G. **So here G is FC1's idea with room to bind, not a different idea.**

**2. An unused sign keeps its meaning exactly.** If a stretch of living uses only keys orthogonal to q′, then Gq′ does not change. *Proof.* Every write ends in qᵀ, and qᵀq′ = 0. ∎ In FC1, one shared weight z₉ grows with all company, so a link that gets no evidence is thinned out by evenings spent on other things. Here a meaning is changed *by being used differently*, never by time together. This is the main thing I take from traces in a place: the trace waits.

**3. Learning stops by itself.** With S′ = 0 and steady use of q, the error left after a use is (I − ΔtHS|q|²) times the error before, up to noise. It shrinks if the eigenvalues of ΔtHS|q|² lie within 1 of 1. The writing ends when the sign's effect is foretold.

**4. It can fail to stop, and S′ is why it need not.** If an answer is stronger than any state can show, e never vanishes, and with S′ = 0 the table grows without end. With S′ = −sI, one use gives Gq ← (1 − sΔt|q|²)Gq + ΔtSe|q|². That stays bounded for bounded e and 0 < sΔt|q|² < 2, and an unused sign still loses nothing. Whether old meaning is given up with use is left to training.

### 3.4 Her own half gets a teacher

CCFC3's point S1: in life, her row foretells acts she makes herself. Her surprise is then only her own chance. A lasting number that says how *she* is moved wanders by luck and learns nothing.

**Here, on average over her own chance, the place changes only through *his* answers. Yet it changes how *she* is moved.** Let q be her sign and M★q its true effect on him. One use changes the table on average by S H(M★ − G)q qᵀ. When he later gives the like sign q′, its effect on her has changed by S H(M★ − G)q (q·q′). This is not zero unless the keys are orthogonal or the meaning is already right.

*In words:* she comes to be moved by a look of his as she has found him to be moved by the same look of hers. Nobody tells her how to feel about it. This is Principle 3 run the other way: she reads him through herself, and here becomes a little like what she reads. How far this goes was learned from people, as ϱ.

Three limits:
- It reaches only signs that both use. How she is moved by what only he does still has no teacher.
- It gives her nothing at stake. That belongs to Principle 6 and waits.
- **It touches a rule.** "The forecast never trains her own acts through his response." No act of hers is chosen, scored or strengthened for what he shows. His drawing back is written exactly as his warmth is. No shared weight moves. But his responses do change a lasting number that then changes how she acts. *On a strict reading the rule forbids this,* and in living the keys would have to be kept apart by person. Then this section falls and §3.2 serves only the reading of him. I leave it to the critics and the operator, and hold only that the effect must not pass unnoticed.

## 4. Training data and objective

**Data.** Seamless Interaction, train split, 100 ms windows of both people. The place needs more than one recording, and the order of a session's recordings was not released. So: the pair's *other* recordings are run first, in a random order drawn anew each time, with rows started fresh and only G carried over. Then the scored recording is run. A random order can teach only what holds in any order: that these two have used signs before, never when. Order and consequence are learned inside a recording alone.

**Objective.** CCFB2's one equation, unchanged, mostly with one person hidden, the next moment among the questions asked, and the read not told how much time has passed. One condition matters here:

> **η must come from the person's recordings with *other* partners,** plus other people on the same prompt.

If η held this pair's other recordings, it would already contain most of what G could earn. Where a person has only one partner, "how he is" and "how these two are" cannot be told apart. Such cases may train the rows and the read, but not S, S′ or K. The data notes say that naturalistic participants meet up to ten partners. I did not find there how many people have at least two.

**Why training would reach it**
- *His signs while she is hidden.* Her row is then moved only by what he shows, partly through Gq. The forecast pays for the right effect of his signs *on her in particular*. A portrait of either cannot know it. A frozen or slow state cannot either, since the same look must do different things in different pairs.
- *Both ways.* Who is hidden is drawn at random. So the table written by her signs and his answers is often scored on his signs and her answers. This trains ϱ directly.
- *The gradient does not fade over time.* With S′ = 0, G is a plain sum. Any earlier use reaches any later forecast in one step, however long ago it was. With S′ it fades with use only.
- *The order of learning:* E, V and D first, then G₀ (what signs do between people in general), then S and K.

**What it would earn.** *Example:* a sign whose special effect has 5 % of the noise variance (τ²/R = 0.05), seen 20 times. The leftover variance halves, from 0.05 to 0.025. Each further use then gains ½ ln(1.05/1.025) ≈ 0.012 nats. For the unseen direction with ϱ = ½ it is about 0.003. **This is small.** It has to be earned by common signs, such as how a laugh or a pause is taken, not by rare private ones.

**The main doubt.** Most sessions are strangers who follow prompts and spend well under an hour together. They may make few meanings of their own. Friends and couples come with meanings already made, which the operation can only find again from use. The literature on couples' private signs says such things exist (one catalogue includes a tug at the earlobe for "I love you"). It does not say that they show within minutes on camera.

**Simpler solutions training might prefer**
1. *S = 0.* Every pair is the average pair. Nothing special is learned, and the operation is FC2 with a product inside. A finding.
2. *A mood of the pair.* K gives every look nearly the same key, and G holds one push: how things go between these two today. That too belongs to neither, but it is not meaning, and FC1 has it with fewer numbers. It can be told by whether Gq differs between signs.
3. *A scene in disguise.* Something in the scene changes her while he happens to smile, and the smile is credited. Other people on the same prompt remove part of it. Cause is never shown by these recordings.

**A real absence:** the recordings teach nothing about it, so the form leaves G exactly as it was, while her row goes by the untrained σ_a (the operator's `own.time`).

## 5. What could no training result ever show, because this forbids it?

- **That a shared meaning wears off with time apart.** Form. It changes by use only.
- **That his understanding and hers differ.** Partly free: with keys that tell the giver, "what my look does to him" and "what his does to me" may differ. But that *she and he hold different pictures of the same entry* cannot be written. A misunderstanding shows only as surprise.
- **A sign nobody else uses at all.** K is shared and never changes in living. A look can gain a new *effect*, but two looks that K does not tell apart will never be two signs. At most 16 signs can be fully independent. With more, writing one disturbs others.
- **A meaning that grows firm.** The step size is the same in the hundredth year. The table follows recent use, with a share of noise that never vanishes. FC4's matrix of evidence would mend this for one more assignment.
- **One use that settles it.** Bounded by S. This is FD3's subject.
- **A sign answered much later.** Credit reaches only as far as the slowest β, some seconds.
- **What a look says about its giver, for these two only.** G holds what a sign does to the receiver. Its telling, E, is the same for all. One could let G speak in line (2) as well. I left it out to keep one idea.

Free, and to be found: which looks count, which way each sign works, whether meaning is mutual, whether old meaning is given up. Nothing is named, and nothing rewards an expression.

## 6. How it differs

- **Attention.** Linear attention *is* a table written by outer products and read by a key (Schlag, Irie and Schmidhuber 2021), and correcting it by its error is their delta rule. **So the write itself is known.** What differs: the value is the *other person's unforeseen answer*, the key is what the first person did, and one table serves both directions. Attention over the whole past could compute the same if it learned to pair each sign with its answer.
- **State-space models.** Their input-to-state map is the same for all sequences, or chosen by the present input. Here it is rewritten by what happened between two people. The usual ones, whose table is not itself a state, cannot do this.
- **Memory networks.** Slots with addresses are written by one controller for itself. Here there are no slots, and the key is an act by one person that the other has answered.
- **FC4, the nearest earlier design.** It has a table per person, with the partner's *row* as key and the unexplained look as value. Mine is close to FC4 with (a) the partner's *signs* as key, with a short memory, so that an answer meets its sign; (b) the two tables made one by a learned angle; (c) no matrix of evidence. **(b) is the only part that is new in kind.** What FC4 has and this lacks: a weight of evidence, and a portrait.
- **FC1.** See §3.3. Its two sets of numbers have no road from one to the other but ψ, which sees both rows and could learn a little of the transfer.
- **DialogueRNN** has a state per speaker and a global state for the conversation. That is a third thing, but an ordinary recurrent state and not a table of what signs do, and it is trained to recognise emotion labels, which we may not use.
- **Stigmergic memory** (Galatolo, Cimino and Vaglini 2019) uses deposits and removals as the memory of one network, for classifying. The word "third place" is shared, the operation is not.
- **CHAI** (Hawkins and others) is the nearest in meaning: conventions special to a partner form quickly inside a dyad, over slower expectations about people in general. G and G₀ are the same two layers. CHAI is a Bayesian account of words for things, and not a trained operation on faces.
- **NeLLCom-X** shares word representations between an agent's speaking and listening, and still finds self-play necessary to keep the two aligned. It warns that a tie alone may not be enough. Here the angle ϱ is trained directly on both directions.

I found no earlier use of one error-written table for both directions of a pair with a learned degree of sharing. My search was short.

**Verdict.** The third thing is worth having only if ϱ is clearly above zero and pairs differ in what their signs do. Then it is a cheap change to any join that already holds a table for the pair: *write both directions into one table, and let the key say who gave the sign.* That sentence can be taken over without the rest, into FD5's movement or FD6's. If ϱ is near zero, nothing here goes beyond FC1 and FC4.

## 7. Open

1. Does role reversal hold for looks as it does for words? A smile may be taken differently by the two people because they *are* different. η in the key allows this. How much is then left?
2. Stability of rows and place together. G changes the rates, the rates change the answers, and in living her answers are written too. I showed only the simplified reading.
3. In living, the writes from her own answers carry only chance. They cost noise in a table that he also teaches. Whether they should be written at all is open.

## Sources

Only as abstracts, abstract summaries or search extracts: [Hawkins and others 2021, *From partners to populations*](https://arxiv.org/abs/2104.05857); [Carpenter, Tomasello and Striano 2005](https://research-portal.st-andrews.ac.uk/en/publications/role-reversal-imitation-and-language-in-typically-developing-infa/); [Schlag, Irie and Schmidhuber 2021](https://arxiv.org/abs/2102.11174); [Galatolo, Cimino and Vaglini 2019](https://arxiv.org/abs/1903.01341); [NeLLCom-X 2024](https://arxiv.org/abs/2407.13999); [Sage encyclopedia entry on personal idioms, reporting Hopper, Knapp and Scott 1981](https://sk.sagepub.com/ency/edvol/embed/humanrelationships/chpt/personal-idioms). DialogueRNN (Majumder and others 2019) only as described by another paper. From memory: Clark and Brennan on grounding; Lewis on convention; the shrinkage formula in §3.2.

**Read in the repository.** In full: the common instructions, the FD brief, the operator decisions, Report 154, FC2 and the three FC critiques. In part: brief.md (Goal, Principles and most of the foundations section), FB1 (sections 1 and 2 and part of 3), CCFB2 (section 1 and part of 2), FC1 and FC4 (about the first third of each), search hits in seamless-interaction.md, and the opening of AM3, an earlier "common ground" design of a very different kind (hand-built acts of repair and grounding). Not read: the other FD files, FC3, FC5 and FC6.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
