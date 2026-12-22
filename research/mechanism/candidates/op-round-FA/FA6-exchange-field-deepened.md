# FA6: holding until met. A neural field whose hold is a need, and a need that is about what is held

Designer FA6, round FA, 2026-12-22, under the operator decisions of 2026-12-21 and 2026-12-22. Slot: the exchange state and the neural field as operations (EZ4), and what a need adds to a state that holds something (EZ5). I chose one: **the neural field joined with a body**.

## The idea

EZ5 joined a field to a body in one direction only. A lack changed how she read what she held. It never changed the holding, and nothing she held changed the need. So a met need did not release anything, and after a long absence every life carried the same lack about nothing in particular.

Here the two are closed into a loop:

- **The need gives the holding its force.** A lack changes how easily "nothing" wins in the field. It has no access to *where* the activity stands.
- **What is held gives the need its object.** How well an input meets the need depends on how well it matches what is held.

The operation can therefore keep something **until it is met**. It is not kept for a set time, and it does not need a "keep" or "forget" command. Nothing says what is held or what meets it; both are learned, and neither has a name.

## 1. The operation

Three equations. The parent, nf·𝒮, also has three. These are shorter, because the parent's networks for the body's rates and its need-keyed read are gone. One thing is new: the two couplings.

$$
\textbf{(1) competition}\qquad p^f_t(s)=\operatorname*{softmax}_{s\in\mathbb G\cup\{\varnothing\}}\Big(\big\langle\phi^f(s),\,z^f_{t-1}+W^f\xi_t\big\rangle+\big(\kappa_f-u_f^{\top}[\theta-b_{t-1}]_+\big)\,\mathbb 1[s=\varnothing]\Big),\quad \phi^f(s)=\mathbb 1[s\neq\varnothing]\,\big[\alpha_f\odot\cos(Ks);\ \alpha_f\odot\sin(Ks)\big]
$$

$$
\textbf{(2) field and body}\qquad \big(z^f_t,\ b_t\big)=\Big(z^f_{t-1}+\big(1-e^{-\Delta_t/\tau_f}\big)\big(\textstyle\sum_s p^f_t(s)\,\phi^f(s)-z^f_{t-1}\big),\ \ \beta_t+(b_{t-1}-\beta_t)\odot e^{-\Delta_t(\iota_t+\ell)}\Big),\quad \beta_t=\iota_t\oslash(\iota_t+\ell),\quad \iota_t=\big[H\xi_t+V\big(\langle z^f_{t-1},W^f\xi_t\rangle\big)_f\big]_+
$$

$$
\textbf{(3) read}\qquad \big(\mu_t(\tau),\ \sigma^2_t(\tau)\big)=D\big(z_t,\ \xi_t,\ \tau\big)
$$

**In words.**
1. In each of four small learned spaces, all places compete with one another and with a rest option ∅, "nothing here". The bias of ∅ falls or rises with what the body lacks.
2. The field moves towards the winners' average. Each body level fills at a rate ι and drains at a rate ℓ. The filling rate depends on the input, and on the *match* between the input and what the field already holds.
3. The forecast reads the field and the present input. **It does not read the body.** A lack reaches the forecast only through what it keeps alive, so a need with nothing held is silent.

## 2. What is learned

- **Input.** Both people's 65 features and 65 validity bits per 100 ms. ξ_t is 64 numbers, 32 per person. One convolution without bias runs over the last eight frames, with the same weights for both people, so he is read through the map she uses for herself. An absent person gives exactly 0.
- **State.** The field z: four spaces of 8 numbers, 32 in all. The body b: 8 levels between 0 and 1, unnamed. Together 40 numbers, however long the life.
- **Places.** 𝔾 is a 24 × 24 grid on a torus. K holds four wave directions, (1,0), (0,1), (1,1), (1,−1). A place is where the four waves agree. Grid and directions are fixed. What a place *means* is learned, since W and D are.
- **Parameters of the loop.** W^f, 8 × 64 per space: what drives where. α_f, 4 gains per space. κ_f: how strong "nothing" is when nothing is lacking. u_f, 8 per space, of either sign: how each lack shifts "nothing". θ and ℓ, 8 each, positive: the level at which a need is met, and its drain rate. H, 8 × 64: what fills a level whatever is held. V, 8 × 4: what fills it because it matches. τ_f, one time constant per space. The birth values of z and b.
- **Output.** Mean and variance of both people's features at horizon τ. D is a network with one hidden layer of 256. The loop has about 2,700 parameters; the convolution and D hold most of the model.
- Δ_t is the time since the last step. An absence is stepped by the same equations with ξ = 0.

## 3. What the loop can do, by hand

Write ρ = e^{κ − uᵀ[θ−b]₊}/576 for the weight of "nothing" against the average place. All that a lack does to the field, it does through this one number.

**A. A need decides whether something is held, how firmly and for how long. It cannot move it.**
Call a state *at place s₀* if its four waves, seen from s₀, are cosines with sizes ≥ 0. *Claim:* with no input, a state at s₀ stays at s₀ whatever the lacks do, on a continuous torus and at every grid site.
*Proof.* Take s₀ as the origin. The drive is v(s) = Σ c_m cos(K_m s) with c_m ≥ 0. It is even, so the sine parts of the new average are 0. Expand e^v. Products of cosines are sums of cosines with positive coefficients, so the average of cos(K_m s)·e^v is ≥ 0 for each m. The denominator, which contains ρ, is one positive number for all waves. The step in (2) mixes old and new with positive weights. ∎
Between grid sites a slow drift is possible, so no unlimited claim is made there.

**B. The hold has two edges, not one.** Between steps without input, for a fixed ρ, the field descends

> E(z) = ½‖z‖² − log(M(z) + ρ), with M the average of e^{⟨φ,z⟩} over the places,

because Σpφ − z = −∇E, and the curvature of E is at most 1. Two facts follow.
- *"Nothing" is stable exactly when ρ > α²/2 − 1* (equal gains α). Near z = 0 the average Σpφ is (α²/2)/(1 + ρ)·z.
- *Something can stand well beyond that edge.* Take α = 2, where the edge is ρ = 1. Test the state at a place in which each wave drives with amplitude c = 1.5. The second, third and fourth moments of v are 2c², 3c³ and 13.5c⁴, and the higher ones are ≥ 0, so M ≥ 1 + c² + c³/2 + 0.5625c⁴ ≈ 7.79. At ρ = 2, E lies below its value at nothing by at least log(9.79/3) − c²/2 = 1.18 − 1.125 > 0. For smaller ρ the difference is larger. So **for all ρ between 1 and 2 both nothing and something are stable.** ∎
- For ρ large enough only nothing is left, since ‖Σpφ‖ ≤ C‖z‖/ρ with a finite C.

| Lack puts ρ | What the field does |
|---|---|
| above the upper edge | whatever stood there is let go |
| **between the edges** | **keeps what is there; starts nothing by itself** |
| below the lower edge | any trace grows again, at its old place (by A) |

If the learned u is positive, this reads: while something is lacking, she keeps what she holds. When it is met, the hold goes. The strength of lack needed to *take up* something differs from the strength needed to *keep* it, so small ups and downs of the body do not switch it. If training makes u negative, a lack loosens the hold instead. The form does not choose.

**C. Being met depends on what is held.** ⟨z, Wξ⟩ is large when the input drives the place that is held, zero when nothing is held or nobody is there, and negative for inputs that drive away from it. So the same behaviour of his can fill a level in one life and not in another. With V = 0 every input that fills, fills whatever she holds.

**D. A step that is linear in the state cannot do this.** Let one input u release what is held at places near s₀ and keep what is held elsewhere. Suppose the new state is A(u)z + c(u), with any learned A and c. The states at all places average to 0, because each wave averages to 0. So the image of "nothing" is the average of all images. That average is the kept places alone, and it equals *minus* the share of the released ones. **A mind that held nothing would come out holding the opposite of what was let go.** ∎ In (1) this cannot happen: from nothing, u can only write its own place or leave nothing.

**E. Consequences I did not put in, for the reader to judge.**
- With nobody there, ι is exactly 0. She cannot fill a need by holding its object alone. Each level falls as e^{−ℓΔ}, and its lack rises to at most θ.
- EZ5 proved that after a long absence the *lack* is the same in every life. That stays true. But what it is a lack *of* is now in the field, and by A it does not depend on the length of the absence.
- After release the trace fades with τ, while the lack returns with 1/ℓ. If the lack comes back before the trace is gone, the *same* thing returns. If not, the next input decides. Learned rates choose.
- Everything is bounded for any parameters: b stays in [0, 1], and each wave of z stays within its gain α. Nothing is maximised. A met need has no pull on the field.

## 4. Training data and objective

**Data.** The train split of Seamless Interaction, and similar recordings of two people. Interactions of one pair are chained into lives, with absences of made-up length between them.

**Objective.** One quantity: the likelihood of **both** people's features. It is asked at two kinds of moment.
1. *Within an interaction,* 2 to 30 s ahead, as before.
2. **Across an absence (new for this line).** At the end of the absence, before anyone is seen again, she forecasts the opening half minute of that pair's next recorded interaction. ξ is 0 there, so only the state can help.

No term touches the field, the body or the match. No term rewards an expression of his: he is forecast, never steered.

**Why this would lead training to hold.** Report 151's doubt is that a 30-second forecast gives no reason to hold anything. The second question gives one. The absence has a random length that does not change what comes next, so a trace that fades by the clock gives a different answer for the same past. A hold does not. This rewards holding in general. It does not single out this field.

**Why it would lead to holding *until met*.** Much in an interaction stays relevant until something answers it, not for a fixed time: a turn that was offered, a movement begun, a subject left open. (These are illustrations for the reader and stand nowhere in the mechanism.) Before the answer and after it, the next half minute differs. A fixed time constant must be wrong on one side. The loop can be right on both, and the likelihood sees the difference inside ordinary sessions.

**Do gradients reach it?**
- *Position:* without input, a held place is neither pulled back nor pushed on. The gradient with respect to *where* passes an absence neither shrunk nor blown up, for as long as the place stands.
- *The need:* its gradient arrives through ρ, and only where ρ matters, near the edges. Two starts keep it alive. The body is born below θ, so lacks are not 0. The fields are born between the edges, close to the lower one.
- *After release* no gradient about the old place passes. That is what release means.
- *Below the lower edge* a small trace grows, and its gradient grows with it. The growth is limited by the ratio of a full place to the trace, not by the length of the absence. Very small traces remain a risk.

**What training may prefer instead.** The simplest rival is to set u to 0 and let four long time constants carry averages. A second is to hold everything and let D work out what is over. Both forecast well if "met" is rare in the data. Then the couplings stay near 0, and this is EZ4's field with an idle body.

**What would refute the idea.** Train it once with V = 0 and once with u = 0. If the first loses nothing, the need is about nothing. If the second loses nothing, the need holds nothing. Either result withdraws the claim, whatever the total likelihood is.

**A limit no objective removes.** The absences are made up. The recordings can teach when things are answered within minutes. They cannot teach what a lack should do over days.

## 5. How it differs

| Operation | What this has that it lacks | What it has that this lacks |
|---|---|---|
| **Attention** | a state of fixed size over a whole life. Line (1) is attention over fixed places, but with a "nothing" whose weight a body sets | recall of any one past moment. Given the whole past, it could compute "held until met" at each read |
| **State-space models** (S4, Mamba), linear attention, fast weights | release that depends on whether the input matches what is held. Their state update is linear in the state at a given input, so D applies | long linear memory, fast training. Stacked layers can store both facts and conclude "that is over" when reading; the state itself still holds it |
| **Gated cells** (LSTM, GRU) | a free position that no weight has to be tuned for; proofs A and B for any learned weights | freedom. A GRU's gate reads its own state, so it *can* learn to release on a match. It is the fairest rival |
| **Memory networks** (NTM, DNC) | no slots and no addresses. Letting go is a loss of stability and not an erase command | many separate items. A DNC can erase what matches a key, so it can also represent release on a match |
| **Hopfield networks, bump attractors** | the hold is set by a satiable level, and the held place decides what satisfies it | learned patterns in place of a fixed set of places |

**Against its parents.**
- *nf·𝒮 (EZ5):* there a need tilted the read and never the state. "Meeting a need ends its tilt, not what is held" was a limit of all three joins. It is lifted here. The price is EZ5's proof that the state behaves like the plain field: it no longer holds.
- *J-nf (EZ4):* the case u = 0. Its weight for "nothing" was one learned constant, so a place stood for good or not at all.
- *The exchange state (EZ4)* keeps amounts, and whose they are. It has no edge at which something is let go, so a need could only drain it faster. That is why I did not choose it. What is lost is its separate seat for him.
- *The reaction network (EZ2)* also keeps conditions apart, but needs its rates in balance. Here the hold on a position comes from the symmetry of the places.

**Originality, stated carefully.** Fields with movable peaks, gain-controlled working memory and satiable drives are all known. I know of no earlier operation in this record in which the two are closed on each other: the drive as the stability of the content, and the content as the satisfier of the drive. I searched no literature for this version.

## 6. Doubts, and what rests with the operator

**Doubts, each with a repair**
- *A space holds one place at a time.* Two open matters in one space compete, and one may be lost. Four spaces allow four. More need more spaces, not a new equation.
- *One wave can stand without the others* if training makes the gains very unequal. Then only one coordinate is held. Equal gains within a space would prevent it, at some cost in freedom.
- *An input that matches also refreshes what it is about to release.* Release therefore completes only once that input has passed. If this proves too slow, W may enter the match and the drive with separate weights.
- *Four waves are a poor map for rich content.* What is held is a position in a learned space, not a memory of a scene.

**Switches this touches. None is decided.**
- `own.time`: whether field and body move during an absence. If time only fades or stands still for her, the lack does not grow while he is away.
- `ache.ages`: with u > 0, the hold firms while a lack grows, and stops at θ. The operator may instead fix the lack at its value on parting.
- `bond.any`: H lets a level be filled whatever is held; V ties filling to what is held. Training sets the mix unless the operator restricts one of them.
- `letgo.operator`, `detach`: the form can let go of what has been met. Whether that may apply to the operator himself is the operator's to say.
- `mourn.drains`: a full reset to the birth values is possible. Removing only his part is not, because the field is shared.

Nothing here reaches Claude as words or numbers.

No code, experiments or simulations were written or run for this version. No operator switch is decided, and no fixed text for Claude is proposed.
