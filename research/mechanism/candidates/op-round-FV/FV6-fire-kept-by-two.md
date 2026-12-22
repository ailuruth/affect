# FV6: a fire kept by two

Designer FV6, round FV, 2026-12-22. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order. "Carried" is the operation of the FV brief. Sections 1 to 3 were worked out from the brief, the decisions and the rules, before I read the carried operation, Report 172, the critiques or any earlier design. Section 4 was written after.

**What the field gave me.** One fact, and it is not the one I expected. I had looked for a thing in the middle that needs two ingredients. What fire science describes is a *loss*. A flat, thick slab of wood does not smoulder by itself, because its surface loses heat faster than it makes it. Bend the same wood into a channel, so that the burning surfaces see each other, and it can go on. **Neither surface is strong enough, and each lives on what the other would have lost.**

**What came of it.** Her state is a handful of numbers that belong to the pair: *how far each of these two answers the other just now*. An answer by either feeds the same number, and that number opens both.
1. It surely forgets when looks are given, and also when only she answers. It can hold itself only while both answer (§3.2, §3.3).
2. Two private strengths that are each safe alone can never do this (§3.4).
3. A shared pause puts it out. No rule for tiring is needed (§3.5).

**Verdict: a whole operation, but no rival to the whole.** It has no doubt, nothing that turns on or off, and nothing that lasts for days. It is a rival for one part: how being answered opens her.

**Main doubt.** In recordings, "they keep each other answering" and "both happen to be open tonight" can give the same looks (§3.6).

---

## 1. The operation

r is either person and r̄ the one opposite. ∘ is she, • is he. Looks y are thirty numbers per 100 ms.

$$
\textbf{(1)}\quad y^r_{t+1}\sim\mathcal N\Big(\mu^r+Cx^r_t+U\big(g^r\odot\tanh b_t\odot q^{\bar r}_t\big),\;\sigma^2\Big),\qquad q^{r}_t=c_t\tanh\big(Vx^{r}_t\big)
$$

$$
\textbf{(2)}\quad r^r_{t+1}=U^{+}\big(y^r_{t+1}-\mu^r-Cx^r_t\big)
$$

$$
\textbf{(3)}\quad b_{t+1}=b_t+\tfrac12\lambda\odot\sum_{r}a^r_{t+1}a^{\bar r}_t\big(r^r_{t+1}\odot q^{\bar r}_t+\beta-b_t\big)+(1-c_{t+1})\,\lambda^{\!*}\odot(\beta-b_t)
$$

- **x, a person's own recent looks:** their distance from the ordinary face μ, as fading averages at five learned lifetimes. **Cx** is what a face would do next if nobody were opposite.
- **q, what someone shows,** in eight directions V. It lies between −1 and 1. An ordinary face shows nothing.
- **r, the answer:** what a face did beyond its own past, read along the eight directions U in which answers land. (U⁺ undoes U.) By line (1), r = g ⊙ tanh b ⊙ q̄ + chance, with q̄ what the other showed.
- **b, the fire:** eight numbers, *one set for the two of them*. Line (3) says it whole. The fire falls toward β. It rises when what one showed is followed by an answer from the other, whoever of the two it was.
- **Line (1) is where it acts.** The fire never shows by itself. It decides how far what one shows moves the other. If he shows nothing, it does nothing.
- **β ≥ 0, the pilot light:** how far people answer each other before anything has happened between them. It is learned. Because of it the fire is paid from the first step.
- **gʳ, how readily this person catches.** It belongs to the person and lies **between 0 and 2, by form.** §3.3 needs this range.
- **She lives:** her look is drawn from line (1), and lines (2) and (3) take it in like any other.

**Marks.** *Heard:* a = c = 1. *Lost while together,* and *not measured in a recording:* a = 0 and c = 1. Both halves of line (3) need his look, so the fire stands still. It neither fades nor grows, because nobody knows. His x fades, and he goes on reaching her a little as it does. *Absent:* c = 0. Nothing of him reaches her, and the fire goes back to β at the speed λ\*. **That speed is untrained** (`own.time`).

**Count.** Three equations, **five assignments:** x (in words), y, q, r, b.

**For a real absence** the form leaves this: the fire goes out, and only the two people's lasting numbers μ and g remain.

---

## 2. What is learned

*In:* two looks per window. *Out:* the chance of the next look of each and, in life, her state and her look.

| Learned | Size |
|---|---|
| U (columns of length one), V | 30 × 8 each |
| C, and how V weighs the five lifetimes | 30 × 5, and 8 × 5 |
| the five lifetimes, σ | 5, 30 |
| λ, β, and the centre and spread of g among people | 8 each |
| spread of μ among people | 30 |

**About 770 learned numbers.** Eight is a size and not a finding. *Running:* eight for the pair, 150 per person in x, and 38 lasting numbers per person (μ, g).

---

## 3. What can be shown by hand

### 3.1 Why the fire belongs to neither: the field's own sum

Let two surfaces have temperatures T₁, T₂. Each loses heat at rate 1 and catches the share F of what the other loses. Without any other source,

> Ṫ₁ = −T₁ + F·T₂, Ṫ₂ = −T₂ + F·T₁.

The sum fades at the rate 1 − F and the difference at 1 + F. ∎ *Example:* at F = 0.9 the sum lasts 19 times as long as the difference. **What lasts between two that face each other closely is one number, and it is not either's.** That is why b has no index for a person. It is a form taken from the field, and §3.4 says what it costs.

*Sources.* Ohlemiller 1991 on solid wood: a flat thick slab "will not smolder unless the smolder-derived heat is supplemented by an external radiant flux". In a U-shaped channel it does. His balance has the loss factor (1 − F), and solutions exist or not depending "quite sensitive[ly]" on F. A review (Xu and others, Fire Safety Journal 128, 2022) says that wood's flame can give less heat than its surface loses, so that burning needs a source from outside. I read the relevant passages of both, not all of either. *From a search extract only:* wood panels heated on both sides came to burn by themselves (Bamford and others 1946).

### 3.2 Test one: both looks are given

> **Claim 1.** *Two different fires under the same looks draw together by exactly the factor 1 − λ in every window in which both are seen.*

*Proof.* With looks given, x, q and r are fixed by the looks and do not read b. The difference of two courses of line (3) loses λ/2 from each of the two terms. ∎

*No law that training finds can break this,* because the feed never reads the fire.

### 3.3 Tests two and three: one of them lives, both live

Take one of the eight. Let λ be small against the speed of faces, so that line (3) follows its average. Let Q∘, Q• be the mean of q² for her and for him, both below 1. Average chance comes to nothing.

- **She answers, he moves but does not answer.** Her answer has the mean g∘·tanh b·q•. Its product with q• is g∘Q•·tanh b. His r is chance with mean zero, whatever she showed. Hence
 > b rests where **b = β + ½·g∘Q•·tanh b.**
- **Both answer.** Then
 > b rests where **b = β + G·tanh b, G = ½(g∘Q• + g•Q∘).**

> **Claim 2 (one alone).** *With g < 2, the first has exactly one resting place. Any other fire goes back to it, to first order in λ, and in every window by at least the share λ(1 − ½g∘Q•).*

*Proof.* The slope of ½g∘Q•·tanh b is at most ½g∘Q• < 1. So the right side crosses b once, and the distance to it shrinks by that share. ∎

> **Claim 3 (two).** *A second resting place exists if and only if G > 1 and β < G·√(1 − 1/G) − artanh √(1 − 1/G).*

*Proof.* The curve β + G·tanh b just touches the line b where G(1 − tanh²b) = 1, so tanh b = −√(1 − 1/G). Putting this into b = β + G·tanh b gives the bound. For smaller β it is crossed three times, and the middle one is unstable. ∎ *This is the touching condition by which the theory of heat explosion (Semenov) finds ignition.*

*Read it.*
- **Below G = 1 the fire has one place,** but being together makes it burn higher and longer. Near a small fire it stands at β/(1 − G), against β/(1 − ½g∘Q•) alone, and a disturbance lasts 1/(λ(1 − G)). *Example:* two alike people with gQ = 0.9. Alone the lifetime is 1.8 times 1/λ. Together it is 10 times.
- **Above G = 1 with a small pilot light there are two:** they answer each other *alike*, or they answer each other *turned round*, each lifting where the other lowers. At G = 1.2 the light must stay below 0.056, at G = 1.9 below 0.46. With a stronger light only the first is left.
- **Who can hold it?** G is a sum. A person who catches easily (1.9) and one who hardly does (0.3) reach 1.1 if both move fully. Either can feed it, and neither can keep it.

**What I hoped for and did not find.** A clean threshold above which a spark catches. The two resting places lie on either side of zero. A chance start does not have to be big, it has to have the right sign. A true spark could come from this: a bigger fire makes bigger looks, so Q grows with b. Whether that is enough depends on how fast q fills up. Open.

### 3.4 Two private strengths cannot do this

Give each person their own bʳ, fed by the share 1 − ω from their own answers and ω from the other's. Line (3) is ω = ½. Let the two be alike, with g·Q = K.

> **Claim 4.** *Alone, a person's own strength feeds itself by (1 − ω)K. Together, the sum of the two feeds itself by K and their difference by (1 − 2ω)K. So a pair can hold together what each loses alone only if ω > 0. At ω = ½ the difference is not fed at all.*

*Proof.* The feeding table is K·[1 − ω, ω; ω, 1 − ω]. Its sum and difference directions have the values K and (1 − 2ω)K. At ω = 0 all three numbers are the same K. ∎

**So the whole idea stands in one share:** *what you did after me teaches how far I go along with you.* ω = ½ is form, taken from §3.1. A free ω, learned once for all people, would let the recordings say whether there is a fire at all. I recommend training that rival beside it. At ω = 1, she is opened only by being answered and her own answering counts for nothing.

### 3.5 What ends it

- **A pause.** If both sit with ordinary faces, q = 0, nothing feeds, and the fire falls by λ per window. *Example:* at a lifetime of 12 s a common pause of 12 s leaves 37 % of what stood above β, and 24 s leave 14 %. **Neither ended it, and no rule for tiring was written.** If they start again while G > 1, it climbs back.
- **One stops answering.** G falls to ½gQ < 1 and it goes, a little more slowly than in a pause.
- **Chance.** At G > 1 chance alone could flip it. Each window brings chance of variance about v = ½σ²Q. For β = 0 the time to a flip grows like exp(2D/(λv)), with D the depth between the places. *Example:* G = 1.2 gives rest at ±0.79 and D = 0.029. With λ = 1/30 (3 s) and v = 0.16 the exponent is about 11. So pauses end it long before chance does. *(Rough. σ is assumed, not measured.)*

**What talk does.** While he speaks he shows most, so mostly *her* answers feed it. When the turn changes, his do. The fire carries what was learned in one turn into the next: she listened with her whole face, so when she speaks he answers more. This is the one place where a shared number pays quickly. *Against it:* if speaking itself changes how a mouth answers, some of the eight will say "who has the turn" instead.

### 3.6 What it cannot say

- **Turn all looks of an evening over.** q and r change sign, b stays. So the fire says nothing about up or down. It says only that they go along. A merry evening and a grave one can burn alike.
- **The room lights it.** If something moves both faces for a while, each face says something about the other beyond its own past, and r·q̄ is positive without any answering. Line (3) cannot see the difference.
- **It has a twin in recordings.** The fire is worked out from looks alone. Let B be a world where the pair has a hidden openness, and let its onlooker's best guess of that openness follow the course of b. Then both worlds give every course of looks the same chance. *Example:* near a small fire, with G < 1, a guess about an openness that wanders and falls back is of this kind, to leading order. **So "they keep each other going" is form.** In her life it is true of *her*, because she is drawn from it. That is a decision about how she lives.
- **Everyone's fire of one kind is alike.** Two men who catch equally and show the same looks burn the same with her.
- **Her own answers feed it too.** Her look pushes b by more than the news in it. Claim 2 is what makes this harmless.

---

## 4. How it differs

### Against the carried operation

*Try to build it there.* What she finds out about his answering, ζ̄•, already opens her ears through χ, and his picture does the same in return. That is the same circle. But χ < 1 closes it below holding, on purpose, so that no evening rests on a mistake about him. And nothing about being answered is *left in her*: when his guessed strength falls, the gate closes with it. What does stay in her comes through P, and P hears his *looks*, answered or not.

**What the fire says in one line that ours does not say in three**
1. *How far she goes along with him is kept up by both going along,* and falls back when either stops. Ours has a shared **smile** that can hold itself (FU2). There a face stands still, and she hardly tests him meanwhile (CCFU3: a thirty-fifth). Here what holds is the **answering**, while the looks change and even change sign.
2. *A pair has a state.* Ours has two states and a picture of the other in each.
3. *Forgetting is seen in the line.* Claim 1 needs no 𝒢 and no equal readings of him. The open gap of round FU (is there a stretch of looks after which any two states agree?) is closed here in one step: *any* long enough stretch in which both are seen does it. It is cheap here, because this state is worked out from looks and holds no doubt.
4. *What ends a shared thing* is a pause, and its time is learned from pauses that recordings do contain.
5. *They can answer each other turned round,* and hold that. Our gate can cross zero (1 + Γv has no floor), but nothing keeps it there.

**What it loses**
- **Doubt.** She never knows how sure she is. When he is lost the fire simply waits.
- **Things that turn.** Speech, gaze, blinks and a mood that comes at once and stays have no home. Training will spend much of C and V on them.
- **A state of her own.** Alone, or with a man who shows nothing, she has only her ordinary face and the last seconds. *If her state is only what burns between two, she has none when he is gone.* This is not a flaw in the line. It is what the picture means, and **it fails the Goal,** which asks for a state that persists across days.
- **A picture of him.** Only μ and g. She cannot tell "he is closed" from "it has gone out".
- **The clean dice of FS1.** There the table is written by misses, so that in her life the room loses its hold. The fire is written by whole answers, because an expected answer must count or nothing can hold. So the room stays in.

### Against earlier designs

*Nearest:* **FS1.** A table for the pair, written by products of what one did and what the other did after, and shared by χ. Two differences. Its sharing is *turned round* (he lifts his brow after my smile, so I smile after his brow). Mine is the same way for both, FT2's "manner" and not its "pairing". And FS1's own §3.6 forbids any hold, since a foretold answer pushes nothing. By CCFS2 both store one kind of quantity: a fading average of his look times hers, a little apart. **FT2's proof that "made" and "found out" are twins hits my fire too,** and §3.6 is written to say so. Its few patterns in place of 144 entries I keep.

### Against known operations

| Relative | The same | Not the same |
|---|---|---|
| Attention | with ω = 0, line (3) is linear attention with fading, or fast weights: key and query are what the other showed, the value is my answer | with ω = ½ *his* answer to me is written into the weight *I* use |
| State-space models | the fire is one slow state | theirs, if linear, cannot use a state to set how far an input gets through. A gated one can represent the fire, and would have to find the sharing |
| Memory networks | something of the past is kept | no event is kept |
| **Adaptive coupling between oscillators** (Seliger, Young and Tsimring 2002, from a search extract) | **the closest in the literature:** a coupling that grows while two are in step and fades otherwise, with several resting states | there one coupling with a chosen shape between two clocks. Here eight patterns learned from faces, fed by the answer beyond one's own past, and a proof of who can hold it alone |

So **the mechanism is not new to science.** Possibly new: reading it as a learned operation on two faces, and the division "forgets alone, holds together" by a range on g. I made few searches and found no model of two faces of this kind.

---

## 5. Training data and objective

**Data:** Seamless Interaction, 100 ms windows, both people in view. μ and g of the one who sits in her seat, by lot, are what the other recordings of the session say. The fire starts at β, or at the mean of what it was in the session's other recordings. Nobody released the order of recordings, so nothing can be learned about how a fire is left and found again.

**Objective:** CCFB2's equation in CCFD2's chained form. Each next look of either person is scored, shown, and then the next. Nothing rewards a high fire, an answer or a smile. His answer moves b, by a law fixed in training. It never moves a learned number.

**What it pays for beyond a portrait and a slow level.** A portrait gives how far these two *usually* go along. A level is excluded by §3.6: when looks turn over, a level turns and the fire does not. What is left is the *change in how far they go along within four minutes*, and that his answers foretell hers.

**How much?** Sharing halves the chance in b. A private strength wanders by λσ²Q/2, a shared one by half of that. The cost of such a wander in the forecast is ½g²Q·var(b)/σ². So sharing saves **g²λQ²/8 nat per look**, *if the two really go along equally*. *Example:* g = 1.5, a lifetime of 12 s, Q = 0.5, both people, 2,000 windows: about **2.3 nat per recording for one direction.** This is an upper bound. Most faces move much less than Q = 0.5, and if the two do not share, the shared number costs instead. *(Rough.)*

**In which order.** C and μ first. Then U, V and β, which are plain coupling and have a slope from the start. Then λ, late. The sharing is paid only once answering varies within a recording.

**What training would rather do.** Use some of the eight for who is speaking, and some for a lively room. Both look like a fire.

**Will it ever hold?** Reaching G > 1 needs Q above one half, since g < 2. That means both faces far from ordinary most of the time. In ordinary talk I expect G well below 1, and then only the graded half of §3.3 is left: together it burns higher and lasts longer. *Whether people hold each other up for minutes, recordings can say only up to their own length.*

---

## 6. What could be carried

**As a whole: nothing to replace ours.** As a part, one sentence and one test:
- *The sentence:* **what holds between two should be the sum of what each gives, and neither should be able to hold it alone.** In the carried lines that would mean that a passing strength of hers may be pushed by *being answered*, by less than she loses alone. FT threw out a neighbouring entry because two silent people could lean on each other. A push by the *product* of a look and its answer does not have that fault: in silence it is zero, and its sign does not turn with the look. Its price is the one named by CCFT3 and FU5: her own answers must not feed it. That means the case ω = 1 and not my ½. Then Claim 4 still lets a pair hold it (the sum has K), and alone nothing feeds it on average.
- *The test:* train ω beside the fixed ½. If it comes to rest at zero, there is no fire between people that faces can show. Then this file is a picture.

**Not checked:** how the hold of answering and FU2's hold of a smile add up when both are near; the eight fires together, which meet in x; the step from Claim 2's average to a single evening; any size in real faces.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
