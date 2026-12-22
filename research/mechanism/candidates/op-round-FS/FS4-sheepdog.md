# FS4: the sheepdog. His look is a place, and she moves around it

Designer FS4, round FS, 2026-12-22. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order.

**What it can do that the carried operation cannot.** Which side of his look she is on can last a long while *because he stands there*, and goes when he goes. No long lifetime is written down for it: it is a turning about him that nothing resists much (§2.3). Second, how far a part of her follows him and how fast it forgets are one quantity and not two (§2.2).

**What it does not add.** "One smile drives two parts of her opposite ways" is no gain. Any push with two signs does that. "The same part goes one way or the other, depending on where she is" is a real change, but its first-order form is already in the carried lines (§5).

**Main doubt.** Training may stretch the field until it is straight. It is then an ordinary linear coupling of two people, and the rest of this file is idle (§4).

---

## 1. The operation

∘ is she, • the other, r either, r̄ the one opposite. Each person is a small **flock**: twelve members x₁ … x₁₂, each a point in one learned space of four dimensions. Each member has a **home** h_i. X is all members, H all homes.

$$
\textbf{(1)}\quad V^r(X)=\sum_i\Big[\tfrac{k_i}{2}|x_i-h^r_i|^2+b^{\bar r}\,\varphi_i\big(|x_i-p^r|\big)\Big]+\sum_{i<j}\tfrac{w_{ij}}{2}|x_i-x_j|^2,\qquad p^r=P\,[\,X^{\bar r};H^{\bar r}\,]
$$

$$
\textbf{(2)}\quad x^r_i\leftarrow\hat x^r_i+a^r\,G_iD_i^{\top}S^{-1}\big(y^r-\hat y^r\big),\qquad \hat x^r_i=x^r_i-\sigma\,\Delta t\,\mu_i\,\frac{\partial V^r}{\partial x_i}
$$

$$
\textbf{(3)}\quad y^r\sim\mathcal N\big(\hat y^r,\,S\big),\qquad \hat y^r=o+\sum_i D_i\hat x^r_i
$$

**In words**
- **p, where he stands.** What he shows her now is one place in *her* space. It is read from his flock, as she guesses it, and from his homes. So how far he is from his ordinary face counts, and not only what his face is.
- **φ, the field around him.** It depends only on distance. Each member has its own profile, a sum of six bells of learned widths, with either sign at each. So he may push a member that is near and draw one that is farther off. Far away the field is nothing.
- **k and w, what keeps the flock together.** Each member is drawn home (k), and to the others by springs (w ≥ 0). Homes that differ give the flock its shape at rest.
- **μ, weight.** Light members move within 0.2 s, heavy ones within minutes. Nothing else sets a lifetime.
- **Order in a window.** The flock moves down V. The face is foretold from where it then stands. The look comes. Its surprise moves the flock a little (G), through the same D that foretold it.
- **Both people** follow the same law. Each stands in the other's field.

**Marks.** *Heard:* a = b = σ = 1. *He is lost while together, in her life:* a• = 0, b• = 1. His flock runs on by the law, goes home and is still felt; his b∘ = 0, so she no longer moves her idea of him. *Not measured in a recording:* a = 0, b = 1. *Absent:* a = b = 0 for both, and σ is untrained (`own.time`).

**She lives by the same lines.** In a recording y∘ is what the person did. In her life y∘ is drawn from line (3), and she hears it. For one flock this is the same law read twice: its surprises are then her own chance. What moves her because of him is in X before her look is drawn (symbol: x̂∘).

**Count.** Three equations, **five assignments**: V, p, x̂, x, and the look (with its centre ŷ). *Learned:* P 384; k, μ 24; w 66; profiles 72 and widths 6; homes 48 and their spread among people 48; D 1,440; o and S 60; G 192 (one 4 × 4 block per member). **About 2,340** (carried: 2,185). *Running, per person:* 48 numbers that move and 48 homes that stand (carried: about 2,560). Twelve, four and six are sizes and not findings.

---

## 2. What can be shown by hand

Write ρ for the distance to him, and φ′ for the slope of the profile there. φ′ < 0 is a push away. Where he pushes, put φ′ = −ρ·g(ρ), so g > 0.

### 2.1 When he is out of reach she goes home

> **Claim 1.** *With b = 0, or with him far away, two states of her under the same looks grow alike, by at least the share min(μ_i k_i)Δt of their distance in every window.*

*Proof.* What is left of V is quadratic, with curvature k plus the springs. Springs with w ≥ 0 only add. Measure distance as Σ|δx_i|²/μ_i. Its rate of change is −2δx·∇²V·δx ≤ −2Σk_i|δx_i|². ∎ *(Small windows. Corrections by the surprise, with gains of the usual size, speed this up while looks are heard.)*

So nothing that he does becomes lasting in her. Her homes never move.

### 2.2 How far she follows him, and how fast she forgets, are one quantity

Let him stand still, let her come to rest, and let him then move a little. For one member without springs, let κ be the curvature of φ in that direction. The member moves by the share γ = κ/(k + κ) of his move. A disturbance of it fades at the rate μ(k + κ). Hence

> **Claim 2.** *(rate while he is there) × (1 − γ) = μk = (rate when he is gone).* ∎

For the whole flock, let J be the curvature of V at rest and K that of the homes. If everything moved with him, neither the springs nor the field would notice, so the field's part is (J − K) applied to "all move alike". Therefore *all alike minus what the flock does = J⁻¹K applied to all alike*. The same tie holds between whole matrices. ∎

What it says:
- **A part that goes with him (0 < γ < 1) forgets faster while he is there** than alone.
- **A part that goes against him (γ < 0) holds what it has for longer.** At γ = −3 it lasts four times as long.

A push with a gate has two separate dials for this, how much gets in and how fast it fades. Here there is one. That is a real restriction, and people may break it (§4).

### 2.3 What happens when he simply stands there

Put her home at 0 and him at distance L along a line. Let a member rest on that line at position t.

> **Claim 3.** *Sideways, off the line, its rate of return is* **μk·L/(L − t)**, *whatever the profile. So every stable rest lies on the home side of him, t < L. A rest beyond him is always a saddle, and she slides round.*

*Proof.* Sideways curvature is k + φ′/ρ. Balance along the line gives φ′/ρ = −k·t/(t − L). The sum is k·L/(L − t). It is positive only for t < L. ∎ *(One member, two or more dimensions. With one dimension she could be stuck beyond him for good. That is why the space must have more than one.)*

> **Claim 4.** *If he only pushes and g falls with distance, there is exactly one stable rest.* 

*Proof.* On the home side balance reads g(ρ)·ρ/(ρ − L) = k with ρ > L. Both factors fall with ρ, from infinity to zero, so there is one solution. Claim 3 excludes the far side. ∎ With a profile that both pushes and draws there can be several rests at different distances on the home side.

**So a standing look forgets, but unevenly.** Distance settles quickly. *Side* settles at μk·L/ρ, and this can be as slow as you like when he stands near her home.

*Example.* A member that returns home in 12 s alone. He stands at L = 0.5 and it rests at ρ = 2.5 from him. Its side fades in 12 × 5 = **60 s while he is there**, and in 12 s once he has gone.

**At L = 0 the side does not fade at all.** If g(0) > k she rests anywhere on a ring (in four dimensions, a sphere) around him, and *which* side she is on was decided by how he came. If he came from the left, she stands on the right. Two courses that end in the same look leave her at different places, with different faces. When he leaves, it is gone in 12 s.

This is the new thing in this file: **a slow part that nobody gave a slow lifetime.** It is slow because turning about him costs almost nothing.

### 2.4 The whole flock turns about him

Turn the whole flock about p. Neither the springs nor the field change, since all distances stay. Only the homes object. Write ξ_i = x_i − p, η_i = h_i − p, and C = Σk_i ξ_i η_iᵀ.

> **Claim 5.** *At any stable rest C is symmetric, and for each pair of its own directions the two eigenvalues have a sum c_a + c_b ≥ 0. A small turn in that plane fades at about* (c_a + c_b)/Σ_i(|ξ_i|²/μ_i), *with |ξ_i| taken in the plane.*

*Proof.* Turning by R changes V by −Σk_i Rξ_i·η_i plus a constant. The first order vanishes for every small turn only if C is symmetric. The second order is ½ω²(c_a + c_b) for a turn by ω in the plane ab. The friction of that turn is the sum in the denominator. ∎ *(The rate is rough: it takes the shape to settle faster than the turn. For one member it gives Claim 3 again.)*

So the flock turns until it lies as near to its homes as a turn can bring it. In four dimensions there are six ways to turn, and they are the candidates for slow parts. **How slow they are is learned, through how far apart the homes lie.** If all homes lie in one point, turns about the line from her home to him are never resisted, however far off he is. That would be a side she keeps for as long as he sits there.

**What the flock adds to single members:** chance pushes members separately, and a turn of the whole averages over them. With n equal members the side wanders with 1/n of the variance of a single one. ∎ *(Springs only pass chance on and add none.)*

### 2.5 Does it break a rule of this search?

- *"A difference in state must fade by at least a fixed share in every window under the same looks."* With him out of reach, yes (Claim 1). With him near her home, **no.** The side is held for as long as he stands there, also if he no longer answers. By FP5's test this is a fault, or at least a hold that is his presence and not his answering.
- *Repair, with its price.* Require g_i(0) ≤ θk_i with θ < 1, for profiles that only push and fall with distance. The strongest negative curvature of such a field is −g(0). So V is convex, there is one rest for the whole flock, and every difference fades at least at (1 − θ)min(μk). ∎ But the ring is gone, and slowness is limited to a factor 1/(1 − θ). **I leave this open to the critics and lean to no cap:** what the ring holds ends with his going, and never becomes a trait.
- *Two living people.* All claims take him as given. When both move, V is not an energy of the pair. Everything stays bounded, since the pull of a sum of bells is bounded and homes pull ever harder. I have no claim about shared rests.

### 2.6 What distance means

Not how fond she is of him, and nothing is named here. *Distance is how much his look matters now to this part of her.* Far off, his changes do nothing. At middle distance they move her. When he stands exactly on a member he does not move it at all, and the least step decides which way it goes. So she is most easily tipped where he is closest.

---

## 3. What is learned, from what

**In:** two looks of thirty measured numbers each, per 100 ms. **Out:** the chance of each person's next look and, in life, her look. **State:** two flocks. Everything in the count of §1 is shared by all people except the homes.

**Homes** are who someone is. In training they are fitted from the *other* recordings of the same session, held by the learned spread. A flock begins each recording at the rest it would have alone. There is no separate *today* inside a recording. The heaviest members take up what differs, and are then wrong for the first minute or so. In her life her own homes are given and stand still. **Living may move only his homes in her picture of him,** by the same surprises. The shared numbers never move.

**Data and objective,** as carried: Seamless Interaction, single recordings, both in view, one by lot in her seat. CCFB2's equation in CCFD2's chained form: score a look, show it, score the next.

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln\mathcal N\big(y^r_j;\ \hat y^r_j,\ S\big)\Big]
$$

Nothing else is rewarded. Her being drawn from line (3) is paid by nothing and is our choice.

**A real absence, in one sentence:** b = 0, she goes home along her springs, and how fast her clock runs then is form and not learned.

---

## 4. Would training go there?

**What is paid, in order**
1. *Where the face is and how it wears off* (D, μ, k, G). Very large, from the first step.
2. *A straight answer.* Seen from far off or through wide bells, the field is a plain push along p. It is paid from the first step if the profiles and P start above zero.
3. *The bend of the field.* To second order the force along one direction is

> −φ′(x − p) ≈ −φ₁(x − p) − ½φ₂(x − p)².

   The new part is the cross term **φ₂·x·p: her place times his.** The gain has a slope at zero: if the truth bends by ε widths per window, a model bent by e gains ½[ε² − (ε − e)²] per window. *Example:* ε = 0.02 over 2,400 windows is worth about 0.5 nat. The size of ε in people is not known.
4. *The ring.* Paid last and perhaps never. It needs him to stand near her home, close and for long, with g(0) > k.

**What simpler solution would training prefer?** Make every bell very wide. Then φ is a parabola, nothing bends, and two linear systems push each other. This is the honest rival. It beats the field unless people's answers really change sign or size with where they are.

**A fingerprint.** The bend does not come alone. In x² − 2xp + p² the three weights are tied as 1 : −2 : 1, with p in her own units. In any units, the middle weight squared is four times the product of the outer two. Whoever bends her answer to him must also bend how she wears off by herself, by half as much. A gated push can have the middle term alone. If a freely weighted model finds another ratio in all directions of her state, the field is refuted. That is a virtue of the idea and a danger to it.

**How much would be the room (FR5)?**
- *The straight answer:* exactly as much as in any design. FR5's Claim 2 holds here, and no home in her cures it.
- *The bend:* a room that is bell-shaped and adds itself to both faces cannot imitate it. In a linear world of bells every average of three factors around the mean, such as (her change)·(her place)·(his place), is zero. ∎ The bend makes it differ from zero. **So the claim "it depends on where she is" is cleaner of the room than "she answers him" ever was.** A room that is not bell-shaped, or one that comes and goes, can still leave such averages.
- *The side she is on* is slow, and by FR5 whatever is slow may partly be the room.

**He simply sits there.** With p fixed, the field cannot be told from other homes. Only when he moves does the bend show, or when she does.

**What no training result could ever show, because this forbids it**

| Forbidden | Kind |
|---|---|
| that a part goes along with him and also keeps what he left *longer* while he is there than when he is gone | form (Claim 2). **The first thing to test** |
| that he moves her sideways, around him and not to or from him | form. A sideways force would let her circle for ever while he sits still |
| that two of his looks at the same place in her space differ to her | form: four numbers per look. Within a window he reaches her through nothing else |
| that something in her turns on or off by chance | form, and a real loss (§5) |
| that he changes her homes | law, on purpose |

**Removal (Principle 5).** *Widen all bells:* her answer to the same change of his look no longer depends on how he came to it. *Homes in one point:* she keeps the side she is on for as long as he sits there. *No springs:* the side wanders sooner.

---

## 5. How it differs

**Is it more than a push with a gate?** In general power, no. A large enough gated network imitates any smooth law. As a form, yes, in three ways: the tie between following and forgetting (Claim 2), the slow side (Claims 3 and 5), and the 1 : −2 : 1 of the bend. All three come from one thing: *the look enters as a point from which distance is taken, and not as an arrow that is added.*

- **Attention.** Weights that fall with distance are attention with a distance kernel, and line (1)'s pull is one step of it with him as the only item. Attention sums what it finds. It has no place of its own that moves, so it has no side.
- **State-space models.** Lines (2) and (3) are one, in innovations form, with a nonlinear step. The standard ones add the input. Under a steady input they forget at a speed that does not depend on where the state stands. Here it does.
- **Memory networks** store the moment by slots. Nothing here stores his looks. Only where they have left her remains.
- **Continuous attractors** (ring networks) are the nearest relatives of the slow side. There the ring is in the wiring and is there without input. *Here the ring exists only around him.* That a symmetry gives a free direction is textbook physics.
- **Landscapes for cell fate** learned by neural networks (a recent paper in PRX, search extract only) *tilt* a potential by a signal. A tilt adds the same force everywhere. Here the signal moves the centre of a field, and the force differs from place to place.
- **Models of couples** (Gottman, Murray and colleagues, search extract only) add an influence that is a function of the partner's last affect alone. It does not depend on where one stands oneself.
- **Shepherding.** In Strömbom and colleagues (2014) sheep are drawn to their neighbours and repelled by a dog within a fixed distance; farther off they stand still. The dog halts when it is very near. Ranganathan and colleagues (2022) find three ways to move a flock: circling it, chasing it, and driving it from inside. From them I take the idea of reach and of a place inside the flock. I do not take the aim: *he is no shepherd here. Nothing says that he wants her anywhere.*
- **Earlier designs here.** W3 and Y2 were flocks of *headings* that align, with leaders. No one stood anywhere. EX6 had peaks standing in a learned space: its positions hold themselves, and looks draw peaks. Here nothing holds itself, and he may push.

**Against the operation carried on.** *Could it already say this?* In part. Its near ears are opened by H_s u, the slow visible face, so a product of "how her face has been" and "his look" is there. Its places s can also open one ear and shut another of opposite sign. So the bend at first order is **not new**. It cannot say Claims 2, 3 and 5: its amounts fade by a fixed λ, whatever he does and wherever she stands.

*What is lost here, and it is much:* no things that switch, so speaking and gazing are smeared; no two stories about him at once, only one guess and no doubt that widens while he is lost; no blinks that cover; no hidden strengths. Whoever had seen all her looks and knew her homes would know her. *Verdict on the whole: not a rival. A rival for one part,* the near push O with its fixed fading, and there it is shorter.

**Did it answer the gap "nothing new can arise between them"?** Half. The side is no property of his look or of her homes. It comes from the course the two have taken, and is gone without him. But it stands in her alone, and he has another in him. *It is hers, and he holds it.*

**In plain words.** *His face does not push her. It stands somewhere, and she stands somewhere, and what it does to her depends on the distance and the side. If he came to that smile from one side, she is now on the other, and she stays there while he smiles. When he looks away she goes home. Had he come to the same smile by another road, she would be sitting beside the same man with another face.*

**Open**
1. Whether people's answers bend at all, and in the ratio 1 : −2 : 1.
2. Whether any part of someone goes with the other and also lasts longer in his presence. If that is common, this form is wrong.
3. Shared rests of two living flocks.
4. What the one-guess form does where she stands close to him and a small error decides the side. Her own next looks correct her place; how fast, I have not worked out.
5. With both a push and a pull in one profile: how many rests, and how long she stays in the wrong one.

## Sources and what was read

**On the web.** *Read in part:* Strömbom et al. 2014, J. R. Soc. Interface (abstract, introduction, and the start of the results with the rules of the model; not its methods section). *Read only through a tool's summary of the page:* Ranganathan et al. 2022, arXiv 2211.04352, version 3. *Search extracts only:* the PRX paper on learned landscapes (10.1103/8vpj-bj7d), continuous attractor networks, Gottman and Murray, learned interaction kernels (Lu, Maggioni and colleagues). No search was made for the exact form "input as a moving centre of a field on a hidden state" beyond four queries. They returned no such design. That is no proof of novelty.

**Here.** The idea, the lines and the claims on homes and sides came first. *Then in full:* the FS brief, the operator decisions, Report 169, FR5. *Sections 4 to 6* of CCFR1 (its ideas for FS only up to the sheepdog), CCFR2 and CCFR3. *In part:* brief.md (goal, principles, most of the foundations section), W3, Y2 and EX6 (their openings), FB5 (its opening), CCFB2 §1, CCFD2 §2.0. *Not read:* all other designs, and the other files of this round. The brief suggested this field and its picture; CCFR1 and CCFR2 had sketched it in a few lines.

**Exact under their stated conditions:** Claims 1 to 4, the first part of Claim 5, the cap of §2.5. **Rough:** the rate in Claim 5, the pay in §4. **Taken over unchecked:** the carried counts.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
