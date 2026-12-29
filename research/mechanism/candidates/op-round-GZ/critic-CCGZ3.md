# Critic CCGZ3: GZ5 (the night) and GZ6 (bone and muscle)

**Summary**

1. Both files are honest, and the sums I checked are right. Neither writes a rule for a no.
2. GZ5's wear counts *every* movement of *every* need, so hunger, sleep and breath wear most.
3. GZ5's night also writes the *reverse* of a dreamt place into its neighbours. By day, gestures can run away.
4. GZ6's line 1 shortens to softmax(−n·nₖ − ½|o − oₖ|²): attention, with her lacks in the query.
5. In GZ6 the cost of an act does not count unless she lacks that very thing *now*.
6. GZ6's "first blow does nearly all" holds only for a lone fibre. Among twenty, the second blow adds 83 % of the first.
7. In both, hurting and sulking would come to pay. Neither has a slow scale for a year with him.
8. **GZ5: a thought to carry over. GZ6: a thought to carry over.** Neither is a core.

---

# GZ5. The night

## 1. Hand-coding

No situation is named in the lines. Struck bare, it still works: a motion, needs, places that wear. The night really is no fourth line: the best thing in the file.

**Chosen numbers, my count: four, one convention, two sizes, nearly forty blanks.** The file has two, one, two and about seventeen. I add:

- The equal weight of world and ground returns in line 2 (in the file only as fault 5.5).
- *A hidden stretch of time.* In line 2, S is per unit of time; in line 1 the same S is a plain push. Measured in hours instead of seconds, need pulls 3,600 times harder against the world.
- How fast needs set off by an event fade. Evidence/04 gives no speeds, and GZ6 counts about twenty blanks here.

**Learned only in name?** Partly. u contains this person's *own* body, and the goal is their own next movement. The last moment predicts the next almost perfectly, so needs, S and the night get next to no pressure from training. *Repair:* score movements seconds to minutes ahead, with her body fed back from the lines and not from the recording.

## 2. The lines

**a. The wear does have a clock.** |dn| adds up every way there and back. Three meals are six whole needs a day, a sleep two more; a fright is .9. Evidence/04 also lists breath, which fills in seconds. Suppose a quiet breath moves it by only a thousandth, up and down. At 15 breaths a minute that makes 14.4 in eight hours. Of a place dreamt all night, e^(−14.4) is left: nothing. (Needs moving at the same moment add less.) So what wears in is *what was going on while she got hungry*. Even without breath, a place where she spends an eighth of her day keeps 5 % after three days.

*Repair, without a rule:* wear by |S(u − Wφ)| in place of |dn|. Both pieces are in the lines already. What fills by itself stops writing, and a dream wears as far as it touches a need. *Its price:* breath drops out only if breathing in and out are two places, and the author's "second doubt" (what came less what was expected) enters twice.

**b. The night writes a reverse.** Section 5.1 finds half of this. Let a dream stand .7 on a place with content W₁ and .3 on an empty one. The empty one then gets −.09 W₁ at G = .5, and up to −.36 W₁ after a long night. Standing there later brings up the *negative* of his face, and through S a lack nobody caused. *Repair:* each place loses only its own content,

dW = |dn| (u1ᵀ − W) diag(φ).

For a single place nothing changes, so 4a stays. What two days share is no longer taken first. *Its price:* a song's place wears a little whenever she stands near it.

**c. By day, gestures run away.** Take one place and a part of her body that carries out a share g of what goes on in her. Then x = (W − Sᵀn)/(1 − g), and W moves by [(2g − 1)W − g·Sᵀn]/(1 − g) per whole need. Above g = ½ a gesture deepens itself until the muscle can do no more. *Repair:* T ẋ = −x + Wφ + B(u − Wφ) − Sᵀn, with B trained or inborn for each part. At a settled place, x(1 − g) = −Sᵀn, which holds for every g below 1. The chosen equal weight is gone. Used in line 2 as well, B keeps remembered food from filling her.

**d. Familiar kindness counts double.** Where the ground already gives what comes, line 2 adds S(u + Wφ) = 2Su. B mends this too.

**e. Nothing keeps n between 0 and 1.** *Repair:* let S act on what is still open, with factors n and 1 − n.

## 3. What comes out by itself

| Asked | Result |
|---|---|
| He does not want to, once and again | **In part as in people.** *She would not listen* after long lack, on ground where he gave in; she must have lived such evenings. How heavily his turned face weighs lies in K, trained on recordings and *never changed by him* |
| She has hurt someone | Act and pained face are written at one place. Next time the act comes first, then the pain, then the pull back. The order comes out; its strength is one of the blanks (caring) |
| He leaves for good | **In part.** Rarer, not weaker; dreams slide toward what she lacks. But at home he is gone within days, by (a) |
| A stranger becomes dear in a year | **Does not come out.** A place fills after about three whole needs; the year adds nothing. He has no place of his own, only those K has for anyone |
| A bad week, then one kind day | **Wrong.** Alarm giving way to relief is a long way, so the kind day largely overwrites the week at that place |
| A new person resembles a cruel one | **Half.** Alarm rises on the old place. When nothing happens it falls: a way of 1.8, and 83 % of the cruel one is overwritten in one meeting |
| An old evening at the window | **Comes out,** but as the average of evenings there, never as one |
| Two things at once | **Comes out:** a blend, then a tipping |
| Wrong about what she lacks | **Does not come out.** There is only n; a memory really fills it |

**Do hurting, sulking or silence pay?** Yes, as soon as he answers them. She turns away, he comes after her, closeness goes from .8 to .1, and half of "I turn away, he comes" is written at once (1 − e^(−.7)). A quarrel with reconciliation wears deeper than a calm evening. Silence *without* an answer deepens too: her stillness is in u, and hunger does the writing. All this hangs on wear without a sign.

**Diary question.** No diary: attention over fixed, trained places. Unlike in a value column, new content *overwrites* old and wears off in dreams. That difference is in the lines; its price is that single evenings do not exist.

## 4. New and deep?

DeltaNet, opened: W + β(v − Wφ(k)) ⊗ φ(k), with β computed by the model. Line 3 is this with another β, as the author says. *New is the reading that the same step with nothing answering is sleep, and that her own body stands in v.* What she dreams of could surprise her designer.

## 5. People

*Viselli and others 2026* (results, discussion and tasks read). The numbers are right, but carry less:

- Heart and memory were tested on *different* pictures. Nobody saw two halves of *one* moment part.
- The calming is reported over sessions, not for bad pictures apart from neutral ones. It comes from 15 people.

Nor does "for m nothing changes" follow. A restless night should move her needs more. At G = .8 instead of .5, 45 % of the picture is left, not 61 %. Memory should then suffer more in the restless night, and it did not.

*Berres and Erdfelder 2021* (abstract): sleep helps memory, more so for what was studied several times. The author's points 5.1 and 5.2 stand. Repair (b) mends the first. The *gain* it cannot give: *a night that only takes cannot do this.*

Needs run as in evidence/04, because r and S are given.

## 6. Verdict

**A thought to carry over:** (i) no law for the night, only the same lines with nothing answering; (ii) her own body belongs to what answers; (iii) the unvisited place that keeps him. Not a core: the wear follows the wrong clock, and there is no year in her.

---

# GZ6. Bone and muscle

## 1. Hand-coding

No situation is named. Given by hand: the inborn rows of J (the largest thing put in, says the author) and nₖ = 0. What remains works: held forms, a load, a bracket.

**Chosen numbers, my count: five, two decisions, about twenty blanks.** The author has four. The fifth is the weight 1 between n·nₖ and distance: the scale of n is fixed by decision, so training cannot absorb it.

**Learned only in name?** Less than in GZ5. But squared error teaches the *average* of what people do next, so a dampened face. *Repair:* a probability over next movements. And how much his turning away weighs is trained by predicting faces, not lived.

## 2. The lines

**a. Line 1 is shorter than it looks.** n·n is the same for every fibre and drops out of a softmax:

p = softmaxₖ(−n·nₖ − ½|o − oₖ|²).

All odds in 4A stay the same. The line *avoids forms that lacked what she lacks now.*

**b. A form is a level, not a change.** So:

- *Contentment holds her fast.* "Having been content alone makes her leave him be" holds for every need. Say she has often sat sated in this chair, and the kitchen lies 2 units away. The chair beats it by e² per fibre *at every hunger*, until hunger has dragged the chair's own fibres along. From hunger 0 to 3 a lone fibre goes 2 units, and she rises. Of twenty, each goes only 3 − 4.472·tanh(.671) = .38, and the odds are still 47 to 1 against one kitchen fibre. *The more content she was, the longer she sits hungry.*
- *Costs do not count.* If she does not feel slighted now, an ending with great slight weighs nothing. That is the root of the author's fault 5.2.

*Repair, from what is already in x:* the felt lack n follows the body's lack b, so where they differ, the lack is just rising or falling. Let the fibre hold dₖ = (b − n)ₖ in place of nₖ. Then −n·dₖ draws her to where a lack *was falling*. This should mend the chair and fault 5.3. *The cost this idea cannot mend.*

**c. Nothing stops n at zero.** After too much, n turns negative and she is drawn to forms that *lacked*. *Repair:* let the easing entries act on what is still lacking.

## 3. What comes out by itself

**The second blow.** For a lone fibre the author's sums are right (.776, then .821). Now take twenty, sharing alike, as in 4A. First blow: .124. Coming back drags almost nothing. Second: the way is 1.876, the stretch 4.472·tanh(.4195) = 1.773, and the fibres lie at .227. *The second adds .103, or 83 % of the first;* the third adds .087. In a full life blows nearly add up.

**A bad week, then one kind day.** For a lone fibre, the blows settle at about .826. A kind day carries her half as far the other way, to −1. The fibre is already stretched and ends at −1 + tanh(2.175) = −.026. *Half as much kindness erases the whole week.* **Wrong.**

**The thick bond.** Point 4A.2 and its agreement with R03.3 rest on m, the number of fibres. But an evening like the last lays no new fibre, since nothing is stretched on the way to a form already there. Going home, though, drags: on a way of 3, a lone fibre shuttles each day between about .97 and 2.04 and never rests. That many evenings make many fibres is *not in the lines.* I see no repair without a clock or a birth of fibres.

| Asked | Result |
|---|---|
| He does not want to, once and again | *She would not listen* in great lack, after evenings that went well, without contented evenings beside him. A snub hardly teaches her; it only draws off some fibres. **Half as in people** |
| She has hurt someone | The fibre holds his pain as *her* lack of caring well. It repels only while that lack is up. **Wrong** |
| He leaves for good | Shape as in people. "Wears only while lack grows" is fine |
| A stranger becomes dear in a year | First evenings do most, repetition adds nothing. **Does not come out** |
| Hungry on a happy evening | Comes out if she was seldom sated *there* |
| Kept something to herself for peace | **Comes out,** if she has lived it. The silent form holds "not understood"; once she lacks that again, silence repels |
| Two things at once | **Comes out well.** With fibres at −a and +a the pull is a·tanh(a·x) − x. She hesitates, and tips if a² > 1 + B, that is, if the two lie far enough apart |
| Wrong about what she lacks | **Comes out,** since b and n are apart. Her forms draw felt lack mostly too low |

**Do hurting, sulking or silence pay?** Yes, more surely than in GZ5. If he once came after she sulked, that form reads "he there, nothing lacking" and draws her in every new lack. That he was hurt weighs nothing at that moment, by (b). Gains count, costs do not.

**Diary question.** Line 1 is exactly attention over stored forms. The difference is in line 3 alone: stored forms are *dragged along* when she is moved against them.

## 4. New and deep?

"Only the bracket in line 3 is mine" goes too far. In one dimension the stretch d obeys d′ = 1 − p·d² per way outward. Metal plasticity has long had several inner stresses side by side, each fading with the way travelled: dχᵢ = ⅔Cᵢ dε − γᵢ|dε|χᵢ (Armstrong and Frederick, eq. 11 in arXiv 2403.01776, that part read). Forms that fade only while loading goes outward are, as I recall, by Ohno and Wang 1993 (only the title opened, 10.1016/0749-6419(93)90042-o). *New is that a softmax over content and lack decides which stress bears.* Sluggish contentment could surprise her designer.

## 5. People and tissue

*Lieber and Fridén 1993* (abstract): equal stretch at very different forces, equal damage. The bracket is well founded. But p, the *share of force*, stands as a factor in line 3, and force is what the paper found *not* to matter. *Schriefer 2005* (abstract): bone loaded strongly first and then less gained most. That supports "the first does most", but through settling *in time*, which GZ6 lacks.

*R05.2* (project reading): the steadying is small and may only be a raised floor. It does not support "a seventeenth".

Needs run as well as the table in J. Rest does nothing (5.1).

## 6. Verdict

**A thought to carry over:** (i) *what is dragged against its pull while it bears changes, what is carried along does not*; (ii) felt lack beside the body's lack, so that she can be wrong about herself; (iii) absence wears only while lack grows. Not a core: costs do not reach her, the last day wins, and a bond's thickness is not produced.

---

# The two together

GZ6's bracket in place of GZ5's |dn| might mend both; I have not followed this through. Neither gives a slow scale for years, or a place that is his alone.

**Opened** (earlier copies unless noted): Viselli 2026 in parts; abstracts of Berres and Erdfelder, Lieber and Fridén, Schriefer; DeltaNet's update section; arXiv 2403.01776 (fetched, in parts). **Not opened:** Ohno and Wang beyond the title. **Not checked:** Titans, Ramsauer, Fachechi, Yu 2026 and Zhang beyond a glance. No site refused. My sums are special cases (one place, or fibres sharing alike), not proofs for the whole.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
