# FS3: snow to ice

Designer FS3, round FS, 2026-12-22. Algebra is by hand. *Example* illustrates a formula and is no evidence. "Carried" is the operation of the FS brief.

**What this can do that the carried one cannot.** *How long a moment lasts in her is decided after the moment, by what falls on it next.* In the carried operation an amount gets its lifetime when it lands and keeps it. Here an amount can pass from one lifetime to another without changing in size. Nothing shows while it passes. It only shows later, as something that did not go away.

**The four results**
1. **The operation is short and its guess is exact.** Three equations, six assignments, no simplifying step 𝒢. In her life her looks follow exactly the law that training scored (§3.5).
2. **A steady passage cannot be seen at all.** Under a constant load it looks the same as lifetimes standing side by side. Recordings can teach only how the passage *varies* with what falls (§3.2). This is my answer to "what is learned and what is form".
3. **A room that only drifts and pushes cannot fake it.** FR5's impossibility covers sums. This is a product of two things, an earlier one and a later one (§3.6).
4. **It is not a replacement for the whole.** It has no places, so nothing in it turns, and it foretells blinks and speech badly. I offer it as a rival for one part: the seven lifetimes that stand side by side.

**Main doubt:** whether faces do this within five minutes. I know of no study that shows it, and the nearest one, on memory, has failed to replicate (§4).

---

## 1. The operation

**From the field.** Fresh snow is loose. It does not turn to ice by age alone but under the weight of what falls later. Robin's rule, on which Herron and Langway built, says that the air lost is proportional to the weight added. A layer never lies on itself. And the air sealed in at the end is not the air of the day the snow fell, but whatever stood in the pores when they closed.

∘ is she, or whoever sits in her seat; • is the other; r is either and r̄ the one opposite; d is one of thirty directions of the face.

$$
\textbf{(1)}\quad F^r_d=e^{\,\sigma\Delta t\,(s^r_d\,G-R)},\quad s^r=\mathrm{softplus}(A h^r+\alpha);\qquad\text{then}\quad h^r\leftarrow\rho\odot h^r+B\,n^{\bar r}
$$

$$
\textbf{(2)}\quad (M,V)^r_d\leftarrow\mathrm{Kalman}_{a^r}\!\big(M F+(Bn^{\bar r})_d\,\pi_d,\;\;F^{\top}VF+W_d\;\big|\;y^r_d\big),\qquad n^r_d=a^r\,\mathrm{cap}\!\left(\frac{y^r_d-\hat y^r_d}{\sqrt{S^r_d}}\right)
$$

$$
\textbf{(3)}\quad U^\circ_d\sim\mathcal N\big(U^\circ_dF^\circ_d+(Bn^\bullet)_d\,\pi_d,\;W_d\big),\qquad y^\circ_d\sim\mathcal N\big(U^\circ_d\mathbf 1,\;\varsigma^2_d\big)
$$

**The state U.** For each direction a person has a row of seven signed amounts. All seven add up to the face: *look = U𝟏 + chance*. They differ only in how long they last.
- **Five loose amounts**, with learned lifetimes, from tenths of a second to about a minute.
- **One firm amount**, which fades very slowly.
- **This person**, which stands still and takes no part in any passage.

**(1) What has fallen, and what does it press?**
- **n** is the *news* in a look: how far it differs from what was foretold, in units of the doubt. *cap* is a smooth limit at one learned height. **B** turns his news into what it does to her.
- **h**, the *load*, is what has fallen on her lately. It fades by ρ.
- **s** says how hard each direction is being pressed now. α is the ordinary pressing on a day when nothing happens.
- **G** is the passage: a 6 × 6 table of speeds from each lifetime into each other. Its entries off the diagonal are not negative, and each row sums to zero. **R** holds the fading speeds. So passing and fading race each other in one exponent.
- F is formed *before* the last news joins h. **What falls presses only what already lay there.**

**(2) How are they now?** Both people have a guess, a mean M and a spread V. The amounts pass and fade by F. His news lands in her, shared among the lifetimes by π. She wanders by W. Then the look corrects the guess by Kalman's rule. ŷ = M̂𝟏 is the forecast and S = 𝟏ᵀV̂𝟏 + ς² its doubt, with the hat for the guess before the look.

**(3) She lives.** She truly has amounts U∘. They move by the same law, and her look is drawn from them.

**Which way does it go?** G does not say "from quick to slow". Every passage among the six is open, also from firm to loose. So the same later event could firm things, loosen them again or do nothing. That ice cannot turn back is a finding training may or may not make. I do not put it in.

**What form does say:** (a) an amount is neither made nor lost in passing; (b) it keeps its sign; (c) pressing cannot see whether what lies there is a smile or a frown, only what fell on it. I need (c) for exactness. Its price: a laugh met by a blow is partly sealed as well as pushed down.

**Marks.** a^r = 1 if r's look is known. b^r = 1 if it reaches the other.
- *Heard:* a = b = σ = 1.
- *Lost while together, in her life:* a• = b• = b∘ = 0. No news falls and h fades. In her picture of him the loose amounts fade, the firm one stays and doubt grows. She is not moved by her own idea of him.
- *Not measured in a recording:* a = 0, b = 1. She saw it and we did not. News has mean zero, so only spread is added to her: W_d + ω|B_d|²π_dᵀπ_d, where ω is the variance of capped news and follows from the cap. The load reads zero news, which is an approximation.
- *Absent:* a = b = 0 for both, and σ is untrained (`own.time`). In one sentence: **the form says that what is loose goes first and what is firm waits, and nothing here teaches how fast.**

**Count.** Three equations, **six assignments**: F, h, the guess, n with its forecast, her state, her look. Seven if the forecast is counted by itself. Recordings use the first four.

---

## 2. What is learned

| Piece | Numbers |
|---|---|
| The turn from measured numbers to the thirty directions; ordinary face; chance ς | 435 + 30 + 30 |
| B, his news to her, through twelve channels | 720 |
| π, which lifetime a push lands on | 180 |
| **A and α, what the load presses** (through six channels) | **390** |
| **G, the passage** | **30** |
| R; ρ; the cap | 6 + 30 + 1 |
| W, own wander of the five loose amounts | 150 |
| starting spreads of *this person* and of the firm amount | 60 |
| **all** | **about 2,060** (carried: 2,185) |

**In:** two looks of thirty numbers per 100 ms. **Out:** the chance of each next look and, in life, her state and her look. **Running, per person:** 210 means, 840 spreads and ties (28 for each direction) and 30 for the load, so 1,080 (carried: 2,560). In her also 210 true amounts, 30 of which stand still.

**What becomes unnecessary:** places, 𝒢, the deep ears, strengths, openness, κ, υ, covering moves. Most of this is *lost* and not saved. §3.8 says what.

**Why firm has no wander.** The loose amounts before it wander and can pass into it. So her own passing weather can also be sealed in by something he does, like the air in the ice.

---

## 3. What can be shown by hand

### 3.1 The passage does not show, and she knows it first

> **Claim 1.** *In the window in which an amount passes, the face does not change, to first order in the length of a window.*

*Proof.* U·exp(Δt(sG − R))·𝟏 = U𝟏 + Δt·s·UG𝟏 − Δt·UR𝟏 + terms in Δt². G𝟏 = 0, because its rows sum to zero. So s drops out. ∎

The load therefore earns nothing in the window in which it works. It earns in later windows, because what is firm does not fade.

This also gives a fact about her that is true before anyone can see it. Two of her can have the same face, one with a loose smile and one with a firm one. *Which symbol says it first?* The split of the row U∘. It is a small secret: not how she is, but **how long she will stay so**.

### 3.2 What recordings can teach about it, and what is form

> **Claim 2.** *If the load never varies, no recording can tell the passage from lifetimes standing side by side.*

*Proof.* With s constant, F is one fixed matrix. Let its six speeds be real and different, which holds when the passage is slow against the gaps between lifetimes. Then F = E·diag(μ)·E⁻¹. Put Ũ = UE. Now Ũ fades by μ with no passage, is pushed by πE and wanders by EᵀWE, and the look is Ũ·E⁻¹𝟏. That is a row of lifetimes side by side, with other pushes and with wander that ties them. It gives the same looks. ∎

So:
- **Learnable:** that what is there stays longer, or goes sooner, *after* certain news than after other news.
- **Form:** "things slowly settle by themselves", the ordinary pressing α taken alone, and any sentence about a quiet stretch.
- **Also form:** the lifetime of the firm amount. A recording of T_r seconds tells a lifetime T from "for ever" only by the drop of about T_r/T. Beyond some ten minutes it is an assumption.

### 3.3 The later moment decides about the earlier one

Take one loose lifetime T and a firm amount that does not fade, with passage at speed g·s(t). An amount c lands at time 0.

> **Claim 3.** *What becomes firm is c·∫ g s(t)·exp(−t/T − ∫₀ᵗ g s)dt. If a short load of total Ω falls at time u, this is*
>
> **c · e^{−u/T} · (1 − e^{−Ω}).**
>
> *A load that has passed before c landed keeps nothing.*

*Proof.* x′ = −(1/T + g s)x with x(0) = c, and the firm amount grows by g s x. Solve and insert. ∎

*Example, T = 12 s, Ω = 0.7:* 6 s later 30 % stays, 36 s later 2.5 %. Smile then event is not event then smile. Under a steady load the share kept is gsT/(1 + gsT).

**General form.** The weight of a past push in today's face is

> **w(τ, t) = π_d · F_d(τ+1) · F_d(τ+2) ⋯ F_d(t) · 𝟏.**

In attention, a past moment is weighed by comparing it with *now*. Here it is weighed by *everything that lies between*, in its order. The order counts because G and R do not commute.

**The carried operation cannot do this.** Hold its course of places fixed. Then an amount fades by λ whatever happens. A later look can add to the face, and can do so more strongly if her slow face or strengths are high. But what it adds points where O points, and not where the earlier amount pointed. ∎ *One exception:* a thing that is on can carry a smile further, but only along the looks of its four things. Any other passing look goes when its time is up.

### 3.4 It fades, whatever he does

> **Claim 4.** *For any course of loads, two of her that differ in their amounts come together: the summed difference in each direction shrinks at least by the share e^{−Δt·R_min} per window.*

*Proof.* Same looks give the same pushes, so the difference δ moves by δ ← δF. The matrix sG − R has no negative entry off the diagonal, and its rows sum to at most −R_min. Hence F has no negative entry and row sums of at most e^{−Δt R_min}. So |δF|₁ ≤ e^{−Δt R_min}|δ|₁. ∎ (*This person* is left out and stands still.)

**The three tests.** *Both looks given, equal readings of him:* Claim 4, exactly. *She lives and he does not answer:* she still hears herself in her picture of him, since her news moves her guess about him. So this needs equal readings, as in FP5. I have no bound without them. *Both live:* pushes are limited by the cap and fading is certain, so nothing grows without end. If he follows the learned law, his news has mean zero given the past. Then no evening drifts one way on average, and what differs between evenings is chance and history.

**While he simply sits there,** his looks are foreseen. News is then small and averages zero, the load falls to its ordinary size, and what is loose goes. *A smile he keeps on moves her only for as long as she expects it to end.* Once she takes it for how he is, it is no longer news. What it left firm in her stays. No line was written for this getting used to him. It does make her deaf to a standing mood of his, which the carried operation can hear.

### 3.5 The guess is exact, and she lives by the scored law

> **Claim 5.** *When all looks are heard, (2) is the exact guess for the law it assumes, and in her life the looks drawn by (3) have exactly the law that (2) foretells.*

*Proof.* F, h, n and the pushes are fixed by the looks shown so far. Given these, each row U moves linearly, with bell-shaped wander and a bell-shaped look. Kalman's rule is then exact, and by induction no two directions and no two people become tied. For her true U∘, the chance given all looks is the same guess, so her next look has the forecast's law. The chain rule does the rest. ∎

This is FM5's and FO1's argument, but here nothing is simplified before it is used. *The price:* the law reads her count of him, because news is measured against what she expected. FR6 warns against that. In her life she knows him better than any recording does, so the same smile is a surprise from one man and none from another. I count that as wanted, but it reaches beyond what was trained.

### 3.6 Could it be the room, or a level?

> **Claim 6.** *Let everything two people share be a hidden course that drifts and pushes both faces linearly, with bell-shaped chance of constant size. Then reading the load earns nothing, provided the lines without A already fit that course.*

*Proof.* In such a world the best forecast of the next look is a fixed linear sum of all past looks, and its doubt does not depend on what was seen. With A = 0 and a high cap, (1) and (2) are of that kind. With A ≠ 0, the weight of an early look depends on later ones, which is a departure from the best forecast. ∎

FR5's doubling, answering or room, lives entirely in such sums. **The pushes B carry that fault in full, and the passage does not.** *What can still fake it* is a scene that is not of this kind: one that is either merry or not (FR5 §3.5), or one that changes how *steady* people are, like a joke after which both simply stay amused, or an actor told to stay cross. And what gets sealed may itself have been put there by the room, through B. So I say: *after such looks of his, what was in her stayed.* I do not say that he made it stay.

**Could a level explain it?** No, by its sign. After the same news, a raised corner of the mouth stays raised and a lowered one stays lowered. A push from him would move both the same way.

### 3.7 What pays for it

**Objective:** CCFB2's equation in CCFD2's chained form, in Claim 5's setting simply the sum of −ln N(y | ŷ, S) over windows, both people in view. One by lot sits in her seat: *this person* is what the session's other recordings say, and the firm amount starts at their centre for today, moved by the prompt, with a learned spread. In her life it starts with whatever is left. Nothing else is rewarded.

**How much?** A forecaster who does not read the load still finds out what stayed, by watching it stay. The load only tells her *sooner*. Let the loose amount have usual size S and lifetime T, clearly seen, and let the load explain a variance v of what stayed. Watching for a time t yields information t/(2S²T) about it. So reading the load is worth at most

> **½ ln(1 + v·t/(2S²T)) nat** for each such event and direction. ∎ *(One bell inside another; an upper bound, since looks are never quite clear and other slow amounts compete.)*

*Example, t = 200 s and v = 0.09 S²* (the share kept varies by about 0.3):

| lifetime of the loose amount | 2 s | 12 s | 70 s |
|---|---|---|---|
| worth at most | 0.85 nat | 0.28 nat | 0.06 nat |

So it is best paid where something *quick* stays. **While still faint:** A, α and G are 420 numbers and need about 0.01 nat per recording, over 43,000 recordings. At 12 s that is reached when the share kept varies by about 0.05, once per recording. The slope is there as soon as h and G are not zero.

**Order.** First faces, lifetimes and wander. Then pushes B, which also fill h. Only then A. A load that never lands is allowed (π small, B not), so a look that moves nothing can still make something stay.

**What would training rather do?** Three things, in order of danger.
1. **Speech and turns at talk.** Loud news begins a new turn, and what was there *goes*. A may well learn that load loosens and does not firm. That would be a true finding against my title.
2. **Answers that go on.** He keeps laughing, so she keeps smiling. B pays for that, and it needs no passage.
3. **Faint load.** News is noisy. In a sum over about 2 s, chance alone gives about 3 units. A smile that begins with three windows at five widths gives 15. A small event drowns.

*Beyond a portrait and a slow graded state* it pays for one thing: the same slow state, reached sooner, because the later look said which part would last.

### 3.8 So what is the ice, and what would be lost?

**The ice is the firm amount:** thirty signed numbers in her that begin near zero, were made by this evening and outlast it. It is not her nature, which stands still, and not a mood, which fades by itself. It holds no list of events, but it is a history: *what was in her when something heavy fell.* Because its fading speed is never zero, it cannot slowly become her nature.

**What can still melt?** Everything loose, by itself. Something firm only if a load brings it back into a loose lifetime, and G says whether that happens. *How does a wrong story end?* If she wrongly takes his smile for firm, his fading face is news in every window and corrects V. Nothing locks, because no speed reads her own amounts.

**What is lost against the carried one:**
- *Nothing turns.* She cannot be suddenly in something. Blinks and mouth shapes are bells here. This is the largest loss in the score.
- *No strengths and no openness.* The same news always pushes the same way and equally hard. Only what it does to what lies there differs.
- *No silent mood.* What she hides is only how long.
- *Two men who give the same news move her the same,* and people do not differ in how easily things settle in them. A quiet man's face has no home here either (CCFR3): his looks give less news than foretold, and nothing learns why.

**The part alone, inside the carried lines.** In line (2), λ ⊙ u becomes u·exp(Δt(sG − R)) over the lifetimes from 0.2 to 70 s. The load is a sum of his news of its own (six numbers per person) and not of O's push, because a push is let through by places, and what a speed reads nothing she is in may shut. The 70 s amount is then the firm one, and *today* and *this person* stay still. The carried guess already keeps the lifetimes of one direction tied, so it can hold this. Cost: about 420 learned numbers (180 + 180 + 30 for the load, 20 for G, 6 for fading) and six running ones. Whether that is worth it depends on §3.7, item 1. **This is the form I would hand on.**

---

## 4. How it differs

- **Attention** weighs a past moment by comparing it with now. Here the moments in between decide, and nothing is stored but a row. It cannot recall *which* moment it was, and attention can.
- **State-space models.** With G = 0 it is one, with pushes from news. Selective ones like Mamba let the input change the speeds, but with diagonal transitions. Those commute, so no amount passes from one lifetime to another. DeltaNet and DeltaProduct do have input-made transitions that do not commute, and they are more general than this. What they do not have is that the visible sum is kept, that fading is certain and that the guess is exact. *As a class of functions this is not new.* A gated network with two cells can imitate it.
- **Memory networks** keep items. This keeps none.
- **Switching models** change the law by a hidden place. Here the law is changed by what has been shown, so the count stays exact.
- **Models of memory in synapses are the nearest relatives.** In Benna and Fusi's chain, content flows between quick and slow stores, through fixed openings. In Clopath and others, a weak trace becomes lasting if enough strong ones are set within about an hour before or after. There the slow store is a two-way switch, driven by a trigger common to all synapses. I take over the thought that a later strong event keeps an earlier weak one. New against both, as far as I found: pressing by direction, a sum that does not change in passing, and learning it all by forecasting another person.
- **Evidence from people is weak.** Dunsmoor and others (2015) found that a later shock kept memories of related earlier things, seen after 6 hours and not at once, and only for weak ones. Kalbe and Schwabe repeated it in four experiments and found no such effect. It is about memory and not faces, and about hours and not seconds.
- **Earlier designs.** *EX4* had conserved pools that turn into one another at speeds set by both people. So learned conversion is not new in this search. There the pools were shares without lifetimes, read by a network. *CCFF2* called "a quick part leaves something lasting" one of the best-paid things of its rounds, but there it was written at the moment itself. Here the later moment decides. *FM5* could imitate this with enough products. My reasons for the form are Claims 1, 4 and 5.

---

## Open

1. Whether pressing firms or loosens in real faces, and whether it exists at all beyond turns at talk.
2. A bound for her fading when he does not answer but she thinks he does.
3. How much Claim 6 loses when the lines without A fit the room badly.
4. Whether one G for all thirty directions is enough. It is shared only to save numbers.
5. How the passage behaves inside the carried guess, where shares flow between places. I did not work that out.

## Sources and what was read

**My own idea came first,** after the common instructions, the FS brief, brief.md, the operator decisions and the field sources, and before Report 169 or any earlier design.

**Field:** Herron and Langway 1980 (web text; the equations were missing as images); Stevens and others 2020, the Community Firn Model, and a 2024 paper in *The Cryosphere* on pore closing at EastGRIP (both through a reader's summary, not in full). **Memory:** Clopath and others 2008, pages 3 to 6; Dunsmoor and others 2015, its three main pages. **Only search extracts or abstracts:** Kalbe and Schwabe; Benna and Fusi 2016; Fusi, Drew and Abbott 2005; DeltaProduct; Ziegler and others 2015. **From memory:** Mamba's diagonal transitions, Kalman's rule.

**Search:** Report 169, FR5, and sections 4 to 6 of the three FR critiques. The critiques and the end of FR5 I read only after the first draft, and they changed two sentences of §3.6 and one of §3.8. **In part:** Reports 164 to 168; FM5 up to §3.7; the start of EX4 and FM2; CCFB2 §1.3; CCFD2 §2.0; one passage each of CCFF2, CCFG2, CCFM1 and CCFM2; the start of seamless-interaction.md. **Not read:** all other designs. A word search over rounds EQ to FR found no passage between lifetimes set by later events. A word search is no proof.

**Exact under their stated conditions:** Claims 1 to 6. **Bound or rough:** the pay table, the 3 against 15 units. **Taken over unchecked:** the carried counts and the 43,000 recordings.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
