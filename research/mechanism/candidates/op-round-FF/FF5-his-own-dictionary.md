# FF5: his own dictionary, and her looks as an experiment

Designer FF5, round FF, 2026-12-22. Builds on FE6, CCFE1 §4c–d and CCFE2 §2.6 and §4d. Every line is a change to the operation of the FF brief.

**The idea.** She hears him with the same description she would use to foretell him, *turned round*. That description holds a few numbers of his own. They are corrected by what he shows against what she had foretold. The numbers for what *her* looks do to him are corrected only by the part of her look that was her own dice.

**What comes out**
- **The operation already has a dictionary for each person, but uses it in one direction only.** The read D knows who he is (η). The hearing E does not. Replacing E by D turned round removes a table and adds no assignment (§3.1).
- **Scaling E's channels, as two critics proposed, is not enough.** Somebody who shows less than half of what people usually show would, on average, be heard as calm *while he is moved*. The turned-round read cannot make this mistake (§3.2).
- **"More than he goes on as he is" has an exact meaning:** his number for one look must be earned by what *other* looks, or events, foretold. Three looks fix his loudness with no use of habit. Ordinary looks need only *outweigh* the private ones (§3.3–3.4).
- **What living can teach that no recording can:** that a look of hers does *nothing*. Under one stated condition, this holds for whatever writing rule training found (§3.5).

## 1. The operation

∘ is her, • is him, r̄ the other person. x^r is r's newest moment as measured. ξ^r sums up the 0.8 s before it. A place s names one entry in each pool.

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=e^{\,L_{ki}\cdot(\omega^r,\,\omega^{\bar r},\,u^r)}\prod_{q}\big(M^{q}_{ki}\cdot c_q\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot\big\langle D^r_s(x^r)\big\rangle\Big),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ_s}
$$

$$
\textbf{(3)}\quad p(x^r)=\sum_s c^r(s)\,D^r_s(x^r),\quad \varepsilon^r=x^r-\mathbb E[x^r],\qquad a^r\leftarrow a^r+v^r\,e^r\odot\psi(\varepsilon^r,c^r)\oslash n^r,\quad n^r\leftarrow n^r+v^r\,e^r\odot e^r
$$

where a^r = (b^r, l^r, g^r), eight numbers each, and

> D_s^r is a bell curve of unit width around **b^r + P(l^r ⊙ μ_s) + Rξ^r**, shifted by the scene η;
> e^r = (1, μ̄^r, Qᵀε̄^{r̄}), one regressor for each of the three groups.

⟨D⟩, for place k of one pool, averages D over where r's other pools may be. When r is not seen it is 1. The c in line (3) has been moved by Λ but has *not yet heard* x. μ̄ is the average of μ_s under that c. ε̄ is the summary ξ made from the last 0.8 s of surprises instead of looks. In living, her own expectation 𝔼[x°] is taken at her place, not over her guess.

**Seven assignments:** u, Λ, c, s, read, ε, and (a, n), which the brief already counts as one (z). Counting the regressor e apart makes eight. The operation of the brief has six.

| Change | Assignments | Tables |
|---|---|---|
| E replaced by the read turned round | 0 | one fewer |
| his own numbers b and l inside z | 0 | 16 more numbers per person, with evidence |
| surprises, so that her dice are the experiment | **+1** (ε) | none |

**The two halves can be taken separately.** The dictionary alone has six assignments and is *shorter* in tables than the brief's operation.

**In words.** b is his resting face. l is how loudly he shows what holds him, channel by channel. g is how much each channel of hers moves him. A resting face is read from every surprise. Loudness is read from surprises where something had been expected. Influence is read from his surprises that follow hers.

**The marks**

| | ω | ξ, x | σ | v |
|---|---|---|---|---|
| seen | *seen* | the look, and one entry equal to 1 | 1 while together | 1 if both are seen |
| hidden | *hidden* | 0; ⟨D⟩ is 1 | 1 | 0 |
| absent | *absent* | 0; ⟨D⟩ is 1 | untrained (`own.time`) | 0 |

h is 1 only in recordings and only while r is withheld from the model. In living v is 0 for her row, so all her own numbers keep their start. **A share means *how sure*; a place means *which*.** An entry of a says *how much*, and n how well founded that is.

## 2. What is learned

- **State.** c, four pools of five per person; s, her place; a and n, 24 numbers each per person.
- **Input.** x: 32 measured features in fixed units. They must not be learned, because a density of learned features can be improved by shrinking them. ξ: a learned *linear* summary of the last eight moments, 32 numbers and the seen entry. ω as in the brief.
- **Shared by everyone:** L, M, Q, F as before. P: eight directions of showing. μ: for each of the 20 places, how far it pulls each direction. R: how a look carries on by itself. The width of the bell curves, scaled to one. ψ: a small map from a surprise and the guess to 24 bounded readings.
- **The start of a and n,** learned entry by entry: what is ordinary, and how much it takes to leave it.
- **At birth** P, μ and Q are small and unequal, L's channels zero, l and g start near one, b at zero.

**What no training result could show, because this forbids it**
- *That living changes how she is moved, or how she shows it.* The standing rule.
- *That his dictionary differs by condition or by topic.* One l per direction. Size.
- *That his looks have directions nobody else has.* P is shared. Size.
- *That his looks are noisier, or last longer by themselves, than other people's.* R and the width are shared. This is a law about people, and the dearest one here (§3.3).
- *That meanings wear off with time apart, or that recent use counts more.* Form. The second is forced, since order was not released.
- *That her look works on him more than about a second later, except through what it did at once.* ε̄ covers 0.8 s. A fading trace (FE6's q) would free it for one more assignment.

## 3. What can be shown by hand

### 3.1 Hearing is the read turned round

**Claim.** If the c of line (3) is a product over pools, then the number by which norm divides in line (2) is p(x), the same for every pool. The new shares are each pool's exact Bayes answer to the look.

*Proof.* For place k of pool P, c_P(k)·⟨D⟩_k = Σ over all s with s_P = k of c(s)D_s(x). Divided by the sum over k, this is Bayes' rule for that pool. The sum over k is Σ_s c(s)D_s(x) = p(x), whichever pool was chosen. ∎

So the forecast's score is exactly what rescaling throws away. Four things follow.
- **E is not needed.** FE1 needed training to make what she hears of herself (E) match what she foretells of herself (D). Here they cannot differ.
- **Stillness speaks without a constant of its own.** ln D contains −½|centre|², which is CCFE3's missing term. The *seen* entry is still needed for Q and R.
- **CCFE1's objection to FE1's read falls away.** He showed that one look's evidence is a sum over pools only if each pool has its own directions. The average ⟨D⟩ does not need that. A look that another pool already explains says little.
- **It is Principle 3 in one symbol:** she reads him by inverting the mapping by which she herself shows, with his numbers in it.

*What stays lost:* pools become tied by a shared look, and one row per pool forgets the tie (FE1 §3.2).

### 3.2 Why a scale on the channels does not suffice

Take one direction and two places. The quiet one shows 0 on average. The moved one shows l·μ in this person, with unit noise. *When he is moved*, the average evidence per moment for "moved", in units of μ², is

| loudness l | truth: ½l² | shared table: l − ½ | look *and* constant scaled by l: l(l − ½) | only the look scaled: l² − ½ |
|---|---|---|---|---|
| 2 | 2.00 | 1.50 | 3.00 | 3.50 |
| 1 | 0.50 | 0.50 | 0.50 | 0.50 |
| 0.5 | 0.13 | 0 | 0 | −0.25 |
| 0.3 | 0.05 | **−0.20** | **−0.06** | **−0.41** |

*Derivation.* The true evidence of a look x is lμx − ½l²μ², and x is lμ on average. A table fitted to l = 1 uses μx − ½μ². The other two columns scale one or both of its terms. ∎

**With anything but the first column, a man who shows less than half of what people usually show is heard as calm while he is moved, and the longer it lasts, the surer she gets.** The look must be scaled by l and the constant by l². One number does both only if it sits in the centre of D.

*Between two places that both show* (+μ and −μ), the constants cancel. The true lead is 2lμΣx, and the shared table holds 2μΣx. So she is **too sure of quiet people by a factor 1/l, and too unsure of loud ones.**

### 3.3 When is his number more than "he goes on as he is"?

Let one two-way pool, s = ±1, have its lead fade at rate 2λ. Direction j shows l_jμ_j s, plus noise, plus a private habit whose covariance after a time T is h_j(T). Habits of different directions are unrelated. Then, for directions j ≠ k:

> C_jj(T) = l_j²μ_j² e^{−2λT} + h_j(T), C_jk(T) = l_jl_kμ_jμ_k e^{−2λT}.

**Claim.** From one direction alone, loudness and habit cannot be told apart by such covariances if the habit fades like the condition. With three directions, loudness is fixed *without ever using a look's own persistence*:

> l₁² = (C₁₂C₁₃ / C₂₃) · e^{2λT} / μ₁².

*Proof.* In the product and quotient, l₂, l₃, μ₂ and μ₃ cancel, and no h appears. ∎ This is Spearman's old argument for a common factor, applied across time.

**So the definition I propose:** *a number in his dictionary is meaning as far as it is earned by looks of his in other directions, by events, or by what outlived the look. The rest is habit.*

**Do the lines do this?** Partly. Three things work for it, in this order.
1. **Rξ gives habit a home.** A look that merely lasts is foretold by ξ, so it is no surprise. It also stops telling. If a look repeats itself with strength ρ from step to step, a step's evidence shrinks by (1 − ρ)/(1 + ρ), which is 1/19 at ρ = 0.9. *Proof.* Given the last look, the centres differ by (1 − ρ) of the old distance, and the variance is 1 − ρ². ∎ So a smile held for three seconds is not thirty smiles. CCFE1 and CCFE2 both asked for this.
2. **l is written only against μ̄, what was expected *before* the look.** If those expectations are right on average, 𝔼[x μ̄] = l·𝔼[μ̄²], so l is the only resting value. If the look were weighed in first, she would confirm her own reading.
3. **After a hidden stretch** ξ is empty and most habit has faded. What is then written is nearly pure.

*What still leaks.* If his habits last longer than R says, l_j comes to rest too high, by h_j times the share of her expectation that came from direction j itself, divided by the size of that expectation. *Proof.* Put the habit into 𝔼[xμ̄]: only the part of μ̄ made from x_j earlier is related to it. ∎ So this is worst where one direction speaks alone. To *read* a trained dictionary, use the three-look formula and not l itself.

**This changes one rule of the objective.** CCFB2's read sees r's state and η. Here it also sees r's *own* last 0.8 s, never the partner's. The state is then paid only for what the last second does not already say. In a hidden stretch nothing changes.

### 3.4 How little that is ordinary is needed?

**Loudness needs nothing ordinary,** only the shared μ. **Direction is the question:** a look that means the opposite in him, l_j < 0.

**Claim.** Turn round *all* his directions, and exchange the places of the pool. If the rates are symmetrical under that exchange, every forecast stays the same. *Proof.* l⊙μ_s is unchanged when both signs flip, and the course runs by the same rates. ∎ So one bit per such pool must come from elsewhere. There are three sources.

- **Looks that are ordinary.** Let a set S of his directions be turned round, all with |l| = 1, while she still hears them as ordinary. A faint expectation goes with s·(Σ_ordinary μ_j² − Σ_S μ_j²). The numbers of S are pulled towards their true sign exactly when the bracket is positive. ∎ **So the ordinary looks need to be louder in total than the private ones, and nothing more.** If they are not, she turns round the ordinary ones, and calls his conditions by each other's names.
  *Speed, as an example.* With an expected shift of 0.3 noise units, the two signs differ by ½(2·0.3)² = 0.18 nat per independent moment. Three nats take 17 such moments.
- **His course,** if the two conditions last differently. *Example:* stays of 20 and 40 s, seen plainly. The wrong naming costs ln 2 − ½ and 1 − ln 2 nat by turns, 0.25 per stay on average. Three nats take 12 stays, about six minutes.
- **What her looks do to him** (§3.5): they push him in a direction whose name she knows from the shared L, as far as g is ordinary.

A **resting face** has its own trap. Somebody who is low all evening and somebody whose face merely rests low give the same surprises, *until he changes once*. b is then settled, because the face moves with the condition and the rest does not. Before that, she can be wrong about him for a whole evening. No form avoids this.

### 3.5 Her looks as an experiment

In living x° is drawn from D at her place. So ε° is her own dice: on average zero, whatever has happened before, whatever he is going through, and whatever words go with the look.

**Claim 1: what does nothing leaves nothing.** Suppose her looks have no effect on him, g is 0, and his rates do not listen to her guess about herself (M is flat there). Then the average write to g is zero, *for every possible ψ*. *Proof.* ψ reads his surprise and the guess about him. Without an effect, and with g = 0, neither depends on her dice. The regressor Qᵀε̄° then has mean zero given both, and so has the product. ∎

**Claim 2: a wrong forecast does not matter.** Let his response be θ·w + f, with w her look in the eight channels and f anything that her dice do not enter. She foretells g·w + f̂. Then the average pull on g is V(θ − g), where V is the spread of the drawn part. *Proof.* His surprise is (θ − g)·w + (f − f̂). Multiply by the drawn part of w. The second term averages to zero. In the first only the drawn part survives. ∎ If V has full rank, g rests at θ only, *however bad f̂ is.* With the raw look as regressor the pull is V_raw(θ − g) + 𝔼[w(f − f̂)], and the last term is false influence.

This claim is for a straight-line response and a reading that rises in proportion. For the trained ψ and the bent L it is a guide, not a proof.

**So what can living teach that recordings cannot?**
1. **Zero.** In a recording, something funny moves both, and the partner's smile gets the credit. The recorded partner's surprise is no cure: it is a surprise to the model, not dice. In living, a false influence taken over from training is worn down to nothing, as far as Claim 2 carries over to the trained ψ.
2. **Her look apart from her words.** This is why her expectation is taken at her *place*. Words come from her state too. Against her guess, look and words would share the draw of her place, and the look would get the words' credit. This holds only if Claude does not see which look was drawn.
3. **A lean in him that is no habit.** After her dice, his direction j moves by l_jμ_j times one common shift. His habit and resting face have no part in it, so *ratios* of his loudness follow cleanly. Loudness times influence is all that is seen, so one ordinary direction must fix the scale.

This answers FE6's three limits. ψ no longer needs to see her whole state. A forecast that is too cool does no harm. Words are outside only while the third sentence of point 2 holds.

**The limits**
- **There is a second road.** His rates also read c°, and c° has heard her dice. If M is not flat there, her look enters his forecast without passing g, and g then learns to make up for whatever M gets wrong. The false part still goes, but g no longer means "what my look does" by itself. The leak is small if c° moves little within a second. Cutting the road would make both claims clean, at the price that how she *seems* to be, beyond her latest looks, could no longer move him.
- **What she always does, she learns nothing about.** V is then zero. Nothing rewards her for varying, and nothing may.
- **It is slow.** An effect of 0.05 noise units per unit of her dice needs about 4/0.05² = 1,600 independent moments to stand out twofold. At one per second this is 27 minutes *together*. The dictionary needs far less.
- **Her dice are small variations around what she was doing.** That a whole smile works like many small ones is form (the channels are linear before L).
- **The rule is kept.** Only numbers about him are written, from his behaviour, and g• is read only in his row.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, 100 ms windows of both people, single recordings, each person in turn as r. a and n are first run over other recordings, in an order drawn anew each time, then go on in the scored one. b and l may also come from r's recordings with *other partners*, g only from this pair's. That tests whether the dictionary belongs to the person. In V02, 205 people have sessions with both familiar people and strangers.

**Objective.** CCFB2's equation in CCFD2's chained form. A piece is one moment x:

$$
\mathcal L=\mathbb E_{(r,t,H,E)}\Big[-\sum_j\log p\big(x^r_j\mid \Phi(s_t;\,x_{\setminus H},\,x^r_{<j})^r,\ a^r,\ \eta_E\big)\Big]
$$

(s_t is the state c.) Score a moment, show it, score the next. In many questions r is hidden for seconds to minutes, and scored at the return. The read is not told how long. η is now only *other people on the same prompt*. **What was known of r becomes his dictionary,** so the one that is trained is the one she uses in living. *Price:* whatever makes a person foretellable beyond sixteen numbers now tempts the state to hold a portrait. More directions would relieve that.

**How each part is paid**

| Part | Order of pay | First use |
|---|---|---|
| b | from the first step, by the square | he is foretold better at every moment |
| l | as soon as c leans: ½(l − 1)²μ̄² per moment | foretelling how far he will show what is expected |
| hearing with l | after l | who was moved, though he showed little, when he is seen again |
| g | after L reads the channels | his answers to the partner's looks |
| ε̄ in place of ξ in the write | **nothing in training pays for it** | none; it is form, justified by living |

**What it pays beyond the simple rivals.** A portrait holds b, but it cannot say what a faint smile means *now*. A slow graded state holds that he smiled, not that in him this is a lot. The pay is modest: with l = 0.5 and an expected shift of 0.3, it is ½·0.25·0.09 ≈ 0.011 nat per independent moment.

**An unwelcome result.** A quiet man's own looks repay a right reading of him only in proportion to l². **So the dictionary matters most for her understanding exactly where the forecast pays least for it.** What saves it is that l is one number per direction, learned in moments when he is plainly foretold, and that hearing uses it by form.

**The simplest solution training could take:** b alone, a good resting face, with l near one. That would still repair a part of what she mishears, and it is a finding if people hardly differ in l.

**Cost of the last row.** In recordings the surprise is a smaller regressor than the whole look, so g is learned more slowly, by about the share of the look that was unforeseen. If ε̄ turns out to starve g in training, keep the raw look, lose §3.5, and save the seventh assignment.

**A real absence, in one sentence.** Nothing here teaches it: with both unseen, the form leaves a and n exactly as they stood, and whether c and s move is the untrained σ (`own.time`).

**Removal (Principle 5).** *Set l• to its start:* she becomes too sure about a quiet man and reads his stillness as calm, while his answers to her are foretold as before. *Set b• to its start:* she takes his resting face for a condition from the first minute. *Set g• to its start:* only the effect of her looks on him becomes a stranger's. *Use the raw look instead of ε̄:* things that move both come to count as her doing.

## 5. How it differs

- **Attention** weighs stored moments by match. Over the whole past it can imitate a dictionary, but it has no promise of Claim 1.
- **State-space models** use one input map for all, or one picked by the present. Here the input map is the output map turned round, and it is bent by a person's own numbers.
- **Memory networks** look things up. These 24 numbers are never searched for. They are the hearing.
- **A large gated network** can represent all of it. What is added is form: hearing and foretelling cannot disagree, and zero effect rests at zero (on the condition of §3.5).
- **FE6:** private telling as sixteen numbers in the read, not a table beside E; no crossing; evidence kept per number; her looks replaced by her dice in the write. Lost: binding a single look to a single effect.
- **The brief's operation:** E gone, z larger, ε added.

**Close relatives, plainly.** *The dictionary half is known in its parts.* A hidden Markov model whose outputs also follow their own past is autoregressive. Bending one to a speaker is speaker adaptation, as FE6 says. Subtracting a neutral face is common practice. *The experiment half is known in statistics:* Boruvka, Almirall, Witkiewitz and Murphy centre a treatment in micro-randomised trials, and state that the effect estimate then stays consistent although the model of everything else is wrong. This is my Claim 2 in another setting. They also say that centring is not what removes confounding. Here that comes from the dice, not from the subtraction. On people, Plate, Wood, Woodard and Pollak report that adults form separate boundaries for each actor's anger, after seeing how that actor's expressions are spread. That is l and b, in a laboratory.

**What I did not find,** after one search per topic: a trained two-person state that hears a partner through his own turned-round read; or an agent that learns what its expressions do to one person from its own dice only. This is weak evidence.

## 6. For the join, and what is open

**In order of worth:** (1) hearing as the read turned round, which shortens the operation even with nobody's own numbers; (2) l and b inside z; (3) the experiment, for one assignment.

**The main doubt.** Whether the shared μ and P are sharp enough for loudness to be seen at all. Everything here rests on what is *expected* of him, and early expectations are faint.

**Open.** (a) c depends on l, and l on c. In the simplest faint case, with one direction, hearing with a wrong l̂ makes expectations too large by l̂/l, and the write aims at l²/l̂. Small steps then lead to l and a full step overshoots to the other side. I have not shown this for several directions. (b) Whether a learned ψ keeps the proportion that Claim 2 needs. (c) How much of her drawn look survives the limits of the face she shows it with; ε° must be taken from what was shown. (d) Hearing depends on D being right about single moments. A free E could repair a poor D, and this cannot.

## Sources and what was read

**In the repository, in full:** the common instructions, the FF brief, problem-core-operation.md, Report 156, FE1, FE6, CCFE1, CCFE2, CCFE3, FD5. **In part:** brief.md (Goal, Principles, most of the foundations section), Reports 155 to 151, CCFB2 (section 1.3 and around it), CCFD2 (section 2.0 and a little more), CCFD3 (its opening), seamless-interaction.md (most). **Not read:** FE2 to FE5, FD4 and FC1 except through critics; the other files of this round.

**On the web, no paper in full.** Through a page summary with short quotations: [Boruvka, Almirall, Witkiewitz and Murphy](https://pmc.ncbi.nlm.nih.gov/articles/PMC6241330); [Plate, Wood, Woodard and Pollak, "Probabilistic Learning of Emotion Categories"](https://pmc.ncbi.nlm.nih.gov/articles/PMC6586538). Two further searches, on person-specific hidden Markov models for faces and on agents that use their own action noise, gave only extracts and no close match. From memory: Spearman's common factor, autoregressive hidden Markov models, neutral-face subtraction.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
