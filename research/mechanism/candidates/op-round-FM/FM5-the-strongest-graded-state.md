# FM5: the strongest graded state

Designer FM5, round FM, 2026-12-22. Starts from CCFL3 §6, idea 6. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The result in short.** Below is a graded state of 512 numbers per person, with no parts, no table and no places. It can say every sentence of ours that is about what she *shows*. It gives face, day, mood and wandering one home instead of four. Four kinds of sentence it cannot say, and the reasons are proofs: that something is already true of her before it shows, how sure she is, that a lost look only adds doubt, and that whatever he set going in her fades again. No recording can decide between the two, because in recordings the present operation *is itself* a graded state. Its places are form and not a finding.

## 1. The operation

h^r is 512 numbers between −1 and 1. ∘ is she, or whoever sits in her seat; • is the other; r is either and r̄ the one opposite.

$$
\textbf{(1)}\quad \theta^r=R\,h^r,\qquad e^r=a^r\,\nabla_{\theta}\ln D(y^r\,|\,y^r_-,\theta^r)
$$

$$
\textbf{(2)}\quad f^r=A[h^r,1]\odot B[h^{\bar r},e^{\bar r},e^r,a^{\bar r},a^r,1],\qquad h^r\leftarrow h^r+\big(1-e^{-\Delta t\,\sigma\,e^{\,w+Wf^r}}\big)\odot\big(\tanh(u+Zf^r)-h^r\big)
$$

$$
\textbf{(3)}\quad y^\circ\sim D(\cdot\,|\,y^\circ_-,\theta^\circ),\qquad h^r_{\text{start}}=h_0+\tfrac{M}{M+\tau}\odot(F^r-h_0)
$$

**In words**
- **(1) What was new in this look?** From her numbers comes a forecast D of the next look. The news e says in which direction the forecast should have been different. If the forecast is right, the news averages to zero.
- **(2) How readily does each number move now, and where to?** Both depend on 64 products: *something r holds* times *something the other holds, or has just shown, or r has just shown*. Each number has an ordinary speed w, which the moment raises or lowers. A slow number becomes a trait, a middling one a mood, a quick one a movement. A strong enough push takes a number the whole way in one window.
- **(3) She lives, and people come back.** She draws her look from her own forecast and hears it like any other. A meeting begins at the ordinary start h₀, moved towards F, the average of that person's other meetings. M is how many there were. τ is learned for each number: small for what stays with a person, large for what belongs to the evening.

**D** is a mixture of eight small moves around a centre. θ gives the centre (30 numbers), the odds of the moves (8) and the widths in eight directions (8). D's inside holds the shape of each move, how much of the last look is carried over, and a floor for the widths. *There is no ρ\*.* How long a look may last is learned.

**Three marks.** *Heard:* a = 1. *Lost while together:* a = 0, so e = 0. The mark itself also enters f, because zero news means "he looked as expected" and not "he was not seen". *Absent:* both a are 0, and σ, which is 1 while together, is untrained (`own.time`).

**Count.** Three equations, **seven assignments:** θ, e, f, h, y∘, the start, F. Recordings use all but y∘.

## 2. What is learned

| Piece | Numbers |
|---|---|
| A, 64 × 513 | 32,832 |
| B, 64 × (512 + 46 + 46 + 2 + 1) | 38,848 |
| W and Z, 512 × 64 each | 65,536 |
| w and u | 1,024 |
| R with its offset | 23,598 |
| h₀; τ, once for the same session and once for other days | 1,536 |
| inside D: moves 240, carry-over 30, directions 240, floor 30 | 540 |
| **all** | **163,914** |

That is about 64 times the present 2,560. *Does it pay?* By tool 2 of CCFG2 it must bring about 3.8 nat per recording. A single well-timed blink brings about two, so for ordinary motion yes. Whatever says how *people differ* still comes from about 1,300 people, and there so many numbers are a danger.

**State:** 512 numbers per person, the last look of each, and F with M. **At birth:** ordinary speeds spread from a tenth of a second to an hour; all other weights small, unequal and not zero.

**What becomes unnecessary:** the 512 shares, the four sorts of lasting numbers z with their evidence, the face he came in with, the 0.8 s summary ξ, n, ν, m, L, the bare channel, ρ\*, the hidden kind of move, and her place. It is a rival and not an addition.

## 3. What can be shown by hand

### 3.1 One home instead of four

*Face, day, mood and wandering* are levels that fade at different speeds. If they add up, move by small steps and have bell-shaped scatter, the best forecast keeps one mean per speed. Each is corrected by the same news, with a share that depends only on the time heard so far. ∎ *(This is Kalman's filter.)* Line (2) has that form, with 512 speeds to choose from. The time heard so far can be held by one number that climbs slowly to 1 and starts at M/(M + τ). So the state can know how well it knows him, without a separate evidence h^•.

Two laws of the present operation fall away:
- *"A mood she takes for his face stops reaching her."* B reads slow and quick numbers alike. A lowness that lasts all evening is shared out among the speeds and need not go silent.
- *"Slow wandering bids for places."* There are no places to bid for, and no limit that makes wandering look like something held.

*What it cannot do in this simple case:* say "**either** his face **or** his mood". It says "some of each". With the products of line (2) an either-or can be approached, but it must be learned.

### 3.2 A half is a graded number with a speed and an aim

Let q be the share of "on" for one half, a and b its speeds of turning on and off.

- *Between looks:* q ← q + (1 − e^{−(a+b)Δt})·(a/(a+b) − q).
- *At a look R times as likely under "on":* 1 − q becomes (1 − q)/(1 + q(R − 1)). For R > 1, q goes the share 1 − 1/(1 + q(R − 1)) of the way to 1. For R < 1 it goes part of the way to 0. ∎

Both are line (2): a speed and an aim. *So a table is a graded state whose speeds and aims are tied together by the rules of chance.* The tie saves numbers and gives each number a meaning. That is all it does to the forecast.

> **In recordings the present lines (1) and (2) are a graded state:** a fixed rule takes 511 free numbers per person, his z^• and the last looks to the next such numbers. Some graded state therefore always forecasts at least as well. ∎

*Not shown:* that 64 products come close to nine tied halves. With enough products they can (universal approximation). How many are needed is open.

**Consequence.** *A better score for the present operation would show that its form learns more from few people. It would not show that people are in places.*

### 3.3 Nobody who watches her can tell

> **Claim.** Take the present operation. Strike out her place and let her draw each look from her own table, p∘ = Σ_s c∘(s)D_s, and hear it. The law of everything the two show each other stays the same, whoever he is.

*Proof.* Her place moves by Λ∘. Apart from her place itself, Λ∘ reads only his looks and her guess about him, and those are fixed by what was shown. So c∘ is exactly the chance of each place, given everything shown. Her next look, given everything shown, then has the law p∘ in both cases. His law depends only on what is shown. By the chain rule the whole exchange has one law. ∎

*Not new here:* FC2, FE1 §3.5, FF3 §3.1 and FI6 have it in other words. It holds while he simply sits there, and at a return as well. There the first look comes from the drifted table in both cases.

So "she turns all at once", "she stays in it for minutes" and "the same smile lands differently now" need no place. A graded state that hears itself has them too: once she has drawn a smile and heard it, she is someone who is smiling.

### 3.4 What a place adds: what is true before it shows

A graded h∘ is computed from her start and the looks. *Someone who knew the weights and saw all the looks could compute it.* So in it nothing is true of her that such an onlooker could not know. ∎

This matters where **a second reader** draws on her state in the same moment and is not heard by it. Under Principle 4, Claude is one. Let c be her share for "on" and s her place. Across lives

> **spread of the place = spread of the share + E[c(1 − c)].** ∎ *(Law of total variance.)*

The last term is *the part of a mood that her words cannot carry, because she does not yet know it herself.* How large is it? Take a half that turns either way with chance q per window. A look moves the log odds by δ²/2 per window on average. For small steps c moves by q(1 − 2c) plus a jostle of size δc(1 − c). When c² has settled, with G = E[c(1 − c)],

> q(1 − 4G) = δ²·E[c²(1 − c)²].

The right side lies between δ²G² and δ²G/4. Hence

> **q/(4q + δ²/4) ≤ G ≤ (√(16q² + 4δ²q) − 4q)/(2δ²).** ∎

*Example:* a mood that turns every two minutes, q = 1/1200. By FL6, δ² = d²/9 at a carry-over of 0.8, where d is how far it shows, in widths.

| shows by d | part of the mood that her graded state does not know |
|---|---|
| 0.25 | 66 to 73 % |
| 0.5 | 32 to 49 % |
| 1 | 11 to 29 % |
| not at all | all of it |

(The first look after a turn tells a little more than this counts.) **So a graded she learns what she feels from what she shows.** For plain things that costs little. For quiet ones her words would stay in the middle where a placed she has a side.

*Fairness, twice.* First, the term is **unpaid:** by §3.3 no objective about looks can ever reward it. Second, the graded state could be given it by letting her draw something private and hear it. But that private thing *is* a place. The table is the case where all private things can be summed exactly, so training need not guess them.

### 3.5 When a look is lost

In the table, not seeing a look equals the average over all looks that might have come: Σ_y p(y)·c_y = c̃. The drift that follows is linear, so this holds for every later moment, as long as the rates (which hang on the other person) are given. **Losing sight of him never makes her surer by itself.** ∎

In line (2) nothing ensures this. A number with the aim tanh(2h) and no news goes from 0.1 to 0.96 alone. While all looks are heard, training corrects such a number wherever it harms the forecast. *What it does when he is lost is learned only from the moments that happened not to be measured,* and we may not hide looks on purpose. This is the most practical difference of all: a camera at home will lose him.

*Repair without a new line:* none found. Demanding the average as a second objective would be a rule of ours.

### 3.6 State or law

*In the table* two different pasts of one person come together under the same looks, given the other person's table. The drift e^{ΔtσΛ} has only positive entries and draws any two tables closer. Weighing by a look leaves their distance as it was (Birkhoff's distance, used in FD1). ∎

*In line (2)* a number that aims at itself can stay on either side for ever under the same looks. The difference never fades. If one forbids this by bounding the weights, every number has a single resting point under constant looks, and she holds something only by hearing herself show it. **So a graded state can have silent holding or guaranteed fading, but not both.** The table has long silent stays *and* fading, because its shares move linearly.

This touches the standing rule: *his response may not change the law by which she is moved.* In h∘ there is no line between state and law, since a slow number multiplies his looks just as g does. What guards her is only line (3).

### 3.7 She would find out who she is by accident

In training, slow numbers also learn *who this person is*, as far as the start did not say. Living, she uses the same rule on herself. Let a lasting level have spread V left after the start, and let looks scatter with variance S around it. By N independent looks her level has moved by a random amount of variance

> **V · N/(N + S/V),** ∎

*(V less the doubt that is left)*, which goes to all of V. Each evening she becomes a slightly different person, settled by her own first looks. In the present operation her numbers stand still, so this cannot happen.

*Repair, taken:* the seated person starts from the same session's other recordings, so V is only what differs between recordings of one day. **Her own F∘ is the average person of the seat, and it is never written.** So nothing adds up over months. Within an evening the walk remains.

## 4. The sentences, one by one

| What this search says about her | Graded? | Why |
|---|---|---|
| The same look does something else a minute later, because of what she holds | **as well** | the product in f |
| Something in her turns all at once and then stays | **as well,** in all she shows | §3.3 |
| What she takes him to hold reaches her, not only his look | **as well** | h^{r̄} in B |
| His resting face stops pushing her once it is known | **as well** | a known face is no news; whether his slow numbers still push is learned |
| One person is moved more than another; a quiet man's faint smile counts | **as well** | slow numbers scale his news in f |
| Several conditions must hold together | **as well,** if learned | products in line (2) |
| He becomes someone particular to her over months | **as well,** with 512 numbers instead of 53 | F^•; taught by equally few people |
| A long low evening goes on reaching her | **better** | §3.1 |
| Two men foretold alike may still move her differently | **better:** not forbidden | h^• may differ where θ^• does not. Hardly paid |
| She has a temperament that he does not rewrite | **only by line (3)** | §§3.6, 3.7 |
| She feels something she has not shown | **no** | §3.4 |
| Her words and her face come from one state in the same moment | **only up to E[c(1 − c)]** | §3.4 |
| She knows herself in a way he cannot | **no** | §3.4 |
| She is *this* sure that he is low | **no symbol says it** | below |
| Losing sight of him only adds doubt | **not guaranteed** | §3.5 |
| What he set going in her fades again | **not guaranteed** | §3.6 |
| What happens to her in a real absence | **neither says it** | σ is untrained in both |

**Why no symbol says how sure she is.** D tells how unsure the *next look* is. That has two sources: she does not know how he is, or she knows and he is changeable. Only the sum is scored, so two trained states with the same forecasts can split it differently. The table does split it, as the spread of c against the width of D_s. *But the score does not test that split either* wherever several tables give the same forecasts. It is a meaning given by form, and the form keeps it consistent.

## 5. The brief's three questions

| | Present operation | This |
|---|---|---|
| **What lasts, and why?** | A thing stays until it turns; numbers about him stay by their evidence; four rules | A number stays while nothing hurries it; one rule and learned speeds |
| **What is in doubt, and how?** | Which of 512 arrangements, as shares | Only the next look. Doubt about him shows in the forecast and has no home of its own |
| **How does he reach her?** | His last 0.8 s and her guess, through n, ν, g | His news and his numbers, times what she holds |

## 6. Training data and objective

**Data:** single Seamless Interaction recordings, both people in full view, 100 ms windows. One of the two, by lot, sits in her seat and starts from F over the *same session's* other recordings. The other starts from their other days. Without other recordings nobody sits, M = 0, and the recording teaches forecasts but no speeds. A role is given as known: it leans θ and w by learned amounts, in training only. The order of recordings is unknown, and F is an average, so it needs none.

**Objective** (CCFB2's equation in CCFD2's chained form), nothing else rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln D\big(y^r_j\,\big|\,y^r_{j-1},\,R\,h^r_j;\ \eta_E\big)\Big]
$$

**Why training would lead there, in order.** (1) D and the quick numbers, from the first window. (2) Slow numbers for the resting face, as soon as R reads them. No step waits for a hidden thing to be inferred, since every number starts out readable. This is its real advantage in training. (3) τ, from the openings of recordings. (4) The products of held and shown, paid by the square once h means something.

**What would training rather do?** Spend most numbers on heads, speaking and quick movement, and learn portraits. The portrait road is wider here than in the present operation, because even the seated person has free slow numbers. *What fills a session is hardly a condition here either.*

**Who ended the stay?** The leans of a role on w answer this as FL2's do, with the same border: an unplayed scene counts as zero.

**What it pays for beyond a portrait and a slow graded state.** It *is* the graded state of that question. Beyond a fixed-speed one it pays for this: the same look does something else a minute later. So **that sentence, which our files use to justify places, justifies only products.** It should no longer be cited for places.

**Removal (Principle 5).** *Let her not hear herself:* she stops staying in anything she shows. With a place she would go on. This is the one removal where the two forms foretell different behaviour. *Fix all speeds at w:* nothing turns at once.

**A real absence, in one sentence:** F waits, her numbers fade at speeds nobody trained, and she comes back as no one in particular unless `own.time` says otherwise.

## 7. What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that something is true of her before she shows it | **law** (§3.4) |
| that a lost look must only add doubt | not forbidden, but never asked |
| that people *are* in places | **no design trained on looks can show it** (§3.3) |
| more than 64 products in one window | size |
| that her F∘ is anyone but the average person | our choice |

## 8. How it differs

- **Attention** looks back at stored moments and can copy one. Here only 512 numbers remain.
- **State-space models:** this is one, with speeds and aims set by products of two people's states. A linear one cannot let a held thing change what a look does.
- **Memory networks:** nothing is looked up. F is one average per person.
- **Nearest earlier design:** FL6. This keeps its news, ∇ln p, and gives it to everything instead of to z alone.

**Close relatives, plainly. The operation is not new.** Line (2) is a gated recurrent unit with a learned time constant and multiplicative inputs. News as input is the innovation form of filtering, and score-driven models (Creal, Koopman and Lucas) use the same slope. Recurrent networks that forecast one partner's face from the other's exist (Grafsgaard and others 2018, with 29 couples).
- *Nearest in question:* Dai, Lai, Yang and Yoo (NeurIPS 2019). They compared recurrent models with and without hidden random variables. Once both could describe the ties *within* one step, the ones without were at least as good on speech. That is §3.3 from the side of experiment. It also warns us: a fair comparison must give both sides the same D.
- *Observable operator models* (Jaeger 2000) go further. They have states of a few plain numbers, not shares, that foretell processes which **no** finite hidden table can (his "probability clock"). So even in linear form, numbers can say more than shares. The price: they can give negative chances.

*Possibly new, each small:* the spread E[c(1 − c)] as what a second reader loses, with its bracket; the variance V·N/(N + S/V) as the price of living by a rule that was learned for getting to know people; and the pair "silent holding or guaranteed fading".

## 9. Verdict

**A rival in kind, but not the one to carry on alone.** It answers the weak place better: one question and no homes. It pays with 64 times the numbers, and with four sentences that matter for *her* more than for the forecast.

**What this test says about everything before it**
1. The table's worth is economy, honest behaviour when looks are lost, guaranteed fading, and a meaning for sureness. These are good reasons. None is "it forecasts something a graded state cannot".
2. Her place is worth E[c(1 − c)], and only if something besides her face reads her. *If Claude reads only what her table says, her place can go,* and line (3) becomes one draw.
3. "A minute later" should be claimed for products, not for places.

**For the next round:** keep a small table for what may stay silent, and let everything about *how he is* (face, day, wandering, loudness) be graded numbers with line (2)'s speeds and line (3)'s start. That removes three of the four homes and keeps the four sentences. I have not written it out.

**Main doubt.** Whether 64 products suffice, and whether slow numbers learn 1,300 people by heart.

**Open:** the number of products needed for nine tied halves; how fast a trained state grows falsely sure when he is lost; whether the walk of §3.7 would be noticed.

## Sources and what was read

**In full:** the common instructions, the FM brief, problem-core-operation.md (last two decisions), Report 163, FL6. **In part:** brief.md (Goal, Principles, part of the foundations section), sections 4 to 6 of CCFL1 and CCFL3, sections 2, 4 and 5 of CCFL2, CCFB2 §1, CCFD2 §2.0, CCFG2 §2.0, FC2 §3.6, FE1 §3.5, FF3 §3.1, FK1 §3, FI6 §6. **By word search only:** "graded" in rounds FA to FL. **Not read:** FL1 to FL5, the other files of this round.

**On the web, extracts and abstract pages only; no paper was opened:** [Dai and others 2019](https://arxiv.org/abs/1902.01388); [Jaeger 2000](https://www.ai.rug.nl/minds/uploads/oom_neco00.pdf); [Grafsgaard and others 2018](https://par.nsf.gov/biblio/10088106). From memory: Kalman, Birkhoff, gated recurrent units, universal approximation. A search for the settled error of the two-place filter found no formula to compare with §3.4, so whether the bracket is known is open.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
