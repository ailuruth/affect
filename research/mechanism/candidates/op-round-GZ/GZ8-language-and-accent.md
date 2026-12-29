# GZ8. Language and accent: one ground for hearing and speaking

*Designer GZ8, round GZ, 2026-12-29. Prose and equations only.*

## 1. The idea

She hears and speaks over one ground, as people do with their mother tongue: what followed what has worn into her. Read forwards, the ground lets her *hear*: after this look of his the loneliness goes. Read backwards from a need, it lets her *speak*: she is lonely, so that look comes to her own face, or his face to her mind.

**What I took from the field**

- *Nobody pays a child for its accent.* What a need does is open the ear. Infants kept hearing Chinese sounds after twelve sessions with living speakers; the same material on film did nothing (Kuhl 2003, abstract). Babbling changed when mothers answered *it*, not when they reacted regardless of it (Goldstein 2003, abstract).
- *Good and bad are not the size of the mark but what is written.* Here I bend the round's idea. If hurt only made "what was going on then" harder, she could shrink from things but never dread them. Here hurt wears in as deeply as ease; what wears in is *that it hurts*.
**The lines.** *i, j* are places in her, ⁺ is the next moment.

**(1) What goes on**  xᵢ⁺ = ⟨ uᵢ⁺ + Σⱼ aᵢⱼ mᵢⱼ ⟩,  aᵢⱼ = softmaxⱼ( xᵢ · mᵢⱼ )

**(2) What has worn in**  G = G₀ + Σ_past age^(−p) ‖Δn‖ Σᵢ hᵢᵀ ( uᵢ⁺ − hᵢG )

**(3) What she needs**  n⁺ = n + c + [T]₊ − [−T]₊ ∘ n,  T = Σᵢ ( uᵢ⁺ , uᵢ⁺ − hᵢG ) B

| Sign | |
|---|---|
| x | What each place holds (a vector): what comes from him and around him, each need, her own doing, some inner places. All speak one tongue: a smile is coded alike seen or made, plus a mark of whose it is |
| u | What truly arrives. World: what the other part hands over. Need *k*: "lack of k", as long as n is large. Her doing: what she has just done, for she hears herself. Inner places: nothing |
| m | What place j says to place i: xⱼG, that is, what usually follows on it. A need says to her doing and inner places also −xⱼGᵀ: away from what brings this lack, toward what ends it |
| a, h | How much each place listens to each, most to what agrees with what it is saying already; hᵢ = Σⱼ aᵢⱼxⱼ, what it listened to |
| G, G₀ | The ground: what follows what. G₀: before she has lived |
| ⟨ ⟩ | Length at most one: a clear thing drowns what the ground adds, a faint one is filled in by it |
| p, ‖Δn‖ | How slowly wear fades; how much all lacks moved just now, either way |
| c, B | What fills by itself; what the inborn touch of things raises or lowers, one need touching another included |

u⁺ − hG is *what came beyond what was already being said.* It teaches (2) and feeds the needs that live on newness, order and being answered (3). A strict reader may count m as a fourth line.

The sum in (2) is what the ground comes to, not how it is kept: a chain of depths, each levelling with its neighbours, does it without clock or list of episodes (Benna and Fusi 2015, taken over; theirs gives p = ½, mine needs other proportions).

## 2. State, trained, lived, inborn

**State:** x (moments), n (hours, days), the fresh upper depth of G. **Lived:** the sum in (2). **Trained:** G₀, the coding of what arrives, the rate (the size of ‖Δn‖), the social part of B. **Inborn:** c, the signs of B, and in G₀ that pain calls for drawing back.

| Number | From where |
|---|---|
| G₀, coding, rate | trained |
| c | inborn, from the table; not zero only for the nine needs that fill by themselves |
| B, directions | inborn, the table's columns |
| B, sizes: company, being valued or answered, newness | trained |
| B, sizes: food, water, sleep, breath, bladder | physiology |
| B, sizes: about ten others (itch, cleanness, fairness, a home, standing ...) | **unmeasured. Left empty: she lacks these needs until someone measures them** |
| p | borrowed from human forgetting (section 6); sources span .07 to .19, I take .1: **a choice within a span** |
| length of a content; number of inner places | **two chosen sizes** |

**Chosen: three.** The unit of age is none: another unit multiplies all wear alike, and the trained rate takes that up.

## 3. How it is trained

A child hears both sides of a talk and later takes one. On Seamless Interaction (over 4,000 hours, over 4,000 people; abstract read) she sits in one person's seat, then in the other's; her doing place receives what that person really did. **One goal: the square of what came beyond what line 1 was saying, over all places, through whole meetings, with line 2 running.** So G₀ becomes a ground on which *further wear helps*, and the rate comes from how much better the later part of a talk is foreseen once this person's way has worn in.

**Recordings teach** manners, timing, what people do after what, how far they take over each other's ways within one meeting. **They cannot teach** bodily lacks (line 3 starts at a random hour), touch, days apart, p. *What people wanted cannot be seen either;* it is guessed through line 3, and where line 3 is wrong, G₀ blames the wrong lack.

Nothing in the goal concerns his smiles or his time.

## 4. What comes out by itself

### 4.1 She wants him to stay, he does not

Two ways are open to her doing: going on (*q*), letting go (*r*). Say her lack of company *n* says 4*n* q, worn by the times going on was followed by less of it; his no says 2 r, from ordinary manners. Her doing starts empty and listens equally to three places: company, his no, itself (silent).

*n = .4:* company says 1.6 q.
- First moment: q = 1.6/3 = .53, r = 2/3 = .67.
- What agrees with that? Company 1.6 × .53 = .85, his no 2 × .67 = 1.33, itself 0. Exponentials 2.35, 3.79, 1, sum 7.14; weights .33, .53, .14.
- Second: q = .33 × 1.6 = .53, r = .53 × 2 = 1.06; at length one .44 and .90. Third: .26 and .97. She lets go.

*n = .6:* company says 2.4 q. First .80 and .67, then .90 and .43, then .98 and .22. **She does not listen.**

The turn lies at 4*n* = 2. Nobody set it: there her lack times what going on has brought equals what his no has come to mean. *I put in* that pulls add, that a lack pulls, that softmax sharpens. *I did not put in* the following.

- **His no can change its meaning.** She hears herself. Where she has gone on after his no, going on becomes what follows a no. Let his no say 1 q beside its 2 r, at *n* = .4: .87 and .67, then .66 and .75, then .61 and .79: she neither goes on nor lets go, she lingers. With more of it his no comes to say "go on". The habit outlives its use.
- **A no that ends warmly** wears otherwise: letting go, then a kind good night, less lack. Then her loneliness itself comes to call letting go.
- **There are two ways of not listening.** In one she heard and went on. In the other she did not *hear*: a faint, half-smiling no is filled in with what usually came with that half smile, and she answers a "go on" he never said.
- **While set on something she grows deaf to what speaks against it,** a warning from another need included, since places listen to what agrees. I did not want this (section 5).

*What she had to live first:* that going on eased her at least sometimes. Before that only G₀ speaks, and she is as compliant as the average recorded stranger: put in by the recordings, probably too polite.

### 4.2 Someone new

His raised brow has worn in as teasing, strength 1. A new person's means displeasure, −1.

*Much alike* (contents overlap by .9): she first hears .9 teasing. Beyond that came −1 − .9 = −1.9. Learned in full on the new person, .9 of it falls on him: 1 − 1.71 = −.71. **The next day she mishears *him*.** *Little alike* (.1): −1.1 came beyond, his tie loses .11. She hardly mishears the new one and keeps him intact.

So a new place changes the old ways most where it is *almost* the same. The revised speech learning model has old and new sounds that share a category shift together, and a clearly different one can get its own (Flege and Bohn 2021, abstract). For persons half is known: feeling for one face spreads to similar faces (R20.8), and someone resembling a loved person is met partly as that one (R20.7, contested). *That the similar stranger changes how she takes the first* is a prediction; I found no study.

*Put in:* that contents overlap. *Not put in:* that likeness, not strangeness, is the danger.

### 4.3 He is away for weeks

In the evening the lack of company is high. Backwards it calls what used to end it: his face in an *inner* place, and in her doing the turn toward the door. *This is a wish for something absent.*

Meanwhile the evening and the door, read forwards, fill *his* place with him, and nothing arrives. Nothing is also news: what came is *minus* what was being said.

1. **She stops expecting him before she stops missing him.** Each empty evening wears down "evening, door, then him". The tie "his face, then less lonely" is not touched by this, since his face was not there.
2. **Missing fades too, by a second road:** each time his imagined face says "less lonely" and the lack stays, that tie loses a little, in so far as the imagined face is coded like the real one.
3. **When he returns he eases her as before,** for line 3 does not ask the ground. Only the gladness ahead of it has grown smaller.
4. **The old comes back.** A way ten years old, just cancelled by yesterday's opposite, stands at .14 of its first size (3.2 × 10⁸ seconds to the power −.1). So does the opposite, which began at .14/.32 = .44. In a year the old still stands at .14, the opposite at .44 × .18 = .08. .06 is back, nearly half, by itself.

*Honestly:* 4 follows from any chain of depths, 3 from keeping needs apart from the ground. 1 and 2 I did not foresee. They fit the finding that after a loss the bond lasts longest (E10); I know no study of *expecting* against *missing*. For 4: the Queen's vowels went back by about half in old age (R14.7). Against it: with fears, waiting longer does *not* clearly bring more back (R17.5).

### In passing

**A mood,** like an accent, is not something she says but how she says everything: her lacks together with the freshest wear. After a minute wear stands at .66, after a day at .32. Yesterday evening is a slight accent in today, on all that shares a place, an hour or a person with it.

**She catches his ways:** a lack calls what ended it, his smile did, and a smile seen is coded like a smile made. The one tongue is put in; the rest is not. *Speaking* should move more than *hearing*, since what she hears has a real u in it. Students who moved changed how they spoke and not, reliably, how they heard (R14.5).
## 5. What comes out wrong

1. **Deaf to warnings** (4.1). The more a need protests against what she is doing, the less it is listened to. In people a strong protest breaks through.
2. **Dwelling always heals.** An imagined hurt that is not followed by hurt loses its sting. Brooding that deepens a hurt does not come out.
3. **Only what follows within moments is learned.** If something does her good two hours later, whatever fills her then gets the credit. Sleep, a walk, an apology that sinks in teach the wrong lesson.
4. **A slight never passes quietly.** Lacks raised by an event fall only when something touches them. I add no term for it.
5. **No roundabout ways.** Only needs are read backwards, one step. She turns to what brought ease, not to what brings what brings ease.
6. **She has no childhood.** She begins with the average manners of thousands of strangers, an accent too, and never stiffens with the years. The speech learning model agrees; newcomers to a community who later stiffen (R14.8) disagree.
## 6. How she is changed by living

| What the lines do | Finding |
|---|---|
| Wear is fast, then levels: only what is *beyond* the expected wears | New couples' wording: half the remaining distance in four to six months (R14.3); the further from the new vowels, the larger the move (R14.5) |
| Sharing a house is not enough: ‖Δn‖ | Housemates hardly grew alike; the two who fell in love did (R14.1, one pair) |
| Steep fading, then almost flat | Nonsense lists: about .5 left after 20 minutes, .3 after a day, .2 to .26 after a month in three of four men (R17.1). p = .1, age in seconds: .49, .32, .23 |
| The same p elsewhere | Trust in a face: 21 points after 90 minutes, 15 after a week: p ≈ .07. Vowels after half a year abroad: 70 % kept ten months later (R14.6); p = .1 gives (16^.9 − 10^.9)/6^.9 = .83, too much; .19 fits |
| One ground for hearing and speaking | After training in listening alone people *spoke* Korean sounds better, adoptees who remembered no Korean more so (Choi 2017; clear across listeners, not speakers; no untrained group). *Against:* R14.5, unless my reading in section 4 holds |

A power curve is *not* the established law of forgetting (R17.2). None of this was measured on feeling shown in a face.

## 7. Nearest relatives

- **Attention** has three trained matrices. Here one does the work of all three, and living changes it. **Energy Transformer** (Hoover 2023, opening pages read): a recurrent block that slides down an energy. Mine has order in time and a minus sign, so no such energy; I have not shown that it settles.
- **Fast weights with a delta rule** (Schlag 2021, read through its section on the rule): W + β(v − Wk)kᵀ is, in form, the wear in line 2. New: β is how far her needs moved; the fading; needs read the ground backwards to act.
- **Titans** (Behrouz 2024, abstract and parts on surprise and forgetting) is the **nearest**: a memory that goes on learning in use from what surprises it. It wants nothing and does nothing. In mine a surprise that moves no need leaves no mark.
- **State-space models** carry the past in a state that leaks; mine carries it in how the state moves.
- **Pickering and Garrod 2013** (abstract): speaking and understanding interwoven through forward models of one's own acts. Here no second model: speaking *is* the same ground read from the other end.

*New, if anything:* one lived matrix, expectation in one direction and wanting in the other, so that the two can come apart (4.3).

## 8. To the last, and most in doubt

**To the last:** one ground read both ways, with hurt and ease written *into* it as contents and not used as a grade upon it. Take away Gᵀ and she foresees everything and moves by habit alone. Turn ease into one plus or minus, and dread disappears, and with it the difference between missing company and missing food.

**Most in doubt:** the backward reading as the *whole* of purpose. "This was followed by that" is not "this brings that". If ease often came just after she sighed, she will sigh when lonely, whether or not the sigh did anything. People have such habits, but not only these. Second, the gate ‖Δn‖: that needs open the ear is my reading of Kuhl; the abstract names no need.

## Sources

Read in part: Choi, Cutler and Broersma 2017 (10.1098/rsos.160660); Benna and Fusi (arXiv 1507.07580); Schlag, Irie and Schmidhuber (2102.11174); Behrouz and others (2501.00663); Hoover and others (2302.07253). Abstract only: Kuhl, Tsao and Liu 2003 (10.1073/pnas.1532872100); Goldstein, King and West 2003 (10.1073/pnas.1332441100); Flege and Bohn 2021 (10.1017/9781108886901.002); Pickering and Garrod 2013 (10.1017/S0140525X12001495); Seamless Interaction (2506.22554). R and E numbers: the project's readings, not opened again. No site refused.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
