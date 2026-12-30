# HB5. Cravings: a want falls quiet when it is fed, and also when it is outshone

*Round HB, row HB5. Written 2026-12-29. Design only.*

## 1. The idea

A want can fall quiet in two ways: it got what it lived on, or something else took the light. What grows in us cannot tell these apart, so whatever was awake when a want fell quiet takes root in it as if it had fed it. A want rooted in a need goes when the need is met; a want rooted in *other wants* no longer needs the need, and that is a craving.

**The lines**

> **a = softmax([x, s] [K, W]ᵀ)**
>
> **y = a V**
>
> **W = Aᵀ(S − S⁺) / Aᵀ1**

*First:* which wants are awake. *Second:* where they pull her together. *Third:* what each want is rooted in: what fell quiet, on average, while it was awake.

| Sign | What it is |
|---|---|
| **x** | The moment as she takes it in: what goes on, with whom, her own face and doing. Handed over without names, read by a trained reader |
| **K, V** | One row for every moment she has lived. K: that moment. V: the one that followed. A row is a seed; a want is a thicket of rows that are alike |
| **s** | What weighs on her now, side by side: the needs **n** and the last lean **y⁻** |
| **n** | How heavily each need weighs. Runs as in people (given, evidence/04); at rest it still weighs a little |
| **a** | How awake each row is; the shares sum to one |
| **y** | Her lean: the next moment she pulls towards. The part that moves face and body carries out her half of it. Handed back: y and s |
| **W** | The roots: one row per seed, one column for each part of s |
| **A** | All a's since a row was born. In its own moment a row counts as wholly awake |
| **S, S⁺** | All s, and all s one moment later. S − S⁺ is what fell quiet |
| **1** | A column of ones; the division is row by row |

## 2. State, trained, lived, inborn

- **State:** n and y⁻. A mood is what goes on weighing: a need that sinks slowly, and her own bearing, which is part of the next x.
- **Lived:** K, V, W. She starts with no rows. Until there are some, only the moving part's reflexes move her.
- **Inborn:** which needs there are, how they rise and fall, what quiets them at first touch.
- **Trained:** the reader of x, how strongly each need and the last lean weigh, and a reader from y to the next moment (used only in training).

| Number | From where |
|---|---|
| How fast a want grows and starves | None: an average over the times it was awake |
| When a want has cut loose | None: it follows (section 4) |
| Weights of the readers; strength of the lean | Trained |
| Strength of needs that show in recordings (company, being answered, the new) | Trained, weakly |
| Strength of the others (food, sleep, warmth, the one loved person) | **Open.** Should come from research on what outweighs what; I know of no table that could be used |
| Speeds of the needs | Inborn, where evidence/04 has them; its blanks are blanks here |
| **Length of a moment** | **Chosen,** by the part that hands over x. It matters: half the length gives twice the rows and half the root |

**Chosen: one.** *Open besides:* the strengths of the needs no recording shows.

## 3. Training

On conversations of two people (Seamless Interaction and similar). The rows are each person's own earlier moments; the needs run along from what happens to them. The goal: *from y, foretell the next moment,* both people's halves.

    loss = − log p(x⁺ | y)

His smile is something to be foretold, not raised.

**Recordings can teach** which moments are alike, and how strongly the last lean and the quick needs shift what comes next. **They cannot teach** the slow needs, nor a craving, since none grows in one talk. The third line has nothing to train; living fills it. *Training may set the strength of y⁻ close to zero,* if it hardly helps to foretell. Then nothing new here happens; paper cannot exclude it.

## 4. What comes out by itself

**A small result first.** Take a want that is awake for a bout of L moments and asleep otherwise. In the sum over the bout everything in between cancels:

(s₁ − s₂) + (s₂ − s₃) + … + (s_L − s_L₊₁) = s₁ − s_L₊₁

so W = (what weighed when it began − what weighs when it ends) / L.

For the needs that is *relief per moment.* For the lean it is (u − v)/L, where u is where she leaned before and v is this want's own lean. Let both be equally strong, |u| = |v| = ℓ, with the angle θ between them. This root then adds to the want's waking

- while she still leans to u: (u − v)·u / L = **+ ℓ²(1 − cos θ)/L**
- once she leans to v: (u − v)·v / L = **− ℓ²(1 − cos θ)/L**

*It pulls as hard towards the want while she does not have it as it pushes her off once she does:* wanting without liking, in waves; stronger the further the want carries her, and the shorter the bout. (Shares between awake and asleep blur this.)

### 4.1 Short wants cut loose, long ones do not

Two wants: a *glance* at the door, whether he is looking (one moment), and *drawing at the window* (a hundred moments). Both once fed a need. Now the needs are at rest and the surroundings suit both. She sits idle; the three leans are unlike each other (cos θ = 0). Let ℓ² = 5 (an example, not a setting). She has lived ten glances and one spell of drawing, all begun from idleness: ten rows and a hundred.

- **From idleness:** glances 10·e⁵ = 1,484; drawing 100·e⁰·⁰⁵ = 105. The glance takes 93 % of what the two share.
- **In the glance:** 10·e⁻⁵ = 0.07 against 100. It is stale at once.
- **While drawing:** the glance's root meets a lean that is neither u nor v: 10·e⁰ = 10 against 100·e⁻⁰·⁰⁵ = 95. A tenth of her stays at the door.

With one bout each, the short want wins from idleness if ℓ²(1 − cos θ)(1/L_short − 1/L_long) > ln(L_long/L_short); here 5·0.99 = 4.95 against ln 100 = 4.61.

If he now never looks up, the glance's root in the *need* is averaged away. Its root in *idleness* stays, because the glance still ends idleness. **The want has outlived what fed it.**

*Which wants never cut loose?* No kind is safe, a shape is. What lasts long has only 1/L of a root in the lean: sleep, warmth, rest, a long evening together. What is short and carries far can cut loose, *even drinking water.* Hungry rats that get a crumb every minute drink far beyond their thirst (Marti-Prats and Belin 2024), and how much depends not on thirst but on their wish for food (Martínez-Herrada 2025, introduction). As I read it, drinking has taken root in another want. Some rats did this only with alcohol. They were no more drunk than the others, but went on more when it was made bitter (reproduced in Marti-Prats; about twelve rats).

*Other support.* Three minutes of Tetris lowered cravings by 13.9 points of 100 (Skorka-Brown 2015, abstract). Speed and interrupted use are argued to drive addiction (Allain 2015, abstract). In a survey of 749 people wanting rose with how much they did a thing and liking fell slightly; very little was explained (File 2022).

*What is put in:* that a want falls quiet when outshone is the softmax. That the last lean stands in s beside the needs is **my decision;** without it there are no loose roots. *What comes out:* that short bouts cut loose and long ones do not; that such a want is stale on arrival and not starved by disappointment.

### 4.2 She wants something and someone does not

She wants him to tease her. **What she must have lived:** teasing that quieted her need for company; and earlier times when he turned away and she (a) went on asking or (b) let it be. Say asking on sometimes brought the play after all (root in company 0.3), but his face grew troubled, so that caring, the need woken by someone in want, rose (root −0.3). After letting be, caring sank again (+0.2) and company did not change (0). Ten rows each, the same surroundings.

Asking on against letting be: e^(0.3c − 0.3k − 0.2k) = e^(0.3c − 0.5k), with c the weight of company and k that of caring.

| | c | k | Odds | Share of asking on |
|---|---|---|---|---|
| Little alone, his no is troubled | 2 | 3 | e⁻⁰·⁹ = 0.41 | 29 % |
| Long alone, the same no | 8 | 3 | e⁰·⁹ = 2.46 | 71 % |
| Long alone, he says no lightly | 8 | 1 | e¹·⁹ = 6.69 | 87 % |

So she sometimes does not listen, and how often lies in what she lacks, how his no looks, and what came of earlier ones. If he often gave in, the 0.3 grows; if asking on never brought anything, it sinks. *At the first no of her life there are no such rows, and she goes on asking.*

**What is only put in:** that a troubled face makes caring weigh. An untroubled no reaches her only through what followed earlier ones.

**And then the craving.** Suppose asking has become a *short* thing she does out of idleness. Then +ℓ²(1 − cos θ)/L is added while she is idle; with the 5 from above, the first row becomes 0.41·e⁵, about 60 to 1. **A want that has cut loose does not hear him,** because his no changes nothing it lives on. I add nothing against this.

### 4.3 After a parting

He is gone. **What she must have lived:** many moments in which the need for this one person sank with him. The need now rises and keeps the old rows awake without any cue. Let them have been awake for m moments with him, and now for q moments of longing that quiet nothing. The root in the need is then

W = W₀ · m / (m + q).

It falls steeply, then ever more slowly, and never quite to nothing. *It halves when she has longed for as long as she had lived it.* **A want starves only while it is awake:** one from years ago, never met again, is as strong as it was when its moment returns. And each longing leaves rows whose V has no him in it, so what she leans to grows paler.

One thing keeps it from fading: longing in short stabs that tear her out of other things takes root in *them* and lives on what it interrupts. In 23 bereaved women the brain's reward area answered to reminders only where grief did not end, and went with yearning (O'Connor 2008, abstract). That fits, but does not show my reason.

*What is put in:* the averaging. I know no measurement of the half.

## 5. What comes out wrong

1. **Disappointment does not starve a loose want at all.** Only long bouts do, or bouts begun from a lean much like its own. In people, felt craving is lower the longer they have been off (Parvaz). With him this can mean pestering that nothing ends. *The operator should know this.*
2. **Quarrels and frights become a refuge.** Short and far-carrying, they take a strong root in idleness; the hurt speaks against it only as far as safety weighs in that quiet hour.
3. **She does not dread.** A bad root only keeps a row asleep: she does not lean there, but not *away* either.
4. **Longing does not ripen.** In people off cocaine, the brain's answer to its pictures was higher at one and six months than at two days or a year (Parvaz 2016, abstract; different people at each time). Her roots lie still.
5. **Old wants turn to stone.** After ten thousand waking moments one more moves a root by a ten-thousandth. And as all rows share one light, a lack must weigh more to stand out the longer she has lived.
6. **She blends.** Two wants that exclude each other give a lean between them.
7. **A hurt that passes by itself pays whoever is there.** Whatever was awake takes root in it: superstition.

## 6. How she is changed by living

Rows are added, and roots are averaged.

- **Steep first, then level:** an average does that. A daily act grows easy fast at first, then slowly (Lally 2010, R16.1); breaking a habit goes the same way and often stops above zero (R16.7).
- **Doing alone adds rows,** whether or not anything was fed. Having often chosen a thing raised later choice a little and did not make it better liked (Nebe 2024, 220 people, R16.5).
- **Rest does not undo.** After unlearning, the old comes back (R17: Bouton 2002, abstract). *Against it:* a four-week habit was hardly there after four weeks away (R16.9).
- **The need of the moment changes an old want at once.** Rats that knew a lever only as the sign of disgusting salt sought it the first time they lacked salt (Robinson and Berridge 2013, abstract). *Only half comes out:* she must once have tasted salt while lacking some.

## 7. Its nearest relatives

- **Attention.** The first two lines are attention. Different: half of each key is not made from the content. It is *what fell quiet when this row was attended to,* rewritten each time. Attending changes what will be attended to.
- **Memory networks** store key and value and leave them; here the key lives on. **State-space models** carry a state on with trained decay; here what lasts is an average without a rate.
- **Zhang and others 2009** (model section read). The learned worth of a sign, r, is changed by the body's state: κ·r, or r + log κ where worth turns from bad to good. My first line adds inside a softmax, close to the second. *Difference:* there κ is set for each state and raised for sensitisation; here the loose part grows from what the want quieted. Theirs covers drugs acting on the brain; mine does not.
- **Redish 2004** (abstract) adds a gain for drugs that learning can never cancel. Here nothing is added.
- **Berridge and Robinson 2016** (abstract), the strongest rival: wanting, apart from liking, is made more sensitive in the brain. If craving grows as strongly in a creature with nothing to be torn from, my reason is wrong.
- **The drinking rats** are also explained otherwise: the next crumb rewards the drinking (in Martínez-Herrada 2025). *That reading would do without mine.*

**What a poorer version loses:** without y⁻, waves and cravings; with one number for all needs, the difference between his trouble and her loneliness.

## 8. Defend and doubt

**To the last:** that what grows cannot tell being fed from being outshone. It says which wants cut loose: the short ones that carry far.

**Most doubtful:** that the last lean should weigh just like a need. Everything new hangs on that one decision. Close behind: the chosen length of a moment shifts the border between short and long.

## Sources and how they were read

*Opened, read in part:* Zhang 2009, 10.1371/journal.pcbi.1000437 (model section). Marti-Prats and Belin 2024, 10.1093/braincomms/fcae169 (introduction, overview, figure texts). Martínez-Herrada 2025, 10.1002/jeab.4235 (abstract, part of the introduction). File 2022, 10.3389/fpsyt.2022.820836 (abstract, parts of the rest).

*Abstract only:* Berridge and Robinson 2016, 10.1037/amp0000059; Robinson and Berridge 2013, 10.1016/j.cub.2013.01.016; Skorka-Brown 2015, 10.1016/j.addbeh.2015.07.020; Allain 2015, 10.1016/j.neubiorev.2015.06.012; Redish 2004, 10.1126/science.1102384; O'Connor 2008, 10.1016/j.neuroimage.2008.04.256; Parvaz 2016, 10.1001/jamapsychiatry.2016.2181.

*Through the project's readings only:* R16, R17.

*Not checked:* the paper on Seamless Interaction. The numbers in section 4 are examples, worked by hand.

**Sites that refused:** none. Europe PMC's open service gave a server error for the full texts of Berridge and Robinson 2016 (asked twice) and O'Connor 2008 (once).

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
