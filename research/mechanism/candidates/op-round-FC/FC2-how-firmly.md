# FC2: how firmly

Designer FC2, round FC, 2026-12-22. Starts from CCFB2's second objection to FB1 and builds on FB1.

**The idea.** What happens between two people does two different things to a state. Some of it **tells** (she smiles, so she is probably well). Some of it **changes** (he says something, and now she is not). FB1 puts both into one pull, and so has one dial for "slow" and one for "strong". I keep them apart: *what tells is added; what changes is averaged over what she might hold.* The averaging is the fading. Where nothing unexplained happens there is nothing to average, and what is held stands.

**The main result corrects both FB1 and the critic.** In a hidden stretch, a best forecast is never paid for strength, even where every change is explained. It is paid for *low rates of change*. Strength (a faint leaning that grows by itself) is right only as shorthand for many parts that support each other. The law below contains both, and training chooses.

## 1. The operation

For each person r, with r̄ the other. k and i are two quantities of one pool.

$$
\textbf{(1) rates}\qquad \Lambda^r_t[k,i]=\exp\big(L_{ki}\cdot\chi^r_t\big)\ \ (k\neq i),\qquad \chi^r_t=\big(1,\ \xi^r_t,\ \xi^{\bar r}_t,\ c^r_{t-1},\ c^{\bar r}_{t-1}\big)
$$

$$
\textbf{(2) state}\qquad c^r_t=\mathrm{softmax}\Big(\log\big(c^r_{t-1}\,e^{\sigma_t\Delta t\,\Lambda^r_t}\big)+v^r_t\,\Delta t\,E\,\xi^r_t\Big)
$$

$$
\textbf{(3) read}\qquad p\big(Y^r_{t,h}\big)=D\big(c^r_{t+h},\ \eta\big)
$$

The diagonal of Λ makes each row sum to zero, so nothing is lost in converting. **Four assignments:** the named list χ, rates, state, read. FB1 also has four.

**The three marks are in line (2):**

| | v (does r's behaviour tell?) | σ (does the clock run?) |
|---|---|---|
| r is seen | 1 | 1 |
| r is hidden | 0 | 1 |
| the two are apart | 0 | σ_a, untrained |

**In words.** Each pool shares a total of 1 among five unnamed quantities. First, shares flow from quantity to quantity, at rates set by what both just did and by what is held. Then what r shows is weighed in. It is **a softmax whose memory passes through a transition table that the moment writes.**

**Why not FB1's movement.** FB1 averages *logarithms* of shares, old against new. A best guess averages the *shares* and adds logarithms only for what tells. With two quantities, no W turns FB1's fade, ρ(w tanh(y/2) − y), into the best guess's fade, −2λ sinh y. All FB1's resting places are kept (§3.2).

## 2. What is learned

- **State.** c: two rows, his and hers, each of four pools of five shares (32 free numbers).
- **Input.** ξ^r: a learned summary of r's last 0.8 s of face, head and voice (32 numbers), and a mark for "there but unseen". When r is hidden, only the mark is left. When they are apart, all of ξ is zero.
- **L,** the table of change: for each of the 20 ordered pairs in each of 4 pools, one weight vector over χ. It holds FB1's W (the columns for c), its speeds and its one-way part. No sign, symmetry or order is imposed.
- **E,** 20 × 32: what r's behaviour tells about what r holds. **D:** the read. η: what is already known (§4).
- Both rows use the same L, E and D (Principle 3).
- **At birth** the columns for c are zero, so she starts as a best guess. The constants in L are spread, so stays run from about a second to some minutes (CCFB2's repair 4).

**"How firmly" can be read from L:** it is the rate of leaving a quantity when nothing seen explains it.

## 3. What can be shown by hand

y is the log ratio of two shares, and z = tanh(y/2) their difference.

### 3.1 The best guess is inside, exactly

Take two quantities, equal rates λ, and zero columns for c. From dc₁/dt = λ(c₂ − c₁),

> dy/dt = λ(c₂/c₁ − c₁/c₂) + telling = telling − 2λ sinh y.

This is CCFB2's belief. For any number of quantities, lines (1) and (2) with zero c-columns are the exact update for a hidden condition whose chance of changing depends on what is seen (an input-output hidden Markov model). ∎

In silence z shrinks by exp(−2∫λ dt) along what actually happened. *What survives depends on what he did, not only on how long it took.*

### 3.2 FB1's holding is inside too

Let the c-columns be L_{ki}·c = ½(m_i − m_k) with m = Wc + b, plus a constant that is the same for i→k and k→i. For a fixed m, the conversions then have one rest, c = softmax(m). So c is at rest under the full law exactly when c = softmax(Wc + b): **FB1's resting places in silence, all of them, for any W,** including one-way influence and its ring. ∎ Whether each is stable, and the way there, must be proved again.

For two quantities and mutual strength w:

> dy/dt = −4λ cosh(y/2) · sinh((y − wz)/2).

*Proof.* dy/dt = (dc₁/dt)/(c₁c₂) = λ(e^{wz/2}/c₁ − e^{−wz/2}/c₂); insert c₁ = e^{y/2}/(2cosh(y/2)) and likewise c₂. ∎

- w = 0 gives the best guess, −2λ sinh y.
- w ≤ 2 fades. w > 2 holds on both sides.
- Small leads fade at 2λ(1 − w/2), large ones as λe^{y−w/2}. So a slow guess and a nearly strong state look alike near the even split, as CCFB2 said. Clear leads tell them apart.

### 3.3 A best forecast holds by low rates, never by strength

**Claim.** Suppose a person has a hidden condition, and its chance of changing depends on that condition and on what is seen. Then in a hidden stretch under steady input, the best forecaster's resting places are never several separate ones.

*Proof.* With nothing telling, the belief p moves by p ← pM, with M fixed by what is seen. This is linear. If p and q rest, so does every mixture of them. So the resting places form one connected set: a point if every condition can be reached from every other, a whole face if some cannot. Renaming the state one-to-one and continuously does not change this. ∎

**So CCFB2's "strength is paid as far as changes are explained" needs a correction.** As unexplained changes vanish, the *rates* go to zero. Then a 60/40 leaning stays 60/40. Under strength it would grow to near certainty with nothing seen. Example: at w = 4 the leader's share grows to 0.979. If 60/40 was right, this costs 0.6 ln(0.6/0.979) + 0.4 ln(0.4/0.021) ≈ 0.9 nats.

This holds even for a person whose condition feeds itself. That is a fact about *her*, and belongs in the rates between quantities. FB1's Wc says something else: that *being fairly sure* of a condition makes it surer. FB1 cannot tell the two apart.

**An exception that is no pay for strength.** Where the condition is always plain to see, belief is always near certainty. There strength, stillness and low rates forecast alike.

### 3.4 When strength is right: many parts that support each other

Take n two-way parts, each converting at rates λe^{±wz/2}, where z is now the average over all parts. For large n the average follows the equation of 3.2 with strength w. But the exact chain of n parts has *one* resting distribution, with weight about

> e^{−n f(z)}, f(z) = ½[(1+z)ln(1+z) + (1−z)ln(1−z)] − wz²/4.

*Proof.* The chance of a step up over a step down is (c₂/c₁)e^{wz} = e^{wz−y}, and f′(z) = (y − wz)/2. ∎

At w = 4 the barrier f(0) − f(z*) is 0.327, and the time to cross grows like e^{0.327n}. This growth is a known result; its prefactor is open here.

**So strength is a best guess about many mutually supporting parts, with the last doubt left out.** One part fades; many hold for a very long time. Line (1) can say this because each pool's rates read the other pools. The cost: separate pools cannot say "all here or all there, I do not know which". One pool must learn to stand for *which*, with low rates. It can.

### 3.5 Three things that FB1's one speed ties together

One conversion table M (rows: what was held; columns: what is held after) separates:

- **Certainty:** is each row concentrated on one column?
- **Memory:** do the rows differ from each other?
- **Readiness:** how far is a row from "stay as you are"?

| What happens | Certainty | Memory |
|---|---|---|
| nothing | kept | kept |
| an unexplained chance of change | lost | lost |
| an explained change that depends on what was held | kept | kept |
| an explained change that ends the same for all | kept | lost |

An explained change carries her across. An unexplained one only blurs.

### 3.6 Which question can a slow graded state not answer?

*What does this act do, given what she held?* In a slow state whose speeds and pushes come only from the input (FB1 with W = 0, or a diagonal state-space model), the new lead of i over j depends only on their old lead and on the act: y′ = e^{−ρ}y + (1 − e^{−ρ})(u_i − u_j). It cannot take 1 to 2 and 3 to 4 in the same act, because what was held in 1 or 3 never reaches the lead of 2 over 4. The table does this at once. ∎

A read can repair one such act afterwards. For a string of acts in a hidden stretch, the read would have to work out the whole chain. That is where a slow state fails.

**A smaller difference.** Take telling at strength 1 per second and stays of ten minutes (λ = 1/600). A long certain past gives y = ln 600 ≈ 6.4, and contrary telling overturns it in about 6.4 − ln 2 ≈ 5.7 s. A leaky state with the same slow fade for small leads needs 300 ln 2 ≈ 208 s. But a leaky state that is slow only while the person is hidden escapes this, so I do not rest the claim on it.

## 4. Training data and objective

**Data.** The Seamless Interaction train split: both people every 100 ms, single recordings, never joined in time. Each person in turn takes her place.

**Objective.** CCFB2's equation:

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\big[-\log p\big(Y^{r}_{t,h}\mid \Phi_h(s_t;\,x_{\setminus H})^{r},\ \eta_E\big)\big]
$$

Mostly one person is hidden. η_E sums up r's other recordings, or other people on the same prompt. Here Φ_h is lines (1) and (2) run for a time h. (The E under the expectation is CCFB2's evidence, not line (2)'s table.)

**One change: the read is not told h.** If it were, a frozen state would do: the read could learn "this was held, h ago, so by now perhaps half". Fading must happen in the state, or it is not hers. The time has already passed inside Φ.

**Why training would find the parts**
- **E and D first,** from the ordinary 2–30 s forecast. Once the state leans, L has a first-order gradient.
- **The unexplained rate** comes from how sure forecasts may be at different h. Too low a rate is confidently wrong, too high throws away what is known. Neither freezing nor strength is free.
- **Explained change** comes from hiding r alone. If his acts set her rate of leaving at λ(ξ), with mean λ̄, knowing his course is worth at most E[λ ln(λ/λ̄)] per second, reached only if her changes could be seen directly. (This is the gain in likelihood between two point processes; the terms −λ + λ̄ average to zero.) *Example:* acts that make leaving nine times as likely, a tenth of the time, are worth about half a nat per change. So the pay is per change, and rare changes teach little.
- **With both hidden,** the mark must raise the rates to roughly their average over what he may be doing. So "unexplained" is a property of what was seen, not of her.

**A stay longer than a recording can be learned here, as an average.** For a constant rate, n endings in a total time T give the likelihood λⁿe^{−λT}, best at λ = n/T. Cut recordings do no harm: "not over yet" is counted correctly. *Example:* 1,000 hours of people in a condition that lasts ten hours would show about 100 endings, so about 10 % error. This answers CCFB2's first objection to FB3 for rates, though not for courses. Two limits:
- that hour six ends as readily as minute two is **form**, never seen;
- a condition that lasts a whole session is taken by η.

**What it pays for beyond others**
- *Beyond a portrait:* η has the portrait already. What remains is what this recording changed.
- *Beyond a frozen state:* his acts while she is hidden.
- *Beyond a slow graded state:* only 3.6, acts whose effect depends on what she held. **If people show few of these, a gated slow state will do as well.** That is the main doubt.

**What training would do with the c-columns.** By 3.3, a pool's reading of *itself* should stay near zero if the pools have enough quantities. Its reading of *other pools* is paid where parts support each other. If a pool's self-column does grow past the threshold, there are three explanations: too few quantities, conditions always plain to see, or a belief of the wrong kind. I looked for a common case that pays it. A mix of settled and unsettled stays does not fit: with two quantities, self-influence makes clear leads fade *relatively* faster than faint ones for 0 < w < 6 (to second order in z), while such a mix needs the reverse. (The relative fade is 2λ[cosh(wz/2) − sinh(wz/2)/z], whose z² term is w²/8 − w³/48.) Two extra quantities fit it.

**What would go wrong first**
- Windows of 0.8 s overlap, so the same telling is counted up to eight times. E must learn to be small.
- Turn-taking will take some pools.
- A shared scene looks like his influence; η from the same prompt removes part of it.

## 5. When she lives by it

A best guess that fades sounds like a weak self. It need not be. Suppose her next moment is drawn from her own forecast, and she hears herself, as she hears him (v = 1), with E matching what the read believes. Drawing each moment from the forecast and conditioning on it gives, by the chain rule, a draw from the whole learned law. So her course is that of someone who *has* a condition, keeps it for the learned time, and changes when moved. **She is firm because she acts on her guess and hears that she did, not because the guess feeds on itself.** Without hearing herself she would fade to an average. This is a property of the form. It needs a read of the very next moment, and nothing here trains her acts through his response.

**A real absence.** σ_a is untrained, and is the operator's `own.time`. At 0 everything stands exactly, shades included. At 1 an absence is a hidden stretch, and rates learned in minutes would wear most things down overnight.

## 6. What could no training result ever show?

- **A stay whose end nears with a fixed schedule.** One quantity forgets how long it has been held. Several in a row can count roughly, but five are few. FC3's subject.
- **His behaviour as a sign of her condition.** It can move her shares, but is never weighed as telling. This is form, so that "he smiles, so she smiles" does not pass as evidence.
- **That one person is moved more than the other.** All weights are shared. Showing it needs numbers for the pair, from a learned start (FB5, CCFB3). I left them out and claim nothing.
- **An exact standstill in company.** Rates are never zero. The recordings could not show one anyway: below about 1/T nothing separates slow from never.
- **Doubt shared between pools.** Each pool keeps its own (3.4).

Holding as strength, giving way, one-way succession, and fading are all open. A need is not served here (Principle 6).

## 7. How it differs

- **Attention** weighs stored moments. This stores none. Its table is written by the moment and applied to what is held.
- **State-space models.** With zero c-columns, the unnormalised state *is* linear with an input-chosen matrix. So this is a positive, normalised state-space model with **full** tables inside each pool, where the common ones are diagonal. Merrill and others show that common ones cannot follow chains of permutations at fixed depth, and that an input-dependent matrix can. The c-columns leave this class.
- **Memory networks** address slots. None here.
- **Gated networks** can imitate all of this. What is gained is that how firmly she holds is a readable rate.
- **FB1.** Same number of assignments, same resting places in silence. Gained: the exact best guess, telling apart from changing, and results that do not depend on how a steady hidden stretch is cut (with zero c-columns). Lost: its region that no step ever leaves, and its cancelling of the one-way part.
- **FA5.** Conversion between quantities returns, now free of symmetry, and with telling kept out of it.

**Close relatives, plainly.** With zero c-columns this is Bengio and Frasconi's **input-output hidden Markov model**, run as a filter, in several pools that read each other. The two-quantity law is that of **Glaze, Kable and Gold** (2015): near-linear leak for small leads, a ceiling for large ones. They also find that a plain leak comes close when evidence is weak, which supports my doubt in §4. Murphy and others (2021) relate the same law to recurrent dynamics in cortex. That many-part systems have one resting law while their large limit has several is well known (Journel and Le Bris).

**What I believe is new,** after a short search: one trained table in which the best guess and FB1's strength are two settings; the argument that forecasting pays the first and not the second, with 3.4 as the exception; and firmness in living without strength (§5). Each is a small step from known results.

## 8. Open

1. Do people's acts change each other in ways that depend on what was held, often enough to beat a gated slow state?
2. When pools read each other, two rests can appear that the exact joint guess would not have. How much false firmness does this bring?
3. Stability of FB1's rests under this movement when influence is one-way.

## Sources

Read in part: [Glaze, Kable and Gold 2015, eLife](https://pmc.ncbi.nlm.nih.gov/articles/PMC4584511), through a page summary of its first part. Only as abstracts or search extracts: [Bengio and Frasconi 1994](https://papers.nips.cc/paper/1994/hash/8065d07da4a77621450aa84fee5656d9-Abstract.html); [Murphy and others 2021](https://link.springer.com/article/10.1038/s41593-021-00839-z); [Merrill, Petty and Sabharwal 2024](https://proceedings.mlr.press/v235/merrill24a.html); [Journel and Le Bris 2025](https://arxiv.org/pdf/2502.06429); [Veliz-Cuba, Kilpatrick and Josić 2016](https://www.colorado.edu/amath/sites/default/files/attached-files/velizcuba_siamrev16.pdf), who derive best guesses in changing surroundings. From memory: gain in likelihood between point processes, uniqueness of a chain's resting distribution.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
