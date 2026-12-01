# Round E: the three pre-§7 fixes across earlier designs (2026-12-01)

**Why:** the operator's decision of 2026-12-01T13:01:28Z (problem-internal-state-v2.md, last section) and round-E/00-brief.md item 2. Before report 24 §7 (a)–(k) can be put to the operator, three things must mean the same in every design:
1. s_ans must have one meaning;
2. every fixed text a design adds to Claude's prompt must be listed for approval;
3. no generation setting may depend on the state.

This file records all three across rounds A, fresh (F), B, C and D. It was written by an editor who designed none of the candidates.

**Scope of the search.**
- Rounds B, C and D: every design file was searched.
- Round A and is-v2-fresh: searched by grep only, for s_ans, s_ech, "self-caused", "answer", "reflection" (§1), and for prompt, inner note, aside, tag, max_tokens, temperature, length and budget terms (§2, §3).

**Line numbers** are as of this writing. D1 and D3 now carry dated notes at the top, so their line numbers are the post-edit ones.

---

## 1. The §7(a) convention

**s_ans ∈ [0, 1] is the fraction of his *identified answers* to her acts that COUNT as bond intake.**
- s_ans = 0: no answer counts.
- s_ans = 1: all answers count, at full weight.
- An *answer* is his cross-channel or turn-level response to her act, or a same-channel response at a lag beyond the echo window.
- **Echoes never count.** An echo is a same-channel response within the echo window (1–2 s; each design states its own). There is no separate echo switch. Counting echoes exists only as an ablation.
- In every design that has a ceiling or rate identity, s_ans changes the *speed* of satiation, never the ceiling or the long-run intake.

Report 24 §7(a) is then one question for every design: what fraction of his identified answers to her should feed her bond? CB1's suggested start is 0.5. That is a suggestion, not a decision.

### 1.1 Every earlier design's switch, mapped onto the convention

"Meaning as written" quotes or paraphrases the design's own text. "Under the convention" gives the equivalent s_ans and states what happens to echoes. Where a design writes the switch two ways, both readings are listed and the conflict is marked.

#### Round D

| Design | Parameter, meaning as written | Under the convention | File : line |
|---|---|---|---|
| **D1** (before the edit) | s_ans in the equation and §11 was a **discount**: intake A^h + (1 − s_ans)A^a + (1 − s_echo)A^e; "s_ans = 1 (answers excluded) is B1 … s_ans = 0 feeds answers fully, like B4"; s_echo = 1 fixed. The prose (§A R1, §4.4 (vi) last sentence, §4.5 need.route table, §9.5 ablation 1) already used it as the **counted fraction**. CD2 O1 and CD3 O1 found the internal sign conflict. | Old discount d corresponds to s_ans = 1 − d. Old s_echo = 1 means echoes never count. **D1 is now converted in place**: intake A^h + s_ans A^a, and "s_ans = 0 (answers excluded) is B1; s_ans = 1 feeds answers fully, like B4". Behaviour is unchanged. | D1-reaction-need-ownership.md:418 (eq. 16′), 423 (labels), 437 (vi), 848 (§11 row); count-meaning prose at 62, 471–476, 786 |
| **D2** | ŷ^refl = Σ(𝒦^echo + (1 − s_ans)𝒦^ans) * e^her is subtracted, so (1 − s_ans) of answers is removed. Table: "0: … answers do not feed … 1: identified answers count fully"; echo always removed. | **Same as the convention.** | D2-joint-dyad.md:463, 719 |
| **D3** | "answers count at s_ans"; 0 = B3 (answers excluded with echoes); 1 = count fully; echo always excluded. Randomised per life over {0, 0.5, 1}. | **Same.** | D3-living-learner-memory.md:75 (R4), 105 (R19), 735, 889, 1155 (§15 row) |
| **D4** | `ans.share` s_ans ∈ {0, ½, 1}, "the fraction of a warm, identified answer to her bid that feeds the bond". The (1 − s_ans) part closes the bid without intake. **Plus a separate `ans.echo` switch** (echo food off by default, on as an option). | s_ans: **same**. `ans.echo = on` conflicts with "echoes never count". Under the convention it is an ablation only, not an operator setting. | D4-held-acts-ledgers.md:178, 475, 731 (§8.4 row) |
| **D5** | "answers … counted at s_ans ∈ {0, ½, 1}": a0 means his answers count as nothing; a1 means they count fully; default a½. Echo (same channel, 0–1.5 s) is always subtracted. | **Same.** | D5-resonant-core.md:211 (R26), 536, 691 (§10 row) |

#### Round C

| Design | Parameter, meaning as written | Under the convention | File : line |
|---|---|---|---|
| **C1** | **Conflict inside the file.** The equation a_t = … − s_echo·ê_t − **s_ans·â_t** subtracts s_ans of the answers, which is a *discount*. The §7 table says "0: only unprompted warmth feeds … 1: identified answers count fully", which is the *count*. s_echo = 1 always. | Read by the table, it is the same as the convention, and the table is the stated intent. The equation should read − ê_t − (1 − s_ans)·â_t. **Not edited here** (outside this task); the round-E designer of E3 (C1's descendant) must use the count form. | C1-landscape-evolution.md:258 (eq.), 269, 436 (table) |
| **C2** | s_echo = 1 always; "s_ans = 0: his answers … are removed … s_ans = 1: answers feed fully". | **Same.** s_echo is a fixed constant, not a switch. | C2-holography.md:456, 715 |
| **C3** | s_ans ∈ {0, 0.5, 1}: "0: η̂ subtracts the whole identified response … 1: identified answers count fully"; echo always excluded. **The bond equation subtracts η̂ in full and has no s_ans in it**, so it is written at s_ans = 0 only. | **Same** by the table. The equation needs η̂ split into echo and answer parts, with the answer part weighted by (1 − s_ans). | C3-braid-dyad.md:362, 381 (eq.), 700 (table) |
| **C4** | a_t uses ⟨… − r^echo − (1 − s_ans) r^ans …⟩: "answers weighted by s_ans"; "0: none … 1: identified answers count fully". | **Same.** | C4-prestress.md:255, 263, 441 |
| **C5** | χ_a(ρ^self) with three settings. **exclude:** χ = 1 − ρ^self. **partly:** χ = (1 − ρ^self_echo) + s_ans·ρ^self_answer, with s_ans ≈ 0.5. **full:** χ = 1. | exclude = s_ans 0. partly = s_ans 0.5 (or any value). **full** also counts echoes, so under the convention it is s_ans = 1 plus the echo ablation, not an operator setting. | C5-fault-mechanics.md:270–272, 505 |
| **C6** | `bond.answers` s_ans: answers "subtracted with weight 1 − s_ans"; 0 means everything she caused is subtracted; 1 means answers count fully, with echoes still subtracted. | **Same.** | C6-social-map.md:229, 450 |
| **C7** | ι_b uses z_c − (1 − s_ans)·ẑ^own_c; "0: … feed nothing; 1: no discount beyond the echo". The echo is removed separately (same channel, 1.5 s). Ablation "s_ans = 1, no ẑ^own". | **Same.** ẑ^own is a model counterfactual, not an identified kernel (CC1 O6), so "identified" holds only weakly here. | C7-event-segmentation.md:297, 308–309, 509, 538 |
| **C8** | Echo set 𝓔 plus answer weight s_ans. 𝓔 = same channel 0–1.5 s with s_ans = 1: answers count fully. s_ans = 0.5: half. 𝓔 = all identified response with s_ans = 0: nothing she caused counts. | **Same.** The third setting widens 𝓔 to say s_ans = 0; under the convention 𝓔 stays the echo window and s_ans = 0 does the rest. | C8-coupled-fix.md:561 |
| **C9** | ñ^{P,res} = (ñ^P − ĥ^echo − (1 − s_ans)ĥ^ans)₊; "0: only his warmth not caused by her … 1: all identified answers count"; echo ≤ 2 s always removed. | **Same.** | C9-modulated-selection.md:391, 432, 663 |
| **C10** | "answers … counted at weight s_ans ∈ {0, 0.5, 1}; the default is 0.5"; echoes (< 1.5 s) always excluded. | **Same.** | C10-recollective-horizon.md:505–508, 870 |
| **C11** | The echo term cancels same-bundle reflection under 1 s; "a different-bundle response at 1–8 s counts at weight s_ans … at 0, only unprovoked warmth feeds; at 1, answers feed fully". | **Same.** | C11-body-economy.md:487, 825 |

#### Round B

| Design | Parameter, meaning as written | Under the convention | File : line |
|---|---|---|---|
| **B1** | s ∈ [0, 1], "the innate enantioselectivity, default 1: only his-handed warmth catalyses"; intake A^h + (1 − s)A^m. This is a **discount** on all mine-handed (self-caused) warmth, with no echo/answer split. | s = 1 is s_ans = 0 (echoes also excluded). A general s counts (1 − s) of answers **and of echoes**. Below s = 1 that breaks "echoes never count", so the convention adds the echo split, as D1 did. | B1-reaction-need-ownership.md:510 (eq. 16), 513–515, 544–549, 941 (open 6), 970 |
| **B2** | No switch. The meter subtracts the whole identified reflection ŷ^refl (kernel lags 0.2–8 s). | s_ans = 0 for responses up to 8 s, with echoes excluded. His responses beyond 8 s are not identified, so they count as his own. | B2-joint-dyad.md:663–669 |
| **B3** | No switch. r̃ᵖ = his signal net of Σ_l K_{j,l} y^self over L lags. | s_ans = 0 within the kernel's lags, with echoes excluded. Beyond L, responses count. | B3-living-learner-memory.md:700, 711–717 |
| **B4** | No switch. Identified answers to her open bids are "identified, not discounted, and … allowed to feed the bond"; s^ans carries (1 − e^echo); "Her own echo: masked". | s_ans = 1 with echoes excluded. This is the setting D4's `ans.share = 1` labels "B4's setting". | B4-held-acts-ledgers.md:436, 475, 514–519 |
| **B5** | No switch. The echo path H(ℓ) at lags 0–1.5 s is subtracted; longer lags are not removed. | Echoes excluded; answers beyond 1.5 s are unidentified and so count in full. That is de facto s_ans = 1. | B5-boldest-resonant-core.md:571–577, 643 |

#### Round-B critiques, where the switch was born

| Source | Meaning as written | Under the convention | File : line |
|---|---|---|---|
| **CB1** | Mixed. "binds his + (1 − s_ans)·answered, with s_echo = 1 fixed" is a discount. "Answers count at s_ans ≈ 0.5 … with s_ans = 0 (answers excluded)" is a count. | This is the source of D1's split. **The convention takes CB1's count reading**, and its 0.5 is the same under both readings. | critic-CB1.md:101, 106, 640–643 |
| **CB3** | "'answered' … catalyses intake at an operator-set selectivity s_ans < 1", in B1's discount sense. | Counted fraction = 1 − (CB3's s_ans). | critic-CB3.md:118 |

#### Round A and fresh (by grep only)

None of these designs has a switch. Each one fixes what it excludes.

| Design | Choice as written | Under the convention | File : line |
|---|---|---|---|
| A1 | Intake counts only the part of his signal not predicted from her last 2 s of acts; "reflection beyond the 2-s window counts as warmth" | s_ans = 0 within 2 s (echo and answer alike); anything beyond 2 s counts in full | A1-dyadic-sequence-world-model.md:369, 375, 763 |
| A6 | ŷ^me (what he does because of what I did) is written into the field as mine; intake uses his self-originated input only | s_ans = 0, echoes excluded | A6-developmental-co-regulation.md:27, 266, 335 |
| A7 | Reflection tag for fast modes (τ ≤ 1 s) removed from intake; slower responses count | echoes excluded (≤ 1 s); answers count in full, a de facto s_ans = 1 | A7-coupled-dyadic-dynamics.md:345–346, 410 |
| A8 | Warmth within 1 s after her smile is partly discounted as reflection | an echo discount (partial) at ≤ 1 s; answers count in full | A8-memory-centric.md:423 |
| P4 | Predicted reflection enters as a self antigen; bond intake uses the reflection residual | s_ans = 0 for whatever the reflection model predicts | P4-biology-primitive.md:308, 609 |
| P8 | An echo canceller removes same-mode reflection within 1 s; "long-lag imitation counts as warmth" | echoes excluded; answers count in full, a de facto s_ans = 1 | P8-engineering-primitive.md:280, 332, 365, 638 |
| F1–F8 | No hit for s_ans, s_ech, "self-caused" or "reflection" tied to bond intake | not applicable | none |

**Conflicts to carry forward:**
1. **C1** writes the discount in its equation and the count in its table.
2. **C3** has no s_ans in its equation.
3. **C5's "full"** and **D4's `ans.echo = on`** count echoes, which is an ablation only under the convention.
4. **B1's s** cannot express "answers yes, echoes no" without the split.

Only D1 is edited here, as the brief directs.

---

## 2. Fixed prompt notes, for the operator's later approval

**Base items not counted as new text:**
- Under K9 every design gives Claude the transcript, the clock and at most 3 verbatim lived snippets.
- Several designs (C2, C3, C4, C5, C10, C11, A1) also cite "the approved constant text" or "constant framing text". That is the existing Q36 text (questions.md Q36), not a design's addition, and it is not repeated here.

**What is listed:** any further fixed text a design adds, meaning tags, expect lines, inner notes, asides, instructions or framing phrases. It is quoted verbatim where the design gives a wording. Where the design names only the channel, the file gives **no exact text**: the instruction that would ask Claude to write it is still unwritten, and it needs the operator's approval before use (K9; Q36; CD3 X1).

**K9 test:** the note must carry no numbers or words about the state.

### Round D

| Design | Fixed text added (verbatim) | File : line | K9 flag and critic's repair |
|---|---|---|---|
| D1 | **none** (the prompt has only the transcript, the clock and ≤ 3 snippets "as ordinary conversation memory"; no number, state word or body description) | D1-reaction-need-ownership.md:624–632 (§6.3) | clean (CD3: "the cleanest of the five (no note, no aside)") |
| D2 | Down-channel only, no exact text: "a one-line private inner note, a her-local drive through the α-head only, norm-bounded" | D2-joint-dyad.md:709; stand-ins 757 | Needs an approval item with exact text, and the design must run with the note off (CD3 X1, O5; CD2). The note travels downward, so it carries no state into Claude. The instruction itself must name no state. |
| D3 | `<say>`; optionally `<expect when spread confidence>` and `<resolve>`. Claude's own earlier `<expect>` lines stay in the transcript. D3 flags this itself as "operator-approval item: new fixed text, K9/Q36". B3's fuller form is `<expect when=… spread=… confidence=…>description</expect>` and `<resolve id=… as=fulfilled|cancelled/>`. | D3-living-learner-memory.md:395, 937, 941, 1205 (open 16) | **Flag:** the tag asks Claude for numbers (spread, confidence), and those numbers return in the transcript (CD3 O2). Repair (CD3 X1): run with the tag off by default; approval item with exact text. D3 already runs without seeds. |
| D4 | No exact text: "an optional inner note (an intent atom, and charge with provenance C); candor and per-effector hold, which reach only β" | D4-held-acts-ledgers.md:824 (also 355, 401, 507, 844) | **Flag:** to set a per-effector hold, the prompt must name her effectors and ask for levels, which is anatomy and numbers in the prompt (CD3 X1, O4). Repair: derive η^C and χ^C from the chosen draft's text by a learned map (Enc(draft) → hold, trained on Seamless speakers), so Claude regulates only by what it says. List the inner note as an approval item, default off (CD2 O5). |
| D5 | No exact text: "An optional unspoken aside from Claude plucks R2/R3 and turns pegs through tanh(P^λ e) Δλ_max (reappraisal as retuning)" | D5-resonant-core.md:681 | Needs an approval item with exact text and must run with the aside off (CD3 O5; CD2). |

### Round C

| Design | Fixed text added | File : line | K9 flag |
|---|---|---|---|
| C1 | none | C1-landscape-evolution.md:340 | clean |
| C2 | none beyond the approved constant text | C2-holography.md:558 | clean |
| C3 | none beyond the approved constant text | C3-braid-dyad.md:501–509 | clean |
| C4 | none beyond the approved constant text | C4-prestress.md:327 | clean |
| C5 | none beyond the approved constant text | C5-fault-mechanics.md:368 | clean |
| C6 | none | C6-social-map.md:297 | clean |
| C7 | none | C7-event-segmentation.md:406 | clean |
| C8 | none (snippets are "captions of the memory stars … inserted as earlier conversation with their dates") | C8-coupled-fix.md:438 | clean |
| C9 | none in the prompt text as written; see §3 for its "word budget" | C9-modulated-selection.md:507 | clean, unless the word budget is passed as text (§3) |
| C10 | `<expect when spread confidence>` creates a seed; `<resolve>` removes one; `<mark/>` raises the current moment's write strength. Snippets go "under the approved constant framing text". | C10-recollective-horizon.md:296, 685, 701–703, 896 | **Flag:** as D3 (numbers in spread and confidence). CC5 O7 asked for it to be an approval item. |
| C11 | none beyond "the approved fixed text" | C11-body-economy.md:611 | clean |

### Round B

| Design | Fixed text added | File : line | K9 flag |
|---|---|---|---|
| B1 | none | B1-reaction-need-ownership.md:710–720 | clean |
| B2 | No exact text: "a one-line private **inner note**, a her-local Hamiltonian drive through the α-head" | B2-joint-dyad.md:991 (also 430, 665, 1029) | approval item needed (as D2) |
| B3 | `<say>`, the text; `<expect when=… spread=… confidence=…>description</expect>`; `<resolve id=… as=fulfilled|cancelled/>`. Claude's own earlier `<expect>` lines stay in the transcript. | B3-living-learner-memory.md:954, 961–963, 1221 | **Flag** as D3 (numbers in spread and confidence) |
| B4 | No exact text: "an optional inner note …; candor χ^C and per-effector hold η^C, which reach only the brakes" | B4-held-acts-ledgers.md:798–799 | **Flag** as D4 (per-effector hold implies anatomy and numbers); same repair |
| B5 | No exact text: "An optional unspoken **aside** from Claude plucks R2/R3 and turns pegs". The system prompt has "no instrument glossary". | B5-boldest-resonant-core.md:749, 767 | approval item needed (as D5) |

### Round A and fresh (by grep; superseded by K9 as converged in round B)

| Design | Fixed text added | File : line | K9 flag |
|---|---|---|---|
| A1 | snippets "under the approved constant fr[aming]" | A1-dyadic-sequence-world-model.md:531, 534 | clean |
| A2 | Snippets are placed in the prompt as "from earlier conversations" (a framing phrase) | A2-homeostatic-energy-landscape.md:586 | clean (the phrase names no state), but it is new fixed text |
| P8 | "The rest need and the planned hold sets the target length, passed to Claude as an ordinary length instruction" | P8-engineering-primitive.md:487 | **Flag:** a state-derived number in the prompt. critic-C11 O6 found this; repair as C11: no length text (and now §3: fixed max_tokens) |
| F1 | "body report": "her reserves, how hard her body is working, … how surprised she is" | F1-chemostat-body.md:31, 399 | **K9 breach** (state report); deleted in round B |
| F2 | "a short account of the between in body and geometry terms"; down-channel "A one-line private **inner note**" | F2-between-matrix.md:25, 453 | **K9 breach** (account); inner note as B2 |
| F3 | "now report" (≈ 300–500 tokens); tags `<say>…</say>`, `<expect when="…" spread="…" confidence="…">description</expect>`, `<resolve id="…" as="fulfilled|cancelled"/>`, `<mark/>` | F3-specious-present.md:46, 562, 578–581 | **K9 breach** (report); tags as B3 |
| F4 | "the body report U_t"; inner note | F4-poise-ecology.md:107, 228, 443 | **K9 breach** (report) |
| F5 | "a compact structured text of about 150–250 tokens", per region or sector | F5-yield-body.md:556 | **K9 breach** |
| F6 | "Claude's system prompt explains the instrument: what registers, roughness, sympathy, bows and bells are"; "An optional **inner aside**: one sentence of private thought" | F6-sympathetic-strings.md:365, 396 | **K9 breach** (glossary and report); B5 deleted the glossary |
| F7 | navigator's log ("dials, needs, him, nearest memory stars with captions"); the system prompt "tells it that these are her bodily sensations"; `<aside>…</aside>`, `<hold/>` | F7-star-fix.md:240, 538–548 | **K9 breach** (log with percentiles); C8 kept captions only |
| F8 | "a tagged text block attached to Claude's context. … A system prompt tells Claude that this is her body and that she may name or not name what she feels"; snippets as "things people said when their body was like this" | F8-chemostat.md:527–529 | **K9 breach**; the framing phrase also describes her state |

**Summary for the operator's later approval list.** These designs in rounds B–D add new fixed text:
- **B2 and D2:** inner note.
- **B3 and D3:** `<expect>` and `<resolve>` tags.
- **B4 and D4:** inner note, candor and per-effector hold.
- **B5 and D5:** aside.
- **C10:** `<expect>`, `<resolve>` and `<mark/>` tags.

Only D3 (and B3, C10, by naming the tags) give any exact wording. None gives the instruction sentence that would ask Claude to use the channel. Each design must run with its channel off until that sentence is written and approved. Two of them carry numbers: the expect tags (spread, confidence) and D4/B4's per-effector hold (anatomy and levels).

---

## 3. State-dependent generation settings

**The fix (binding, round-E/00-brief.md item 2):**
- Claude's max_tokens and every other generation parameter are fixed constants.
- Length variety comes only from the K drafts Claude writes under the same fixed settings, and the core picks among them by its own likelihood.

CD1 X5 and CD3 X1 had proposed coarse length bins counted in the influence bound. The operator's fix is stricter: no bins, no state input.

**Out of scope.** The core's own selection temperature over drafts (T_d, T_sel, τ_s) is not a Claude generation parameter, so it is not covered here. When Claude is called, and whether drafts are discarded on a break, are processing timing, also outside this fix. Both are noted where they occur.

| Design | State-dependent setting | File : line | Status and fix |
|---|---|---|---|
| **D1** | "Each fork gets **its own max_tokens**, drawn around the length her predicted-utterance readout expects (graft G8, C11's length-by-API-parameter)" | D1-reaction-need-ownership.md:626 (§6.3), 881 (G8), 901 (K9 row) | **Fixed in place** (erratum at the top): one fixed max_tokens for every fork; the G8 row and the K9 row are changed to match |
| **D3** | "Draft length varies by `max_tokens` in the request, never by prompt text (C11)" | D3-living-learner-memory.md:939 (§11.5) | **Fixed in place** (erratum at the top): the same fixed max_tokens for all K = 4 drafts |
| **D5** | "**Length:** max_tokens is set from the projected cadence point of her R2 phrase strings (an API parameter, not prompt text; C11's graft via CC2)"; graft row "Draft length by max_tokens" | D5-resonant-core.md:238, 679 (§9.4) | **Not edited here.** Fix: one fixed max_tokens. D5 is carried forward by E4, whose designer applies the fix (CD3 X1, O5) |
| C9 | "**How long:** the self seat's predicted turn duration sets the word budget." The way it is passed is not stated. | C9-modulated-selection.md:510 | Fix: drop it; fixed max_tokens. If it were passed as text, it would also be a K9 breach. Not flagged by a critic before. |
| C11 | "K = 3 drafts in parallel with different `max_tokens` (e.g. 25, 60 and 140)" | C11-body-economy.md:81, 627 | **Not state-dependent** (fixed constants per draft slot), so it passes the letter of the fix. Under round E's wording ("the same fixed settings"), use one constant for all drafts. This is the origin of the G8 graft, which D1, D3 and D5 turned state-dependent. |
| A2 | "A learned readout of z^c sets max_tokens and the number of drafts" | A2-homeostatic-energy-landscape.md:587, 590, 856 | Fix: fixed max_tokens and fixed K |
| A5 | "**How long.** The self seat's predicted turn duration at onset sets the word budget." | A5-neuromodulated-state.md:622 | Fix: fixed max_tokens (C9 inherited this line) |
| A7 | "The reply length comes from the turn-length head, and latency and thinking budget from the predicted own response latency." | A7-coupled-dyadic-dynamics.md:563 | Fix: fixed max_tokens and a fixed thinking budget. Latency (when to call) is timing and outside this fix. |
| P8 | Target length "passed to Claude as an ordinary length instruction" | P8-engineering-primitive.md:487 | Fix: no length text (K9; critic-C11 O6) and a fixed max_tokens |
| A8 | "Retrieval entropy sets how many snippets and how long" | A8-memory-centric.md:589 | Snippet length, not a generation parameter. Not covered by this fix, but it shapes the prompt from state, so it belongs to the K9 snippet rule. |
| B1–B5, C1–C8, C10, D2, D4, F1–F8 | none found (grep for max_tokens, temperature, length, token limit or budget, thinking budget, word budget) | none | none |

**Related, not generation settings (left as designed):**
- **State-driven call timing:** B4:803, B5:762, C7:409, C8:440, D4:826, D5:679, and D1:628, where drafts are discarded on a break.
- **The core's selection temperature over Claude's drafts:** B1 T_d, B3 fixed, C3 T_sel, D1 T_d, D3 T_sel, D5 τ_s. It is a switch (h) temperament setting.

## Addendum (2026-12-01T13:44:20Z): one shared answer set for s_ans (binding from round H on)

CE3 found that designs apply s_ans to different sets of his responses (E3 and E4 miss quick cross-channel answers; answer horizons of 8 s and 30 s). From round H on, **his identified answers** are: any of his responses on any channel attributed to a specific act of hers (by her logged randomised variation where available, else by the design's identification), arriving after the echo window (same channel, ≤ 1.5 s, never counts) and within 30 s of her act; a cross-channel response inside 1.5 s is an answer, not an echo. Earlier designs keep their text; the round-E and round-F critiques record where they differ.
