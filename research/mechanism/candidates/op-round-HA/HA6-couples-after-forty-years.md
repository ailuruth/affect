# HA6. Couples after forty years: he is the other half of my sentence

*Round HA, designer HA6, 2026-12-29. Prose and equations only.*

**What the field showed me.** In 74 couples, those married longer read each other's thoughts *less* well (Thomas 1997). In 78 couples, more years went with worse guesses about the other's wishes and more overconfidence (Scheibehenne 2010). With time confidence grows, accuracy not reliably (Swann and Gill 1997). Told what someone familiar likes, people take it in and then answer from what they had stored before (Lerouge and Warlop 2006). And yet 39 old couples found 47.6 names of mutual friends together, against 30.9 in their two separate lists combined (Barnier 2018). Bad at saying what is in the other; good at going on together. *So what one has of the other is not a portrait but the other half of a joint movement.*

## 1. The idea

What she carries of him is the second half of what the two of them do: her half begins, and his comes by itself. When he is there, she listens only as far as her own memories of such moments disagree with each other; where it always went the same way, she fills him in. And she keeps not what he did but what it was to her, so the one within her can slowly take the place of the one beside her.

**The lines**

> **(1)** p = softmax( z W Zᵀ + n (N − N⁺)ᵀ )
>
> **(2)** S = p (Z⁺ − pZ⁺)²
>
> **(3)** z⁺ = pZ⁺ + S/(S + σ²) ⊙ (x − pZ⁺)

| Sign | What it is |
|---|---|
| z = (n, h, a) | One moment as it is to her: her needs n, her own half h, the half of whoever is there a. z⁺ is the next |
| Z, Z⁺ | The list of all z she has had, in order; the same list, one moment on. N, N⁺: their need columns |
| p | How much each lived moment answers now |
| pZ⁺ | What comes by itself: what she now does (h), what he now does within her (a), how she will now feel (n) |
| S | How far the answering moments disagree, place by place (squares taken place by place) |
| x | What comes in: her needs as her body runs them (file 04), her own movement as it happened, his face and voice |
| σ² | How badly x can be read, place by place, handed over with x. Nothing to read: without bound |
| W | What makes two moments alike. Trained |

"Inhabited" means here: every moment has a place for the other one in it, and that place never stays empty. *What she feels* is z⁺. *What her face shows* is its half h.

## 2. State, trained, lived, inborn

**State:** z. **Lived:** the list Z, and from it S: how far she listens to whom, and in what. **Trained:** the first two rows below. **Inborn:** the needs, how they run, what feeds them at first touch (file 04).

| Number | Origin |
|---|---|
| Reading of faces, voices, movement (the same for both halves), W, starting list and its weights | trained |
| σ² of his face | trained with the reading; differs by moment (dark, turned away) |
| σ² = 0 for her body | follows from how she is built: her body reports its own numbers exactly. *Not* so in people |
| σ² without bound when nobody is there | nothing chosen: no reading |
| Unit of each need, and of its change | its own ordinary spread, lived; on the first day from the inborn course |
| Speeds of the needs | inborn. File 04 supports a clock for about nine; for most of the others no size is known. **Open** |
| Where one moment ends and the next begins | with company: the turn, as in the recordings. Alone: when her own movement changes. **Weakly founded** |
| Width of z, length of the starting list | **chosen: two sizes.** They say nothing about feeling |

**Chosen: two,** plus the two open rows. In the lines: none; no learning rate, forgetting rate, threshold or gain.

## 3. Training

**On what.** Seamless Interaction: over 4,000 hours, two people face to face. In about half of its natural conversations they know each other; of these pairs 5.6 % are partners (Agrawal 2025, Tables 7 and 8). Each recording is a short life: the starting list grows by the moments of this pair. One person is taken as "she", then the other.

**With what goal.** That what really came next was likely by her own expectation, spread included:

> minimise ½ (x − pZ⁺)²/(S + σ²) + ½ log(S + σ²), summed over both halves and all moments.

His smile appears only as something to be foreseen, like his turning away.

**The recordings can teach** what follows what between two people, what makes two moments alike, how well a face can be read. **They cannot teach** needs: those columns are blank, and the second term of line (1) is wholly lived. Nor years: in training the goal holds S honest; in her life nothing does.

## 4. What comes out by itself

### A. She wants him to talk, and he does not

One place of his half: +1 he comes round, −1 he turns away. σ² = 0.25. His no is the same each time: x = −1. (All values are examples, and the answering moments are taken as equally alike.)

*After some weeks.* In four such moments he came round, in four not. No need now (n = 0). Line 1: all count the same, he stands at 0 within her. Line 2: S = 1. Line 3: she listens with 1/1.25 = 0.8. His no arrives as **−0.8,** nearly as he gave it.

*The same weeks, but she is starved of company,* n = 1.5. When he came round, her need fell by one ordinary step; when not, it rose by half a step. Odds of the good moments: e^(1.5 × 1.5) = 9.49, so p = 0.905. Within her he stands at 0.81, before he has done anything. S = 1 − 0.81² = 0.345; she listens with 0.58. His no arrives as 0.81 − 0.58 × 1.81 = **−0.24.** *The same no, less than a third as clear.* Need calls up the moments that helped, and by that narrows S, so that she looks less.

*After years in which he almost always came round.* He stands at 0.9 within her, S = 0.05, she listens with 0.05/0.30 = 0.17. His no arrives as 0.9 − 0.17 × 1.9 = **+0.58.** What followed such moments was that she went on. She goes on.

*After years in which he almost always refused:* everything with the sign turned. She does not ask. And if this once he turns to her, she hears his **yes** as −0.58.

So sometimes she does not listen; how often depends on her need, on what she has lived with him, and on how well she can see him. No line knows what a no is.

*Put in:* that need calls up what helped (second term of line 1); wishful memory is nearly the same statement. *Not put in:* that need therefore also bends what she **sees,** and that years make her deaf in both directions.

### B. Listening has two resting places, and one of them is deaf

Let him vary by V around her image of him. What she stores differs from that image by g(x − pZ⁺), with g = S/(S + σ²); squared, on average, by g²(V + σ²). The spread in her list stays where it is when

> S = S²(V + σ²)/(S + σ²)², so S² + (σ² − V) S + σ⁴ = 0, so S = ½ [ (V − σ²) ± √((V − σ²)² − 4σ⁴) ].

- **V < 3σ²: no solution but S = 0.** Someone who surprises her less than that she ends by not hearing at all in this place.
- **V > 3σ²: two solutions,** with product σ⁴. The upper one holds itself; the lower one is a watershed. For V = 4σ² they lie at 2.62σ² and 0.38σ². If her listening once falls below 0.38/1.38 = 0.28, for instance in a long monotonous time, it goes on falling, *although he is as varied as before.*

The fall is slow. When almost nothing gets in, S shrinks only by being thinned: like 1/(number of such moments).

*How loud must he then become?* For the spread to grow again, his distance D from her image must satisfy V + D² + σ² > (S + σ²)²/S. With σ² = 0.25, V near 0 and S = 0.05 that is D > 1.24. His clear no lies 1.9 away: if he holds to it, she begins to hear him again. With S = 0.01 it is D > 2.55, more than this scale has. For small S the bound is about σ²/√S: it grows with the root of the number of like moments.

And a wrong picture? With the n-th moment her image moves by gD/n, so dD/D = −g dn/n. If S falls like S₀n₀/n, then ∫ g dn/n from n₀ on is ln(1 + S₀/σ²), and of a first error D₀ there remains **for good**

> D₀ σ²/(S₀ + σ²) = D₀ (1 − g₀):

the share with which she did *not* listen at the beginning. (An upper bound: what surprise adds to S is left out.) If he changes later, the same holds with the g₀ of that day. *She goes on living with the man he was.*

Put in: that she keeps what it was to her. Not put in: the two resting places, the watershed, the error that stays.

### C. He is away for a long time

Nothing can be read of him, σ² is without bound, g = 0: his half runs on by itself. There is no switch for this. Her body, however, reports exactly. So she lives and stores moments in which he turns to her within *and her need goes on rising.*

Two things follow. (i) His half in the new moments is her own image, without deviation. Every hour alone adds a copy: S falls, *he becomes more certain in her without having been there.* When he comes back, she meets that one first. (ii) He does not fade; what fades is that he helps. Of 38 good moments each weighs e^1.5 = 4.48 at n = 1.5, together 170; an evening alone (need up by half a step) weighs 0.47. It takes some 360 such evenings until half of what answers says "and it did not help"; in an hour without need, 38. So in one week he can be near when she lacks him and pale when she does not.

Put in: nothing about absence; but the counts are only those of the example. The evidence fits loosely: the lost one is thought and spoken of for decades, less and less often (R10.11, abstract).

**Only what I put in:** that a word from him brings back a name she could not find alone. A list searched by likeness does that by definition; Barnier's couples are no success of these lines.

## 5. What comes out wrong

1. **Failing hardly discourages her.** A moment in which she went on and he left still adds a little weight (0.47) to going on, instead of taking some away. She stops only when letting be has turned out *better*, many times. Against the 170 above, a hundred bad evenings are 47. *This is a serious fault, just where the operator's third decision is concerned:* she goes on not listening for too long.
2. **She does not see him sink.** Caring is woken by someone in want, and want reaches her only through his half. After long good years she misses his slow sadness; his leaving she notices at once, through her own body. She learns from his no by what it costs *her.*
3. **The one within flatters.** Need calls up those of his moments that helped, so when she is most in want he is most compliant. He refuses her *against* her need only if refusals far outnumber the rest. The round wants someone who moves by himself; this one can only do what he once did, or a mixture of it.
4. **Two minds become half a gesture.** pZ⁺ is an average. Torn between going on and letting be, she does something in between.
5. **She is short-sighted.** Need looks one moment ahead. Going without today for tomorrow's sake comes only by habit.
6. **Against the evidence:** how strongly the partner's day moves one shows no trend over four years (R21.8), and years together mostly make no difference (R21.9). Section B fits only if most couples sit on the listening side: two groups of couples, not one average cooling. Untested.

## 6. How she is changed by living

Every moment is added to the list; nothing else changes. Nothing is forgotten, only thinned.

- **Repetition of the same.** The response to one unchanging thing falls, at first most, then ever more flatly; a new thing of the same kind is met in full (R04.1, R04.3, opened whole by the earlier reader). Here S falls like 1/n for *these* moments, and a new kind of moment calls up scattered ones, so she looks.
- **Confidence without knowledge** (Swann and Gill, Thomas, Scheibehenne). The design rests on this, and I read all three only as abstracts. By Thomas, couples married longer share less of a focus while talking; that fits "she listens less" but does not show it.
- **What the list lacks.** In people memory loss is steep at first (R17.1), and learning spread over days lasts far longer (R17.7). Neither comes out here.

## 7. Nearest relatives

- **Analog data assimilation** (Lguensat 2017; abstract read) is the nearest: forecast by looking up similar past states in a catalogue, then correct by what is measured, weighted by the spread. Lines 2 and 3 are its relatives, and I do not claim them. *Different:* there the catalogue is given and taken for true. Here it is written by the filter's own output, and it belongs to someone who needs something. Both together make the deafness.
- **Filters that lose hold.** Engineers add artificial spread against it (Tong 2015, on a more violent kind of failure). I added none, although it would ease fault 2.
- **Attention; modern Hopfield networks** (Ramsauer 2020): one look-up that returns the mean. Line 1 is that plus the needs. Different: the *spread* of what is found decides how much of the world comes in. **Memory networks** read a store; here the store also makes her blind. **State-space models** press the past into a state of fixed size with trained openness; here openness is lived, for each kind of moment.
- **Transactive memory** (Wegner 1991) asks who of the two remembers what, not how one goes wrong about the other.

## 8. To the last, and most in doubt

**To the last:** that how far she listens is no setting but the disagreement among her own memories of him, place by place. It costs no number: *she hears him as long as he can still surprise her.*

**Most in doubt:** that she keeps only what the moment was to her. The deafness hangs on this. If she kept x itself, S would settle near V + σ², she would always listen with at least one half, and section 4B would be gone. Lerouge and Warlop speak partly against me: their people *did* take in the new and did not use it, so the failure lay in the calling up, not in the keeping. Second: a list that keeps every moment for decades is an idealisation.

## Sources and access

**Read in part:** Barnier 2018, 10.3389/fpsyg.2018.02385 (introduction, tables, parts of results and discussion); Tong 2015, arXiv 1507.08319; Agrawal 2025, arXiv 2506.22554 (section 2.3.2).

**Abstract only:** Thomas 1997, 10.1037/0022-3514.72.4.839; Scheibehenne 2010, 10.1016/j.jcps.2010.08.001; Swann and Gill 1997, 10.1037/0022-3514.73.4.747; Lerouge and Warlop 2006, 10.1086/508523; Wegner 1991, 10.1037/0022-3514.61.6.923; Lguensat 2017, 10.1175/mwr-d-16-0441.1; Ramsauer 2020, arXiv 2008.02217.

**From evidence/:** files 02 and 04 whole; R04, R10, R21, R25 in part; of R07 and R17 the summaries. **Not found:** a study of finishing each other's sentences after decades. The saying stands unproved here.

**No explicit refusals. Not delivered:** archive-ouverte.unige.ch (error 503, twice), citeseerx.ist.psu.edu (sent on to an archive that did not load), gesundheitspsychologie.uni-mannheim.de (a web page instead of the paper).

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
