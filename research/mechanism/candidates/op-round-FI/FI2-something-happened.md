# FI2: something happened

Designer FI2, round FI, 2026-12-22. Builds on CCFH1 §4e, CCFH3 §4h, FH1, FH5 and FH6. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** Give the two people one more place that belongs to neither: **o**, which is 0 or 1. Nobody shows it, and nobody's state or look moves it. While it is 1, parts may move for a reason that lies in no person. That reason is **added** to the ordinary one, not multiplied with it.

**What comes out**
- **One term, one place, 82 numbers.** It serves parts within a person and the two people alike (§1).
- **Most of what parts a jolt from influence can never be seen in recordings.** If the two people never move in the same tenth of a second, every common cause has an exact double in which each is moved only by what was shown (§3.1). The evidence lies in coincidences, and in what fits a short form.
- **It has to be a sum.** Only then does a known reason clear the unknown one: his laugh at her joke is then no sign that something else happened (§3.3).
- **What changes in her life is mainly what she expects of him,** not how she follows him. Without o she takes her own face to be more powerful than it is, and then finds him cold (§3.5).

## 1. The operation

o has one value, shared by both people, and stands in both tables. s′ is s with one part moved from k to i.

$$
\textbf{(1)}\quad \Lambda^r_o[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot(g^r\odot Q^{\top}\xi^{\bar r})}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]\;+\;o\,J_{ki},\qquad \Lambda^r[o,o']=\rho_{oo'}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)\odot p^{\bar r}_o\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p^r_o=\sum_s c^r(s\,|\,o)\,D^r_s(y^r\,|\,y^r_-),\quad p\big(y,\bar y\,|\,\text{shown before}\big)=\sum_o c(o)\,p^r_o\,p^{\bar r}_o,\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\quad y\sim\begin{cases}D^\circ_{s^\circ}&\text{her own look, in living}\\ p&\text{a hidden look, in recordings only}\end{cases}
$$

**Count.** Six assignments, as before: Λ, c, z, read, her place, the look. Whoever counts p_o apart from p has seven.

**Against the brief's operation**
- Line (1) gains the term o·J and the speeds of o.
- Line (2) gains one factor: how well the *other's* look fits each value of o.
- Line (3) is read once for each o.
- *Size:* 1,250 shares per person in place of 625, and 82 numbers (one J ≥ 0 for each of 80 ways, and two speeds).
- With J at 0 this is the brief's operation.

**In words.** Both people always hold the same guess about o. *Proof.* Both start alike. No move of a part changes o, and the speeds of o read nothing, so c(o) moves by ρ alone. Hearing multiplies it by p^r_o·p^{r̄}_o in both tables. ∎

**Marks**
- *Seen:* D weighs the look, and p_o carries what it says about o to the partner's table.
- *Hidden, recordings only:* the looks of both are drawn with the same o, then heard.
- *Not seen while together, in living:* D and p_o are 1, and nothing is drawn.
- *Absent:* the same. What strikes one no longer strikes the other, and since nothing is heard, the shared o ties nothing. σ is untrained (`own.time`).

**One rule for living:** *her own look is not passed on to his table.* There, p^∘_o is 1. In a recording a person's look can tell that something struck both. In living her look comes from her place, by lot, and is no sign of what befell him. This is the standing rule "her own act is not news about him", in one factor. His looks do reach her table.

**Her place** moves by Λ^∘_o averaged over o last, with the shares her table gives o *at the place where she is*.

A share of o means *how sure* she is that something has just happened.

## 2. What is learned

- **State.** For each person a table over (o, s) with 1,250 shares, and z.
- **Inputs, outputs, other parameters:** as in the brief.
- **New.** J, 80 numbers of zero or more: how readily each part takes each way when struck. ρ₀₁: how often something happens. ρ₁₀: how soon it is over.
- **At birth.** J is small, unequal and *not zero* (§4). ρ₁₀ starts at about one per second and ρ₀₁ at about one per minute. Both are free. A trained ρ₁₀ of one per five minutes would be a finding, not an error.

Nothing says what o is. It is known only by its effects.

## 3. What can be shown by hand

*The example used throughout.* Persons A and B each have one plain part that moves by itself at 0.02 per second. Something happens every 50 s and lasts 1 s on average. While it lasts, each part also moves at J = 2 per second. Nobody influences anybody.

### 3.1 What no recording can show

**Claim.** Suppose the two looks in one window are independent, given all that was shown before. Then, whatever unseen thing drives both people, there is a law in which each person is moved only by what was shown, and it gives every course of looks the same chance.
*Proof.* The chance of a course is the product over windows of p(y^A_t | shown before)·p(y^B_t | shown before). Read each factor as that person's own response to what was shown. ∎

A question that hides someone is a sum over this same law, so it cannot tell the two apart either. **The recordings can part a common cause from influence in only two ways:**
1. **Coincidence.** Both move in one window. In the lines, influence needs a look that was *already* shown.
2. **Fit to a short form.** Influence lasts as long as the look that causes it, and grows with it. The guess about o rises at the *start* of an unexplained move and is gone within a second, though the smile stays. A large network could imitate this. L, reading a sum over 0.8 s, does so poorly.

This is the honest limit of the design. It adds a word for the common cause, and training is not forced to use the word rightly.

### 3.2 What coincidence is worth

*In the example.* After the first of the two has moved in a jolt, the second follows at 2 per second while the jolt ends at 1 per second. So the second follows with chance 2/3, after a gap that fades at 3 per second. The chance that both fall in the *same* window is (2/3)·(1 − (1 − e^{−0.3})/0.3) = **0.091**.

- *How sure is she?* In quiet the odds of o settle where 0.02 = x·(1 + 2·2), so x = 0.004. A person's rate in quiet is then 0.02 + 2·0.004 = 0.028. A move multiplies the odds by (0.02 + 2)/0.02 = 101, to 0.40. So after a first move, o is 1 with chance **0.29**.
- *Same window, truly:* 0.29·0.091 + 0.71·0.0014 ≈ 0.027.
- *Same window, for the best model without o:* 0.028·0.05 = 0.0014, **nineteen times less**.
- *Pay:* 0.027·ln 19 − 0.0255 ≈ 0.054 nat per first move. With 13 first moves in four minutes that is about **0.7 nat per recording**.

This is for plain moves, so it is an upper figure. If a hundredth of it survives faint looks, 43,000 recordings still hold about 300 nats for 82 numbers. If a thousandth survives, they do not pay.

**Would a mixture of different people show the same sign?** Pairs that differ in liveliness also move together more often than chance. If their pace has relative variance v, the excess is a factor 1 + v, and it lasts *the whole recording*. The excess from o fades within a second or so. So the sign is not coincidence as such but **coincidence that fades quickly.** A lively minute lies between the two, and there o can be misused (§4).

### 3.3 Why a sum

**Claim.** Let a part move while its ordinary rate is r. The move multiplies the odds of o by (r + J)/r. This tends to 1 as r grows. If o were one more factor in the product, the odds would be multiplied by the same number whatever r is.
*Proof.* A move tells by the ratio of its rates with and without o. For the product, r cancels. ∎

*Example.* He moves when nothing invites him (r = 0.02): the odds rise 101 times, and the chance of o is 0.29. He moves in answer to her look (r = 2.02): they rise 2.0 times, and the chance is **0.008**. With a product it would be 0.29 both times.

This is FH3's unlisted law ("a known reason never takes anything away"), lifted in the one place where it does most harm. It is FH2's second road, cut down to a road that hears only o. A full second road does not replace it: it needs 740 numbers and strikes each person alone.

The sum works the other way too. Of a move heard while o is 1, the ordinary rate gets the credit r/(r + J), here one part in a hundred. The slopes of ℓ, L and M all carry this factor. **So a move that o explains hardly teaches influence, support or firmness.** ∎

### 3.4 What parts it from each of the three

| Taken for | What the other does | What o does |
|---|---|---|
| **influence** | begins after a look was shown, lasts while the look lasts, one direction may be missing | both may move in one window, either may be first, and it is over in a second although the look stays |
| **support** (FH5) | the others stay at risk *as long as the part is down*, and the risk ends when it returns | the risk ends by itself, whether or not the part returns |
| **a hidden leader** (FH5) | a fall is news about the leader, even after a sure blow | after a sure blow the fall is no news (§3.3); and it strikes the partner as well |
| **firmness** (FH6) | parts leave rarely, and stray ones return soon | parts leave together, and nothing is said about returning |

*Firmness, in numbers.* FH6 shows that a jolt to two parts feigns up to a of firmness. Let the second part move at once after the first. The odds go from 0.40 to about 41, so o is 1 with chance 0.976. What is still credited to the ordinary rate is 0.024 + 0.976·0.01 ≈ **3 %**. ∎ This holds for two plain moves in quick succession. A second apart, much more leaks.

*Support* is the hardest rival. A brief common jolt to parts A and C, followed by A staying down, agrees with false support in the first second. Only the quiet that follows refutes support, as FH5 found for the leader. What o adds is a place for the coincidence to go, so that the quiet can speak against M.

### 3.5 What she would live differently

**1. She no longer overrates her own face.** Suppose people truly follow a smile one time in ten. In the example a recorded partner follows a first move with chance 0.29·0.70 + 0.71·0.10 ≈ **0.27**, because some first moves came from a jolt. In living, her smile is by lot, and he follows with 0.10. Without o, L has learned 0.27. The gap must go somewhere, and in living only his numbers can move. So g falls to about four tenths, and she comes to take an ordinary man for one whom she hardly touches. With o, L holds 0.10 and his g stays where it belongs. ∎ (to first order, with the shares trained rightly)

*This is the gain I would defend first.* It is not a finer forecast of recordings. It is the difference between *seeing* two people smile together and *smiling at someone*.

**2. How she follows him hardly changes on average.** A jolt cannot reach her, since nothing unseen strikes her. She only takes from his looks that something happened. Given what was shown, that forecast is the same with or without o (§3.1). What changes is *when*. His unexplained laugh carries her along with an extra chance of 0.29·⅔ = 0.19. His laugh in answer to hers does so with 0.008·⅔ = 0.005, beyond what L gives. So part of a false echo between them goes.

**3. A look that touches one part of her touches one part.** Without o, common jolts have been booked as support, and then everything in her gives way together (CCFH3 §4h). In FH5's example, support puts each of three other parts at an extra 0.02 per second for 2.8 s: a chance of about 0.17 that something else gives way as well. Where that support was false, it goes.

**Should she follow at all when she did not get the joke?** Setting J to 0 in *her* row would leave her moved by people only. No recording can decide this, since "she" is only a label there. I keep one law for both seats, for FH1's reason, and name the choice.

### 3.6 What is exact, and what is lost

- **Given the path of o and all that was shown, the two people are independent.** *Proof.* The rates of r read r's own places, o, and functions of what was shown. FH1's product proof then runs unchanged. ∎
- **The tables keep this for the present value of o only.** When o goes back to 0, people who were just struck are mixed with people who were not, and "both moved or neither" is lost as doubt. For plain moves nothing is lost, since the places are heard. For faint ones the loss is the covariance of FH1 §3.2. In recordings, courses that each draw o would restore it. I do not propose that yet.
- **The law of looks is still a proper one,** since every step has a normed forecast. So the finding that hiding adds no evidence stands.
- **"Her place has the law c^∘" becomes approximate.** *Exact part:* if only her own looks are heard, the shares over her places flow by c(s)·Σ_o c(o|s)Λ_o, which is just how her place moves. ∎ But his look can also shift her table, by saying "she too has probably been struck", and her place does not jump with it. The miss vanishes where she is plain.

### 3.7 Is there a smaller form?

| Form | What it costs | What it misses |
|---|---|---|
| **a jolt that lasts one window:** a yes-or-no per window, weighed by both looks and forgotten | no extra shares, 81 numbers | people who react at different speeds. In the example it catches 0.091 of 0.667, about **one pair in seven**. The rest stays influence |
| entries where two parts move at once | up to 400 numbers per pair of parts | the other person |
| a fifth part, as a factor in M | the same as here | explaining away (§3.3) |
| one draw shared by a course | no shares | living, where there are no courses |

The first row is truly smaller. It is the form here with ρ₁₀ grown very large. **If training drives ρ₁₀ up, take it and give the 625 shares back.**

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people in 100 ms windows, never joined in time.

**Objective.** CCFB2's equation in CCFD2's chained form, with one change: where both people are seen, **the two looks of one window are scored as one piece,** by p(y, ȳ) of line (3). Scored one by one, a coincidence would earn nothing in its own window, and §3.1 says that is where the evidence is. Each read still sees only that person's own last look. The other's look enters only through o.

**No new question, and hiding does not help.** Full view teaches this.

**Why training would get there**
- *From the first step, but weakly.* What o foretells about B from A grows with J_A·J_B. At exactly zero neither has a slope, which is FH5's flat pass. From a small unequal start both have one.
- *First use:* I expect moments when one person's voice and face set in together. They show, they are frequent, and they need no partner.
- *Then* the partner: coincidences across the two. Only these part o from a leader inside one person.
- *Last,* the correction of L and M, by the quiet after a jolt.

**What is left for it** once the last look, the resting face and the scene are used: *when* something strikes. η knows what a prompt does to people in general. It does not know the moment.

**What else would training do with o?** Nobody shows o, so mouth shapes cannot take it directly, and it uses none of the four parts. Three misuses are likely:
1. *Lively talk.* While someone speaks, many parts flicker, and o becomes "a flurry". The partner who sits still speaks against it, but only if his stillness shows.
2. *A lively minute,* with ρ₁₀ slow. This is pace, and belongs to FI3.
3. *A loose floor* for ways that the product makes too rare.

*Signs of failure in a trained table:* ρ₁₀ below about one per ten seconds; J large only on the quickest ways; coincidences between the two people no better foretold than with J at 0.

**A real absence, in one sentence.** The form lets her guess that something happened fade to its resting share at the untrained speed σ, and nothing here teaches more.

**Removal (Principle 5).** Set J to 0 and train again. She then expects her own smile to be answered more often than it is, and his g drifts down in ordinary company.

## 5. What could no training result ever show, because this forbids it?

**Freed:** that something unseen struck two parts, or both people, at once (CCFH3's "most serious law left"); and, for this one cause, that a known reason takes away from a hidden one.

| Still forbidden | Kind |
|---|---|
| that several *kinds* of thing happen, each striking other ways | size: each further place of o costs 80 numbers and 625 shares. With one kind, a laugh from him makes a start from her slightly likelier too |
| that how he holds together, or who he is, softens the blow | **law about people.** J reads only the place that is left |
| that what happened makes parts *hold still* | size of the form: J opens ways and closes none |
| that the two bring it about themselves | structure. That is what "from outside" means here; what they bring about belongs in L and M |
| that the thing has a look of its own, without moving a part | form, so that o cannot become a fifth showing part |
| that she is struck herself, by a noise she hears or words she understands | structure. No input carries it |
| that he sees she did not get it | **law** |

## 6. How it differs

- **Attention** given both pasts can form the same forecast. It has no place where "both were struck" stands apart from "one moved the other", so nothing can be removed when her own act takes the place of a recorded one.
- **State-space models.** A linear one can carry a common noise for two people. It adds the same push whatever else is going on, and a known reason does not clear it. A gated one could learn to.
- **Memory networks:** nothing is looked up.
- **Nearest earlier designs.** FD4's "third thing" is a lasting table of what signs *mean* to the two; this is a passing cause that neither owns. FH2's second road is the parent of the sum. FH5's hidden leader lives in one person and is multiplied. The removed table F could carry a common cause in hidden stretches only, and could not tell it from influence.

**Close relatives, plainly.** All the tools are old. A shock that can fell several at once is *Marshall and Olkin's* model. Adding a cause so that others can explain it away is *noisy-or*. The nearest work I found is on nerve cells: Vidne and others (2012) model shared firing by a *common noise input* instead of direct coupling, and report that it describes the cells as well, with the common input mostly stronger than the coupling. In finance the same question is *contagion against frailty*: there, too, one failure is news about a hidden cause, and the data part the two only with difficulty. Shalizi and Thomas (2011, cited by FH5) give the general warning. For people in conversation, the *influence model* (Basu and others) couples chains and has, as far as my search shows, no common cause.

**What may be new,** each a small step: one unowned place serving both the parts of a person and two people; the count of what coincidence is worth in a window; and the living rule, by which her own look is kept from the common cause, so that what she learns about him is not spoiled by it.

## 7. Verdict and doubts

**I recommend it in reserve, or in the lines if the critics accept §3.5 point 1 as reason enough.** It is short, but it doubles the table, and its best argument lies in her life, where nothing scores it.

1. **Main doubt: the evidence is thin and may not be there.** Two people must be caught moving within a tenth of a second or so. Reported mimicry begins some 300 to 400 ms after a picture appears, so windows of 100 ms are fine enough. But tracked faces blur the start of a move, and if every start is smeared over half a second, §3.1 applies and almost nothing parts o from influence.
2. **Does it need the two streams aligned to a window?** Yes. The data notes saw one shared clock in one pair and call it undocumented. A fixed lag between the streams would destroy the sign.
3. **People foresee each other.** Someone who expects a punchline laughs *with* the other, not after. That is influence with no delay, and the lines would book it to o.
4. All pay figures come from one example with plain parts and a rate of events that I chose.
5. Whether support is really unlearned once o exists is argued, not shown.

## Sources and what was read

**In the repository, in full:** the common instructions, brief.md, problem-core-operation.md, the FI brief, Report 159, the three critiques of round FH, FH1, FH5, FH6. **In part:** Report 158, FD4 (to the start of its §5), FH2 (its §1, §2 and the start of §3), CCFB2 §1.3, CCFD2 §2.0, seamless-interaction.md (search hits). **Not read:** FH3 and FH4 except through critics; CCFE2 and CCFG2; other earlier designs; the other files of this round. A word search of rounds E and F for common causes and joint moves found no earlier design of this form; it could miss one.

**On the web, search summaries only; no paper was opened, not even an abstract page:** [Vidne and others 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3560841); [frailty and contagion in defaults](https://www.nber.org/papers/w11961.pdf); [the influence model](https://alumni.media.mit.edu/~sbasu/papers/InfluenceModel_TR_539.pdf); [facial mimicry timing](https://pmc.ncbi.nlm.nih.gov/articles/PMC6791861), one of several results behind the 300 to 400 ms, and I cannot say which of them gives the figure. **From memory:** Marshall and Olkin, noisy-or, the cost of a wrong rate. There were four searches, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
