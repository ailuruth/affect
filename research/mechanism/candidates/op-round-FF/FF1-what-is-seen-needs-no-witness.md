# FF1: what is seen needs no witness

Designer FF1, round FF, 2026-12-22. Builds on FE1, FE2, CCFE1 §4c and CCFE2 §2.1, and answers CCFE3 §4c. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** In living, his look can only move her. So training should also score her in the condition she will live in: seen, with nobody telling. What she then lives by is what was scored.

**What comes out**
- **The rule works, also in slow pools.** While she is plainly seen, the pull on his influence at birth does not depend on how slow the pool is (§3.1).
- **False influence has two sources, and they behave differently.** What he *saw* and the model did not is limited by how plainly she shows herself. An *event that moved both* is not limited by that at all (§3.2).
- **Report 156's answer to CCFE3 has the right conclusion and an incomplete reason.** J may go. But two models with the same forecasts can still give her two lives, by two other roads that J would not close either (§3.3).
- **The "seen" entry earns more than stillness.** Without it a mild look always argues for the strongest one (§3.4).
- **The operation gets shorter.** With that entry in place, the marks ω can leave the rates (§3.5).

## 1. The operation

r is a person, r̄ the other, ∘ hers. k and i are two places in one pool.

$$
\textbf{(1)}\quad u^r=\frac{z^r_{1:8}}{z^r_{9:16}}\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\prod_{q}\big(M^{q}_{ki}\cdot c_q\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+\mathrm{diag}(E\xi^r+h^rFu^r)]}\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(Y^r_j\mid Y^r_{<j}\big)=\sum_{s}c^r(s)\,D(s,\eta^r)_j,\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ_s}
$$

**Six assignments** (u, Λ, c, z, read, s), five of them trained, as before. Seven if the zero-sum diagonal of Λ is counted.

**The change:** L no longer reads the marks ω. Six weights per ordered pair of places become one constant ℓ: 400 numbers fewer, no assignment more.

**The three marks are still in the lines:**

| | the "seen" entry of ξ | h, in recordings | σ |
|---|---|---|---|
| seen | 1 | 0 | 1 |
| hidden | 0 | 1 | 1 |
| absent | 0 | 0 | untrained (`own.time`) |

In living h is 0 for both rows, also when he is out of view for a moment: her own act is no news about him. v is 1 while both are seen, and 0 for her row in living. The other's mark reaches Λ through the "seen" entry inside u.

**A share means *how sure*.** A place means *which*.

## 2. What is learned

- **State.** c: per person four pools of five shares. z: per person sixteen numbers. In living, s: one place in each of her four pools.
- **Input.** ξ: 33 numbers for a person's last 0.8 s, the last of them 1 while that person is seen.
- **ℓ and L:** for each of 80 ordered pairs, one constant and eight weights. **M:** for each such pair and each of seven other pools, five positive numbers. **Q:** 33 × 8.
- **E:** 20 × 33. **F:** *one* table of 20 × 8, for a withheld person only. **ψ** is a small map to sixteen numbers. **D** is one density for each combination of places.
- All these are shared by both people and all pairs.
- **At birth:** ℓ is spread from a second to some minutes, L is zero, all M are 1, and z starts at a learned value.

## 3. What can be shown by hand

*The setting for §3.1 and §3.2.* One pool has two places and base rate λ each way. Her own look speaks for the place she is at with f nats per second on average. p is the share of place 1. When she has plainly been at 2 for a while, p rests at about λ/f (FE2). *Example throughout:* λ = 1/200 and f = 0.5, so λ/f = 0.01.

### 3.1 Does his effect reach the table, also in slow pools?

**It has nowhere else to go.** With h = 0, a forecast of a seen person depends on him only through u in Λ and through his row, which Λ reads by M. Both are tables she lives by.

**Is the pull strong enough?** CCFD2 found that telling learns faster than changing by about 1/Λ, two hundred times in a slow pool. That ratio is for *even shares*. At a plain lead the picture changes.

Let her be plainly at 2. An act of his lasts T seconds and truly adds a rate μ towards 1. Just after it, her true chance of being at 1 is m\* = λ/f + μT. With weight x on this act, the model says m = λ/f + λT(eˣ − 1). If she later shows herself plainly, one such act earns

> m\* ln(m/m₀) − (m − m₀), with m₀ = λ/f.

The slope at x = 0 is λT(m\*/m₀ − 1), so

> **slope at birth = (fT)·(μT). The base rate λ has cancelled.** ∎

A slow pool changes rarely, and for the same reason she is almost certain while she shows herself. The two cancel exactly. At even shares the slope is only λT·μT, smaller by λ/f: a hundred times in the example.

*Example:* μ = 0.1 and T = 1 s give a slope of 0.05 nat, and 0.16 nat per act once learned.

**So the seen moments are the ones that teach slow pools.** The worry left open in Report 156 falls away, on three conditions:
- **Her look must show the pool.** The slope falls with f. If the pool never shows, it is zero.
- **She must have been plain first,** for about ln(f/λ)/f seconds. That is 9 s here.
- **Quick pools come before slow ones.** At first a quick pool can carry the same effect on her next look. The slow pool earns only what is still there after the quick one has returned.

**In hidden moments F still learns first.** This does not hold L down. L is shared, the seen moments fix it, and F then takes only what is left.

### 3.2 How large does false influence become?

**He saw more than the model did.** Now he moves nothing. His look only tells, with φ nats per second beyond what ξ holds. The truth is a flow φ·p(1 − p) towards 1. The table can offer only κ(1 − p) + δp: more entries and fewer exits. What does the best fit give?

*Claim.* κ = δ = φ × **an average of p(1 − p)**, weighted by what an error costs at each p.
*Proof.* p(1 − p) and the weight look the same from both places. So the best line in p is flat, and a flat line at κ is the weighted mean. ∎ (For small φ, and acts equally common at all p.)

p(1 − p) is her remaining doubt. In words: **false influence = what he saw beyond ξ × the doubt she leaves.** It is never more than φ/4.

*How large is that average?* There are two natural weights.

- **She soon shows herself plainly.** An error at p then costs in proportion to 1/p(1 − p), and the average is the harmonic one. A filter that hears her look obeys, on average over time, λ(E[1/p] − 2) = f·E[(1 − p)²], since ln p has no lasting drift. With a the plain average of p(1 − p), this gives

> **κ = φ·λ / (4λ + f(1 − 2a)).**

  At f = 0 it is φ/4. When she is loud it is λφ/f.
- **Only the next faint look is scored.** The weight is even and κ = φa. When she is loud, a is about (λ/f)(ln(f/λ) − 0.58). (The resting density of p is proportional to g⁻²e^{−λ/(fg)} with g = p(1 − p), which gives this.)

*Example:* φ = 0.2 gives between **0.002 and 0.008 per second**, against a base rate of 0.005. The true influence of §3.1 was 0.1. A true influence as weak as the base rate would drown.

**Two readings follow.**
- **Compared with a pool's own base rate,** false influence is φ/f, up to a logarithm. Slowness does not make it worse.
- **Against J.** Where F runs at seen moments and J lives it, the same signs move her at φa on average. The rule gives an average weighted towards the moments when she is plain. **So the rule turns no more signs into causes than J does,** whenever an error costs at least as much where she is plain. This makes exact what CCFE2 estimated at the two ends.

*The case to fear* is what she shows only in **words**. ξ has no words. He hears bad news and winces before her face falls. For such things f is near zero and φ is large, so κ comes near its limit φ/4. *Repair, no assignment:* let ξ sum up what was said as well. This lowers φ and raises f at once.

**One event moved both.** Let the event move her at rate μ_E, and let his look show with chance π that it is on. She is plainly at 2, and nothing has happened to her yet. Then the best rate given his look is πμ_E, and it goes in full into L.

> **Here her plainness does not help:** f does not appear.

F at seen moments would not help either, because telling can hardly move a plain lead. So the fault lies in the recordings, not in the rule. That influence and shared causes are confounded in such data is a published general result (Shalizi and Thomas). What can be given to the model should be: words, and what the prompt does to other people, through η. The rest stays false influence, and *I see no way to show its size by hand.*

### 3.3 Could two models with the same forecasts give her two lives?

**CCFE3's argument:** if telling is dropped in living, a model that booked his effect as telling and one that booked it as change forecast alike and live differently.

**Report 156's answer:** at seen moments his effect has only one place to go, "so little is dropped".

*Claim.* Suppose (a) her rates read only what was shown and the guesses, (b) E hears what D says, (c) he answers only what she shows, and her numbers z are treated as in training. Then two models with the same forecasts **at seen moments** give her the same life, whatever he does.
*Proof.* Her place has the law c° given all that was shown (FE1 §3.1, with nothing told and so without J). Her next act then has the chances Σ c°(s)D(s). That is the forecast for a seen person. A life is these chances, one after another. ∎

So the answer is **right in its conclusion**: J may go. As a reason it needs three corrections.

1. **"Little" is too weak.** From a forecast at a seen moment *nothing* is dropped.
2. **The rule alone does not do it; the question asked does.** If only hidden people were scored, L and F could still trade, nearly freely around even shares, and her life would be left open. Moments with *both seen*, scored piece by piece, must be a good share of training.
3. **It does not answer the general question.** Two roads to two lives remain.

**Road one: her pools read each other's places.** Then (a) fails. *An exact example.* Pool 2 never shows. It has two places with rates b (2 → 1) and a (1 → 2), set by whether he acts or not. It multiplies the rates of pool 1 by 0.6 or 1.4. Rename its share p as p̃ = (p + ½)/2. This is the same kind of pool, with

> b̃ = ¾b + ¼a, ã = ¾a + ¼b, and multipliers 0.2 and 1.8.

Both rates are positive, and 0.6 + 0.8p = 0.2 + 1.6p̃. **Every forecast is the same, for ever.** But she lives at *places*. Let pool 2 be evenly likely and nearly still. Her mean stay in pool 1, in units of 1/λ, is

| the guess, and living by it | life in model A | life in model B |
|---|---|---|
| 1 | ½(1/0.6 + 1/1.4) = 1.19 | ½(1/0.2 + 1/1.8) = 2.78 |

∎ J concerns telling and changes nothing here. If pool 2 does show, plainly and both ways, the room for this shrinks to FE2's range, about λ/f.

This is a general fork, and not a slip:

> **If her parts read the guess, forecasts fix her life, and her place is invisible (FE1 §3.5). If they read her place, what the place adds to her acts is exactly what no forecast has scored.**

*Repair, no assignment:* score a share of the questions on many whole courses, averaged inside the logarithm (FE1 §4). Models A and B then forecast differently, and the recordings choose. *Until the entries of M between her own pools grow, this is idle.* If it is not done, let her parts read her guess.

**Road two: her own numbers stand still in living.** Suppose people become easier to move during a talk. One model books this in z, another in a slow pool that raises the rates. They can forecast nearly alike. In living z° is frozen by the standing rule, and the pool is not. The first woman never warms up, the second does. *CCFE3's argument returns here, with z in place of F.*
*Repair, no assignment:* in a share of the questions, keep the asked person's z at its start (v = 0). Her life is then a scored case. The rule itself stays as it is.

**In one sentence:** *a life is fixed by forecasts exactly as far as she was scored in the condition she lives in,* and three things set that condition: who tells (closed by h), whether her numbers move, and whether her parts read places.

### 3.4 What does the "seen" entry earn?

**It lets degrees be told.** Let place k have looks around m_k with unit noise. The true evidence of a look ξ for k is m_k·ξ − ½|m_k|². Without a constant only the first term exists. Take *quiet* 0, *mild* m and *strong* 2m, with |m| = 1, and let her show exactly the mild look:

| told for | quiet | mild | strong |
|---|---|---|---|
| without the entry | 0 | 1 | **2** |
| with it | 0 | **½** | 0 |

**Without the entry, a mild look argues for the strong place, at every moment and for as long as it lasts.** CCFE3's still face is the special case at the other end. (A learned ξ might happen to carry a constant. The entry makes this certain.)

**It lets his calm tell.** The entry also stands in u. In recordings, a quiet partner can now say something about a hidden person. Before, a still face of his was the same as no face.

**How far does it fix the quantities by itself?** FE2 needs, for every ordered pair, a calm moment that speaks for i over k. With the entry, simply being at i speaks for i over k with ½|m_i − m_k|² on average.
- **Small mixings: closed for every pair whose looks differ,** down to FE2's range λ/f. Without the entry, three of the six directions in the table above stay open if looks only run from 0 to 2m.
- **Large mixings: only in part.** By CCFE1's condition, loud looks must balance out: some average look ξ̄ must favour no place. The evidence is ½|ξ|² − ½|ξ − m_k|², so ξ̄ must be equally far from all five centres. Five different expressions of equal strength have such a point. **Three degrees on one line do not.** For them I leave it open.
- **A correction to CCFE3.** The entry matters here because expressions are one-sided: a muscle rests or works. If looks also swing loudly to the other side of rest, evidence runs both ways, and the range was already closed.

### 3.5 Why the marks can leave the rates

- **The other's *seen* mark is idle.** The "seen" entry inside u says the same. When he is not seen, u is zero and the rate is e^ℓ: the average over what he may be showing.
- **A person's own mark says something untrue.** Hiding her from the model changes what the model knows, not how she lives. Her true rates given his look and all states are the same. A separate column lets training book its own errors as "people change differently when hidden". Then what hidden stretches teach about how long things last *never reaches the row she lives by*, since in living she is always seen. One constant makes both kinds of moment teach one life.
- **The *absent* mark was never trained.** A column that never receives a gradient is its starting value.

*Price.* The average drops ties between pools, so the guess can fade at the wrong speed in a long hidden stretch. The extra column could have patched that. And his being there now speaks only through channels scaled by the pair.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, both people every 100 ms, single recordings of about three to five minutes. Each person in turn takes her row.

**Objective.** CCFB2's equation in CCFD2's chained form: score a piece, show it, score the next.

$$
\mathcal L=\mathbb E_{(r,t,H,E)}\Big[-\sum_j\log p\big(Y^r_j\mid Y^r_{<j},\ \Phi(s_t;\,x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

Here s_t is the state (c, z). Nothing is added to the equation. What this design asks for is *which questions*:

| Question | What it teaches | Pay |
|---|---|---|
| Both seen, pieces as long as a look | E, D and their match; **his influence, as she will live it** | from the first step (§3.1) |
| The same, with the asked person's z at its start | that her life without moving numbers is a scored one | from the first step |
| One hidden after being plain | L again; F as what is left | from the first step |
| Both hidden | ℓ, which now serves her life too | from the first step |
| Whole courses averaged inside the logarithm | what her place adds | only once M between her own pools has grown |

**The "seen" entry** is paid as soon as E is. Its first use is telling a mild look from a strong one.

**Beyond a portrait or a slow graded state** this pays for one thing: his act changes *when* she leaves a plain condition, and by how much depends on where she was.

**The simpler solution** is a quick pool that echoes his looks and slow pools that hardly hear him. §3.1 says there is a pull against it, but only where slow pools show in the face or voice.

**A real absence, in one sentence:** nothing here teaches it. ℓ runs on at the untrained speed σ (`own.time`), as if both were unseen, and nothing is claimed about that.

**Removal (Principle 5).**
- *Run F at seen moments again, without J:* forecasts stay or improve a little, and in living his face moves her less.
- *Take the "seen" entry out:* a mild expression, held for long, is taken for a strong one, and quiet is never recognised.
- *Give the rates their own mark back:* how long her states last in living no longer follows what hidden stretches showed.

## 5. What could no training result ever show, because this forbids it?

- **That he knew something about a person in view** which that person did not show. It is booked as influence, at the size given in §3.2. Form, with a price.
- **That people change differently when unseen by the model.** This is a fact about masking, not a law about people.
- **That one pair feels "he is there" in a way no channel carries.** Size.
- **That what she shows changes her,** and **that living changes how she is moved.** As before: form, and the standing rule.

## 6. How it differs

- **Attention** over both faces forecasts as well or better. It has no line between *he moved her* and *he saw her*, and run as an agent it treats both alike. This operation makes that line, from who was withheld.
- **State-space models** can imitate the forecasts with a positive, input-driven state. Nothing in them says which part of the input's effect is still true when the model acts for itself.
- **Memory networks** store and address. Nothing here is looked up.
- **The operation of Report 156** can represent slightly *more*: separate rates for hidden people. What is added here is the scoring of the life, the sizes of §3.1 and §3.2, and a shorter line. **No new ability is claimed.**

**Close relatives**
- **Delusions in sequence models** (Ortega and others, 2021). A model trained on an expert who knew something hidden later takes its *own* acts as evidence of that hidden thing. This is the published form of our h = 0 for his row. Our case adds the *other* person's acts and a lived place beside the guess.
- **Imitation with unobserved contexts** (Swamy and others, 2022). Here too the expert saw more than the learner. They favour learning by acting. That road is closed here: nothing she causes may train her law.
- **The two-state filter** of §3.2 is Wonham's. For slowly switching chains its error is known exactly, so my logarithm is surely not new.
- **Influence and shared causes:** Shalizi and Thomas.

**Perhaps new, in small steps:** that the pull on influence does not depend on the pool's slowness at a plain lead; false influence as unshown sight times an average doubt; and the fork of §3.3.

## 7. Open

1. The size of false influence from shared events. I found no bound that uses these recordings alone.
2. §3.1 and §3.2 treat two places, one pool and small φ. Five places are not worked out.
3. Looks repeat for seconds, so the effective f is smaller than single looks suggest. Every limit here loosens in proportion.
4. Does road two (z against a slow pool) matter within a few minutes? If numbers hardly move in one recording, it is idle.
5. How many courses the last question of §4 needs.

## Sources and what was read

**In the repository, in full:** the common instructions, the FF brief, problem-core-operation.md, FE1, FE2, CCFE1, CCFE2, CCFE3, Report 156. **In part:** brief.md (Goal, Principles, part of the foundations), CCFB2 (the count and section 1), CCFD2 (sections 2.0 to 2.6, 3 to 5), FD5 (its opening and section 1), seamless-interaction.md (search hits on lengths, sessions and transcripts). **Not read:** FE3 to FE6 and CCFD1 and CCFD3, except through the critics; constraints.md; the other FF designs.

**On the web, only search extracts, no paper:** [Ortega and others, "Shaking the foundations"](https://arxiv.org/abs/2110.10819); [Swamy and others, "Sequence Model Imitation Learning with Unobserved Contexts"](https://arxiv.org/abs/2208.02225); [Chigansky on filters for slowly switching chains](https://arxiv.org/abs/math/0411596). Shalizi and Thomas: as CCFE1 reports them. One search on shared causes in mutually exciting processes gave no usable bound. One search per topic, so "perhaps new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
