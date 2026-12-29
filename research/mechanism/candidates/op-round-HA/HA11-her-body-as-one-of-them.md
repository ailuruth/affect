# HA11. Her body as one of them

*Round HA, 2026-12-29. Come from: hunger as a voice, pain as someone. Design in prose and equations only.*

## 1. The idea

Hunger, pain and the wish for company live in her the way he does: each moves by itself, speaks, listens to the others, and is put right by something outside her. Hunger is put right by flesh, which never leaves; he is put right by himself, and he can leave. She is the one among them who has to live with the body's voices, so she tends to do again what once made them quieter.

**What the field showed me.** In mice the hunger cells fall quiet at the *sight* of food, before a bite. A block of wood does it too, but they are loud again soon after the mouse touches it (Betley 2015, S1). So hunger in the brain is not the state of the stomach. It is an inner one that runs ahead and is corrected. That is what this round says of a person who lives on in her.

**The lines**

> **(1)** hᵢ = Σⱼ softmaxⱼ( xᵢQ (xⱼK)ᵀ / √d ) xⱼV
>
> **(2)** xᵢ ← xᵢ + δᵢₘ , m ~ softmaxₘ( hᵢ·hᵢₘ / √d − ½‖bᵢ + βᵢₘ‖² )
>
> **(3)** xᵢ ← xᵢ + Gᵢ(oᵢ − xᵢ) , Mᵢ ← Mᵢ ∪ Gᵢ·(hᵢ, δᵢ, βᵢ)

*In words: what reaches each one; what each one does next; how the outside corrects it, and what stays.*

| Sign | What it is |
|---|---|
| i, j | The ones within: herself, each person she has lived with, each need. xᵢ is a vector of d numbers. A need's length is its loudness; zero is silence |
| hᵢ | What reaches i from all of them. **What she feels is h of herself** |
| Q, K, V | Trained; the same for all |
| Mᵢ, m | The moments of i. Each holds what reached i (hᵢₘ), what i did next, as a change (δᵢₘ), and what then became of the needs (βᵢₘ) |
| m ~ | One moment is drawn, not an average |
| bᵢ | The needs that i has to live with, side by side. She has all of hers. The others have none, bᵢ and βᵢₘ are empty: his body is not in her |
| oᵢ | The outside of i. Of him: what eye and ear take in. Of hunger, pain, tiredness: what the given body reports. Of company or being valued: whoever is there. Of herself: what she in fact showed and did |
| Gᵢ | How much of the outside gets through, 0 to 1. A moment counts for as much as came from outside |
| δᵢ, βᵢ | In line 3: the whole change of i, and of the needs, over this step |

Her face is moved from x of herself.

**One kind of thing or two?** One, in how they are heard, go on, are corrected and learn. Pain and he compete in the *same* softmax. Two differences remain that I could not remove.

- **The outside.** Flesh is always there; he is not. Most needs have no flesh at all: *the outside of hunger is flesh, the outside of company is him.*
- **The term b.** Only in the body's ones is silence good. I tried the term for everyone, with her needs in it: then the inner him does whatever would soothe her, and is no longer someone. So only the one who has the body has it. That is all that makes "herself" special among them.

## 2. State, trained, lived, inborn

- **State:** the vectors xᵢ, some thirty needs, herself and one person.
- **Trained:** see the list.
- **Lived:** the moments M, nothing else.
- **Inborn:** *moments nobody lived.* The needs' ways of running (table 04) are given as such: company hears nobody and gets a little louder; hears a face turned to it and gets quieter. So are sweet, warm, hurt, a face, a voice. The given body and its reports are inborn too. **It is a fourth thing outside the three lines, as his body is.** Whoever counts it as a hidden line is not wrong.

| Number | Origin |
|---|---|
| Q, K, V, eye and ear, G for persons, the spread N in section 3 | trained |
| G for flesh; courses of the needs that fill by themselves | inborn, by physiology; company by R26.3, for unusually long hours only |
| Loudness of breath against likeness | trained on breath, *if that works* |
| Loudness of all other needs against breath | **chosen:** each at its worst is as loud as breath at its worst. I opened no source for this |
| d | sought: the smallest that foresees people best |
| Step | the recording's |
| Exponents in ½‖·‖² | **chosen form.** In the source (S5) they are free |

**Chosen: one number (equal full loudness) and one form.** No learning rate, no fading rate, no threshold.

## 3. Training

**On** Seamless Interaction, from both sides: each person is once "she" and once "he". The first part of a talk fills the moments, the rest is foreseen.

**Goal, one for all:** make likely what each in fact did next: maximise log Σₘ pₘ N(oᵢ; xᵢ + δᵢₘ), with pₘ the softmax of line 2 and N a bell curve with trained spread. The sum over m keeps it differentiable although one moment is drawn in living. For stretches the other is hidden, G is 0, and the inner one must go on alone; when the other comes back, it is judged by what they really do. *His smiles, his attention and his time do not occur in it.*

**What recordings teach:** how a face and a voice reach another; how to become someone from a few minutes of their moments.

**What they do not teach:** the needs. Nobody can see how hungry these people were. **With one exception: breath.** It fills in seconds, is met many times in every talk, and can be heard. In seven Dutch conversations 53.2 % of answers to questions came after an inbreath, and these came after 576 ms against 100 ms (most frequent delays; S6). *On tape, people let the other wait for the sake of their body.* From this the exchange rate between a body's voice and a person's might be trained. Whether breath can be heard well enough in Seamless Interaction I did not check.

The inborn moments must be written in the trained space: filled in after training, by letting eye and ear see a face turned towards her.

## 4. What comes out by itself

### A. She can live a while on the thought of him, but not on the thought of bread

He is away. Company and hunger both stand at 2.

1. She turns inward. The inner him, drawn from his moments, turns to her. Company hears a face turned to it and does its inborn moment, −0.5: now 1.5.
2. Nobody is outside, so G = 0 and nothing corrects it. It stays at 1.5 until the silence makes it louder again.
3. The picture of bread also gives −0.5: hunger at 1.5. But flesh reports 2, with G = 0.8: 1.5 + 0.8 · 0.5 = 1.9.
4. *Her own* outside is always there, so both moments stay in her: "turned to the thought of him: −0.5" and "thought of bread: −0.1". Next time she wants company, the first is favoured.

So daydreams of him grow and daydreams of bread die. If he was mostly cold, the inner him turns away too, and she turns inward less.

**What fits.** The wood block (S1). A partner's picture lowered burning pain from 3.7 to 2.4 and from 7.2 to 6.2 of 10, in 15 people newly in love (S4). *But a word game did as much.* The lines allow both: whatever else is loud takes a share of line 1.

**Is it only what I put in?** Half. That flesh reports and nobody reports for company, I put in. That she therefore *learns* to turn inward, and that this depends on how he was, I did not.

### B. She wants something and he does not

She wants him near. He turns away. Two things happen.

**What reaches her.** Let the raw scores in line 1 be 2 for company and 1 for his turning away. His share is e¹/(e² + e¹) = 2.718/10.107 = **0.27**. With company at 0.5 it is 2.718/(1.649 + 2.718) = **0.62**. When she wants much, she does not weigh his turning away and decide against him; *she does not quite hear it.* When the wish is met, it gets through.

**What she does.** Suppose she has lived this with him: ten times she went on, ten times she let be. Of the ten, he came round twice (company −1). Eight times he went cold (company +0.5; being valued, till then silent, +1). Letting be: company +0.2. Let all be equally alike to now. Each moment weighs exp(−½‖b + β‖²).

| | Company at 2 | Company at 0.5 |
|---|---|---|
| came round | −½·1² = −0.5; 2 · 0.607 = 1.213 | −½·0.5² = −0.125; 2 · 0.883 = 1.765 |
| went cold | −½(2.5² + 1²) = −3.625; 8 · 0.0266 = 0.213 | −½(1² + 1²) = −1; 8 · 0.368 = 2.943 |
| let be | −½·2.2² = −2.42; 10 · 0.0889 = 0.889 | −½·0.7² = −0.245; 10 · 0.783 = 7.827 |
| **goes on** | 1.426 / 2.316 = **0.62** | 4.708 / 12.535 = **0.38** |

And if he had never come round, ten cold out of ten: at 2, 0.266/1.156 = **0.23**; at 0.5, 3.679/11.506 = **0.32**.

With someone who sometimes came round, more need makes her go on more. With someone who never did, *more need makes her go on less,* because one more hurt on top of much want is worse. No rate is set. The first time in her life no moment is like it, and the need alone decides.

**Is it only what I put in?** The values are mine, and that coldness hurts comes from the table. The crossing of the two cases I did not look for. That she hardly hears it follows from one softmax for needs and people.

### C. Pain gets a face

Nothing in the lines says that pain has a character. But the ones within hear each other, so the inner him has moments in which *her pain* reached him.

1. Suppose that in ten moments of pain he came close, and there are a hundred ordinary moments.
2. Years later, pain, and he is not there. In his line the ten are alike now (score 2), the hundred are not (score 0): 10 · 7.389 = 73.9 against 100. In 73.9/173.9 = **42 %** of the draws he comes close, though such moments are 9 % of his life in her.
3. Company hears it and gets quieter.
4. If someone hurt her, the ten moments hold that one's face. Pain then brings the tormentor. What reaches her is pain *and* them, mixed in one h.

**What fits.** 59 tortured former prisoners of war saw their later chronic pain more as a torturer than 44 comparable soldiers did, while the *plain* description of the pain did not differ (S2, abstract; the way led through post-traumatic stress, so it does not prove this mechanism). Twelve women who heard an "anorexic voice" told of one that comforts while obeyed and, disobeyed, takes on the tone of those who once abused or bullied them (S3; interviews, no comparison group).

**Is it only what I put in?** I put in that everyone within hears everyone. That a sensation takes on the manner of a person is not in it. Likewise, if they quarrelled when she was tired, tiredness later brings the quarrelling him, though he has done nothing today.

## 5. What comes out wrong

1. **The thought of him feeds her too well.** Nothing reports that the company was only imagined. After the death of a warm person she could live on them and need nobody. I have added no leak.
2. **She remembers the best, not the usual.** In B two good outcomes outweigh eight bad ones when she wants much, because line 2 weighs *moments*, not the average of a way of acting.
3. **Nothing fades.** A rarely touched moment comes back after ten years as fresh as on its day, only drowned by others. In people the feeling in bad memories weakens (R17.11), and the widowed think of the dead less and less often (R10.11).
4. **Late effects are lost.** β sees one step. Medicine that is bitter now and helps tonight is only bitter.
5. **Spreading does not matter.** Facts learned over weeks stay longer than those learned at once (R17.7); her moments do not.
6. **Need as a teacher of tricks.** Silencing hunger cells taught mice to like places and tastes, but *not* to press a lever (S1). Line 2 treats both alike.

## 6. How she is changed by living

Only by moments that join. If n moments are equally alike to now and a share p of them says "go on", one more such moment shifts it by (1 − p)/(n + 1). For p = 0.2: at ten moments by 0.8/11 = 0.073, at a thousand by 0.0008. Early days with someone form her much, later ones little; a new person, or a situation never lived, finds her open again at any age.

**Rests on:** Bornstein and others 2017 (S7). A model that recalls *one single* past choice foresaw people's choices better than a running average, in all 20 people of one data set and 19 of 21 in a second; in the first, drawing more memories did no better. A picture reminding them of one choice, on average 39 rounds back, tilted the next. That is line 2, for money and minutes, not for love and years. Slower change with time: self-esteem carried over from year to year by .505 at 13 and .942 at 31 (R23.5); worries about one partner swing less in longer relationships, but level off (R03.3, abstract). *Against it:* about 24 weeks of treatment still move people by about a third of a spread (R02.1). With 1/n alone she would be too stiff for that.

## 7. Nearest relatives

- **Attention:** line 1 is attention, nothing more. New is only who sits in it.
- **State-space models:** one trained matrix moves the state. Here each one moves by its own lived moments, and nothing decays.
- **Memory networks:** one store is read to answer a question. Here each has its own store of *changes*, which moves it and grows.
- **Recurrent Independent Mechanisms** (S8) are nearest: modules with their own dynamics that speak through attention. They are nameless, compete for one input, and learn by training. Mine each have an *outside of their own* that may be absent, become who they are by living, and some are needs.
- **Keramati and Gutkin** (S5): the worth of an outcome is how much closer it brings the body to its set point. My term in b is that idea, with exponent two. It is not stored as a value here but weighs single moments afresh by the needs of *now*.

## 8. To the last, and most in doubt

**To the last:** needs and people in one softmax, each with an outside that may or may not be there. The three results of section 4 hang on it.

**Most in doubt:** the drawing of single moments. In a moving picture that is many draws a second. She stays on one trail only because the next likely moment is the one that followed last time. If the trail jumps, she flickers. A close second is breath as the measure for all needs.

## Sources

| | Source | Read |
|---|---|---|
| S1 | Betley and others 2015, *Nature*, 10.1038/nature14416 | text without methods and supplement; mice |
| S2 | Tsur and others 2017, *J. Psychosomatic Research*, 10.1016/j.jpsychores.2017.06.016 | abstract |
| S3 | Morrison, Williams and Fox 2022, 10.1111/papt.12416 | methods, results, start of discussion |
| S4 | Younger and others 2010, *PLoS ONE*, 10.1371/journal.pone.0013309 | introduction, methods, pain results |
| S5 | Keramati and Gutkin 2014, *eLife*, 10.7554/eLife.04811 | definitions only |
| S6 | Torreira and others 2015, *Frontiers in Psychology*, 10.3389/fpsyg.2015.00284 | abstract, methods, part of results |
| S7 | Bornstein and others 2017, *Nature Communications*, 10.1038/ncomms15958 | introduction, results, part of discussion |
| S8 | Goyal and others 2019, arXiv 1909.10893 | abstract, first pages |

Findings marked R are taken from the readings in evidence/, not opened again.

**Sites that refused:** none. Asked: the open services of Europe PMC, journals.plos.org, arxiv.org.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
