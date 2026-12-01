# Seth & Friston 2016: "Active interoceptive inference and the emotional brain" (read in the original, 2026-12-01)

Anil K. Seth, Karl J. Friston. *Philosophical Transactions of the Royal Society B* 371(1708):20160007 (2016). doi:10.1098/rstb.2016.0007. PMC5062097, PMID 28080966. Theme issue "Interoception beyond homeostasis: affect, cognition and mental health".
URL read: https://pmc.ncbi.nlm.nih.gov/articles/PMC5062097/

**How it was read.** The text was read through the fetch tool in two passes over characters 0–100,000, which hold the body text; the remainder is references. The tool returns short verbatim quotes and a model-written account. The publisher site (royalsocietypublishing.org) returned 403. The earlier note `research/seth-2013-interoceptive-inference.md` covers Seth 2013 (TICS), which is a different paper.

## What it is / claims (exact)
- **A review. No equations, no model, no simulation.** The fetch tool confirmed that the text contains no numbered formulas; precision is described only verbally.
- **Abstract.**
  - "We review a recent shift in conceptions of interoception and its relationship to hierarchical inference in the brain."
  - "The notion of interoceptive inference means that bodily states are regulated by autonomic reflexes that are enslaved by descending predictions".
- **Interoception.** It "refers to the perception and integration of autonomic, hormonal, visceral and immunological signals".
- **Active inference.** "Resolving sensory prediction errors through action is known as active inference". "interoceptive predictions can perform physiological homoeostasis by enlisting autonomic reflexes".
- **Set-points as predictions.**
  - "descending predictions provide a homoeostatic set-point against which primary (interoceptive) afferents can be compared".
  - "The resulting prediction error then drives sympathetic or parasympathetic effector systems to ensure homoeostasis".
  - Concluding remarks: "visceromotor predictions are best interpreted as providing homoeostatic set-points that enslave autonomic reflexes."
- **Models are for control.** "generative models of interoceptive signals should be geared towards control or regulation of physiological variables".
- **Precision.** "Mathematically, precision is the inverse variance or reliability of a signal." "Precision can be regarded as a measure of signal-to-noise or confidence." "Those prediction errors that have been assigned high precision therefore have privileged access" (sentence truncated by the tool).
- **Allostasis versus homeostasis.** "the balance between homoeostatic reflexes and more goal-directed allostatic behaviour rests upon the confidence" (truncated). Allostasis is not formally defined.
- **Emotion.**
  - "emotional experience and experiences of embodied selfhood emerge from top-down inference".
  - "Emotion or affective content then becomes an attribute of any representation that generates interoceptive predictions".
  - "emotional feeling states can be seen as the joint content of interoceptive predictions" (truncated).
  - "affective contents depend primarily on interoceptive predictions rather than prediction errors".
  - Valence is not defined as a separate quantity.
- **Self and other.**
  - "embodied selfhood rests on the multimodal and amodal predictions that distinguish self-related from non-self signals".
  - On the social self: "my experience of being 'me' is shaped by how I perceive others' perceptions of me".
- **Sensory attenuation in action.** "to enable predictions about the consequences of action to be fulfilled, we have to attenuate proprioceptive prediction errors". Otherwise these "deliver unequivocal evidence that we are not, in fact, acting". Attenuation "rests on reducing the precision of proprioceptive prediction errors."

## Results and conditions (claims, not results; no data in the paper)
- **Autism.**
  - Autism is described as "false inference that results from a loss of prior precision, relative to sensory precision."
  - "a failure to attenuate the precision of interoceptive prediction errors" would make infants hypersensitive. In consequence "the autistic infant could never learn that the nurturing and prosocial (m)other were the same hidden cause".
  - The account involves "the inability to ignore the absence of interoceptive signals associated with nurturing", and a failure of "a proper attribution of the agency to the interoceptive consequences of prosocial interactions".
- **Depression and fatigue.**
  - Noisy interoceptive afferents lead to "lower precision-weighting of (i.e. reduced attention to) ascending interoceptive signals".
  - The resulting loop: "greater reliance on prior predictions generates increasingly large and unreliable interoceptive prediction errors".
  - Alternatively, a "generalized belief of low allostatic self-efficacy following prolonged (experienced) dyshomoeostasis may trigger depression". This is from Stephan et al. 2016, covered in research/stephan-2016-allostatic-self-efficacy.md.
- **Timescales.** Interoceptive prediction errors act "at different hierarchical levels and timescales". No formal treatment is given.

## Relevance to the internal-state design
- **Reading the partner through one's own body: the developmental form.** The (m)other argument says the infant must learn that one hidden cause, the caregiver, explains both exteroceptive cues and the interoceptive consequences of being nurtured. That is a concrete statement of what "learning the bond by living" means: the bond variable is a latent cause linking the partner's observable behaviour to changes in one's own interoceptive state. The failure mode the paper names is mis-set precision. If interoceptive prediction errors are not attenuated, the shared cause is never inferred.
- **Set-points as predictions → satiation.** If the bond setpoint is a descending prediction and action exists to cancel prediction error, then at zero error nothing drives further action. This gives satiation, but only if the prediction itself is not pushed upward by learning. The paper gives no analysis of setpoint drift.
- **Affect from predictions, not errors.** This is a design constraint: the felt or affective readout should come from the agent's predictive state (the content of the predictions about its body), not from the raw error signal. This contrasts with the Joffily–Coricelli and Hesp-style readouts, which track change in error or precision.
- **Depression loop as an instability.** The noisy afferents → low precision → reliance on priors → larger errors loop is a positive-feedback route that a stability analysis of the state dynamics should rule out, for example by bounding how fast precision estimates can fall.
- **Limits.** The paper is verbal only: no equations and no testable parameters. Use it for constraints and failure modes, not derivations.

## Sources
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5062097/ (two fetch passes, 2026-12-01)
- PMC ID lookup: https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?ids=10.1098/rstb.2016.0007
