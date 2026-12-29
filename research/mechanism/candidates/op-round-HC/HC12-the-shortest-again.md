# HC12. The shortest again: a place and a lead

*Designer HC12, 2026-12-29. Row: start from nothing once more; what is the best two-line form of the thought?*

## 1. The idea and the lines

Her ground is her life itself: every moment she has lived, and where she stood a moment later. Wherever she stands now, the moments most like this one tell her what is coming, and she goes that way, bent aside toward whatever used to be there when it got better. A way gone back as it came leaves only a *place* she knows; a way gone round leaves a *lead,* something that carries her on.

> **(1) x̂ = Σₛ softmaxₛ( −½|x − xₛ|² + ln|xₛ₊₁ − xₛ|² ) xₛ₊₁**
>
> **(2) xₜ₊₁ = x + b(x, u) + K(u − x) + P( x̂ − x − ∇ₓ½|n̂|² )**

| Sign | What it is |
|---|---|
| x | all that goes on in her at this moment: seen, heard, face, hands, the body's stir, needs, directions without a name |
| xₛ, xₛ₊₁ | a moment she has lived, and the moment after it |
| x̂ | what comes next, by all she has lived |
| n̂ | the part of x̂ that is needs; 0 is nothing lacking |
| u, K | what the senses report, and how firmly; closed eyes report nothing |
| b | the body: how needs fill, are raised and are eased, and the inborn first answers |
| P | everything in x except the needs |

Line 1 is how the ground gives, line 2 how she goes. Line 1 is attention: she asks with this moment, the keys are past moments, the values are the moments after. The second term under the softmax says that a moment weighs by how far it moved her. A standstill weighs nothing.

**What follows by algebra.** Write p for the softmax weights.

*One: the ground has two halves.*

x̂ − x = Σ pₛ(xₛ − x) + Σ pₛ(xₛ₊₁ − xₛ)

The first half pulls her to where she has been: the **place.** The second is the average step taken there: the **lead.** On a way gone out and back in small steps at the same pace, each spot holds a step and its opposite with equal weight. The lead is zero everywhere. The place stays.

*Two: what she wants is what was different.* For softmax weights, the slope of an average is a covariance. So the last term of line 2 is

−∇½|n̂|² = −Cov_p( xₛ , n̂·nₛ₊₁ )

Take one spot she passed twice, on the way out with her lack rising by δ and on the way back with it falling by δ. The two weights are ½, the foreseen lack is n, and the pull on her is

**½ · n · δ · (x_back − x_out).**

She is drawn from how things were while it got worse toward how they were while it got better, as strongly as she lacks. If both were the same, nothing draws her. That is the thought of the round, and here it is a consequence.

*Three: time has a direction, and the thought has an end there.* A blow is not a small step. The moment before it is remembered as "then came the hurt", the hurt itself as "then came ease". These two lie at different spots and do not cancel. **So the strong form, "gone back exactly leaves nothing", does not hold here. It holds for the lead, and only along the way, not at a jolt.**

## 2. State, trained, lived, inborn; the numbers

- **State:** x. **Lived:** all rows xₛ. **Trained:** how faces, voices and hands become directions of x, so what counts as alike, and K. **Inborn:** b and P, by evidence file 04.
- She starts with no rows. In her first moment only the body and the senses move her.
- *A mood* is not a sign in the table. Needs are part of x, so when she feels slighted, the slighted times lie near, and she sees slights coming. A mood is the part of her life that lies near.
- *What the face part gets:* x, the strain K(u − x), and n̂ − n, what she sees coming.

| Number | From |
|---|---|
| coding of the senses, K | trained |
| rows | lived |
| speeds of food, water, sleep, breath, company | inborn, partly measured |
| how many directions x has | **chosen** |
| how long a moment is | **chosen** |
| how far a full lack lies from none, against a change of scene | **chosen** |
| that a moment weighs by the *square* of its step | **chosen,** a form |
| that the pull counts as much as the lead (an unwritten 1) | **chosen** |
| other speeds and first-touch sizes of needs | **no source: still some fifty blanks** |

**Five chosen.** The page has four and a chosen fraction. Three of its choices are gone: the number of places, how far the ground gives, and the fraction. So is the slowest T, which had no source: at rest she goes on at the pace at which it went then. The moment, the square and the unwritten 1 are new. *That is no win in the count.* Nor did the blanks shrink.

The fraction is not needed because x̂ is an average of lived moments, so no foreseen lack exceeds the worst she has known.

The number of rows is no number of the design, but it is one for the machine: she never throws a moment away. Any thinning out would be a choice I have not made.

*Two forms I threw away.* (a) "The place she leaves takes on the height she comes to." The ups and downs of a round add up to nothing, so once that ground has settled it is flat, and she would end equally at ease everywhere. (b) Putting the lack into the softmax makes one term do both jobs, but then she *expects* what she wishes.

## 3. How it is trained

**On what:** Seamless Interaction. **Goal:** from x̂, foretell the recorded person's own next face, voice and turn. The rows are laid as the hour runs, and the error is passed back through the softmax into the coding. "Alike" comes to mean: what followed then follows now. The goal contains no need, no smile and no other person's answer.

**What the recordings teach:** the coding, K, and one real test. Does the lead foretell people's next movements beyond the place? Do rows weighted by the square of their step foretell better than rows weighted alike? If neither, the round leaves no trace in an hour.

**What they cannot teach:** any need, what a week does, and the five numbers. How hurt someone was is not written down. Nor does the coding learn how far a hurt lies from none; that is the third chosen number. There is no starting ground to train, so she begins as a beginner, with inborn answers only. Whether that is bearable in the first weeks I do not know.

## 4. What comes out by itself

### 4a. She wants something, and someone does not

Directions: her lack of company, being valued, their face (open 0, turned away 1), her reach (0 or 1). She has lived four kinds of moments, each a step of length 1, at lack 1 and at lack 2:

- *a:* reached, open face, lack fell by 1
- *b:* did not reach, open face, nothing eased
- *c:* reached, face turned away, nothing eased, and it stung by 1
- *d:* did not reach, face turned away, nothing eased

She stands half reaching. Every kind lies equally far in reach, and one step away in the face counts e^(−½) = 0.607. Let q be the share of rows in which she reached. By the covariance above, the pull on her reach is

(1 − q) · [ n̂ · p_a − p_c² ],  with n̂ = (mean lack of the near rows) − p_a.

*Their face turned away, lack 1:* the weights 0.607, 0.607, 1, 1 add to 3.213. So p_a = 0.189, p_c = 0.311, q = 0.5. The mean lack is (1 + 2 · 0.607)/1.607 = 1.378, so n̂ = 1.189. The pull is 0.5 · (0.2244 − 0.0969) = **0.064.**

| What she has lived | Their face now | Her lack | Pull on her reach |
|---|---|---|---|
| each kind once | open | 1 | 0.148 |
| each kind once | turned away | 1 | 0.064 |
| each kind once | turned away | 2 | 0.087 |
| *c* twice | turned away | 1 | −0.018 |
| *c* four times | turned away | 1 | −0.075 |
| *c* twice, and twice they gave in | turned away | 1 | 0.077 |

Their no more than halves the pull, and it is no bar. A greater lack outweighs more of it. Two such noes and she starts to hold back; if they give in, it draws her on again. Ten refusals make her press less, not more. When she listens is thus a matter of her lack, their face and what came of it before.

*What she had to live first:* a turned face, and what followed. On the very first one she does not know what it means, unless the body does.

*What is only put in:* that a turned face stings (row 12 of the needs, inborn). The same place takes row 19, that their distress lifts her. Without any sting, their no never counts against her reach; the reach only thins out as it goes unpaid. The rows are my example, and I made the sting as large as the lack.

### 4b. A blow out of nothing, a blow announced, and the fear that returns

*Unannounced.* Room unchanged; hurt jumps from 0 to h and later jumps back. Two rows of equal weight h². In the calm room she foresees

n̂ = h / (1 + e^(−h²/2)):  0.62 for h = 1,  1.76 for h = 2.

The room alone is now dreaded. The page needed a stir that trails behind the hurt; here nothing has to trail. If the hurt fades slowly, its small steps weigh almost nothing and she foresees nearly the whole h.

*Announced.* A tone as far from silence as the hurt from none, 2. Three rows: silence → tone (weight 4); tone → hurt, tone off (weight 8); hurt → calm (weight 4). In the silent room the last two lie at distance 2 and count e^(−2) = 0.135:

n̂ = 2 · 1.083 / (4 + 1.083 + 0.541) = **0.39,** against 1.76 unannounced.

While the tone sounds: 16 / (0.541 + 8 + 0.073) = **1.86.** The dread sits on the tone and largely spares the room, however often it is repeated. This is the direction Grillon and Davis (1997) report: with announced shocks the startle without the tone did not change in 4 to 5 days, with unannounced ones it rose. That announcement spares because the moments right before the hurt are then no longer "just the room" follows from line 1. *But I knew this finding while choosing between forms.* It is a check passed, not a surprise.

*Unlearned.* Eight announced hurts on one day. The next day the tone comes eight times and nothing follows (weight 4 each). Suppose two different days are alike by 0.368, because sleep, hunger and mood differ. At the end of the second day:

n̂ = 2 · (64 · 0.368) / (64 · 0.368 + 32) = **0.85,** from nearly 2 that morning.

On the third day both days are equally unlike this one: n̂ = 2 · 64 / (64 + 32) = **1.33.** The fear is back, in part, with no clock and no rule. Longer waiting does not bring back more, which fits what is known in people (R17.5). *It hangs on one assumption:* that days are about equally unlike each other. If likeness shrinks steadily with the date, the fear does not return.

### 4c. A tune in the head, one evening, and the breath

*A round that runs by itself.* Let her have gone round a circle of radius R, in even steps. The senses report nothing. If she stands at distance r from the middle, line 1 gives a point one step further round, at distance R · I₁(rR)/I₀(rR) (I₀, I₁: the Bessel functions of an average over a circle). For small r this is r · R²/2. So:

- **R greater than √2: the round keeps itself going,** at its own pace, until the senses or a need take hold.
- **R smaller than √2: it dies out to a point.** Nothing in it leads.

√2 was not chosen; it is measured in the width of "alike".

That is a tune in the head. A tune with a refrain closes on itself and goes round; one that ends, stops. In people such tunes mostly come back to the start after a fragment, sit around the chorus, come more when little is asked of one, and keep within 15 % of the real tempo on average (Liikkanen and Jakubowski 2020, a review). I had not aimed at this.

*The breath.* Going round by 0.05 has R²/2 = 0.00125: gone within a moment. Doing it 21,600 times a day changes nothing here, because x̂ is an average, not a sum. The page found the body's small rounds adding up; that fault is gone. What tells a life's round from a body's is size.

*One evening.* If an evening led where few other ways cross, one moment like its start is enough. Line 1 hands her the next moment, then the next, with the light and the voice, since x holds all of it. Another way 3 widths off counts e^(−4.5) = 0.01 and does not disturb. A hundred ordinary evenings lie on top of each other and run together into *how evenings are.* One evening is written in one go; it is kept apart by where it led, not by a mark on it. On the way it is bent a little toward ease, and the replay is laid down as a row too, so telling it again changes it.

### 4d. In short, also without aiming at it

- *Expecting parts from missing.* The door in the evening leads to "now they come": expecting, held against the empty chair as strain. That lack is lower where they are: missing. When they are gone, expecting falls with every evening. Missing goes with p(1 − p), where p is the share of near rows with them in it. It grows while expecting fades, and only then thins out.
- *One kind day does not undo a bad week:* one part in eight, not most of it.
- *Ten times in an hour or on ten days* differ. Say a later day is like (1) or unlike (0.1) with equal chance, and other rows weigh 1. Ten in one hour then count 10/11 or 1/2, on average 0.70. Spread over ten days they count 5.5/6.5 = 0.85.

## 5. What comes out wrong

1. **A gentle unlearning.** Rats whose shocks were thinned out (5 of 24 tones, ever rarer) froze less a month later than rats whose shocks stopped at once: 22 against 28 % (Gershman and others 2013, read in full). My sum, with three hurts beforehand: 2 · 24/120 = 0.40 for the sudden stop, 2 · 64/140 = 0.91 for the gradual one. *Right for the next day, when the gradual group froze more; the wrong way round after a month.* The order in which things came does not count in my lines, and it should.
2. **The imagined counts as lived.** In a daydream the human is there and her lack does not fall, because only the body moves needs. That row is laid down and wears out the ease they stand for, as strongly as a real evening if it was as vivid. For food something like it exists: people who often imagined eating cheese then ate less of it (Morewedge and others 2010, abstract). For a loved person this is surely too strong.
3. **She grows too firm.** After a thousand good evenings it takes about a thousand others to weigh as much, unless the new times differ in some other way. Someone who turns cold is noticed too late. After twenty years together, missing would peak after twenty years; in people most of the way back takes one to two (R10.5).
4. **A want greater than any she has lived pulls no harder than the greatest she knows.** She foresees only from rows.
5. **Late effects.** One moment ahead is all she sees. Breakfast and evening are joined only if, with loose senses, she runs through the day. That is worry, or hope, but it is not enough.
6. **Someone who sits with her through a long hurt** is remembered beside the hurt. When she is well, that pushes her slightly away from them. If the easing comes in one step, it draws her to them instead. The second is human; the first I would not want to defend.
7. **Nothing blurs.** After two weeks people startled alike in the dangerous room, the safe one and a new one (Andreatta and others, below). Her rows stay sharp for ever.

## 6. How living changes her, and on what it rests

Each lived moment adds a row beside the others. Nothing is overwritten. What changes is the share.

**Finding 1: what was unlearned is not erased.** In 124 people the difference between the feared and the safe sign rose again a day after unlearning, d = .57 (R17.5, R17.6, there opened in full).

**Finding 2: a room already lived in is stained less.** Andreatta and others (doi 10.1101/lm.044073.116; abstract, results on this point, parts of the methods and discussion read). 83 people; one half had walked about in two virtual offices for five minutes each the day before. Then painful, unannounced stimuli came in one office. Those who did not know the rooms rated the bad one clearly worse (F = 35.58, p < .001). Those who knew them did not (F = 2.27, p = .14). *Against me:* startle and skin showed no such difference, the known rooms spread the dread further in one respect, and five minutes is not a home. Line 1 says it like this: the earlier rows take their share.

**That the lead cancels on a way retraced, and that this matters in people, I have not shown by any finding.** I found support for the share, not for the round.

**A test that could sink it.** Two groups get the same hurt of the same length in the same room. For one it comes at a blow and fades slowly; for the other it creeps up and stops at a blow. By my lines the first dread the room and the second hardly do. By the page's third line pace makes no difference. If both groups come out alike, the square in line 1 is wrong. I did not search for such a study.

## 7. Nearest relatives

- **Attention and modern Hopfield networks** (Ramsauer and others 2020, arXiv 2008.02217; energy and update rule read): one step returns the average of *stored* patterns. That is my "place". Mine returns the ones that came *after.*
- **The nearest published model: long sequence Hopfield memory** (Chaudhry and others 2023, arXiv 2306.04532; introduction, model, mixed networks and discussion read). There too the state is matched with stored patterns and moved to the next. Their mixed network adds a holding and a leading term with a chosen weight λ between them; here both halves come out of one sum. Theirs has no needs, no body and no weight by how far a moment moved it, and nothing bends the way toward ease.
- **Memory networks, and learning by remembered episodes** (Neural Episodic Control, Pritzel and others 2017, arXiv 1703.01988; architecture section read): rows are only added, and read by a normalised kernel, as here. It stores how much reward followed. Mine stores *what* followed, and the lack is read off afterwards, against the lack she has now. Kernel-based reinforcement learning (Ormoneit and Sen 2002) probably stands nearer still; I could not open it.
- **State-space models** forget at trained speeds. Nothing here forgets.
- **The mathematics of the round:** Hambly and Lyons (arXiv math/0507536; abstract read) prove that a path's signature, the series of its iterated integrals, determines the path exactly up to pieces that are run out and back. That is the round's thought as a theorem. The lead is its nearest cousin; the place is what it throws away and people keep.

*What is new, as far as I know:* the weight by the jolt, the split of one attention step into place and lead, and wanting as the covariance between easing and everything else.

**Against the six faults.** Habit alone: a failed deed counts against itself if it stung. Time for weight: gone. A teacher without sign: gone. The imagined: still there. Late effects: still there. Blank sizes: still there.

## 8. To the last, and most in doubt

**I would defend to the last:** what draws her is what was different when it got better, ½ · n · δ · (x_back − x_out). And that a ground must hold what came *next,* not only what was there together. With this one change expecting, a returning evening, a tune, the spared room and the returning fear came without another line.

**I doubt most** the square of the step. It was needed so that a night of breathing does not outweigh one blow, and I have no finding for it. Next comes the count of rows itself: that a thousand evenings weigh a thousand times one is probably false of people.

**On the round's thought:** half of it is right. Going round is what gives a life its *direction:* habits, expectations, what draws her. It is not the only way a life leaves something. Going out and back leaves a place known, and at a jolt it leaves dread as well. "Leaves nothing" should be struck; "leaves nothing that leads" can stand.

**Not checked:** all sums are by hand, with two or three directions and a few rows. With thousands of directions they show a tendency, not a size. I have not shown that x stays bounded once the pull carries her beyond the edge of what she has lived and that is laid down as a row. **Not read:** Ormoneit and Sen; Grillon and Davis beyond the abstract; most of R01 to R31 (R17 read in full; from R10 only the headings of the findings). **Sites that refused:** none. The open service of Europe PMC gave one server error and answered the second time. Used besides: arxiv.org, OpenAlex, Crossref.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
