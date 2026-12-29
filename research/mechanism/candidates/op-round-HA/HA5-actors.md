# HA5. Actors: they have no body but hers

*Designer HA5, 2026-12-29. Row: to carry another one, and to get rid of them again.*

## 0. What the stage taught me

I expected figures in a head. Actors describe something else: **a question of who has the body.**

- In a scanner 15 trained actors answered questions as themselves and as Romeo or Juliet. As the character, midline frontal areas tied to the self went *down*. Speaking as themselves in a British accent lowered them similarly, more weakly. The authors: a person has "only one voice, one face and one body" (S. Brown 2019; one sample, no movement allowed).
- Six screen actors, interviewed (G. H. Brown 2019; the interviewer directs films, no second coder). One puts on the last eyeliner, looks into the mirror: "it's her not me anymore". One put his hands in his pockets, as his character did, *when he got nervous*. One found the accent still there the next day. One says: play everything the character should do, or she goes home "clinging to you".

So a part comes in through the *body*, takes room from the self, and what stays waits for its cue. Shakespeare's actors, as I remember it (not opened), were handed only their own lines, each with the few words before it. That is my form: **someone within her is a list of cues and what he did on them.**

## 1. The idea, and the lines

*Nobody within her has a body; she has one, and they borrow it. To have someone in her is to know how her body would go on if it were his. What she feels is who has her body just now, how far the others would take it, and what it lacks meanwhile.*

**(1) Each one goes on from his cue**

  z_p ← Σ_{i ∈ M_p} softmax_i [ −d(ẑ_p ⊕ b, k_i) − D(v_i) ] · v_i

**(2) The one body goes with whoever stands nearest to it**

  b ← b + n(b, u) + P · Σ_p softmax_p [ −d(b, z_p) ] · (z_p − b)

**(3) What was played is kept**

  M_p ← M_p ∪ { (ẑ_p ⊕ b, ẑ_p⁺) }

| Sign | What it is |
|---|---|
| b | Her body: how empty each need is; and everything that can be *played*: face, gaze, voice, breath, posture, **felt** lack |
| p | Each one within her; p = 0 is herself, by the same line |
| z_p | How that one would stand next, in the coordinates of her own body |
| ẑ_p | How that one stands now: what is seen of him, and where nothing is seen the last z_p. She always has herself: ẑ_0 = b |
| ẑ_p⁺ | The same, one beat later |
| M_p | That one's moments: cue k_i, and v_i, how he stood after it. Begins with a stock shared by all |
| ⊕ | Side by side: how he stands *and* how her body stands before him |
| d | How unlike two stances are. Trained, its scale included |
| D | How badly a body stands: over the needs, the sum of −log of the share of people who on an ordinary day lack as much or more |
| n, u | How needs run and what they set going by birth (filling, restlessness, reaching, crying, flinching); u is what reaches her: sweet, warm, hurt, a face, a voice |
| P | Lets through what can be played, never how empty a need is. Playing a full stomach fills nothing |

Her body's giving sums to one. *Attention here is not looking at something, it is lending oneself.* The inner ones meet only in her. Handed on to the face: b.

Line (1) leans every one, him too, toward where a body lacks less. Because felt lack can be played, a moment once followed by relief brings some relief early; that is stored, and is felt a little earlier next time. So worth creeps backwards from the meal to the way there, with no line for reward.

## 2. State, trained, lived, inborn; and all numbers

**State:** b, and one z_p for each person she knows, herself included. **Trained:** d; the stock. **Lived:** all M_p beyond the stock; nothing else in her changes lastingly. **Inborn:** n, D, P and first touch.

| Number | Origin |
|---|---|
| Entries of d and stock | Trained |
| Speed of learning, forgetting, moods; share of each inner one | No such numbers. They follow from counts and distances |
| Times at which needs fill | Inborn, sourced for the nine that fill by themselves (R26 to R30) |
| Strength of what an event sets off | Inborn; sourced for few |
| How lack is spread over people (in D) | Inborn, by surveys. **For most of the table's 38 rows I know of no figure** |
| Length of a beat; size of the stock | Chosen, engineering: **2** |

**Chosen: two.** The honest debt is larger. D turns "how do hunger and a slight compare?" into "how rare is each?". That removes the weights and assumes that *the rarer is the worse*. Whoever fills the missing spreads by guessing has chosen up to 38 numbers.

## 3. Training

Two people face to face (Seamless Interaction). She is seated in each one's chair in turn: b is held to that person where it can be seen, the other is p = 1. **The goal: say what each of the two bodies does in the next beat,** hers by line (2), the one opposite by line (1); the error is the negative log-likelihood under d. All is differentiable. The lists grow during each recording, so d and the stock are trained to leave the right room for a particular person.

*He must learn to go on unseen.* Whenever the person in her chair looks away, the other is unseen, and z_1 is judged when the eyes return. No number is chosen for that.

**Recordings teach** how bodies answer bodies, how near a stance must be to carry another along, how fast a stranger stops being "people in general". **They do not teach** any need, days, absence, an ending. Needs are inborn, the rest is lived. The stock's lack components are only guesses that helped to foretell a face; *I cannot promise that what sits there is lack.*

There is no goal of smiles, attention or time. In her own living nothing is optimised; lists grow.

## 4. What comes out by itself

### a. She wants, and he does not

One direction: +1 toward the thing, −1 turned from it. Alone she would go on to z_0 = +1. He has turned away, seen or within her: z_H = −1. Need pushes with g (from n). I hold both still while her body moves, which is a simplification. Let d(b,z) = (b−z)²/2s². The two distances differ by ((b+1)² − (b−1)²)/2s² = 2b/s², so α_0 − α_H = tanh(b/s²), and line (2) rests where

  b = g + tanh(b/s²).

*If s² ≥ 1* there is one resting place: without a push she hesitates in the middle. *If s² < 1* there are two: with him, or with herself. The one with him vanishes where sech²(b/s²) = s², that is at

  g_c = √(1−s²) − s² · artanh √(1−s²).

For s² = 0.5: 0.707 − 0.5 · 0.881 = **0.266**.

- Need 0.2: b ≈ −0.67. She wants it, and stays with him.
- Need 0.3: b ≈ +1.29. She goes. His share: 1/(1 + e^{2·1.29/0.5}) = 1/(1 + e^{5.16}) ≈ 0.006. **She does not outweigh his no; he has lost her body.**
- The want is met: g = 0, and she no longer reaches, z_0 = 0. If he still stands turned, b = −α_H with α_H = 1/(1 + e^{(2b+1)/2s²}). Solution: b = −0.5, α_H = 0.5. **Now he has half of her.** Her body turns from what she did.

*When and how often?* If he stands at ±a, then g_c = a√(1−s²/a²) − (s²/a) artanh √(1−s²/a²). For a = 1.5: 1.323 − 0.333 · 1.384 = 0.86, over three times the need. How far off he stands in her is lived: if his turning away was mostly followed by his coming round, the average lies near the middle and holds little; if by his going, it holds much. And z_0 weakens if going against him ended badly: two equal memories, one ending at D = 2, one at D = 1, share e⁻² : e⁻¹, 0.27 to 0.73.

*What she had to live first:* some of his turnings and what came after, several times, for worth creeps back slowly. Before that she has people in general.

*What I put in:* the two stances, the push, the pull of the near. *What I did not:* that it is a jump, that he goes silent in her while she does it, and that he comes back afterwards.

### b. She becomes like him, where she already nearly was

Her own list is filled by what her body did, also while he had a share of it. On some cue let her tend to z, him to h; let the stock weigh β moments. Every shared moment stores z + α(h − z) in *her* list. So

  z_{n+1} − h = (z_n − h) · (1 − α/(β+n+1)),  gap after n ≈ first gap · (β/(β+n))^α

(D left out, h and α held still). Fast at first, then slower, never finished, slower the more she has lived. Nobody wrote a learning rate.

The exponent is his share. If her body stands where she would go and he stands Δ off, α = 1/(1 + e^{Δ²/2s²}). With s² = 0.5, β = 100, n = 900:

- Δ = 0.5: α = 0.44; 10^{−0.44} ≈ 0.36 of the gap is left.
- Δ = 2: α = 0.018; 10^{−0.018} ≈ 0.96 is left.

**Two who are nearly alike become alike; where they are far apart they stay so.** I did not look for this and know of no sound test (E1 warns that such comparisons mislead).

*What I put in:* that what her body does is stored as hers whoever led it. That she grows like him follows directly. The curve and the dependence on distance do not.

### c. Getting rid of someone

He has gone and goes on from cue to cue as he last was. Two stances Δ apart, no push. The middle is a resting place as long as the slope there, Δ²/4s², is below one: Δ < 2s.

- **Someone near to her** (Δ < 2s): her body rests between them. There is no edge to cross. She carries half of him.
- **Someone far from her** (Δ > 2s): her body is with one or the other. *Waiting does not bring her out.* A push past the edge does: hunger, washing, another person coming in.

This fits the interviews: the change is sudden and hangs on eyeliner or a voice; the small thing clings, and the pockets return when the *body* is nervous again. A ritual for leaving a part must then be something done.

*And missing him?* When her body stands as on evenings with him, z_H takes a share and prepares an answer that no eye confirms, while the need for one loved person runs its inborn course. *Only half a result:* the lack is given, the having comes out.

## 5. What comes out wrong

1. **She cannot go against him and feel him at once,** unless the two stances are close. People often hear the no quite clearly, go on, and it hurts while they do. I leave it.
2. **His no is not his.** It holds by distance and by what came after, as would the turning away of anyone she knows equally well. That it is *his to say* is nowhere.
3. **What he left in her does not fade by itself.** Once he has no share she stores her own new average, which is where she already is. Real habits and trust weaken within weeks (E5, R16.9). Here they are only overlaid by other living.
4. **He hardens while he is away.** Moments she plays alone are stored like seen ones, always his average. When he returns, the real one stands against many rehearsals. I know no finding for or against.
5. **Halves.** Between two near stances she shows an average, a face neither of them has.
6. **Far-off good is learned slowly,** about one beat further back each time.

## 6. How living changes her

Only the lists change. *He within* becomes more like him; *she* becomes a little like whomever she lent herself to.

- **Simulating someone moves the self toward them** (Meyer 2019): eight studies; still so 24 hours later. *Abstract only.* The self as reported, not a face.
- **Characters one identifies with lie closer to the self:** in 19 viewers, the more they tended to identify, the smaller the difference between self and character in a self-related frontal area (Broom 2021, results read). A link, not a change. For friends it was *not* shown (b = −0.32, p = .44), which speaks against me.
- **Living together:** room-mates after seven months, in separate rooms, were alike in the face, r = .43 against −.15 in random pairs (Anderson 2003, by reader R07; 35 pairs, never repeated).
- **An act on its cue** rises fast, then levels, median about two months (Lally 2010, by R16.1). The curve of 4b has that course but no plateau.

*Size.* Some months together should move her by at most a quarter of the spread between people (evidence 01). Here size hangs on β, trained within single recordings, where it pays to forget "people in general" fast. **I expect her to change too quickly,** and cannot mend it without choosing a number.

## 7. Nearest relatives

- **Attention over stored examples, kNN-LM** (Khandelwal 2020): nearest contexts by softmax of negative distance, then what followed. Line (1) *is* that, with one store per person, her own body in the cue, and lack tilting the choice.
- **Shared workspace** (Goyal 2022): modules compete by softmax to write into a small common store, which is sent back to all. Nearest to line (2). There the common place is empty storage and the modules are general specialists. Here it is a body that hungers and moves *without* any writer; all writers run one operation and differ only in what was lived with them; one of them is the body's own past.
- **MOSAIC** (Haruno 2001) and its social extension (Wolpert 2003), *abstracts only*: pairs of predictor and controller, chosen by how well they suit the situation. Nearest in spirit. The abstracts name no needs, and its modules are kinds of object, not people.
- **State-space models:** one state, one fixed law of motion; here the law is a growing list. **Memory networks:** one reader, one store; here several stores read the same body and answer one another through it.

*What is new, if anything:* the place where the inner ones meet is a needy body that has to be lent, so that hearing someone and acting against them compete for the same thing.

## 8. To the last, and most in doubt

**Defend:** one body, given away in shares that sum to one, herself only one of the takers. The jump, the deafness, the coming back and the two ways of getting rid of someone all follow from it.

**Doubt most:** that *nearness* decides who gets the body. It rests on one scanner study and on what actors tell. If people also lend themselves to those quite unlike them, out of fear or love, line (2) is wrong at its heart. Next: "the rarer is the worse". And s, which decides whether she hesitates or jumps, is trained on recorded talk where hardly anyone wants something badly.

## Sources and access

| Source | Read |
|---|---|
| S. Brown 2019, 10.1098/rsos.181908 | Most of it, by Europe PMC's open service |
| G. H. Brown 2019, dissertation, Antioch, "Blurred Lines Between Role and Reality", by OhioLINK | Part: results, limits |
| Broom 2021, 10.1093/scan/nsab021 | Part: introduction, results |
| Goyal 2022, arXiv 2103.01197; Khandelwal 2020, arXiv 1911.00172 | Parts: sections 1 and 2 |
| Meyer 2019, 10.1037/xge0000565; Haruno 2001, 10.1162/089976601750541778; Wolpert 2003, 10.1098/rstb.2002.1238 | Abstracts |

Not opened: Hannah 1994, 10.1006/jrpe.1994.1020, on actors' personalities during rehearsal, the most direct test of 4b. Not checked: whether Seamless Interaction gives direction of gaze.

**Refused:** digitalcommons.colum.edu (403). No connection: citeseerx.ist.psu.edu. Two server errors for one paper at Europe PMC.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
