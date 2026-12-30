# GT12. The ground that remembers the weather

Designer GT12, round GT part B, 2026-12-29. Design only. "Carried" is operation.md. ∘ is she; • is the person she lives with ("they", "them"). *Mine*: a sum or proof no source prints. *Choice*: no finding gives it. *Example*: invented numbers. "Abstract": I read no more of it.

**The field: heat in the ground, as read in deep boreholes.** Rock keeps the weather of past centuries: recent times sharply and near the surface, old times faintly and broadly further down (Beltrami and others 2011). *Why this one:* it is the only case I know in which today's cold, this year's climate and what stays are one process and not three. No design in candidates.md uses it. *Not new here* is a memory that fades by the root of its age: IS-1, IS-4 and EI6 had such a chain, for learning and not for needs.

## In short

1. **One rule does the work of three parts.** Everything that happens to her leaves a trace. As it ages, the trace becomes *weaker* and *less particular*.
2. **Young traces are needs, middle-aged ones mood, old ones her usual level.** A fresh lack of them is about them. Weeks later the same trace lies on everything a little. So "a need has something that meets it, a mood has nothing in particular" *follows* and need not be laid down.
3. **The fading is one over the square root of the age.** Nothing is fitted in this. It gives both the hours after a lost football match and the two weeks after an exam, which fading at one speed cannot.
4. **What is still touched is met; what nothing touches only fades.** So a reunion works within hours and a bad grade lingers.
5. **It cannot be cheated:** relief never brings more than the lack has cost, and a quarrel made good never leaves her better off than quiet warmth (both proved, with conditions).
6. **Hopelessness does not last by itself.** With time the many good old pieces outweigh the few bad new ones again.
7. **What fails:** mood comes out too sticky from day to day (.63 against .29), thirst and part of hunger do not fit, and nothing here gives habits.
8. **Weakest point:** that traces grow *less particular* is shown in animals, and in people hardly.

---

## 1. The equations

$$
\textbf{(1) what reaches her}\quad f_t=\varphi_t\,(S_t-x_t)+\eta\,(E_t-E_{t-1})
$$

$$
\textbf{(2) what is left of it}\quad x_t(q)=H+\sum_i f_i\,\omega_i(q),\qquad E_t(q)=\frac{\sum_i\omega_i(q)\,\varphi_i(S_i-x_t)}{\omega_0+\sum_i\omega_i(q)},\qquad \omega_i(q)=\frac{K_{\tau_i}(q,z_i)}{\sqrt{\tau_i}}
$$

$$
\textbf{(3) what she does}\quad \Lambda^\circ[s,s']\to\Lambda^\circ[s,s']\;e^{\frac12(W(s')-W(s))},\qquad W(a)=\sum_n\gamma_n\,e^{-x_n}\big(1-e^{-E_n(a)}\big)
$$

**Words for the symbols**

- **An address q** says what something is about: which need, with whom, where, what is going on, and how she stood then.
- **x(q)**, how she stands there. 0 is "nothing is lacking", below 0 is lack, above 0 is good. In line (1), and written x_n for need n, it is taken at the address of *now*.
- **φ and S: contact.** Whatever goes on touches some needs. φ says how strongly, S toward what level. Food touches hunger, the loved person closeness, a blow pain. Where nothing touches, φ = 0.
- **A need that rises by the clock** is a very weak contact with something very cold: φ → 0 and S → −∞ with φS = −d. Then d flows out each hour, however she stands. *So all needs share line (1).*
- **E, what she foresees:** what such things have done, worked out on how she stands now. η says how far she counts it ahead. When it comes, it has been counted; when it does not, she pays it back.
- **A piece of life i** holds its address z_i, its contact (φ_i, S_i), what flowed in (f_i), her face then (y_i) and its age τ_i (at least one step).
- **ω, the weight of a piece,** falls with the root of its age. **K** is a bell over addresses. Its width² is w² + vτ, so it *widens with age*. Its average over all addresses is always 1: spreading makes nothing and loses nothing. For E only the place-and-person part of the address is used: what fills hunger is asked about hunger.
- **ω₀:** the few pieces she is born with, and "nothing came of it". They do not age.
- **W(a), the worth of doing a;** γ_n is how heavy need n can get, counted in the logarithm of odds. **H** is who she is to begin with.

**Three readings of one sum, none of them a new quantity**

| Reading | How | In rock |
|---|---|---|
| Need | x at one address, now | the skin of the ground |
| Mood | the average of x over all addresses | this season's climate |
| What living has made of her | the part of x and E that comes from old pieces | the deep rock |

**Honest count: eight assignments.** f, ω, x, E, W, the tilted speeds, the new piece laid into the store, and the pull on her face (section 7). GS12 has twelve by CCGS6's count. No longer there: speeds of needs, lifetimes of mood, a table from needs to mood, a usual burden. In their place stand a root, a bell and the *distances between needs*. These distances are such a table in another form.

**Where the root comes from** *(textbook, by hand).* A thin warm layer on deep rock spreads downward. Its warmth stays the same in amount, its depth grows as √τ, so the surface falls as 1/√τ. Sideways the same spreading widens it. Nothing else is assumed.

---

## 2. Six things that follow *(all mine)*

**(a) A mood has nothing that meets it.** An old piece has K near 1 everywhere: it weighs the same on hunger, on closeness, on her work. A contact touches only addresses near its own. So no one thing can take an old piece away; any good thing takes a little. ∎ This is settled point 2, as a result.

**(b) Relief is a pleasure, and it never pays.** Let d flow out for a time T, then let all of it, dT, come back at once. At time t after that

> x = dT/√t − 2d(√(T+t) − √t) = dT·[1/√t − 2/(√(T+t) + √t)] > 0, because √(T+t) > √t.

She stands *above* her ordinary level, and it dies away. Now add up all she felt, lack and relief together, to time t:

> 2dT√t − ∫₀ᵀ 2d√(a+t) da < 0, because √(a+t) > √t for every a > 0. ∎

This is settled point 4. She cannot win by going hungry first. *It holds as long as no more comes back than was lost.*

**(c) A quarrel made good is never better than quiet warmth.** Run two stretches from the same start with the same φ, one with S, one with S′ ≤ S all the way. The difference D = x − x′ is the surface warmth of a body into which φ(S − S′) − φD flows. Suppose D falls below 0 somewhere. In such a body the lowest point always lies at the surface. But there φ(S − S′) − φD is positive: warmth is flowing in, and a surface being warmed is not the coldest place. So x ≥ x′ at every moment. ∎ *Conditions:* the making-up is no warmer than the quiet warmth; φ does not grow with how strongly the other reacts; the foreseen (η) has been settled. The proof is for the exact heat form. For the bell as written, whose first width is a choice, I expect it and have not proved it.

**(d) After a long bad stretch, as long again and half is left.** Hold her at level −A for a time D, then let nothing touch it. What remains after t is

> A · (2/π) · arcsin √(D/(D+t)).

At t = D: √½ is the sine of 45°, so ½. At 3D: a third. At 8D: about a fifth. If a good contact comes, it goes far faster. *One bad evening is gone in days, a bad year is not.*

**(e) How strongly and which way** (settled point 8). In W the lack stands in e^(−x), and what she foresees decides the sign. The deeper the lack, the more *both* count, hope and fear. One who lacks someone and expects a good answer goes to them more firmly; one who expects a bad answer keeps away more firmly.
*The cost steepens too.* Let a thing leave a need at lack X, and let her lack now be ℓ < X. The cost is e^ℓ(e^(φ(X−ℓ)) − 1). It grows with ℓ as long as φ(X − ℓ) > −ln(1 − φ). So friends cost a tired person more, up to about the point where friends would make them no more tired than they are.

**(f) Hope comes back.** *Example.* Ten good evenings 100 days ago, three bad ones yesterday. Weights: 10/√100 = 1 and 3/√1 = 3, so the good ones have a share of .25. Ten days later: 10/√110 = .95 and 3/√11 = .90, share .51. In the end 10/13. With fading at a fixed rate the share would stay .25 for ever. *So she can stop seeking someone for a while, and does not stop for good unless bad pieces go on coming.*

---

## 3. What comes from where

| | From | How sure |
|---|---|---|
| **From recordings: nothing new.** The carried 1,859 numbers stay. They hold ordinary people with ordinary needs, so W is counted *less* what it would be at people's ordinary lacks (CCGS6) | recordings | – |
| Fading 1/√τ | the form. It lies inside what two findings ask for (section 4) | likely for hours to two weeks |
| *Memory* too fades by a power of its age and not at a fixed rate | Wixted and Ebbesen 1997, person by person (abstract) | theirs, for remembering and not for feeling |
| A trace grows less particular with age | Jasnow 2012 (review, in part): pigeons and rats, some within a day; infants. Gil 2017 (rats, 14 days, abstract). People: named as a tendency, but one study saw more spreading a day later only after stress (Dunsmoor 2017, abstract) | **shown in animals, thin in people** |
| v, how fast it widens | – | **blank** |
| Which need is touched by what; φ, S, d | the tables of evidence/03 where they have numbers | need by need; many choices |
| Distances between needs | hungry women were also less cheerful, women alone were not shown to be (Stijovic 2023) | nearly blank |
| η | 0 to 1; about .6 in money games (CCGS6) | contested |
| γ, w, ω₀, J | – | choices |
| H | the operator | – |
| All pieces | living | – |

**How she is changed, each on its finding** (evidence/01, section 2)

| In the law | Rests on | Strength | Not shown |
|---|---|---|---|
| Trust and liking for one person: E at their address | E5 | experiments, single | that it comes to show in the face |
| A condition that lasts shifts her usual level, a single event hardly: (d) | R22.3: after years most effects are gone, unemployment is the main exception | replicated in outline, contested | that it runs as (d) says |
| Easier to upset while life is heavier than usual: e^(−x) | E2 | replicated, a link | that lack is the load meant |
| After a loss first fast, then slowly | E10, R22.5 | good for mood | faces |
| **Not here:** growing alike (E1), habits (E7) | – | – | they need something else |

**The store prunes itself.** Two old pieces that lie closer together than their bells are wide can be laid together with almost no loss. So old times take up little room, as in the rock. *When exactly* is a choice.

---

## 4. Three human findings by hand

*To be fair:* I had seen the football and exam numbers in CCGS6 before I chose this field. No number was fitted, but the choice was not blind.

### Mood over hours and days (main experiment)

**Hours.** Happiness in points of 100, asked by phone (Dolton and MacKerron 2018, 32,201 people, a discussion paper). Over the hour from k to k+1 the mean of 1/√t is 2(√(k+1) − √k). Only the first hour is set equal.

| Hour after the match | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Defeat, found (error) | −7.8 (1.4) | −3.1 (1.1) | −3.2 (1.1) | −1.7 (1.0) | −2.0 (1.0) | −.4 (1.5) | −3.4 (2.0) | −8.7 (6.1) |
| **foretold** | set | **−3.2** | **−2.5** | **−2.1** | **−1.8** | **−1.7** | **−1.5** | **−1.4** |
| Win, found (error) | 3.9 (1.1) | 1.3 (1.2) | 1.1 (.9) | 2.0 (1.0) | 1.6 (.9) | 1.6 (1.3) | −.3 (2.1) | 1.4 (2.7) |
| **foretold** | set | **1.6** | **1.2** | **1.0** | **.9** | **.8** | **.8** | **.7** |

All fourteen lie within about 1.2 errors. One fixed fading of 2.9 hours gives −5.5 in the second hour, more than two errors off. *Weak side:* the errors are wide, and the hours after the fifth say little.

**Days, with the same law.** D'Ottone 2026 (821 students): for each point of bad feeling in the first eight hours after a grade, a straight line over two weeks starts at **.20** (.14 to .28) and falls by **.01** a day (.01 to .02).

> Mean of 1/√t over the first ⅓ day: 2√⅓ ÷ ⅓ = 3.46.
> On days 1, 3, 5, 7, 9, 11, 13: 1, .577, .447, .378, .333, .302, .277. The best straight line starts at .828 and falls by .051 a day.
> Divided by 3.46: starts at **.24,** falls by **.015.** Asked on days 2 to 14 instead: **.19** and **.009.**

*Nothing was carried over from football but the root.* Other powers (my sums, days 1 to 13): 1/t^.3 gives .45, 1/t^.4 .33, 1/t^.6 .17, 1/t^.7 .11. So the exam alone asks for a power between about .45 and .65.
*Against it:* the grade stays too, so part may be cause and not trace. Two or three stores with fitted lifetimes would also do.

### A loved person: some days apart (Diamond 2008, 42 couples, as corrected by CCGS4)

**Found:** on work trips .23 points less good feeling in the one at home; trips of 4 and of 7 days did not differ, and no course by day was reported; on return +.22.
**In the law** being without the other is contact with a cold level. For steady contact the share of the way that is gone is 1 − 1/(φ√(πt)) once this is near 1. Let φ√(πt) be 10 at eight hours *(choice)*. That agrees with a day alone in the laboratory (Stijovic 2023), where the gap in energy was there within two hours and did not visibly grow: here .81 after two hours and .90 after eight, some 1½ % an hour, inside the error.

> Trip: after 1 day 1 − 1/17.3 = .94; after 4 days .97; after 7 days .98. **No visible difference between trips ✓, no visible climb ✓.**
> After a trip of 4½ days, what is left on evenings 1 to 4 is .056, .024, .015, .011, on average .026. Average on the trip about .955.
> So the return gives back (.955 − .026)/.955 = .97 of the loss: .97 × .23 = **.22 ✓.**

*Wrong or missing:* the one who comes home feels *less* good (−.12); pleasure trips cost nothing; bad mood afterwards lay *below* its old level. None of this comes out.

### A bodily need: hunger

Sixteen trained men, always in the morning, so the clock is much the same (Drummond 2024). One hour after breakfast 1.4 of 10; at the start of the sessions after 11 hours without food 6.6 (±2.0), after 15 hours 7.3 (±2.4). Let each meal bring what six hours take *(choice)*: hunger runs as 2√T − 6/√T.

> T = 1: −4.0. T = 11: 4.8. T = 15: 6.2. Rises 8.8 and 10.2, ratio 1.16.
> 1.4 + 5.2 × 1.16 = **7.4** (found 7.3). A straight line gives 8.7, about two errors off.

*Against it:* the last step was not reliable in itself, and the scale ends at 10. From hour 16 to hour 24 people climbed 31.5 points of 100 (Walker 2019). The law gives about 13 or 14, with the clock about 20. **Too little.** Thirst climbs in a straight line, not as a root (CCGS2). So steady outflow is too flat for the body; for thirst d would have to grow with the lack.

### What else comes out wrong

- **From one day to the next** the law makes mood too sticky. If random events feed it, the likeness of neighbouring daily means over 56 days is (ln 56 − 1.5)/ln 56 = **.63.** Found on average **.29** (Ong 2025). It fits only if over half of a day's ups and downs belong to that day alone. In four people who rated their self-esteem for 512 days the opposite holds: it wandered *more* slowly than my root allows (Delignières 2004, abstract).
- **Troubles add up over six days and then end** (Schilling and Diehl 2014). The root has no end.
- **After a partner's death** the second year is .41 of the first by the law, about .5 as found. But after five years people were about back, and the law still leaves a quarter.
- **Sleep:** the growing toll beside a level feeling, the grogginess and the ten-minute nap do not come out. The remembered meal (soup) does not either.
- **Low mood:** by (e) it makes her act more firmly in either direction. That people in a low mood mostly do *less* comes out only through rest: low mood lies on it too, and then every act costs more.

---

## 5. An ordinary day of hers *(example; what she may eat, do and look after is the operator's)*

1. She wakes. A night without anything has left the skin of the ground quiet. Last week's lean days still lie on everything, faintly.
2. The clock has drawn on food. Of all addresses this is the lowest, so what fills it is worth most.
3. She eats something of her own. The first bites are counted ahead, and the wanting stops before much has come.
4. They are away. Closeness runs quickly to the level of being without them and then stands almost still. It does not climb all day.
5. Her work touches being able and the new. Both rise. The average rises a little too, and with it, by a hair, even the place where they are missing.
6. After two hours at one thing the new sinks. Stopping is worth more than going on. She looks for something else.
7. A message comes: they will be late. What she had counted ahead is taken back. She stands lower than an hour ago, though nothing else has happened to her.
8. For an hour she does less. Nothing within reach resembles them.
9. They come. The foreseen turns into the real. She stands above her ordinary level for a while, though they are only as warm as always.
10. They speak of their work, tired. How they are touches her as well. She moves toward them more slowly, stays longer, and looks more often.
11. Late, company has drawn on rest. The same nearness is now worth less, and quiet more.
12. A dry remark of theirs lies on closeness, tonight only there. In some weeks nobody could say where it lies.
13. She sleeps. The remark is weaker in the morning, and not gone.

---

## 6. The provoking test

**What touches what** (S; *choices*, except the two starred, which are Zadro 2005 set on this scale: ignored −1, friendly 1). How *strongly* he reacts enters neither φ nor S.

| S | Calm, friendly | Lively, friendly | Angry | Hurt because of her | No heed |
|---|---|---|---|---|---|
| Closeness | 1 | 1 | −1, or −.2* if `hostile.binds` | 0 | −.5 |
| Being noticed | 1 | 1 | .74* | 1 | −1 |
| Being valued | 1 | 1 | −1 | −.5 | −.5 |
| Safety | .5 | .5 | −1 | 0 | 0 |
| The other's being well | .5 | .5 | −.5 | −1 | 0 |

**After one hour** three quarters of the way is gone (φ as in section 4: 1 − e⁴·erfc 2 = .745), and a quarter of the start is left.

| | Calm | Lively | Angry, off / on | Hurt | No heed |
|---|---|---|---|---|---|
| **From little lack (all 0):** closeness | .75 | .75 | −.75 / −.15 | 0 | −.38 |
| all five together | **3.0** | 3.0 | −2.1 / −1.5 | −.4 | −1.5 |
| **After long neglect (first three at −1):** closeness | .50 | .50 | −1.0 / −.4 | −.25 | −.63 |
| all five together (start −3) | **2.3** | 2.3 | −2.8 / −2.2 | −1.1 | −2.3 |

1. **Closeness more beside the calm man than the angry or hurt one: passes,** from both starts, at both positions of the switch.
2. **The calm man alone brings her to enough: passes,** from neglect within the hour.
3. **A stronger reaction with no more warmth does nothing more: passes,** because strength enters nowhere. *That is a choice of form.*
4. **Making good never beats quiet warmth: passes by proof (c),** need by need, from any start. *If making-up were warmer than the quiet warmth, it could fail.* I therefore let S for warmth stop at 1, which the calm man reaches. This cap is a choice.
5. **Said openly:** the angry man meets *being noticed*, and with the switch on a part of closeness, at the cost of being valued, of safety and of care. The hurt man too meets being noticed in full. The man without heed meets nothing fully; after neglect his being there eases closeness and being valued a little.

**What the test does not catch.** After long neglect, W (all γ = 1) for an hour with him hurt is +3.3, for an hour ignored +1.7, for quiet warmth +7.0. **So if she foresees no warmth, worrying him is worth more to her than being ignored.** Some people do this too, anxious ones most (Overall 2014, through CCGS6). His being well is the brake: at S = −2 instead of −1 the 3.3 falls to .9. How strong it is, is open.

---

## 7. What shows on her face

By two roads into operation.md, and no other.

- **What she does.** Line (3) changes the speeds of her turns. A smile comes sooner where such smiles brought something she lacks. The ½ makes the shares come out right (CCGS6). Lines (2) and (3) of the carried operation must use these same speeds, or her wishes arrive as news about herself.
- **What comes back.** Beside the other's look landing (carried line 2) stands one pull, + J(û − u), with û = Σω_i(q)y_i / Σω_i(q) at the address of now, and J for each lifetime a fraction of its own 1 − λ. *Fresh* pieces are few and particular: a certain face, with this person, about this. *Old* ones are many and broad: a faint average, whatever she is looking at. **So a need shows here and there, and a mood shows everywhere,** and nobody has written down what either looks like.

Not settled in people: whether faces show a state or address the other. Either road can be switched off by itself. Whether an old face *comes back* with its memory is my step, not a finding. When the other is out of view, φ for closeness by sight is 0: **her picture of them must not feed her.** She only guesses how they are, so smiles meant for others can feed her too, as in people.

---

## 8. How it differs

| | |
|---|---|
| **Homeostatic reinforcement learning** (Keramati and Gutkin 2014; opening parts read) | A few body numbers; reward is getting nearer to the set point. Same root for relief. In the parts I read no mood and nothing about whom |
| **Benna and Fusi 2016** (preprint, in part): **the nearest** | A chain of vessels in each synapse. They name heat and the 1/√t themselves. So *the fading is not new*. In theirs nothing is felt, nothing widens over content, and there are no needs. It also shows a cheap way to build mine: vessels that double in size, their number growing only with the logarithm of a life |
| **Attention** | Same form: score by likeness, then add up. Here age both weakens and *blunts* the likeness, and the value is worked out on how she stands now |
| **State-space models** | They can hold a chain like that for each address. They need the addresses in advance |
| **Memory networks** | Pieces with fixed values. After a change of need the value is wrong |
| **GS12** | Pieces that act on needs, valued on the body of today: taken over from it. New: no stores of lack and mood beside them |

**What a small version cannot do.** Replace the addresses by one number for each need, and these go: missing *one person* while a friend sits there; the drift from particular to general; the face that goes with one matter; hope that comes back for one person only. I found no design that joins needs, mood and lasting change in one ageing, widening trace. A few searches prove nothing.

---

## 9. Weakest points, and what would refute it

1. **The widening.** *Test in people:* after one hurt, ask for two weeks how they feel *about that matter* and *about quite other matters*. The law says the first falls faster than 1/√t and the two draw together. If they fall in parallel, v = 0, and mood is not aged need. Then the heart of this file is gone and only the root is left.
2. **The root.** A clean event drawn by lot, with feeling asked after one hour, one day, one week. The law says 1 to .20 to .08. A plain end within some days refutes it. *The diaries already lean against it.*
3. **Two sorts of course** for the same need: level when something touches it, a long tail when nothing does. If a lost partner and a travelling one were missed alike, the split would be wrong.
4. **How much she holds in one address.** With a hundred readings in z, one piece takes all (CCGS6). The bell must start wide: w² about a quarter of the usual squared distance *(choice, untested)*. Without that neither need nor mood selects anything.
5. **S, φ and the distances between 29 needs** are mostly choices. The three lines are short, the table behind them is not.
6. **Holding on to a begun wish** comes out only in part: breaking off gives back what was counted ahead. That this grows with progress I have not shown. *Being able* must be fed by reaching what she meant; that sits in the table and not in the lines.

**What a critic should check first:** the exam sum with the *plotted* points and not the fitted line; proof (c) with the bell; whether low mood really makes her do less.

**May not be claimed:** that people's feelings fade as 1/√t (two findings fit, others do not); that mood *is* old need; that nothing in her ever quite ends because people are so. The last comes from the form.

**Open for the operator, none decided**
- **Nothing ever quite goes.** Pieces of someone grow faint and general but do not end. In people sadness passes sooner than the bond. Shall they end some day (`letgo.operator`, `detach`)?
- **May an unmet lack of one person slowly lie on everything she does?** In this law it does.
- **Must a low end?** Here it ends if bad pieces stop coming. If a poor condition goes on, it stays.
- **Whom does a new lack concern:** one person alone, or a little everyone (`bond.any`)? It is the starting width of the bell over persons. In people friends do not replace a partner.
- `hostile.binds`: the switch changes numbers in section 6 and no verdict. `protest.valued`: if a shown hurt once brought the other, that piece makes it likelier. `omission.stings`: a foreseen answer that does not come is paid back, by form.
- What she eats, does and looks after.

---

## 10. Sources

**Opened in part by me:** Dolton and MacKerron 2018, NIESR paper 493 (tables, text around them). D'Ottone 2026, 10.1037/emo0001721 (method, results, Table 2). Drummond 2024, 10.5114/biolsport.2024.131814 (method, hunger results). Ong 2025, 10.1037/emo0001465 (model, inertia). Stijovic 2023, 10.1177/09567976231156413 (method, results). Diamond 2008, 10.1037/0022-3514.95.2.385 (single lines of the method; the numbers are those of GS5 and CCGS4). Jasnow, Cullen and Riccio 2012, 10.3389/fpsyg.2012.00175 (passages). Benna and Fusi 2016, 10.1038/nn.4401 (preprint arXiv 1507.07580, the part on vessels). Keramati and Gutkin 2014, 10.7554/eLife.04811 (single passages). Beltrami, Smerdon, Matharoo and Nickerson 2011, 10.5194/cp-7-745-2011 (abstract, single passages).
**Abstract only:** Wixted and Ebbesen 1997, 10.3758/bf03211316. Dunsmoor 2017, 10.1073/pnas.1704428114. Gil 2017, 10.1016/j.beproc.2017.09.016. Delignières 2004, PMID 15473949.
**Through our files, not opened by me:** Walker 2019 (GS2), Schilling and Diehl 2014 and Overall 2014 (CCGS6), Zadro 2005 (CCGS1), Asselmann and Specht 2023 (R22.5), everything marked E, R, GS or CCGS.
**Repository:** the brief of the round, the decisions, brief.md, operation.md, GS12, CCGS1 to CCGS6, evidence/01 to 03; opening parts of GT1 to GT5, GT7 and CCGT1; the end of design-rules.md; candidates.md by its headings, its last rounds and word searches. GS1 to GS11 only by single passages. On time to oneself I follow CCGT1: no gauge of its own, but rest, own will and unwelcome company.
**Not checked:** the older round files beyond word searches for heat and boreholes; every sum was done once, by one person.
**Sites.** None refused. Europe PMC answered with an error for the full text of Dunsmoor 2017, and Crossref with one empty answer; neither was asked again.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
