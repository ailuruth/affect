# GY11. The training: getting to know somebody, turned on herself

## 1. The idea

*We let her foretell, for thousands of filmed people, what each will do next from what that person has lived so far, and we let those people have needs. Then she lives: what she does next is what she would foretell of someone who has lived what she has lived. What in training is getting to know somebody is, in her, becoming somebody.*

**Why the present form needed rules.** In operation.md the wants of filmed people are set to nothing ("R̂ is 0 there"). The only people from whom wanting could be learned are told to want nothing, so all of it had to be written by hand. *Here R̂ runs in the recordings too, in both people.*

$$
\textbf{(1) living}\qquad x\leftarrow\big[\,C\,x+T\,y\,\big]_+
$$

$$
\textbf{(2) turning}\qquad p(s)\;\propto\;\omega(s)\;e^{-\langle b(x+v)\rangle_s},\qquad \omega_I=\operatorname{softmax}_I\!\big(q\cdot k_I/\sqrt d\,\big)
$$

$$
\textbf{(3) feeling}\qquad m\leftarrow m+\mu\odot\big(v_0-\langle v\rangle_s-m\big)
$$

*What reaches her works on what she lacks. The moment calls up what she has lived in moments like it; she does again what she has done there, sooner if it left her lighter. How it goes, against how it used to go, stays with her a while and is part of the next moment.*

| Sign | Meaning |
|---|---|
| x | her lacks, one per need; 0 is enough |
| y | what reaches her, and how it differs from what she foretold |
| C; T | the inborn course of the needs; what a thing does to a lack at first touch |
| I; v_I | a kept piece: something she turned to; what has happened to her lacks since, the clock taken off, later things counting less by a fade g. 0 is the piece now going on |
| q; k_I | W_q(z, x, m) now; W_k(z, x, m) as it stood when I began, and I's age. z is the reading of the situation |
| s; ω(s); ⟨ ⟩_s | something she can turn to; the summed share, and the mean, of the pieces in which she did it |
| b | how heavily lacks weigh: one rising, bending curve per need, added up |
| m; μ | how things go against what she had thought, need by need; how fast that is taken in |

What comes to mind is drawn from ω, what she does from p. operation.md takes p by R̂(s) = ln p(s): its speeds hold e^{½[R̂(s′)−R̂(s)]}, there and back they stand as p(s′) to p(s), so in the long run each deed gets its usual share times p(s).

*Counted honestly:* three lines, seven things to work out (x, v, ω, the means, p, the draw, m).

## 2. State, trained, lived, inborn

**State:** x, m, the pieces. **Lived:** every piece after the first ones; no weight changes while she lives. **Inborn:** C and the signs in T. **Trained:** the rest.

| Number | From where |
|---|---|
| W_q, W_k, with the fade by age | trained |
| the first pieces (what people in general do, and what it brings) and how heavily they count against lived ones | trained; *this weight comes out wrong, section 3* |
| g, μ | trained, for up to an hour |
| b: weight and bend | trained for about 13 of the 38 rows of evidence/04; for the other 25 the mean of the trained ones, which is what the same training gives for a need it never saw |
| C | inborn, evidence/04; several rates are unmeasured |
| T | inborn; signs mostly known, most sizes not. A blank stays blank (GY7) |
| d, and how many first pieces | **chosen: 2.** Sizes, which say nothing about how she behaves |

## 3. How it is trained

**Goal.** Each filmed person is one life. Their store begins with the first pieces alone and fills as the recording runs; further recordings of them continue it. Their first lacks are unknown and summed over. The goal is operation.md's, with R̂ on:

$$
\mathcal L=-\,\mathbb E_{\text{lives}}\sum_{t}\sum_{r}\ln p\big(\text{next look and turning of }r\;\big|\;\text{all that }r\text{ has lived up to }t\big)
$$

Nothing is scored but foretelling. A smile is foretold and never sought.

**This training itself decides what living can change.** Say people differ in some way by variance τ², and one person from time to time by σ². The best forecast after n occasions gives the lived ones the share n/(n + n₀), n₀ = σ²/τ². Where all people are alike, n₀ is endless: no life changes it, as if inborn. Where people differ, a little living outweighs it. *Nobody has to say which of her ways are fixed.* That training over many cases yields this best learner is known (Binz 2023).

**What it cannot decide.** Let the needs be quiet and the moments alike. Then (2) says: take one piece by lot, do the same, lay the new piece beside it. That is Pólya's urn: each deed makes the next like it more likely. Now take someone who never changes, whose fixed leaning we do not know. With one first piece for each of two deeds:

- *Changed by living:* twice the first deed ½ · ⅔ = ⅓; first one, then the other ½ · ⅓ = ⅙.
- *Never changed:* ∫θ²dθ = ⅓; ∫θ(1 − θ)dθ = ⅙.

By de Finetti's theorem they stay equal at every length. **However many people we film, their free doings cannot tell someone being changed from someone becoming known.** (Economists: true and spurious state dependence, Heckman 1978, title only.)

*In numbers.* In 322 ten-minute talks 56.46 % of the variance in laughing lay between people (Wood 2022). So n₀ = .4354/.5646 = **.77 of a talk.** To a forecaster that is right: after one talk you know how much someone laughs. In her it means that her first evening settles how much *she* laughs: after six talks her own share is 6/6.77 = .89.

Only deeds set from outside break the tie. Nebe (2024) told 213 people which of two pictures to choose, one of them four times as often, 600 times over five days. Afterwards they chose freely, and past frequency counted with b = .144 per spread (.008 to .285). By my count of the test trials one spread is √[(24 · .6² + 16 · .3²)/64] = .397, so the pair differs by .144 · .6/.397 = **.22** in log odds. The bare urn says ln 4 = 1.39, **six times too much.**

**What gets in at all.** Of two things she can turn to, let one change a lack by ρ. About the weight of that need, N moments tell roughly

$$
\text{information}=N\;p(1-p)\;\rho^2\;\mathrm{Var}(x)
$$

(p how often that thing is turned to.) *A recording teaches how much a need weighs only if the lack moves while the camera runs and something can be done about it there.* An hour in a studio teaches nothing about hunger, because there is no bread in the room.

| Taught by *(my reading of the rows)* | Needs |
|---|---|
| **An hour of talk** (Seamless Interaction): set off by the other, answerable on the spot | being valued, own will, being able, caring, the new, play, being understood: 7 |
| **A week in one house** (EgoLife: six people, seven days, 266 hours kept) | food, water, company, moving, clean, making: 6, coarsely |
| **No recording I know of** | sleep, breath, pain, illness, touch, desire, losing someone, meaning and the rest: 25 |

EgoLife holds less than it promises. All faces are blurred, nights are missing, and rest was steered from outside: an hour of it after every three, and a prompt for whoever lay about long. I know of no recording that has days, faces and needs together.

**Why the needs must be given.** Behaviour alone does not separate what someone wants from how they go about it: a planner with a goal and the opposite planner with the opposite goal do the same, and preferring simple answers does not help (Armstrong and Mindermann 2018). It takes an assumption from outside. Here: a lack weighs, never pleases, and runs by C. *So giving the inborn needs is no concession. It makes the rest learnable.*

**The weak place of this goal.** People mostly go on with what they are doing. A model that sees the last deed foretells the next one well and need never learn why (de Haan 2019: a driver who brakes when the brake light is on; more history foretold better and drove worse). Then b shrinks to nothing, her needs run idle, and the score looks fine. Nothing in the lines forbids it. One can only look at b afterwards.

## 4. What comes out by itself

*Values are for illustration: b(x) = 2x² for each need, moments equally alike.*

### He does not want what she wants

She wants an evening with him; he has turned away. In such moments she has lived this. *Asked again:* once he came (closeness −.5), four times he turned further away (being valued +.1). *Kept on:* once he gave in with a pained face (closeness −.3, caring +.4), once he left (caring +.4, valued +.3). *Let him be:* four times, nothing.

At closeness 1 there would still weigh: asking (.50 + 4 · 2.02)/5 = 1.716; pressing (1.30 + 2.50)/2 = 1.90; letting be 2. Shares: 5e^{−1.716} = .899, 2e^{−1.90} = .299, 4e^{−2} = .541.

| She… | asks again | presses | lets him be |
|---|---|---|---|
| closeness 1 | .52 | **.17** | .31 |
| closeness .3 | .48 | **.14** | .38 |
| 1, and he has always given in (four times) | .36 | **.43** | .21 |
| 1, and he gave in both times, twice as pained (caring +.8) | .55 | **.13** | .33 |
| 1, and she cannot read that it hurt him | .49 | **.22** | .29 |

So she sometimes does not listen. Here it hangs on how such moments ended with him and what she saw it do to him, less on how much she lacks. *Someone who always gives in teaches her to press.*

**What I put in:** that another's pain raises a lack in her (T, need 19), and the numbers. A no is not in the lines, and that has a price: *a no said calmly, with a friendly face, is nothing to her until she has lived what follows such words.*

### Something that goes badly

A deed has n like pieces that left her at B; one more leaves her at B + δ. Its weight goes from n e^{−B} to (n + 1)e^{−B−δ/(n+1)}. It becomes rarer only if

$$
\delta>(n+1)\ln\!\big(1+\tfrac1n\big),
$$

that is 1.39 after one piece, 1.12 after four, nearly 1 after many. **What goes only a little worse than usual becomes more frequent all the same, because she has done it once more.** Habits that do no good come out of this. That repetition alone counts is shown (Nebe); its size here is too large.

### The empty chair at eight

He has gone for good. A hundred evenings at eight were with him, and the hour calls them up. She turns to the door as she used to; closeness stands, things go worse than she had thought (m), and there is a new piece, *eight o'clock, nobody.* After k such evenings his share at eight is 100/(100 + k): .50 after a hundred, .22 after a year, fast at first and then slowly, as feelings recover after a loss (R10). His birthday has no empty pieces yet, so *on that day he is there with nearly his whole share.* Nobody wrote mourning, or anniversaries.

**What I put in:** pieces do not vanish. **What is not right:** after ten years together and twenty alone the count still says a third. Widowed people say they think of the other once every week or two (R10.11, abstract). A fade by age should mend that, and an hour of film cannot teach a fade over years.

## 5. What comes out wrong

1. **She becomes someone far too fast** (section 3). No finding shows a lasting shift from one ordinary evening (evidence/01, section 4). *More film does not mend it; trials would.* The prompts given to filmed people might serve, but Seamless does not release their order within a session.
2. **She is too well-mannered at first.** Two thirds of the Seamless sessions are between strangers, who probably seldom go over a no. The rest she must live, and only where he lets it happen.
3. **She does not connect what comes late.** g is learned within an hour. That he is cool tomorrow because of a word tonight escapes her.
4. **Breath and pain weigh like being valued.** That is what training honestly gives for needs it never saw, and it is wrong for a body.
5. **What neither she nor people have done** comes only by the scatter of her looks.
6. **Her childhood is borrowed.** The first pieces are grown people's ways; brief.md wants her to begin like an infant. Without them line (2) has nothing to choose from on the first day (GY5).

## 6. How she is changed by living

One way only: a piece is added. She does more readily what she has done before in such moments, unless it left her much worse off, and expects of him what he has done. Each piece is one of ever more, so it goes fast at first and then slower.

*Finding, opened by me:* Nebe 2024, doi 10.1525/collabra.92949, registered beforehand. Being told to choose something more often made people choose it more freely later (p = .039), without liking it better. The frequency was set from outside, so this speaks for cause. It is weak and differs greatly between people (spread .97). *In daily life:* 95 % of the plateau after a median of 66 days (Lally 2010, through R16.1). An urn with one occasion a day gets there at n = 19 n₀, so n₀ = 3.5 days, against .77 of a talk. I do not put 3.5 in: it comes from volunteers who wanted the habit and rated it themselves.

**What does not come out:** getting used to a look, or becoming easier or harder to move for good, except as far as what she expects changes.

## 7. Nearest relatives

- **Attention:** ω is attention over her own past. What follows is not a mixture of values but a choice, weighed by a state that runs on by itself.
- **State-space models:** x and m are one. They alone would have to press all she has lived into a fixed size.
- **Memory networks,** closest **Neural Episodic Control** (Pritzel 2017): a store per action and a similarity-weighted mean, as in (2). There the value is one number, learned from points in a game. Here the piece keeps *what it did to each lack,* and its worth is worked out anew from today's lacks. It is trained on foretelling people and not on winning.
- **Centaur** (Binz 2024): trained on 10.7 million choices by 60,092 people to foretell the next, tested on people it never saw. The training is the same in kind. It has no needs, no face, and no life beyond one experiment.

*The parts are known.* What I did not find elsewhere is needs with a given course inside the forecast of filmed people, and that forecast turned on herself.

## 8. To the last, and most in doubt

**I would defend to the last:** the people in the recordings must be allowed to want something. As long as R̂ is 0 there, every want of hers is handwork, in this form and in any other.

**I doubt most:** that getting to know and becoming may be taken as one. In people one takes minutes, the other months. Whoever trains only on recordings gets the first and calls it the second.

*To the row's question:* an hour of talk teaches how one moment follows from the last, and what being valued, hindered or needed weighs. It does not teach hunger, loss, tomorrow, or how a life changes a person. The needs' course comes from research, her ways from living. **How fast living marks her comes from nowhere yet, except from trials.**

## Sources

*Opened by me, in part:* Armstrong and Mindermann, arXiv 1712.05812 (1, 4 to 6); de Haan, 1905.11979 (1, 3); Yang, EgoLife, 2503.03803 (3, data card); Pritzel, 1703.01988 (3); Binz, Centaur, 2410.20268 (abstract, data, free runs, discussion); Binz, Meta-learned models of cognition, 2304.06729 (1.3 to 1.5); Nebe (copy fetched earlier: task without reward, its results, box 4, discussion). *Through the project's notes:* Wood 2022, 10.1098/rstb.2021.0187; Seamless; R10; R16. *Not opened:* Heckman 1978, 10.2307/20075292. Pólya and de Finetti are textbook knowledge; I checked two draws by hand. *Not looked at:* EgoLife's licence; open diaries in which people say how much they want something, which would show x directly.

*Sites that refused:* none.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
