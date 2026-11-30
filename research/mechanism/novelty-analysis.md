# Why every candidate has failed the novelty test, and what a workable test could be (analysis, 2026-11-30)

This analysis is written to help the operator answer report 3 (reading A or reading B). It argues from the record of four candidates, seven sketches and their critiques. It does not change the rule: critics apply reading A until the operator answers.

## 1. What the critics have actually applied

The README's test: a mechanism built from existing parts counts as new if it shows a capability the existing methods cannot, stated concretely, as attention and the Transformer were built from existing parts.

Every critique so far read this as **reading A**: the capability is not new if *some* existing mechanism, *anywhere*, shows it in an equivalent problem. Under that reading each candidate was matched to prior work outside the domain:

| Candidate | Capability claimed | Where the critic found it |
|---|---|---|
| 1, dyadic map memory | route-general one-shot binding | TEM-t (spatial navigation), Ritter 2018 (meta-RL) |
| 2, character reading | coordinate-free reading in one's own coordinates | InputDSA App. G.1 (neuroscience model comparison), Euclidean alignment (BCI transfer) |
| 3, concern attention | affect bound to content, refreshed by return | EntNet (QA), MemoryBank (companion memory), FAtiMA (agents) |
| 4, face-led speech | the face previews and constrains the words | Fisac's t-predictability (robot motion), concept bottlenecks (vision) |

## 2. Why reading A is hard to meet for any candidate

Two facts make reading A close to unsatisfiable for a capability stated concretely enough to test.

1. **General learners reach any stated capability in principle.** A recurrent network or a transformer can represent any automaton, mapping or memory policy that a candidate names, given data (merrill-2024, knorozova-ronca-2024; the algebra round's synthesis). So a capability phrased as "can represent or compute X" is always already available somewhere.
2. **Mechanisms travel between fields.** Every concrete computation a candidate used (soft lookup, path-integrated keys, invariant features, slot memory with refresh, bottlenecks) has been used in some field for some problem. So "has this computation been used for an equivalent problem anywhere" almost always finds a match, because "equivalent" stretches easily.

**The test applied to attention.** Attention would have failed reading A in 2014:
- Bahdanau's alignment is a softmax-weighted average of encoder states: Nadaraya–Watson kernel regression with a learned kernel, decades old in statistics (research/new-mechanisms-synthesis.md §1 records the same finding: "by the project's parts test, attention is a recombination too").
- What made it new was not a computation absent from the world.
- It was a **measured capability on a measured bottleneck in one problem**: translation quality that did not collapse with sentence length, where the fixed-vector encoder–decoder did. It was shown against the strongest methods *for that problem* under matched conditions.

## 3. What a workable test would need

If the goal is mechanisms "on the level of what attention and the Transformer were when they appeared", the historical cases suggest three conditions together:
1. **A measured bottleneck in this problem**: a number showing where the current core, and the strongest existing methods *used for this problem*, fail (L19).
2. **A mechanism whose reason to exist is that bottleneck.**
3. **A measured gain on held-out data** against those methods, under matched data and compute, judged on internal state (E1–E3), not surface face-matching (Q15).

That is report 3's reading B, made operational by conditions 1 and 3. Its weakness: it calls a mechanism "new" when it is new *to this problem*, even if the same computation exists elsewhere. Attention's case suggests that is exactly how such advances have been recognised, but it is a weaker claim than reading A, and the operator may prefer the stronger one.

## 4. What each answer would change

- **If A stays:**
  - The search continues as now. Most candidates will fail at the novelty step, as all four have.
  - The work that still adds value is: the constraint set (constraints.md), the measurement specs, and components that improve the build core without claiming novelty.
  - A genuinely new computation remains the target, but nothing in the record suggests the reading-and-design loop is close to one.
- **If B (with the three conditions):**
  - Candidates 3 (concern attention) and 4 (face-led speech) were judged "new pending measurement" under B. Both still failed on concrete safety and design grounds and stay dropped.
  - The bottleneck measurements become the first hand-offs. That is report 4's C2: the face-foretells-words measurement is ready.
  - New candidates would be designed to answer whatever those measurements show.
- **Either way:** report 4's C2 (measurement hand-offs) is what lets real data steer the search. Without it, the search can only ever reach the Mac through a candidate that survives a paper critique, and none has.

## 5. The author's view

Stated plainly, and for the operator to overrule:
- Reading A, as the critics apply it, is a standard no mechanism in this field's history would have met at the time it appeared.
- Reading B with the three conditions above is closer to how attention earned its place.
- The more important of the two open questions is C1/C2. Real-data measurements are the step the search has most lacked.
