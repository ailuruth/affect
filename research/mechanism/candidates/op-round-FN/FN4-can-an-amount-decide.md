# FN4: can an amount decide what a look does?

Designer FN4, round FN, 2026-12-22. Builds on version P. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The answer in short**
1. **Yes, an amount can decide what a look does, and honesty costs nothing.** In P the amounts are read off from what was shown. Any gate that reads them is therefore known exactly. For *this evening* and *this person* the gate is already in P: it is a spread that P sets to zero (§3.1).
2. **His looks may move her by degrees,** under one ordering: *what is slower may gate what is quicker, never the reverse.* Then everything he sets going fades again, however strong the gates are (§3.3).
3. **A push and a turn differ in one respect.** A push shifts her forecast. A turn shifts it and also makes it wider. That keeps them apart where turns are plain, and only there (§3.4).
4. **The uncomfortable part:** once an amount can gate, a *visible* place that lasts minutes is hardly needed as a condition. An amount takes over most of that work, 83 % in the example of §3.5. Places keep four other things.

## 1. The operation

∘ is she, • is he, r is either, r̄ the one opposite. s and p̂s are as in the brief.

$$
\textbf{(1)}\quad \Lambda^r[s,\hat p s]=e^{\,\ell_{ps_p}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{ps_p}\cdot(n_s\odot\,\nu_{\bar s}\odot\,x^r)},\qquad x^r=\big(1+\tanh(\varrho\, z^r+k)\big)\odot[\,Q^{\top}\xi^{\bar r},\,1\,]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\frac{1}{p^r}\;c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r},\qquad z^r\leftarrow\lambda^{\sigma}\odot z^r+O\,x^r+W[\,Q^{\top}\xi^{\bar r},\,Q^{\top}\xi^{r}\,]+S^r\,\nabla_{z^r}\ln p^r
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

**What is new against P**
- **x is what gets through.** The factor 1 + tanh(ϱz + k) takes the place of g. It lies between 0 (deaf) and 2.
- **O is the push.** What gets through moves r's *quick* amounts at once, by degrees. O reads only the eight look channels.
- **The while.** z gains eight amounts with lifetimes between ten seconds and about three minutes. W fills them with what the other has shown and what r has shown. *They do not show on the face.* They only gate.

**The amounts, slowest first**

| Amounts | Shown? | Moved by | Do they gate? |
|---|---|---|---|
| this person; today | yes | his: only by the correction S∇ln p. Hers stand still | yes |
| g, r's own remainder for each channel, for today and person | no | the same | yes, with weight one |
| **the while** | **no** | W | yes |
| quick, 0.2 to 10 s | yes | O and the correction | **no** |

*Loudness and restlessness* stay as in P. Everything else in lines (1) to (3) is P's.

**Count.** Three equations, **seven assignments:** x, Λ, c, p, z with its spread S, her place, her look. Recordings use the first five. P has six.

**The smaller sibling:** strike O, W and the while, and write x in place. Six assignments remain, and today and person still gate.

**Marks.** *Heard:* a = 1. *Lost while together,* or not measured: a and ξ are 0. That person's looks push nobody, and the while fades towards nothing in particular. *Absent:* the same, what she does is not heard by her table of him, and σ, which is 1 while they are together, is untrained (`own.time`).

**A share means how sure she is.** An amount means how much. No share stands in an exponent, and the guess about the other person is averaged last.

## 2. What is learned

In come the two people's looks (30 measured numbers each) and ξ, the last 0.8 s. Out goes the chance of the next look.

| *Example size* | Numbers |
|---|---|
| Version P, everything | 2,208 |
| ϱ on the while (14 channels × 8) | 112 |
| ϱ on today and person (14 × (16 directions + 2 lifetimes)) | 252 |
| k | 14 |
| O (8 channels × (16 directions + 4 lifetimes)) | 160 |
| W (8 × 16) and the eight lifetimes | 136 |
| **all** | **about 2,880** |
| *the smaller sibling* | *about 2,470* |

**Running state per person:** 512 shares, 127 amounts and P's 360 or so spreads. For him there are about 900 more, which tie his 14 g to his 64 quick amounts (§3.6).

**At birth:** ϱ and k are near zero, so every gate stands at one. W has ordinary size and is unequal. O is small and unequal.

**What becomes unnecessary?** Of P's pieces, none. This is an addition to the rival, and it must be judged as one. §6 names the cut it would allow.

## 3. What can be shown by hand

### 3.1 The gate was already there

> **Claim 1.** *Take a bell-shaped guess about a level f of his face today and his readiness g on one channel. Let the start spreads be V_f and V_g, with a joint spread κ. Once f is known, the guess for g has moved to (κ/V_f)·f, and the spread V_g − κ²/V_f is left. A fixed gate 1 + ϱf is the case κ = ϱV_f, V_g = ϱ²V_f, where nothing is left.* ∎ *(Ordinary conditioning.)*

So "whoever is low this evening is moved less by a smile" needs no device in P. It needs only that S may start with entries between face and g. P "keeps directions apart", and that is what forbade it.

ϱ together with g's own remainder says the same thing: a habit common to people, and what is this man's own. I write it with ϱ because the while needs ϱ anyway.

### 3.2 Which gates keep the guess honest?

| The gate reads | It decides about a turn of a place | It decides about a push on amounts |
|---|---|---|
| **an amount as read off from what was shown** | exact, for any shape of gate | exact, for any shape of gate |
| a private amount that has not shown | only to first order in the chance per window | exact if the gate is linear (FM1) |
| a place of r's own | exact | needs one mean per arrangement (M, J) |

*First row.* z^r is computed from looks. Given the looks, x^r is a known number, and line (2) with it is exactly the law line (3) lives by. ∎ *(CCFM2's argument in §4b. The bell in z is an approximation, made alike in training and living.)*

*Second row.* Let a turn have the chance q·e^{vu} and let u be a bell N(m, V). The turned share gets the mean m + Vv exactly (CCFM3). The share that stayed keeps 1 − q·e^{vu}, which is no longer a bell. Its total and mean are still right to first order in q. ∎

**So the smallest honest gate is any function of a reading.** Hence tanh, and not 1 + ϱu. It buys two things.
- *Rates stay bounded.* With a linear gate they do not.
- *"Both" can be said.* Let A and B each be 0 or 1, with the gate 1 + tanh(2A + 2B − 3). It is 0.005 for neither, 0.24 for one and 1.76 for both. Then both − A − B + neither = 1.29. A linear gate gives zero, always (FM1 §3.6). ∎

*What it does not buy:* her smile is gated by how she has *come across*, not by a lowness that nobody could have seen. That sentence needs a place, through n.

### 3.3 Why only the slower may gate the quicker

Suppose an amount gates the push that feeds it. Then his smile warms her, and warm she takes in more of his smile. If that loop is strong enough, two evenings with the same looks stay apart for good. FM1 prevents this by bounding the gated part by 1 − λ. On a lifetime of 200 s that leaves 0.0005 per window, so in effect nothing is gated there (CCFM1).

> **Claim 2.** *Let two courses of one person get the same looks, with the same today and person. Leave the correction aside. Let e_w be their difference in the while and e_q in the quick amounts. Then a weighted sum of the two falls by at least a fixed share in every window, whatever the sizes of ϱ, O and W.*

*Proof.* W reads only looks, so |e_w| falls to λ_w|e_w|. The gates of the two courses differ by at most |ϱ||e_w|, and looks are bounded. So |e_q| becomes at most λ_q|e_q| + K|e_w| for some K. Take |e_w| + η|e_q| with η = (1 − λ_w)/2K. It becomes at most ½(1 + λ_w)|e_w| + ηλ_q|e_q|. Both factors are below one. ∎

- *With the correction,* for bells without a table: her quick amounts are pulled by the same looks with the same strength, and that never widens the difference, measured by S. The claim then holds. *With the table I have not shown it.*
- It holds while he simply sits there, and while he is lost.
- **State, not law.** Nothing he does reaches her today, her person, or any learned weight.
- *The real loop* through both faces stays open: she smiles, he smiles, the while fills. That is something the two people do and not a self-holding state. Each gate is at most 2.

**What the ordering forbids:** a brief thing that opens her to something lasting. Among amounts this cannot be said. A place can say it.

### 3.4 Push or turn: what keeps them from saying the same?

His smile may *push* her by some amount, or give her the chance q of a *turn* that shows by δ scatter widths. The average answer is qδ in both cases. M is the number of independent looks in the stay.

**(a) By how long.** Let a push fade with lifetime τ and a place last T on average. The push can imitate this share of the average answer to a turn:

> **4τT/(τ + T)².** ∎ *(The squared overlap of e^{−t/τ} and e^{−t/T}.)*

With τ = 10 s that is 75 % for T = 30 s, 49 % for a minute, 28 % for two minutes. The rest is the place's alone. A mixture of quick lifetimes gets somewhat more.

**(b) By what is left open.** Give the push the best possible help: at each such look its spread opens by just V = q(1 − q)δ². Then

> **the place saves ½ ln(1 + MV) − I ≥ ½ ln(1 + MV) − H(q) nat per look,** and never less than zero.

*Proof.* A bell with the right mean and spread costs ½ ln(1 + MV) more than knowing the truth. The place costs I, which is what the looks tell about whether she turned. I is at most H(q) = −q ln q − (1 − q) ln(1 − q). It is also at most ½ ln(1 + MV), since for a given spread the bell is the most uncertain law. ∎

*Example:* q = 0.1 and Mδ² = 100 give 1.15 − 0.33 = 0.83 nat for each look that might turn her. P's spread does not open at his look, so the push alone does worse than this.

**(c) When can training tell?** For small answers the average is worth ½M(qδ)², and the widening ¼(Mqδ²)². The ratio is

> **½Mδ².** ∎ *(Leading order, for small q and small MV. When MV is large the widening grows more slowly, as MV/2.)*

So for plain turns (Mδ² well above 2) the widening pays more than the average, and the two are told apart. For faint turns the push takes everything first and the place hardly opens. There the two symbols *do* claim the same thing. No recording settles it, and the form settles it in favour of the push.

### 3.5 What an amount takes away from places as conditions

Let a place of hers show plainly as ±δ, with even odds and with the likeness e^{−t/T} over time. Let the while average her own looks with lifetime τ, and let r independent looks come per second. The while then carries this share of the place's variance, and so of what the place would earn as a gate:

> **A²/(A + B), with A = T/(T + τ) and B = 1/(2τrδ²).** ∎

*Example:* T = 120 s, τ = 20 s, r = 1.1. At δ = 1 this is **83 %**, at δ = 0.3 it is 66 %. For a place that has not shown it is **zero**.

*"While she is visibly low, his smile does less"* therefore no longer speaks for a place. **What is left for places:**
1. **What has not shown.** Only s∘ can decide what a look does before anyone could know.
2. **At once.** After a turn the while lags by τ. A place gates from the same window on.
3. **The brief over the lasting.** One moment that opens or closes her for minutes (§3.3).
4. **One or the other.** Things that exclude each other, and a known height to come back to.

### 3.6 By degrees, she learns sooner how he is moved

FL6 found that how easily someone is moved (g) is learned slowly, because a turn is rare and shows late. A push shows at once.

- *From turns.* A smile that adds the chance q of a turn, with pull Lv, tells about q(Lv)². *Example:* 0.1·1.2² = 0.14, and FL6's step collects only a small part of it (0.9 % in FL6's example).
- *From pushes.* An answer of height b with lifetime τ tells at most b²·τr/2. *Example:* b = 0.3, τ = 10 s, r = 1.1 give 0.5. ∎

This is an upper limit, since his quick wandering blurs it. It also needs S to be carried along with the slope of the push, so that later looks still reach g. That is what the 900 extra spreads are for. **He becomes known by how he answers, not only by what overturns him.** In her nothing changes, since her g stands still.

### 3.7 May his looks move her amounts at all?

*For:* faces follow faces by degrees, and P can say this only through turns. The long-term goal speaks of two-way influence that is largely unconscious.

*Against:* a push without an inner turn is close to "the face smiles because people smile there". What saves it is x. The same smile pushes her differently after the last few minutes and in different people. *With ϱ = 0 the push would be mere copying of an average.*

*No place touches the push.* Two reasons: one mean for all arrangements then suffices, and no loop runs from amounts through places back to amounts. *The loss:* she can be held deaf to a turn by something silent, and his smile still moves her face a little.

## 4. Training data and objective

**Data:** single Seamless Interaction recordings in windows of 100 ms, both people in full view. One of the two, by lot, sits in her seat, with today, person and g from the session's other recordings. The while starts empty. What a role does to people in general is given as known. It also leans k, since roles are played with more or less response.

**Objective:** CCFB2's equation in CCFD2's chained form, with nothing else rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_j\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**What pays, and in which order**
1. *P's first steps:* C, the quick spreads, the small moves.
2. *O,* by the square, from its small start. No place has to open first.
3. *ϱ on the while.* The while is a sum of looks that both sides saw. **Nothing hidden has to be inferred, so its gate is paid by the square** and not by the fourth power (CCFE2). It pays ½M_q b²·(spread of the gate)², where M_q = τr/2. *Example:* b = 0.3, gate spread 0.5, M_q = 5.5 give 0.06 nat per smile, some 0.6 for ten. The slope starts once O or L is no longer zero.
4. *ϱ on today and person.* Also by the square, but taught by differences between days and between about 1,300 people. These 252 numbers are the ones most likely to learn portraits.
5. *L and places.* By §3.4 they get what stays longer than a push and what turns plainly.
6. *n, last.* Visible places have lost most of this pay (§3.5), and silent ones earn as little as before.

**Beyond a portrait and a slow graded state** it pays for the product: the same look does something else a minute later. A graded state *with products* says this as well (FM5). My reasons for the form are three: bounded gates, guaranteed fading, and some 60 times fewer numbers.

**What would training rather do?** Use the push for exchanging turns in speech: when he stops, her head and mouth start. Several channels will go there. The while would then first learn "who has been talking". That is a real condition and not a wrong one, but it is not a feeling.

**Who ended the stay?** As in P. The push adds no stay.

**A real absence, in one sentence:** the while is empty after some minutes on her own clock, today and person wait, and nothing here teaches what a longer time apart does to her.

**Removal (Principle 5).** *ϱ = 0:* a smile after a cold quarter of an hour does what it did at the start. *O = 0:* she answers only by turning, never a little. *W = 0:* only who she is and her day gate his looks, not the last minutes.

## 5. What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that a brief amount gates a lasting one | **law,** for guaranteed fading; places may |
| that a visible level fades over minutes as an amount | **form.** P's gap, kept so that moods on the face still pay for places. FN2 may decide otherwise |
| that a silent place of hers makes a push deaf | **form,** §3.7 |
| that what he is *taken to hold* pushes by degrees | **form;** it reaches her through ν and turns |
| that a gate turns a look into its opposite | **form;** two channels with opposite signs can say it for turns, and likewise for pushes |
| that an *amount* of hers gates before it could be read from looks | **form,** §3.2; a place may, through n |
| lifetimes of the while beyond a few minutes | the recordings end |

**A weak place, plainly.** Her *low evening* exists here only as far as the last minutes renew it. Her today stands still by rule, so no hour with him can lower it. A slower amount that he may push would have a size that training can learn but a lifetime that it cannot (CCFM3). I leave it out and do not hide the loss.

**A second one.** While he is lost, ξ counts as zero, and the while drifts towards "nothing was shown". An honest average would expect him to go on roughly as he was. The error is small for seconds and real for minutes.

**Not to be misread.** The while may learn that a smile does less after many smiles. That is a learned gate and not a need. Needs are not designed here.

## 6. The bolder cut

If amounts can gate, one may ask places to stop gating their own person. Strike n (117 numbers). Then *amounts decide what a look does, places are what it may do*, and deaf and firm are told apart by ϱ on the look channels and on the constant ones. The operation reads more easily and has about 2,760 numbers.

I do not recommend it. It removes points 1 to 3 of §3.5. A silent place of hers would then do nothing until it showed, and that is the one thing FM5 left as a reason for a state of her own.

## 7. How it differs

- **Attention.** x is a product of what is held and what comes, as query and key are. But nothing is looked up, and the held side is a running sum. It cannot fetch one past moment.
- **State-space models.** Lines without the table *are* one, with an input gated by slower states. A selective state-space model has gates of this kind. The ordering "slower gates quicker" is the added restriction, and it gives fading without small weights.
- **Memory networks.** Nothing is stored but sums.
- **Nearest earlier designs.** Version Q has the same gate and push, but linear, through one ear for all amounts, and with a loop. It also reads places by an average. FM1 has 1 + ϱu with private amounts and small gates.

**Close relatives, plainly. The gate is not new.** *Eldar, Rutledge, Dolan and Niv (2016)* describe mood as a running average of recent outcomes against expectation that colours how later outcomes are perceived. That is the while and ϱ, for rewards. *Nonlinear dynamic causal models* (Stephan and others 2008) let the activity of one brain region gate the link between two others. They extend the bilinear form of Friston, Harrison and Penny (2003). *On people:* Kraft-Feil and others (2023, 136 participants) report that negative mood goes with weaker mimicry of happy faces, more clearly when mimicry was asked for than when automatic. This compares people and not the minutes of one evening, so it makes the gate plausible and does not show it.

*Possibly new, each small:* the ordering as the price of guaranteed fading in a guess about two people; the ratio ½Mδ² for telling a push from a turn; the share A²/(A + B) that an amount takes from a visible place. The first is ordinary cascade reasoning, and I expect it to be known in control theory. My search did not find it stated for gated networks.

## 8. Verdict

**Can an amount decide what a look does? Yes.** The smallest form needs no line: today and person gate through a spread that P sets to zero. For the last few minutes it takes one assignment and about 400 numbers more.

**Should it be taken?** *The smaller sibling: yes, if P is taken.* It repairs "what fills a session is no condition" at no cost in length. *The push and the while: second.* They give her answers by degrees and conditions that are paid early. They remove nothing.

**An argument for places or for a state of her own?** Neither. It takes one argument *for places* away and leaves four.

**Main doubt.** Whether places survive this. The push takes the average answer first, and the while takes the visible conditions. What remains (silent, sudden, excluding) is what training pays last. If places then stay empty, FN5's answer is the right one.

**Open**
1. Whether §3.3 holds together with the table's correction.
2. How much of b²τr/2 is left once his own quick wandering is counted.
3. Whether the while finds anything beyond who has been speaking.
4. Whether three minutes are long enough to deserve the word *evening*. I think not.

## Sources and what was read

**In full:** the common instructions, the FN brief, Reports 164 to 161, the operator decisions of 2026-12-21 and 2026-12-22, the three critiques of round FM, FM1, FM3, FM5, FL6, CCFB2 §1.3, CCFD2 §2.0, CCFE2 §2.0. **In part:** brief.md (without its last pages), Report 160. **By word search only:** Eldar's work in earlier rounds (EJ5 and CP6 cite it), and running averages and habituation in rounds EA to FL. **Not read:** FM2, FM4, FM6, CCFD3 itself, research/seamless-interaction.md, the other files of this round.

**On the web, search extracts only; no paper was opened:** [Eldar and others 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4703769); [Stephan and others 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC2636907); [Friston, Harrison and Penny 2003](https://pubmed.ncbi.nlm.nih.gov/12948688/); [Kraft-Feil and others 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10165095/).

**Taken over unchecked:** P's count of spreads, FL6's 0.9 %, 43,000 recordings and 1,300 people, r = 1.1 independent looks per second (from a carry-over of 0.8).

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
