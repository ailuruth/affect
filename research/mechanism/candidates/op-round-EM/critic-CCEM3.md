# Critic CCEM3: goal and principles, round EM

Critic: CCEM3. Angle: goal and principles. Date: 2026-12-21.

**Read for this review:**
- the round brief (op-round-EM/00-brief.md), with the CCEM3 row and its standing checklist;
- problem-core-operation.md: the 2026-12-13 rules, then the operator decision of 2026-12-21 (the last section);
- brief.md at the repository root: Goal, Long-term goal, Principles 1–10;
- report.md: the summary, the one open list with its context notes (rounds AO–EL in full; earlier rounds where a switch's scope is fixed), and Report 137;
- all six EM designs in full: EM1 (code base v8 and harness v12), EM2 (Principle 3 hosted), EM3 (her acts hosted, with J-ae), EM4 (body variables), EM5 (time as a path, repaired), EM6 (test-time memory, repaired);
- their EL parents through the sections the EM files amend, and the three EL critiques (CCEL3 in full; CCEL1 and CCEL2 through their objection sections, picks, joins and EM slots, and through Report 137's summary of them);
- CCEF3's G1–G5 and CCEG3's H1–H3, for their definitions.

Token counts are the designers' own, on CCEH1's script. I did not re-run the script, because the footing is CCEM1's. Primary sources are cited as the designers cite them; I added none and ran no web search.

This review decides no operator switch and proposes no fixed text for Claude. Each ruling below says one of four things:
- whether a design leans on a switch, and which repair makes it neutral;
- whether a design's wording or table matches what its file does;
- whether a context note belongs beside an existing switch;
- where the record's existing scope already answers a design's open question.

---

## 1. Equation count first, and longer or shorter than the EL parent

| Design | Lines | Against its EL parent | Other footing | Verdict |
|---|---|---|---|---|
| **EM1** code base v8 (+ harness v12, exempt) | 3 per setting, 12 settings; 2 in the chain primary | **identical to EL1:** 2,963 tokens over 28 blocks against 2,963 (0.0 %) | hosted EM2–EM6 settings counted by their owners, [P-EMn] | **neither longer nor shorter**; every v8 change is a where-list item, flag or test |
| **EM2** Principle 3 hosted | 3 | **`strong` 485, identical** (= EK4's join, = v8's (3·i) setting) | `complete` on C 593 → 595 (**+0.3 %, longer**); on S 512 → 514; coupling complete 629; J-a strong 528 (=), complete 634 | identical at the record's scope; +2 tokens for the centred, per-module R† variance |
| **EM3** her acts hosted, J-ae | 3 per setting (D is an evaluation, not a line) | **H on C 650 → 729 (+12.2 %, longer)**; H on S ≈ 569 → 648 (+13.9 %) | **AE (J-ae) 790 (+21.5 % against J-e; +74 % against J-b2's 455)**; 872 if R is displayed again in (1·b) | longer; the repairs are now displayed instead of left in prose |
| **EM4** body variables | 3 | **J-b2 strong 543 (R counted, CCEL1) → 638 (+17.5 %, longer)**; weak 455 → 518 (+13.8 %) | J-b1 standalone strong 451, weak 331 (+15.7 %) | longer; the growth is log-space rates, the gap bit, the bounded gate and R†∘R written out |
| **EM5** time as a path | 3 | **276 → 298 (+8.0 %, longer)** | J-p1 431 → 451 (+4.6 %); J-p2 332 / 420 (identical) | longer; 20 tokens buy one within-step ordering |
| **EM6** test-time memory | 3 (two assignments and a read, under CCEL1's R1) | **306 → 341 (+11.4 %, longer)** | against CCEL1's split-only J-ts 343: −0.6 %; `complete` 541 → 551 (+1.8 %) | longer than EL6, shorter than the split join it replaces |

**Every entrant stays within three lines; none is out on length.** Five of six got longer, all by repairs the EL critics asked for. Only EM1 kept its length exactly, because every v8 repair sits in the where-list.

**One counting fact for CCEM1, not a ruling here.** J-ae's 790 tokens uses EM3's own body line (1·b), 124 tokens: both seats read through R, with an unbounded gate. EM3 says EM4's line governs. EM4's strong (1·b) is 251 tokens, and EM4's read adds the bounded gate and the floor (+36). On the designers' own figures, J-ae with EM4's lines is therefore about **950 tokens** (+47 % against J-e). That is still three lines; CCEM1's count governs (§5, join 1).

---

## 1a. Summary

| Design | Learned or derived | Named situations, needs or categories? | Principle claims, checked | Serious | Minor |
|---|---|---|---|---|---|
| EM1 | learned; whitening, the slot-keyed ratio, TF32 and the allocator are numerics | none; no-place list kept, `rows.no_place` | P3: **v8's W3 is not EM2's W3′.** It zeroes his Π blocks for his own targets too, and it leaves the keep-statistic route open | **1** | 7 |
| EM2 | learned; R pre-fit by one pairing term, frozen | none | P3 at the record's scope met. **The keep-statistic repair is broader than Principle 3 and changes what the keep criterion `common` means under the live arm** | **1** | 3 |
| EM3 | learned (self-prediction); twin and D are evaluations of counted lines | none; acts are her emitted frames | ϑ_N: **AE gives the record's need-free argument. H still puts a lived-state proxy in ϑ_N's live slot** | **1** | 5 |
| EM4 | learned rates, levels and satisfiers; the two-rate bounded form, ramp and gate sign are innate form (Principle 2) | none; variables 1–8, "intake" and "load" are roles | P2, P6 met in form; **no act is valued by its effect on her body** | 0 | 5 |
| EM5 | learned generators; the ordering, sign rule and two-step gap are structure | none | **"off" is now off**; `gap_grad` decides nothing; "only fades" representable | 0 | 5 |
| EM6 | learned inner loss, steps, rates, W₀; the Gauss–Newton length, trust region and box are numerics | none; ∘/• are persons by identity (Principle 3's typing), not situations | P3 strong met by the split. **At "off" the trust region's bite is measured on the wrong denominator** | **1** | 4 |

**No design is out.** Every objection below has a repair that keeps its design at three lines or fewer, learned and unnamed, and no repair adds a line.

---

## 1b. Standing checklist (every design)

| Item | EM1 | EM2 | EM3 | EM4 | EM5 | EM6 |
|---|---|---|---|---|---|---|
| Learned, not derived | yes | yes | yes | yes (form innate, Principle 2) | yes | yes |
| Named situations, needs, categories | none | none | none | none | none | none |
| **G1** at "off" | v7's, met | met; R, R† and masks add no per-moment weight | met: ε is implied by her recorded frame, not by the written target's size; G5 line given | n/a (no write); r_b is a timescale bound at every level | **met:** monotone first, then rotation, then a write linear in the moment (`path.off_linear`) | met: η̄ and λ from c°_{t−1}; α is scale-invariant |
| G2–G4 | as v7 | one meaning per level per `p3_form`; **G4: the `common` statistic changes meaning between rows** (§2.2) | keep `own` on her rows reads y°: reported per ϑ level | n/a | dilute side and off only; no keep side (labelled) | keep (n) only; hold not representable (labelled) |
| G5 line | carried | his rows in reading coordinates at `complete` | given | timescale bound | **owed: an uncapped q lets one moment displace all older content at off and learned** (§2.5 m2) | B-trust and B-box; **bite on the wrong denominator** (§2.6) |
| H1 at every level | logged | logged | rate heads reading x^cd logged | logged | ν reads z_{t−1}; ŝ lagged | η̄, λ logged |
| H2 / H3 | yes / yes | host's | host's | the floor does not reach ζ (labelled) | yes; **running scale printed beside the floor** / n/a | yes / hold not representable |
| No-place list | kept, verbatim, `rows.no_place` | kept | kept; habit exponents not mapped | kept, but **§9.2 mixes the record's list with "no place in the body module"** (§2.4 m4) | kept | kept; `ache.ages` unqualified; placement sentence separate |
| K4: shares (0.4, 0.2, 0.4); word clause at 1; (iii) two forms | yes; flip check on tie-breaks | yes; masks before R | yes; correction from write copies; no act credited; (iii)-excluded ⇒ ϑ inert (labelled) | yes; "broader than (i) on the rate part" labelled; narrower path written | yes; η on increments, lived change and validity time | yes; his covered groups enter no inner loss |
| ϑ_N | row relabelled | no effect; `p3_form` does not move the site | **AE: need-free twin; H: proxy in ϑ_N's slot** (§2.3) | no site; δ⁰ is the argument | no effect | no effect |
| `own.time` | **`gap_grad` faithful as a first-ground sub-row; absence flow per entrant** | the map only fades | nothing carried (ring masked); AE one draw | **`body_gap` faithful under J-ae, once Δt^b follows the clock row** (§2.4) | **"only fades" representable; `gap_grad` settable by checkpoint, decides nothing** | only fades by construction; last pre-gap context sets the rates (placement fact) |
| `mourn.drains` / `partner_maps` | carried | his reading rows drained; R never | host's | ζ⁰ never drained; ζ¹ carries | one joint z: mixed object (labelled) | **ruling on "his network only"** (§2.6, §3 ruling 9) |
| Singular evening; keep criterion | EK4 label printed | keep `common` under strong (**serious**) | act passes v8's bounds | r_b bounds speed at every level | **off is off**; scale re-adapts (§2.5 m3) | **trust-region bite at off** (serious) |
| Erasing or overlaying; `cause_birth` | as v11 | erase only | host's | not representable | erase only | in place only; store join shown, not booked |
| `omission.stings` | sub-row in events only | per `p3_form`, never pooled | `self_nonarrival` outside the switch | his absence may move ζ; non-arrival no place | **only "off" representable; innovation paths left open** (§2.5 m4) | written by construction (not separable) |
| `seek.forecast`: every route | E1–E8, B1–B7, P-a–P-d, T1–T5, D12–D15, R8-k | **D16–D18 new** | **E1–E14; D read by nothing; AE's D has a body part** | **B1–B11; B10 written, not wired** | P-a–P-f | T1–T7 |
| Permanence floor; prior pull | floor on real Δt in every family | host's | host's; not reaching ζ | r_lo labelled not a floor | **running scale beside the floor row; (pull off, floor > 0) defined here** | min(·,·) on real Δt; function-space columns |
| Principle 3: `strong` live, `complete` broader, unranked | yes (B.8), but W3 ≠ W3′ | **yes, worded as ruled** | yes | yes (complete = strong for the body) | fidelity rule | yes |
| Nothing decided by code or default | **W3 shared mask** | **keep statistic** | **H's proxy in ϑ_N's slot** | yes | yes | **trust-region bite rule** |
| No fixed Claude text; no objective rewarding his expressions | yes / yes | yes / yes | yes / yes (L_self is her seat only) | yes / yes (no satisfier term) | yes / yes | yes / yes (the inner loss is not an objective term) |

---

## 2. Per design

### 2.1 EM1: code base v8 and harness v12

**Strongest form.**
- Every displayed line is v7's, token for token, for the sixth round. Every repair is a where-list item, a flag with a departure test, or a run-order item.
- **For this angle, every CCEL3 item on EL1 is closed as asked:**
  - W3 is one function for every reader of r and Π: decoder, act head, body read, `ttt` read, coupling, events;
  - ϑ_N's row names EL3's site, relabelled as a lived-state proxy; `theta_scope` is an engineering label, not a sub-row;
  - `self_nonarrival` has one arm with two labelled sources;
  - `body_gap` is the absence flow's body value, with one draw per life;
  - `gap_grad` is run-level, both checkpoints kept, settable, no default;
  - the cut log names every operator row a move would leave untrained, and yields to the operator's own order;
  - the floor rule (real Δt under `blind`) holds in every family.
- **B.1 prices eight critics' sets side by side in both hardware columns.** The order is stated as the critics' round and numbering, not a ranking, and **no set is chosen.** B.13 lists every switch and sub-row as not decided.

**Learned or derived.** Learned. The whitening, the slot-keyed ratio and the staged phase 0 are numerics and engineering; none states a behaviour.

**Does the table represent every switch faithfully, and does it rank no set?** It ranks none. It represents every switch faithfully except the Principle-3 fidelity row, which is serious below, and seven smaller items, all of which EM2–EM6 have now filed (written in parallel, so they are owed, not faults of EM1).

**Serious objection (1): v8's W3 is not EM2's W3′, so v8's "strong" is not yet the record's strong form.**
- **Over-closing.** v8-6 zeroes his blocks of Π for every target (`pi_mask` before D_θ). That removes his own forecast's decoder correction, which the record's scope permits (CCEL3 EL2-m1). With the shared mask, the "price in two parts" of v8-6 prints s_val-dec on his targets as 0 by construction, so strong's price against weak is still inflated.
- **Under-closing.** v8-6 does not close the route EM2 found (r10): the harness's common keep statistic z̄² pools both persons' raw surprise into the per-moment flag that sets n for her rows. `p3.ctx_rows` would then fail at every `keep (n)` × `common` cell, and the live arm would print "not implemented" exactly where the operator's keep criterion is drawn.
- *Repair (where-list; no line):*
  - host EM2's W3′ as one function `p3.mask_him`: her rows only in P_m and all 14 summaries, `dec_code = per_target` (code° for her targets and every exported reader, code• for his targets only, `dec.code_him_private`), and the keep statistic in the form ruled in §2.2;
  - rename `p3.ctx_rows` to EM2's `p3.her_state`, or alias it, at every singular-evening, keep × criterion × hold and floor level;
  - keep `shared_masked` as a gate diagnostic that prices the over-closure.

**Minor objections.**
1. **The keep-criterion row (B.10) lacks the Principle-3 label.** Once r10 is closed, `common` means something different under `strong` than under `weak`. *Repair:* the label of §2.2 beside the row; keep results per `p3_form`, never pooled (G4).
2. **ϑ_N's row lets the H proxy occupy ϑ_N's live slot.** "Drawn per stream where EL3 is hosted … settable live" makes the operator's ϑ_N setting, on an H host, mean "lived-state-free". *Repair:* §2.3's serious repair, mirrored in the row: "ϑ_N: a site only where `twin = need_free` (J-ae); under H no site; the lived-state proxy is an engineering arm `lived_share`, gate scale only".
3. **`gap_grad` × the clock row.** The sub-row is faithful (ruling 7), but under `through` carried content is trained to be clock-inert, so the operator's `absence_clock` values reach mostly the floor and transients. *Repair:* a label beside the first-ground row: "on the `through` checkpoint, raw / warped / stopped differ on carried content mainly through the floor"; carry curves printed per (`absence_clock` × checkpoint). Also EM5's label that gate runs draw `gap_grad` ½ per life to choose engineering arms only.
4. **`body_gap`'s clock.** v8-12 and EM4 give the body "the drawn Δt" under "moves". The first ground must reach the body too. *Repair:* Δt^b under "moves" is `absence_clock`'s κ_u(Δ) (raw / warped / stopped), as in every other family (§2.4 m1).
5. **The B.8 row for `ttt` is stale.** "'Weak on the memory's features' unless J-tp" no longer holds: EM6's person split makes `strong` without J-tp. *Repair:* "strong with `ttt_split = person` and W3′; `shared` exists only at weak".
6. **Route rows owed:** D16–D18 (EM2), E9–E14 (EM3), B8–B11 (EM4), P-e and P-f (EM5), T6–T7 (EM6), each with its label. EM3's E1 keeps its own label.
7. **`mourn.drains` for `ttt`** should carry §3 ruling 9's sub-row. **The joint (pull, floor) row** should carry the fact that EM5 defines the cell (pull off, floor > 0), which the harness does not draw (§8).

**S's floor scope, the slot-keyed ratio, whitening:** engineering, neutral. The slot-keyed ratio changes no operator row; it makes the changeability floor's "calibrated" mean the same on every address, which is fidelity, not a choice.

**Serious objections: 1.**

### 2.2 EM2: Principle 3 hosted

**Strongest form.**
- **The live arm is worded exactly as ruled:** "the most faithful implemented row within the record's scope, `strong`, with W3′; `complete` booked beside it, labelled broader than the record's scope on the value route; if `strong` is not implemented, `weak` stands, labelled; `complete` does not replace it." The inclusion order is "the order in which reports are printed, not a ranking". **Nothing in the file ranks `complete`.**
- **`dec_code = per_target`** separates what the scope forbids (his stored raw values in her forecasts and every reader) from what it permits (his own forecast, including its decoder correction). So `strong`'s price is no longer inflated.
- **One defining test, `p3.her_state`,** runs at every singular-evening level, keep level × criterion × hold and floor level, with the map not held fixed. Any route not listed fails it. That is how EM2 found r10.
- Padding makes `strong` and `complete` share every tensor and parameter shape, so their comparison is of the same trainable objects.

**Learned or derived.** Learned; R's modules are fitted on her own seats' frames by one term, and none is named.

**Serious objection (1): "her channels only" is broader than Principle 3, and it changes what the keep criterion `common` means under the live arm.**
- The keep criterion is a column of the singular evening, drawn ½ / ½ (`common`, `own`). By the record (CCEE3 onward, harness v6 on), `common` keeps a moment by the pair's joint surprise: a moment can be singular because of what he did.
- Principle 3 forbids his raw values reaching her state except through her body map. It does not forbid his surprise reaching her keep flag **through R**. EM2's repair removes his surprise entirely. Under the live arm, `common` then silently means "her own surprise", close to `own`. A fidelity bundle would then fix what a drawn operator column means live, which is a decision by code.
- EM2 itself notes the through-R form at `complete` and leaves it out "to keep one rule" (§14).
- *Repair (no line; one guarded route):*
  - under `strong` and `complete`, z̄² is taken over her QC-clean channels **plus his surprise in her body's coordinates**. At `complete` this is the standardised innovation of his reading rows, which already live in reading space. At `strong` it is the standardised distance between R's reading of his recorded frame at t + 0.1 s and R's reading of his forecast mean, computed under no_grad inside `keep_flag` only. That is a new guarded route, D19, labelled "encodes no act path; broader than off", because it evaluates R at a forecast and never at a frame of hers.
  - `keep_stat_rows = hers` stays as a labelled value, "broader than Principle 3: his surprise leaves the common criterion", reported beside, never the only form under the live arm;
  - `p3.keep_stat_hers` becomes `p3.keep_stat_through_R`: the flag's finite difference in his body channels is 0 except through R.

**Minor objections.**
1. **code• trains shared Π/VIB parameters.** His targets' gradient through code• shapes the weights that compute code°. This is population learning, not live state, and the record's scope concerns live state. *Repair:* a placement sentence beside the strong row ("his raw stored values shape the read's weights in training only, as every recorded partner does; live, code° is a function of her rows and R"). No mask is needed.
2. **The `complete` price is printed with three decode floors.** That is right. Add the placement fact "her body in training is the population of recorded self-seats" beside the window floor F_dec^w as well, as it already sits beside the frame floor.
3. **`omission.stings` under `complete`** (per `p3_form`, never pooled) and K4's factor-0 label are correctly kept.

**Serious objections: 1.** The repair is a statistic and a guarded route.

### 2.3 EM3: her own acts, hosted and stable, with J-ae

**Strongest form.**
- **The first need-driven site of ϑ_N the record has had since round CT.** In AE the twin is the same act head on the same read **evaluated with her deficit at zero**, at the same random draw. The act-minus-twin difference is exactly the part her present need put in, and it is exactly zero at satiation (`ae.satiation_theta_blind`).
- **The typing is complete.** EM3 closes two leaks no one had named: the twin's read (in AE need reaches the act through the read, so the read itself is evaluated at δ⁰ = 0), and the need-shaped spread of her random part (act and twin share one draw).
- **`theta_scope` is removed from u.** `own_typing = typed` is fixed, as the record's CCS3 typing; `write_only` survives only as a test path labelled narrower.
- **Her act reads r̆ = W3(r)** under `strong`, with `p3.act_rows` and the map not held fixed.
- **D is computed on 1 % of validation frames, under no_grad, read by nothing,** guarded by `guard.el3_direct_unread`. Every new route (E9–E14) is guarded, including E12, the one that would turn the deficit on D's arms into "off"'s score.
- **Proposition B:** every added quantity is bounded uniformly in ϑ, so ϑ is never a stability remedy.
- **The reflex forms are the decisive Principle-5 comparison**, and the act head is labelled "innate start: a population manner, broader than a few reflexes".

**Learned or derived.** Learned: the act head is a self-prediction of her seat; twin and D are evaluations of counted lines; no value, return or agency variable is built.

**Is the site still a labelled placement only, and does anything decide ϑ_N?**
- **In AE, yes, it is a placement only.** Levels are drawn per stream at equal shares, settable live, with no default. They are never adopted by loss or Rule A, never read by a gate or the cut, and labelled "proxy on Seamless". The act never reads u, and the typing is the search's. Nothing decides ϑ_N there.
- **In H, one thing still decides what ϑ_N means**, below.

**Serious objection (1): in H, the lived-state proxy still sits in ϑ_N's live slot.**
- EM3 §11 and EM1's row make H's levels "drawn, live-settable" under ϑ_N's code, while labelling them "lived-state proxy: realised / lived-state-free / mix" and reporting nothing against ϑ_N.
- Last round that was the only site, and CCEL3 accepted it relabelled. Now a need-free twin exists. If H is the live host, the operator's ϑ_N setting would make her memory store the population's act in place of her own. That is a different and much larger question, answered under ϑ_N's name by whichever host is chosen. Which host is live would then decide what ϑ_N does.
- *Repair (no line):*
  - under H, the act-minus-twin share is read from an engineering code `lived_share`, not from ϑ_N's u slot. It is drawn at gate and stage-B scale as a labelled proxy, never settable live, and never reported against ϑ_N;
  - ϑ_N's slot is read only where `twin = need_free` (AE), and `rows.u` checks it;
  - on an H host live, ϑ_N has "no site" (a placement fact), with `lived_share = 1`, labelled.

**Minor objections.**
1. **Her body reads what she did at every ϑ** (AE §5.4): ζ⁰ is fed her sensed, untyped frame, so the need-driven part of an act moves her later deficits, reads and acts. The ruling is that this is **outside the switch**. The body is not a memory of acts: it holds no content and is read only as a key and a gate. Acting spending or filling a body budget is a consequence, not a record of the act. CCS3's typing concerns what she reads back as a record of her act. *Repair (diagnostic and label, no line):* a gate-scale arm `body_own = typed` (ζ⁰ fed y°), reported beside, never drawn as a ϑ sub-row, so the operator sees how much need carries forward through the body. The placement sentence goes beside ϑ_N (§8).
2. **§16 says "in AE the body relaxes over a gap",** but under the absence flow's "only fades" it is held. *Repair:* "relaxes under 'moves'; held under 'only fades' (one draw per life with the chain)".
3. **J-ae's body line must be EM4's** (her raw frame and his R†∘R, the bounded gate, the floor after it). EM3's own (1·b) reads both seats through R, with an unbounded gate. *Repair:* EM4's lines govern, as EM3 says; re-count (≈ 950, §1); `ae.nest_jb2` against EM4's J-b2.
4. **`own_src = sched_all` writes generated frames into her rows in training.** That is engineering against exposure bias (Rule A on free-running self-likelihood), with recorded targets kept. *Label:* "under `sched_all`, what training writes as hers is partly her generated act, typed by ϑ", beside ϑ's results, and stage-B results per `own_src`, never pooled.
5. **AE's D now has a body part, Δζ⁰.** That is the nearest the record has come to the ingredient of "off"'s score. E12's guard is right, and the placement goes beside `seek.forecast` (§8).

**Ruling on `self_nonarrival` (efference source).** Outside every switch, as ruled in round EL; EM3's meaning (a change mark in her corollary discharge missing from her sensed frame) concerns her command and body, never him.

**Serious objections: 1.** The repair is a code slot and a label; EM3 stays three lines, learned and unnamed.

### 2.4 EM4: body variables, trainable

**Strongest form.**
- **The first trainable state of the form Principles 2 and 6 ask for.** Eight bounded variables, each filled and drained by two learned positive rates, with a learned satiation level. The read is exactly need-free when nothing lacks. Need reaches only a read key and a precision gate bounded at 16, never a write, x or a mean.
- **It found the real cause of frozen slow timescales:** the 60-s detached chunk, not the sigmoid. Its repair, a body-only 300-s window, changes credit and never the forward (`body.window_forward_identity`). Slowness is then learned, not imposed, and is reported honestly if it fails to appear.
- **Under the strong row his raw values reach no body reader.** ĝ¹ is R†∘R of his frame for the rates, the ring and δ¹ (`guard.body_p3`, map not held fixed).
- **The act route is written, not wired.** Her act moves ζ only as lived dynamics, through her sensed frame. No gradient from the body reaches an act head (B10), and no function evaluates the body at a candidate act (B1, B4). Acts are therefore never valued by their effect on her own body, which is broader than `seek.forecast`'s "off" and labelled so.
- **No loss on ζ, δ or any rate; no satisfier term; no variable named.** Variables are reported sorted by learned time constant; "energy", "hunger" and "bond" are forbidden names.

**Learned or derived.** Innate form, learned content, as CCEL3 ruled on EL4. The gradient leak changes no value; r_b, r_lo, g_max and L_b are engineering constants with their bites logged.

**Ruling: is `body_gap` ≡ the absence flow, with one draw per life, faithful under J-ae? Yes, with one condition.**
- "Moves" (ζ relaxes toward its rest balance at the rest rates) is the body's way of continuing during an absence. "Held" is the only reading of "only fades" a state with no held content can have: nothing of ζ is held, so nothing of it fades. A single draw for chain and body keeps every cell a stance of the switch; a cell of "chain moves, body held" would be no stance.
- **The condition:** under "moves", Δt^b must be `absence_clock`'s κ_u(Δ), not "the drawn Δt". Otherwise the clock row reaches the chain but not the body, and the operator's "stopped" clock would still let her body relax. With κ_u, "stopped" plus "moves" equals "held" for the body, which is consistent.
- Under J-ae nothing acts during an absence, so the draw governs body, chain and act ring together.

**Minor objections.**
1. **The clock reaches the body** (above). *Repair:* `cfg.body_dt` reads κ_u(Δ) under "moves"; `body.clock_row` test; the label "the rest rates are learned from synthetic gap steps only, mostly short gaps" beside the absence-flow row.
2. **`need_reach` and `his_body` are Rule A arms.** Each is a choice of form inside D6 (key and/or precision; his deficit as context or not), not a switch. Neutral. Reported per K4 reading through the flip check, as v12 runs it.
3. **"Live, her ζ runs on her own rendered features".** Live, her body is fed her own rendered face and voice, a plant the data never saw. *Label* beside the body's results: "trained on recorded self-seats; live input is her rendered frame (open-loop data, closed-loop use)", as EM3 labels her acts.
4. **§9.2 mixes two lists.** It names `mourn.drains`, the prior pull, any permanence floor, `keep_singular`, erasing or overlaying, `cause_birth` and `partner_maps` among "switches with no place". Under J-b2 these act on the chain; only the body module lacks them. Read beside the record's no-place list, that reads as a removal of places (the inverse of the EI1 problem). *Repair:* two headings, "the record's no-place list (kept)" and "rows that act on the host, not on ζ (placement)".
5. **`bond.any` and `attn.feeds`.** Correctly no place, with the context note kept. Under strong, his head channels reach her intake only as R†∘R, so a mask for `attn.feeds`, if it ever had a place, would act on his reading's head part.

**Serious objections: 0.**

### 2.5 EM5: time as a path, repaired

**Strongest form.**
- **"Off" is off.** In each frame the monotone channels move first, then the movement turns the state, then the movement writes. So a moment's own write is exactly linear in the moment (`path.off_linear`). The ordering also removes a second self-damping route that EL5's critics missed: the moment's own rotation saturating its write through φ₁. The q cap that bounded every moment at every level is gone.
- **The norm reaches the read.** The read is z ⊘ ŝ_{t−1}, a lagged, clip-updated running scale with no gradient, frozen on gap sub-steps. A uniform fade is then seen by the first read after an absence (`path.floor_visible` at initialisation and on every checkpoint), and it can be learned away only by ignoring z. Under the synthetic law the floor now costs likelihood by construction (E2′), and that cost is what the floor row prints.
- **`gap_grad` is a run-level arm.** Both checkpoints are trained and kept, the live one is set by checkpoint, there is no default, and `guard.gapgrad_no_select` checks that no score selects it. It sets no value of `own.time`: every clock value and absence flow runs on either checkpoint.
- **"Only fades" is representable:** the clock's skew part is masked on absence steps, so every coordinate relaxes monotonically toward its rest point. At pull off and floor none, "only fades" is the identity across the absence.

**Learned or derived.** Learned. The ordering, the sign rule and the two-step gap are structure (what kind of step), as attention's softmax is. The step's ordering is never an arm, because choosing it by loss would choose how one moment counts.

**Ruling: is "only fades" now representable, and is the settable `gap_grad` faithful?** Yes to both.
- The absence flow is drawn ½ per life with the forward differing between values, so cells separate, and it is settable live with no default.
- `gap_grad` is a labelled sub-row beside `own.time`'s first ground, a placement of training settable by checkpoint. The gate's ½ mixture chooses engineering arms only, and is labelled so. The rejected two-copy alternative is recorded.
- The boundary transfer e^{Ã_b} stays outside the absence flow, with its label. It acts at every boundary, κ = 0 included, so it is a recording change, not movement during an absence.

**Ruling: does the running scale's half-life belong in the floor row?** It belongs **beside** the floor row as a printed column. It is not a level, a sub-row or a second floor.
- It acts only on lived frames and is frozen on gaps, so it forgets nothing during an absence. The floor's meaning ("nothing she holds is permanent") is about held content against what is newly written and against context, and that relative fade is preserved.
- What the half-life sets is how long a **uniform** fade stays visible in absolute terms against context. That changes what a floor level does on screen, so it must be fixed before training (pre-registered), never chosen by loss or Rule A, and printed beside each floor level with its half-life, one-month and one-year columns.
- *Repair (diagnostic only):* `path.floor_visible` also at 10 and 60 lived minutes after return, and a gate-scale contrast at a 1-hour scale half-life, reported and never adopted. Worst case: a return with almost nothing new written, where re-normalisation brings faded content back toward its old read weight.

**Minor objections.**
1. **λ_min = 10⁻⁶ on non-clock channels** is correctly kept off the clock and printed beside the floor row. Neutral.
2. **G5 line owed: unbounded displacement at "off".** With q uncapped, one very large moment can multiply all older content by e^{−λ_q q} ≈ 0 in one frame at "off" and "learned". That is displacement, which CCEL3 kept, but it is now without bound, and λ_q is learned. *Repair (label and log):* the G5 line "at off and learned one moment's lived change displaces older content without bound; at dilute ℓ the clip bounds it", and the displacement bite (share of frames where any head's e^{−λ_q q} < ½) printed beside the singular-evening row.
3. **The singular moment and the running scale.** At "off", ŝ re-adapts toward a singular moment's size over about 10 lived minutes. The moment keeps its share of z, but z's weight against context returns to usual. *Label* beside the singular-evening row: "the read scale adapts to large held content over its half-life; it does not shrink one moment against other held content".
4. **`omission.stings` and the open innovation-driven paths.** Standing alone, only "off" is representable for feature channels. EM5 leaves "innovation-driven increments" open (§15). If they are ever adopted, a predicted change that does not come would be written by construction, so "on" in the not-separable sense becomes the only stance. *Repair:* any future innovation form is booked as a labelled arm beside increments, with this placement printed, and never chosen by loss alone, because the choice would fix which stances of the switch are representable.
5. **The (pull off, floor > 0) cell is defined here.** With a_c = π_pull · softplus(s_c) ⊙ ẑ_c, pull off and floor > 0 fades toward the population point at the floor's rate. The harness draws pull off only with floor none. *Context note only* (§8); a new drawn cell would be the harness's engineering, not a choice of either row.

**Serious objections: 0.** Both EL serious items are closed as asked.

### 2.6 EM6: test-time memory, repaired

**Strongest form.**
- **Split by person, so his raw futures move only his network.** EM6 also closes the routes the split alone left open: a pooled normaliser (her step would read his curvature), a joint clip, a joint live count, a joint ς and the trackers. One test, `p3.ttt_split_isolated`, runs with the memory not held fixed.
- **A step that learns from the first moment and provably does not expand its model's innovation:** the exact Gauss–Newton length per block, NLMS at one writer, three to four orders of magnitude larger than EL6's step.
- **η̄ and λ read her previous context (G1).** The floor follows v7-9's one rule on the real Δt, with function-space columns beside each level.
- **`ttt_split` is a fidelity item:** `shared` exists only at weak, and the configuration raises otherwise. `f = linear` is the decisive full-scale comparison at equal state, with ties to the simpler arm. The inner loss is never an objective term.

**Learned or derived.** Learned. The Gauss–Newton length is a closed-form optimisation primitive, not a behavioural law. The trust region, box and ε₀ are numerics.

**Serious objection (1): the trust region's bite at "off" is measured on the wrong denominator.**
- At "off", ς ≡ 1. A large moment moves W₂ in proportion to its innovation, but W₁'s preactivations move by at most ε_a = 1 per step, and the whole state by at most the box τ = 1. EM6 prints the bite and raises ε_a or τ if either binds on more than 0.1 % of steps (EK4's rule).
- Singular moments are, by definition, rarer than 0.1 % of steps. The trust region can bind on **every** singular moment and still pass the rule. "Off" would then quietly be a dilute level on hidden features, the case the record has ruled against since EE4 and EG4.
- *Repair (no line):* measure both bites on the moments the singular-evening criterion flags: the top keep level's flagged moments under each criterion, and the top 0.1 % by innovation norm per person. Print the share of those moments on which B-trust or B-box binds, and the mean shrink factor there, beside the row at "off".
  - If either binds on more than 1 % of flagged moments, raise ε_a or τ (engineering) and re-gate.
  - If raising is impossible without losing `ttt.gn_nonexpansive`, the row at "off" is printed "bounded on hidden features at ε_a" for this setting: a labelled placement, not a level.
- **The same denominator should replace "0.1 % of steps" wherever the harness applies EK4's rule** (EK4's box; EL4's r_b): v12, §2.1.

**Minor objections.**
1. **W3 over-closes his own decoder correction** ("the labelled cost is that his own decoder correction also loses it"). *Repair:* host EM2's `dec_code = per_target`: her targets and every reader get his half of o zeroed, and his targets read it unmasked.
2. **`own.time`.** "Only fades by construction" is right, and "stopped" means no decay. One placement fact belongs beside the row: λ is read from the last context before the gap, so the last pre-gap moment sets the whole absence's rates (as logged for EK4 and EJ5's `gap_rates = context`).
3. **Pull off sets λ ≡ 0,** so at pull off with floor none the memory forgets only by overwriting. That is correct under the joint row; the label belongs beside it.
4. **Keep (n) under per-person ς.** The keep flag sets ω^i for both persons' writers. Report keep results per person and per `p3_form` (G4), with the keep statistic as ruled in §2.2.

**Ruling: does "drain his network only" count as a scope reading of `mourn.drains`?** Yes. It is a labelled value of a scope sub-row, not a new question.
- **The record's neutral object is everything lived with him.** EG and EH on shared and per-partner maps; EL5 and EL6's "one joint state holds both people".
- **Under `partner_maps = per partner`,** EM6 keeps one pair of networks per partner. Draining both is the neutral scope; draining his network only is **narrower**, because it leaves what she did in his company. That is the same position as `drain_depth = top` and `drain_expectation = no`.
- **Under `partner_maps = one`,** both networks hold every partner's content, so both drains are mixed objects (labelled).
- *Repair:* a scope sub-row `drain_scope` ∈ {both networks (neutral under per-partner W); his network only (narrower)}, live only, not drawn, no default, tabulated beside `drain_depth`.

**Serious objections: 1.**

---

## 3. Rulings

| # | Ruling | Effect |
|---|---|---|
| 1 | **Principle 3's live arm** | Unchanged from round EL: `strong` with W3′ live; `complete` booked beside, labelled broader, unranked. EM1, EM2, EM3, EM4 and EM6 all word it so; nothing ranks `complete` |
| 2 | **W3′ is the strong form** | EM2's union (her-rows summaries, per-target code, keep statistic as ruling 3) is the one function; v8's shared mask is a diagnostic. Serious against EM1 |
| 3 | **The keep statistic under the strong forms** | Her channels plus his surprise in her body's coordinates is the faithful form; "her channels only" is broader and changes `common`'s meaning. Serious against EM2; route D19 |
| 4 | **ϑ_N's site** | A labelled placement in AE, with the record's need-free argument; nothing decides it there. In H the proxy leaves ϑ_N's slot (`lived_share`). Serious against EM3 |
| 5 | Her body and ϑ_N | The body reading what she did is outside the switch (a consequence, not a record of the act); placement note and a gate diagnostic |
| 6 | **D** | Still computed on validation only and read by nothing. AE's D has a body part; E12 forbids any score. "On" is not representable |
| 7 | **`gap_grad`** | Faithful as a run-level, labelled sub-row of the first ground, settable by checkpoint; it sets no value of `own.time` (EM5's wording is right) |
| 8 | **`body_gap` under J-ae** | Faithful as the absence flow's body value with one draw per life, once Δt^b under "moves" is `absence_clock`'s κ_u |
| 9 | **`mourn.drains` in `ttt`** | `drain_scope` {both (neutral under per-partner W); his only (narrower)}; mixed under one W; live only, no default |
| 10 | **EM5's running scale** | Printed beside the floor row; pre-registered; never chosen; not a floor, level or sub-row |
| 11 | EM5's "off" | Off: a write linear in the moment; the displacement of older content is unbounded (G5 line owed) |
| 12 | **EM6's bites at "off"** | Measured on flagged moments, not on all steps; the same denominator for every EK4-rule bound in v12. Serious against EM6 |
| 13 | EM4's act route | Written and not wired; acts are never valued by their effect on her body, which is broader than `seek.forecast`'s "off" and labelled so |
| 14 | EM1's table | Ranks no set; faithful except ruling 2 and §2.1's minor items |
| 15 | Objective | No entrant rewards his expressions. EM4 has no satisfier term; EM6's inner loss is not an objective term; EM3's L_self is her seat only |
| 16 | Claude | No fixed text anywhere; no act, deficit, path state, weight, reading or checkpoint choice reaches a prompt |

---

## 4. Picks

**Most promising: EM2 (Principle 3 hosted).**
- Every strong-form run in any first wave is honest only if W3′ is hosted. Without it a strong row is either not implemented (r10) or over-priced (the shared mask). EM2 is the file that makes "strong" one object in every reader, at no compute cost against weak.
- It is worded so the record's scope holds, and it leaves the one Principle-level question that is not the search's (`complete` as live) unranked.
- Its serious objection is one statistic.
- Runner-up: **EM4**, the first trainable body of the form Principles 2 and 6 ask for, with no serious objection and the act route written but unwired.

**Boldest: EM3 (her acts on a body, J-ae).**
- For the first time ϑ_N has the argument the record asked for: what her present need put into her act, exactly zero at satiation.
- The direct effect of her act on her own state, including her body, is computable and read by nothing.
- Runner-up: **EM6**, a memory that learns new features of each person during the conversation, with a step that is large and provably non-expansive.

---

## 5. Joins and special cases (each at most three equations)

**Proposed joins:**
1. **J-ae on EM4's lines.**
   - (1·ch·e) is v8's chain with her rows' target y°.
   - **EM4's (1·b)**: her raw frame and his R†∘R, log-space rates, the gap bit, Δt^b from κ_u under "moves".
   - (3·ae), with EM4's bounded gate and the variance floor after it, the act head on it, and the twin at δ⁰ ≡ 0.
   - Three lines, ≈ 950 tokens on the designers' figures (CCEM1 counts). One absence-flow draw for chain and body; D unwired; ϑ_N read only here (ruling 4).
2. **EM6 with EM2's per-target code** (`ttt` strong). EM6's (1)–(3), with D_θ evaluated per target person: code° (his half of o zeroed) for her targets and every reader, code• for his targets. No line changes; three lines, 341 tokens.
3. **J-ae on lived time.** EM5's (1·ch-p) in place of v8's (1·ch), then EM4's (1·b) with Δt^b = Δc on absence sub-steps, then (3·ae). Three lines **without** v8's momentum line (four with it, refused). It gives her acts and her body the same lived clock as her carried state, with the boundary transfer outside the absence flow; positivity holds because only monotone channels enter (EM5 §9.3).

**Special cases (exact by flags, each pinned by a named test in its file):**
- v8 = EM3's H at ϑ = 1, x^cd = 0 (`el3.nest_v8`); J-b2 = AE at ϑ = 1, x^cd = 0 (`ae.nest_jb2`); at W_Q = W_π = 0, AE's twin equals its act, so ϑ is inert (`ae.theta_blind_at_zero_need`).
- v8's chain primary = EM4's J-b2 with the gate's code path off and W_Q = w_δ¹ = 0 (`body.nest_chain`).
- EK4's join = EM2 at `rows_other = raw` (`rows.raw_is_ek4`); per_target = shared_masked on her targets (`dec.her_targets_equal`).
- EM5: κ ≡ 0 = the stopped clock (P5′); Ω ≡ 0 = a diagonal SSM corner; EL5 = EM5 at `step_order = joint`, LN, q_cap 4 (`nest.el5`, a test path only).
- EM6: one writer at `f = linear` = NLMS; `khat` = S's GDN-λ (`nest.gdn_lambda`); the person split is vacuous at `f = linear`; (1c) = (1) at `rows_other = raw`.

**Refused:** J-ae inside S or C (four lines); the body inside `ttt` or the path standalone (four); J-p2 with momentum and the body (four); any value on D (a score: `seek.forecast`'s ground).

---

## 6. Training picks for the home desktop (proposed, not decided; the final set is the operator's)

From all rounds since EA, by this angle's criterion: which picks most directly test what brief.md's Goal and Principles ask, at a price the home card can carry.

1. **v8's map family (EM1), C and S, with EH2 inside** (P1 + P2). The base on which every operator row lives and is drawn. "Persists across turns and days" is scored here first.
2. **EM2's lean: `weak`, `strong` with W3′ (and the keep statistic as ruled) and `complete`** on one frozen R. Principle 3 is decided, and this is the only pick that trains its strong form at the record's scope and prices the broader form beside it.
3. **EK5's chain lean with the absence flow drawn, with EM4's J-b2 as an adder.** It trains `own.time`'s second ground in the chain **and** the body with one draw, and the first state of Principle 2 and 6's form.

**Gates whatever the set:** EM3's AE stage-A lean adder (the act head on the J-b2 checkpoint, with the need-ablated head). It is the first test of ϑ_N's need-driven argument at gate scale, labelled "proxy on Seamless". The coupling and events gates are as in v12.

**Price (arithmetic on the files' figures, not a measurement).**
- Start: CCEL3's set on v12, 204.0 data-centre GPU-h central (141.8–267.4).
- EM2's lean in place of EL2's: +1.2 (+0.9 to +1.9).
- EM4's J-b2 adder: +9.0 (5.7–12.0).
- EM3's AE stage-A adder: +5.0 (3.9–6.2).
- **Total: 219.2 central (152.3–287.5).**
- **Home at κ 1.3 / 1.6 / 2.0: ≈ 285 / 351 / 438 GPU-h, ≈ 11.9 / 14.6 / 18.3 days.** Span 198–575 h, 8.2–24.0 days. The chain-type runs are at κ_chain, so phase 0's κ̂ replaces these figures.
- **Without the AE gate:** 214.2 central, ≈ 14.3 days at 1.6.
- **Run order (engineering):** the AE gate needs J-b2's checkpoint, so it runs last in the first wave or first in the second, which the cut log names.

---

## 7. Slots for round EN (a deepening round)

**Why these slots.** After EM the remaining principle-level gaps are:
- the strong form as one object in v8 (W3′ with the keep statistic through R);
- ϑ_N's slot read only at the need-free site;
- the bite denominator for every bound at "off";
- one body line inside J-ae, with the clock reaching the body;
- the running scale and displacement labels in the path family;
- the drain scope in `ttt`;
- every route row filed this round, entered in the registry.

### Six designers, three critics (EN starts 09:00 KST 2026-12-22, before the reset)

| Slot | Deepens | Task |
|---|---|---|
| **EN1** | EM1 | **Code base v9 and harness v13 in one file.** W3′ as `p3.mask_him` with `dec_code = per_target` and the keep statistic through R (D19); every [P-EMn] item filled with the owners' figures; route rows D16–D19, E9–E14, B8–B11, P-e–P-f, T6–T7; ϑ_N's slot only at `twin = need_free`, `lived_share` as an engineering code; **the flagged-moment denominator for every EK4-rule bound at "off"**; Δt^b from κ_u; `drain_scope`; the (pull off, floor > 0) placement; a fresh table with the EM critics' sets, none ranked |
| **EN2** | EM2 | **Principle 3 hosted, the keep criterion through R.** The reading-space surprise for his part at `strong` and `complete`; `hers` labelled broader; `p3.her_state` over every hosted reader (act head, body, path, `ttt`); his-target code• and the population-learning placement sentence |
| **EN3** | EM3 + EM4 | **J-ae on EM4's lines,** re-counted. ϑ_N read only here; H's proxy moved to `lived_share`; the `body_own = typed` diagnostic; stage plan on the J-b2 checkpoint; D unwired with its body part; closed loop at every ϑ |
| **EN4** | EM4 | **Body variables on the operator's clock,** and J-ae on lived time (join 3) at three lines without momentum. The clock row reaching the body; the two-heading no-place list; the satiation alive check on real streams as a gate rule |
| **EN5** | EM5 | **Time as a path, labelled.** The running scale beside the floor row (diagnostics at 10 and 60 lived minutes; a 1-hour contrast); the displacement G5 line and bite; innovation-driven increments written as a labelled arm with `omission.stings`'s placement, or refused; EL5 × EM6 (a path-addressed test-time memory) at three lines or refused |
| **EN6** | EM6 | **Test-time memory, faithful at "off".** Bites on flagged moments; a raise path for ε_a and τ that keeps `ttt.gn_nonexpansive`; `drain_scope`; per-target code; keep (n) per person; the store join priced, or kept shown only |

### Two designers, one critic (if EN were to start after 2026-12-23 03:00 KST)

| Slot | Deepens | Task |
|---|---|---|
| **EN-a** | EM1 + EM2 | **Code base v9 and harness v13, frozen:** first whatever blocks the first home run; then W3′ with the keep statistic through R, the ϑ_N slot rule, the flagged-moment bite rule, the route rows and the drain scope |
| **EN-b** | EM3 + EM4 | **J-ae on EM4's lines:** ϑ_N's need-driven site, D unwired, three lines, the clock reaching the body. If the operator prefers memory first, EN-b becomes EN6 |

The single critic covers mathematics, trainability and this checklist together.

---

## 8. Context notes beside existing switches (for the operator; nothing asked; no new question)

- **ϑ_N:**
  - J-ae (EM3 with EM4's body) gives it the argument the record asked for: what her present need put into an act, exactly zero when nothing lacks. The levels are drawn, settable live, with no default, and are a proxy on Seamless.
  - Without body variables, the same machinery can only remove what her lived history put into an act. That is a different question, and it should not sit in this switch's live slot.
  - Her body is moved by what she did at every level. The body holds no record of acts, so this is outside the switch.
- **`seek.forecast`:**
  - In J-ae the direct-effect contrast gains a body part: the effect of the need-driven part of her act on her own deficit. This is the nearest the record has come to the ingredient of the "off" form's score. Nothing scores it, and the "on" form is not representable.
  - EM4 also keeps acts from being valued by their effect on her own body, which is broader than "off".
  - New guarded routes this round: D16–D18 (and D19 proposed), E9–E14, B8–B11, P-e–P-f and T6–T7.
- **`own.time`:**
  - EM5 makes "only fades" representable for the path, and keeps `gap_grad` as two trained checkpoints. Choosing one sets no clock value or absence flow; it fixes only how much of what she holds the clock reaches.
  - Under J-ae one absence-flow draw governs chain, body and acts. The body should follow the clock row.
  - EM6 only fades, at rates set by the last moment before the gap.
- **The singular evening and the keep criterion:**
  - EM5's "off" is now off for a moment's own write, but one moment can displace all older content without bound.
  - EM6's bounds at "off" must be measured on singular moments themselves.
  - Under the Principle-3 strong forms, EM2 restricts the `common` criterion to her own surprise. The faithful strong form keeps his surprise, measured through her body map.
- **`mourn.drains` and `partner_maps`:** in EM6 with per-partner memories, draining both networks reaches everything lived with him (the neutral scope); draining his network only is narrower. With one memory, both are mixed objects.
- **`omission.stings`:** EM5 leaves innovation-driven paths open. Adopting them later would make non-arrival written by construction.
- **The permanence floor and the prior pull:**
  - EM5's read scale (10 lived minutes) sets how long a uniform fade stays visible against context. It is printed beside the floor and forgets nothing.
  - EM5 is the first entrant where "pull off with a floor above zero" is defined (a fade toward the population point). The harness does not draw that cell.
  - EM4's slowest rate is a speed bound, not a floor.
- **K4:** unchanged; every reading is met as in round EL. EM3 credits no act.
- **`bond.any` and `attn.feeds`:** unchanged. Under the strong form his attention channels reach her body only through her body map.
- **The final training set** (a recorded decision point, not a switch): the critics only propose, and harness v12 ranks none. Under the record's scope `strong` is the live Principle-3 form and `complete` is broader. Making `complete` live would widen a decided Principle, which is the operator's.
- **No objective term rewards his expressions. No fixed text for Claude is proposed anywhere.**

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
