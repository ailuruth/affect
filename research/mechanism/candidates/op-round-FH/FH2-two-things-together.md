# FH2: Two things acting together

Designer FH2, round FH, 2026-12-22. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The answer in short**
- **The change is one sum sign.** A part may reach a place by more than one *road*. Each road is a product, as today. The roads add.
- **Two roads are enough for any pair of two-valued things** (§3.1). Something that needs both neighbours, something that two pulls kindle, and a look that counts differently while something is held become one thing: *one way, two roads.*
- **"Two held things act only by their product" is a limit of size, not of kind** (§3.2). Two places that look alike already are two roads, exactly and without delay. The operation can say all this today, at the price of places.
- **So the gain is cheapness.** I propose one extra road for each place entered: 740 numbers, no new state.
- **Its first use is not two held things.** It is his look together with something plainly held. Two held things are paid later and much less.
- **It costs something.** What happens when two pulls meet no longer follows from what each does alone. It has to have been seen.

## 1. The operation

Only line (1) changes. a counts the roads, and there are two.

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[s,s']=\sum_{a}e^{\,\ell^a_{ki}+L^a_{ki}\cdot u^r}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q,a}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

**Count:** six assignments (u, Λ, c, z, read, s), five trained, as in the brief. Line (1) is longer by one sum sign and the index a.

- **The first road** (a = 1) is the brief's, with its own numbers for every way k → i.
- **The second road** depends only on the place i that is entered, not on the place k that is left. That is form, chosen for its price (§3.4).
- With the second road shut, this is the brief's operation.
- **Unchanged:** all other symbols and the three marks. *Seen:* D weighs the look and ξ carries its entry. *Hidden:* D is 1, and h is 1 in recordings only. *Absent:* D is 1, h is 0, and σ is untrained (`own.time`).
- A share says *how sure*. A place says *which*. A road is not remembered: once a part has arrived, nothing holds how it came.

## 2. What is learned

**State, inputs, outputs:** as in the brief. Nothing is added to the state.

**New numbers.** For each part and each place entered, the second road has a base speed, eight weights for his look, and factors for the seven other parts, his and hers. A factor for five places has four free numbers. That is 1 + 8 + 28 = 37, for 5 places and 4 parts: **740**.

**At birth.** The second road starts slower than the first, but by a small factor and not a thousandfold. Its ears and factors are small and *differ* from the first road's. Two equal roads are one road at double speed, and nothing would part them (§4).

**In words.** A part may be where it is going for more than one reason. Within a reason, everything must come together. Between reasons, one is enough.

## 3. What can be shown by hand

### 3.1 How many roads does a joint effect need?

Take one way, k → i. Two other parts p and q are each *there* or *not there*. Define the **meeting number**

> J = ln [ Λ(both) · Λ(neither) / ( Λ(p alone) · Λ(q alone) ) ].

With one road J is always 0. This is FG4's Claim 1.

**Claim 1.** *Two roads give any four positive rates.*
*Proof.* Let the first road be open only while q is not there, and the second only while q is there. Each then has two free values, one for p there and one for p not there. ∎ For parts with five places, five roads always suffice in the same way.

| What the parts do together | Roads | J |
|---|---|---|
| each multiplies on its own (today) | 1 | 0 |
| two pulls kindle what neither hurries | 2, for any number of pulls | above 0 |
| any one supporter is enough to hold a part | 2, for any number | above 0 for falling |
| a part stands only if *both* neighbours do | 2 | below 0 for falling |
| a part stands only if *all three* do | **3** | below 0 |

**Kindling.** *Example:* the first road has speed 1 and hears neither pull. The second has 0.001, and each pull multiplies it by 100. The rate is 1.00 with no pull, **1.10** under one and **11.0** under both. One road would allow 1.21. In general, if one pull alone adds a share x, both together add x²/ε, where ε is the second road's quiet share of the traffic. *The rarer the second road is by itself, the more a meeting can kindle.*

**Needing both.** A part falls at δ while both neighbours stand, and at a otherwise. One road: "q is down", at speed a. The other: "q stands", at speed a if p is down and δ if not. J = ln(δ/a). The product cannot say this. It makes the second loss weigh as much, in ratio, as the first.

**All three need three roads.** *Proof.* Suppose two suffice. Hold the third neighbour *up*. The four rates of the other two are then a, a, a, δ. No single product gives these, so both roads are open there, and they respond differently to each of the two neighbours. Now hold the third neighbour *down*. All four rates are a, which is a single product. Two open roads that respond differently cannot sum to one, so one road is shut. The same goes for each neighbour. All down has rate a, so one road is open there. It is open whenever anyone is down, and the other road opens only when all are up. The first road alone then gives a at the seven other arrangements. Being a product, it gives a at "all up" as well. But the rate there is δ < a. ∎ Three do suffice: "p down"; "p up, q down"; "both up, and then as the third says".

**What the shape decides.** *Example:* four parts, one of them just struck. A fallen part returns at 0.27 per second while the other three stand. In all three rows a part falls at 0.01 if none of the others is missing and at 0.27 if all three are.

| | speed of falling with 0, 1, 2, 3 others missing | the struck part returns before another falls |
|---|---|---|
| product | 0.01, 0.03, 0.09, 0.27 | 0.75 |
| any one is enough | 0.01, 0.01, 0.01, 0.27 | **0.90** |
| all are needed | 0.01, 0.27, 0.27, 0.27 | **0.25** |

So "how many must go before it gives way" is a law about people in the brief's operation. Here it is learned for pairs of supporters. For three that are all needed, it is still only approached.

### 3.2 A further place is already enough

**Claim 2.** *Let i₁ and i₂ be two places that show alike, act alike on every other part and are left alike. Then the operation with both is exactly the operation with one place i that is entered by two roads.*

*Proof.* From k, the part goes to i₁ at one product and to i₂ at another. It is "at i" as soon as it is at either, so the speeds add. From then on the two places have the same looks, the same speeds out and the same effect elsewhere. So the joint share of i₁ and i₂ follows a law of its own, in which only their sum appears. This holds for the table, the forecast and her place. ∎

Any positive table over the places of other parts is a sum of products, at worst one for each combination. **So with enough places the brief's operation can already say any joint effect.** CCFG3 booked this as the largest law about people that is left. It is a matter of size.

- **Price of the twin.** A sixth place in every part raises the table from 625 to 1,296 shares. Without it, one of only five places is spent on being a copy.
- **Its gain.** Two twins need not stay alike. If they are left at different speeds, the part *remembers why* it is there. A road forgets this on arrival. If the reason matters later, a place is the right answer and a road is the wrong one.

**Another part in between** (FG4 §3.6) also works. Let a quick, silent part stand open with odds o·w_p·w_q, and speed the way by f while it is open. The average rate is then the base speed times

> (1 + f·o·w_p·w_q) / (1 + o·w_p·w_q).

The top is two roads. The bottom is a brake that sets in when the part stands open most of the time. With FG4's numbers this gives 1.02, 2.7 and 18.3, as printed there. It costs one of four parts, and a delay.

**The common reason.** *Every sum over something that is not kept frees the product:* twins, a part in between, roads, and also the average over what *he* may hold. So this is one repair with four forms. The road is the one without any state.

### 3.3 What the same sign also frees

**A held thing changes what a look does.** Let one road be open while j is held and the other while it is not. Each road has its own ears L. The same look then opens the way in one case and closes it in the other. This is FF6's turned aim T. CCFG3 asked that T and FG4's meeting be taken one at a time, because otherwise neither can be read. *Here they are one thing, and J measures both,* with a look in the place of p. Price: only two aims per place entered, where T has one for every held place.

**A look and its opposite.** With one road, ln Λ is a straight line in u. So Λ(u)·Λ(−u) = Λ(0)²: *if a look hurries a way, the opposite look must slow it.* No list has named this law. With two roads, *any* strong change can hurry a way. The gain is certain only as far as ξ cannot say it already. If ξ is a curved learned summary, a further channel does the same.

**Product against sum.** Rounds FF and FG debated whether held parts multiply rates or add to them. One road that hears everyone is the product. One road for each voice is CCFF1's sum. Both are corners of this line. Two roads reach only some of what lies between.

**What stays true**
- *Her life has the law that was scored, and there is one rest under steady input.* FG3's proofs (§3.1 and §3.2) use only that her rates depend on her own arrangement, on what was shown and on the guess about him. They never use the product. Both hold here.
- *Looking away* changes no law inside a person. Between people the guess about him stands where it stood before.
- *FG4's third way* remains. A pull closes a way if it closes both its roads. In CCFF1's sum it cannot, since there the other voices' roads do not hear it.

### 3.4 Which form is the smallest?

| Form | New numbers | More shares | What it frees |
|---|---|---|---|
| a factor for each pair of places, own parts only | 3,840 | – | all pairs inside a person |
| the same for all seven voices | 26,880 | – | all pairs of held things |
| FG4's meeting, read at places | **380** | – | one pair pattern for each part; no looks |
| FF6's T | 1,120 | – | look with held thing |
| a second road for every way | 2,960 | – | one joint effect for each way, looks included |
| **a second road for each place entered** | **740** | – | one joint effect for each place entered, looks included |
| a sixth place | about as for a road, and more | 671 per person | the same, and it remembers why |

FG4's meeting has fewer numbers. I still prefer the road for three reasons. It needs no new kind of thing in the line. It covers looks. And at birth the meeting waits on three small numbers at once, the road on two (§4).

### 3.5 Between two people

The road makes one known fault easier. *Example:* let two of his parts, untied, each lean by m. Both up multiplies her part's rising by 1 + κ, and both down multiplies its falling by the same. One alone does nothing. With all else even, and both people leaning alike, her part rests where

> (1 + m)/(1 − m) = (1 + g(1 + m)²)/(1 + g(1 − m)²), with g = κ/4.

Multiplying out gives 2m·[1 − g(1 − m²)] = 0. So besides m = 0 there is m² = 1 − 1/g once g > 1. ∎ Two guesses then talk each other into firmness as soon as his two parts *together* count for more than a factor of **5**. If the same two parts act by the product, this needs 2t > 1, a factor of 3 each and **9** together. In this example firmness sets in gradually and not with a jump. I have not shown that a jump is impossible in general.

*Repair:* FG3's 14t can no longer be read from single factors. It must be read from how the whole rate changes with his lean. FH1's cure, if taken, removes the circle here as well.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people every 100 ms, never joined in time. Each person takes her seat in turn.

**Objective.** CCFB2's equation in CCFD2's chained form, unchanged: score a piece, show it, score the next. The questions are the brief's. Nothing rewards joint effects.

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(s_t;x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

**First use: his look with something plainly held.** A look is never in doubt, and speaking is the plainest thing a person holds. *Example:* she speaks half the time. Some look of his is there a fifth of the time, whatever she does. It speeds one way fourfold while she listens and not at all while she speaks. The best product misjudges the four cases. In units of events per second at base speed λ:

| | listening, look | listening, none | speaking, look | speaking, none |
|---|---|---|---|---|
| true | 0.40 | 0.40 | 0.10 | 0.40 |
| best product | 0.31 | 0.49 | 0.19 | 0.31 |

The loss is 0.062 λ per second. With one chance in 50 seconds and recordings of four minutes, this is about 0.3 nat per recording, or about **12,700** in all by CCFG2's tool 2. The whole second road has 740 numbers.

**Second: two held things.** Let two parts be each up half the time and quadruple a way only together. That loses 0.075 λ per second, so 15,000 in all *if both are plain*. The pay falls with the square of each lean. At leans of one half about a sixteenth is left, some **1,000**. One such pair would barely pay for the road. Things that never show are paid later still, by the fourth power (CCFE2).

**Birth.** The first gain comes from the *product* of two differences between the roads: how differently they hear p, and how differently they hear q. If both are zero, there is no slope. From a small spread, each pulls the other up. It is a flat pass and not a wall. Its slope is also proportional to the second road's share of the traffic, so a road born too quiet hardly learns.

**Where conflict is rare.** With one road, a meeting never seen is foretold from the two single pulls. With two, it is partly a leftover of birth. With roads that differ by half a unit for each pull, J is at most ¼ · ½ · ½ ≈ 0.06, which is harmless. *So the second road must start close to the first, but not equal to it.* A large J that rests on few meetings should not be believed.

**The simpler solutions training may prefer**
1. *The second road becomes a floor:* now and then someone goes there for no reason. This is paid at once, since a product of many closings shuts a way too well.
2. *The two things go into one part.* Every way k → i already has its own ears, so a look and a part's *own* place act together freely today. If speaking and what it modifies share a part, no road is needed.
3. *Everything stays near the product,* because people are like that.

In all three J comes out near zero between parts, and the second road should be cut.

**Beyond a portrait and a slow graded state,** the road pays for *when* someone moves at a moment where two things meet. The last look, the resting face and the scene do not give that moment. A graded state adds the two things up.

**Removal (Principle 5).** Shut the second road and train again. Forecasts at moments with only one of the two stay as good. Where both are plainly there, the speed of leaving falls back to the product of the two.

**A real absence, in one sentence.** The form says which held things together keep or loosen something, and `own.time`, which nothing here trains, says how fast.

## 5. How it differs

- **Attention.** One softmax over added scores is one road, and several heads or a following layer give sums of such terms. So attention *can* represent joint effects, and I claim no advantage there. It returns a mixture at that moment. Here a part *moves*, and stays when both causes are gone.
- **State-space models.** With a linear update, two inputs only add. A bilinear or gated one can imitate a meeting, without the one rest under steady input.
- **Memory networks** can store a case in which both were present. They have no rule for how two things combine.
- **Nearest earlier designs.** FG4 has the meeting in reserve and one part in between. FF6 has T. FG5 has haste times a sum of offers. CCFF1 has the sum. The road covers the pattern of each, within its two terms, and shows why they are one repair.

**Close relatives, plainly.** Chemistry has long let several reaction channels lead to one product, each by mass action. In survival statistics, competing causes add their hazards. For probability tables, writing a table as a sum of products is *tensor rank-one decomposition* (Díez and Galán; Savický and Vomlel), and it is known there that a noisy-OR has rank 2. **The closest work** is on continuous-time Bayesian networks: a causal-independence model with *noisy-OR synergy*, that is, added rates with extra terms for joint effects. Multiplicative rates exist there too (Weiss, Natarajan and Page 2012). In neuroscience, Poirazi, Brannon and Mel (2003) describe a pyramidal cell as branches that each apply a curve, with the soma adding them.

**So the sum of products is not new.** What may be new, each a small step: that a road is exactly a twin place forgotten on arrival, so that the "law" is a size; that meeting, support by both and a turned look are one number J; that all-of-three needs three roads *in rates that must stay positive*; and the order of pay.

## 6. What no training result could show, because this forbids it

| Forbidden | Kind |
|---|---|
| more than two roads into a place, for example three supporters that are all needed | **size,** by Claim 2 |
| the second road's speed depends on the place one leaves | form, for its price; 2,960 numbers would free it |
| more of a look adds *less and less* to a way | **law.** ln Λ can now bend upwards along a look, never downwards, since a sum of exponentials cannot. A curved ξ may lift it |
| the road by which one came matters later | **law of the road;** a twin place lifts it |
| what she shows changes her; living changes the law by which she is moved | as in the brief, and the standing rule |

**Lifted:** two held things act only by their product; a held place never turns the aim of a look; a look and its opposite always do opposite things. No situation or emotion is named in the lines. Speaking stands in this text only as the example that shows most plainly.

## 7. Verdict

**Is the change needed?** Not for what the operation *can* say, but for what it can say with four parts of five places. That is a weaker claim than the brief expected, and I think it is the true one.

**Do I recommend it?** Yes, as the one short form for three reserves: FG4's meeting, FF6's T and CCFF1's sum. If the critics want the shorter line, nothing of kind is lost by leaving it out. **Read J from the trained operation either way.** Without the road, J between other parts is zero for each way by form. Then look for two places that show alike and are entered under different conditions. They are the sign that a road was missing.

**Reading a trained table.** The split into two roads is not unique for two causes, so the roads themselves should not be given meanings. J can be read, because it uses only the rates. FG3's reading of order (w_pq against w_qp) now holds only for a stated arrangement of the other parts.

**Open**
1. Whether people's joint effects in ordinary talk differ from products at all. This is my main doubt.
2. Whether training would put such pairs into one part, where no road is needed.
3. Whether two roads allow a sudden jump into firmness between two people.
4. The pay for held things assumes that they are up half the time. If a meeting is rare, it is far less.

## Sources and what was read

**In the repository, in full:** the common instructions, the FH brief, the two operator decisions, Report 158, FG3, FG4, the three critiques of round FG. **In part:** brief.md (Goal, Principles, much of the foundations section), Report 157, FG5 (its opening and part of §3.1), CCFB2 §1.3, CCFD2 and CCFE2 §2.0, FF6 (search hits on T), the openings of EZ2 and EZ5. **Not read:** FG1, FG2 and FG6 except through the critics; CCFF1 itself, so its sum is known to me through FG4; seamless-interaction.md; the other files of this round. The count of 43,000 person-recordings is CCFG2's. A word search of rounds EA to FG for several roads, summed products or twin places found nothing.

**On the web, as search extracts only; no paper was read:** [Causal Independence Models for Continuous Time Bayesian Networks](https://link.springer.com/chapter/10.1007/978-3-319-11433-0_33), which I could not open; [A Noisy-OR Model for Continuous Time Bayesian Networks](https://cdn.aaai.org/ocs/12781/12781-57720-1-PB.pdf); [Weiss, Natarajan and Page 2012](https://papers.nips.cc/paper/4506-multiplicative-forests-for-continuous-time-processes); [Vomlel and others on the rank of probability tables](https://arxiv.org/pdf/1409.6287) and [on noisy-OR](https://staff.utia.cas.cz/vomlel/ac/vomlel-savicky-pgm08.pdf); [Poirazi, Brannon and Mel 2003](https://pubmed.ncbi.nlm.nih.gov/12670427/). **From memory:** reaction channels, competing hazards, when states of a chain may be merged. The searches were few, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
