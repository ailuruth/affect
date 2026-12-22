# CCFM2: trainability in principle, round FM

Critic CCFM2, 2026-12-22. Algebra is by hand. Numbers marked *example* illustrate a formula. "Rough" means an estimate to leading order.

## The answer in short

1. **No design replaces the whole operation. FM1 replaces a part of it, for both people:** the lasting numbers, the face, the day and the drift inside D. This fits the present line (2), because the step in z is already FM1's update with every lifetime set to "for ever" (§4b).
2. **So the mixture is one operation.** I write it with three equations and six assignments. It loses the file rule, the separate evidence, the limit ρ\* on faces, and about 350 learned numbers.
3. **Recordings hardly care whether a mood is a place or an amount.** A place wins only when a single stay is very plain, roughly 100 units of evidence. Today moods become places because ρ\* forbids the alternative. That is form, and we should call it form.
4. **If the amounts may last for minutes, moods will go there and silent places will never open.** The ladder of lifetimes should therefore stop at about ten seconds and start again at "today". The full ladder is the bolder version.
5. **FM1's "no gap" does not hold as claimed.** The present operation has no such gap, and FM1 has a small one. One change closes it.
6. **FM5's proofs are right.** The honest reason to keep places in her is the order of cause: first the state, then the face.

---

## 1. Count

*Rule.* Column A counts as the brief does: whatever is formed anew in each window and named in the lines, with evidence going along with its number. Column B also counts quantities that are only named in the text (such as n_s, a_s, u, v, k_s, m).

| | Equations | A | B | Running state per person | Learned numbers | Against the present |
|---|---|---|---|---|---|---|
| Present | 3 | 7 | 10 | 512 shares; 53 numbers about him, with evidence | about 2,560 | – |
| FM1 | 3 | **6** | 7 | 144 amounts, 10,440 spreads | 2,340 | **shorter**, larger state |
| FM2 | 3 | 7 | 7 | 495 shares; 48 numbers, with evidence | 2,230 | line (1) shorter |
| FM3 | 3 | 7 (6 and the file) | 8 | 512 shares; 55 numbers | 3,030 | fewer kinds of thing, more numbers |
| FM4 | 3 | 7 | 9 | 2,081 shares; 55 numbers | 2,560 | line (1) longer |
| FM5 | 3 | 7 | 7 | 512 graded numbers, F and M | 163,914 | shorter in ideas, 64 times the numbers |
| FM6 | 3 | 7, or 8 with the cut | 9 | a list of 512 arrangements of four moments; his numbers | 3,100, plus two borrowed models | about equal |

I added up all six totals again, and they are right.

---

## 2. The designs

### 2.0 Two tools

**Tool 1: when does training prefer a place to an amount?** Something is on or off. It shifts the look by δ scatter widths and turns with chance q per independent look. Let x = δ²/q, the evidence that one stay gathers.

- *An amount with the same lifetime* follows it with a steady doubt P ≈ √(qδ²). This costs about P/2 per look, which is **½√x per turn**. (A bell-shaped forecast is scored by second moments only, so the on-off shape does not matter here.)
- *A place* pays for each turn ln(1/q) + 1, less ln w for the blurred moment, with w ≈ 2/δ² (CCFL2). That is **ln(x/2) + 1 per turn**.

| x | amount pays | place pays | cheaper |
|---|---|---|---|
| 33 | 2.9 | 3.8 | amount |
| 100 | 5.0 | 4.9 | equal |
| 277 (FM1's pose: 2.9 widths, 33 looks) | 8.3 | 5.9 | place, by 2.4 nat per turn |

∎ (Rough.) **A place is worth having from x ≈ 100 on.** FM1's own example of a mood (M = 100, Δ = 1) stands exactly on this line. This puts a number on FM1's "plain by itself".

**Tool 2: what does "both" earn?** Let a look work only when A and B are both held, with shares p_A and p_B. Split AB into its mean, its two single parts and the rest. The rest is (A − p_A)(B − p_B). Its share of the whole is p_A(1−p_A)p_B(1−p_B)/(p_A p_B), so

> **a form without "both" loses the share (1 − p_A)(1 − p_B) of what the condition earns.** ∎

At even odds that is a quarter. For two rare things (0.2 each) it is 64 %. This holds where A and B are known. Where they must be inferred, everything is smaller (CCFE2).

### FM1: one question instead of four homes

**Strongest form.** Everything that lasts is an amount with a lifetime, and one guess is kept over all of them. A look is shared out by how much each lifetime could have moved. Face, day and wandering need no border.

**What pays, and when.** The best order in the round. A spread has a slope at zero as soon as looks go together over that time, so no part has to open first. A condition on an amount that *shows* is paid by the square, early.

**Objections**
1. *It has the gap that it claims to close.* In recordings the guess passes through 𝒢, which melts several kinds into one bell. Her own amounts are drawn from K and never melted. Training fits K so that the melted forecast is right, and she lives by the unmelted one. *Repair:* do not draw her amounts. Draw her look from the forecast and let her hear it (§4b). The gap is then zero, whatever 𝒢 loses.
2. *One of its two escapes is untaught.* "What fills a session" can now be a **gate**, since it multiplies looks that vary. As a **push** it cannot be learned. The partner's day is constant in a session, and so is the seated person's own level, which is taken from the same session and absorbs the push. The weight of *today* in κ therefore stays near its birth value. *Repair:* say so, and count his looks from the face he came in with, as now.
3. *The sudden kinds have a cheaper rival at birth,* one wide calm scatter. *Repair:* start one kind as "let go" and one as "throw in". This is a start and not a rule.
4. *No "both", for a whole life.* Given the readings and the kinds, her amounts at any later time are affine in her amounts now. Waiting does not help. *Repair:* keep places beside the amounts.

**Makes unnecessary:** b, h, the file rule, ρ\*, κ, and the drift in D. **Ruling: RIVAL FOR A PART** (the numbers about a person, and D's drift). Alone, a rival for him only.

### FM2: load and giving way

**Strongest form.** How long something stays follows from how many carry it. One curve can say wandering, holding and near-regular stays.

**What pays.** The curve has a slope from the flat start, because amounts show. That is good.

**Objections**
1. *Training will use it as sliders.* Four places with eight steps are ideal for gaze and tilted heads. Two of them in mid-range empty the store. *Repair:* give wandering to graded amounts. Then the rising half of the curve has no work, and the falling half is nearly a half with one speed (its own §3.5).
2. *The long times are taught by rare ends only.* One step in the exponent multiplies the stay by sixty, and the moves inside, which could teach it, are worth 0.003 nat per window. *Repair:* read long stays from the ends and make no claim from the curve.
3. *Its own pay,* half a nat per regular stay, is unknown in people. *Repair:* none by hand.

**Makes unnecessary:** n, ν, m, for this form only. **Ruling: EXPLANATION.** As one group of like halves it would be an addition.

### FM3: a blend as a whole

**Strongest form.** One vector per arrangement says how it looks, what draws it and how firmly it stays. A condition is exactly a departure from the sum.

**What pays.** *A real advantage in training:* the pair character has a first use on the face, paid by the square. Conditions in the present form must wait for theirs.

**Objections**
1. *The mutual law costs something, and training would buy its way out.* Let q change p's pull by a, while p does not change q's. The information about a log speed is the number of turns, f_p and f_q, while such looks last. The best shared value is a·f_p/(f_p + f_q), and the loss is

   > **½a²·f_p f_q/(f_p + f_q) nat.** ∎

   With a = 1.2 and one such turn of each per recording this is 0.36 nat. Over 43,000 recordings that is some 15,000 nat, and the repair costs 108 numbers. For a slow q (0.1 turns) it is at most 0.07. *Repair:* n in the call, as FM3 says. Then its main saving is gone.
2. *Conditions bought as looks.* The early pay of k^{pq} is for the face, and the condition comes along unpaid. *Repair:* a silent block of directions kept out of P. This is form.
3. *Firmness is mixed in.* k^{pq}·Hk^{pq} changes how long a pair stays whenever a condition grows. *Repair:* let H not read that block.
4. *It does not touch the weak place,* as it says itself.

**Makes unnecessary:** ℓ, L, n, ν, μ, m. **Ruling: RIVAL FOR A PART** (line (1) and a_s), weaker once repaired. Its test "can deaf and firm be told apart?" should be kept.

### FM4: open spans

**Strongest form.** What closes may take along what opened in it. A person is the outermost thing through which looks come and go.

**What pays.** χ has a slope from birth, without anything hidden. Its 72 numbers need only 0.0017 nat per recording (72/43,000).

**Objections**
1. *The best-paid use is a different one.* Two halves that cut one pose (rest, half, full) always end together. *Example:* CCFL2's third cut earns 6 nat at eight turns. Each of the four endings now saves about 0.9·ln(0.9·300/18) − 0.2 ≈ 2.2 nat, so it earns about 15. **Ending together helps poses to win halves from moods.** *Repair:* take it only once graded amounts carry the grades of a pose.
2. *Order is paid thinly.* At most 0.69 nat per closing, or through m, which is near one at birth. This does not justify four times the shares. *Repair:* its own shorter form.
3. *Going along needs a sharp moment.* At a blur of six windows 2.7 becomes 1.1. *Repair:* claim it for speech and gaze only.

**Makes unnecessary:** the *off* sides and the quiet channels. **Ruling: ADDITION** (the shorter form). The list itself is a rival for line (1) that I would not carry on.

### FM5: the strongest graded state

**Strongest form.** 512 numbers with learned speeds and aims, moved by news and by products. It says everything we say about what she shows.

**What pays.** Every number can be read from the start, so nothing has to be inferred before it helps. No other design trains so easily.

**Objections**
1. *Slow numbers learn 1,300 people by heart.* 3.8 nat per recording (163,914/43,000) is plenty for motion. It is no measure for what says how people differ. *Repair:* tie the slow numbers together, with one spread per direction and lifetime. That is FM1.
2. *What happens when he is lost is never asked,* and a home camera will lose him. *Repair:* the averaging rule must stand in the form, as it does in a table and in FM1's guess.
3. *She finds out by accident who she is* (§3.7, right). *Repair:* her slow numbers stand still. A shared 512 cannot do this cleanly, since nobody knows which are slow. A ladder can.

**Makes unnecessary:** nearly everything. **Ruling: RIVAL** in form. I would not carry it on alone; it stays the yardstick. *Every later claim of the kind "only places can" must be checked against it.*

### FM6: the reason why people turn

**Strongest form.** To turn is to give a seat to a moment. The place is then the reason, or it is known that there was none.

**What pays.** Taking a seat is paid at first order, because the content is measured. That is good.

**Objections**
1. *The cut throws away what hindsight needs.* Every window offers each arrangement four new ones, with a small share (rate × 0.1 s: 0.0002 to 0.02). Looks need one to three seconds to tell. By then up to 120 candidates per arrangement have come, so 512 places hold the recent past of about four arrangements. **What is cut is never paid and gets no gradient.** *Repair:* one seat, not four, and one candidate per phrase. The second is a further rule.
2. *Meaning stands at break-even* by its own figures: 384 numbers against 330 to 1,100 nat in all. *Repair:* voice first, words only if voice earns.
3. *A is paid by about 1.5 nat for each ending, for plain moods only.* By tool 1 few moods are that plain. *Repair:* none now.

**Makes unnecessary:** the nine halves with ℓ, L, n, ν, μ, m. **Ruling: RIVAL FOR A PART,** not now. Its shorter form is an **ADDITION** (§4g).

### Beside the present operation

| | What lasts | What is in doubt | How he reaches her | Ruling |
|---|---|---|---|---|
| **FM1** | better: one rule | better for face, day and wandering; worse for either-or | equal; no "both" | rival for a part |
| **FM2** | another account, same effect outside | equal | weaker | explanation |
| **FM3** | equal | equal | more room, but mutual | rival for a part |
| **FM4** | adds "ends with" | adds order | equal | addition |
| **FM5** | better | **worse** | equal | rival, as yardstick |
| **FM6** | "until something replaces it" | about what, but cut | richer, seldom paid | rival for a part, later |

---

## 3. Most promising and boldest

**Most promising: FM1.** It is the only design that settles most of the named weak place, its first abilities are paid from the first step, and it joins the present lines without a seam.

**Boldest: FM6.** A state that is *about something* is the largest new thing in the round. On present evidence it would be used too seldom to be learned. FM5 is the most useful, because it corrects what we may claim.

---

## 4. Where the six meet

### (a) FM5's claims

**The proofs are right.**
- *In recordings the present operation is a graded state.* Yes. Lines (1) and (2) are a fixed rule from numbers and looks to numbers.
- *Nobody who watches can tell.* Yes. It needs two conditions, and both hold: her starting place is drawn from c∘'s starting shares, and her rates read only her place and things already shown.
- *A place adds E[c(1−c)].* Yes. I rechecked the bracket and the row d = 0.5 (32 to 49 %). This term is unpaid.

*One addition.* The words "the same look does something else a minute later" pay for products and not for places. I accept this correction to our files.

**The honest reason to keep places in her.** Principle 4 asks for *one state* behind words and face. A graded state meets that too, so it does not need places. The Goal says that expressions *must come from an internal state*. In a graded she, a turn begins as a draw in the face and becomes a state when she hears it. With a place, the state turns first and the face follows. **That is a choice of design in the spirit of the Goal, and not a finding.** The second good reason is honesty when looks are lost, but a table about *him* gives that, and so does FM1's guess.

### (b) Graded amounts and a table: one operation or two?

**One.** The reason is an identity. Let the guess about a person's numbers u be a bell N(z̃, S), and let the look have any law given u. Then p = ∫N(u; z̃, S)·D(y|u)du, and ∇_{z̃} p = S⁻¹∫(u − z̃)·N·D du. Therefore

> **the new mean = z̃ + S·∇_{z̃} ln p, exactly.** ∎

This also holds when p sums over the 512 arrangements. *The present step z ← z + (1/h)∇ln p is this line, with 1/h in place of S and every lifetime endless.* Giving the numbers lifetimes adds one factor λ and no device:

$$
\textbf{(1)}\quad \Lambda^r[s,\hat p s]=e^{\,\ell_{p s_p}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{p s_p}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\frac{1}{p^r}\;c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r},\qquad z^r\leftarrow\lambda^{\sigma}\odot z^r+S^r\,\nabla_{z^r}\ln p^r
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

- **z** holds 16 directions, each at a few quick lifetimes, *today* and *this person*. It also holds loudness l, restlessness and g. **S** is its spread, the same thing as the evidence today.
- **D_s** is one kind of small move around the centre C·(sum of z over lifetimes) + P(l ⊙ a_s), averaged over the spread S. The drift is gone from D, because the quick lifetimes *are* the drift.
- *Loudness fits exactly.* Given s, the centre is linear in l. This repairs FM1's quiet man for everything held in places. For g the step is the slope at the mean, as now.

**No gap, by proof.** She draws only her place and her look. z∘ and S∘ are computed from what was shown. So, given what was shown, her place has exactly the chances c∘, and her look has exactly the law p∘ that was scored. This holds although the bell is an approximation, since the approximation is made in the same way in both cases. ∎ In her seat *today* and *this person* stand still, as now. So she does not find out by accident who she is.

**Which homes disappear.** Face, day and wandering become one line. *Mood* does so only if the ladder has rungs of minutes:

| | **Version P: the ladder has a gap** | **Version Q: the full ladder** |
|---|---|---|
| Lifetimes | 0.2 to about 10 s, then today, then person | 0.2 s to 200 s, today, person |
| Moods live in | places, as now | amounts |
| Table | nine halves | about six |
| He changes her | through line (1), unchanged | also by a push on amounts, one more assignment |
| Homes left | two: how someone is, and what they hold | one, plus sudden things |

**What training does with each.** *With Q* the amounts are paid first and take every level that shows, moods included (tool 1). Silent places had their first use on the face. That use is now taken, and what is left is paid by the fourth power. **They would not open.** FM5's wish, "a small table for what may stay silent", is therefore not something training will fill. Then her moods are graded, and E[c(1−c)] is gone just where it was wanted.
*With P* a mood still has a first use that is paid by the square, and the bids of wandering nearly vanish. If a direction truly wanders with a lifetime of 20 s and the longest rung is 10 s, the loss is ½ln(1.0025)·2,400 = **3 nat** per recording. At 60 s it is **25**. At ρ\* = 0.8 a direction that falls to a tenth in only 4.5 s already costs 249. ∎ *(Formula of FL6 and CCFL3, with 0.995 and 0.9983 against 0.99.)*

**What goes (P):** b as a thing of its own, h, the file rule with its cap 1/a², κ and the 900 numbers of D's drift, and ρ\* for faces. P/(P + a²) follows from line (2), as FM1 shows. *What must stay:* ρ\* for the **kinds** of small move. If T were free, a kind could hold a pose for minutes, outside the table.

**What it loses**
- "A look that lasts has something behind it" now begins at ten seconds and not at one. Where the ladder ends is our choice, as ρ\* was.
- "Either his face or this mood" is not kept as two possibilities, because z is shared by all arrangements. The present operation has the same loss.
- *The border between mood and today stays a race.* The place gathers at most (ln 2 − ½)δ²/a² = 0.19·δ²/a². From a starting share of 0.2 it wins when δ > 2.7a. ∎ This is FL6's 0.54 at a = 0.2. New is that a is *learned* as a spread, for each direction.
- A mood now earns less, because a ten-second rung follows part of it. How much less I have not worked out. **This is the main open point.**
- The running state grows by about 360 spreads if directions are kept apart.

**Who gets which?** *Both people the same.* If he were graded and she placed, there would be two laws, and each would be taught by half the data. The lot would decide which of the two describes the same recorded person, and by (a) no score could say which is right. Nothing pays for the difference.

### (c) FM1's claim 1 and its price

*Right as stated* ("apart from 𝒢"), but the conclusion is wrong. The present operation has no gap either, by the same argument (FG3 §3.1), and in FM1 𝒢 opens one. *The price for him:* by tool 2, a quarter to two thirds of what a condition on two things earns. For forecasting him that is acceptable. Since her law is learned from people like him, it would be lost in her too, and that is not acceptable. The mixture keeps "both" for place with place.

### (d) FM4

Ending together is worth having in principle, and the shorter form is the better buy. It does break the rule of one turn per window, but that rule is size and not a principle. Line (1) gets a second kind of entry and one more product, so its short form is lost. As training would first use it for poses, I would take it only after the amounts. **Reserve.**

### (e) FM3

That *all* conditions are mutual is a law of the softmax. I know no reason to believe it of people. It costs up to ½a²·f_p f_q/(f_p + f_q): much between quick things, little between slow and quick. The line is shorter in kinds of symbols and longer by about 470 numbers. With n restored it is no longer shorter.

### (f) FM2's curve

Not now. Once amounts carry the wandering, what remains is stays that are more regular than chance, at half a nat each if people have them.

### (g) FM6

*A heard reason* is something in voice or words that makes a turn likelier in that window and not in others. On the project's own numbers about one turn in six has one (rough, from laughter).

*Is hearing an answer to why she turns without a reason?* **In part.** It gives reasons to those turns that have one. It leaves about five in six to ℓ, and that is honest.

*With voice measurements only,* and if the operator allows it: ξ gets the five voice numbers of the other person, 5·8 = 40 further numbers in Q. No line changes. **The largest effect is one that FM6 does not name.** If D may also read that a person is *speaking* and how loudly, speaking no longer bids for a half, and it is among the first bidders in every count so far. That costs about 16 numbers. *One caution:* give D only voicing and loudness. With the whole voice, laughter would be explained by its sound, and her smile would come from her voice and not from her state.

Words are not worth their numbers yet. The switch is the operator's.

### (h) Which laws are really escaped?

| Law | FM1 | FM2 | FM3 | FM4 | FM5 | FM6 | Version P |
|---|---|---|---|---|---|---|---|
| Two men taken for the same move her the same | no | no | no | no | **yes**, hardly paid | no | no |
| What fills a session is no condition | **as a gate, yes**; as a push untaught | no | no | no | partly | no | no; Q as FM1 |
| No turning together for one unseen reason | no | no | no | no | no | no | no |
| A mood taken for his face stops reaching her | **allowed**, but the weight of *today* is untaught | no | no | no | allowed, equally untaught | partly, through words | within the first evening no, as now |

### (i) Should something replace the present operation?

**Not wholly, and not for him alone.** One part should be replaced for both: z, b, h, the file rule and D's drift, by amounts with lifetimes (version P). Line (1) and line (3) stay. If the other critics find that the ten-second rung leaves moods too little pay, the answer is "none", and the present operation stands.

---

## 5. The operations I would carry on

### P: places, and amounts with lifetimes

The three lines of §4b. **Six assignments:** Λ, c, p, z with its spread S, her place, her look. (Seven if S counts apart.) Recordings use the first four. Nothing is added between meetings: *today* starts afresh with its spread a², *this person* stays.

**Marks.** *Heard:* a = 1. *Lost while together,* or not measured: a = 0 and ξ = 0, so the look moves nobody. Quick amounts fade, slow ones stay, and S grows. *Absent:* the same, her table does not hear her acts, and σ is untrained (`own.time`). *A real absence, in one sentence:* who he is waits, her places run on, and nothing here teaches how fast.

**Learned** (*example sizes:* 16 directions, four quick lifetimes, nine halves)

| | |
|---|---|
| ℓ, L, Q, n and ν | 18 + 252 + 256 + 234 |
| μ, m, P | 72 + 72 + 240 |
| kinds of small move, T | 328 + 56 |
| C; scatter of a look | 480 + 30 |
| spreads of the quick amounts, of days, of people; ordinary face | 64 + 16 + 16 + 16 |
| starts and spreads of loudness, restlessness and g | 49 |
| starting shares | 9 |
| **all** | **about 2,210** (present: 2,560) |

**State per person:** 512 shares, 119 amounts, about 360 spreads.

**Data and objective:** as in the brief (CCFB2's equation in CCFD2's chained form, both in view, one by lot in her seat). Nothing is rewarded.

**Order of pay:** (1) spreads and C, from the first window; (2) kinds; (3) halves for plain poses, then for moods that show; (4) L, by the square; (5) n and ν, first on halves that show. *What training would rather do:* give halves to speaking and gaze. Wandering no longer bids.

**Beyond a portrait and a slow graded state** it pays for one thing: the same look does something else a minute later, because of what is held. A graded state with products could earn the same (FM5).

**No result could show** that a level which wanders for minutes is *only* wandering (form: the gap); that a small move lasts by itself (form: ρ\* for kinds); that things in a face swing in a rhythm (form); and what the present operation already forbids.

### Q: the full ladder, as the bolder one

The same lines with two changes. Let x^r_{s s̄} = (1 + ϱz^r) ⊙ n_s ⊙ ν_s̄ ⊙ [Q⊤ξ^{r̄}, 1] be what gets through:

$$
\textbf{(1)}\ \ \Lambda^r[s,\hat p s]=e^{\,\ell_{ps_p}}\sum_{\bar s}c^{\bar r}(\bar s)\,e^{\,L_{ps_p}\cdot x^r_{s\bar s}}\qquad
\textbf{(2)}\ \ c^r\ \text{as in P},\quad z^r\leftarrow\lambda^{\sigma}\odot z^r+\sigma\,O\langle x^r\rangle+S^r\nabla_{z^r}\ln p^r\qquad \textbf{(3)}\ \text{as in P}
$$

⟨·⟩ is the average over both tables. **Seven assignments:** x, Λ, c, p, z with S, her place, her look. With six halves and nine lifetimes it has about **2,710** learned numbers. State: 64 shares, 144 amounts and 9 further numbers, some 730 spreads if directions are kept apart.

*What it gains:* moods, days and faces in one question; conditions on visible levels, paid by the square from early on; "what fills a session" as a gate. *What it loses:* silent moods (§4b). Also, a silent place of hers does not decide what a look does to her amounts, because the average is taken over how she *appears*. If it read her own place, the gap of §2 would come back.

*Main doubt about both:* whether moods should be places at all. Below x ≈ 100 no recording will say, so we decide it by form, and should say that we do.

---

## 6. Ideas for round FN

**Six designers**
1. **P, worked through.** How much does a mood still earn beside a rung of ten seconds? Where should the ladder end, and can its end be *learned* without moods sliding into it?
2. **Q, worked through.** Moods as amounts. What of her is then true before it shows? Can a silent place gate a push without opening the gap?
3. **The border at x ≈ 100.** Find the exact cost of following an on-off thing with an amount that may also *let go* (FM1's kinds). Does the place still win anywhere?
4. **What speaks for itself.** Voicing as a *known* cause of how a face moves. What may a known cause explain, and what must be left to the state?
5. **What ends together, when grades are amounts.** With poses' grades out of the table, is anything left for FM4's 72 numbers?
6. **One held thing that is a moment.** FM6 with a single seat beside P's table. What is the smallest honest guess about *what someone is still with*, if nothing may be cut away?

**Two designers and one critic**
- *Designer A:* idea 1, with 3 inside it.
- *Designer B:* idea 2.
- *The critic* asks of every sentence about her: **would FM5 say it as well, and if so, what is our reason for the form?**

Needs wait for the operator's answer.

---

## 7. What I read and did not read

**In full:** the common instructions, the FM brief, brief.md, problem-core-operation.md, Report 163, all six designs, FL6, sections 4 to 6 of the three critiques of round FL. **In part:** Report 162 and the start of 161; CCFL2 §2.0; CCFB2 §1.3; CCFD2 §2.0; CCFE2 §2.0; CCFG2 §2.0; CCFK2 §2.0. **Not read:** FL1 to FL5, FK1, FG3 itself (I use its result as FM2 and FM5 report it, with my own argument in §4a), seamless-interaction.md, and all other earlier files. I did not search the web, so nothing here says whether the two tools, the identity or the mixture are known. The identity of §4b is simple enough that I expect it to be.

**Checked by hand:** all learned totals; FM1's 63 % and 32 %, its ¼δ⁴ and its Claim 1; FM2's 596 s in part, 0.40 and 495; FM3's Claim 3; FM4's 2.7 and 1.0; FM5's §§3.3 and 3.4 with one row of its table; FM6's q ≈ 0.17 and one entry of its table.

**Not checked:** FM2's Claim 1 beyond reading it, FM3's Claim 4, FM4's Claim 2, FM5's §3.7, FM6's forgetting, all sources on the web.

**Rough:** tool 1 near its border (it assumes small doubt per look, and long stays); the 2.2 nat per ending in FM4; the "four arrangements" in FM6. Taken over: 43,000 recordings, CCFL2's prices, the 249 nat.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
