# GZ11. The moment itself: thick, lacking, held

## 1. The idea

Only two things are happening in her now: what goes on in her, and what she lacks. Everything else is ground, and the ground says nothing until she stands on it. A memory is the ground carrying her somewhere the world is not carrying her; a wish is the same with a lack behind it and the world holding her back; a mood is a lack that, by way of the ground, keeps itself awake.

**The lines**

(1) ẋ = G·softmax(A(x, n)) + K(w − x) + ξ

(2) ṅ = α(x)∘(1 − n) − β(x)∘n

(3) Ġ = ‖d(n∘n)/dt‖₁ · (ẋ − G·softmax(A(x, n))) · softmax(A(x, n))ᵀ

| Sign | What it is |
|---|---|
| x | what goes on in her now: seen, heard, body, face, hands, inward parts |
| n | what she lacks, one entry per need, 0 to 1 |
| w | what the senses report, her own body included; a part on which no sense reports holds nothing |
| A | what counts as "the same place"; each row is one place, made of goings-on *and* lacks |
| G | the ground: for each place, which way it leads |
| K | how firmly the senses hold each part |
| ξ | her own unrest |
| α, β | how each need fills, is raised and is eased by what goes on in her |
| ∘, ‖·‖₁ | entry by entry; sum of the sizes |

In (3) the ground gives towards where she in fact moved, by as much as her needs moved meanwhile.

**Where it comes from.**
- *Husserl:* the now is not a point; the just-past still sounds in it. Here that is only the slowness of x and n. No part has the job of remembering.
- *Sartre's café:* Pierre is missing there only because one came to meet him. Absence is the world not holding what one is led to.
- *Droplets walking on a shaken oil bath.* The drop makes waves, and the waves push the drop. They fade with "a characteristic memory time τ related to the distance to the Faraday instability threshold" (Perrard 2014): how long the past acts depends on how nearly the bath sustains itself.

### The three hard things

**A wish for something absent.** The ground leads towards him with strength g; the senses report an empty chair, w = 0. She comes to rest where g + K(0 − x) = 0, so x = g/K. He is there in her, faintly, and two forces cancel. *That standing strain is the wish.* Its content is its direction, so nothing needs to name or store "him". When she closes her eyes, those parts are held by nothing: x runs on to the whole face and the strain is gone. The same ground then gives a daydream.

This separates needing from wanting. A song they both know changes her place and so g, though n has hardly moved: she suddenly wants him and lacks no more than before.

**The memory of one evening.** Nowhere is it kept as an evening. While her needs moved, each place she passed learned which way she went on from it. If her needs changed by D in all at a place that took her whole weight, then along (3) the distance between where the ground led and where she went shrinks to e^(−D). One need going once from full lack to none gives D = 1, so 63 % is written at one go. An ordinary evening with D = 0.1 writes 10 %. Brought back to one of those places, the motion runs on from there and halts where she had come to rest. Many alike evenings share their places and become "our evenings"; one unlike the others keeps its shape.

**A mood.** After a quarrel n is up. That changes her place, for n stands inside the softmax, so everything is met from elsewhere. If from there the ground leads to pictures that raise the same need again, the lack feeds itself. Close to rest, call one need n, let c·n be the weight of the places it wakes, g their lead and u how strongly that picture raises the need. Then x = g·c·n/K and

ṅ ≈ u·g·c·n/K − β·n = −(β − ℓ)·n, with ℓ = u·g·c/K.

A mood lasts about 1/(β − ℓ): as with the drop, by the distance from sustaining itself. No mood time is set anywhere.
## 2. State, trained, lived, inborn; the numbers

- **State:** x (fractions of a second to minutes), n (seconds to days).
- **Trained, then fixed:** A, K, the spread of ξ, the first ground G₀.
- **Lived:** G and nothing else.
- **Inborn:** that needs exist, which fill by themselves and which are raised by events (file 04), and the signs of α and β at first touch: sweet, warm, hurt, a face, a voice. Later things touch her needs only because the ground leads from them to these.

| Number | From |
|---|---|
| Entries of A, K, G₀, spread of ξ | trained |
| G | lived |
| How many parts x has, how many places | **chosen, 2** |
| "One need's whole span writes at strength one"; the square in (3) | **chosen, 1 unit and form** |
| α, β: about two per need, some sixty | roughly nine clocks have a known order of size (file 04). The social ones can partly be trained. **For about fifty I have no measured source** |

So three are chosen, and some fifty are a debt: setting those by hand would bring hand-coding back through line (2). Not solved.

The square *was put in to avoid a wrong result:* with ‖ṅ‖ alone, a day of small breaths would outweigh a loss. With it, a change counts by how great the lack is.

**How fast she changes** is not set as a rate. If her needs move by 3 in all on a day, spread over 100 places (both guesses), each place gets 0.03, and an ordinary way turns over in about 1/0.03 = 33 days. How finely A divides her day decides it.

## 3. Training

**On** Seamless Interaction (over 4,000 hours, over 4,000 people; abstract read). For each of the two people, w is the other's face and voice and their own body. x, n and G run along the conversation unseen.

**Goal:** make likely what this person sees, hears *and does* a moment later, given everything until now. The gradient goes back through all three lines, (3) included, so A is shaped so that what the first ten minutes wear in helps with the last ten. Nobody's smile, attention or time is in the goal.

**Can be taught:** how faces and voices lead on; how firmly the senses hold; what counts as the same place among people; perhaps which social things ease or raise what.

**Cannot be taught:** hunger, sleep, a night, a loss, any single relationship. Here the same lines are carried beyond where they were trained; the content is lived. And more than one set of needs will fit the same faces; the inborn signs settle that only partly.

## 4. What comes out by itself

All weights are made up to show the course.

**(a) She wants to be near, and he turns his face away.** Two places compete: "I lack closeness and he is near", with score 6n, and "his face turned off", with score 4. The first leads to reaching, +1. The second leads by g₂, which is lived. The lead towards reaching is (e^(6n) + g₂e⁴)/(e^(6n) + e⁴), with e⁴ = 54.6, e^1.8 = 6.05 and e^4.8 = 121.5.

| Lived before | little lack, n = 0.3 | great lack, n = 0.8 |
|---|---|---|
| nothing with him yet, g₂ = 0 | 6.05/60.65 = 0.10 | 121.5/176.1 = 0.69 |
| she was halted there and drew back, g₂ = −0.5 | (6.05 − 27.3)/60.65 = −0.35 | (121.5 − 27.3)/176.1 = 0.53 |
| he mostly gave way, g₂ = +0.6 | (6.05 + 32.8)/60.65 = 0.64 | (121.5 + 32.8)/176.1 = 0.88 |

*Step by step.* She reaches; he takes his hand away; the world pushes hers back; needs rise, so (3) is awake; the place learns "from here, back". What she learns is **what followed**, not what is right. If she went on and his face then showed hurt, the place *reaching on* learns to lead to that face. Next time the first movement of her hand already brings the picture faintly, the picture touches her needs, and the inborn drawing back sets in. She starts and stops halfway. I did not design this hesitation.

*What I put in:* that a greater lack weighs more against his face, because n stands inside the softmax. *What I did not put in:* the hesitation, and the third row. *What she had to live first:* his turning away and what came of it, several times, with her needs moved. Before that she has only what G₀ took from strangers in recordings.

**(b) He is away for three weeks.** In the kitchen, every evening, the ground leads to him, the chair is empty and her lack moves. Line (3) yields a little each time. With D = 0.15 an evening, after 21 evenings e^(−3.15) = 0.04 of the kitchen's lead to him is left. She lacks him as before, but the kitchen no longer brings him up. Then she passes the bench by the river. That ground is untouched, and she wants him as on the first day. Missing him comes back *by places*.

When he is there again, the kitchen leads her past him: a slight strangeness.

None of this was designed for, but any learning tied to its context gives it. In rats, unlearning is "relatively specific to the context in which it is learned" (Bouton 2011, abstract). That *missing a person* goes by places I found no study for.

**(c) The same worry is short by day and long at night.** ℓ = u·g·c/K has the senses' hold in its lower half. Take β = 1 an hour. By day ℓ = 0.5, and the worry halves in 0.69/0.5 = 1.4 hours. If in the dark K falls to five ninths, ℓ = 0.9, and it halves in 0.69/0.1 = 6.9 hours. Nothing happened in between. If ℓ passes β, the worry does not fade until something else takes the weight in the softmax: a voice, a step, morning. And if he often came to her in such hours, the worried place has learned to lead to *him coming*; g falls, and the same event makes a shorter mood. *What I put in:* the ring itself. The night and the shortening were not looked for.

## 5. What comes out wrong

1. **She learns from giving way that a no leads on** (third row of the table). Nothing in the lines is against it. Between people this happens too; it is no safeguard.
2. **What succeeds is not strengthened by succeeding.** If she did something from the ground alone and it went well, then ẋ − G·softmax(…) = 0 for that movement and nothing about it is written; only what followed is. New ways come in only by the world's push or by unrest.
3. **A gap of a few seconds is not bridged.** What she did ten seconds before her need was eased is lost, unless x still rings with it. In the brain's place cells one event writes inputs that came seconds before and after it (Bittner 2017, abstract). A trace would close the gap. I did not add it.
4. **Unlearning wipes out.** In people an unlearned fear was back a day later, d = .57 (Chalkia 2020, in R17.5), and a learned liking was not fully removed by leaving its cue alone (Kerkhof 2011, in R17). The kitchen in (b) is thus probably too forgetful.
5. **Remembering does not strengthen, and the night does nothing.** With no sense holding, ẋ is what the ground gives, apart from unrest, so nothing is written. Spacing does not help either, although in people it does greatly (87 % against 30 % kept, R17.8).
6. **An evening in which no need stirred leaves nothing.** People do remember such evenings.
7. **No past, no dates.** Nothing marks a picture as past: she cannot tell "that was" from "that might be", nor expect him at seven.

## 6. How she is changed by living

One way only: at places she passes while her needs move, G turns towards what in fact happened. How long moods last, what she shrinks from and what calls him up are all G.

| What the lines say | Finding | Opened |
|---|---|---|
| One strong event can be enough | In mice "in a single trial" a place in the hippocampus is written (Bittner 2017) | abstract |
| Change sticks to its place | Bouton 2011, four experiments, rats | abstract |
| Mood and memory of its cause can part. Stop (3), and n and x still run their course | Patients with damage to the hippocampus stayed sad "well beyond" their memory of the sad film, and glad likewise (Feinstein 2010) | abstract |
| How long a state lasts is a property of the net and differs between individuals | In mice, a slow direction in the hypothalamus (over 50 s) goes with how aggressive the animal is (Nair 2023); its stability goes with how strongly the cells are connected (Vinograd 2024) | abstracts |

That a *person's* moods lengthen or shorten because a way was worn is my inference.

## 7. Nearest relatives

- **Attention.** Line (1) is one attention read: query (x, n), keys A, values G. The keys stand fixed as places; the values are worn in by living, not taken from a list of past moments; the query contains what she lacks, and the result moves the query itself.
- **State-space models:** how the slow state moves is fixed after training. Here that is what is lived.
- **Memory networks** keep a slot per event. Here many events share each place.
- **Schlag, Irie and Schmidhuber 2021.** Their update, W ← W + β(v − v̄) ⊗ φ(k), is nearly line (3). *Different:* their writing strength is computed by a trained part, and the memory is empty at the start of each text. Here the strength is the movement of her needs, the value is where the world really carried her, and nothing is ever emptied.
- **Miconi and others 2019, "Backpropamine",** the nearest of all: a net whose change is gated by a signal it computes itself, trained end to end. They also offer the trace I lack. *Different:* their gate is free and may be negative; mine is inborn and never negative.
- **Closer than I like:** ẋ − G·softmax(…) is an error of prediction in the sense of Rescorla and Wagner, and the brief wanted no forecast compared with another. *What is new, I believe, is small:* the same difference is felt now as the wish and over time wears the ground, and its strength is lack that moves.

## 8. Defended to the last, and doubted most

**Defended:** absence is not represented. It is the balance of a ground that leads and a world that holds. From the one term K(w − x) come the content of a wish without a name for it, wanting apart from needing, the daydream when the eyes close, and slow yielding to what is gone. It asks one thing of the part that reads faces: to report "nobody there" for an empty chair and *nothing* for closed eyes. Without that difference she can miss nobody.

**Doubted most:** first, that the ground writes by need and without sign. It keeps her memory of harm, which a signed rule would wipe out, but makes her poor at learning what works. Second, line (2): it looks inborn and hides some fifty unmeasured strengths. Third, I have not shown that x stays bounded where no sense holds it; that rests on training.

## Sources

**Read in part:** Perrard 2014, arXiv 1402.1423. Schlag 2021, arXiv 2102.11174. Miconi 2019, arXiv 2002.10585.

**Abstract only:** Feinstein 2010, 10.1073/pnas.0914054107. Bittner 2017, 10.1126/science.aan3846. Nair 2023, 10.1016/j.cell.2022.11.027. Vinograd 2024, 10.1038/s41586-024-07915-x. Bouton 2011, 10.3758/s13420-011-0018-6. Seamless Interaction 2025, arXiv 2506.22554.

**Through the project's readings:** files 02 and 04 whole; R10 and R17 in part.

**From general knowledge, not opened:** Husserl, Sartre, Rescorla and Wagner.

**Sites:** none refused. Europe PMC's full-text service gave a server error (500) for Feinstein twice and Vinograd once, and was then left alone.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
