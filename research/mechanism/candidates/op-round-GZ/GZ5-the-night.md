# GZ5. The night: what runs unanswered gives way

## 1. The idea

By day the world and her own body answer whatever goes on in her, and the answer is worn into her. At night the eyes are shut and the body lies still. What she has become goes on running by itself, nothing answers, and wherever it runs it gives back a little of what the day put there.

**Is the night one of the three lines? No.** It is these same lines with u = 0.

(1)  T ẋ = −x + u + W φ(x) − Sᵀn,  φ(x) = softmax(Kx)

(2)  ṅ = r(n, u) + S (u + W φ(x))

(3)  dW = |dn| (u − W φ(x)) φ(x)ᵀ

| Sign | What it is |
|---|---|
| x | The motion: all that goes on in her now, one vector; her face is read off it |
| u | What reaches her, from the world *and from her own body* (what her muscles really do, a racing heart). Shut eyes see nothing, a slack body reports nothing |
| φ(x) | Where on her ground she now stands: shares of places, summing to one |
| W | The ground: for each place, what usually comes there |
| n | The needs, each from 0 (met) to 1 (its whole reach) |
| S | What touches which need, and how strongly. The same S pulls the motion toward what would ease her (−Sᵀn) |
| r | How each need runs by itself |
| \|dn\| | How far her needs have just moved, up or down, all together |
| T, K | The pace of each part of the motion; what counts as which place |

Three things to see in line 3:

- **It has no sign for good and bad.** What is written is what came, its end included. When she is there again, the ground brings the end up too, her needs answer to it (line 2), and pull accordingly (line 1).
- **It has no clock.** Ground is worn by how far her needs have moved, not by hours. Where φ stands wholly on one place and u holds still, the part of the old left there is e^(−G), with G the way her needs have gone meanwhile.
- **By day it moves toward u. At night only −Wφφᵀ is left.**

*A mood* has three carriers: a need still displaced (illness, a fright not yet over), a motion that stays in a place because that place feeds it, and today's ground, not yet slept on.

## 2. State, trained, lived, inborn

| | What | From where |
|---|---|---|
| State | x, n | – |
| Lived | W | Line 3. On the first day an ordinary grown person's ground, trained |
| Trained | K, T, how senses and body enter u, how x is read out on the face; the strengths in S of what recordings show (company, being valued, own will, being able, being understood, the new, play, standing) | Section 3 |
| Inborn | r; which entries of S are not zero (sweet, warm, hurt, a face, a voice); that muscles slacken in sleep (textbook, not opened) | Evidence files 03 and 04 |

**Numbers without a proper origin**

- **Two hidden in the form.** World and ground speak with equal weight in line 1. In line 3, one whole need moved once wears one place by 1 − e⁻¹ = 63 %. The second could be trained on people recorded several times.
- **One convention.** Needs are measured by their reach, and |dn| is the ordinary length: a whole hunger wears as much as a whole fright.
- **The strength of S for about seventeen needs** that neither fill by a measured course nor show in recordings: warmth, pain, itch, safety, one loved person, moving, being clean, being ill, nausea, touch, unwanted touch, desire, caring, fairness, a foreseeable life, a home, beauty. I know which way they run, and have no source for how strongly.
- The sizes of x and of φ, set by the machine.

**Two chosen, one convention, about seventeen missing, two sizes.** Not none.

## 3. How it is trained

**On what.** Seamless Interaction: over 4,000 hours, over 4,000 people, sessions of an hour in pieces of 2 to 10 minutes. About half of the unscripted pairs knew each other, and people could come to up to 10 sessions, actors to 30 (2506.22554, read in parts).

**Goal.** The lines are put in one person's seat. u is the partner's face and voice and this person's own body. The goal is to give this person's own next movements of face, gaze and voice the highest probability. Nothing in it rates a smile, attention or time. The needs of the person filmed are not known: their values at the start are fitted for each session, only the course is given.

**The night can be trained.** Where the same person comes again on another day, the lines run between the sessions with u = 0, for as far as a night moves the needs. The goal then scores the *second* session. So K and S are shaped until what is left after a night helps to know this person again. The days in between, lived and not filmed, are missing.

**Recordings teach** the places, the paces within an hour, how social needs pull. **They cannot teach** hunger, sleep, harm, missing someone. These come from r and S (inborn) and W (lived).

## 4. What comes out by itself

### a. A bad thing splits in two overnight, and restless sleep keeps one half

Something frightens her. Her alarm goes from 0 to .9 within a second while she stands on one place, so 1 − e^(−.9) = 59 % of that moment is worn in at once. Two halves are written: what she saw (m) and how her body was (b), since both are in u. That night she stands on this place while her needs go a way of G = .5.

- *Quiet sleep.* u = 0 for both. Left: e^(−.5) = 61 % of m and of b.
- *Restless sleep.* Her body stirs and answers the dream with, say, .6 of what it was. For b, line 3 now moves toward .6: left is .6 + .4 × .61 = 84 %. For m nothing changes: 61 %.

She remembers it equally well after both nights, but only the quiet one lets it stir her body less.

Viselli and others (2026, 10.1093/sleep/zsaf409; results and discussion read) buzzed the wrists of 17 students during dream sleep, without more awakenings. Memory for the pictures fell equally in both nights. The heart's answer to them calmed after the quiet night (p = .007) and not after the disturbed one, still so two days later (between nights p = .016). Wassing and others (2019, 10.1016/j.cub.2019.06.034, abstract) found the amygdala calming with unbroken dream sleep and not with restless. An odour that recalled the painful feeling during sleep strengthened *both* effects. That fits line 3: more time on the place does more, and the body decides which way.

*Put in by me:* that the sleeping body is still, and that her body is part of u; I knew Wassing's finding by then. *Not put in:* that the two halves come apart; I opened Viselli's results only afterwards. *Against it:* skin and ratings showed nothing in Viselli, and two undisturbed nights did not repair the harm, though by my lines they should have, a little.

### b. She wants him near and he does not want to

An example with a man. It is evening, and she has long been without him: n = .8 for closeness. He turns his face away. Nothing in the lines is about this.

Two places compete for where she stands: L, "he has turned away, and I leave it", and M, "I go on, and he is with me". His turned face speaks for L: Kx = 2. For M speaks what she sees, 1, plus her need through −Sᵀn, say 2n.

- *At n = .2:* M has 1.4 against 2. Its share is e^(−.6)/(1 + e^(−.6)) = .55/1.55 = .35.
- *At n = .8:* M has 2.6 against 2. Its share is .65.

So need does not outvote his no. It shifts where she stands: in the same evening she sees more of the evenings that went well.

What M leads to, she has lived. Suppose she went on three times, and each time her needs moved .35. Then M holds 1 − e^(−1.05) = 65 % of how that went.

- *Life A, she never went on with him.* M holds only an ordinary person's ground. Need pulls, no way is worn. She hesitates, and it shows.
- *Life B, he gave in and laughed.* M brings up going on and his laughing face. At n = .8 the push is .65 × .65 = .42, at n = .2 it is .23. She often goes on when starved of him, seldom otherwise.
- *Life C, he became hard.* M brings up going on *and* the hardness. The push comes first. Then the hardness from the ground raises her need for safety and for being valued, and −Sᵀn pulls her back. She starts and checks herself, visibly, in that order.

How often she does not listen is written nowhere. It moves with n, with what W holds, and with the nights: a lesson that is dreamt and not lived again gets thinner, and then need decides more.

*Put in by me:* that need pulls toward what eases, and the values. *Not put in:* that need works by changing where she stands, and the order of push and check. What is wrong in life C stands in section 5.

### c. He is gone

He moves away. In the places she goes to every day, his chair is empty: u says "empty", and line 3 wears him out of them. What stays is the ground she no longer steps on: a song, a street. There φ = 0 and so dW = 0, for a week or for ten years. When the song comes, he comes, almost whole. *Less and less often, but not weaker each time.* The first half fits widowed people, who twenty years on thought of the dead person every week or two (R10.11, abstract).

At night −Sᵀn leans toward him. A dream starts where the day left her. That place sinks under it and feeds the motion less, and what is left to steer is the need: *the dream slides from the day toward what she lacks.* Then she stands on his ground, and it gives way. When she no longer misses him she no longer goes there, and what is left stays. **Missing is what wears him down, and peace is what keeps him.** I know no study that tested it.

*Put in by me:* only the pull of need.

### Smaller things that follow

- **The first hours take most back.** Nightly |dn| is mostly the falling need for sleep, with a constant of about 2.2 hours (file 03). So 63 % of its way lies in the first 2.2 hours.
- **Bad wears faster than good, without a rule.** A fright moves a need by .9 in one step, a friendly evening perhaps by .1, which wears 10 %. Nine such evenings equal the fright. In one small study dislike was learned faster than liking (R17.9; there is counter-evidence).

## 5. What comes out wrong

1. **The night joins nothing.** Let two places hold W₁ = c + d and W₂ = c − d, and let a dream stand half on each. Then Wφ = c, and each loses the same share of c and nothing of d. *What two days have in common gives way; what sets them apart stays.* Sleep is held to do the opposite, to build new things in (abstract of Tononi and Cirelli 2014, 10.1016/j.neuron.2013.12.025). In her, only the next day renews what is common. After he is gone, single evenings outlive "how he generally was"; in people it is probably the other way round.
2. **Sleep should help memory, and here it only takes.** People remember more after sleep than after equally long waking (g = .44, 271 samples, smaller after correction for selective reporting; 10.1037/bul0000350, abstract). She shows this only if a waking day overwrites more than a night takes, which I cannot show. And the deepest ground is dreamt most and spared least, while in people the gain is *larger* for what was studied often (same abstract).
3. **A harsh end also wears in the going-on.** In life C her own pressing is in u and is written with the hardness, more deeply the more it upset her. Only the pull back holds her. Where that is weak, she presses more after a harsh no than after a mild one.
4. **Fright followed by comfort from the same person binds more than quiet kindness.** Up .9 and down .9 is a way of 1.8. A calm person who never frightens her moves her needs less and wears in more thinly. That goes against the spirit of the test in file 03, section 1.
5. **She can live on memories.** In line 2 the ground touches needs as the world does. For company that may be half true. For food it is false.
6. **Spreading out does not help.** Ten moments in one day or over ten days give the same G. In people spread learning lasts far longer (R17.7, R17.8).
7. **A new person wears the old one out** wherever they go to the same places. In people a new partner made almost no difference to the old bond (R10.1).

## 6. How she is changed by living, and what it rests on

| Change | Rests on | How firm |
|---|---|---|
| What the body answered at night stays bodily | Viselli 2026; Wassing 2019 (abstract) | Same direction, small samples, one measure of several |
| What was dreamt stirs less the next day | Zhang and others 2024, 10.1038/s41598-024-58170-z (results read): those who recalled a dream (51 of 122) found bad pictures less bad and less stirring in the morning than the others did | A link. **Against me:** the same people *kept* bad pictures better than neutral ones |
| Without good nights the memory and its sting both stay | 10.1017/s0033291725101566 (abstract, 34 people with insomnia, 35 without): both faded less with insomnia over a week | Groups compared, not by lot |
| What the body really did wears in more than what was only imagined | 10.1037/bul0000360 (abstract, 145 studies): doing gives better memory, g = 1.23, against reading, watching and imagining | For words and phrases |

## 7. Nearest relatives

- **DeltaNet** (Schlag, Irie, Schmidhuber 2021, arXiv 2102.11174, part of section 4 read). Its line is W ← W + β(v − Wφ(k)) ⊗ φ(k). **Line 3 has the same form, and I do not claim it as new.** What stands in it differs. β and v are there computed by the model; here they are the way her needs have gone, and what the world and her body really give. It has no night.
- **Test-time training** (Sun and others, arXiv 2407.04620, parts read): also learns while running, its update shaped by an outer training; no needs, no night.
- **Dreaming networks** (Fachechi, Agliari, Barra 2018, arXiv 1810.12217, parts read): the nearest in the night. Sleep there puts (1 + t)/(1 + tC) between the stored patterns, with C their overlaps and t the length of sleep. It weakens blends and *strengthens* pure memories, which mine lacks. But there sleep is a law of its own.
- **Synaptic homeostasis** (Tononi and Cirelli 2014, abstract): waking strengthens, sleep brings back down. The direction of my night is theirs.
- **Attention.** Wφ(x) is attention over trained places with *lived* contents, and her needs are in the query. **State-space models** carry the past in their state; their weights do not change by it.

A few gauges could not do it: 4a needs two halves in one place that part ways, 4b two places between which need shifts her.

## 8. Defended to the last, and doubted most

**Defended:** *her own body belongs to what answers her.* From this alone it follows that doing wears in, that dreaming wears off, and that a restless night keeps the fright in the body and not in the picture.

**Doubted most:** *that the night only takes.* Points 1 and 2 of section 5 and Zhang's better-kept bad pictures press on the same spot. A second kind of sleep that strengthens what it plays again would mend them. I found no way to it from these lines, and I did not add one.

**Second doubt:** u − Wφ can be read as "what came, less what was expected", which the round's idea rules out. I read it as a ground that stops deepening once it gives what comes. The algebra is the same.

**Not opened:** Crick and Mitchison 1983 and Hopfield's unlearning, which had the thought that dreaming takes away long before me; any study of gist and sleep. **No site refused.** The Europe PMC service gave error 500 twice for the full text of Tononi and Cirelli.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
