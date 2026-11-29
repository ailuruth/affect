# Context effects produced by question orders reveal quantum nature of human judgments (Wang, Solloway, Shiffrin & Busemeyer 2014)

Citation: Z. Wang, T. Solloway, R. M. Shiffrin, J. R. Busemeyer. "Context effects produced by question orders reveal quantum nature of human judgments." *PNAS* 111(26):9431-9436, 2014. doi:10.1073/pnas.1407756111. PMC4084470.

What I read: the PMC article page, through WebFetch only. The PMC HTML served a captcha to direct download and the article is not in the PMC open-access subset, so I could not get the text itself; WebFetch returned paraphrase with short quotes, in two passes (model, data, Table 1, Figure 1, discussion; then the Clinton-Gore cells, assumptions and conclusion). **Read through a summariser, not verbatim.** Not read: the Supporting Information (lab experiments, alternative models), and Wang & Busemeyer 2013 (*Topics in Cognitive Science* 5:689-710; Wiley returned 403). The algebra below is my own and was checked numerically.

## The object
- Belief state: a unit vector S in a (high-dimensional) Hilbert space; a mixed state (different people with different S) is allowed.
- Each answer is a subspace with projector: P_A ("yes" to A), I − P_A ("no"); same for B. Answering projects the state and renormalises (Lüders rule).
- p(A yes, then B yes) = ‖P_B P_A S‖²; p(B yes, then A yes) = ‖P_A P_B S‖². Order effects arise when P_A and P_B do not commute ("incompatible" questions); compatible questions give no order effect.
- **QQ equality** (parameter-free, a priori): q = [p(AyBy) + p(AnBn)] − [p(ByAy) + p(BnAn)] = 0, equivalently in the off-diagonal cells q = [p(AyBn) + p(AnBy)] − [p(ByAn) + p(BnAy)] = 0.
- Why it holds (my derivation): p(AyBy) + p(AnBn) = ⟨S| P_A P_B P_A + (I−P_A)(I−P_B)(I−P_A) |S⟩ = ⟨S| I − P_A − P_B + P_A P_B + P_B P_A |S⟩, which is symmetric in A and B. So the sum of the agreeing cells is the same in both orders for any two projectors and any state. A numerical check with random projectors (d = 2, 5, 8) gave |q| < 3×10⁻¹⁶ alongside order effects up to 0.36. The paper states the same result through the "law of reciprocity" |⟨T|V⟩|² = |⟨V|T⟩|².
- Assumptions: the two questions are asked back to back, with no new information between them, and the second answer is made from the normalised projection left by the first.

## Data (numbers as returned)
- 70 national representative surveys (66 Pew, 2001-2011, plus Gallup polls; 651 to 3,006 respondents each) and two laboratory experiments (each > 100 respondents; details only in the SI).
- Pew set: order effects significant overall (χ² test p = 0.0004); q not different from 0 (p = 0.4625).
- Clinton-Gore (Gallup): order effect χ²(3) = 10.14, p < 0.05; q = −0.003, χ²(1) = 0.01, p = 0.91. Yes-rates as read from the table: Clinton first 53.5%, then Gore 66.7%; Gore first 76.2%, then Clinton 58.8%.
- White-Black: order effect χ²(3) = 73.04, p < 0.001; q = −0.02, p = 0.46.
- Rose-Jackson: order effect χ²(3) = 67.19; q = 0.1514, χ²(1) = 28.57, p < 0.001, i.e. QQ **violated**. Information was inserted between the questions, so it breaks the assumption, and it was excluded from the 70.
- Across 72 studies the paired context effects correlate r = −0.82 (−0.73 without two extremes) against the predicted slope −1; for the 17 studies with order effects > 0.10, |q| relative to the order effect falls towards zero as order effects grow.
- Alternatives (repeat-the-first-answer, anchoring-adjustment) are treated only in the SI; the main text says no classical theory imposes the q = 0 plane within the 3-D space of possible context effects. No Markov or Bayesian comparison is in the main text.

## What it offers for a relational affective state
- **What the state is.** A vector state on which events act as projections, with no stored answer: the answer is created by the measurement, and it changes the state. For the emotion engine, an event (his remark, my reply) that "asks" the state a question is an operator; its order relative to other events matters exactly when the operators do not commute.
- **A precise consequence for V_self ⊗ V_other.** Operators that act on one factor only (A ⊗ I on mine, I ⊗ B on his) always commute. So in a tensor-product state, **an event that touches only his factor and one that touches only mine cannot produce an order effect**; order effects need two events on the same factor that do not commute, or an entangling event. This turns the design idea into a falsifiable claim: if "his good news, then my bad news" and the reverse leave the agent in measurably different states, at least one of the two events is not factor-local.
- **A cheap signature to test.** The QQ equality is a zero-parameter check of whether an agent's state updates are projective-and-renormalised. If the agent's read-outs are probed with two incompatible questions in both orders, q ≈ 0 with non-zero order effects is evidence of projection-like updating; a generic recurrent net will not satisfy it unless forced.
- **How emotion about him could form.** Not addressed: the states are attitudes to politicians, not affect, and nothing is relational.
- **Reading him through its own body.** Not addressed.

## Limits
- Read through a summariser; the lab studies and alternative-model analyses were not seen.
- The data are aggregate response frequencies over people, not one person's dynamics.
- QQ is a property of projective updates, not of tensor products. A relational tensor state inherits it only if events act as projectors with renormalisation, which a learned engine need not do. Order effects in general are produced by any state-dependent update (any RNN), so an order effect alone is no evidence for the relational structure.
- The model gives no theory of *which* questions are incompatible.

## Relation to existing repo notes
- **altafini-2013-signed-consensus.md**: the gauge transformation D = diag(±1) is a factor-local, commuting change of basis. In a relational state, flipping the sign of a relation is likewise a factor-local operator, and so by itself it can never cause an order effect.
- **social-appraisal-synthesis.md**: the "inference only under uncertainty" result (van Kleef 2004a) is the kind of state-dependent effect where order could matter: his anger before or after his concession should mean different things. The QQ check gives a way to tell projection-like updating from other order effects.

## Verdict
watch (as a test, not a mechanism). It gives the cleanest zero-parameter signature of operator-on-state updating in human judgment and, applied to V_self ⊗ V_other, the sharp rule that factor-local events commute.
