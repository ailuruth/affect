# FI3: people who differ, people who change

Designer FI3, round FI, 2026-12-22. Builds on FH3 §3.4, FH4 §3.4, FH6 and CCFH1 §2 and §6. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** What he shows can be news about *who he is* or about *how he is now*. News about who he is runs out. News about how he is now is renewed whenever he changes. This gives one test for every sign, and it says where pace should live.

**What comes out**
- **Difference shows in totals, change shows in order** (§3.1). If only totals matter, no test can speak of change.
- **Mixing people can feign holding, hardening and waning, but never a risk that rises while one waits** (§3.2).
- **Of the signs claimed so far, most need a second look at the same person.** CCFH1's repair of FH4's sign has a gap too (§3.3).
- **Pace stays in g, but alone in its channel and starting at zero.** Today it can share a number with influence, and then a quick man is taken for a man whom she moves (§3.4). The change removes 40 numbers and adds no symbol.
- **One fault remains.** An evening in one mood is booked as character, with far too much certainty (§3.5). A place that never moves would cure it and leaves the lines as they are. It waits in reserve and could take over part of FH6's work.

## 1. The operation

$$
\textbf{(1)}\quad \Lambda^r[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot(g^r\odot Q^{\top}\xi^{\bar r})}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y\sim\begin{cases}D^\circ_{s^\circ}&\text{her own look, in living}\\ p&\text{a hidden look, in recordings only}\end{cases}
$$

**Six assignments,** as in the brief. **The change lies inside Q and g:**

> The entry "together" feeds the first channel and no other. No look feeds the first channel. g on that channel, written g₀, starts at **zero** instead of one.

So while two people are together, a person's speeds are e^{ℓ_ki + L_ki,0·g₀} times what looks and places do. **ℓ is the ordinary person. L₀ is the pattern along which people differ, one number for each of the 80 ways. g₀ says how far along that pattern he stands.** Nothing forces L₀ to be equal on all ways. If people differ most in how readily they open a quiet face, L₀ becomes large there and small elsewhere.

**Length:** the lines are unchanged. Q loses 8 + 32 = 40 numbers (its row for "together" and the first column of the looks). The looks keep seven channels of eight.

**Marks.** *Seen:* D weighs the look. *Hidden:* the look is drawn, and each course carries its own z. *Not seen while together, in living:* D is 1, he pushes nothing, and his pace stays. *Absent:* the "together" entry is 0 and σ is untrained (`own.time`). A share says *how sure*. g₀ says *how much*, and its evidence says how well founded that is.

## 2. What is learned

**State.** For each person 625 shares and z (b, l, g with evidence). For her also her place. **Input:** what both show every 100 ms, the marks, the scene. **Output:** the chance of the next look; her next place and look. **Parameters:** those of the brief, less 40.

**At birth** L₀ is equal and clearly above zero on all ways, so that g₀ begins as plain pace. Training may turn the pattern. ψ begins small and unequal.

**In living** only his g₀ is written. Hers stays at zero, so she keeps the ordinary pace, by the standing rule.

**From one recording to the next** only z is carried. This is more than a convenience. The order of a person's recordings was not released. So all that they can teach about him jointly is what does not depend on order. For long rows, de Finetti's theorem says that such data are always those of *something that never moves*, with the recordings independent once it is given. **Joined recordings can teach who someone is, and by no training could they teach that he changes from one to the next.**

## 3. What can be shown by hand

### 3.1 Totals and order

Let a person's places be plain. Suppose he never changes in himself, so that he has fixed speeds λ_ki, and people differ in them in any way at all.

**Claim 1.** *Two courses with the same first place, the same number of moves of each kind and the same total time in each place are equally likely, whatever the mixture of people.*
*Proof.* For one person the chance of a course is Π λ_ki^{N_ki}·e^{−λ_ki T_k}. It contains only the counts N and the times T. An average over people is again a function of N and T. ∎ If his partner's looks move him, the same holds with counts and times kept separately for each kind of look.

The converse is a theorem of Diaconis and Freedman for steps in time, for processes that keep returning: if order never matters, *some* mixture of unchanging people fits perfectly. **So order is not merely one sign among others. If it is silent, nothing speaks of change.**

**Claim 2. News about who he is runs out.** *Let θ be anything fixed about him. The expected squares of all revisions of her estimate of θ, summed over all time, never exceed the variance of θ among people.*
*Proof.* Her estimate is an average given what was shown. Its successive revisions are uncorrelated, so their squares add up to the variance of the estimate. That is at most the variance of θ. ∎

This gives a rule anyone can use: **look at the second time, and the tenth.** An effect that comes from learning who he is fades with repetition. An effect that comes from his changing does not.

### 3.2 What mixing can feign, and in which direction

Let person θ have risk λ_θ(t) of making a change after he has waited t. Among those still waiting, the average risk h(t) obeys

> **h′(t) = ⟨λ_θ′(t)⟩ − Var(λ_θ(t)).**

*Proof.* The share w_θ of person θ among those still waiting changes by w_θ′ = −(λ_θ − h)w_θ. Put this into h = Σ w_θλ_θ. ∎

- **A falling risk proves nothing.** Different people with constant risks always produce it. "The longer he has been so, the longer he stays so", a mask that sets and a state that hardens all fall under this.
- **A rising risk is real,** and in truth it rises even faster than it looks.
- **In terms of waits:** for a mixture of constant risks, spread divided by mean is never below 1. *Proof.* The variance is 2⟨1/λ²⟩ − ⟨1/λ⟩², which is at least ⟨1/λ⟩². ∎ FG1 cites 0.54 for the length of certain smiles, pooled over people. No mixture of people with constant risks could produce that.

### 3.3 Which signs survive?

| Sign | Would a mixture of people show it? | What survives |
|---|---|---|
| FH4: the log-odds bend with the time a mask was worn | yes (CCFH1) | nothing of the bend |
| CCFH1: plain and doubtful entries drift at different speeds | **yes, if readiness to open goes with how plainly someone entered** (below) | the same person's long and short masks |
| FH3: his last several moves lean the next one | yes, someone who always prefers that way | *recent* moves tell more than early ones |
| FH3: a long wait ends in the third thing, so he was torn | yes, some people are slow and like the third thing | *within one person* long waits end elsewhere than short ones |
| FH5: after one part falls, others fall more | yes, unsteady people | the risk ends when the part returns, *and does so again at each later return* |
| FH6: the longer calm, the longer it will last | yes, by §3.2 | nothing within one stay |
| FG1: a change has its moment | no, by §3.2 | all of it |

**The second row.** CCFH1 found that differing readiness moves both groups alike, provided it does not depend on what they entered with. But how *plainly* someone enters depends on how loudly he shows. *Example.* Let loud people enter plainly and differ in readiness (CCFH1's numbers, v = ½). Let quiet people enter doubtfully and all be alike. The slope for the first group is −0.030 at the start and −0.006 after 40 s. For the second it is −0.020 throughout. The groups drift apart, and nobody has changed. ∎

What a mixture of readiness cannot do is let someone go in plainly moved and *come out calm*. If nothing changes behind the face, he comes out as he went in, however ready he was. **So the crossing is the sign.** Two limits: a misheard entry also looks like a crossing, and quiet people may be misheard more often *and* stay masked longer. Hence again: compare long and short masks of the same person, where his rate of being misheard is the same.

**The fourth row.** For one person with fixed speeds, how long he waits says nothing about where he goes. *Proof.* The chance of leaving at t for i is λ_i e^{−Rt}, a product. ∎ Any tie between wait and way within one person is therefore change.

**The fifth row.** At a return, a mixture can also lower the others' risk, if people whose parts return quickly are also steady. That is FH6's firm person. By Claim 2 this drop fades with each return, and true support does not. So this one comparison parts support from firmness too.

**A comparison that needs no order.** Whether a mask *hastens* the loss of what is behind it can be read inside each person, because his pace cancels. If he loses it at speed ρw_m under a mask and ρw_o in the open, the share of his losses that fall under the mask is w_mT_m/(w_mT_m + w_oT_o). ρ is gone. ∎ (This assumes that pace acts alike on both.)

### 3.4 Can one number carry two of these?

**Pace and influence: no.** In the brief's Q the entry "together" may feed any channel that also carries looks. One number g then multiplies both. Let the constant have size 1 and the look x average zero, with mean square v. Let the man truly have α as his number for pace and β for influence. The best single number is

> ĝ = (α + vβ)/(1 + v). ∎ (weighted least squares; faint effects)

*Example:* looks that matter are there a tenth of the time, so v = 0.1. Then ten elevenths of "how much she moves him" is simply how quick he is. In living this would spoil the one number that is about *the two of them*. Hence the separate channel. What may truly go together can still be learned, since ψ may write both numbers from one surprise.

**Why zero as a start?** While two people are together only ℓ + L₀g₀ counts, so any other start can be moved into ℓ. But apart, the entry is 0 and ℓ stands alone. With a start of one, ℓ alone is the speed of somebody whose number is zero, whom nobody ever met. All ways would jump by factors that say nothing about absence. With a start of zero, ℓ *is* the ordinary person. ∎ This follows the rule against starts at zero in its sense: the start is a learned value, and it is called ℓ.

**Two traits in general.** Let two traits have equal spread and correlation r between people. A single number, well founded by the first trait, removes on average the share r² of the uncertainty about the second. *The rest, 1 − r², is never learned, however long she knows him.* ∎ One number is thus honest about the crowd and stays wrong about every exception.

| Pair | One number? |
|---|---|
| pace and readiness to open | tolerable: one pattern L₀, found by training. A quick man who opens slowly stays misread |
| pace and influence | no, shown above |
| pace and loudness | no. A quick but quiet man would be heard as loud. By FF5 §3.2, too high a loudness turns a moved man into a calm one |
| pace and firmness | no. With faint support a move tells 14 times more about pace (CCFH2), so the number would become pace |

If one pattern proves too few, the "together" entry can feed a second channel. That is a matter of size.

### 3.5 Slow, or slow today?

Let his pace differ from the crowd's with variance σ², and let a hidden condition shift the same speeds with variance a², drawn anew at each stay.

**Claim 3.** *However many moves he makes, N stays of the condition leave his pace uncertain by at least 1/(1/σ² + N/a²).*
*Proof.* Even perfect knowledge of the speed during a stay gives pace plus that stay's shift, that is, one observation with error variance a². ∎

**A character is learned per mood, not per minute.** *Example:* σ = a = 0.3. An evening in one mood leaves a spread of 0.21, no matter how long. With 100 plain moves, a listener who corrects pace and condition *side by side* arrives at 1/(1/σ² + 100), a spread of 0.095. He holds about ten times too much evidence on the split.

The brief's operation is such a listener. The table holds the condition, z holds the pace, and the tie "either the one or the other" is stored nowhere. Both take their half of the surprise, which is right on average. Both then become sure of it, which is wrong. In living this means: *someone who was slow on the first evening because he was tired becomes a slow person, and it takes about as many moves to undo this as it took to learn it.*

ψ sees the table and can learn to add evidence more slowly. Training will set that rate right for the *usual* number of moods per recording. For an evening of several hours in one mood it remains too fast, and no recording shows such an evening.

**The exact cure is a place that never moves.** Add to s a part s₀ with three places and no way out. q runs over it like any other part, and D reads it as it reads every part. **The three lines stay as they are, to the letter.** M⁰ then says pace and readiness, way by way. m⁰ says loudness, direction by direction. The table keeps the tie between "slow" and "slow today", because both stand in it. Between recordings its shares are kept, and the rest starts anew. Three places can hold about two differences at once, as corners of a triangle.
*Price:* 1,875 shares instead of 625, and 196 numbers (160 in M⁰, 18 in m⁰, 18 in μ⁰).
*What it cannot say:* firmness, which acts together with where the *other* parts are (that needs FH6's exponent on top), and influence, which stays in g.

I leave it in **reserve,** in FH6's position and before its exponent. **The sign to wait for:** a trained part whose stays outlast the recording. Training has then already made one of four parts into "who he is". Keeping that part's shares from one recording to the next would cost nothing at all.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people, 100 ms. z may start from the same person's other recordings, in an order drawn anew each time, or from its start.

**Objective.** CCFB2's in CCFD2's chained form, unchanged:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(s_t;x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

Nothing rewards difference, change or holding.

**How much of the pay belongs to change?** Let the way of a move lean by ±a with a hidden condition that stays T on average. Two moves τ apart then go together by ρ(τ) = a²e^{−2τ/T}.

**Claim 4.** *For faint leans, the pay for all that earlier moves tell about later ones is ½Σρ² over all pairs. Of this, ½Σρ̄², with ρ̄ the average over pairs, can be had from a law in which order is nothing. Only the scatter, ½Σ(ρ − ρ̄)², is paid for change.*
*Proof.* Among all laws that ignore order, the nearest to the truth is the truth averaged over all orders, since an order-free law scores both alike. That average has the same ρ̄ for each pair. Relative entropy for faint pair ties is half the sum of squares. ∎

| Mean stay T, recording of 240 s | share paid only to change |
|---|---|
| 20 s | 84 % |
| 80 s | 49 % |
| 240 s | 15 % |
| 600 s | 3 % |

*(With k = 480/T: the average of e^{−kx} over gaps with density 2(1 − x) is 2[1/k − (1 − e^{−k})/k²]. A mixture of real people can do at most as well as the order-free law, so the shares are lower bounds.)*

So a condition that lasts as long as a recording earns nearly the same as a trait. **Without a home for differences, training would spend its slowest part on who people are.** That is what z is for: *it keeps the places free for what changes.* It also sets a limit on every claim in this search about slow hidden things: beyond about four minutes, the recordings barely say whether they are things of the moment.

**Is pace paid?** Each plain move brings one unit of information about its logarithm. *Example:* spread 0.3 among people and 48 plain moves give σ²I = 4.3 and a gain of ½σ²I − ½ln(1 + σ²I) = 1.3 nat per recording. If a tenth is plain, it is 0.04, or some 1,600 nats over all recordings, for 80 numbers in L₀ and one row of ψ. It has to be inferred, but as L₀ starts away from zero, ψ has a slope once parts show. **First use:** how often a quick, visible part changes. Resting face and loudness come earlier, since every window teaches them.

**Is there anything to learn about people?** Yes, for loudness and frequency. In 1,315 people's video calls, the person accounted for 58 % and 32 % of the variance in two scores of facial activity, and the *partner* for less than 1 %. One conversation correlated with the person's others at 0.74 and 0.59. The scores include how often and how long the face moves, but not how fast. The authors name speed as unstudied. The small partner share is a warning for g. It concerns averages over a talk, though, not answers from moment to moment.

**What is paid beyond a portrait and a slow graded state?** *Beyond a portrait:* exactly the scatter in Claim 4. *Beyond a slow state:* that his pace neither fades nor starts anew. A slow state lets every person drift back to the crowd.

**What would training rather do?**
1. Leave L₀ near zero and use only resting face and loudness, if paces hardly differ.
2. Use g₀ for lively prompts or poor tracking. Questions that start z from *other* recordings work against this.
3. Make one part still, as described above.

**A real absence, in one sentence.** The form leaves his numbers exactly as they stood and lets everyone move at the ordinary pace times the untrained σ (`own.time`).

**Removal (Principle 5).** *Set his g₀ to zero:* she is early or late with a man whose pace is unusual, takes his slowness for a condition, and expects it to end. *Let looks and "together" share channels again:* quick people come to count as people who respond to her.

## 5. What could no training result ever show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that pace and influence are one trait | **size:** ψ can still write both together |
| that people's speeds differ along more than one pattern | **size:** more channels, or the still part |
| that who he is depends on whether he is in this mood ("slow only when sad") | **law:** g₀ and places multiply |
| that a character changes over months | **law in living, and untaught by any recording:** z grows ever surer and so ever slower |
| that she knows "either slow, or slow today" | **size:** the still part frees it |
| that people differ in firmness | **law,** as before |
| that his own pace runs on while they are apart | **law** (CCFG3), kept |
| that she becomes quicker or slower by living | the standing rule |

The fourth row should be noted. In living, a person who changes for good would be believed only slowly. A learned ceiling on the evidence in z would soften this. But nothing in the data could set that ceiling, so I name it and do not propose it.

## 6. How it differs

- **Attention** without positions ignores order and can therefore learn only who he is. With positions it can learn both, and nothing in it says which it has learned.
- **State-space models** put both into speeds of fading. A trait is then a very slow state, and in a long life it is forgotten.
- **Memory networks** store events and leave the question open.
- **Here** the two have different homes: z is corrected and never fades, places move by themselves. A large gated network can imitate this. The gain is that the two can be told apart when read.

**Close relatives, plainly.** The question is old. Economists call it *heterogeneity against state dependence* (Heckman 1981), and Kasy tests it by partial exchangeability, which is Claim 1 used as a test. A falling risk from mixed constant risks is Proschan's (1963). Its many tricks are Vaupel and Yashin's. Cancelling a person's number by conditioning is Rasch's idea and is common in panel statistics. A person's number in a hidden Markov model is a *mixed hidden Markov model* (FH6 cites Altman). In deep learning, Li and Mandt split a sequence into one static and many moving hidden variables, and BRUNO is a recurrent network built to ignore order. Claim 2 is a standard property of revised estimates.

**What may be new,** in small steps: the audit of this search's signs; the gap in the entry sign, and the crossing in its place; the split of the pay in Claim 4, with its table; that unreleased order leaves only something unmoving to be learned; and a still part that needs no change of the lines.

## 7. Verdict and open points

**Changes the operation:** the channel of its own and the start at zero (40 numbers fewer, same lines). **Explains it:** §§3.1 to 3.3 and Claim 4. **Reserve:** the still part, in place of FH6's separate rung. **A question for every later design:** *does the sign hold the second time, in the same person?*

**The main doubt.** Whether people differ in *pace* at all, beyond how much and how often they show. I found no figure. If they do not, L₀ goes idle, and only the clean meaning of g is gained.

**Open**
1. Claims 1 and 4 are for plain places. With faint looks the direction should hold, but the amounts are not worked out.
2. Claim 4 is a first-order result. For long stays with strong leans the shares are only a guide.
3. How far a trained ψ would overcount in living. My figure of ten assumes a plain side-by-side correction.
4. Whether seven channels for looks are enough.
5. Whether second times occur often enough within three to five minutes. For masks and hesitations I doubt it. These signs may be true and yet unreadable in this data.

## Sources and what was read

**In the repository, in full:** the common instructions, brief.md (its foundations part up to the end), problem-core-operation.md, the FI brief, Report 159, FH1, FH3, FH4, FH6, FF5, FG1, the three critiques of round FH. **In part:** Report 158, CCFB2 (§1.3), CCFD2, CCFE2 and CCFG2 (§2.0), seamless-interaction.md (most). **Not read:** FH2 and FH5 except through critics; other earlier designs; the other files of this round.

**On the web.** Through a page summary of about the first two thirds: [the 2024 study of facial expressivity](https://pmc.ncbi.nlm.nih.gov/articles/PMC11176176/). Only as abstracts or search extracts: [Diaconis and Freedman 1980](https://projecteuclid.org/euclid.aop/1176994828), and [a paper that states the need for recurrence](https://arxiv.org/pdf/2405.20276); [Heckman 1981](https://www.nber.org/chapters/c8909.pdf); [Kasy on path dependence](https://maxkasy.github.io/home/files/papers/pathdependence.pdf), whose text did not open; Proschan 1963, through [a review of repairable systems](https://arxiv.org/pdf/0708.0362); [Vaupel and Yashin](https://pure.iiasa.ac.at/id/document/2347); [Li and Mandt 2018](https://arxiv.org/pdf/1803.02991.pdf); [BRUNO](https://arxiv.org/pdf/1802.07535). **From memory:** de Finetti's theorem, Rasch's conditioning, the entropy of faint pair ties, the gain formula of §4 (as in FH6). An extension of Diaconis and Freedman to continuous time (Freedman 1996) is only mentioned in what I found, and I did not check its conditions. About one search per topic, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
