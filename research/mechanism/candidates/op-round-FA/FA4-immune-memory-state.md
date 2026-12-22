# FA4: immune memory: a population of recognisers that grows less the better it already recognises

Designer FA4, round FA, 2026-12-22.

## 1. The operation

Three equations, one state rule. k = 1…K indexes the recognisers. The state is (ν, S): for each recogniser, how much it has multiplied (ν_k ≥ 0) and what it has gathered (S_k). At birth both are zero.

$$
\textbf{(1) bind}\qquad p_t(e)_k=\frac{n_k\,e^{-\frac12\lambda_k\|e-m_k\|^2}}{1+\sum_j n_j\,e^{-\frac12\lambda_j\|e-m_j\|^2}},\qquad n_k=n^0_k+\nu_k,\quad [m_k;y_k]=c^0_k+S_k/n_k,\quad \lambda_k=\lambda_0\big(1+2\theta\,\nu_k/n_k\big)
$$

$$
\textbf{(2) multiply}\qquad (\nu,S)_{t,k}=\min\!\Big(1,\tfrac{N}{\sum_j(\nu_{t-1,j}+\Delta_{t,j})}\Big)\Big((\nu,S)_{t-1,k}+\Delta_{t,k}\,\big(1,\ [e_{t-h};f_t]-c^0_k\big)\Big),\qquad \Delta_{t,k}=g\;p_t(e_{t-h})_k\;u_t(e_{t-h})^{\alpha}
$$

$$
\textbf{(3) read}\qquad \big(\mu_t(\tau),\sigma^2_t(\tau)\big)=D\Big(\big[\textstyle\sum_k p_t(e_t)_k\,y_k;\ u_t(e_t);\ \xi_t\big],\ \tau\Big),\qquad u_t(e)=1-\textstyle\sum_k p_t(e)_k
$$

Lines (1) and (3) use the state as it stood at t−1.

**In words.**
- **Bind.** Each moment is shared among the recognisers that resemble it. What none of them takes stays *unbound*, u.
- **Multiply.** Five seconds later (h), when it is known what followed, the recognisers that took the moment grow and move towards it. They grow less the smaller the unbound part was. The total may not exceed N; above that, all shrink by the same factor.
- **Read.** The recognisers that match the present say what followed such moments before. The unbound share says how unlike anything met the present is.

An unused recogniser is weak and broad. A used one is numerous, narrower and centred on what it met. One that shrinks slides back to its unused form, so it can be used again without a decision to free it.

## 2. What is learned

- **Encoders.** ξ_t is a 32-number code of the last 0.8 s of both people (65 features and 65 validity bits each, his read through her own body map). e_t is a 16-number, unit-length projection of ξ_t: what recognisers compare. f_t is a second 32-number projection, averaged over the frames from t−h to t. At a parting the average runs over the frames that exist, so the last seconds are also stored.
- **The unused repertoire.** For each of K = 256 recognisers, a starting centre and outcome c⁰_k (16 + 32 numbers) and a small starting abundance n⁰_k.
- **Four scalars.** The growth g > 0; **the exponent α ≥ 0, the one that matters**; the starting sharpness λ₀ > 0; the share θ in [0, 1] of the allowed sharpening.
- **The decoder D**, the forecaster every design in this line uses.

The state is 256 × 49 numbers. h = 5 s, N = 64 and K are engineering bounds, not learned. Nothing in the three lines fades with the clock. Whether anything should is the operator's setting.

## 3. What the field gives

- **Selection, not instruction.** The repertoire exists beforehand; what is met selects who multiplies (Burnet 1957).
- **Memory without the thing remembered.** Memory B cells persist after their receptor has been switched away from the immunising antigen (Maruyama, Lam and Rajewsky 2000).
- **Loss through new experience.** Unrelated later infections reduce memory T cells for an earlier virus (Selin and others 1999).
- **Sharpening.** Antibody affinity rises over the course of a response (Eisen and Siskind 1964).
- **The first encounter colours the second.** After boosting with a related strain, new antibodies can fit the first strain better than the one that raised them (Fazekas de St. Groth and Webster 1966).
- **Growth falls with what is already held.** Mayer, Balasubramanian, Walczak and Mora (2019) derive coverage growing as [P^{1+α} + κ]^{1/(1+α)} at each encounter. Line (2) follows the same law when coverage is high (§4, B). **The law is theirs.** What changes here is that α is fitted by forecasting, inside a sequence operation whose codes are trained with it.

## 4. Can one rare event be kept without a flag?

Write s = Σ n_k a_k for the *coverage* of a moment, a_k being the exponential in (1). Then u = 1/(1+s), and the total growth in a frame is **Γ = g·s/(1+s)^{1+α}**.

**A. Forgetting runs on growth, not on time.** At the bound N, a recogniser that takes nothing is multiplied by N/(N+Γ) per frame. Over any stretch it keeps at least e^{−ΣΓ/N} of its ν, and S shrinks by the same factor. An absence costs nothing. A frame that is already well recognised costs at most g(1+s)^{−α}/N. ∎

**B. Seizing and holding come apart only if α > 0.** This is the central claim.
- *Seizing.* A recogniser's abundance grows per frame by at most the factor 1 + g. If the unused mass near a new event is A₀ < 1, coverage 1 takes at least about ln(1/A₀)/g frames.
- *Holding, α = 0.* Well-recognised routine still gives Γ ≈ g, so the half-life of an unused memory is about 0.69·N/g frames. The ratio of holding time to seizing time is then at most about 0.69·N/ln(1/A₀), **whatever g is**. With N = 64 and A₀ = 0.05 it is about 15: an event half-held for an hour must have lasted four minutes. Quick to write is quick to lose, as in a leaky average.
- *Holding, α > 0.* Routine with coverage s lengthens the half-life by (1+s)^α. Seizing is slowed by at most 2^α, since s ≤ 1 while it happens. **The ratio improves by at least about ((1+s)/2)^α.** ∎

With g = 1 and routine coverage s = 31:

| α | Half-life of an unused memory, in time spent together |
|---|---|
| 0 | 4 s |
| 1 | 2.4 min |
| 2 | 76 min |
| 3 | 40 h |

For well-separated kinds of moment and high coverage, s^{1+α} rises by (1+α)·g·a per frame. That is Mayer's law, and it means a hundredfold repetition counts for only 100^{1/(1+α)}.

**C. The limit is variety, not time.** If routine consists of R equally common, separate kinds, each has coverage of only about aN/R, and the loss per frame is about (g/N)(1 + aN/R)^{−α}. With R near N the protection is nearly gone. In the long run, balancing growth against loss gives abundance ∝ (frequency)^{1/(1+α)}: rare kinds are over-represented, not guaranteed. (Average behaviour, separate kinds, high coverage.)

**The answer.** Yes, for an event that (i) lasts long enough to be seized, (ii) is unlike routine *in the learned code*, and (iii) falls in a life whose variety is small against N. Two cautions:
- **u^α is a soft novelty gate.** Nobody sets a flag, but the state computes something that does part of a flag's work. The honest claim is "no separate keep decision", not "no gating".
- **It keeps what is rare, not what matters.** One second of an odd noise is kept as firmly as one second that changed something between them, unless training makes the code ignore the noise.

## 5. Does what is kept sharpen when something similar returns?

**D. Yes, at the thing met.** Suppose only e is met. The centre has then covered the share ϱ = ν/n of the way from its start, and the exponent of affinity is proportional to (1 + 2θϱ)(1−ϱ)². Its derivative in ϱ is (1−ϱ)(2θ − 2 − 6θϱ), which is at most 0 for θ ≤ 1. So affinity at e never falls, while width shrinks by up to √3. This is why the 2 stands in (1): a larger factor would make the first meeting *lower* the affinity. ∎

**E. Holding is paid for in sharpening.** Let noisy versions of one thing return T times to one recogniser with steady affinity. The j-th return is written with weight ∝ j^{−α/(1+α)}, so the error variance of the centre falls as 1/T for α < 1, as (ln T)/T at α = 1, and as T^{−2/(1+α)} for α > 1. At α = 2 that is T^{−2/3}. It still converges, but more slowly. One α cannot be best for both. ∎

**F. Order matters.** If A came first and covers a neighbour B with coverage s_B, unused recognisers near B grow (1+s_B)^{1+α} times more slowly than if B had come first. A then B leaves a different state from B then A, and B is partly read as A. This is the 1966 finding, and nothing in the lines names it. It is also a fault: with a large α she may hold a first impression too firmly.

## 6. Training data and objective

**Data.** Seamless Interaction, both people, 100 ms windows. All interactions of one pair are strung into one life in recorded order, with the absences between them, and the state is carried through. The dataset is described as over 4,000 hours in about 65,000 interactions, so one interaction averages under four minutes. How many interactions a pair has, and how often anything returns between them, I could not establish.

**Objective.** Gaussian log-likelihood of both people's features 2–30 s ahead, on every frame, and nothing else. No term rewards his expressions, novelty or keeping. The decoder sees only the last 0.8 s besides the state, so anything older must come through the state.

**Why training could reach the ability.**
- *The pressure on α exists inside one interaction.* At α = 0 and g = 1 the memory lasts seconds, which is costly within minutes. Lowering g repairs that only by missing brief events (B). Raising α repairs both.
- *A reason for the size of α.* Suppose the error on a kind of moment falls with its abundance as ν^{−α′}. Dividing a fixed N to minimise the average error then gives ν ∝ frequency^{1/(1+α′)}, which is what line (2) settles to at α = α′ (C). Error from averaging noise falls as 1/ν. The squared pull towards the unused outcome falls as 1/ν² once ν ≫ n⁰. This points to α between 1 and 2 where N binds. It is an argument, not a measurement.
- *Gradients last as long as the memory.* Along the direct path, the derivative of a recogniser's later state with respect to its earlier state is the product of the shrink factors in (2). That product is the kept fraction in A. What is still held can still be taught.

**What training may prefer instead.**
- **A few broad recognisers that track each person's average manner.** This lowers the forecast error on nearly every frame and needs no rare event. It is my expected first result.
- **Ignoring α.** If little returns within a pair's recordings, α is set by minutes, and holding over days would be extrapolation. Forecasting pays for a rare event only when it comes back.
- **Dead recognisers.** One far from every code gets almost no gradient. Unit-length codes and a small λ₀ soften this but do not remove it.

## 7. How it differs, and whether it adds anything

**Expressive power: nothing new.** A recurrent network or a memory network of sufficient size can approximate these lines. What is offered is a bias: writing fast and forgetting slowly from one learned exponent.

| Compared with | How close | What is different |
|---|---|---|
| **Attention over a memory** | **The read is attention.** Line (1) is exactly a softmax over the K recognisers and one empty choice, with logits log n_k − ½λ_k‖e − m_k‖² and 0 | The K rows are written by living, under (2). Attention over a full stored past keeps every rare event perfectly; this earns its place only when the past must fit a fixed size |
| **Linear attention, fast weights** | At α = 0, without the bound and with centres and sharpness frozen, line (2) is their additive write, normalised at the read | The write depends on how well the state already covers the input |
| **State-space models** | Both carry a fixed-size state | Their state is linear in the past given the gates, and an input-chosen rate usually governs both writing and fading. Here a memory fades only by others' growth |
| **Memory networks (NTM, DNC)** | They could learn this policy | They address, free and allocate through separate learned gates. Here there are none, so there is less to learn and less freedom. Kaiser and others (2017), the closest in aim, average a key when the retrieved label is right and otherwise overwrite an old slot; that needs a label |
| **Slot attention** | The same competition among readers for each input | Its slots are updated by a gated cell and carry no abundance |
| **Particle filters** | A weighted population in both | A filter multiplies *every* weight by its fit to *every* frame. A hypothesis that explains only a rare moment loses exponentially through routine, and resampling deletes it. Here a frame that does not concern a recogniser costs it only Γ/N |
| **Replicator dynamics** | **At the bound, line (2) is a discrete replicator equation**, with fitness 1 + Δ_k/ν_k | In the replicator that equals Bayes' rule (Harper 2009; Shalizi 2009), fitness does not depend on abundance. Here it falls with coverage: the known ecological case of consumers living on separate resources |

**Against earlier designs in this search.** The field is *not* new here. P4 (IS-v2 round A) already had competition with an unbound option and growth by capture. CX5 (round CX) had Bayesian clones with a floor and displacement. Both were long and hand-derived. New against them are the learned exponent, the seizing and holding result (B), and its price (E).

**The nearest short design is EW4's categories.** Drop EW4's births and its learned fade, and give its counts a power 1/(1+α). For well-separated kinds and below the bound, the abundances then agree with these to leading order. **So the difference is confined to three places:** what is lost at the bound, the overlap between neighbours (F), and the absence of a birth decision. If EW4's slots never fill and its fade is learned near zero, EW4 holds a rare event at least as well.

**Against EZ2.** EZ2 holds a condition that colours everything until something tips it. FA4 holds many particular things, but each is silent until something resembles it. **Alone, FA4 gives her recognition, not a standing mood.** It would serve better beside such a state, with that state entering the code e, so that a moment is recognised partly by the condition she was in.

## 8. Verdict

As a new kind of operation, no: it is attention over a small lived memory, written by a replicator whose fitness falls with coverage. As an ingredient, yes: **(1 − recognised)^α, with α learned**, is one factor that lets a bounded state write in a second and hold through hours of routine without a separate keep gate. It could multiply the write of any slot-based design here, EW4 first. I would put it forward as that factor rather than as her whole state.

## Sources

**Checked by web search on 2026-12-22. Records, abstracts or secondary descriptions only, unless marked:**
- Burnet 1957, *Aust. J. Sci.* 20:67.
- Eisen and Siskind 1964, *Biochemistry* 3:996.
- Fazekas de St. Groth and Webster 1966, *J. Exp. Med.* 124:331.
- Selin and others 1999, *Immunity* 11:733.
- Maruyama, Lam and Rajewsky 2000, *Nature* 407:636.
- Mayer and others 2019, *PNAS* 116:8815 (equations taken from a machine reading of the preprint).
- Harper 2009, arXiv:0911.1763. Shalizi 2009, *Electron. J. Stat.* 3.
- Kaiser and others 2017, ICLR (update rule from a machine reading of the preprint).
- Locatello and others 2020, arXiv:2006.15055 (same).
- Seamless Interaction, arXiv:2506.22554, and Meta's pages, for the dataset's size.

**From memory, not checked:** the statements about NTM, DNC, fast weights, state-space models and consumers on separate resources. Power-law allocation is also known from vector quantisation; I did not search that literature, nor surprise-gated memories, for the factor u^α, so I do not claim it is new.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
