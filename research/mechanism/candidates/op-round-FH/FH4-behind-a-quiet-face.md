# FH4: behind a quiet face

Designer FH4, round FH, 2026-12-22. Builds on FG2, FG6 §3.4 and the critiques CCFG1 and CCFG2. All algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The answer in short**

1. **As carried, the factor and the widths work against each other.** The factor m can hold back *where* a face goes, but not how *restless* it is. A small difference in restlessness then tells within seconds what the mask was meant to hide (§3.1). **Repair:** m also scales what the other places add to the width. That is 20 numbers and no new assignment.
2. **Three moments part factor, width and what is held:** the scatter inside a stretch, the spread between stretches, and what goes together *across* a stretch (§3.2). The resting face and the noise drop out of the formula for m.
3. **A quiet face can tell only so much, however long it lasts,** because a slight leak looks like a slightly different resting face (§3.3).
4. **"It wore in" and "it was so from the start" can be told apart more easily than FG2 and CCFG2 thought.** The openings need not be independent of what is held. It is enough that people who hold nothing also open (§3.4). This is the main result.
5. **Looks that say nothing do part "my act moved me" from "my act showed more of me",** but the pay is too small for a term of its own. That term would add only the *accidents* of her look (§3.5).

## 1. The operation

Lines (1) to (3) are the brief's, unchanged.

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

**The change is inside D.** Give each place's look μ a ninth entry, its restlessness, and give m a ninth entry too. Then one rule makes both the centre and the width:

> a_s = Σ_p μ^p_{s_p} ⊙ Π_{q≠p} m^q_{s_q} (nine numbers).
> Centre: C_s = b + P(l ⊙ a_s[1…8]). Log-width: the shared number per feature + a_s[9], with the floor as before.

**Count.** Six assignments (u, Λ, c, z, read, s), five trained. A strict reader who counts a_s separately has seven. Against the brief, the added width per place is already there. Only its factor is new: one number for each of 20 places. **Nothing else is added.** I looked for something to remove and found nothing in the lines. The term for a person's own look stays out, now with a better reason (§3.5).

**Marks.** *Seen:* D weighs the look, and ξ carries its "seen" entry. *Hidden:* D is 1; h is 1 only in recordings. *Absent:* D is 1, h is 0, and σ is untrained (`own.time`). A share says *how sure* and a place says *which*. m is a table and holds no state.

## 2. What is learned

- **State, inputs, outputs:** the brief's. Per person, the table of 625 shares and z (b, l, g with evidence). For her, also her place.
- **Shared by everyone:** ℓ, L, M, Q, F, ψ, P, κ, the scene and the widths per feature, as before. μ and m now have nine entries for each of the 20 places.
- **At birth:** m near one and unequal in all nine entries. The ninth entry of μ starts at zero, so widths start equal.
- **In living** only the states and his numbers move. Shared weights do not, so nothing in §3.4 is learned from the operator.

## 3. What can be shown by hand

### 3.1 A mask that hides the smile and not the unrest

Take two held places behind a mask, for example *moved* and *calm*. Their centres differ by δ noise widths and their log-widths by ε.

**What the centre tells.** By FG2 §3.1, with carry-over ρ, it is ½m²δ²(1 − ρ)/(1 + ρ) nat per window.

**What the width tells.** Once the last look is used, the leftover of each window is fresh. Between two bell curves with one centre and log-widths ε apart, the telling is ε + ½e^{−2ε} − ½ ≈ **ε² nat per window and feature.** ∎ Carry-over does not weaken it, and in the operation as carried m does not touch it.

*Example,* ρ = 0.9, ten windows a second, one feature:

| | nat per second |
|---|---|
| centre, open, δ = 1 | 0.26 |
| centre behind a mask, m = 0.1 | 0.0026 |
| width, ε = 0.1, open or masked | **0.10** |

So a 10 % difference in restlessness, in one feature, tells about forty times more than what the mask lets through. The number per place acts on *all* features, so the true figure is larger. FG2's 380 seconds become ten. The critics ruled that factor and widths do not exclude each other. As written, they do.

The old form also makes a claim about people: *whoever holds back their smile can never hold back their unrest.* It may be true, since much has been written about "leakage". But the form decided it. With the ninth entry of m, the recordings can answer it either way.

**Could the widths do the factor's work?** No, rather the reverse. Behind a place with width w, the centre tells m²δ²/w². A still face has a small w, so without m, *the stiller the quiet face, the faster what is behind it is forgotten.* At half the width, m must fall below ½ merely to undo this. Widths make the factor more necessary.

### 3.2 Which moments part them

Cut a recording into open stretches O and quiet stretches Q, by places that are themselves plain. In one direction of showing, let the held part have covariance c between two stretches a given gap apart. Let B be what is still unknown of the resting face. The averages of two stretches then go together as

> open with open: B + c; open with quiet: B + mc; quiet with quiet: B + m²c.

The differences are (1 − m)c and m(1 − m)c. So, for equal gaps,

> **m = [cov(O,Q) − cov(Q,Q′)] / [cov(O,O′) − cov(O,Q)].** ∎

*Example:* B = 0.2, c = 0.5, m = 0.3 give 0.70, 0.35 and 0.245, and 0.105/0.35 = 0.3.

| Moment | What it measures |
|---|---|
| scatter *inside* a stretch, after the last look | width. It is fresh in each window, so it is in none of the three covariances |
| spread *between* quiet stretches against open ones | the factor |
| going together *across* a quiet stretch | what is held, and how fast it fades |
| what stays the same through all of them | the resting face |
| silence with and without a second kind of quiet | speaking against a mask of its own |

On the last row: speaking is plain from the voice. If the turn passes, the voice is there and the face still shows little, speaking does not explain it.

**What does not part.** Suppose someone is always lively when open. This also returns after every quiet stretch, and it has nothing to do with anything held. Loudness l takes part of it. The rest is told from a held condition *only by a change of that condition within the recording.* The formula also assumes that loudness is already known. If it is not, it adds to all three covariances by different amounts.

**A sign during training.** For a true law, showing a quiet stretch can on average never make the forecast of the opening worse than hiding it. If a trained operation forecasts the opening *better* when the quiet stretch was withheld, its factor is too open. Both cases are already among the brief's questions, so the objective itself pushes m in the right direction.

### 3.3 A quiet face has a ceiling

FG2's table lets a quiet face tell at a steady rate for ever. That holds only if the resting face is known exactly. Let its remaining doubt have spread σ_b. After n independent looks, the average tells two held places apart by

> ½m²δ² / (σ_b² + w²/n), which never exceeds **½(mδ/σ_b)².** ∎

*Example,* δ = 1, σ_b = ½: at most 2 nats with m = 1, 1 nat with m = 0.7, and **0.02 nat** with m = 0.1. Beyond that, a slight leak and a slightly different resting face are one and the same picture. Two consequences:
- *The same stillness says more in someone well known,* because σ_b is small. No line says so.
- *A stretch heard only as quiet cannot take away what was plain before it,* if m is small.

**Where the operation falls short of this.** It keeps b as one number beside the shares and does not carry the doubt in b into the hearing. If b is off by σ_b, each look tells the wrong way by mδσ_b/w². This lasts until b has moved, which takes about n₀ = w²/σ_b² looks. The sum is (mδ/σ_b)·ln(1 + n/n₀). *Example:* one minute (32 independent looks) with w = 1 and m = 0.1 gives 0.4 nat, in a random direction, where the truth allows 0.02. That is bearable behind a mask. For an open face it is 4.4 against at most 2, which is not small. An exact cure needs a resting face for each arrangement, and I do not propose it. In its favour: behind a closed place all arrangements expect nearly the same look, so quiet stretches are the *best* time to learn b.

### 3.4 Did it wear in, or was it so from the start?

FG2 proved that the two stories forecast alike if the mask comes off only by breaking through. CCFG2 added that with one table both can be said, so training may wander between them. The proposed cure was an opening that has nothing to do with what is held. In talk this is doubtful, since someone moved may hold the floor.

**The setting.** While the mask is on, a person is *moved* or *calm*.
- The moved open at rate a₁ and the calm at rate a₀. Every cause of opening is included, and the rates may differ as they like.
- Behind the mask, moved becomes calm at rate w, and calm becomes moved at rate v.
- At the opening it is plain which of the two comes out.

Let x be the odds of moved to calm among those still masked. From the four flows, x′ = v + (v + a₀ − w − a₁)x − wx², so

> **(ln x)′ = (a₀ − a₁) + v(1 + 1/x) − w(1 + x).** ∎

The first term is *who opens*. The other two are *what changes behind the face*. Among those who open, the log-odds are ln x plus the constant ln(a₁/a₀).

- **If nothing changes behind the face, these log-odds run in a straight line** in the time the mask was worn, however strongly opening depends on what is held.
- **If something does change, the slope depends on how sure the odds already are.** The line bends, and people who entered plainly moved and people who entered at even odds drift at different speeds.

**Claim.** If a₀ and a₁ are both above zero, all five unknowns (the share moved at the start, a₁, a₀, w, v) follow from when people open and what comes out. *The one exception:* the odds stand still from the start.

*Proof.* Let f₁(t) and f₀(t) be the densities of opening as moved and as calm. Each is the masked share times its a. So the pair f moves by a fixed 2×2 table, f′ = fK̃. Its diagonal is −ω = −(w + a₁) and −ν = −(v + a₀). Its other entries are α = wa₀/a₁ and β = va₁/a₀. If f and f′ at the start are not parallel, f(t) fixes K̃. Put a₀ = αa₁/(ω − a₁), from the first pair, into β = (ν − a₀)a₁/a₀. This gives α(β + a₁) = ν(ω − a₁), so

> a₁ = (νω − αβ)/(ν + α), and by symmetry a₀ = (νω − αβ)/(ω + β).

Then w = ω − a₁, v = ν − a₀, and the share at the start is f₁(0)/a₁. ∎

**FG2's twin lives exactly at a₀ = 0,** where the calm never open and one of the two densities is missing. So the condition becomes milder than FG2's outside hand and than the instrument of the econometric relatives:

> **What wearing a face does to the wearer can be learned if those who hold nothing behind it also take it off.**

Turns of talk do this all the time, whoever starts them. The exception (odds that stand still) ends when people enter with different odds. They do, since some were plain before and some were not.

**His looks help twice.** If a look of his hurries every opening, selection runs with it and change behind the face need not. The two then run on different clocks.

**Limits, plainly**
- The rates must be constant while the mask is on. A silent third part that counts time could copy the bend. This is Tsiatis's old theorem coming back, and training could take that road. It costs a part.
- That a₁/a₀ is the same for every look of his is a law of the form (looks and places multiply), not a fact.
- *Pay.* *Example:* r = w = 0.02 per second, and turns open both kinds every 20 s. The best line I tried differs from the truth by 0.04 nat for openings after 2 s, 0.008 after 5 s, and 0.006 after 40 s. That is about **0.01 nat per opening,** a rough figure. If every tenth recording has one such opening, that gives 43,000 × 0.1 × 0.01 ≈ 40 nats for one or two numbers. It suffices, though barely, and it says nothing about 20 different masks.

### 3.5 Looks that say nothing

FG2 showed one exact twin for two kinds of look. CCFG1 found that a third look, which says nothing, breaks it. Here is the general rule. Let T_y be the 2×2 table that takes the unscaled shares over one look y: weigh by the chance of y, then move. Let T be the sum of the T_y over all looks.

**Claim.** If T can be inverted, a twin whose acts only tell exists only if all the tables T_yT⁻¹ commute with each other.
*Proof.* Two such models forecast alike exactly when a renaming S turns one's tables into the other's (both use two places and both need them). If looks only tell, T_y is diag(p_y)·T, so T_yT⁻¹ is diagonal. After renaming, all T_yT⁻¹ are made diagonal by one S, so they commute. ∎

- **Two kinds of look:** T₊T⁻¹ + T₋T⁻¹ = I, so they *always* commute. FG2's twin was a result of having only two.
- **A third look that says nothing and moves nothing,** seen with chance q₀: in FG2's coordinates (the sum and the lead), its table over T is q₀·diag(1, 1/t), where t < 1 as soon as acts move. T₊T⁻¹ has entries off the diagonal. They commute only at t = 1, where acts do not move. ∎ So CCFG1 is right.
- **Many faint looks.** To first order, a push on the lead stays invisible if it is *proportional to what the look tells*. Every other push shows. This agrees with FE2 §3.4, which has one hidden direction per pair.

**The hidden direction is the one people argue about.** "Smiling makes happy" says that the same aspect of a look both tells of a condition and pushes towards it. That is exactly the push that natural talk shows worst.

**Is it paid?** In FG2's twin the two fadings differ by 6 %. With a lean of ½ and d = 0.4, a neutral look leaves the lead wrong by at most 0.03, which costs ½d²·0.03² ≈ 7·10⁻⁵ nat on the next look. At 130 such looks per recording this is about 400 nats. That is enough for one number and too little for a table of own looks as large as L.

**And what would the term add?** *Claim:* a person moved by *which kind* of look they last showed can be written in the present lines, in the limit of a quick part. *Proof.* Let one part's places be the kinds of look. Its rates read the held part, D shows it sharply, and the held part's rates read it through M. ∎ So a smile that lasts a second is already a place, and may move her. Only the flicker of a look that no place accounts for is left out. **The law shrinks to: "the accidents of her look do not move her".** I would keep it.

**What follows for what she shows**
- Her look need not be fed back to her. It informs the guess about her and leaves her place where it is.
- What she *puts on* can change her, through M, for as long as it is on. By §3.4 the recordings can fix the strength of this, as far as their masks also come off people who hold nothing.
- Whether a worn face changes her *because it is seen* or *because she is at that place* cannot be told while the two always go together. The form says the place (CCFG3).

### 3.6 What comes back when the quiet ends

The form allows four outcomes:
- *the same as before,* if the held place kept its slow rates;
- *less,* if the mask's M hurries it out;
- *more,* if the mask's M moves it on;
- *something else,* if another place was reached meanwhile.

It comes back in one step per direction, softened over about a second by the last look. A slow opening needs places in between.

**How much is it worth?** For a held thing with two values, an opening pays ln 2 − H((1 + lean)/2). *Example:* a lean of ½ carried through is worth 0.13 nat. The pay stops there, because within a second or two the open face speaks for itself. *It is the first second of the opening that teaches what was held.* One such opening per recording gives 5,600 nats, and one in ten recordings gives 560. That still covers the roughly hundred numbers one mask place needs.

**What is left for it.** The last look says *quiet now*. The resting face and the scene give the usual open face. What remains is what was plain before the quiet and differs from this person's usual open face.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people every 100 ms, never joined in time. In the *improvised* part a role is handed out in advance, so what comes back may be the role. The *naturalistic* part has to teach what people hold.

**Objective.** CCFB2's, in CCFD2's chained form, unchanged. The questions are the brief's:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(s_t;x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

Nothing rewards hiding, opening or holding.

| Step | What is learned | How it is paid |
|---|---|---|
| 1 | speaking, and its width | from birth, by looks alone |
| 2 | the ninth entry of m: how speaking and other unrest combine | as soon as the places show; an error η in log-width costs about η² per feature and window |
| 3 | the other eight, first through speaking | the same way; CCFG2 puts it at about 0.003 nat per second after widths |
| 4 | what is kept through a quiet stretch | at openings, by the square of the lean |
| 5 | what wearing does | last, about 0.01 nat per opening |
| never | the accidents of one's own look | no term |

*Why the factor has a slope at birth.* At m = 1 it is the leftover error times what the other places are expected to show. Both are known once the places show.

**Beyond a portrait and a slow graded state.** A portrait has no openings. A slow graded state with a fixed read keeps what was there but shows it all the time. This one pays for *kept and not shown, then shown.*

**The simplest solution training could take:** speaking uses the factor, and each person has a usual open face. Then cov(O,O′) does not fall with the gap between stretches, and nothing was held.

**A real absence, in one sentence:** the form says that a mask and what is behind it each keep their own rate, and at what speed either runs is the untrained `own.time`.

**Removal (Principle 5).** *Set the ninth entry of m to one:* what is held behind a still face is decided within seconds by its restlessness. *Set the other eight to one:* after a quiet stretch, she and he are forecast as if what was plain before it had gone. *Set the mask's M on held parts to its average:* a face worn long and a face worn briefly leave the same thing behind.

## 5. What could no training result ever show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that unrest can be held back | **freed here** |
| that a mask holds back one condition and passes another in the same direction | **law,** softened by eight directions |
| that a held-back face moves more slowly (one κ) | **law** |
| that the accidents of her look move her | **law,** much smaller than before; kept because it is hardly paid |
| that being *seen* in a face changes its wearer | **law** |
| that a look of his opens the moved and not the calm | **law** of the product; FH2's subject |
| that someone masks in a way of their own, or is steadier than others | **law,** size of z. A steady person will be heard as being in a steady place |
| that the resting face itself is held back | form: whoever holds back goes to it |
| doubt about the resting face, shared with the places | size (§3.3) |

## 6. How it differs

- **Attention** can multiply features and so imitate m. It has no single table that both foretells the quiet and discounts it.
- **State-space models** with a linear read cannot make two states look more alike. With a gated read and gated noise they can, and then they need a filter like this one.
- **Memory networks** store what was shown. Here the point is what was not.
- **FG2** had the factor for the centre only, on separate pools. **FG6** had widths that nothing could hold back.

**Relatives, plainly.** The factor is FiLM's device. The read is that of a factorial hidden Markov model with gated output and gated noise. §3.2 is a comparison of covariances of the usual kind. §3.4 belongs to the study of competing risks and of selection against duration dependence. Tsiatis's result is its background, and later work breaks it by assuming a structure for the hazards, as I do by assuming constant rates. The commuting tables in §3.5 are close to how identifiability of hidden Markov models is usually shown. Models in which a look also moves the state have been studied under the name *observation-driven hidden Markov models*. **What I did not find,** in four searches: the bend of §3.4 with its closed solution, used to ask what a worn face does. That is weak evidence of novelty.

## 7. Verdict and open points

**Changes the operation:** the ninth entry of m. If it is refused, the added widths should be dropped or the factor's claims withdrawn. **Explains it:** §§3.2 to 3.6. **Replaces a rule:** FG2's "outside hand" becomes "the calm must open too".

**The main doubt.** Talk of three to five minutes may hold few moments in which something plain is covered and then returns, and speaking may use up the factor. The first test is whether what goes together across a quiet stretch fades as the gap grows. If it does not, it was only the person's usual open face.

**Open**
1. §3.4 is shown for two held places and one mask. With five places I expect that all of them must be able to open, and I have not shown it.
2. How often a silent, counting part would copy the bend.
3. How strongly single features' restlessness goes together. The figure of 0.1 nat per second is for one feature.
4. Lost or frozen face tracking looks like a very still mask. The brief's rule that an unmeasured window counts as unseen must hold, or a mask place will be spent on the camera.
5. Twins with *more* places than the original are not excluded by §3.5.

## Sources and what was read

**In the repository, in full:** the common instructions, brief.md, problem-core-operation.md, the FH brief, Report 158, FG2, FG3, FG6 and the three critiques of round FG. **In part:** Report 157, FE2 (§3), CCFB2 (§1.3), CCFD2 and CCFE2 (§2.0), seamless-interaction.md (first part). **Not read:** FG1, FG4 and FG5 except through critics; the other files of this round; earlier rounds.

**On the web, only as search extracts:** [Bacave, Cheptou and Peyrard, observation-driven hidden Markov models](https://hal.inrae.fr/hal-04053732v1/document), closest to §3.5; [Bonev 2025, on duration and competing-risks models and Tsiatis's result](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2024-0001/html); [Ghahramani and Jordan](https://link.springer.com/content/pdf/10.1023/A:1007425814087.pdf). A search for studies of what returns after a held-back expression in conversation found none. **Through FG2 and the critics:** Tsiatis 1975, Heckman 1981, FiLM. **From memory:** the literature on leakage.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
