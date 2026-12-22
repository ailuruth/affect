# FL2: how long she stays, and who ends a stay

Designer FL2, round FL, 2026-12-22. Builds on FK2 §3.2, CCFK2 §2.0 and FK5 §3.5. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** A scene ends when its recording ends. A person does not. So the recordings of one session carry the information that a single recording lacks: what is still there after the scene has changed was not held by the scene.

**What comes out**
- **A cut does no harm, a hold does** (§3.1). A recording may stop for any reason that has already shown. Only a scene that *keeps* someone where they are makes ℓ wrong.
- **One recording can never tell a hold from a slow person** (§3.2). Nothing inside it gives the hold away for certain.
- **A session can, without its order** (§3.3). Multiply the stay learned inside recordings by the agreement between recordings, and the share held by the scene cancels.
- **A steady hold spoils ℓ and leaves L alone** (§3.4). The error then sits in 18 numbers. Ties between held things are not safe.
- **ℓ needs a stated reference** (§3.5). At the site with measured faces, two thirds of the recorded *time* is played. If a role leans the numbers in training, someone must say which scenes have no lean. I say the unplayed ones.
- **The three lines stay as they are.** Six assignments, 512 shares. Only the training question changes.

## 1. The operation

These are the brief's lines, unchanged.

$$
\textbf{(1)}\quad \Lambda^r[s,\hat p s]=e^{\,\ell_{p s_p}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{p s_p}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r}\Big),\qquad z^\bullet\leftarrow z^\bullet+a^\bullet\Delta t\,\psi\big(\xi^\bullet,\xi^\circ,c^\bullet,c^\circ\big)
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

**Six assignments:** Λ, c, its divisor p (the forecast), z^•, her place, her look. Recordings use the first four.

**Marks,** as in the brief. *Heard:* a = 1. *Lost while together:* a = 0, the resting face stands in ξ. *Absent:* the same, her table does not hear her own acts, and σ is untrained (`own.time`).

**What changes is the training question,** in two places (§4):
1. In played scenes, and only there, each of the 18 speeds ℓ may stand elsewhere, by a learned **lean**. Unplayed scenes have lean zero. She lives at lean zero.
2. In the seat, each half starts partly where it stood in *another recording of the same session*. The learned share **v** of that is one number per half: *how much of this outlives a change of scene.*

Neither exists in her life.

## 2. What is learned

**State:** 512 shares per person (*how sure*), z^• with its evidence, and for her a place (*which*). **Inputs:** both people's looks in 100 ms windows, and the marks; in training also whether the scene is played. **Output:** the chance of the next look. **Parameters:** the brief's. For training only there are 18 leans and 9 shares v, which are not carried into living.

## 3. What can be shown by hand

**Words.** A condition is *on*. T is how long it lasts on average in ordinary company, whatever ends it: the partner, a thought, a word. λ = 1/T. R is the length of a recording and S that of a session. A speed is learned as turns seen divided by time spent. Call what comes out **T_in,** the stay learned inside recordings.

### 3.1 A cut does no harm

The paper on the recordings names three ways in which one ends: the two agree to move on, someone breaks character to ask about the prompt, or the moderator interjects. The second and third have little to do with anyone's condition. The first sounds dangerous, since people may agree to move on *because* a mood has passed.

**Claim 1.** *If the chance to stop now depends only on what has been shown so far, stopping does not bias ℓ.*
*Proof.* The chance of a recording is a product over windows of (chance of the look, given the past) and (chance of stopping or going on, given the past). The second factors do not contain ℓ. So the best ℓ is the same with and without them. ∎

If the mood passes and *then* they agree to move on, its end has been seen. What does harm is a stop that comes together with an end nobody could see, or that prevents one from being seen.

**The worst case.** On-time per recording is πR, where π is the share of time on. A share π of the recordings end while it is on. So there are 1/R such stops for each unit of on-time. If every one of them hid an end, the true rate would be 1/T_in + 1/R.

| Learned inside, R = 4 min | 10 s | 1 min | 20 min |
|---|---|---|---|
| shortest stay it could hide | 9.6 s | 48 s | **3.3 min** |

*Who ended it?* is therefore no question for quick halves. It is a question for slow ones.

### 3.2 A hold cannot be seen from inside

Let the scene hold a share h of the on-time. In that time no turn can come. Then T_in = T/(1 − h) (CCFK2).

**Claim 2.** *For stays much longer than a recording, (h, T) and (0, T/(1 − h)) give the same recordings.*
*Proof.* After t minutes a stay is still on with chance h + (1 − h)e^{−t/T}. For t ≤ R ≪ T this is 1 − (1 − h)t/T. Only the product (1 − h)/T appears. ∎

For stays shorter than R the curve does flatten. But it flattens in the same way if people differ in pace, or if another half locks this one. So even there it is a hint and no proof.

**A tempting check that fails.** One might look for balance: with a hold, more should be on than the speeds explain. *They always balance.* Let F be the free on-time and G the free off-time, so F·λ_off = G·λ_on. The speeds seen are Fλ_off/π and Gλ_on/(1 − π). Multiplied by π and 1 − π they are equal again. ∎ So a state that fits its own speeds is no evidence that nobody held it.

This is the old difficulty of competing risks. When something else may end the watching, the data do not say how long the thing itself would have lasted (Tsiatis 1975).

### 3.3 What outlives the scene

Between two recordings of a session the participants *leave the role*. They read the next prompt and talk with the moderator. Then another scene begins.

Let **v** be the agreement between two recordings of one session, net of chance: given that the condition was on in the one, how much likelier is it to be on in the other, as a share of the most it could be? *Net of chance* means beyond what the same person shows on other days, and beyond what other people show on these prompts.

**Claim 3 (a bracket).** *If what a scene holds does not outlive it, then*

> **v · T_in ≤ T ≤ T_in.**

*Proof.* What outlives the scene was free, so v ≤ 1 − h. And T = (1 − h)·T_in. ∎

**The order is not needed.** Agreement falls with distance. So the average over all pairs of a session is below that of neighbours, and the bracket still holds with it.

**Claim 4 (the scene cancels).** *Let free conditions pass a change of scene untouched. Then*

> **v · T_in = T · A(T),**

*where A(T) is the average of e^{−gap/T} over all pairs of recordings in a session. The right side grows with T, so T follows, and h is gone.*
*Proof.* v = (1 − h)·A(T) and T_in = T/(1 − h). The product does not contain h. Both T and A(T) grow with T. ∎ *(For a condition that is seldom on. Otherwise e^{−gap/T} becomes e^{−gap/(T(1−π))}, a little smaller.)*

*Example:* nine recordings, one beginning every 4.7 minutes. That is four minutes and about 15 % pause, as the paper describes. The number of pairs at distance d is 9 − d, so for T = 20 min: A = (8·0.791 + 7·0.625 + 6·0.494 + 5·0.391 + 4·0.309 + 3·0.244 + 2·0.193 + 0.153)/36 = 0.50.

| True T | A(T) | T·A(T) |
|---|---|---|
| 4 min | 0.09 | 0.4 |
| 20 min | 0.50 | **10** |
| 60 min | 0.78 | 47 |
| 2 h | 0.88 | 106 |

| T = 20 min, scene holds | T_in | v | v·T_in | Bracket |
|---|---|---|---|---|
| nothing | 20 | 0.50 | 10 | 10 to 20 |
| half the time | 40 | 0.25 | 10 | 10 to 40 |
| nine tenths | **200** | 0.05 | 10 | 10 to 200 |

*The upper end runs away with the scene. The lower end does not move.* It is at least half the true stay from T = 20 min on, for any h.

**What can go wrong, and which way it pushes v·T_in**

| | Direction |
|---|---|
| the next scene covers or ends a free condition | too short |
| the condition fills so much of the day that the day's numbers take it | too short |
| the condition is often on, so agreement net of chance falls faster | too short |
| a chair moved for several recordings, booked as a place | **too long** |
| a role that lingers, or two scenes of one kind | **too long** |
| the stop hides an end after all | T below T_in, and then even the lower end can be too long (below) |

So the lower end is careful except for chairs, alike scenes and hidden ends. *Net of chance* covers alike scenes only as far as other people played them.

**The hidden ends, once more.** What does not outlive the scene was either held by it or ended with it. Agreement cannot tell the two apart. If all of it ended with the scene, the rate is 1/T_in + (1 − v)/R. *Example:* T_in = 20, v = 0.5: a stay of 5.7 minutes. Without the session it was 3.3. ∎ I hold this reading for unlikely, for two reasons. By Claim 1 an end that brings about the stop has been seen before it. And in played scenes the role is dropped, which is a hold and not an end. But it is an argument about people and not a proof.

### 3.4 What a hold spoils, and what it leaves alone

**Claim 5.** *If a hold does not depend on what the partner shows, it lowers ℓ by −ln(1 − h) and leaves L on looks as it is.*
*Proof.* In free time the rate under a look x is e^{ℓ + L·x}. In held time it is zero for every x. What is seen is (1 − h)e^{ℓ + L·x}. ∎

This is good and bad news. *Which* looks move her is learned rightly even from played scenes. But line (1) multiplies: a person learned as staying twice too long is also moved half as often by the same look. **She would be stuck and deaf together.** So the hold also weakens how he reaches her.

**Ties are not safe.** A role often prescribes several things at once. Let half q be on mainly where p is held: h = 0.9 there and 0.3 elsewhere. Then p is seen to leave seven times more slowly while q is on. n learns that q locks p, although nobody's q does this. ∎ This is FK2's crowd (§3.6 there), made of scenes in place of people. The same happens to L if the *partner's* looks go with a role that holds. One lean for all played scenes takes out only the average hold and not this pattern.

*While he simply sits there:* she is in one place until she leaves it, and ℓ alone says when. So a wrong ℓ shows here undiluted. In her table about *him* the same error is mild. If his stays are taken as twice too long, a change in him must show 0.7 nat more before she believes it.

### 3.5 Played and unplayed, side by side

**How much is played?** From the counts and mean lengths in the data notes:
- *The site with released face measurements:* 12,605 recordings of 282 s against 8,795 of 198 s. That is 59 % of the recordings but **67 % of the time**.
- *All four sites:* 1,321 of 4,019 hours, **33 %**.

The paper says that played prompts describe "the roles, stances and emotions" to be represented. It says nothing, in what I read, about how long to hold them.

**What the comparison gives.** With λ equal in both, T_in(played)/T_in(unplayed) = (1 − h_unplayed)/(1 − h_played). So it gives *how much more* playing holds, and never how much ordinary prompts hold. It also mixes in who was there: actors, and strangers only.

**A reference is needed.** CCFK2 lets "other people in the same role" lean the seat's numbers. That is right for faces, which show in every window. For speeds it leaves two things open.
- *Too thin per prompt.* A prompt was used about fifty times. If a mood is on a fifth of the time, that gives some 40 minutes on per role, or **two turns** at T = 20. So leans on speeds can only be learned for large kinds of scene.
- *No zero.* ℓ and all leans can be shifted against each other without any change in the score. ∎ If nothing is said, ℓ settles near the average over all scenes. *Example,* T = 20 min, h = 2/3 in played scenes, two thirds of the time played: the rate is ⅔·1/60 + ⅓·1/20 = 1/36. She stays 36 minutes in place of 20.

**So the zero must be chosen,** and the choice says in whose company she is supposed to live. I set it at the unplayed scenes. *This is our choice, and it is form.* It has a reason: she will live in unplayed company.

Why 18 leans and not one through g on the bare channel? That channel has one fixed pattern over the ways to turn, and it is there for how *people* differ. "Low is held, speaking is not" is a pattern of its own.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people in full view. In each, one of the two by lot sits in her seat, with all numbers as the rest of the same session says. All scenes teach faces, L, n and ν. For ℓ, played scenes teach their own lean, and unplayed ones teach her speed.

**The seat's start.** One *other* recording of the same session is drawn by lot. Let c′_p be the share of "on" there for half p, averaged over it. The half starts at

> (1 − v_p)·(ordinary starting share) + v_p·c′_p.

*Why one and not all?* With one other recording, the best v_p **is** the agreement of §3.3: what is expected of an on-or-off thing, given another, is a straight line with the agreement as its slope. ∎ With an average over eight it would be a mixture of agreement and number. Nothing is taken from the order, only from what is the same in both, as the standing rule asks. The starting shares themselves may lean by the prompt, so that v is not paid for alike scenes.

**Objective.** CCFB2's equation in CCFD2's chained form, nothing added:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(s_0;x)^r\big)\Big]
$$

with s₀ and ℓ as just described.

**What is paid, and how much?** *(upper figures, plain looks)*

| | Pay | *Example* |
|---|---|---|
| v | from the first step for a half that shows, since c′ and the first looks go together already at v = 0 | on a fifth of the time, v = 0.28: **0.034 nat** per seat and recording, some 1,500 in 43,000 |
| the leans | first power of the rate, once the half exists | the 36-minute example: 0.004 nat per minute on, about **145 nat** in all recordings of the first site |
| ℓ itself | the same | some 980 turns in that example, so known to about 3 % |

The first line: 0.2·[0.424 ln 2.12 + 0.576 ln 0.72] + 0.8·[0.144 ln 0.72 + 0.856 ln 1.07] = 0.026 + 0.008. The second: ⅔·(u ln(u/ū) − u + ū) for u = 1/60 and ⅓ of the same for u = 1/20, with ū = 1/36, times about 35,000 minutes on.

**So the score hardly asks for the right stay.** 145 nats over all the data can disappear in the noise of training. That is the plain answer to "how stable is ℓ": *the data know it, but the score barely cares.* It must therefore be protected by what is given and by the choice of zero. Training will not repair it.

**What would training rather do?** Give the hold a home: a silent half meaning "this goes on", which n makes a lock. In played scenes this would be learned at once, and in her it would be a mood without an end (CCFK2 on FK3). The leans remove the average reason for it. A lock that shows up *only* in played scenes should not be believed.

**Beyond a portrait and a slow graded state.** The portrait is given. v is paid for something *between*: not who he is on every day, and not what this scene asks for, but what he carried in. A graded state could carry that too. It could not say whether the thing is still wholly there or has half faded.

**A real absence, in one sentence:** the pause between two scenes is a minute of leaving a role *in company*, so v says nothing about time apart, and σ stays untrained.

**Removal (Principle 5).** *Leans at zero:* the forecast hardly changes, and her slow halves stay longer and answer his looks less often. *v at zero:* a mood the person brings into a new scene is noticed later. *Scenes shuffled between sessions:* v falls to zero. If it does not, it was the prompt or the person.

### What the recordings honestly teach about ℓ

| Stay | What is known |
|---|---|
| under about half a second | nothing. D may carry it, by our choice of ρ\* |
| seconds to a minute | ℓ, within a fifth, whoever ended it |
| a few minutes to about half an hour | a **bracket**, v·T_in to T_in. One value only if conditions pass a change of scene untouched |
| about a session (one hour) | "long". The day's numbers take most of it |
| longer | nothing |

### How should the form say what is open?

Three places are possible.
1. **In σ.** "σ is 1 while together" already contains a claim: that life holds her as much as the unplayed scenes held people. Its true value could lie anywhere up to 1/v. But σ is one number for all halves. Speaking must not become faster because moods were held. *Refused.*
2. **In a new symbol.** A number per way that says where in its bracket a speed lies. No recording could set it. *Refused as length without learning.*
3. **In ℓ, by reading.** The lines stay. For each slow half two numbers are read from the trained operation, T_in and v, and its stay is *reported as a bracket*. She lives at the upper end, which is what was learned. If that proves too sticky, the 18 numbers may be raised by at most −ln v before living, and by nothing outside this range. **I take this.**

Which end to live at is not taught. At the upper end the risk is that she is stuck and answers too seldom. At the lower end it is that she is flighty.

## 5. What could no training result ever show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that unplayed scenes, too, held people | **form.** The zero is chosen. The bracket still shows it, as a small v |
| that a held thing outlives its scene | **assumption** of Claim 3. If roles linger, the bracket is too high |
| that one role holds more than another | **size.** Too few turns per prompt |
| that a stay depends on how long it has lasted | **size** in the lines: a second half can do it. Inside one recording it cannot be told from a hold or from differing people |
| that a condition filling a session is a condition | **law** in effect, as before |
| that people stay longer among friends than among strangers | not forbidden, but averaged. A second lean could say it, and her zero would then belong at *familiar and unplayed* |
| *why* she turns | not in the inputs. She turns as often as people do, without their reasons (FK2 §3.7). Nothing here changes this |

## 6. How it differs

- **Attention, state-space models, memory networks.** *This adds nothing to what they or the three lines can represent.* All of them, trained on the same recordings and then made to live, would take over the scene's hold, and their forecasts would not show it. Here the hold has one address, 18 numbers. A gated state-space model has none, because its fading serves everything at once.
- **Nearest earlier designs.** CCFK2 found the fault and its formula. FK2 found the opposite fault and the same-session seat. New here is that the two kinds of evidence err in *opposite* ways (inside a recording a scene makes stays too long, across recordings too short), so that together they enclose the truth. FB4 and CCFB2 already used other recordings of a session as evidence, for "today".
- **FK5's 570 hours** measured the total time without a turn. By Claim 2 that time is worth only as much as the unknown 1 − h.

**Relatives outside.** Claim 1 is the well-known rule that stopping by what was seen can be ignored. Claim 2 belongs to competing risks (Tsiatis 1975), and the worst case of §3.1 is in the spirit of Peterson's bounds (1976). Hidden Markov models with an end that depends on the state exist, mostly for patients who die or drop out. Alaa and van der Schaar *use* the end as information. Here the end is mostly somebody else's signal. Splitting trait, occasion and situation is the business of latent state–trait models, and recent ones separate fixed from random situations. Economists separate persistence from differing people by several spells per person. **What may be new,** in small steps: the product v·T_in in which the hold cancels, and that it needs no order; that a hold leaves L alone; and that leans on speeds need a declared zero. One search for stays learned from short pieces in unknown order found nothing. That is weak evidence.

## 7. Verdict

**It explains, and changes only the training question.** Three equations, six assignments, 512 shares.

1. **Take:** the leans with their zero at unplayed scenes. It is the smallest cure for the larger fault.
2. **Take if the critics find it short enough:** v in the seat's start. It pays for itself and makes the bracket readable. If it is refused, the agreement can still be read after training, and nothing in the lines depends on it.
3. **A rule for reading:** no stay above a few minutes is given as one number.
4. **A correction:** "who ended the stay" splits into two questions. *A scene that stops* is harmless. *A scene that holds* is not.

**The main doubt.** Whether v measures moods at all. A chair moved for three recordings, or tracking that is off for a while, also "outlives the scene". This is the one common error that pushes the lower end up. A sign: a half whose v is high but which *does* nothing, neither through L nor n nor ν, is more likely a chair than a mood.

**Open**
1. How large h is in played or unplayed scenes. Nothing I read tells it.
2. How much of a condition that lasts part of a session goes to the day's numbers. It lowers T_in and v together. By how much I have not worked out.
3. Whether played and unplayed scenes occur in one session. If so, the same person shows both on one day, and the comparison of §3.5 becomes much cleaner.
4. False ties made by roles (§3.4). I have no cure beyond reading them in unplayed scenes.

## Sources and what was read

**In the repository, in full:** the common instructions, brief.md (as far as the shown foundations section), problem-core-operation.md, the FL brief, Report 162, FK1, FK2, FK5, FK6, the three critiques of round FK, seamless-interaction.md. **In part:** seamless-spec.md (§§1.3 to 4), FI3 (Claim 4 to its end), CCFB2 (§1.3 and the start of §2). **Not read:** FK3 and FK4 themselves, which I know through the critics; CCFD2, CCFE2 and CCFG2 §2.0, whose content I take from the FL brief; all other earlier designs; the other files of this round.

**On the web.** *Read in part, through a page tool that quotes and summarises* (about the first third of the text): [the Seamless Interaction paper](https://arxiv.org/html/2506.22554), for how recordings end, the one-hour session of 5 to 20 recordings, 80 to 90 % active time, and what played prompts contain. Its text and its Figure 1 disagree on the least number of recordings per session. *Search extracts only:* [Tsiatis 1975](https://orenbochman.github.io/notes-islr-py/posts/ch11/tsiatis1975.pdf); [Peterson 1976](https://scilit.com/publications/0b376764d6911e681f7356385ef899f5); [Alaa and van der Schaar, hidden absorbing semi-Markov model](https://arxiv.org/pdf/1612.06007); [drop-out in latent Markov models](https://arxiv.org/pdf/1306.1678); [latent state–trait models](https://pmc.ncbi.nlm.nih.gov/articles/PMC12421706); [Heckman and Borjas](https://www.nber.org/papers/w0857.pdf). **From memory:** that stopping by the seen past can be ignored.

**Taken over without checking:** 43,000 person-recordings; nine recordings per session; the counts and mean lengths in the data notes. **Rough:** a regular beginning every 4.7 minutes; A(T) taken from start to start; "fifty uses per prompt" is 64,619 recordings over 1,292 prompts, and some are used far more; "a fifth of the time on"; all pays assume plain looks and perfect hearing.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
