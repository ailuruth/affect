# HB11. Wants she shares with someone: the half-song

*Designer HB11, round HB, 2026-12-29. Prose and equations only.*

## 1. The idea

Every want is a small song with two voices: what she does, and what comes back. She can only sing her half; a want is fed when the other half comes, and it shrinks back from the places where it is left waiting. What grows between her and someone is no third thing: it is *whether two half-songs, one in each of them, keep each other alive,* and that can be read off neither of them alone.

It comes from three fields. **Duetting birds.** In anaesthetised plain-tailed wrens, each bird's song centre encodes the whole duet, not only its own part (Fortune 2011). Adult canebrake wrens given a new partner keep their old phrases, make new pairings, sing badly together at first and improve (Rivera-Cáceres 2016). **Old couples.** Some of 39 long-married couples remember far better together than others do. This was partly the same two years later (r about .5 on three of four measures), and the single partners' measures did not explain it (Harris 2018). **First meetings.** Over 100 self-reports foretold in part who desires and who is desired, and nothing of who desires *whom* (Joel 2017).

### The lines

> **(1)** p = softmax( ln m − ½‖q − k‖² ),  r = p·c
>
> **(2)** W⁺ = [W ; 0] + ½(|n|² − |n⁺|²) · p ⊗ (1, x, r⁻, n − n⁺, y, x⁺)
>
> **(3)** n⁺ = N(n, y, x⁺)

| Sign | What it is |
|---|---|
| x, x⁺ | What comes to her now, and next: the numbers handed in, through a trained reading that holds the last stretch of time |
| y | What she really did, face included |
| n, n⁺ | Her lacks, one number a need, now and next |
| r, r⁻ | Her reach: what she sets out to do (ŷ) and what she waits to hear back (x̂); r⁻ is that of the moment before |
| q | Where she stands: (x, r⁻, n) |
| W | Her wants, one a row: (m, m·k, m·c). The last row is always empty |
| m | A want's size: all it has eaten. A row exists while m is above nought |
| k | Its home: the mean scene of its meals, and the mean ease they brought |
| c | The song: the mean of what she did and what came back at its meals |
| p | How awake each want is. The empty row has a trained weight o, fits any scene, eases nothing, reaches for nothing |
| N | How needs run in people: given |

ŷ goes to the part that moves her face and body.

**In line (1),** for the need part, −½|n − e|² = −½|n|² + (½|n|² − ½|n − e|²). The first piece drops out, being the same for all rows. The second is *how far this want would lower her whole lack.* So "does the place fit" and "would it do me good now" are one distance.

**In line (2),** the factor in front is how much her whole lack fell. If it fell, the awake wants take the moment in. If it rose, the sign turns: they get smaller, and their home moves *away* from where they waited.

## 2. State, trained, lived, inborn

**State:** n, r, W. A mood is r, which feeds itself through q, and the slow needs of the table. **Lived:** every row of W beyond the common start. **Trained and inborn:** below.

| Number | Origin |
|---|---|
| Widths of fit, the reading, weight o, common start W₀ | Trained |
| Step size, rate of forgetting, sharpness of choice | *Not there.* m does the work of the first two; the widths do that of the last |
| Clocks of nine needs (1 to 5, 8a, 8b, 11, 20) | Inborn, from the needs file; for company one laboratory |
| How heavily each need weighs, and how fast the others are raised and eased | **No source** |

**Chosen numbers in the lines: none. In N: many.** Of the 38 rows of the needs file, four are made of others. That leaves 34 weights. Recordings may teach about six (company, being valued, own will, being able, being understood, the new). Some 28 stay at one, which is a chosen number each time; for most of the 25 needs without a clock the speeds are guesses as well.

**Chosen forms:** the square of the lack, the bell-shaped fit, and the minus sign that comes with a risen lack. The last carries the most.

## 3. Training

**On what.** Seamless Interaction, natural part: about 1,430 hours of familiar pairs and 1,320 of strangers, some 49 minutes a session (my division).

**How.** Both people of a pair are run as "her", each from W₀, each hearing the other, and W grows through the session by line (2). *Goal:* r close to what this person did next and what came back next, that is, small ‖(y, x⁺) − r‖². What is learned is *how wants sprout and fit*; the recorded people's own wants are thrown away. Nothing in the goal counts the other's smile as good.

**What it teaches:** the reading, the widths, how much is left to bare ground, how one half-song calls the next. W₀ is trained on strangers only: friends have a past the camera never saw, and W₀ would swallow it as if everyone were born with it.

**What it cannot teach:** hunger, days, a parting, anything that starves. These come from N and from living.

## 4. What comes out by itself

### A. She wants something and he does not

*Lived first:* forty evenings on which she teased and he laughed. Her lack of company fell from 2 to 0.5 each time, a meal of ½(4 − 0.25) = 1.875. The want has size 75 and mean ease 1.5. She also has a want to draw at the window, size 60, for another need whose lack is 1 and which it eases by 1.

Tonight he turns his face away. This scene lies 2 widths from the home of the teasing and 1 from that of the drawing. Bare ground weighs 1.

- Teasing: 75 · e^(−4/2) · e^(2·1.5 − 1.125) = 66.2
- Drawing: 60 · e^(−1/2) · e^(1 − 0.5) = 60.0
- Shares: 0.52, 0.47, 0.01.

She starts to tease again, and half turns to the window. *No dice are thrown.* "How often does she not listen" is answered by a share, and what becomes of it is settled by the next moments: what she has begun stands in r⁻, and he does something. What she has lived with *his turned face* changes it:

| Lived twenty times at this face | The teasing want then | Pull | Share |
|---|---|---|---|
| Nothing yet | size 75, 2 widths away | 66.2 | 0.52 |
| It slighted her: −0.5 each, taken as if this want alone were awake | size 65, home moved to 2 · 75/65 = 2.31 widths, ease 1.77 | 32.6 | 0.35 |
| He laughed after all | size 112.5, home 1.33 widths away | 301.6 | 0.83 |
| Nothing yet, but her lack is 1, not 2 | as in the first row | 14.8 | 0.19 |

On a merry evening the slighted want still pulls with 446 instead of 489. **So being turned away teaches her mostly *when*, and only a little *whether*.** I did not look for this. If the slights go on, in the end merry evenings lie far from its home too.

*Only put in:* that a slight hurts is the inborn part of N; that it lowers the want is the minus sign; that laughing after all teaches her to go on is plain learning by reward.

### B. The same two people may have it or never have it

Suppose, for the sums, that he is made as she is. Each has a half-song for the same evening, sizes m₁ (hers) and m₂ (his). All else in each weighs R, and w is the fit. Hers is awake to the share p₁ = w·m₁/(w·m₁ + R), his likewise. If both wake, each eats G. If one wakes alone, that one loses L. On average:

m₁ changes by p₁ [ p₂(G + L) − L ], and m₂ by p₂ [ p₁(G + L) − L ].

*Hers grows only if he is awake enough, and the other way round.* Both stand still at p₁ = p₂ = L/(G + L), that is, at size m\* = L·R/(G·w). Divide one line by the other and sort:

(G + L − L/p₁) dm₁ = (G + L − L/p₂) dm₂. With L/p = L + L·R/(w·m) this is

(G − L·R/(w·m₁)) dm₁ = (G − L·R/(w·m₂)) dm₂.

Integrate, and write a = m₁/m\*, b = m₂/m\*:

**(a − ln a) − (b − ln b) stays the same for as long as they live together.**

This number belongs to neither. Its value nought gives a *watershed*. On one side both half-songs grow, on the other both starve:

- If she carries 2 times m\*, he needs 0.41 (both a − ln a and b − ln b are 1.307).
- If she carries 3 times m\*, he needs 0.18 (both 1.90).
- He never needs nought. *No size of hers can carry one who has nothing.*

So one can keep a friendship going for two, up to a point that can be written down. Two people with the same characters can stand on either side; how it began decides. This is in line with Joel (2017), and with Joel (2020), where change in a relationship was "largely unpredictable" from self-reports.

*Put in:* two alike, meals of constant size, homes that do not move, waking by chance. The neat law needs all of it; a watershed needs only that each half wakes more the larger it is, and starves alone.

**Not all that lives between two is good for them.** The same sums hold for a quarrel, if each outburst eases her own will, and his, for a moment. Line (2) counts the moment. A quarrel neither of them likes can be alive between them.

### C. He is gone; and the friend after ten years

*Lived first:* a large want for the evenings with him, size m₀. The empty evening, same chair and hour, lies 2 widths from its home. The want wakes, she begins her half, nothing comes, her lack rises a little. The want loses size, and its home moves away from *empty evenings*, to 2·m₀/m widths. Its pull there goes as (m/m₀)·e^(−2(m₀/m)²):

- at the start e^(−2) = 0.135;
- at 0.6 of its size 0.6 · e^(−5.56) = 0.0023, a fifty-eighth.

The less it wakes, the less it loses. So the missing falls steeply, then ever more slowly, and never reaches nought, while *the want itself is still six tenths there.* If he comes through the door, the scene is 2(1/0.6 − 1) = 1.33 widths from its home: a quarter of the old pull at first sight (0.6 · e^(−0.89) = 0.25), times whatever her lack has added. Nothing fades by a clock; what slept lost nothing.

*Beside findings:* felt loss runs steep, then flat (R10.2, R10.7). The dead are thought of for decades, ever more rarely (R10.11). Managers who took up former strong ties found trust and shared perspective there (Levin 2011). These fit; they do not test. *Put in:* that unfed waking costs, and sleep does not.

## 5. What comes out wrong

1. **A harm leaves nothing of its own.** Rows are made of meals only. If someone frightens her, no row "that was terrible" comes about: the wants that were awake shrink or die, and there is a hole. What does grow, and strongly, since the lack was great, is the want for whatever soothed her, *even if it was he who had frightened her.* People form such ties too, but they also remember the harm. This is the gravest fault of the form.
2. **She learns his half and never comes to sing it.** What came back goes into x̂; only ŷ moves her face. Room-mates placed together at random showed more alike faces after seven months, each alone in a room (R07.2). Here she fits herself to him and does not grow like him, apart from any inborn mimicry in the face part.
3. **No long ways round.** A want eats only what eases within the stretch that the reading holds.
4. **She grows narrow.** Large wants wake more and so eat more; only being full gives the others light.
5. **Two halves of a turn.** At 0.52 and 0.47 the reach is a mean of two songs. r⁻ should sharpen it; I have not shown that it does.

## 6. How she is changed by living

- **A repeated evening becomes hers steeply, then levels off,** since p cannot pass 1 and a met lack makes small meals. Habits of a daily act run so in many people (R16.1), by far not in all (R16.2).
- **What is no longer fed stops waking.** Paid gym-goers had about half their extra visits left after a pause of similar length, no longer distinguishable from none (R16.9).
- **What belongs to the pair goes with the pair; what each carries stays.** Moving together in life satisfaction fell from .64 to .20 after divorce, while the lasting levels stayed alike at .57 (R10.9). Men's harshness held from wave to wave with the same partner (.55 to .71), much less with a new one (.03 to .31, R21.7). In the lines a new person fits her half-songs badly; some take.
- **How he changes her:** of all the ways she has of starting, he decides by answering which one eats. *What has changed in her own part, he has changed.*

## 7. Nearest relatives

- **Attention.** Line (1) is attention with a bell-shaped fit and a size for every key. But keys and values are here what she has eaten, and carry two voices.
- **State-space models** forget by a trained clock, whatever happens. Here only what is awake can lose.
- **Memory networks: Neural Episodic Control** (Pritzel 2017). The closest in build: a growing table with a bell-shaped fit that writes down every experience. Its values are worths of single actions, its step size, discount and random moves are set by hand, and it has no lacks.- **"A duet for one"** (Friston and Frith 2015). The closest in subject: two simulated birds fall into one song because both carry *the same* model. Here the halves differ, and needs keep them going.
- **Homeostatic reinforcement learning** (Keramati and Gutkin 2014, named in the project's brief, not opened by me) also takes the fall of lack as reward. That part is not new.

New, as far as I know after little searching: a want whose *home* recoils from unfed waking, and the watershed.

**A finding against me.** In awake, duetting sparrow-weavers the song centre fired only with the bird's *own* syllables; the partner's voice merely shifted the beat (Hoffmann 2019). That speaks against "each carries the whole song".

## 8. Defended to the last, doubted most

**Defended:** nothing in *her* is "the shared want". She has halves; that they live is a fact about two. I would keep this even if every line fell.
**Doubted most:** the minus sign in line (2), which moves a home away from where it waited. Nearly all that is good in A and C hangs on it. I know no finding that shows a want doing this rather than simply weakening.

## Sources and how far they were read

| Source | Read |
|---|---|
| Fortune 2011, 10.1126/science.1209867; Joel 2017, 10.1177/0956797617714580; Joel 2020, 10.1073/pnas.1917036117; Levin 2011, 10.1287/orsc.1100.0576 | Abstracts |
| Rivera-Cáceres 2016, 10.1098/rspb.2016.1819 | Abstract (full text: server error, twice) |
| Hoffmann 2019, 10.1038/s41467-019-10593-3 | Part: abstract, discussion |
| Harris 2018, 10.3389/fpsyg.2018.02385 | Part: methods, results |
| Friston and Frith 2015, 10.1016/j.concog.2014.12.003 | Part: abstract, passages |
| Pritzel 2017, arXiv 1703.01988 | Part: up to the experiments |
| Seamless Interaction 2025, arXiv 2506.22554 | Part: abstract, tables 7 and 8 |
| R07, R10, R16, R21, the needs files | The project's readings; their papers not opened again |

Villages, named in my row, I did not follow; the watershed is worked out for two only. No site refused.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
