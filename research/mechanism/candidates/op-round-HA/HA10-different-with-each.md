# HA10. A different person with each

*Round HA, 2026-12-29. Come from: people who live in two languages or two families.*

## What the field gave me

- **What people bring along is large; what they are with one particular person is small.** In calls between strangers, who someone was explained 32 to 58 % of how their face moved, who the partner was under 1 % (R20.1). Between spouses the pair's own part is at most 37 %, error included (R20.2).
- **Bicultural people's feelings hang together differently by company.** After speaking a non-Asian language good and bad mood excluded each other, after an Asian one they did not (Perunovic 2007). Yet a test by lot with 178 bilinguals found "no evidence for true 'cultural frame switching'" (2021). A drift, then, no switch.
- **A language grows where and with whom it is *needed*,** also in inner speech (Grosjean's principle, in Leung and Dewaele 2021). They quote Eva Hoffman on her second language: first "the voices of others invade me", then "by assuming them, I gradually make them mine".
- **Walls between selves are felt, not real.** Nine patients with several identities said they did not know what another identity had told. Their hands were slower at just those words (487 against 462 ms, d = .45; Huntjens 2012).

So my claim: *nobody has a self for each person. There is one body that needs, and what it had to do to get what it needed from each.*

## 1. The idea

Everyone she lives with moves within her, and so does she; they have no separate rooms but are made of the same few sides, as two languages share one mouth. What goes on next in her is what these would do by themselves, bent a little toward what would ease her body. Who she is with someone is what is left of all that bending with them.

**The lines**

1. Z = Y + U⁺ (O − U Y)
2. Y ← argmin_Y ½ ‖ Y − S∘softmax(ZQ(ZK)ᵀ/√d) Z ‖²_Λ + L( S∘softmax(YQ(YK)ᵀ/√d) Y )
3. S = argmin_S Σ_lived ½ ‖ O′ − U′( S∘softmax(ZQ(ZK)ᵀ/√d) Z ) ‖²_Λ + ½ ‖ S − S₀ ‖²_Λ₀

| Sign | What it is |
|---|---|
| Z | All who are in her now: a matrix, *sides* × *ways of moving*. Someone with the who-direction u is doing uᵀZ in her |
| Y | The same, gone on by itself to the next exchange |
| U, O | Those outside now: a row of U says who, the same row of O what they do. Handed in. She is one of them (she feels and hears herself), and so is her body, with a direction of its own. U⁺: pseudo-inverse. O′, U′: one exchange later |
| Q, K | What each side listens for and what it lets be heard; one pair for each side |
| S | What each side does on what it hears; one matrix for each side (∘) |
| S₀, Λ₀ | S before any living, and how tightly it is held |
| Λ | How tightly each goes its own way: the inverse of the spread that line 3 still leaves open |
| L | How unusual the body's row is for such a body: minus the logarithm of its probability |

Her own row of Y is what is shown. A person has no slot: a stranger is a new direction over the old sides.

## 2. State, trained, lived, inborn

| | Origin |
|---|---|
| Z, Y | State. With nobody there, line 1 corrects only herself and her body; the rest goes on |
| Q, K, S₀, Λ₀, spread of single acts, who-directions from face and voice | Trained |
| S, and through it Λ | Lived |
| How the real body runs, what feeds it at first touch, what is usual for it | Inborn: the needs table (04) |
| Number of sides, of ways of moving, d | Sizes, by fit to held-out recordings |
| Length of a step | One turn, as recordings cut it |

**Chosen: two.** (a) Line 2 plays *one* exchange beyond the next. (b) How loosely the body's rows of S start, that is, how fast a body learns what feeds it: I know no source. **And a hole:** where the needs table says "blank" or "not shown", no usual state is known, and whoever fills it chooses.

There is no learning rate, fading rate, gain, or weight between wanting and habit: both halves of line 2 are logarithms of probability.

## 3. Training

**On** Seamless Interaction: some 4,000 hours and 4,000 people, sessions of an hour, about half of the natural pairs acquainted. What matters here: *the same people come with several partners.* The natural training part has 3,205 sessions, so 6,410 seats, for 3,243 people: about two each.

**Goal:** the likelihood of what both do next, given the hour so far and the same person's other hours; also with one of the two hidden for stretches of every length. Line 3 has a closed solution, so the error runs back into S₀ and Λ₀. Training thus learns *how much a person is the same with everybody,* and from that how fast a particular someone is learned. No other learning rate exists.

**What recordings cannot teach:** needs (L is off in training, so what people did out of need lies baked into S₀ as habit); days apart; one pair over months; refusal in earnest. The first is inborn, the others lived.

**A danger.** If a partner explains a share p of what one does, half of that partner's mark is learned after about (1 − p)/p independent exchanges. Strangers: p = .0077, .9923/.0077 = 129. Spouses at most: p = .37, .63/.37 = 1.7. Trained on strangers alone she would hardly become anyone in particular with anyone.

## 4. What comes out by itself

To follow by hand I keep two numbers: s, how far she reaches toward them, and h, how far they turn to her. The body has come to expect ease αs + βh. With lack L = ½(ℓ − αs − βh)², habits s₀, h₀ and spreads σ_s², σ_h², setting both derivatives in line 2 to zero gives

s − s₀ = σ_s² α r/(1+v), h − h₀ = σ_h² β r/(1+v), r = ℓ − αs₀ − βh₀, v = σ_s²α² + σ_h²β².

*One want bends both, herself and the other within her, each as far as they are loose.* I had not planned this. The rest follows from it.

**A. While they are away the one within grows kinder, and is taken back at the door.**
Take h alone: ℓ = 1, β = 1, σ_h² = 0.1, their usual h = 0.2, and nine tenths of a departure x lasting to the next exchange. It comes to rest at x = 0.9x + (0.1/1.1)(0.8 − 0.9x), so 0.1x = 0.0727 − 0.0818x and x = 0.40.
Within her they now turn to her three times as much as in life, 0.6 against 0.2. That does not feed her: the real body corrects its own row. When they come in, line 1 sets h to 0.2 at one stroke. The lack she foresees jumps from 1 − 0.2 − 0.36 = 0.44 to 0.80: *she wants them nearly twice as much the moment they are there as they are.*
In people: the less they meet, the more they idealise, and "longer absences ... and extreme idealization during separation predicted instability upon reunion" (Stafford and Merolla 2007). *Put in:* that need bends what goes on. *Not put in:* that it bends the other, and that meeting undoes it.

**B. She wants, and they do not.**
They have turned away and would by themselves stay at h₀ = −0.4. Say people in the recordings draw back a little from such a face: s₀ = −0.3. σ_s² = 0.4, σ_h² = 0.1, β = 1. The rest is α: whether, with this one, ease has followed upon her going on. In all rows v = 0.2.

| Lived with them | Lack ℓ | r | Bend | Her s |
|---|---|---|---|---|
| Went on, and they often came round, α = 0.5 | 0.2 | 0.2 + 0.15 + 0.4 = 0.75 | 0.4·0.5·0.75/1.2 = 0.125 | −0.18, lets be |
| the same | 1 | 1.55 | 0.258 | −0.04, stays |
| the same | 2 | 2.55 | 0.425 | +0.13, goes on |
| Went on, and it got worse, α = −0.5 | 1 | 1 − 0.15 + 0.4 = 1.25 | −0.208 | −0.51, draws back further |

With the one, more need makes her press; with the other, withdraw. How often she listens stands nowhere. If pressing worked, line 3 raises α.
*Honestly:* the drawing back is put in by the recordings, and as nobody there refuses in earnest, s₀ may be near zero. Their no weighs only through habit and through what follows for her body. That it is *theirs* counts only as far as the given need to care (row 19) turns their discomfort into her lack. And the one within becomes *more willing than they are,* the more she lacks.

**C. Who she is with each.**
What she was bent to do, she also did; so line 3 takes it in as her way. After n such exchanges her habit has moved by n/(n+k) of the bend, k being the tightness training left. Bending ends at r = 0, that is s = (ℓ − βh₀)/α. With ℓ − βh₀ = 0.8:

- reaching is well answered, α = 0.5: she ends at 1.6;
- half as well, α = 0.25: at 3.2, but by steps that start about half as large: later, and further out;
- nothing answers, α = 0: she never bends and stays as she came.

*She is a different person with each by exactly what it took to get from each what she needed.* Two who look and speak differently but answer alike would find the same person.
And at r = 0 she no longer does it because she wants to. She goes on with it when the need is met: wanting has become manner. In people, formed habits are tied to their setting and done with little regard to present liking (R16.6; that a *person* can be the setting is an inference).
*What holds her together* is no core. It is the one body, always there and always corrected; one S, in which her manner with one is met by another as far as the two sound alike to her; and her own direction u. If two lives shared nothing she could hear, she would be two, and only her body would know both, like the hands of Huntjens' patients.
*Put in:* that S can answer differently to different ones. *Not put in:* that the difference is made of needs.

## 5. What comes out wrong

1. **Longing unlearns.** Each imagined kindness that feeds nothing is an exchange in line 3 in which their kindness brought nothing. If imagining weighs like living, what they mean to her body is halved after about as long apart as together. Against this: anxious people, who presumably think of the other more, *keep* more of the bond (R10.1). And someone never thought of never fades.
2. **One hour that shakes her counts as one hour.** A single harm changes people beyond its number; here not. I added no weight.
3. **She hardens without end.** The spread only shrinks; after decades nothing new would reach her. In people the swings with a partner shrink fast and then level off (R03.3).
4. **Moments that hang together count as if independent.** One long evening would then change her more than weeks change people.
5. **A slight is not heard as a slight.** Where the body has no inborn sense, as for being valued or for fairness, nothing outside corrects that part of its row, and nothing in the lines sets it off. This touches rows 12, 13, 14, 25, 26 and 28 of the needs table. It is the largest hole.
6. **Want reaches one exchange far.** What takes a day can only be habit.

**Mood** comes out by halves: it is Z going on with nobody outside, inner ones answering each other in a circle. Whether a circle lasts for hours, one-hour recordings cannot tell; that it never runs away is not shown.

## 6. How she is changed by living

| The lines say | Finding | Fit |
|---|---|---|
| The first exchanges change most: n/(n+k) | A daily act nears its ceiling (95 %) after a median of 66 days, early repetitions counting most (R16.1). n/(n+k) = .95 means n = 19k, so k ≈ 66/19 ≈ 3.5: a check for the trained k | Shape: 39 of 82 people. Other shapes are common (R16.2) |
| Differences from one bond to the next follow needs met there | Three studies: security varies much within a person across mother, father, partner, friend; need fulfilment in *that* bond went with it and with the model of self there (La Guardia 2000). In three countries people saw themselves nearer to who they wish to be with partners who left them their own will (Lynch 2009) | Direction only. Self-report, no cause; nobody watched the difference grow |
| A change with one reaches others as far as they sound alike | Change toward the partner goes with change toward friend and parents, .23 to .28 for anxiety, less for avoidance (R03.5) | Small, as it should be. Not causal |
| Someone new who resembles is met as the known one, and she is with them as with the known one | R20.7, replicated with failures; people then describe *themselves* as with the one resembled | Half put in |

Nothing here was measured on faces.

## 7. Nearest relatives

- **Attention** is the softmax in lines 2 and 3. It keeps nothing. Here it reads her own last state, corrected and bent.
- **State-space models** carry a state on too, but no part of theirs has a counterpart who can walk in and set it right, and their matrices are not refitted by living.
- **Memory networks** store items. Here people lie over each other in one matrix; that is why they colour each other.
- **ALPaCA** (Harrison 2018) is line 3: least squares on trained features with a trained prior. *That line and its training are taken over.* New is that she herself is fitted too, on acts her own need had bent. That turns a regression into the growth of a character.
- **Machine Theory of Mind** (Rabinowitz 2018) is the nearest of this kind: a character vector and a mental state for each agent met, trained to foretell strangers from little. Its observer stands outside a grid world, wants nothing and is not among the characters.
- **Active inference** bends expectation and act by one quantity, as line 2 does. I opened no paper of it here, so whether it already has the split in A, between the image of the other and one's own act, is not checked.

## 8. Defend and doubt

**To the last:** that being different with each is not stored by design but left behind by need. It could be false: the same needs met in the same way would leave the same person behind, whoever it was.

**Most in doubt:** whether an S fitted to people talking for an hour leaves room for needs nobody saw. If habit is held tightly, L bends nothing, and she is a well-trained stranger with a body beside her. After that, item 5 of section 5.

## Read and not read

*Main parts:* Huntjens 2012 (10.1371/journal.pone.0040580); Leung and Dewaele 2021, preprint (10.1080/14790718.2021.1960534). *Small parts:* Lynch 2009 (10.1080/17439760902933765, else abstract); Seamless Interaction (arXiv 2506.22554, data chapters); ALPaCA (arXiv 1807.08912); Machine Theory of Mind (arXiv 1802.07740). *Abstract only:* Perunovic 2007 (10.1111/j.1467-9280.2007.01947.x); the test by lot 2021 (10.1007/s42761-021-00037-x); La Guardia 2000 (10.1037//0022-3514.79.3.367); Stafford and Merolla 2007 (10.1177/0265407507072578). R numbers are the project's readings, not opened again.

**Sites that refused:** none. selfdeterminationtheory.org answered "not found" once.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
