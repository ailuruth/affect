# HB10. Two wants about the same person

## 1. The idea

Every moment she lives is a seed: what was around her, what she did, what it did to her needs. When she lacks something, the moments that once fed that lack wake and pull together; a *want* is a thicket of like moments, which nobody plants or names. So she can want to be near you and away from you at once, not as one lukewarm feeling but as two thickets with roots in the same person, and which one is awake depends on what she is short of tonight.

**The lines**

(1) (u, m̂) = Σ w′ (u′, m′) / Σ w′,  w′ = (m·m′) e^{n·r′}

(2) r = −ṅ = F(n, m)

(3) τ ṁ = [A(o, u, m̂)]₊ − m

| Sign | What it is |
|---|---|
| ′ | a moment lived earlier; Σ runs over all, by the time they lasted |
| n | what she lacks now, one entry per need |
| r | relief: how fast each lack is falling (negative: rising) |
| F | how each need fills, is set off and is fed in people (table 04); inborn. It reads the inborn channels of m: hurt, warmth, a loud voice, a face, being answered |
| o | what goes on around her and with whom, as handed over |
| u | the pull on her body: face, gaze, voice, toward and away. u′ is what her body then in fact did |
| m | what is about her at present, still ringing: many numbers, none below zero |
| m̂ | what comes to mind: the now of the moments that are awake |
| A, τ | trained: how things are coded, how long each rings |
| [ ]₊ | negative becomes zero |

A moment counts by *how much like now it was, times how much it fed what I lack.* Likeness stands outside the exponential, hunger inside. With no lack the exponential is 1 and she does what she has mostly done in such a place: habit. In lack she does what helped.

## 2. State, trained, lived, inborn

- **State:** n (some thirty entries), m (some hundreds), and all moments (m′, u′, r′).
- **Lived:** the moments. Nothing else in her changes for good.
- **Inborn:** F; among the seeds, turning to a face, staying with warmth, drawing back from hurt.

| Number | Origin |
|---|---|
| A; τ, one per channel; a set of seed moments and the hours each counts for | trained |
| Units of needs that show in recordings (company, being valued, own will, the new); they take the place of a temperature | trained |
| Units of needs that never show there (food, sleep, one loved person, fright by someone close) | **one choice:** each is measured by its own ordinary swing in her days, and that swing counts as much as for the trained ones |
| Speeds in F | inborn, table 04. Where it says "blank" or "not shown" I leave them open |

**Chosen: one** (an equality, not a figure). **Open for want of evidence:** how fast most needs of the mind are fed. That is a real gap, not a zero.

## 3. Training

On recorded pairs of people. One is taken as "she"; their earlier minutes, and their other recordings where they exist, are the moments; the goal is to give the highest likelihood to what this person's face, gaze, voice and posture do next. All of it is differentiable, also through the needs. The lacks at the start are unknown and fitted per recording. The partner's smiles, attention and staying appear in no goal.

*Recordings can teach* the coding of people and situations, the ringing, how much a person's own history says beyond people in general, the units of needs that move within minutes. *They cannot teach* hunger, sleep, missing someone, being frightened by someone one loves. Those come from F and from living.

## 4. What comes out by itself

### 4.1 Mix, swing or split? All three, and the lines say when

Two thickets with roots in the same person: near (N hours lived, relief r_N) and away (M hours, r_A). He is here, so likeness is about equal for both. Let y be the share of *near*. From (1):

y = σ(L),  L = ln(N/M) + n·d,  d = r_N − r_A.

If what helped then does the same now, ṅ = −(y r_N + (1−y) r_A), and

L̇ = ṅ·d = −r_A·d − y|d|² = −|d|² (y − y°),  y° = −r_A·d / |d|².

*Each want, by getting its way, wakes the other.* For any number of wants with shares p_i the same step gives

ṗ_i = −p_i ( r̄·r_i − r̄·r̄ ),  r̄ = Σ p_i r_i.

This is the replicator equation, the plainest law by which kinds of living things take ground from each other. I did not write it in: it follows from a softmax over what fed her, plus needs that move. That exponential learning yields this law is known (Mertikopoulos and Sandholm 2016); here it runs within an evening, over wants. It also shows where things end: ½|r̄|² only falls (its rate is minus the spread of r̄·r_i). *She comes to rest where her needs move least.* That need not be where she is well.

**It hovers.** Say closeness-lack rises by 1 apart and falls by 1 near; fright rises by 3 near and falls by 1 apart. Then r_N = (1, −3), r_A = (−1, 1), d = (2, −4), |d|² = 20, r_A·d = −6, y° = 0.30. She keeps a middle distance. But there closeness-lack moves by 1 − 2(0.30) = +0.4 and fright by 4(0.30) − 1 = +0.2: **both lacks climb while she stands still.** If he frightens her by 0.5 instead of 3: d = (2, −1.5), |d|² = 6.25, r_A·d = −3.5, y° = 0.56; closeness-lack −0.12, fright −0.16. Both fall. There are two kinds of standing half way, one that heals and one that wears her out, and the border is drawn by how he is.

**It swings** when body and ringing lag behind. With two equal lags τ, small departures from y° follow λ(1+τλ)² + g = 0, g = |d|² y°(1−y°). The largest value of −λ(1+τλ)² between −1/τ and 0 lies at λ = −1/(3τ) and is 4/(27τ). At the edge of lasting swing λ = iω gives ω = 1/τ, g = 2/τ. So:

- gτ < 4/27: she settles without a sway;
- 4/27 < gτ < 2: she sways and settles;
- gτ > 2: to and fro without end.

In the first example g = 20 × 0.30 × 0.70 = 4.2, in the milder 6.25 × 0.56 × 0.44 = 1.54. |d| is how differently near and away have treated her. **Mild histories mix; fierce ones swing.** Nobody set the border.

**It locks** when near and away relieve the *same* need about equally. A child frightened by the one it runs to when frightened: d goes toward 0, and with it all return to y°. Fright rises and does not tell her which way. Main wrote of an "irresolvable and ultimately self-perpetuating conflict situation". *Two needs can take turns; one need cannot.* That is the sentence I would take away from this row.

**It mixes in the body** when the thickets move different parts. If "away" was mostly looking away, because she could not leave, the blend is: comes half way, head turned. Abused children in day care were seen approaching a caregiver "but then veering off with their eyes or face averted".

*Put in:* that parting makes her miss him and harshness frightens (table 04), and the exponential. *Not put in:* the resting place, the climbing of both lacks, the regimes and their borders.

### 4.2 The one who is sometimes good

Let nearness to him have relieved her fright by +2 in half of the hours and −2 in the other half, on average nothing; being away always by +1. Hours equal. At fright s the near thicket weighs (e^{2s} + e^{−2s})/2, the away thicket e^{s}:

| s | near | away | share of near |
|---|---|---|---|
| 0.5 | 1.54 | 1.65 | 0.48 |
| 1 | 3.76 | 2.72 | 0.58 |
| 2 | 27.3 | 7.39 | 0.79 |

**A little frightened, she leans away from him. Badly frightened, she runs to him,** though leaving was always the better course. In great lack the best hour speaks louder than the average one. And relief can only be as large as the lack before it, so one who hurts and then comforts leaves stronger moments than one who never let her want. In 75 women who had left abusive partners, how extreme and intermittent the abuse was went with lasting attachment (Dutton and Painter 1993, abstract). *I had not designed for this and do not like it. It stays.*

### 4.3 She wants something, and he does not

She would like to be teased, as last night. He turns his face away: not now. What wakes are moments with such a face: those in which she went on, and those in which she let be. Lived first: 1 hour against 3. Going on fed the lack of play and company (c) by 2 more than letting be, and cost 1 of being valued (v), because he sometimes snapped. L = ln(1/3) + 2c − v.

- Not very hungry for it, c = 0.3, v = 0: L = −0.5, share 0.38. She mostly lets be.
- After two empty days, c = 1: L = 0.9, share 0.71. She mostly goes on.
- The same, but feeling small since the morning, v = 0.8: L = 0.1, share 0.52. She half goes on: a look instead of a word.

If he used to laugh and give in, she insists more. If going on ended in his being hurt, the need to care (set off by someone in want, table 04) stands in those moments, and she stops sooner. *Honestly:* that lack raises insisting is put in, by n in the exponent. That it comes out graded and half-hearted, that giving in breeds it and feeling small quiets it, was not. **And a first no, with nothing like it lived, she does not hear as a no:** only the inborn pull of a turned face or a hard voice reaches her.

### 4.4 Calm forgives, alarm does not

A thousand good hours, then a bad night with two hours in which getting away brought relief; near is worse than away by 3 on fright. L = ln 500 − 3s = 6.2 − 3s. On a calm evening she is as she was. Past s = 2.1 the two hours outweigh the thousand: one raised voice and she is another person, and that night comes to mind (m̂). This is the split: two ways of being with him, divided by a lack and not by a wall. Good hours heal through a logarithm: doubling them adds 0.69.

**Against one gauge.** One number, "how much I want him near", keeps L and loses the weights. Someone who means nothing to her and someone she loves and fears then look alike at L = 0. Here they differ: with the lacks high, the smallest change in what wakes is multiplied by n.

## 5. What comes out wrong

1. **A hurt alone pushes nowhere.** A weight can sink to 0, not below. She learns to leave only from having got away once; harm with no way out grows no wish to leave. Infant rats do come to approach a smell paired with shock, but human adults walk out after one blow, and she has only the inborn drawing back.
2. **She cannot see what would feed a lack she has never had.** Rats that knew a signal only for disgustingly strong salt wanted it at once when first short of salt (Zhang 2009). In her, r′ on salt was 0 then, and stays 0.
3. **Nothing fades by time.** Moments get outnumbered, not weaker. Trust in a face fell to about 57 % after a week without contact (E5, evidence 01).
4. **She can only blend what she has done.** New acts enter only through her body, when it mirrors him, or by its roughness. And blends are stored again, so a long life could turn grey.
5. **Late consequences go to the wrong moment.** Relief is bound to what still rings. A lie found out in March soils that March evening, not the one on which it was told.
6. **The swinging is as fast as her body and her ringing.** The to and fro of couples over weeks comes out only if "away" means being gone from the house.

## 6. How living changes her

Only by moments added. From this follows, without more:

- **Long bonds are steadier.** One more hour near moves ln N by 1/N. In 1,741 adults, worry about the partner swung more in newer relationships (Dugan 2024, abstract, by reading R03). Avoidance did not show it; there the design is wrong.
- **New does not erase old.** A fear unlearned in the laboratory was back a day later, d = .57, in 124 people (Chalkia 2020, opened in R17). Here old moments wake with the lack they fed.
- **One night can count** (E11), because relief stands in the exponent and hours only in the logarithm.
- **Some of it goes to others,** as far as they are coded like him.
- **Brooding plants.** A remembered hurt enters the now, touches F faintly like a real one, and is stored again. To keep this from running away, what is remembered must return weaker than it was: a bound on A in training.

*The human side is real.* Someone who alternates harshness and tenderness would bind her more strongly in need than someone who is good to her. This is how the design works, and I report it as such.

## 7. Nearest relatives

- **Attention:** there likeness stands in the exponent; here present lack times past relief does. The values were lived, not computed by weights.
- **State-space models:** line (3) is one. Lines (1) and (2) do not squeeze the past into a state.
- **Memory networks** fetch what is alike. Here the same now fetches something else when she is hungry.
- **Advantage-weighted regression** (Peng 2019) is the closest. It too imitates past acts, weighted by e to the power of what they brought. There the reward is one number, its factor a fixed setting, and the weighting is used up in fitting a policy. Here relief has one entry per need, the factor is *what she lacks at this moment*, and living fits nothing: the same life gives another person at another hour.
- **Incentive salience** (Zhang 2009) lets the bodily state scale a stored value when a cue is met. That is my n·r′ for one cue, without a contest between two wants and without the act's return upon the need.
- **People in conflict.** Near the balance of reward and shock, hand paths became slower and more bent toward the other choice; more to and fro was found in one experiment of two (Garcia-Guerrero 2023). With more mixed feelings partners were both kinder and unkinder, and swung more (Zoppolat 2024, abstract). Hovering and swinging fit; neither tests the borders in 4.1.

## 8. What I would defend, and what I doubt

**To the last:** that a want keeps what it fed, need by need, and is weighed only at the moment of lack. Because of it two wants stay two, each wakes the other, and they compete by the law of living things without anyone having written it.

**What I doubt most:** the exponential in the relief. It gives the one who is sometimes good so much power, and a hurt so little. If people in lack do *not* lean toward the best hour, 4.2 is false and with it the shape of line (1). Close behind: units between needs that nobody has measured.

## Sources and how they were read

*Opened, in part:* Duschinsky 2018, 10.1002/imhj.21689. Duschinsky 2015, 10.1037/a0038524 (quotes George, and Main and Stadtman 1981). Garcia-Guerrero 2023, 10.1177/17470218221087625. Rincón-Cortés and Sullivan 2014, 10.3389/fendo.2014.00033 (smell and shock). Zhang 2009, 10.1371/journal.pcbi.1000437. Peng 2019, arXiv 1910.00177 (four pages). Mertikopoulos and Sandholm 2016, arXiv 1407.6267 (abstract, a few lines).

*Abstract only:* Dutton and Painter 1993, 10.1891/0886-6708.8.2.105. Zoppolat 2024, 10.1037/emo0001340.

*From evidence/:* 02 and 04 whole; 01, R03, R17 in part. *Not opened:* Miller 1944, Main and Solomon 1990. The algebra was done by hand, checked by nobody else, and holds for constant reliefs and equal lags. No site refused.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
