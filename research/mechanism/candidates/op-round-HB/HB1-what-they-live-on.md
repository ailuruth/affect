# HB1. What they live on

*Designer HB1, 2026-12-29. Come from: ecology of several kinds living on the same few resources.*

## 1. The idea

Her needs leave lacks open, and what grows in her lives on eating them. Every moment she has lived stays standing in her as a small mouth, exactly as big as what it ate then; when a like moment comes, those mouths open again and eat with it. What she feels is what is being eaten and what is opening up, what she wants is the slope between moments that fed her and moments that did not, and she moves along that slope.

*From the field:* consumers need not touch. Each changes only how much is left, and that decides who lives (MacArthur's model, in Marsland 2020). So no line says that wants compete.

*Bent:* a want is not one plant but a stand of lived moments. It grows by offspring, one for each fed moment. No clock starves it: it is thinned when empty moments come to stand in the same place.

### The lines

**f**ₜ = **ρ**ₜ ⊙ ( G **x**ₜ + Σ_{j<t} softmax_j(**m**ₜ·**m**_j) **f**_j )

**r**ₜ₊₁ = **r**ₜ + **f**ₜ^in − **f**ₜ^out

**a**ₜ₊₁ = **a**ₜ + ∂/∂**a**ₜ Σ ( **f**ₜ^out − **f**ₜ^in )

| Sign | What it is |
|---|---|
| **r** | How open each need stands, 0 to 1 (flows per step are far below 1, so it stays there) |
| **f** = (**f**^out, **f**^in) | What flows now out of each lack, and into it; never negative |
| **ρ** = (**r**, 1−**r**) | What there is to flow: lack for the outflow, fullness for the inflow |
| **x** = (**a**, **o**) | The moment: her own movement **a**; all else **o**, as the reading part hands it over, with the inborn touches (sweet, warm, hurt, face, voice, time passing) |
| G | Inborn: which touch opens or closes which need, how fast |
| **m** = φ(**x**, **r**) | The moment, her state included, placed so that like lies near like; φ is trained |
| Σ over j<t | All moments she has lived; at first none |

She hands back, as numbers without names: **f**, **r**, and the whole slope ∂Σ(**f**^out − **f**^in)/∂**x**. The part along **a** moves her. The part along **o** is what she would have the world do and cannot do herself, so it can only show. Mood is **r**, slow over hours; and since **r** is part of **m**, times of lack wake moments of lack.

*The step that makes it ecology:* the values the softmax averages are **her own earlier flows**. What is eaten decides how big the mouth will be, and the mouth decides what is eaten.

**The slope by hand.** Let α_j be the softmax weights and v_j = Σ **ρ**ₜ·(±**f**_j) what lived moment j is worth to *today's* lacks. Since ∂α_j/∂**m** = α_j(**m**_j − **m̄**),

∂/∂**m** Σ α_j v_j = Σ α_j v_j (**m**_j − **m̄**) = Cov_α(**m**_j, v_j).

Being fed is an average. Wanting is a *covariance*, between how moments differed and how well they fed her. The two can come apart.

## 2. State, trained, lived, inborn

- **State:** **r**, and all lived rows (**m**_j, **f**_j). Its richness grows with life, not with parameters.
- **Trained:** φ; those sizes in G that talk between two people touches; the spread of the error.
- **Lived:** every row. No want is written in.
- **Inborn:** the pattern of G, from the table of needs. A clock need has an inflow on "time passing", others on an event or on the sight of a chance. "Shifts others" enters because **r** is itself one of the touches. Four rows made of others (care when ill, time to oneself, meaning, not being able to sleep) are left out; 34 are given.

| Numbers | Origin |
|---|---|
| Weights of φ, spread of the error | trained |
| G for safety, being valued, own will, being able, caring, play, being understood, fairness, standing; what meets company | trained on talk, sign inborn |
| How fast company opens | about 3 to 4 points of 100 an hour (N2, one laboratory) |
| Food, water, sleep, rest, breath, passing water, passing stool, the new | inborn and measurable; *I did not open the physiology* |
| Warmth, pain, itch, one loved person, moving, clean, being ill, nausea, touch, unwanted touch, desire, foreseeable life, home, beauty, making, owning (16) | **No source for a size.** At least two each: **32 left**, counted as chosen until someone finds one |
| Camera step, width of **m**, depth of φ, fitted rows per recorded person | 4 sizes of the machine |

The lines themselves hold no chosen rate, threshold, temperature or time of forgetting.

## 3. Training

**On** recordings of two people face to face (Seamless Interaction and similar). Each of the two is run through the lines as "she", the other being **o**.

**Goal:** the likelihood of that person's own next movement given line 3. No reward, nothing about the partner's smiles. The gradient runs back through all three lines.

The recorded people bring a life we cannot see. Each gets some earlier rows and a starting **r**, fitted with the rest and *thrown away afterwards*, so that their past is not baked into φ. She begins with no rows.

**Recordings can teach** which moments count as alike, how face, voice and turn go along a slope, and the sizes of small social events. **They cannot teach** hours, bodily needs or loss. The first two come from inborn G, the last from living.

**A weakness I cannot remove:** φ could fit by placing moments where people *move* alike, the lacks explaining nothing. The test is to take **ρ** away and see whether the fit gets worse.

## 4. What comes out by itself

### 4a. She gets used to things, in both directions, and not wholly

One kind of moment, one need. The world opens it at rate s and closes it at rate b (both from G**x**). Let E be the average stored outflow, H the average stored inflow. In balance r = (s+H)/(s+H+b+E), and both flows equal J = (s+H)(b+E)/(s+H+b+E). E and H both drift toward J, so they become equal. Setting E = H = J:

E(b+s+2E) = (s+E)(b+E) → E² = s·b → **E = √(s·b)**.

The drift of E is (sb − E²)/(b+s+2E), positive below and negative above: a stable point.

- *A want grows to the geometric mean of how fast the need opens and how much the world gives.* No need, no want; no gift, no want.
- The odds of lack were s/b for a newborn. After living they are (s+E)/(b+E) = **√(s/b)**.

World generous, b = 9s: the lack stands at 1/10 first, later at 1/4. World meagre, b = s/9: first 9/10, later 3/4. Much comes to feel less full, little less empty.

An uncomfortable twin: want against gift is E/b = √(s/b). Plenty leaves a want a third of the gift; a ninth of what the need asks leaves one *three times* the gift.

*What I put in:* that lack multiplies the mouth, and that stored flows eat again. The square root and the two directions I did not foresee.

### 4b. One person crowds out a friend, and then leaves

Lack is shared by everyone she knows. A friend always meets her at whatever lack r̂ the rest of her life has left. The friend's rows settle where E = r̂(b+E), so the friend's whole mouth is b/(1−r̂) and a meeting gives r̂·b/(1−r̂).

- Someone fills her days, r̂ = .25: the friend gives .33 b. The friend has paled, having done nothing.
- That someone leaves, r̂ = .75. At the *next* meeting the mouth is still 1.33 b, but the lack is larger: 1.0 b, three times as much at once. Over later meetings it rises to 3 b.

A stranger met then can grow as large.

**The leaving itself.** At the window nearly all her moments hold that person: share q near 1, worth .06, against 0 without. The slope toward *their being there* is q(1−q)·.06:

| q | 1 | .9 | .5 | .1 | .01 |
|---|---|---|---|---|---|
| She is fed at the window (q·.06) | .060 | .054 | .030 | .006 | .0006 |
| She wants them there | **0** | .005 | **.015** | .005 | .0006 |

While they were always there she was fed and *wanted nothing*. The want arises with the first moments without them, grows, and thins out. It lies along **o**, so no movement of hers follows: it stands in her face. It never quite ends, since q falls like one over the number of empty visits. A window she avoids keeps its rows. Someone new lies elsewhere in **m** and hardly thins them.

*What I put in:* similarity decides which rows speak. The rest follows from the covariance.

**When do many live side by side?** Suppose all is at hand at once and lacks are slow. K kinds of moment sought by turns must be worth the same: Σ_c r_c y_ck = w for each. These are K homogeneous equations in n lacks and w, and in general have a solution other than zero only if **K ≤ n**: the ecologists' old bound. More live beside each other only because not all is at hand at once; each wakes at its own place, with its own person.

### 4c. She wants to go on, and the other does not

She teases. The other turns away and says no. Nothing in the lines knows what a no is; **o** has changed, and other rows speak. Take two kinds, evenly weighted: she went on, or let it be (worth 0). The slope on "go on" is ¼ of the worth of having gone on. What she lived first decides:

1. *They used to give in.* Going on closed company by .04. The slope is ¼·.04·r: she goes on, more so the longer she went without.
2. *They kept to it, calmly.* Those rows are worth 0 too. The slope wears off through emptiness, which takes many times.
3. *They sometimes gave in, sometimes got loud.* Going on also opened safety by .02. With safety open at .1 the worth is .04·r − .02·.9 = .04·r − .018. **Below r = .45 she stops, above it she goes on:** at r = .7 the slope is +.0025, at r = .2 it is −.0025. The same no is heard after a day together and not after days alone.

In every case a slope along **o** remains: *that they turn back to me*. She can stop and still be seen to want it. Movements that once brought that face round lie along **a**: she tries those.

*What I put in:* that results teach, and that lack multiplies. Not put in: where it turns over, and that stopping and wanting stay apart.

## 5. What comes out wrong

1. **A calm first no weighs nothing.** Until she has lived what follows, the rows of their ordinary face speak and she goes on. Their will counts only through her own lacks: through caring, if they look troubled. A no as something *owed* to a person does not come out.
2. **A picture of food would feed her a little.** Stored mouths eat with nothing there. For the stomach that is wrong: sight of food rather wakes hunger.
3. **Old ground changes far too slowly.** Over N rows a gap closes like N^(−λ), λ = 2√(sb)/(√s+√b)², at most ½. To halve it she must live at least *three times as long again* in the same kind of moment. Most effects of events on people are gone in one to five years (R22.3). She is faster only if φ sets the new life apart from the old.
4. **She counts minutes.** A long dull evening outweighs a short great one.
5. **She does not look ahead.** Line 3 climbs the next step. What pays only tomorrow pulls only if φ has learned to place the way near its goal, which I cannot show.
6. **With all at hand, she seeks only the best for each lack.** Students gave 20 to 25 % of their calls to the first person, 40 to 48 % to the first three (Saramäki 2014). She would be more exclusive.

## 6. How she is changed by living

Only the rows change, and through them how large each mouth is.

- **What is remembered about being fed changes the lack later.** Brunstrom 2012, 100 people, a soup bowl secretly refilled or drained. Two and three hours later hunger followed the amount *seen*, not eaten (p < .05 each); a day later the soup was expected to fill more by those who had seen more. *Against me:* straight after the meal hunger followed the amount eaten, fullness showed no effect of either, and my lines act during the meal, not hours after.
- **The people change, her way of dividing stays.** Saramäki 2014, 24 students, 18 months. Four to five in ten of the top twenty changed from one half-year to the next (my sum from their overlap), yet each one's division of calls stayed nearer to itself (.036) than to others' (.086). In 4a log E = ½ log s + ½ log b: half of a want's size belongs to *her* need, half to the person. That only leans the same way.
- **A bond thins slowly.** R10.1 (one study, speed very uncertain): gradual, a new partner makes almost no difference. R10.11: the dead are thought of after twenty years, less and less often. Both fit 4b. *Not fitting:* after a break-up feelings fade from the start (R10.2); that wanting first *rises*, as in 4b, I have not seen shown.

No size from these studies is used in her.

## 7. Nearest relatives

- **Attention.** Same softmax; but its values are read from the input. Here they are the operation's own past outputs: the memory holds what a moment did *to her in the state she was in*.
- **State-space models.** Line 2 alone is a small gated one. A fixed-size state with fixed forgetting cannot hold 4b, where what fades depends on where she goes.
- **Memory networks: Neural Episodic Control** (Pritzel 2017). Nearest in build: every experience is appended and read by similarity. But it stores estimated returns of an outside reward, and reading them never changes what is received. Here reading *is* part of the feeding.
- **Homeostatic reinforcement learning** (Keramati and Gutkin 2014). Nearest in meaning: reward is reduction of drive. There an outcome has a given effect on the body, and a separate learner discounts the future. Here the effect grows with what was lived, without reward or discount; the price is point 5 above. That present state multiplies a stored value is the idea of Zhang 2009.
- **Machine Learning as Ecology** (Howell 2019) already treats data points as species and the kernel as overlap of niches. It sorts labelled data; nobody there has needs or acts.
- **Many kinds on few resources** (Posfai 2017): trade-offs lift the bound K ≤ n. I have none.

*Ablation:* let the stored rows act only in line 3. Then she gets used to nothing, and the friend's mouth stays b. Shrink **m** to a few gauges, and no want belongs to a person.

## 8. Defend and doubt

**To the last:** stored values are her own flows, and wanting is the covariance between moments and how they fed her.

**Doubt most:** that a lack of the *body* may be eaten by memory at all. It gives 4a, and also the picture of food that fills. Next: whether training makes φ carry needs, or only copy movements.

## Sources, and how far read

- Marsland, Cui, Mehta 2020, arXiv 1901.09673: first half.
- Howell and others 2019, arXiv 1908.00868: up to the numerical tests.
- Saramäki and others 2014, 10.1073/pnas.1308540110, as arXiv 1204.5602: results, discussion.
- Brunstrom and others 2012, 10.1371/journal.pone.0050707: all but the end of the discussion.
- Keramati, Gutkin 2014, 10.7554/eLife.04811: introduction, first part of the results.
- Pritzel and others 2017, arXiv 1703.01988: up to the architecture.
- Zhang and others 2009, 10.1371/journal.pcbi.1000437: abstract, introduction (earlier reader's copy).
- Posfai and others 2017, 10.1103/PhysRevLett.118.028103: abstract only.
- R10, R17, R22 and the summary of R01 to R25: in part; their sources not opened again. Seamless Interaction: not opened.

**Sites that refused:** none. Europe PMC's service for programs gave a server error (500) for the full texts of Posfai (twice) and Saramäki (once).

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
