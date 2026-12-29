# HA9. Playing against oneself: one player, several chairs

*Round HA, 2026-12-29. Written without reading the older form. Design only.*

## 0. What the players taught

- **People do not go deep.** In a game made to invite it, 74 % of 108 students stopped one to three steps from the obvious move (Arad and Rubinstein 2010). Across many games 1.5 steps fits (Camerer 2004, abstract).
- **They play on instead of nesting.** Eyes on a small two-player game first run forward, my move, your move, mine, and jump back afterwards (Meijering 2012, 23 people).
- **Strong players recognise.** De Groot's grandmasters searched no deeper than club players; they saw more at a glance (seen in Cowley's thesis).
- **The weak let the other play what suits them.** Five masters found the reply that ruins their own plan more often than five novices (1.07 against 0.40, one-sided p = .03), and only on boards of a kind they knew (Cowley; very small).
- **Playing only against oneself makes a poor partner.** Programs trained so play well with themselves and badly with people, because they expect the other to be like them (Carroll 2019).

*So the other within need not be a model inside a model. The player walks round the table and plays from the other chair, with the same hands and what they have seen done from there.*

## 1. The idea and the lines

**To a friend.** There is one player in her and several chairs: hers, and one for everybody she lives with. In his chair she plays with the same skill, but from his place in the game and with his lacks as she has them, and he sees what she is about to do. When he is there, what he really does takes the place of what she had him do; when nobody is there, the game goes on.

For every chair *a*, at every beat:

**(1)** x_a = Σ_j softmax_j( h_a·k_j + n_a·r_j ) v_j

**(2)** (x̃, h̃, ñ)_a = (x, h, n)_a + G( o_a − ô_a )

**(3)** h_a⁺ = F( h̃_a, x̃_a, {x̃_b} ),  n_a⁺ = N( ñ_a, {x̃_b} )  over all other chairs b

| Sign | Meaning |
|---|---|
| a, b | chairs: she; each person the seeing part can tell apart |
| x_a | what the one in chair a is *about to do*: a point in the space in which the seeing part describes people's doings, with *how long until it is done* as one of its parts |
| h_a | how the game stands from chair a |
| n_a | the needs in chair a, one number each, 0 when met |
| j | every move ever made in any chair; before those of her life, a trained stock ("the book") |
| k_j, v_j, r_j | of move j: the standing h of the chair that made it; the move as it turned out (x̃); by how much each need of that chair fell from this move to its next |
| o_a, ô_a | what shows of chair a from outside, and what of (x, n)_a would have shown. For him: his doing, not his needs. For her: her body's own readings (food, water, sleep, warmth, pain and the like). Where nothing shows, the term is absent |
| G | what shows takes the place of what was played; what does not show is moved by the surprise as trained |
| F | how the standing changes: attention over the other chairs' moves, then a gated step. Trained, the same in all chairs |
| N | how the needs run in people. Given, the same in all chairs |

Handed back to the face: x̃, h̃ and ñ of her own chair. A move that is done becomes one more j. This stands in the table because it says what j is; whoever counts it as a fourth line has a case.

**Three things to see.** *One stock:* all chairs draw on the same moves; his are near to his chair only because they were made from places like his. *No curtain inside:* chairs see each other's intention, not needs or standing. *The mirror:* he is corrected where he can be seen, she where she has an organ. Hunger has one. Being valued has none.

## 2. State, trained, lived, inborn

| | |
|---|---|
| **State** | h, n, x of every chair |
| **Trained** | F, G, the book (its k, v, r), the first h of a new chair. The scale between "like this" and "this helped" lies inside k and r |
| **Lived** | the moves j. Nothing else. No trained weight moves after training |
| **Inborn** | N: which needs fill by a clock, which are set off, what feeds them at first touch |
| **Chosen in the lines** | none |
| **Chosen outside them** | **two sizes,** the width of h and the size of the book, to be set by how well held-out recordings are foretold. The beat is the recordings' own |
| **Missing** | the speeds inside N for which the table of needs is blank or open, at least 12 to 14 and 22 to 29. *Without a source, whoever fills them in chooses numbers. I do not* |

One thing is a decision though not a number: what shows is believed wholly.

## 3. Training

**On** Seamless Interaction: 4,065 hours, 4,284 people, both sides recorded, hour-long sessions of pieces of 2 to 10 minutes, strangers and familiar pairs. Each person is a chair; nobody is marked as "she".

**Goal:** from each chair, foretell what that person does next and when; the error is measured against the recordings' own spread. *For stretches as long as the turns in the recordings themselves, one person's record is hidden.* The one within must then go on alone, and is compared when the record comes back. Moves already made in the session count as lived. N stays fixed while the rest is fitted.

**Can be learned:** the lengths of turns and waits; how one goes on when the other falls silent; how a surprise in someone's doing should move the guess of what they lack. The scale of want can be learned only from needs that move within an hour: sameness, being answered, a slight.

**Cannot:** hunger, sleep, a day alone, one person known for a year. The body comes from N, the rest from living. No term of the goal looks at his smiles, attention or time.

## 4. What comes out by itself

### A. She wants something and he does not

She wants him to stay and talk; he has just said no. Take two needs, company and being valued, and two kinds of remembered move that fit the place equally well: *go on* with r = (2, −2), because he often gave in and was sharp; *step back* with r = (0, 0.5). Let being valued stand at 0.2.

- *Company at 1.* Go on: 1·2 + 0.2·(−2) = 1.6. Step back: 0.2·0.5 = 0.1. Share of going on: 1/(1 + e^(−1.5)) = **0.82.**
- *Company at 0.1.* 0.2 − 0.4 = −0.2 against 0.1. Share 1/(1 + e^(0.3)) = **0.43.**

These shares are not chances. x is the mixture itself: a firm step at 0.82, a wavering one at 0.43.

Now the other chair. Before she has moved, he within sees her about to go on and turns hard, if he has been that way with her. Through F this changes her place: the moves that fit now are those made *when he was already turning hard*, and there going on brought (0, −2). The sum is −0.4 against 0.1, share 1/(1 + e^(0.5)) = **0.38,** though company still stands at 1. If in such places he softened, r = (2, 0): 2 against 0.1, share 1/(1 + e^(−1.9)) = **0.87.** She goes on, and does it more firmly.

So whether she listens depends on how much she lacks, on what became of it with *him,* and on whether the look from his chair comes before her move is due. Early on, when little has been lived with him, his chair is filled from the book and from her own moves: he within wants what she wants, like the novice's opponent, and the first real no hits hardest.

*Only put in:* that she goes where want was eased (n·r), and the values above, which I picked to show the working.

### B. Brooding does not change him in her; it sets him

She is alone, and he within goes on. Let the moves that fit a place have total weight W and mean m. He plays m there, and it becomes a new move with some weight w. The new mean is (W·m + w·m)/(W + w) = **m.** At one and the same place, going over it a thousand times changes nothing. But a real move u of weight 1 now shifts the mean by

(u − m)/(W + R + 1),

where R is the weight of what was gone over. Say W = 4 and he was cool, m = −0.5. He comes back warm, u = +1. Without brooding: 1.5/5 = 0.30. After brooding with R = 16: 1.5/21 = 0.07. While he is there she sees him as he is (line 2). But the one she carries into the next evening has hardly learned from it. *She has made up her mind about him, and no line is for that.*

This came from the algebra and I had not aimed at it. **It is half right about people.** Chess players who settle for the familiar move go on looking at it, though mostly not when it is a plain blunder (Sheridan and Reingold 2013), which fits likeness and outcome in one sum. But 49 people who imagined meeting acquaintances came to prefer those with whom they had pictured pleasant things (Dabas 2025). In my lines that comes out only as far as the played scene eases n more than such moves used to.

### C. His no becomes hers

Someone wants something of her, and she is tired. She has hardly ever been in this place; *he* has, whenever she wanted something of him. Say ten moves of the book fit with likeness 0 and five of his with likeness 2: his share is 5·e²/(5·e² + 10) = 36.9/46.9 = **0.79.** Her first own no is four fifths his: his way of looking away, his wait before he comes back. And she will do it to others as well.

*Put in:* that all chairs draw on one stock. *Not put in:* that refusing wanders, and to the place where she is the one asked. I opened no study that shows this for people.

### Beside these: the one within is fainter

For any mixture, |x|² = Σ_j s_j|v_j|² − Σ_j s_j|v_j − x|², with s_j the shares. Where she does not know what he would do, his moves cancel and the one within has hardly a face. Turning toward her at a half and away at a half gives 0. So he within feeds N less than he himself does, and least where he is unpredictable. *Nobody set a rate for imagined company.* Where a need has an organ, the reading puts imagining right at the next beat: thinking of soup does not fill her.

## 5. What comes out wrong

1. **She is never disappointed that he does not come.** He within comes at seven, because he always did. No outside shows him, so line 2 is silent, and in her he has come. Correcting him by the empty room would drive him out of her whenever she is alone. The lines cannot tell *not here* from *not seen,* nor someone dead from someone at work. I found no way out and add none.
2. **The one she knows by heart is as good within as in the room.** If all fitting moves agree, |x| is not reduced, and he feeds her company as if he were there. Only sameness (need 20) works against it. That is a hermit, not a person who misses someone.
3. **One terrible evening weighs as one move.** After a hundred kind ones in such places, he within shifts by about 1/101 of the way. Her own moves shift more, through a large negative r, but only while the need for safety is up. In people one occasion can change how a feared thing is met (E11).
4. **No one is the loved one.** N is fed by any warm face. What is his alone lies in the moves made with him. Somebody who eased her more would take his place without a trace of parting.
5. **His giving in teaches that his no is an opening.** Nothing stands beside this except what his face stirs in her own needs (caring, being valued). Where these are quiet, she goes over him calmly.
6. **Levels.** People stop after one to three steps. My rounds stop when the move is due, perhaps after dozens of beats. For *one* chair whose move is fed back as its question, such steps are proved to settle, often after one (Ramsauer 2020). For two chairs answering each other nothing is proved; she may waver until time is up.
7. **Mood is not secured.** It can hold itself: a low standing finds moves made in low places. How long rests on F, which has only ever seen an hour.

## 6. How living changes her

Only by moves added. What follows, and what it rests on (all opened by the earlier readers):

| Comes out | Finding | Fits? |
|---|---|---|
| Much at first, then less and less: a new move shifts a place by 1/(W + 1) | habit and trait change are fast and then level off (E7, R02) | the shape, yes; the time, unknown |
| The old is not erased. A new way lies beside it and holds where it was lived | imitation retrained in one setting fell from 26.9 to 12.6 ms there and not reliably elsewhere (R13.3); unlearned fear returns after a day, d = .57 (R17.5) | yes |
| What was lived with one person spreads to those who resemble them, in step with likeness | trust and distrust, FeldmanHall 2018 (R13.11) | yes |
| Trust sits with the one person | seen; but about 57 % left after a week without contact (R13.10) | **the loss does not come out.** Nothing fades here, it is only outvoted |
| After years in the same places she can hardly be moved; in a new place she is as open as on the first day | much stays: mimicry .5 with itself over two years (01) | too stiff, I think |

The size of change over months cannot be told from the lines. It depends on how finely F tells places apart.

## 7. Nearest relatives

- **Self Other-Modeling (Raileanu 2018),** the nearest. An agent runs *its own* policy from the other's side and looks for the goal that would explain what the other did. The same walk round the table. Different: there the other is a guess about a goal out of a short list, a tool for the agent's next move. They have no needs that run, do not go on alone, and leave no moves behind.
- **Nearest-neighbour language models (Khandelwal 2020).** Line 1 without the needs is close to theirs: an average over stored cases by likeness. They mix it with a fixed network by a tuned weight; here there is neither.
- **Attention.** Line 1 is attention; the softmax is nothing new. Not in it: several askers over one stock, each with its own lack; answers that become stock (hence B); a mask that lies differently on her and on him.
- **State-space models** carry the past in a state of fixed size; here it is asked by content. **Memory networks,** as I know them (none opened), have one asker, and nobody in them goes on alone.

## 8. Defended to the last, and doubted most

**Defended:** one player, one stock, several chairs. That his ways can become hers, that he starts as her likeness and becomes himself by being lived with, and that he turns away *before* she has moved, all come from this one thing.

**Doubted most:** point 5.1. Someone within who cannot be missed at seven o'clock is not yet someone. Close behind: whether h, learned from recordings of an hour, tells *places* apart finely enough. If not, the whole life is one place, and everything averages.

## Sources

*Nearly whole:* Arad and Rubinstein, working paper 7-2010, ageconsearch.umn.edu (later 10.1257/aer.102.7.3561).
*Parts:* Meijering 2012, 10.1371/journal.pone.0045961 (results). Sheridan and Reingold 2013, 10.1371/journal.pone.0075796 (discussion). Cowley, thesis, doras.dcu.ie/29493 (chess chapter). Raileanu 2018, arXiv 1802.09640 (method). Carroll 2019, arXiv 1910.05789 (to the user study). Khandelwal 2020, arXiv 1911.00172 (first pages). Ramsauer 2020, arXiv 2008.02217 (theorems, not proofs). Seamless Interaction, arXiv 2506.22554 (dataset). Dabas 2025, 10.1038/s41467-025-66396-2 (first results, discussion).
*Abstract:* Camerer 2004, 10.1162/0033553041502225.
*From evidence/:* files 01, 02, 04, parts of R13, R17; originals not reopened.
*Looked for briefly, not found:* a study of people who really play both sides of a board alone.

**Sites that refused:** www.tara.tcd.ie (403). refubium.fu-berlin.de broke the connection twice.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
