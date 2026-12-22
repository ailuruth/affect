# FK2: as she will live

Designer FK2, round FK, 2026-12-22. Builds on FJ2 §3.1, CCFJ2 §2.0, CCFJ3 §4e, CCFJ1 §2 (FJ4, point 2) and FI3. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** In recordings, a condition can be booked in places or in numbers. In her, only places move. So training must ask its questions with the numbers already given. The best source for them is *the rest of the same day*: the other recordings of that session, which hold the same face, the same chair and the same partner.

**What comes out**
- **A home steals by when a thing begins, not by how long it lasts** (§3.1). A mood that sets in halfway is still mostly paid in a place. A mood already there at the first window is almost wholly lost to the resting face.
- **With the resting face open, no mood of hers could be learned to outlast one recording,** about four minutes, however long moods last in people (§3.2). This is the strongest reason to close that home.
- **It can be closed without paying for the day's camera.** What the chair does *between* two recordings of one day stays a cost, and it is my main doubt (§3.3).
- **The scene is a second open home** that no critic named (§3.4).
- **The same rule keeps differences between people from posing as laws within one** (§3.6).
- No line grows. Six assignments, 625 shares.

## 1. The operation

$$
\textbf{(1)}\quad \Lambda^r[s,s']=e^{\,\ell_{ki}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{ki}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r}\Big),\qquad z^r\leftarrow z^r+a^r\Delta t\;w^r\!\odot\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

**Six assignments,** as in the brief: Λ, c, its divisor p, z, her place, her look. Recordings use the first four.

**The one new symbol is w, the mark of the seat.** It says which numbers may be written *now*. The brief had this rule in words only.

| | w |
|---|---|
| the other person | everything |
| who sits in her seat, in recordings | only the resting face *outside* the eight directions of P |
| she, in living | nothing |

**What changes around the lines**
1. **Where the seat's numbers come from.** All of them (b, l, restlessness, g) stand at what *the other recordings of that session* say. The brief takes "their other recordings" and leaves b open.
2. **Inside and outside.** Every place shows itself along the eight directions of P, whatever l and m are. So a shift outside them can never be a place. There b may go on being written. Inside them b stands still.
3. **The scene η** no longer shifts how people look. It leans the starting shares: *where* people are likely to be when such a scene begins (§3.4).
4. **Who may sit.** If the session has no other recording, nobody sits, and that recording teaches faces and ψ but not speeds. CCFB2 (§1.2) had this rule for a neighbouring case.

*Heard, lost and absent* are as in the brief: a = 1; a = 0 with his resting face in ξ; and a = 0 with her acts unheard by her table and σ untrained (`own.time`). The limit on small moves is left to FK1.

## 2. What is learned

**State:** per person 625 shares (*how sure*) and z with its evidence; for her a place (*which*). **Inputs:** both people's looks in 100 ms windows, the marks, the prompt. **Outputs:** the chance of the next look; in living her place and look. **Parameters:** those of the brief. η now gives sixteen numbers, four for each part, in place of a shift of the centres. w is not learned.

## 3. What can be shown by hand

### 3.0 The homes, one by one

| Home of a condition | In recordings | In her | Under this design |
|---|---|---|---|
| g, loudness, restlessness | open; shut in the seat by Report 161 | shut | shut, and known from the same day |
| **resting face, along P** | **open** | shut | **shut** |
| resting face, outside P | open | shut | open, harmless: no place could hold it |
| **the scene, as a shift of looks** | **open** | shut, there is no prompt | **moved into the start** |
| small moves, last look | open | open, but no state | the limit (FK1) |
| *his* numbers and his table, through ν | open | open | unchanged: "who he is to her" |
| ordinary speed ℓ | takes every turn whose cause is not seen | open, but without the cause | not cured (§3.7) |

ψ reads the *partner's* looks too. So today even "his warmth lifts her for the evening" can be written into her resting face. That is his influence, booked where she cannot live it.

### 3.1 What an open number takes

A person's level shifts by δ, in units of the noise. The number that might take it already rests on N independent looks. M looks follow the shift.

**Claim.** *If the number is a running mean, a place that holds the shift still earns the share N/(N + M) of what it would earn beside a number that stands still.*
*Proof.* After m looks the number has taken δ·m/(N + m), and δN/(N + m) is left. The squares sum to δ²N²∫dm/(N + m)² = δ²·NM/(N + M), against δ²M. ∎

*Example.* A recording has about 267 independent looks (CCFJ2). A face known only from other days counts for 25 looks (its spread between days being 0.2).

| The seat's resting face | mood there from the start | mood sets in halfway |
|---|---|---|
| a stranger's (N = 1), written | 0.4 % | 50 % |
| known from other days (25), written | **9 %** | 54 % |
| known from eight recordings of the same day (2,136), written | 89 % | 94 % |
| standing still | 100 % | 100 % |

For δ = ½ the second row leaves 2.9 nat of 33. So what the open home takes is mainly *what was there before the recording began*.

### 3.2 Her moods would last four minutes at most

Let a condition be held with mean stay T, and let recordings have length R. Suppose the stays that fill a whole recording are booked as his face. Section 3.1 says they nearly are.

**Claim.** *The mean stay that training then teaches is T(1 − e^{−R/T}), which is never more than R.*
*Proof.* A speed is learned as moves seen divided by time spent. Let the condition be held a share π of the time. In K recordings the time is πRK and the moves are πRK/T. Stays that fill a recording take away πK·e^{−R/T}·R of the time and none of the moves. So the learned speed is (1/T)/(1 − e^{−R/T}). Since 1 − e^{−u} ≤ u, the stay is at most R. ∎

| true stay | 4 min | 20 min | 2 h |
|---|---|---|---|
| learned, resting face open (R = 4 min) | 2.5 | **3.6** | **3.9** |
| learned, seat closed and the other person's face open | 3.3 | 11.8 | 62 |
| learned, both closed | 4 | 20 | 120 |

*(Middle row: speeds are shared, so half the time counts in full: T(1 − ½e^{−R/T}).)*

The forecast hardly suffers, because the face carries the mood. **In living nothing carries it, and she is flighty.** This corrects the belief that recordings cannot teach stays longer than themselves. Counted over many recordings they can: time without a move is evidence too. What prevents it is the open home. The new cap is the length of a day's session, since a mood that fills all of it is still booked as face.

*What this needs.* Stays must fade without age (the form says so). For the other person to count too, his face should start from the same day in many recordings. It is then firm (89 %), though written. Others must still start him from other days or as a stranger, or ψ never learns to meet someone.

*Does it hold while she simply sits there?* Yes. Her numbers stand still, so no doubt about her face builds up. A place at δ = ½ gains ½δ² ≈ 0.12 nat per independent look, about one a second, against a leak of 1/T. At T = 20 min the share that strays is under one per cent.

### 3.3 Not paying for cameras

A tilt and a mood of the same shape cannot be told apart by one level. Time helps only as far as each keeps to its own.

- **A tilt that lasts the session** is in the day's number, and places are not asked about it. With numbers from *other* days, a tilt of 0.2 would cost ½·0.04·267 = 5 nat per direction, some 43 for eight. This is why CCFJ2 left b open. The same day removes this cost.
- **A mood that ends or begins once that day** is still found. The other recordings must then be explained by one face and different places. A rival account needs a second pair of places with the same step (FJ6 §3.4). It is lost only if no such change occurs all session.
- **A tilt outside P** goes to b and earns a place nothing. *Proof.* C_s − b = P(l ⊙ a_s) for every arrangement, so all centres agree outside P. If "outside" is measured in units of the shared scatter, each bell's exponent splits into two sums, and the outer one is the same for every place. ∎ (Exact only where κ and the kinds do not mix the two.)
- **The chair moved between two recordings, along P,** is still paid. With spread a_w and eight other recordings the cost is ½·(9/8)a_w²·267 nat per direction: 1.5 at a_w = 0.1.

**P sorts itself, partly.** A direction in which chairs move more than people do is cheaper outside P, where b is written. So training is paid for keeping P where faces *change* and for leaving cameras outside. *The same slope has a bad side:* a direction in which people show only recording-long moods, and nothing quicker, may leave P as well. That mood would again be lost to her. For the mouth and brows I do not expect it, because they also move quickly.

### 3.4 The scene

η says what a prompt does to people in general, and shifts every centre. The data notes say that 1,206 of 1,292 prompts recur in other sessions. If a prompt makes people low for four minutes, η takes the lowness, the table sees an ordinary place, and §3.2 applies again. In her, η has nothing to read.

**The repair:** let the prompt lean the starting shares. "People in this scene are often low" is then said about places. How such a condition is left, and what it does, is learned as a law she has too. Two people who start low because of one prompt are explained separately, so nothing is booked as influence at the start. *What is lost:* graded effects of a prompt that no place shows go into the scatter. *What neither form cures:* a scene that strikes both later (FI2). I hold this change less firmly than the first. If places turn out to be spent on kinds of prompt, it should go back.

### 3.5 What the seats do move into places, and what they fail to move

**Claim.** *Any step in g, loudness and restlessness together, in any pattern over channels and directions, can be held by one part with two places that show nothing themselves.*
*Proof.* Put each standing number at the larger of its two values. Give the lower side its ratios through n (on the channels) and through m (on the directions), both between 0 and 1. Loudness acts only on what other parts show, and so does m. Restlessness is a sum, so the place adds it through its ninth number. ∎ The size of the ratio is shared by all people. Whose numbers stand where is not.

- **"Opening up" is therefore leaving a place that held back.** n and m only let less through. A person starts reserved and stops being so.
- **What shows is moved first.** CCFJ2's loudness, rising evenly from 1 to 1.3, misses by 0.0075 on average. One step at the middle leaves a quarter of that and earns 0.75 nat per direction shown at level one. With several directions this just pays for noticing the step. *It is thin.*
- **A change in g alone shows nowhere.** It must be inferred from how often looks succeed, so it is paid by the fourth power (CCFE2). *First use:* it rides on a place that also shows. A warm manner is learned first, being more easily moved second.

**Not moved, and why**

| | |
|---|---|
| a change that never fades | rightly lost: it would be a new law (CCFD3). "Closer every month" can live only in what she takes *him* to be |
| a graded change | becomes steps. Size |
| what fills the whole session | booked in the day's numbers. *To free it,* numbers would have to come from other days, which brings back the tilt and §3.6's false laws |
| a change that nobody shows | unpaid at first |

**The two are explained differently.** The same opening-up is a *place* in her and partly a *number* in him. By §3.1 his number takes M/(N + M): 46 % for a step halfway through a recording, but 3 % an hour into an evening (4,000 looks behind it, 133 ahead). So this is mainly a matter of first minutes. Freezing his numbers as well would remove it, but she would then be deaf to a stranger's loudness all evening. I leave it.

### 3.6 Which laws are taught by differences between people?

*Example.* Lively people enter each of two conditions at 0.04 per second and leave at 0.01. Calm people do the reverse. In nobody does one condition touch the other. Half the crowd is of each kind, and the kind is not known.

> With q held, p is entered at (0.16·0.04 + 0.16·0.01)/0.32 = **0.025.** Without q, at (0.04·0.04 + 0.64·0.01)/0.68 = **0.012.** ∎ Training learns that q hurries p twofold. This is true of the crowd and of no one in it.

If q is a condition of the *partner*, and lively people sit with lively people, the same sum teaches a contagion that does not exist. She would live both.

| Number | Taught by differences between people? | Harm in her |
|---|---|---|
| n on the tie channels | **yes,** as above | one thing in her pulls another along |
| L on looks, and ν | **yes,** where the two of a pair are alike | she follows him more than people do |
| ℓ of a slow way | yes: a trait without a home is a place never left | she never leaves it |
| ℓ, if the home is too open | the reverse, §3.2 | she never stays |
| L on the bare channel | yes, rightly: it *is* how people differ (FI3). In her it stands still and joins ℓ | none |
| starting shares, μ, P | yes | none: no speed reads them |

**The day's numbers are the cure as well.** With ways in at L = +0.69 and ways out at −0.69 on the bare channel, g there turns 0.02 per second into 0.04 and 0.01 or the reverse. Once that number is known from the rest of the day, neither kind of person leaves anything for n or L to explain, and the slope towards the false tie is gone. ∎ Since the rest of the day has the *same partner*, likeness within pairs is covered too. Other days would not cover it. *Limits:* one pattern of liveliness only, and ψ must learn to read it.

So the slope need not be stopped by hand anywhere, except where nothing is known of the person that day (§1, point 4). Whatever joins two parts *within* one recording from outside stays a false tie (FH5, FI2).

This replaces CCFJ1's "g at its start" and Report 161's "their other recordings". **One sentence now covers all numbers: face, loudness, unrest and influence are what the rest of that day says, and what differs now is held.**

### 3.7 What no seat can mend

People turn because of words, thoughts and things in the room. The operation does not see these. The speed ℓ is then set so that the expected number of turns equals the number seen. *She turns as often as people do, without their reasons.* The remedy is in the inputs, not in the lines.

## 4. Training data and objective

**Data.** Seamless Interaction, both people, single recordings of 100 ms windows. A session has a median of nine recordings; which ones share a session is released, their order is not. One left out, the others need no order.

**Objective.** CCFB2's equation in CCFD2's chained form, always in full view: score a look, show it, score the next. Nothing is added or rewarded.

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(c_\eta,\,z_{\text{rest of the day}};\,x)^r\big)\Big]
$$

(c_η is the start leaned by the prompt. In some recordings the *other* person's z comes from other days or from the learned start.)

**Why training would lead there.** In the seat, a level that differs from the day's has three places to go: a place, the last look, or the scatter. The last look loses it within a second. The scatter pays for it in every window. So a place for a condition at δ = ½ earns up to 33 nat per direction, by the square and from the first step, against 2.9 today. Speeds follow by counting. Ties and influence come later and with less false slope.

**What would training rather do with the places?** First, chairs moved between recordings. A place has one fixed look and costs about ln 5 = 1.6 nat to name, so shifts below about 0.1 are not worth one. Second, kinds of prompt.

**Beyond a portrait and a slow graded state.** The day's numbers *are* the portrait, given free. What is left to earn is only what differs from them now. A slow graded state could hold that level too, but would let it fade evenly. A place keeps it and then leaves, and while held it changes what looks do.

**A real absence, in one sentence:** her numbers stay as they are, her places run on at the untrained σ, and nothing here teaches at what speed.

**In living,** nothing gives her "the rest of the day" about *him* when he arrives. A low mood he brings with him is taken for his face at the 9 % rate of §3.1. That is FI4's fault, and FK3's subject.

**Removal (Principle 5).** *Open the seat's resting face again:* the forecast hardly changes, but her longest stays shrink to about one recording. *Take numbers from other days:* places turn into camera positions, and she follows him more strongly than people follow each other within one conversation.

## 5. What could no training result ever show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that a condition lasting a whole session is a condition and not a face | **law in effect.** The price of the day's numbers |
| that her resting face changes by living | the standing rule |
| that a shift outside eight directions means anything | **size** (P), and form |
| that a prompt changes looks without changing a condition | **law,** new here; the reason I hold §3.4 less firmly |
| that differences between the people of a session are a law within one | **form, on purpose** |
| that *his* loudness changed for tonight only | partly: his number and his table share it (§3.5) |

## 6. How it differs

- **Attention, state-space models and memory networks** can represent all that this does. *The design adds nothing to what the three lines can represent.* It decides where training must put it. The point is that a good forecast does not show whether a condition sits in a state that can live on by itself. The same question applies to any such model used to *live* rather than to forecast.
- **Nearest earlier designs.** CCFB2 already gave the rest of the session as evidence, for the read. FB5 used it for influence. CCFJ1, CCFJ2 and CCFJ3 gave the seats. FI3 asked which signs come from mixing people. FD4 wanted numbers from *other* partners; I want the same partner, because the numbers here are to be taken away and not studied.
- **Relatives outside.** Statistics has long separated effects *between* and *within* clusters. Neuhaus and Kalbfleisch show that assuming them equal can mislead. Imitation learning knows the *imitation gap*: a learner without the teacher's information learns its average. §3.7 is that, and the closed homes are its counterpart for memory. Speaker recognition removes session directions by projection (*nuisance attribute projection*); "outside P" is a mild form of it, with the directions left to training. High-pass filtering of slow drifts, which also removes slow effects, is the same trade as §3.1 (from memory).
- **What may be new,** in small steps: the share N/(N + M) as a measure of what an open number steals; the cap T(1 − e^{−R/T}); the scene as a closed home; and one source for all numbers that serves camera, stays and false ties together. One search for the cap found nothing. It is simple enough to be known.

## 7. Verdict

**It changes the operation, but not its length:** one mark in line (2), a different source for the seat's numbers, and a scene that leans the start. I recommend the first two together. The third can wait.

1. **Main doubt: how much chairs and trackers shift within one session.** At 0.1 noise widths the scheme is about even; at 0.2 places would be spent on seating again. The notes show how to read this: compare the spread of a person's level between recordings of one session and between sessions. *If it is large,* let b be written in the seat too, but start it from the same day. That keeps 89 % (§3.1) and needs only a changed start.
2. The rest of the day also holds its moods. With eight recordings their average blurs the day's face by about a third of their spread.
3. §3.2 assumes that whole-recording stays are booked away *entirely*. A ψ that reads the table may do better than a running mean. The direction holds, the size is an upper figure.
4. Whether ψ can read liveliness (§3.6) from eight recordings is argued, not shown.
5. Opening up in loudness or influence is thinly paid even in the seat. She may simply not learn it from five-minute recordings.

## Sources and what was read

**In the repository, in full:** the common instructions, problem-core-operation.md, the FK brief, Report 161, FJ2, FJ4, FJ6, FI3, the three critiques of round FJ. **In part:** brief.md (Goal, Principles, much of the foundations section), CCFB2 §§1.2 and 1.3, CCFD2, CCFE2 and CCFG2 §2.0, seamless-interaction.md (most), search hits on scene, session and camera in rounds FB to FJ and in the data-preparation notes. **Not read:** FJ1, FJ3 and FJ5 except through critics; FI1, FI2, FI4, FI5 and FI6 beyond search hits; the other files of this round.

**On the web, search extracts or abstracts only; no paper was opened:** [Neuhaus and Kalbfleisch 1998](https://portal.mardi4nfdi.de/wiki/Publication:136641); [Weihs and others, on the imitation gap](https://arxiv.org/abs/2007.12173); [nuisance attribute projection](https://www.ll.mit.edu/r-d/publications/nuisance-attribute-projection). One search on slow states hidden by baseline drift in hidden Markov models found related work but not this claim.

**Taken over without checking:** 267 independent looks; the spread of 0.2 between days; the orders of pay. **Rough:** eight other recordings per session (the median is nine in all); four minutes per recording; moods of different recordings treated as independent. Whether one session keeps one camera position is assumed, not found in the notes.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
