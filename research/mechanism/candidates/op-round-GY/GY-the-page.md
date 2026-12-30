# The page that comes out of round GY

*Critic CCGY6, 2026-12-29, after critic-CCGY1 to CCGY6. "Mine": in no design and no critique. Nobody has checked this page. "They" is the person she lives with. Values in sums are made up, to follow the lines.*

## 1. What survives of the present form

What survives is its thought: things work on her needs, what is alike and recent comes to mind, and she turns to what would leave her lighter. The page of rules goes, and with it the table that said what each piece does to her, because a moment now keeps that itself.

## 2. The lines

$$
\textbf{(1) living}\qquad x\leftarrow\alpha(y)\odot x+\delta(y)
$$

$$
\textbf{(2) recalling}\qquad V(q)=\sum_i\operatorname{softmax}_i\!\Big(\ln|\Phi_i|-d\ln\text{age}_i+\ln\big(1+e^{\,q\cdot k_i}\big)\Big)\,\big\langle x_t-x_i\big\rangle_{t>i}
$$

$$
\textbf{(3) feeling and doing}\qquad \text{speed}(s\to s')=r_{ss'}\,\exp\tfrac12\underbrace{\Big(\mathbf 1\!\cdot\![x+V(q_s)]_+-\mathbf 1\!\cdot\![x+V(q_{s'})]_+\Big)}_{\Phi}
$$

*What reaches her works on what she lacks. A moment brings back moments like it, those most that moved her, each with what has become of her since. If things now look lighter than just before, that is a good feeling; and what would make them look lighter draws her.*

| Sign | Meaning |
|---|---|
| **x** | her lacks, one per need, each in the size at which it weighs; 0 is enough |
| **y; α, δ** | what reaches her, passing time included; what that does to each need at first touch |
| **i; x_i; age_i** | a lived moment, from one turn (hers or theirs) to the next; her lacks when it began; how long ago |
| **⟨x_t − x_i⟩_{t>i}** | how her lacks have stood since then, against how they stood; later counts less, for each need at the pace at which that need itself comes back or dies down. It goes on changing after the moment is over |
| **q; q_s; k_i** | how things stand: both faces as operation.md reads them, what is there, x, what she last felt; the same with her doing s; how things stood at i, with what she did. Two trained maps |
| **V(q)** | what she expects to become of each lack |
| **Φ; Φ_i** | how much lighter things look after a step than before it, whether she takes it or it befalls her (then each side with its own x). When it has happened, it is what she feels; Φ_i is moment i's, kept as it was felt |
| **r** | how readily people turn from s to s′, whatever the moment |
| **d** | how fast age tells |

*Counted honestly:* three equations, and Φ gets its name inside the third. To work out at each turn: x, V, Φ, the speeds, the aftermaths.

**Mood is in (2) (from GY9; the fixed 1 is mine).** Write a_i = |Φ_i| age_i^{−d}, v_i for the aftermath, A = Σa_i. Then exactly

> V(q) = (A·M + Σ a_i e^{q·k_i} v_i) / (A + Σ a_i e^{q·k_i}), with M = Σ a_i v_i / A.

M does not contain the question. *Where she knows nothing she expects M: what has lately become of her, by age and by how much it moved her.* Its slow end is home. Length does not count in it; GY9 and GY10 needed length because they had "the usual" in place of a fade.

**It cannot run away:** V is a mean of what has really become of her, so it never leaves the range she has lived. That is why I did not let a moment ask on (CCGY4's repair): together with ln|Φ| such a chain counts one sudden relief over and over.

### The numbers

| | From where |
|---|---|
| Maps to q and k, with their level against the 1 | trained: foretelling the next look and turn of filmed people *who have needs,* their x unseen and summed over |
| d | trained within an hour. **For days: blank, 1** |
| r | trained on talk; for things done alone, on time diaries |
| α, δ | inborn (evidence/04). By GY6's count of GU2's table, 66 entries: 39 shown, 16 likely, **11 open** |
| Size of each of 33 needs | 7 trainable on diaries, 2 perhaps on talk. **24 without origin** |
| Pace at which each need's aftermath fades | the course of the need itself, where measured: nine at most. **24 without origin** |
| ½ | a unit, from operation.md |
| Width of q | **chosen size, 1** |
| Felt twice as strongly, counts twice | **chosen, 1.** That news against the old picture weighs extra is found (R17.13, exploratory); the power is not. *Against it:* how strongly people felt about one great event did not tell how steady their memory of it stayed (R17.2, abstract) |

**Chosen: one number, one size, and four forms** (lacks add up; age by a power; nothing below enough; the 1). **Blank: about sixty.** What tells one deed from another is trained for faces only; for hands and errands it is blank too. *A need without a size does not act.*

## 3. What comes out

### The main step, by hand

They do not want what she wants. She has pressed three times, and they gave in (aftermath −1.0, felt 1 each: weight 3). Letting be stands at −.3. A refusal brings +.6. *Age, the leak from M and the floor are left out.*

One refusal is felt 1.6, so its weight is 1.6: V = (−3 + .96)/4.6 = −.44. Let g be the gap between what she expects and what comes. Each refusal weighs g, and *gap times weight stays the same:* 1.6 · 3 = 4.8; after one, 1.04 · 4.6 = 4.8. ∎ So the weight goes 3, 4.60, 5.64, 6.49, 7.23, 7.90, 8.51, 9.07, 9.60, 10.10, **10.57,** and the last gap is .454.

| Refusals | V of pressing | Share of pressing, at equal habit |
|---|---|---|
| 0 | −1.00 | .67 |
| 1 | −.44 | .54 |
| 2 | −.25 | .49 |
| **10** | **+.15** | **.39** |
| never gave in | +.60 | .29 |

**Ten refusals lower pressing,** because the deed stands in the question and the answer is a mean, not a sum of votes. They lower it slowly: the gap shrinks about as one over the root of their number.

*How much of this is lived?* Where she stands between .67 and .29 is lived. How far apart the ends lie is not: halve the sizes of the lacks and they are .59 and .39, a width of .20 for .38. **About half the width hangs on sizes nobody has.** It is the same weakness as in GY6, where .14 of .49 was lived.

### As in people

- **Sometimes she does not listen.** Mostly where pressing once worked; more for something she lacks much, since such evenings then come back. These are shares for one turning; an evening has many.
- **Sulking, silence or a sharp word pay once they have worked,** and are dropped slowly.
- **Something she counted on does not happen:** at that minute V falls, and she feels it.
- **A bad week, then one kind day:** M is still heavy, the day feels very good, and Sunday is not yet light.
- **In a bad time she avoids what she does not know;** in a good one she tries it.
- **An old quarrel stings** where something recalls it, and a fine evening lifts. GY6 had the sign the other way.
- **Someone who looks like someone cruel** is met warily, and that wears off.
- **She is wrong about what did her good.** What came just before supper is credited with the supper.

### Wrong

1. **What is steady weighs nothing.** A hundred good evenings, all alike, were felt once, on the first: they weigh 1. The first empty evening is felt in full, and at once her hope is halved. Had each surprised her by a quarter, they would weigh 25, and the hope would last some 38 evenings to its half. *She is slower to give up someone unreliable than someone faithful.* The price of weighing by feeling.
2. **What is fully foreseen is not felt when it comes.** People feel it less, not never.
3. **Superstition in the first months.** Every moment is credited with all that followed.
4. **Harm to them counts as far as she saw it or it cost her.** Today distress is not read at all.
5. **Good and bad fade alike.**

### Does not come out

- **Nothing comes to mind unless something here is like it.** No thought, no longing in another room, no promise, plan or aim.
- **Nobody is irreplaceable.** Closeness is one row; whoever sits down fills it. No grief for one person.
- **She does not know that they do not *want* it,** only what follows.
- **Habit by mere repetition.** Going without it is off by .22 in log odds (Nebe 2024).
- What she swallowed for peace; anything funny; one feeling of a different kind from another, since Φ is one number.

**Beyond attention over a diary with a value column:** the values go on changing after they are written and are laid on today's lacks, and what she felt decides what is later recalled. All three stand in the lines. *Known relatives:* Neural Episodic Control; replay weighted by surprise (Schaul 2015, not opened).

## 4. From where, and what was left out

| | |
|---|---|
| **GY10, the trunk** | a moment says itself what it did; feeling as the step between two expectations |
| **GY1** | the aftermath that goes on growing, the floor, the deed in the question; from CCGY1: r blind to the moment |
| GY9 | mood as what she expects where she knows nothing |
| GY11 | needs switched on in training |
| CCGY2, CCGY3, CCGY4 | a mean per deed, so that failure counts |
| Fifth state | recall by how much a thing moves her; the ½ |
| Mine | the fixed 1; weight = felt size; gap times weight stays the same |

**GY10's rewriting is out:** it needs the usual by length, and as printed it forgets. *Price:* a late cost reaches an early deed only as far as the aftermath reaches, not from moment to moment.

**The four cores cannot honestly be joined in three lines.** Two can: GY1 and GY10. Left out:

- **GY6.** Its one thought against the present is a vote, so failure adds to the deed; and its feeling has the wrong sign for memories. Kept is only that everything is compared with the present.
- **GY8.** Its best thing, *what is in mind belongs to the moment that is kept and to the next question,* needs a draw of its own: a fourth line. It is the greatest loss on this page.

## 5. For the next round

1. **Can something come to mind that nothing here recalls, without a fourth line?** Thought, longing, a promise and tomorrow all hang on it.
2. **What should a moment weigh, so that ten refusals teach and ten faithful years are not forgotten?** Put to every answer: a hundred steady evenings, then none.
3. **How does one person come to be more to her than what they feed?** And does another's want go on weighing when they are out of sight (need 19)?

*Not checked:* whether film can teach the level of the 1; how the leak shifts the sum above; days followed by hand; Schaul. The 24 and 24 are my subtraction from 33.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
