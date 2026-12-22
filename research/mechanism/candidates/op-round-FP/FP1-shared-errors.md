# FP1: shared errors

Designer FP1, round FP, 2026-12-22. New field: stemmatics, how editors trace copies of a lost text. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** Of him there are only copies: several accounts, each foretelling his next look and each wrong in its own way. An account that repeats another one's mistakes and adds some of its own has nothing to say. An account that errs alone, elsewhere, does. *And no belief may be its own ancestor.*

**The result in short**
- The editors' rule for throwing out a copy of a copy falls out as an exact zero (§1.1). Weighing by fit cannot find it.
- The arithmetic is old. Weighing by shared errors *is* least squares in other words (§4). What may be new is the order of descent, and what it does between two people.
- Under given looks everything in the state fades, for every value of the learned numbers (§1.2). The two who hold each other *in silence* cannot occur.
- It has no either-or, nothing that switches, and it foretells blinks badly. I do not offer it as a full rival. It may be a rival for the part "how he reaches her".

## 1. The operation

r is either person and r̄ the one opposite. ∘ is she, or whoever sits in her seat. Each person has nine **witnesses** k. Each is a complete account of that person's next look in thirty directions i. They come in three generations g:
- **First (1 to 5).** Witness 1 is the *ordinary face* x̄ and never moves. Witnesses 2 to 5 follow the person's own looks, each at its own speed.
- **Second (6, 7).** These may also be pushed by the other's first generation.
- **Third (8, 9).** These may also be pushed by the other's first two.

$$
\textbf{(1)}\quad x^r_k\leftarrow\bar x^r+\lambda_k^{\sigma}\odot(x^r_k-\bar x^r)+a^r(1-\lambda_k)\alpha_k\odot(y^r-\bar x^r)+U O_k e^r_{g(k)},\qquad e^r_g=\tanh\!\big(Q_g[\,b^{\bar r}z^{\bar r}_{<g},\,z^r_{<g},\,1]\big)-\tanh\!\big(Q_g[\,0,\,z^r_{<g},\,1]\big)
$$

$$
\textbf{(2)}\quad C^r_i\leftarrow(1-\gamma a^r)\big(\bar C^r_i+\mu^{\sigma}(C^r_i-\bar C^r_i)\big)+\gamma a^r\,\varepsilon^r_i\varepsilon^{r\top}_i,\quad \varepsilon^r_{ik}=y^r_i-x^r_{ik},\qquad h^r\leftarrow\nu^{\sigma}h^r+(1-\nu)a^r
$$

$$
\textbf{(3)}\quad w=\frac{C^{-1}\mathbf 1}{\mathbf 1^{\top}C^{-1}\mathbf 1},\quad p(y^r_i)=\mathcal N\Big(w_i\!\cdot x_i,\;\; C_{11}-h^2\big(C_{11}-\tfrac{1}{\mathbf 1^\top C^{-1}\mathbf 1}\big)\Big);\qquad y^\circ_i=\text{mean}+\text{spread}\cdot(q_i-\lambda_q q_i'),\;\;q\leftarrow q'
$$

**In words**
- **(1) What does each witness say now?** It fades towards the ordinary face, hears the person's own look (α = 1 in the first generation), and is pushed by what reaches it. An ear hears z, *what each earlier witness adds, times that witness's say*: z = w ⊙ (x − x̄), with w worked out among those earlier witnesses alone. It hears the other person's and the listener's own, so what someone is in the middle of changes how a smile lands. The subtraction leaves only the difference the other makes.
- **(2) What did they get wrong together?** ε is each witness's miss at this look. C is a running table, one per direction: who misses together with whom. It is drawn back to a learned table C̄. h says how lately this person was heard.
- **(3) Whose word counts?** w is each witness's **say**. The says add up to one, and one may be negative. If the person has not been heard, doubt climbs back to what the ordinary face alone leaves.
- **Her look** is drawn from the same forecast. Its chance part comes from q, a lasting amount that is hers alone. Here q = λ_q q′ + a fresh unit draw, so q′ is where q goes next (§1.4).

**What a say means.** It is neither how sure she is nor how much of something he holds. It is *how much this source adds to the others*.

**Marks.** *Heard:* a = b = σ = 1. *Lost while together:* a = 0, b = 1. Witnesses fade, h falls, doubt grows, and he still reaches her as she last took him to be. *Absent:* a = b = 0 for both, so every e is exactly zero, and σ is untrained (`own.time`). *A real absence:* the form leaves who he is standing (x̄ and C̄) and lets the rest run back to it at a speed no recording teaches.

**Count.** Three equations and **seven assignments**: e, x, C, h, (w, spread) as one solve, her look, q. Counted strictly, with ε and the spread by name, there are nine. Recordings use the first five.

### 1.1 What weighing by fit cannot see

Trovato gives Maas's test like this: B derives from A if B has all significant errors of A and at least one of its own. Such a copy is of no use, unless it preserves passages later lost in A.

> **Claim 1.** *Let B's miss be a mixture of the misses of earlier witnesses, with parts adding up to one, plus an independent error of its own. Then B's say is exactly zero, and no other say changes.*

*Proof.* Let C be the table of the earlier witnesses and c the shared misses of B with them. Then c = Cs with 1·s = 1. A new witness raises the certainty 1ᵀC⁻¹1 by (1 − cᵀC⁻¹1)² / (C_BB − cᵀC⁻¹c), and its say is in proportion to 1 − cᵀC⁻¹1. Here cᵀC⁻¹1 = s·1 = 1. ∎

So a copy with several exemplars (*contamination*) is thrown out as well.

*Example.* A misses with mean square 1, B with 1.5.

| Shared part | Say of A | Say of B | Spread² | Meaning |
|---|---|---|---|---|
| 0 | 0.6 | 0.4 | 0.6 | two sources |
| 1 | 1 | **0** | 1 | B is a copy of A |
| 1.1 | 1.33 | **−0.33** | 0.97 | B has A's fault, only stronger: lean back |

In all three rows both fit equally well. **Any rule that reads only how well each account fits gives the same weights three times.** With positive weights it also never leaves the space between the accounts. The deeper difference: weighing by fit assumes that one of the accounts is true. Here none is.

**What this says about someone.** Let A be a witness of the second generation, *how he looks because of how I look*, and B his own latest look.
- For one man, whatever in his smile goes beyond hers is gone in the next moment. B is then a copy of A, and his smile is **an echo of hers**.
- For another man, with the same smile and the same two fits, the misses are independent. His smile is **his own**.

Her third generation hears B with say 0 in the first case and 0.4 in the second. The same smile moves her differently because it comes from somewhere else. That number belongs to the pair and starts from a learned value.

*One limit of this claim.* The carried operation already treats shared error rightly *inside one law*: its amounts, their spreads and their ties do so. What it lacks is a descent that differs between people and is learned in this meeting.

> **Claim 2.** *An error that all witnesses share changes no say, and it is a floor under the doubt.*

*Proof.* For C = P + ρ11ᵀ, C⁻¹1 is P⁻¹1 divided by 1 + ρ·1ᵀP⁻¹1. So w stays, and the spread² is 1/(1ᵀP⁻¹1) + ρ. ∎

Three things follow:
- The jitter of the look itself, by which all are judged, drops out of the says.
- Ten accounts that descend from one glance make her no surer than one. This is the opposite of "sure too early".
- The method has the editors' own limit: a fault in every copy shows only as doubt, *that* she is wrong and not *where*. The rest is conjecture, and nothing here conjectures.

### 1.2 Everything fades under the same looks

> **Claim 3.** *Two different pasts, followed by the same looks and marks with σ > 0, draw together at the rate of the slowest of λ_k, μ and ν. This holds for every value of the learned numbers.*

*Proof.* Go through the generations.
- *First:* its difference is multiplied by λ_k in every window.
- *Its block of C:* the difference is multiplied by at most μ, plus a part that goes to zero with the first. C never falls below (1 − γ)(1 − μ)C̄, so w depends smoothly on it. Hence z of the first generation draws together, and so does e₂.
- *Second and third:* the same two steps again. No later generation feeds an earlier one, so the chain ends. ∎

*Limit.* In the chain a later difference may grow briefly before it fades. "A fixed share in every window" is true of each link and not of the whole.

**No belief is its own ancestor.** The lock "she is in it because she takes him to be in it, and he because she is" needs a circle, and here there is none. She can still work herself up, but only by *showing* it and seeing what comes back.

*The endless blink* cannot arise either, because no part explains the looks away for another. The price is below (§3).

*While he simply sits there,* all his moving witnesses run to his still face and miss together. By Claim 2 that says nothing about descent. C forgets towards C̄ and she takes him for an ordinary source again. Nothing gets surer.

### 1.3 In a life, her own looks teach her nothing about herself

> **Claim 4.** *Let C average slowly. If she makes her looks by line (3) with the says w, her own table drives w back to the learned w̄, from anywhere.*

*Proof.* w is the set of says, adding up to one, that would have foretold the heard looks with the least square error, mixed with C̄. Let φ be the share of C̄ in the table and M the mean of xxᵀ. Her look is w·x plus something independent of x. So the heard part is least at w itself: it confirms whatever stands and pulls nowhere. The minimum of the mixture is therefore

> w_new − w̄ = [φC̄ + (1 − φ)M]⁻¹(1 − φ)M (w − w̄), read along directions that keep the sum at one.

Measured in C̄ this shortens every distance, whatever M is. ∎

So the rule "her own act is not news" holds here on average and need not be imposed. *Assumed:* slow averaging, and h = 1.

*Open:* whether the witnesses themselves always draw together in a life. With no negative say and no pushes they do, since then |w·x| ≤ (1 − w₁)·max|x|, and the ordinary face has a share w₁ > 0. With negative says, or with the circle through two visible faces, I have no proof.

### 1.4 She is the original

Of him there are only copies. She has something no copy holds, and that is q.

> **Claim 5.** *Her looks follow exactly the learned law, and yet q lasts, leans her face, and cannot be known from any look so far, not even by her own accounts.*

*Proof.* Let q = λq′ + n with n a unit draw, so q has variance 1/(1 − λ²). Turned round in time, the part used up in this window is ξ = q − λq′. Its variance is 1, and its covariance with q′ is λ/(1 − λ²) − λ/(1 − λ²) = 0. So ξ is independent of q′ and of all that follows. By repetition, all parts used so far are independent of one another and of the q that stands now. The law of line (3) asks for nothing else. ∎

Given q, her next look leans by (1 − λ²)q. *Example:* for a lifetime of 2 s this is typically 0.3 of a spread per window, always to the same side until q has worn off. In words: *something in her is on its way out.* No step 𝒯 is needed. **The price:** q may lean her face and decide nothing else. If an ear heard it, the law would break. Nothing trains q. It is our choice of what she is.

## 2. What is learned

**Input:** thirty measured numbers of each face per 100 ms, and the marks. **Output:** a bell for each person's next look.

| Learned, shared by all | Numbers |
|---|---|
| the turn of the thirty measured numbers, and their noise | 465 |
| the ordinary face of people in general, from which x̄ starts | 30 |
| fading λ: one factor per moving witness, one per direction | 38 |
| α of the four late witnesses | 4 |
| C̄: two 9 × 9 symmetric tables, with three sizes per direction | 180 |
| γ, μ, ν, and how far a pair's own C̄ may leave the common one | 4 |
| U: eight ways of the face, for hearing and for pushing | 240 |
| Q: fourteen ears per later generation, each with one number per witness, per way and per person | 756 |
| O: 2 witnesses × 14 ears × 8 ways, twice | 448 |
| **all** | **about 2,165** |

**Running, per person:** 240 for the witnesses, 1,350 for C, one for h: **about 1,590.** Known and still: x̄ and the pair's C̄, both from the session's other recordings. In her also q, thirty per lifetime.

**Forbidden by form, so no training could show it**
- *That a smile moves her although it says nothing about how he will be next.* Being moved is tied to foretelling. Six learned numbers, one added to the say of each witness an ear can hear, would free it. I would try that first.
- That he is in *this* or in *that*; that something begins or ends at a stroke.
- More than three generations. This is form, and the reason is Claim 3.
- That her act moves her through what she *expects* it to do to him before she has shown it.
- That he changes her ordinary face or her C̄ (on purpose).

## 3. Data and objective

Single recordings, both people always in view, one by lot in her seat. The objective is CCFB2's equation in CCFD2's chained form: score each next look of either person, show it, score the next. Nothing else is rewarded. The read sees only the asked person's own witnesses.

**What it pays for, and when**
1. *From the first step:* the four speeds and the fixed table C̄.
2. *Next, the pushes.* There is a trap here. A late witness that begins as a mere copy has say zero by Claim 1, and then no gradient reaches its ears. So at birth α and λ of the late witnesses must differ from those of the first generation, and O must be small but not zero.
3. *The running table.* C learns by hearing, without a gradient. Only γ, μ and C̄ are trained.
   - **It is paid whenever people differ in descent at all.** Let B be how much the best says differ between people (in squared error) and V the error of estimating them from what was heard. Giving the heard part the share s leaves (1 − s)²B + s²V, which falls from s = 0 on if B > 0.
   - *How much* is open. Eight free says over about 700 windows cost roughly 8/1,400 nat per window and direction. Without C̄, descent would have to save about one per cent of the squared miss.

**What neither a portrait nor a slow graded state gives.** A portrait knows his usual face. A graded state with fixed weights gives every pair the same descent. The pay here is for *which of his signs repeats another, in this pair*. **What simpler solution would training prefer?** γ = 0, a plain linear forecaster, if people hardly differ. Then the idea is dead, and I cannot show by hand that they do.

**What else would training do with C?** Speech will take it. While someone talks, the quick witnesses err together, so C will first learn *talking or listening*, and μ will settle at seconds instead of a minute. "Echo or his own" would then be left to the pair's C̄, from the other recordings. A second C at a slower speed would repair this at 1,350 running numbers. It is not in the form.

**Where it loses.** One bell per direction foretells a blink badly. All witnesses miss it at once, and in the next window the quick one has copied it and errs alone. Against the carried operation I expect a loss of some hundreds of nat per recording from blinks alone (rough).

**How does a wrong story end here, and who pays?** Under given looks by itself, within a few lifetimes of C (Claim 3). The forecast pays for it in every window it is wrong. If all accounts are wrong together, doubt rises and say moves to whoever errs least, often the ordinary face.

**Deaf or firm?** The form can tell them apart. *Deaf:* the witnesses that hear the other have no say in this person. *Firm:* among the person's own witnesses the slow ones have it.

## 4. How it differs

**Is it another operation, or another picture?** Honestly, half of each. Granger and Ramanathan (1984) showed that forecast weights from shared errors equal a regression of the outcome on the forecasts with weights adding up to one. So lines (2) and (3) are least squares that forgets, applied to nine accounts. The answer to the brief's question is therefore: *yes, a state can be made of accounts compared by what they got wrong together, and this turns choosing among accounts into regressing on them.*

- **Attention** compares a query with stored contents, and its weights are positive. Here accounts are compared by their misses against something none of them holds, and a say can be zero for a well-fitting account, or negative. A deep attention model could learn to imitate this.
- **State-space models** have the traces of line (1). In a linear one the weights are the same for every pair.
- **Layers that solve least squares while they run** (MesaNet, von Oswald and others 2025; in this search FC4's lasting table) are the nearest kin of lines (2) and (3). They regress on learned keys. Here the keys are whole forecasts, so the solution can be read as *who copies whom*, and nested parts of one table serve as say for each generation.
- **Memory networks** keep episodes. Nothing is kept here.
- **Mixtures of experts and switching models** take one account to be true.
- **Biology** estimates an ancestor from living species with a table of shared branches. As I recall it, this is the same formula as the mean in line (3).
- **Double counting.** Krishnamurthy and Hamdi remove "data incest", news that comes back to its source, on graphs without circles. FD1 of this search counted agreeing voices. Claim 3 is a cousin of both. The difference is that here generations bind two people's states within one learned law.
- **q** resembles the insider in Kyle's and Back's market models, whose trades nobody can tell from noise.
- **Against FM5** (512 graded numbers): it could forecast as well or better. It cannot promise that what he set going in her fades, nor hold something of hers that has not shown. That is our reason for the form.

*Possibly new, as far as a short search shows:* generations of accounts across two people so that no belief is its own ancestor; being moved in proportion to what a source adds; a private lasting amount that leaves the learned law untouched.

**Against the operation carried on:** a rival for one part. Its silent pair could be cured by the same order. Let each person be guessed twice, first without the other's pushes and then with ears that hear only the first guess. The circle between two people is then gone, at the price of a second running guess of about 3,070 numbers. The endless blink stays, since it lives inside one person's guess.

**Main doubt.** Whether people differ enough in *descent*, beyond how expressive and how quick they are, for the running table to say anything but "he is talking".

## 5. Sources

**Read in the original:** Trovato, "Neo-Lachmannism: A new synthesis?", in Roelli (ed.), *Handbook of Stemmatology* (2020), pp. 109–125, my source for Maas's rules. **Read only as abstract, summary or search extract:** the Helsinki stemmatology wiki on indicative errors; Granger and Ramanathan (1984), through later reviews; von Oswald and others (2025); Hamdi and Krishnamurthy (2013); Campi and Çetin on Back (1992). **From memory:** the ancestor estimate in biology, Kyle, and the block formula in Claim 1. Maas himself I have not read.

**In this search:** the brief, the two operator decisions, Report 166, sections 4 to 6 of the three critiques of round FO, CCFB2 §1.3, CCFD2 §2.0; the opening parts of FC4, FD1 and FM5. **Not read:** the designs FO1 to FO6; seamless-interaction.md beyond a word search; the other sections of the critiques.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
