# FN1: the rival on one page

Designer FN1, round FN, 2026-12-22. Starts from P (CCFM2), M (CCFM1), J (CCFM3) and FL6. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The result in short**
- P, M and J are *one* operation. They differ mainly in **what the guess is allowed to forget**. A fourth choice lies between P and M. It keeps nearly all of M's either-or with about 3,200 running numbers instead of 17,000 (§3.1).
- The shortest honest form I found has three equations and six assignments. Nothing is left of z, and nothing special happens between meetings.
- **It is shorter in rules, not in numbers:** about 3,000 learned numbers against the present 2,560. P's advantage in numbers came from an omission (§2).
- **Its danger:** if training leaves the places idle, she holds nothing before her face shows it. The form cannot prevent this.

## 1. The operation, on one page

Two people face each other. Ten times a second the operation asks of each: *how are they now, and how will they look next?* It does the same for both. **∘** is she, **•** is he, r is either of them and r̄ the one opposite.

**What fades is an amount. What turns is a place.** A person is described by both:

- **s, the places.** Six things, each on or off, and one small move out of eight (a blink, a mouth shape, or none). Nobody names them; training decides what they are.
- **u, the amounts.** How far the face stands from an ordinary face, in thirty directions. Each direction is split by *how long it lasts*: 0.2 s, 0.6 s, 2 s, 12 s, 70 s, *today*, and *this person*. Two further kinds of amount exist only as *today* and *this person*: how loudly someone shows (eight), and how strongly they are moved (fourteen).

From outside, neither can be seen. There is only a guess **c(s, u)** over both together.

$$
\textbf{(1)}\quad \Lambda^r_u[s,s']=\sum_{\bar s}c^{\bar r}(\bar s)\,e^{\,\ell_{ss'}+L_{ss'}\cdot e^r_{\bar s}},\qquad e^r_{\bar s}=(1+\varrho u)\odot n_s\odot\tanh\!\big(Q\,[\,b^{\bar r}m^{\bar r}_{\bar s},\;b^{\bar r}\bar s,\;1\,]\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathcal G\Big[\frac1{p^r}\,D(y^r\,|\,s,u)^{a^r}\Big(e^{\Delta t\Lambda^r_u}\ast\mathcal N\big(\lambda\odot u+O\langle e^r\rangle,\;(1-\lambda^2)\odot w^2\big)\Big)^{\sigma}c^r\Big]
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\langle\Lambda^\circ\rangle},\qquad y^\circ\sim\langle D(\cdot\,|\,s^\circ,u)\rangle
$$

**Line (1): what reaches this person, and what turns?** There are fourteen channels. Each asks *one question about the other person* (Q: how do they look, over which lifetime, what are they taken to hold?). The answer lies between −1 and 1. Two things about this person decide how much of it gets through: what they hold (n, between 0 and 1) and how they are (1 + ϱu). The result is **e**, what is heard. L says how much each turn listens to each channel, and ℓ is its ordinary speed. s′ differs from s in one part. The average over what the other may hold is taken last.

**Line (2): how are they now?** First let time pass. Places turn. Amounts fade by λ, each at its own lifetime, are pushed a little by what was heard (O), and wander by an ordinary amount w. Then weigh every possibility by how well it foretold the look y that came. **p**, the average of those weights, is the forecast of that look and *the only thing training scores*. **𝒢** says what is kept (§3.1).

**Line (3): she lives.** Her own places turn at her own speeds, and her look is drawn from her forecast at those places. ⟨·⟩ is the average over what is still open. She hears her own look like any other.

**D** is a bell around *ordinary face + sum of the amounts + looks of what is on, each as loud as this person shows it and as the others let it through + the small move*. What is off shows nothing.

**What the guess keeps.** A share for each arrangement of places. One mean and one spread for the amounts. And for each of the six things *one tie to each amount*: "if this thing is on, that amount is probably so much lower." So m_s = m + Σ_{p on} d^p.

**Three marks.** *Heard:* a = b = σ = 1. *Lost while together,* or not measured: a = 0, b = 1. Quick amounts fade from the guess, lasting ones stay, and doubt grows. How she last took him to be goes on reaching her. *Absent:* a = b = 0 for both, so neither moves the other, and σ is untrained (`own.time`).

**What living may change:** the guess and her places. Her own *today* and *this person* stand still, and O does not reach these two lifetimes in anyone.

*That is all of it.*

## 2. The honest count

**Assignments: six.** e, Λ, c, p, her place, her look. Recordings use the first four. Whoever counts the three parts of the guess and its step separately gets nine. By the same strict rule P has eight (Λ, c, p, mean, spread, step, place, look).

**Two omissions in P,** which I had to repair before comparing:
1. *S has no rule.* P's line (2) says how z moves and never how its spread does. In mine the spread is part of the guess.
2. *Fourteen of thirty directions lose their last look.* P has sixteen directions and no drift. CCFM1 showed this against FM1 (0.14 to 0.51 nat per window), and it holds for P and J as well. Thirty directions add 420 numbers for C, 84 spreads and 14 for the ordinary face. **P then has about 2,730 and not 2,210.** The same repair brings J from 2,718 to about 3,890, since its ears also read each direction.

**Learned** (*example sizes*)

| | |
|---|---|
| C, the thirty directions; ordinary face; scatter along them | 900 + 30 + 30 |
| w: how much of each direction lasts how long (30 · 7) | 210 |
| w for loudness and for how strongly moved | 16 + 28 |
| looks of seven small moves; their ordinary order | 210 + 56 |
| P (240), looks of the six things in it (48), how each muffles the others (48) | 336 |
| ordinary speeds of the six things | 12 |
| L: 12 turns and 8 small moves, 14 channels | 280 |
| n: 6 things, 14 channels, the larger of each two being one | 84 |
| Q: 14 · (8 ways of looking + 7 lifetimes + 6 things + 7 moves + 1) | 406 |
| ϱ: 14 · (8 + 7) | 210 |
| O: 14 · (8 + 5) | 182 |
| starting shares | 13 |
| **all** | **about 3,000** |

Q, ϱ and O see and move faces only along the eight ways P in which held things show. *She hears in his face what her own can hold.* This leans on Principle 3 and saves 924 numbers. It is form.

| | Present | P, repaired | M | J, repaired | **Here** |
|---|---|---|---|---|---|
| Assignments (guess = one) | 7 | 6 | 7 | 6 | **6** |
| Learned | 2,560 | 2,730 | 2,890 | 3,890 | **3,000** |
| Running, per person | about 620 | about 1,300 | 17,000 | 185,000 or more | **3,200** |

*Running here:* 512 shares, 254 means (30·7 + 16 + 28), 6·254 = 1,524 ties, and 906 spreads (28 for each direction, 3 for each other amount). Spreads *between* directions are forgotten.

## 3. Each choice: what it buys, what it costs

### 3.1 What may the guess forget?

The true guess is a growing heap of possibilities, one for each history. Some must go. *Rule for 𝒢:* **keep certain averages exactly and take the guess nearest to the truth that has them.** The three versions are then steps of one ladder:

| Kept | Version | Amounts, running |
|---|---|---|
| shares; mean and spread of amounts | P | fewest |
| *and how each amount goes with each thing* | **here** | × 7 for the means |
| and with each arrangement | M | × 64 to 512 |
| and each pair of amounts with each arrangement | J | more still |

**Claim 1.** *Among guesses of the form c(s)·N(u; m + Σ_{p on} d^p, S), the nearest to a true f(s, u) keeps the shares of f. Its m and d are the ordinary regression of u on the places, and S is the average spread left around it.*
*Proof.* Nearest means that Σ_s∫ f ln[c(s) N(u; m_s, S)] is largest. The part with c is largest at c(s) = f(s). The rest is the likelihood of a linear regression weighted by f. It is solved for each amount alone, because all are regressed on the same places. S is then the mean product of what is left. Pairs that are not kept are set to zero without changing m or d. ∎

Three consequences:
- **While one thing is in doubt, this keeps as much of the means as M.** Any function of an on-or-off thing is a constant plus a tie. ∎ With two things in doubt it loses only what the pair does beyond the sum.
- **Can all arrangements share one spread, as M says? (Report 164 left this unchecked.) Between turns yes, at turns no.** With only centres shifted, no look changes a spread. But when share ε flows into an account whose mean differs by Δ, that account gains the spread ε(1−ε)Δ². M does not say where it goes, and dropping it makes her too sure. *Repair:* the shared spread is the average, by Claim 1. It then depends on what was seen.
- **Loudness needs no rule of its own.** Given s, the centre is linear in loudness. Only someone who is showing something tells how loudly they show, so the spreads differ by arrangement. The average takes care of this.

**What P loses.** "Either his face is so today, or he holds something." With one shared mean, the day follows the look, whichever is true. The most a held thing can gather in evidence is (ln 2 − ½)δ²/a² = 0.19 δ²/a² (CCFM2; δ is how far it shows, a how much days differ, in units of the scatter). With a tie, the account "held" leaves the day where it was, and the account "day" must pay for the shift:

> after n looks ½δ²·n/(1 + a²n), which rises to **½δ²/a²**, 2.6 times as much. ∎

From a starting share of 0.2 a held thing wins from δ = 1.7a on, not 2.7a. *How long the either-or survives* is limited by turning, to about one ordinary stay (CCFM1). That is FN3's question.

### 3.2 The step between two looks

Rates read u in an exponent, and CCFM3 left open what this does to a bell.

**Claim 2.** *For a guess c(s)N(u; m_s, S), the shares and means kept by 𝒢 change at rates that can be written down exactly.*
*Proof.* Each term of Λ_u has the form e^{α + v·u}. In a short time dt it takes from s to s′ the share

> c(s)·e^{α + v·m_s + ½v·Sv} dt, and what it takes has the mean **m_s + Sv**

(completing the square). The sum over s̄ only adds such terms. What leaves s is the same with a minus sign. Spreads follow in the same way. ∎ Repeating dt fills the window; the guess is brought back to its form as it goes.

*In words:* **whoever turned was probably easier to move than we thought, and by Sv.** The tie holds this until later looks show whether he really turned. FL6's step saw one window of a turn, and in its example learned 0.9 % of what a turn tells. The remedy it refused needed 14·512 running numbers. Here 6·28 do most of it. *Example, rough:* a turn tells v² about how strongly he is moved. With v = 1 and people spread by 0.3, doubt about him halves after about 1/0.09 ≈ 11 such turns.

### 3.3 Has she amounts of her own?

J says yes: she draws them. P, M and I say no: her places are *had*, and her amounts are *read* from her own face.

**Claim 3.** *The law she lives by is exactly the law that was scored, whatever 𝒢 forgets about amounts.*
*Proof.* Given what has been shown, ⟨Λ∘⟩ at a place and the forecast at a place are known numbers, since c∘(u | s) is computed from looks alone. So her places are a chain with known speeds, and her looks have known laws. The shares of this chain are moved by the same speeds and weighed by the same laws. By Claim 1, 𝒢 never changes a share. So c∘(s) is exactly the chance of her place, and her next look has the law p∘. ∎

This holds while he simply sits there and at every return. It extends CCFM2's proof to ties. It says nothing about how good the scored law is.

- *Buys:* no gap; one assignment fewer; and she does not find out by accident who she is.
- *Costs:* **no amount of hers is true before it shows.** Her low evening, as an amount, is what her face has told her. Only her places come before the face. The Goal says that expressions come from an internal state, so this is the dearest line in the table. J's way is one change (she draws u∘ and shows it) and opens a gap: she keeps what 𝒢 forgets. How large it is belongs to FN3. This is an argument about a state *of her own*, not about places.

### 3.4 How many lifetimes, and a gap or none?

**Claim 4.** *Something wanders with lifetime τ and is held on a rung of lifetime τ′ with its strength fitted. Over a recording of length T this loses about*

> **(T/4τ)·(1 − τ/τ′)² nat for each direction.** ∎

*(From ½ln((1−2κκ′+κ′²)/(1−κ²)) with κ near one, small loss, and no scatter in the look. It gives CCFM2's 3 and 25 nat for 20 s and 60 s beside a 10 s rung.)* Between two rungs the worst place is their harmonic mean, 2τ₁τ₂/(τ₁+τ₂). For T = 240 s:

| Between | at worst, one rung alone |
|---|---|
| 0.6 and 2 s | 19 nat |
| 2 and 12 s | 9 nat |
| 12 and 70 s | 1.5 nat |

Two rungs together do better, so these are upper figures. Below 0.6 s the formula is no longer good. **The quick end needs close rungs, and the slow end hardly any.** Five fading rungs do; M's and J's extra slow ones buy almost nothing in a recording.

**No gap.** P stops at 10 s so that moods still have to become places.
- *What the gap buys:* a first use for places, and moods that are conditions.
- *What it costs:* 25 nat for every direction that wanders over a minute, and honesty. It is ρ\* once more, a border drawn by us so that training finds what we hoped for.

I leave it out, and so must show that an amount can also be a condition (§3.5).

### 3.5 One ear, and what may be an amount must be able to do what a place did

**His looks push her amounts (O).** P and M leave this out. But in the present operation he moves her poses *because* poses are places. If poses become amounts and he can move only places, he loses his hold on her just where training gains most. *Buys:* faces that follow faces by degrees. *Costs:* 182 numbers. Two roads now lead to one smile, a turn and a push. What separates them is whether it comes at once and at a known height.

**Her amounts are conditions (1 + ϱu).** *Buys:* a low evening changes what a smile does, although it is no place. *Costs:* 210 numbers, and only a linear gate: two amounts cannot be a condition together (FM1 §3.6). "Both" needs n, so at least one of the two must be a place. FN4 may find better.

**One ear for places and amounts,** as in J. *Costs:* one gate serves both, so what closes her to a turn on a channel also closes her to the push on it. Two ears would double Q and n (490 numbers).

**No separate ν, no split into eight and six channels.** The present form has looks in one place, his held things in another, and channels that hear only a constant. Here one question may weigh all of it. "Only when he holds both" is tanh(B(s̄₁ + s̄₂ − 1.5)) with large B. A signed look let through by one of his things needs more:

> tanh(x − B(1 − s̄)) + ½tanh(B(1 − 2s̄)) + ½ is 0 for s̄ = 0 (−1 + ½ + ½) and tanh x for s̄ = 1 (tanh x − ½ + ½), when B is large. ∎

*Buys:* one rule about him instead of three (ξ, ν, the constant). *Costs:* what ν said with one channel takes two and a constant. A constant question still says *firm*, and n near zero says *deaf*, so both can still be told apart. A look can also merely stir, since coming and going have separate rows in L.

**What becomes of ξ.** The last 0.8 s are what the quick rungs hold. *From which face is his look counted?* From the ordinary face, by lifetime, with one weight each. The weights on *today* and *this person* start at zero. Recordings teach them poorly, because both stand still within a session (CCFM2).

### 3.6 What stays of z

**Nothing.** The resting face is the top rung, his day the next one. Loudness and how strongly he is moved are amounts. Restlessness is how strongly the small moves' channel is moved. The evidence h is the spread.

*His file is not a rule either.* Give *today* a lifetime of hours. What is left of it after a night is its ordinary spread a², and *this person* keeps the share P/(P + a²) of what the evening moved (FM1 §3.3). How fast that happens while they are apart is σ, thus `own.time`.

### 3.7 The small move

P writes D(y | y₋) and guesses the last move again from the last look. Now that amounts carry the last look, this would count it twice. So the move belongs to the places, as in M and J. *Costs:* eight times the shares, hence six things instead of nine. *Buys:* y₋, the division of two looks, the fresh draw and ρ\* all go. Without ρ\* a small move could hold a pose. That is no fault now, since it is a place like the others and is paid like them.

## 4. Training data and objective

**Data:** single Seamless Interaction recordings, both people in full view, 100 ms windows. One of the two, by lot, sits in her seat. Their *today* and *this person* are what line (2) itself reaches on the session's other recordings, in any order, and stand still. If there are none, nobody sits and that recording teaches no speeds. The other starts from their other days. What a role does to people in general is given as known and is no part of the operation.

**Objective,** CCFB2's equation in CCFD2's chained form, with nothing else rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**What pays, in order**
1. *C, the quick rungs, the small moves,* from the first window.
2. *Slow rungs.* As spreads they have a slope at once.
3. *Places for sudden things with a known height.* An amount pays ½ln(1 + MΔ²) for each arrival (FM1 §3.5) and a place does not. By CCFM2's tool 1 a place is cheaper once a stay gathers about 100 units of evidence.
4. *O, then L,* by the square of what looks do. O comes first, since nothing has to be guessed before it helps.
5. *ϱ and n.* Together they are paid for one thing beyond a portrait and a plain fading state: *the same look does something else a minute later, because of what is held.* FM5 could earn the same.

**What training would rather do.** Speaking comes and goes at once and will take the first place. Gaze and head tilts go to the amounts. *Moods that show and fade also go to amounts.* Silent places are paid by the fourth power, and their first use on the face has become smaller. **They may never open.** If all six stay idle, this is FM1 with loudness and small moves, and by §3.3 she then holds nothing before she shows it. I see no honest cure within this form: a gap would force places, and a reward for holding is forbidden.

**A real absence, in one sentence:** who he is waits, his day wears off, her places run on, and nothing here teaches how fast.

**Removal (Principle 5).** *Take O away:* her face no longer follows his by degrees. *Take the ties away:* a faint held thing is taken for his day. *Take the places away:* no look depends on two held things together. *Let her not hear herself:* her levels stop following her face, her places go on.

## 5. What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that a level of hers is there before it shows | **form,** price of Claim 3; the most serious |
| that two amounts work only together | form; it keeps the bell |
| that people are moved by how the other *is*, not by how they are *read* | form, as before |
| that he changes her *today* or her nature | law, on purpose (CCFD3) |
| that she hears or follows what no held thing could show (P) | form; costs 924 numbers to free |
| that two directions are in doubt together, except through a thing | form of 𝒢 |
| rhythm; two people turning together for one unseen reason; two men taken for the same moving her differently | as before |
| that people *are* in places | no design trained on looks can (FM5) |

**Chosen, not learned:** the window, the lifetimes, all sizes, what 𝒢 keeps.

**Does everything fade?** For amounts yes, given places and readings, if each row of |O||ϱ| stays below 1 − λ (FM1's Claim 2; what is heard lies between −1 and 1 here too). For the whole I have no proof. FK1's guarantee, that whatever lasts is held by a place, is gone.

## 6. How it differs

- **Attention** looks back at stored moments and can copy one. Nothing is stored here. The product in e has a relative there: a question about the other times an opening in oneself.
- **State-space models.** This is one, with places. A plain one has no honest doubt, and nothing in it turns. A large gated one could forecast as well (FM5).
- **Memory networks** store what was. The nearest thing here is the top rung, 52 numbers for a person.
- **Nearest earlier designs:** P, M and J.

**Close relatives, plainly.** The kind is old. It is a *switching linear model with a collapsed guess* ([Murphy](https://www.cs.ubc.ca/~murphyk/Papers/skf.pdf); [Barber](https://jmlr2020.csail.mit.edu/papers/volume7/barber06a/barber06a.pdf)). The guess with one spread and added ties belongs to the *homogeneous conditional Gaussian* models of Lauritzen, Wermuth and Edwards ([a later paper on them](https://arxiv.org/pdf/1202.3765)). Speeds that read a fading quantity are known as *stochastic hybrid systems*, where averages usually do not close ([DeVille and others](https://arxiv.org/pdf/1411.6600)); Claim 2 closes them only because the guess is held to a bell. *Possibly new, each small:* ties as the step between P and M; that "no gap" survives whatever is forgotten about amounts; the loss between two lifetimes, which I expect to be known; two people coupled in this way.

## 7. Verdict

**What goes:** the resting face as a thing apart, its evidence, the gradient step, the file rule, the face he came in with, ξ, ρ\*, the division of two looks, ν, the two sorts of channel. **What comes:** lifetimes, ties, O and ϱ. That is about nine rules for four things. By rules it is clearly shorter; by learned numbers it is a sixth longer; by running numbers five times larger.

**Would FM5 say it as well?** For everything she shows, yes. Our reasons for the form are honest doubt when he is lost, few numbers for what differs between people, and places that are hers before they show.

**Should it replace the present operation now?** *For him, I would say yes.* It answers "face, day, mood or wandering?" with one line. *For her, not before one question is settled:* do places still open when nothing forces them to? If they do not, the choice is between P's gap, which is a border of ours, and J's drawn amounts, which open a gap between the life trained and the life lived. As both people must have the same law, that question decides for both.

**Main doubt.** That training puts nearly everything into amounts, and leaves her a good portrait of him and little of her own.

**Open**
1. How much ties lose when several things are in doubt at once, and after sudden moments.
2. Whether shared spreads mislead for loudness, where arrangements differ most.
3. Whether e, serving turns and pushes, lets the quick pushes decide what the channels ask.

## Sources and what was read

**In full:** the common instructions, the FN brief, Report 164, CCFM1, CCFM2, CCFM3, FM1, FM5, FL6. **In part:** brief.md (Goal, Principles, foundations), problem-core-operation.md (the three decisions), CCFB2 §1.3, CCFD2 §2.0, CCFL2 §2.0. **Not read:** FM2, FM3, FM4 and FM6 themselves, FL1 to FL5, FK1, CCFE2, CCFG2, seamless-interaction.md, all other earlier files. A word search found older files on collapsed guesses (rounds CG, CH, CU, DV, DW); I did not open them, so ties may have a forerunner there.

**On the web, three searches, extracts only; no paper was opened.** The attribution to Edwards is also from an extract. **Taken over unchecked:** CCFM2's 100 units, FM1's price of an arrival, FL6's 0.9 %, the fourth power for silent places, the sizes given for M and J. **Rough:** the eleven turns, P's repaired running number, and Claim 4 for quick lifetimes.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
