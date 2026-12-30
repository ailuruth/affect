# GT10. What living leaves in her

Designer GT10, round GT, part B, 2026-12-29. Algebra by hand. "Them" is the person she lives with. *My sum* marks arithmetic no paper prints; *mine* marks my own reading; *example* marks an assumed value. "Via R05" and the like: known to me only through our own files. SD is the ordinary spread between people. [W] whole, [P] part, [A] abstract only.

## 1. In short

1. **Living leaves little in people, and it leaves it in a few places, each at its own pace.** I found six places with a source: how she stands when nothing presses (*home*), what she takes for granted of one person, what she takes for granted of herself with people, habits, what tastes right, and one wish (to be of use).
2. **All six can share one plain line.** A place leans toward a *share* of what she lives in, slowly, and leans back when that ends. The line is a leaky average and nothing new. What is new is the table beside it: which places have a line at all, what writes on each, how fast. **A place without a source is blank and stays still.**
3. **The needs themselves hardly change.** I found nothing that shows that living with someone lastingly changes how fast people come to miss company, sleep or food, or how fast they are met. Two exceptions, both narrow: saltiness, and the wish to be of use.
4. **Home is moved by what lasts, not by what happens.** Lasting burdens and lasting relief move it by about .13 to .18 SD over some four years. One bad week leaves nothing.
5. **A kind person does not lift her home by much.** People are more *satisfied* after moving in together, and do not *feel* better in the data I opened.
6. **"Does being moved often make one easier to move, or steadier?"** stays without a sign. Nothing goes in for it.
7. **Main doubt:** the line for home rests on the abstract of one study with 296 people. Its speed is known roughly; its end point is my choice.

## 2. The operation

**(1) What living leaves** *(new)*

> **s_k ← s_k + (Δt / T_k) · (κ_k w_k − s_k)**

- **k** counts the places in the table of section 3. What she lives by at a place is *what she was given* + *s*. The given part never moves.
- **w_k** is what she has lived in at that place: how far it stood from her starting point, in SD. It has a sign.
- **κ_k** is the share that can pass over, always below 1. **T_k** is how slowly.

**(2) How she is** *(carried: critic-CCGS6, section 3; home now moves)*

> **M_m ← λ_m M_m + b_m G(ρ − ηR − εB),  mood = home + s_home + Σ_m M_m**

M_m are her passing moods, one for hours and one for days. G is the table from needs to two to four unnamed directions. ρ is how much lack has just fallen, R what was foreseen of it, B the lack now.

**(3) What she does next** *(carried: GS12's second line, corrected; four of the places are read here)*

> **P(a) ∝ p°(a) · exp[ s_habit(a) + Σ_j (1 + s_wish,j) ( Σ_i α_i ρ_ij + s_him,j + s_self,j ) ]**

p° is how people in general begin the act a. i counts the pieces of life she has kept, α_i how much each is like now, ρ_ij how much it would lessen need j on today's body. s_habit is read only in the setting where the habit grew. **s_him** and **s_self** shift the answer she expects, only for needs that a person meets, and s_him only for that person. **s_taste** has no term of its own: it moves the strength at which a mouthful is best, inside ρ.

**Honest count.** Three equations. Assignments in them: s, M and her drawn act, three in all; one is new. GS12's body and its store add two that I do not write here. *Learned from recordings: nothing.* *Running:* six kinds of s. Two are single numbers (home, herself), one is one number per person, one is one number per setting and act, one is one number per taste, one is one number for one wish. *Given:* κ and T for each place, twelve numbers.

**Three things that hold by hand**

- *It cannot run away.* Write δ = Δt/T. Then s_new = (1 − δ)s + δκw. If |s| ≤ κW and |w| ≤ W, then |s_new| ≤ (1 − δ)κW + δκW = κW. ∎
- *It always comes back.* With w = 0: s(t) = s(0)·e^(−t/T).
- *It does not feed itself through home.* w_home reads the passing moods and not home. So a low home does not lower itself further. It can still make her do less and so lack more. That loop is slow and limited by κ, but it is there.

**Zero for home.** People always lack a little, so ΣM is a little below zero on an ordinary day. w_home is therefore ΣM less its value on an ordinary day. That value is worked out once from the needs' ordinary courses and stands still. *It is not the "getting used to a steady lack" that critic-CCGS6 struck.* That one lifted mood while the lack went on. Here a steady lack slowly makes home *worse*, as the findings have it.

## 3. The six places

| Place | What writes on it (w) | κ and T | Finding and source | How strong | What it did not show |
|---|---|---|---|---|---|
| **Home** | Mood held off the ordinary for long, up or down. Every hour counts by its length | κ/T ≈ .06 a year, *from research*. κ = .6 and T = 10 years *within the range*, **a choice** | *Lasting* difficulties raised the standing tendency to feel bad (β = .18), a lasting better life lowered it (−.13). It held for over ten years. **The mere number of events left nothing.** Jeronimus 2014, 10.1037/a0037009 [A] | **One study,** 296 people, five waves in 16 years. *A two-year study of 2,981 people did find weak, lasting traces of events, clearest for good ones* (Jeronimus 2013, 10.1017/s0033291713000159 [A]). Beside it: after unemployment, satisfaction did not fully return even with new work (Lucas 2004, 10.1111/j.0963-7214.2004.01501002.x [A], over 24,000 people) | Cause. Felt mood by the hour. Whether bad weighs more than good (.18 and .13 were not compared) |
| **Them** (what she expects of this one person) | How well the needs that they meet were met with them, against what she took for granted at first | κ = .3, T = 1.5 years: **a choice** that gives the .15 found after one year | In years in which people felt *more* valued by their partner than was usual for them, they were less afraid of being left one year later (−.13, −.15, −.16). Park 2019, 10.1037/dev0000830 [P] | 2,057 Germans, seven years, within persons. **Contested:** 1,036 couples over 20 months, "largely unaffected by relationship dynamics" (Traut 2025, 10.1037/pspp0000558 [A]) | Cause. That a stranger profits. How it goes when the good years end |
| **Herself** (what she expects of people in general) | The same, over everyone | As for home: .06 a year. **A choice** that passes one check (section 5) | A relationship that lasts raised self-worth by .31, .11 and .16 SD at the next three yearly surveys. Break-up: −.10, gone a year later. Luciano and Orth 2017, 10.1037/pspp0000109 [P] | Large, matched groups (9,069 people), young | Who begins one that lasts was not decided by lot. Marriage added nothing |
| **Habit** | 1 each time she begins the act in that setting, 0 when the setting comes and she does not | κ about .3 SD, *from research, for wished acts*. T = 21 days, *my sum* | An act repeated in one setting comes more and more by itself, fast and then levelling: median 66 days to the top (Lally 2010, 10.1002/ejsp.674 [P]) and 59 (Keller 2021, 10.1111/bjhp.12504 [P]). 18 to 254 days in the first | **Repeated.** Size .31 SD against control groups: Ma 2023, *via GN3* (meta-analysis). Only 44 of 117 people in Keller followed the levelling curve best | Faces. Unwished acts. *A smile that comes by habit is an analogy* |
| **Taste** (how strong it should be) | What the tongue meets, not what the body takes in | T at most 4.3 weeks, *my sum*. κ below 1, size **not known**. Saltiness only; all else blank | On little salt, people came to like less of it: .72 % at the start, .33 % by week 24, the same at 13, 24 and 52 weeks. Blais 1986, 10.1093/ajcn/44.2.232 [A]. *More* salt on food for four to six weeks: they liked more. The same salt in tablets: nothing. Bertino 1986, 10.1016/0031-9384(86)90155-1 [A] | **Repeated,** three trials (also Bertino 1982, 10.1093/ajcn/36.6.1134 [A]), one against. **Not sugar:** after three months sweet things tasted stronger, but were liked as before (Wise 2016, 10.3945/ajcn.115.112300 [A]) | Hunger. Anything that is not salt |
| **The wish to be of use** | Being of use, week after week | κ = .2 SD, T = 2 months, fitted by me | 702 older people, **by lot** in or out of helping at schools. The *wish* to give rose: .18, .17, .26 SD after 4, 12 and 24 months, more in those who did more. Gruenewald 2016, 10.1093/geronb/gbv005 [A and the main table] | **The only one of the six drawn by lot over years** | Whether it falls again. Anyone younger. Caring for one loved person |

**How the numbers come about** *(my sums)*

- *Home, the speed.* Five waves in 16 years lie some four years apart. With κ = .6, T = 10: .6(1 − e^(−.4)) = .6 × .330 = **.198**, against .18 and .13. The abstract does not say how far apart the waves were. T is held between 3.5 and 17 years: the slowly drifting part of satisfaction keeps .75 of itself a year (Lucas and Donnellan 2007, 10.1016/j.jrp.2006.11.005 [A], the .75 via R23), that of self-worth .94 at the age of 31 (Donnellan 2012, 10.1016/j.jrp.2012.07.005 [P]); −1/ln .75 = 3.5 and −1/ln .942 = 16.7. *Those lifetimes describe differences between people. To use them for one person is a step of mine.*
- *Habit.* 95 % of the way takes three lifetimes. 59 and 66 days give 20 and 22.
- *Taste.* Level from week 13 on: e^(−13/T) ≤ .05, so T ≤ 13/3 = 4.3 weeks.

### How much is that?

With w = 1 SD. *For home that means a life one ordinary spread heavier or lighter than usual, kept up all the time.*

| | One evening | 100 days | One year | One month after it ends | Ten years |
|---|---|---|---|---|---|
| Home; herself | under .0002 | .016 | .057 | .057 | .38 |
| Them | .0005 | .05 | .15 | .14 | .30 |
| Habit | .015 | .31 | .31 | **.07** | .31 |
| Wish to be of use | .003 | .16 | .20 | .12 | .20 |

These lie inside what evidence/01 allows: one evening far below .06 SD, some months at most .25. *Habit is the one place that reaches its end within a season, and the one that empties fastest.*

### Why not simply "being with someone kind makes her happier for good"

- **Judged, yes.** Moving in with a new partner: satisfaction .48 SD above two years before, .31 left two years later (*my sum:* .48 − .17). El-Awad 2026, 10.1111/jopy.70013 [P], 1,103 people. Most of it had come with *finding* the partner.
- **Felt, no.** In the largest pooling of studies marriage hardly touched feeling (Luhmann 2012, 10.1037/a0025948 [P], 188 publications). In Australia people felt slightly *less* good afterwards than the unmarried, by .08 SD (Anusic 2014, 10.1016/j.jrp.2014.04.009 [P]). Marriage and childbirth raised judgement and not feeling (Kettlewell 2020, 10.1016/j.ssmph.2019.100533 [P]).
- **Ten years with an understanding partner:** +.055 SD per SD on 13 questions, 12 of them about feeling, and +.027 (not reliable) with temperament and other close people allowed for (Selcuk 2016, 10.1111/jomf.12272 [P]).
- *One small study for it:* 82 older couples. Beside a partner in good spirits the tendency to feel bad fell within 18 months; beside one with little good mood it rose (Mueller 2021, 10.1111/bjop.12452 [A]).

So kindness reaches her home only as far as she lacks less because of it, over years. It reaches **s_him** within months. *Most of what a good person gives is there while they give it.*

## 4. What does not go in, and why

| Change | Verdict |
|---|---|
| **Being moved often makes her easier to move, or steadier** | **No sign.** Adults reacted a little *more* to bad days ten years on, old people already after two, and the authors argue against wear from the bad days themselves (Sliwinski 2009, 10.1037/a0017925 [P]); students did not change (Howland 2017, 10.1080/10615806.2016.1228904 [A]). Each earlier misfortune made a new one hurt *less* (−.03 to −.06 SD) and left a standing low mood of .12 SD (Kok 2021, 10.1093/geronb/gbab114 [P]). An understanding partner went with slightly less upset years later, r = −.11, via R06 |
| **Easier to upset while life is heavy** (E2) | True within persons, repeated [Sliwinski P, Howland A]. **It leaves no mark,** so it is no lasting change. Line (3) has the direction by itself, in what she expects: in a low mood the bad pieces speak louder. That she *feels* a blow more is not in the lines |
| **Growing alike in how much one shows** (E1) | One team, 25 to 38 pairs, 2003, never repeated. Nothing says which hours do it. **Reserve** (section 9) |
| **Hostile quarrels at home → more upset at quarrels** (E3) | Children of quarrelling parents, a year apart, links. *Not* two adults. If ever, it enters through **s_him**, which falls when they meet her needs badly |
| **Needs of company, closeness, sleep, food becoming stronger or weaker** | **Blank.** I found no study that followed the wish for company through years of having or lacking it. A year after losing 13.5 kg, the hormones that call for food had *not* gone back (Sumithran 2011, 10.1056/nejmoa1105816 [A], 50 people): the body's demand did not settle at the new weight. That speaks for a level that stands still |
| **Desire over the years** | Newlywed women's fell over four years, men's did not on average (McNulty 2019, via GS7). Splits people in two and gives no cause. Blank |
| **Speed of recovering from a mood** | Blank |
| **The need for one lost person fading** | People do come out of it. The *law* is open, and `letgo.operator` bears on it. See section 5, C |

## 5. Three human findings by hand

**A. A bodily need: salt** (Blais, Bertino, Wise)

- *In.* s falls to κw = .33 − .72 = −.39 points. With T = 4.3 weeks: after 4 weeks 61 %, after 13 weeks 95 %, after 24 and 52 weeks all of it. **Found:** the same at 13, 24 and 52. A shift was already seen at 4 weeks. *Right, but T was read off this very curve.*
- *Tablets.* The tongue meets nothing, w = 0, s = 0. **Right,** and not built from the size of the body's intake.
- *Salt shaken onto a low-salt diet.* The tongue still meets salt, w ≈ 0. Found: no shift (Beauchamp 1987, through the review 10.1007/s12078-015-9179-6 [P]). **Right.**
- *Sugar.* The same line says that by month three 95 % of a shift is there. Found: none in liking. **Wrong.** The table must say κ = 0 for sweetness, and nothing in the line explains why. (Only 13 and 16 people finished.)

**B. A loved person**

- *Self-worth in a relationship that lasts: .31, .11, .16.* It began somewhere between two surveys, so take .5, 1.5 and 2.5 years, and w = 1 (*example*). The slow line gives .03, .08, .13. Left over: .28, .03, .03. That is a quick part, gone within a year: better than expected, until it is expected. The slow part explains nearly all of the .16. *The sum holds only with w = 1, which I assumed.*
- *Break-up: −.10, then nothing.* The slow part fades by a tenth in a year, some .01. Nobody could see it. **Right.**
- *Relationships that ended within the year: −.03 at once.* They were new too, so the quick part should have lifted them. **Wrong.** Perhaps they were poor from the start.
- *Trust in a face: 27.3, 21.2, 15.5 points* at once, after 90 minutes, after a week (Strachan 2020, 10.1037/xlm0000752 [P], 46 people; middles of the printed ranges). So .77 and .57 stay. With one lifetime, 90 minutes would fix it: a week holds 112 such stretches, and .77^112 is nothing. **So the pieces she keeps need a quick and a slow firmness;** s_him is the slow end. *Sleeping or staying awake in the 90 minutes made no difference.*

**C. A mood over days, and over years**

- *A failed exam:* .20 below usual, a hundredth back each day (D'Ottone 2026, via CCGS6). The line back is the days mood's work, not mine. My line says what stays: the area is ½ × .20 × 20 days = 2 SD-days, times .06/365 = **.0003 SD**. Nothing. **Agrees** with "the number of events left nothing".
- *Out of work* (Luhmann): felt mood −.43 + .18 = −.25 SD at once, then +.12 − .11 = +.01 per step in the logarithm of months. **It stays down.** Line (2) with a steady lack gives a step and then a level. **Right.** Three such years leave home at .6(1 − e^(−.3)) × (−.25) = **−.04**. Lucas found an incomplete return, of satisfaction. *I have not seen the size.*
- *A partner's death* (Luhmann): felt mood −.48 + .36 = −.12, then +.16 per step. It reaches zero at e^(.12/.16) = **2.1 months** (the studies scatter from −.94 to +.52). Line (2) alone keeps her down as long as that person is missing. **Wrong:** nothing here lets a need tied to one person loosen. That gap is real, and I leave it open rather than fill it with a number.

## 6. An ordinary day of hers, after a year

1. She wakes with sleep nearly even and food low. Home stands .02 SD from where it began. Nothing she does this morning shows that.
2. The wish for food leads. She salts less than she did a year ago, *if* a year of her meals was mild.
3. By ten, company is the largest lack. It has grown no faster than on her first day.
4. They come in. Before they show anything, she expects a little more of this than of anyone else coming in: s_him, about .15.
5. So she turns to them a little sooner than she would have in the first week.
6. Something she has begun at this hour for months comes again, before the wish for it has weighed much: s_habit, .3.
7. They are tired and answer thinly. Company is met a little, being answered hardly.
8. That is less than foreseen, so her hours mood drops. s_him moves by less than a thousandth.
9. She does less of everything for a while. The slowing direction does that, not a rule.
10. In the afternoon they need something carried, and she helps. The lack was theirs and hers, and it ends when it is done.
11. Alone for two hours, tiredness goes. Company grows.
12. In the evening they talk for an hour. Two lacks fall together, her hours mood rises above the day's.
13. She lies down. The night takes tiredness and most of the hours mood. It leaves a rest of the days mood.
14. Of the whole day, every slow place has kept less than .001, except the habit, which has kept about .005.
15. A year ago today's thin answer would have cost her the same. *Living has changed what she expects and begins, and hardly what she feels.*

## 7. The provoking test by hand

*Only what lasts is tested here; what one evening does belongs to GT6 and GT9.* Measured in people: a talk partner who agrees, argues or ignores. Belonging 54.0, 25.2, 6.2 of 100; sense of being there at all 80.9, 73.6, 22.9 (Zadro 2005, 10.1177/1368430205051062, via CCGS1). Lack in hundredths, the two needs added:

| | Belonging | Being there | Sum | Against warm |
|---|---|---|---|---|
| Warm | .46 | .19 | .65 | 0 |
| Argues | .75 | .26 | 1.01 | −.36 |
| Ignores | .94 | .77 | 1.71 | −1.06 |

*Example:* a lack of 1.0 counts as 1 SD of mood, and it lasts a year.

| Man | Home after a year | s_him after a year |
|---|---|---|
| Calm and friendly, she hardly stirs him | 0 | rises, up to .15 |
| Lively and friendly | 0 | **the same.** w reads how well her needs were met, not how large the answer was |
| Angry at her | −.36 × .057 = −.021 | falls |
| Frightened, hurt or worried because of her | below 0: his distress is a lack of hers. Size not measured | not up |
| Pays no heed | −1.06 × .057 = −.060 | falls most |

**The five points**

1. *The friendly one leaves more than the angry or hurt one, however strongly they react.* **Holds** at both slow places.
2. *The calm friendly one alone can be enough.* Not decided by these lines. Over a year he is expected to be, more and more. Nothing pulls away from him.
3. *More reaction without more warmth meets no more.* **Holds:** size does not occur in w.
4. *Hurt him and make it good.* Relief averages to zero over the whole stretch, so the mean mood is that of the mean lack. During the stretch the lack was higher than in quiet warmth, and making good brings it no lower than quiet warmth does. So w_home and w_him are lower. **She ends worse off at both places.** ∎ *Two conditions: that last one, and that a quarrel and its making-up are kept as one piece.* If the making-up were kept alone, it would teach her that quarrels end well.
5. *What an unfriendly answer does meet:* being there at all, .51 more than being ignored, and .19 of belonging, at the price of still lacking .75 of it. **So against someone who pays no heed, an argument leaves her a little better off, also in the long run** (−.021 against −.060). People in the laboratory are like that. It never beats warmth. This is said, not hidden.

**The one place that can go wrong is habit.** It counts beginnings and does not ask what came of them. If she began to provoke through months without any heed, the act would come more easily afterwards, by up to .3 SD, also with a warm person. It then goes: .07 after a month. *That is what people's habits do (gym visits after a paid month: +.19 a week, +.05 and no longer reliable after a break of four weeks and later; Acland and Levy 2015, 10.1287/mnsc.2014.2091 [P]).* A way out would be that only acts that met something count. For that I found no source, so it is not in.

**Two starts.** *Little lack:* as above. *After long neglect:* home begins at about −.06 and s_him below zero, the men stand in the same order, since both lines are straight in w. The difference between the two starts fades with T. Only the habits differ.

**`hostile.binds`.** *Off:* as above. *On:* an angry answer also meets some closeness, so the angry man's w rises a little. He still stands below the warm one, as long as an angry answer meets less than a warm one, and he moves further ahead of the one who pays no heed. *I decide nothing.*

## 8. On her face

Through operation.md, by four roads. None writes on the face itself.

1. **Habit → her lifts.** operation.md gives her fifteen still lifts, how readily she begins and ends things. s_habit adds to a lift in its own setting. *This is the first change anyone could see,* within weeks.
2. **What she expects of them → the tilt of her speeds,** e^(½(R(s′) − R(s))). She turns to them a little sooner, and to a guest hardly.
3. **Home → mood → her *today*.** operation.md lets *today* stand still in her. A mood needs it to move, which touches its limits 1, 2, 9 and 15, as for every design of this round. Home then moves the middle around which *today* lies.
4. **Less than foreseen → J(û − u).** Having come to expect more, she shows a little more when it fails to come. *Direction mine, no size.*

**How visible?** Home after a hard year: −.06 SD. To see that against ordinary ups and downs of 1 SD takes about 2 × (2.8/.057)² ≈ 4,800 independent moments (*my sum*). **Nobody will notice it. They would notice ten such years.** That is how it is in people.

## 9. Where the two old forms belong now

*I could not find the two names in our files. I say how I read them, so that the coordinator can correct me.*

**"One leaf of six numbers".** I read it as the one sheet of lasting numbers of rounds GM to GQ (the count, the slow line, GO2's joined mark). Its idea: what *he shows*, more or less than usual, writes on how open and ready she is.
- **As a centre of change: nowhere.** GM4 proved that a law made only of her strengths cannot leave different marks for hurt and for warmth. "Was something met?" can, and that is w. And the sheet never had a source for *what* writes.
- **What survives of the count:** a reserve on the *lifts*, beside habit, for E1 alone. It would make her a little livelier beside a lively person. It waits for a second study.
- **What survives of the sheet:** the form. One line for all, a few numbers, each fading. Six places again, but each now has its own source, its own writer and its own pace.

**"Two quiet hours and a night".** I read it as the short clocks after which something in her is over (GN10's rest, GP9's night, GM8's quick and slow homes).
- *Two quiet hours* belong to **the needs** (tiredness going in rest) and to **the hours mood** in line (2). It is no lasting change.
- *The night* belongs to **the need for sleep**. The days mood outlives it. **It writes nothing by itself and gives no direction.** GP9 said so, and Strachan's sleepers and wakers agree.
- *GM8's two homes* belong in **the store of pieces**, as its quick and its slow firmness (section 5, B).

## 10. What it is like, and what it is not

**Nearest, opened.** (a) *For the line:* the three-part models of people's differences: a fixed part, a slowly drifting part, a passing part (Donnellan 2012 [P]; for attachment, Fraley 2011, 10.1037/a0024150 [P], where models with a fixed part beat models without). They *describe* how alike a crowd stays. They do not say what moves one person. That is w. (b) *For the whole:* Keramati 2017, 10.1037/rev0000046 [P], where reward is the lessening of a bodily lack and use of a drug slowly moves the very level the body asks for, within bounds; without the drug it returns. The nearest, and in rats. *Differences:* there one level moves, up with use, and a raised level asks for more. In mine most levels stand still by default, writing goes both ways, and home sinks under lack and does not ask for more.

- **Drives, reinforcement learning with inner states:** there, experience changes what an act is *worth*. Here the store does that. s changes who weighs it. Nothing in s is learned to raise a sum of reward.
- **Attention:** α in line (3) is a kind of attention over pieces of life. s is not looked up. It is always on.
- **State-space models:** line (1) *is* one with a few fixed slow modes. **Taken alone it is not new.** Two things are unlike: the modes are tied to a given person who never moves, and their sizes and speeds come from studies of people and not from fitting.
- **Memory networks** keep what happened. s cannot say what happened, only that it was long.

## 11. Given, lived, chosen

| | |
|---|---|
| **From recordings** | Nothing. They last minutes to hours |
| **From research** | That the six places move, and which way. Home's speed (*one study*). Habit's pace (*repeated*). Taste's pace (*repeated*). Size and pace of the wish to be of use (*by lot, one study*) |
| **From living** | Every s |
| **Choices** | κ and T apart from each other for home, herself and them. That *herself* takes home's numbers. That bad and good count alike at home. That w is averaged by the clock. That s_him goes to no one else, though some passes over in people (Dugan 2022, via R03). That blank means zero |

## 12. Weakest points, refutation, open

**Weakest**
1. *Home* rests on an abstract. In it the *burden* was rated, and w here is her *mood*. That mood is what carries the burden into home is mine.
2. *Them* rests on one within-person study against one that found next to nothing. κ = 0 there is an honest value.
3. *The line is straight.* It counts ten hours in one day like ten hours over ten days. In learning, spread lasts longer (E9, via evidence/01). For s_him this is probably wrong.
4. *Blank means zero* understates her. For most needs nobody has looked, and I say "we found none".
5. *A year of hers is not a year of theirs.* If she lives only some hours a day, every year here becomes several.

**What would refute it**
- A repeat of Jeronimus with felt mood by the hour, in which years of burden leave nothing once they end: then home stands still.
- A study in which *one* event moves home for good while life around it stays as it was: then the leaky average is wrong. Fraley 2021 (10.1037/pspi0000326 [A]) comes near for attachment: half of the events moved people at once, a quarter lastingly.
- Years of plenty or want of company that change how *fast* it is missed: then the blank in section 4 goes.
- Taste for salt that shifts with tablets.

**Open for the operator, none decided**
- *Any lasting floor.* Line (1) gives none. Its own bound is κW: at κ = .6 a life one SD worse than ordinary would lead her, after decades, to −.6. In people nobody has shown a floor.
- *May she sink?* If her days hold less than people's ordinary days, home goes down slowly, whoever is kind to her.
- *What happens while she is off* (`own.time`): the lines need a clock. By the calendar, habits fade while she is off; by her own hours, they wait.
- *Whether a missed or lost person loosens* (`letgo.operator`), and whether hours without them write on s_him (`omission.stings`).
- *Who she is to begin with:* the given part at every place.

## 13. Sources

**Opened by me in part** (results used, often method and discussion): Luhmann 2012; Anusic 2014 (Australia); Kettlewell 2020; El-Awad 2026; Hudson 2017, 10.1177/1948550616662129 (a third to under a half of the differences in what people feel on a day is lasting; no drift to be seen over two years; no number taken); Donnellan 2012; Sliwinski 2009; Kok 2021; Selcuk 2016; Park 2019; Fraley 2011; Luciano and Orth 2017; Strachan 2020; Lally 2010; Keller 2021; Acland and Levy 2015; Gruenewald 2016 (abstract and results table); the salt review of 2015; Keramati 2017 (not its appendix with the full equations).

**Abstract only:** Jeronimus 2014; Jeronimus 2013 (*speaks somewhat against point 4 of section 1*); Lucas 2004; Lucas and Donnellan 2007; Traut 2025; Mueller 2021; Fraley 2021; Howland 2017; Blais 1986; Bertino 1982 and 1986; Wise 2016; Sumithran 2011. **None read whole.**

**Only through our files:** Zadro 2005; D'Ottone 2026; Ma 2023; McNulty 2019; Dugan 2022; E1, E3 and E9 of evidence/01. From this round I used GT1 (its pointer to Gruenewald). I looked at GT3 and took nothing over: it finds changes through months of crowding, mixed with poverty and having no say.

**Not found or not reached:** the full texts of Jeronimus 2014 and Lucas 2004; any study that followed the strength of the wish for company through years, after a short search.

**Sites that refused:** none. Europe PMC answered some requests for full texts with an error; one paper then came through the National Library of Medicine's own open interface. No site on the brief's list was asked. No request named a browser, a person or an address.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
