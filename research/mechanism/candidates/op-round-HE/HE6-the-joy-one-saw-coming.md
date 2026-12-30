# HE6. The joy one saw coming

*Designer HE6, 2026-12-29. "They" is the person she lives with. [P] read in part, [A] abstract only, [E] from our evidence files. Values in sums are made up unless a source stands beside them.*

## 1. The idea

*A joy has two halves: things look lighter, and things are lighter. If it takes you by surprise, both come at once; if you saw it coming, you had the first half while you waited, and the second is still whole when it comes. And you feel neither against a moment ago but against how it usually is, which is why what stays wears out and what goes and returns does not.*

### Where the page loses it

The page feels the step in x + V, what she lacks and what she expects to become of it. When a foreseen joy comes, x falls by 1 and V rises by 1, and the sum stands still. That sum is right for *doing:* nobody should want what is already certain. It is wrong for *feeling.* Two things moved, and adding them hid both. A step has a second fault: from its second minute an evening together is felt as nothing.

So I keep the two apart, and compare them with the usual instead of with the moment before.

$$
\textbf{(1) living}\qquad x\leftarrow\alpha(y)\odot x+\delta(y)
$$

$$
\textbf{(2) looking ahead}\qquad o_s=\Big[\,x+\sum_i p_i(q_s)\,\langle x_t-x_i\rangle_{t>i}\Big]_+,\qquad p(q)=\operatorname{softmax}_i\big(\ln(1+e^{\,q\cdot k_i})-d\ln\text{age}_i\big)
$$

$$
\textbf{(3) feeling and doing}\qquad \text{speed}(s\to s')=r_{ss'}\,\exp\tfrac12\!\sum\,(F_{s'}-F_s),\qquad F_s=\sum_i p_i(0)\,(x_i,\,o_i)-(x,\,o_s)
$$

| Sign | Meaning |
|---|---|
| **x** | her lacks, one per need, each in the size at which it weighs; 0 is enough |
| **y; α, δ** | what reaches her, passing time included; what that does to each need at first touch |
| **i; age_i** | a lived moment, from one turn (hers or theirs) to the next; how long ago |
| **x_i, o_i; ⟨x_t − x_i⟩** | what it keeps: her lacks then, her outlook then, and how her lacks have stood since, later counting less at the pace at which each need comes back. This last goes on changing |
| **o_s** | her outlook with her doing s: the lacks she expects |
| **q_s, k_i** | how things stand with her doing s, and how they stood at i: both faces, what is there, x, and F, the whole table. Two trained maps |
| **p(0)** | the same recalling with nothing asked: all she has lived, by age alone. It gives **the usual** |
| **F** | her feeling: a table with a row for each need and two columns, *how it is* and *how it looks,* each against how it usually is. Above 0 is lighter |
| **Σ** in (3) | over the whole table |
| **r; d** | how readily people turn from s to s′; how fast age tells |

*Counted honestly:* three equations, in which p and F get their names. The page's factor |Φ_i| is gone.

**Doing is unchanged.** x and the usual are the same for s and s′, so Σ(F_{s'} − F_s) = Σ(o_s − o_{s'}), the page's own difference. **Feeling is the table, wanting is what is left of it when two tables are subtracted.**

**The 1 in (2)** is e^{0·k}: the empty question, always asked along with the real one. So the page's mood stays where it was, and the usual needs no new form.

### How much less is the foreseen felt?

Take a need that refills by its own clock, x(u) = 1 − e^{−λu} after being met. The outlook is the mean of x ahead, weighted by the same pace: ∫λe^{−λu}(1 − e^{−λu})du = 1 − ½ = ½.

| | *how it is* | *how it looks* | together, when it comes |
|---|---|---|---|
| unforeseen | 1 → 0 | 1 → ½ | 1.5 |
| foreseen | 1 → 0 | ½ → ½ | **1** |

**Two thirds.** For a good thing that stays, the outlook moves by the whole 1, and it is **one half.** In general 1/(1 + c), where c is how much of the thing is still there in what she looks ahead to. Never below a half, never nothing, and no number was chosen. ∎ *The shorter a joy, the less is lost by seeing it coming:* the first sip keeps more than the pay rise.

### And how long does it last?

It wears as the usual catches up. With d = 1 (the page's blank value) and a turn every five seconds (mine), a stretch of the last n turns holds the share s = (ln n + .58)/(ln N + .58) of the usual. In a life of one year N = 6.3 million, and the lower term is 16.2.

| It has been so for | a turn | a minute | an hour | a day | a week | a month |
|---|---|---|---|---|---|---|
| used up | .06 | .19 | .44 | .64 | .76 | .85 |

Looking forward wears out like this too. **So surprise and getting used to things are one operation:** being compared with a minute ago and being compared with last month are the young and the old end of one sum.

## 2. State, trained, lived, inborn; the numbers

**State:** x, both faces as read, the present moment. **Lived:** the moments with what each keeps. **Trained:** the maps to q and k, r, d within an hour. **Inborn:** needs, their clocks, first touch (evidence/04).

| Number | From where |
|---|---|
| maps to q and k; r | trained |
| d | trained within an hour. **For days blank;** 1 in my sums |
| α, δ | inborn; by the page's count 11 of 66 entries open |
| size of each need | **24 without origin,** as on the page |
| pace at which each aftermath fades | **24 without origin,** as on the page |
| ½ | a unit |
| width of q | **chosen size, 1** |
| *felt twice as strongly, counts twice* | **gone** |

**Chosen numbers: none; one chosen size; five forms** (lacks add up when she acts; age by a power; nothing below enough; the 1; that *is* and *looks* stand side by side, neither louder). **Blank: about sixty,** not one fewer. *And one price is hidden:* whoever draws her face must now read a table of 66 numbers where they had one.

## 3. Training

**On** pairs of people talking (Seamless Interaction), each with an own x, unseen and summed over, and an own store. **Goal:** foretell the next look and turn of both, by likelihood, nothing else. F stands in q and in what moves the face, so the error runs through both columns.

**They can teach** what is alike, how readily people turn, and d. *New here:* d gets a second teacher. It says how fast an old turn stops being recalled, and also how fast a smile wears off while what caused it goes on. If the two want different values, this form is wrong, and the recordings will show it.

**They cannot teach** hunger, days, or what a foreseen thing does over a week. Nor can they fully teach the kinds. Nobody wrote down what the filmed people lacked, and any mixing of rows that explains the faces equally well cannot be told from the true one. Rows are pinned only where a first touch is both visible and inborn: a face that turns away, a warm voice. *How relief in safety looks on a face, against relief in thirst, stays open.*

## 4. What comes out

*Designed for:* that the foreseen is felt, and less. What follows was not.

### a. She wants another round, they do not

*Lived first, with the page's values:* pressing worked three times (aftermath −1.0 each), letting be stands at −.3, a refusal leaves +.6. Age, the floor and the leak from mood are left out. After n refusals pressing stands at V = (−3 + .6n)/(3 + n), and its share is 1/(1 + e^{V + .3}).

| Refusals | 0 | 1 | 2 | 5 | 10 | never gave in |
|---|---|---|---|---|---|---|
| V | −1.00 | −.60 | −.36 | 0 | +.23 | +.60 |
| share of pressing | .67 | .57 | .51 | .43 | **.37** | .29 |

**Ten refusals teach, though nothing is weighed by feeling any more.** (On the page: .39.) Nor does she ever wholly stop.

*What does she feel?* Say that being crossed raises "own will" by .3.

- **The first no:** the outlook falls back from −1.0 to +.6, so *how it looks* drops by 1.6; *how it is* drops by .3.
- **The tenth:** she expected (−3 + 5.4)/12 = +.2, so *how it looks* drops by .4; *how it is* drops by .3, **as on the first day.**

**A no she did not see coming hurts by the hope as well; a no she saw coming hurts by the no alone. It never stops hurting because it was foreseen.** That she then asks less and still minds is two columns, and no single number can do both.

*Put in:* that being crossed weighs, and every size. The range from .67 to .29 hangs on those sizes, as on the page. *Not put in:* that the two hurts come apart.

**The page's worst sum.** A hundred evenings they came, then none. Each evening now weighs by its age only, and Σ1/j gives what is left of her hope: after one empty evening (5.20 − 1)/5.20 = **.81,** after three .65, after seven **.51.** The page had half after the first. If they had come only every second evening, the same shares would be left of a hope half as large: *the faithful are no longer given up sooner than the fickle.* That came from striking a factor; HE2 should judge it.

### b. What stays turns from joy into missing

The *step* when they come in is as large on the hundredth evening as on the first: x falls by as much. What moves is where on the scale it happens.

| They come in, *how it is* | before | after |
|---|---|---|
| first evening after a long time alone | 0 | **+1** |
| they are there four hours of every day, hundredth evening | −.06 | **+.94** |
| they are always there, but were out for an hour today | −.56 | **+.44** |

*Second row by hand:* seen from the start of an evening, the last ones lie 14,400 to 17,280 turns back, 31,680 to 34,560, and so on. Their weights are .18, .09, .06, .04, and .51 for the rest, together .87 of 14.9 (100 days). So **.06** is used up. *Third row:* the usual was "they are here", 0; the hour alone now holds .44 of it. An hour after they are back it holds ln 2/16.2 = .04, and the good feeling is gone. (The step is set to 1 in every row, though an hour alone in truth raises less.)

**It is not repeating that wears a joy out, but staying.** Within one evening of four hours half of it goes (8.54/16.2 = .53); by the next evening it is back. Someone who never leaves is in the end not felt at all, except when they go. Their coming back is then more than half relief, which climbs back to the usual, and only the rest is joy, which rises above it.

*Found* (I had read it before I did the sum)*:* half-hourly reports of 3,867 people showed more love for a partner after long hours apart on the same day, and "reduced (but not extinguished)" love in older marriages (R22.13 [E], abstract).

### c. Kinds that nobody named

Three things tell one feeling from another: *which needs,* *which column,* and *whether it climbs back to the usual or rises above it.*

| | Rows | *how it is* | *how it looks* |
|---|---|---|---|
| The door opens; they were hours late on icy roads | one loved person, safety | 0 → 0 | **−1 → +.4** |
| The tooth is out | no pain | **−1 → +.4** | was already light |
| A present nobody expected | several | 0 → + | 0 → + |
| They have fallen asleep on her shoulder | closeness, touch | + | + |
| | caring, *in the same moment* | a little − | + |
| Told they are ill, nothing hurts yet | safety | 0 | **0 → −** |

The first and the fourth can have the *same sum.* On the page they are one feeling. Here one is a climb back in one column, the other a want and its answer side by side. The table also stands in q, so it does something: *after a relief other reliefs come to mind, after such an evening other such evenings.* **Take the test away:** put the sum in q instead of F, and both bring back the same.

*Not used:* people's reliefs do fall into two sorts. After a **near miss** they thought more of how it might have gone, and felt more alone, than after a **task completed** (Sweeny and Vohs 2012 [A], two studies). My first two rows are these two, unasked: one runs through what was only expected, the other through what was there. *Honestly:* the lines give the two sorts, not the loneliness. That "caring" answers to someone asleep is my assumption, and "tenderness" is my word for a pattern.

**The .4** is an hour of fear in the usual (table in section 1). A long fear leaves her lighter than before for a while. A fright of one turn leaves .06: she is back, and that is all.

**The day after.** She looked forward for a week; the evening came; the next morning nothing is wrong. But that week still holds ln(129,600/8,640)/16.2 = 2.71/16.2 = **.17** of her usual outlook, and against it an ordinary day looks a little flat. *The hollow after a feast goes with how long she looked forward, not with how good it was.* *Found:* 974 Dutch holiday-makers were happier than stay-at-homes *before* the journey and, generally, no different afterwards (Nawijn 2010 [A]). The first half fits. No hollow was found; a sixth could be missed, or is not there.

### A test from outside: win and surprise

In a game, people's happiness was split into what they expected (E) and how far the result R differed from it. Taking a win as a thing that stays (c = 1), my lines give, just after the result, R in the first column and R − sE in the second:

> 2R − sE = 2(R − E) + (2 − s)E, so weight of the expected : weight of the surprise = **1 − s/2.**

Never below a half, and lower the longer the expectation has stood. *Found* (Blain and Rutledge 2020 [P], 75 people, two games): where the chances stood still, .74 : 1.32 = **.56** (± .07); where they kept changing, .94 : 1.14 = **.82** (± .09). Read backwards, s = .88 and .35.

*How much that is worth:* I had the lower bound before I opened the paper. That the steady game should lie lower I saw only afterwards. The ratios and their errors are my sums. I left out what lies beyond this one turn; it lifts the second ratio more than the first. The authors did not test this difference, and winning a point is not a need.

## 5. What comes out wrong

1. **The result always counts at least as much as the surprise.** 2R − sE is (2 − s)R + s(R − E), and 2 − s ≥ s. Students who got their exam marks were moved *more* by how the mark differed from what they had foretold than by the mark (Villano 2020 [A]). Nothing in my lines can do that.
2. **A lasting burden stops being felt.** After a month alone .15 of it is left. She still turns to company, since x drives doing, but she no longer minds. No finding allows that claim (evidence/02, section 4), and long disability and unemployment do *not* wear off (R22.2, R22.3 [E]). A good life wears off as completely: days all alike add up to neither joy nor grief.
3. **People get used to big changes faster.** The shape is right: after life events satisfaction returns along a logarithm (R22.1 [E], 188 publications). The pace is not. There each further log-month takes off .28 to .42 of the first effect (.12/.43 to .11/.26). Mine takes, in a life of thirty years, 1/19.6 = .05 of the .30 left after a month: **.17,** about half as fast.
4. **Repeating wears things out too.** Responses to the same pictures had not recovered a day later (R04.3 [E]); the pleasure of spending on oneself fell over five days (R22.16 [E]). Mine is back by the next day.
5. **One terrible night counts as one night.** That is the price of striking |Φ|. Only its likeness brings it back, never its weight.
6. **A lively hour weighs more in the usual than a still one,** since moments run from turn to turn.
7. As before: nobody is irreplaceable, nothing comes to mind unasked, supper makes the caller dear.

**The six faults.** *1, 3, 5:* not here; a failure pulls its own mean the other way, values have a sign, and the aftermath goes on. *2:* half; a dull hour without a turn is one row, but a mean by number has replaced the mean by weight. *4:* what she looks forward to is felt, and feeds nothing. *6:* untouched.

## 6. How she is changed by living

Only by moments being added. Two lasting things follow, written nowhere:

- **Her usual moves.** Whatever lasts becomes what she measures by, fast at first and ever more slowly. *Rests on* R22.1 [E], read whole by an earlier reader: 313 samples, 65,911 people, largest at once and then along a logarithm; with the wrong pace above. Good and bad did not differ in speed, nor do they here.
- **Who has had it hard feels small good things more,** since her usual is heavier. Of nearly 15,000 adults, those who had come through more adversity said they savour more; those *still in it* said less (Croft, Dunn and Quoidbach 2014 [A]; imagined scenes, a link and no cause). The first comes out. The second comes out only through the other rows: what still weighs stays in the table beside the joy, and in her outlook.

Also: a kindness takes a *share* of what is lacking, so it lifts further when more is lacking. That belongs to line (1), not to me. It fits that one stimulus is pleasant or not by inner state (Cabanac 1971 [A]), and that in depression good events lift people *more* (Peeters 2003 [A], Bylsma 2011 [A]). In Peeters bad events also moved them *less;* that does not come out.

## 7. Nearest relatives

- **Dubey, Griffiths and Dayan 2022** [P: model and first results] is the nearest. Their agent's reward is w₁ · result + w₂ · (result − expected) + w₃ · (result − a level aspired to). *Same:* what is had, what was foretold and a standard all count. *Different:* they have three weights and a level, set by search from outside; here the two columns weigh alike, and the standard is her own life by age, so that *expected* and *aspired to* are two ends of one sum. Their reward is one number and teaches; mine is a table and teaches nothing directly.
- **Happiness as a faded sum of expectations and surprises** (Rutledge 2014 [A], Blain and Rutledge 2020 [P]) fits two weights and a rate. Here one share s takes their place.
- **Inside the project:** critic CCGY5 saw that GY9's and GY10's means are one sign, "the usual against which she feels". I took that over. New are the two columns, the step given up for the level, and that surprise falls out of the usual.
- **Attention** reads out one answer to one question. Here every question is asked twice, once empty, and *the feeling is the difference between the two answers.* **A state-space model** would carry a baseline with a rate; this one has none, only age. **Memory networks** keep no baseline.

## 8. Defended to the last, doubted most

**To the last:** *a foreseen joy is felt in two halves.* What she lacks and what she expects to lack must never be added before they are felt, only when she acts. The kinds come from the same cut.

**Doubted most: the usual.**

- One d must carry fading memory, surprise and getting used to things, over seconds and years. In a half-hour game, moods were best foretold with a *plain* mean of all results so far, early ones reaching furthest (Keren 2021 [P]). That speaks for a d near 0 there, where I used 1. With d = 0 a foreseen joy hardly wears while she waits; the halves stay, the table of wearing falls.
- The second thing in section 5 could be deeper than a wrong pace. Perhaps pain and loneliness are felt as they are, and only good things against the usual. The lines cannot say so without a rule, and I add none.

---

**Opened by me.** *In part:* Blain and Rutledge 2020 (10.7554/eLife.57977: results); Dubey 2022 (10.1371/journal.pcbi.1010316: pages 1 to 9); Keren 2021 (10.7554/eLife.62051: introduction, models, first results). *Abstracts:* Villano 2020 (10.1037/xge0000740); Sweeny and Vohs 2012 (10.1177/0956797611434590); Nawijn 2010 (10.1007/s11482-009-9091-9); Croft 2014 (10.1177/1948550613512510); Cabanac 1971 (10.1126/science.173.4002.1103); Peeters 2003 (10.1037/0021-843X.112.2.203); Bylsma 2011 (10.1037/a0021662); Rutledge 2014 (10.1073/pnas.1407535111). *From evidence/, not reopened:* R04, R22.

**Not opened:** the full text of Rutledge 2014 (error 500 twice at Europe PMC's service) and of Rutledge 2016 (10.1038/ncomms11825, error 500 once). Their weights would be the next test of 1 − s/2. **No site refused.** The service also failed on two searches; those abstracts came through OpenAlex.

**Rough or unchecked:** a turn every five seconds, day and night; the sums leave out the floor and the leak from mood; whether the log-months in R22.1 are natural logarithms.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
