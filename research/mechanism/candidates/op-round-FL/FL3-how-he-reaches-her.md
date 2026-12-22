# FL3: how he reaches her

Designer FL3, round FL, 2026-12-22. Builds on FK4, CCFK3 §4g and CCFK1 on FK4. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The answer in short**

1. **His look should count from his resting face, and not from his loudness.** One term enters line (1). It is a quantity the operation already has: what stands in ξ when his look is missing (§3.1, §3.4).
2. **She then goes on feeling someone who has been sad for long, exactly as far as she still takes him to be sad.** The objection of round FI is an old doubt (his face or his mood?) and not a new fault. But a safety net goes: today the raw look still pushes her when she has judged him wrongly (§3.2).
3. **The raw look is worse for her than for the people she learns from.** In a recording, their pace takes back what a partner's resting face does. Hers stands still, so his face, or his camera, would push her on every day of her life (§3.3).
4. **Loudness is ν's work.** Dividing by it would be right only where his looks are plain. Through ν a quiet man reaches her *later*, not less (§3.4).
5. **Once the day is known, ν on quick conditions becomes clearly more honest, and on slow ones hardly** (§3.5).
6. **The late answer needs one quiet channel, not two,** if what he holds is *veiled* instead of handed on to a silent half. Training should find this form first (§3.6).

## 1. The operation

One change, in line (1): ξ is now read less ξ_b.

$$
\textbf{(1)}\quad \Lambda^r[s,\hat p s]=e^{\,\ell_{p s_p}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{p s_p}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}(\xi^{\bar r}-\xi_b^{\bar r}),\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r}\Big),\qquad z^\bullet\leftarrow z^\bullet+a^\bullet\Delta t\,\psi\big(\xi^\bullet,\xi^\circ,c^\bullet,c^\circ\big)
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

**ξ_b** is the summary ξ would give if that person had shown only their resting face b for the last 0.8 s. ψ still reads the raw ξ, since it has to learn b from it.

**Count.** Six assignments: Λ, c, its divisor p, z^•, her place, her look. ξ_b is ξ with b put in, and the brief does not count ξ. Whoever counts it has seven. No learned number is added.

**Marks.** *Heard:* a = 1. *Lost while together,* or not measured: a = 0 and his resting face stands in ξ, so the difference is zero and he pushes nothing. Until now this was only said; with raw ξ his resting face pushed. *Absent:* the same, what she does is not heard by her table either, and σ is untrained (`own.time`).

## 2. What is learned

Everything as in the brief: ℓ, L, Q, n, ν, μ, m, starting shares, D, ψ and the starts of z. The state is 512 shares per person, his z, and her place. b is already in z, one number for each measured feature, with its evidence. In living only his is written. A share says *how sure*, a place *which*.

What changes is the meaning of ℓ. It is now the ordinary speed *beside someone whose face is at rest*.

## 3. What can be shown by hand

### 3.1 What a raw look says

His look is his resting face, plus what he holds, plus small moves. Through L, a raw resting face multiplies the speed of a way by the same factor in every window. A half that is turned on and off by one channel gets its odds shifted for good.

*Example.* A plain smile, three noise widths high, makes a half of hers turn on four times as readily and off four times less. His mouth corners merely rest one width higher than other people's. Then its odds are 16^{1/3} = 2.5 times higher all day. A half that is on a fifth of the time is now on 39 % of it. ∎ He has done nothing.

**Counting from his usual *average* look would be wrong.** A man who smiles half the time would then push her down whenever he does not smile, and anyone long sad would come out at zero by definition. b is not an average. It is what is there when what he holds has been taken off.

This also answers CCFI3, who feared that "someone who always smiles can never warm her". Smiles are held by places, so a man who smiles nine tenths of the time warms her nine tenths of the time. Only a smile that never moves at all counts as his face.

### 3.2 Someone who has been sad for long

ψ stops moving b when, on average, nothing in his looks is left over. Let ȳ be his average look over a long stretch. Then at rest

> **ȳ − b = Σ c^•(s̄) · P(l ⊙ a_s̄).** ∎

The left side is what now pushes her through L. The right side is what she takes him to be holding. *(The average of the small moves is left out on both sides. ψ must come to rest where nothing is left over; nothing forces it to, but every honest reading of a face does.)*

**So the push lasts, undiminished, for as long as she takes him to be in it.** It ends when she has come to think that this is how he looks. And then ν ends with it, because c^• is what ν reads.

How likely is that? CCFK2's odds for "he holds something" against "it is his face" are (π/(1 − π))·e^{δ²/2V}, where V is how uncertain his face still is. *Example,* π = 0.2:

| | V | mood δ | she takes it for a mood | push that stays |
|---|---|---|---|---|
| someone well known, plainly low | 0.04 | 1 | practically surely | all |
| someone well known, faintly low | 0.04 | 0.3 | 0.44 | 0.44 |
| a stranger | 1 | 1 | 0.29 | 0.29 |

**It is the better guess on average.** Suppose that what moves people is what the other holds, m, and not his bones. If b is an honest average over both accounts, ȳ − b is the average of m given all she saw. No other reading of the same looks has a smaller mean square error, the raw one included. ∎

**What is lost, plainly.**
- *The operation is not quite honest.* FI4 showed that it grows too sure. For a stranger it ends near one account or the other, not at 0.29.
- *When she wrongly takes a mood for a face,* the raw look still pushes her today. This is a safety net, and it goes. But the same net pushes her with every resting face there is. It cannot tell the two apart, since the looks are the same.
- *Someone sad for as long as she has known him* is, to her, someone with a sad face. For D, c^• and ν this is so already.
- *First impressions fade.* A stranger's b starts at the ordinary face, so his smiling features do warm her at first. Then they stop. This is no fault.

**While he simply sits there,** the equation says what holds: share flows between his places, b follows at a pace that falls with its evidence, and the push follows her opinion. It does not wear off by itself.

### 3.3 Is that home open in her?

**Claim.** Inside one recording a resting face is a constant. So whatever it does there can be written into ℓ, g and the quiet channels. All evidence that it does something *as a face* comes from comparing recordings. ∎ That is the comparison FK4 §4.3 calls untrustworthy.

This has two consequences, one for each way training can go.

**(a) If nothing takes the constant up, L is learned wrongly.** Let the logarithm of a speed be β·(x − b) + u·b, with x the raw look. Fitted by one slope on x it gives

> **β̂ = (1 − q)·β + q·u, with q = V_b/(V_b + V_d).** ∎

V_b is how much resting faces differ, V_d how much one person's look varies around his own. *Example,* V_b = 1: for a smile of three widths shown half the time, V_d = 2.25 and q = 0.31. For one shown a tenth of the time, V_d = 0.81 and q = 0.55. If resting faces do nothing (u = 0), people are learned to be a third to a half less moved by a smile than they are, and moved by features instead. If cheerful pairs have both, L is learned too strong.

**(b) If something does take it up, that thing is missing in her.** In her seat a person's g is what the other recordings of that session say, *with the same partner*. As far as the bare channel can, it cancels what this partner's resting face does. In living her g never changes with whom she meets. So with raw ξ she would carry the push which the person in the recording had been given the means to cancel. ∎

**And there is the camera.** His face at home is seen by another camera, from another angle, than any in the recordings. Raw ξ hears this as a look he gives her all day. Measured from b it disappears as soon as b has learned it.

After the change, only looks that *move* teach L. That does not make L wholly clean: how often someone smiles still differs between recordings. What stays is §3.5's share, as for ν.

### 3.4 Why not from his loudness as well

FK4's example is a man who shows three tenths of what others show. Should ξ be divided by l?

Let x = l·a + e be his look, a what he would show at ordinary loudness, and ρ the noise as a share of the spread of a. The best reading of a from x multiplies it by l/(l² + ρ). For someone of ordinary loudness this is 1/(1 + ρ). So his look should be turned up by

> **l(1 + ρ)/(l² + ρ), which is above one only if ρ < l.** ∎

*Example,* l = 0.3: times 2.4 where looks are very plain (ρ = 0.04), just one at ρ = 0.3, times 0.55 at ρ = 1. Division would give 3.3 everywhere and turn his blinks up as well. One look of a quiet man is not a loud look made small. It is mostly a less certain look.

**What to do with a less certain look is to add it up, and c^• does this exactly.** Each independent look counts (lδ)²/2 for the right place. *Example,* δ = 3: 4.5 nat for an ordinary man, 0.4 for the quiet one, who needs some eleven looks, about ten seconds, for the same. *So through ν a quiet man reaches her as fully as anyone, only later.* L goes on hearing him as quiet, which is right for what is quick.

**This divides the work.** L hears *what just changed in him, as seen in anybody*. ν hears *what he is in, as she knows him*.

*A limit.* b is a resting face, not a usual voice. A deep voice shows only while he speaks, and is then measured against the voice of the place "speaking", which all people share. So a deep-voiced man goes on pushing her as if his voice had dropped. Nothing here repairs that. It would take a number of his own for that place.

### 3.5 What is left for ν once the day is known

FK4 showed that ν also learns *which evenings go together*. CCFK3 added that evenings truly differ. Let the condition hold half the time, and let its share differ with spread v_d² between days and v_r² between recordings of one day. Let f be FK4's figure, from chance alone. If the day's numbers are given, what they explain falls out on both sides, and the part of u that ν books is

> **[ f·(¼ − v_d² − v_r²) + v_r² ] / (¼ − v_d²).** ∎

What other people did in the same role takes its part out of v_r² in the same way. *Example,* v_d² = v_r² = 0.02, half of v_r² due to the scene:

| He stays, on average | nothing given | the day given | the day and the scene given |
|---|---|---|---|
| 10 s | 0.19 | 0.12 | 0.08 |
| one minute | 0.34 | 0.29 | 0.26 |
| as long as the recording | 0.64 | 0.61 | 0.59 |

*For slow conditions nearly all of it is f:* four minutes hold one or two stays, and these *are* the recording. No given number can change that. But u itself has shrunk, to what struck just these two on just this occasion. (Optimistic: the day is known from about eight recordings, not exactly.)

**Honest work costs ν little here:** only 4v_d², 8 % of its contrast in the example, lies between days.

**What is left for ν, after all changes**

| Work | Who else could do it |
|---|---|
| what he holds, shown faintly and added up; so all quiet people | nobody |
| what he holds and does not show now (§3.6) | a silent half of hers, which does not end when he changes |
| the same look after another last minute of his | nobody |
| a plain lasting mood | L, equally well in training. They part when his face is lost or turned away: L falls silent and ν goes on |
| his resting face | nobody, and nobody should |

Counting from b makes L *better* at the fourth row. So ν will be paid even less for what is plain. That is right.

### 3.6 The late answer, with one half that shows and one that does not

CCFK1 is right that one place cannot both show and be kept. But two halves can do it in two ways.

Common to both: on one quiet channel her half "speaking" has n = 0 when on, his half B has ν = 1 when on and 0 when off, and L is X on some way of hers. She answers with speed λ₀(1 + c_B(e^X − 1)) once she stops speaking.

**The shadow (CCFK1's repair).** A half A shows and turns on a half B that shows nothing. A goes back and B stays. This tie needs a quiet channel of its own. It cannot share the first: a channel is one product, so B would then turn on only when she is open as well. ∎ The tie must also be strong. If a look of about 2 s is to turn B on at 2 per second, while B stays 30 s and is on by itself only about 6 % of the time, L must reach ln(2·30/0.06) ≈ 7.

**The veil.** B itself is what shows. A second half G, by m, lets B's look through or holds it back. G has no look of its own. When he stops showing, either B has ended or the veil has closed. If veils close at γ and B ends at 1/T,

> **the chance that he is still in it is γ/(γ + 1/T).** ∎

*Example,* γ = 0.5 per second and T = 30 s: 0.94. **No tie is needed, and so no second quiet channel.** It is what a composed face is: he has not got over it, he has stopped showing it.

*Example for both.* λ₀ = 0.1 per second, e^X = 10, T = 30 s. Under the veil, B begins once in two minutes and the veil opens once a minute.

| | c_B: veil | shadow | she moves within 2 s: veil | shadow |
|---|---|---|---|---|
| she opens after 10 s | 0.67 | 0.71 | 0.75 | 0.77 |
| after 60 s | 0.19 | 0.17 | 0.42 | 0.40 |
| he never showed it | 0.15 | 0.06 | 0.37 | 0.26 |

*By hand for the veil:* let w be the odds that he is in it, while he goes on showing nothing. With β the rate at which B begins, γ_o the rate at which the veil opens and φ the share of time it is closed,

> dw/dt = βφ − (1/T + γ_o − β)·w − w²/T,

starting at w = γT = 15 and ending at 0.17. ∎ *So it holds while he simply sits there, and fades in about half a minute.*

**What decides is how soon he would have shown it again.** If the veil opened every three seconds, ten quiet seconds would leave only about 0.15, much as CCFK1 found. A held thing waits in her picture of him only as long as its silence is no surprise.

**What each costs and earns.** One opening after 10 s, with half of such openings following a sign, is worth 0.08 nat with the veil and 0.14 with the shadow. The difference is the last row: a veiled thing can also begin unseen, so she is never quite free of the suspicion.

**Which would training find first?** The veil, for a reason that does not depend on her. After a sign has gone, he shows it again at about γ_o·c_B = 0.011 per second. If he never showed it, the rate is 0.003. *His own next looks* pay for that, with or without a partner who answers. The shadow, if B never shows again, is paid only through her late turns. That takes the tie, n, ν and L all at once, and it starts almost flat.

**So the order is:** m with speaking (it hides part of a smile); then a veil that shows nothing itself; then ν on what is veiled; last a shadow, if at all. CCFK2's condition stays: n and ν must meet on *one* quiet channel, and nothing steers them there. If they do not meet, she answers him at once or not at all. *But the veil lowers the price from two of five quiet channels to one.*

## 4. Training data, objective, and what pays

**Data and objective** are the brief's: single Seamless Interaction recordings, both people in full view, each next look forecast and scored (CCFB2's equation in CCFD2's chained form), one of the two by lot in her seat with the numbers of that day, the other starting from his other days. Nothing is added.

- **Counting from b** needs no learning of its own. b is among the first things learned. If resting faces do nothing, a wrong log-speed ε costs about ½ε² nat for each turn: 0.11 for the example of §3.1, where nothing else cancels it. If they do move people, the change costs as much. *I cannot say by hand which is true, and by §3.3 the recordings can say it only by comparing pairs.* That is why I decide it by form.
- **ν on faint and veiled things** is paid by the square as soon as his places lean and L is away from zero.

**Beyond a portrait and a slow graded state:** a portrait gives his resting face. It does not say that he stopped *showing* and has not stopped *being*. A graded state would let the sign fade in one way, whether he has got over it or composed himself.

**Signs for reading a trained operation**
1. Take pairs whose resting faces differ but whose *changes* are alike. Do the partners' turns differ, in the same person with different partners? If they do again with other partners, the form is wrong and the repair in §5 is due.
2. Veil: in one person, does a sign that has gone come back sooner than it first came, several times? Then look whether m or L carries it.
3. Late answers later than ten seconds are hardly told apart from chance in one life. Do not read single ones.

**A real absence, in one sentence:** nothing pushes her through L, ν goes on with what she last took him to hold, and nothing here teaches how fast that fades.

**Removal (Principle 5).** *ξ_b taken out:* someone with a cheerful face keeps her cheerful all day, and turning the camera changes her mood. *ν at one:* quiet people hardly reach her, and nothing he has veiled is ever answered. *m at one:* what he has stopped showing, he has stopped being.

## 5. What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that a resting face, simply as a face, goes on moving people | **law, new.** *Repair if sign 1 fails:* take off only a learned share of ξ_b, one number for each of the eight channels. The brief is that share at zero, this file at one. I do not take it, since only a comparison of pairs would teach it, and she would live by it |
| that a resting face, once known, no longer pushes her | *no longer forbidden.* CCFI1 listed it as a law of the raw look |
| that his quiet look counts for more *through L* because he is quiet | **law,** kept, with the reason in §3.4 |
| that a usual *voice* is allowed for | **law** (§3.4) |
| that the zero lies elsewhere than at b | mostly form: a shift common to all goes into ℓ, for people of ordinary g |
| that he moves her although she has wrongly booked his mood as his face | **law, new** (§3.2) |

**FK4's law gets weaker.** "Two men she takes for the same, with the same last looks, do the same to her" now holds only if their usual faces are the same too. The same face can be a smile from one and nothing from the other. What she knows of him is read a second time, in the quick road, and the law by which she is moved has not changed. FL5 may find this useful: it is the smallest such reading I know, and it is still *a better ear*.

## 6. How it differs

- **Attention** can learn to subtract an earlier look of the same person. It does not know whether that look was his face or his mood.
- **State-space models** often have a high-pass filter: what lasts fades. That is just what must not happen here. *Counting from b removes what never changes, not what lasts,* because a place may explain what lasts.
- **Memory networks** could store a neutral picture of him. Someone must say which picture is neutral.
- **Nearest earlier designs.** FI5 and FI6 proposed counting from b, and it was set aside until b was honest. New here: the push equals what she takes him to hold; the constant that training cancels and she cannot; the bound ρ < l; the formula with the day given; the veil. FF5 measured from what was *expected*. That would also remove a lasting sadness, and is not taken.

**Close relatives, plainly**
- Separating a change within a person from a difference between persons by measuring from each person's own level is standard statistics (Mundlak; Hamaker and Muthén). (a) in §3.3 is that known result. The choice of b instead of the average is the difference.
- Norm-referenced models of face perception code an expression as the difference from a neutral face, also from the neutral face of a new person. So §1's term is known in perception. There the neutral face is given; here it is inferred beside the mood.
- Neutral faces that resemble an expression do shape first impressions (Said, Sebe and Todorov; Zebrowitz and others). That speaks for a push at first sight, which this form has. Whether it wears off with acquaintance I did not find.
- The veil is a two-state chain seen through a second one, as in models of channels and of animals that are present but not detected (from memory).

## 7. Verdict

**Changes the operation:** ξ_b in line (1), one term, no learned number. **Explains:** §§3.4 to 3.6. **Corrects:** the late answer costs one quiet channel and not two.

**The main doubt.** The term makes both roads depend on one judgement: his face, or his mood? Where she is wrong about that, he now does not reach her at all. This happens with strangers and with faint long moods, and she has no way to notice. I hold it to be the smaller fault, because the opposite one would strike with everybody, on every day, through every camera. But FI4's cure, the first thing in reserve, gains in weight by this change.

**Open**
1. How far resting faces, as measured, really differ. V_b = 1 is an example.
2. Whether ψ comes to rest where §3.2 needs it. It is given ξ and the shares, but neither l nor b.
3. Whether G gets a half. It competes with poses (CCFK2), and shows only in what it hides.
4. m dims a direction for *all* his halves at once, so a veil over a smile also hides whatever shares that direction.

## Sources and what was read

**In the repository, in full:** the common instructions, the FL brief, problem-core-operation.md, Reports 158 (in part) and 160 to 162, FK1, FK4, FK6, CCFK1 (without parts of its first table), CCFK2, CCFK3. **In part:** brief.md (Goal, Principles, most of the foundations section), FI4 (to §3.3). **Search hits only:** CCFI1 to CCFI3, FI5, FI6, FF5, CCFF2, CCFJ2, CCFH2, seamless-interaction.md. **Not read:** CCFB2 and CCFD2 (known through the others), FK2, FK3, FK5, the other files of this round, everything earlier.

**On the web, search extracts only; no paper or abstract page was opened:** [Hamaker and Muthén on centering](https://www.statmodel.com/download/HamakerMuthenFixedVSRandom.pdf) (also for Mundlak); [norm-referenced encoding of expressions](https://arxiv.org/abs/2304.02309); [Said, Sebe and Todorov 2009](https://pubmed.ncbi.nlm.nih.gov/19348537/); [Zebrowitz and others 2010](https://cenl.ucsd.edu/pubs/zebrowitz-et-al-facial-resemblance+JPSP+2010.pdf). One search for smiles answered only after one's own turn found no study of it. Four searches in all, so "new" is weak.

**Rough:** §3.3 (a) and §3.5 are for small effects. §3.2's odds count one direction and a settled face. §3.6 treats the end of a sign as seen at once and leaves out leaks of the ties, except where named. The rate of about one independent look a second is taken over.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
