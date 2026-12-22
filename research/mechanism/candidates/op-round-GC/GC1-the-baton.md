# GC1: the baton

Designer GC1, round GC, 2026-12-22. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order or assumed sizes. "Carried" is the operation of the GC brief.

**What this can say that the carried operation cannot:** *she has probably just begun to smile, and if so, he was probably about to.* The carried lines hold the two halves and not the "if so".

**The answer to the row**
- **The shortest state is sixteen numbers for the pair,** eight per person: for each of her four things and each of his four, how the two go together. CCGB3 guessed "at least sixteen". It is exactly sixteen.
- **One learned number:** CCGB1's ω, moved from the looks to the turns.
- **No equation and no assignment more.** Line (2) is written once for both people instead of once for each. GB3's bracket, its ĉ and the lot that ordered the two looks of a window all go.
- **It needs no clock.** It holds as long as a turn is in doubt and does nothing once the turn is plain. That is a property of Bayes, not a setting.
- **CCGB3's example:** the full factor of 26 comes back, where the bracket gave 1.5.
- **In her life it vanishes exactly.**
- **A room that strikes both:** nothing changes while his face is plain. On faint faces it is worse than the bracket. ω limits the damage of each turn but **cannot tell a room from foreseeing**.

**Main doubt.** Whether there is anything to carry. If none of the four things becomes an upbeat, only faint smiles are left, and those are where a room misleads most.

**Is it new?** No. It is the ordinary filter for two coupled chains, with one more thing remembered.

---

## 1. The operation

$$
\textbf{(1)}\quad \Lambda^r_{\bar s}=\omega\,E^r_{\bar s}+(1-\omega)\sum_{\bar s'}c(\bar s'|s)\,E^r_{\bar s'},\qquad E^r_{\bar s}[s,s']=e^{\,\ell^{\,r}_{ss'}+\psi_{ss'}\cdot d+L_{ss'}\cdot(A_s(\zeta)\odot h_{\bar s})},\qquad A_s(v)=n_s\odot(1+\Gamma v)
$$

$$
\textbf{(2)}\quad c\leftarrow\mathcal G f,\qquad f=\frac1p\prod_{r}D_{g^r}(y^r|s^r,u^r)^{a^r}\Big(e^{\Delta t\Lambda^r_{\bar s}}\ast\mathcal N^r\Big)^{\sigma}c
$$

$$
\textbf{(3)}\quad y^\circ\sim p^\circ(\cdot)
$$

𝒩^r is the bell of the carried line (2), unchanged. It goes on hearing the plain average h̄. *p* is the forecast of both looks of the window together, p° its part for her.

**What is different**
- **c is one state over both people.** c(s̄|s) is what the other is taken to be in, *given* that this person is in s.
- **𝒢's sentence gains one clause:** *each person as before; and for each thing of hers and each thing of his, how the two go together.* In full: among all tables with the right shares for her, the right shares for him and the right chance for each of the sixteen pairs "both on", 𝒢 takes the least committed one. That table has the form a(s)·b(s̄)·exp(Σ θ_ij x_i x̄_j), with x_i = 1 if her thing i is on. **θ is the baton.**
- **ω** says how often a turn was made by someone who *saw* what the other was in. Otherwise it was made by someone who had only our own guess to go by.

**Marks**
- *Recordings:* ω as learned. *Not measured:* a = 0, b = 1. That look then says nothing about either person, and the baton stays as time leaves it.
- *Her life:* ω = 0 and θ starts at 0. §3.4 shows why this is a fact and no choice. *Lost while together:* a• = 0, b• = 1, b∘ = 0, as carried.
- *Absent:* a = b = 0 for both, σ untrained (`own.time`).

**Count.** Three equations. **Six assignments** (A, Λ, f, p, c, her look); seven for whoever counts θ apart from c. **Learned: 1,959**, one more. **Running: eight more per person.**

## 2. What is learned

As carried, and ω. *In:* two looks of thirty numbers per 100 ms. *Out:* the chance of the two next looks and, in life, her look. ω is one number between 0 and 1, the same for everybody, and starts in the middle.

*Can training refuse it?* Yes. At ω = 0 no baton is ever made, and the lines are the carried ones. Nor is it stuck at zero: the baton grows in proportion to ω, so the score has an ordinary slope there wherever her turns foretell him at all.

---

## 3. What can be shown by hand

Take one thing of hers (on with chance c) and one of his (on with chance π). Their joint table has four entries, so two shares and *one* further number say everything. Two ways of writing that number are useful:

- **C** = P(both on) − cπ.
- **K** = C/(c(1 − c)): *his share if hers is on, less his share if it is not.* This is a tie of the kind 𝒢 already keeps, a condition and not a spread.

### 3.1 How the baton is passed

> **Claim 1.** *Let a look of hers fit "on" with weight l₁ and "off" with l₀. Then K does not change, and*
> **π⁺ − π = K·(c⁺ − c).**
> *The odds ratio e^θ is changed by nobody's look, neither hers nor his.*

*Proof.* With Z = c·l₁ + (1 − c)l₀, the new table is the old one with its rows multiplied by l₁/Z and l₀/Z. Its determinant is C, since P₁₁P₀₀ − P₁₀P₀₁ = C, and it becomes C·l₁l₀/Z². Also c⁺(1 − c⁺) = c(1 − c)l₁l₀/Z². The ratio K stays. π is the average of his two conditional shares, which her look leaves alone, so it moves by K times the move of c. The odds ratio P₁₁P₀₀/(P₁₀P₀₁) is unchanged by multiplying rows or columns. ∎

This holds for looks that read only her present place. In the window of the turn itself, the look also reads the path (arriving or staying). There it is exact only to first order in one window's chance of a turn.

*In words:* **looks never touch the baton. They only decide how far it is handed over.** Seeing slowly is then no loss. Whether her share climbs from 0 to 1 in one window or in four, he receives K times the climb.

### 3.2 How it is made, how it fades, how it lets go

> **Claim 2.** *(a) In one window her beginnings add to C the amount* ω·(1 − c)·π(1 − π)·(R₁ − R₀)Δt, *with R₁ and R₀ her speeds beside his "on" and "off". Endings and his own turns add their like. (b) Time alone multiplies C by (1 − t)(1 − t̄), where t and t̄ are the chances per window that each thing turns, on and off added. (c) |C| ≤ √(c(1 − c)π(1 − π)).*

*Proof.* (a) The entry "both on" gains (1 − c)πR₁Δt, and c gains (1 − c)R̄Δt with R̄ = πR₁ + (1 − π)R₀. The difference is (1 − c)π(R₁ − R̄)Δt, and R₁ − R̄ = (1 − π)(R₁ − R₀). The part 1 − ω has the same speed for both of his states and adds nothing. (b) Two independent two-state steps multiply the determinant by their own two determinants. (c) Cauchy and Schwarz. ∎

By (c), **C is zero as soon as either of the two is plain.** So it lets go by itself. What is left of θ is then idle, because a share that is sure cannot move. When a new doubt comes ("is she still smiling?"), "off" is filled by fresh turns, and these write the new tie.

By (b), what is held is a tie to where he is *now*. The row asked for "where he was then". That is not needed: if his upbeat turns into a smile meanwhile, line (1) moves the tie along to the smile. The past place matters only through the present one.

### 3.3 CCGB3's example

He is in an upbeat with π = 0.02. She begins at 0.56 per second beside an upbeat and at 0.02 otherwise. Her smile arrives at heights 1.17, 1.89, 2.33 and 2.59. His place is held still for the four windows, as CCGB3 did. ω = 1. Silence is counted in.

| after look | her smile, c | tie K | C | his upbeat, π | its odds, × | the bracket, × |
|---|---|---|---|---|---|---|
| 1 | 0.006 | 0.34 | 0.002 | 0.021 | 1.05 | 1.05 |
| 2 | 0.048 | 0.34 | 0.016 | 0.034 | 1.7 | 1.25 |
| 3 | 0.44 | 0.34 | **0.084** | 0.167 | 9.9 | 1.5 |
| 4 | 0.96 | 0.34 | 0.014 | **0.345** | **26** | **1.5** |

The baton grows, is at its largest while she is half believed, and is gone when she is plain. Claim 1 can be read off: 0.021 + 0.34·(0.957 − 0.006) = 0.35. ∎ *(Rough only in that her looks stand at their expected heights.)*

**Why the bracket fails is now one sentence:** it sets K to zero after every window, just before c climbs.

**Does merging spoil it?** I let 𝒢 merge "begun just now" and "begun three windows ago" into one mean height, as it does. That was the real worry, since the table does not know *when* she turned.

> **Claim 3.** *Start from her known to be off. As long as he stays where he is, and to first order in the chance of a turn, the ages of her possible smile have the same shares whatever he is in.* *Proof.* Each age has the weight R·Δt times a factor from her looks. R depends on him and cancels in the shares. ∎

So the age says nothing further about him and may be merged. The merged height is a little too low (2.21 for 2.33, then 2.50 for 2.59), and the factor without silence comes out as 26.2, the same as unmerged.

**If he does not hold still.** An upbeat of half a second has lost some 45 % of its share after 0.3 s. Then she becomes plain with him at about 0.20 for "upbeat" and 0.08 for "smiling", not 0.345. *(Rough.)* Nothing is lost there. He *has* gone on. But the news often comes when his own face already tells it.

### 3.4 In her life it is not there

> **Claim 4.** *With ω = 0 and θ = 0 at the start, θ stays 0, and lines (1) and (2) fall apart into the carried ones, letter for letter.*

*Proof.* If c = c∘·c•, then c(s̄|s) is c•(s̄), and Λ at ω = 0 is the carried average, which no longer depends on the other's true place. So f is a product of one factor for each person, p = p∘p•, and 𝒢 of a product is a product with θ = 0. Induction over windows. ∎

*Why ω = 0 there.* For *him*: her look is drawn from p∘, which used only her guess, so it says nothing about where he truly is. For *her*: he answers her looks, which she knows. His looks say nothing further about her, because c∘ is how she is and no guess. That second half is a condition we set (CCGB3), not a theorem.

So every carried proof about her stands. Only the tables that training writes are different.

### 3.5 What ω does, and why the turns are its place

CCGB1 mixes in each window: 1 − ω + ω·p(y|s)/p(y). With the baton that is no longer right. The same turn is judged over four windows, and it was either made by someone who saw or not. So the mixture belongs in the speed: *with chance ω this turn was made by someone who saw s̄, otherwise by someone who had our guess.* Speeds of two sources add, so this is again Bayes. Her own forecast does not change, since the average of Λ over c(s̄|s) is the carried average for any ω. ∎

> **Claim 5.** *After one plain turn of hers, his share is at most* (1 − ω)π + ω·πR₁/R̄, *so never above π + ω(1 − π).* *(Bayes with the mixed speeds.)* ∎

*Example.* ω = ½: the upbeat rises to 0.18 and not to 0.345, its odds 11 times.

---

## 4. The room that strikes both

**1. He is plainly at rest, and both laugh at a joke.** No doubt, so C = 0. Nothing changes, and L still buys "she brings his smile on". **The baton does not cure the room.** It cures only the order in which an answer was booked.

**2. He is faint, and she laughs.** This is CCGB3's quiet man: a smile of 0.3 widths, π = ½, speeds 2 and 0.02 per second.

| | his share after her laugh | nat | time his own face needs to undo it, at 0.045 nat per window |
|---|---|---|---|
| ω = 1 | 0.99 | 4.6 | 10 s |
| ω = ½ | 0.75 | 1.1 | 2.4 s |
| ω = 0 (carried) | 0.50 | 0 | – |

So the fear was right: with the baton the whole 4.6 nat arrives, where the bracket passed on only a part. For as long as he is wrongly taken to smile, his k is pushed down.

**3. Does ω hold that down?** *In size, yes.* By Claim 5 one turn can never do more than ω. *In kind, no.* Suppose a room strikes both and nobody answers anybody. Her laugh then truly foretells that he is smiling, so the score likes the tie and ω goes **up**. What pulls ω down is something else: faint cases in which her turn foretells him less than plain cases led the lines to expect. So:

> *ω measures how far what is true beside plain faces also holds beside faint ones.* It does not measure how much people see in each other, and a high ω proves no foreseeing.

This corrects CCGB1's reading of ω ("how much more people see in each other than the camera does"). A lively room would give the same number.

**4. The remaining wrong is about single men.** On average over people the tie is honest, since R₀ already contains all the times she laughed alone. It is wrong for a man who laughs at less than others do. His lift ℓ should learn that, late, and ω is one number for everyone. In her life none of this reaches her directly. It reaches her through what training wrote into the tables about size and answering.

**5. Silence.** While she does *not* begin, his smile loses ω·2 nat per second in this example, although one cause (she seldom answers) may explain all of it. Her lift takes some of that up once it is known. ω halves it, no more. CCGB1's objection stands, softened.

**While he simply sits there** with a pleasant face, his place is plain, C = 0, and nothing happens.

---

## 5. Training data and objective

**Data:** as carried. Seamless Interaction in 100 ms windows, looks not smoothed, both people in view, a session gone through in a row.

**Objective:** CCFB2's equation in CCFD2's chained form,

$$
\mathcal L=\mathbb E\Big[-\sum_j\ln p\big(y^\circ_j,y^\bullet_j\,\big|\,y^\circ_{<j},y^\bullet_{<j},\eta_E\big)\Big].
$$

By the chain rule this *is* "score one look, show it, score the other", in either order, with the same sum. So no lot is needed, and CCGB2's double counting (2 ln 9.5 for ln 9.5) cannot occur. A session's order is drawn by lot as before. Nothing else is rewarded.

- **What pays?** *(i)* His smile after an early beginning of hers. CCGB2 put the full cure at 0.14 + 0.04 nat for each. Because the baton arrives some 0.3 s late, about half of that is left: **0.1 nat for each early beginning**. At GB3's rates there are about two of these in four minutes, so 0.2 nat per recording. *(Rough, an upper figure, and only if one thing is an upbeat.)* For one learned number that would be plenty. *(ii)* Faint smiles beside a lively partner. I have no size for it, and part of it is the room.
- **In which order?** The things; then answers to plain smiles, which give R; then the baton works by itself, and ω settles. It needs neither strengths nor marks.
- **Who bids first?** Talk. But who is speaking is mostly plain, and where nothing is in doubt nothing is tied. So talk should take little of it.
- **What it takes from L.** Her ears and the baton read the same share c, so they learn of her turn at the same moment. The slowness of seeing therefore gives L no head start. What L still buys wrongly is what no thing of his foreshadows: words, and strikes.
- **Beyond a portrait and a slow graded state:** both can say "he often smiles" and "it is a merry evening". Neither can say that this turn of hers dates something in him.
- **A real absence, in one sentence:** ω and θ are zero in her life, so nothing here depends on it, and nothing here teaches how fast time then runs.
- **Removal (Principle 5).** *ω = 0 in training as well:* the entries of L by which a smile brings on the other's smile grow, most of all at short delays. In her life she then expects her own smile to be answered more often than it is.

## 6. Could it be smaller, or fit something that is there?

| Form | Why not |
|---|---|
| an existing **term** | None fits. Marks d belong to one person, and the ties in 𝒢 are within one person. The baton fits an existing **kind of number**: "what one would think of this if that were on" |
| GB3's bracket alone | sees one window of four: 1.5 of 26 |
| keep his shares of the last four windows and read backwards when she is plain | also about sixteen numbers, and it needs a given waiting time |
| one tie per thing of his to "she has turned at all" | eight for each direction, so sixteen again, and it no longer knows which of her things |
| a full table of her sixteen arrangements by his sixteen | up to 225 numbers. It adds only triples such as "she talks *and* smiles, so he …" |

**What stays dropped, by name.** Small moves tell about the other only within one window. Slow drifts of a face tell nothing (GB3's fourth open point). *How far along* her smile is, tied to *where he has got to*, is lost when he moves meanwhile (Claim 3's condition).

**A side gain, not claimed as a reason.** FI2 and FV3 lost "either both were struck or neither" after each window and thought that 1,250 shares were needed to keep it. For things, the baton keeps it. Should a common strike ever come in, the place for it exists.

| What no training result could show, because this forbids it | Kind |
|---|---|
| that some people see more in each other than others do | size: ω is one number |
| that talk is foreseen better than smiles | size: four ω would say it |
| that a room, not foreseeing, stands behind a tie | limit of the recordings |
| that a drift of a face tells something about the other | form, for shortness |

---

## 7. How it differs

- **From the carried operation:** the same law, less forgotten between windows. It is what the carried lines would have been without a simplification that nobody had decided on.
- **From GB3:** memory in place of a bracket; no ĉ, no order, no scoring rule of its own; ω on turns. GB3's claims about foreseeing stand. Its cure now reaches its own table, up to the delay of §3.3.
- **State-space models.** A coupled hidden Markov model with its full joint table contains all this. Boyen and Koller's filter updates exactly for one step and then drops weak ties between parts. Keeping a few pair ties is the natural middle. *So the kind is known.* What I found said by nobody is the reading for two people: that dropping the tie turns foreseeing into leading. Two short searches are weak evidence.
- **Attention** over both faces can make the same forecast. It has no place where "she saw it" stands apart from "she caused it", so nothing can be set to zero when her own look takes the place of a recorded one.
- **Memory networks:** nothing is looked up.

## 8. Verdict

**The price is lower than expected, so I would take it in, in place of GB3's reserve.** One learned number, eight running ones per person, six assignments as before. It makes three things unnecessary: the bracket, the lot between the two looks, and the rule "her own act is not news about him" (it follows from ω = 0, which follows from line (3)).

*The strongest case against:* line (2) now speaks of one table over two people, which is harder to read than two lines side by side, for a cure that may find no illness. Whoever prefers to wait loses nothing in *her* and should say this much:

| The lines say or suggest | If the baton stays out | If it comes in |
|---|---|---|
| "he smiles because she smiled" | too strong by an unknown amount, up to nine times in the worst case | cleaned where some thing of his foreshadows it; not for words or shared jokes |
| "she follows him" | not affected in the same way (CCGB2: credited rightly within each window) | the same |
| "whoever moves first is taken for the leader" | true | *true if what they foresaw it from never shows, or if both were struck* |
| ω, if learned | – | *how far faint cases follow plain ones,* never "how well people read each other" |

**In plain words.** *In a relay the stick is in both hands only for a moment. Our lines used to open the hand after every tenth of a second, and she needs four of those before anyone sees that she has started. Now the hand stays closed until it is clear whether she runs. Then it is empty by itself. What is passed on is one sentence: if she has really started, he had probably started too. It does not say why. It may be that she saw him, or that both heard the shot.*

**Open**
1. Whether an upbeat gets one of four seats. Without one, only faint smiles are left, and I cannot say whether the tie then helps more than the room misleads.
2. Whether one ω is enough for talk and smiles together.
3. How far the repeated silence of a quiet pair bends the picture of faint faces before her lift is known.
4. Whether sixteen ties kept while both faces stay in doubt for long (two very quiet people) feed each other's errors. For the exact table this cannot happen; for 𝒢's version I have no proof.

## Sources and what was read

**In full:** the common instructions, the GC brief, problem-core-operation.md, Report 179, GB3, FI2, FV3. **In part:** brief.md (to the list of what each candidate file contains); CCGB1, CCGB2 and CCGB3 (their parts on GB3, on foreseeing, the verdicts and carried forms); CCFB2 §1.3; CCFD2 §2.0; seamless-interaction.md (search hits). **By word search only:** earlier rounds for ties between two people; a like form may exist there under other words. **Not read:** GB1, GB2 and GB4 except through critics, FH1 beyond single lines, the other files of this round.

**On the web:** two searches, seen only as summaries; no paper was opened. [Murphy and Weiss on the factored frontier](https://arxiv.org/pdf/1301.2296.pdf); [Boyen and Koller 1999](https://cdn.aaai.org/AAAI/1999/AAAI99-046.pdf). The second search, on a partner's reaction as evidence of the other's hidden state, found coupled hidden models of pairs and nothing on foreseeing taken for leading. **From memory:** that the least committed table with given margins and pair chances has the form in §1.

**Exact under their stated conditions:** Claims 1, 2, 4 and 5, and that ω leaves her own forecast unchanged. **First order in one window:** Claim 3, and Claim 1 in the window of the turn. **Redone:** CCGB3's 26 and 1.5 with its four factors, 4.6 nat, 10 s. **Rough:** all pay, the 0.20 and 0.08. **Assumed:** every rate, π and ω in the examples. **Taken over unchecked:** the 1,958, CCGB2's 0.14 and 0.04.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
