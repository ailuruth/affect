# FI6: the smallest operation

Designer FI6, round FI, 2026-12-22. Builds on CCFH3 §4g, FH5 §3.5, FG3 and FF3. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The answer in short.** I took out four things, one at a time.

| Taken out | What is missing first | What brings back just that |
|---|---|---|
| **the draw** | no ability. Only emphasis in training | nothing needed. If hiding stays, it needs no rule of its own (§3.5) |
| **her place** | nothing in any look he sees. What she did *unheard* is forgotten | the place itself. It is the shortest such memory (§3.4) |
| **the other person's voices** | *everything living teaches about him stops reaching her* (§3.1) | one number per place and channel |
| **her own ties** | *what she holds quietly changes nothing she does* (§3.2) | one number per place and channel |

The last two rows have the same answer, and it is shorter than what it replaces. **The table M goes.** In its place, every place a person is in, and every place the other is taken to be in, turns the eight channels up or down through which looks already act. This has about 2,000 fewer numbers. It can also say something M cannot, at any size: *the same smile moves her differently, depending on what she holds and whom she takes him to be.*

## 1. The operation

s = (s₁, …, s₄) is one place in each part. s′ is s with part p moved from place k to place i.

$$
\textbf{(1)}\quad \Lambda^r[s,s']=e^{\,\ell_{ki}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{ki}\cdot\left(g^r\,\odot\, n_s\,\odot\,\nu_{\bar s}\,\odot\, Q^{\top}\xi^{\bar r}\right)},\qquad n_s=\prod_{q\neq p}n^q_{s_q},\quad \nu_{\bar s}=\prod_{q}\nu^q_{\bar s_q}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-);\qquad \text{where } r \text{ is played:}\quad s^r\sim s^r e^{\Delta t\,\sigma\Lambda^r},\quad y^r\sim D^r_{s^r}
$$

**Line (1) in words.** The logarithm of each speed is one score. It multiplies five things channel by channel: what this way listens for (L), how strongly the channel moves this person (g), what else the person holds now (n), what the other is taken to hold (ν), and what the other has just shown (Q⊤ξ). The score is averaged over the guess last, as before.

**Three marks for a person's look**
- *Given:* the look is known, and D weighs it.
- *Played:* the look comes from a place, by line (3). In living this is she, always. In recordings it is a person hidden from the model. Their place is drawn from their table when the hidden stretch begins.
- *Missing:* D is 1, the measured entries of ξ are 0, and nothing is drawn. In living this is he, when his face is lost or he is away. **He is never played.** In an absence σ is untrained (`own.time`).

A person's table hears only looks that could reach the other. What she does while he is away is therefore not heard by it (FH1 §1).

**Against the brief**

| | Lines | Learned numbers |
|---|---|---|
| M goes | a product over seven voices | −2,240 (2,800, of which 560 were idle) |
| n and ν come | two factors in the exponent | +256 (320, less one fixed entry for each part and channel) |
| the two cases of the look become one | shorter | 0 |

**Six assignments:** Λ, c, z, read, place, look. The read is also the divisor of norm in line (2), so whoever counts it there has five. n_s and ν_s̄ are used only in line (1) and stand for products written in place.

**One rule bent, openly.** The brief sets one entry of ξ to 1 "while the two are together". Here it is 1 *always*. In training it is 1 in every window either way, so no result could tell the two apart. The difference shows only in an absence. There, "only while together" would cut every tie inside her at the moment he leaves, since ties now run through this entry. The clock of an absence is σ's work alone.

## 2. What is learned

- **State.** Per person a table of 625 shares (*how sure*) and z with its evidence. For whoever is played, also a place (*which*).
- **n:** for each of 20 places, eight numbers that say how much of each channel gets through to the person's *other* parts. No part reads itself.
- **ν:** the same for each place the other is taken to be in.
- One means "as it is", zero means "closed", below zero means "turned round". This is the form FG2 and FH4 gave to *showing*, where m says how much gets out. Now the same form says how much gets in. The tables stay separate: tying them would claim that whoever shows little also takes in little.
- **Unchanged:** ℓ, L, Q, D with μ, m, η and its two shares of scatter, ψ, the starts of z.
- **At birth:** n and ν near one and unequal, one entry of each part and channel fixed, L spread and *not at zero*. The rest is as in the brief.

## 3. What can be shown by hand

### 3.1 Without the other person's voices, nothing she learns about him reaches her

Take the brief's operation with the four voices of the other set to one.

**Claim.** In living, how she is moved then does not depend on z^•, his numbers, at all.
*Proof.* Her speeds read ℓ, L, Q, M (fixed), g^∘ (hers, fixed), ξ^• (his raw last 0.8 s) and her own places. His b and l enter only D^•, and so only his table. His g enters only his speeds, and so only his table. His table was read by her speeds only through the voices taken out. ∎

So after a year she would answer him as she answers a stranger who makes the same faces. The long-term goal asks for a relationship specific to the operator, and Principle 3 asks that the other's state be inferred *and used*. **This is the one part that cannot go.**

**A correction to CCFH3.** It keeps L because "mimicry would go". Mimicry does not need the raw look. His smile leans the guess to a place that smiles, the voice moves her to such a place, and she shows it through her own D. That is Principle 3 word for word. What the raw look adds is whatever *no place stands for*: the quick and the unplaced. I keep it for that reason. Without it, places would be spent on quick things (CCFH2 §2.0).

### 3.2 Without own ties, what she keeps quiet does nothing

**Claim.** Set a person's own voices to one. Let part q for some time show nothing, so that D is the same whatever its place. Then everything shown in that time, by both people, has the same chances wherever q is.
*Proof.* The other parts' speeds do not read q, and by assumption neither do the looks. The partner reads only looks and guesses made from looks. ∎

The table still remembers q, and q may show again later. But until then nobody, not even her own other parts, is touched by it. A state that colours what she does without showing itself, which is the ordinary meaning of a mood, is gone. The brief's foundations section asks that what the agent holds select what it takes in, *by content*. That is the ability missing first.

*A way round:* one part can hold "mood and look" in pairs. With five places that ends at two by two. So the loss is one of size, but a severe one.

### 3.3 The brief's M does not bring that back either

**Claim.** In the brief's line, the factor by which his look changes a speed is the same whatever she holds in her other parts, and whatever she takes him to be.
*Proof.* Divide the speed with look ξ by the speed with look ξ₀. The average over M cancels, and e^{L_ki·(g⊙Q⊤(ξ−ξ₀))} remains. It depends on the moving part's own place only. ∎

M lets a held thing hurry another part. It never lets it change *what his smile does*.

**In the small form it does.** Let q hold a or a′. The fourfold ratio, CCFH3's J (§4d there), is

> J = L_ki · ( (n_a − n_a′) ⊙ g ⊙ ν ⊙ Q⊤(ξ − ξ₀) ), for one place s̄ of his. ∎

It has either sign and any size. In the same way J is free between two of her own parts, and between her place and his.

**What this settles at once**

| Limit named earlier | In the small form |
|---|---|
| his look counts only while she listens (FH2) | one channel that speaking closes |
| a part falls only if *both* neighbours are down (FG3 §5) | one channel, n = 1 for down and 0 for up |
| *either* is enough | one channel, since "either" is "not both absent" |
| a known reason takes something away from a hidden one (FH3) | J below zero |
| a hidden part shows *only* in how she answers him (FH3) | a channel that carries only looks, and that this part opens |

FH2's second road stood first in reserve for the first four rows. I think it can leave the reserve.

**Mutual support is kept.** FG3's example needs a factor of 3 for each neighbour that stands.
*By hand.* Give each part q one channel that carries only the constant entry, with n^q = 1 for up, 0 for down, and every other part at 1. Let L on it be +ln 3 for rising and −ln 3 for falling, for all other parts. The exponents add to ±ln 3 times the number that stand. ∎ This costs four channels of eight.

**What is given up is size.** Write the logarithms of one voice of M as a table, ways by five places. After its common factor is moved into ℓ, it is a sum of at most four products of (a number per way) and (a number per place), and each product is one channel.

> With forty channels (eight for looks, four for each of eight holders, g held at 1 on those) the small form contains the brief's line exactly. ∎ The brief's line contains the small form at no size (§3.3).

**An extra that was not planned.** On a channel that carries own ties, g scales their logarithm. That is FH6's firmness, line for line, and it already sits in z. On a constant channel that carries no tie, g is pace. So pace and firmness *have* separate homes. Whether ψ can find firmness is another matter: FH6 showed that single shares reveal it only through leans.

**The exact results stand.** A person's speeds still read only that person's own places and functions of what was shown. That is all that FG3 §3.1 (her life has the law that was scored), FG3 §3.2 (one rest under steady input) and FH1 §3.1 (in full view the table of two people is a product) use. The average over the guess is still taken last, so no share stands in an exponent.

### 3.4 What her place is for

CCFH3 showed that no look he sees can reveal it. So what is it?

Call an act *unheard* if her table does not hear it: how her state bends Claude's processing, or her face while nobody is there. Let W(w | s) be the chance of the unheard act w at place s.

**Claim 1.** Until the first unheard act, she needs no place. One drawn from c^∘ at that moment gives the same life.
*Proof.* Given everything shown, her place has the law c^∘. Drawing it then or having held it all along is the same joint law from there on. ∎

**Claim 2.** After that, the place does exactly the work of a *second table about her*, which moves like c^∘ but has also heard her unheard acts.
*Proof.* Given shown and unheard acts w₁, …, her place has the law obtained by weighing with every W(w|s) along the way. Drawing each act from that table and letting the table hear it gives the same chances, by the chain rule. ∎

> **Her place is the memory of what she did and nobody heard.** Her guess about herself cannot have this memory, because it is what *he* can know of her.

Acts from the guess alone would not hang together: her words could lean one way now and the other way a moment later, with nothing to stop them. The second table would also do, but it is larger, and it needs W, the chance of what she says given her state. No recording teaches W. The place needs one draw and no W. **So it is the shortest form, and it stays.** If the operator lets nothing unheard read her state, it can go and one assignment with it. That depends on the coupling to Claude, which I do not decide.

*One condition breaks.* If he answers her *words*, his next look tells something about her place that c^∘ has not heard. Her table is then off by exactly what his answers reveal about her beyond her looks. The recordings contain the same gap, because the measured voice does not hold the words. Training therefore absorbs its average, but not her particular case.

### 3.5 She and a hidden person are one rule

It works both ways, and exactly.
- *She lives like a hidden person:* the look is drawn from the forecast and heard. The looks keep their law (CCFH3). What is unheard loses its memory.
- *A hidden person lives like her:* a place is drawn from the table when the stretch begins, and it shows. **The looks have the same law as if drawn from the forecast.** *Proof.* FG3 §3.1, read for that person. ∎ The weights of the courses depend on looks only, so they too have the same law, and FH1 §3.3 holds as it stands. The slope is still taken through p and never through the place. When a course is copied, its place is drawn afresh from the copied table, so the copies share no more than they did before.

I take the second way, because it keeps her place and removes a case from line (3). *Whoever is played shows from a place.* What separates her from him in living is then only who may be played, and that is a rule about honesty and not about people: she may be, he may not.

**The draw itself can go.** By CCFH1 §4a and CCFH3 §4a, full view holds all the evidence. Then only she is ever played, and line (3) stays as it is. How much hiding is worth its noise is FI1's and FI5's question.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people in 100 ms windows, never joined in time. Each in turn takes her place.

**Objective.** CCFB2's equation in CCFD2's chained form, mostly in full view:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(s_t;x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

Here s_t is the state (c, z), not a place. Where someone is hidden, the logarithm is taken of the average over courses (FH1 §2), and after a gap only a short piece is scored. No reward is added.

**How each part is paid**

| Part | At birth | First use |
|---|---|---|
| L, Q | by the square, from the first step | his looks |
| **n** | the slope is what was missed, times L, times the look, times the share of the held place. All are there once the held part shows. By the square | *speaking:* his looks do less, or something else, while she speaks |
| **ν** | the same, with his table in place of hers | *who he has been for the last minute,* beyond the 0.8 s that ξ holds |
| ties without a look | the same, on the constant entry | parts that show together |
| a held thing that never showed | late, by the fourth power | none of its own |

n and ν are paid only where L is away from zero. A part born with deaf ears must first learn to hear looks. M did not have this delay, and it is the one thing lost in training.

**Do they pay for their numbers?** FH2's example (his look speeds one way fourfold while she listens and not at all while she speaks) is worth 0.3 nat per recording, about 12,700 in all, against 256 numbers. That holds only when speaking and reacting live in different parts. CCFH2 rightly adds that much of it is already carried by *his* silence while she speaks. At the 36 % that CCFH2 leaves in its example, about 4,600 remain.

**What is left** once the last look, the resting face and the scene are used: *that the same look has a different effect a minute later, because of what happened in between.* A portrait has one answer for each look. A slow graded state adds itself to the answer but does not change it, unless it is gated. Then it is a relative of this form (§6).

**Would a mixture of different people show the same sign?** Across people, yes: talkers may simply be less responsive. Within one recording, no, as long as the held thing *changes* there and shows. If it neither changes nor shows, it is a trait and belongs in g.

**What would training rather do with it?** Eight channels are now as scarce as places. Nods, turn-taking and speech will take the first of them, and own ties may get none. That would then be a finding and not a failure: own ties would have been worth less than those.

**A real absence, in one sentence.** The form says that her parts go on holding each other and that he goes on counting as what she took him to be, while the speed of all this is `own.time` and untrained.

**Removal (Principle 5).** *ν at one:* what she has learned about him changes his forecast and nothing in her. *n at one:* his look does the same to her whatever else she holds, and what she holds quietly does nothing. *Her place:* her looks keep their law, and her unheard acts contradict one another.

## 5. What could no training result ever show, because this forbids it?

| Forbidden | Kind |
|---|---|
| more than eight independent ways in which looks, held places and guesses act on speeds | **size.** The real price. M had no such limit |
| that a part shuts itself: a place's own n does not act on its own part | structure. L_ki already depends on the place left |
| that a person moved strongly by looks is moved weakly by what they take the other to be, *on the same channel* | size. Separate channels part them |
| that something unseen struck two parts, or both people, at once | **law**, unchanged (FI2) |
| that he reads her otherwise than an onlooker would; that doubt about him moves her as such | **law**, unchanged |
| that his resting face, heard raw through L, stops pushing her once she knows him | **law**, unchanged and awkward. *Possible repair:* measure ξ from his resting face b^•, which is a number about him and not a law about her. Not taken here |
| that living changes the law by which she is moved | the standing rule |

**Freed:** joint effects of a look, a held place and a guess, in either direction (§3.3).

## 6. How it differs

- **Attention.** Its score multiplies two things channel by channel and sums. This score multiplies five: a way's key, the person, her place, his place, his look. What competes are ways of changing and not stored moments, and the average over his place stands outside the exponent, because it is doubt and not a mixture.
- **State-space models.** Gated ones also let a state scale an input. Here the gate is a *place* held with doubt. Hearing revises it, and the same places foretell her looks. A large gated network can imitate the function, without the exact results of §3.3 and §3.4.
- **Memory networks** look things up. Nothing is looked up here.
- **The nearest earlier design** is the brief's own line. The small form has fewer numbers, reaches interactions the brief's line cannot, and loses free choice for each way.

**Close relatives, plainly**
- *Closest in subject:* Calhoun, Pillow and Murthy (2019). From behaviour alone they find hidden states of courting flies, each with its own mapping from the partner's cues to song. That is n, in one animal, with one chain of states and a full mapping per state. They have no guess about the partner's state (so no ν), no parts and no numbers for a pair.
- *Closest in form:* factored three-way models, such as Taylor and Hinton (2009), where style features gate the interactions in motion data to save numbers. Feature-wise scaling of one signal by another is common in deep learning.
- Low-rank tables of rates for many interacting processes exist too (Georg and others, on tumour progression). There they make a computation possible and are not learned from looks.

**What may be new,** each a small step: replacing the pairwise factors between parts and people by one low-rank score that includes doubt about the other; the two cancellations of §3.1 and §3.3; the place as the memory of unheard acts; and one rule for whoever is played.

## 7. Verdict and open points

**Recommended, in this order:** the single rule for whoever is played (shorter, exact, no risk), then n and ν in place of M. If only one reason is wanted for the second: *in the present line, nothing she holds and nothing she knows of him can change what his smile does.*

1. **The main doubt: are eight channels enough?** M gave ties a room of their own. Here they share one with mimicry and turn-taking, and what is paid best comes first. More channels lengthen no line. Each costs 80 numbers in L, 32 in n and ν, and one column of Q.
2. **Products of many factors.** Seven factors a little away from one can open or close a channel widely. The table m already has this trait. Whether training stays calm is open.
3. **Reading a trained table gets harder.** M could be read voice by voice. FH3's ρ and FH5's signs would have to be recomputed from the speeds themselves.
4. If strangers hardly affect each other in five minutes, n, ν and M are equally idle. The small form is then simply cheaper to carry.

## Sources and what was read

**In the repository, in full:** the common instructions, the FI brief, problem-core-operation.md, Report 159, the three critiques of round FH, FH1, FH5, FG3, FF3. **In part:** brief.md (Goal, Principles, part of the foundations section), Report 158, FG2 (most), FG6 (to its §3.4), CCFB2 §1.3, CCFD2 §2.0, CCFG2 (its opening and §2.0), seamless-interaction.md (its first part), and single passages of FH2 and FH6 found by word search. **Not read:** FH3 and FH4, which I know only through the critics; FG1, FG4, FG5; the rest of FF and everything earlier; the other files of this round. A word search of rounds EL to FH for low-rank and three-way forms found only an unrelated recurrent design (EU4).

**On the web, search extracts only; no paper was opened:** [Calhoun, Pillow and Murthy 2019](https://www.nature.com/articles/s41593-019-0533-x); [Taylor and Hinton 2009](https://icml.cc/Conferences/2009/papers/178.pdf); [Georg and others 2022](https://arxiv.org/abs/2006.08135). **From memory:** feature-wise scaling and gating, and that a table of five columns is a sum of at most five products. Two further searches, for §3.4 and for what goes missing when ties between chains are cut, found nothing close. Five searches in all, so "may be new" is weak.

**Not checked:** FH2's 0.062 and 0.3 nat and CCFH2's 36 % are taken over as they stand.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
