# HE7. Good and bad

*Designer HE7, round HE, 2026-12-29. Design only. "They" is the person she lives with. [P] = opened by me and read in part; [A] = abstract only; [F] = through our own readings. Values in sums are made up, to follow the lines, unless a source stands beside them.*

**The answer to the row.** *No, not from different paces.* Paces decide how long something is **lived.** Once it is over, they drop out of how fast its memory fades (proof in section 1). Good and bad part for another reason, already half in the page: **good has to begin in want, bad does not.** That gives both findings the right way round, without a word about good or bad. It gets the size wrong over the first weeks, and I found no way to mend that without adding something.

## 1. The idea, the lines, the signs

*What does you good can only take away what you lacked; what hurts can simply be put on top. So on a day when you have enough, a blow weighs more than a kindness. But years later the blow has gone back to nothing, where it came from, while the kindness still says: that is how much I was missing, and since then I have not been missing it so.*

$$
\textbf{(1) living}\qquad x\leftarrow\alpha(y)\odot x+\delta(y)
$$

$$
\textbf{(2) recalling}\qquad E(q)=\sum_i\operatorname{softmax}_i\!\Big(\ln|\Phi_i|-d\ln\text{age}_i+\ln\big(1+e^{\,q\cdot k_i}\big)\Big)\;\mathbf 1\!\cdot\!\big[x+\langle x_t-x_i\rangle_{\ln t}\big]_+
$$

$$
\textbf{(3) feeling and doing}\qquad \text{speed}(s\to s')=r_{ss'}\,e^{\Phi/2},\qquad \Phi=E(q_s)-E(q_{s'})
$$

| Sign | Meaning |
|---|---|
| **x** | her lacks, one per need, each in the size at which it weighs; 0 is enough |
| **y; α, δ** | what reaches her, passing time included; what it does to each need: easing takes a share, hurting adds an amount |
| **i; x_i; age_i** | a lived moment; her lacks when it began; how long ago |
| **⟨x_t − x_i⟩_{ln t}** | how her lacks have stood since then against how they stood when it began: the mean over all the time since, each doubling of that time counting the same, from the moment's own length to its age |
| **q, q_s; k_i** | how things stand, and the same with her doing s; how things stood at i, with what she did. Two trained maps |
| **E(q)** | how heavy she expects to be |
| **Φ; Φ_i** | how much lighter things look after a step than before it, whether she takes it or it befalls her: what she feels; moment i's, as it was felt |
| **r; d** | how readily people turn from s to s′; how fast age tells |

**Two changes to the page, both of which take something away.**

- *The fade inside the aftermath is gone.* There, later counted less, for each need at that need's own pace. In its place stands a plain mean over doublings (GY6's). Twenty-four paces leave this line.
- *Each memory is laid on today's lacks before the memories are averaged,* not after (GY9 had it so). The vector V goes; one number E is left.

What stays: E is a mean, so it never leaves the range of what she has lived, laid on today. Mood stays in (2) exactly: where she knows nothing, E = Σa_iF_i/Σa_i, with a_i = |Φ_i| age_i^{−d} and F_i the bracket. The page's sum of ten refusals comes out the same (section 4a).

### Why paces cannot do it

Let a moment of length *a* change a need by Δ. The change holds for a time τ; after that the need stands at its ordinary level x̄. At age T > τ write

> λ = ln(τ/a) / ln(T/a), the share of all doublings that the change filled. Then the aftermath is **v = λΔ + (1 − λ)(x̄ − x_i).**

Take a blow out of the blue: x_i = x̄ = 0, so v = λΔ. At two ages T₁ < T₂, both past τ,

> v(T₂)/v(T₁) = ln(T₁/a)/ln(T₂/a). **τ is not in it.** ∎

With a smooth fading e^{−t/τ} in place of the sharp end, ln τ becomes ln τ − .58 (for a much shorter than τ) and the result is the same. A need that comes back in an hour and one that takes a week leave stings of different *size,* which then fade in *step.* (As the page had it, it is worse: there v stops changing once a few τ have passed, for good and bad alike. That is why "they fade alike": after a few days neither fades at all.)

### What does

Lacks are never below 0, so E is never below 0. A step that felt good by g is a fall of E by g; it must have begun at E ≥ g. **Whoever was relieved had been in want.** A step that felt bad needs no such thing. ∎

1. **Fresh.** With an ordinary lack of .3, something that could take away 1.0 takes away .3. Something that adds 1.0 adds 1.0. *Bad outweighs good exactly as far as she has enough.*
2. **Old.** As T grows, λ goes to 0 and v to x̄ − x_i. For a blow out of enough that is 0. For a want that was met it is −(x_i − x̄): how far she had been below her ordinary life. That part does not fade.

| Age (a = 20 min, τ = 4 h) | λ | Blow: x_i = 0, Δ = +1 | Want met: x_i = 1, x̄ = .3, Δ = −1 |
|---|---|---|---|
| hours | 1 | +1.00 | −1.00 |
| 1 day | .58 | +.58 | −.87 |
| 2 months | .30 | +.30 | −.79 |
| 1 year | .24 | +.24 | −.77 |

*(Year: ln 12/ln 26,280 = 2.485/10.177 = .244; −.244 − .7 · .756 = −.773.)*

## 2. State, trained, lived, inborn; the numbers

**State:** x; the moments with their running mean; the picture of the other. **Trained:** both maps, r, d. **Lived:** every moment, what has become of her since, how it was felt. **Inborn:** α and δ.

| Number | From where |
|---|---|
| Maps to q and k, their level against the 1; r | trained |
| d | trained within an hour; for days **blank, 1** |
| α, δ | inborn (evidence/04). By the page's count 66 entries, **11 open** |
| How long each lack lasts if nothing more comes (τ) | no longer in (2), **but still in (1),** since passing time is part of y: about nine measured, **24 without origin.** I do not claim to have got rid of them. They only weigh less: a τ wrong by a factor of ten shifts the sting after a year by ln 10/10.18 = .23 of the blow |
| Size of each need | **24 without origin** |
| What counts as one moment, *a* | from one turn to the next, so lived. It does not fit people (section 5): **open, 1** |
| ½ | a unit |
| Felt twice as strongly, counts twice | **chosen, 1** (the page's) |
| Width of q | **chosen size, 1** |

**Chosen: one number and one size, both the page's. None of them is mine.** *Forms:* lacks add up; age by a power; nothing below enough; the 1; and, mine in place of the page's fade, each doubling counts the same. **No number says how much heavier bad is, or how much faster it fades.**

## 3. Training

**On** Seamless Interaction and similar recordings, as on the page: foretell each person's next look and turn, with their lacks unseen and summed over,

$$
\mathcal L=-\,\mathbb E\,\ln\!\int p(x)\prod_t p\big(\text{look}_{t+1},\text{turn}_{t+1}\mid x,\text{moments so far}\big)\,dx .
$$

Everything is smooth except where a lack touches 0; beyond that point a memory passes no error back for that need. Nothing is marked good or bad.

**They can teach** which moments are alike, how readily people turn, and, within an hour, whether a slight and a laugh stop counting at different rates. That is the only place where film could speak against me.

**They cannot teach** anything this row is about. The fading runs over days and years, and nobody filmed says what they had been lacking. Strangers in a studio also rarely hurt each other, so she would learn about bad moments from few and mild ones. The asymmetry comes from the floor, the floor from "0 is enough", and that is given with the needs.

## 4. What comes out by itself

### a. She wants another game, and they do not

*Her want is 1.0. When they give in, it is gone for four hours, then stands at its ordinary .3. When they refuse, it stays for a day, then .3; and the slight adds .6 for four hours. If she lets them be, the want stays for a day too. a = 20 min.*

Fresh, the brackets are 0, 1.6 and 1.0. They gave in three times, then refused ten times in one evening. This is the page's sum moved up by 1: the refusals weigh 7.57 against 3, E(pressing) = 7.57 · 1.6/10.57 = 1.146.

*After a month without a game* λ is .324 for four hours and .557 for a day:

- given in: 1 − .324 − .7 · .676 = **.203**
- let be: 1 − .7 · .443 = **.690**
- refused: .690 + .6 · .324 = **.884**

| Share of pressing, at equal habit | Fresh | A month later | A year later |
|---|---|---|---|
| They always gave in | .73 | .62 | .59 |
| Gave in three times, then ten refusals | .46 | .50 | .50 |
| They always refused | .35 | .45 | .46 |

The refusal tells against pressing by .60, then .19, then .15. The yes speaks for it by 1.00, .49, .37. **A yes lasts longer than a no.** Ten refusals hold for the evening; after a month she tries again as if she did not know. Someone who has never once given in is still listened to a little better after a year.

*Put in:* that a slight weighs, how long each thing lasts. *Not put in:* that a no wears off, and faster than a yes. *She had to live first:* at least one of each. **When does she not listen?** When they once gave in; when she wants it much; and when it is long ago.

*One more thing shows here.* What lasts in the yes (the want ends sooner or later) lasts in the refusal and in letting be as well. In the *comparison* it cancels. So the difference between good and bad is large in how an old thing **feels** and small in what it **teaches.** Unlearning was found equally fast for good and bad signs (d = .16, not secured; R17.9 [F]), while remembered feelings fade unequally. I did not aim at that.

### b. The last good evening

They sit together; her lack of company goes from .5 to .1 for four hours. The next day they leave for good, and her ordinary lack is 1.2 from then on.

> v = −.4λ + .7(1 − λ).

It turns from light to heavy at λ = .7/1.1 = .636, that is ln(T/a) = 3.9, after about **seventeen hours.** After a month: −.130 + .473 = **+.34.** The best evening has become the one that hurts, though nothing about it has changed.

An evening just like it, *a year before* the parting: the month since fills only .079/10.26 = .008 of its doublings. v = −.097 + .005 = **−.09.** It still does her good.

**So after a loss the last memories hurt and the early ones comfort.** And while the lack stands, the memory of the parting itself does not fade at all: v stays at +.7. *Found:* the memory of a loved one's death showed no fading advantage among Filipinos (acp.3166 [A]) and faded less than everyday bad memories among Mexicans (acp.3987 [A]). *Against:* one study found the usual pattern in death memories too (07481187.2016.1186760 [A]). For "last against early" I know no study. *Put in:* that the loss weighs on her for so long. *Not put in:* that it reaches back, and only a short way.

### c. Hurt and comforted by the same person

Someone frightens her: safety goes from 0 to 2.0. An hour later they are gentle, and it goes to 0. Someone else has only ever eased small frights of .5.

- The blow: v = 2λ, with λ = ln 3/ln(T/a). After a month 1.099/7.678 = .143, so **+.29;** after a year +.22.
- The comfort began at 2.0, and she has stood at 0 since: **−2.0, at any age.**

A frightened evening, safety 1.0. The kind one: [1 − .5] = .5. The other: comfort [1 − 2]₊ = 0; blow, fresh, 3.0, so 1.5 on average; after a month 1.29/2 = .64; after a year .61. **After a year she hardly tells them apart, and the gentle face of the one who hurt her draws her more than anyone's (0 against .5).**

I had not thought of this before I did the sum, and I do not like it. In people it is known: among 75 women who had left violent partners, how much and how unevenly they had been hurt, with the difference in power, accounted for 55 % of the differences in attachment six months later (Dutton and Painter 1993 [A]; a link, one study). *Only put in:* that comfort eases what the same person caused. No rule should be written against it; whoever builds her has to know it.

## 5. What comes out wrong

1. **Over weeks the difference is far too large.** The only study I found that followed the *same* events forward (Hu 2024 [P]: 210 students, three good and three bad events each, asked every four days) gives curves from which I work out, for day 4 against day 63: good 64.7 → 44.2, bad 48.9 → 32.4. That leaves **.68 and .66:** nearly in step, ever more slowly (d = .13 for the difference). *For the blow my line gives* ln 288/ln 4,536 = 5.66/8.42 = **.67.** *For the want met it gives .79/.83 =* **.95.** ✗ To meet .68, the lasting part would have to be 1 or 2 parts in 100. Either happy events seldom end a want, or this account is wrong. *(The .67 is no triumph: I took a = 20 min so that it fits. The shape was free, the number was not. The study's coefficients are rounded, so .68 and .66 are good to about .03.)*
2. **A moment is too short.** With *a* as one turn of five seconds the same ratio is 11.14/13.90 = .80, not .67. People's memories fade as if a moment were some twenty minutes, an event one could name. The page cuts life finer than that.
3. **Whatever began in want looks good in hindsight, also the refusal.** In 4a, after a year, recalling it at the same want leaves her at .74, below 1.0. She got over it, and the line credits the moment. Remembered events do change from bad to good about four times as often as the other way (Hoehne and Zimprich 2025 [P]), so the direction exists; the reason here is a bare return to the ordinary.
4. **When she has enough, no memory gladdens her.** Old bad things still sting (the bracket adds), old good ones do nothing (there is nothing to take away). People go on rating good memories as pleasant (about 1.8 to 2.2 of 3 in Ritchie's samples; what they lacked at the time was not asked, but it can hardly have been that very thing each time). And a present out of the blue, that met no want, is nothing. This is the page's old hole (one number, only relief), and my floor makes it deeper.
5. **Fresh memories of good are not weaker in people.** In the ten samples of Ritchie 2014 [P], good events were rated about as strong at the time as bad ones or stronger (2.51 and 2.25 in one). My line has bad ahead whenever she has enough.
6. **Late effects lose.** Someone she let be comes back an hour later and stays four. After a day that fills (ln 15 − ln 3)/ln 72 = .38 of the mean; with GY1's fade it was .88. She learns patience more slowly.
7. **Time alone forgives,** whether or not the other has changed. Nobody has tested whether that is so when one meets again (R17's own warning).

**The six faults.** Failure counts against itself (4a). Long dull hours do not outweigh: the mean is over doublings, the weight is what was felt. Ease and hurt have signs. Only real lacks enter the aftermath, so daydreams feed nobody; but they do enter Φ_i. Late effects: point 6. Blanks: none of the page's gone, and one new, the length of a moment.

## 6. How living changes her

Only by moments, and by what becomes of her after them. *Three things follow.*

- **An old feeling fades ever more slowly, never quite.** Hu 2024 [P] is the finding: linear and bending parts both secured, for good and for bad.
- **The gap between good and bad grows with the years,** since λ goes on falling: over 3 months, 9 months and 4½ years it was found larger each time (Gibbons 2011 [A]). There it stood after one day already, and in one set on the same day. For mine that needs hurts that are over within hours.
- **If her life gets worse, all of it changes colour.** Let her ordinary lack rise from .3 to .7. The want met, a year on, then says −.244 − .3 · .756 = −.47 in place of −.77; and a blow in a need that now stands at .4 says .244 + .4 · .756 = +.55 in place of +.24. *Good fades more, bad less, nothing added.* Found: people low in mood had a smaller difference (Walker 2003 [A]), as had those in depression (Hitchcock 2020 [A]) and adolescents at risk (Roe 2026 [A]); in Hu it went with well-being (rho = .29). *Against:* in Marsh 2019 [P] more depressive signs went with less fading of **both,** and no smaller difference. And these are links: low mood may do it in other ways.

**For the fresh side.** Bad outweighs good as far as she has enough, so whoever lacks much should be lifted *more* by the same good thing, and not for long, since the lack returns. Lonelier people were lifted more by small good events in their day, and it was gone by the next asking (Kang 2026 [A], 240 people). People in depression likewise (Bylsma 2011, Khazanov 2019 [A]; but no difference in Heininga 2019 [A]). *Here paces do matter:* a good day left no trace on the next day and a bad one did (Sheldon 1996, through Baumeister 2001 [P]), which fits if company is wanted again within hours and a hurt lasts longer. **That is a difference in what is lived, not in what is kept.**

*A rival explanation I cannot exclude:* people work at the bad, tell it, turn it over, and talking goes with more fading (0361073x.2021.1882026 [A]). In my lines telling helps only while the lack still stands.

## 7. Nearest relatives

- **Homeostatic learning** (Keramati and Gutkin 2014 [P], an earlier reader's copy). *Same:* good is a fall in distance from enough, and the greater the lack, the more the same food is worth. *Different:* there reward is written down once, at the moment. Here the moment goes on being rewritten by what follows, so an old good can turn. There, too, hurting weighs *more* the greater the lack already is, by a bent curve with free exponents; here it weighs the same. **That is a point where the two can be told apart.** Lamers 2018 [A], where people with past depression grew more anxious after bad events, leans toward theirs.
- **GY6** had the mean over doublings, and measured from how things stood when a piece began. It concluded that good fades as fast as bad, because it let a good evening go back to nothing like a quarrel. What lasts (x̄ − x_i) was in its line and went unseen.
- **Memory with feeling in it** (Cohen and Kahana 2022, through GY9 [F]) keeps good and bad as two named cells. Here they have no name and no cell.
- **Attention:** the values under the softmax are fixed there; here they go on changing for years, and are cut off at 0 by today's lacks before they are summed. **State-space models** fold the past into one state and could not hold the last evening and an earlier one with opposite signs. **Memory networks** are told what an answer is worth.

I found no published model that makes the fading difference come out of anything. I looked with one search only.

## 8. To the last, and most in doubt

**I would defend to the last:** *good begins in want, bad need not.* It follows from "0 is enough", costs no number, and turns "is bad stronger than good?" into "how much does she have?". I would also keep the proof that paces drop out: whoever wants good and bad to fade differently need not look for them there.

**I doubt most** the lasting part, x̄ − x_i. It carries the whole difference, and it is nothing but a return to the ordinary, for which the moment did nothing. The best study says it is nearly absent over two months. *What would decide it:* the same events followed forward, with one question more, *how much were you missing this beforehand?* If good things that ended a want fade like good things out of the blue, this file is wrong.

## Sources

**Opened, each in part.** Hu 2024, 10.1016/j.ijchp.2024.100453 (introduction, methods, results, start of the discussion; not registered beforehand, college students, feeling asked eight times over). *From stored copies:* Ritchie 2014, 10.1080/09658211.2014.884138 (Table 2); Hoehne and Zimprich 2025, 10.3389/fpsyg.2025.1608751 (passages); Marsh 2019, 10.1371/journal.pone.0211147 (introduction, first results); Baumeister 2001, 10.1037/1089-2680.5.4.323 (one passage); Keramati and Gutkin 2014, 10.7554/eLife.04811 (passages on deprivation).

**Abstract only.** Gibbons 2011, 10.1002/acp.1738; Walker 2003, 10.1080/02699930302287; Hitchcock 2020, 10.1037/xge0000617; Roe 2026, 10.1111/jcpp.70191; 10.1002/acp.3166; 10.1002/acp.3987; 10.1080/07481187.2016.1186760; 10.1080/0361073x.2021.1882026; Dutton and Painter 1993, 10.1891/0886-6708.8.2.105; Kang 2026, 10.1016/j.paid.2025.113516; Bylsma 2011, 10.1037/a0021662; Khazanov 2019, 10.1016/j.beth.2018.05.008; Heininga 2019, 10.1186/s12888-018-1983-5; Lamers 2018, 10.1037/abn0000378.

**Not opened:** Walker, Vogl and Thompson 1997, the study all of this goes back to; Skowronski 2014, its review; Sheldon 1996; the full text of Hitchcock (Europe PMC's service gave an error 500, asked once). **Sites that refused:** none new.

**Rough or unchecked.** All sums by hand with a sharp end at τ. In 4a likeness, mood and the reopening of the game by chance are left out. That "equal weight per doubling" is right for people rests on one curve of two months, to which other flattening curves would fit as well.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
