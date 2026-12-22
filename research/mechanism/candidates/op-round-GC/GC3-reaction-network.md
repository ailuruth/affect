# GC3: what he brings is used up

Designer GC3, round GC, 2026-12-22. An empty page, starting from the reaction network. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order or resting on assumed sizes. "Carried" is the operation of the GC brief.

**What this can say that the carried operation cannot**

1. ***He can take something away, by an amount.*** In the carried lines a smile of his covers what weighs on her. When the smile has faded, the weight stands exactly where it would have stood without him. Here his smile is spent on the weight, and both are gone (§3.1).
2. ***His look says when, and what has gathered in her says how much.*** And once it has come out, it is gone. The same look a moment later does almost nothing, until he has brought enough again (§3.3).
3. ***What came out one way is no longer there to come out another way*** (§3.4).

**What it is not.** It is no rival for the whole. It has no doubt about him, nothing that switches, no small moves, and hardly anything that belongs to one person. It would very probably forecast worse. It is a rival for one part, the passing amounts and strengths, and it hands on one question (§6).

**Main doubt.** A store can be told from chance only if one sees it being filled. Much of what fills people in these recordings is probably words, and the lines may not hear words.

---

## 1. The operation

A person is a vessel with twelve unnamed **substances**, x ≥ 0. ∘ is she, • is he, r is either and r̄ the one opposite.

$$
\textbf{(1)}\quad q^r=(A\,x^r)\odot(C\,x^r)
$$

$$
\textbf{(2)}\quad x^r\leftarrow x^r\odot e^{\,a^r\nu^r}+\sigma\!\int_0^{\Delta t}\!\Big(N^{\top}q^r-x^r\odot\big(A^{\top}Cx^r+C^{\top}Ax^r\big)-\varepsilon\odot x^r+B\,[\,b^{\bar r}h^{\bar r},\,1\,]\Big)\,dt
$$

$$
\textbf{(3)}\quad y^r\sim\mathcal N\big(o^r+G\,x^r,\;S\big),\qquad h^r=\big[\pm\tanh V^{\top}(o^r+G\,x^r)\big]_+
$$

- **Line (1): what meets?** There are sixteen kinds of meeting. Each takes one part from the mixture A and one from the mixture C. It happens the more often, the more there is of both. If one of the two is missing, nothing happens.
- **Line (2): what becomes of it?** First her last look is heard (ν, below). Then time passes, and four things go on together. Meetings **give** (N). Meetings **use up** exactly what they took. Everything **fades** (ε). And what the other shows **brings** something (B); the constant 1 is a small trickle of her own.
- **Line (3): the look.** o is this person's ordinary face, counted from the ordinary face of people. G is what one unit of each substance does to a face, in either sense. Many substances may hardly show. **h** is what the other gets to hear: sixteen numbers between 0 and 1, the two sides of eight ways of looking. An ordinary face says nothing.
- **ν, the news.** ν = η ⊙ x ⊙ GᵀS⁻¹(y − ŷ) − ½v. Here ŷ is the forecast, and v is the variance of the first term if y is drawn from that forecast. It is the step that would have made the look less surprising, larger where there is more. Because of −½v, a look drawn from her own forecast changes no substance *on average*.
- **She lives:** her look is drawn from line (3), and line (2) hears it like any other.

**One rule is form.** *No meeting gives more than it takes:* every row of N sums to at most 2. A, C, N and B are never negative.

**One table says three things.** If a row of N is empty, two things use each other up. If it gives back one of the two unchanged, that one only helps. If it gives two of one kind, that kind has grown at the cost of the other.

**His look has one door.** It brings substances and does nothing else. If he is to hasten something, he has to bring a short-lived substance that helps.

**Marks.** *Heard:* a = b = σ = 1. *Lost while together, in her life:* a• = 0, b• = 1, b∘ = 0; he goes on by his own substances and reaches her as he fades. *Not measured in a recording:* a = 0, b = 1. *Absent:* a = b = 0 for both, and σ is untrained (`own.time`). The form leaves one sentence to a real absence: *what is in her goes on meeting and fading, nothing of his is added, and she sinks to her trickle.*

**Count.** Three equations. **Five assignments:** q, x, the look, h, and his ordinary face o•, which is found out as in the carried operation. Six if ν is counted.

## 2. What is learned

*In:* two looks of thirty numbers per 100 ms. *Out:* the chance of each next look and, in life, her substances and her look.

| Learned | Size |
|---|---|
| A, C, N | 3 × 16 × 12 = 576 |
| B | 12 × 17 = 204 |
| G and V | 360 + 240 |
| S; centre and spread of o among people | 30 + 60 |
| fading ε, correction η, start of x | 36 |
| **all** | **about 1,510** (carried: 1,958) |

**Running, per person: 12 numbers,** and 30 that stand still. The carried operation keeps about 2,550. Twelve and sixteen are sizes, not findings.

**What living may change:** x of both, and o•. Her own o and all tables keep their start.

**Meaning.** x is *how much*. Nothing here says *how sure*. The fixed η is all there is of doubt.

---

## 3. What can be shown by hand

### 3.1 Used up, and not covered

> **Claim 1 (carried).** *Take the carried lines. Fix his looks and the course of her things, and leave out her own surprises. Then her amounts now are a straight-line function of her amounts before. What stands at 70 s, and every strength, is even wholly untouched by what he does later: it fades by λ, and his push is added on top.*

*Proof.* Line (2) multiplies u by λ and adds a push. In the push, u and ζ stand only inside A_s(ζ + Hu), which is linear. So each window is a straight-line map, and so is a chain of them. O does not land at 70 s. P adds to strengths without reading them. ∎

So he can add to what she has, but he can never *take* it. The one exception is a thing (s): his look can hasten its end, and then it is gone. That is taking away all at once, in one of four seats.

> **Claim 2 (here).** *Let w be something slow in her. His look brings v₀ of a substance that fades at ε and uses up w at speed k. When v is gone, the rest w\* satisfies*
>
> **v₀ = (w₀ − w\*) + (ε/k)·ln(w₀/w\*),**
>
> *and v has shown for a total of ∫v dt = (1/k)·ln(w₀/w\*).*

*Proof.* v′ = −(kw + ε)v and w′ = −kwv. Dividing, dv/dw = 1 + ε/(kw). Integrate until v = 0. The second line is w′/w = −kv. ∎ *(w's own fading is left out.)*

*Example:* w₀ = 1, ε = 0.5 and k = 2.5 per second. He gives the same look, 0.5, four times, well apart.

| his look | weight before | weight after | how much gladness shows (1.00 = with nothing in the way) |
|---|---|---|---|
| first | 1.00 | 0.60 | 0.20 |
| second | 0.60 | 0.27 | 0.33 |
| third | 0.27 | 0.06 | 0.59 |
| fourth | 0.06 | 0.01 | 0.89 |

The same look works better each time, because less stands in its way. In the carried lines it shows alike each time, and the weight fades as if he had not been there.

**Against GB4.** There his liveliness made what was left fade faster. That always takes a *share*, whatever there is, and costs his look nothing. Claim 2 contains it: for a very small weight w\*/w₀ = e^(−kv₀/ε). For a large weight he takes an *amount*, nearly all of v₀, and that much of his look never shows. So being consoled and being pleased draw on one supply. That is the new part.

### 3.2 The free twin, or where nothing is gained

> **Claim 3.** *Let v and w use each other up, fade equally fast and have exactly opposite looks. Then the face shows v − w, and this follows z′ = b_v − b_w − εz, for every k, k = 0 included.*

*Proof.* The meeting takes the same from both and cancels in the difference. ∎

**So a carried amount that goes both ways already is two substances that use each other up.** This much of the reaction network was never lost. The new thing exists only where the two fade at different speeds, or where their looks are not opposites. Both are left to training.

### 3.3 A store and a spark

Let f be a store that he fills slowly and that hardly shows. Let x live on it: f and x meet at speed k and give two x. x fades at ε.

> **Claim 4.** *There is a bar, f_c = ε/k. Let x₀ be brought at a moment when the store is f₀, and leave refilling out. Then*
>
> **f₀ + x₀ − f\* = f_c·ln(f₀/f\*),** *and x has shown for a total of (1/k)·ln(f₀/f\*).*
>
> *(a) Below the bar x only fades. (b) Above it, a small x₀ grows by itself, and how large it gets hardly depends on x₀. (c) Afterwards the store always stands below the bar.*

*Proof.* (f + x)′ = −εx and f′/f = −kx. Integrate both until x is gone. (a) x′ = (kf − ε)x, and f only falls. (b) For x₀ → 0 and f₀ > f_c the equation keeps a root f\* < f_c that no longer contains x₀. (c) If f\* ≥ f_c, x would never have fallen. ∎

This is the sum by which one reckons the size of an epidemic (Kermack and McKendrick). I only read it as a person.

*Example:* k = 1 and ε = 0.5 per second, so the bar is 0.5.

| store | his look | shows for (seconds at height one) |
|---|---|---|
| 0.4, below the bar | 0.02 | 0.16 |
| 1.0 | 0.02 | **1.66** |
| 1.0 | 0.04 | 1.72 |
| 0.19, just afterwards | 0.02 | 0.06 |

A look twice as strong adds 4 % and comes about 1.4 s sooner. With a store two and a half times as full, the same look does ten times as much. Straight afterwards it does almost nothing.

**What the carried lines have of this.** More than I expected. A strength can gather over minutes (P), make a thing begin more easily (L) and make it louder (E). ψ can hold back a second beginning. *Missing is one link: nothing that comes out makes the strength smaller.* ψ counts seconds. Here the pause is counted in *what he brings*: with a lively man it is short, with a still one it is long. That difference is visible in principle.

*Also missing there:* x goes on growing after his look is over. An amount that is only pushed is largest when the push ends.

### 3.4 Two that need the same

Let x and z live on the same store, alike in k and ε.

> **Claim 5.** *(a) If they do not touch each other, x : z stays as it was brought, however large both become. The store splits as the spark did. (b) He feeds steadily, strongly enough that x can live. Let x and z also use each other up, at any speed c > 0. Then "only x" and "only z" both hold against a little of the other.*

*Proof.* (a) Both grow at kf − ε, so the ratio stands. (b) Where x alone is at rest, the store stands at f_c, so z grows at kf_c − ε − cx\* = −cx\* < 0. The rest of x itself attracts: with ε_f the fading of the store, its two speeds have the sum −(ε_f + kx\*) and the product εkx\* > 0. ∎

**This is a balance that tips,** and it needs no tuning. EZ2 needed up and down speeds balanced within a few per cent, FA5 a bar for strength. Here any c will do, because a common store already lets neither of the two grow. If z is a little better at living on the store, c must be larger than k_z·f_c − ε_z, divided by x\*.

In words: *what he does can become this in her or that, and whichever was there first keeps the other out, for as long as he goes on.*

### 3.5 What cannot run away, and what does not surely fade

> **Claim 6.** *Without news, the sum X of all her substances satisfies X′ ≤ (what he brings + trickle) − ε_min·X. If he shows nothing, it falls by at least e^(−ε_min·t) toward what the trickle keeps up.*

*Proof.* The sum of x ⊙ (AᵀCx + CᵀAx) is 2(Ax)·(Cx), two for each meeting. N gives back at most two. ∎ *(Her own drawn looks keep every substance on average, by −½v.)*

So the rule that nothing in her holds itself up takes another form here: ***something in her can feed itself, but only on what he has brought.***

**It breaks a rule we had.** Two evenings with the same looks of his need not meet while he goes on; Claim 5(b) forbids it. They meet in every long pause. The carried operation keeps the stronger law for strengths. I would not give that up lightly.

**While he simply sits there with a pleasant face,** he feeds her steadily. With a store she does not settle at once: she smiles in waves that grow smaller. *Example:* k and ε as above, he brings 0.05 per second, the store fades in 70 s. Then x rests at 0.086, and the way there swings with a period of 31 s and dies away in 20 s. The carried face just rises to its level. Whether people do this, recordings can say.

---

## 4. Training data and objective

**Data and objective** as carried: Seamless Interaction in 100 ms windows, both people in view, the recordings of a session in a row, each look scored, then shown, then the next one scored.

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

η_E sets o at the start. There is nothing hidden to be averaged over: given the looks, x is known. So the score is exact, and its slope runs through line (2).

**What is paid, in this order**
1. *At once:* G, o, S, ε, η. How a face stands and how it fades.
2. *Soon:* B. What of his looks goes along with hers. Here, as everywhere, the room and the words are booked as his (FR5, FU1).
3. *Then meetings that show on both sides.* **First of all probably talk.** Speaking and listening fit Claim 5(b) perfectly: two that exclude each other on one common store, the turn. *Next the shape of a single smile:* a quick rise and a slower fall are the curve of Claim 4. Neither is what this file is about.
4. *Last* a store that he fills over a minute and that empties when something comes out.

**From birth.** A, C, N, B start small, unequal and not at zero. A meeting has a slope as soon as both its parts are there. A substance that neither shows nor meets anything would be dead, so all start with some look.

**How much is point 4 worth?** *Rough, all sizes assumed.* If a store makes the readiness for the next smile vary by 30 % in a way one can foresee, each smile pays ½·0.3² = 0.045 nat, and 13 smiles in four minutes pay 0.6. If only a tenth of that variance comes from looks one has seen, 0.06 remains. Against that stands what the carried lines already earn with ψ and the strengths. I cannot say what is left.

**Why the seen part decides.** FS2 proved that a cost has an exact twin without cost if what fills arrives unseen and by chance. Filling from his visible looks escapes that proof, because one knows what is in. Filling by words does not. **So "it came out and was gone" may be claimed only for the part of the store that his looks filled.** The room alone cannot easily feign that part. It would have to show in his face first and then make her *less* ready after she has shown something. Turn-taking can feign it.

**What training can refuse.** If all meetings go to zero, twelve separate fading amounts are left, a plain linear state. If N gives everything back, nothing is ever used up. If the lifetimes come out equal and the looks opposite, Claim 3 says that nothing was gained.

**What no result could show, because the form forbids it:** that something in her grows from nothing; that three things are needed at once; that one substance slowly turns into another by itself; that he hastens something without bringing anything.

---

## 5. How it differs

| Nearest | Difference |
|---|---|
| **Attention** | It reads what is stored and takes nothing away. Two questions never compete for one stored thing. |
| **State-space models,** also selective ones | For given inputs, the state now is a straight-line function of the state before. Here it is not: a large weight loses an amount, a small one a share. |
| **Gated recurrent nets** | They can imitate everything here. They do not say what was spent, and Claim 6 has no counterpart. The gain is form and no larger class. |
| **Memory networks** | Nothing here has an address. |
| **Chemical reaction neural network** (Ji and Deng 2021) | **The nearest relative.** It too learns the meetings and what they use and give, from courses of substances. There the substances are measured. New here, and only as a use: unnamed substances inferred from a face, and a second person who brings them. |
| **Mass-conserving LSTM** | It keeps account of an amount, but its parts do not use each other up. |
| **Self-correcting point processes** (Isham and Westcott; stress release in earthquakes) | The store that falls with each event is theirs. Growth on the store, the common store and the partner are not. |
| **EZ2, EZ3, FA5** | A fixed total whose parts turn into each other; what is held only hastens. Nothing comes in, nothing is spent. The vessel here is open. |
| **FS2** | There *showing* used something up. Here only *meeting* does. The look is free, so a chance movement of the face no longer empties her. |
| **GB4** | See §3.1. |

## 6. Sentence by sentence against the carried operation

| Sentence | Carried | Here |
|---|---|---|
| He took some of it from her | only a whole thing | **yes, by amount** |
| It came out, so it is over for now | by the clock (ψ) | **by what was in it** |
| It came out this way, so not that way | no | **yes** |
| It dawns on her after he has finished | about half a second | **as long as the spark needs to grow** |
| Nothing in her holds itself up | proved | only: not without what he brought |
| Two evenings meet | nearly, as far as proved | only in pauses |
| She is not sure whether he is smiling | **yes** | no |
| He begins to speak, he blinks | **yes** | badly, as something smooth |
| How open she is depends on what she is in | **yes** (n) | only through a substance that helps |
| He is a quiet man, he has a big smile | **yes** (g, k, lifts) | no; a quiet man simply brings less |
| The smile of a quiet man counts in full | **yes** | no |
| *Today*, *this person* | **yes** | only the ordinary face |
| One can read it off a page | hard | **easy** |

**Verdict.** The carried operation says more and says it better, except in the first four rows. There it has one real gap, and all four rows are that gap: **in the carried lines nothing is ever spent.** Everything that fades does so by the clock.

**What I would hand on is a question and no symbol.** *Should a strength fall when something it has opened begins?* The carried line (2) already has a term for what a turn writes into the amounts, −βV, and the marks are written in the same way. The question is whether a turn may also write into a strength, and so into something that several things share. Three things stand against it, and I have not solved them:
- It turns the ordering round. Strengths come before things, and a thing would then reach a strength.
- With a free sign it could let her openness feed itself, and FU5's proof would be gone. With a fixed sign it would be hand-coding. The form that worked here, *no meeting gives more than it takes*, has no counterpart for amounts that go both ways.
- Marks and store would compete for the same looks. Only the difference between *seconds* and *what he has shown since* parts them.

**Two limits of this file's own.** News acts as a factor, so a substance keeps its average under her own looks, but its *usual* course lies below that average, and rare looks can throw it far up. Fading and the trickle soften this and do not cure it. And the store is no need: nothing in the lines seeks to fill it, and it must not be read as hunger.

## 7. Sources

*Read only as abstract or search summary:*
- Ji and Deng 2021, chemical reaction neural network (arXiv 2002.09062).
- Behnke and colleagues, meta-analysis of the *undoing effect*: do positive feelings take away what a negative one left in the body? In most measures no faster than neutral ones; with a composite measure of the heart and vessels, yes. This is the nearest evidence for Claim 2, and it is weak.
- Stress-release processes, after Isham and Westcott 1979.

*From memory, not looked up:* Kermack and McKendrick 1927; Hoedt et al. 2021 (through FS2). A search for studies on whether a laugh makes the next one less likely found none.

*Earlier files.* In full: the GC brief, Report 179, FA5, FS2. In part: EZ2 and EZ3 (operation and thresholds), FB1, GB4 (to its section 4), the yardstick. FR5, FU1, FU5, GA5 and FX4 are cited mainly through the brief. *Not read:* the critiques of rounds EZ and GB.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
