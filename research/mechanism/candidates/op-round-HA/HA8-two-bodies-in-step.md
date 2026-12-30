# HA8. Two bodies in step

*Designer HA8, 2026-12-29. Design only. Of the project I read brief.md, the round's brief, evidence files 02 and 04 and parts of R02, R10, R20, R21, R25, nothing of the older form.*

## 1. The idea, the lines, the signs

Two clocks on one wall never see each other: each shakes the wall, and the wall shakes each, until they swing together. In her, the wall is her body with its needs, and everyone she has lived with hangs there as a body that keeps its own time, she herself among them. What she feels is how the wall is pulled; when someone has gone, their clock is still going.

**What the field gave me.** A pendulum let go returns to its own pace. People do not. Eight pairs moved a finger, 20 seconds out of sight of each other, 20 in sight, 20 out of sight. Afterwards their paces stayed closer: of the first difference 0.37 was left if they had fallen in step, 0.59 if now and then, 0.88 if not (Nordham 2018). The authors say the person's own pace has changed. I read it differently: *the partner goes on moving inside.*

**The lines**

> (1)  E = −log Σₖ exp(−½ ‖sₖ − s₀‖²)
>
> (2)  ṡᵢ = Wᵢ φ(sᵢ) − D sᵢ − Λᵢ ∂E/∂sᵢ + uᵢ
>
> (3)  Ẇᵢ = −Λᵢ (∂E/∂sᵢ) φ(sᵢ)ᵀ / nᵢ

| Sign | What it is |
|---|---|
| s₀ | her body: needs, face, voice, gaze, and what is before her as her body takes it up. Its face and voice part is handed back |
| sₖ, k ≥ 1 | the ones within, bodies in the same space: one for each person met, one for herself as she has been |
| E | the strain on the wall |
| −Λ₀ ∂E/∂s₀ | what the ones within do to her; with the state of her needs, what she feels |
| Wᵢ | each one's way of moving |
| φ | a trained map of a state, of length one |
| D | how fast each part comes to rest by itself |
| Λᵢ | how easily each part is moved by a pull |
| uᵢ | what comes from outside; it reaches the body only, zero for k ≥ 1 |
| nᵢ | hours awake: the running sum of aₖ; for the body, of all aₖ, that is, all her hours |
| aₖ | exp(−½‖sₖ − s₀‖²) / Σⱼ exp(−½‖sⱼ − s₀‖²) |

**Worked out.** Differentiating (1):

∂E/∂s₀ = −Σₖ aₖ (sₖ − s₀),  ∂E/∂sₖ = aₖ (sₖ − s₀).

- The body gets softmax attention over the ones within: her state asks, and those who answer *are bodies in motion, not stored entries.*
- Every force has its equal and opposite. The ones within are moved by what she does and then swing on in their own way: that is the answer.
- The outside reaches the ones within only through her body. Whoever is there shakes the wall; the one within who is nearly in step is shaken along and corrected. If nobody is there, all goes on.
- Every Wᵢ changes by the very pull that moves its owner, and settles when no pull is needed.

**The pendulums are really in there.** Take one within and the body on a circle, sₖ = e^{iθ}, s₀ = e^{iβ}, φ(s) = s, W = iω. The part of the pull along the circle is Λa sin(β − θ), so (2) and (3) become

θ̇ = ω + Λa sin(β − θ),  ω̇ = (Λa/n) sin(β − θ).

The first is Kuramoto's equation, the second a clock that takes on another's pace, as in Nordham's model.

**Bounded.** Let D, Λ be diagonal. Take the coordinate largest in size among all bodies: the pulls there point inward. So its size cannot grow beyond (‖W‖ + |u|)/D. That the lived W stays bounded I have not proved.

## 2. State, trained, lived, inborn; the numbers

- **State:** s₀ and all sₖ.
- **Lived:** all Wₖ, all n and, slowly, W₀.
- **Trained:** φ; the movement part of W₀; D and Λ for face, voice, gaze; how sight and sound become u; W\* and n\*, with which someone not yet known begins.
- **Inborn:** the needs part of W₀, D and u from table 04 (what fills by itself, what is set off, what shifts what).

| Number | Origin |
|---|---|
| speeds and pulls in face, voice, gaze; W\*, n\*; nearness of two states in movement | trained |
| speeds of needs | inborn, table 04; where it says "blank" there is none yet |
| how fast living changes her | lived: 1/n (with φ of length one) |
| how strongly someone counts | none: a comes from the states |
| how many are within | lived; the perceiving part says who is there |
| **nearness of two states in needs** | **chosen:** each need counts by its ordinary spread, all alike |
| **can one within meet a need?** | **chosen:** Λ₀ is zero for needs. For food that is physics; for company it is open |

**Two are chosen.** Neither can be learned from recordings.

## 3. Training

**On** Seamless Interaction. One person of a pair is the body; the other arrives as u and gets a new one within, starting from W\*, n\*. Where a person appears with several partners, all hang on the same wall.

**One goal:** high likelihood of the body's next movements, also through stretches in which the partner's stream is taken away, of any length the recording allows. The filmed person still sees the partner; the model must carry them by the one within. All three lines run during the recording, and the gradient goes through them. No smile, attention or time is in the goal.

**Recordings can teach** how bodies pull each other, how fast a stranger becomes someone, how long the inner partner carries before going astray. **They cannot teach** needs, days, being alone, a shared home. Line (3) is *tested* on minutes and *assumed* for years.

## 4. What comes out by itself

### A. She wants something and they do not

*Lived first:* evenings on which she turned to them and they stayed turned away. Each time u held her body back and the one within was shaken along; their W now runs from "she turns to me" back to stillness.

Take one coordinate, the turning towards them. Her need pushes with speed g. The one within stands at 0. Another within, she herself, goes along with her. The hold on her at distance d is Λh(d) with

h(d) = d / (1 + e^{d²/2}/r),  r = voices standing where they stand, over voices going with her.

Far away the weight is gone; so the hold has a greatest value. h′ = 0 gives (d² − 1)e^{d²/2} = r, and put back in,

**h\* = d\* − 1/d\*.**

- r = 1: d\*² = 1.478, since 0.478 × 2.094 = 1.00; h\* = 1.216 − 0.822 = 0.39.
- r = 2: d\*² = 1.81, since 0.81 × 2.472 = 2.00; h\* = 1.345 − 0.743 = 0.60.

With Λ = 1 (values only to show the course):

1. The need is small, g = 0.30. She rests where h = 0.30, at d ≈ 0.68: she leans towards them and stays there. The wish shows and is not carried out.
2. Hours pass, g grows to 0.50. No resting place is left. She goes on, against a pull that grows weaker.
3. Just past the edge she lingers. With δ = g − h\*, crossing takes about π/√(½|h″|δ), where |h″| = (1 − 1/d\*²)(d\* + 1/d\*) = 0.323 × 2.038 = 0.66: 55 units for δ = 0.01, 27 for 0.04. *She hesitates longest where it is closest.*
4. If a second one within also stands still, the edge is 0.60, and the same wish is held.
5. If all within stand still, she herself included, the weights sum to one, h = d, and the hold has no limit. What *someone* wants of her holds her up to an edge; what *she has become* holds her altogether.

So she sometimes heeds it and sometimes not, and there is no rate: how often is how often her need climbs past an edge made by the ones within. Someone who has always given in goes along within her too; their first refusal meets no inner hold, only the outer one.

*What I put in:* that a need pushes and that bodies pull each other. *What I did not:* the edge, the lingering, the difference between 4 and 5. The edge comes from the softmax.

A distant likeness: people asked to keep step with a virtual hand built to want the opposite did so stably in 42.5% of slow trials, now and then in 37.5%, not in 20% (Kelso 2009). That is a finger, not a wish.

### B. The partner stops

*Lived first:* about a thousand hours together, many of them evenings.

1. In step, she is partly held by them: u balances her own drift. The one within moves as she does, so there is little pull. *Someone always in step is hardly noticed.*
2. They are gone. Her body moves off with exactly what they had carried, in the other direction. The size of what is missing is the size of what was held.
3. Next evening her body comes by itself into its evening state. The one within, who has kept time, is near there and wakes: her face goes to where it was with them. No u comes, the need is not met, both show.
4. The one within learns. Let e be how far their motion still differs from hers at this hour. Once settled, the pull equals e, so by (3) ė = −e/n, and ṅ = a. With a near 1:

 **e = e₀ · n₀/n.** With n₀ = 1000 hours and one waking hour a day, half is gone at n = 2000, after 1000 days, 2.7 years.

5. Only what wakes is unlearned. The kitchen in the evening fades. A song heard once in ten years finds them as on the last day.

That distress falls fast and then ever more slowly is found (R10). My 2.7 years rest on values I picked and prove nothing. For 5 I know no measurement. *Prediction: fading goes by number of meetings with the reminder, not by time.*

### C. After a quarrel

*Lived first:* only the quarrel.

They leave angry. Her body comes to rest by D. The one within was pushed too and moves by their own W. Whenever they swing near her state that day, her face darkens and nothing has happened: a mood in waves. In the evening they come back cheerful. Outside, u draws her up; within, someone is still where the morning left them, and she is pulled both ways until the one outside has shaken the one within into step.

*Half of this I put in:* any slow state gives an after-effect. Not put in are the waves and being wary of a friendly face.

## 5. What comes out wrong

1. **No comfort.** The pull goes only towards likeness. When someone cries she is drawn into it; turning to them must come from the inborn need "caring" and W₀. Clocks on a wall settle in *opposite* swing, and rowers in opposite step wasted 4.6 points less of their power. A pair has many such steps, one giving as the other takes. Line (1) has none. I leave it wrong.
2. **The further gone she is, the less she hears.** A strong need gets past any single voice, however much is at stake for them. A refusal from quite another mood than hers is heard least.
3. **Alone for long, they become like her.** Corrected by nobody, the one within falls into *her* step and in the end agrees with her. The dead who contradict for thirty years do not come out.
4. **Length of life together counts too much.** In B the time of fading is proportional to n₀. But the length of a relationship made no difference to distress after a break-up (R10.14). That speaks against line (3). It mostly made none to how strongly partners move each other's mood either (R21.9); that fits line (1).
5. **No looking ahead.** The one within keeps time with her and does not run in front. She learns their answer while she reaches, not before.
6. **Joy in being together is missing.** Gladness can come only from needs being met.

## 6. How she is changed by living

Each one within changes at 1/n of their hours: a stranger quickly, someone of many years hardly at all. She herself changes by the same line, at one over all her hours: easily when young, slowly later, and *only by what the ones within do to her.* An event changes nothing lasting in her unless someone within carries it on.

**Finding opened: Nordham 2018.** It carries that something stays after contact; that more stays the more they were in step, as in (3), where out of step the pull changes sign and cancels; and that 20 seconds suffice. It does not carry years: how long it lasts they leave open.

**A sum that can fail.** Two people in step meet at the middle pace, half the difference from each. Afterwards three clocks hang in each: body and herself (own pace), partner within (middle pace). With equal and opposite pulls and equal Λ they move at the mean of the three. Each is shifted by a third of a half, and 1 − 2/6 = 0.67 of the difference is left. Measured: 0.37, interval 0.20 to 0.53. *The equal case is wrong.* Even with a body that yields to everything, the two within share evenly and 1 − 1/2 = 0.50 is left, just inside the interval.

**Where the two readings part.** If the own pace has changed, it stays so. If a partner goes on within, the own pace returns as soon as someone else falls in step with her. I know of no such experiment.

Over years, traits drift by about 0.04 SD in four years (R02). That suits a body changing at one over all its hours and proves no form.

## 7. Nearest relatives

- **Attention; modern Hopfield networks (Ramsauer 2020).** Line (1) is close to their energy, with distance for product. There the stored patterns lie still. Here they move by themselves and are pushed back by the one who asks.
- **State-space models:** one state, one trained transition. Here many, each lived, meeting only through content.
- **Memory networks** write and read entries. Here only ways of moving are kept.
- **AKOrN (Miyato, ICLR 2025),** nearest in machine learning: ẋᵢ = Ωᵢxᵢ + Proj(cᵢ + ΣJᵢⱼxⱼ), also with attention as coupling. There Ω is trained, not lived; the oscillators belong to nobody; no body has needs.
- **Heggli 2019, the nearest published model.** Each person has *two* oscillators, one for acting, one for perceiving the other; with one alone it could not produce how people tap together. But couplings are fitted and fixed, and the one for the other learns no pace that would carry on.
- **Nordham 2018** learns pace, but in the person's own clock.

New, as far as I see: the other's clock keeps a *lived* way of moving, stays on the wall after they have gone, and is pulled by her as it pulls.

## 8. What I would defend, what I doubt

**To the last:** that the ones within touch each other *only through her body.* From this it follows that a need colours whom she hears, and that she takes others by way of herself, with the mistakes that go with it.

**Most in doubt:** whether *their* movement can be told from *hers* at all. The one within follows her body, in which their pushes and her needs are mixed. If she is hungry each time they come, the one within becomes hungry. Perhaps what hangs there is not the other but "I, when I was with them". Then this is a design of habit, not of company. Second: the 1/n.

## Sources and how they were read

- Nordham and others 2018, 10.1080/10407413.2018.1438196: author manuscript (a copy fetched earlier), nearly whole.
- Heggli and others 2019, 10.1371/journal.pcbi.1007422: abstract to results, part of the discussion.
- Kelso and others 2009, 10.1371/journal.pone.0005749: parts.
- de Brouwer and others 2013 (rowers), 10.1371/journal.pone.0054996: parts.
- Oliveira, Melo 2014 (clocks), arXiv 1410.7926: abstract, part of the model.
- Miyato and others, arXiv 2410.13821: abstract, section 3.
- Ramsauer and others, arXiv 2008.02217: abstract, energy.
- R files: single findings, not the papers behind them.

No site refused a request for this file.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
