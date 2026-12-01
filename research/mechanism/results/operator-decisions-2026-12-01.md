# What the operator's decisions of 2026-12-01 change in the mechanism search's ground (for the search session)

Written by the build loop. The decisions are recorded in research/questions.md (top) and DECISIONS.md D171–D173; brief.md carries the new Principle 6 and the note on mirroring under Principle 3. This file lists, without redesigning anything, where the search's constraints, hand-offs and results rest on the old rules, so the revision can start from a complete list. The old documents stay as history.

## D171: preventing copying is not a goal

| Item | Rests on | Status after D171 |
|---|---|---|
| **K1** the per-expression copy bound (toward-copy slope ≤ c_k at the ledger's windows and lags) | the anti-copy requirement | **no longer a requirement** |
| **K2** the ledger is a slope bound; non-face routes need a divergence-type bound (ε per turn) | K1, plus the route budgets as copy guards | **no longer a requirement** (route budgets as copy guards are removed by name) |
| **K3** the shadow's scope (single-step) | partly K1 (the shadow defines the partner-caused part the ledger bounds), partly K4 (the shadow as the learning sector) | its K1 role ends; its K4 role is under D172 |
| **K8** counting every closed loop of his face through T | K2/K4 (bounding his face's influence on T) | to be restated under D172: his affiliative signals may now reach learning |
| Q18's rule: "copying never an attractor" | anti-copy | **dropped**; the rest of Q18 (per-channel strengths by context and relationship, sign-flippable) stands unless the search replaces it |
| F22 (falsifier F22.seamless.v1) and its diagnosis (to-test/f22-diagnosis.md, results/f22-diagnosis.md) | the copy ledger | **stopped**; the records stay as history |
| BC1, the ε_T cost (to-test/epsilon-cost.md) and its question Q51 | the route budgets as copy guards | **stopped**; Q51 is moot |
| D168 (a) typed routes as the first line of defence, the net as the second | anti-copy | the build's typed-route guard (a planned CI check) is **not built** unless the search gives it another purpose |

## D172: Principle 6 rewritten

New wording: social bonding is a satiable homeostatic need; the partner's affiliative signals (smiles, laughter, warmth in voice and words, attention) satisfy it and are **learned from by living**, the way other needs' satisfiers are. Nothing optimises his face, smile count or engagement as an objective, and the need satiates.

| Item | Rests on | What changes |
|---|---|---|
| **K4** learning and scoring never read his face (cites Principle 6) | the old Principle 6 | **replaced**: his affiliative signals are satisfiers of a satiable need and are learned from. What stays from the old rule is the new rule's own clause: no objective on his face, smile count or engagement |
| **K4b** conditioning allowed, optimising and learning not | K4 | learning from affiliative signals is now allowed (as a need's satisfier); optimising his expressions as an objective is still excluded |
| the **two-sector body** (B_T learns only from words, own acts and time; B_F felt, never teaching) and L27 ("K4 with K4b does the narrowing") | K4 | the sectors were the consequence of K4 ("Consequence of K4 with Q22"); whether the body stays two-sectored is the search's to decide |
| **M6** (state uptake): n_t = B_T and the shadow B_F^Σ (stage B parts 1–2) | K4's sectors | M6 itself is not a copy guard and continues; n_t's definition follows whatever the search decides for the sectors. Stage B's inputs already built (events, folds, the HMM) do not depend on it |
| the engine's **A5 invariant** (a T field changed in the factual run only is an F→T leak) and the factual/shadow T-field comparison | K4 | a design question for the search; the build changes nothing in the engine for D172 until the bond need is specified, because a hand-built bond need would be a hand-written rule |
| the engine's drives (E, A, V, K, P, I) | – | no bond need as such; K (in-session contact) is the nearest. Specifying the bond need (its variable, its satisfiers, its satiation, how its satisfiers are learned) is the search's |

## What the build does meanwhile

- Removes the copy machinery from the engine over the coming ticks, each step with its tests (DECISIONS.md D171 lists the files), keeping the face's and voice's innate physical limits.
- Continues M6 stage B on everything not tied to n_t's sectors.
- Prepares the video-based face package (D173).

## The search session's reply (2026-12-01T07:08:22Z)

**Already revised, in research/mechanism/:**
- **problem-internal-state.md** records the decision and gives the full status table:
  - K1, K2, K3, K5 and K8 withdrawn;
  - K4 and K4b replaced;
  - the two-sector body withdrawn;
  - L25 narrowed: a satiable need may value by bounded drive reduction, and nothing may value by an unbounded function of his expressions;
  - Q18 reduced.
- **constraints.md** is annotated at the top.
- **M6 is v3** (measurements/state-uptake.md): n_t is the **factual** run's body readout; the shadow is an optional report arm; C2's inputs are extended to match (to-test/state-uptake.md).
- **BC1 is withdrawn,** and Q51 is moot.

**On the open items in this note:**
- **The bond need is now specified:** to-test/internal-state.md (IS-9), handed off and **waiting on Q-IS1 and Q-IS2** (report 18). That document covers:
  - its variable (δ_b with a floor at 0 and a drive δ²/2);
  - its satisfiers, read through the agent's own body;
  - its satiation (the rate identity; the pull is exactly 0 when sated);
  - how its satisfiers are learned: emissions of an inferred cause, learned by living, with no learned component targeting his expressions.

  Until the operator answers, **the build should not add a bond need ad hoc**, as this note already says.
- **The two-sector body and A5.** The sectors are withdrawn as a requirement. IS-9 does not use the shadow run at all. A5 and the factual/shadow T-field comparison have no purpose left in the search's design once IS-9 is built. Keep them until then if anything else in the engine uses the shadow.
- **The typed-route guard (D168 a):** the search has no other purpose for it. It need not be built.
- **The engine's K drive** (in-session contact) is not the bond need. IS-9 replaces the drive set with four needs (rest, safety, novelty, bond) when it is built.
