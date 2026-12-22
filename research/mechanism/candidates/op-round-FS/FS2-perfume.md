# FS2: showing uses something up

Designer FS2, round FS, 2026-12-22. Field: how a perfume dries down. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order. "Carried" is the operation in the FS brief.

**What this can do that the carried operation cannot**

1. **The chance in a look reaches what is inside.** If she happens to laugh more than was due, less is left. In the carried operation "only chance arrives with the look", and it stays there.
2. **The same look can mean "more is coming" or "that was it".** Which one depends on whether one saw what caused it (§3.2).
3. **Holding back postpones and does not abolish.** What one thing keeps in comes out when that thing has gone, while he simply sits there (§3.1).

**What I found against my own idea.** When it is uncertain how much someone holds, by about as much as chance alone would make it, a law in which showing costs something has an *exact twin* in which showing is free (§3.3). Recordings pay for the cost only where someone holds a **definite amount**. That is why every part below has limited room.

**Verdict:** another operation, with a shorter guess. It is a rival for the carried *amounts*, not for the *things* that switch.

---

## 1. The operation

A person is a mixture of twelve unnamed **notes**. **n** says how many units of each are there, from none up to **N**, the room for that note. In every window some units leave. Those that leave *visibly*, **v**, are the look. Four **base** notes, also in n, never leave and never fill. They are how this person is.

$$
\textbf{(1)}\quad h_k(n)=e^{\,\alpha_k+\sum_{j\ne k}A_{kj}\,n_j/N_j},\qquad \varphi^r=1-\exp\!\Big(-\Delta t\,\sigma\,\mathrm{softplus}\big(\beta+C\,\hat v^{\,r}+b^{\bar r}B\,\hat v^{\,\bar r}\big)\Big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow \mathcal F_{\varphi^r}\ast\frac1{p^r}\sum_{v}D(y^r\,|\,v,o)^{a^r}\;\mathcal M_{\sigma h}\big(v,n^-\,|\,n\big)\ast c^r(n,o)
$$

$$
\textbf{(3)}\quad (v,n^-)^\circ\sim\mathcal M_{\sigma h}(\cdot\,|\,n^\circ),\qquad y^\circ\sim D(\cdot\,|\,v^\circ,o^\circ),\qquad n^\circ\sim\mathcal F_{\varphi^\circ}(\cdot\,|\,n^{-\circ})
$$

- **Line (1): how fast does each note leave, and how fast does it fill?** The speed h of a note depends on what else is there. A_kj < 0: note j holds k back. A_kj > 0: it drives k out. So a lifetime belongs to the company and not to the note. The second half is the chance φ that an empty place is filled. Three things fill: a slow source of her own (β), what his look brought (B), and what her own showing leaves behind (C). All signs are learned.
- **Line (2): leave, weigh, fill.** 𝓜 is the ordinary multinomial draw. Each unit of note k leaves in this window with chance P_k = 1 − e^{−σhₖΔt}. If it leaves, it is seen with chance s_k. n⁻ is what stays. The look then weighs every possibility, and p, the average weight, is the forecast. v̂ is the expected v after weighing. 𝓕 fills each *empty* place with chance φ. A learned number ς says how far the fillings of one note come all together (0: each for itself, 1: all or none).
- **Line (3): she lives.** She has a true number of units. What leaves her is her look, and it is gone from her. Then she is refilled. Her v̂ is her true v.
- **D** is one bell around o + ρ ⊙ (y₋ − o) + Gv. **o** is this person's ordinary face. y₋ is this person's own last look, which lingers by ρ as scent hangs in the air. G says what one unit of each note does to thirty directions of the face, in either sense.

**How the guess is kept.** c is one bell over (n, o): means m and a full table V of spreads and ties. The step keeps means and second moments, with speeds linear around the mean and averaged over the bell last. With q = s ⊙ P, and ν′, κ′ the slopes of what is seen and what stays:

> spread of v: ν′Vν′ᵀ + diag[q(1 − q)m]
> **tie of what stays with v: κ′Vν′ᵀ − diag[q(1 − P)m]**
> spread of what stays: κ′Vκ′ᵀ + diag[P(1 − P)m]

**The minus sign is the idea.** Everything else is ordinary filtering.

**Marks.** *Heard:* a = b = σ = 1. *He is lost while together, in her life:* a• = 0, b• = 1, b∘ = 0; the guess about him dries down by itself, and v̂• is what he is expected to give off. *Not measured in a recording:* a = 0, b = 1. *Absent:* a = b = 0 for both, and σ is untrained (`own.time`). The form leaves one sentence to a real absence: *she goes on drying down and being filled by her own slow source, by the same law, at a speed no recording taught.*

**Count.** Three equations, **seven assignments** (h, φ, p, c, her leaving, her look, her filling), eight if reading off v̂ is counted.

## 2. What is learned

*In:* two looks of thirty numbers per 100 ms. *Out:* the chance of the next look; in life, her units and her look.

| Learned | Size |
|---|---|
| for each of twelve notes: speed α, room N, visible share s, own source β, togetherness ς | 60 |
| A: twelve notes, eleven others and four base notes | 180 |
| B and C | 288 |
| G | 360 |
| ρ, and the noise of a look | 60 |
| starts: centres (42) and spreads between people and between evenings (76) | 118 |
| **all** | **about 1,070** (carried: 2,185) |

**Running, per person:** 46 means and 1,081 spreads and ties, about **1,130** (carried: 2,560). In her: twelve true contents, four base notes, one face that stand still.

**What living may change:** her twelve contents, and the guess about him with his base and ordinary face. Her own base notes, her ordinary face and all shared numbers keep their start.

**What a share means.** n is *how much*. The bell is *how sure*. The exponent in (1) reads how much. For him the average over the bell comes last.

**Form, not learned:** no note reads its own content. Twelve and four are sizes. The company changes seen and unseen leaving alike. The room N is the same for everyone. Σ_j|A_kj| over the moving notes is at most 4 (§3.5).

---

## 3. What can be shown by hand

### 3.1 Holding back postpones

> **Claim 1.** *Whatever the company does, a unit of note k shows itself once with chance s_k and never with chance 1 − s_k.*

*Proof.* A is bounded, so h_k stays above some positive number and every unit leaves in the end. When it does, it is seen with chance s_k, whatever the time and the company. ∎

So company decides *when* and not *whether*. A muffling factor in D, as carried and as in FG2, does the opposite: beneath it the amount fades at its own speed, and what was muffled is lost.

*Example.* A light note is full and leaves with a lifetime of 10 s. A second note would leave in 5 s alone, but the light one holds it back by A = −4. He sits still and nothing refills. Its speed is 0.2·exp(−4e^{−t/10}) per second. Integrating by Simpson's rule:

| after | second note still there | alone it would be |
|---|---|---|
| 10 s | 82 % | 14 % |
| 20 s | 36 % | 2 % |

Its showing *rises* and is strongest at about 15 s, where 4x/10 equals its speed (x is the light note's fill). Nothing happened at 15 s. A chain "light turns into second" also has a late peak. But there, more of the light note gives more of the second. Here it gives the same amount, later.

**What this costs.** A held note keeps its places taken, so what he shows meanwhile finds less room. Over an evening the total does depend on company, through what was *never taken in*.

### 3.2 What a look says about the rest

One note, seen without noise, speeds given. Let V be the doubt about its content and **F = V/m** that doubt measured against pure chance (F = 1 is a Poisson amount).

> **Claim 2.** *For each unit that shows beyond the forecast, the guess of what remains changes by*
>
> **(1 − P)(F − 1) / (1 + q(F − 1)).**

*Proof.* Given n, v and n⁻ are multinomial, with tie −nq(1 − P). Averaging over n adds q(1 − P)V. So their tie is q(1 − P)(V − m), and the spread of v is q²V + q(1 − q)m = qm[1 + q(F − 1)]. Divide. ∎

- **F = 0, a known amount:** with q = P it is −1. What showed is gone.
- **F = 1:** zero. The look says nothing about the rest.
- **F > 1:** positive. A strong look says there is much.

The sign is not set by hand and is not a number of the note. It is *what the watcher knew*. When a note with N empty places is filled with chance φ, the filling has

> F = (1 − φ)(1 + (N − 1)ς), so F < 1 exactly when φ > 1 − 1/(1 + (N − 1)ς).

**If one saw something strong enough to fill her for sure, each laugh uses it up. If one saw nothing, the first laugh says that something is there.** In the carried bell, a surprise along the look of a single amount always raises that amount.

*A correction to my first thought.* I expected that long watching alone would turn "more" into "less". It does not. If the note is only watched and not refilled, the bell gives **dF/dt = hF(1 − F)**. ∎ The doubt moves towards F = 1 from either side and never crosses it. Only filling a limited room makes an amount definite.

### 3.3 The free twin

Think of one unit. In each window it shows with chance p. After showing it is still there with chance ω, after not showing with chance q₀. If showing is free, ω = q₀. If it costs something, ω < q₀.

> **Claim 3.** *Let units arrive independently (Poisson), with no company and no limit of room. Then every law with cost, 0 < ω < q₀, has a twin in which showing is free and all looks have exactly the same chances.*

*Proof.* Give the twin q′ = pω + (1 − p)q₀ and p′ = pω/q′. Then p′q′ = pω and (1 − p′)q′ = (1 − p)q₀. So after any showing, the next one comes at every distance with the same chance. A fresh unit's first showing has the same course in time, with all chances smaller by p′/p < 1. Let p/p′ times as many units arrive. A thinned Poisson stream is Poisson, so nothing differs. ∎ *(ω = 0 is the limit of ever more units that show ever more rarely.)*

This is the kin of a known theorem on waiting rooms without limit: past departures say nothing about who is still inside (Burke). FG2 §3.4 met the same wall for two places.

**So "her laugh used it up" may be claimed only where amounts are definite.** In (1) and (2) the limited room N does this. Training can also refuse the cost altogether: C_kk > 0 gives back at once what was shown.

### 3.4 What could give the cost away

> **Claim 4.** *A note filled steadily in a limited room, with all leaving seen: a showing now lowers the rate of showing t later by hθe^{−(h+f)t}, where f is the speed of filling and θ = f/(f + h) the share of places that are full. A hidden state that is at rest, runs alike forwards and backwards, and is only read, can never lower it.*

*Proof.* At rest the places are independent, each full with chance θ. A showing at time 0 empties one, and the others hold (N − 1)θ on average. That is θ below the mean, and it returns at speed h + f. For the second part, let g be the rate of showing in each hidden state. The tie of two showings t apart is ⟨g, e^{tQ}g⟩ − ⟨g⟩². For a reversible law e^{tQ} is symmetric with eigenvalues between 0 and 1, so this is at least 0. ∎

Synapse research uses this very sign. My tie for a known, full N gives cov(first, second) = −I₁I₂/N, which is the formula by which Scheuss, Schneggenburger and Neher count release sites.

**How much does it earn?** Upper bounds, for looks without noise, compared with a forecast that knows only the average course:

| Situation | Pay per note |
|---|---|
| steady filling *(rough: the tracking error settles at gm, with g² + 2(f/h)g = 1)* | at most about **0.05 nat per lifetime**: 1.2 nat in four minutes for a lifetime of 10 s |
| one drying-down from a *certain* filling with N units | −ln[e^{−N}N^N/N!], for N = 8 **2.0 nat** |
| the same with F = 0.3 or 0.5 left in doubt *(rough: ½(F − 1 − ln F))* | 0.25 or 0.10 nat |

*Second row:* N independent leaving times against a Poisson number of such times with the same average differ only in the chance of getting exactly N. ∎

The pay is small, but the numbers are shared by all recordings and need far less. It is not enough to know *one person's* cost. This is also why N is shared.

### 3.5 Does it fade, and can it hold itself up?

- *Contents are always between 0 and N,* whatever the weights.
- *One rest and not two.* Under steady filling, x = n/N rests at x_k = 1/(1 + (h⁰_k/f_k)e^{ΣAx}), with h⁰ the speed in empty company. Its slope to the other notes is at most x(1 − x)Σ|A| ≤ ¼Σ|A|. So with Σ|A| < 4 there is one rest. ∎ Two notes that hold each other back more strongly can be both full or both empty for good. The bound still allows lifetimes to vary about 55-fold with company.
- *Open:* that any two contents draw together at every moment on the way to that rest. It holds where h_k x_k Σ|A| < h_k + f_k, for equal readings of him and C = 0.

### 3.6 While he simply sits there

He gives off almost nothing, so he fills almost nothing. She does not stop. Light notes go first, held notes follow, and what remains is what leaves slowly in the company it has. *Two evenings that end on the same look can go on differently,* because the look shows what is leaving and not what is held. The guess about him dries down in the same way. A stiller face than expected first says "held back" or "empty", and the ties in V keep both open until something of his comes out or his room proves empty.

**A quiet man finds a home here without a number for it.** A base note that slows all leaving makes a face both fainter and *stiller*, because chance in v is in proportion to v. *The price, which recordings can refuse:* such a man must also keep things longer.

---

## 4. Training, and why it would lead there

**Data and objective.** 100 ms windows of two people, in recordings of three to five minutes. The objective is −log p of each next look of either person, always with both in view: score a look, show it, score the next (CCFB2's equation in CCFD2's chained form). One of the two, by lot, sits in her seat. That person's base notes and ordinary face are centred on what the other recordings of the session say, with a learned spread, and on what the same prompt does to other people. Nothing else is rewarded.

**In which order.**
1. *From the first step:* G, ρ, o and the noise.
2. *Then* α, β and B: how long looks stay and what of his fills. Lifetimes start spread from half a second to five minutes.
3. *Then* A. At A = 0 its slope is already there: it is the tie between how full j is guessed to be and how much of k just left. It is weak until j is known, so quick, visible notes learn to hold others before hidden ones do.
4. *Last* the cost. It is there from birth, since units leave when seen, but it only matters once a note's filling is foretold well (F < 1).

**Beyond a portrait and a slow graded state** the score pays for late peaks (§3.1), for a sign that depends on what was seen (§3.2), and for scatter that grows with what is shown.

**What training would rather do with it.**
- *Fit the mechanics of a face.* A smile rises for half a second and falls back. That too is "more now, less later". **Only what remains at lags of several seconds may be read as using up.**
- *Speaking and listening.* Whoever has spoken falls silent, by turns. Turn-taking does not run alike backwards, so it can forge Claim 4's sign. Some notes will become "a turn at talk". This is the strongest rival.
- *Many small units.* Large N makes chance vanish and turns the operation into a smooth state-space model with free showing. If training goes there, the idea is refuted.

**How much of it is the room?** *Filling:* as much as FR5 says of answering. A common scene is booked as his filling, and nothing here helps. *Using up:* the other way round. A scene that comes and goes over both faces makes looks go together with the *same* sign. It can hide the cost and cannot feign it, unless the scene itself takes turns.

**What no training result could show here:** a note that leaves faster *because there is much of it*, beyond proportion; a thing held in that fades unseen at full speed; that this person's room is larger than another's.

---

## 5. How it differs

| Nearest | Difference |
|---|---|
| **Attention** | It weighs what is stored and takes nothing away by reading. Here what is given out is gone. |
| **State-space models** (linear, or a hidden state merely read) | A look corrects the *guess*. Here it changes the *thing*. In a linear model the correction does not depend on what is held, and lifetimes do not depend on company. *But:* a hidden state that is allowed to contain the look itself can represent anything written here. The gain is form, not a larger class. |
| **Mass-conserving LSTM** (Hoedt et al. 2021), the closest relative | There too what goes out is taken from the cell, and gates read the normalised contents. But the outflow is a computed number without chance. By Claim 3 that is the case in which cost and fading cannot be told apart. It has no limited room, no guess and no second person. |
| **Synaptic depression** (Scheuss and Neher; Bird and Richardson) | The same places that empty and refill. New here: many notes that hold one another, and filling by another person's looks. |
| **Filters for reaction networks** | Known in general: observed events that change hidden counts. Line (2) is an ordinary second-moment filter of this family. |
| **Memory networks** | They store and look up. Nothing here is addressed. |
| **EX4/EZ2, the reaction network** | Contents turn into each other within a fixed total and are only read. Showing costs nothing, and only speeding up is possible, never holding back. |
| **FM2, eight units** | There a speed depends on how many like units are at the *same* place. Here it depends on the *others*, and units leave the person. |
| **Carried** | Fixed lifetimes, free showing. It has what I lack: things that switch, small moves, loudness. |

**What would be lost if this replaced the carried operation:** a blink, speech that begins and ends, "open in this", and the difference between being in something and having much of something. A steady smile must here be a steady leaving. If he smiles without change for minutes, his ordinary face takes it up and she stops hearing it, as one stops noticing a scent.

**What I would hand on.** Not the whole. *(a)* For the amounts that show: a room, and the minus sign in the tie. *(b)* For the slow ones: lifetimes that read the company. Each can be tried without the other. *(b)* is paid earlier and more surely; *(a)* is the new idea.

**Main doubt.** Whether faces use anything up at all, over seconds, beyond mechanics and turns at talk. I found no study of faces that says so. Letting something out may as well feed it. The lines allow that (C > 0), and then what remains of this file is §3.1.

## 6. Sources

*Read in part, through a page reader:* Scheuss, Schneggenburger and Neher 2002 (negative ties of successive releases); Hoedt et al. 2021, MC-LSTM; Rodrigues, Nogueira and Faria 2021, *Molecules* 26:3095 (Raoult's law with activity coefficients, order of notes, a carrier that prolongs); Bird and Richardson 2018 (places that empty and refill).
*Abstract or search summary only:* Saiyasombati and Kasting 2003; Scheuss and Neher 2001; Burke's theorem; filters for partly observed reaction networks.

**The field warns me.** Saiyasombati and Kasting found that a musk fixative changed how twelve fragrance parts left, but that multiplying each speed by an activity coefficient did *not* explain it. My A is just such a multiplier. It is a learned form taken from the picture, not a law of perfumes.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
