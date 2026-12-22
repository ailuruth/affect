# FM4: open spans

Designer FM4, round FM, 2026-12-22. Starts from sign languages. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** In a signed sentence the brows go up, the hands go on, and what the hands say is read under the raised brow until it comes down. The brow does not only stand beside the hands. It has something *in* it. So: what a person holds is not a set of things that are on. It is a **list of what is open, the oldest first**. What is older covers what came later. Looks reach a person *through* what is open, a face comes out *through* it, and when something closes, what opened in it may go with it.

**What comes out**
1. The present operation cannot tell "A opened in B" from "B opened in A". The list can, and the difference shows in the face, in what a look does, and in what remains afterwards (§3.1, §3.2).
2. Nine places, their *off* sides and the six quiet channels become unnecessary. A person's own numbers become the outermost cover (§3.3).
3. It does **not** settle the weak place of the present operation. It asks "what does this end with?" where we asked "how long does it last?". Until something ends, both are equally blind (§3.5).
4. Against my own idea: **most of its pay lies in things ending together and little in who came first.** Ending together can be had without a list (§3.4).

## 1. The operation

w = w₁w₂…w_d is the list of what a person has open, the oldest first: up to four of eight kinds, each at most once. wk is w with k opened last. ∘ is she, or whoever sits in her seat; • is the other; r is either and r̄ the one opposite.

$$
\textbf{(1)}\quad \Lambda^r[w,w']=\sum_{\bar w}c^{\bar r}(\bar w)\cdot\begin{cases}e^{\,\ell_k+L_k\cdot u_d} & w'=wk\\[2pt] F_{w,j}(w')\;e^{\,\ell'_{w_j}+L'_{w_j}\cdot[\,u_{j-1},\,v_j\,]} & w'=w\text{ without its }j\text{th, and without what goes along}\end{cases}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\frac{1}{p^r}\;c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r},\qquad z^\bullet\leftarrow z^\bullet+\frac{1}{h^\bullet}\odot\nabla_{z^\bullet}\ln p^\bullet
$$

$$
\textbf{(3)}\quad w^\circ\sim w^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{w^\circ}
$$

The diagonal of Λ makes each row sum to zero. All entries not named are zero.

**What passes through.** Each kind has a few numbers that say what it does to what passes it: it scales it and adds something of its own.

- **Inward:** u_j = η^{w_j} + n^{w_j} ⊙ u_{j−1}. This is what of the other's look has got past the j oldest things. It begins with u₀ = η^r + g^r ⊙ R_w̄(Q⊤ξ^{r̄}). On its way out the look passed what *he* has open, by the same kind of step with numbers of its own (η̄, ν), innermost first. That is R_w̄.
- **Outward:** v_{j−1} = μ^{w_j} + m^{w_j} ⊙ v_j, with v_d = 0. This is what comes out of the j-th together with all it has in it. The centre of a look is C_w = b + P(l ⊙ v₀).

So *what opens* hears what has come through everything. *What closes* hears what reaches it from outside, and what shows from within it. It never reads itself.

**What goes along,** F. The j-th closes by its own speed. Then, from outside in, each later thing i goes along with something f that has just fallen before it with chance χ_{if}. It stays with the product of the 1 − χ_{if}. F is the chance of what is left. χ is learned for each ordered pair of kinds: 0 is "it does not mind", 1 is "it cannot be without".

**Unchanged from the present operation:** the forecast p, ξ (counted from the face with which that person came in), D with its limit ρ\* (it reads C_w, and v₀ where it read a_s), the step in z, his file between meetings.

**Marks.** *Heard:* a = 1. *Lost while together,* or not measured: a = 0 and ξ = 0; what she takes him to have open still reaches her through η̄, his look does not. *Absent:* the same, her table does not hear her acts either, and σ is untrained (`own.time`).

**A share** in c says *how sure* she is of a whole list. **w∘** says *which* list is hers.

**Honest count.** Three equations and, by the brief's way of counting, **seven assignments:** Λ, c, p, z^•, her list, her look, and his file once between meetings. Whoever counts u and v has nine. The present operation, counted in the same way, has ten (with n_s, ν_s̄, a_s).

## 2. What is learned

| | Numbers |
|---|---|
| ordinary speeds of opening and closing, ℓ, ℓ′ | 16 |
| what openings listen for, L; closings, L′ (from outside and from within) | 64 + 128 |
| Q, from a look's 32 entries to eight ears | 256 |
| inward n, η; his outward ν, η̄ | 128 + 128 |
| look μ, and what it does to looks within, m | 128 |
| P; the rest of D | 240; 1,314 |
| going along, χ | 56 |
| starting weight of each kind; starts of z with evidence; day spreads | 8; 85; 5 |
| **all** | **about 2,560** (the present form: the same) |

**State:** for each person 1 + 8 + 56 + 336 + 1,680 = **2,081 shares** (present: 512); her own list; 55 numbers about him with evidence: b (30), l (8), g (8), η^• (8) and restlessness; the last 0.8 s. The shares are more, but each list has at most eight ways to open and fifteen ways to close.
**Inputs:** both faces each 100 ms. **Output:** the chance of the next look.
**At birth:** n, ν and m near one and unequal. They may lie between 0 and 2, so slopes run both ways. η and η̄ are small and spread, χ between 0.1 and 0.3, L and μ spread. A starting list has the product of its kinds' weights, all orders alike.

## 3. What can be shown by hand

### 3.1 Order is something the present operation cannot hold

Let two parts A and B be on in the present form, all else fixed, looks held steady. Let γ be the speed at which B goes when A is off, and β when A is on.

**Claim 1.** *The chance that both are gone within one window is at most (1 − e^{−γΔt}) + (1 − e^{−βΔt}).*
*Proof.* Either A goes first, and then B must go at speed γ within what is left of the window. Or B goes first, at speed β. Add the two. ∎

So **if B can stand alone for three seconds, and under A for three seconds, B goes in the same window as A with a chance of at most 0.066.** Falling together and standing alone exclude each other. In the list they do not: the chance is χ_{BA} if B opened in A. If A opened in B, B stays, and A may go when B goes.

*Can it be built from parts after all?* Yes, at a price. The two orders lead to the same arrangement, so something must be written *before* the second opens. A further part M turns on quickly while A stands alone, turns off quickly when A is off, and waits otherwise. B goes quickly when A is off and M still on. Whether B or M is quicker then plays the role of χ. That is **one of nine parts and up to three of five questions for one ordered pair**. There is room for one or two pairs, not for 56. ∎ So this is a limit of size in the present form, but a tight one.

**Claim 2: the order lasts as long as both stand.** No step leads from AB to BA except by closing something and opening it again. So nothing blurs a known order while he simply sits there. What she is sure of may still shift, if the two lists end at different speeds or look different. If both opened at nearly the same moment, she never knew the order, and only the different faces (Claim 3) can tell her. ∎

### 3.2 What order does

**Claim 3.** *The two orders differ by*

> look: v₀(AB) − v₀(BA) = (1 − m^B)⊙μ^A − (1 − m^A)⊙μ^B
> hearing, for what opens next: u(AB) − u(BA) = (1 − n^A)⊙η^B − (1 − n^B)⊙η^A

*Proof.* AB gives μ^A + m^Aμ^B, and BA gives μ^B + m^Bμ^A. AB gives η^B + n^B(η^A + n^Au₀), and BA the mirror image. Subtract. ∎

The second line does not contain u₀. **For what opens next, order does not change how strongly his look counts. It changes how ready she already is.** For what *closes*, it changes the first as well: in AB, A hears his look whole and B hears it through A; in BA it is the reverse.

In the present form n_s and a_s are products and sums over a set, and none of these differences can exist. ∎ This is its honest advantage: *the same look, with the same things held, does something else depending on which came first.* It is true of her own life, where she has a list and not a guess.

**Claim 4: how long something lasts depends on what it opened in.** Let k close by itself at speed r, and its one cover at speed R. Under the cover k ends at r + χR; opened before it, or alone, at r. ∎ *Example:* a smile of 5 s, inside something of 5 s that it cannot be without, lasts 2.5 s. So there are ordinary speeds, but no ordinary *length* of stay. And whatever outlives its cover moves outward by itself: **what stands outermost is what has outlived the rest.**

### 3.3 What becomes unnecessary

- **The *off* sides.** What is closed is not in the list, so it neither shows nor lets through nor holds back. "Off shows nothing", "on is the rarer side" and "the larger of each two is one" are no longer rules. They cannot be broken.
- **The six quiet channels.** η adds to what passes, also when no look comes. That B opens less readily under A is L_B · η^A < 0. "Only when A and B both stand" has a term too: n^B ⊙ η^A occurs only when both are open. *The price:* ties and looks now share eight ears. For openings alone, any table of ties between eight kinds can be written, since eight listening rows in general position reach any eight values. For openings, closings and looks together the eight ears are too few to be free. That is size.
- **The person apart from what they hold.** A person's own numbers have the form of a kind: they add b to what comes out and scale it by l; they add η^• to what goes in and scale it by g. **So who he is, is simply the outermost thing, open for as long as he is there.** His pace is no longer a special channel: η^• says it, and more finely.

Lines (2) and (3) stay word for word. They are what any honest guess and any lived place need, and I found nothing of my field that belongs there. *So this is a rival to line (1), to the places and to the centre, not to the whole.*

### 3.4 What it would earn, and the shorter thing that earns most of it

By CCFL2, each turn that must be foretold costs about ln(stay in windows) + 1 nat. When A closes and takes B along, the list foretells one turn and not two. Let B alone stand for T windows, so that the present form expects it to go with chance 1/T. Per closing of A with B in it, the list earns

> χ ln(χT) + (1 − χ) ln[(1 − χ)/(1 − 1/T)], never below zero.

*Example,* T = 30: **2.7 nat** at χ = 0.9, 1.0 at ½, 0.05 at 0.1. If the moment can be placed only to within six windows, 2.7 shrinks to about 1.1 (rough). Where B *never* stands without A, the present form already says it with one quiet question, and I earn nothing.

**But this is not yet pay for order.** Put χ alone into the present form, without any list: *when p goes off, each other thing that is on goes along with chance χ_{qp}*. That removes the exclusion in Claim 1. What is left for the list is to know which way round it was.

**Claim 5.** *Once things may go along, knowing the order earns at most ln 2 = 0.69 nat per closing and other open thing, as far as going along is concerned.*
*Proof.* Whether B goes is a yes or no. Knowing the order saves the surprise at the mixed chance less the mean surprise in the two orders. That is at most the surprise of one yes or no. ∎

So the greater part belongs to **falling together: 72 numbers in line (1) of the present form, no new assignment, no new arrangements.** Order is then paid by Claim 3 (a different face in every window in which both stand) and by at most 0.69 nat for each closing.

### 3.5 The three questions

| | Present operation | Open spans |
|---|---|---|
| **What lasts, and why?** | what turns slowly, or is held by other parts | what turns slowly *and stands in nothing that ends* |
| **What is in doubt?** | which arrangement: 512 shares | which list: also what is in what |
| **How does he reach her?** | his look, times what each holds, plus six channels without looks | his look, through his list and then through hers |

**Is it his face, his day, his mood, or wandering?** I had hoped that "what does it end with?" would be the one question behind all four. In words it is: wandering ends by itself within a second, a smile ends with what it opened in, a mood outlives many such things, a face ends with nothing. *But an ending tells only when it comes.* A mood that fills the evening and a face that is a little low have ended with nothing so far. Their looks are the same, and the race between b and a place is exactly FL6's. ∎ Two homes have the same *form* now, but he still has graded numbers with evidence on one side and shares on the other, ρ\* still parts wandering from holding, and today and file still need their own rule. **The weak place remains.**

## 4. Training data and objective

**Data:** single Seamless Interaction recordings, both people in full view, in 100 ms windows. One of the two, by lot, sits in her seat with the numbers that the session's other recordings give; the other starts from his other days. Roles lean the 16 speeds and the faces, as now. The end of a recording is not a closing. It is simply where we stop looking.

**Objective,** unchanged: score the next look, show it, score the next. Nothing else is rewarded.

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(c,z)^r,\ \eta_E\big)\Big]
$$

(η_E is what a prompt or role does to people in general. It is no part of the operation.)

**Why training would lead there, and in which order**
1. D, b, l and kinds with a plain look: as now, from the first windows.
2. χ: from the first time two plain things end together. It starts above zero, so its slope is there at once, and it needs nothing hidden.
3. m, by order: in every window in which two plain things stand, if the look really depends on the order.
4. L, then n and η: as now, by the square, first on plain things.
5. Kinds that show nothing: last, as now.

**What it pays for beyond a portrait and a slow graded state:** when something ends, what else ends with it, and what the same look does under different covers.

**What training would rather do**
- **Speaking will be the first cover.** While someone talks, glances, brows and nods come and go, and some of them end with the phrase. That is the best-paid use. *It makes talk a stronger rival for a kind, not moods.* A mood ends once or twice in a recording, so going along earns it a few nat. Its pay as a cover is what it does to the looks and speeds within it, as in the present form.
- **Order as a cheap extra arrangement:** two kinds give five lists and not four, so AB and BA could serve as two steps of one pose. This is a bad bargain, because going from one to the other takes at least two turns.
- **Things that slide past each other** need no order. Then χ goes to zero, m and n to one, and the list is dead weight: four times the shares for nothing.

**What I could not learn:** whether faces in *conversation* behave so at all. In sign languages it is a matter of grammar: blinks, head and brows change together at the edges of phrases. For speakers I found only that head and brow movements follow the phrasing of speech.

**A real absence, in one sentence:** his numbers wait, her list and her guess about his run on, and nothing here teaches how fast, nor whether parting is itself something in which other things end.

## 5. What no training result could show, because this forbids it

| Forbidden | Kind |
|---|---|
| **that what comes later dampens the look of what was there before.** If B alone shows nothing and A was open first, AB looks exactly like A, whatever B is. Someone who starts to speak while smiling cannot smile less *because* of it. *Repair:* a second m for the older look, 64 numbers; it breaks the simple passage outward | **law, and probably false.** The first thing to free |
| that something later makes her more or less deaf in what was there before. It can only push it to close, and only by what it shows | **law.** Repair: the same, for n |
| that closed things matter: "since it is over, …" | **law.** The present form can say this with n on its *off* side |
| that something new opens *around* what stands | **form.** It moves outward only by outliving |
| that the same thing is open twice | form |
| more than four things at once, more than eight kinds, eight ears | **size**, and four is tight: talking, looking away, a tilt and a mood already fill it |
| that a look lasts with nothing open | form, from ρ\*, as now |
| that two people close something for one unseen reason; that two men taken for the same, with the same looks, move her differently; that what fills the session is a condition | as now. The list helps with none of them |

**State or law?** Every look passes at most four things and is limited, so every speed is positive and finite. Every list can empty itself and any list can open from empty, so each entry of e^{ΔtΛ} is positive. A difference in state therefore fades by at least a fixed share in every window. ∎ **She:** his response changes z^• and c, never η, n, χ or her own numbers.

**Removal (Principle 5).** *Set every χ to zero:* things end one by one, and after an ending she goes on with what only made sense within it. *Forget the order:* Claim 3's differences vanish, and the same three things are always the same state.

## 6. How it differs

- **Attention** can look back and find what opened first, if it is still in view. It then computes the order anew each time. It has no doubt about it, and nothing that *must* end with something else.
- **State-space models** hold amounts, each fading by itself. A gated one can reset many at once. It keeps order only by spending numbers on it, and has no shares for the two orders.
- **Memory networks** store what was. A list stores what is not over yet.
- **Nearest relatives, plainly.** *Ordered neurons* (Shen and others, ICLR 2019) has the central picture already: when a larger unit ends, the smaller ones in it are wiped too. It is graded, without doubt, and its order is fixed by position and not by who came first. *Hierarchical hidden Markov models* (Fine, Singer and Tishby) let a state run whole processes within it and wait for them; here the cover may end first. *Networks with a stack* close only the newest. *Hidden stack models* exist in discrete time (Özbaltan 2024).
- **Possibly new,** after four searches: going along by a learned chance between "all fall" and "none falls"; one list through which looks come in and faces go out; the person as its outermost entry; and all of it held as an honest guess about someone else.
- **Nearest earlier designs:** the present operation. FA3 kept order in turning arrows, without things that end. Neither the list nor the present operation contains the other: the list has no pay-off from *off* sides and no dampening by later things, the present form has no order.

## 7. Verdict

**A true difference, but only half a rival.** The list says something the present operation can hardly say, makes its places and quiet channels unnecessary and needs no more learned numbers. It costs four times the shares, at most four open things, and a law about dampening that I believe to be false. It leaves the weak place where it was.

**What I would carry on, if only one thing:** *things may end together* (§3.4), as 72 numbers in the present line (1). That is an addition and not a rival. **What I would keep to think about:** a person as the outermost thing through which looks come and go. It is the same step written once, for him and for what he holds.

**Main doubt.** Whether *in* is a fact about people at all, or only about sentences. If faces show it only while someone talks, she would learn the grammar of talking and nothing of moods.

**Open**
1. How often two plain things end together in the recordings, and whether it depends on which opened first. Everything in §3.4 hangs on this.
2. Whether ties, looks and closings really fit on eight ears.
3. Whether the second m can be added without losing the passage as one simple step.

## Sources and what was read

**In full:** the common instructions, problem-core-operation.md, the FM brief, Report 163, FL6. **In part:** brief.md (Goal, Principles, foundations), section 4 and the neighbouring sections of CCFL1 to CCFL3, CCFL2 §2.0, CCFB2 §1.3, CCFD2 §2.0, openings of FL4, FI2 and FB3, a part of CCFK2, Reports 161 and 162. **Search hits only:** FA3, seamless-interaction.md. A word search over the op-round folders found no earlier use of ordered open things for the state. It can miss other names. **Not read:** the other files of this round, FK1's proof, all other earlier designs.

**On the web, search extracts only; no paper was opened:** [Ordered Neurons](https://arxiv.org/pdf/1810.09536); [hidden stack models, Özbaltan 2024](https://mdpi.com/2227-7390/12/13/2144/html); [Dachkovsky and Sandler 2009 on brow raise](https://signlab.haifa.ac.il/images/wendy%20articles/Language_and_Speech-2009-Dachkovsky-287-314.pdf); [a review of non-manual markers](https://www.frontiersin.org/articles/10.3389/fpsyg.2018.00770); [visual prosody of speakers](https://www.cstr.ed.ac.uk/downloads/publications/2002/paper.vtts.pdf). **From memory, not looked up:** hierarchical hidden Markov models, networks with a stack.

**Taken over unchecked:** FK1's limit on D, CCFL2's price of a turn, FL6's race between face and mood.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
