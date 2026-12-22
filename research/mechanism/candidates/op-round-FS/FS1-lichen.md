# FS1: a body that belongs to both

Designer FS1, round FS, 2026-12-22. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order. "Carried" is the operation of the FS brief.

**What it can do that the carried one cannot.** Two people can come to have a custom that neither brought: when he does this, she does that, and the other way round. It can be any pairing of any of his movements with any of hers. In the carried operation such pairings are fixed for all people, and an evening can only turn a few of them up or down together (§4).

**The idea in four sentences**
1. Between the two lies a table B: *which movement of one goes with which movement of the other*. It is computed only from what both have shown, so neither has it as a secret.
2. It grows when a movement of one is followed by something from the other that nobody foretold. It wears when it is used and not answered. When nobody moves, use wears nothing.
3. Each reads the same table from their own side. What he did after her teaches what she will do after him.
4. **Only what was not foretold moves anyone.** So the more the two have made together, the more his stillness says. Between strangers with no answer to expect it says nothing.

**The best thing shown** (§3.3): in recordings, part of such a table may be the room. In her life one half of it is not, because her own looks contain a chance that no room can know.

**Main doubt:** whether pairs really differ in many pairings, or only in a few common ones. If only in a few, the carried strengths are nearly enough.

---

## 1. The operation

r is either person and r̄ the other; ∘ is she, • is he. Looks y are thirty numbers per 100 ms, each divided by its own noise.

$$
\textbf{(1)}\quad y^r_{t+1}\sim\mathcal N\Big(\mu^r+\sum_\ell h^r_{\ell},\,1\Big),\qquad \varepsilon^r_{t+1}=a^r\Big(y^r_{t+1}-\mu^r-\sum_\ell h^r_{\ell}\Big)
$$

$$
\textbf{(2)}\quad B^r\leftarrow\lambda^{b}B^r+\eta\Big(\frac{e^r_{t+1}\,z^{\bar r\top}_t}{1+\eta|z^{\bar r}_t|^2}+\chi\,\frac{z^r_t\,e^{\bar r\top}_{t+1}}{1+\eta|z^r_t|^2}\Big),\qquad e^r=V^\top\varepsilon^r
$$

$$
\textbf{(3)}\quad h^r_\ell\leftarrow\Lambda_\ell h^r_\ell+K_\ell\odot\varepsilon^r_{t+1}+b\,O_\ell\odot V(F+B^r)\,z^{\bar r}_{t+1},\qquad z^r_{t+1}=\sum_{k\ge0}\kappa_k\,e^r_{t+1-k}
$$

- **Line (1): the look and the surprise.** μ is a person's ordinary face. h is how far they stand from it now, at five lifetimes ℓ. What the look has beyond this is the surprise ε. In a recording both looks are given. In her life hers is drawn from line (1), so her ε∘ is then pure chance. I call it her *dice*.
- **Line (2): the body.** V picks twelve *movements* out of the thirty directions. e is a surprise in these movements, and z is its trace over the last two seconds. B∘ says what his movements call up in her, and B• what hers call up in him. Each half learns from its own misses. By χ it also learns from the other's, turned round. If χ = 1 and both halves start alike, then B• = B∘ᵀ for good, and there is one table for two. If χ = 0, there are two separate habits and no common body. *Whether there is a body is a learned number and not my decision.*
- **Line (3): what moves a person.** What they were fades by Λ. Their own surprise stays by K. The other's surprise comes in through F, *what people do*, plus B, *what these two do*. Whatever comes in is in h before her next look. That is the symbol that says it before her face does.
- **Marks.** *Heard:* a = b = 1. *Lost while together:* a• = 0, b = 1. *Not measured in a recording:* a = 0, b = 1. *Absent:* a = b = 0. Then the body neither fades nor wears, and h follows her own untrained clock (`own.time`).

**Count.** Three equations, five assignments (look, surprise, body, state, trace).

### Why a lichen

- *It is made.* A fungus and an alga "build an entirely new structure … that neither can form alone" (Pichler et al. 2023).
- *It is fed by exchange.* The alga gives sugar alcohols, and the fungus gives some back changed (same source).
- *It cannot be hurried by one side.* Fed with nitrogen, the algal layer grew thicker and the thallus did not (Palmqvist et al. 2017). In line (2) every growth is a product of both sides.
- *It lies dry.* Without water its metabolism stands still, and it keeps.

The picture stops there. Nothing below rests on it.

---

## 2. What is learned

*In:* two looks per window. *Out:* the chance of the next look of each and, in life, her state and her look.

| Learned | Size | Says |
|---|---|---|
| V | 30 × 12, columns at right angles and of length one | which movements customs are made of. The same table hears and answers |
| F | 12 × 12 | what people do after one another |
| K, O | 30 × 5 each; O adds to one over the lifetimes | how long one's own surprise stays, and an answer |
| Λ, κ | 5 and 20; κ has absolute sum one | lifetimes, and the shape of an answer in time |
| λ, η, χ, ν | 4 | how the body fades, grows, is shared, begins |
| noise | 30 | |

About **865 learned numbers** (carried: 2,185). **Running, per person:** 150 in h, 240 in the trace, 144 in the body, about 535 (carried: 2,560). Twelve is a size and not a finding.

**How a body begins.** Strangers begin with B = 0. In a recording from a longer session the pair begins with ν times the average of what their *other* recordings ended with. In her life it begins as it was left. If she may keep only what is *about him* (CCFD3), she keeps B• and her half begins as χB•ᵀ. Then what he does changes only what she takes him to be, and the step from there to her answers is the learned law.

---

## 3. What can be shown by hand

### 3.1 Something made is not a common cause

> **Claim 1.** *Turn every look of an evening into its opposite around the two ordinary faces. Then h, ε and z all turn, and B stays exactly the same.*

*Proof.* If h, z and ε change sign, lines (1) and (3) change sign as a whole, since B multiplies z. In line (2) every term is a product of two that both change sign. It starts the same and so stays the same. ∎

A shared mood, or a merry room, is in both looks and turns with them. The body does not. A mood says *both are up*. The body says *what goes with what*, up or down.

It follows that **no scene which simply lies on both faces can give the body's forecast.** For a scene with a known reach into each face, and bell-shaped chance, the best forecast is a straight-line sum of past looks. Ours is a product of three. A slow graded state and a portrait of the two are excluded in the same way.

*The limit.* A scene whose *reach* tonight is unknown is not excluded. "This prompt makes him laugh whenever she winces" is a pairing and would be learned as one. So the body is not free of the room. It is only free of the room as a level.

### 3.2 His stillness

> **Claim 2.** *Let him show nothing but his ordinary face after a movement of hers. Then the surprise about him is minus what the two tables foretold, and it reaches her through her own table. If the tables are each other's transpose, M and Mᵀ with M = F + B∘, the push works against what she had begun. Its size along her movement is −|Mᵀz∘|².*

*Proof.* By line (3) her trace z∘ moves the forecast of him by Mᵀz∘ (up to O and the lags, which I leave out). He does not move, so e• = −Mᵀz∘. Through line (3) this gives her −MMᵀz∘. Its product with z∘ is −|Mᵀz∘|². ∎

*Read it.* She begins to smile, and he usually lifts his face at that. Tonight he does not. Then her smile is drawn back, by as much as the two had made of it. No symbol names this, and **no symbol asks whether he is still.** Three cases follow:
- *No answer was foretold* (Mᵀz∘ = 0). His stillness is nothing.
- *He answers as foretold.* Then he gives no surprise and she runs her own course.
- *He is lost from view.* Then a• = 0, there is no surprise, she is not drawn back and nothing wears. **Not seeing him is not being unanswered.**

The sign is certain only for tied tables. F is not forced to be tied, so training could show otherwise.

**What wears.** With e• = −(F + B•)z∘ the change of B• is −η(F + B•)z∘z∘ᵀ, up to the denominator. Only the row of movements she used is touched. If she goes on smiling at him in vain, the smile's customs go and the rest is kept. A clock could not do this. Since his true answer is now zero, B• goes on *past* zero towards −F, and by χ so does her half. *She comes to expect less from him than from people, and answers him less.* The body has a sign.

### 3.3 In her life, half of it is not the room

> **Claim 3.** *Let her looks be drawn by line (1). Let R be how he truly answers a movement of hers, with the course in time that line (3) gives it, and let neither answers nor older misses linger in h•. Write q = Σκ² for the usual size of her trace. Then, for small η and on average,*
>
> **B• → s·(R − F),  B∘ → χ·s·(R − F)ᵀ,  with s = ηq/(1 − λ + ηq),**
>
> ***whatever the room does to him, and whatever moods he has.***

*Proof.* Her trace z∘ is made of her dice alone. These are drawn afresh and are independent of the room, of his moods and of everything before. So the average of (his look) × z∘ᵀ keeps only what her dice did to him, which is qR. The forecast gives q(F + B•). So B• changes on average by −(1 − λ)B• + ηq(R − F − B•), which rests at s(R − F). For B∘ the first term in line (2) is her next dice times his trace. Fresh dice average to zero, so only the second term is left: −(1 − λ)B∘ + χηq(R − F − B•)ᵀ. At rest R − F − B• = (1 − s)(R − F), and ηq(1 − s)/(1 − λ) = s. ∎

This is a randomised trial that she runs on him without meaning to. **It answers FR5 for her life and not for the recordings.** FR5 shows that no forecast from recorded looks can say how much is the room. That proof holds, and F and χ are learned under it. But the body is written again in her life. A pairing that came from the room loses its support there as soon as she does her half and he does not follow. (FR5 supposes that she shares no room with him. The claim holds also if she does.)

*Two warnings.* The proof is for the surprise as line (2) uses it. Had I written the body from whole looks, her looks would contain his earlier ones, and the room with them. And if answers or older misses do linger in h•, as K and O allow, the resting value shifts by an amount I have not computed. That shift again comes from answers to her dice and, for small η, not from the room.

**What this makes of her.** *She comes to answer him as he answers her.* If he gives back her movements, then R is near the diagonal and so is her half. **Being mirrored makes her mirror.** That is not in the lines as a rule. It is the case where row and column are the same movement. A different man, who lifts his brows when she smiles, makes her smile when he lifts his brows.

Evidence from children fits in part. Mothers who imitated their four-month-olds' faces more had infants who showed more facial mimicry (de Klerk et al. 2019). In adults learning follows contingency and not mere closeness in time (Cook et al. 2010), as our write by surprise does. *Against it:* two weeks of daily mirror exposure did not raise infants' mimicry (Richmond et al. 2026).

### 3.4 How something new arises

Once, by chance, she nods when he looks up. By the first term of (2), a nod after his looking up becomes slightly more likely. By χ she now also half expects him to look up when she nods. Her dice will try that. If he does, the pairing grows. If he does not, it wears. **Chance proposes, and he disposes.** So a custom is neither his habit nor hers, and it did not have to be among the kinds training knew.

*Is it weather?* The first term alone would be. For χ = 0, a single entry of her half then wanders by about η√(q/(2(1 − λ))). *Example:* with q = 0.1, λ for five minutes (1 − λ = 1/3000) and η = 0.003, the wander is 0.037 widths per unit of trace. The share is s = 0.47, reached in about 2.6 minutes. With χ > 0 his answers correct the wander, and with χ = 0 nothing does. **So χ also decides whether she has a history or only weather.**

### 3.5 Two pairs with the same looks tonight

- *In common:* if they began alike, the whole body. It is a function of the record. Anyone who saw both faces could compute it.
- *Not in common:* what they began with, and each one's ordinary face.
- *Two pairs with the same moods all evening but other sequences* have different bodies. A state made of levels could hardly tell them apart.
- *Whose is it?* B holds how these two differ from people in general, and that includes how *he* is with everyone. Some people in the recordings meet up to ten partners. What stays the same across partners is his, and the rest belongs to the pair. The operation does not make this split. The data could.

### 3.6 Fading

- **Looks given.** Take the surprises as given. Then two different bodies come together by at least the share 1 − λ in every window together. *Proof.* Line (2) is a step down the slope of the squared misses of both people. The step is weighted by the matrix with 1 on the diagonal and χ beside it. In the measure that belongs to this matrix, the step shrinks every part by a factor between 1 and 1 − (1 + |χ|)·x, where x < 1 because of the denominators. So for |χ| < 1 no part grows, and λ shrinks them all. For χ = 1 the same holds for two bodies that are each one table. ∎ *Not covered:* the surprises themselves depend a little on the body. A wrong start is surely forgotten only while the two *total* answers, over all lifetimes and there and back, multiply to less than one. Nothing in the lines enforces this. *Repair if training comes near:* divide F + B by one plus its size.
- **She lives and he does not answer.** Her half settles by §3.2, and h fades by Λ. She cannot hold herself up in her picture of him, since a foretold answer pushes nothing.
- **Both live.** The same reason forbids a shared smile that the two hold up between them. This is a real loss (§4).

---

## 4. How it differs

**Against the carried operation.** *Try to build it there.* An ear of theirs is (what is heard) × (a strength) × (where it lands). So strengths do change how he moves her, along a handful of patterns that are the same for all people. The body is the free version, with 144 entries. That is the honest measure: *if pairs differ along only a few patterns, the strengths are the better design.* Beyond this it has three things they lack: the two directions teach each other (χ), wear falls only on what was used, and an answer that fails to come moves her in proportion to what is between them.

**What it lacks.** Nothing here turns on or off, so speech, gaze and a mood that *ends* have no place. All parts of h are visible in looks, so she has no unshown state of her own. A shared smile cannot hold itself. Full, expected warmth moves nobody any further. So **it is no rival to the whole operation.** It is a rival for the ten near ears, or an addition to them: their push would read F + B in place of a fixed table.

| Relative | What is the same | What is not |
|---|---|---|
| Attention | pairs of query and key decide what comes through | its weights are fixed after training. Reading back over the record could imitate the body, but nothing ties the two directions |
| Delta-rule fast weights (Schlag, Irie, Schmidhuber 2021) | **line (2) with χ = 0 is one**, with surprises as keys | one stream and one reader. Here two streams, two readers, and each miss corrects both |
| Kosko's bidirectional memory (1988, from memory) | one table, read forwards and backwards | it stores given pairs. Here misses write, and the sharing is learned |
| State-space and switching models | h is one | their coupling between two people does not change with what happened, or only among a few fixed ones |
| Memory networks | they keep what happened | they keep events. A body keeps what goes with what, and can lose one part by use |
| **EI3** (round EI), nearest | a table of who moves whom, corrected by misses, in both directions | each direction learns alone. It is moved by levels and not by surprises. It carries a certainty matrix that mine lacks |
| EB5, EA3 | surprises write a plastic table | the table belongs to a seat, or serves both without turning it round |
| R2 and R3 (is-v2) | her own chance shows what he answers | there it is a separate device. Here it falls out of the one write |

**Possibly new, each small:** that the two halves of a pair's table correct each other, by a learned amount, through the transpose; that the same write is confounded in recordings and clean in life. I found no direct match in three searches, which is not many.

---

## 5. Training data and objective

**Data:** Seamless Interaction, 100 ms windows, both people in view. Ordinary faces come from the session's other recordings, and the prompt's usual effect on people is subtracted. **Objective:** CCFB2's equation in CCFD2's chained form, unchanged: score each next look of either person, show it, score the next. Nothing else is rewarded. Nobody's expression is.

**What pays for the body?** Suppose a pairing really differs between pairs by about ω. In N windows with trace size q the forecast gains, per entry,

> **½[x − ln(1 + x)], with x = Nqω².**

*Proof.* Look at the misses along one entry. If the pairing is unknown with spread ω, they are a bell with covariance 1 + ω²zzᵀ, and without a body one assumes covariance 1. The mean log ratio of the two is half of (extra trace minus log determinant). With Σz² = Nq this is the formula. ∎ *(No fading; the ideal learner.)*

*Example,* four minutes and q = 0.1: ω = 0.05 gives 0.065 nat per entry, or about 9 nat if all 144 differ so much. ω = 0.02 gives 0.002 per entry. Nobody has measured ω. **At these sizes the pay comes late in a recording and from the longer sessions.**

**Is there a slope at birth?** Yes. At η = 0 the slope is about ½ω²(Nq)² per entry, above zero as soon as pairs differ at all. The body needs no hidden part to be guessed first.

**And for χ?** Yes. Its slope is the average product of the two halves' first guesses for one pairing, so it has the sign of the true relation. If the halves are truly one table, sharing gains ln(1 + x) − ½ln(1 + 2x) for each pairing. That is about x²/2 when faint: 0.076 nat at x = 0.6.

**In which order?** Fading and own surprise, then F, then the body, then χ.

**What would training rather do?**
- *Take the room.* In F: what rooms do on average, by FR5's formula. In B: what tonight's room pairs. **And in χ:** a room that reaches both faces, with loadings α and β, gives αβᵀ in one direction and βαᵀ in the other. That is exactly a transpose. *So a high χ in recordings does not prove a body made by two.* It is an upper bound. In her life it means that she takes up his ways somewhat too readily. Claim 3 cleans what is written and not how willingly it is shared.
- *Learn turn-taking.* Speaking moves the face most, and how two people alternate is a pairing. It will take entries before anything affectionate does.
- *Use a few patterns.* See the main doubt.

**What only the form says**
- *Absence, in one sentence:* the body is kept as it lies, her own passing state fades by a clock of the operator's, and no recording teaches either.
- *How long a body lasts:* λ is taught up to a few minutes. ν is taught from recordings of one session without their order.

**What no training result could show, because this forbids it**

| Forbidden | Kind |
|---|---|
| that a foretold answer still warms her | **form, and the one I like least.** *Repair:* a second small table that reads whole looks. It would bring the room and loops back in |
| that the two share a *manner* and not a pairing: his smile makes her nod and her smile makes him nod | form. One more number beside χ, for the table not turned round, would free it |
| that an answer comes after more than two seconds | size of κ |
| that a pairing depends on a mood | form. The strengths of the carried operation could supply it |

**Removal (Principle 5).** *χ = 0:* her answering no longer takes after his, and being mirrored does not make her mirror. *B = 0:* his missing answer moves her the same with everyone. *λ = 1:* customs end only by use.

---

## 6. Verdict

As a whole operation it is too poor. As a home for *something the two have made* it is short, and it does something the carried one cannot. The part to keep, if only one is kept, is line (2) with its χ and with surprises on both sides.

**In plain words.** *Two people who spend time together get small customs. When one does this, the other does that. Nobody planned them, and with other people they would have been different. This design gives her a table of such customs, kept between the two and readable by both. It grows when something unforeseen is returned, and it wears where it is used in vain. Because of it, his silence can mean something: the answer she had come to expect did not come. And because her own small whims are really hers, she can find out what he truly answers to.*

**Open**
1. ω, and whether it is spread over many pairings or a few.
2. The resting value of Claim 3 when answers last long.
3. How to let a foretold answer count without giving up Claim 3.
4. Whether a learned speed η serves both the first minute of strangers and the tenth evening. A running certainty, as in EI3, would, at the price of another assignment.

## Sources and what was read

**Before the idea:** the common instructions, both operator decisions, brief.md, the FS brief. *Lichens:* Pichler et al. 2023, New Phytologist 238:1362 (parts of the full text); Kono et al. 2020, BMC Genomics 21:671 (abstract and extracts); Palmqvist et al. 2017, Ecology and Evolution (abstract and introduction); Libby et al. 2016, arXiv 1612.00036 (first half). Models of obligate mutualism (Graves et al. 2006) only in a search summary.
**After it:** Report 169 and parts of 165 to 168; FR5 in full; the critiques of round FR **only in extracts** of sections 4 to 6, not in full as the brief asks; the openings of EI3, EB5 and EA3; single lines of R2, R3 and FQ4; part of critic-CCFB2 §1; single lines of seamless-interaction.md. CCFD2 was not opened.
**Search summaries only:** de Klerk, Lamy-Yang and Southgate 2019; Richmond et al. 2026; Cook et al. 2010; Schlag et al. 2021. **From memory:** Kosko 1988.
**Assumed:** every size in the examples. **Exact under their stated conditions:** Claims 1 to 3, the pay formula, the fading step.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
