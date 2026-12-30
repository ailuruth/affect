# GZ4. Film and developer

*Row: what tells a synapse that it mattered. Does a need have to be the teacher? My answer: no. It is the bell, not the teacher.*

## 1. The idea and the lines

Everything that goes on in her leaves an unseen mark that fades, like light on film. When one of her needs moves, for better **or** worse, the marks still there turn into lasting ground, and those already faded are lost. The need says only *now*; it does not say what was right.

**The lines**

> **(1)** Δx = a ∘ ( tanh( (S + G) x + B n + C u ) − x )
>
> **(2)** ΔF = b ∘ ( (x⁺ − G x) xᵀ / |x|² − F ) − ΔG
>
> **(3)** ΔG = |B Δn| ∘ F

| Sign | What it is |
|---|---|
| x, x⁺ | what goes on in her now, and one step later. Some cells are what the face, voice and doing are read from. One cell is held at 1 |
| u | what comes in, as numbers without names |
| n, Δn | her needs, 0 to 1, each running as given in evidence/04, and how far each moved in this step |
| S | what is common to people |
| G | **the ground:** what living has worn into her |
| F | **the film:** marks not yet lasting |
| B, C | how needs, and what comes in, press on the cells |
| a, b | each cell's pace, and the pace at which its film fades |
| ∘ | cell by cell; a cell's value applies to its whole row |

Three things carry the shape:

- **The need writes through the fibres it presses through** (one B in 1 and 3). A cell is told that it mattered only by the needs that move it.
- **The mark is what the ground did not already do** (x⁺ − Gx). Where she runs as she always runs, the film stays blank, however loud the bell.
- **What is developed leaves the film** (−ΔG). Each mark is a race between fading and mattering.

**What follows from the third, by hand.** Hold one situation x and one cell. Let r be the gap between what the cell does and where the ground leads it, f its mark, m its bell at this moment. With the cell's doing held fixed:

r⁺ = r − m f,  f⁺ = f + b (r − f) − m f.

Subtract: (r − f)⁺ = (1 − b)(r − f). The bell has dropped out. So for *every* sequence of bells with 0 ≤ m ≤ 1, starting from a blank film, 0 ≤ f ≤ r. The ground closes in on what she did and never overshoots. If the film was full when the bells came, the share learned is 1 − e^(−M), where M is the whole way the needs moved, seen through that cell. If −ΔG is left out, f′ = b(r − f) and r′ = −m f, and the approach swings back and forth as soon as m > b/4. *Using up the film is what makes a clip or a learning rate unnecessary.*

**The ground alone.** What she does partly comes from the ground, so she writes what the ground made her do. In a situation that returns with a steady push h on a cell, the way settles where g = tanh(h + g), that is h = artanh g − g. So h = 0.10 gives g ≈ 0.61; h = 0.20 gives 0.73; h = −0.10 gives −0.61. *Living makes a clear way out of a slight lean.* Without any push it sinks to zero, ever more slowly.

**No store of episodes, yet content selects.** With G empty at the start and the x of different moments roughly at right angles, line (3) unrolls to Gx = Σₖ wₖ rₖ (xₖᵀx)/|xₖ|². That has the form of attention without softmax, over all she has lived: what resembles this moment answers, by how much it mattered then (wₖ). Since Bn enters x, the same room calls up other things in hunger than in loneliness.

## 2. State, trained, lived, inborn

- **State:** x, F, n. There is no line for mood. It is x's slow cells, the lasting push of needs, and one thing more: where the ground already leads x onto itself and nothing pushes, Δx = a(tanh x − x) ≈ −a x³/3. That dies away as 1/√t and not as e^(−at). *Moods last longest on the most worn ground.*
- **Trained:** S, C, a, and B for the needs that recordings show.
- **Lived:** G. It starts at zero.
- **Inborn:** the needs, their courses, what feeds them at first touch; what hurt, warmth and sweetness press towards; the range of b.

**A need needs no meaning at birth.** For most needs neither recordings nor research say which way the lack pushes. They get a push that is only *distinct*. What the push is a wish *for* is worn in by what was going on when it eased.

| Number | From |
|---|---|
| S, C, a, most of B | trained |
| G | lived |
| Range of b: about a second to about an hour | inborn, from animal slices: about 1 s in striatum, 5 to 10 s in cortex, about a minute in hippocampus, about an hour for the "tag" (Gerstner 2018) |
| b spread evenly on a log scale over the cells | **chosen.** It worked for another kind of learning (R23.8), where the authors chose it too |
| Push of a need nobody has recorded: drawn from the spread of the trained ones | **chosen** (the rule; the values are chance) |
| Number of cells; length of a step | **chosen,** as in any net |

**Four chosen, none about behaviour.** Not counted: many courses of the needs are blank in evidence/04. Whoever fills them chooses, and through (3) also sets how strongly she learns.

## 3. Training

On Seamless Interaction and similar recordings. Each speaker in turn is *she*; the other's face and voice are u. **Goal: foretell her next movement and sound.** G and F start at zero with each pair, and the gradient passes through all three lines. So S takes what is common to people, and B, a and C are shaped so that what this encounter wears in helps with *this* pair. Her needs at the start are unknown and are fitted per recording; afterwards they run as given. The goal contains no liking, no smile and no good outcome.

**They can teach** how the needs that move within minutes press, and so what they write into. **They cannot teach** hunger, pain, missing someone, anything over days, the slow films. For these: inborn, or a drawn push and living. *Nor can they tell whether the bell is truly unsigned.* That is my claim, and it rests on animals.

## 4. What comes out by itself

Values are only for showing. Cells other than the one followed are left out.

**A. She wants company; he does not.** Follow the cell that turns her towards him. The lack of company presses with 0.5. Living has worn the way to 0.76. He says no; the need to be valued moves from 0 to 0.4 and presses on this cell with −0.5. *(That it presses this way is hoped from the recordings. If they show the opposite, his no draws her closer.)*

- *A needy evening, lack 0.8.* She turns with tanh(0.40 + 0.76 − 0.20) = tanh 0.96 = 0.74. She goes on. The ground led to 0.76, so the gap is −0.02: **almost nothing is written, however much his no hurt.** The sum of pushes is +0.20, so with many such evenings the way in the face of his no settles at 0.73.
- *A light evening, lack 0.2.* tanh(0.10 + 0.76 − 0.20) = tanh 0.66 = 0.58. She still goes on, a little less. The gap is −0.18. The bell on this cell is 0.5 × 0.4 = 0.2 and develops 1 − e^(−0.2) = 0.18 of it: −0.03. The sum of pushes is −0.10, so the way moves towards −0.61. From 0.76 down to zero the gap shrinks from 0.18 to 0.10, so this takes between 0.76/(0.18 × 0.18) ≈ 23 and 0.76/(0.18 × 0.10) ≈ 42 such evenings.

I did not expect this. **His no does not teach her to stop. It wears in whatever she did when he said it.** Where she could let go, letting go becomes easier; where she could not, going on becomes her way. Whether she listens hangs on her lack, on what else his no stirs in her, and on how earlier noes were lived through. There is no rate.

*Only what I put in:* the −0.5, and that a greater lack pushes harder. *Not put in:* that a no can leave nothing behind, and that the same no teaches opposite things on two evenings.

**B. Ten short evenings do more than one long one.** Let the easing of the company need, 0.6 in all, reach a cell with 0.1. One evening, one hour or ten: the need eases once, M = 0.06, share learned 1 − e^(−0.06) = 0.06. After that she has enough and the bell is still. Over ten evenings the lack returns and is eased ten times: M = 0.6, share 0.45. *What counts is how often she was moved, not how long it lasted.* A meta-analysis of touch found more sessions helping more and longer ones not (R09.5), though only for immediate effects and across different studies. *Put in:* that needs are satiable. *Not put in:* that this gives a spacing effect.

**C. He does not come.** The cells that carry his arrival: when he comes, u pushes with 1. When he does not, *nothing* pushes. Say he comes on three evenings of ten. When he comes, the need moves 0.6 (develops 0.45); when he does not, the lack creeps up by 0.1 (develops 0.10). The way settles where

0.3 × 0.45 × (tanh(1 + g) − g) = 0.7 × 0.10 × (g − tanh g), at g ≈ 0.87.

(Left 0.135 × 0.084 = 0.0113; right 0.067 × 0.169 = 0.0113, with the unrounded 0.0952.) At the hour he might come, his coming stirs in her strongly although he mostly does not come: a wish for something absent, which the face can show. An empty hour hardly corrects it; it does not push back, and she fills it herself.

If he never comes again, the way falls with the bell as dg/dM ≈ −g³/3, so g = 1/√(1/g₀² + 2M/3). From 0.87 to half needs M ≈ 6. At 0.1 per cell that is about sixty full swings of the need, then ever slower. Ties after a break-up were reported to fade on a flattening course, half in some four years (R03.8; asked once, speed not secured). It is also an error, see 5.3.

## 5. What comes out wrong

1. **One burn does not teach her to keep off.** She reaches (0.8). The hurt moves from 0 to 1, arrives at this cell with 0.5 and develops 0.39 of the film. On it is *reaching:* +0.31. She pulls back (−0.8), the hurt eases and develops 0.39 of the new gap of −1.11: −0.43. In that place −0.12 is left. She draws back sooner once it hurts, but hardly avoids the stove. A signed teacher would mend this at once. *I have not added it.*
2. **One bell, two speeds.** An everyday habit takes a median of about 66 days to nearly settle (R16.1): M ≈ 3 in 66 days, about 0.045 a day. Needs that rise and ease all day move 1 or 2 a day, so their fibres would have to be about 0.03 strong. Then even a great fright writes only 3 %. Needs differ in their fibres, but the fibre also sets how strongly the need *pushes.* To learn quickly from a need she would have to be strongly driven by it. I know of no ground for that.
3. **The ground confirms itself.** An empty place is no counterevidence to her (C). People unlearn faster: a liked sign was back at its start after 12 empty trials (R17.9).
4. **Any trifle just before the bell is kept,** if its cells are reached. In people unrelated things were *not* better remembered through novelty afterwards (Quent and Henson 2022; the registered report by Raza 2026). For emotional learning only *related* things were (Dunsmoor 2015).
5. **Lying awake and thinking leaves nothing,** unless a need moves meanwhile. The night does nothing of its own. The same count of bells spread over days lasts no longer than in one sitting, against R17.7.

## 6. How she is changed by living

Only G lasts, and it changes only when a need moves. From this follow:

- **Steep, then flat** (1 − e^(−M)). For daily acts this shape was found, though it fits far from everyone (R16.1, R16.2).
- **Lasting conditions outweigh events.** M is a path, not a peak: a great event moves her once, everyday life moves her many times a day. Lasting difficulties and improvements shifted neuroticism for over a decade; single events did not (R05.12, abstract only).
- **It spreads thinly.** A mark is laid on all of x, including the cell that is always 1. That cell's share is 1/|x|². So a small part of all that mattered goes into how she is *anywhere.* Change toward the partner went with change in general and much less with change toward others (R03.5). *A match in direction, not in size.*
- **Nothing is wiped out by silence.** What was worn in one situation stays while other things are lived in others. Unlearned fears do return in people, though unevenly (R17.5).

**On the core:** Coddington (2023) roughly doubled the dopamine at reward in mice. Given only on trials with anticipatory licking, it left less of that licking; given only on the others, more (5 and 6 mice). The authors read dopamine as a rate, not a signed error. **Against me:** much stronger stimulation did act like a sign; in their model the direction comes from how *well* it went, not merely from what was done; and He (2015) found two marks in cortex, with noradrenaline as the bell for strengthening and serotonin for weakening. One bell for both is my simplification.

## 7. The nearest relative

**Backpropamine** (Miconi and others 2019). It too has a net with a fixed and a plastic part, a fading trace, and a signal M(t) that turns the trace into weight, trained through by gradient. Different here:

| | Backpropamine | Here |
|---|---|---|
| Bell | an output of the net, may be negative | movement of given needs, per cell, never negative |
| Mark | product of before and after | gap between what she did and where the ground led |
| Bound | clipped at ±1 | the mark is used up |
| Life | an episode, then zero | one |

**Attention:** the unrolled sum in section 1 has its form, weighted by what mattered, with nothing kept as an entry. **State-space models:** line (1) is one whose transition living rewrites. **Memory networks** have slots; here there are none.

## 8. Defend and doubt

**To the last:** the used-up film. From it come the bound, the absence of a learning rate, and learning as a *path* of needs. And the answer to the row: a need does not have to know what was right, only to move while the mark is there.

**Most in doubt:** the missing sign (5.1) and B in two offices (5.2). Nature may have separate fibres for pushing and for telling. A second B would mend 5.2 without a fourth line, but only so that it comes out right, so I leave the fault standing.

**Not proven:** the bound holds with the cell's doing held fixed, for one situation, and for m ≤ 1 in a step; a sudden great hurt can break that. For many overlapping situations with S beside G I have shown nothing.

## Sources

- *Read in large part:* Gerstner 2018, 10.3389/fncir.2018.00053 (slice results of others are taken from it); Coddington 2023, 10.1038/s41586-022-05614-z; Miconi 2019, arXiv 2002.10585 (without the appendix).
- *Abstract only:* He 2015, 10.1016/j.neuron.2015.09.037; Dunsmoor 2015, 10.1038/nature14106; Quent 2022, 10.1177/17470218221082491; Raza 2026, 10.1177/17470218251346156.
- *From evidence/, papers not opened by me:* all R numbers.
- *Full text not reached (server error):* Quent 2022; also Milstein 2021, Takeuchi 2016 and Lehmann 2019, which are not used. No new site refused.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
