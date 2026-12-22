# FC4: one law of lasting change

Designer FC4, round FC, 2026-12-22. Builds on FB4 (portrait), FB5 (influence between two people) and FB6 (memory of her change), written in FB1's movement.

**The idea.** Each person has one lasting table. It says how that person is, given how the other one is. It learns only from what neither the present state nor the table itself had accounted for.
- Its first column is the portrait.
- Its other columns are the influence of the partner.
- What it learns from *is* her change, plus something FB6 could not see: **the support that being where she is has needed**.

**The answer to the brief.** Portrait and influence become one matrix at little cost (section 4). The memory of change survives in half: the change is still written, but the special weight of a moment that tips her is lost. What kept her steady does count, and no extra number is needed for it.

## 1. The operation

r is a person (hers ∘ or his •) and r̄ the other one. The key is κ^r = (1, c^{r̄}_{t−1}): a constant, and the other person's row.

$$
\textbf{(1) account}\qquad e^r_t=v^r_t\big(\xi^r_t-Vc^r_{t-1}-M^r_{t-1}\kappa^r_t\big),\qquad m^r_t=B\,e^r_t+W\,c^r_{t-1}+U\,M^r_{t-1}\kappa^r_t
$$

$$
\textbf{(2) change}\qquad
\begin{aligned}
c^r_t&=\mathrm{softmax}\big(e^{-\rho^r_t}\log c^r_{t-1}+(1-e^{-\rho^r_t})\,m^r_t\big),&\rho^r_t&=\Delta t_t\,[S\chi(\xi^r_t,\omega^r_t)]_+\\
N^r_t&=N^r_{t-1}+g^r_t\,\kappa^r_t\kappa^{r\top}_t,\quad M^r_t=M^r_{t-1}+g^r_t\,e^r_t\,\kappa_t^{r\top}(N^r_t)^{-1},&g^r_t&=v^r_t\,\Delta t_t\,e^{\gamma(\xi^r_t,\,c^r_{t-1},\,c^{\bar r}_{t-1})}
\end{aligned}
$$

$$
\textbf{(3) read}\qquad p\big(Y^r_{t,h}\big)=D\big(c^r_t,\ M^r_t,\ h\big)
$$

**Honest count: eight assignments** (e, m, c, ρ, N, M, g, read), one above the aim. With every moment counting alike, g is only the time seen and the count is seven. The eighth is the learned weight this row asks for.

**In words.** A person's look now is explained in two ways: by the condition the person is taken to be in (Vc), and by how this person usually is when the other is as now (Mκ). What neither explains is e. It moves the state quickly and the table slowly.

N is the evidence. FB4 and FB5 each kept a number for time together. Here it is a matrix: **how much has been seen of each kind of moment.**

**The three marks.** ω is seen, hidden or absent, and the speed reads it. v is 1 only for a person who is seen while both are there. With v = 0, both e and g are zero, so the table stands exactly still. A hidden person's row is still moved by the other through UMκ.

## 2. What is learned

- **State, per person:** c, four pools of five shares, each pool summing to 1. M, 32 × 21. N, 21 × 21, positive definite.
- **Input:** ξ, 32 numbers for the last 0.8 s of that person, zero when not seen.
- **Shared by everyone:**
  - V (32 × 20), what a condition looks like.
  - B (20 × 32), how the unexplained moves a row.
  - W (20 × 20), free, how a row acts on itself.
  - U (20 × 32), how the lasting part moves a row.
  - S with the small network χ, giving one speed per pool. Its birth values are spread from about a second to minutes.
  - γ, a small bounded network: which moments count.
  - The read D.
- **The starting table M⁰ and starting evidence N⁰, both learned.** M⁰ is how people in general move each other, so strangers need not begin untouched (CCFB2, CCFB3). N⁰ says, for each direction, how much evidence it takes to depart from people in general.
- **Per person, never trained by gradient:** only M and N, by line (2).

The influence on r is A^r = U M^r without its first column. A^∘ and A^• come from two different tables, so one person can be moved more than the other, and in any direction. FB5's shared channels and their mirrors are not needed. Where N⁰ is large the table hardly moves. The few directions where it is small do the work of the channels.

## 3. What can be shown by hand

[·] means "minus its mean inside each pool".

### 3.1 The table is two sums

$$
M_t=\Big(M^0N^0+\textstyle\sum_s g_s\,y_s\kappa_s^{\top}\Big)\Big(N^0+\sum_s g_s\,\kappa_s\kappa_s^{\top}\Big)^{-1},\qquad y=\xi-Vc
$$

*Proof.* M_tN_t = M_{t−1}(N_{t−1} + gκκᵀ) + g(y − M_{t−1}κ)κᵀ = M_{t−1}N_{t−1} + g yκᵀ. Add up. ∎

- It is a weighted least-squares fit. For given y and κ, order does not matter, which suits recordings whose order was not released.
- With the constant column alone it is FB4's portrait with CCFB3's weight: (n⁰M⁰ + Σgy)/(n⁰ + Σg).
- *A repair of FB4 and FB5.* A step of 1/(time together) is an exact average only for a constant key. Along a direction in which the key varies with mean square σ, such a step reduces the error only like N^{−σ}. Shares vary little, so influence would hardly be learned. The matrix N removes this.

### 3.2 One value contains her change and what kept her

**Claim.** At every step, for any W and any step length, in each pool with ρ > 0:

$$
[\,B e_t\,]=\underbrace{\frac{[\log c_t]-[\log c_{t-1}]}{1-e^{-\rho_t}}}_{\text{how she moved}}\;+\;\underbrace{[\log c_{t-1}]-[Wc_{t-1}]}_{\text{the support being here takes}}\;-\;\underbrace{[\,U M\kappa\,]}_{\text{already accounted for}}
$$

*Proof.* Line (2) gives [log c_t] − [log c_{t−1}] = (1 − e^{−ρ})([m] − [log c_{t−1}]). Put in m and solve for Be. ∎

*Support* is the pull needed to stay in c beyond what c gives itself. It is zero exactly in the conditions she could hold alone.

So the table learns from FB6's change and from what held her, both corrected for what was already known. Three cases:
- **She holds it alone, and nothing moves:** Be + UMκ = 0. Holding by herself is credited to nobody.
- **He holds her there:** nothing changes, so FB6 writes nothing. Here the support is not zero, and it is written until the table provides it.
- **She was shaken, then calmed in the same context:** FB6 writes nothing net. Here the changes still cancel at constant speed, but the support needed along the way stays in the sum.

**The exchange rate is not free.** CCFB3 proposed writing Δlog c + λΔt log c with a learned λ. The identity gives λ = ρ, for small steps, and measures the level from where she would hold herself. A change counts as much as the same amount of support lasting 1/ρ. In a fast pool that is about a second, in a slow pool minutes.

**What the state does not see.** Be has 16 free dimensions (four in each pool) and e has 32. The rest of e is written too. It describes the person without having moved the row. "It moved me" and "it moved him" are kept apart, because each person has a row and a table (CCFB3's repair of FB6).

### 3.3 Where long company ends

**Claim.** Let the input and the partner's row be steady and r be seen, with g bounded above zero. The state and table rest only if e = 0. Then

> Mκ = ξ − Vc and **[UMκ] = [log c] − [Wc]**: the lasting pull is exactly the support she needs there.

*Proof.* κ contains 1 and N is positive definite, so the write is zero only if e = 0. Then m = Wc + UMκ, and rest means [m] = [log c]. ∎

FB4's result B is the case U = 0: no support is possible, so she rests only where she could rest alone. FB4 has a full stability proof there, for steady partners, B = Vᵀ and mutual W. For general U the resting half holds, and the following about stability.

**Familiarity turns B into U.** For steady κ, let s₀ = κᵀ(N⁰)⁻¹κ, let G be the weight collected, and f = Gs₀/(1 + Gs₀). With M⁰κ = 0 and steady y, the table accounts for the share f of y, so

> total push = B(y − fy) + U f y = **[(1 − f)B + fU] y**.

- *With someone new,* she is moved through B. The state acts on itself with W − BV.
- *With someone long known,* she is moved through U, and that matrix is W − UV.
- *With the person unseen,* the table fixed and the partner steady, it is W.

**A necessary condition for lasting company.** Let the table be slow against the state, and let C⁻¹ = diag(1/c) on differences within pools. If the state is stable for a fixed table, the pair can stay stable only if

> det(C⁻¹ − W + UV) > 0.

*Proof.* Write K = C⁻¹ − W + BV. A change δp of p = Mκ gives δc = K⁻¹(U − B)δp and δe = −(I + VK⁻¹(U − B))δp, while dp/d ln(1 + Gs₀) = e. The determinant of the bracket is det(C⁻¹ − W + UV)/det K. If it is negative, one direction grows. ∎ This is not sufficient when influence is one-way: a pair of directions may start to turn. That is open.

### 3.4 One comparison replaces FB6's free sign

Let a kind of moment return, pushing by y each time. By 3.3 its effect goes from By towards Uy. Direction by direction:

| U against B | A returning moment |
|---|---|
| zero | stops moving her |
| smaller | moves her less, but never not at all |
| equal | moves her as on the first day |
| larger | moves her more |
| opposite sign | ends by moving her the other way |

If the kind comes without its push (y = 0), what remains is (U − B)Mκ. FB6 had these regimes in its gain ρ, but there "more" grew geometrically up to the memory's bound. Here it ends at Uy. No regime is chosen by the design.

### 3.5 Ten years do not close her to what is new

CCFB3 found a law in FB4: after ten years, no evening can count for more than its minutes. With N a matrix, this holds only for *kinds of moment already lived*.

**Claim.** Let N⁰ = n₀I, and let there be unlimited evidence at one key κ₁. For a second key κ₂ at angle θ to it, what is still unexplained falls after weight G as

> n₀ / (n₀ + G|κ₂|² sin²θ),

and what the table says about κ₁ does not move.

*Proof.* As evidence at κ₁ grows, N⁻¹ → (I − κ₁κ₁ᵀ/|κ₁|²)/n₀, so κ₂ᵀN⁻¹κ₂ → |κ₂|² sin²θ/n₀. The first part follows as in 3.3. The answer at κ₁ moves in proportion to κ₂ᵀN⁻¹κ₁, which tends to 0. ∎

*Example.* Four pools, each almost wholly in one quantity, and one pool switched: |κ|² = 5, cos θ = 4/5, so |κ₂|² sin²θ = 1.8. The ten years do not appear in the formula.

So one evening in which she was as he had never seen her can teach how he is *then*, and leave the usual untouched. If he changes for good in ordinary moments, that is still learned slowly.

### 3.6 Which moments count: what training will make of g

Take the constant column. Let y be the person's own value (variance τ² across people) plus independent noise with variance D(moment). The best linear guess weights each moment by 1/D, with n⁰ = 1/τ² (Gauss and Markov; the credibility rule CCFB1 pointed to).

So **g will learn which moments tell most about other moments with this person.** That is reliability, not importance. The two may differ: the moment that mattered most may be the least typical. γ can read whether her fast and slow pools disagree, that is, whether she has just been moved. Training *may* therefore weight such moments up. It will do so only if they foretell more.

### 3.7 What was there just before

FB6 used a separate trace of the last seconds. Here pools have different speeds. A slow pool with little pull on itself is such a trace of what drives it, and the partner's slow pools are part of the key. "He was so a moment ago and is not now" is the difference between a slow and a fast pool, which lies within reach of M's columns. No trace is added. The reach is at most the slowest pool.

### 3.8 The law of holding between two people still stands

With both unseen, the tables are fixed and m^r = Wc^r + A^r c^{r̄} + a constant. This is the form for which CCFB3 proved its identity: for steady conditions and positive speeds, neither the one-way part of W, nor the lean, nor the opposition between A^∘ and (A^•)ᵀ appears in the law by which the pair returns to a resting place. The proof uses only fixed matrices, so it carries over.

## 4. Which of the three uses survive

| Use | In this law | Lost | Gained |
|---|---|---|---|
| **Portrait** (FB4) | first column | the partner's raw features as key; she answers his row, not his face | a weight on moments; stiff only where lived |
| **Influence** (FB5) | other columns | the smallness of 16 numbers | a learned start; free lean and direction for each pair; learned as exactly as the portrait |
| **Memory of change** (FB6) | inside the value | see below | what kept her steady; bounded growth |

**What is truly lost of FB6.** There, a tiny push that tips her over a pass is credited with the whole jump. Here she does the rest of the way by her own law. In 3.2 the movement and the (then negative) support cancel, so if her look follows the condition only the push is written. The table can learn "this pushed her", not "this was the moment that changed her". CCFB3 had already shown that in FB1's movement the ratio between such weights is bounded except at a real crossing. That exception is what goes. Only g could bring part of it back.

**Portrait and influence share credit.** While the partner's row does not vary, the two cannot be told apart. With N⁰ = n₀I, a write is divided among the columns in proportion to κ. How he is and how he is *with her as she is* separate only once she has been different with him.

## 5. Training data and objective

**Data.** Seamless Interaction, both people every 100 ms, in uncut recordings.

**Where the tables come from.** By 3.1 a table is two sums. Each other recording of a person is run from M⁰ and its sums are added, with no order needed. State is never carried from one recording to another. Inside the recording being asked about, the law simply runs on from there.

**Objective.** CCFB2's one equation. The table now takes the place of the outside summary of who r is:

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\Big[-\log p\big(Y^{r}_{t,h}\ \big|\ \Phi_h(s_t;\,x_{\setminus H})^{r},\ \eta_{\text{scene}}\big)\Big],\qquad s_t\ \text{holding}\ M,N\ \text{built from}\ E
$$

E is a random number of the person's other recordings. η_scene is what other people did under the same prompt, so that a shared scene is not paid as influence. The read never sees the visible partner.

**What each question teaches**
- *Nothing seen yet:* the first column, N⁰ and g. The amount of evidence varies, so how much to trust it, and in which direction, is itself scored.
- *One person hidden, the other visible:* the influence columns and U. M⁰ gets a first-order gradient from every recording. A slow or frozen state fails here.
- *Both hidden:* W, and the pull UMκ that remains.
- *Later moments of one recording:* what this recording changed.

**What it pays for that a portrait or a slow graded state does not give.** A portrait is one column: it cannot say that *this* person rises when the partner rises and *that* one falls. A slow state only adds to the pull. Here a slow quantity multiplies the partner's row, so the pull towards the same visible partner can have opposite signs in two pairs.

**Why training would reach it.** A table is a ratio of sums, so every past moment is reached directly, with no fading through time. The first column pays from the first step. γ starts at zero, where all moments count alike, and has a first-order gradient as soon as moments differ in reliability.

**The simpler solution, and the main doubt.** N⁰ may become very large in all directions but the constant one. Then everyone is moved in the same way (M⁰), people differ only in how they usually are, and the "one law" is FB4's portrait beside one shared influence. With about three sessions per person this may well be the best forecast. It would be a finding: *people differ in how they are, not in how they are moved.*

**What the table is a table of.** Built from sessions with other partners, it says how a person answers *anyone* who is as the partner is. Built from the same session, it also holds the day and the pair. So I do not call it a relationship. In a life with one person the difference disappears.

**For a real absence,** the form alone says that the tables stand still while each row, if `own.time` lets it move, goes on being pulled by the table and by her picture of the other, at speeds these recordings never train.

When she lives with him, the forecast never trains her own acts through his response. Nothing scores an expression of his.

## 6. What could no training result show, because the form forbids it?

| Forbidden | Why |
|---|---|
| Early days counting more than late ones, or the reverse | form; there are no dated data |
| Each *day* counting alike, however long | form; a long evening counts by its length |
| A moment that takes evidence away | form; N must stay positive |
| Answers that depend on r's *own* condition | form. Such a column would let the table hold a condition by itself, and the support in 3.2 would no longer mean help from outside |
| That one person holds more firmly than another when alone | follows from the last; **a law about people**, and the most serious here |
| That one person grows used to things more completely than another | **a law about people**: B and U are shared. How *fast* may differ, through g |
| Lasting change while apart, including by her own acts alone | form, by v |
| Being moved by something in him that leaves no trace in her picture of him | Principle 3, as in FB5 |

**A look that no condition can match.** The state and the lasting part must together explain the look. V only describes conditions common to all, so a person's peculiar face goes into the table, where it belongs. With U ≠ 0 it could also pull the row; training must learn to give such directions no weight in U.

**Principles.** One value drives both lasting parts (10). Rows, V and B are shared, so he is read by her own law (3). Principle 6 is not served.
**What removal should show** (5):
- *A number in place of the matrix N:* after long company, a new kind of moment is met with the usual expectation, and the usual is spoiled by it.
- *Without the influence columns:* a hidden person no longer follows the visible one beyond what M⁰ gives.
- *With U = 0:* she ends in long company only where she could be alone.

## 7. How it differs

- **Attention.** Mκ is linear attention over all past moments, with keys κ and values y, corrected by the inverse of what has been seen. Softmax attention over the whole stored past could compute it. The gain is fixed size and exact sums, not power.
- **The nearest sequence model is MesaNet** (von Oswald and others 2025). Its layer keeps the same two sums, with an input gate and a forget gate, and solves the same regression. **As an update, line (2) for M and N is not new.** Differences: its values and keys are projections of the current token, and its penalty pulls towards zero. Here the value is what a *held state* failed to explain, the start M⁰ is learned, and the answer re-enters the state through a separate U. Results 3.2 to 3.4 rest on that loop.
- **The nearest learned prior is ALPaCA** (Harrison, Sharma and Pavone): features and a prior for Bayesian regression, trained over many tasks. M⁰ and N⁰ are that idea, with people as the tasks.
- **Kalman models of conditioning** (Dayan and Kakade 2000) also keep a matrix of uncertainty over associations. 3.5 is the same property, read for a long life with one person.
- **Adaptive observers in control** correct a state and its slow parameters by one error. This is the closest description of the whole.
- **State-space models** let the state fade linearly and have no resting place that decides what is written. **Memory networks** address slots; here nothing is addressed, and no single event can be recalled.
- **FB4, FB5, FB6:** see section 4.

**What I believe is new,** after a short search: the exact split of one correction into change, support and what is already known; the reading of familiarity as B giving way to U; and the use of one table for portrait and influence with evidence by kind of moment. I claim no new expressive power over a large enough gated network.

## 8. Open

1. Do people differ in *how they are moved*, beyond how they are, by enough to pay for the other columns?
2. Is there a stable pair of state and table for general U and one-way W? Only a necessary condition is shown.
3. Both tables learn at once, each with the other's row as key. Whether two people's tables can settle on a shared error is not worked out.
4. Does g learn anything beyond "seen clearly"?
5. Whether personal firmness (W per person) can be let in without the table becoming a second way of holding.

## Sources

Found by web search on 2026-12-22:
- [MesaNet, arXiv 2506.05233](https://arxiv.org/html/2506.05233v1): the layer's definition, through a machine extract of the first half of the page.
- [ALPaCA, arXiv 1807.08912](https://arxiv.org/pdf/1807.08912) and [Dayan and Kakade 2000](https://proceedings.neurips.cc/paper/2000/hash/eb1e78328c46506b46a4ac4a1e378b91-Abstract.html): search extracts only.

From memory, not looked up: recursive least squares, the Gauss–Markov theorem, credibility theory, adaptive observers. The counts of sessions come from the round's files, not from the release.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
