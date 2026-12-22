# FI5: what hiding is for

Designer FI5, round FI, 2026-12-22. Builds on FH1, FH5 §3.4, CCFH1 §4a, CCFH2 §2.0 and CCFH3 §4a. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**What comes out**
- **Being paid little is not the same as being drowned out.** A slow thing with a number of its own is learned rightly in full view, however small its pay. Hiding matters only where a slow and a quick thing must *share* a number or a place (§3.1).
- **The bend has one direction: full view makes her forget too soon** (§3.2).
- **Long hiding hardly corrects it.** It can bend a shared rate by at most the ratio of hidden time to scored time. It also offers only a handful of returns per recording (§3.2, §3.3).
- **A skip of a second or two does the work.** Leave out only the asked person's own last looks, then score one look. The last look has faded by then, the slow thing has not, and almost every window can be such a question (§3.3).
- **The draw can leave the lines.** Over a short skip, what it corrected is of second order. In living, a lost face needs no draw at all (§3.4, §3.5).
- **For ten seconds without his face,** nearly everything that happens is trained. One thing is not: how someone moves who cannot see the other (§3.5).

## 1. The operation

Line (1) is unchanged.

$$
\textbf{(1)}\quad \Lambda^r[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot(g^r\odot Q^{\top}\xi^{\bar r})}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r}\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

**Count.** Six assignments in living (Λ, c, z, read, her place, her look) and **four in recordings** (Λ, c, z, read). *Out:* the second case of line (3), the side-by-side courses with their weights and their own z, and the special rule for the first look at a return. *In:* the mark a, which the brief had in words only. No learned number is added.

**y₋ is now the last look that was heard, n windows ago.** D is the same bell curve run n windows ahead. Its centre is C_s + κⁿ⊙(y₋ − C_s). Each entry of its scatter grows by (1 − (κκ′)ⁿ)/(1 − κκ′), where κ and κ′ are the carry-overs of the two measured numbers concerned. At n = 1 this is the old D. For large n it stands on its centre at full width, which is what the old rule asked for at a return.

**The marks.** *Heard* (a) and *reached* are two different facts. A look can reach the other person without being told to the asked person's table.

| | Own table hears the look (a) | The look reaches the other (ξ) | Clock σ |
|---|---|---|---|
| Seen | yes | yes | 1 |
| **Skipped,** in recordings only | no | **yes,** since the partner did see it | 1 |
| Lost while together, in living | no | no, since she did not see it | 1 |
| Absent | no | no | untrained (`own.time`) |

"Skipped" replaces "hidden". Where a look did not reach the other, ξ keeps only its "together" entry. Where a is 0, v is 0 too. A share still means *how sure*, a place *which*.

## 2. What is learned, from what

**State and parameters** are the brief's. **Data:** single recordings in 100 ms windows, both people, never joined.

**Objective.** CCFB2's equation in the chained form. The hidden part H is now always the asked person's own last n − 1 looks:

$$
\mathcal L=\mathbb E_{\,r,t,n}\Big[-\log p\big(y^r_t\ \big|\ y^r_{\le t-n},\ y^{\bar r}_{<t},\ \eta\big)\Big]
$$

Mostly n = 1, which is full view. In a smaller part of the questions n is one to two seconds, and **exactly one look is scored.** Beside the run that hears everything there is a copy of the asked person's table that has not heard the last n − 1 looks. Everything about the partner comes from the run that heard everything. For n above 1 the lines therefore give this chance closely but not exactly; §3.4 says how far off they are.

One person is still hidden, as the brief asks, but briefly and only from their own table. Questions with a person's numbers held at their start stay as they are.

**Real losses in recordings** (the tracker fails) are neither heard nor passed on. After a loss much longer than a skip, the rest counts as a new piece.

## 3. What can be shown by hand

### 3.1 Small pay is not drowning

CCFH2 noted that in full view slow things earn one nat in several hundred. That alone does no harm. If a number serves only the slow thing, its slope is zero exactly at its own best value, whatever else is paid a thousand times more. ∎ It may arrive late, but it arrives at the right place.

Nor is a plain slow place poorly paid. Let a condition shift a look by variance s², in units of the look's own standing scatter, and let the last look carry over by κ. Compare knowing the condition with the best forecast from the last look alone:

> **G(κ) = ½ ln[ (1 + κ + 2s²) / ((1 + κ)(1 + s²)) ] nat per look.**

*Proof.* From the last look alone, the remaining variance is (1 + s²) − (s² + κ)²/(1 + s²) = (1 − κ)(1 + κ + 2s²)/(1 + s²). With the condition known it is 1 − κ². ∎ (Normal scatter; the condition stands still between two looks.)

*Example,* s = 1, κ = 0.8: 0.027 nat per window, some 65 per recording as an upper figure. A return after a long gap pays at most ln 2 for a two-valued thing.

**So emphasis can only matter in two cases:** one *rate* that must stand for two kinds of leaving, and one *place* that a quick and a slow thing both want.

### 3.2 A shared rate: she forgets too soon

Someone is in a condition for minutes, but it is interrupted by brief flickers. The operation, having no place left, has one leaving rate λ for both.

**Claim 1.** *Take a plain thing with two equal sides, whose true course has no preferred direction in time. Full view then makes the operation forget too fast, at every distance h.*
*Proof.* In full view the best λ is the number of changes per second, ν. This fits the *start* of the true fading curve C(h), since C′(0) = −2ν. For such courses C is a mixture of fading curves, C(h) = ⟨e^{−γh}⟩ with ⟨γ⟩ = 2ν. By Jensen, ⟨e^{−γh}⟩ ≥ e^{−2νh}. ∎

*A mixture of different people does the same.* Quick and slow people booked under one rate give the same sign. So the sign says "too small", and not which of the two is the cause. *The exception* is anything regular, such as a steady rhythm of turns. There C can fall faster, and the bend can reverse.

**Claim 2.** *Let R returns after gaps of h, one plain look each, stand beside T seconds of scored full view. Wherever training comes to rest, ν/λ − 1 ≤ R·h/T: hidden time over scored time.*
*Proof.* Full view costs λ − ν ln λ per second, with slope 1 − ν/λ. Let m = e^{−2λh} be the model's remaining lean and C the true one. A return has slope 2hm(C − m)/(1 − m²) in λ. Since C ≤ 1, this is at most 2hm/(1 + m) ≤ h. At rest the two slopes cancel. ∎

*Example.* Flickers come every 20 s and last 1 s. The condition itself turns at 0.005 per second. Then ν = 0.10.

| | rate | lean left after 10 s | after 20 s |
|---|---|---|---|
| truth | – | 0.74 | 0.67 |
| learned in full view | 0.10 | **0.14** | 0.02 |
| what a skip of 1 s asks for | 0.068 | 0.26 | 0.07 |
| what a skip of 2 s asks for | 0.048 | 0.38 | 0.15 |
| what a gap of 20 s asks for | 0.010 | 0.82 | 0.67 |

- Moving the rate from 0.10 to 0.010 would need nine hidden seconds for every scored one. The rate would then be wrong for the flickers, at a cost of 0.14 nat per second seen.
- In fact the pull is far below the bound. At λ = 0.10 the lean is gone after 20 s, and so is the slope. **Where the fault is small, long hiding has little to mend. Where it is large, it has hardly any hold.**
- The honest cure is a further place, so that flicker and condition are two things. That is FI1's question.

**Even a rate of its own is taught worse by hiding.** Suppose the form is right. An h-second stretch in view tells λh about ln λ, one unit per change. The same stretch hidden, with a plain look at its end, tells u²/(e^{2u} − 1), where u = 2λh. ∎ For 20 s of something that turns at 0.02 per second this is 0.16 against 0.40. So hiding throws away more than half of what the stretch says about *how long this lasts*.

### 3.3 A shared place: a skip decides, a long gap does not

CCFH2 hoped that after a long gap "no quick part knows anything", so that a return pays only for what lasted. **That is not quite so.** Its largest rival pay comes from features that scatter together *within one window*, −½ ln(1 − r²) for each pair. This is paid in the first window of a return as in any other. What a gap takes away is only what is carried by *time*, above all the last look.

That is still useful. For a look scored n windows after the last one heard, the proof of §3.1 goes through with κⁿ in place of κ. So the slow place earns G(κⁿ).

| s = 1 | in view | κⁿ down to 0.1 | long gap |
|---|---|---|---|
| κ = 0.8 | 0.027 | **0.17** (after 1 s) | 0.20, *if nothing had changed* |
| κ = 0.95 | 0.006 | **0.17** (after 4.5 s); 0.11 after 2 s | 0.20, likewise |
| one pair at r = 0.3 | 0.047 | 0.047 | 0.047 |
| one pair at r = 0.5 | 0.144 | 0.144 | 0.144 |

**So the order turns around.** In view a quick place that serves one such pair beats the slow one. After a skip of a second or two the slow one wins. For faint conditions the gain is the same factor, up to (1 + κ)/(1 − κ), which is 9 at κ = 0.8. A skip much longer than this adds nothing, while the condition itself fades.

**Three rules follow**
1. **Skip a little longer than the last look carries.** That is a second or two, and far below the stay of what is to be learned.
2. **Score one look.** The second look has a last look again, and the pay falls back to G(κ).
3. **How often?** The slow place wins once the share x of skipped questions satisfies (1 − x)·0.027 + x·0.17 > q, where q is what a quick part earns there per window. *Example:* x > 0.14 for q = 0.047, and x > 0.51 for q = 0.1. **Above 0.17 no share is enough.**

Long gaps cannot reach such shares. Eight returns in 2,400 windows are 0.3 %. Skips can, since almost every window can end one. *And hiding cannot replace FI1:* if dozens of pairs scatter together, q is above 0.17. The shared scatter in D must come first, and the skip decides only what is then close.

**What the skip does to a shared rate.** Per look it pulls with a weight of about h, against 0.1 s for a look in view. So one look in twenty, skipped by 2 s, weighs about as much as all the rest. The rate then lands between "learned in full view" and "a skip of 2 s" in the table of §3.2. In words: *what comes and goes within the skip no longer counts as leaving.* The price is that such an operation, if too small, shows fewer flickers than people do.

**This is no reward for holding.** Each question asks for the chance of a look that was really shown. If the operation is large enough and right, view and skip want the same weights, and the skip bends nothing. It only adds a little noise.

### 3.4 Why the draw can leave

The draw was there because the partner saw looks the model was denied (FH1 §3.2). In a skip *the partner is not denied them.* The looks reach him through ξ, and only the asked person's own table does not hear them. So his push on her and the tie between the two guesses use what was really shown. FH1's two losses do not arise.

**What remains wrong is a round trip.** Take her as the asked person.
- *Telling.* He may answer a look of hers that her table has not heard. His answer then says something about her, and the lines do not use it. They can only book it as his moving her.
- *Echo.* Her unheard look moves him, and he moves her, so a trace of that look reaches her rates.

Both need two things to happen inside the skip: her looks must say something new, and he must change because of them. The chance of each grows with h, so **the error grows as h².** ∎ (For small h; in order of size only.)

*Example.* She changes at 0.02 per second and he answers at 0.3. In one second both happen with a chance of about 0.006, against a pay of 0.17 nat. In twenty seconds the product is 400 times larger and no longer small. *So the draw was the price of long gaps, and long gaps are what we do not need.* If he does not react to her at all, the skip is exact.

**What is lost with the draw:** "both well or both not, I do not know which" after a long unseen stretch, and his looks as witnesses about a hidden her. Neither ever ran in living (CCFH1, CCFH3). By CCFH1 §4a full view already holds the evidence for both. FH1's two costs go too: the lean towards people who hardly move each other, and imagined faces that drift.

**If long gaps are kept after all,** they need the draw. There is no honest middle: without it, a long gap teaches false influence.

### 3.5 Ten seconds without his face

**Claim 3.** *Let his looks not reach her for any stretch while they are together, and let him go on seeing her. Then the lines without any draw give the exact law of both, seen from everything that was shown.* (Conditions: people follow the lines; her numbers are at their start; z is held.)
*Proof.* In the stretch only her looks are shown. His rates read his own places, her looks and the guess about her. Hers read her own places, no look of his, and the guess about him. All but the own places are functions of what was shown. So the two arrangements move separately, each by its own known table, and stay independent (FH1 §3.1). His table hears nothing, which is right, since nobody got his looks. ∎

This is the difference between a recording and living. In a recording the *model* did not see him, but she did. In living *she* did not see him. **Someone who has not seen has nothing to imagine.** So the rule "nothing is drawn for him" is not a precaution. It is the right law.

**What happens then, and is it trained?**

| | Trained? |
|---|---|
| Her guess about him loosens. A lean fades by e^{−2λ·10}: at λ = 0.02 to two thirds | **yes.** Every window is "move, then hear", and this is the first half. Skips train up to two seconds of it in a row |
| What she shows goes on moving him in her mind | **yes** |
| Her own place and face go on | **yes,** except for the next row |
| How she moves with no look of his | **no** |
| His first look at the return is heard at full width, without y₋ | mostly: by the skip up to its length, and at the start of each recording |
| His lasting numbers stand still | nothing to train |
| His voice, if it can still be heard | **yes:** the voice half goes on being heard and goes on reaching her |

**The untrained row.** In every recording a look reached the other person. With no look, her rates are those that belong to a look of zeros, and *what zero means is set by our units.* Three readings:
- *Zero is an average face.* She then treats a lost face like a stranger's average one. If the usual push scatters normally with spread 1, she also moves e^{1/2} = 1.65 times more slowly than in view.
- *Zero is his own resting face:* ξ is measured from b. Then **losing sight of a quiet face does nothing, and losing sight of a smile is like the smile ending.** Quiet faces are common in recordings, so this point lies inside what was trained. It adds no number.
- *A learned number for "not seen".* No recording could teach it.

I would take the second. It is a form set by us and not a finding about people. It also changes what L reads in full view, where the forecast can refuse it. It is only as good as b is known, which is FI4's subject. So I state it as a proposal and leave the lines as they are.

**Where living would show a fault.** If the operation is too small, ten seconds are enough for the damage of §3.2. In the example she keeps 0.14 of her lean about him where 0.74 would be right. She would meet him again almost as if she knew nothing of how he was. A 2 s skip gives 0.38. The rest needs a place.

## 4. Order of learning, and what is left for a new part

1. Looks and quick things, from full view. L is paid there too.
2. Slow places, by the skip as soon as the last look has faded. The slope exists as soon as a place shows and leans, from the first step.
3. How long things last: from full view if they have a rate of their own, otherwise by the pull of §3.3.

The skip brings no new ability and no new number, so nothing has to pay for itself. **Beyond a portrait and a slow graded state it pays nothing extra.** Such a state also gains from a skip. What a place has beyond it, for instance that it ends at once, is paid in full view.

**A real absence, in one sentence:** nothing here teaches it; a skip is a stretch that went on being lived, at most two seconds long.

**Removal (Principle 5).** Without skips, an operation that is too small spends its places on quick things and forgets too soon. One that is large enough changes little. *So hiding is also a gauge: how far view and skip pull apart says how much too small the operation is.* Agreement does not prove it large enough, because a fault can lie beyond two seconds.

## 5. What could no training result ever show, because this forbids it?

- **That not seeing someone differs from seeing them at rest** (or from an average face). Form; no recording holds a case.
- **That he does not see her when she does not see him,** for instance because he turned away. The lines suppose he still sees her. *He would then be moved, in her mind, by looks he never got.* Form.
- **That someone interrupted for five seconds is still in the same condition,** if no place is free for the interruption. A skip of two seconds does not reach it. Size.
- **How two people come back together after minutes unseen.** It can still come from the weights but is no longer asked. A choice of question.
- Unchanged: a common cause is booked as influence (FI2).
- *Freed:* nothing. Taken away: a draw.

**What else would training rather do with a place?** Follow whatever scatters together in one look, as before. The skip changes the exchange rate by up to (1 + κ)/(1 − κ) and no more.

## 6. How it differs

**From attention, state-space models and memory networks:** by nothing new. The operation is the one carried over, minus a draw. Any sequence model can be trained with skips. What is special here is that a skip needs no sampling, because the table runs ahead in closed form, and that *heard* and *reached* are kept apart.

**From earlier designs.** FH1 made long hiding right. This file says it is not needed. It keeps FH1's proof for full view and uses it for living. It agrees with FH5, CCFH1 and CCFH3 that hiding adds no evidence. It corrects CCFH2 in two points: small pay alone is no reason for emphasis, and a return still pays quick parts for what scatters together. CCFH2's advice to score only a short piece is sharpened to one look.

**The tools are old.**
- *Forecasting several steps ahead* as a guard against a wrong model is a long debate in econometrics (Findley, Weiss, Tiao and Xu; Marcellino, Stock and Watson 2006). One-step fitting is better if the model is right, several-step fitting sturdier if it is not. In practice one-step often wins, which is a warning.
- *Markov models of molecules* are the nearest relative. They are fitted at a chosen lag, they are known to underestimate slow time scales, and the lag is lengthened until these level off (Prinz and others 2011; Noé and Nüske 2013). Claim 1 is their fact in our words.
- *Latent overshooting* (Hafner and others 2019) trains a world model at all distances up to a limit.
- *Composite likelihood* (Varin, Reid and Firth) is the general name for scoring parts of a course, and studies what this loses.
- *Comparing an efficient with a sturdy estimate* to detect a wrong model is Hausman's idea.

**What may be new,** each a small step: the bound "hidden time over scored time"; that the best skip is set by the carry-over κ and not by the slow thing; that a gap leaves the pay for joint scatter untouched; *heard* against *reached* as the reason a short skip needs no draw; and the exact law for a face lost in living.

## 7. Verdict and doubts

**Take the draw out, take the skip in.** Recordings then need four assignments, and living keeps its six. If the critics want no hiding at all, full view alone is honest too. It is the right choice if FI1 frees the places. The skip is a cheap insurance against an operation that is too small.

1. **The main doubt is the gain itself.** G compares a known condition with the last look alone. The real rivals also have a resting face and quick places, and the condition is never fully known. The true gain is smaller, and I cannot say by how much.
2. **A strong carry-over spoils the fit.** If κ is near 0.95, the look fades in seconds, and a two-second skip reaches only 0.11. If the carry-over has a long tail that one κ cannot say, the skip will teach a slow place to be that tail.
3. **The h² argument counts orders.** Quick parts that answer within a second make the round trip larger than in my example.
4. Claims 1 and 2 are for two equal, plain sides. For five places I expect the same direction and have not shown it.
5. The share of skipped questions remains a choice of ours. §3.3 gives a sign for it, not a value.

## Sources and what was read

**In the repository, in full:** the common instructions, the FI brief, problem-core-operation.md, Report 159, FH1, FH5, the three critiques of round FH. **In part:** brief.md (Goal, Principles, most of the foundations section), CCFB2 §1.3, CCFD2 §2.0, CCFE2 §2.0, FG6 (to its §3.5), FG1 (to its §3.6), seamless-interaction.md. **Not read:** FH2, FH3, FH4 and FH6 except through the critics; all other earlier designs; other files of this round. A few word searches of the earlier rounds found no design that skips looks. They could miss one.

**On the web, search extracts only; no paper or abstract was opened:** [Marcellino, Stock and Watson](https://www.princeton.edu/~mwatson/papers/hstep_3.pdf) and [Chevillon and Hendry](https://www.nuff.ox.ac.uk/economics/papers/2004/w12/ChevillonHendry2004.pdf), for the older work on several-step forecasts; [Hafner and others 2019](https://arxiv.org/abs/1811.04551); [Varin, Reid and Firth](https://utstat.utoronto.ca/reid/research/varin_reid_firth.pdf); [Prinz and others 2011](https://refubium.fu-berlin.de/bitstream/fub188/15061/1/1.3565032.pdf); [Noé and Nüske 2013](https://arxiv.org/abs/1211.7103), where the statement on underestimated time scales comes from an extract of a [later review](https://ar5iv.arxiv.org/html/1911.00774) or lecture slides. **From memory:** Hausman's test, and that a course without preferred direction fades as a mixture of exponentials. One search per topic, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
