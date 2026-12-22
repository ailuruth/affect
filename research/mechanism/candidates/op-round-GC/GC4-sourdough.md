# GC4: sourdough

Designer GC4, round GC, 2026-12-22. Algebra is by hand. *Example* illustrates a formula with assumed sizes and is no evidence. "Carried" is the operation in the brief of this round.

**What this can say that the carried operation cannot**

1. **One look does two things at once: it pushes, and it sets how long what is already there will last.** A smile keeps alive what eats smiles. In the carried lines every amount has a fixed lifetime (§3.1).
2. **What wears a mood off can be new looks and not time.** Training decides between the two (§3.2).
3. **What he feeds in her takes the place of something else he could have fed.** Readiness is specific to a kind of look, and kinds compete for the look (§3.3).

**What it cannot say, and this weighs more.** She has no turns, no doubt about him, and nothing of her own accord. With a man who shows nothing, she only fades to rest. So it is **no rival to the carried operation**. Its two ends are old operations in other words (§4), and round FA already had a design close to its middle. What is left over is one small idea, named at the end.

**How it was written.** I wrote the three lines into this file after reading only the operator's texts, the notes on the recordings and the rules. Then I read the carried lines, Report 179 and earlier designs. The lines are unchanged since. The rules already hint at the carried form, so the page was not perfectly empty.

---

## 1. The operation

A jar holds K kinds of small lives. Kind k is present in the amount **n_k = s_k + e_k**: a *seed* s_k that belongs to the person, and what has *grown* on top of it.

$$
\textbf{(1) who eats}\qquad q_k=h\,\frac{n_k\,\varphi_k}{1+\sum_j n_j\varphi_j},\qquad \varphi=\big[\,U P\,(x-c')\,\big]_+
$$

$$
\textbf{(2) what grows, what is thrown out}\qquad e_k\leftarrow\Big(1-d_k-\sum_j q_jR_{jk}\Big)\,e_k+\sum_j q_jB_{jk}
$$

$$
\textbf{(3) what shows}\qquad y\sim\mathcal N\big(\,c+a\odot(y^{-}-c)+P^{\top}V e,\ \Sigma\,\big)
$$

- **x** is the other person's look in this window and **c′** that person's resting face. **y, y⁻, c** are the next look, the last look and the resting face of the person whose jar it is.
- **φ_k** is how well kind k can eat this look. **q_k** is the portion it gets. All portions together stay below one. What nobody eats is left over (the 1 below the line).
- **B_jk** is what a meal of kind j lets kind k grow. **R_jk** is how much of kind k is thrown out when j has eaten. Both are at least zero.
- **d_k** is what is lost in a window without any meal.
- **Marks.** *Heard:* h = 1, d = δ. *Lost while together:* h = 0, d = δ. Nothing is eaten, and guesses do not feed her. *Absent:* h = 0, and d is the operator's `own.time`, which no recording trains.

**Count.** Three equations, **four assignments** (φ, q, e, her look); n is short for s + e. The range d_k + max_j R_jk ≤ 1 is built in, so e never falls below zero.

**In words**

| | Here |
|---|---|
| *Character* | the seed s: which kinds she has, and how many of each are always left in the jar |
| *Mood* | what has grown on it, e: who is many just now |
| *Forgetting* | being thinned: by new meals (R) and by standing about (δ) |
| *A look* | food. Whoever is there in numbers and can eat it, grows |

## 2. What is learned

*In:* two looks of thirty numbers per 100 ms. *Out:* the chance of each next look and, in life, her look. The same law serves both people. Each jar is fed by the other's looks. I take K = 8; that is a size, not a finding.

| Shared by all people | Numbers |
|---|---|
| P, eight ways of seeing and moving a face | 240 |
| U, tastes; V, what each kind shows | 64 + 64 |
| B, growth; R, thinning | 64 + 64 |
| δ | 8 |
| a and Σ (one number each per direction) | 60 |
| how c and s are spread among people | 76 |
| **all** | **640** (at least 8 of them only fix units) |

*Per person, still:* c (30) and s (8), each with a doubt. *Running:* eight amounts, beside the last look.

**Data and objective.** The recordings of Seamless Interaction. Forecast the next look of either person, score it, show it, score the next (CCFB2's equation in CCFD2's chained form). Both are always in view. Nothing else is rewarded. Given c, c′ and s, a jar follows from the other's looks without any chance. So the only doubt is about those still numbers and about how full the jar was when the recording began.

---

## 3. What can be shown by hand

### 3.1 A look is a push and a lifetime

Take one kind that feeds only itself (b for B_kk, r for R_kk). Write g = 1/(1 + Σ nφ) for the share that nobody ate. Line (2) becomes

> e ← (1 − δ + g b φ − g r φ (s + e)) · e + g b s φ.

- The last term is an ordinary **push**, of size b s φ.
- The same look also adds **g b φ to how much of e survives** this window.

**Claim 1.** *The two effects of a look are tied by the seed: push divided by stretching of lifetime is s.*

So s is a temperament with one clear meaning. With a **large seed**, a person is moved at once and evenly, and e fades in nearly the ordinary way. With a **small seed**, she is hardly moved at first, and then it runs.

**There is a threshold.** While e is small and g near 1, a steady look makes e grow by a fixed *factor* per window if bφ > δ. If bφ < δ, it only settles at sbφ/(δ − bφ).

*Example (b = 0.1, δ = 0.01, φ = 1, s = 0.01; crowding left out, so true times are longer).* Then e after t windows is 0.0111·(1.09^t − 1).

| Time until e = 0.5 | Growing jar | Amount with the same fading and a fixed push, set equal in the first row |
|---|---|---|
| from empty | 44 windows | 44 |
| after 10 s in which he shows nothing (e = 0.18) | 11 | 30 |
| after 30 s in which he shows nothing (e = 0.025) | 31 | 42 |

A trace too faint to be noticed still saves about a third of the time. *But a second time that goes quicker is not new:* carried strengths can say that too, because they open the ears. New is only that the amount itself does it, and for its own kind of look.

**It comes and goes differently.** It comes in an S-shape: long unseen, then fast, then full. It goes by plain fading. No mark and no jump is needed for that.

### 3.2 Strength is pace, if time alone wears nothing off

Let Q = Σ q_j be the whole meal, and p_j = q_j/Q the shares of it.

**Claim 2.** *If δ = 0, a look twice as strong moves the jar in exactly the same direction in this window, only further.*

*Proof.* e_k changes by Q·Σ_j p_j(B_jk − R_jk e_k). Each φ_j doubles with the look, so the shares p_j = n_jφ_j/Σ nφ stay the same. Only Q = S/(1 + S), with S = Σ nφ, changes. ∎

Then the jar has no clock except food. A quiet minute leaves it as it was, and only new looks thin it. *δ against R is therefore a question that recordings can answer:* does a mood wear off by minutes, or by what happens next? Both ends are allowed. If δ = 0 wins, she keeps the last mood through every silence, which would have to be known and wanted. Beyond five minutes nothing teaches it.

### 3.3 When can the same look leave her in two different moods?

**Claim 3.** *If every meal thins kind k alike (R_jk = R_k for all j), there is exactly one resting jar for each steady look, whatever B is.*

*Proof.* At rest n = s + M n, with M = (1 − Q)(δ + R Q)⁻¹BᵀΦ, because g = 1 − Q. All entries are at least zero and s > 0. So M n lies below n everywhere, M has a spectral radius below one, and n = (1 + M + M² + …) s. Every entry of M falls as Q rises, so n falls too. But φ·n = Q/(1 − Q) rises with Q. So only one Q fits. ∎

**Claim 4.** *If kinds throw each other out more than themselves, two moods can stand under the same look, and whoever came first stays.*

*Example.* Two kinds eat the same look equally (φ = 1). b = 0.1, δ = 0.01, own thinning 0.05, thinning by the other 0.2, tiny seeds. With kind 1 alone, rest asks 0.1 = 0.01(1 + n) + 0.05n, so n = 1.5 and q₁ = 0.6. A trace of kind 2 then changes by 0.1·0.4 − 0.01 − 0.2·0.6 = **−0.09** of itself per window. It cannot get in. By symmetry the same holds the other way round. With small enough seeds both rests persist, slightly moved. ∎

So "what he fed her first decides what she makes of the same face now" is possible, and training can refuse it by making R alike down each column.

**He is resting and shows nothing.** Then φ = 0, nothing is eaten, and *every* mood fades by (1 − δ) per window, also these two. No mood holds itself up without him.

**He simply sits there with a pleasant face.** If she counts that face as his resting face (c′), it is no food. If she does not yet, it is a steady meal. She then settles, and a fixed push would have shown the same face. Only *how* she got there, or two different rests, could tell the jar from a level. Here this design says almost nothing new.

### 3.4 Two jars that feed each other

Let both people be alike, one kind, and let what one shows feed the other by φ = γe once the face has followed. Without crowding, e grows if

> bγ (s + e) > δ.

**A shared smile catches fire when seed plus mood pass δ/(bγ).** So a mood that is already there can replace temperament, and the reverse. Crowding stops the growth at a finite height. *The bad side:* nothing in the lines ends it except camera grain, another look, or a kind that eats the same looks, is fed by the first and throws it out. Such a successor can be learned (B off the diagonal together with R). It is not there by form.

### 3.5 Does she forget?

- *In silence:* yes, by at least δ per window, if δ > 0.
- *Under the same looks of his:* **not surely.** While two jars are nearly empty, the difference between them *grows*, by 1.09 per window in the example. By Claim 4 it may never close. This breaks our rule that a difference in state must fade in every window under equal looks. It breaks it on purpose: the growing difference *is* what lets yesterday's food decide what becomes of today's.
- *Her own look never enters her own jar.* So "both looks given" and "she lives and he does not answer" are the same case here.

---

## 4. What it is in other words

- **A full jar is Bayes.** Let each kind feed only itself with the same b, all thinning equal r, δ = 0 and seeds negligible. The total goes to N = b/r. There each share P_k = n_k/N changes by Q r·P_k(φ_k/φ̄ − 1), with φ̄ = Σ P_jφ_j. With Qr = 1 this is Bayes' rule, with φ as the likelihood; below that it is a cautious version of it. The kinship of selection and Bayes is known (Shalizi 2009; Harper 2009). **In this corner "how much of her is this" has quietly become "how likely is this", and the design adds nothing.**
- **An almost empty jar is a selective state-space model.** With Σ nφ small, line (2) is linear in e, with a fading that depends on the input. This is the class of Gu and Dao's Mamba. What is added is the tie of Claim 1.
- **Attention.** Line (1) is attention with tastes as keys and the look as query, but each slot also bids with *how much of it there is*, and may leave food uneaten. Line (2) writes the result back into the amounts that will bid next time. Attention has no such return. A memory network stores contents; this stores only who has grown.
- **Switching models** have places that turn at once. Here nothing turns at once.
- **Earlier designs here.** *FA2* had kinds that compete, exclude each other and follow one another. Claim 4 and the successor in §3.4 are its ideas again. It holds a fixed total in every population, so it cannot say "little of anything", and its seed is the same for all people. *P5* and *F8* of the first rounds took jars from ecology with rests that solve an optimisation. They read the community that survives, where this design lives in the time before. *EZ2* has mutual quickening inside a fixed total. *GB4* let his looks set the lifetime of strengths. There one pace serves all strengths, and a steady look's resting place does not move. Here each kind has its own, tied to the push, and the resting place does move.

I found no trained layer of exactly this form in a short web search. That is weak evidence.

## 5. What would training pay for first?

1. **The plain push** (b s φ through V). It has a slope from birth if s, U, B and V start at ordinary, unequal sizes. It will first learn talk: a partner's moving mouth foretells a listening face.
2. **Fading** (δ), which any slow state earns.
3. **The stretched lifetime.** Hold the push fixed and make b larger and s smaller. The forecast then changes in first order, by gbφ·e. So there is a slope wherever a past look and a present look *together* foretell more than their sum. But it is paid only for this remainder. *If people do not have it, s grows large and b small, and the jar becomes an ordinary fading amount.* Recordings can therefore refuse the main idea.
4. **Unequal R** last. It needs two kinds that eat the same looks in the same scene.

**Who else wants the seat?** A partner who has smiled for a while in a merry scene will go on smiling for reasons both share. This looks exactly like "a smile keeps her smile alive". No recording of the two people alone separates them, and here the mistake enters the *lifetime* of her mood, not only its height. Turn-taking and the room bid before the idea does. I cannot give the pay in numbers by hand.

## 6. What the form decides and no training can refuse

- Her state moves **only** by what the other shows. Every movement she makes for reasons of her own is booked as noise, or falsely as his doing.
- Everything that grows does so from above: e ≥ 0. A look can make a kind fewer only through another kind's meal, never below the seed.
- Kinds eat one side of a direction (the bracket [ ]₊). **Camera grain therefore feeds a little always:** grain of width ω along a taste gives on average 0.4·ω of food in an empty look. So silence is not quite silent. The mean of it can hide in the resting face, but the faster growth it lends stays. A learned smallest crumb would cure it, and Claim 2 would then hold only for looks well above it. I have not put it in.
- What a real absence does is left entirely to the form: without food, fading at a speed nobody trained.

## 7. Her character, under either answer of the operator

**If he may not change it (as now):** s is fixed. He decides who is many in her this evening, never what stays in the jar. A kind with almost no seed stays a side of her that he can wake, slowly, each time anew. After a year she is moved by the same law as on the first day. This is the carried answer too, in one vector of eight numbers.

**If he may:** the baker's own way would be that some of today's jar becomes tomorrow's seed, s ← s + ε(n − s). **By this form it could only go up.** Since n ≥ s always, every evening makes her easier to move and none makes her harder. A character that only opens is not a neutral choice. It would need a loss of its own beside the gain, and then a rest that no recording can teach, since the recordings have no dates. So the jar gives a natural *place* for the change (which kinds are kept), but no safe law for it. The question stays the operator's.

## 8. The two operations side by side

| Sentence | Jar | Carried |
|---|---|---|
| "His smile keeps her smile alive, as well as raising it" | yes, for every amount | only for *things*, whose speeds hear him; not for amounts |
| "It wears off by what comes next, not by time" | yes, learned | no for amounts (GB4 waits in reserve) |
| "What he woke first keeps the other out" | yes, by kind | through things that hinder one another; not as readiness, which is general by form |
| "The second time goes quicker" | yes | yes |
| "She turns, at once" | no | yes |
| "He may be amused, or only polite" | no: there is no doubt about his state, only about still numbers | yes; this is its core |
| "Something in her came up by itself" | no | yes |
| "A quiet man's smile counts as a full one" | no | yes |
| "He left her graver than she was, by a look she turns down" | only by a kind that shows gravity | yes, amounts have both signs |
| "She certainly forgets, under equal readings of him" | in silence only | nearly, as argued there |
| Length | 640 numbers, 8 running | about 1,958, some 2,550 running |

The jar is short mostly because it leaves these things out. Adding places, doubt and her own chance would bring back the carried operation, with one term more.

**What I would keep.** One sentence: *a look that pushes an amount may also stretch that amount's lifetime.* In carried terms, that is one number of free sign for each ear and passing lifetime. The carried form fixes this number at zero, and nobody has decided that. Its cost is known in advance: the proof that nothing passing holds itself up, and "it goes exactly as it came", would both need his looks held equal *and* a bound on the number. I do not propose it for the lines now. It belongs beside GB4 in the reserve.

**Main doubt.** That a mood lives longer under looks that suit it may be only the shared scene, and nothing in these recordings can tell.

**Sources.** Seen as abstracts or search extracts only: Shalizi 2009 (arXiv 0901.1342), Harper 2009 (arXiv 0911.1763), Gu and Dao 2023 (arXiv 2312.00752), Landis et al. 2021 on sourdough starters (eLife 10:e61644: interactions between microbes shape who lives together). Read only in their opening sections: FA2, F8, P5, EZ2, GB4. The critiques of round GB I know only through Report 179.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
