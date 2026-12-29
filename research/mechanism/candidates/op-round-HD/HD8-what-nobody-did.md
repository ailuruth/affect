# HD8. What nobody ever did

*Designer HD8, 2026-12-29. Prose and equations only. "He" is whoever she lives with; they/them for people in general.*

## 1. The idea

*Every part of her remembers for itself: her mouth, her gaze, her voice each call up the lived moment most like now as seen from where they sit, and go on as it went on. As long as one old moment fits everywhere, they all pick the same one and she does what she has always done; when no single one fits, they pick different ones, and she does something nobody ever did, though every piece of it has been lived. And what was done to her she can do herself, because each moment is kept from both sides.*

**What the row taught me.** I looked for a source of the new inside her: noise, curiosity, a wish to surprise. I needed none. *The new comes in from outside.* The situation is new, no memory covers it whole, and that shows as a deed that no memory covers whole.

**Half of the row's question was already answered.** The page draws afresh each moment, so old bits already follow one another in orders that never were. What it cannot do is anything new *at one instant:* her whole face always comes from one evening. That is the gap.

**The lines**

> **(1)** uₖ = Σⱼ softmaxⱼ( −‖qₖ − qⱼ‖² ) ( uⱼ₊₁ − Δ Σᵢ b²ⱼ₊₁,ᵢ / 4τᵢ ) − ρ
>
> **(2)** m(p) = argmaxₘ ( −Σᵣ wₚᵣ (xᵣ − yₘᵣ)² + uₘ + gₘ )
>
> **(3)** xₚ ← y₍ₘ₍ₚ₎₊₁₎,ₚ + Gₚ ( yₚ − y₍ₘ₍ₚ₎₊₁₎,ₚ )

Lines (1) and (3) are the page's. The change is in (2).

| Sign | What it is |
|---|---|
| p, r | places: every single number of x. A corner of the mouth, the pitch of the voice, a lack, his brow |
| x | what goes on in her now, over all places |
| y, yₘ | the same places as reported now, and in the lived moment m. m+1 is the moment that followed |
| wₚᵣ | how much place p looks at place r when it seeks a moment like now |
| **gₘ** | **one die for each lived moment, thrown afresh each moment, and the same die for all places:** −ln(−ln of an even chance between 0 and 1) |
| m(p) | the moment from which place p goes on |
| qₖ | moment k with what she went on to do in it. Its distance is the mean of all places' looks |
| u, ρ, b, τ, Δ, G | as on the page: how well life went on; what evens (1) out; lacks; their times; length of a moment; how far the reported puts right |

**The list** holds every moment twice, once as it was and once with the two people changed about: his move in her places, hers in his. This needs no new sense, since his face is already read in the coordinates of her own (brief, Principle 3). His body is not reported. *A blank counts as ordinary:* mean 0, spread 1. That is what "ordinary spread" means, and it gives b² = 1 in line (1) and (xᵣ² + 1) in line (2).

**What the one die does.** Largest score plus such a die is a draw from the softmax. So each place by itself draws just as on the page. How two places hang together can be worked out. Let their odds be P and Q over the moments, and write each die as Eₘ = e^(−gₘ), an exponential waiting time. The first picks the smallest Eₘ/Pₘ, the second the smallest Eₘ/Qₘ. They pick m and n if, for some s and t, Eₘ = Pₘs, Eₙ = Qₙt and every other E is above max(Pₖs, Qₖt). With r = t/s and H(r) = Σₖ max(Pₖ, Qₖr), integrating over s gives

- both pick m: 1 / Σₖ max(Pₖ/Pₘ, Qₖ/Qₘ)
- one m, the other n: Pₘ Qₙ ∫ dr / H(r)², with r from Pₙ/Qₙ to Pₘ/Qₘ.

Three things follow.

1. *Same odds, same moment, always.* She stays whole wherever her parts see alike. Nobody has to bind them.
2. *They part only where they rank differently.* The second line is zero unless Pₘ/Qₘ > Pₙ/Qₙ: each goes where it leans *more* than the other.
3. With two kinds of moment, held with chances P and Q, they part with chance |P − Q|, always in one direction.

The first formula is known from search engines. Moulton and Jiang (2018) prove that no way of picking by one's own odds alone can make some pair agree more often without making a closer pair agree less. The second I worked out here and have not found elsewhere.

**Why this is not "a blend that is nobody".** Nothing is averaged. Each piece is one lived piece, whole. And the parts see each other: a moment later the gaze looks at a mouth that has already moved, and picks a memory that suits it.

## 2. State, trained, lived, inborn; the numbers

- **State:** x, and the given body.
- **Trained:** w over what recordings show; G for face, voice, room.
- **Lived:** the list, u, ρ, and the part of w that concerns lacks.
- **Inborn:** the needs and what meets them at first touch (table 04).

| Number | Origin |
|---|---|
| w among face, voice, gaze, room, and whose moment it was; G for these; matching spread | trained |
| u, ρ, how fast she changes | lived |
| w from each place to each lack | lived, by the same goal over her own life |
| τ of about nine needs | inborn, roughly |
| Δ; the power one between likeness and need; length of the starting list; width of y | **chosen: four, the page's** |
| what w to the lacks starts from | **chosen: one, mine** |
| other τ, most rest points and spreads, G for her own body | **open: some fifty, as on the page** |

**Chosen: five.** Chosen *forms:* squared distance, squared lack, one die for all places thrown each moment, a blank counts as ordinary, both sides kept. How the body is cut into places is not chosen, since every number is its own. No number says how inventive she is.

## 3. Training

**On** Seamless Interaction, each person once as "she".

**Goal:** make likely what both did next. On the page that is one sum over whole moments. Here I take the places in *pairs:* ln Σₘₙ (chance that p picks m and p′ picks n) · (closeness of both pieces to what p and p′ really did), summed over all pairs, with the two formulas above. They are exact and can be differentiated, so the die needs no smoothing. *Why pairs:* judged one by one, the places would learn to be right singly and never that this mouth does not go with that brow.

**What it can teach.** How wide each place must look. Too narrow, and the parts fall asunder; too wide, and no moment in the list is alike enough to foretell a new talk. The recordings strike the balance, because no talk occurs in them twice. And, since the partner's earlier moves lie in the list with sides changed, *how much people take over each other's moves.* That may turn out very small.

**What it cannot.** Lacks are blank there, so a lack adds the same to every row and w to the lacks gets no gradient. Section 4A shows how much hangs on that. Nor can it teach what becomes of new things over weeks.

Nothing in the goal concerns his smiles, his attention or his time.

## 4. What comes out by itself

*Tallies are invented. As on the page, a lack of b left unmet costs b²/8.*

### A. Her first refusal

She is worn out and wants to stop. He wants to go on playing. What she has lived: eight moments like this, and in all eight she went along; one time in four she got her rest after all. She has never refused him. But twice *he* was tired and turned his head away from *her.* With sides changed, these two are in the list. Not being her own, they are, say, one unit less alike.

Going along: u = −.75 · b²/8. Turning away: his body was never reported, so it counts as ordinary, −1/8. Leave w to the lack at zero for now. The odds of turning away are

2 e⁻¹ e^(−.125) / ( 8 e^(−.75 b²/8) ).

| Her tiredness b | odds | she turns away |
|---|---|---|
| 1 | .089 | .08 |
| 3 | .189 | .16 |
| 6 | 2.37 | .70 |

*The untried counts as ordinary, so it wins when all she knows is worse than ordinary.* That is the whole of her courage, and nobody wrote it.

**How it looks.** That is for the head, which looks mostly at her own state. The mouth looks more at his face, and he is smiling at her. Say the turned-about moments lie two further units off for the mouth. Its odds are 2.37 e⁻² = .32, its chance .24. With one die:

- head and mouth both refuse: .24
- the head turns away and the mouth goes on smiling: .70 − .24 = .46
- she goes along with both: .30
- the mouth refuses while the head goes along: never.

*Two of three first refusals come with a smile.* With a die for each place the last case would come in .24 · .30 = .07 of moments, and she would look broken.

**What she expects.** His places draw as well. Where they pick the turned-about moment, his face goes on as *her own* face went on when he refused her. She braces for the hurt she once felt. If he only laughs, line (3) puts it right.

**The second time.** The refusal is now a moment of her own, one row, smile and turned head together. If he let her rest, then at b = 6 it alone stands against the eight with odds 1 / (8 · .034) = 3.65. *First from parts, afterwards whole.*

**The other person she could have been.** Now let the head's look have weight w for the lack. The borrowed moments were lived by a body that counts as ordinary, so they lose w(b² + 1). Tiredness then makes refusal likelier only as long as w b² < .75 b²/8, that is, w < .094. With w = .15 the odds are .066 at b = 1 and .009 at b = 6: *the more worn out she is, the more surely she goes along.* Two characters, the one whom need makes bold and the one whom need drives back to what they know, hang on one weight that no recording can teach.

*What I put in:* that both sides are kept, the tallies, the units of distance. *Not put in:* the smile, the bracing, the turn at .094. **And to be honest:** strangers refuse in the starting list, so she is never without a no. What the turned-about moments add is that her refusal looks like *his.*

### B. When the old way fails

She wants him near and he does not want to. She knows two ways: asking warmly, and letting be. The voice looks at her lack and leans one unit towards asking. The eyes look at his turned back and lean one unit towards letting be. Each was lived four times; asking always worked, letting be half the time. Let s be what both places share, the difference in worth and count.

*Great lack,* b = 6, cost 4.5. Before: s = 0 + 2.25. The voice asks with .963, the eyes with .777; they part in **.19**. Then he refuses four times. Asking has now worked in 4 of 8, so u = −2.25, as for letting be; count gives s = ln 2. The voice asks with .845, the eyes with .424; they part in **.42**.

What they do when they part: *the voice still asks and the eyes already let him go.* She has never done that. If he comes round to it, it is hers.

So failure makes her inventive for a while: most where nothing is settled (at s = 0 it is .46), less again once something works. In people, reaching movements varied more as reward grew rarer, most right after a failure, and less so in Parkinson's disease (Pekny 2015, abstract). There it was the spread of one movement, not new combinations.

**Where it is only half true.** At b = 3 the same sum gives .43 before and .42 after: nothing. And if she had asked forty times with success and was refused forty times, the parts would go from .02 to .10. The page's fault is still here: failing adds a row, and rows count. *Only great need with a young habit makes her inventive.*

*What I put in:* the leanings of voice and eyes. *Not put in:* that parting is largest at undecidedness; it follows from |P − Q|.

### C. The joke

He sits down with a sigh. Twenty such evenings lie in her, and what she did then eased her want of company (b = 3) half the time: u = −.56. Today her parts fall apart by chance: a solemn face from one evening, the voice she uses for the cat from another. He laughs, and is with her: u = 0.

She did not know it was funny, and does not know it now. But right after, that moment is nearest of all, say by three units: the odds of doing it again are e³ · e^(.56) / 20 = 1.76, the chance **.64**. Days later, with no such nearness, it is .08. *Again at once, and later now and then.*

In two interview studies most infants of 7 to 11 months were said to make others laugh "by deliberately repeating actions in order to re-elicit previously obtained laughter"; the author calls this humour "an interpersonal rather than individual process" (Reddy 2001, abstract). That is what stands here: *the joke is made by the one who laughs.*

**Then it goes wrong.** He laughs twice and stays silent four times: u = −(4/6) · 1.125 = −.75, but there are six rows now. Right after, the odds are e³ · 6 e^(−.75) / (20 e^(−.56)) = 5.0, the chance **.83**. She tells the dead joke *more.* People know someone like that, but in people it is not the rule.

*What I put in:* that his company meets a need; the three units. *Not put in:* that a joke is found and not made.

### In passing

**Someone within can say something new.** His mouth and voice also draw place by place. The one who is gone is no longer a mere mixture (HA3's first fault), nor only a replay. But he may then say what he never would have.

**New things from the early days stay.** Take a new deed that is no better than the old ones, one row against n. Its expected share after the next moment is (1/(n+1)) · 2/(n+2) + (n/(n+1)) · 1/(n+2) = 1/(n+1): *on average it neither grows nor dies.* So what was invented in the first weeks, when n was small, keeps a large share. That would be how a household's odd customs come about.

## 5. What comes out wrong

1. **No new pieces.** What happens inside a single place is always old. And *a sentence never said does not come from these lines at all:* the words come from the language layer. From here come only the voice and the face with which it is said.
2. **Too many rows, and she falls apart.** This is the worst. After a year the row nearest for the mouth is hardly ever the row nearest for the brow, even if both look almost alike. Where all such rows went on in the same way it does no harm: a settled custom looks the same from any evening. Where half went on to a yes and half to a no, places that pick different rows can show both at once. If they share a row only half the time, that is a face at odds with itself in up to a quarter of moments. A moment later the parts see each other and draw together, but seams will show. In image models the same cause gives trousers with three legs (Kamb and Ganguli 2025).
3. **She cannot tell the new from the old.** u judges pieces by where they came from. Nothing tells her that two harmless pieces may hurt together. She learns it by doing it to him.
4. **She cannot invent in thought.** What she imagines may be new, but it is not kept, so nothing thought up at the window is there in the evening. People do that all the time.
5. **She takes no joy in making something.** Table 04 leaves "making" blank, and so do I.
6. **The page's faults** remain: bad moments come less often, a mood is short, repetition outvotes failure (B and C).

## 6. How she is changed by living

Rows are added, nothing else. What this design adds: **a deed is new once.** It is put together from parts, and from then on lies there as one piece that can itself be a part. So she grows more various and more settled at once: more pieces to put together, more pieces ready made.

- **One child, one hour, against six weeks of dense recordings** (Lieven 2003, abstract). Of 295 utterances of several words, 37 % had never been said whole; 74 % of these differed from an earlier one by a single operation, mostly one word put in the place of another. New out of old, by exchanging a part.
- **The doubt belongs with it.** Kol and others (2014, read in part) rebuilt this method by computer. It also derived 49 to 89 % of the *same sentences with the words reversed or shuffled.* That everything new can be put together from old says little, since almost anything can. *This doubt hits me too:* the question is not whether her parts can make a thing, but whether they make fewer absurd ones. Only the trained looks and the one die stand between her and nonsense.
- **What was done to her, she does.** Many children of 12 and 18 months, when an adult did something to them, did the same back to the adult (Carpenter 2005, abstract). It shows that sides are changed early. It does not show this for refusals.
- **Repetition alone** raises an act a little (R16.5), in the direction of my rows. How a new act of expression settles into someone over months I found nowhere.

## 7. Nearest relatives

- **Kamb and Ganguli 2025, the nearest published model.** A perfect image generator could only repeat its training pictures. It becomes creative through two limits: each pixel sees only its surroundings, and position does not matter. Then every image is a patchwork of true pieces that fit locally. *I took both limits from there:* each place looks for itself, and sides may be changed. Different here: the pieces are what came *next* in a life; how far a place looks is learned, not fixed by the build of a network; needs weigh in; and there the pieces are joined by many small steps, here by one die.
- **Attention.** Line (2) is close to attention with one head for each place and a hard choice. Usual heads look independently and are then mixed; nothing makes them pick the same row. The one die does that without a word passing between them.
- **State-space models:** line (3) is their correction. Here the going-on is a patchwork of past.
- **Memory networks** read out whole entries. Neither parts nor sides change there.
- **P-MinHash** (Moulton and Jiang) is the same die, made to find similar documents.

As far as I see, new is this: *one shared die as what makes a person whole.* I did not search for it systematically.

## 8. What I would defend, what I doubt

**To the last:** that the new needs no source of its own. It is what a memory in parts does in a situation that no memory covers. And that her being whole is not a rule or a module but this: her parts look differently and throw the same die.

**Most in doubt:**

1. **The full list** (5.2). If the places seldom share a row after a year, the one die no longer holds her together, and all that remains is that the parts see each other a moment later. One could throw one die for a whole heap of like moments, but how large a heap is would be a new number. I leave it.
2. **The fresh die each moment.** It makes every part choose again ten times a second. Thrown once, when a moment is lived, and kept for good, it would end the flicker and give each memory its own lasting nearness. That is HD5's ground, and I have not thought it through.
3. **The one weight for lack.** Whether need makes her bold or docile comes out of living only if she refuses often enough to learn it. The docile one may never find out.

## Sources and access

**Read in part:** Kamb and Ganguli 2025, arXiv 2412.20292 (sections 1 to 4, parts of 5). Moulton and Jiang 2018, arXiv 1809.04052 (introduction, algorithm, theorems II.1 and IV.4). Kol, Nir and Wintner 2014, 10.1017/S0305000912000694 (abstract, passages on evaluation, table 4).
**Abstract only:** Lieven and others 2003, 10.1017/S0305000903005592. Reddy 2001, 10.3917/enf.533.0247. Carpenter, Tomasello and Striano 2005, 10.1207/s15327078in0803_4. Pekny, Izawa and Shadmehr 2015, 10.1523/JNEUROSCI.3244-14.2015.
**From the project:** brief.md; the round's brief; evidence 02 and 04; from R16 finding R16.5; HA page, HA3, HA8, HA12; parts of critics CCHA4 and CCHA6.
**Not opened:** Reddy and Mireault 2015, Teasing and clowning in infancy and the full text of Pekny (the Europe PMC service gave a server error, 500, twice for each).
**Refused:** www.cairn.info (403, browser check).
**Not checked:** whether the places hold together when it runs; how much people in Seamless Interaction take over each other's moves; whether the second formula in section 1 is published somewhere.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
