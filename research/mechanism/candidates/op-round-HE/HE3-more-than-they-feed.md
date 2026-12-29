# HE3. More than what they feed

## 1. The idea, the lines, the signs

*When someone comes in, two things happen in her: she expects something of them, and a part of her life answers. What she expects, somebody else can give her too, after a few good evenings. How much of her answers to them, nobody else can give her, except by living as much with her as they did.*

### First: the line as it is

Line (2) of the page can be written exactly as V = (1 − λ)·M + λ·V̄. V̄ is what the moments called up by *this* moment say, M is her mood, and

> λ = Σ a_i e^{q·k_i} / (A + Σ a_i e^{q·k_i}), with a_i = |Φ_i| age_i^{−d} and A = Σ a_i.

λ is *the share of what comes to mind that the now itself brings.*

**What comes out of it unchanged**

- **They touch every need, not one.** An aftermath holds all rows. Supper, sleep, a joke, a fright that passed: whatever grew lighter while they were there is laid to their account. The page lists this as a fault, "after means because". It is also how a person comes to be more than what they feed.
- **Of them she expects them; of a stranger she expects her own mood.** With them λ is large, and M has little say. With a stranger M speaks. After a bad week a stranger is met gloomily and they are not.
- **Nobody overwrites them.** Evenings with a newcomer carry another face in their key, so what she expects of the old one stays.

**What does not come out**

- A mean does not know how many it is made of. If a newcomer does her the same good, V(newcomer) runs to V(them). If he does her slightly more, he is ahead after some evenings.
- The row of closeness is emptied by whoever sits down. With 0 there and the other rows quiet, [x + V]₊ is 0 with or without them. Company cures the loss of them.

So the answer to the row: **the reason it names is right, but it stands in the wrong place.** That so much became of her with them is not in the value. It is in the weight, and the weight is divided away. *The line works out how much of her answers, uses it to tell how far to trust her mood, and throws it away.*

### The lines

Line (1) is the page's. Line (2) reads two things from one recall instead of one. Line (3) uses both.

$$
\textbf{(1) living}\qquad x\leftarrow\alpha(y)\odot x+\delta(y)
$$

$$
\textbf{(2) recalling}\qquad \binom{V(q)}{\lambda(q)}=\sum_i\operatorname{softmax}_i\!\Big(\ln|\Phi_i|-d\ln\text{age}_i+\ln\big(1+e^{\,q\cdot k_i}\big)\Big)\binom{\langle x_t-x_i\rangle_{t>i}}{\sigma(q\cdot k_i)}
$$

$$
\textbf{(3) feeling and doing}\qquad \text{speed}(s\to s')=r_{ss'}\,e^{\frac12\Phi},\qquad \Phi=\Big[\,\mathbf 1\!\cdot\![x+V(q)]_+-\ln\lambda(q)\Big]^{\,q_s}_{\,q_{s'}}
$$

*Check of λ:* the softmax weight is a_i(1 + e^u)/(A + Σa e^u), and σ(u) = e^u/(1 + e^u). Their product is a_i e^u/(A + Σa e^u). Summed, that is λ as above. ∎

| Sign | Meaning |
|---|---|
| **x** | her lacks, 0 is enough. *The rows "one loved person" and "a home" are no longer in it* |
| **y; α, δ** | what reaches her; what it does at first touch |
| **i; x_i; age_i; ⟨x_t − x_i⟩** | a lived moment; her lacks then; how long ago; how they have stood since |
| **q; q_s; k_i** | how things stand, with whom included; the same with her doing s; how they stood at i |
| **V(q)** | what she expects to become of each lack |
| **λ(q)** | how far what comes to mind has to do with now; σ(u) = 1/(1 + e^{−u}) |
| **Φ; Φ_i** | how much heavier things look before a step than after it (upper mark minus lower), each side with its own x. When it has happened, it is what she feels; Φ_i is kept as it was felt |
| **r; d** | how readily people turn; how fast age tells |

*Counted honestly:* three equations. One value more under the same softmax, one term more in Φ, two needs fewer in x.

### Why this is not made up to fit

It would be easy to add "people are irreplaceable". I did something else: I asked what may stand in the table of needs as the *food* of row 10. A particular person cannot be inborn. What is inborn, by research, is not a food but a way of finding one, and it does not ask what one was fed:

- Newly hatched chicks attach to almost anything that moves; being shocked meanwhile bound them to it all the same. Rat pups under ten days learn to *approach* a smell that came with shock, and it can stand in for the mother's (review, Naeem 2022, 10.3389/fnbeh.2022.882464, read in part).
- Newborns worked to hear their own mother's voice rather than another woman's (DeCasper and Fifer 1980, abstract). That what draws them is the known and not the feeding is my reading.

*That what is known eases, whatever it did:* that is the inborn part, and −ln λ says no more. It names no person, no parting, no loss. **Still, it is an addition, and a critic should weigh it as one.** Sections 4 and 5 say what each result owes to it.

## 2. State, trained, lived, inborn; the numbers

**State:** x and the present moment. **Lived:** the moments with their aftermaths and what was felt; so also λ. **Trained:** the maps to q and k, r, d within an hour. **Inborn:** α, δ, the course of each need, and that the known eases.

| Number | From where |
|---|---|
| Level of q·k against the 1 | trained |
| d | trained within an hour; **for days blank** |
| α, δ, sizes and paces of the needs | as on the page; the pairs for "loved person" and "home" fall away, up to four blanks fewer |
| **One e-fold of being answered weighs as much as one unit of lack** | **chosen, 1, new** |
| Felt twice as strongly, counts twice | chosen, the page's |
| Width of q | chosen, the page's |

**Chosen: three** (one mine), beside the page's forms. **Blank: about fifty-six instead of sixty.** "A foreseeable life" may be a third row that goes, since upset order lowers λ too. I leave it in: the table calls it open.

## 3. Training

As on the page: from recordings of two people, foretell each one's next look and turn, needs switched on and summed over. No one is rewarded for anything.

**The recordings can teach** what makes two moments alike, and above all *how much a face counts in that against a room, a topic or a deed.* Everything in section 4 hangs on this weight. Training sees it only where one person meets several others. In a single recording the partner never changes, and then a face cannot be told from the rest.

**They cannot teach** the new 1. A filmed person of forty begins with an empty store here, so their λ is wrong from the first second. Fitted on film, the number would partly mend that error. It would have to come from diaries that say *with whom.* Nor do they teach d for days, or any loss.

Her own store is empty at the start. The person she lives with fills it.

## 4. What comes out by itself

*Made-up values, the same throughout.* Of what she has felt in her life so far, .6 was with them at home, .2 at home without them, .2 elsewhere. The same room gives q·k one point, the same person one point, all else none (e = 2.718, e² = 7.389). Ages are left out.

| Now | Σ a e^{q·k} (A = 1) | λ | −ln λ |
|---|---|---|---|
| with them, at home | .6·7.389 + .2·2.718 + .2 = 5.177 | .838 | **.177** |
| at home, alone or with a stranger | .8·2.718 + .2 = 2.374 | .704 | **.352** |
| with them, elsewhere | .6·2.718 + .4 = 2.031 | .670 | .400 |
| with a stranger, elsewhere | 1 | .500 | .693 |

### (a) The evening she saw coming *(I did not design this)*

They come home, as every day. She has foreseen all of it, so nothing in x + V moves. On the page she feels nothing. Here the step from alone to with them is .352 − .177 = **.175, each time,** because λ is not a forecast but how things are. When they leave it is −.175.

It does not wear out with the years. Were *all* her felt life with them at home, the step would still be ln(.881/.731) = .187.

Then the page's worst fault, the faithful who weigh nothing:

- *Page:* a hundred like evenings weigh 1. Half the hope is gone after one or two empty ones.
- *Here:* 1 + 99·.175 = 18.3. Each empty evening weighs as much as it disappoints, so weight² grows by about 2·18.3 an evening. Half the hope is gone when the weight has doubled: 3·18.3²/(2·18.3) = **27 evenings.**
- *Someone who came every other evening:* he is hoped for at .54, his hundred evenings weigh 58.75, and the hope halves after 1.5·58.75/.54 = **163.**

**So steady kindness no longer weighs nothing, yet the unsteady still binds longer.** Whether that is a fault or human is HE2's question.

*Put in:* that the known eases. *Not put in:* that a foreseen joy is felt and that faithfulness weighs. I had only wanted one person not to be another.

*And nothing can be milked from it.* λ belongs to where she stands, not to what she did. As long as the store stands still, its steps along any round trip add up to 0.

### (b) Somebody else in the chair

They no longer come. A newcomer sits down there.

**What comes to mind.** Weights a(1 + e^u): lost evenings .6·3.718 = 2.231, home without them .744, elsewhere .4; together 3.375. **Two of three things she is reminded of are the lost one.** Suppose their evenings brought −1 and the rest 0; then she expects −.66 of him. An evening two thirds as good as theirs is felt as nothing, and anything less as a let-down. *This much is in the page's line.*

**How much of her answers.** With him in the chair .352, exactly what the empty chair gives. He eases company. He eases nothing of this.

**When does he?** Let m be the felt life with him, in units of all that came before. S = 2.374 + 7.389m, A = 1 + m. Half way from .352 to .177 is .264, so λ = .768:

> 2.374 + 7.389m = .768·(3.374 + 8.389m) = 2.591 + 6.443m, so m = .217/.946 = **.23.**

He must become nearly a quarter of all she had felt before him. *No rate was given: the time it takes to become somebody is as long as the life before was heavy.* Three things follow that I had not looked for:

1. **The first ones bind at once.** After a single evening of her life, with them gives −ln σ(2) = .127, a stranger in the same room .313, a stranger elsewhere .693. What takes a quarter of a life later takes one evening then. *A sensitive period without a clock.*
2. **He takes almost nothing from the lost one.** If they came back at that point, λ = (5.177 + .23·2.718)/(1.23 + 5.802) = .825, −ln λ = .192 against .177 before. Two people do not share one place.
3. **Loss is not a pain that stays.** Only steps are felt. The falls at 18:00 wear off as on the page. What remains is a step that no longer comes.

### (c) She wants them to stay; they want to be alone

Lack of company .4. So far, staying by them has brought −.3; since lately they get up and go, it brings +.3. Letting them be brings +.1. The old weight is 5, and gap times weight stays 3. Three such evenings: 5, 5.6, 6.14, 6.62, so V = .3 − 3/6.62 = −.15. After ten the weight is 9.32, V = −.02. The two columns differ in λ alone: someone she has lived with, and someone new with whom she has had the same few evenings.

*Letting be:* .4 + .1 + .352 = .852 for both.

| Staying has been met so | Loved: weight on her; readiness to stay | New: weight; readiness |
|---|---|---|
| always gladly | .277; 1.33 | .452; 1.22 |
| three times left | .424; 1.24 | .599; 1.13 |
| ten times left | .555; 1.16 | .730; 1.06 |
| never gladly | .877; **.99** | 1.052; **.90** |

*(Readiness is e^{½·difference}, 1 being what is usual in people.)*

**She learns to leave a new person in peace, and one she loves hardly ever,** even where staying has long done her no good. Nor does having had enough of company help much: .177 against .352 remains. What helps is what GY1 found: if they come back by themselves when she lets them be (−.3 in place of +.1), letting be weighs .452, and against .877 readiness to stay falls to .81.

There is a second reason, in the page's line already. An expectation is half undone after about 1.5 · weight/gap refusals. The longer they have given in to her, the longer their no takes. **What makes a person irreplaceable makes their no slow to be heard.** It is the same weight.

*Put in:* every size; that the known eases, hence the .175 between the columns. *Not put in:* that love listens worse than courtesy. *Not checked against any finding.*

### The six faults, briefly

*Habit alone:* −ln λ does grow with number, but it is held. Say ten refused tries raise pressing's own weight from 3 to 10.6 within a life of 50, all with them at home, and doing the same adds half a point to q·k. Then its λ goes from .885 to .892: .004 in log odds, against −1.15 through V. In a place she hardly knows, mere repetition may count for up to ½ ln 2 = .35. *Time for weight:* no. *A teacher without a sign:* **yes, in λ, on purpose;** see 5.2. *The imagined:* not in play. *Late effects:* λ has none; see 5.3. *Blank sizes:* fewer, not few.

## 5. What comes out wrong

1. **A perfect copy would be them.** Same face, voice and ways, same q, same λ. Children differ: they more often refused an identical replacement for the thing they slept with than for a favourite toy, and the authors conclude that such ties do not rest on any perceptible property (Hood and Bloom 2008, abstract). *What is irreplaceable here is a shared past as far as she can tell it, not this one person.* I see no way out in three lines.
2. **She is held by someone who does her harm.** V says heavy, λ says home. The chicks and the pups say that this is how it begins in life; for grown people I claim nothing. It is held to ln 2 = .69 against a perfect stranger, as long as q·k is not negative.
3. **She does not foresee it.** λ stands outside x, so no aftermath carries it. She learns that evenings without them are lonely, never beforehand that *they* will be missing. She cannot fear to lose them in particular. *Put into x, it would be foreseen, and then the evening she saw coming would again not be felt.* One or the other.
4. **A house can be as dear as a person.** In the table: they without the house .400, the house without them .352. What speaks for persons is that faces and voices move her, so that more felt life lies with them. That is all.
5. **Nothing here has too much of the known.** Liking under repeated showing runs as an inverted U for things seen, not for things heard (Montoya 2017, abstract; 268 curves). λ only levels off. The need for the new would have to bend it.
6. **It may be far too small.** At most .69: someone she loves weighs less than a strong hunger. Nobody has measured that ratio.
7. **Longing in an empty evening elsewhere** still needs something that recalls them (HE1).

## 6. How she is changed by living

Moments are added, aftermaths go on, old weights fade. Nothing else.

**How a tie fades.** Let N be the time with them, T the time since, equally felt, with d = ½ (*for days without a source*). Their share of her life is 1 − √(T/(N + T)). It is half when T = N/3, a tenth when T = 4.3N: fast, then ever slower, never quite nothing. **It has no time of its own; it is measured in the time they had.** Seen by a stranger's level it sinks to that level.

| Finding | Here |
|---|---|
| The tie to a former partner fades to about a stranger's level, midpoint 4.18 years after 4.7 together; the margin runs from about 1.6 years to never (R10.1, one asking per person) | the shape fits. T = N/3 would be 1.6 years. *The margin is so wide that this confirms nothing* |
| A new partner made almost no difference to it (R10.1) | fits: whatever is lived thins the old share, a new person no more than anything else |
| Having lived together made a break-up worse, the length of the relationship did not (R10.14); length did not matter for days apart either (R26.10, abstract) | fits: λ asks for the *share* of a life, not for years |
| Friends help the widowed, but do not make up for the partner (R26.10, abstract; 60 and 60) | fits: company and λ are two things |
| Male voles kept their preference for the partner after four weeks apart (8 a group; no change with time, p = .70). Earlier work, seen in this paper: by four weeks, not by two, they can bond anew (Sadino 2023, 10.7554/eLife.80517, behaviour results read) | fits: old and new stand side by side. *Against me:* sibling pairs showed the preference just as much, and nothing here gives a waiting time |

I knew the first four before I wrote. They are no forecasts. **What could refute it:** if ties to a former partner do not fade more slowly the longer and closer the time together was, λ is wrong.

## 7. Nearest relatives

- **Attention** returns the mean and drops the normaliser. **Modern Hopfield networks** (Ramsauer 2020, arXiv 2008.02217, equations 1 to 3 read) show that the two belong together: the softmax read-out is one step down an energy whose main part is −ln Σ e^{q·k}. *Different:* there the energy serves to prove that reading settles, and nobody reads it off. Here a share made of the same sum is felt, and moves her.
- **MINERVA 2** (Hintzman 1984, 1988) is, as I remember it, the closest of all: one probe to all traces gives an *echo content* and an *echo intensity*, the second being familiarity. *Not opened; the open copies lie on sites that refuse.* If I remember rightly, "two read-outs from one recall" is his. Mine is only what the second is for.
- **Grief as learning** (Dulberg, Dubey and Cohen 2026, 10.1037/rev0000567, abstract): remembering is replay that unlearns old habits "so that alternative sources of reward can be found". There a loved one is a source of reward, and healing is finding another. Here that is only the V half. In the other half nothing is unlearned and nobody found; life goes on until it weighs more.
- **Neural Episodic Control** (by GY1 and GY10): a store read by likeness for a score, a mean without a memory of how much stands behind it. **State-space models** fold the past into a fixed size; how much of it answers to *this* face cannot be asked of them. **Memory networks** give back what was said.

## 8. To the last, and most in doubt

**Defended to the last:** the finding about the page. What someone has been to her has two sides, how it went and how much of it there was. A mean keeps the first and loses the second, and only the first can be had from somebody else. That holds whether or not anyone wants my term.

**Doubted most:** that the known eases in *grown* people whatever it did, by one e-fold for one unit. It rests on chicks, pups and newborns. *Take −ln λ out and the page stands as before:* she still expects them and not her mood, and the lost one still sits in the chair; but company cures the loss, and faithfulness weighs nothing.

## Sources and limits

**Opened by me.** *In part:* 10.3389/fnbeh.2022.882464 (section on attachment, figure 3); Sadino 2023 (behaviour results); Ramsauer 2020 (to equation 3). *Abstract only:* Hood and Bloom 2008, 10.1016/j.cognition.2007.01.012; DeCasper and Fifer 1980, 10.1126/science.7375928; Montoya 2017, 10.1037/bul0000085; Dulberg 2026. *From evidence/, not reopened:* R10, R26. *Not opened:* Hintzman 1984, 1988; the voles' re-bonding study (Harbert 2020).

**Sites:** none refused. Europe PMC's service answered several times with server error 500; two requests worked later, two did not.

**Rough or unchecked:** all sums leave out ages except section 6; in (a) and (c) the leak from mood and the λ part of what was felt are left out of the weights; whether the recordings hold enough people with several partners; whether a trained q·k can fall below 0, which would lift the bound of .69.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
