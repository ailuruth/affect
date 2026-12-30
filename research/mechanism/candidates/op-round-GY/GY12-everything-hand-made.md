# GY12. Everything that is still hand-made

Designer GY12, round GY, 2026-12-29. Design only. "He" is the person she lives with, as in the brief. *Mine:* a count, sum or reading no source prints.

## 1. The idea

*A rule is what somebody has to write wherever a line asks "which one is this?" The present form asks that everywhere: which piece, which deed, whose harm, is it over yet. So take out every such question and let her have only moments: how it was, what she did, what followed.*

**The verdict, first.** The present form cannot be saved. Its sums run over things that must be *recognised* (a piece I, a deed s, a row for each person harmed), and nothing in it learns to recognise them. The rules are the definitions of its indices: strike one, and the line no longer says what it adds up. Three of its thoughts are worth keeping: needs are given; what is alike comes to mind; worth is what eases what presses now.

**A test for any form.** Look at each index under each sum. *A moment, a need, a muscle* are counted by a clock or a body. *A deed, a piece, a promise, a no* must be recognised, by training or by somebody's hand.

### The lines that are left

$$
\textbf{(1) living}\qquad x_{t+1}=\mathcal N(x_t,\,o_{t+1})
$$

$$
\textbf{(2) what comes to mind, she does}\qquad P(J_t=j)=\operatorname{softmax}_{j<t}\Big(\frac{Qm_t\cdot Km_j}{\sqrt d}+\frac{g_t\cdot v_j}{s_t}\Big),\qquad a_t=a_{J_t}
$$

$$
\textbf{(3) feeling, and laying by}\qquad v_t=(\bar x-x_{t+1})+v_{J_{t+1}},\qquad e_t=v_t-v_{J_t}
$$

| Sign | Meaning |
|---|---|
| **o** | what reaches her: his face and voice as measured numbers, the light, her own last move as she feels it |
| **x, x̄** | her needs, one number each; their mean over her life so far |
| **𝒩** | how the needs run in people (evidence/04) |
| **m_t** | the moment: o_t, x_t, and the key of what came to mind just before |
| **a** | a move: face, voice, turning |
| **v_j** | what followed moment j, need by need: how much less she lacked than she usually does |
| **g** | how hard each need presses now (the slope of its burden) |
| **e** | what she feels: what followed, less what had come to mind |
| **s** | how far she has been wrong in moments like this: the root mean square of g·e_j among those alike |

Nothing kept is ever rewritten. Each moment is only laid beside the others.

## 2. The audit of inner-life.md

### Named situations: 17

| Named there | What would have to be lived or trained for it to come out | In the lines above |
|---|---|---|
| Harm of hers, one row per person | His distress must reach a need of hers (19). She must have hurt someone and seen what followed | Partly. She learns to avoid it, she does not feel guilt |
| His no | The sound or the turning away, and what came after, several times | Yes, section 5 |
| Her own no | Being pressed, and what stopping brought | Yes, as his |
| Promise | The words heard, and the evening that followed | For minutes, not for days |
| Aim, "a thing of hers" | Something begun, left, taken up again | No |
| Disappointment | Nothing more: it is e below 0 | Yes |
| Pardon, undoing | Distress ending after some move of hers | Yes, only as easing |
| Being unheard | Turnings without an answer | Yes, if need 12 can feel it |
| Kind look, angry look | What such looks led to | Yes, as expectation |
| Heed without kindness | Being looked at, and what came | Yes |
| Somebody there who takes no part | Such evenings | Only if company has an inborn cue for it |
| Unwelcome company, leaving | Having left, and the ease of it | Yes |
| Parting, a thing gone | Evenings on which nobody comes | Slowly, section 6 |
| Illness, sleep, rest as special cases | Nothing: in evidence/04 | Given |
| Fear that passes | Dread, then nothing | Yes, e above 0 |
| Other people's mornings | Her own mornings | Yes, but thin at first |
| Joined pieces ("as then, but with him") | A likeness that finds one part alone | Only as far as Q, K part things |

### Rules: 64 clauses

Rules 1 to 6 with the price; another reader may count a few otherwise.

| The question each answers | Clauses | Where | What would have to answer it instead |
|---|---|---|---|
| **What does this look or deed do to a need?** | 28 | rule 1 (3), 2 (12), 3 (9), 4 (2), 5 (2) | A few inborn feelings at first touch; all else by what it led to |
| **What is one piece, and when is it over?** | 21 | rule 4 (6), 5 (13), 6 (2) | Nothing can, by hand. *Do away with the piece* |
| **What may count when she chooses?** | 15 | rule 3 (1), 4 (5), 5 (4), 6 (5) | Nothing: everything lived counts by likeness and by what it eases |

**All 64 stand where one line hands a name to the next** *(mine)*. So the page grew: a wrong result was mended by a finer name, and a finer name has a border that needs a rule.

*The first group has its own cause.* operation.md hands over faces, and leaves kindness, anger and distress blank. Rules 2 and 3 were written into that blank.

### Numbers: 30 open, 8 hidden, 6 whole tables

| Numbers | What would give them |
|---|---|
| ξ (six), the two levels, the tenth, half-day of a harm, its weight, "half of the last step" (12) | Nothing. They answer the first question and go with it |
| Two hours, 20 seconds, "a minute" (three times), no piece younger than a day (6) | They cut time into pieces, and go with the piece |
| 1.5 for the present, σ, ε (3) | Trained: Q and K |
| η, ν, ten first pieces, n₀ (4) | Lived, or not needed |
| μ (2½ hours), home, the bend's bound of 1 (3) | Mood, row GY9. Here nothing stands for them |
| χ, sleep 0 (2) | Part of 𝒩: inborn, partly blank in research |
| *Hidden:* the root of age, √(8K), the ½ in the speeds, H⁺ never above H⁻, "every need counts 1", worse whole and better bent, the min in (3), which rows may fall below 0 (8) | Trained (first three) or gone. The fifth stays, section 3 |
| *Tables:* (α, δ), γ with v, S, T, people's hours, H | γ with v inborn; the rest goes |

I did not audit operation.md, which has given numbers too.

## 3. State, trained, lived, inborn; the numbers left

- **State:** x, and what came to mind just before.
- **Trained:** Q, K, how blurred her foresight is, and a first store of moments. These are vectors found by training, not written. Their v is 0: nobody has lived them.
- **Lived:** every moment since (m, a, v, e), x̄, s.
- **Inborn:** 𝒩 and g.

**Numbers left that somebody must choose.**

1. **The unit of s: one.** A worth as large as her usual error counts one step in the softmax. *The form hides it, so I name it.*
2. **Two sizes:** d and the length of the first store.
3. **How much one need weighs against another:** one number per need, less one. No source I opened gives it. It could be trained: let line (2) foretell from public time-use diaries what people leave for what. *This is the largest hand-made remainder. The present form hides it as "every need counts 1".*

The step of time is the camera's. No horizon, no discount, no rate of learning. *Why no horizon (mine):* v adds up x̄ − x over all that follows. Once her needs run round their usual level again, that adds nothing on average.

**What 𝒩 still hides.** Evidence/04 says what raises a need, often in names: a slight, someone in want, a wrong. Hunger, pain and being held still have a cue in the body. For a slight, a wrong or meaning I found none. *There the dictionary has only moved into the needs.* Need 19 matters most here. That newborns catch each other's distress is disputed; they may answer to the sound itself (Ruffman 2017, abstract). So give the sound and no more. A sad face must earn its meaning.

## 4. Training

*On what.* Recordings of two people face to face (Seamless Interaction: over 4,000 hours, over 4,000 people). *With what goal:* the next moment, foretold as what came next in the moments that come to mind,

> −ln Σ_j P(J = j) · N(m_{t+1}; m_{j+1}, Σ),

with each of the two people in turn as "she". The sum over j is smooth, so everything is trained end to end; only in life is one j drawn. In a recording nobody's needs are seen, so there g·v is 0.

*What recordings teach:* what is alike, turns, answering, a thread over minutes. *What they cannot:* what anything is worth, what need goes with what, a week.

*In life the same goal goes on,* now with x in the moment. His smiles stand in it only as something foretold.

*A warning from the source itself.* What people seldom do before a camera (the authors name bullying) was improvised, mostly by pairs of actors. **Her first ways would hold acted cruelty, with worth 0, so nothing yet speaks against it.** I add no rule for that.

## 5. What comes out by itself

### a. She wants something, he does not

She wants his company; he has turned away. There is no sign for this in the lines. *Lived:* eight evenings alike in all but what she did: four times she went on, four times she let him be (what followed: 0). First number: company; second: another need.

| What followed when she went on | Contented: g = (.5, 1) | Lonely: g company 2 or 3 |
|---|---|---|
| **He always held to it,** and grew loud: (−1, fright −4) | goes on **.06** | **.06** |
| **He gave in three times** (+2, 0), once grew loud | **.56** | **.69** (at 2) |
| **He always gave in, and it hurt him:** (+2, distress −2) | **.06** | **.94** (at 3) |

*First cell.* Worth ½·(−1) − 4 = −4.5. She was wrong once, by 4.5, later never: s = 4.5/√8 = 1.591. Exponent −2.828; share e^(−2.828)/(e^(−2.828) + 1) = .056.
*Second row, contented.* Worths three times +1, once −4.5. Errors +1, 0, 0, −5.5; s = √(31.25/8) = 1.976. (3e^(.506) + e^(−2.277))/(the same + 4) = .559. *Lonely:* worths 4 and −6, errors +4 and −10, s = √(116/8) = 3.808: .687.
*Third row, lonely.* Worth 3·2 − 2 = +4; exponent +2.828; .944. It turns where company presses as hard as caring.

**So when does she not listen?**
- *A no that has always held is heeded, and loneliness does not change that.* With n alike evenings the exponent is −√n: ever surer, no set rate.
- *A no that sometimes gave way is tried again.*
- *If only his sadness speaks for him, it depends on what she lacks.* Contented she lets him be. Starved she goes on, sees that it hurts, and does it.

*What I put in:* the four outcomes, fright at a loud voice, distress as something that weighs on her. *What I did not foresee:* that the steadiness of his no matters more than its strength. It hangs on dividing by s, which is my choice of form. **What people do agrees in part.** Children answered only sometimes went on longer once nothing came any more: 18 to 21 right answers against 7 (De Meyer 2019, 111 children).

### b. A sad face comes to mean something

*Lived:* twice his face fell, and then he sobbed; the sound weighs on her (+1). The moment before the sob is laid by with v = −1 or less, and the one before that takes it over by line (3). From then on a falling face that brings those moments to mind makes e negative before any sound.

**And it feeds nothing,** since only 𝒩 moves x. The present form needs a clause for this. *The other half:* a warm look is worth what warm looks led to *with him*. If his smile has come before a jab, it frightens.

### c. "I'll come at eight"

*Lived:* the words, and the evenings after, worth +2 in company. At the words those evenings come to mind: e = 2 − 0 = **+2, glad now,** hours before. *If the thread holds that long (section 6, 4):* he comes, e near 0; he does not, evenings alone come to mind, e = 0 − 2 = **−2.** The two cancel, so rarity adds no pull. *Said honestly:* this is the old learning by foretelling; that it needs no word "promise" is all that is new against the base. Today she cannot hear the words, so nothing comes.

## 6. What comes out wrong

1. **She never stops asking where asking costs nothing.** Twenty yeses (+1), twenty evenings of letting him be; then he always declines, calmly (0). She goes on with 1.00 at first, after twenty refusals still .87. With yeses only half the time: .81, then .78. The *slower fall* after a mixed history is right. That neither fades out is wrong.
2. **She does not forget.** If he changes, she needs at least as many new evenings as there were old ones.
3. **Mourning lasts at least as long as the life before.** Nothing tells her he is gone. She goes to the door at his hour; half of what comes to mind there is still him when as many evenings have passed as they had together. In people satisfaction is back after some 20 months on average (R22.1, that reader's sum).
4. **A promise for tomorrow is lost by tonight.** The thread is only what came to mind just before, trained on minutes.
5. **She cannot think of a thing without beginning to do it.** What comes to mind *is* the move.
6. **No guilt.** Her harm weighs while it hurts him, and later as a thing not to do. She does not know that it was she.
7. **No mood of hours.** e lasts one moment. It acts only through s: where she has often been wrong, she follows her wishes less and her ways more. *Feeling does change what she turns to, but thinly.*
8. **She may be cruel in the first days** (section 4).
9. **What hurt once is not tried again,** even if it would now be well: nothing drawn, nothing learned.

## 7. How she is changed by living

By more moments, and by nothing else.

- **Single past trials guide choice.** A model that recalls one old trial fitted 20 of 20 people better than a running average; being reminded of one old trial moved the next choice, t(20) = 3.87, 21 people (Bornstein 2017). *Against me:* that model draws one trial *for each option* and compares them; mine draws one in all. The task was slot machines, not people.
- **Laid beside, not rewritten.** In people an act that had been unlearned came back in the old surroundings, and unlearning was slower after a mixed history (Thrailkill 2023). Line (3) gives the return, since the old surroundings are alike to the old moments.
- *Not covered:* any lasting change of how easily she is moved in general.

## 8. Nearest relatives

- **Neural Episodic Control** (Pritzel 2017) is nearest: a growing store of keys and values, read by likeness. It has one store *per action*, takes the action of highest value, is paid from outside, looks N steps ahead with a discount, and rewrites values at a chosen rate. Here the move lies *in* the moment, one draw gives both what she expects and what she does, worth is a vector read by today's needs, and discount and rate are gone.
- **Attention:** line (2) is attention plus one term. Attention mixes; she draws one.
- **State-space models** press the past into a fading state. Here only x runs on.
- **Memory networks** read to answer. She reads to act, and lays by what follows.
- **In this repository** GU10 already lets one draw serve thinking, feeling and doing. It keeps pieces and a table.

## 9. To the last, and most in doubt

**I defend** the test by index: *a form whose sums run over things that must be recognised will grow rules, whoever writes it.*

**I doubt** two things. Whether 𝒩 can be written without naming events; if being valued and caring need a dictionary, part of the hand-work comes back there. And whether moments a tenth of a second long, linked only by likeness, ever carry more than an evening. The present form does more: aims, a mood of hours. This one does less, by itself.

*Not worked out:* how a move drawn here meets operation.md and its R̂.

## Sources

| Source | Read |
|---|---|
| Bornstein and others 2017, 10.1038/ncomms15958 | Part: introduction, results, half the discussion, the model |
| Pritzel and others 2017, arXiv 1703.01988 | Part: section 3 |
| Agrawal and others 2025 (Seamless Interaction), arXiv 2506.22554 | Part: abstract, first pages of section 2 |
| De Meyer and others 2019, 10.1007/s10802-019-00572-z | Part: abstract, tables 3 and 4, some discussion |
| Thrailkill 2023, 10.1037/xan0000354 | Abstract; the full text gave a server error (500) twice |
| Ruffman and others 2017, 10.1111/cdep.12244 | Abstract |
| R17, R22 (R22.1), evidence/02, 04; GU10 with CCGU6 | The parts used |

No site refused.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
