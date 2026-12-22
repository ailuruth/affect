# FD3: what it was, and what is now

Designer FD3, round FD, 2026-12-22. New fields: precedent in law, the writing of history. Written in FC2's movement.

**The idea.** A court has two ways out of an old case. It can *set the case aside*: from now on something else governs. Or it can *read it again*: the case was never what we took it for. The first is a change, the second a discovery. The historian has only the second: what came later shows what the earlier thing was.

FC2 already separates what *changes* a state from what *tells* about it. So I let her hold one table with two sides instead of one row: **what that moment was**, against **what is now**. What that moment was decides how things now move. This is the binding. Setting aside is a change of the table. Reading again is a telling about it.

**The answer to the row.** One operation serves both halves, and they are not equals. A forecast pays for the past only where the past still governs. Where it governs and one is unsure what it was, hindsight is not an extra ability: a correct forecast cannot avoid it (§3.3). *So precedent is the half that must be built. History then comes with it.*

## 1. The operation

r is a person, r̄ the other. In each pool, J[k,i] is the share of "that moment was k, and now it is i". Its two margins are the **present** c[i] = Σ_k J[k,i] and the **standing** b[k] = Σ_i J[k,i].

$$
\textbf{(1) rates}\quad \Lambda^r[k;i,j]=e^{L_{kij}\cdot\chi^r}\ (i\neq j),\qquad \Gamma^r[k,i]=e^{G_{ki}\cdot\chi^r}\ (i\neq k),\qquad \chi^r=\big(1,\omega^r,\omega^{\bar r},x^r,x^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(2) state}\quad J^r\leftarrow\mathrm{softmax}\Big(\log\big(e^{\sigma_\omega\Delta t\,\mathcal G^r}J^r\big)+\Delta t\,E\,[x^r;x^{\bar r}]\Big)
$$

$$
\textbf{(3) read}\quad p(Y^r)=D(c^r,\eta^r)
$$

𝒢 collects the two kinds of move and loses nothing:
- (k, i) → (k, j) at rate Λ[k; i, j]. *The present changes, by the law of what stands.*
- (k, i) → (i, i) at rate Γ[k,i]. *What is now becomes what stands.* The old one is set aside.

**Six assignments:** χ, Λ, Γ, 𝒢, J, read. The margins are sums and not new states. FC2 has five by the same count.

**The three marks.** x is zero for whoever is not seen. ω says *seen*, *hidden* or *absent*, for each person separately. σ is 1 for seen and hidden. For absent it is untrained and belongs to the operator's `own.time`.

**In words.** The moment writes a table of change, as in FC2. But there is one such table for each thing the governing moment may have been, and she uses all of them, each in proportion to how likely that reading is. No event is marked: "this settles it" is a rate like any other. E adds the same amount to J[1,i], J[2,i] and so on. So behaviour speaks about the present only, and reaches the past only through what each reading had led her to expect.

**What a share means:** how sure she is. Nothing here grows surer by itself.

## 2. What is learned

- **State.** J: two people, four pools, 5 × 5 shares each pool, summing to 1 (192 free numbers in all). It starts a recording from one learned table. In life it is not started again.
- **Input.** x^r, FC2's learned summary of r's last 0.8 s (32 numbers), and the marks.
- **L,** five laws of change per pool: for each reading k, a weight vector over χ for each of the 20 ordered pairs. **G,** 20 weight vectors per pool: when the present takes over. All signs are free.
- **E,** what behaviour tells about the present, from both people (repair of CCFC2 and CCFC3). **D,** the read. η, what is already known.
- L, G, E and D are the same for both rows (Principle 3). J is each person's own. *So one and the same evening may stand as one thing for her and as another in her picture of him.*

## 3. What can be shown by hand

"Exactly" means: with the c-columns of L and G at zero. Otherwise pools read each other's averages and it is an approximation, as in FC2.

### 3.1 What the table is

**k is what was held at the last taking-over, exactly.** *Proof.* A move (k,i) → (k,j) leaves k alone, and the only move that touches k sets it to the i of that instant. Line (2) is then Bayes' rule for this pair of hidden quantities. ∎

**FC2 is inside.** If the five laws are equal, the present obeys FC2's lines and does not know that a past exists. *Proof.* Sum line (2) over k: taking over leaves i unchanged, Λ no longer depends on k, and telling depends on i alone. ∎

### 3.2 One event can bind what comes after

**It stands as long as nothing sets it aside.** Let R be the highest rate Γ over a stretch T in which nothing tells. Then b[k] keeps at least the share e^{−RT}, for any cutting of time. *Proof.* db[k]/dt ≥ −R b[k]. ∎

**It outlives the condition it came from.** Within one law, two pasts of the present approach at rate at least κ_k = Σ_j min_{i≠j} Λ[k; i, j] (CCFC2's bound). With Γ = 0 the standing does not move at all. So after a long quiet stretch what she held then is forgotten, and what remains of the past is *which law she lives under*, whole. FC2 has one table in which holding long and binding long are the same thing.

**It does not count by its minutes.** In a running average over N minutes, an event of m minutes weighs at most m/(N + m). Here its weight is the chance that it took over:

> 1 − exp(−∫ Γ dt), and N does not appear.

*Example,* with Γ = e^u/3000 per second for an act of size u: ten acts of size 1, a second each, take over with chance about 1%; one act of size 10 with chance about 99.9%.

**Long confirmation does not protect against it.** Γ acts on every share of J, whether b[k] is 0.6 or 0.999. Ten good years make a *re-reading* hard, because evidence must be outweighed by evidence. They do not by themselves make a *setting aside* hard. The event must first really have changed the present, since only what is held can take over.

**Where cases are alike.** A standing case speaks only through its law. For acts to which all five laws answer alike, and where the readings expect the same present, it makes no difference and learns nothing. Which moments fall under it is in L, and is learned.

### 3.3 A later event changes what the earlier one was

Let behaviour multiply the present quantity i by g_i, and let p(i|k) = J[k,i]/b[k]. Summing line (2) over i:

> b[k] → b[k] · Σ_i p(i|k) g_i, rescaled to sum 1.

**Each reading of the past is multiplied by how well it had foretold what has now been seen.** ∎

*Example.* She was unsure at the time: 60/40. Under reading 1 the present comes to rest at (0.7, 0.3), under reading 2 at (0.2, 0.8). Long after, nothing of that moment itself is left:

| | now 1 | now 2 | standing |
|---|---|---|---|
| it was 1 | 0.42 | 0.18 | **0.60** |
| it was 2 | 0.08 | 0.32 | **0.40** |

Now something is seen that is four times as likely under "now 2":

| | now 1 | now 2 | standing |
|---|---|---|---|
| it was 1 | 0.168 | 0.288 | **0.456** |
| it was 2 | 0.032 | 0.512 | **0.544** |

The reading has turned, though nothing new was learned about that moment directly. It stays turned: when the present has settled again, quantity 1 is expected at 0.456 × 0.7 + 0.544 × 0.2 = 0.43 and no longer at 0.50. In FC2 with one resting place the same sign fades without a trace.

**Setting aside and reading again are different acts on the same table.** Let the first table be set aside completely. It becomes 0.50 and 0.50 on the diagonal, zero elsewhere.

| | Set aside | Read again |
|---|---|---|
| the present, at that instant | unchanged (0.50) | changed (0.20) |
| what stood until then | gone | still stands, taken for something else |
| depends on how sure she was | no | yes |
| comes from | an act that changes things | a sign, set against what was expected |

**The two halves need each other.**

*(a) Hindsight without binding is worth nothing to a forecast.* If the five laws are equal, everything later depends on the present alone (3.1). No forecast is improved by knowing what the earlier moment was. ∎

*(b) Binding without hindsight is a wrong forecast.* If the laws differ and she is not certain what the moment was, the rule above is forced. It leaves the reading alone only when all live readings had foretold the sign equally well. ∎

*(c) It needs the table, not two rows.* Keep only the margins b and c, as two separate pools would. Then J is taken to be b[k]c[i], so p(i|k) = c[i] for every k, and telling about the present never moves b. ∎ **What carries hindsight is neither the memory of the past nor the present, but the tie between them.**

**The same behaviour can teach opposite things.** An act may raise a quantity under one law and lower it under another. What he shows next then speaks for one reading. After an act of the opposite effect, the same look speaks for the other. A slow pool in FC2 is told the same thing by the same look every time.

**No drift towards kinder or harsher memories.** Averaged over what may still be seen, a reading by telling stays where it is (Bayes). If hers drift, it is because laws or takings-over were learned that way.

## 4. Training data and objective

**Data.** Seamless Interaction, both people, single recordings, never joined.

**Objective.** CCFB2's equation, mostly with one person hidden, the read not told h:

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\big[-\log p\big(Y^{r}_{t,h}\mid \Phi_h(s_t;\,x_{\setminus H})^{r},\ \eta_E\big)\big]
$$

Φ_h is lines (1) and (2) run for a time h; the E under the expectation is CCFB2's evidence. **The read sees the present only.** If it saw the standing row, that row could be paid as a portrait of the day. So the past is paid only for how it governs.

**What it pays for beyond others**
- *Beyond a portrait:* η is one for the whole recording. J is paid when the same act has a different effect after some moment than before it.
- *Beyond a frozen state:* his acts while she is hidden, as in FC2.
- *Beyond a slow graded state:* acts whose effect turns round with what stands, when what stands is itself uncertain.

**How much it can be paid.** From any one moment on, the standing row improves the forecast of *everything* that follows, taken together, by at most ln 5 ≈ 1.6 nats per pool, compared with a forecaster who knows the correct present. *Proof.* The future depends on the past only through (k, i). Given the present belief, all that is left to know is k, and one of five things carries at most ln 5. ∎ **A settled matter is one fact, and is paid like one fact, however long it lasts.** The objective asks about many windows and so counts it more than once. The pay is still thin beside that for ordinary change.

**The order in which it would be learned.** At birth the five laws are equal and the c-columns zero.
1. E and D, from the ordinary forecast. The present begins to lean.
2. The common part of L, and with it FC2.
3. Taking over ties k to earlier leanings. The laws then get a first-order gradient to differ, wherever what the present fails to foretell goes together with k.
4. G only now: its gradient is J[k,i] times the difference between living under k and under i, which is zero while the laws are equal.

So nothing is dead, but it comes last. If Γ starts near zero, k never comes to mean anything and step 3 fails. It should start spread over the pools, from about half a minute to several minutes.

**The simpler solutions training may prefer**
- *Γ goes to its floor.* k becomes one constant of the recording: how this pair is today, as something that decides which act does what. That is useful, but no event settled anything. A matter settled *before* the recording looks like this too. It can be inferred but never seen to happen.
- *The laws stay equal.* FC2 is left. This would be a finding: within a few minutes, people do not live by what one moment was.
- *Two pools of FC2,* the slow one shifting the rates of the quick one. This gives much of the binding and none of 3.3's re-reading. **It is the rival to beat, and I cannot show by hand that it is beaten on these data.** That is my main doubt.

**What would tell.** If the columns of G for behaviour stay at zero, no event is ever *what* settles something. If they do not, one can read from the weights what kind of act does.

**For a real absence** the form says only this: at σ = 0 the whole table stands. At any other speed both sides move at rates learned for hidden stretches, and nothing in the recordings says whether what is settled wears off in time apart.

## 5. When she lives by it

Only J moves; the shared weights do not. As in FC2 §5, her next moment is drawn from her forecast, and she hears herself. She then acts as someone for whom that moment was one thing or the other. Because her own acts are heard as telling, how she goes on behaving also settles what it was for her. No outside truth corrects this for her own row (CCFC3's S1), and I have no repair. Nothing trains her acts through his response, and no expression of his is scored.

**Between pairs.** Two pairs with the same present can answer the same act in opposite ways, because different things stand between them. That inequality is in J and is written by living. The five laws themselves are the same for everybody.

**Removal.** With the five laws made equal, what a hidden person does after an act should no longer depend on anything before the present condition.

## 6. What could no training result ever show?

- **More than one standing case per pool.** Four pools give four. What was set aside cannot be brought back. *Form* (size).
- **That a case grows firmer by being followed.** Courts say it does. Here the rate of setting aside does not know how often a case was confirmed. *A law about people,* and the most serious one. Partly open: Γ reads the other pools, and one of them can come to count, as CCFC3 showed for FC2.
- **Setting aside against being misremembered.** "Something new now governs" and "she now thinks it was always like this" are one and the same move, (k,i) → (i,i). *Form.* Only the first reading is meant, and nothing in the lines secures it.
- **That something she never held can bind her.** Only her own present can take over. What he held can bind her only after it has moved her. *Form,* from Principle 3.
- **That the past has a name of its own.** What a moment was is said in the same five terms as what is now. *Form.* It is what makes k a past moment and not merely a label for a law.
- **That single people live by different laws.** The laws are shared.
- **Re-reading after months.** The rule is learned over minutes. Longer reach is form.

She does not remember *the event*: not when it was, nor what was said. She keeps what it was, as far as it still matters. A need is not served here (Principle 6).

## 7. How it differs

- **Attention** can re-weigh the whole stored past at every step, and so do all of this, if the past is stored. J is of fixed size and says what an event governs, where attention leaves this to be worked out anew each time.
- **State-space models.** Without the c-columns the unnormalised J moves linearly, with a table chosen by the input. So J is a positive state-space model of 25 numbers per pool, with full tables. The common diagonal ones cannot make the effect of an act depend on what stands.
- **Memory networks** address slots and can rewrite one. A rewritten slot has lost what it was taken for before. Here all live readings are kept, each with its present.
- **Gated networks** can imitate it all. LSTM's gate, too, can copy a present value into a lasting one. What is gained is form, not power.
- **FC2.** With 25 quantities in a pool, FC2 contains this, as a table of 600 rates. Here there are 120, and the copying is what makes one side *the past of* the other.
- **FC1's and FC4's lasting numbers** are averages: no event settles, but common experience is learned well. The two could stand side by side.
- **FB6** stores what a moment did to her, for good, under its cue. What it wrote cannot be reread.

**Close relatives.**
- *Fixed-point smoothing:* to keep judging one past instant, carry it along beside the present. J does this for an instant which the process itself chooses, and which governs what follows. In the smoother the past is only looked at.
- *Memory-augmented hidden Markov models* (Wei, Xie and Ma 2021) have a memory variable beside the state. It does not change over time. Here it does.
- *Dayan and Kakade 2000:* the covariance between two weights lets a later lesson revise an earlier one. That is (c), for weights instead of moments.
- *Gershman and others 2017:* whether an old memory is changed or a new one formed depends on whether the same hidden cause is inferred. This is the closest account in psychology. There the past is a cluster to be updated. Here it is a fact that stands, and that may govern.
- *Finite retrospective inference* (Bonnici and Adams 2020): people revise beliefs about a few past states. The span there is fixed.
- *Law and history:* Levi ties the meaning of a rule to which facts later count as similar. Horty and Lamond describe a case as a constraint on later ones. Danto's example, "the Thirty Years' War began in 1618", could not have been said in 1618.

**What I believe is new,** after a short search: the present copying itself into the place that governs it; telling and changing as the difference between rereading and setting aside; and the argument that a forecast pays for hindsight exactly where the past still binds. As a calculation it is an ordinary hidden Markov filter with a structured table.

## 8. Open

1. Does it beat two FC2 pools, one slow and one quick, on recordings of a few minutes?
2. Do matters get settled *inside* recordings often enough to teach G?
3. When pools read each other's averages, do readings of the past become surer than they should?
4. Can firmness that grows with being followed be let in without a second state?

## Sources

No paper was read in full. Through search extracts or abstracts only, 2026-12-22: [Gershman, Monfils, Norman and Niv 2017](https://elifesciences.org/articles/23763v2); [Krämer, fixed-point smoothing, arXiv 2409.20004](https://arxiv.org/pdf/2409.20004); [Dayan and Kakade 2000](https://proceedings.neurips.cc/paper/2000/hash/eb1e78328c46506b46a4ac4a1e378b91-Abstract.html); [Wei, Xie and Ma 2021, arXiv 2106.09226](https://arxiv.org/pdf/2106.09226); [Bonnici and Adams 2020](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2020.00002/pdf); [Levi, An Introduction to Legal Reasoning](https://cyber.harvard.edu/bridge/LegalProcess/levi.txt.htm); [Horty, Rules and reasons in the theory of precedent](https://typeset.io/pdf/rules-and-reasons-in-the-theory-of-precedent-506wnc9adz.pdf); [Lamond, Do precedents create rules?](https://www.cambridge.org/core/journals/legal-theory/article/do-precedents-create-rules/E389DCD2AB7B108FB8F0C7FDA00543FF). Danto through extracts from secondary sources. From memory: Bayes' rule for hidden Markov chains, the bound on information by entropy, LSTM.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
