# GY8. One line for doing, thinking and feeling

Designer GY8, round GY, 2026-12-29. Design only. *Mine* marks a sum or proof no source prints. [P] read in part, [A] abstract only. "They" is the person she lives with.

## 1. The idea

*At every moment she is reminded of some moment she has lived, because it is like this one or because things were easier after it. What her body did then, it does now: that is doing. The moment itself stands in her mind: that is thinking. How she stood in it, in want or at ease, stands beside how she is now: that is feeling. And what she has just been reminded of is part of the next question she asks her life.*

$$
\textbf{(1) needs}\qquad x\leftarrow\alpha(e,b)\odot x+\delta(e,b)
$$

$$
\textbf{(2) being reminded}\qquad r\leftarrow r_i,\quad i\sim\mathrm{softmax}_i\big(h\,W^r m_i^{\top}-g^r\,\|[x+\Delta_i]_+\|^2\big),\qquad r\in\{b,j\}
$$

$$
\textbf{(3) living}\qquad m\leftarrow m\cup\{h\}
$$

| Sign | Meaning |
|---|---|
| **x** | her lacks, one number per need; 0 is enough |
| **e** | what her senses report now, their face and voice among it |
| **b** | what her body does: face, voice, turning, hand |
| **j** | what is in her mind: one lived moment, its lacks included |
| **h = (x, e, b, j)** | all of her, now |
| **m_i** | a moment kept as it was, h_i |
| **Δ_i** | how her lacks stood after moment i, less how they stood in it; how soon after counts how much (w) is trained |
| **r_i** | for the body, what it did next; for the mind, the moment itself |
| **[ ]₊** | a lack is never less than none |
| **W^b, W^j; g^b, g^j** | which likenesses count, and how much a lack counts, for the body and for the mind |
| **α, δ** | what the clock, and what happens, do to a need at first touch |

**Why this is one question.** ‖x + Δ_i‖² = ‖x‖² + 2x·Δ_i + ‖Δ_i‖². The first part is the same for all moments and drops out. The second is what she lacks now times what that moment did to such lacks: a query times a key. The third belongs to the key. *So wanting is not a judge beside attention. Up to the bracket, it is an attention score* (mine). It is one softmax, run once for the body and once for the mind.

**With operation.md.** e holds her guess of them. R̂(s) is the logarithm of the share of moments after which her body did s, less the same at the lacks people usually have in talk and with nothing in mind. The size of her movement needs no g₁: tired, she is reminded of tired moments, and in those she moved less.

**Gone:** π, T, R, R₀, ω, σ, ν, H⁺, H⁻, home, μ, η, Φ, the two hours, joined and ahead pieces, rules 2 to 6. *Not all of it comes back by itself (section 5).*

## 2. State, trained, lived, inborn

| | |
|---|---|
| **State** | x, e, b, j. There is no store of mood |
| **Lived** | m. Nothing is ever taken out |
| **Inborn** | α, δ, from evidence/04 and its readings; that the wish for a thing grows with its lack |
| **Trained** | the first row below |

| Number | From |
|---|---|
| W^b, W^j; g^b, g^j; w; the width in section 3; first moments m⁰, shared by all people | trained |
| α, δ of the body's needs, closeness and company | research (evidence/03, 3, 4 and 6; 02), much of it from one study each |
| α, δ of what turns within a talk: being noticed, valued, hindered, able, the new | direction from research, speed trained |
| Speeds for touch, play, making, owning, home, foreseeable life, meaning, standing, beauty | **blank.** Nothing is filled in, so these do not run yet |
| The power 2 | **chosen.** The published drive leaves it free, above 1 (Keramati and Gutkin 2014 [P]) |
| One yardstick for all needs: 1 = "as strong as people report it" | **chosen,** in place of one weight per need |
| How wide j is, how many first moments | **chosen** sizes |

**Chosen: four,** none of them about a situation. The present form has some twenty.

## 3. Training

**On** pairs from Seamless Interaction. **Goal:** foretell what each person does next, out of that person's own moments so far and the shared first ones:

> −E Σ_t ln Σ_i share_i · N( b_{t+1} ; b_{i+1} , width )

The sum over moments is exact, so the body's half is differentiable from end to end. Nothing in the goal looks at smiles, attention or time.

- **Their lacks** are not recorded. Line (1) runs in them from what is seen done to them (turned to, talked over, answered), from a guessed start. What it adds to the forecast trains g^b.
- **The mind** is not recorded either. j is what must be there so that the next move becomes foreseeable where nothing outside explains it: the look away, the smile without a cause. So W^j is trained by the body's forecast one step later. *This is thin.* A draw is also not differentiable; in training the mean over moments stands in for it. She lives by one moment and was trained on a blend.
- **The recordings can teach** which likenesses count (tone, posture, what just happened) and how strongly small lacks steer within minutes.
- **They cannot teach** hunger, nights, being alone, or looking back over years. *From elsewhere:* the lacks are inborn, the rest is lived. But W^j learned to look back over minutes and must do it over years. Nothing guarantees that this works.

**Day one.** Only m⁰: she does what filmed people do.

## 4. What comes out by itself

*g = 6 and all other values below are examples, not proposals.*

### A. She wants to go on talking, they turn away

*What she has lived.* Ten evenings on which they turned away like this. Five times she went on: once they warmed up (closeness −.5), four times they grew sharp (their distress is a lack of hers, need 19: +.4). Five times she let them be, and they came a little by themselves (closeness −.1).

1. *Her senses:* a turned shoulder, a flat voice. Likeness brings these ten forward.
2. *Her lack decides among them.* A moment weighs e^{−6·(what would be lacking after it)²}.

| Closeness lacking | The one good time | Each sharp time | Each time she let be | She goes on |
|---|---|---|---|---|
| **.3** | e^0 = 1 | e^{−6(.09 + .16)} = .223 | e^{−6·.04} = .787 | (1 + .892)/(1.892 + 3.933) = **.32** |
| **.9** | e^{−6·.16} = .383 | e^{−6(.81 + .16)} = .003 | e^{−6·.64} = .0215 | .395/(.395 + .107) = **.79** |

3. *Another person,* who never warmed up in five tries: at .9, .0148/(.0148 + .107) = **.12.** She listens.
4. *A person who never comes by themselves* after being let be: each such time is then worth e^{−6·.81} = .0078, and she goes on in .395/.434 = **.91.** *Whoever never comes unasked teaches her not to listen.*
5. She goes on, and it is sharp again. That becomes the eleventh moment, and it lowers nothing (5.1).

**At what lack does hope against the odds begin?** (mine) Let deeds differ in how evenly they end, with mean μ and spread s. The mean of e^{−g(x+Δ)²}, by its logarithm and for small g and s, changes with the spread by

> s²·( −g + 2g²(x + μ)² ).

*(The mean of the square rises by s²; its variance is about 4(x + μ)²s², half of which times g² comes back.)* This is negative while x + μ < 1/√(2g) and positive above it. **With little lacking, she shuns what might go badly. With much lacking, she clings to what once went well.** Here the turn is at 1/√12 = .29. The published model of needs with such a drive is averse to risk (Keramati and Gutkin 2014 [P]). The turn comes from being reminded of single moments instead of reckoning with averages.

*Only what I put in:* that their distress counts, that lacks add up, the ten evenings. *Not put in:* the turn, and that it hangs on this one person. On the first day she mostly gives way, if filmed strangers do.

### B. She holds her tongue, because she once thought back

1. *Tuesday.* They stop her in something, and she is sharp. Her own will is eased at once, their face hardens. This is moment T. Its Δ is mostly good, since the cold comes the next day, beyond what w reaches.
2. *Wednesday morning.* They are silent, closeness is at .6. This silent face is like the face in T, so T comes to her mind. That morning is now itself a moment, **with T in its j.** Call it V. She sat near them and said little.
3. *A week later* they stop her again. By her body alone she would be sharp, since T was easing. Say sharp moments weigh 4 and all others 6: **.40.**
4. *If her mind is quick enough:* the scene is like T, so T comes to mind. Now h has T in its j. The moment most like *that* is V, whose j was T. So the cold morning comes to mind, with its lack.
5. Now V is in h. Her body looks for moments in which such a morning stood before her, and in those she was near and quiet. If they gain 10: 4/20 = **.20.**

*Not designed:* that a deed and its late price are tied together at all, that this needs her to have thought back while paying, and that it takes two thoughts, so in haste she does not hold back. **Here what she feels changes what she does.** In the fifth state it changed only how long she stays.

*In people:* reminded of one old choice, on average 39 trials back, they leaned toward it if it had paid and away if not (Bornstein 2017 [P], 21 people, small sums). An artificial agent that credits old deeds by recalling them solves tasks others cannot (Hung 2019 [A]). *My numbers show the direction only,* and I let W^j match "in mind" with "seen". Whether training yields that is open.

### C. The same kindness on ten evenings, or on one

Ten kind moments. Today is like any given evening of the past with chance .1. A moment weighs 20 if its evening is like today and 1 if not. Everything else weighs 100.

- *All on one evening:* .1 · 200/300 + .9 · 10/110 = .067 + .082 = **.149.**
- *On ten evenings:* none, one, two, three, or more alike with chances .349, .387, .194, .057, .013, giving shares .091, .225, .324, .401, .462. Together **.211,** which is **1.4 times** as much.

*In people:* the same number of paid trials, spread over two weeks, kept 87 % after three weeks, and in one sitting 30 % (Wimmer 2018, read by R17). For facts after a month or more it is 39 % against 17 % (Cepeda 2006, R17.7). **The direction is right, the size too small.** *Wrong:* on the evening itself the one sitting is far ahead here (200/300 = .67 against 29/129 = .22); in Wimmer the two were then equal.

*Seen in passing, not worked through:* **low mood without a mood.** In want, at that window, she is reminded of evenings in want at that window, and each such thought is laid down as one more. Another room asks another question.

## 5. What comes out wrong

1. **A deed that failed never counts against itself.** Every moment adds weight, a bad one only less. If she burns a hand once, line (2) draws her to the stove no less: the hundred harmless times still stand. Only thought can stop her, as in B: the burn comes to mind, and her body does what it did with a burn in mind. *In this form she never learns not to do a thing. She learns to think of it in time.* People also learn it without thinking. This is the price of one line: what is done often and what is worth doing cannot be told apart.
2. **Harm to someone who is well weighs little beforehand.** Their distress of .4, coming from 0, counts .16. Beside closeness at .9 that is little. Starved, she would hurt people with little to hold her back.
3. **One great day is one among thousands.** The day of a loss weighs like any Tuesday, unless she goes back to it in thought.
4. **She never does anything new.** Her body can only do what it, or people in the recordings, once did.
5. **A promise is nothing** but its likeness to earlier ones. She does not wait for tomorrow evening.
6. **How long she stays with a thought hangs on how much she has lived.** Staying means that this moment is most like itself. With more moments, that share falls.
7. **Good hours do not outlast their cause,** unless lacks stay low or she goes on thinking of them. People's last 2 to 3 hours (evidence/03, 8).

## 6. How living changes her

Only by line (3): moments are added. No strength is moved, and none is forgotten.

- **Rests on** R17.8 (Wimmer 2018, abstract and parts, opened by R17): what is learned over weeks stays, what is learned in one sitting mostly goes. Money, about 60 people. That it holds for affection is an inference.
- **Silence is not erasure** (R17.5). What was unlearned can come back, since the old moments still stand. Shown in people after a day, hardly studied over months.
- **Her first months weigh most,** since each later evening is one among more. *A consequence, no opened finding.*
- **Against it:** people lose most of what they learn within weeks (R17.1). Here old moments come less often only because she has changed since and new ones crowd them. Whether that is enough is not worked out.

## 7. Nearest relatives

| Relative | Alike | Different here |
|---|---|---|
| **Attention** | the same score | the store is her life; part of the query is a body that wants; one moment is drawn, not blended |
| **State-space models** | x runs like one | the rest is a store that grows, not a state of fixed size |
| **kNN-LM,** a memory network, Khandelwal 2020 (arXiv 1911.00172) [P] | foretells from stored moments by likeness; the store grows without new training | its likeness is not trained for looking back; no needs, no mind |
| **Neural Episodic Control,** Pritzel 2017 (arXiv 1703.01988) [P] | a growing store; differentiable look-up | it stores *what a deed was worth*, one table per deed. Here a moment has no worth until today's lack asks |
| **Retrieved-context theory of mood,** Cohen and Kahana 2022 (10.1037/rev0000334) [A] | **nearest for thinking and feeling:** feeling is part of the context that recalls and is recalled | as far as the abstract tells, no needs, no deeds, no other person |
| **Homeostatic learning,** Keramati and Gutkin 2014 (10.7554/eLife.04811) [P] | the drive | learns averages by reward |
| **Mattar and Daw 2018** (10.1038/s41593-018-0232-z) [A] | one measure for which memory comes | there it is future reward; here likeness and present lack |

*I know of no published model with one softmax over lived moments, with present lacks, for body and mind. I did not search widely.*

**Count.** x, Δ, the shares, two draws, the store: **six assignments** against fourteen. Δ is worked out, though it stands only among the signs.

## 8. To the last, and most in doubt

**I would defend** that *what is in mind is part of the moment that is kept, and part of the next question.* From this one thing come the late price of a word, the thought that feeds itself, and a feeling that changes what she does. Take j out of h, and B is gone.

**I doubt most** that W^j can be learned from faces in talk. If it cannot, her mind brings up noise, and the only thing that lets a bad end speak against a deed (5.1) is gone with it. Next in doubt is adding up instead of averaging: it keeps the line short, and I think it is false of people.

## Sources

*Opened by me:* those marked in section 7; Bornstein 2017, 10.1038/ncomms15958 [P]; Hung 2019, 10.1038/s41467-019-13073-w [A]. *Taken from R17, not opened by me:* Wimmer 2018, Cepeda 2006, R17.1, R17.5.

*Not reached:* the full text of Cohen and Kahana. The Europe PMC service gave a server error twice; memory.psych.upenn.edu gave no connection (asked once). No site answered with a refusal.

*Not checked:* earlier rounds, except parts of GT8 and of GU5 with its critic; the size of any trained number.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
