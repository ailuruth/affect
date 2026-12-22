# FB4: portrait and condition

Designer FB4, round FB, 2026-12-22. Builds on FA5 (the reaction network with an energy) and on the objective in section 3 of CCFA2.

**The idea.** One mismatch, between how a person is now and what she already accounts for, moves two things. The **condition** c moves quickly and can rest only in a few places. The **portrait** P moves ever more slowly, can rest anywhere, and is a *map* (how he answers her), not a place. Both go down the same energy. The main result: after long steady company, what stays out of the portrait is exactly what the condition could hold by itself. **If she can hold nothing, every lasting mood of his ends up as his character.**

## 1. The operation

For person r (he or she), with c̃ = c − 1/5:

$$
\textbf{(1) mismatch and pull}\qquad e^r_t=v^r_t\big(\xi^r_t-P^r_{t-1}z^r_t-W\tilde c^{\,r}_{t-1}\big),\qquad m_t=W^{\top}e_t+U\,(v_tP_{t-1}z_t)+G^{\top}G\,\tilde c_{t-1}
$$

$$
\textbf{(2) two movements}\qquad c_t=\big(I+\Delta t_t\,L(k_t,m_t)\big)^{-1}c_{t-1},\qquad P^r_t=P^r_{t-1}+\frac{v^r_t\Delta t_t}{N_0+N^r_t}\;e^r_t\,z_t^{r\top},\qquad N^r_t=N^r_{t-1}+v^r_t\Delta t_t
$$

$$
\textbf{(3) read}\qquad p\big(Y_{t,h}\big)=D_\theta\big(c_t,\ P_t,\ \xi_t,\ h\big)
$$

**Honest count: seven assignments** (e, m, L, c, P, N, read). L is FA5's conversion: the rate from quantity j to a neighbour i is k_ij e^{(m_i − m_j)/2}, and L collects these with the outflows on the diagonal. In m, W acts on each person's own row; U and G act on both rows at once, so his portrait can move her condition.

**In words.** She explains how he is now in two ways: by how he usually answers someone who behaves as she does now (Pz), and by the condition she takes him to be in (Wc̃). What neither explains is e. It pulls the condition towards one that would explain it, and it corrects the portrait a little. The more time she has spent seeing him, the smaller that correction. Her own row runs on the same law, so she has a portrait too: how she usually is.

**What follows directly.** The same quietness means different things in different people. In someone always quiet, e is small and nothing moves. In someone usually lively, e is large and the condition moves.

## 2. What is learned

- **State.** c: 8 pools of 5 positive numbers, each pool summing to 1, four pools per person. P: one 32 × 8 table per person. N: one number per person, the time that person has been seen.
- **Input.** ξ: 32 numbers per person, a learned summary of the last 0.8 s. z: a constant 1 and 7 bounded learned features of *the other person's* summary. The constant column of P says how he usually is; the other seven say how he usually answers. v is 1 when a person is seen and 0 otherwise. A separate mark says whether an unseen person is there but hidden, or not there.
- **Shared parameters.** W (32 × 20): what a condition looks like. U (40 × 64): what the portrait itself does to her condition. G (16 × 40, zero mean inside each pool). A small network giving the speeds k, which may reach zero. N₀, the seconds of company below which a portrait is not trusted. The features z, the encoder and the read.
- **Per person, never trained by gradient:** only P and N. They grow by line (2).
- **Output.** A distribution over how both people are, on average and in spread, over a later half-minute.

**Why W appears twice.** The same W says what a condition looks like and, transposed, which condition an appearance points to. This is Principle 3 in one matrix: he is read by inverting what she would show herself. It also follows from the energy below.

**Why U is there.** Without it, whatever is usual for him could never move her: a constantly warm person would leave her where a constantly cold one does. That would be a law about people. With U = 0 she is fully used to him. With U = Wᵀ the portrait cancels out of m and nothing is discounted. Training may choose anything between or beyond.

## 3. What separates them, by form

Three differences are in the equations. Neither part is named or labelled there.

| | Condition c | Portrait P |
|---|---|---|
| Where it can rest | a few isolated places | anywhere: every P is at rest once e = 0 |
| What it does to the account of him | shifts it the same way whatever she does | changes *how he answers* what she does |
| With nobody there | goes on by its own law, if her time runs | stands exactly still, for any length of time |

**A. One energy.** While he and she stay as they are, and with U = 0, let

> F(c, P) = Σ c log c + ½|e|² − ½|G c̃|².

Then −∂F/∂c = Wᵀe + GᵀGc̃ up to a constant, which is m. And −∂F/∂P = e zᵀ, which is the write. So for small steps both movements lower F. In company the steps are a tenth of a second. With nobody there, e = 0 and FA5's R2 and R3 apply unchanged, with their any-length steps. ∎

**B. What a long sitting leaves out of the portrait.** *With U = 0, in steady company, the stable resting pairs (c, P) are exactly those where c is a condition she could hold with nobody there and Pz = ξ − Wc̃.*

*Proof.* P is at rest only if e = 0. Then m = GᵀGc̃, the pull with nobody there. For stability: since z is not zero, Pz can take any value, so for every c the smallest F over P is at e = 0. What remains is F₀(c) = Σ c log c − ½|Gc̃|², the energy of c alone. So strict minima of F, seen as a function of c and Pz, are strict minima of F₀, and the reverse. The portrait's step falls only as 1/N, whose sum has no limit, so P does arrive. ∎

Two consequences:

- **If nothing can be held** (largest eigenvalue of GᵀG below 2, FA5's R4), F₀ has one minimum, the even split. Then c̃ → 0 and Pz → ξ: *all* of today becomes portrait. Every leaking memory has this fault. A leak needs a lasting mismatch to stay away from its rest, and a lasting mismatch is what writes the portrait.
- **If a condition can be held** and today is exactly what his portrait and that condition predict together, then e = 0 and nothing is written, however long it lasts. If today is a *shade* of a condition, the difference does wear in.

So holding and separating are the same ability. This is a second reason to learn strength, beside FA5's: it keeps the portrait clean for other days.

**C. Being in no condition must also be possible.** Above strength 5 the even split is unstable. She would then have to put an ordinary person into *some* condition, and the portrait would drift to cancel it. The two would stand in for each other after all. The remedy is already in FA5's form. In one pool with GᵀG = 4·I, "almost all in one quantity", with share s, is at rest when ln(4s/(1 − s)) = 5s − 1. The two sides are equal at s = 0.2, near 0.37 and near 0.885 (at 0.37: 0.85 against 0.85; at 0.88: 3.38 against 3.40; at 0.89: 3.48 against 3.45). The curvature of F₀ is positive at the first and last (at the even split 5 − 4 > 0), and the middle one is the pass. So the pool has **six** stable states: five conditions, and none. A faint leaning fades and only a strong one is held. This also answers CCFA3's objection that in FA5 a faint leaning at goodbye must grow. It uses four of the 16 patterns per pool. Training must find this range of strength; the form does not force it.

**D. With U.** At rest e = 0 still holds, so Pz = ξ − Wc̃ and

> c = softmax( Uξ + (GᵀG − UW) c̃ ) in each pool.

A portrait that acts on her condition therefore changes how firmly today is held in long company: by −UW, which can weaken or strengthen it. For U = Wᵀ (each row on itself) the condition behaves as if there were no portrait. I have not proved stability for U ≠ 0, because then the two movements no longer share one energy.

**E. What remains ambiguous.** On the first day "he is like this" and "he is like this today" cannot be told apart from the constant column, by this or any other operation. Only another day tells. Within one sitting the other seven columns can be told apart, because they change with what she does and a condition does not.

## 4. How the lasting part grows over a life

Take the constant column alone, and let y be what is left of him after the condition is explained.

**Growth.** Line (2) gives exactly P = Σ yΔt / (N₀ + N): a running average that starts at nothing. Every second of being together weighs the same, whenever it happened. A meeting of length T, whose y differs from the portrait by g, moves it by g·T/(N₀ + N + T). The first evening can shape the portrait; one evening after ten years hardly does. Yet it never freezes, because the steps still sum without limit.

**The trust N₀ has a best value, and training is paid to find it.** Let people differ with variance V, and let one person's days differ with variance D in what the condition leaves unexplained. For m meetings of length T, the best linear guess of the person is the mean of y times m/(m + D/V). The operation gives the mean times mT/(N₀ + mT). These agree for every m exactly when

> **N₀ = T·D/V**, and the remaining error is V·D/(mV + D). ∎

(Quick jitter inside a meeting is neglected.) So a better account of today makes D smaller, and he becomes known in fewer meetings. *Example:* with V = D, one meeting leaves half the uncertainty; if the condition explains three quarters of D, it leaves a fifth.

**If he changes for good** after N₁ seconds together, the new way has weight (N − N₁)/(N₀ + N). Half the correction takes as long as the time before it, plus N₀. Meanwhile e stays large and goes on moving the condition: she keeps finding him "unlike himself" until the portrait has followed.

**With all eight columns** the average is not exact. Two writes then commute only up to a term of order 1/N², so order matters a little early on and hardly later.

## 5. Training data and objective

**Data.** Seamless Interaction, both people. The repository's notes count, in the main release, 1,316 people in 2,000 two-person sessions, so about three sessions each on average. Naturalistic participants meet up to ten different partners.

**Objective.** The likelihood of Y, the means and spreads of both people's features over a half-minute, with three kinds of question:

$$
\mathcal L=-\,\mathbb E_A\log p\big(Y\mid P^{\text{other}}\big)\;-\;\mathbb E_B\log p\big(Y_{t,h}\mid \Phi_h(c_t),P^{\text{other}}\big)\;-\;\mathbb E_C\log p\big(Y'\mid c_t,P^{\text{other}}\big)
$$

- **P^other** is built by line (2) from that person's *other sessions*, from none to all of them, in random order. While a question is asked it stands as it was. The rest of the operation is unchanged.
- **A** asks about a session before anything in it was seen, with c at the even split. It trains the portrait, N₀, z and W.
- **B** hides everything for a true time h inside one recording, marked "there but unseen", and asks about what follows. Φ_h is the operation's own step.
- **C** asks about another recording Y′ of the same session. Order and time between are unknown, so no step is taken and none is claimed.

The ordinary 2–30 s forecast stands beside these. The ratios are settings.

**What it pays for beyond a portrait.** CCFA2 needed a separate summary of who the people are. Here the operation's own portrait takes that place. For the best read, A pays I(P; Y). B and C pay I(c; Y | P): exactly what the condition says about later *beyond the portrait*. Given who he is, a portrait from other days contains nothing about today, so it cannot earn what B pays.

The other direction is weaker, and I say so. A portrait from two meetings is incomplete, and the condition is still paid for the rest of who he is. By section 4 that rest shrinks as V·D/(mV + D). It is not zero.

**Why training would get there.**
- *From birth.* P starts empty and is an average, so gradients reach every past meeting with nearly equal weight and do not vanish. A pays at once. W gets a first-order gradient in B through Wᵀe, even with weak conditions.
- *Holding.* Strength is paid twice: in B, as in FA5, and through A, because a held condition keeps today out of the portrait (B in section 3). The second effect is indirect: it needs W and the conditions to be useful first.
- *Speeds may be zero.* I drop FA5's floor and random push, as CCFA3 asked. A slow pool can carry shades across a stretch and may be what training prefers in B. That would be a finding.

**The simpler solution training may prefer:** a large N₀, so one day hardly touches the portrait, and a slow graded condition with no held states. It earns most of the pay in A and B. What it loses is only speed in getting to know someone, and at two or three meetings each that loss may be small. **This is the main doubt.**

**What the recordings cannot teach**
- **Whether early or late days should weigh more.** A step a/(N₀ + N) would weigh a moment s as (N₀ + s)^{a−1}: early days for a < 1, late days for a > 1. But session order was not released. In random order equal weights win, so training would return a = 1 *because we do not know the order*, not because people do not change. I therefore fix a = 1 and call it form. It can be freed when she lives in real time.
- **Him today against him with this partner.** Most pairs meet in one session only, so the two are one here. In a life with one person, "with her" becomes part of his portrait.
- **Actors.** In the improvised part a portrait is of the actor across roles.
- **A real absence.** What it does comes from the form: the portrait stands still, and the condition follows its own pull at speeds these recordings do not train. Whether it moves at all is the operator's `own.time`.

The forecast never trains her own acts through his response. Nothing scores an expression of his.

## 6. What the form forbids

| No training result could show | Kept or freed |
|---|---|
| that the usual in him still moves her | freed by U |
| that early or recent days count more | form, for lack of dated data |
| that a portrait lasts only a fixed time | form: it is as old as the time together |
| that a condition changes how he *answers* her, not only how he is | form in e; the read may still learn it |
| that her condition moves her model of his more than the reverse | form, from GᵀG; FB1 and FB5 work on this |
| that his behaviour pushes her row directly | form: it reaches her through his condition, by G, with either sign (what is usual in him may reach her through U) |
| that portraits change while apart | form |
| that he has two lasting ways of being | form: one table per person; the conditions must carry the second |

Nothing here is a need, and nothing makes her act (Principle 6 is not served).

**What removal should show** (Principle 5). Without P, a usually quiet person is read as being in a condition every day. Without holding, portraits built on unusual days are wrong on the next one.

## 7. How it differs

- **Attention** over all stored moments can average them, so it could form a constant portrait, at the price of keeping the whole life. It has no state that holds, so nothing decides what is only today. Linear attention sums outer products like P, but writes everything, not what is unexplained.
- **State-space models.** With a slow and a fast linear part fed by one mismatch, the leaking part goes to zero in steady company and the slow part takes all: the bad case of B. A linear state has no second resting place to prevent it.
- **LSTM, GRU** can in principle learn something like this inside one state. They give no guarantee that the lasting part stands still in an absence or that a day's effect on it shrinks with time together.
- **Memory networks** store and address moments. Nothing here is addressed except by person.
- **Known relatives, stated plainly.** *Alone, neither half is new.* P is a delta-rule fast weight with an averaging step. c is FA5. The nearest whole is the two-rate model of motor adaptation (Smith, Ghazizadeh and Shadmehr 2006), where a fast and a slow process learn from error; both are linear and leaking there. The COIN model (Heald, Lengyel and Wolpert 2021) separates updating memories from expressing them, by inferring contexts. Predictive coding networks lower one energy by fast inference and slow learning. The disentangled sequential autoencoder (Li and Mandt 2018) has one latent per sequence and one per frame, with the sequence as the given boundary; here nothing marks where a day ends. Conditional neural processes average a context set in an order-free way. Latent state–trait theory in psychology makes the same division for questionnaires.
- **What I believe is new:** the join in which a *holding* state and a lasting map share one energy, and result B. My search was short, so this is not a claim of priority.
- **FA5:** same conversion. New are the mismatch in place of the raw push, the portrait and its growth. FA5 with P = 0, U = 0 differs only in that a condition already accounted for stops pulling, which weakens holding in company by WᵀW and leaves it unchanged alone.

**Limit.** The portrait is linear in z: 256 numbers. It keeps habits of manner and answer, no event and no story.

## 8. Open

1. Do these people differ from day to day in a way that conditions *shared by everyone* can explain? If the unusual day is unusual in its own way for each person, W cannot catch it and it wears into the portrait.
2. Stability with U ≠ 0, and with conditions that hand over to one another.
3. How often a wrong first division (portrait wrong one way, condition the other) corrects itself after a few days. Result B allows such pairs at rest within one sitting. Only days in other conditions undo them.
4. Her own portrait grows from her own acts. It may confirm itself. Whether that is temperament or a trap is not shown.

**Sources.** Known only from abstracts or search summaries, not read in full: Smith et al. 2006 (PLoS Biology); Heald et al. 2021 (Nature); Li and Mandt 2018 (arXiv 1803.02991); Tschantz et al. 2023 on hybrid predictive coding; Irie and Gershman 2025 on fast weights (arXiv 2508.08435); papers on neural processes. From memory: latent state–trait theory. The data counts are from research/seamless-interaction.md, not checked against the release.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
