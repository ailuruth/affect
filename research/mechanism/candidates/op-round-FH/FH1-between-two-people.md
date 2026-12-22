# FH1: between two people

Designer FH1, round FH, 2026-12-22. Builds on FG3 §3.6, FG5, CCFG1 §4e and CCFG2 §4e. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** Two people who see each other are moved by what each takes the other to be. That circle is part of the law and is no mistake. The mistake enters when the *model* is denied looks that the two people did see. It then replaces those looks by nothing. I let it **imagine the hidden looks**, by drawing them from its own forecast, and hear them as if they had been seen.

**What comes out**
- **In full view there is no false firmness between two people.** The circle runs on what both of them saw (§3.1).
- **When looks are hidden, the error is exactly one covariance,** and that covariance is the missing "both well or both not" (§3.2).
- **With imagined looks nobody's law changes when the model looks away.** "Both or neither, I do not know which" is then said by a few weighted courses, with no new number to learn (§3.3).
- **The telling table F goes.** What his look tells about her follows from how she would have moved him.
- **CCFG1's cut is refused.** One set of weights cannot serve both seats under it (§3.4).
- **What stays open:** a real absence, and things no look ever shows (§3.5).

## 1. The operation

Line (1) is unchanged.

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad y^r\sim p\ \ \text{where } h^r=1,\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

**Count.** In living nothing is hidden, so there are six assignments: u, Λ, c, z, read, s. In recordings the drawn look is a seventh. Averaging over courses belongs to the objective (§2); whoever counts it as a step has eight there. Five are trained, as before.

**Against the brief's operation.** Line (2) loses h·diag(Fu) and the table F (8 channels by 20 places, 160 numbers). Line (3) gains one draw. No learned number is added.

**The three marks**
- *Seen:* D weighs the look, and ξ carries its "seen" entry.
- *Hidden (h = 1, recordings only):* the look is drawn from (3). From there on it is treated as seen: ξ is built from it, and both tables hear it. It does not write z, because an imagined look is no evidence about a person (v is 0 for it). A window that was not measured is treated the same way, since the two people did see each other.
- *Absent:* there is no look, so D is 1 and ξ is 0. σ is untrained (`own.time`).

**At a return** the last look y₋ was only imagined, so the first real look is scored without it: D then stands on its centre at full width, as at a beginning. Otherwise every course would be punished for the wrong last frame. This is exact only if the stretch was long against the time the carry-over κ needs to fade.

**What c^∘ means.** It is what can be taken from her *looks that reached him*. It is not her private knowledge of herself. His row reads it as "what he takes her to be". So if she moves her face where he cannot see it, c^∘ must not hear that. Otherwise he would be moved by something he never got.

A share still means *how sure*, a place *which*.

## 2. What is learned, from what

**State.** Per person: 625 shares and z. In recordings, a handful of courses of the two tables beside each other.
**Learned.** ℓ, L, M, Q, D, ψ, the starts of z. No F. Shapes and birth as in the brief.
**Data.** Single Seamless Interaction recordings in 100 ms windows, both people, never joined in time.

**Objective.** CCFB2's equation in CCFD2's chained form, for both seats at once. Let j run over K courses, each with its own imagined looks for the hidden windows H:

$$
\mathcal L=\mathbb E\Big[-\log\frac1K\sum_{j=1}^{K}\ \prod_{(r,t)\notin H}p_j\big(y^r_t\,\big|\,y_{<t}\big)\Big]
$$

Read as a chain, this is: score a piece, show it, score the next. Each course carries a weight, the product of its scores so far. The next piece is forecast by the weighted average. Where a course has lost nearly all its weight, it can be restarted from a better one. Within each course, the read sees only the asked person's own last look.

The questions are the brief's: both seen; one plain and then acted on; one hidden; both hidden, sometimes for most of a recording; some with numbers held at their start.

**How the slope passes a draw.** Draw with the present weights held still, and give each course the factor "how likely these imagined looks are now, over how likely they were when drawn". The factor is 1 in value, but it has the right slope. This is a standard device. The slope of the *inner average* is then right. It gets noisier as the hidden stretch gets longer.

**What pays for it, and when**
- *Nothing has to be learned first.* The ability has no weights of its own. L, ℓ and M are paid by the square from the seen windows, as today.
- *The partner's telling* (F's old work) appears as soon as L or M does. A look of his that fits what the imagined her would have caused makes that course heavier.
- *Shared doubt* pays at a return of both. If each course leans by ±m on both people, the return tells ln 2 − H(½(1 + m²)) nat. *Example:* 0.38 at m = 0.9, 0.03 at m = 0.5, and about m⁴/2 for small m. So it is worth something only where people are plain.

**Beyond a portrait and a slow graded state:** *how two people return together* after a stretch in which nobody told the model how it went. Two portraits, or two slow states run apart, get each person's share right and the pair wrong. A prompt that both share is a rival explanation. The scene η has to be used up first.

**A real absence, in one sentence.** Nothing here teaches it: imagined looks stand for looks that happened, and in an absence none did.

**Removal (Principle 5).** Use one average in place of the courses. Then two people come back alike no more often than chance would have it, given each one's own share.

## 3. What can be shown by hand

### 3.1 In full view the circle is no error

Suppose people follow the lines: each is moved by their own places, by what was shown, and by what can be taken from the other's looks.

**Claim.** Given everything shown, the two arrangements are independent, each with the law c^r. Neither person could guess the other better by using what they privately know of themselves.
*Proof.* Start from a product. The rates of r read r's own places and functions of what was shown, so both parts move separately. Each look comes from its owner's places alone, so hearing multiplies each table by its own factor. The product remains a product (CCFG1 §4e). Hence knowing one's own place adds nothing to the guess about the other. ∎

Two consequences:
- **"What I think you think I am" closes after one turn.** There is one guess about each person, and both people can use it.
- **Firmness that arises this way is true under the lines.** If each takes the other to be cool, and each cools because of it, then both *are* cool, with the chances that c states. For her this holds by form: her place has the law c^∘. For him it is a claim that recordings score at every seen window, with no covariance left out.

So FG3's 14t, in full view, does not measure an error. It measures whether two people can *settle* each other. That is a fact about people which training may show or refuse.

### 3.2 What today's operation gets wrong when looks are hidden

Write ĉ^A, ĉ^B for the guesses the two people really have, and an average ⟨·⟩ over the looks the model was denied.

**1. A tie is lost.** The flow of A's shares is ĉ^A Λ^A. Because the average over s̄ is taken *last*, Λ^A is linear in the other's whole table. So, leaving his looks (L) aside for a moment,

> true flow = ⟨ĉ^A Λ^A(ĉ^B)⟩, today's flow = ⟨ĉ^A⟩ Λ^A(⟨ĉ^B⟩),

and the difference is exactly the **covariance of the two people's guesses.** ∎ It is zero at first and grows as each person's looks move the other. This also answers the brief's question about the one average that remains. Averaging the guess about the other does not itself change anyone's law. Losing the tie does.

**2. His push is lost.** With ξ at 0, today's rate is e^{ℓ}. The truth is ⟨e^{ℓ + L·u}⟩, since he went on being seen by *her*. *Example:* if L·u scatters normally around zero with spread 1, the true rate is e^{1/2} = 1.65 times larger. So a person moves 1.65 times faster when the model watches. ℓ is asked to serve both, or the "seen" entry of L must absorb the difference. That entry was then trained on something false, namely that nobody was looking.

**3. The firm answer is really false here.** *Example:* each person has one part with two places. A leaves agreement with what he takes B to be at λ/x, and disagreement at λx. The same holds for B. Let looks be plain, so that guess and place coincide. The pair then breaks agreement at 2λ/x and restores it at 2λx. In the long run they agree with chance x²/(1 + x²), **90 % at x = 3**, on either side equally. Today's operation says 50 %, *for every M*. Both hidden, no training can teach it better. The miss costs ln 2 − H(0.9) = 0.37 nat at a plain return.

With FG3's four-part people and 14t > 1, it is worse: from a small lean, today's two tables become firm and stay so. The truth, with plain looks, is one finite chain over both arrangements. It has one rest and changes sides in the end. ∎

### 3.3 With imagined looks, nobody's law changes

**Claim.** Let z be held. For every choice of hidden windows, the average over imagined looks of the product of the scored chances is the exact probability of what was seen, under the very law that holds in full view.
*Proof.* By §3.1 the chance of all looks, seen and hidden, is a product over windows and people of the forecasts in line (3), each given all looks before. Draw the hidden ones from their own factors. The factors that remain are those of the seen looks. Averaging over the draws sums out the hidden looks. ∎ (The first look at a return is exact as far as §1 says.)

**What follows**
- **F is no longer needed.** One table foretells and hears, now also between two people. His look tells about her exactly as far as she would have moved him.
- **Full view and hidden questions ask for the same weights.** Both are now scores of one law, so if people followed the lines, both would be best at the same place. Today they pull apart even then, by points 1 and 2 above.
- **Shared doubt has a small form.** Σ_j w_j c_j^A(s) c_j^B(s̄) is a table over *both* people, kept as a few products instead of 625² shares. One course may say "both well", another "both not".
- **False firmness goes as far as looks say something.** Each course may be firm. The looks imagined in it differ from course to course, throw courses to different sides and back, and the average keeps the doubt. In mathematics this is known: a noise that all share can give back a single rest to a law that reads its own average (§4).
- **Today's line is the first term of this.** The average over an imagined look of the table that heard it is the table that heard nothing: Σ_y p(y)·c D(y)/p(y) = c. So for one person alone the draws change nothing. They matter only through the other person.

**What few courses cost.** The logarithm of an average of K courses is too low by about V/(2K), where V is the relative variance of the weights (from memory; second order).
- *Both hidden:* two equally likely sides, and a return that fits one at 0.9 and the other at 0.1, give V = 0.64. The bias is 0.04 nat at K = 8.
- *One hidden for half a minute:* suppose the seen partner's looks tell 0.002 nat per window about the hidden person. Over 300 windows the log-weights scatter with variance 1.2, V = e^{1.2} − 1 = 2.3, and the bias is 0.04 at K = 32.

*Its direction matters.* The bias punishes courses that differ. So **with too few courses, training prefers people who hardly move each other.** That is a wrong lean about people, put there by the estimate. More courses, or restarting them more often, shrink it.

### 3.4 CCFG1's cure: let his table hear only her looks

CCFG1 is right that it leaves one rest in silence. But it repairs something that §3.1 shows to be no error in full view, and it costs three things.

**1. One set of weights cannot serve both seats.** In the asked seat, a person's rates carry the factor G = Σ_{s̄} c(s̄) Π M(s̄), over the other's four parts. In the partner's seat they carry 1.
*Claim.* The two seats give the same person the same table for all guesses only if every cross-person factor is constant, that is, if the voice between people is idle.
*Proof.* Equal flows from equal tables need G = 1 for every guess c that can occur. G is linear in c, and guesses fill an open set, so Π M(s̄) = 1 for each s̄ alone. Changing one part of s̄ at a time shows that each factor is constant. ∎
So one person at one moment, with one past, would have two laws. The recordings could not say which is right, since "she" is only a label there.

**2. He is moved by her raw look, never by what it means for her.** u reads ξ as it is, and g can only scale it. The guess about her has subtracted her resting face b and allowed for her loudness l. *Example:* someone's mouth corners rest low. The cut leaves him pushed by that in every window for as long as they talk. With the guess, it is explained away.

**3. He forgets her after 0.8 seconds,** unless one of his own four parts is spent on echoing her. That echo would again hear raw looks.

*A middle form* is a plain table for each person (cross-person factors at 1), read by a second, full one. It gives one rest and treats both seats alike. But it doubles the state, and the plain table is a law known to be wrong, using the same ℓ and L as the right one. I set it aside.

*FG5's draws between people.* CCFG1 showed that support within a person amplifies them (1.25 m). They also give up FG4's third thing between something held and something he seems to hold. With §3.3 there is no longer a reason to take them for recordings.

### 3.5 What is not cured

- **What no look shows.** If a part of hers and a part of his never show, all courses are alike, and the two guesses can settle each other for good. Under the lines this is true (§3.1). It is still a firm opinion with nothing seen under it, and five minutes teach little about how long it should last.
- **Apart.** The same circle runs whenever time runs and no look comes. *This depends on `own.time`, which I do not decide.* If time does run, there is one place where CCFG1's cut costs nothing that was ever learned: **his row, while they are apart.** Nothing trains it there. If it then read even shares for her in place of c^∘, his table would have one rest, and hers, reading his, would too. I leave this in reserve, because it is a rule set by us.
- **Out of sight.** A look now counts in every window of training. So the "seen" entry of L is always 1 there, and only its *sum* with ℓ is learned. How a person moves with nobody in view is therefore untrained. Before, it was trained on hidden stretches, that is, on the wrong thing. The gap is the same, but now it can be seen.

## 4. How it differs

| | |
|---|---|
| **Attention** | conditions on what is given. A gap is masked, and its uncertainty is not carried on as separate possibilities |
| **State-space models** | a linear one keeps doubt between two people as a covariance, but in one normal shape, never as two sides. Selective ones carry one course |
| **Memory networks** | nothing is looked up here |
| **Large recurrent models that sample** | can do the same. They have no exact table within a course, so all doubt must be sampled |

**The tool is old, and I say so plainly.** Tables kept exactly inside sampled courses are *Rao-Blackwellised particle filtering* (Doucet, de Freitas, Murphy and Russell 2000). Training on the logarithm of the averaged weight is the *filtering variational objective* (Maddison and others 2017). Filling in unseen players from learned models of the others is done for football (Omidshafiei and others 2021). Splitting a table over many parts into products, with an error held down by mixing, is Boyen and Koller's method; today's two tables are its simplest case. One guess that all share because it rests on what all saw is the *public belief* of the Bayesian Action Decoder (Foerster and others 2019). Laws that read their own average, under a noise common to all, are *McKean–Vlasov equations with common noise*, where uniqueness of the rest is known to come back in some cases.

**Nearest earlier designs.** FD6 kept ties by running many *places*, deaf to what was shown. Here the courses differ only in imagined looks, and they hear. FG3 named the joint table of 625² as the exact cure. This approximates it, and becomes exact with many courses. CC6 of an early round used the same kind of objective for another operation.

**What may be new,** each a small step: that the averaged-last product makes the error exactly the covariance of two people's guesses; that in a pair, hiding a look from the model must not hide it from the partner; that F follows from the rest and can go; and the two-seat proof against the cut.

## 5. What could no training result ever show, because this forbids it?

**Freed**
- That two people go together in a way the model was not shown.
- That a hidden person goes on moving the other, and by how much that depends on what they hold.
- That his look tells about her by a rule of its own (F). This was a freedom to disagree with the forecast, and I count its loss as a gain. It has one honest use, the next point.

**Still forbidden**

| | Kind |
|---|---|
| that something strikes both at once without either moving the other: a noise, a joke in the prompt. In a seen window the two looks are independent, given the past. F could partly carry this in hidden stretches; now it must pass as influence, or through η | **law about people** |
| that what he holds and never shows moves her | structure |
| that a person reads the other differently from an onlooker who saw the same | **law.** There is one guess about each person, not two |
| that his doubt about her moves him as such, beyond the average | **law** |
| that what she takes herself to be, apart from what she is, moves her | **law**, kept from the brief |
| that living changes the law by which she is moved | the standing rule |

## 6. Do I recommend it, and where is the doubt?

**Yes:** the line of living gets shorter, a table of numbers goes, and the score stops teaching a second law for people nobody watches. If draws in training are refused, keep today's lines. In that case ask hidden questions mostly with *one* person hidden, and do not read the cross-person factors of M from questions that hid both.

1. **The main doubt: imagined looks are poorer than real ones.** D scatters each measured number by itself, while real faces move as wholes. Long imagined stretches may drift to looks nobody shows, and L will answer them. The return scores this, but late and noisily. The same D also makes her own face in living, so the fault would exist anyway; here it gets a price.
2. **Small pay.** If strangers move each other faintly in five minutes, courses hardly differ, and all this equals today's operation without F. Then only the shortening remains.
3. **The bias of §3.3** leans towards people who do not touch each other. I have shown its size only in two examples.
4. How noisy the slope becomes over a stretch of minutes is open. By hand I can only say that it grows.
5. Exactness needs z held. That imagined looks do not write z is a choice; people's real guesses about each other's faces did go on improving in the hidden stretch.

## Sources and what was read

**In the repository, in full:** the common instructions, brief.md up to the part on foundations files, problem-core-operation.md, the FH brief, Report 158, the three critiques of round FG, FG3, FG5, FF2. **In part:** Report 157, CCFB2 §1.3, CCFD2 §2.0 and §2.6, CCFE2 §2.0, seamless-interaction.md (search hits). **Not read:** FG1, FG2, FG4, FG6 and FD6, except through critics; other files of this round. A word search of the op-round folders for imagined looks, sampled courses and common noise found CC6's use of the objective, and nothing that fills in a hidden person's looks. The search was by words and could miss it.

**On the web, no paper read in full.** Abstract, through a page summary: [Maddison and others 2017](https://arxiv.org/abs/1705.09279). Search extracts only: [Rao-Blackwellised particle filtering](https://arxiv.org/pdf/1301.3853); [Murphy's chapter on dynamic Bayesian networks](https://www.cs.ubc.ca/~murphyk/Papers/dbnchapter.pdf), for Boyen and Koller; [Omidshafiei and others](https://arxiv.org/abs/2106.04219); [the Bayesian Action Decoder](http://proceedings.mlr.press/v97/foerster19a/foerster19a.pdf); [McKean–Vlasov equations with common noise](https://arxiv.org/pdf/2306.16130) and [their invariant measure](https://arxiv.org/html/2509.17114v1). These concern continuous spaces; I found no result for finite ones, so §3.3's remark on a single rest is an analogy, except for plain looks (§3.2). **From memory:** the bias V/(2K) and the slope of a frozen draw. One search per topic, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
