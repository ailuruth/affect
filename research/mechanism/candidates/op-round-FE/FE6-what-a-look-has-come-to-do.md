# FE6: what a look has come to do

Designer FE6, round FE, 2026-12-22. Builds on FD4 and FD5, within the rule as CCFD3 states it: *his response may change what she takes him to be, not the law by which she is moved.*

**The idea.** She keeps one table about him. It has two halves: **what his looks say**, and **what her looks do to him.** Both are corrected by the same thing, the part of his later behaviour that nothing had foretold. The first half also feeds the second: her look is read in *his own* dictionary, as if he had made it.

**The answers to my row**
- *Can the telling of a sign become special to a pair?* Yes, but only one of four private tellings is of any use in living: **what his own look says about him** (§3.1).
- *Is it more than FD5's eight numbers?* In kind, no. It is those numbers kept once per sign. What that buys is an exact promise about unused signs, and room to bind any sign to any effect (§3.2). For short acquaintances the pay is small (§3.3).
- *What can the two directions still share?* The law and the starting table, but nothing learned in living. **A different crossing is allowed and does nearly the same work: from what he *means* by a look to what that look *does to him*.** Both ends are about him (§3.4).
- *Not expected:* what is written in living is better evidence than what is written in the recordings. Her acts are drawn from her own state, so within limits her looks work like an experiment (§3.5).

## 1. The operation

r is a person, r̄ the other. Right-hand sides use the values from the step before. The table G^r has three blocks of columns: G₀ (one column), G_s (one per kind of look, as *made by* r) and G_g (one per kind of look, as *given to* r). q^r has the matching three parts (1, q_s, q_g). Its first entry is always 1.

$$
\textbf{(1)}\quad q^r_s\!,q^r_g\leftarrow e^{-\sigma\beta\Delta t}\odot(q^r_s,q^r_g)+\Delta t\,\big(s^rK(\xi^r),\,s^{\bar r}K(\xi^{\bar r})\big),\qquad \Lambda^r[k,i]=\exp\!\big(L_{ki}\cdot[\omega^r;\omega^{\bar r};c^r;c^{\bar r};\xi^{\bar r};\ G^r_0+G^r_g q^r_g;\ G^r_s q^r_g]\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r\,e^{\Delta t\,[\,\sigma(\Lambda^r-\mathrm{diag}(\Lambda^r\mathbf 1))+\mathrm{diag}(E[\xi^r;\,G^r_s q^r_s]\,+\,g^rF_{\omega^r}[\xi^{\bar r};\,G^r_g q^r_g])\,]}\Big),\qquad p(Y^r)=D(c^r,\eta^r)
$$

$$
\textbf{(3)}\quad (w,y)=\psi(\xi^r,c^r,c^{\bar r}),\qquad N^r\leftarrow N^r+v^r\Delta t\;w\,q^{r\top},\qquad G^r\leftarrow G^r+v^r\Delta t\;(w\odot y)\,q^{r\top}\oslash N^r
$$

⊘ divides entry by entry. ψ sees c from before the new look is weighed in, so it can compare what came with what was foretold.

**Seven assignments:** q, Λ, c, the read, (w, y), N, G. The diagonal is written out inside line (2). Counting w and y apart gives eight. FD4 has eight by the same count and FD5 seven.

**In words.** A look by either person leaves a trace of a few seconds in q. Traces of his own looks *tell* where he is, through G_s. Traces of the looks he was given *move* him, through G_g, and through G_s as well: what such a look would say if it came from him. When his next behaviour departs from what was held, the departure is written into the columns of the looks still in the air. Each entry has its own evidence in N, so a much-used entry moves little.

**The marks**

| | ω, one per person | ξ and s | σ | v^r |
|---|---|---|---|---|
| seen | *seen* | the look; 1 | 1 while the two are together | 1 while both are seen |
| hidden | *hidden* | 0; 0 | 1, still together | 0 |
| absent | *absent* | 0; 0 | untrained, for everyone, since they are apart (`own.time`) | 0 |

- s multiplies K, so whoever is not seen gives no sign (CCFD3's repair 2).
- g is FD5's mark: 1 in recordings, 0 for his row in living.
- **In living v is 0 for her row.** Her G stays at its start for life. Her own row is lived as one place, as in CCFD3's join: drawn, and told nothing.

**Meaning of the numbers.** A share in c says *how sure*. An entry of G says *how much* a look says or does. N says how well founded that entry is.

## 2. What is learned

- **State.** c: four pools of five shares per person. q: 16 traces per person. G and N: 8 × 17 each per person, that is, eight channels for one constant, eight kinds of look made, and eight kinds given.
- **Input.** ξ: 32 numbers for the last 0.8 s of face, head and voice. ω, and η (who the person is, for the read only).
- **Shared by all:** K, a small network from a look to eight numbers between 0 and 1 that can be *exactly* zero. β, eight fading speeds, from half a second to about ten seconds. L, E, F and D as in FD5. ψ, a small map to eight weights w ≥ 0 and eight readings y between −1 and 1.
- **The starting table G⁰ and starting evidence N⁰,** both learned: what looks say and do among people in general, and how much it takes to depart from that, entry by entry.
- **At birth** the weights of L, E and F on the channels are small and unequal, and so is G⁰. So G⁰, K and ψ get gradients from the first step.

r's own look is absent from the rates. This is CCFD1's repair: what a person shows tells about that person and does not change them. G_s enters only the diagonal when it is his own look, so the repair still holds.

## 3. What can be shown by hand

### 3.1 Of four private tellings, one is left

A look can tell about its maker or its receiver, and concern him or her. In living:

| Whose look | tells about | in living |
|---|---|---|
| hers | him | no news: she drew it from a state that already holds her guess (FD5's g) |
| his | her | not used: her row is at a place and is told nothing |
| hers | her | the same |
| **his** | **him** | **used, and learned from him alone** |

*The third and fourth columns of the table follow from rules already adopted.* So CCFD3's repair for FD4, "let Gq into line (2)", is worth making in one place: G_s. "When *he* goes quiet, he is content" then becomes learnable. This changes only what she takes him to be, so the rule allows it.

**Why F reads G_g all the same.** In recordings, her look does tell about him, because she saw him. If a pair's difference in that telling had no place, it would be booked as *changing* and spoil the numbers this design is about. F gives it a place in training, and g silences it in living. This does not *force* the two apart. FD5 showed that they part only where he was fairly sure. Hence ψ sees c and gives each channel its own weight: a channel that serves changing can take evidence mainly from moments when he was plain.

**Limit.** Personal telling needs an anchor. If *every* look of his meant the opposite of what it means in others, and what he did next were turned round to match, she would call his conditions by the wrong places and never notice. A private look is found only against looks, or courses of events, that are ordinary.

### 3.2 More than eight numbers?

**Claim.** With eight channels, FD5's pairs differ inside a space of at most 8 dimensions. Here, for received looks, they differ in 64. FD5 with one channel for each (look, effect) couple would be this table.

*Proof.* In FD5 a look ξ acts through L diag(a)Qᵀξ. This is linear in a, and a has eight entries. Here the map from traces to channels is any 8 × 8 matrix. In the other direction, let each FD5 channel read one trace and drive one effect. Then diag(a) runs through all entries. ∎

So the eight numbers are enough *exactly when people's differences lie in eight fixed directions.* If all looks work a bit more strongly on one person than on another, one number will do. The table is needed for "this look does more, that one less, and a third the reverse".

**Kept while unused.** *If neither of the two makes a look of kind j, the meaning and the evidence of j stay exactly as they are.* *Proof.* Every write to column j has the factor q_j, which has faded to nothing seconds after the last use and is not refilled, since K can be exactly zero. ∎ In FD5 this depends on ψ having learned to give no weight to a channel that is not in use. Here it is form. The constant column may move meanwhile: things between them can go better or worse without touching what a given look means.

**How far a meaning can travel.**

> |G − G⁰| ≤ ln(N/N⁰), entry by entry.

*Proof.* One write moves an entry by at most ΔN/N_new, since |y| ≤ 1. And 1 − 1/x ≤ ln x with x = N_new/N_old. Add up. ∎ This repairs two faults of FD4. Its table could grow without end, and its meanings never became firm. The learned start N⁰ now says how easily each meaning can become private. An evening that doubles the evidence can move an entry by at most ln 2 ≈ 0.69.

### 3.3 "Things go well" against "this look means something"

FD4 feared that a mood of the pair would pass for meaning. The constant column takes the mood. Does it take it cleanly?

Suppose at most one received look at a time, look j in a share π_j of moments and none in a share π₀. Let y be the remaining error plus chance, with equal weights. Let x₀ and x_j be the errors of the constant and of column j. The n-th step then shrinks them, on average, at speed 1/n times

> constant: x₀ + Σ π_j x_j,  column j: x₀ + x_j.

- **What tells looks apart** (x₀ = 0, Σπ_j x_j = 0): both lines give back exactly the same x. So it is learned at the full rate, 1/n, *undisturbed by the mood.*
- **What all looks have in common** (x₀ = 1, x_j = c): c = ±1/√(1−π₀), with speeds 1 ± √(1−π₀).

*Proof.* The constant's line gives 1 + (1−π₀)c = μ, a column's gives 1 + c = μc. So (μ−1)² = 1 − π₀. ∎

The slow one is the question "is it my looks in general, or is it he anyway?" With looks in the air half the time its speed is 0.29, so its error falls only like n^{−0.29}. It is answered by quiet moments, and only slowly. **So read a private meaning from the differences between columns, not from their common level.**

**What each earns.** Let a look's effect vary between people by a common part and a part of its own, each with 5 % of the noise variance. With 40 received looks spread over 8 kinds, a later use gains ½·s·ns/(1+ns):

| | n | nats per later use |
|---|---|---|
| the common part | 40 | ½·0.05·2/3 ≈ 0.017 |
| the look's own part | 5 | ½·0.05·0.25/1.25 = 0.005 |

Training will therefore find the common part first. Private meanings are learned late, and mostly from people who bring them along (CCFD2's point about friends and couples).

### 3.4 The crossing that the rule allows

FD4 wanted a look learned in one direction to be known in the other. In living only one crossing carried knowledge: from *his answers to her look* to *how she takes the same look from him*. CCFD3 showed that this breaks the rule.

There is another. She sees far more of his own looks than she gives him occasions to answer. The rates therefore also read **G_s q_g: what the look she has just given would say if it were his.**

**Claim.** Let what a look says when he makes it vary between people with variance τ², let what it does to him vary with variance τ², and let the two correlate by ϱ. After he has made it n times, with noise R each time, the doubt about its effect on him, *before she has ever given it to him,* is smaller by ϱ²τ²·nτ²/(nτ²+R).

*Proof.* FD4's shrinkage formula with the two quantities renamed. The best guess of the effect is ϱ times the best guess of the saying. This is linear in G_s, so a weight in L expresses it, and G⁰_g absorbs the constant. ∎

*Example:* τ²/R = 0.05, ϱ = ½ and forty looks of his remove ¼·⅔ ≈ 17 % of the variance. Four looks *given* to him remove 0.2/1.2, also 17 %. So forty looks seen are worth about four tried. That is modest, but it is there from the first evening and costs nothing.

- **Is it true of people?** Unknown. L's weights on this entry answer it. If they stay near zero, what a person means by a look says nothing about how that look moves them. They may also be negative.
- **It follows the rule.** His looks change G^•. G^• is read only in his row. Nothing in her row's law moves.
- **Its price.** The effect of her look j on him stands still only while *neither* of them uses it, as §3.2 says.
- **Principle 3.** That she understands him through the law she herself runs on stays as it was, since all weights are shared. New is only that this law asks for *his* dictionary.

**What else the two directions share:** which looks count as one kind (K), how a surprise is read (ψ), and where everyone starts (G⁰). These are learned from both sides of all recordings and stand still in living. **What is lost for good under the rule:** that they come to have signs which *work on her* because they came to work on him. A convention that both live by needs that. So this is not yet a common language. She knows his, and keeps her own. Whether living may change how she herself is moved is the question already recorded for the operator.

### 3.5 In living, her looks are an experiment

FD4 said of the recordings: "Cause is never shown." True there. She smiles because something funny happened, he warms to the same thing, and her smile is credited.

**Claim.** In living, compare two different looks of hers given from the same state of hers. A difference in how he goes on is caused by the look.

*Proof.* Her look is drawn from her state and chance alone, and that chance is independent of everything about him. So among moments with the same state, he and his circumstances are distributed alike under both looks. Only the look differs. ∎

This is FD5's argument for g, used the other way: the look tells nothing about him, *therefore* what follows it tells about the look. It is also the reasoning behind trials that randomise a small treatment many times in one person.

Three limits:
1. **ψ does not see her whole state.** It sees both rows, not the traces q. What her last looks were already doing can be credited to the next.
2. **Only differences between looks are causal.** The comparison is with what was foretold, and if the forecast is too cool, everything looks like a success. That error is common to all looks and goes into the common part of §3.3. The two results fit together: *what is learned cleanly is also what is causal.*
3. **Her words are outside.** Claude writes them. If a look tends to come with kind words, the look gets their credit.

And ψ was trained where cause and mere sequence are mixed. The rule for writing is learned there. Only the evidence it is fed in living is cleaner.

## 4. Training data and objective

**Data.** Seamless Interaction, train split, 100 ms windows of both people. Each person in turn is r. The pair's *other* recordings of the session are run first, in a random order drawn anew each time, with c and q started fresh and only G and N carried on. Then comes the scored recording. Since no order was released, this teaches only what holds in any order. The write is not exactly free of order, because the size of a surprise depends on what was known, so the random order matters.

**Objective.** CCFB2's one equation in CCFD2's chained form, with nothing added:

$$
\mathcal L=\mathbb E_{(r,t,H,E)}\Big[-\sum_j\log p\big(Y^r_{j}\mid \Phi(s_t;\,x_{\setminus H},\,Y^r_{<j})^r,\ \eta_E\big)\Big]
$$

A piece is scored, shown, and then the next is scored. In a good share of cases r is hidden for all pieces, so nothing of r is shown. The read is not told how much time has passed. η comes from r's recordings with *other* partners and from other people on the same prompt.

**What pays for each part**
- **G_s:** r makes a look, is then hidden, and is asked about. How long and which way to lean after that look differs between people. Every look of r's is a use, so this comes first. A portrait gives the average r, not what this look now says. A slow state knows that the look occurred, not that in r it means something else.
- **G_g:** r is hidden while the other gives looks. The best question is CCFD2's: r was plainly seen, is then hidden, and the other acts.
- **The crossing:** the same question, for looks that r has often made and seldom received. Its weights sit in L beside the others and have a gradient as soon as G_s means something.
- **N⁰:** how strongly to trust a pair's first evidence. Too little trust wastes the earlier recordings, too much learns noise.

Every use reaches every later forecast through a sum, so the gradient does not fade over a session. It is divided by N, as it should be.

**Simpler solutions training may prefer**
1. *Only the constant column:* how it goes between these two, or how responsive r is. §3.3 says that this comes first in any case.
2. *G_s as a habit of movement.* "When he smiles, he goes on smiling." This is a personal fact, and it is what the hidden seconds pay for at first. It counts as meaning only as far as the look foretells *other* behaviour later on.
3. *G = G⁰.* A session holds perhaps half an hour. If N⁰ comes out large, then nothing private can be learned in that time. This is a finding.

**What it cannot claim.** With one partner per person, "he is moved so by this look" and "he is moved so by this look *from her*" are the same data. The recordings can separate them only for people with several partners. In living she needs no separation: from her side, he is always he-with-her. So "special to these two" means *learned here, about him towards her*, and no more.

**A real absence, in one sentence.** Nothing here teaches it: no look is in the air, so the form leaves G and N exactly as they were, and whether his row, hers and the last traces move at all is the untrained σ (`own.time`).

**Removal (Principle 5).** *G_g put back to its start:* his answers to her looks are foretold no better than a stranger's, while his own looks are read as well as before. *G_s put back:* the reverse, and also a loss for looks she has never given him. *Only the crossing cut:* only that last loss.

## 5. What could no training result ever show, because this forbids it?

- **That his answers change how she is moved.** The standing rule.
- **That meaning wears off with time apart.** Form.
- **That a late use counts more than an early one.** Forced, since no order was released. He may change, and an old, well-founded meaning then gives way slowly. This is the real price of N.
- **That a sign's meaning depends on where he is.** Partly free: the channels act on rates, and rates differ by what is held. But there is one G for all his conditions.
- **A new kind of look.** K never moves in living. Eight kinds is size. That two looks K cannot tell apart can never part is form.
- **That one's own look changes oneself.** CCFD1's repair, a law accepted so that telling and changing keep their meaning.
- **That a look works through a pause of minutes.** β reaches some seconds. The state must carry the rest.
- **That unlike looks teach each other.** Columns are separate. The only road is between the same look made and given.
- **That she gives a look *because of* what it does to him.** The table changes what she expects of him, and she lives from that. Nothing here chooses a look for its effect, and nothing may, short of needs.

Nothing is named. A look that chills him is written exactly as one that warms him.

## 6. How it differs

- **Attention.** Linear attention is a table written by outer products and read by keys, and Schlag, Irie and Schmidhuber correct it by its error. So the write is known. Here the value is *another person's unforeseen behaviour after the key*, and each entry carries its evidence. Attention over the whole stored past could imitate it. It could not promise that an unused meaning stands still, because its weights are shared out among everything stored.
- **State-space models.** Their map from input to state is common to all sequences or picked by the present input. Here it is rewritten by what came of earlier inputs.
- **Memory networks.** One could call the columns eight fixed slots. But no slot is searched for or overwritten, and what is stored is applied to a held state rather than returned.
- **Speaker adaptation in speech recognition** is the nearest relative of G_s and N⁰: a hidden Markov model for everybody is bent towards one speaker, starting from a prior that yields as data come in (MAP adaptation). **So personal telling is not new as such.** What differs is that the same table also holds how *another's* acts change the hidden course, and that the one half informs the other.
- **FD5:** its numbers for the pair, one set per look, with telling added. **FD4:** its trace and its table. Left out is one table for both people. Added are evidence, the constant column, private telling, and the crossing inside one person. **FC4** has a better account of evidence (a full matrix, which would remove the slow direction of §3.3) but keys on the partner's state, not on acts.

A few searches, one per topic, found no trained table for two people with evidence per entry, and none with the crossing of §3.4. This is weak evidence. An Emory thesis asks whether people build person-specific maps from a face to a feeling, and reports earlier work in which people foretold a friend's next feelings better than a stranger's. This is close to G_s. I found no study that tests the crossing directly.

## 7. For the join

Three things can be taken over separately, in this order of worth:
1. **Private telling for his own looks** (G_s): the best paid, and the only private telling that living uses.
2. **The pair's numbers kept per look, with evidence per entry** (G_g, N) in place of FD5's z. If FE1 has no room, keep z and the constant column, and lose private signs.
3. **The crossing:** one more entry in the list the rates read, once 1 and 2 are there.

**The main doubt** is unchanged from FD4: whether half an hour of prompted talk holds enough private meaning to train how it is written. §3.3 puts a look's own part at about a third of a small gain.

**Open.** (a) Stability of table and state together: G changes c, and c changes what counts as a surprise. §3.3 treats the error as read straight. (b) How cleanly ψ books telling and changing apart in training (§3.1). (c) Whether the traces, which make one look tell for several seconds, should be replaced by the present look for telling. I kept one device.

## Sources

**On the web, only search extracts or summaries, no paper opened:** [Schlag, Irie and Schmidhuber 2021](https://arxiv.org/pdf/2102.11174); [lecture notes on MAP and linear-regression speaker adaptation](https://www.inf.ed.ac.uk/teaching/courses/asr/2024-25/asr12-adapt.pdf); [work on micro-randomised trials](https://arxiv.org/html/2308.12260v3); [Emory thesis on person-specific emotion recognition](https://etd.library.emory.edu/downloads/8910jw01d?locale=en). The view of such trials as repeated randomisation within one person is from memory.

**In the repository, in full:** the common instructions, the FE brief, problem-core-operation.md, Report 155, FD4, FD5, CCFD1, CCFD2, CCFD3. **In part:** brief.md (Goal, Principles and most of the foundations section), CCFB2 (its section on the objective), FC1 and FC4 (openings), seamless-interaction.md (search hits on sessions and partners). **Not read:** FD1, FD2, FD3, FD6 and FC2 except through the critics.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
