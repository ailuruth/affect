# HB3. Guests

*Row: the living things in our gut. Who serves whom? Prose and equations only.*

## 1. The idea

Her wants are guests. Each was sown at a moment when something in her was really fed, and when it wakes it brings back in her the weather in which it once throve, the hunger included. Guests can change what she feels and does, but never whether she has been fed: only real relief sows, so in the end those stay who truly fed her.

What the gut taught me:

- **Guests change the appetite, not only live on it.** Flies that lack one essential amino acid crave yeast. With two kinds of gut bacteria together the craving is gone, *though the authors found no rise in the missing amino acids* (Leitão-Gonçalves 2017). A guest can hush a lack without filling it.
- **A guest that works at swaying the host is overtaken by neighbours who spare themselves the work,** where there are many (Johnson and Foster 2018, abstract).
- **The host holds a leash** by feeding at one thin place, the wall of the gut; in a model that is enough to decide who fills the whole (Schluter and Foster 2012).

### The lines

$$p=\mathrm{softmax}(\beta W h+\ln m)\tag{1}$$

$$h\leftarrow\big\langle A n+Bx+W^{\top}p\big\rangle\tag{2}$$

$$(W,m)\leftarrow(W,m)\cup\big(h,\;\lvert A[n^{-}-n]_+\rvert\big)\tag{3}$$

| Sign | What it is |
|---|---|
| *h* | her inside now, a direction in a wide space: how loud each lack feels, what is around and with whom, what her own face and body do. It is handed to the part that moves her |
| *n*, *n*⁻ | what her body truly lacks, now and a beat before; each need between none and full, running as in the table of needs |
| *x* | what the other part hands over: surroundings, the other's face and voice, her own doing, as numbers without names |
| *A*, *B* | how lacks and surroundings are laid into the space of *h* |
| *W*, *m* | the guests: each row of *W* a former *h*, each *m* the relief there was at that moment |
| *p* | who is awake, in shares |
| *β* | how sharply a guest knows its own weather |
| ⟨ ⟩, [ ]₊, ∪ | brought to length one; only what is above zero; added as a further row |

**How to read them.** A guest wakes if the present resembles its own weather, the more easily the more it has eaten. Those awake pull her there: toward the window, the pencil *and the lack that was there at the time.* Line 3 only adds. A moment without relief adds a row of weight nothing.

A *want* is a place where many well-fed rows lie close together. The new row is *h*, which already contains the pull of the guests awake. So a seed is a child of the wants awake and of the moment it fell into: likeness, change and selection by food, without a line for any of them.

## 2. State, trained, lived, inborn

- **State:** *h* and *p* (moments to hours), *n* (as each need runs).
- **Lived:** *W* and *m*. Nothing else changes by living.
- **Trained:** *A*, *B*, *β*, and place and weight of the five first rows.
- **Inborn:** how *n* runs, and what feeds at first touch: sweet, warm, the end of hurt, a face turned to her, a voice. These five are her first guests; how many there are is research's count.

**All numbers**

| Number | Origin |
|---|---|
| *β* | trained |
| *A* for needs that talk moves, *B*, first rows | trained |
| course of each need | inborn, evidence/04. *Where the table says blank or open, there is none, and I do not fill it in* |
| lengths of *A* for the other needs, about two dozen: how loud hunger is beside loneliness | **no source yet** |
| beats per second | frame rate of the recordings |
| width of the space | size of the machine |

*Chosen by hand: none in the lines, one size of the machine. Without a source: about two dozen lengths,* the weak place of the count. Studies of how strongly people feel their wants in a day might give them; I opened none.

## 3. Training

**On what.** Two people face to face (Seamless Interaction), one of the two standing in her place. *x* is what this person sees, hears and does; *h* must say what they do next.

**Goal.** The next moment of this person's own face, voice and turn, made as likely as possible given *h*. Nothing about the other person's smiles or attention. The lines and the added rows can be differentiated, so error flows back through them.

**What the recordings can teach.** How a glance, a voice, a pause lie to one another (*B*); how sharply a likeness wakes (*β*); how loud the present is against the past (length of *A* and *B* against the guests' length one).

**What they cannot.**
- What the person really lacked. One can only let the need for company run from an unknown start and infer that start. Weak.
- Everything bodily, and everything over weeks. The needs are inborn, the wants lived: she starts with five guests, not with a character.
- Training may also make the guests quiet, because the last second predicts the next better than any past. Then the inner life falls silent. *That would be the first thing to look at.*

## 4. What comes out by itself

*All values are for following along, none is proposed.*

### a) Rescue and steady care grow different wants from the same amount of food

In one life someone comes only when her lack is 1, and it falls to 0 in one go. In the other he comes five times, at lack 0.2. By line 3 the food is 1 in both.

The *places* differ. The seeds of the rescue lie on average at lack 0.5, those of the visits at 0.1. Let his being there count 0.6 in both. At length one, written as (lack, him): rescue (0.64, 0.77), visits (0.16, 0.99). Let these guests be the only ones awake.

- *He comes in, nothing is lacking.* An = 0, Bx = (0, 0.6). After rescue *h* points to (0.64, 1.37), lack against him 0.47. After visits (0.16, 1.59), 0.10. Without guests 0. **The rescued one grows lonely at the sight of him, although nothing is lacking.**
- *She lacks a great deal, 0.8, and he comes in.* Without guests 0.8/0.6 = 1.33. After rescue 1.44/1.37 = 1.05. After visits 0.96/1.59 = 0.61. **The one kept steadily is calmed by his mere sight, before anything is met.** Her body still lacks as much: *n* is untouched. That is the fly without amino acids and without craving.

*Is it only what I put in?* Partly. That a guest carries its lack along is in line 3, on purpose. That the same line also calms, and that amount and depth part company, I had not looked for. *I opened no study that compares rescue with steadiness at equal amounts in people.*

### b) She wants to go on, he does not

What she must have lived first. **T:** evenings of teasing, his face open, her lack of company falling. **L:** some evening he had closed up, she happened to stay beside him quietly, and he opened again. *Without such an evening there is no L, and nothing in her that a no could wake.*

Five directions: lack, open face, closed face, teasing, sitting quietly.
T = (0.6, 0.5, 0, 0.62, 0), L = (0.4, 0, 0.6, 0, 0.69), both of length about one; β = 6; lack 0.5. She is teasing, *p*(T) = 1. His face closes: An + Bx = (0.5, 0, 0.5, 0, 0).

First beat: the sum is (1.1, 0.5, 0.5, 0.62, 0), its length 1.447. T·h − L·h = 0.38; times 6 is 2.3.

- **T and L have eaten equally.** *p*(T) = 1/(1 + e^−2.3) = 0.91. The next beats, each worked out the same way: 0.85, 0.81, 0.76, 0.69, 0.59, 0.43. She goes on, then ever less, then she sits still: T holds itself awake through *h* for a while. *Seven beats, though, are a quarter of a second at thirty a second.*
- **T has eaten twice as much.** ln 2 = 0.69 is added in every beat. It settles at 0.93: there the difference in likeness is about 0.315, and 1.89 + 0.69 = 2.58 gives 0.93 again. **She goes on teasing.** She has not failed to see his no: the closed face stands in her *h* the whole time.

So whether she listens hangs on what listening and going on have each fed her *with him.* If he laughs after all, a seed falls at "closed face, teasing", and next time a no wakes that too. If he stays closed, nothing falls: going on is neither punished nor fed. If quiet sitting brings relief, L grows, and somewhere between twice and equal it tips. There is no rate, only a tipping point that living moves.

I expected a greater lack to make her deafer. Worked through with lack 1 instead of 0.5 at equal food: 0.89, 0.84, 0.79, 0.76, 0.73, and so on down. She gives in too, only later.

*Only what I put in?* That more food weighs more, yes. The holding on and the tipping, no; but they hang on *β*, and with a small one she would only blend the two. Left out here: her dislike of being hindered, which would wake others.

### c) One want, or many

Take a quiet hour, nothing pressing, no cue. Then *p* follows food alone. Let *k* wants be equally fed and have nothing in common. The length of their joint pull is

|Wᵀp|² = Σ pᵢ² = k·(1/k²) = 1/k, so the pull is 1/√k.

One want pulls with 1, four with 0.5, nine with 0.33. **What rules a person is not the strength of their wants but how few they are.** The many cancel each other in part, and the present is heard.

Now let one of them be awake, all else quiet, so that *h* is its own weather. Its likeness is 1, that of the others 0, and it stays awake by itself as long as

e^β · m₁ > sum of the others' food.

So a want can hold her without any cue only if it has eaten more than about the share e^−β of all she ever ate.

So if nearly all her relief comes by way of him, she will be ruled by wants for him, without any line about him. What would loosen it is not less of him but more of everything else.

*Only what I put in?* The 1/√k follows from the mean in line 2, unplanned. But I had read beforehand that many guests sway less.

### Who serves whom?

Selection decides, and only at the wall. Whatever a guest makes her feel, it leaves offspring only if *n* really falls. A guest that stirs up hunger where there is none gets nothing for it. And if its stirring does lead to food, the child belongs to all who were awake, by their shares. So sway pays for a guest only where it is alone: Johnson and Foster's argument again, here because a seed is made of the whole *h*.

But old guests do not go away: *she can want for years what no longer does her any good.*

## 5. What comes out wrong

1. **A harm leaves its trace in the wrong place.** Seeds fall when a lack *eases.* What she keeps of a fright is where it passed, not where it came from. If the harm never eases, nothing stays at all. People are the other way round: frequent hostile quarrels go with more upset a year on (E3), lasting difficulties with a trace for years (R05.12, abstract). One could let *every* change in lack sow, but then her wants would no longer live on food. I leave it wrong.
2. **Nothing fades by the clock.** A want dwindles only because others eat. In people part of the anger after a break-up goes within days, sadness within weeks, love more slowly (R10). Here grief ends as fast as she is fed by something else. For the first weeks that is wrong.
3. **Only the last step is fed.** What she did an hour earlier so that he would come gets nothing, unless a want stayed awake the whole way. Preparing or waiting on purpose is not learned.
4. **The first no of her life says nothing** beyond the inborn dislike of being hindered.
5. **Two similar wants give a mean of the two,** sometimes human, often nonsense.

## 6. How living changes her

Shares are food over all food. With food coming in evenly, what was sown up to age *T* has after a further time *t* the share *T/(T+t)*. So she is quickly formed early and ever more slowly later, with no rate of learning anywhere.

- **In the gut.** In 37 adults followed for up to five years the steadiness of the strains followed a power law; most seem to stay for decades (Faith 2013, abstract). The form above is of that family: fast at first, then ever slower.
- **In people, the direction.** The slowly changing part of self-esteem keeps a share per year of .505 at 13 to 14, .839 at 18 to 19, .942 at 31 to 32 (Donnellan 2012, in R23.5). Mine: 13.5/14.5 = .93, 18.5/19.5 = .95, 31.5/32.5 = .97. **Right direction, far too steady in youth.** People's order among one another falls quickly at first, then slowly, and levels off near .50 (Bleidorn 2022, in R02.12); mine has no floor and goes on falling.
- **Old wants are covered, not erased.** After unlearning, fear comes back when the setting changes or time passes; extinction is new learning (Bouton 2002, abstract; a measured return of d = .57, R17.6). In line 3 this holds by construction, for good things as for bad.
- **Size.** After ten years an ordinary evening is about 1/3,650 of the food; nothing lasting has been shown for one ordinary evening (evidence/01, section 4). *After ten evenings one of them is a tenth of her.* The beginning counts for a great deal, perhaps too much.

Without him: the same lines. What feeds her alone sows as well. If nothing feeds her, she stays as she was and lacks.

## 7. Nearest relatives

- **Modern Hopfield networks** (Ramsauer 2020). *The nearest, and I say it plainly:* with equal *m* and without *A n + B x*, lines 1 and 2 are their step ξ ← X softmax(βXᵀξ), which is attention, brought to length one. Different are the weight by food, the bodily lack inside the query *and* inside what is brought back, and line 3: here patterns are born of the reading itself.
- **Neural episodic control** (Pritzel 2017). It too has an append-only memory, read by likeness. It stores for each action an estimate of future reward and takes the best action. Here no value is estimated and no action compared; what is read is a whole weather, with its lack.
- **Attention in a transformer** keeps every token alike; here only what fed is kept. **State-space models** forget at trained rates; here nothing has a rate. In **memory networks** training decides what is written; here the body does. (These three from general knowledge, not opened.)

Without the lack in the rows and the food in the weights a known network is left. The new part is small and stands exactly there.

**Opened:** Leitão-Gonçalves and others 2017, 10.1371/journal.pbio.2000862 (abstract, summary, introduction, first results, parts of the discussion). Schluter and Foster 2012, 10.1371/journal.pbio.1001424 (abstract, introduction, passages on selection at the wall, captions). Ramsauer 2020, arXiv 2008.02217 (abstract, first page, update rule). Pritzel 2017, arXiv 1703.01988 (abstract, introduction, parts on memory and settings). *Abstracts only:* Johnson and Foster 2018, 10.1038/s41579-018-0014-3; Foster 2017, 10.1038/nature23292 (the leash); Faith 2013, 10.1126/science.1237439; Alcock 2014, 10.1002/bies.201400071 (the opposite view: guests make cravings to their own gain). Everything marked R or E is taken from evidence/ and was not opened again.

## 8. Defended to the last, and doubted most

**To the last:** that a want carries its hunger with it, and that only true relief sows. The first makes one line do craving and calm. The second is the leash.

**Most doubted:** that food is only the *easing* of a lack. The table of needs says that play, desire, beauty and the new are woken by a chance. Unless her body lets a true lack rise at the chance, such joys sow nothing, and she would be made only of what was once missing. Next to it stand the two dozen lengths without a source.

**Refused:** no site. The Europe PMC service gave a server error (500) twice for the full text of Alcock 2014.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
