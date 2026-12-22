# FF3: what only she knows

Designer FF3, round FF, 2026-12-22. Builds on FE1 §3.5, CCFE3 (T4 and its shorter form) and the operation of Report 156.

**Two questions, two answers**

1. **Is her place worth its length?** Not for anything a recording can score. Where her place changes what she does, it does so exactly by the amount the trained forecast is wrong about her (§3.1). So in the operation as it stands, her place is *either idle or untrained*. It earns its line for one reason only: **what she does must either be heard by the state or come from a place** (§3.4).
2. **Can not knowing how he is move her by itself?** Yes, and honestly. The change is small: *read the guess about him twice instead of once*. CCFE3 said this cannot be learned in the present form. That is not quite so. The present form can already hold it, disguised as an extra condition of his, but it has no pull at birth (§3.5, §3.6). Reading twice makes it learnable from the first step.

A finding on the way: **no recording contains a person who cannot see the other.** What *hidden* teaches is the life of someone who does see him (§3.7).

## 1. The operation

Changes against Report 156 are the last factor of (1), and Λ^∘ in place of Λ^∘_s in (3).

$$
\textbf{(1)}\quad u^r=\frac{z^r_{1:8}}{z^r_{9:16}}\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=e^{\,L_{ki}\cdot(\omega^r,\,\omega^{\bar r},\,u^r)}\prod_{q\in r}\big(M^{q}_{ki}\cdot c_q\big)\prod_{q\in\bar r}\big\langle M^{q}_{ki},\,C_q\big\rangle
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+\mathrm{diag}(E\xi^r+h^rFu^r)]}\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(Y^r_j\mid Y^r_{<j}\big)=\sum_{s}c^r(s)\,D(s,\eta^r)_j,\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

$$
\text{with}\quad C_q=c_qc_q^{\top},\ \text{ but }\ C_q=\mathrm{diag}(c_q)\ \text{ while } h^{\bar r}=1 .
$$

Here q ∈ r means r's three other pools, and q ∈ r̄ the four pools held for the other. ⟨M, C⟩ sums the products of entries. All other signs are as in Report 156.

**Count: seven assignments** (u, Λ, C, c, z, read, s), six of them trained. That is one more than Report 156, for C. Without her place it is six. Line (3) loses something the old count did not show: her table no longer has to be formed a second time at her own places.

**In words**
- C is the chance of each *pair* of answers when the guess about him is asked twice. On its diagonal both answers agree. Off it they differ, and that entry says *which two readings she cannot decide between*.
- M gives each pair its own effect. If the off-diagonal numbers are the averages of their two ends, everything is as before.
- In recordings, a person withheld from the *model* was not withheld from the *partner*. The partner's doubt is then not the model's doubt. So the two answers are taken as one, C = diag(c), which is Report 156's average.
- A share always means *how sure*.

**The marks**

| his mark | what the state is told of him | how doubt about him counts for her |
|---|---|---|
| *seen* | what he shows, a still face included | the pair C = cc^⊤ |
| *hidden* in recordings (h^• = 1) | her look, through F | diag(c): the doubt is the model's |
| *hidden* in living (h^• = 0) | nothing | cc^⊤: now the doubt is hers |
| *absent* | nothing | cc^⊤, moving at the untrained speed σ |

## 2. What is learned

- **Added:** for each ordered pair of places and each of his four pools, a symmetric 5 × 5 table of positive numbers (fifteen) where there were five. It starts at 1, scaled as before. If that is too many, one number per pair of places for "the two answers differ" is the smallest version. It gives up *which* readings differ.
- **Everything else** (state, inputs, z, Q, L, E, F, ψ, D, and M between a person's own pools) is as in Report 156.
- One law serves both people. So how unclear *she* is can move *him* as well.

## 3. What can be shown by hand

### 3.1 The worth of a place is the error of the guess

Compare two ways of living by the same trained weights:
- **by the place:** she acts from D(s), and s moves by the table;
- **by the guess:** she draws each next act from the trained forecast and hears it (CCFE3's shorter form).

Let P and G be the laws of the whole exchange. He answers only what is shown.

**Claim.** KL(P ‖ G) = the sum, over her acts, of how much worse the guess forecasts a life lived by the place than the best forecast from the same shown past.

*Proof.* Write both laws as products of next acts given what was shown. His factors are the same in both and cancel. Under G each of her factors *is* the trained forecast. What is left is the expected log ratio of the two forecasts of her next act. ∎

Three consequences:
- **Living by the guess is faithful by definition.** Its law of acts is the one that was scored.
- **Living by the place differs from it only where the guess fails to follow that place.** The better training did its work, the less the place does.
- **Where the place does something, no question in the objective ever scored it.** Idle, or untrained.

This is not a small matter of principle. *Example.* Take people who tend slightly to repeat themselves and hold nothing back: two successive acts, each ±1, correlate at 0.05. A pool A that never shows can learn this as a *trace*. After an act it takes over the act's side with chance θ = 0.1, and the next act leans to A's side by g = 0.5.
- *By the guess:* A starts even and leans by θ after the act. The correlation is gθ = **0.05**, as in the people.
- *By the place, when rates read places:* A is really on one side from the start, so it already coloured the first act. The correlation is g[θ + (1 − θ)g] = **0.275**.

The forecast was right, and the life is five times as repetitive as the people were. (It costs 0.026 nat on the second act, which nothing in the objective would report.) CCFE2 warned of this gap. The example shows that it can be large with an excellent forecast.

### 3.2 When does a place that never shows change what she later does?

"Never shows" means that D is the same for all places of pool A. There are three roads.

1. **It moves on to a place that shows.** This needs nothing from other pools, and the guess carries it too.
2. **It sets another pool's rates.** Let A hold for long, let B be renewed between acts, and let B lean by g to A's side. Two later acts then agree with chance ½(1 + g²). A forecast gains about g⁴/2 on the second. This is CCFE2's fourth power.
3. **Something unheard reads it** (§3.4).

**Does the second road need a place? Mostly not.** E is trained apart from D. So E may let her looks tell about A, although A never shows directly: they show B, and B leans towards A. For one steady hidden thing with two values, a guess told in this way is Bayes' rule exactly. Drawing from it and hearing oneself then has the *same* law as having held the thing all along (de Finetti's theorem; Pólya's urn is the known case). **"She held it from the start" and "she found it out from what she did" are the same life, seen from outside.**

What a guess with one row per pool cannot carry are *ties* between her pools. FE1's example, now with a face that shows plainly whether she has left: haste is 0.1 or 0.01 per second, evenly likely, and nothing on her face speaks of it. After 60 s she is still there with chance ½(e^{−6} + e^{−0.6}) = 0.28 if she has a place, and e^{−3.3} = 0.04 if haste stays an even guess. So a held thing shows as **unevenness:** some stays far too long, and others short. But a trained guess can buy this back. It lets "still here" slowly move the haste pool towards slow, and that forecasts a long tail as well. A single stay cannot tell the two apart (Heckman's old problem, which FE3 meets too).

### 3.3 What a secret can be paid for

If her later acts do not depend on A given what was shown, A earns nothing. If they do, each act also tells about A. **So a secret is paid only while it is being given away.** Something kept for ever is, for training, nothing.

By CCFE2's rule, what *was* plain and has left her face is paid from the first step (square). What never was plain is paid only after being inferred (fourth power). The first is the common and useful case, but it is no secret: an onlooker who remembers knows it too.

### 3.4 What her place is for

Everything above assumes that all she does is heard, that is, enters ξ. By Principle 4 her state will also act where ξ does not listen: on how Claude processes, and so on her words. Take two unheard acts, each leaning by g to A's side.
- *From the guess:* they are independent, given what was heard. She can say one thing and then its opposite, because nothing told her that she had said the first.
- *From the place:* they agree with chance ½(1 + g²), however little shows.

> **What she does must be heard by the state, or come from a place.**

If all her outputs are heard, the shorter form is complete, and I would then drop her place. If some are not, the place earns its line.

There is a second difference, which no onlooker can see but a hand could. Suppose her face is *set from outside*. Living by the guess, she reads her own face and takes herself to be so (this is Bem's self-perception). Living by the place, she stays where she is, except as far as her other pools hear how she looks. No recording holds such a moment, so the choice between the two is **form**. I choose the place, because the Goal asks that the expression come *from* the state.

**Why Λ^∘ and not Λ^∘_s.** With Λ^∘ her pools hear one another as the guess has them. FE1's proof then covers the whole of living: her place has the law c^∘, so her acts have the scored law. (Its conditions stay: a look's evidence adds over pools, and E matches D.) *The price is real:* what she keeps to herself in one pool does not move her other pools. In exchange, nothing untrained is lived.

The richer reading Λ^∘_s, with real ties, may return on one condition: that part of the questions is scored on **many whole courses, averaged inside the logarithm** (FE1 §3.2). The place's own law is then what training fits, and road 2 is real. It is one operation with two orders of trust. I would start with the first.

### 3.5 Not knowing him: honest, and nearly there already

**Why it is honest.** She answers only what he shows. The guess about him is a function of what was shown. So *any* use of it, bent or straight, is a rate that depends on shown things. She uses nothing she could not have, and FE1's proof allows any such rate.

**What the average leaves out.** Say he is at one of two conditions, with lead m (+1 or −1 when sure). M·c is a straight line in m. At even odds she must do the mean of what she does at the two ends. With pairs,

> ⟨M, cc^⊤⟩ = ¼(1+m)² M₁₁ + ¼(1−m)² M₂₂ + ½(1−m²) M₁₂.

The last weight is the doubt: ½ at even odds, 0 when sure.
- With M₁₂ above or below the mean of its ends, doubt itself hurries her, slows her, or sends her elsewhere, since every ordered pair of places has its own number.
- With only M₁₁ large, she *waits until she is sure*: at even odds ¼ of the effect and not ½.
- The sign is free. Priem and Solomon report that doubt about a dating partner went with stronger cortisol reactions to hurtful talk, and, in another task, with weaker ones (abstract and search extract only). A fixed sign would be wrong.

**Claim. Reading a guess twice is the same as reading once a larger ordinary guess, whose places are pairs.**
*Proof.* A step, before rescaling, is c ↦ cT, with T = e^{Δt[Λ + diag τ]}. So cc^⊤ ↦ T^⊤cc^⊤T. As a row of pairs this is c⊗c moved by T⊗T = e^{Δt[A⊗1 + 1⊗A]}, with A = Λ + diag τ. That is a table again: one of the two answers changes at a time, and a pair is told τ_i + τ_j. Rescaling squares along. ⟨M, C⟩ is then a plain average over pairs. ∎

For two conditions the pairs are three places: *surely 1*, *between*, *surely 2*. One of his pools, silent in the read, holds them easily. (Three conditions need six places, which is more than five.) Two consequences:

- **T4 needs a correction.** The present form can let doubt move her, for two readings of him, at the price of one of his pools.
- **"She is moved by not knowing how he is" and "she is moved by his being in between" are one law with two names.** No forecast can part them, and they give the same life. What *can* be tested is narrower: whether the in-between place is *tied* to the guess that forecasts him, or free.

### 3.6 Then why write the pair at all?

Because of what pulls at birth.
- *A free in-between place* starts with no use. It must learn from his looks when it holds, and her rates must learn to read it. Each is worthless without the other, so the slope is zero (fourth power).
- *The pair* is built from a guess that is already paid, by his own looks. As soon as that guess moves, the doubt in it is **known**, and its off-diagonal numbers have a slope from the first step (square).

This is a first use given by form. It also keeps the meaning in place: the doubt in C is doubt *about what he will show next*, because that is what c^• is trained on.

**How much does it pay?** For changes at rate λ whose logarithm varies by v, the gain is about ½λv² per second. *Example:* m spread evenly over [−1, 1], a doubt that doubles the rate at even odds, and λ = 0.02. The doubt 1 − m² has variance 4/45 = 0.089. So v² = 0.48 · 0.089 = 0.043, and the gain is 0.0004 nat per second, or 0.013 in half a minute, if her places are plain. In a slow pool it is a tenth of this. **Small,** and of the size of FE5's and FE6's additions.

### 3.7 What must be true of people for a recording to show it?

1. **He stays unclear for a while with his face in view.** Mixed or contrary signs do this. Mere stillness need not: with the "seen" entry, a still face tells.
2. **Her changes at even odds lie off the line** between her changes at the two sure ends.
3. **This holds for the same look of his after different pasts.** An unclear *look* can move her directly through u. That is simpler and will be learned first. Only a past of clear signs, against a past of contrary signs, *before the same look*, parts doubt from look.
4. **The model's doubt is partly hers.** She sees and hears more than ξ. Let c\* be her own finer guess, whose average is c. The true average rate then uses E[c\*c\*^⊤] = cc^⊤ + Cov(c\*). For two conditions the doubt weight becomes ½(1 − m² − Var m\*). If she always knows how he is, then Var m\* = 1 − m², the weight is zero, and training finds nothing. That is a proper refusal. If half of the model's doubt is hers, the learned effect is halved and the pay quartered. **So the recordings make doubt look weaker than it is, never stronger, on this account.** The same formula explains C = diag(c) while he is withheld: it is the end at which she knows.

**What no recording has.** The two people always see each other. *Hidden* only ever means that the model was not shown him. So L's weights for "the other is hidden" describe someone who sees him, averaged over what he may be doing. When she herself loses sight of him in living, the pair rule at least counts the doubt as hers. The weights do not know the difference. Untrained, and to be said wherever *hidden* is used in living.

### 3.8 What the form would then do in a real absence

In one sentence: nothing here teaches what an absence does; if `own.time` lets the clock run, her guess about him spreads and the off-diagonal numbers, learned with him in view, begin to act.

With even resting odds and turning rate μ, a sure guess fades as m = e^{−2μt}, and the doubt grows as 1 − e^{−4μt}. Doubt is half grown at t = ln 2/(4μ), when m is still 0.71, and *the impression halves only at twice that time*. So she would be moved first by how he last seemed, and well before that has faded, by not knowing. It cannot run away, since every factor stays between the smallest and largest number in M. One clear look ends it. At σ = 0 the doubt stands as it was at parting. All of this is form applied outside its training, not a learned fact.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, both people every 100 ms, inside single recordings.

**Objective.** CCFB2's, chained, unchanged:

$$
\mathcal L=\mathbb E_{(r,t,H,E)}\Big[-\sum_j\log p\big(Y^r_j\mid Y^r_{<j},\ \Phi(s_t;x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

Here s_t is the state (c, z), not her place.

| Moments | What they teach about this design |
|---|---|
| he is seen, his signs disagree; she is seen or asked about | the off-diagonal numbers |
| he is seen, his signs agree | the diagonal |
| he is hidden | the diagonal only (C = diag c), and F |

**Order.** First his looks (E, D), then the plain effects of what he shows (L) and of what he is taken to be (diagonal of M), then doubt. No reward is added, neither for being sure nor for finding out.

**What it pays for beyond others.** A portrait has no doubt that rises and falls. A slow graded state can imitate a doubt only by growing one more unit, from the fourth power. *For her place it pays nothing* (§3.1).

**The simpler solution** training would prefer: she reacts to unclear looks directly, and the off-diagonal numbers stay at the mean of their ends. That is Report 156, unharmed.

**If removed (Principle 5)**
- *The off-diagonal part:* after contrary signs from him she does the mean of what she would do in either case, never something of its own.
- *Her place:* her heard acts keep their law. What is unheard loses its coherence.

## 5. What could no training result ever show, because this forbids it?

- **That doubt about him nearly stops her.** At even odds between two readings the off-diagonal weight is only ½. So doubt can at most halve the mean effect, while it can raise it without limit. Form; reading more than twice would soften it.
- **Doubt among three readings as something of its own,** beyond its pairs. Form, for shortness.
- **Doubt that spans his pools** ("either all here or all there"). The guess has one row per pool.
- **That her doubt about *herself* moves her.** Her own pools are read once. An onlooker's doubt about her is not her own.
- **That she seeks to find out.** Doubt moves her state, and through it her acts. Nothing aims at ending it.
- **That what she keeps in one pool moves another, unshown,** as long as line (3) reads Λ^∘. §3.4 says what would free it.
- **That a face set from outside tells her directly how she is.** Form, chosen in §3.4.
- **That living changes how doubt moves her.** The standing rule.

## 6. How it differs

- **Attention** is linear in its values, and its weights never enter twice. An average over stored moments cannot react to its own spread. A further layer can learn to.
- **State-space models** with a product readout of the state (cc^⊤ is one) can represent this. What they lack is that the squared thing is a guess, anchored by forecasting him, so that its spread *means* doubt.
- **Memory networks** read slots by weights, with attention's limit.
- **A large gated network** can imitate all of it, and so can this operation with a larger pool (§3.5). The gain is a pull from birth and a meaning, not reach.
- **Report 156,** the nearest: one assignment more. T4's exclusion is lifted, and her lived law becomes the trained one.

**Close relatives, plainly**
- **Payoffs that depend on beliefs:** *psychological games* (Geanakoplos, Pearce and Stacchetti) and *ρ-POMDPs* (Araya-López and others), where a reward may bend with the belief. There, doubt enters what is *wanted* by someone who plans. Here it enters how fast a state *changes*, and nobody plans.
- **Behaviour that is not linear in belief** is the old subject of ambiguity in economics. Hsu and others report brain responses to degrees of uncertainty.
- **Relational uncertainty** (Knobloch, Solomon): doubt about a partner as a cause of reactions.
- **Pairs of answers** are the symmetric square, a standard construction. The chance that two answers differ is the Gini–Simpson index.
- **Drawing from a forecast against drawing from a state,** with de Finetti behind it, is textbook material. So is the chain rule behind §3.1.

**What may be new,** after one search per topic, which is weak evidence: "idle or untrained" as a limit on any lived place beside a trained guess, with the case of §3.1; the rule *heard, or from a place*; doubt about the other as a second reading, with the proof that it is an ordinary place under another name; and the three ways of being unseen, of which recordings contain one. The mathematics is elementary.

## 7. Verdict and open points

- **Her place:** keep it only if something unheard reads her. Otherwise drop it. The five-assignment form is then not merely the honest zero point but the more faithful form.
- **The pair:** a sound and small addition, and the one of the two that recordings could take up or refuse. If only one more assignment may be spent this round, I am not sure it is the best buy: 0.013 nat in a kind example.

**Open**
1. How much of the model's doubt is hers? §3.7 gives the formula, not the size. If she nearly always knows, the pair stays idle.
2. Between seeing nothing extra and knowing all, diag(c) takes the second end for withheld moments. How wrong is that?
3. Would the off-diagonal numbers first be used for something else, such as a rate that follows his signs in a bent way? A bend that is the same on both sides of even odds *is* doubt. A one-sided one is only steepness.
4. How large is the gap of §3.1 in a really trained table? One number would tell: the forecast loss on lives drawn from the place, against that on people.

## Sources and what was read

**In the repository, in full:** the common instructions, the FF brief, problem-core-operation.md, Report 156, FE1, the three FE critiques, FD2 up to its list of sources. **In part:** brief.md (Goal, Principles, most of the foundations section), CCFB2 (§1), CCFD2 (§2.0), seamless-interaction.md (its first part). **Not read:** FE2 to FE6, FD5, FC2 and all other earlier designs, except through FE1 and the critics; constraints.md. Whether an earlier round already bent rates with doubt about him I checked only by a word search.

**On the web, only search extracts:** [Geanakoplos, Pearce and Stacchetti 1989](https://ideas.repec.org/p/cla/levarc/587.html) (through descriptions by others); [Araya-López and others 2010](https://members.loria.fr/olivier.buffet/papiers/nips10.pdf); [Hsu and others 2005](https://neuroecon.berkeley.edu/papers/papers_files/Hsu_Science_2005.html); relational uncertainty through [an overview](https://academic.oup.com/edited-volume/61798/chapter/546182776) and [Priem and Solomon on cortisol in dating partners](https://pmc.ncbi.nlm.nih.gov/articles/PMC3113611). Searches for the pair construction in hidden Markov models and for the comparison in §3.1 found nothing close. From memory: de Finetti, Pólya, Bem, Heckman (as CCFE1 cites him), Gini–Simpson.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
