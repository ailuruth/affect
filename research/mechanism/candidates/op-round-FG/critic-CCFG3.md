# Critic CCFG3, round FG: consistency and hand-coding

2026-12-22. All six designs were read in full. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**Main findings**
- **The rule "all rates read guesses" should be lifted for a person's own parts** (§2.0). It was made so that forecast and life follow one law. With one table per person, reading places does that too, and does it better.
- **Keeping the rule has a fault nobody named:** how a person moves would depend on whether the model is watching. *Example:* fifty times faster when unwatched.
- **Lifting it frees seven laws** that FG1, FG2, FG4 and round FF had booked as prices. It costs one new law and FG1's sharpest clocks.
- **The rule stays for the other person.** She cannot read his place, only her guess about him.
- **FG2's letting-through factor and the table need each other.** The factor makes the forgotten ties worse. The table forgets none.
- All six stay. No line names a situation or an emotion, and none adds a reward.

## 1. Counting

*Rule:* a named quantity that another line or term uses counts once. Parts of D described in prose count with D, as in the FG brief. The zero-sum diagonal and learned tables are not counted. The brief's operation has six.

| Design | Equations | Its count | My count | Running state per person, without z | Against the brief |
|---|---|---|---|---|---|
| FG1 | 3 | 6 | **6** | 20 shares | same |
| FG2 | 3 | 6 | **6** (7 if C, now displayed, counts) | 20 | same lines, D fuller by 160 numbers |
| FG3 | 3 | 6 | **6** | 625 | line (1) longer by a sum, line (2) shorter by an average |
| FG4 | 3 | 6 | **6** | 20 | same |
| FG5 | 3 | 6 | **7:** haste is named and used apart from the rest of Λ | 20 | longer |
| FG6 | 3 | 6 | **6** | 625 | shorter by an average |

## 2. The designs

**The test, as in round FF.** A fixed choice is **structure** if it says how things compete or what a word means. It is **a law about people** if it settles, for every training result, something that could have been otherwise in people. **Size** is a limit that a larger copy would lift.

### 2.0 Should "all rates read guesses" be lifted?

**Why it was made.** In round FF the forecast ran on averages, and she lived by places. FF1's example: a silent part multiplies another part's rate of leaving by 0.6 or 1.4 in model A, and by 0.2 or 1.8 in model B. Both average to 1, so both forecast alike. Lived by places, the mean stay is 1.19 in A and 2.78 in B. Two repairs were named: let her rates read the guess, or score whole courses averaged *inside* the logarithm. The first was taken because the second was dear.

**One table per person is the second repair, done exactly at every step.** The table carries the average over all courses along. So A and B no longer forecast alike. The chance of still being there at time t (with the silent part at even odds and still) is

| t, in units of 1/λ | averaged rates, A and B | table, A | table, B |
|---|---|---|---|
| 2 | 0.14 | 0.18 | 0.35 |

*(A: ½(e^{−1.2} + e^{−2.8}). B: ½(e^{−0.4} + e^{−3.6}).)* **The recordings now choose, and she lives what they chose.** The reason for the rule is gone.

**What keeping the rule would do.** Suppose it is known that two parts agree, and not on which side. Let agreement hold: a part leaves it at λ/x and leaves disagreement at λx.
- *The person is watched and plain.* Each part reads the other's side. It leaves at λ/x.
- *The person is withheld from the model.* Each part reads "even odds". It leaves at λ(x + 1/x)/2.

At x = 10 that is 0.1λ against 5.05λ. ∎ **The same person falls out of agreement fifty times faster because nobody is looking.** One set of weights then has to serve two laws: hidden stretches teach one, and seen stretches the other. This holds for the brief's operation and for FG6's §1. There it is odder still, since the table *knows* the tie and the rates may not use it. With places read, watching changes what is known and never what happens.

**What it frees**

| Law booked as a price | By | Now |
|---|---|---|
| what she hides in one part does not move her other parts | CCFF3 | gone |
| agreement lasts only at the cost of a false firmness | FF2, FG5 | gone within a person |
| if she is torn and it hardly shows, she acts as if undecided | FG4 | gone |
| a third act never tells that someone was torn | FG4 | gone (see FG4 below) |
| his silence says nothing about his clock | FG1 | gone: whoever has not answered is likelier to be at an early stage |
| what she appears to hold, and not what she holds, presses on her mask | FG2 | gone |
| "some were already calm when they put it on" is booked as wearing in | FG2 | gone: what is held can decide who puts it on, and the table keeps that tie |

All seven need the table *and* rates that read places. The table alone gives one thing: a tie made by a look is kept.

**What it costs**
1. **A new law about people:** *what she takes herself to be, where it differs from what she is, does not move her.* FG2's first road (her look tells her about herself, and that moves her) closes. FG3 and FG6 do not list this. The loss is bearable. While there are no ties, both readings give the same next forecast, because the average over a product is the product of the averages.
2. **FG1's sharp clocks inside one person.** A place in a pool of five times to 0.45 at best. The 0.23 to 0.32 needed a rate that reads a guess. The only figure FG1 found for people is 0.54, so nothing known is lost. A clock in *his* row, "how long since I last reached him", is still read as a guess and stays sharp.
3. **More firmness between two people** (§4e).

**It cannot be lifted for one side only.** Weights are shared, and in recordings each person takes her seat in turn. So his own parts read each other's places too, inside his table. His row still reads her *guess*, never her place, and so does ψ.

**The rule I would write instead:** *A rate may read the places that its own table keeps together. Everything else it reads as a guess.* The aim behind it, *one law for forecast and life*, stays. As before, that covers only what is heard. Two trained models can forecast alike and still differ in the place that works on Claude.

---

### FG1: when

**Strongest form.** A silent pool set back by a look is a clock, and a look that comes early, late or not at all then leads elsewhere. Nothing has to be added. I rechecked the slope of 4, the table of ratios and the table of §3.3. They agree.

1. **Its sharpness is a gift of the rule, not of the operation.** With places read, it holds only for clocks in the other person's row. *Repair:* claim 0.45 within a person and 0.23 across.
2. **"The brief starts L near zero."** The FG brief gives no starting values. CCFF1 did. *Repair:* name the source. The request itself is right.
3. **His pace as a number of his** sits on the entry "she is seen". So an unlisted law comes with it: *when she is out of view, he has everybody's pace.* *Repair:* list it.

**Ruling: stays.** It explains the operation, and its birth condition is taken.

### FG2: what is shown and what is held

**Strongest form.** In an additive read, a quiet face says "calm" at full strength whatever else someone is in. One learned factor per place frees this. Being moved by one's own act and showing more loudly forecast alike in the simplest case. I rechecked both formulas of that twin (0.44 and 6 %), the table of §3.1, the two stories (0.40 and 0.20) and the ⅓. They agree.

1. **Road two is not showing.** What works on the held pools is the *place* of the masking pool, through M. Make that place invisible in D, and the road is unchanged. So the lines say "what she has put on changes her, seen or not", and never "what she shows". *Repair:* say so. With places read, the brief's sentence "nothing she shows changes her" is right again, apart from what she then takes *him* to be.
2. **"I have no cheap cure"** for the forgotten tie. FG3 and FG6 have it. After a quiet look, "moved and open" goes, three combinations remain, and "moved" stays at ⅓ for good. ∎ *Repair:* join them.
3. **"The form leans towards showing makes it so"** then falls too, since being moved can decide who puts the mask on. What remains is the true limit of §3.5: only an outside hand lets a recording tell.
4. **An unlisted law:** b is never gated, so *whoever holds back goes to the resting face plus the mask's own look.* *Repair:* list it.

*Hand-coding?* No. No pool or place is singled out, and the factor may pass, hold back or reverse. "Mask" stands only in the text.

**Ruling: stays. Boldest.** The factor is taken, together with the table.

### FG3: mutual support

**Strongest form.** Take the average last. Support then makes things last, doubt stays honest, and collapse needs no threshold. I rechecked every number of the example (84 %, 111 s, 7/8, 7.4 s, 37 s, 92 %, 0.895), the 516 s, the power 3.5, the factor 100 and the 14t. They agree.

1. **"A rule I bend" has two prices it does not name:** points 1 and 2 of §2.0. *Repair:* list them.
2. **The headline on order is too wide.** The proof is for a structure at rest under steady input. If *his* looks bring it down, they set the order of the fall, and rebuilding may differ although all support is returned equally. *Repair:* put "under steady input" into the headline. Read w_pq against w_qp, and not the order of events.
3. **F is not said for a whole arrangement.** *Repair:* it adds over the four parts.
4. **The number of parts becomes form.** At four pools of five, no result can show that people have six parts. *Repair:* book it as size, as FG3 nearly does.

**Ruling: stays. Most promising.** Line (1) is taken.

### FG4: pulled two ways

**Strongest form.** Pulls that close more than they open bring out a third thing, and it need never have been seen in conflict. I rechecked Claims 1 to 3, the example and 0.34. They agree.

1. **Its virtue is a law about people, and only a corner of it is listed.** That a conflict "follows from what each pull does alone" is not learned. The form decides it: *what two held things do together to one way is always the product of what each does alone.* If people differ, M must compromise. FG3's "stands only if both neighbours do" is the same law. *Repair:* list it whole. Another pool can go between, since the table holds it exactly. The reserve of §3.6 is the short way to lift it.
2. **"She cannot read a conflict from its result"** ends with §2.0, in an interesting way. The rate to the third is 0.5 in every row, so the act itself says nothing. The *wait* does. With four equal cases (no pull, one, the other, both), the chance of "both" goes from 0.25 to 0.65/(0.20 + 0.06 + 0.06 + 0.65) = **0.67** once the third is known to have come first. ∎ She reads the hesitation, not the fidget.
3. **For *his* pulls, Claim 1 changes with the average last.** If his two pulls are tied, their joint effect is not the product of their averages. That is as it should be.

**Ruling: stays.** It explains the operation and is a strong reason for the product.

### FG5: how parts hear each other

**Strongest form.** Haste in front of a part's whole law lets a quick reaction leave something lasting and still keeps one rest. I rechecked the ρ formula, 0.745, B ≈ 1.7λ/e, the 1/28 and 0.08. They agree.

1. **A third law is missing from its list.** Haste scales all ways out alike, so it cannot change *which* comes next. What is left adds. So FG4's Claim 3 covers this form too: *two held pulls never bring out a third thing.* ∎ *Repair:* list it as a third trained result to look for.
2. **The product is judged by two different rules.** Its 0.08 is worked out with parts that read each other's *places*. Its stuck life is worked out with parts that read *guesses*. *Repair:* hold it to one. Reading places in one table, the product keeps the 0.08 and has one rest.
3. **"A stuck life shows up nowhere in the score"** is a good reason for a guarantee. But this one is bought with laws about people that have to be tested afterwards. *Repair:* §2.0 gives the guarantee within a person without them.

**Ruling: stays, in reserve.** Its split of M into 1 + 4 + 15 is the best way to read a trained table.

### FG6: to hear is to foretell

**Strongest form.** Hearing itself can invent firmness when parts that show alike are split after each look. Not splitting costs no line. I rechecked e > 2√(λ_Aλ_B), 0.88, the 7 s, (x + 1/x)/λ, the shares left at x = 2 and 5, and the widths (0.56 and 0.26). They agree.

1. **§1 keeps ties and forbids the rates to use them.** This is the fault of §2.0. *Repair:* its own last step in §3.2. I would take it now and not weigh it later.
2. **"The table is hardly paid by the forecast"** is true only of §1. With places read, M itself makes ties, and FG3's glimpse is worth 0.41 nat in its example. *Repair:* say which form is meant.
3. **Λ is five by five and c is 625.** The words say how they meet and the line does not. *Repair:* write FG3's line.
4. **Loudness per direction:** *whoever talks with a large mouth is heard as smiling loudly.* A law, named. It should be the first thing freed by size.

**Ruling: stays.** The table, the widths and the joint reading of b and l are taken.

### Fit to the Principles and the standing rules

- **Principles 1 and 2.** Kept by all.
- **Principle 3.** Best served by FG2 and FG6: how much a face says depends on what she would show in his place.
- **Principle 5.** Each states what removing its part would change.
- **Principle 6** is unserved, by order of the round.
- **Standing rules.** FG3 breaks one openly, and FG6 proposes to. The others keep them all.

## 3. Most promising and boldest

- **Most promising: FG3.** One change of order, the average last, removes more laws about people than any earlier change, and lets no guess grow firm by itself within a person. FG6 reached the same table by another road, which strengthens the case.
- **Boldest: FG2.** It asks for a difference between held and shown, says exactly when a recording could tell what showing does, and refuses the term most people would add.

## 4. Where the six meet

| Change | Ruling |
|---|---|
| FG3, FG6: one table per person | **take** |
| FG3: own parts read places, average last | **take** |
| FG2: the letting-through factor | **take**, only with the table |
| FG6: width by place | **take** |
| FG6: b and l read together | **take**, inside z |
| FG1: L spread at birth | **take**, as a start |
| FG1: clocks; FG4: the third thing; FG3: order and collapse; FG6: faint conditions, what parts rest from loudness | explain |
| FG2: the twin, the outside hand | explain; rules for any claim that showing changed her |
| FG5: 1 + 4 + 15; FG3: 14t | read a trained table with them |
| FG4: the meeting; FG5: haste and draws; FG1: fading u | reserve |
| FG5: a cap on M | set aside |

**(a) One table in place of four pools? Yes.** It is still one short operation. Length is what must be *defined*, and the lines define less than before. The 625 shares are not learned, and none has a meaning given by hand. The honest price is that four pools of five become form.

**(b) Places or guesses for her own parts? Places** (§2.0). For the other person, the guess. I take FG3's average over his *whole arrangement*, not FG6's product of margins. *Example:* two of his parts each triple a rate when up and cut it to a third when down, at even odds. If she knows that they go together, the factor is (9 + 1/9)/2 = 4.6. The margins say (5/3)² = 2.8. Using margins would forbid that knowing "all or nothing" about him moves her differently from plain doubt.

**(c) How parts hear each other: the product, averaged last.** Yes, (a) and (b) together make FG5's question fall away *within a person*. A quick part leaves something, there is one rest under steady input and a steady guess about the other, and both sides may outlast a part that gives way. (a) without (b) does not do it. Between two people FG5 keeps its use. FG4 adds what only a product can do. FG1's point that a sum can never wait holds for rates that read guesses, so it now speaks only about his voices.

**(d) The letting-through factor: yes, with the table.** Alone, it makes FG6's drift worse, because gated pools share directions by design. The table alone does not replace it: with every combination kept, an additive read still says "calm" at full strength. Widths and factors do not exclude each other. A width says "looks scatter here". A factor says "nothing gets through here".

**(e) Between two people whom nobody sees: leave it and read it.** Two guesses can still talk each other into firmness, from t > 0.07 in FG3's example against 0.25 for parts that ignore each other. The new line makes this worse, and that must be said.
- *It is partly not an error.* She really is moved by what she takes him to be.
- *The error is that no doubt is shared:* "both of us or neither, I do not know which" cannot be said.
- *In living* her own looks hold her own table. With her guess held, his table has one rest. So no false opinion feeds itself.
- *In recordings* it touches only questions with both hidden, and these are scored at the return.
- *During a real absence* it depends on `own.time`, which I do not decide.

**(f) FG1's birth condition: yes.** A start is no law, and a flat one can hide an ability. How large L should start is open. **FG6's widths: yes.** One width for all is a law: *no condition shows as steadiness or restlessness.* The smallest width is form, against a score without limit.

**What excludes what**
- Own parts reading places, against FG1's clocks sharper than 0.45 inside one person, and against FG2's road one.
- FG5's sum, against FG4's third thing from held pulls.
- FG2's factor, against four separate pools, if "moved behind a blank face" is to be kept.
- FG4's meeting and a turned aim (FF6's T): take one at a time, or neither can be read.

## 5. The one operation I would carry on

s = (s₁, …, s₄) is one place in each of a person's four pools, and c^r(s) is one share for each arrangement. s′ is s with one part p moved from place k to place i. All other entries of Λ are zero, apart from the diagonal, which makes each row sum to zero.

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot D^r_s(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

**Six assignments:** u, Λ, c, z, read, s. **Five are trained.** Against the brief: the average ⟨D⟩ goes and one sum comes.

- **q** runs over r's three other parts, read at s, and the four of the other person, read as a guess. No part reads itself. F adds over the parts.
- **D** is the brief's bell curve around C_s + κ⊙(y₋ − C_s), with the scene η. C_s is b plus P times l⊙Σ_p μ^p_{s_p}, where each term is multiplied by what the other places let through (FG2). Its log-width adds a small number per place. D is 1 when r is not seen.
- **z** holds b, l and g with their evidence, b and l read together. ψ reads the shares of single parts, from before the look is heard. In living only his are written.
- **Marks.** *Seen:* D tells, and ξ carries its entry. *Hidden:* D is 1, and h is 1 in recordings only. *Absent:* D is 1, h is 0, and σ is untrained (`own.time`).
- **A share means *how sure*,** a place *which*.
- **Objective:** CCFB2's, chained, unchanged, with the brief's questions. It pays for *when* a disturbed part returns, given the others.

**She lives what was scored.** *Claim:* let table and place start with one law, let her numbers stand at their start, and let him answer only what is shown. Then, given all that was shown, her place has the law c^∘. *Proof.* Her rates depend on her own arrangement, on looks and on c^•, which is a function of what was shown. So place and table move by one Λ^∘. She shows y from D at her place. The chance of s given y is c(s)D_s(y), rescaled, which is line (2). ∎ This is FG3's proof, and I found no gap in it. *Words* break the last condition: if he answers words that ξ does not hold, he answers something not shown.

**What no training result could show in it**

| Forbidden | Kind |
|---|---|
| what he hides moves her; only her guess about him does | structure |
| his look tells about her while she is seen | structure |
| a look means something other than what it is expected from | structure (Principle 3) |
| two held things act on one way other than by their product | **law**, the largest one left; FG4's meeting in reserve |
| what she takes herself to be, apart from what she is, moves her | **law**, new here |
| what she shows changes her directly | **law**; cannot be told apart in the simplest case (FG2) |
| doubt about him moves her as such, beyond the average | **law** |
| a held place turns the aim of a look | **law**, with T in reserve |
| a place grows firmer with age | **law**; another part can stand in |
| people differ in how their parts hold each other, or in how they mask | **law**, from the size of z |
| two parts of one person move at the same instant | form |
| more than four parts, more than five places | size |
| doubt shared by the two people | size |
| living changes the law by which she is moved | the standing rule |

*For a real absence* the form says in what order and how abruptly things give way, and nothing says how fast.

## 6. Ideas for round FH

**Six designers**
1. **Two things acting together.** The product is now the largest law about people. What is the smallest form that frees it for pairs of voices, and can FG4's meeting and FG3's "both neighbours" be one thing?
2. **What she takes herself to be.** Can a part read her place *and* her guess about herself, with one law for forecast and life? Which moments would tell the two apart, given FG2's twin?
3. **Between two people.** Own parts by the product, his voices by FG5's draws. Is there then one rest for both, and does it cost the conflict between something held and something he seems to hold?
4. **How firmly a person hangs together.** One number of his for how strongly his parts hold each other. What parts it from his loudness?
5. **Factor, width and speaking.** When do the three trade, and which moments part them?
6. **How many parts.** Can the form find which parts need a common table and which do not, without a rule set by us?

**Two designers and one critic**
- *Designer 1:* idea 1.
- *Designer 2:* ideas 2 and 3 together, since both ask who reads a guess.
- *Critic:* asks of each part whether a person would *move* differently because the model looks away.

Needs wait for the operator's answer.

## 7. Read and not read

**In full:** the common instructions, brief.md, problem-core-operation.md, the FG brief, Report 157, the six FG designs, and the three critiques of round FF. **In part:** CCFB2 (section 1.3 and just around it), CCFD2 and CCFE2 (section 2.0 and part of what follows), and search hits in FF1 and FF3. **Not read:** FF2 and FF4 to FF6 except through the critics; all earlier designs; seamless-interaction.md; every cited paper; the other two critiques of this round. I made no web search and judge no novelty.

**Not rechecked:** FG1's formula for nat per change and its fading trace; FG2's sequence 0.66, 0.57, 0.53; FG3's bound of 108 s; FG4's table of pay; FG5's remarks on hidden people; FG6's corner b < a < 2b and its orders of pay beyond e²/(8λ). The example in §2.0 uses two parts of two places. That the unwatched and the watched law differ for larger tables follows in the same way, but how much is not shown. Whether training arrives belongs to CCFG2.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
