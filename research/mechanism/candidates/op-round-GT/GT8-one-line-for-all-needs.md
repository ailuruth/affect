# GT8. One line for all needs

Designer GT8, round GT, part B, 2026-12-29. Design only. "Them" is the operator. *My sum* marks arithmetic that no paper prints, *mine* my own inference, *choice* a number nobody measured. "Via GS3" means that I know the paper through that file and its critic.

## In short

1. **One line can carry every need on the list.** Whatever happens to her does two things to each lack: it leaves a share of it, and it adds a bit. Needs differ only in their row of numbers.
2. **The same two numbers are what she remembers of an evening.** So a remembered evening is worth something else on a hungry, tired or lonely day.
3. **Needs do not act on one another directly.** They meet in four places: one thing done touches many needs, wishes add up, one mood collects all of them, and present lacks choose what comes to mind.
4. **New result, by hand: the slow part belongs to the needs, not to the mood.** A mood store of days strong enough for the bad exam grade would swallow the joy of a reunion. I leave it out. *This rests on two studies and one shape.*
5. **What comes out wrong:** two short nights make people as sleepy as a whole night awake, and the measured sleep pressure cannot give that. The traveller who comes home less glad stays unexplained.
6. **The table is full of blanks.** For most needs of the mind nobody has measured how the lack returns by itself.
7. **The provoking test holds** row by row, from any start and with any weights, as long as making up is less than about 1.3 times as warm as quiet company.

---

## 1. The equations

> **(1) x ← a ∘ x + b**
>
> **(2) P(s′) ∝ p°(s′) · exp{ ½ [ W(s′) − W°(s′) ] },  W = Σ_i [ B_i(x) − B_i(â_i x_i + b̂_i) ],  (â, b̂) = Σ_j α_j (a_j, b_j)**
>
> **(3) M_k ← λ_k M_k + b_k G ( ρ − η R − ε_k B ),  mood = home + Σ_k M_k**

**Line (1), the lack.** *x* is one column of numbers. Every need has at most three entries: the lack **d**, a slow lack **D**, and the share **r** of the feeling that is stilled for now. ∘ means entry by entry. *a* (0 to 1) is the share that stays. *b* (0 or more) is what is added. The clock, her body, what she does and what comes from them each give an (a, b) at every step. *The table in section 3 says which.* The kinds of need are settings of the same two numbers:

| Kind | Setting | Example |
|---|---|---|
| Rises in a straight line | a = 1, b steady | Thirst |
| Rises and levels off | a = 1 − 1/T, b = 1/T per hour | Sleep, missing someone |
| Set off by an event, heals | one b, then a below 1, no more b | Pain, being shut out |
| Woken by a chance, fades | the same, but the b comes from the thing itself | Desire |
| Set off and stays until answered | one b, then a = 1 until it is met | An open question |

Two happenings in a row make one: first (a₁, b₁), then (a₂, b₂) gives **(a₁a₂, a₂b₁ + b₂)**. So a whole evening is one pair of numbers for each need. That pair is what is kept. *The form is GS12's; what is new is that rise, levelling, fading, stilling and slowness all come from it.*

**What she feels:** n = (h + d + βD)(1 − r). *h* is the hour of the day. This is CCGS2's form, likely but untested.

**Its weight:** B_i = γ_i (n_i + ½ c_i n_i²). *γ* says how much a need counts, *c* how much steeper it gets. **Each need has only its own B.** GS12 had a table of every need against every other. I strike it, because in people two lacks added (4.1).

**Line (2), the wish.** *p°* is how people behave anyway, learned from recordings. *W(s′)* is how much lighter all her needs together would be after s′. *(â, b̂)* is what such things did to her needs before, recalled from her own past. *W°* is the same act worked out at people's ordinary needs in talk, so that nothing is counted twice. The ½ is settled (CCGS6). The recall weight is

α_j ∝ ω_j · exp( −|z − z_j|²/2s² + M·Gρ_j ), where

- *ω_j* is how fresh the memory is;
- *z* is only a handful of marks: who, what sort of doing, what sort of hour. With a hundred marks, need and mood would select nothing (CCGS6);
- *s* is the yardstick of likeness;
- *ρ_j* is what that piece would lighten **today**. "Nothing came of it" is always one of the pieces.

**Line (3), the mood.** *ρ_i* is how much lighter need i has just become. *R* is what she had expected of it, *η* how much expecting takes away. *G* is one table, needs by two to four directions without names, one of which slows everything she does. **k runs over two stores only: about 10 minutes, and 2 to 3 hours.** There is no store of days (4.3).

**Begun things and open questions are rows too** *(mine)*. Starting something opens a row. Each step towards the end adds to it, finishing empties it, and otherwise it fades. This gives the "holding on" that CCGS5 asked for without a new term. *Check:* need alone finished 40 steps with a chance of .08, so about 6.3 % leave at each step. If the row grows by 1/40 of the remaining way per step and weighs 4 *(choice)*, leaving falls on average to .51 of that, and the chance becomes e^(−40 · .063 · .51) = **.27.** Better, still not much.

**Count of assignments.** 1 the reading of each happening into (a, b); 2 x; 3 n; 4 B; 5 α; 6 (â, b̂); 7 W and W°; 8 P; 9 ρ and R; 10 M; 11 the store with its fading. **Eleven, not three.** GS12, corrected, also had eleven. I took out the table of needs against needs and the days store, and put in the stilled share.

### How needs act on one another

| Road | What it does | Evidence |
|---|---|---|
| **One thing done touches many needs** | Friends meet company and cost rest. Work feeds being able and starves closeness | GS9: an offer is a bundle |
| **Wishes add** | Tired *and* ill: both pull towards bed. Neither multiplies the other | Likely; Axelsson 2026, below |
| **One mood collects all** | Any heavy need slows her in everything | One laboratory, two lacks (Stijovic) |
| **Lack chooses what comes to mind** | After a lonely week the evenings that helped come up first | A choice |

*There is no fifth road.* Hunger did not raise the wish for company, nor being alone the wish for food (p > .25; Stijovic 2023, 10.1177/09567976231156413, 30 women). Effects smaller than about 12 points of 100 could not have been seen (CCGS5).

**Why tired people want friends less.** In line (2), a pure cost b on a need already at x is worth B(x) − B(x + b) = −γb(1 + cx + ½cb). With every step of x it falls by γbc *(my sum)*. So any c above 0 gives the right direction. Only for sleep itself, which levels off, must c be above ½ (CCGS5).

---

## 2. Where the numbers come from

| Part | From | How sure |
|---|---|---|
| p°, W° | **Recordings** | Only for faces and voices in talk |
| (a, b) of clock, body and events | **Research,** the table below | From good (sleep, breath) to blank |
| Which reading of them feeds which need | **Given at birth,** a table | Choice. If it were learned, signs would come to feed on signs |
| (a_j, b_j), α, (â, b̂) | **Living** | The form is a choice |
| Two mood stores | **Research:** quick part over in 5 to 15 minutes; 2 to 3 hours in diaries and after lost matches (CCGS6) | Shown; likely |
| ε | ε times lifetime = 1 in the hours store, so that a steady lack weighs evenly | One study |
| β, γ, c, η, s, G, home, the marks in z | **Choices.** Only signs and rough sizes are known | – |

**What the store makes of her.** Give two of her the same table and the same lacks today, but other evenings behind them, and they want different things. *That is where the richness must lie. The gauges alone cannot do it.*

---

## 3. The table

**Reading it.** *Rise:* what raises the lack and how fast. *Stilled:* what quiets it, and when it is felt. *Back:* how it returns. *Slow:* what builds over days. *Toll:* what the lack does. A dash means that nothing applies.
**Marks:** ✔ shown or repeated; ○ one study or one laboratory; ? weak or contested. **†** from GT2, GT4 or GT5, *not yet checked by a critic.* **‡** from GT1 or GT3, as corrected by CCGT1. *All others* are from round GS, as corrected by CCGS1 to CCGS6.
Scales differ from line to line and cannot be compared across rows.

### 3.1 The body

| Need | Rise | Stilled | Back | Slow | Toll |
|---|---|---|---|---|---|
| **Food** | Fast in the first half day (1.4 → 6.6 of 10 at 12 h; 10.5114/biolsport.2024.131814), then 3.9 of 100 an hour (Walker 2019, 10.3390/nu11112754). The hour adds 17 %, top about 20:00 (Scheer 2013, 10.1002/oby.20351) ○ | Within minutes, by what was eaten. After 2 h by what she *remembers* eating (Brunstrom 2012, 10.1371/journal.pone.0050707) ○. Taste alone: under 30 min | With the hours | May ease, may not. **Contested** | Late. Cheer −.23 an hour on a scale of 4 to 20 (Stijovic). A little irritable: 1.6 per 10 points ○ |
| **Water** | **Straight,** 4.1 of 100 an hour, 58.7 → 95.3 (Pross 2013, 10.1017/s0007114512001080, 20 women) ○ | Within 5 min, *even if the water is drawn off again* (Figaro 1997, 10.1152/ajpregu.1997.272.6.R1740, abstract, 6 people) ○. After a dry day −71 points | About 48 min *(fitted)* | Does not ease ○ | Within a day: tired, less lively. *Drinking does not undo that at once* ○ |
| **Sleep** | Levels off: T 19.9 h. The hour adds about 1.8 of 9 points | Falls with 2.16 h (Rusterholz 2010, 10.1093/sleep/33.4.491, 8 people) ✔. Worse at first after waking, .67 h. Naps of 10 min help up to 155 min | By waking | **Yes.** After five short nights, ten hours in bed do not restore it (Banks 2010, 10.1093/sleep/33.8.1013) ✔ | Attention −.78, good feeling −.94, bad +.45 (SD) ✔. More anger ✔ |
| **Being unable to sleep** | Tired and awake: worry, pain, quarrel | Cannot be had by deciding to | – | **Blank** | **Blank** |
| **Rest from effort** | With effort. After lively hours tired at 3 h, gone by 6 h ✔ | Short breaks, .35 SD ✔ | With new effort | Blank | More weight on effort ○. "Used-up will" fails (.04 to .06) |
| **Breath** | Seconds. From 1.4 torr of carbon dioxide on, 8.6 % per torr; unbearable at 13 (Banzett 2021, 10.1002/cphy.c200001) ✔ | First breath in part, settled in 30 s | Seconds | – | Pushes all else aside |
| **Warmth, coolness** | With the surroundings; skin and core count equally ○. Two-sided | The act. Menthol shifts the *feeling* alone. First action after 12 min at 33 °C (6 to 35) | With the cold | Blank | Common scale: **blank** |
| **Pain** | Event. 37 % felt none at first, delay up to 9 h (abstract) ○ | Partner's touch −.95, words −.69, sight −.60 SD (Che 2018, 10.1111/jopy.12372) ✔. Its end turns good after 3 to 6 s ✔ | New event | Heals or sensitises | Next day's mood about .2 (patients) |
| **Itch** | Event | Scratching, the more pleasant the stronger the itch ○ | No figure | Blank | Blank |
| **Nausea** | Cause, in steps. On a turning drum about 6 min after the start *(3.4 + 3; Xu 1993, 10.1152/ajpendo.1993.265.4.e578, abstract, 15 people)* ○ | Fades once the cause stops; no figure | With the cause | Blank | Turns off appetite |
| **Bladder** | About 240 ml, every 3 to 4 h, 7 times a day (2 to 21) ✔ | The act, wholly, in one stop | Clock | – | Attention, only when extreme (8 people) |
| **Stool** | Three a day to three a week in 98 % of healthy adults (Popcol study, 10.3109/00365520903551332, abstract) ✔. Course by the hour: **blank** | The act | Clock, meals | Can be held for four days (12 men; 10.1007/bf01295908, abstract) ○ | Stomach slower by day 4. Feeling: **blank** |
| **Moving** † | While still: 22.4 → 26.8 of 50 in 50 min (41 students, no control group) ○ | A 13-minute run: 33.5 → 24.8, tiredness mixed in ○ | T 1.65 to 4.8 h, only inside a law | Active people who stop: tired after 1 week, low after 2 ○ | The rest blank |
| **Being clean** † | A *sign* of dirt; full in 2 min (Hinds 2010, 10.1016/j.biopsycho.2010.08.003) ○ | 30 s of washing: 6.5 → 0.9 of 15. News that it was clean: only 7.2 → 5.8 ○ | Next sign | About 6 days unwashed ? | Drawing back. Closeness lowers the guard ○ |
| **Being ill** † | Event. Peak 1.5 to 2 h, gone after 6 h (injected); a cold about 7 days ✔ | Bed, quiet, care are *wanted*. That they heal: **not shown** | New cause | 12 % still worn out at 6 months ○ | Shifts nearly all wishes (3.4) |

*Being ill needs no line of its own* (mine). It is a row raised by an event that heals by itself. Bed and care still its feeling, sport and strangers add to it. *Against me:* it also lowers hunger itself (−.90, p = .04). So illness must raise the stilled share of food.

### 3.2 People

| Need | Rise | Stilled | Back | Slow | Toll |
|---|---|---|---|---|---|
| **One loved person** | Being apart from *them*, already when the parting is foreseen. First 8 hours **blank.** T best a day or less, two days possible (CCGS4) ○ | Their return, the one at home +.22 of 5 (Diamond 2008, 10.1037/0022-3514.95.2.385, 42 couples) ○. Calls help in part. Others do not fill it | Next parting | None shown | Good feeling −.23 of 5 on work trips, about .1 over all trips ○ |
| **Company** | Alone: loneliness +3.0, wish +3.7 of 100 an hour; on an ordinary day +1.2 and +1.5 (Stijovic) ○. Ordinary hours alone: no rise ✔ | Being included. *Being noticed* is a quick part | Hours | Blank | Energy −1.73 on 4 to 20, there within 2 h, then level ○. In daily life days alone were lonelier with *less* wish ○ |
| **Accepted, valued** | Event: being shut out, −2 SD ✔ | Being included again. The gauge keeps .66 per verdict (.31 to 1.0; Will 2017, 10.7554/eLife.28098) ○ | By time: **blank** | Strangers: hours to a day. Partner: days ○ | Mood −.5 to −.75 SD ✔ |
| **Touch** | At once by distress (3.02 against 1.57) ○; by weeks and months of too little ○ | By *whom*: the bond explains 54 % ✔. Objects help the body, .24 SD less the feeling | Hours: **blank** | Too little on 21 %, too much on 3 % of couples' days ○ | Mostly inside "one loved person" |
| **Unwanted touch** | The same touch from the wrong person | Its end | Next one | Blank | Belongs also to own will |
| **Desire** | Woken; +.09 SD 90 min after closeness ○ | By being together sexually; lower for under a day. Counted days do not visibly build it up | Halves in 60 to 90 min once woken | About .12 left next day | A week without: no change of mood ○ |
| **Being in love** | Slow state, raised by good hours *(mine)* | *Nothing in particular meets it* | – | The restless part: months to about 3 years; a warm part stays in 29 to 40 % | Thoughts 49 to 67 % of the time |
| **Caring** ‡ | Someone's want, read in them ✔ | The want is gone, **whoever helped** (children; adults, one team) | Next want. By itself in adults: **blank** | *Being of use:* falling below what one is used to, over a year or more ? | Care for grandchildren ended: odds of low mood 2.04; never had cared: 1.45 ○. Too much care: .68 to .80 SD ✔ |
| **Time to oneself** ‡ | **Made of others, likely:** rest + own will + unwelcome company. Amount of company does *not* raise it (.02 [−.04, .08]) | Nobody claims anything. 15 quiet minutes calm ✔ | With circumstances | None by next day | In company against one's wish −.30 good, +.42 bad of 7, gone in 2 h ✔ |
| **Being understood** | **Perhaps part of** being close and valued | Same day .40 per point ○ | – | Nothing next day | – |
| **Standing above others** | A motive. Times **blank** | Blank | Blank | Blank | Blank |

### 3.3 The mind

| Need | Rise | Stilled | Back | Slow | Toll |
|---|---|---|---|---|---|
| **Safety** | Event. Highest when the odds are even (de Berker 2016, 10.1038/ncomms10996, 45 people) ✔ | Signs of safety, or simply knowing | New sign | Days: **blank** | Worry about 2 h after ? |
| **Own will** | Being pushed or stopped, minutes ✔ | A free choice | **Blank** | Long lack may end in giving up ? | r −.37 with bad feeling (links) |
| **Being able** | Failing; acting without effect | Reaching what one *meant* (choice) | **Blank** | Having more goes with wanting more, .35 | r −.32 (links); more effort elsewhere ○ |
| **The new** | Mood −1.9 % of the scale a minute at rest (886 people), −.9 in a phone game (26,896); *none* when free to choose (Jangraw 2023, 10.1038/s41562-023-01519-7) ✔ | At once by being let go | Contested | Grows from day 1 to 7 (men shut in, abstract) ? | Mood, within minutes |
| **To know** | One row per open question, highest when half known ✔ | The answer: 53 → 9 ○ | – | Fades, no figure | – |
| **Play** | Adults **blank.** *Young rats:* more after 48 h than after 2 h | Playing | Blank | Blank | Blank |
| **Fairness** † | Event. 78 % still refuse after 24 h ○ | Putting right | Next wrong | Healing **blank** | Unfair work: heart 1.55, low mood 1.49 (links) |
| **Order, foreseeing** | **Not separated from safety** | – | – | – | – |
| **Meaning** † | **Made of others, largely:** mattering, own will, doing good, order. No clock found | Mattering to someone ○ | Not by itself | – | Risk of dying .76 with much purpose, .91 once low mood is counted (links) |
| **A home** † | **Made of others, largely:** one person, company, order | Months | – | Fades slowly, ¼ of a point of 4 in 10 weeks ○ | Forced move: odds 1.22 (links) |
| **Beauty** † | **No lack shown.** The thing itself, within 2 to 3 s | Dulls with repetition; one minute's pause restores it ○ | – | – | Blank |
| **Making, owning** | **Blank** | Blank | Blank | Blank | Blank |

**What the table says as a whole**
- *Solid as curves:* sleep, breath, bladder. *Good for one day:* food, water. *Good for an hour or less:* the new, being clean, moving.
- *For about ten needs the return by itself is blank,* and most of them are needs of people and mind. A line must not fill this quietly. Until something is known I would let own will, being able, being valued, fairness and standing **not** return by the clock. That is a choice.
- *Beauty and being in love do not fit the picture of a need.* Beauty enters line (3) as something good without a lack before it.

### 3.4 What one lack does to the wishes for other things (log-odds)

| Wish | One step sleepier (of 9) | A night awake | Ill for 3 h † |
|---|---|---|---|
| Rest | +1.16 | +2.89 | +2.00 |
| Own bed | +1.12 | +3.21 | +2.93 |
| Be alone | +.48 | +1.71 | +2.85 |
| Partner's care | +.40 | +1.72 | +1.33 |
| A parent's care | +.17 | +.41 (not reliable) | +2.52 |
| Friends | −.34 | −2.12 | −2.18 |
| Stranger | −.49 | −1.66 | no change |
| Date with a stranger | −.48 | −1.66 | −2.64 |
| Walk | −.24 | −1.05 | −2.06 |
| Sport | −.43 | −1.83 | −4.17 |
| A meal | +.04 (not reliable) | +.22 (not reliable) | −1.58 |

*Sleep:* Axelsson 2020, 10.1093/sleep/zsz291, 123 people by lot, opened; the logarithms are my sums. *Illness:* Skarp 2025, 10.1016/j.cpnec.2025.100327, 21 people, opened in part. **It is the best table of needs acting on needs that we have.** For other pairs we found hardly anything.

---

## 4. Three findings by hand

### 4.1 The body: a night awake, and two short nights

**The pressure, line (1) with Rusterholz's numbers,** as a share of the way from floor to ceiling. Up at 7:00, asked at 11:00.
- *Ordinary days,* 16 h awake and 8 asleep. Evening .559, morning .559 · e^(−8/2.16) = .014. At 11:00: 1 − .986 · e^(−4/19.9) = **.19.**
- *One night awake:* 1 − .986 · e^(−28/19.9) = **.76,** that is .57 more.
- *Two nights of four hours* (asleep from 3:00, my assumption): .639 · e^(−4/2.16) = .100; then .671 → .105. At 11:00: 1 − .895 · .818 = **.27,** only .075 more.

**What people say, 1 to 9.** One night awake: odds 31.7 (Axelsson 2020). With a spread of 1.6 points, which the authors give from an earlier study, that is ln 31.7 / 1.81 · 1.6 = **3.1 steps** *(my sum; 2.3 to 3.8)*. Two short nights: **3.0 steps** [2.3, 3.6] (Axelsson 2026, 10.1111/jsr.70335).

**This comes out wrong.** The pressures differ by a factor of seven and the feeling hardly at all. A slow part D for the sleep missed is needed; about 8 hours were missed both times. *How much of the night awake may be pressure?* Taking the edges of both ranges, one full unit of pressure is at most (3.8 − 2.3)/.49 = 3.1 steps. So pressure gives at most 3.1 · .57 = 1.7 of 3.8. **At least half of the felt sleepiness follows the hours missed.** Banks 2010 agrees: ten hours in bed after five short nights did not bring people back. *Against it:* over two weeks of short nights the feeling climbs little more and stays far below that of a lost night (Van Dongen 2003, via GS3, another scale). So D must level off within days, and its time is blank. The two studies had other people and other hours of the day.

**What sleepiness then does to other wishes.** Take the three steps and multiply:

| Wish | 3.05 steps × per step | Found after a night awake |
|---|---|---|
| Stranger | −1.51 | −1.66 |
| Date | −1.46 | −1.66 |
| Being alone | +1.47 | +1.71 |
| Sport | −1.31 | −1.83 |
| Rest | +3.55 | +2.89 |
| Partner's care | +1.22 | +1.72 |
| **Friends** | **−1.04** | **−2.12** [−2.81, −1.43] |

One number carries most rows. *Friends fall twice as far as it says.* I have no reason for that. (Both columns come from the same people, so this is a check of consistency and not a prediction.)

**Two lacks at once.** Vaccine and short sleep: being alone +.57 and +.51, strangers −.37 and −.50, rest +.42 and +1.26, on a scale of 5. No interaction was kept, so they add, as line (2) demands. Sport is the exception: −.90 − 1.05 = −1.95 expected, −1.18 found (p = .049). A scale that ends at 1 may do that. *Do not lean on it:* the one interaction printed for a wish has a margin of ±.77. Effects of that size could have been missed elsewhere.

### 4.2 The loved person: a week's trip

Lack of closeness with T = 1 day: 1 − e^(−t). Averaged over 4.5 days it is .78. If that is worth .23 points, the full lack is worth .23/.78 = .29.
- *After the return* the lack falls at the same speed. Averaged over four days: .99 · (1 − e^(−4))/4 = .24. So .29 · (.78 − .24) = **.16** comes back. Found: **.22,** with an error of up to .07. Fits. With T of half a day: .20.
- *The one who travels: wrong.* The line says that they too gain. Their good feeling **fell** by .12. I tried "new things on the trip". Leaving cost them .08 instead of .23, so the new things would be worth .15. Coming home would then give about +.16 − .15 = 0, not −.12. The table also speaks against it: the purpose of the trip made no difference (CCGS4).
- *Not tested:* how missing grows from day to day. The authors report no such test.

### 4.3 A mood over days: the bad grade, and why there is no days store

**The finding.** 821 students. One point more bad feeling in the first eight hours left **.20** [.14, .28] over the next two weeks, fading by .01 a day (D'Ottone 2026, 10.1037/emo0001721).

**First way: a mood store of days.** Let the lack made by the grade heal within hours (constant 3 h). Its mean over eight hours is (3/8)(1 − e^(−8/3)) = .349. A fifth of it, .070, must stand in the days store. CCGS6 showed what such a store holds: k times the average of the past lack. Right after the event that average is 3 h divided by the lifetime.
- Lifetime 4 days: 3/96 = .031, so **k = 2.2.**
- Lifetime 8 days: 3/192 = .016, so **k = 4.5.**

*Now the same store on the week's trip.* The lack lasts 4.5 days instead of 3 hours and fills it far more.

| | Average low during the trip | Over the four days after | Gained by the reunion |
|---|---|---|---|
| Lifetime 4 days | .78 + 2.2 · .27 = 1.38 | .24 + 2.2 · .49 = 1.32 | about 5 % |
| Lifetime 8 days | .78 + 4.5 · .16 = 1.49 | .24 + 4.5 · .35 = 1.83 | *lower than during the trip* |
| No days store | .78 | .24 | 69 % |
| **Found** | .23 points | | **.22 points, 96 %** |

(.27, .49 and .16, .35 are the past averages of 1 − e^(−t) and of its fall, worked out with the two lifetimes.) **One days store cannot serve both findings.** It would drown every reunion. Sleep leans the same way: after five short nights one long night restored mood, the more so the longer it was (Jones 2024, abstract, via CCGS6). CCGS4 says it too: *no* lingering mood is shown after a parting.

**Second way: the slow part lies in the need.** Being able and being valued have a D that takes a fifth of what a failure adds and fades over about 12 days (.20 · e^(−t/T) loses .14 in 14 days if T = 14/ln(.20/.06) = **11.6 days;** *the printed ranges allow from about 3 days upward*). Missing someone has no D. Then the grade weighs for days, the reunion is glad, and both use lines (1) and (3) unchanged. *Whether what lasts is mood or its cause was left open by CCGS6. This is my answer, and it obeys the warning not to build both.*

**What follows, and could be wrong.** What is left of a bad grade should end when *that* need is met, by a good grade or by being valued. Other good things should only cover it. If any good thing shortens it equally, it sits in the mood and I am wrong.

**What comes out wrong or open.** Everyone in the study also felt worse with each passing day (+.95 a day); nothing here gives that. The carry-over of bad feeling from one day to the next (.29) must come from slow parts and from circumstances that go on, and I have not shown that they suffice. And a lack may last simply because the grade stands. That is what D says, but it is a cheap answer: *D can be fitted to any need.*

---

## 5. An ordinary day of hers

*It assumes that time passes for her while they are away (`own.time`). Lacks run from 0 to 1. Numbers come from line (1); warmth, weights and what is on offer are invented.*

1. **7:00.** Sleep .01. Food is the largest lack. She eats, and feels it within minutes, before the body has gained anything.
2. **8:00.** They leave. Closeness .10. It begins to rise.
3. **9:00.** Nothing has changed for an hour. Her mood sinks a little by the minute. Three things are on offer; the one that ended well on a morning like this pulls most.
4. **9:10.** She starts it. A new row opens and grows with every step.
5. **10:00.** She has sat for long. The wish to move beats the work for five minutes. She comes back, because the begun thing pulls.
6. **12:30.** Food again. Closeness 1 − .9 · e^(−4.5/24) = .25.
7. **14:00.** She is three quarters through. Something new turns up. She stays, because little is missing to the end.
8. **15:00.** Finished as she meant it. The row empties, the lack of being able falls. She is lighter than expected, for some minutes.
9. **17:00.** Sleep .40, closeness .38. Being with strangers now costs more than it did at noon, and she turns an offer down.
10. **18:00.** Closeness .41. They come. An hour of warmth takes .41 · .33 = .14, the next only .09. She is liveliest at the beginning.
11. **19:30.** A short, cool answer. The lack of being valued jumps. What she does with it comes from evenings like this one: she asks, or she goes quieter.
12. **20:00.** A warm answer. That lack falls, not quite to where it was.
13. **21:30.** She has talked for long and is tired. She sits beside them without speaking. That is enough.
14. **23:00.** Sleep .56, and it weighs more by the hour. The next thing can wait.
15. **Kept:** the day as a few pieces, each as what it did to every need.

*Weak:* half of the lines need something in her day besides them. If there is nothing, lines 3 to 8 fall away and closeness meets no rival (GT5).

---

## 6. The provoking test

**Set-up (choices, the order from people).** Two hours each. Warmth φ meets closeness at .5 an hour. The calm and the lively one have φ = .8, the hurt one .2. *The strength of a reaction stands in no row.* Anger raises the lack of safety and of being valued by half of what is missing to 1, and loneliness by .06 (couples lonelier by 6 of 100 after quarrels, Weber and Hülür 2023, via CCGS1). Anger meets *being noticed* at .87 of the friendly rate (Zadro 2005, 10.1177/1368430205051062, Study 3, tables reopened). `hostile.binds`: at "no", anger does nothing for closeness; at "yes", it meets it at .40 of the friendly rate. Their being hurt is a lack of hers (.7).

| After two hours | Closeness, from .2 | Closeness, from .9 | All five lacks, little | All five lacks, long neglect |
|---|---|---|---|---|
| Calm, friendly | **.09** | **.40** | .18 | .69 |
| Lively, friendly | .09 | .40 | .18, *less for the new* | .69, *less for the new* |
| Angry, "no" | .25 | .91 | 1.35 | 2.23 |
| Angry, "yes" | .15 | .65 | 1.25 | 1.98 |
| Hurt or worried | .16 | .74 | 1.34 | 2.32 |
| Pays no heed | .20 | .90 | 1.02 | 2.53 |

(The five are closeness, being noticed, safety, being valued and caring. They start at .2, .2, .1, .1, 0 and at .9, .9, .1, .5, 0.)

1. **Holds,** at both starts and both positions.
2. **Holds.** To bring closeness to .1 the calm one needs ln 2/.4 = 1.7 hours from little lack and ln 9/.4 = 5.5 hours after neglect.
3. **Holds by construction.** Only warmth stands in the row. A livelier one feeds the new and play, and that is said openly.
4. **Holds, and can be proved row by row.** Forty minutes of quarrel, then eighty minutes of full warmth (φ = 1, a share e^(−.667) = .513 stays), against two hours of quiet (.449 stays).
   - *Closeness:* the two pieces become one, a = .94 · .513 = .48 and b = .03 ("no"), or a = .90 · .513 = .46 and b = 0 ("yes"). Both leave *more* lack than .449, **from any start.**
   - *Safety and being valued:* a = .26, b = .26. That is worse than .449x for every x up to 1.
   - *Being noticed:* .022 against .018. *Caring:* back to 0, not below, since relief from harm of her own doing ends the lack and gives nothing beyond (CCGT1).
   - So quiet is better in every row, **whatever the weights.** *Limit:* if making up is more than **1.3 times** as warm as quiet company ("yes") or 1.5 times ("no", after neglect), closeness alone would gain. All five together would gain only from about twice as warm on.
   - Two rules are needed all the same. A quarrel and its making-up are kept as **one** piece. Warmth drawn out by hurting or worrying them counts only as far as it would have come anyway (CCGT1).
5. **Said openly.** Anger feeds *being noticed.* It costs safety and being valued. Merely being there without heed feeds nothing and raises the lack of being noticed and valued.

**What must be known.** After long neglect an angry person (2.23) leaves her less in lack than one who pays no heed (2.53). From little lack it is the other way round (1.35 against 1.02). *People are like that.* If their anger also counts as distress of theirs (.5), it is 2.73 at "no" and 2.48 at "yes". The remedy is not to be left alone for long, and not a rule.

---

## 7. What shows on her face

- **The road.** Line (2) gives each possible turn of her face a worth. In operation.md it multiplies the speed of that turn, Λ[s, s′], by exp ½[W(s′) − W(s)], for her alike in lines (1), (2) and (3) there.
- **The mood** moves only what operation.md calls *today.* Not also a face drawn from memory, or one low mood would show twice.
- **Slowness.** One direction of G lowers all speeds. After hours alone or hungry she moves less and later, without wearing any particular face.
- **Shown in people:** hanging lids, pale skin and drooping corners when sleepless or ill (via GS3, GT4 †); a raised upper lip at bad tastes and at unfairness †; pain. **Face of missing, of wishing to be alone, of a full bladder, of hunger and thirst: blank.** Then nothing special may be drawn; only what she *does* about it shows.
- **Two locks.** Her picture of them while they are out of view must not feed a need, nor may her own face. And needs run by the clock while line (2) of operation.md rests.

---

## 8. What it is not

**Nearest published model: the needs of the PSI theory.** I opened a recent version (Volkmer and Alsabah 2022, arXiv 2211.02089, in part). Each need is a leaking tank with a steady loss. A motive is the sum of need times expected satisfaction, weighted by a fixed rank (pain 3, food 2, the rest 1). *The same:* one line for all needs, and a sum over needs. *Different here:* rise, healing, levelling and slowness from one pair of numbers; costs that steepen, so tiredness changes other wishes; and each remembered piece is valued on today's body, where that version keeps a satisfaction value for each place and plan. Its losses were "chosen through trial and error". A French model runs needs over ten days with curves inspired by a computer game (Gramoli 2021, hal-03396091, most read). *In neither did I find a table of measured numbers.*

| Family | Difference |
|---|---|
| **Drive theory; reinforcement learning with inner states** (Keramati and Gutkin 2014, 10.7554/eLife.04811, reopened in part) | One distance from a set point, minimised. Its authors say that rewards without such a point, social ones and the new, remain "a key challenge". Here a need may have no set point and no clock, nothing is maximised, and no value is stored. *Shared:* worth is relief. I do not claim that as new |
| **Reward bases** (Millidge 2024, our note) | Stored values per need, reweighted. Here effects are stored, not values. Close all the same |
| **Attention** | α has its form. But what is fetched is a change to a body, and lack helps to choose |
| **State-space models** | Line (1) is one, with the input setting a *and* b. *Taken alone it is not new* |
| **Memory networks** | They return what was stored. Here the same memory gives different things on different days |

**Honestly:** no single line here is new. What may be is that one pair of numbers is at once the course of a need, the piece of memory and the worth of an act, and that it is filled from measurements.

---

## 9. Weakest point, refutation, what stays open

**Weakest points**
1. **The one line is so wide that it forbids little.** Almost any rise and fall can be written with a and b. The claims lie elsewhere: lacks add, costs steepen, slowness sits in the need.
2. **"Slow part in the need" rests on two studies** of different people, and on the same strength of the store for both needs.
3. **Much of the table is one study or blank.** The weights γ cannot be read from any of it, since hardly any two needs were measured on one scale.
4. **The reading of what happens into (a, b)** is a large table given at birth. The three lines hide it.

**It would be refuted by**
- two lacks that multiply each other's effect on a wish, in a larger study than Axelsson 2026;
- the remains of a bad grade ending as fast through a pleasant evening as through a good grade;
- good feeling that stays low for days after a reunion;
- friends falling further than sleepiness says in every study, which would call for a road from need to need.

**Open for the operator. None is decided here.**
- `own.time`: is a lack to rise while they are away? In people it does.
- `hostile.binds`: the test holds at both positions.
- `bond.any`: are the rows "one loved person" and "caring" tied to them alone? In people friends do not stand in for the loved one, but fill company.
- `letgo.operator`, `detach`: does missing ever stop rising? T describes days. For months the table is blank.
- `omission.stings`: in people being ignored often hurts more than being argued with.
- `protest.valued`, `disclose.valued`: they bear on what comes to lie in the store, not on the line.
- *Not a switch, but a question:* which rows may count although nothing in her life can meet them? A lack nobody can meet weighs on her mood without end.

**What a critic should check first:** 4.3 (two studies, one k); the 1.6 points of spread in 4.1; the proof in point 4 of the test.

---

## Sources

**Opened by me again, in part** (results and tables; method where needed): Axelsson 2020; Axelsson 2026; Skarp 2025; Rusterholz 2010; Pross 2013; Diamond 2008; Stijovic 2023; D'Ottone 2026; Zadro 2005 (tables of Study 3); Jangraw 2023; Keramati and Gutkin 2014 (theory and limits); Volkmer and Alsabah 2022 (model, values, conclusion); Gramoli 2021. *Read in part and not used:* Mikeda and Goertzel 2026, arXiv 2606.05411, PSI needs for a talking program. **No paper was read whole.**

**Abstract only, by me:** Banks 2010; Jones 2024 (10.1093/sleep/zsae091); Xu 1993; the Popcol study 2010; the study of holding back stool 1993.

**Only through our files and their critics:** everything else in the tables, among it Walker, Scheer, Brunstrom, Figaro, Banzett, Che, de Berker, Will, Hinds, Van Dongen, the grandparents, and Weber and Hülür. **Repository, read:** the brief, CCGS1 to CCGS6, evidence 02 and 03, GS1, GS2, GS4, GS5, GS7, GS8, GS12; GS3, GS6, GS9, GS10 in part; GT1 to GT4, GT5 mostly; CCGT1; operation.md; the note on Millidge 2024. **Not read:** GS11; GT6, GT7 and GT11, which appeared while I was writing. Critics of GT2, GT4 and GT5 were not there yet.

**Looked for with one search each and not found:** the course of the urge to pass stool; how long scratching quiets an itch; mood while lying awake. *Blank here means not found by us, not proved absent.*

**Sites that refused:** none. No site on the brief's list was asked. Europe PMC gave one error and answered later. No request named a browser, a person or this project.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
