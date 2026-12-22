# FC6: openness

Designer FC6, round FC, 2026-12-22. Builds on FB5 (two people, one law) in FB1's movement, starting from CCFB3's law of holding.

**The idea.** How much a person is moved by the other depends on what that person holds now. Written as simply as possible, this is one product: *what I hold* times *what you hold*. That product can be read in two ways, and both are the same number:

- how open I am to you, given what I hold;
- how much what I hold is worth, given what you hold.

**So openness is strength lent by the other.** With constant influence, he can push her towards a place, but he cannot change how many places she has. With openness he can. Whether she can keep something then depends on him. Which thing she keeps depends on her own past.

## 1. The operation

r is a person, r̄ the other. ω is that person's mark: *seen*, *hidden* or *absent*. In a real absence both rows carry *absent*.

$$
\textbf{(1) pull}\qquad m^r_t=[\omega^r_t{=}\text{seen}]\,B\xi^r_t+b_{\omega^r_t}+W c^r_{t-1}+P\big((L^{\top}c^r_{t-1})\odot(Q^{\top}c^{\bar r}_{t-1})\big)
$$

$$
\textbf{(2) state}\qquad c^r_t=\mathrm{softmax}\big(e^{-\rho^r_t}\log c^r_{t-1}+(1-e^{-\rho^r_t})\,m^r_t\big),\qquad \rho^r_t=\Delta t_t\,\big[u_{\omega^r_t}+[\omega^r_t{=}\text{seen}]\,U\xi^r_t\big]_+
$$

$$
\textbf{(3) read}\qquad p\big(Y^r_{t,h}\big)=D\big(c^r_t;\ h,\ \eta\big)
$$

**Four assignments:** pull, state, speed, read. This is FB1's count. Only the last term of line (1) is new: L replaces a constant.

**The term contains the older ones.** The shares in a pool sum to 1, so a column of L or Q that is constant within each pool reads a constant.
- *L constant:* influence between two people that never changes, as in CCFB3's join with its gains at their starting value.
- *Q constant:* influence inside a person, which is what W does. W is written out only for clarity.
- *Neither constant:* openness.

Training can use any mixture. No gate function is needed, because shares are bounded.

## 2. What is learned

- **State.** c: two rows of 4 pools of 5 shares, 32 free numbers. Hers, and her running picture of him.
- **Input.** ξ^r, 32 numbers from the last 0.8 s of that person's face, head and voice, and the mark.
- **One law for both rows** (Principle 3): B, 20 × 32; W, 20 × 20; P, L and Q, 20 × 12 each, for twelve channels; U, 4 × 32, one speed per pool; b and u, one standing leaning and one speed per pool for each mark. All signs are free.
- **D** gives a distribution of how r is over a later window. Its natural parameters are linear in c, with a matrix that depends on h and on η (who they are, §4). §4 says why it is kept this plain.
- **At birth** P = 0 and W = 0. L and Q start at order one with a constant part in L, so P has a first-order gradient. Speeds are spread over the pools, from about a second to a few minutes.

**Which inequality this can show.** CCFB3's rule is that weights shared by all pairs cannot show that one *person* is moved more. This design does not claim it. What shared weights *can* show is that *whoever holds this* is moved more. Swapping the two rows leaves that statement as it is. Two people under one law are then unequally open whenever they hold different things. Inequality that belongs to the pair needs FB5's numbers (CCFB3's a, added to Lᵀc, with its running time). That brings the count to six and is FC1's subject.

## 3. What can be shown by hand

e^r = c^r − c^{r*} is the distance from a resting state; in every pool it sums to zero. Norms and eigenvalues are taken on such differences. Subscript s means the mutual part. Own inputs are steady and speeds positive unless said otherwise.

### 3.1 What is left of the holding law

Write A(c) = P diag(Lᵀc) Qᵀ, the influence on a person who holds c, and

> H(c̄) = ½ Σ_k (q_k·c̄)(p_k l_kᵀ + l_k p_kᵀ), the **lent strength** when the other holds c̄.

For any two weights w_∘, w_• > 0, let S* = ½(w_∘ A(c^{∘*}) + w_• A(c^{•*})ᵀ): the mutual part of the influences *as they are at the resting place*.

**Claim.** Along the flow, with exact equality and at any distance from rest,

> d/dt Σ_r w_r Σ_pools KL(c^{r*}‖c^r)/ρ^r = −Σ_r w_r [ e^r·(log c^r − log c^{r*}) − e^r·W_s e^r − **e^r·H(c^{r̄})e^r** ] + 2 e^∘·S* e^•.

*Proof.* As in FB1, the left side is Σ w_r e^r·[(m^r − m^{r*}) − (log c^r − log c^{r*})]. The new term of m^r changes by A(c^r)c^{r̄} − A(c^{r*})c^{r̄*} = P diag(Lᵀe^r)Qᵀc^{r̄} + A(c^{r*})e^{r̄}. Multiplied by e^r, the first part is Σ_k (p_k·e^r)(l_k·e^r)(q_k·c^{r̄}) = e^r·H(c^{r̄})e^r. The second parts add up to w_∘e^∘·A(c^{∘*})e^• + w_•e^•·A(c^{•*})e^∘ = 2e^∘·S*e^•. ∎

**What it says.**
- **CCFB3's law survives whole, with one new term.** The one-way part of W, the unequal size and the opposed direction at rest still drop out.
- **The new term is part of the person's own strength:** W_s becomes W_s + H(what the other holds). The one-way part of p_k l_kᵀ drops out too.
- **With L constant, H = 0,** since l_k·e = 0. That is CCFB3's law again.

**When a condition is safe.** In a convex region where the whole bracket is positive for all e ≠ 0, there is at most one resting state and it is stable. A simple sufficient test: if the largest eigenvalue of W_s + H(c̄) is at most κ < 2 for every c̄, and (2 − κ)²w_∘w_• > ‖S*‖², all pasts end in one state. H is linear in c̄, so its largest eigenvalue is a convex function and is largest where every pool of c̄ is pure. *The worst case can be read from the weights at finitely many corners.* (The 2 is FB1's double use of Pinsker.)

CCFB1's limit applies: outside such regions the law says nothing, and one-way or opposed influence can break a hold there or make one.

### 3.2 He decides whether she keeps; her past decides what

**With constant influence** (L constant), let κ = ½ max over pools p of Σ_q‖W_pq‖, the sum running over pools.

**Claim A.** If κ < 1, then for *any* course of his row, two different pasts of hers come together. For equal speeds in her pools, the largest pool difference in log c (centred) is multiplied at each step by at most e^{−ρ} + (1 − e^{−ρ})κ.

*Proof.* Under the same course of his row, both copies get the same push, which cancels. By line (2) the new difference in a pool is e^{−ρ} times the old one plus (1 − e^{−ρ}) times (WΔc)_p. The softmax never stretches a difference by more than ½, so |Δc_q| ≤ ½|Δ log c_q|. ∎ In small steps the rate of fading lies between ρ(1 − κ) and ρ(1 + κ), whatever he does. So over a stretch T, no two courses of his can change what is left of her past by more than a factor e^{2κρT}.

**With openness this bound is gone.** Take pools of two quantities, one pool each, and let x = c₁ − c₂ be her lean and y his. A single channel gives, at rest,

> x = tanh( Jx + (a + bx)y ) = tanh( ay + **(J + by)** x ).

J is her own strength (she holds something alone only if J > 1), ay is his push, and by is what he lends.

**Claim B.** Let J < 1. While he holds y with J + by > 1 and |ay| below the fold of a well of that strength, she has two conditions, and her own past decides which. When J + by < 1 she has one.
*Proof.* For strength K = J + by, x = tanh(Kx + θ) has two stable solutions exactly when K > 1 and |θ| < K x_c − artanh x_c, with x_c = √(1 − 1/K) (FB3's fold). ∎
*Example.* J = 0.5, b = 1. At y = 0.9 the strength is 1.4 and she holds x ≈ ±0.82, for any push |ay| up to 0.15. At y = 0.3 the strength is 0.8 and whatever she held fades.

**He does not have to be moved for this.** FB5 found that a tie wholly one way "lowers no threshold" and only carries his condition into her. That was a result about constant influence. Claim B needs only that he holds y, however he comes to hold it. If what he holds closes him to her, so that nothing of hers reaches him, he still gives her a place to be.

The sign of b is free. What he holds may equally take away the strength of something she could keep alone.

### 3.3 A condition that only two can have

Let both lend, with no constant part and equal b > 0:

> x = tanh((J + by)x),  y = tanh((J + bx)y),  0 ≤ J < 1.

- **Alone, neither holds anything.** If either lean is zero, the other has strength J < 1 and fades.
- **A faint lean of both fades.** The even split is stable, because the product is of second order near it.
- **A clear lean of both lasts,** if b ≥ min over z of (artanh z − Jz)/z². At J = 0 this is b ≥ 1.717, at z ≈ 0.80.
- **It exists only with both leaning the lent way.** If x > 0 and y < 0, then y = tanh((J + bx)y) is possible only with J + bx > 1, but x needs J + by > 1, which fails. If both are negative, both strengths are below 1.
- **It survives any cutting of time.** Let z₀ < 1 satisfy (J + bz₀)z₀ ≥ artanh z₀. Then the region x ≥ z₀, y ≥ z₀ is never left, for any steps and any speeds. *Proof.* In it, artanh of each new lean is an average of the old value, at least artanh z₀, and of (J + by)x ≥ (J + bz₀)z₀ ≥ artanh z₀. ∎

*What is new here, honestly.* That faint fades and clear lasts is not new: with five quantities a pool does this alone (FB1 §3.4), and two rows can do it through constant influence. New is that each needs the *other's* lean in order to have any strength of its own. In FB5's pair condition each is *pushed* towards a place by the other. Here each is *enabled* to stand.

**In general.** Fix one quantity for her and one for him. Add W, the lent strength and all constant pushes as FB1 does, and let each row's margin d and variation V be the worst over the region where *the other one also leads*. Influence is linear in what the other holds, so the worst is at a corner of that region. If d ≥ 1 + ln((N − 1)V) and V ≥ 1/(N − 1) for both rows, the joint region is never left, for any input within the allowed push and any cutting. *Proof.* FB1's proof of §3.2 for each row, using that both old states lie in the region. ∎ The certificate is thus conditional: she holds this *as long as* he holds that.

### 3.4 The price: no energy

FB5 looked for an energy for openness and found none for more than one pattern. Here is why.

**Claim.** If openness is really present (Σ_k (p_k·d)(l_k·d′)(q_k·f) is not zero for all differences d, d′, f), no energy with constant weights per pool exists, *whatever ties are put on P, L and Q*.

*Proof.* Suppose V were one, so that each pool's force, weight × (log c − m), is the slope of V. Differentiate V twice in her directions d, d′ and once in his direction f. Taken from *her* force, this is the weighted sum above, which is not zero. Taken from *his* force, it is zero, because his pull is only linear in what she holds. The two must agree. ∎

An energy would need him to be pushed by her *twice over* wherever he lends her strength. No law in which each pull is linear in the other's state can do that. So this is not a matter of training: **openness always costs the energy.** The promise for a single very long step goes with it. What replaces it is the certificate of 3.3.

**One pattern is the exception.** With one pattern each, the pull of the other is one gain times one lean. As long as both gains g(x) = a + bx stay positive, dividing by them gives an energy: F = ∫φ(x)/g(x) dx + ∫φ(y)/g(y) dy − xy, with φ(x) = artanh x − Jx less any steady push. *Proof.* The lead of x moves by g(x)(y − φ(x)/g(x)) = −g(x)∂F/∂x, and the same for y. ∎ Such a pair always settles.

**What can unsettle now.** FB5 found that two people moved in exactly the same way cannot unsettle each other along one pattern. With openness the two gains are g(x) and g(y). They can have opposite signs while the two hold different things. So opposition becomes something two people can be *in*, not only something they are. Whether this gives lasting alternation, I have not shown.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, both people every 100 ms, uncut single recordings. Each person in turn is asked about.

**Objective.** CCFB2's, asked mostly with one person hidden:

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\big[-\log p\big(Y^{r}_{t,h}\mid \Phi_h(s_t;\,x_{\setminus H})^{r},\ \eta_E\big)\big]
$$

Φ is lines (1) and (2) running through the hidden time. Y is how r is over a later half-minute. η_E holds what is known of both people from other recordings, and of the scene from others given the same prompt. The read sees r's own row and η only.

**What pays for openness.** Hide her at t and let him go on. Constant influence is paid when his course tells how she is later. Openness is paid only for a difference of differences:

> *does what he does in the hidden stretch decide how much her own earlier state still tells?*

- A portrait gives nothing: it does not know what he does meanwhile.
- A frozen state gives nothing: it keeps her past equally, whatever he does.
- A slow graded state, moved by constant influence, gives almost nothing by itself. By Claim A its keeping can vary only by e^{2κρT}. At κ = 0 it cannot vary at all.

**Would training get there?** From birth, but second. The gradient on P's constant part is of first order in his lean. On the open part it is of first order in the product of both leans. So plain influence is learned first. Openness comes where both lean clearly, and with less material. There is no point where two parts must start together.

**What would training prefer instead?**
1. **The read does the work.** A slow pool keeps her past, another takes in his course, and a rich read multiplies the two: "her past counts if he did that". The forecast is then as good and the state is not open at all. This is why D is linear in c. That does not close the way fully, since the shares in a pool are themselves not additive, but products *between* pools must then be made in the state.
2. **The softmax already looks like openness.** A firmly held pool changes its shares less under any push. That is the same for every push, always in one direction, and unable to add a place. If it suffices, L goes to a constant, and that is a true finding.
3. **Slowness instead of lent strength.** If his row could set her speed, he could make her keep things by slowing her. The speed reads only her own features, so this is closed. That is form, listed in §5.

**Beyond turn-taking?** Turn-taking is openness in the seconds: who speaks is moved less by the other's face, and that is something each row holds. *It will be the first thing L learns.* The half-minute target averages over several turns. A gate that opens and shuts with the turns then acts like its average, a constant. What is left for L is a condition that outlasts turns and changes how the other counts. I expect this remainder to be small. The recordings can teach it only for conditions lasting from about half a minute to a few minutes, and only where people hold different ones in the same kind of scene.

**Three things they cannot settle.**
- *Closed, or not showing it?* Someone whose face is still looks unmoved. The two differ only in whether something shows later, and inside one recording "later" is short.
- *Played openness.* The improvised sessions are acted scenes with prompts. Where a scene tells one person to be hard to reach, L learns how that is played. The summary of the same prompt removes only what is common to its players.
- *Cause.* As in FB5, all of this is predictive influence.

**The rule that matters most here.** Lᵀc^• says when he is most easily moved. That is knowledge of the kind a flatterer would want. It is part of the forecast, and it must never train, choose or time her acts.

**What removal should show** (Principle 5). Replace each column of L by its mean within each pool. How much of her earlier state survives a hidden stretch should then no longer depend on what he did in it, beyond Claim A's bound, while the plain effect of his course stays.

## 5. What could no training result ever show?

- **That he moves her more than she moves him, as people.** Left to the pair's numbers (§2). Shared weights show it only of conditions.
- **That his company slows her rather than strengthens her.** Speeds read only the person's own features. Form, so that a hidden row must be selective by strength.
- **That what she holds changes how she takes in her *own* features.** B is constant. Freeing it would leave 3.1 intact with one more lent term, B's own. I leave it out because then nothing separates being open to him from being alert.
- **Openness with a memory of its own.** She is closed only while she holds something that closes her. Nothing remains afterwards except through c. Lasting change belongs to the pair's numbers and FC4.
- **Openness that needs two things held at once.** Each channel is linear in her shares. A conjunction must first become a place in some pool. Form, and the reason why 3.1 is exact.
- **A condition of his that she could not be in.** Principle 3.

Principle 6 is not served: a condition that needs him is not a need, and nothing here is met or satiated.

**For a real absence,** the leaning and speed for the mark *absent* occur in no recording, so they are untrained: that value is the operator's `own.time`. What the form gives is this. If both rows stand still, everything stays exactly. If they move, what she held only by strength he lent now rests on her *picture* of him, and gives way when that picture fades, even if her own row was never touched. If his row alone is set back, the same can follow. This touches `mourn.drains`; nothing is decided here.

## 6. How it differs

| Operation | Difference |
|---|---|
| **Attention** | Cross-attention with her state as the query *is* openness: what she holds selects what counts in him. But it is computed afresh and nothing stands in it. Here the same product also feeds what she holds, so it can lend strength |
| **State-space models** | With fixed rates, his course can only add to her state, and her past fades alike under every course. With input-selected rates (Mamba), his course *can* decide how much of her past is kept, and such a model could answer §4's question. It keeps all pasts alike, in proportion. It cannot have two places while he holds one thing and one place while he holds another |
| **Memory networks** | Nothing is stored or recalled |
| **Gated and multiplicative recurrent networks** (GRU, LSTM, second-order and tensor-factored networks) | The honest parent. The new term is a factored three-way product, as in multiplicative recurrent networks. **They can represent all of this.** What is added is the reading: exact lent strength, corners to check, a conditional certificate |
| **CCFB3's join** | Contained at L constant. New: he can change how many places she has (Claims A and B), and a pair condition by enabling |

**Closest relatives in the literature**
- *Susceptibility that depends on one's own opinion* (Amelkin, Bullo and Singh; Ye, Liu, Anderson and others). This is openness by name, for opinions on a line, with susceptibility functions chosen by hand ("stubborn extremists", "stubborn neutrals"). Here it is learned, may change sign, and is read as strength.
- *Bistability switched on by a modulator* (Gruber and others 2003, dopamine and working memory). This is Claim B inside one brain with one modulator. Here the modulator is the other person's state, and it goes both ways.
- *Gated associative memory* (Goto and others 2025) and *theory of gating* (Krishnamurthy, Can and Schwab 2022): activity-dependent gates change the landscape of a network. One network, no second person.
- *Replicator dynamics with triadic payoffs* (arXiv 2301.02518). In one population of three kinds, triadic payoffs allow a limit cycle that pairwise ones cannot. It fits 3.4: products of this kind cost the simple picture.

**What I believe is new,** after a short search: the exact law of 3.1, in which openness appears only as strength lent by the other; the proof that no tie can restore an energy with constant weights; and a held condition of two people certified for any cutting of time in which each only enables the other. The mathematics is a small step from FB1, FB5 and CCFB3.

## 7. Open

1. **Is there openness beyond turn-taking in these recordings?** The main doubt. If not, L becomes constant and this design *is* CCFB3's join without the pair's numbers. Since openness costs no assignment, nothing is lost by trying.
2. Can two people alike, under one law, alternate without end because their gains differ in sign while they hold different things (3.4)?
3. With twelve channels at once, the corner tests may be far too cautious. How much is lost is not known.
4. Could the plain read of §2 cost more in the ordinary forecast than it gains in making the state do its own work?

## Sources

From round FB I read FB1, FB5 and the three critiques in full, and FB3, FB4 and FB6 only through the critiques. Papers were found by web search; none was read in full.
- *Abstract, or a summary of it:* Goto, Lopez Rios, Scholz and Vaikuntanathan 2025, [arXiv 2512.13859](https://arxiv.org/abs/2512.13859); Krishnamurthy, Can and Schwab 2022, [arXiv 2007.14823](https://arxiv.org/abs/2007.14823).
- *Search extracts only:* Amelkin, Bullo and Singh, through [arXiv 1709.07121](https://arxiv.org/pdf/1709.07121) and [Opinion Dynamics with State-Dependent Susceptibility to Influence](https://openresearch-repository.anu.edu.au/items/2a38b42a-d16e-451b-a0cc-edcb8619e174); Gruber and others 2003, as described in search results; [arXiv 2301.02518](https://arxiv.org/pdf/2301.02518).
- *From memory, not looked up:* multiplicative and second-order recurrent networks, Mamba, the ½ bound on the slope of the softmax.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
