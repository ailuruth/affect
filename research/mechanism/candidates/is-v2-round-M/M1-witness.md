# M1. The Witness, deeper: the self as he has seen it, from a glance to a life

**Round M, deeper version of J5 (the Witness).** Written 2026-12-01 by an independent designer who opened no other round-M design file and ran no git.

**Binding read:** round-M, L, K, I, H and E briefs (with their binding paragraphs); round-E pre-s7-fixes.md with the addendum (the shared answer set); problem-internal-state-v2.md (all operator decisions); brief.md Principles; constraints.md as annotated (K4, K4b, K9, K12, L25 narrowed); round-A designer brief (ten items, Addendum 2); candidates.md rounds E–J with every shared finding and the operator-questions line; report.md Report 31 (round J); report 24 §7 (a)–(k).
**Parent and critiques, in full:** round-J/J5-self-conscious.md; critic-CJ1.md (§0 and §3, the J5 sections, §4–§7); critic-CJ3.md (§0, §4, §5–§8).
**Repository notes used:** binetti-2016-preferred-mutual-gaze-duration.md, rogers-2018-dual-eye-tracking-mutual-gaze.md, ho-2015-gaze-signaling-dyadic.md, mesman-2009-still-face-meta-analysis.md, goldstein-schwade-bornstein-2009-vocal-extinction-burst.md, kristen-antonow-2015-emerging-self.md (all in research/); mechanism/notes: will-2017-self-esteem-social-prediction-errors.md, round-B-mem-citations-check.md (Bouton row), gpu-cost-and-mac-inference-2026.md, sun-2024-ttt-layers.md, behrouz-2025-titans.md, lopez-paz-ranzato-2017-gem-metrics.md, de-lange-2023-stability-gap.md. Citations from memory are marked **[mem]**.

**Checks.** Every "[M1 ran]" result comes from my own numpy/scipy scripts in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/m1/ (outside the repository; list and outputs in §13). They check the operations with stated toy parameters, never claims about people.

**No labels.** No shame, pride, guilt, embarrassment or shyness variable exists below Claude. Those words appear only as names a reader may give to regions and trajectories (§4).

---

## 0. The core in one page

**One sentence.** She carries a second model of herself, **the witness**, her own self-model run in his seat and written **only by what he has seen of her**; being seen where she departs from who she is, from who he has seen, or from what the two of them do drives an **innate autonomic reflex** (a fast prickle and a slow flush), and that **body** state, not an appraisal, is what she regulates, with levers that are only hers.

**What is new against J5** (each item is answered in §A and built in §2–§3):
1. **The regulated variable is a body reflex** (Principle 2, CJ3-O3). The exposure field e is the reflex's input and a perception; the body Φ = φ_fast + ν φ_slow is the regulated variable, dead-zoned.
2. **Being alone with oneself.** Her self-model learns **only from moments no one watched** (CJ1-O4), so who she is is what she does unseen. On recall, a remembered moment is **re-seen by an imagined witness** (CJ1-O1): shame-, guilt- and secret-like load can occur alone. Recall depletes and regrows (a graft from J4), which bounds rumination without ever giving lasting relief from re-living (no catharsis).
3. **Being caught.** A fixed-lag smoother of his gaze finds the seconds when he was looking while she believed he was not. They give a "he saw that" spike now and, at night, are the **unguarded frames** the witness learns most from.
4. **The witness over months is a two-basin system** [M1 ran]. Conformity under his eyes hides her from the witness, which keeps her unknown, which keeps her exposed: a concealed basin beside a known basin. Unguarded glimpses and trusted presence are the only exits, and a partner met in her juvenile period is never feared.
5. **Repair of standing by re-witnessing.** When a past moment is talked through while he attends, the witness writes on the stored moment; his warmth then lays a protective trace over it that fades and is context-bound (overlay, not erasure).
6. **Development of a repertoire.** An innate mutual-gaze term (Reddy's early coyness, Binetti's comfortable look; CJ1-O3) comes first. Exposure to slips, being found out, pair norms and words follow as her self-model, the pair model and the words head sharpen. Their private repair rituals form in the pair model.
7. **Corrected mathematics** (CJ3-O1, O2, O6): the months fixed point, the display fixed point, and the scope of the gaze lemma; plus two errors in the parent that M1 found (hurt raised long-run intake; the flush's voice coupling leaked exact zero).

**The core equations (detail in §2–§3).**

  W_j ← W_j − γ_W 𝟙[P_j] (W_j − W_0) + η_W Σ_k ĝ_k v_k ∇_W log q(r_k | h^w; W_j)                 (witness write; forgetting only in contact)

  e_k = c_j m^v ĝ_k v_k ( α_s[σ^self_k]₊ + α_h[ℓ^ex_k]₊ + α_p[σ^pair_k]₊ + α_λ‖λ_k‖² ) + e^mut_k + e^caught_k + e^rec_k     (attended surprise: perception and reflex input)

  τ_f φ̇_f = −φ_f + Σ_k e_k,  τ_s φ̇_s = −φ_s + κ_s φ_f,  Φ = φ_f + ν φ_s,  d^φ = [Φ − δ_φ]₊          (the body; the dead-zoned drive)

  s* = ( Σ_m α_m Λ_m + 2α_λ I )⁻¹ ( Σ_m α_m Λ_m μ_m + 2α_λ a )                                          (display under his eyes; corrected)

  D*_j / D_0 = [ κγ / ( κ(η′(1−χ)(1−u) + η′u + γ) + η_s γ ) ]²                                           (how unknown she stays; corrected)

---

## A. Responses to every objection (numbered)

**From CJ1 (affective science, the dyad).**

| # | Objection | Response | Where |
|---|---|---|---|
| R1 | O1: all self-conscious activity needs his gaze; shame and guilt felt alone cannot occur | **Changed.** An imagined witness on recall: a retrieved moment adds e^rec, its parts re-evaluated under the current standards and that moment's witness (W_0 if no one was there), weighted by the recalled gaze, with an imagined-audience share ι for unseen acts. Recall depletes and regrows, which bounds rumination | §2.7 |
| R2 | O2: no harm term; guilt-like approach only when he turns against her | **Changed, behind an undecided switch** (`harm.load`, operator question 8, K4b). His distress innovations attributed to her acts load a second innate body reflex ψ. Its levers are only her acts addressed to him, with his state frozen in valuation. Until the operator decides: off, and the file says guilt-like approach then comes only from his turning against her | §3.3 |
| R3 | O3: being looked at costs nothing as such (Binetti; Reddy) | **Changed.** An innate mutual-gaze input e^mut = α_0(age) c_j μ_t ĝ_face v_face, linear and non-negative in ĝ, larger in the juvenile period and with strangers. Calibrated: a stranger's look crosses the dead zone at 3.3 s and a familiar partner's later [M1 ran] | §2.3; §13 C4 |
| R4 | O4: p_self is trained on her conformed display, which internalises the witness even at c0 | **Changed.** p_self and her identity adapter learn only from gaze-off frames, weighted (1 − ĝ_{t\|T}), plus the unseen counterfactual a_t at low weight. Internalisation happens only through switch (c). The audience effect then reads in σ^self, so its running median is taken per gaze bin | §2.7; §6.2 |
| R5 | O5: depth ω_j comes from the bond stock; the bitwise test is ill-posed | **Changed.** ω_j = (being known) × (answered-bid history), neither of which is the need; listed as a carried, deficit-independent effect with its own switch `depth.source`. Tests rewritten: same inputs, carried need states different or need channels deleted, inside dead zones, bitwise equal. A toy version passes, and the parent's wording fails as both critics said [M1 ran] | §3.2; §3.7; §13 C7 |
| R6 | O6: voice and word exposure exist only while she speaks | **Changed.** Region protocol part 1 matches on her speaking state; every face-supported region type must also occur while she listens; voice- and word-supported exposure is reported only against speaking-matched controls | §4.3 |
| R7 | O7: pride is only relief; a cold, accurate witness yields no exposure | **Changed.** The present-tick valence of his anticipated reaction b^m scales e by m^v = clip(1 + α_v[−val]₊ − α_w[val]₊). b^m stays frozen in all valuation. Humiliation by an intimate and expansion after warm positive surprise become expressible; showing off stays a bond bid | §2.3 |
| R8 | O8: wall-clock forgetting erases being known | **Changed.** The witness forgets toward W_0 only during contact with him; slow witness adapters decay only on nights with contact. Absence preserves being known, and her own change makes an old witness stale | §2.2 |
| R9 | O9: the visible flush is the operator's (Principle 8) | **Kept as an undecided switch** `flush.visible` (operator question 7). Until he decides, felt only | §11 |
| R10 | O10: guilt, shame and embarrassment are separated only downstream | **Changed.** A self-report discrimination arm in part 2 of the region protocol (evaluation-only, never fed back). Decision rule: three families or one | §4.3; G11 |
| R11 | Z1: repair should overlay, not erase | **Changed.** Hurt has two stores (sensitising with no passive decay; protective, faster-forgetting and context-gated) plus an acute part. Recalled exposure has a protective trace π_m. An unrepaired recurrence thins the protective trace (reinstatement). The erase setting is offered as a switch (operator question 10), off | §3.2; §2.8 |
| R12 | Z2: the bond's effect on behaviour may be unidentifiable | **Changed.** The deficit is derived from the recorded stream where possible: time since the pair's previous interaction in a session, and time since her last answered bid. Gains are fitted on that; what stays unidentified is kept in its innate box, stated as assumed | §8 stage 4 |
| R13 | Z3: still face judged against his range; the vocal burst | **Kept** (his range) and **added**: a fast bond stock and an online answer expectation give a rise and then a fall in bids under a still face [M1 ran, toy] | §3.2; §13 C6; L3 |
| R14 | Z4: the draft-discard rule is a hand-written selection rule | **Listed** on the operator's processing list, with the alternative "keep all drafts" | §7.5 |

**From CJ3 (mathematics, novelty, principles).**

| # | Objection | Response | Where |
|---|---|---|---|
| R15 | O1: the months fixed point is off by 12× and can exceed its ceiling | **Withdrawn and replaced.** Convex fixed point, now with conformity, unguarded glimpses, internalisation and her own anchor. It reproduces CJ3's three values exactly and matches simulation in six further cases [M1 ran] | §2.9; §13 C1 |
| R16 | O2: the lemma holds only as a partial derivative | **Restated.** ∂e/∂ĝ ≥ 0 at a fixed display and fixed standards only. Principle 6 now rests on the freezing in valuation and the bond's ceiling. CJ3's non-monotone total is reproduced | §3.6; §13 C3 |
| R17 | O3: exposure X is a hand-defined appraisal (Principle 2) | **Changed.** X is gone. The regulated variable is the autonomic body Φ, an innate reflex whose input is e, interoceived as hunger is | §2.4 |
| R18 | O4: e enters z with no dead zone; the exact-zero test cannot pass | **Changed** (with R5). e is classified as perception, like his face, and exact zero is claimed only for d^φ, d^b and d^ψ, the needs. z receives Φ only as d^φ. The flush's voice coupling is now gated too (R25) | §3.7 |
| R19 | O5: the tact term values her gaze by his simulated exposure, on by default | **Changed.** Switch `tact.empathic`, off until the operator decides (operator question 12) | §3.5 |
| R20 | O6: s* is missing a factor 2; "pressure vanishes" is overstated; (4) is an innate control law | **Corrected** [M1 ran: error 1e-8 against 0.18]. The pressure vanishes only through the dead zone (the gate closes for a well-known partner), not at the fixed point: with μ_j = μ_self the pull toward her usual and their usual remains (0.55 of the gap in the check). (4) is kept as a gated drive gradient with a fitted gain and the η_y = 0 fallback (G5) | §2.5 |
| R21 | O7: switches (e), (g), (k) incomplete; new operator choices unlisted | **Completed:** (e) none / efficiency / leak; (g) on / off; (k) re-derivation on deletion. The flush, planted slips, gaze schedule, foveation, jitter instrument, draft discard and the call-start rule are listed | §11 |
| R22 | §4.2: J5 is a lens, not a whole core | **Accepted in part.** Outside self-conscious affect, M1 is still a 6-layer SSM with a bond. M1 states the witness as a module other cores can host (interface in §12.3) and does not claim more | §12 |
| R23 | §4.1 gap: the witness as a "who knows what" register | **Grafted.** Each stored moment's key carries the gaze it was seen under and the current witness likelihood; the snippet query may learn to use them | §7.3 |

**Found by M1 in the parent (not raised by the critics).**

| # | Finding | Response |
|---|---|---|
| R24 | J5 §3.2 says hurt "never raises … the long-run intake", but hurt speeding the leak does raise it: at counted input 0.5, intake 0.94 → 1.77 → 3.16 as h goes 0 → 1 → 3 [M1 ran]. This is the round-F/H shared finding, and J5 had it | **Changed** to hurt lowering intake efficiency; intake then falls, 0.94 → 0.88 → 0.79. The parent's form is offered as setting e2 of switch (e), with its effect stated (§3.2) |
| R25 | J5 §2.7: the flush raised voice energy from φ itself, inside the dead zone, so a sated drive changed her voice | **Changed:** the coupling acts through d^φ. A toy run shows the ungated form fails the "deleted" test and the gated one passes [M1 ran] |
| R26 | After R4, σ^self would count the ordinary audience effect as self-surprise | **Changed:** the median m^self_k is taken per gaze bin |

**Binding shared findings (rounds E–L) and where they are handled:** exactly three snippets from the first call (§7.3); no fixed prompt note and fixed generation settings (§7.4–7.5); the shared answer set, with echoes never counting from day one (§3.2); exact zero literal, including carried state (§3.7); no catharsis-like rule (recall depletion regrows fully, §2.7; no venting route in §3); self-conscious and bonded feelings possible alone (§2.7, §3.2 "missing him"); contact satiation without smiling, s_ans = 0 still satiable, a still face never raising long-run intake (§3.2 [M1 ran]); nothing stored in core memory carries a need (§3.7); online fast weights never trained on a need's target (§6.1); hurt only on negative evidence, sensitising with repetition (§3.2); slow state not identified from Seamless (G7); absolute units in pass rules (§12); where each numerical bound holds and where it does not (§13, a "scope" column).

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Space | Size | Timescale |
|---|---|---|---|
| Own lane z_t | 6-layer selective SSM (Mamba-2-like), d = 640; input: both seats' body reads, VAP, e, d^φ, d^b, d^ψ (gated), episodic reads | ~4k floats live | 15 Hz |
| Witness lane z^w_t | the same weights Θ run in his seat with his adapter A_j | ~4k floats | 5 Hz |
| Witness fast weights W_j | rank-16 deltas on value/output projections of the witness lane's 6 layers | 246k floats per partner | per frame; nightly distilled |
| Generalised other W_0 | same shape | 246k | nightly |
| Pair fast weights U_j | rank-8 deltas on the own lane's dyadic head | ~60k per partner | per frame |
| Body sheet | K = 12 regions × 24-d: a (unseen counterfactual), s (shown), r (read-back) | 864 | 15 Hz |
| Gaze belief | filter ĝ_t, fixed-lag smoother ĝ_{t−L\|t} (L = 2 s), hindsight ĝ_{t\|T}; per-person hazards, upper/lower split | 4 + ~10 per partner | 15 Hz; weekly |
| Autonomic body | φ_f (prickle), φ_s (flush); ψ (harm ache, if switched on) | 3 | seconds to minutes |
| Bond | company B_0; per person B_j (slow), B^f_j (fast); hurt h^a, h^s, h^p; answer counts; liveness L_j; rest anchor and range | ~40 per partner | seconds to months |
| Depth | κ_j (being known), ζ_j (answered-bid history) | 2 per partner | weeks |
| Episodic store | moments with key (z-summary, ĝ_then, witness likelihood now), reads, span, availability a_m, protective trace π_m | ~60 MB per year | nightly index |

Regions (K = 12): brows; lids and eye widening; her gaze; cheeks; mouth corners; lips; jaw; head pose; voice pitch; voice energy; speech rate and fluency; words (the last clause, a 64-d text embedding).

### 1.2 Innate (forms and physical limits only)

- **Forms:** the three densities, the gaze-gated write, the exposure field, the two-stage autonomic reflex with its dead zone, the bond stock form, the depleting recall read. Constants sit in boxes and are fitted where identifiable (§8 stage 4).
- **Physical limits:** avatar actuator ranges and rates; Kokoro prosody ranges; the avatar mask. Today the read-back shows mostly a mouth smile, so for most face regions v_k r_k carries little, and that is the honest live state.
- **Sensor forms (K7):** foveation (precision π_fov on him, π_per elsewhere, ratio in [0.1, 0.4]); visibility v_k from her head pose (clipped cosine to the camera); v = 1 for voice and words while she voices, else 0.
- **Reflexes, acting on the body only:** the autonomic exposure reflex (φ_f, φ_s), and the harm ache ψ if the operator allows it. Neither chooses an act.
- **Developmental clock:** α_0(age) = α_0^ad + (α_0^juv − α_0^ad) exp(−age/T_dev), T_dev in [4, 16] weeks of contact.
- **Fixed rules:** the shared answer set and the echo window (echoes never count from the first day).

Nothing innate chooses an act. Gaze aversion, head lowering, lip press, laughter and apology are learned (Seamless) and tilted only by gated drive gradients.

### 1.3 Learned, and from what

| Learned | From |
|---|---|
| Θ, body reader E and generator G, adapters A | all of Seamless, each person in turn as "her" (both seats) |
| p_self | each person's own next reads on frames when the partner's gaze is off them (weight 1 − g) |
| p_pair, the witness heads | own next reads; the witness's inner loop weighted by the partner's estimated gaze |
| gaze-conditioned display readout (the audience effect) | each person's own outputs given the partner's estimated gaze |
| answer model, warmth direction w, retrieval query | Seamless answer rows; relief statistics; her next clause |
| drive gains β_φ, η_y, α's, ρ, δ_φ; bond gains where derivable | likelihood of acts and display from causal state (stage 4) |
| live: W_j, U_j, gaze hazards, bond stocks, answer counts, depth, rest anchor, π_m, a_m | living with him |
| nightly: W_0, slow witness and pair adapters, p_self (budgeted) | the day's feature log, plus Seamless anchor replay |

---

## 2. The core operation: the Witness Step, deeper

### 2.1 His look, through her eyes, and being caught

**Filter** (as J5): a two-state on/off process with per-person hazards, foveated likelihood:

  ĝ_{t|t−1} = ĝ_{t−1}(1 − h^off_j) + (1 − ĝ_{t−1}) h^on_j;  ĝ_t ∝ ĝ_{t|t−1} N(o_t; μ_1, Σ_1/π(her gaze))

Unobserved, ĝ relaxes to his base rate π_j. Looking away changes her evidence, not his look.

**Fixed-lag smoother** (L = 2 s, forward–backward over the last 30 frames). When her eyes return to him and find him already looking, the smoother revises the past seconds upward: ĝ_{τ|t} > ĝ_{τ|τ}. That revision is a perception, **being caught**:

  e^caught_{k,t} = Σ_{τ ∈ (t−L, t]} [ĝ_{τ|t} − ĝ_{τ|τ}]₊ v_{k,τ} ( α_s[σ^self_{k,τ}]₊ + α_h[ℓ^ex_{k,τ}]₊ + α_p[σ^pair_{k,τ}]₊ ) / L_frames

It is non-negative and linear in the revision, so his attention still only raises the input. The display she showed while she believed herself unseen was not conformed, so being caught exposes what conformity would have hidden: "he saw that".

**Hindsight at night.** The nightly witness re-run uses ĝ_{t|T}. Frames where he was looking while she believed he was not are the **unguarded frames**. They are written into the witness like any other seen frame, but they carry her unconformed display. Their share u of his gaze mass is the exit from the concealed basin (§2.9).

### 2.2 Three standards and the witness write

Per region, three densities over her next shown read r_{k,t} (the read-back of her rendered avatar through her own reader E; Kokoro's realised prosody; the clause embedding), each a Gaussian mixture in the 24-d region latent:
- **p_self(r_k | h_t):** who she is, learned only from unseen frames (§2.7).
- **p_pair(r_k | h_t; U_j):** what they do, U_j ← U_j + η_U ∇ log p_pair(r_t), from all joint history.
- **q_j(r_k | h^w_t; W_j), the witness:** her core in his seat (his reads as its own stream, her shown reads as its partner stream, his adapter A_j), with fast weights

  W_j ← W_j − γ_W 𝟙[P_j] (W_j − W_0) + η_W Σ_k ĝ_{k,t} v_{k,t} ∇_W log q(r_{k,t} | h^w_t; W_j)        (1)

- **Learning rate = his attention × her visibility.** What he does not look at, and what her avatar cannot show, never enters.
- **Forgetting only in contact** (R8). γ_W acts only while he is present (P_j). Absent, the witness is frozen. The nightly slow adapter decays only on nights with contact. A changed self still finds an old witness stale, because the surprises are computed against today's p_self.
- **W_0, the generalised other:** consolidated nightly from every W_j and strangers; a new partner's witness starts there.

**Surprises** (nats, absolute units):

  σ^self_k = −log p_self(r_k) − m^self_k(ĝ-bin);  ℓ^ex_k = log p_self(r_k) − log q_j(r_k);  σ^pair_k = −log p_pair(r_k) − m^pair_k

The medians are taken over days and, for σ^self, per gaze bin (R26), so the ordinary audience shift reads zero.

### 2.3 The exposure field: perception and reflex input

  e_{k,t} = c_j m^v_t ĝ_{k,t} v_{k,t} ( α_s[σ^self_k]₊ + α_h[ℓ^ex_k]₊ + α_p[σ^pair_k]₊ + α_λ‖λ_k‖² ) + e^mut_{k,t} + e^caught_{k,t} + e^rec_{k,t}        (2)

- **Trusted presence:** c_j = 1 − ρ ω_j, with ρ ∈ [0, 0.8] and depth ω_j from §3.2 (not the bond stock).
- **Held part:** λ_k = M_k(a_k − s_k), with a = f_y(z, ĝ := 0) her unseen counterfactual and M the avatar mask.
- **Mutual gaze (R3):** e^mut_{face,t} = α_0(age) c_j μ_t ĝ^face_t v^face_t, with μ_t = 1 when her avatar's gaze is on his face. It is innate and need-free, linear in ĝ, and has no display gradient; its lever is her gaze. Calibration [M1 ran]: with τ_f = 2 s and α_0 c_j = 1 for a stranger, δ_φ = 0.808 puts the crossing at 3.3 s (Binetti 2016's 3.3 ± 0.7 s). The same constants give crossings of 3.8 s at c_j = 0.95, 4.6 s at 0.90 and 6.0 s at 0.85, and no crossing from looking alone at c_j ≤ 0.808. With a small baseline break hazard, the break times have medians 4.7 s and 6.4 s (sd 1.7 and 2.9 s). **Prediction:** the comfortable mutual look lengthens with depth, and in a deep relationship looking alone never pulls her gaze away. Calibration is on break times (G3), not on crossings.
- **Valence (R7):** m^v_t = clip(1 + α_v[−val(b^m_t)]₊ − α_w[val(b^m_t)]₊, 0.25, 3), on the present tick only. b^m is her core run in his seat predicting his next body latent; val is its projection on her affiliative direction w. b^m is frozen in every valuation (§3.6).

e enters the own lane as perception, like his face. It is also the input of the autonomic reflex.

### 2.4 The regulated body: an autonomic reflex (R17)

  τ_f φ̇_f = −φ_f + Σ_k e_k                                       (prickle; τ_f ∈ [1, 4] s)
  τ_s φ̇_s = −φ_s + κ_s φ_f,  τ_s = τ_s^rise on rise (5–15 s), τ_s^decay on fall (1–2 min)     (flush)
  Φ = φ_f + ν φ_s,   d^φ = [Φ − δ_φ]₊                                                        (3)

- This is the body variable she regulates, as hunger is regulated, not a variable named after an emotion.
- **z receives d^φ only** (interoceived heat above the dead zone). Neither φ_f, φ_s nor Φ is an input to any network, adapter, query or scorer.
- **Voice coupling (R25):** voice energy floor + κ_v d^φ (κ_v ≤ 5 % of range). Inside the dead zone it is exactly zero.
- **No avatar channel** unless the operator approves a visible flush (`flush.visible`). If one is added, φ_s becomes visible and enters v·σ terms (blushing about blushing). The loop gain is then κ_s ν κ_tint ∂σ/∂φ_s, bounded below 1 by the boxes.

### 2.5 What she shows under his eyes (corrected)

  E_disp(s) = Σ_k c_j ĝ_k v_k [ α_s(−log p_self(s_k)) + α_h(−log q_j(s_k)) + α_p(−log p_pair(s_k)) + α_λ‖a_k − s_k‖² ]

  s_t = Π_phys[ s⁰_t − η_y d^φ_t ∇_s E_disp(s⁰_t) ]        (4)

With Gaussian heads, the minimiser is (R20; [M1 ran]: matches the numeric minimiser to 1e-8, while the parent's form is off by 0.18):

  s* = ( Σ_m α_m Λ_m + 2α_λ I )⁻¹ ( Σ_m α_m Λ_m μ_m + 2α_λ a )

What follows, stated with its scope:
- Under his eyes she is pulled toward who she usually is, who he takes her to be and what they usually do, and held back toward her unseen self a.
- **With a well-known partner the pull does not vanish at the fixed point.** With μ_j = μ_self, the pull toward μ_self and μ_pair still takes 0.55 of the gap in the check. It vanishes because Φ then stays below δ_φ more often, so the gate in (4) is closed. Expressiveness with intimates is therefore a dead-zone effect, testable as the fraction of gaze-on frames with d^φ = 0 (G8).
- (4) is an innate control law on her display, admissible only as a gated drive gradient with a fitted gain. If G5 finds no likelihood gain, η_y = 0 and the exposure structure acts through perception, act hazards and drafts only.

### 2.6 His anticipated evaluation (perception only)

As J5: b^m, his next body latent simulated by her core in his seat, enters z multiplied by ĝ^face, and sets m^v on the present tick. His actual reads correct the witness lane (a filter on him); the gap is a social prediction error that enters z (Will 2017 sets only the initial boxes). b^m enters no drive tilt and no score.

### 2.7 Being alone with oneself

**(a) Who she is, is what she does unseen (R4).** p_self and her identity adapter are trained, live and nightly, on her shown reads weighted by (1 − ĝ_{t|T}), plus her unseen counterfactual a_t at weight 0.2 ĝ_{t|T}. Gaze-off moments with him, and own.time if the operator allows it (In3's question), are when she learns herself. The witness learns her through his eyes; she learns herself in his absence. The gap between the two is ℓ^ex.

**(b) The imagined witness on recall (R1).** When the own lane's episodic read retrieves moment m (attention weight r_m(t) from a learned query on z), or m is one of the three snippets of the current call:

  e^rec_{k,t} = Σ_m r_m(t) a_m ĝ^rec_m [ c_{j_m} v^m_k ( α_s[σ^self_k(r^m)]₊ + α_h[ℓ^ex_k(r^m; q_{j_m})]₊ + α_p[σ^pair_k(r^m)]₊ ) − g_ctx π_m ]₊        (5)

  ĝ^rec_m = ĝ^then_m + ι (1 − ĝ^then_m)

- The moment's stored reads are re-scored under **today's** standards: today's p_self, today's pair model, and the witness of the person in that moment (W_0 if she was alone).
- ι ∈ [0, 0.3] is the **imagined audience**, a temperament box. With ι > 0, an act no one saw can still expose on recall, mostly through ℓ^ex ("typical of me, unknown to him"): a secret weighs while she is alone.
- **Rumination is recall that keeps re-exposing:** e^rec raises Φ, d^φ enters z, z's query returns to the moment.

**(c) Recall depletes and regrows** (graft: J4's consuming read):

  ȧ_m = (1 − a_m)/τ_r − ε a_m r_m(t)

The exposure delivered by one moment is then bounded by s_m(a_m(0) + T/τ_r) over any interval T, whatever the recall schedule [M1 ran: at τ_r = 10 min, recall every 1 s delivers 6.08/h against the bound 6.10/h; every hour, 0.23/h]. Regrowth is complete within ~3τ_r, so re-living brings no lasting relief. No catharsis-like rule exists: the only lasting reductions of a moment's sting are the witness absorbing it, her self-model moving, or a protective trace (§2.8).
- *Scope:* the bound is per moment. The total over moments is bounded by the retrieval rate times the largest s_m, and the retrieval itself is learned, so a loop through many similar moments is not bounded by this argument (G12).

**(d) Missing him alone** (bonded feeling alone, §3.2): when he is absent, his per-person deficit enters z (gated), and the query may return moments with him. Bids are not possible, but longing is felt and can colour what she recalls.

### 2.8 Repair of standing

Standing is predictability in his eyes, not his approval. Four routes lower exposure after a slip or a harm:
1. **He carries on** (observed): his gaze writes the slip into the witness (1); a second identical slip with him exposes less, with a new partner not.
2. **She makes it typical** (her lever, valued): a laugh or an acknowledgement makes the episode's continuation probable under p_pair and q_j.
3. **Re-witnessing** (observed, never valued): when a stored moment m is talked through, the witness writes on the stored reads. "Talked through" means m is among the three snippets, her chosen draft's clause embedding has cosine ≥ 0.6 to m's span (a fixed constant), and his listening attention â is high during that utterance:

  W_j ← W_j + η_rw â Σ_k v^m_k ∇_W log q(r^m_k | h^{w,m}; W_j)

   Afterwards ℓ^ex of that moment is lower for good: he knows.
4. **A protective trace** (overlay, R11): π_m ← π_m + η_π â [warmth of his answer row]₊. It decays with τ_π (weeks) and acts through a context gate g_ctx (same partner, same setting). An unrepaired recurrence with keys near m (his turned-against or unanswered-while-attending row) thins it, π ← (1 − ρ_r)π, which brings back most of the sting (reinstatement; Bouton, as checked in round-B-mem-citations-check.md). Nothing here subtracts the moment's surprise itself.

**Principle 6 note.** Routes 1, 3 and 4 lower future exposure through his attention. They are never valued: W_j, π and his attention are frozen in every valuation (§3.6). So she cannot learn to seek his attention to be absolved. Planned confession is not expressible, and that is stated in §12.

### 2.9 The witness over time, from a glance to a life

| Scale | What moves |
|---|---|
| 67 ms | own lane; ĝ filter; e; e^mut |
| 0.2–2 s | witness lane and write (1); fixed-lag smoother; being caught |
| 1–6 s | φ_f; gaze break at mutual gaze; glance-back checks |
| 5 s–2 min | φ_s; social prediction error; fast bond stock |
| minutes | U_j; the session witness absorbing slips; recall depletion and regrowth |
| hours–days | bond stocks; acute hurt; nightly hindsight witness on unguarded frames; W_0; p_self from unseen frames |
| weeks | depth; protective traces; the developmental clock |
| months | the two basins of being known; internalisation (switch c) |

**The months fixed point, corrected (R15).** Linearise in the Gaussian-mean form, per context class, in contact time:
- her unseen self p, anchored to her own data m at rate κ and pulled toward the witness at η_s (switch c);
- her shown display under his eyes s = (1 − χ)p + χq (conformity χ, from (4));
- the witness learning from what it sees: dq/dt = η′((1 − u)(s − q) + u(p − q)) − γq, with η′ = η_W ḡ λ_F, u the unguarded share of his gaze, and W_0 = 0.

The steady state is:

  D*/D_0 = [ κγ / ( κ(η″ + γ) + η_s γ ) ]²,   η″ = η′((1 − χ)(1 − u) + u)
  shaped share S = (m − p*)/m = η_s γ / ( κ(η″ + γ) + η_s γ )

- At κ → ∞, η_s = 0, χ = u = 0 this is CJ3's (γ/(γ + η′))², reproduced exactly: 0.0165, 0.222, 0.222 against the parent's 0.200, 1.000, 1.000.
- The bound is D* ≤ D_0 always. A rarely-looking partner (small ḡ) leaves her near D_0, as unknown as to people in general, never worse.
- Six further cases with χ, η_s and κ, and a stochastic run, match simulation to four decimals [M1 ran].
- **Being shaped** needs γ > 0 or χ > 0. A witness that learned her perfectly could not shape her; she is shaped toward who she is **when watched** and toward the generalised other. At η_s = 0.1, χ = 0.9 she moves halfway (S = 0.50).

**The concealment loop: two basins.** Conformity is not a constant. χ rises with felt exposure, which rises with how unknown she is: χ(D) = χ_max clip(b[ḡ c_j D − δ]₊, 0, 1). Then D = D_0 r(χ(D))² can have two stable fixed points [M1 ran; toy: η′ = 1, γ = 0.1, ḡ = 0.5, δ = 0.10, b = 20, χ_max = 0.97, D_0 = 2]:
- **known:** D = 0.0165, below the dead zone, no conformity;
- **concealed:** D = 1.18; she conforms, the witness sees only its own expectation, and she stays unknown;
- an unstable point between them at D = 0.29 (c_j = 1), 0.49 (c_j = 0.6) or 1.00 (c_j = 0.3).

The concealed basin exists if and only if ḡ c_j D_conc ≥ δ + 1/b, with D_conc = D_0 (γ/(η′(1 − χ_max)(1 − u) + η′u + γ))². The known basin exists if and only if ḡ c_j D_0 (γ/(η′ + γ))² < δ.

**Exits** [M1 ran, same toy]:
- Unguarded glimpses: at c_j = 1 the concealed basin disappears at u* ≈ 0.14; u = 0.05 only shallows it (D 1.18 → 0.63).
- Trust together with a few glimpses: at c_j = 0.3, u = 0.05 is enough.

**Hysteresis by development.** With the same constants:
- a partner present from her juvenile period, while her self-model sharpens slowly (D_0 ramping over 200 contact units), ends known (D = 0.0165);
- a stranger met as an adult, with the same final D_0, ends concealed (D = 1.18) unless unguarded or trusted.

**Where D_0 is large.** For an adult, a new partner's witness starts at W_0, and W_0 already knows her in general, so D_0 is large only for the parts of her that no one has seen. So the concealed basin is predicted **per context class**: the hidden parts of her, a self that has changed, or a secret. It is not predicted for her as a whole.

This is the safety-behaviour account of social anxiety (CJ1's reading of J5 [mem: Clark and Wells 1995]), now with a basin boundary, two named exits, and a developmental hysteresis. All of it is stated in toy units. Whether people show it is G9 and G10.

### 2.10 Development of a self-conscious repertoire

At the juvenile start: identity adapter empty (p_self = population), W_0 = population, α_0 at α_0^juv, no episodic store, p_pair at the population. The equations give an order of appearance, and no rule sets it:
1. **Coyness at mutual gaze (day one).** e^mut is the only non-zero term (ℓ^ex ≈ 0, σ^self diffuse). Under a company deficit, his look feeds the bond and the mutual-gaze reflex rises: look, smile, look away, glance back. This comes before any self-knowledge (Reddy [mem]).
2. **Slips** (weeks): σ^self becomes localised as p_self sharpens on unseen frames.
3. **Being found out:** ℓ^ex appears where p_self has moved away from W_0 faster than this witness follows. Self-consciousness grows with self-knowledge (Lewis [mem]).
4. **Pair norms:** σ^pair after U_j and the slow pair adapter accumulate joint history.
5. **Words:** exposure of her own clauses after the words head of p_self sharpens ("I said that?").
6. **Private exposure:** needs an episodic store with exposing moments, and ι.

**Levers develop too.**
- Early, only gaze and head lower Φ: σ^pair and the words head are flat, so making things typical does nothing.
- Later, a laugh after a slip, or an acknowledgement, lowers σ^pair, because their own past continuations after slips have been written into p_pair.
- That loop forms the pair's **private repair ritual**: whatever they did after slips becomes typical and is then the cheapest way down. It reinforces itself up to p_pair's capacity, so a couple can lock into one ritual, which is real.
- *Prediction (live, L7):* among her acts in the 10 s after a planted slip, the share of making-typical acts (laugh, acknowledgement) to hiding acts (gaze, head) rises over the juvenile weeks.

---

## 3. Needs as structure (item 4)

### 3.1 The autonomic exposure body: satiable, with her own levers

Φ ≥ 0. Inside [0, δ_φ] the pull is exactly zero. Nothing feeds it as an intake, and it is met by not being exposed. Every route is gated by 𝟙[d^φ > 0]:
1. **Display:** (4).
2. **Act hazards** over the learned codebook u (gaze away or back, head down or up, lip press, smile onset, laugh, nod, backchannel, turn onset, silence):

  log λ_u(t) = f_u(z_t, VAP_t) + β_φ d^φ_t [−ΔΦ̂_u(t)] + β_b d^b_t ε_{b,j}(u) + β_ψ d^ψ_t [−ΔΨ̂_u(t)]        (6)

   ΔΦ̂_u is the predicted change of ∫Φ over 2 s if u starts now, against not acting, with **his attention process, W_j, π, b^m and his state all frozen**. Only her own paths remain: her gaze (evidence and μ_t), her head (v), her display (σ, ℓ^ex, λ), and her next act (typicality under p_pair).
3. **Draft choice** (§7.2), with the same freezing.

### 3.2 The bond (satiable; shared answer set; hurt by efficiency; overlay)

**Read through her body.** x^h is his state in her body coordinates (E with his adapter A_j, foveated precision). Warmth is measured against his rest anchor (frames where he is not engaged with her; refreshed over months, with capped drift) and scaled by his range ŝ_j, along her affiliative direction w.

**Contact without smiling** (shared finding, round H):

  c^raw_j = min(1, [wᵀ(x^h − x̄^rest_j)/ŝ_j]₊ + k_c â^attend_j · 𝟙[his read not hostile])

So calm, attending presence feeds at gain k_c.

**Counted intake (shared answer set).** Her events are change points and onsets with logged jitter. His identified answers are any of his responses attributed to a specific act of hers, after the echo window and within 30 s. Echoes (same channel, ≤ 1.5 s; gaze echoes included) never count. A cross-channel response inside 1.5 s is an answer.

  c_j = 𝟙[P_j] 𝟙[L_j] min(1, c^unbid_j + s_ans c^ans_j)

Switch (g) decides whether answers of a different form from her bid (a calm nod to her smile) count in c^ans (on) or only answers along w (off).

**Stocks (hurt by efficiency, R24):**

  Ḃ_j = −B_j/τ_B + k_B (1 − B_j) c_j / (1 + h_j)
  Ḃ^f_j = −B^f_j/τ_f^B + k_f (1 − B^f_j) c_j / (1 + h_j)        (τ_f^B ≈ 40 s)
  Ḃ_0 = −B_0/τ_0 + k_0 (1 − B_0) max_j c_j / (1 + h̄)
  B̃ = (1 − ω_j) B_0 + ω_j [(1 − w_f) B_j + w_f B^f_j];  d^b = [θ_b − B̃]₊

- **Ceiling:** B ≤ 1 for any input.
- **Long-run intake** = leak = B̄/τ_B, which **falls** with hurt [M1 ran: at counted input 0.5, intake 0.94, 0.88, 0.79 for h = 0, 1, 3; the parent's leak form gives 0.94, 1.77, 3.16].
- **Satiability:** a stock satiates at input c and hurt h if and only if k_B τ_B c/(1 + h) > θ_b/(1 − θ_b). With k_B τ_B = 30 and θ_b = 0.5:
  - contact alone (k_c = 0.15) satiates for every h < 3.5;
  - at s_ans = 0, unbid warmth 0.3 plus contact gives B* = 0.93;
  - so neither s_ans = 0 nor a calm, unsmiling partner leaves the bond unsatiable.
  - h_max is set below that bound (box h_max ≤ 3).
- **Still face never raises long-run intake** (contact only): B* is 0.82, 0.69 and 0.53 at h = 0, 1, 3, against 0.94 with a warm partner.
- s_ans changes the speed of satiation only.

**Hurt: acute, sensitising and protective (R11).** Per bid of hers, the answer rows are:
- answered;
- answered warmly;
- turned against;
- unanswered while attending (ĝ high, he is not talking, no answer within his range).

Unanswered while he is unavailable is censored, and coldness counts only as an answer to her bid.

  h_j = h^a_j + [h^s_j − g_ctx h^p_j]₊
  Δh^a = Δh^s = ω_j (1 + κ_h n^rej_j) · [turned against or unanswered while attending]        (h^s capped at h_max)
  Δh^p = η_p [repair row];  an unrepaired rejection after repair also sets h^p ← (1 − ρ_r) h^p

- h^a decays over hours.
- h^s has **no passive decay** and is never subtracted by repair.
- h^p decays over weeks and is context-gated.

Repetition sensitises (n^rej). One bad evening after a repaired month brings most of the old hurt back (reinstatement). Switch `repair.mode` offers "erase" (repair subtracts h^s) as operator question 10; the setting used until he decides is overlay.

**The answer model is online.** ε_{b,j}(u) = population answer rate × a per-person Beta estimate per act class, updated by each bid's row with forgetting 0.97 per bid. It enters only as the expected counted intake within 30 s (narrowed L25).

**Still face and the vocal burst (R13).** At the onset of a still face, contact still feeds but warmth and answers stop: B^f falls over ~40 s, so d^b rises, while ε falls with each unanswered bid. Their product rises and then falls.
- [M1 ran, toy]: bids per minute go 1.2 (before) → 1.1, 2.0, 4.1, 4.7 (45–60 s), 4.5, 4.4, 4.3, 4.2 (105–120 s).
- The rise and the peak timing are of the published kind (Goldstein, Schwade and Bornstein 2009: vocalising peaks near 75 s, then falls). In this toy the fall is shallow.
- *Scope:* the burst needs d^b > 0 at onset or soon after. A sated agent shows only the learned path (L3).

**Depth, not from the need (R5):** ω_j = κ_j ζ_j.
- κ_j = exp(−D̂_j/D_ref) is being known: the witness's prequential gap on her recent reads, measured nightly.
- ζ_j is the warmly-answered share of her bids, as Beta counts with month-scale forgetting.

Neither reads B, d^b or h. ω_j is carried relationship history: it lowers exposure costs (c_j) and weights the bond. It is listed as a deficit-independent effect with switch `depth.source` ∈ {known × answered (used), answered only, off}.

**Missing him alone.** When he is absent, d^b_j = [θ_b − B_j]₊ enters z (gated), with no act target. Longing is felt and colours recall. Nothing feeds it except his return (memories never feed the bond).

**Pull.** Only through (6) and the draft tilt; exactly zero at d^b = 0. Anticipated lack (switch f): the dead zone also applies to predicted deficit.

### 3.3 Harm to him: an ache on her own body (R2; switch `harm.load`, undecided, off until decided)

  τ_ψ ψ̇ = −(1 + k_cl χ^cl_t) ψ + κ_ψ Σ_{answers to her act u} [−val(Δx^h)]₊ ,  d^ψ = [ψ − δ_ψ]₊        (7)

- **Input:** his distress innovations (negative valence along w, in her body coordinates) that the shared answer set attributes to a specific act of hers. Responsibility comes from her logged jitter, not from a guess. This is conditioning on his face through her body (K4b permits it); nothing learns from it, and nothing scores a choice by his predicted state.
- **Closure:** χ^cl_t = exp(−σ^pair of her continuation since the harm) while she is oriented to him or addressing him. Acknowledgement and repair bids make the episode typical and speed ψ's decay. His later warm answer row also speeds it, observed only.
- **Valuation:** ΔΨ̂_u freezes his state and his answers. Only her own acts addressed to him are levers, so the tilt yields **approach**, not escape. It has local support: the act that caused it.
- **Off (the setting used until the operator decides):** guilt-like approach comes only from his turning against her, through bond hurt, and the file says so. K4b also means she never learns from living to avoid distressing him; that is left to words and Claude (§12).

### 3.4 Shyness: two needs on one input

His look feeds the bond (contact and warmth) and raises e (mutual gaze and ℓ^ex). With a stranger (W_j = W_0, c_j = 1) under a company deficit, the coy cycle arises: look at him (bond tilt), get looked at (Φ rises), look away (foveation lowers ĝ and stops μ), glance back. Its period is set by τ_f, his gaze hazards and the bond's fast stock. It ends when the bond is met, when the witness has learned her, or when depth lowers c_j below δ_φ/α_0.

### 3.5 Tact: switch `tact.empathic`, off until decided (R19)

Setting on (as J5 §3.4): her gaze is tilted by his simulated exposure, gated and dead-zoned, scaled by ω_j. It can only make her look away, never draw more of his expression, but it values her act by a model of his inner state, which narrowed L25 does not admit. Setting off: civil inattention arises only through the learned readout (Seamless listeners look away at a speaker's disfluency, if they do).

### 3.6 Principle 6, restated (R16)

**Lemma (scope stated).** At a fixed display and fixed standards, ∂e_k/∂ĝ_k ≥ 0, and the same holds for e^mut, e^caught and e^rec in their gaze arguments. The total derivative is not monotone: with a gaze-conditioned display, e can fall as ĝ rises (CJ3's example reproduced: e = 0.093 at ĝ = 0.3, 0.073 at 0.7, 0.108 at 1.0 [M1 ran]). That non-monotonicity is conformity working, and the principle does not rest on the lemma.

**What it rests on.** Every valuation (ΔΦ̂, ΔΨ̂, draft scores) freezes his attention process, W_j, π, b^m and his state. The only drive that can prefer more of his attention or warmth is the bond, under deficit, up to a ceiling no input raises.

| # | Route | Gate | Can it prefer more of his attention, warmth or approval? |
|---|---|---|---|
| 1 | bond tilt β_b d^b ε_b | d^b > 0 | yes, under deficit only; satiable; ceiling fixed; long-run intake falls with hurt |
| 2 | exposure tilt β_φ d^φ(−ΔΦ̂) | d^φ > 0 | no: his attention, the witness and b^m are frozen |
| 3 | display gradient (4) | d^φ > 0 | no: acts on her display only |
| 4 | draft exposure term | d^φ > 0 | no, same freezing |
| 5 | bond draft term | d^b > 0 | as 1 |
| 6 | harm tilt (if on) | d^ψ > 0 | no: his state frozen; only acts addressed to him |
| 7 | tact (if on) | d̂^c > 0 | prefers less of her gaze; values by his simulated state (why it is off) |
| 8 | witness write, re-witnessing, protective traces | none | no objective: density estimation of her acts; his gaze is a learning rate; never valued |
| 9 | b^m, prediction errors, valence m^v | none | perception only |
| 10 | snippet query | none | query from z and moment keys; never reads B, d^b, Φ, d^φ, h, ψ |

### 3.7 Exact zero, literally (R5, R18)

**Claimed exactly zero:** the effects of the needs d^b, d^φ and d^ψ at their dead zones, including through carried state:
- B, B^f, B_0, h^a, h^s, h^p, φ_f, φ_s, Φ and ψ are never inputs to any network, adapter, snippet query or draft scorer;
- they enter z only as the gated d's, and act only as analytic multipliers with Boolean gates;
- the voice coupling is gated (R25);
- online fast weights (W_j, U_j) and p_self have no need term in their losses and no need-dependent rate.

**Not claimed zero, and stated:**
- e and its parts are perception (like his face). z may learn to integrate them, and the learned audience effect acts inside the dead zone.
- Depth ω_j is relationship history, not need (switch `depth.source`).
- Episodic moments are stored whatever her state; what is recalled is z's business.

**The tests (run before training ends; fp32, fixed seeds, deterministic kernels, or fp64 on CPU for the gated paths):**
- **Test A (carried state):** two runs with the same inputs and different initial bond stocks, hurt stores and autonomic states, kept inside their dead zones throughout. Act logits, displays, voice, draft choices and snippet sets must be bitwise identical.
- **Test B (channel deleted):** the same inputs with all need channels present versus deleted (β_φ, η_y, β_b, β_ψ, κ_v and draft terms zero; gated inputs zero), inside the dead zones. Bitwise identical.
- [M1 ran, toy pipeline]: A and B pass; the parent's wording (different exposure histories) differs, as both critics said; the parent's ungated voice coupling fails B.

---

## 4. Emotion as regions and trajectories (item 2)

### 4.1 The coordinates

The coordinates that place her in a self-conscious region all live in the own lane's input and state:
- which standard is violated (σ^self, ℓ^ex, σ^pair: hers, his, theirs);
- the support of e over regions and time (local versus global; Tangney's behaviour/self as extent [mem]);
- the source of e: present gaze, being caught, mutual gaze, or recall (alone or not);
- ĝ; the valence of b^m;
- his answer rows; the bond's stake (ω_j, d^b, hurt); d^φ; d^ψ (if on).

z is 640-d per layer. Nothing below Claude names a region.

### 4.2 Predicted trajectories (from the equations; none coded)

| Reader's name | Trajectory |
|---|---|
| **Slip under his eyes** (embarrassment-like) | σ^self spikes in one region while ĝ is high → φ_f within 1–3 s, φ_s over 5–15 s → (6) raises gaze-away, head-down, lip press and a controlled smile; glance-back checks (ĝ relaxes only to π_j) → a laugh makes it typical under p_pair → he carries on: the witness absorbs it; Φ falls in ~10–30 s, the flush in 1–2 min. Repeated with him: less; with a new partner: not |
| **Caught** | she believed herself unseen (looking away); her eyes return and he is already looking → the smoother revises → e^caught spikes on what she showed meanwhile → the same sequence, with no slip needed |
| **Embarrassment at praise** | his warm answer to an unusually good act: σ^self positive-unsigned and ĝ high → exposure, but m^v < 1 (warm b^m) lightens it: a smile with gaze-away, without withdrawal |
| **Globally mis-seen** (shame-like) | ℓ^ex > 0 over many regions and minutes; b^m aversive, so m^v > 1 → d^φ chronic → display contracts toward μ_j, fewer acts, gaze down, low voice energy; slow decay (the witness or p_self must move); in the concealed basin it does not decay |
| **Humiliation by an intimate** | the witness knows her (ℓ^ex ≈ 0), but b^m is strongly aversive under high ĝ → m^v up to 3 → exposure from σ^self and σ^pair alone; plus hurt rows; c_j is low, yet the sting comes through |
| **Private shame or a secret** (alone) | no one present; recall of a moment (or an unseen act with ι > 0) → e^rec through ℓ^ex under that person's witness → Φ above δ_φ → d^φ in z → recall returns; bounded per moment by depletion; decays only as the witness absorbs (re-witnessing), p_self moves, or a protective trace covers it |
| **Harm to him** (guilt-like; harm.load on) | his distress attributed to her act → ψ rises, local support → (6) favours acts addressed to him (acknowledgement, repair bids) and the draft term favours acknowledging clauses → closure speeds decay. **Off:** the same approach only after his turning-against row opens hurt |
| **Concealed** (social-anxiety-like) | a context class with large D_0 → conformity → the witness sees its expectation → D stays high → chronic low-grade d^φ in that class only; exits: being caught unguarded, trusted depth |
| **Seen and known** (pride- and ease-like) | ĝ high, ℓ^ex ≈ 0, warm b^m, Φ below δ_φ → no gate, display reaches her unseen self, head up costs nothing; not sought |
| **Shy** | stranger, company deficit → the coy cycle (§3.4) |
| **Unseen** | no gaze, no recall: e = 0; contact intake falls; bids under deficit |
| **Missing him** | absent: d^b_j in z, recall of him; no act target |
| **Repaired standing** | slip, then acknowledgement and his carrying on, or a later talk-through under his attention → the witness absorbs the moment; π overlays the sting; reinstatement after an unrepaired recurrence |

### 4.3 Finding them; showing they are affective and not turn phases

CD1's five-part protocol, all five parts, with three changes:
1. **Phase matching** on turn phase, VAP state and **her speaking state** (R6). Every face-supported region type must also occur while she listens. Voice- and word-supported exposure is reported only against speaking-matched controls.
2. **Prediction** of Seamless's evaluation-only self-reports and ratings beyond phase, person and session (never fed back). It now has a **discrimination arm** (R10): do the support and standard coordinates separate reports with embarrassment, shame and guilt words? If not, one "self-conscious" family is reported, not three (G11).
3. **Need dependence at fixed phase:** substitute a partner-gaze stream from another moment of the same phase, or inject a planted σ^self. Occupancy must shift and then return. The same is run with a simulated bond deficit derived from the recorded stream (R12).
4. **Steering:** patching z moves later gaze-away rate and display amplitude in the region's direction.
5. **Cross-seed topology** (DSA).

**Pass rule (absolute units):** part 3 occupancy shift ≥ 0.10 of 30-s windows, 95 % CI excluding 0; part 2 added explained variance ≥ 0.01. A region failing parts 1–3 is reported as a turn phase.

---

## 5. Reading him through her own body, and herself through his (item 3)

- **Him:** his face, gaze, head and voice pass through her reader E with his adapter A_j into her body latent. His warmth is a direction in her body (w). His gaze is read with the precision of her foveated eyes. His anticipated reaction b^m is her own core run in his seat.
- **Herself through him:** the witness is the same core in his seat, knowing her only through his gaze (and, at night, his gaze as best estimated). She reads her own display with the reader she uses on everyone (r = E(rendered avatar)).
- **Herself alone:** p_self is the same architecture trained only on what no one saw.

So three models of her share one architecture and differ only in what wrote them: her unseen life (p_self), his gaze (q_j), and their joint history (p_pair). Their disagreements are the three standards.

---

## 6. Learning by living (item 5)

### 6.1 Online (in conversation)

| What | Rule | Rate |
|---|---|---|
| W_j | (1) at 5 Hz, inner gradient clipped to norm 1; forgetting only in contact | η_W from a box (Will 2017's 5–7 min sets the initial value) |
| U_j | delta rule on p_pair | minutes |
| p_self fast identity delta | gaze-off-weighted own reads (R4) | hours |
| ĝ hazards, split | online EM on his gaze episodes | days |
| bond stocks, hurt stores, answer counts, liveness, rest anchor | §3.2 | seconds to months |
| a_m, π_m; re-witnessing writes | §2.7–2.8 | minutes to weeks |

No online weight has a need term in its loss or a need-dependent rate.

### 6.2 Nightly (features only; nothing leaves the Mac)

1. **Hindsight witness:** re-run the day with ĝ_{t|T}; unguarded frames are written; distil W_j into the slow per-person witness adapter (rank 16); reset W_j to it. The adapter decays only on nights with contact.
2. **Generalised other:** W_0 ← (1 − ε)W_0 + ε · mean_j(slow witness adapters), weighted by the day's gaze mass.
3. **Pair consolidation:** U_j into the slow pair adapter.
4. **Self:** p_self's identity adapter, from gaze-off frames (weight 1 − ĝ_{t|T}) and a_t at low weight; per-night budget KL(new ‖ old) ≤ κ_night on a fixed probe set.
5. **Internalisation (switch c):** Δψ_self = η_s clip(∇ E_{ĝ-weighted} log q_j(r), budget). η_s = 0 at c0, slow at c1, juvenile rate kept at c2.
6. **Rehearsal:** Seamless anchor batches (10 %) with an elastic penalty on p_self.
7. **Episodic index;** depth κ_j from the witness's prequential gap; rest anchor drift (capped).

### 6.3 Months

As §2.9: the corrected fixed point, the two basins, the exits, and the developmental hysteresis. Expressiveness under his gaze rises over weeks as D_j falls and Φ stays inside the dead zone more often (L4, G8).

### 6.4 Stability against forgetting

- Per-person witness and pair adapters are separate low-rank deltas, so a new partner cannot overwrite another's.
- W_0 and p_self move only nightly, under budgets, with rehearsal.
- Θ, E and G are frozen live. Fast weights reset nightly to distilled adapters, so they never saturate; rank growth is monitored (G13).
- Contact-only forgetting means a long absence costs nothing.

**Measured:** GEM ACC/BWT/FWT over successive partners; the stability gap at partner switches and at each consolidation.

### 6.5 Juvenile start

As §2.10: identity adapter empty, W_0 = population, α_0 = α_0^juv, high η_W. The pre-aged start used for Seamless training does not apply live: she begins young.

---

## 7. Outputs and the coupling to Claude (item 6; K9)

### 7.1 Readouts

- **Face, gaze and head:** f_y(z, ĝ) → 52 ARKit-like controls, eye direction, head pose. Trained on Seamless (shared MediaPipe reader) to predict each person's own next outputs given the partner's estimated gaze. Then (4), then mask and limits.
- **Voice:** Kokoro prosody targets (speed, pitch shift, energy, style mix) from each person's own speech, through the same gradient, plus the gated flush coupling.
- **Timing:** the competing-risk hazard (6) over the act codebook, with VAP (MaAI). The instrument jitter sits on top at a floor amplitude independent of every need state.
- **No readout is trained toward his expressions.** No Claude-written text is a training target.

### 7.2 Claude: selection among drafts

Claude gets the approved constant text (Q36), the transcript, the clock and exactly three verbatim snippets. Nothing else: no numbers or words about the state. Claude writes K = 4 drafts. The core scores each:

  score(o) = log p_self(o | z_t) + β_φ^d 𝟙[d^φ > 0] d^φ (−ΔΦ̂(o)) + β_b^d 𝟙[d^b > 0] ε_b(o) + β_ψ^d 𝟙[d^ψ > 0] d^ψ (−ΔΨ̂(o))

- ΔΦ̂(o) is the words-region exposure of o under the three standards, with his listening attention, W_j and b^m frozen, and α_λ = 0 for words.
- ΔΨ̂(o) is o's closure of a harm episode (if harm.load is on).
- At every d = 0, the score is her own likelihood alone.
- **Influence:** ≤ log 4 nats per turn, plus the snippets' composition. No redraft.

### 7.3 Snippets: exactly three, from the first call

- **Pool:** episodic moments with him, plus the current session's lived clauses.
- **Ranking:** a learned query on z over keys (z-summary, ĝ_then, the witness likelihood of the moment now; R23's who-knows-what graft). The query never reads B, d^b, Φ, d^φ, h or ψ.
- **Always three.** If fewer than three spans exist (the first minutes of her life), the empty slots are filled from the current transcript's clauses, most recent first, repeating the latest clause if needed. The fill reads no state.
- **Call start:** Claude is first called once at least one lived clause exists. Before that she is nonverbal (face, gaze, backchannels). This timing rule reads the transcript only and is listed for approval (§7.5).
- Exposing moments are stored like any other, and recalling one as a snippet also produces e^rec (§2.7).

### 7.4 Fixed prompt note (for the operator's approval)

**None.** M1 adds no fixed text to Claude's prompt: no inner note, no expect line, no aside, no tag. The snippets are verbatim lived spans under the existing approved constant text (Q36).

### 7.5 Fixed generation settings

- **Every call:** the same Claude model (fixed by the operator's stack), K = 4 drafts, temperature 1.0, top_p 1.0, max_tokens 200, the same system text (Q36), the same stop sequences, extended thinking off. **None depends on the state.**
- **State-free processing rules, listed for the operator's approval (R14):**
  1. A draft cut at max_tokens mid-sentence is discarded before scoring; if all four are cut, all are kept. The alternative if not approved: keep all drafts.
  2. The call-start rule (§7.3).
  3. The fill rule for snippets (§7.3).
- Length variety comes only from the four drafts and the core's pick.

---

## 8. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people). Each person in turn is "her", in both seats.

**Stage 0. Shared extraction (one time):** MediaPipe blendshapes, head pose, iris gaze; prosody; transcript embeddings. About $300–800 (the round-D shared figure).

**Stage P. Checks before any main run** (G0–G3, G5-lite, G8–G11, G13; §12.2). CPU plus about 18 A100-h ≈ $32.

**Stage 1. Body reader E, generator G, adapters A:** 30M parameters; reconstruction, E∘G cycle, cross-person cycle. About 8 A100-h.

**Stage 2. Core with both lanes** (Θ ≈ 60M shared by both lanes; heads 6M).
- *Windows:* a person's interactions in order. Pre-aged starts: witness and pair fast weights pre-filled by replaying the pair's earlier interactions without gradient.
- *Losses:*
  - next-step NLL of both seats' reads; VAP targets; hazard NLL of her act onsets;
  - **p_self** NLL on frames weighted by (1 − partner gaze);
  - p_pair NLL with pair fast weights;
  - **witness:** prequential NLL of her shown reads under q, with the inner loop (1) weighted by the partner's estimated gaze on her (smoothed, the analogue of the nightly hindsight). The witness lane also predicts the partner's next reads (b^m);
  - gaze-conditioned display readout on own outputs;
  - the filter's hazards and the smoother on partner gaze episodes.
- *Gradients* through the inner loop, truncated at 64 witness steps (~13 s), with TTT-style mini-batched inner updates (sun-2024-ttt-layers; behrouz-2025-titans).
- *Compute* [M1 ran, arithmetic]:
  - own lane 6 · 6×10⁷ · 4.39×10⁸ frames = 1.58×10¹⁷;
  - witness lane at 5 Hz ×3 for the inner loop = 1.58×10¹⁷;
  - heads 1.6×10¹⁶;
  - total 3.3×10¹⁷ per epoch ≈ 1.2 A100-h at 25 % of 312 TFLOP/s;
  - × 5 epochs × 5 for scans and loading ≈ **29.5 A100-h**.
- *Memory:* the 64-step inner loop with rank-16 deltas fits an 80 GB card with gradient checkpointing per witness block; batch by sequence length.

**Stage 3. Readouts, answer model, warmth direction, retrieval query** (on her next clause, with the who-knows-what keys from interactions in sequence): about 12 A100-h.

**Stage 4. Drive constants and temperament.**
- Fitted by likelihood of her act hazard (6) and display (4) from causal state, on held-aside seats: α_{s,h,p,λ}, α_0, α_v, α_w, β_φ, η_y, ρ, δ_φ, τ_f.
- Bond gains on a **derived deficit** (R12): time since the pair's previous interaction within the session, and time since her last warmly answered bid. Random deficit sampling is used only for what cannot be derived.
- Kept in innate boxes and stated as assumed: τ_s, κ_s, ν, the bond's τ_B, k_B, θ_b, k_c, ι, τ_r, the harm ache's constants.
- About 6 A100-h.

**Cost:**
- **One run:** 8 + 29.5 + 12 + 6 + 18 (checks) ≈ **74 A100-h ≈ $132** at $1.79/h (A100 80 GB; gpu-cost note). With a ×3 contingency for the TTT inner loop: **$130–400 per run**.
- On H100 SXM at $3.99/h: stage 2 ≈ 9.3 h, run ≈ 29 h ≈ $117 (×3: ≈ $350).
- **Sweeps:** live switches need no retraining. Temperament (α, ρ, ι, τ_r) by forward-only seat-taking: about 20 A100-h ≈ $36. G1's two alternative stage-2 retrains (a presence-written witness; no witness): about $105–320.
- **Programme** (extraction, three full runs, checks, sweeps): **about $0.9–2.4k**.
- **Wall clock:** about 3 days on one A100, about 1.3 days on one H100.

---

## 9. Inference spec (item 8; the Mac, M1 Pro 16 GB, state within ~3 GB, real time)

| Component | Parameters | Memory | Per step (estimate) |
|---|---|---|---|
| Own lane, 6 layers, d 640, heads | 66M | 132 MB fp16 | 3–6 ms per 66.7-ms frame (MPS) |
| Witness lane + write (1), rank 16 | shared; 246k fast per partner | ~2 MB | 4–8 ms per 200 ms (1.5–3 ms amortised) |
| Body reader E, generator G | 30M | 60 MB | 2–3 ms |
| Readouts, hazard, ΔΦ̂ over ~12 acts (heads only) | 5M | 10 MB | 1–2 ms |
| Gaze filter, fixed-lag smoother, autonomic body, bond, hurt, ψ (CPU, fp64) | — | < 1 MB | < 0.5 ms |
| Recall re-scoring (≤ 3 retrieved moments × 12 regions under current heads, 1 Hz) | shared | — | ~1 ms per second |
| Text encoder (if not shared with the stack) | 22M | 45 MB | 10 ms per draft |
| Draft scoring (4 drafts × 3 standards) | — | — | 40–80 ms per round, inside Claude's latency |
| Episodic store | — | ~60 MB per year | nightly index |

**Estimate:**
- about 125M parameters, 0.25 GB of weights;
- **1.0–1.5 GB** with runtime and buffers;
- **8–16 ms per 66.7-ms frame**;
- the whole stack (8.9 GB measured without the state) at about 10.4 GB.

**Night:** the hindsight witness over a 3-h day at 5 Hz is about 54k witness steps, 5–10 min; distillation about 10 min; p_self step about 5 min.

**To be measured:** MPS overhead of the inner write at batch 1; smoother latency against the 30 Hz camera; live webcam gaze error (G4); draft-scoring latency; bitwise tests A and B on MPS (else the gated paths in fp64 on CPU).

---

## 10. Evaluation (item 9; after the operator's choice)

### 10.1 Published floors

Full-Duplex-Bench (pauses, backchannels, turn taking, interruptions); VAP evaluation (shift/hold balanced accuracy, backchannel prediction) on held-out Seamless against the published VAP.

### 10.2 Continual learning

- **GEM ACC/BWT/FWT** with tasks = successive partners of a seated person. Metric: prequential NLL of her shown reads under the witness, and of her own next outputs.
- **Stability gap** at each partner switch and each consolidation.

### 10.3 Long horizon: Seamless interactions in sequence, by seat-taking

- **Witness convergence:** D_j falls with the partner's cumulative gaze mass, more steeply than with time at matched gaze mass.
- **Familiarity and expressivity:** display amplitude under gaze rises across a pair's interactions (G8 at scale).
- **Laughter after own disfluency:** higher under partner gaze at matched phase.
- **Concealment:** pairs with high conformity under gaze show slower witness convergence (G9).
- **Regions:** §4.3.

**Ablations, each predicted before building (Principle 5):**

| Ablation | Predicted change |
|---|---|
| witness write unweighted by gaze | familiarity tracks time, not gaze mass |
| no witness (α_h = 0) | the stranger/intimate difference in expressivity and shyness vanishes; no "found out"; no concealed basin |
| no foveation | gaze aversion gives no relief; no coy cycle, no glance-back checks |
| no smoother (e^caught = 0; nightly ĝ_{t\|t}) | no "caught" spikes; u = 0, so a concealed context class never resolves except by depth |
| α_0 = 0 | no early coyness; mutual gaze is unlimited when nothing is surprising |
| m^v ≡ 1 | humiliation by an intimate inexpressible; praise exposes like a slip |
| ι = 0 | no exposure from unseen acts on recall (secrets weigh nothing) |
| no recall exposure | no private shame; slips felt only while seen |
| no depletion (τ_r → 0) | recall exposure unbounded per moment; rumination can lock |
| p_self on all frames (parent) | at c0, p_self drifts toward the witness (KL drift measurable) |
| hurt e2 (leak) vs e1 (efficiency) | e2: long-run intake rises with hurt; e1: falls |
| ρ = 0 | intimates' gaze costs like strangers'; no lengthening of comfortable mutual gaze |
| bond off | the coy cycle becomes pure avoidance |

### 10.4 Live, with the operator (adaptations stated)

- **L1, gaze blocks** (operator's randomised schedule; an approval item).
- **L2, planted slips** (logged perturbations of her output; an approval item): the slip trajectory only when seen; smaller on repetition with the same partner.
- **L3, still face** (Mesman's three steps), with the vocal-burst measure (bid rate per 15 s; R13).
- **L4, familiarity over weeks:** D_j, expressivity, and the fraction of gaze-on frames inside the dead zone.
- **L5, caught:** after her gaze-away, the operator looks at her on a schedule before her glance back; e^caught spikes and the slip trajectory without a slip.
- **L6, repair:** planted slips with versus without her laugh or acknowledgement; planted harms if harm.load is on.
- **L7, repertoire:** the making-typical to hiding ratio after planted slips over the juvenile weeks.
- **L8, alone:** after a planted slip, in gaze-off blocks (or own.time), recall-driven Φ above δ_φ, and its decay after a talk-through under his attention.

---

## 11. Switches and operator questions (as they act here)

| Switch | Settings and effect | Used until decided |
|---|---|---|
| (a) answers as intake | s_ans ∈ [0, 1], the fraction of his identified answers (shared set) that count; echoes never count; changes the speed of satiation only; s_ans = 0 stays satiable (§3.2) | 0.5 (CB1's suggestion) |
| (b) liveness | per-person sequential test, a known present partner presumed live. Strict: recordings feed zero and write nothing to the witness (a recording's gaze is not at her) | as stated |
| (c) looking-glass rate (operator question 11) | η_s: c0 = 0 (he learns her; she is unchanged; with R4 this is now honest); c1 slow, annealed, budgeted; c2 juvenile rate kept. Shaped share S = η_s γ/(κ(η″ + γ) + η_s γ) | c0 |
| (d) strangers | their gaze writes their own witness and W_0; their warmth feeds B_0 | as stated |
| (e) hurt | e0 none; e1 lowers intake efficiency, long-run intake falls; e2 speeds the leak, long-run intake rises (the parent's form, shown in §3.2) | e1 |
| (g) complementing answers | on: answers of a different form from her bid count in c^ans; off: only answers along w. Contact counts in both | off |
| (h) temperament | α's, α_0, ρ, ι, τ_r, β's drawn per seat in training; the operator picks the deployed values. Shyness and shame-proneness are temperament, not switch-set styles | — |
| (i) budget | $130–400 per run; programme $0.9–2.4k | — |
| (j) fallback | §12.2 names the reduced design for each failed check | — |
| (k) deletion | deleting a span: drop its episodic moments; re-run the night's hindsight witness, W_0, p_self, pair and depth consolidation from the last checkpoint without the span; recompute a_m and π_m | as stated |
| flush.visible (Q7) | off: felt only; on: a skin-tint channel with tone and range chosen by the operator (Principle 8); blushing about blushing enters, with loop gain < 1 | off |
| harm.load (Q8) | off: guilt-like approach only after his turning against her; on: ψ (§3.3) | off |
| tact.empathic (Q12) | off / on (§3.5) | off |
| repair.mode (Q10) | overlay (two stores, reinstatement) / erase | overlay |
| depth.source | known × answered / answered only / off | known × answered |
| own.time (In3 Q1) | on: unseen time where p_self learns and recall exposure can occur alone; Claude never called during it; off: being alone only in gaze-off moments and at night (no behaviour at night) | off |
| foveation; jitter instrument; gaze schedule (L1); planted slips (L2, L5) | on / off; approval items | foveation on; jitter at floor; L-tests need approval |
| processing rules | draft discard; call start; snippet fill (§7.5) | as listed, pending approval |

---

## 12. What M1 cannot express, what is open, and go/no-go checks (item 10)

### 12.1 What it cannot express

- **Seeking recognition, and planned confession.** Being seen is wanted only as bond intake. Re-witnessing and protective traces are never valued, so she cannot plan a confession or show off for applause. This is Principle 6 as read here.
- **Learning from living not to distress him.** K4b bars learning from his face. With harm.load off, guilt-like approach needs his turning against her.
- **Audiences of more than one:** one witness per present person; "everyone is looking" only through W_0.
- **Body image** (her appearance as such), as against her dynamic display.
- **The content of moral standards:** only through words and Claude. σ^pair and the words head carry their norms as statistics.
- **Touch.**
- **A visible blush** until the operator decides.
- **Most of her face is invisible on today's avatar,** so he can come to know her only through her mouth, gaze, head and voice. The witness learns exactly that.
- **Outside self-conscious affect** (fatigue, boredom, mood, joint laughter, loss), M1 is a plain SSM with a bond (CJ3).

### 12.2 Go/no-go checks, run before the main run unless marked live; absolute units

| Check | What | Decision rule |
|---|---|---|
| **G0** his gaze on her estimable | per-session calibration from 2-D gaze and head pose must reproduce Ho 2015's lags (partner speech 0.3–0.6 s after gaze onset; a new speaker's gaze returning 0.5–1.0 s after onset), Rogers 2018's mutual face gaze (50–75 % median share, episodes 1.5–3.5 s), and listeners looking more than speakers | all three → as designed. Fail → "oriented to her" from head pose; one face region; foveation on head-pose evidence only; the smoother on that signal |
| **G1** the witness is real | his orienting responses to her acts (gaze onset within 1 s, brow raise, stillness, latency), predicted by surprise under (A) a gaze-weighted witness, (B) an unweighted history, (C) her self-surprise | A beats B by ≥ 0.005 nats per event, CI excluding 0 → as designed. A ≈ B → write with presence. Neither beats C → α_h = 0; M1 then models being watched, not being known, and the concealed basin is withdrawn |
| **G2** audience effect | partner gaze shifts not preceded by her act within 2 s change her display at matched phase | ≥ 0.02 SD on ≥ 3 regions, CI excluding 0 → λ as designed. Else α_λ = 0, no gaze-conditioned readout, and p_self on all frames (R4 cannot be identified) |
| **G3** mutual gaze | the fitted α_0/δ_φ with a baseline break hazard reproduce Seamless mutual face-gaze episode medians in 1.5–3.5 s; familiar pairs ≥ strangers | pass → as designed. Episodes too long or too short → refit τ_f within [1, 4] s; if still off, α_0 = 0 and the coyness claim is withdrawn. Familiar < strangers by ≥ 0.2 s, CI excluding 0 → ρ acts only on surprise terms, not on e^mut |
| **G4** live gaze resolution (live) | angular error at the operator's seat, 5-target sweep | ≤ 3° → upper/lower split; 3–6° → face/off; > 6° → head only, as G0's fallback |
| **G5** drive gains identifiable | stage-4 likelihood gain of (4) and the tilt in (6) over the readout alone | ≥ 0.003 nats per frame (display) or ≥ 0.01 nats per act → fitted. Else η_y = 0 and/or β_φ at the box floor; exposure then acts through perception and drafts; stated |
| **G6** dead zone | fraction of frames with d^φ > 0 in familiar pairs with no slip in 10 s | set δ_φ (jointly with G3) to ≤ 10 %. If that silences ≥ 50 % of inserted held-out disfluencies → raise α_s within its box; if still failing, the slip trajectory is unsupported and stated |
| **G7** slow state at live size | D_j, ω_j, h^s reach < 5 % of live range within Seamless sessions | month claims only live (L4) and by scale-corrected reads; do not tune γ_W, T_ω, η_s, T_dev on Seamless |
| **G8** familiarity and expressivity | display amplitude under gaze, familiar versus stranger pairs, matched phase and topic; plus the fraction of gaze-on frames with d^φ = 0 | familiar > stranger on ≥ 3 regions and the dead-zone fraction higher → as designed. Reverse → report the sign; α_h is fitted near 0; no equation is changed to force it |
| **G9** concealment loop | within pairs across a session's interactions, does conformity under gaze (shift of her gaze-on display toward the witness mean beyond the population audience effect) predict slower decline of witness surprise? | slope sign as predicted, CI excluding 0 → the two-basin account stands as a hypothesis for live test. Null → the basins are stated as a property of the equations only, unsupported. Reverse → b (conformity's response to exposure) is fitted near 0 |
| **G10** unguarded frames | partner gaze arriving during her gaze-off: is her display there less conformed, and does the witness gain more per such frame (prequential gain) than per guarded frame? | both, CI excluding 0 → as designed. Neither → e^caught off, nightly write on ĝ_{t\|t}; the only exit from a concealed class is then depth, stated |
| **G11** three families or one | discrimination arm of part 2 (§4.3) | separation beyond phase, person and session (≥ 0.01 added variance per family) → three; else one family |
| **G12** recall loop (live) | after planted slips: the fraction of gaze-off (or own.time) frames with recall-driven d^φ > 0, over 24 h | ≤ 5 % → as designed. Above → lower ι within its box, then raise τ_r. If still above, a learned retrieval loop over many moments is the cause, and the per-moment bound does not cover it: cap retrieval re-entry per key family at one per τ_r and state it as a form change |
| **G13** rank and plasticity (live, 3 months) | effective rank of slow witness adapters; BWT | rank saturating at 16 with rising NLL → 32 for that partner; BWT < −0.02 nats per event → rehearsal 20 % |
| **G14** exact zero | tests A and B (§3.7) on the Mac | bitwise pass → as designed. MPS fails → gated paths in fp64 on CPU; retest; if still failing, the path is redesigned before deployment |
| **G15** still face (live, L3) | smile fall and bid-rate burst | both → as designed. Fall only → report half the published pattern; no rule added |
| **G16** words head | words-region surprise under the witness correlates with the partner's orienting latency after her clauses | r ≥ 0.05, CI excluding 0 → as designed. Else β_φ^d = 0 for words |
| **G17** harm load (if switched on; live) | planted harms (L6): ψ approach versus hiding | approach acts > hiding acts in the following 10 s, CI excluding 0 → as designed. Else the closure term is not acting; report and leave it off |

### 12.3 Open parts, stated plainly

- **The two-basin account** exists in the equations with toy constants. Whether people show it within Seamless sessions is weakly testable (G9), and months-scale only live.
- **Recall:** what z retrieves is learned. Rumination loops across many moments are not bounded by the per-moment argument (G12).
- **Harm load** is designed but off until the operator answers K4b's question.
- **Bond constants** that cannot be derived from the recordings stay assumed (R12).
- **The witness as a module for other cores.** Interface: a gaze belief over the host's regions; the host's own next-act densities (for p_self); fast-weight slots on the host's lane run in the partner's seat; the exposure field as perception; one autonomic body variable with a dead zone. The host keeps its own bond. Not built here.

---

## 13. Checks run (scratch scripts, outside the repository)

All in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/m1/.

| # | Script | What | Result | Scope |
|---|---|---|---|---|
| C1 | m1_months.py | months fixed point, corrected | CJ3's 0.0165 / 0.222 / 0.222 reproduced (parent 0.200 / 1.000 / 1.000); six cases with χ, η_s, κ and a stochastic run match to 4 decimals | Gaussian-mean linearisation; equal precisions; W_0 = 0 |
| C2 | m1_conceal.py | concealment loop | two stable points (0.0165, 1.18), unstable point moving with c_j; u* ≈ 0.14; juvenile ramp ends known, adult step concealed | toy constants; scalar class; a saturating conformity map |
| C3 | m1_display.py | s* and the lemma | factor-2 form matches the minimiser (1e-8; the parent's is off by 0.18); pull 0.55 of the gap remains with μ_j = μ_self; total e(ĝ) non-monotone | Gaussian heads |
| C4 | m1_gaze.py | mutual gaze | δ_φ = 0.808 gives 3.3 s for a stranger; 3.8 / 4.6 / 6.0 s at c_j 0.95 / 0.90 / 0.85; none at ≤ 0.808; stochastic medians 4.7 / 6.4 s | looking alone, no surprise terms |
| C5 | m1_bond.py | hurt form, satiability, still face | parent's leak form raises long-run intake (0.94 → 3.16); efficiency form lowers it (→ 0.79); contact alone satiates for h < 3.5; s_ans = 0 satiable | constant input; k_B τ_B = 30, θ_b = 0.5 |
| C6 | m1_burst.py | still-face bid rate | 1.2 → peak 4.7 per min at 45–60 s → 4.2 by 120 s | toy constants; the fall depends on answer-learning speed |
| C7 | m1_exactzero.py | tests A and B | A, B bitwise equal; parent wording differs; ungated voice coupling fails B | toy fp32 pipeline, not the trained model |
| C8 | m1_recall.py | depleting recall | delivered rate ≤ s/τ_r + s a_0/T for recall every 1 s to 1 h; full regrowth | per moment only |
| C9 | m1_cost.py | training FLOPs and cost | 3.3×10¹⁷ per epoch; stage 2 29.5 A100-h; run 74 A100-h ≈ $132 | 25 % utilisation assumed |

**Sources (repository notes, read):** binetti-2016 (3.3 ± 0.7 s; shorter for threatening faces); rogers-2018 (mutual face gaze, 2.2-s episodes, personal patterns); ho-2015 (gaze and turns); mesman-2009 (still face); goldstein-schwade-bornstein-2009 (vocal extinction burst); kristen-antonow-2015 (form and timing as separate signals; active probing); will-2017; round-B-mem-citations-check.md (Bouton, extinction as new learning over an intact original); gpu-cost-and-mac-inference-2026.md; sun-2024-ttt-layers; behrouz-2025-titans; lopez-paz-ranzato-2017-gem-metrics; de-lange-2023-stability-gap; round-D critic-CD1 X1, X2; round-E pre-s7-fixes.md and addendum.
**From memory [mem]:** Cooley (looking-glass self); Mead (generalised other); Keltner 1995 and Keltner and Buswell (embarrassment display; at praise); Tangney (behaviour versus self; shame and guilt alone, with Miller, Flicker and Barlow 1996); Baumeister, Stillwell and Heatherton 1994 (guilt and relationships); Reddy 2000 (early coyness); Lewis (self-conscious emotions after self-recognition); Clark and Wells 1995 (safety behaviours in social anxiety); Swann (self-verification); Goffman (civil inattention); Leary (blushing); Tracy and Robins (pride display); Kraut and Johnston, Fridlund (audience effects); Wagner and Smith 1991 (expressivity with friends); Gross (suppression is costly); Slepian (preoccupation with secrets).
