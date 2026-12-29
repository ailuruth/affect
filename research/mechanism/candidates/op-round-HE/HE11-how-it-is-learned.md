# HE11. How it is learned

*"They" is the person she lives with. Values in sums are made up, to follow the lines, unless a source is named. "Mine" means: in no source I opened.*

## 1. The idea

*You cannot see what somebody lacks; you can see how soon they have enough. So she learns people by watching thousands of them until their eagerness wanes, and guessing from that what they had been short of. Then she lives by the same law, only from inside: what had to be guessed in them (what they lack, what they have been through) she simply has, and what was seen in them (what they do) is now for her to do.*

$$
\textbf{(1) living}\qquad x\leftarrow\alpha(y)\odot x+\delta(y)
$$

$$
\textbf{(2) recalling}\qquad V(q)=\sum_i\operatorname{softmax}_i\!\Big(\ln|\Delta_i|-d\ln\text{age}_i+\ln\big(1+e^{\,q\cdot k_i}\big)\Big)\,\big\langle x_t-x_i\big\rangle_{t>i}
$$

$$
\textbf{(3) feeling and doing}\qquad \text{speed}(s\to s')=r_{ss'}\,\exp\tfrac12\underbrace{\Big(\mathbf 1\!\cdot\![x+V(q_s)]_+-\mathbf 1\!\cdot\![x+V(q_{s'})]_+\Big)}_{\Phi}
$$

| Sign | Meaning |
|---|---|
| **x** | lacks, one per need, each in the size at which it weighs; 0 is enough |
| **y; α, δ** | what reaches her, passing time and *what the other seems to lack* included; what that does to each need at first touch |
| **i; x_i; age_i** | a moment, from one turn to the next; her lacks when it began; how long ago |
| **Δ_i** | how far the lacks moved while it lasted, all needs added up without their sign |
| **⟨x_t − x_i⟩** | how the lacks have stood since, against how they stood; it goes on changing after the moment is over, and fades for each need at that need's own pace |
| **q, q_s; k_i** | how things stand, with her doing s; how things stood at i. Two trained maps |
| **V; Φ** | what she expects to become of each lack; how much lighter things look after a step. When it has happened, it is what she feels |
| **r; d** | how readily one turns from s to s′; how fast age tells |

**One change against the page of round GY,** and it comes from my row. There a moment weighs by how strongly it was *felt*. In film a moment is cut wherever a turn or the clip happens to end, and the makers put errors of time or labelling at about a tenth of the pieces. So a weight must not hang on the cut. Split a moment in which the lacks move one way: |Δ| = |Δ′| + |Δ″|. *Only a weight that is linear in the movement survives splitting,* so "twice as much counts twice" is no longer chosen. (Where lacks go to and fro, finer cuts still count for more.)

## 2. State, trained, lived, inborn

**State:** x, the present moment. **Lived:** every moment with its x_i, and what has become of her since. **Inborn:** the course of the needs, the direction of first touches. **Trained:** the maps to q and k, r, d, the sizes of those needs that pass the sieve in section 3.

| Number | From where |
|---|---|
| maps, r | trained |
| d, from a second to forty years | trained by *one lever* (section 3); that one law holds that far is a form |
| sizes of needs | ten on talk, nine on days at home, **nineteen on nothing.** Four of these are made of others: **fifteen blank** |
| pace at which each aftermath fades | the same sieve: **about fifteen blank** |
| first touches | open for eleven, by GY6's count |
| ½ | a unit |
| width of q, number of lots | two sizes for the machine |

**Chosen numbers that shape her: none; two machine sizes. Chosen forms: five** (lacks add up; age by a power; nothing below enough; the 1 in (2); the onlooker's guess, section 3). **Blank: about forty.** A need without a size does not act.

## 3. How it is trained

### What is not seen, and how it is summed over

Every filmed person p is taken to live by (1) to (3). One line stands outside her:

$$
\mathcal L=-\sum_p\ln\;\mathbb E_{\,x_0,\;r_p,\;\text{past}}\Big[\prod_t p\big(\text{next look and turn of }p\;\big|\;x_t,\ \text{all before}\big)\Big]
$$

Nothing is scored but foretelling. A smile is foretold and never sought. All of it is differentiable.

**The lacks are one unknown, not thousands.** What reaches p is on the film, and (1) is linear. So x_t = P_t ⊙ x₀ + b_t, with P_t the product of the α so far and b_t worked out from the film. Whoever knew x₀ would know every lack at every minute. Draw many starts by lot, run each, and let each count by how well it foretells the deeds.

**Few starts are really open.** Only about nine needs fill by a clock; most are raised by something that happens (evidence/04), and in a talk it happens on camera. Slow states, such as loneliness brought along, stay hidden.

**Why the thought of this round suits a stranger's eye.** From the same line,

> x_t − x_i = (P_t − P_i) ⊙ x₀ + (b_t − b_i).

If nothing fed the need in between, P_t = P_i and the unseen start drops out. *What has become of somebody since can be seen from outside, although what they lacked cannot.* If something did feed it, the start counts exactly as far as it was fed.

**Their life before the film** is lent to them: moments of other filmed people, spread by lot over the years they have lived. That gives a lever on d. If life moves a person evenly, the share of the last τ hours in what T hours have left is (τ/T)^{1−d}. No finding shows a lasting shift from one ordinary evening; any trace is far below .06 of the spread between people (evidence/01, section 4). For forty years of waking hours, T = 40 · 365 · 16 = 233,600, and four hours: (1.7 · 10⁻⁵)^{1−d} < .06 gives 1 − d > 2.81/10.98 = .26, so **d < .74.** *The page had d for days blank. Forty years against an hour is the longest lever there is on film, and every adult brings it along.* Setting a spread beside a share is my analogy, and nobody has checked whether film can part d from likeness.

### What an hour of talk tells about lacks

Take a step in which all lacks stay above enough. Then in (3)

> 1·[x + V(q_s)] − 1·[x + V(q_{s′})] = 1·[V(q_s) − V(q_{s′})]. **x is gone.** ∎

So a lack shows in deeds in two places only: in what it brings to mind (x stands in q), and *where it runs out.* If going on is expected to take w off and stopping nothing, the pull is ½·min(w, x): level as long as more than w is lacking, then falling to 0.

- **The level stretch** gives ln r + ½w, together and never apart.
- **After enough** what is left is ln r, the habit.
- **The place of the bend** gives x in units of w.

*Whoever goes on evenly to the end tells nothing about themselves except that there was more than one helping left. Need is learned from people who get enough.* This has been done, with rats. McGrath (2019) ran an unseen fullness along with the recorded bouts and let the readiness to eat again have a part that hangs on fullness and a part that does not. The two came apart because each rat filled and emptied several times. And as here, the *course* of the filling was given beforehand and only its weight was learned.

**The sieve:** a need is learned if, within one recording, it is seen both lacking and met.

| Recorded | Needs whose lack rises and is met there *(my reading of the 38 rows)* |
|---|---|
| **An hour of talk** | being valued, own will, being able, caring, the new, play, being understood; and three nobody thinks of: **breath** (hundreds of rounds an hour, against the wish to finish the sentence), itch, sitting still too long |
| **Days at home** (EgoLife, through GY11; diaries) | food, water, sleep, rest, both toilets, company, clean, making |
| **Nothing** | the other nineteen: pain, touch, safety, one loved person, desire, meaning and so on |

### What the recordings are

*Seamless Interaction:* 4,065 hours in 64,739 pieces of 2 to 10 minutes, cut from one-hour sessions. The time between pieces is not released, nor is their order (through critic CCGY6). So every piece has its own unknown start, and no waning longer than ten minutes can be seen. A piece ends when both agree to move on or the moderator steps in, so *some* endings are chosen, the best evidence of enough there is. A third (1,320 hours) is improvised by actors to a prompt with a set manner. They show turnings without the lack, so sizes are learned from the other two thirds only. People's own notes on what went on in them cover 1.1 hours. They are labels and are not trained on; one can look afterwards whether the guessed lacks go with them.

### From having learned about others to living herself

Nothing is switched. It is one law, with different things known:

| | A filmed person | The one opposite her | She |
|---|---|---|---|
| what is lacked | guessed | guessed | **had** |
| life before | lent | lent, then what she has seen of them | **none; only her own** |
| own pace r_p | guessed | guessed | people's middle |
| deeds | seen | seen | **done** |

- **Strangers' moments do not come with her as hers.** They stood in for a life that was lived and not filmed. She has no such life, so for her they stand for nothing. On the first evening V = 0. *She begins as a body with people's pace, and nobody's memories.*
- **They stay, for guessing others.** Everyone she meets does have an unfilmed life. So she goes on doing in the room what training did: starts by lot, weighed by what the other does. The mean of their lacks is part of y and of q. *She knows a good deal about people and nothing about what becomes of her among them.* (Both sides use what an onlooker would guess; otherwise I guess what you guess that I guess.)

*How that looks in people:* Simonsohn and others (2008) let people play one round after another with new partners and showed everybody everything. What had happened to oneself weighed about twice as much as what one had only seen (72 people). In two further games only one's own counted reliably, although people attended to the others' moves and in the last wrote them down. **They knew, and it did not change what they did.**

## 4. What comes out by itself

### (a) They have had enough and do not say so

She wants another round. Three times they were eager; each round moved her lack by .5 and it has stood at −.5 since. The fourth time they play on politely, flatly, and go to bed early: moved .4, stands at +.4.

*How she notices.* Let someone who still wants stop at a turn with .42, someone who has had enough with .67. Three flat turns are (.67/.42)³ = 3.9 to 1 for "enough". This guess is just what training had to learn. *It comes before any no.*

*What she does with it.* Alike moments count 8.39 (1 + e²), unlike ones 1.14 (1 + e⁻²).

| V of asking | they still want | they have had enough |
|---|---|---|
| on that evening, before | −.50 | −.50 |
| the next evening | (−6.29 + .18)/(12.59 + .46) = **−.47** | (−.86 + 1.34)/(1.71 + 3.36) = **+.10** |
| the next evening, if she could not guess | −.31 | −.31 |

*That evening she asks,* knowing full well: nothing she has lived speaks against it. *The next,* she asks e^{.28} = 1.3 times as readily when they still want to, though they never said a word.

**An outright no,** where pressing worked three times (moved 1, stands −1) and each refusal moved .6 and stands at +.6: V = (−3 + .36n)/(3 + .6n).

| Refusals | 0 | 1 | 3 | 10 |
|---|---|---|---|---|
| V of pressing | −1.00 | −.73 | −.40 | +.07 |
| Share of pressing, letting be at −.3, equal habit | .67 | .61 | .52 | .41 |

*Put in:* that a flat round and a lonely bed leave her heavier, and all sizes. *Not put in:* that an unspoken "enough" comes to hold her back; that knowing it does not do so on the first evening.

### (b) She lacks before she longs

First day, alone, closeness at .8. V is 0 for everything, so Φ is 0 for every deed. She is badly off, and nothing draws her: not the door, not their name. After one evening that took .5 off, turning to the door is drawn by e^{.25} = 1.3. *Longing needs a first time. A need has no object until something has met it.* I had not looked for this. *Honestly:* it follows from giving her no memories, which I decided. Whether infants are so I did not look up.

### (c) She settles as she grows older

With d = ½ the last day's share in her mood is √(1/n): everything on the first day, .18 after a month, .05 after a year, .017 after ten. Nobody wrote a childhood. *She is easier to form than anyone she was trained on, because they had forty years behind them and she has none.*

*Against a finding:* of what sets people apart in self-esteem, the part that drifts keeps .51 of itself over a year at 13, .84 at 18, .94 at 31 (Donnellan 2012, through R23.5). The line keeps 1 − √(1/(T+1)): .74, .77, .82. **Direction right, far too flat.**

### What the new weight does to faithfulness

A hundred evenings, each moving her by 1 and standing at −1; then empty ones, moving her by .3 and standing at +.3. With d = ½, half her hope is gone when .48√n = √(n + 100) − √n, so 1.48²·n = n + 100 and **n = 84.** After ten such evenings it is 8. The page had it the wrong way round: there steady kindness weighed nothing.

### The six faults

*Habit alone:* no, refusals count against pressing. *Time for weight:* no, by the splitting rule; a dull hour weighs what it moved. *Teacher without a sign:* no. *Imagined as lived:* no, a thought moves no lack and weighs 0. *Late effects:* half (section 5, 4). *Blank sizes:* yes, about forty.

## 5. What comes out wrong

1. **What people want all the time becomes in her a habit without wanting. This is the worst.** A lack that lasts the whole hour never bends, and ½w cannot be told from ln r. *Nothing in the score says "want".* Strangers paid to talk want to be liked from the first minute to the last. In recorded talk smiles fill .34 to .40 of the time; without contact it is perhaps .08 (evidence/01 and R31, the latter figure from an unread summary). As odds: .59 against .09, a gap of ln 6.8 = **1.9.** All of that may land in r. Then she smiles over a third of the time in company because people do, whether or not she wants anything, and her own wanting only adds a little on top. *A face that nods because people nod is just what this project is against, and foretelling alone leads there.* Between people it is no better: 58 % of the differences in how often a face moves are the person's own, whoever sits opposite (Kavanagh 2024, through R20.1), and a standing want looks exactly like a lively temperament. More talk does not mend it. Film of the *same* people alone, or after they have had plenty, would.
2. **People hide that they have had enough.** Of 806 people looking back on a talk, 66.5 % had felt ready to end it; only 1.6 % of talks ended when both wanted; partners missed the other's wish by 64 % of the talk's length (Mastroianni 2021, through R28.9). So the bend that training looks for is partly acted away: people go on out of politeness. *Whoever is considerate towards her is read as still wanting.*
3. **The wall between knowing others and being herself is too clean.** Garvert and others (2015) had 27 people learn how patient a stranger was in choices about money. Their own patience moved toward the stranger's (t(21) = 3.06, p = .006), also when the "stranger" was a computer; not when they learned the same choices without putting themselves in anyone's place. *In people, getting to know somebody rubs off.* In her it never does, however long she studies them.
4. **What was done quietly gets little credit.** Leaving them in peace moves her lacks hardly at all, so that moment weighs little, though an hour later they come back by themselves. She learns that it paid, but slowly.
5. **Her first evening is her whole life,** with all its chance.
6. **Unchanged from the page:** the wholly foreseen is not felt; nothing comes to mind that nothing here recalls; nobody is irreplaceable; good and bad fade alike.
7. **She meets places no filmed person was in.** In training each step starts from what a person really did; in living, from what she did. Far from all film, what counts as alike is a guess.

## 6. How she is changed by living

Only by moments, and by what became of her after them. The maps, r, d and the needs stand still. So what she is like on a given day is what she has lived, weighed by how far it moved her and how long ago.

**It rests on Simonsohn 2008** (above): of two equal pieces of news, the one that befell oneself changes what one does more, although one knows both. That is the difference between column two and column four of my table. *What it does not show:* weeks, feelings, faces, or one person one lives with. It was money, in one sitting, 72 and 54 people and a third group. *And it is not fully on my side:* in the first game what was only seen did count, about half. In her it counts nothing, except where another's want reaches her through caring.

**What living cannot change in her,** and does in people: how readily she smiles as such, and how fast she turns. r is other people's for good.

## 7. Nearest relatives

- **McGrath and others 2019,** the closest for the unseen need. *Same:* a hidden quantity with a known course, deeds by chance at speeds it bends, learned from doings alone. *Different:* one need; the rat expects nothing and remembers nothing; nobody then lives by the fitted law.
- **SWIRL** (Ke and others 2025), the closest among learning machines: from ten thirsty mice in a maze it infers unseen wants that change over time, summing over which one rules. There wants are a few *states* one is in, and the change from one to the next hangs on where the animal is. No want fills or is met, so it has no "enough" and nothing at which to stop. Here the hidden thing is a lack that runs by a course, and the reward is no map but what became of them.
- **Attention:** a fixed value is read out. Here the value is a difference that goes on changing, and is laid on today's lack.
- **State-space models:** (1) is one, and summing over its start is textbook. It alone keeps no single evening.
- **Memory networks** (Neural Episodic Control, through the page and GY11): what a thing is worth is told by points from outside.

*New, as far as I looked:* that "since" cancels the unseen start; that a want is learned where it ends; that strangers' moments stand in for an unfilmed life and therefore fall away in someone who has none.

## 8. To the last, and most in doubt

**I would defend to the last:** one law, known from two sides. What training must guess in others is exactly what she has, and no part needs to be handed over, switched on or warmed up. Out of the same guess comes, unasked, that she sees when someone has had enough.

**I doubt most:** r. The whole claim that her face comes from inside hangs on r holding habits only, and by my own sum it holds everybody's standing wants as well. *If this cannot be settled with other recordings, training on talk gives her manners and no reasons.* Next in doubt is that strangers' moments fall away entirely; the finding says half to nothing.

**To the row's question.** *How are lacks summed over?* As one unknown start for each piece of film, by lot. *What does an hour tell?* How soon someone has enough, for about ten needs; nothing about the rest. *What does training get wrong?* It takes what everybody always wants for the way people are. *How does she pass over?* By having nothing left to guess about herself.

## Sources

**Opened by me, each in part:** McGrath 2019, 10.1371/journal.pbio.3000482 (introduction, results, model and inference). Simonsohn, Karlsson, Loewenstein, Ariely 2008, 10.1016/j.geb.2007.03.010 (manuscript from the University of Pennsylvania's repository: introduction, earlier work, experiments 1 and 2; experiment 3 only as summed up in the introduction). Garvert 2015, 10.1016/j.neuron.2014.12.033 (summary, introduction, behaviour, first brain results). Ke 2025, SWIRL, arXiv 2501.12633 (abstract, parts of the method, the maze). Agrawal 2025, Seamless Interaction, arXiv 2506.22554 (section 2, a copy fetched earlier). **Through the project's notes only:** R20.1, R23.5, R28.9, R31, evidence/01, 02 and 04; EgoLife and Neural Episodic Control through GY11 and the page.

**Not opened:** Malmendier and Nagel 2011, 10.1093/qje/qjq004, on how strongly returns lived through long ago still tell in people's choices; it might give d for decades directly. The open copy at www.zora.uzh.ch broke the connection off (no refusal was shown), and the other copy lies on a site of the list. *Sites that refused:* none.

**Not checked:** whether breath against speech can really be read from film; whether d and likeness can be told apart; the ages of the people in Seamless, which were given only by those who wished; any sum over many days by hand.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
