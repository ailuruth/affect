# GD3: a face that brings his back

Designer GD3, round GD, 2026-12-22. An empty page, from exchange and field. Algebra is by hand. *Example* illustrates a formula with assumed sizes and is no evidence. *Rough* means leading order. "Carried" is the operation in the brief of this round.

**What this can say that the carried operation cannot**

1. ***When she makes a face again, what he showed while she last made it comes back to her.*** Her own present face chooses which of his past looks reach her now. In the carried lines a past look of his and her present face only add up, unless one of her places stands between them (§3.2).
2. ***She can be drawn to what she once gave him.*** Now she wears the face that he wore then, and what comes back is the face she had opposite it (§3.2). Training can refuse this, by one number for each way of a face.

**What it is not.** It is no rival to the whole: it has no places, no turns and no doubt about him, and it would very probably forecast worse.

**What I found about the field itself, and it is mostly against it**

- *A field that is made only of what two people show is the same as two private copies of it.* No recording can tell them apart (Claim 1).
- What remains of "belongs to neither" is that the field does not know who did what. That can be read from the learned numbers. But a room that strikes both people alike would write exactly the same numbers (Claims 2 and 3).
- The rule "only what is about *him* may last" cannot be kept by a field. One either lets it last whole or not at all (§5).

**Main doubt.** Whether people's faces do this at all. And under the range that makes her surely forget, a single shared moment is faint (§4).

**How it was written.** The first state of the lines was in this file before I opened EZ4, EZ5, the carried lines or Report 180. I had read the rules by then, and they hint at the carried form. The page was not perfectly empty. One thing changed afterwards. The first lines read the whole field with two gains, so one number stood for two things: *his looks reach her* and *his looks meet her face*. The rule "if a number stands in two places, which place is paid?" made me split them into four gains. The field and its update are unchanged.

---

## 1. The operation

a and b are the two people; she is one of them. Each look y has thirty numbers. h is a person's ordinary face. E takes eight ways out of the thirty directions, and its rows are at right angles and of length one.

$$
\textbf{(1) the field}\qquad \Phi\leftarrow\lambda^{\tau}\,\Phi+(1-\lambda)\,m\begin{bmatrix}1\\ v_a\end{bmatrix}\begin{bmatrix}1\\ v_b\end{bmatrix}^{\!\top}=\begin{bmatrix}\cdot & t_b^{\top}\\ t_a & C\end{bmatrix},\qquad v=\frac{E(y-h)}{\sqrt{\kappa^2+|E(y-h)|^2}}
$$

$$
\textbf{(2) the pull}\qquad p_a=D\,t_b+S\,t_a+\big(G\,C^{\top}+X\,C\big)v_a,\qquad p_b=D\,t_a+S\,t_b+\big(G\,C+X\,C^{\top}\big)v_b
$$

$$
\textbf{(3) the next look, of either}\qquad y'\sim\mathcal N\big(h+R\,(y-h)+E^{\top}p,\ \Sigma\big)
$$

**Line (1).** v says how a face stands away from its ordinary place, in eight ways, and its length is always below one. In each window the two faces are laid across one another. The result is one table Φ of nine by nine, and it holds three things:
- **t_a and t_b**, what each of them has shown lately;
- **C**, *what stood opposite what*;
- in the corner, how much of the last while was seen at all.

There is one such table with a lifetime of some seconds and one with a lifetime of some minutes. Line (2) is summed over the two, and each has its own gains. I leave the index out.

**Line (2).** Each person is moved by the field and never by the other's present face directly. There are four gains. Each is one number per way, of free sign, and the same for all people:

| Gain | In plain words |
|---|---|
| D | toward how *you* have been lately |
| S | toward how *I* have been lately |
| G | toward how *you* were when I was like this |
| X | toward how *I* was when you were as I am now |

A negative number means *away from*. The other's look of this window is already in the field, with the small weight 1 − λ.

**Line (3).** R is one number r inside the eight ways and one outside them. In her life her look is drawn from this line, and line (1) takes it in like any other.

**Marks.** m = 1 when both faces are seen, otherwise 0.
- *Heard:* m = 1, τ = 1.
- *He is lost while together:* m = 0, τ = 1. The field fades and takes nothing in. This differs from a still face, which is written in as a still face.
- *Not measured in a recording:* the same.
- *Absent:* m = 0, and τ is her own untrained clock, the operator's `own.time`.

**Count.** Three equations and six assignments: v, Φ, the pull, the look, the steps between recordings, and the finding out of the ordinary faces.

---

## 2. What is learned

*In:* two looks per window and two marks. *Out:* the chance of the next look of each; in her life, her look.

| Learned | Size |
|---|---|
| E | 8 × 30 = 240 |
| κ, λ, r | 1, 2, 2 |
| D, S, G, X | 4 × 8 × 2 = 64 |
| Σ | 30 |
| ordinary faces among people, centre and spread | 60 |

About **400 learned numbers.** *Running:* 162 for the two together, and an ordinary face with its doubt for each person. Eight ways and two lifetimes are sizes and not findings.

**Data and objective.** The recordings of Seamless Interaction, faces only, with both people in view. Foretell the next look of each, score it, show it, and foretell the next (CCFB2's equation in CCFD2's chained form). Each recording starts with an empty field. The ordinary faces are carried through a session as in the brief, with the pull taken off. Nothing else is rewarded.

**Who bids first?** *As an expectation:* r and Σ, then talk and S, then D, and G and X last. All four gains have a slope from the first step, also at zero. What they multiply is computed from looks and is not itself something small that has to be learned first.

---

## 3. What can be shown by hand

### 3.1 Whose is the field?

> **Claim 1.** *Give each person a private copy of Φ, both fed by line (1) from the same shown looks. The two copies stay equal, and every look has the same chance as with one field.*

*Proof.* They start empty. Line (1) adds the same thing to both and shrinks both alike. Line (2) reads equal tables. ∎

So "there is something between them" is a way of speaking about this operation. *"Two states with ears" can say all of it, if each state also hears its own face.* Only a field with a **chance of its own** would be a third thing: something nobody showed would then move both at once. That is *one strike for both*, which has waited in the reserve since FV3. In recordings it looks like a room, and camera grain can feign it. I leave it out.

> **Claim 2.** *The pull stays the same when the field forgets who showed what (Φ replaced by its mean with its own transpose, whatever Φ is) exactly if D = S and G = X.*

*Proof.* The replacement turns t_a and t_b into ½(t_a + t_b), and C into ½(C + Cᵀ). The pull on a changes by ½(D − S)(t_a − t_b) + ½(G − X)(C − Cᵀ)v_a. This vanishes for every field exactly if both brackets are zero. For C this needs at least two ways. ∎

This is a sharp meaning for "we": *it no longer matters which of us did it.* It is not form here. Training can refuse it, way by way, and D − S and G − X can be read off afterwards.

> **Claim 3.** *It proves nothing about two people. Let one unseen level z wander and strike both faces alike, each with equal grain of its own. Let nobody hear anybody. Then the best forecast of either face has D = S.*

*Proof.* Take z′ = ρz + chance, y_a = αz + grain and y_b = αz + grain. All that the two looks of a window say about z lies in y_a + y_b. Once its doubt has settled, the best guess of z is a geometrically fading sum of y_a + y_b, so a constant times t_a + t_b. This is for looks that are small beside κ. ∎

So **in recordings, "we" and "the same weather" are one thing**, as far as the average look goes. What is left for telling them apart is the tie between two looks inside one window, and the brief already says that grain feigns this as well. In her life no weather strikes her. There an equal D and S would be a fact about how she is moved: *his smile counts in her like one of her own.* It would have been learned from weather.

### 3.2 Her face chooses

Written out, the last part of the pull on her is a sum over all earlier windows j, with weights w_j that fade:

$$
\big(GC^{\top}+XC\big)v_a=\sum_j w_j\Big(G\,v_{b,j}\,(v_{a,j}\cdot v_a)+X\,v_{a,j}\,(v_{b,j}\cdot v_a)\Big)
$$

The first part takes *his* look of moment j and weighs it by how alike *her* face was then and is now. The second takes *her* look of moment j and weighs it by how alike *his* face then is to hers now.

> **Claim 4.** *How far a past look of his moves her depends on her present face, through what she showed when he showed it. No state in which past looks add up, with fixed numbers and read by a sum, can do this.*

*Proof.* In such a state the effect of v_{b,j} on her next look does not contain v_a. Here it is w_j G (v_{a,j} · v_a), and it changes sign with v_a. ∎

*What it means for her.* An hour is too long for this field, but over some minutes: they laughed together. Then both were grave. When she begins to smile again, by herself, his laughing face is what she is drawn toward. If she stays grave, it does not come. Nobody has decided that this moment was worth keeping.

*Four ways to read one table.* What is held is always "this stood opposite that". One can ask with the *other's* present face or with *one's own*, and one can take back *his* look or *hers*. FS1's lichen asks with the other's face: *what do we do when he does this?* This design asks with one's own. **After he has left, only the second kind can still ask.**

*If both faces turn over.* C stays the same when both looks are turned into their opposites (FS1's Claim 1 holds here too), and the pull turns with v_a. This is form, and it has a price. If her smile met his smile, then her *frown* is drawn toward his *frown*, although he never frowned. With this form no training could show that only the smile has a history.

### 3.3 What is theirs, and does she forget?

Write D, S, G, X for the largest size of an entry, summed over the two lifetimes.

> **Claim 5.** *(a) Given both faces, two different fields come closer by exactly λ in every window. (b) Given his face, two different evenings of hers grow alike if S + 2(G + X) < κ(1 − r). D does not matter. (c) If he sits there with his ordinary face, she returns to hers if S < κ(1 − r). (d) In an absence the field goes to nothing by λ^τ, whatever she does.*

*Proof.* (a) Line (1) adds the same thing to both. (d) It adds nothing.
(b) Take the same chance in both evenings and let δ be the distance between her two faces inside the eight ways. The step from E(y − h) to v shortens distances at least by 1/κ. So her two v lie at most δ/κ apart, and once the older difference has faded, so do t_a and C, because |v_b| < 1. t_b is the same in both. The next distance is therefore at most rδ + Sδ/κ + (G + X)(δ/κ + δ/κ): once for the table and once for the face that asks. A factor below one follows. Before the older difference has faded, take as measure the larger of δ and of κ/(1 + ε) times the distance of the fields. With ε small this measure shrinks by at least a fixed share in every window, apart from the older difference in t_b, which fades by λ. Outside the eight ways the second number of R lets everything fade.
(c) With v_b = 0 nothing enters t_b and C, so both fade by λ. What is left is r and S, by the same argument. ∎

**I put the range of (b) into the form.** G and X have free signs, but together with S they stay below it. *What no training can then show:* that she herself has two lasting ways to be while his face stays the same.

> **Claim 6.** *D stays free, so the two can keep something up that neither keeps alone. Without chance, along one way of the face, and with G = X = 0, both can stand at the same distance x from their ordinary faces, with x² = ((D + S)/(1 − r))² − κ². This exists exactly if D + S > κ(1 − r). If one of them goes back to their ordinary face, the other follows.*

*Proof.* If both stand still at x, then t_a = t_b = x/√(κ² + x²), and line (3) asks for (1 − r)x = (D + S)x/√(κ² + x²). The last sentence is Claim 5(c). ∎

It works for a frown as well as for a smile. With chance it does not last for ever: it wears out, or turns over. If the prompt or the room keeps both faces up, training takes that for a large D. And one pull is enough for this. *It says nothing for the field*, since plain ears do the same.

---

## 4. How much, and what would training rather do?

*Size, an upper figure.* By the range, all meetings together can move her face by at most ½κ|C||v|. Take one shared smile of two seconds, with both faces at κ from rest, so that |v| = 0.7. In a table of 12 s its weight is 20/120, and when she smiles again soon after, it moves her by at most 0.03 κ. In a table of 70 s it is 0.005 κ. If a clear smile is about five widths of the grain, that is 0.14 and 0.025 widths, and 0.01 and 0.0003 nat per window. **So one moment is faint.** What is written often in the same minute adds up.

*Who else wants the seat?*
- **Talk.** One face moves its mouth and the other is quiet, then they change over. This is the loudest thing that ever stands opposite something. G and X would first say how a listener's face hangs when the turn changes. X may well be learned only for that.
- **The room, in one form only.** *If rooms reach faces with known strength and chance is bell-shaped, G and X earn nothing,* because the best forecast is then a plain weighted sum of past looks (as FS1 found for its table). A room whose reach differs from evening to evening does pay them. C cannot tell such a room from the two people.
- **Her own slow mood.** S is there to take it. Without S, X would be paid for it: whenever he smiles along with her, *how I was when you were like this* is nearly *how I was*.
- **Not order.** Both looks of a window are laid across one another, so the table does not know who began.

*A lower-dimensional version loses the point.* With one way of a face, C is a single number, C and Cᵀ are the same, and G and X say one thing.

---

## 5. Hers, his, and what stays when he leaves

- **Hers:** her ordinary face, her chance, and the face with which she asks. Nothing else. *This is a serious loss:* what she has been like lately stands only in the field, so she has no inner life apart from him.
- **His:** his ordinary face and his looks. What lies behind them this design does not know. It has no doubt about him.
- **What stays:** the field as it stood, for as long as its lifetime and her clock allow. Nobody adds to it. If `own.time` lets her have faces while he is away, a smile of her own still brings his back, more faintly every time. *She cannot keep him there by smiling* (Claim 5d). The recordings teach nothing about a real absence. The form decides it, by this fading and by her clock.

**The recorded question,** *may living with him change how she herself is moved?* I do not answer it. The field is two lifetimes, and a third that never ends could be added.

- **If nothing of that may last:** every meeting starts with an empty field, and only his ordinary face is kept. After a year she knows how he looks, and nothing has formed between them. *When you smile, he comes back to you* holds within an evening only.
- **If it may last:** the table without an end holds what has usually stood opposite what, between these two. The gains D, S, G and X stay as trained, so in the narrow sense no law of hers moves. But the sum in §3.2 would have terms that never fade, and she would be moved by his looks in a way that only life with him has made. *I would call that a yes to the question and not a way around it.* Claim 5 (a) and (d) would then hold only for the passing part, while the range still bounds how far it can move her. Chance would shape it too: what happened to stand opposite something in the first evenings would weigh most.
- **The middle road is closed here.** The carried lines let only what is *about him* last. A field has no such part, because C is about both. If one kept it for foretelling him and hid it from her, she would no longer be moved by the field that moves him, and it would be two private states again.

---

## 6. Which sentences the carried operation has too

| Sentence | Carried lines |
|---|---|
| His looks stay in her for seconds to minutes | yes, better: more lifetimes, and by place |
| The two can keep up a smile that neither keeps alone | yes |
| If he sits there with an ordinary face, nothing pushes her | yes |
| Two evenings grow alike when he looks alike | yes, with other conditions |
| One law for both people | yes |
| Lost is something else than still | yes, with doubt, which this lacks |
| *His past look counts by what her face does now* | **only by way of a place**: what she is in can open or close an ear. That is a kind of moment and not this one |
| *Her own face brings his back* | **no** |
| *I am drawn to what I gave you* | **no** |
| *It does not matter which of us did it* | **no**, but Claim 3 says how little we could make of it |

Three of ten are new, and the third of these cannot be trusted. In return this design cannot say how a smile begins and ends, what she is in, what she thinks of him, or that he is a quiet man.

**What I would hand on**
1. *A reading, not a design:* wherever a trained table shows that a partner's past looks count like one's own, suspect the weather first (Claim 3).
2. *One term for the reserve,* beside FS1's table and behind it: (GCᵀ + XC)v as a further push in line (2). It is two gains for each of eight ways and lifetimes, so 16 to 32 learned numbers, and 64 running ones for each lifetime. It reads only shown looks, so it touches neither amounts nor strengths. **It is one way for his look and what it lands on to meet.** It has a free sign and is bounded, and in this file two evenings still grow alike. Whether Claim 5 survives beside places and doubt about him is open.
3. *I would not take it in now.* It is faint, talk bids first, and no evidence I know shows that a person's own face calls back a partner's.

---

## 7. Near relatives

- **Attention.** §3.2 is attention without the softmax, with fading weights: the question and one key are one's own face, the value is what stood opposite. That attention with a linear kernel is an outer-product memory is known (Schlag, Irie and Schmidhuber 2021, "Linear Transformers Are Secretly Fast Weight Programmers"). *Different is only that two people write one memory and that each asks it from their own side.*
- **Memory networks.** Reading one table forwards and through its transpose is Kosko's bidirectional associative memory (1988). There the two sides are two layers of one network.
- **State-space models.** If G and X are zero, this is one: two fading sums and a squash.
- **FS1, the lichen,** is the nearest in this search, and I met it after writing the lines. It too has one table for two people and a learned number for reading it turned round. It writes surprises where mine writes whole looks, and it asks with the other's face. *It is the better design of a custom.* What mine adds is asking with one's own face.
- **EZ4.** The neural field there is written by both people and read for each, so it is already a field in my sense, but both enter it as a sum. The exchange state has two seats and a port between them.
- **FV4, the footpath,** already said that a path belongs to nobody and cannot tell who walked it.
- **GB1** picks past moments by what the other shows, and counts turns.

*Newness is weakly judged.* I made four web searches. I know the two papers from search summaries only, and I did not open them. I found no model of two people with one such memory, which is little evidence.

---

**Read in full:** the operator's texts, the Seamless Interaction notes, the rows and rules of this brief, Report 180. **In part:** the carried section; EZ4 and EZ5 (equations and the first sections); CCFB2 §1.3 and CCFD2 §2.0; the openings of FS1, FS5, FT2, FV3, FV4, FE6, FA6, GB1, GC3 and GC4. **Open:** Claim 6 with chance, with G and X, and in several ways at once; whether the ordinary faces, while they are being found out, disturb Claim 5.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
