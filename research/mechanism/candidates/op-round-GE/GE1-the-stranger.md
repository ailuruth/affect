# GE1, The stranger

Designer GE1, round GE, 2026-12-22. Algebra is by hand.

**This file can say nothing about her that the carried operation cannot.** It says where the text leads a careful reader elsewhere.

1. **The frame can be built from the text; three details of line (2) cannot.** I got υ under a cover, κ and the owner of β wrong (section 3).
2. **W's restlessness is no riddle.** κ is one number for the whole face, so the ear's pattern drops out and only a weight with a sign remains.
3. **The correction with g, k and E is sound.** With g given, a look is linear in everything else. For her it is exact within each arrangement.
4. **Four points are decisions nobody took or nobody named:** whether ears hear small moves, whether they hear through a cover, how the rest is shared when g changes, and that what was covered together is found again direction by direction.
5. **Sixteen sentences for operation.md** are in section 4. If only three are taken: 1, 2 and 4.

*Sections 1 and 2 were written with only the common instructions, the brief of this round and operation.md read. They have not been changed since; what was wrong in them is said in section 3.*

## 1. One step, as I understand it from the text

I follow person r; r̄ sits opposite. Both people are stepped at once, each from the two guesses as they stood after the last look. A number in brackets [G…] marks a guess of mine, listed in section 2.

**What is there before the step.** For each person, a guess c(s, u).

- s = (z, b): z ∈ {0,1}⁴ says which things are on, b ∈ {none, 1…7} which small move. 16 × 8 = 128 arrangements.
- u stacks: the face x, 30 × 7 = 210; the strengths ζ, 3 × 4 = 12; the marks d, 4 × 2 = 8; the lifts, 15; the thing sizes k, 4; the face size g. The lifts are 15 because each thing can come and go (8) and each small move can begin (7).
- Inside one arrangement u is a bell. Its mean is a base plus one shift per thing that is on, and its spread is the same in all arrangements. The table of 𝒢 says so by its counts.

**Coordinates.** The 494 numbers are 30 + 435 + 29, and 435 = 30·29/2 is a rotation. So I read: ȳ the ordinary face (30), R a rotation (30 × 30), and the face is handled as Rᵀ(y − ȳ), with a noise that is separate in each of the thirty directions, N = width² · diag(ν), Πν = 1.

**1a. What each ear hears of the other** (ten numbers for each arrangement z̄ of the other).

Let B (30 × 8) hold the ways of seeing. I take its columns to be the four thing shapes S₁…S₄ and four free ones, because 252 = 8 · 30 + 12. The pattern of ear e, as a face, is B q_e (30). With m_τ(z̄) (30) the mean of the other's face at lifetime τ if z̄ holds,

h_e(z̄) = tanh( Σ_τ t_eτ (B q_e)·m_τ(z̄) + v_e (B q_e)·W(z̄) + v′_e ρ_e(z̄) + const_e ).

That is 8 + 6 + 2 + 1 = 17 numbers per ear, 170 in all, as the text says. The other's doubt about m does not enter [G1].

W(z̄) = Σ_i z̄_i M_i(z̄)(1 + E_i·ζ̄_pass) S_i is the shape part (30), M the muffling [G5], without k and without g. ρ_e(z̄) is the restlessness [G2]. The small moves of the other are not heard [G3].

h₀ = tanh(const), and h̄ = Σ_z̄ c^r̄(z̄) h(z̄).

**1b. How far the ears are open.** A_s = n_s ⊙ (1 + Γζ), ten numbers, with Γ 10 × 3 and ζ (3) the sum of all four lifetimes [G4]. ζ is part of u: A is not a number but a linear function of u.

**1c. How fast things turn.** For each of the fifteen beginnings and endings that hear, the speed is

Σ_z̄ c^r̄(z̄) exp( usual + lift + ψ·d + L·(A_s ⊙ h(z̄)) ),

with L 15 × 10 and ψ 4 things × (on, off) × two marks = 16. Small moves end at one common speed. For given u and z̄ the exponent is a number, X say; as a function of u it is linear, so under the bell X is itself normal, with mean μ and spread v. For one turn in one step this can be done by hand. Let q = Δt e^{μ+v/2}.

- The turn happens with chance q, and if it does, the guess about X moves up by v.
- If it does not, the guess about X moves down by v q/(1 − q).
- Check: q(μ + v) + (1 − q)(μ − vq/(1 − q)) = μ. On average nothing is learned, as it must be.

This is how lifts, strengths and marks learn from turning, in proportion to their tie with X. It is right to first order in Δt [G6].

**1d. Time passes, his look lands, chance.** For a turn s → s′ every amount moves by

u′ = λ ⊙ (u − βV_{ss′}) + (1 − λ) ⊙ (O diag(A_s) + P)(h̄ − h₀) + chance.

- λ = e^{−Δt/τ} for each amount; 1 for *today*, *this person*, lifts, k, g.
- V (30) is the change in what the things show, in the size before g, k and E included; β is 4 things × 4 lifetimes [G7]. After a thing comes on, x carries −βS, so S(1 − Σβ) shows at once and the rest as x fades. For the marks V = +1 at coming and −1 at going.
- O reaches the face at four lifetimes: for ear e the push is B o_e times one weight for each lifetime, 8 + 4 numbers, 120 in all. P reaches the strengths at 12 and 70 s [G8].
- A holds ζ, so the push is linear in u. The new mean, and the new tie between ζ and the face, follow without approximation.
- Chance has the spread (1 − λ²)(κ_s w)², plus υ² at a turn [G9].

**1e. The look foretold.** Given s′ and u′,

Rᵀ(y − ȳ) = x_today + x_person + g·[ C_{b′} Σ_{τ ≤ 70 s} x_τ + Σ_i z′_i M_i(z′)(1 + k_i + E_i·ζ_pass) S_i ] + shape of b′ + noise.

C_{b′} (30 × 30) is the identity, except for three moves that cover [G10].

**1f. The look corrects.** *If g is held fixed, 1e is linear in everything else in u: in x, in k and in ζ.* So for one g, one s and one s′, the correction is the ordinary one of a linear filter: residual e (30), S = HPHᵀ + N (30 × 30), mean + PHᵀS⁻¹e, spread P − PHᵀS⁻¹HP, weight 𝒩(e; 0, S). k and E are no difficulty; g alone is [G11]. For her even g is known, so her whole correction is exact within one bell. The average of all weights is p^r(y^r).

**1g. Simplify.** Shares are added over the old s; base, shifts and common spread are matched [G12]. Result: c^r after the look.

**1h. Her next look.** From her new guess and his new guess, 1a to 1e are run without a look: draw s′ by its share, then u′, then the noise with her own width. That y° and his measured y• are the two looks of the next step.

**So two looks give two forecasts** in this way: the looks correct the two guesses (1f, 1g); the corrected guesses cross over (1a) and are carried forward (1b to 1e); and the 1e of each person is the forecast. In training the measured face takes the place of her draw.

## 2. Where I had to guess

**G1. Doubt in the ears.** (a) Ears hear the mean of the other's face. (b) Ears hear the average of tanh over the doubt. (c) Doubt is averaged only over s̄. The formula "h̄ = the average over the other's s̄" speaks for (c). *Taken: (c).*

**G2. W's restlessness.** κ widens chance; it has a size and no sign. W is "by shape and by restlessness" and there are "two weights for W", which seems to say that q is laid on both. (a) q laid on a list of thirty sizes, with its signs. (b) The same with |q|. (c) How much the ear's own reading q·m flickers. (d) One number for the whole face, without q. In (a), a pattern (+1, −1) over two equally restless directions hears 1 − 1 = 0, though the difference it listens to is what flickers most. (b) hears something, but it adds sizes where independent flickers add squares. *Taken: (c),* with π_e = B q_e and the quick lifetimes only:

ρ_e(z̄) = √( Σ_τ Σ_j π²_ej κ²_τ(z̄) w²_jτ ) − √( Σ_τ Σ_j π²_ej w²_jτ ).

It is nought when nothing is on, so h₀ stays what the text says it is. Whether it also grows with E ("as loud as she takes him to be stirred") I could not tell; I took no, because E is about shapes.

**G3. Does an ear hear a small move,** its shape, its restlessness, its covering? "What their *things* do" says no; κ counts small moves. *Taken: not heard, and a covered amount is heard as if it were not covered.*

**G4. Openness.** (i) n has 40 numbers, ten per thing, but there are sixteen arrangements. Is n_s a product of the factors of the things that are on, 1 plus a sum, or the exponential of a sum? The last is the first in other words, but only if no factor is negative. *Taken: product, 1 when nothing is on, never negative.* (ii) Which ζ is in Γζ? D says "the passing strengths only", so here it must be all. *Taken: the sum of all four.* (iii) Is ζ the variable or its mean? "A, d and the other's c are those after the last look" can be read as the mean. *Taken: the variable,* since otherwise the ties between lifts and strengths in the table could never arise. (iv) 1 + Γζ can be negative, and then a look would be answered with its opposite. *Taken: allowed, since the text does not forbid it.*

**G5. Muffling.** 252 leaves 12 numbers, one per ordered pair. (a) M_i(z) = Π_{j≠i}(1 − μ_ij z_j). (b) 1/(1 + Σ_j μ_ij z_j). (c) The strongest muffler alone counts. For two things (a) and (b) are the same up to renaming; for three they differ. *Taken: (a), 0 ≤ μ ≤ 1.* Also unsaid: does muffling act on the thing's whole size, k and E included? *Taken: yes,* because the sentence has it as the last of three factors.

**G6. The speeds under doubt.** e^{ΔtΛ} for a bell of exponents has no closed form. (a) One turn per step, as in 1c. (b) Put in the mean, and lose the learning of lifts. (c) Numerical averaging. *Taken: (a).* But the state of s has 128 members, and two things can turn within one step. I took the turns of different parts as independent within the step.

**G7. V and β.** (i) 16 = 4 things × 4 lifetimes, or 4 × (on, off) × 2 lifetimes. *Taken: the first.* (ii) When a second thing comes on and muffles the first, the first shows less. Is that in V? "The change in what shows" says yes. *Taken: yes, with the β of the thing that turned.* (iii) Small moves and covering are also a change in what shows, but there are no β left for them. *Taken: they jump.* (iv) V contains k and ζ and is thus linear in u. *Taken: so.*

**G8. P has 33 numbers.** 10 × 3 = 30 leaves three. *Taken: one per strength, for how the push divides between 12 and 70 s.*

**G9. υ.** (i) 11 = 4 things + 7 small moves, or 4 things × 2 + 3 covering moves. *Taken: the second;* the 2 I cannot explain (coming and going? two lifetimes?) and took as coming and going. (ii) "Its height is uncertain" is one number, so chance lies along the shape of the thing: a table υ²SSᵀ, not thirty separate spreads. *Taken: along the shape, so that all directions err together. It is put on the face, at the lifetime that has most of the β.* (iii) A covering move "loosens the guess about what it covers": when it begins, when it ends, or in each step while it lasts? The subscript ss′ excludes the third. *Taken: when it begins, once, along its own shape.* (iv) On which lifetimes? What is covered is the sum over five. *Taken: in proportion to the spread w² of each.* (v) Four things, two of them restless: I took it that κ_s multiplies, 1 when nothing is on.

**G10. Covering.** b̂ is the unit shape of the move. (a) Full: C = 1 − b̂b̂ᵀ. (b) In part: C = 1 − χ b̂b̂ᵀ, with three numbers χ, which I cannot find in the counts (266 − 210 = 56 for "order" could hide them). (c) Direction by direction, by the size of the shape there. *Taken: (a).* Whether the shapes of the things are covered as well (a blink during a smile that narrows the eyes)? The text says "the passing amounts". *Taken: no.*

**G11. g.** (i) It has "two means" in the table and is one number in D. Two of what? *Taken: a part for this person and a part for today, which add up.* (ii) It must not be negative. *Taken: ln g is the normal one.* (iii) The correction in g is not linear. (a) Straighten it at the mean. (b) Repeat until it settles. (c) Hold g at a few values, correct exactly for each, average. *Taken: (c), as it is nearest to the letter of "nearest to the exact one".* (iv) "k gives way first": I read g(1 + k_i) as kept when g changes, so k_i takes −(1 + k_i) δ ln g; the rest, −g·(passing amounts)·δ ln g, goes to the 12 s part and the standing part. *In which ratio I could not find out.*

**G12. "Dropped" in 𝒢.** For ties, (a) the covariance is set to nought, or (b) the two are taken as independent *given what is kept*. This is not a matter of taste. Take one strength and thirty directions, each tied to it with correlation ρ. Under (a) the table of spreads is a proper one only if 30ρ² < 1, that is |ρ| < 0.183. Above that it has a negative spread. Under (b) any |ρ| < 1 is allowed, and it is (b) that least relative entropy from the exact guess gives when a form is described by which direct ties it has. *Taken: (b).* Also: "tied to each strength" is one number, but a strength has four lifetimes. *Taken: 12 s with the sum of the passing two, standing with the sum of the lasting two.*

**G13. b and σ.** b appears in "Marks of presence" and in none of the three equations. (i) Whose? "b• = 1: he goes on reaching her", so b^r is whether r is *heard*, and it belongs in the step of r̄. (ii) Where? *Taken: every h(z̄) is replaced by h₀ when b^r̄ = 0, in line (1) as in line (2),* because "being alone and sitting before a perfectly ordinary face are the same to her". (iii) σ sits outside the bracket as a power. *Taken: the step of time is done σ times, with 0 for no time.*

**G14. The small tables.** I could not divide up 273, 56 and 19. 19 could be 15 usual speeds + 4 starting shares, but then the common speed at which small moves end is missing. Neither changes the step.

## 3. Which guesses were wrong

*Opened after sections 1 and 2: operation-notes.md, design-rules.md, GD2, the half pages in CCGD1 to CCGD3, and, where these were silent, older files by word search.*

### Wrong: I would have built another operation

| | I took | The files say | How much it matters |
|---|---|---|---|
| **G9 (iii), (iv)** υ under a cover | once, when the move begins; on all passing lifetimes | *in every window the move lasts*, on the 12 s amounts only (notes; CCFP3). I even wrote that the subscript ss′ excludes this. It does not: υ_{ss} is simply not nought there | A long cover: mine adds υ² once. Theirs comes to rest at υ²/(1 − λ²) = υ²/0.0165, **sixty times as much** (λ² = e^{−0.2/12}) ∎ |
| **G9 (i)** the 11 | coming and going, + 3 | four things × (2 s, 12 s), + 3 covers (FO4; the 15 of CCFZ1 less four) | A thing opens at 2 *and* 12 s |
| **G7 (ii)** whose β | that of the thing that turned | that of *the look that changes*, whoever turned (CCFZ3) | A comes, B comes and lets A through by m, A goes, B goes: mine leaves −(1 − m)(β_A − β_B) of a look lying on the face; theirs leaves nothing |
| **G7 (iv)** k and ζ in V | variables | k at its mean (notes), and ζ too if V is W's difference (GA1). V is a number | Mine lets a turn teach k by a road nobody meant |
| **G11 (iv)** "k gives way" | k + ln g is kept, wholly by k | by k's *learned tie* to g: k takes only the share B²/(B² + N), the rest is E's and chance's (FY6, Claim 1) | Mine puts a stirred evening into k for good |
| **κ** (not even asked) | 9 = three lifetimes × (two things + "small moves") | 9 = 2 + 7: *one* number for each restless thing and each small move, the same in all directions and at all three lifetimes; the numbers multiply (FO6) | see G2 |
| **Which s in κ_s** (not asked) | the old s, as the line writes it | the one just *arrived in* (FO6) | One window late at each turn. **The line and FO6 differ** |
| **Small moves' ends** | one speed for all seven | 56 = every move of eight to each of the seven others, so 7 beginnings, 42 changes and **7 ends** (CCFM3 lists 56 "ordinary speeds"). "Common" then means *common to all people*. Inferred | Mine lets a blink last as long as a mouth shape |

### Right

G1 (c). G4: product, all four lifetimes, the variable. G5 (a), with factors between 0 and 1 (FL6, CCFJ1). G6 (a), to first order (FN6). G8 (CCGD2). G10: full cover, "cannot cover in part" (CCFP1). G11 (i) and (ii). G12 (b): CCFR3 had found before me, with another example, that a tie kept as a plain spread can make the guess impossible. G13. G14: 19 is 8 usual speeds of things + 11 starting shares; 273 is 210 + 33 + 2 + 15 + 4 + 9.

G4 (iv) is known: an ear may turn over (CCFT3). It is a limit in the notes and has dropped out of operation.md.

### Closes by itself

**G2, the restlessness.** Once κ is one number for all directions, the question of signs is empty. My (a), (b), (c) and (d) then read

> (κ − 1)·w Σ_j π_ej, (κ − 1)·w Σ_j |π_ej|, (κ − 1)·w √(Σ_j π²_ej), (κ − 1) (for equal w).

Each is *one number for the arrangement* times *something that belongs to the ear*. The ear has a free weight v′_e in front, and that swallows the second factor. ∎ (Only (a) can be stuck at nought, when the pattern sums to nought.) So the sign lies in the weight, and the pattern has nothing to do with it. This is the form CCGD2 wrote down without giving a reason. What is left is how two restless things add. FP5 and CCFP3 say **ln κ**. For two with κ = 2 this gives twice the single value; κ₁κ₂ − 1 would give three times. ln κ fits the product, and it is nought when nothing is on. *If someone ever gives κ a pattern over the face, the question is back.*

**A thing's own openness on its own end.** The early lines left the turning thing out of n (Π_{q≠p}, briefs FM to FO). Today's line does not, and nobody says so. It makes no difference: when thing i is about to end, i is always on, so its factor n_i stands in front of L_{i off} every time, and L_{i off} is free. ∎ (Unless n_i is nought.)

### Stays open: a decision nobody took

**O1. Does an ear hear a small move?** FO6 let small moves be heard by their look, and FP5 extended that to things; this became W. CCFP3 defines it by "the places at s̄", which includes both. Since then the words say "their things". So nobody took small moves out, but the text now does. It costs no number either way. *What hangs on it:* whether his blink, his pressed lips or their restlessness can move her within that window. Otherwise they reach her only by what they leave in the amounts.

**O2. Does an ear hear through a cover?** FR2: "amounts are heard uncovered". CCFY2: "ears hear through the cover: required … This settles the same question for the covering small moves." FY4's cover was not taken in, and CCFY2's clause went with it, though it spoke of the small moves as well. The text has neither. *For uncovered:* it is the rule for a man who is out of view, "he goes on reaching her, more faintly". A blink is a very short going out of view. *For covered:* only what he shows should move her. The rule of round GD, "what she takes him to show", can be read both ways.

**O3. What k leaves over when g changes: how much goes to the 12 s part, how much to the standing part?** CCGD3 says "by the two shares". But those two belong to k. For g they were struck by FX2, and CCFX1 and CCFX2 call them "worse than none". Nothing took their place. There is an answer that needs no number. In one direction, let g(1 + …) rise so that the foretold look would move by c. We want the smallest correction, measured in their own doubts P₁₂ and P_st (untied), that takes c back:

> minimise δ₁₂²/P₁₂ + δ_st²/P_st under gδ₁₂ + δ_st = −c.
> δ₁₂ = −c·gP₁₂/(g²P₁₂ + P_st), δ_st = −c·P_st/(g²P₁₂ + P_st).

Put in: g·gP₁₂ + P_st over the same sum is 1. ∎ This is what weighing itself would do, and FR2 shares between *today* and *this person* in the same way ("by their spreads"). It is my proposal and not a finding.

**O4. The opening under a cover does not outlive 𝒢 as a line.** υ²b̂b̂ᵀ ties the directions of the covered shape to each other: they were hidden together. 𝒢 keeps each direction by itself, and while the cover is on no look comes in between. So when the eye opens, each direction has its own υ²b̂_j² and learns nothing from the others. CCFP2 saw this ("only 1/k of its opening") and asked for three running spreads. They are not in the table. *The table has in effect decided no; nobody said so.*

### Whether the correction works with g, k and E in it

It does, and more simply than the files let one expect. *With g given, D is linear in everything else* (1f). For her nothing is left over. For him the exact guess is a string of ordinary bells along one line, ln g. The product that CCFV1 worried about ("g · u is a product of two unknowns") is thus one number deep. k, E and the lifts add no depth, because they never multiply one another: D has kᵢ + Eᵢ·ζ and not kᵢ·ζ.

Two things must be known, and neither is in the text:
- *What teaches g.* Not the height of a look. FX2's sentence is meant to keep a standing smile silent about size; only movement speaks. "Nearest to the exact guess" would let the height speak too, once the ties are cut. So this is not only an order of giving way, but a second exception, and a stranger does not notice it.
- *How the integral over ln g is done* is a matter for whoever builds, since the target is defined. It is no gap in the design.

## 4. The shortest sentences for operation.md

In order of weight. None changes the operation, except where it says *to decide*.

1. **υ** (item 3): *"For a thing, υ acts once, at each turn, along its shape, at 2 and at 12 s. Under a covering move it acts in every step the move lasts, along the covered shape, at 12 s only."*
2. **κ** (item 3): *"κ is one number for each of two things and each small move, the same for the whole face; those of the present arrangement multiply, and that is the one just arrived in."* In line (2) the index would then be κ_{s′}. *To confirm: is s′ meant?*
3. **W** (ears): *"By restlessness means ln κ of the things that are on: one number, without the pattern, with a weight of either sign."*
4. **β and V** (item 1): *"V is counted for each thing's shape separately, muffling included, with k and ζ at their means. β belongs to the shape that changes, whoever turned."*
5. **D, muffling:** *"Thing i counts Π_j m_ij times over the other things j that are on, 0 ≤ m ≤ 1; this multiplies 1 + k_i + E_iζ too."*
6. **D, covering:** *"While such a move is on, nothing of the passing amounts shows along its shape. Things and the standing face are not covered."*
7. **D, correction:** *"With g given, D is linear in all the rest. g is e to a sum of two parts,* today *and* this person*."*
8. **𝒢, ties:** *"A tie says how one amount would stand if the other were higher. It is a condition and not a spread. A strength is taken as a whole, and what falls to it is shared among its lifetimes by their spreads."*
9. **𝒢, size:** *"The height of a look teaches k and not g; g learns from movement. If g changes, each k gives way by its tie."* Then, *to decide (O3):* *"the rest is shared by the 12 s part and the standing part according to their doubts."*
10. **n, A:** *"n_s is a product, one number for each ear and each thing that is on, between 0 and 1. ζ here is the sum over all four lifetimes, and it is the uncertain amount itself, not its mean; so turns teach strengths and lifts."*
11. **b:** *"b = 0 means that this person is not heard: the other's ears then say h₀, in both lines."*
12. **Small moves:** *"Each has its own usual speed of ending, the same for all people."*
13. **Limits:** *"1 + Γζ has no floor. An ear that is very closed can turn over."*
14. *To decide (O1):* *"Small moves are (not) heard by the ears."*
15. *To decide (O2):* *"What a small move covers is (still) heard."*
16. *If O4 stays as it is:* *"What was hidden together is found again direction by direction."*

If only three are taken: **1, 2 and 4.** There the text as it stands led me to other numbers on her face. 3 costs nothing and closes the question CCGD3 left open.

**Can it be built from the text alone?** The frame, yes: order, shapes, 𝒢's table, both lines and most of the counts came out as meant. Four times a count alone settled a question on which the words were silent (rotation, ways of seeing, turns, spreads). Three times a count fitted two readings and I took the wrong one or half of it (κ: 3 · 3 or 2 + 7; υ; β). *Counts are good witnesses for shapes and bad ones for meaning.*

## 5. What the rules ask for

**The operation:** the three equations of operation.md, unchanged, except that sentence 2 may turn an index s into s′. **Learned:** the same 1,911 numbers. **Data and objective:** the same. Three of the gaps touch training. If V were a variable, turns would pay for k (4). With κ_s in place of κ_{s′}, the first restless window would be foretold too narrowly (2). And under reading (a) of G2 a weight can have no slope where the pattern sums to nought (3). **Difference from attention, state-space models and memory networks:** nothing to add. As a stranger who knows filters I agree with the text: it is a switching filter for two coupled people. What is unusual is that one filter's guess enters the other's speeds, and that one of the two lives by its forecast.

**Main doubt.** The older files were searched by words and not read through. A later ruling may exist that I did not find, above all for O1, O2 and the index of κ. Nor was I quite a stranger: the row names the places where one should look, and G2, G9 and G11 might otherwise have slipped by me. The gaps I did not notice (κ's index, κ's nine numbers, the ends of small moves) are the better witnesses for how the text reads.

**Read in full:** the common instructions, the brief of this round, operation.md, operation-notes.md, design-rules.md, GD2; section 4(b) with the half pages in CCGD1, CCGD2 and CCGD3. **In part:** brief.md, problem-core-operation.md (its later sections), FY6 §3, FW3 §3, FZ4 §3.8, FO6 §3.4, CCFZ3 §4. **By word search only:** FL6, FO4, FP5, FR2, FV2, FX2, FY4, GA1, GC2 and the critics of rounds FJ to GC. No web search. **By hand and exact:** the sixty, the two cancelling factors (G2 and own openness), O3's shares, 30ρ² < 1, the check in 1c, D's linearity. **Inferred:** the seven ends in the 56. **Taken over unchecked:** B²/(B² + N) and the residue under muffling.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
