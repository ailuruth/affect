# O1: The Grasping Body, deeper. Grasp, hold, slip, release

Round O, deeper version of M3 (candidates/is-v2-round-M/M3-morphological.md), answering CM2 (candidates/is-v2-round-M/critic-CM2.md, §0 audit and §3). Written 2026-12-01 by an independent designer who has not opened any other round-O design file. Binding: round O's 00-brief.md and the chain it names (round N's brief and all earlier briefs; round E's pre-s7-fixes.md with the shared answer set; the shared findings in candidates.md; the round-K and round-M critiques); problem-internal-state-v2.md; brief.md Principles; the round-A designer brief and primitive addendum. Literature cited from memory is marked [mem]. Checks marked **[ran]** come from my own numpy scripts in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/o1/ (listed in §14). They test the operation on toy parameters and say nothing about people.

**What changed from M3, in one list.**
1. **Every need effect is memoryless.** No carried quantity is written from a deficit. Guardedness is need-free world evidence. Felt hurt is computed each tick from the present deficit and the present unmet reach, and is never stored (§5.4).
2. **A real twin test replaces "no pull on sated ticks".** It hashes all carried state of a toy pipeline that has every carried part, with a positive control (M3's old guard) that the test must catch. It also has a closed-loop world-cut form [ran: §5.6].
3. **No innate need-to-display routes and no innate display families.** A need moves the cable command along the gradient of its own predicted reduction, computed through her learned body (§5.2). Displays are learned from Seamless or are reflexes of the body (§7.1).
4. **Two operator questions become switches:** `repair.mode` (erase / overlay) and `burst.refractory` (innate limit / off). A third, which M3 also decided implicitly, joins them: `letgo.operator`, on whether she may ever let go of him (§13).
5. **No strangers' words at start-up.** There are always exactly three snippets: her own molds' utterances first, then lived spans of the current conversation, then a fixed empty marker that goes on the approval list (§8.3).
6. **The decisive check is stated.** The body must beat a brain-only model matched in parameters, inputs and FLOPs, and a matched sparse-attention model (G1, §12.3).
7. **The grasp core goes further.** Friction turns contact into **holding**, with an exact stick region, plus **slipping** and **release**. Each contact event is attributed to who made it and who ended it. What this gives a dyad is traced from 100 ms to months (§2).
8. CM2's gaps are filled: token routing is defined, antagonist cables let her brace and push away, molds count as containing an object only with contact, and the training kernel is a fixed-iteration unrolled PDAS.

---

## A. Responses to every objection (CM2 §0, §3.1–3.3, §7, §8, §10; round-O binding list)

**R1 (M3-O1, part 1: guard jams carry the need).** *Accepted; repaired.* The guard's magnitude is now need-free evidence G_j:
- G_j is written from his refusal-channel response (world input) in windows where her **need-free** act was a bid due an answer (§5.4).
- It is world evidence, like Γ_j, and acts as stiffness on her reach joints in the need-free body. So she is guarded whether or not she needs him now.
- The deficit scales only the felt hurt, inside the overlay, and the hurt is never stored.
- Twin test [ran]: 0 mismatches in 20,000 ticks. The old guard, used as a positive control, gives 19,980 mismatches, and every post-satiation output differs (§5.6).

**R2 (M3-O1, part 2: release by answers decides "repair erases or overlays").** *Accepted; made a switch.* `repair.mode`:
- **erase**: identified answers to her bids subtract from G_j.
- **overlay**: G_j is kept. A separate need-free counter-evidence P_j (answered bids) is written, fades 3× faster than G_j, and is gated by context similarity. The effective guard is k_g [G_j − min(G_j, P_j · sim)]₊.

Neither is the default. The operator decides (§13).

**R3 (M3-O2: innate deficit→display routes).** *Accepted; removed.* The overlay command is s^out = Π_box(s^nf + Σ_i η_i [D^eff_i]₊ ĝ_i). Here ĝ_i is the normalised gradient, with respect to cable excursion, of the need's predicted reduction:
- For the bond, the gradient runs through her learned forward model of him (the reading copy H⁺) and the dither-identified answer kernel Γ_j.
- For rest, it is analytic: −∂(Σ_a f_a)/∂s.

Only the box and the η_i range are innate (temperament). The innate display families 𝒜_aff, 𝒜_att and 𝒜_ref of M3 §1.3 are deleted from her output side (§7.1). On the perception side, the receptor seeds through which his signals feed intake are kept, and are refined by need-free contingency (§5.3; Principle 6 names affiliative signals as the satisfier).

**R4 (M3-O3: containment has a trivial fit).** *Accepted; repaired.* A mold contains an object only if the object fits **and** at least one of its tokens is within ε of the mold's surface (min_k γ_k ≤ ε, with ε = 0.05). [ran: on 2,000 random objects an open-hand mold now accepts **0.0 %** (it was 100 %), and a closed mold accepts 6.8 % (40.1 % without the contact rule). The mold's own object, moved outward by 0 / 0.02 / 0.04, is accepted; moved by 0.2, it is rejected.] Looseness is normalised by the object's own gaps at the current pose. G5 compares the rule against kNN.

**R5 (M3-O4: the exact-zero check tests a definition).** *Accepted.* "No pull on sated ticks" is dropped as evidence. The informative check is the twin test (§5.6), run here on a toy pipeline with jams, molds, friction holds, guard evidence, Γ_j, the rest anchor and nightly routing. It includes the positive control and the closed-loop world-cut. It is repeated on the trained system as G8.

**R6 (M3-O5: sequential training; dead tokens).** *Accepted.* Training uses a **fixed-iteration unrolled PDAS**: 4 iterations, active-set masks padded to |𝒞| ≤ 16, |𝒯| ≤ 8 and |𝒮| ≤ 8 (stick rows), with an implicit adjoint at the last iterate (§9.3). G6 (throughput) and G3 (dead tokens) run first, then G1.

**R7 (M3-O6: words as half-spaces).** *Accepted as stated, no core change.* G1 reports draft-choice accuracy separately against the matched baselines. A body that helps the face but not the words is visible, and its rule is written (§12.3).

**R8 (M3-O7: a filler pool of strangers' words).** *Accepted; removed.* There is no Seamless pool. The three slots are always filled, in this order:
1. her own molds' attached utterances;
2. lived spans of the present conversation;
3. a fixed empty marker, which goes on the approval list (§8.3).

**R9 (M3-O8: the 300-ms burst refractory decides an operator question).** *Accepted; made a switch.* `burst.refractory ∈ {innate limit 300 ms, off}`. Neither is the default.

**R10 (CM2 §3.1 gap: token routing undefined).** *Filled*, as CM2 proposed:
- his face and prosody go to the two expressive hands;
- phrase tokens (his and hers) go to the two word hands;
- a mold goes to the hand it was jammed on;
- context (VAP probabilities, clock, need-free efference) goes to the 12 latent hands, by a learned hard assignment (straight-through top-1 over hands, with a load-balancing loss of weight 0.01).

The assignment is fixed after stage 1, so it carries nothing.

**R11 (CM2 §3.1 gap and "cannot express: pushing away, bracing").** *Filled.*
- Cables still only pull (f ≥ 0), but routing entries now carry an innate sign per cable family: agonist (R > 0) or antagonist (R < 0) on the same joints.
- A token whose obstacle lies on the antagonist side is pressed by antagonist tension, which is **bracing against it**. Its load is the force with which she holds it off.
- His refusal, or something intruding, can now be pushed away as a mechanical act with its own load, instead of only being a gap.

**R12 (CM2 "cannot express: order within a tick"; the §0.5 example is static).** *Answered by friction (§0.4).* With holding, the equilibrium depends on the order of contact. [ran, §0.5 C8:]
- A first, then B: joint 1 sticks at 0, and B is never touched (gap 0.6).
- B first, then A: joint 1 rests at B's stop (gap 0).
- Without friction both orders give the same pose.

"The frown is felt only because the smile stopped me *first*" is now a temporal fact of the body.

**R13 (CM2 "cannot express: graded salience beyond the budget").** *Partly answered.* Two strong inputs still compete for one cable's tension; that is the point of the budget. Cross-hand cables (32) and the 16 hands let two inputs on different hands both be felt fully. Inside one hand the competition stays, stated in §12.1.

**R14 (CM2 "cannot express: needs shaping thought and memory").** *Kept as the price of exact zero.* It is now sharper: hurt too is memoryless (§5.4). §12.1 states what this costs: a need can never make a memory.

**R15 (CM2 §7 items 6 and 7).** Both are withdrawn: item 6 by R1, item 7 by R5. The corrected statements are in §5.6.

**R16 (CM2 §3.5 and §9: Mac cost needs a native kernel).** *Accepted.* [ran: in sandbox numpy, one batched round of 48 hand solves in Woodbury form takes 5.0 ms, against 1.7 s for dense 112 × 112 solves on this machine.] At 2 rounds per tick that is ≈ 10 ms in numpy. A native batched Woodbury kernel in Accelerate or Metal is the plan (§10), and G7 measures it.

**R17 (round-O binding: own displays fed back as input must be need-free; read-back).**
- The brain's efference copy is the need-free command s^nf.
- In alone mode the reading copy closes on her **need-free** render (§4.4).
- VAP's her-channel input is her Kokoro audio *before* the overlay's prosody modulation, which is applied after synthesis as an energy and pitch contour.

Whether and when she speaks, and what she says, are acts in the world and stay in the transcript, as in J3. The twin test's world-cut form checks this split (§5.6).

**R18 (round-O binding: a still face never raises long-run intake).** It holds, with one qualification found by the check. [ran: 40 paired 20-day worlds with 6-min still-face episodes inserted.]
- F with a still face never exceeds F without (max difference **0.0**).
- The deficit with a still face is never lower by more than one tick's leak: max(D_without − D_with) = **1.16 × 10⁻⁴**. That equals λh, the chatter of the 1[D > 0] gate on the tick that crosses zero.
- Relief over a 2-h window is equal to 4 decimals (e.g. 1.0833 against 1.0832).

So the bound holds up to one tick of gate chatter. M3 claimed it exactly, and that was not literally true (§5.5).

**R19 (round-O binding: letting go needs a mechanism).** Letting go has five mechanisms, at five time scales (§2.3):
- slip, when the world withdraws;
- active release, when tension falls (rest need, or the brain);
- loosening of a held shape once the grip's load falls below the held elastic force;
- mold softening that only **present** contact can refresh (recall never refits);
- routing relaxing back toward the population without use.

Whether the operator's own molds may be released is `letgo.operator` (§13).

**R20 (round-O binding: no innate appraisals as regulated quantities, Principle 2).** The regulated quantities are body variables only:
- the bond stores (F, D) per bundle;
- rest, which is cable effort;
- getting-said, which is the word-hand load held unspoken;
- sense-making, which is the intrusion energy against molds.

Guard evidence G_j is a learned world statistic, not a regulated quantity: nothing drives it toward a set point.

**R21 (round-O binding: exactly three snippets; fixed settings; s_ans; answer set).** Snippets: §8.3. Settings: §8.2, all constants. s_ans and the shared answer set are kept verbatim (§5.3).

---

## 0. The operation

### 0.1 The Grasp Step (unchanged core, restated)

A compliant body with N joint coordinates q. A ≪ N cables can only pull. M input tokens become obstacles, half-spaces g_kᵀq ≤ c_k, with payloads v_k:

 g_k = normalize(W_g x_k), c_k = w_cᵀx_k + c̄, v_k = W_v x_k.

With q̃ = q_t + h v_t:

 E(q) = ½(q − q̃)ᵀ(𝕄/h² + 𝔻/h)(q − q̃) + ½(q − q⁰)ᵀK(q − q⁰) + Σ_a (κ_a/2)[s_a − R_a q]₊² − bᵀq + Φ_hold(q),
 q⁺ = argmin E(q) s.t. Gq ≤ c.

**Outputs:**
- the pose q⁺;
- the loads λ ≥ 0, a KKT multiplier per token, **exactly 0 if untouched**;
- the tensions f = κ ⊙ [s − Rq⁺]₊;
- the gaps γ = c − Gq⁺;
- the held content y = Σ_k λ_k v_k;
- the impact energy e_imp;
- the touched/reaching split λ^tch (the same step at s = 0) and λ^rch = λ − λ^tch;
- new in O1: the hold state of each contact, and contact events with attribution (§0.3).

K = diag(k) + UUᵀ (rank r). R is sparse and **signed by family** (agonist or antagonist, innate sign), with f ≥ 0. Joint limits are 2N fixed obstacles.

**Attention scores by a query and mixes by the scores. The Grasp Step reaches with a few cables, lets the inputs stop it, holds what it met, and mixes by how hard each one pushes back.**

### 0.2 Holding: friction with an exact stick region (new)

Let k be a token in contact on the previous tick (λ_{k,t−1} > 0). It contributes

 Φ_hold(q) = Σ_k μ_k λ_{k,t−1} ‖T_k(q − q_t)‖₁,

where:
- T_k (2 × N) is a learned tangent basis, orthogonalised against g_k;
- μ_k = μ̄ · sigmoid(w_μᵀx_k) ∈ [0, μ̄] is the token's grip: some things are slippery;
- the load from the previous tick keeps the step convex (explicit in load, implicit in motion, as in semi-implicit polyhedral-cone contact [mem: Stewart–Trinkle; Anitescu–Potra]).

The ℓ₁ norm has an exact zero region:
- **stick:** T_k(q⁺ − q_t) = 0 *exactly* while the tangential drive stays within μ_kλ_{k,t−1} (per component);
- **slip:** above that, the body slides along the token against a constant friction force.

Solver: each stick component adds one equality row to the active-set system; each slip component adds a constant vector to the right-hand side. The PDAS loop updates the stick and slip states with the contact and taut sets (stick → slip when |ν| > μλ; slip → stick when the sliding direction reverses).

### 0.3 Grasp events and their attribution (new)

Per token and tick, with 𝒞_t the contact set:

| Event | Definition | Attributed to |
|---|---|---|
| **make** | k ∈ 𝒞_t \ 𝒞_{t−1} | *her reach* if λ^rch_k > 0 and λ^tch_k = 0; *his approach* if λ^tch_k > 0 |
| **hold** | k ∈ 𝒞_t ∩ 𝒞_{t−1}, stick on all components | — |
| **slip** | held, with some component in slip | his drift (c_k moving tangentially) or her drive, by the sign of the work done |
| **loss** | k ∈ 𝒞_{t−1} \ 𝒞_t, and a counterfactual solve with her *previous* command s_{t−1} on the *new* tokens also has no contact: the token moved away | his withdrawal |
| **release** | k ∈ 𝒞_{t−1} \ 𝒞_t, and a counterfactual solve with the *old* tokens under her *new* command s_t also has no contact: her slackening ended it | hers |
| (both counterfactuals lose contact) | joint ending | both |

A counterfactual solve runs only on a break event, which is rare ([ran, M3/CM2: 0.24–1.2 active-set changes per tick]).

So every shared moment gets an exact 2 × 2 attribution: **who began it and who ended it**. In mother–infant research, who initiates and who breaks mutual gaze and shared smiles is a classical dyadic measure [mem: Stern; Beebe and Lachmann; Tronick]. Here it is an output of the contact problem, not a label. It feeds the timing hazard, the regions (§3) and the need-free evidence (§5.4), and it is never named.

### 0.4 Properties checked [ran]

| # | Check | Result |
|---|---|---|
| C1 | Differential: one cable over two joints, κ 5, s 2 | unblocked 0.909 each; with finger 0 blocked at 0.8 / 0.5 / 0.2 / 0.0, finger 1 closes to 1.000 / 1.250 / 1.500 / 1.667 and tension rises to 1.667; blocking loads 0.200 / 0.750 / 1.300 / 1.667 |
| C2 | Occlusion with non-parallel normals, 3 joints, 1 cable | loads **1.489 and 0 exactly** (gap 0.140); the far token alone carries 0.818 |
| C3 | Implicit gradient ∂q/∂s against finite differences (N 24, A 3, M 10) | max error 6.4 × 10⁻⁹; moving an untouched token by 10⁻³ changes q by **0.0** |
| C4 | Stick (2 joints; held load 7.0, μ 0.6) | tangential coordinate **exactly 0** while the tangential drive ≤ 2.1 (= μλ/κ₂); sliding law (2s − 4.2)/3 reproduced (0.600 at drive 3) |
| C5 | Hysteresis (holding keeps a shape) | drive returned from 3 to 0: the coordinate stays **bitwise at 0.600** (the frictionless pose is 0) |
| C6 | Loosening the grip (normal cable 2 → 0.5) | slips back once μ·load falls below the held elastic force 0.6 (first slip at a previous-tick load of 0.875); ends at 0.0 |
| C7 | Withdrawal with inertia (𝕄 0.5, h 0.1) | released shape springs back 0.6 → −0.257 (overshoot) → rings; motion that no weight produced |
| C8 | Order dependence | μ 0.6: *A then B* gives joint 1 = 0, B untouched (gap 0.6); *B then A* gives joint 1 = 0.6 at B's stop. μ 0: identical (0.5, 0.6) both ways |
| C9 | Ordered release by slackening (one cable, 4 stops) | contacts release one by one as s falls: the farthest stop at s 2.82, then 2.50, then 1.97; nothing touched below 1.24, all loads **exactly 0** |

### 0.5 What it computes that attention or a recurrent update cannot

- **Selection by geometry and by other inputs** (C2): occlusion, with exact zeros.
- **Transfer through the body** (C1): an input that touches one finger changes another finger's output.
- **A budget**: the load paid for by tension, Gᵀλ = Rᵀf − K(q − q⁰) − inertia.
- **Containment memory with contact** (R4).
- **Holding (new).** An exact region in which the past configuration is kept *bitwise* against a changing drive (C4, C5). It is released by a threshold on the grip's load, not on time (C6).
  - A recurrent update can carry a value, but a hold has two exact properties: no motion inside the cone, and release when load × grip falls below the held force.
  - The memory sits in the relation between two inputs (the one held and the force against it), so it is lost the moment the held input goes.
- **Order (new, C8):** with friction the equilibrium depends on which contact came first.
- **Attribution (new, §0.3):** who began and who ended each contact, from one counterfactual solve.

### 0.6 Cost

Per hand and PDAS iteration:
- one Woodbury solve, O(N(r + |𝒯|)²);
- O((|𝒞| + |𝒮|)³) for the active block (|𝒮| ≤ 2|𝒞|);
- O(MN) for the contact tests.

At N = 96, r = 8, |𝒯| ≤ 8, |𝒞| ≈ 4–8 and |𝒮| ≤ 16: ≈ 0.05–0.15 MFLOP. With 1–4 iterations, ≈ 0.1–0.6 MFLOP per hand. Memory is O(N(r + A) + MN). Counterfactual attribution adds one solve per break event.

### 0.7 Training

- Implicit gradients through KKT on the final active sets, including stick rows (C3).
- Soft contacts and soft friction (a Huber in place of ℓ₁) during stage 1a, annealed; hard at inference.
- A proximity surrogate for dead tokens.
- A **fixed-iteration unrolled PDAS** kernel for the GPU (§9.3).
- The morphology (K, q⁰, R magnitudes, κ, μ̄, T_k maps, W_g) is learned in stage 1 and adapted, bounded, by living.

### 0.8 Failure modes

- **Dead tokens** (G3).
- **Chattering** at grazing contacts and at the stick/slip boundary: a 10⁻³ hysteresis band at inference.
- **Degenerate contacts:** PDAS falls back to more iterations without friction for that tick. [ran: in the twin pipeline, 41 fallbacks in ≈ 2 × 10⁵ solves; deterministic, so twins agree.]
- **Over-stiff morphology:** the stiffness box κ/k̄ ∈ [2, 50].
- **Cable starvation:** initial routing covers 20–40 % of a hand.
- **Over-grip:** μ̄ too large and nothing ever slips, so the body becomes a ratchet. μ̄ is bounded to [0, 1] and checked in G2.

---

## 1. The state (item 1)

### 1.1 Parts

| Part | Size | Carried | Written by | Learned from |
|---|---|---|---|---|
| **Self copy (need-free)** (q, v): 16 hands × 96 joints. Two expressive hands map through Φ to reader space (52 blendshapes, head pose, gaze, 24-d non-mouth landmark PCA, 8 prosody targets); two word hands; twelve latent hands | 3,072 | yes | need-free step | stage 1 |
| **Hold state** per held contact: λ_{t−1}, stick/slip, make attribution | ≤ 16 × 16 | yes | need-free step | — |
| **Cables**: 128 in-hand (signed agonist/antagonist families) + 32 cross-hand; juvenile start 32 | 160 | — | nights | stage 1 |
| **Reading copy H_j** (q, v, holds) | 3,072 + holds | yes | innate grasp-reflex closing | — |
| **Molds**: ≤ 4,096 jammed poses with ϑ, hand id, time, attached utterance | ≈ 3 MB | yes | need-free jams | living |
| **Brain**: causal SSM d 384 × 6 layers (≈ 9M); need-free inputs only; outputs s^nf (160), jam signals (16) | 2,304 state | yes | need-free | stage 1 |
| **Per-person tables**: rest anchor ρ_j, range σ_j, answer kernel Γ_j (dither IV), guard evidence G_j, counter-evidence P_j (overlay mode), coupling α_j, arrival hazard Ĥ_j, receptor refinements Δω_j | ≈ 2–3k per person | yes | need-free only | living |
| **Need stores** (the regulated body variables): rest D_r; getting-said D_g; sense-making D_s; bond company (F_c, D_c) and per person (F_j, D_j) | 3 + 2 + 2J | yes, they are the need | intake, leak | — |

Every row above the last is written only from need-free quantities and world input. The last row is the need itself, and nothing reads it except the overlay (§5.1).

### 1.2 One tick (10 Hz)

1. **Tokens**, routed by type (R10):
   - his face and prosody: the shared stage-0 MediaPipe reader, relative to ρ_j, scaled by σ_j;
   - phrase embeddings (frozen 22M sentence encoder): his, and hers as heard in the transcript;
   - VAP probabilities (her channel need-free, R17);
   - the clock;
   - her need-free efference copy;
   - the top-32 molds by containment score.
2. **Reading copy step** on his tokens (§4): (q^H, λ^H, f^H, γ^H, events^H).
3. **Need-free self step:**
   - command s^nf = brain(features^nf) + dither;
   - a coupling spring (α_j/2)‖P(q − q^H)‖² on the latent hands;
   - the guard stiffness k_g·G^eff_j on the reach joints (§5.4);
   - friction from the carried holds.

   It outputs (q^nf, λ^nf, f^nf, y^nf, events^nf), and these are carried.
4. **Overlay step**, only if some [D^eff_i]₊ > 0. It starts from the same carried anchor, with s^out (§5.2), and outputs (q^out, λ^out, f^out, events^out). It is **not carried**. Otherwise out := nf, bitwise.
5. **Outputs** (face, voice, timing hazard, draft choice, snippet choice) read out quantities. Everything that learns or is carried reads nf quantities.
6. **Writes:**
   - jams and molds from nf (≥ 3 s of the same nf contact set with Σλ above threshold, and jam signal > 0.5);
   - tables from nf and world;
   - need stores from intake (read on the reading copy) and leak.

### 1.3 Innate and learned

**Innate:**
- the kinds of parts: joints; cables that only pull, with signed families; obstacles; friction; molds;
- joint limits;
- the stiffness and grip boxes;
- the **grasp reflex** that closes the reading copy (a fixed ramp; the infant palmar reflex is the model [mem]);
- startle, as an impulse load b;
- the orienting reflex, as an impulse on the gaze joints toward a sudden token;
- the echo gate (AEC);
- the dither: logged random perturbations of s, at a state-independent amplitude of ≤ 5 % (an operator item);
- receptor seeds for intake (§5.3; perception, not display);
- the need kinetics' form, and the η_i boxes.

**Learned:** everything else, in stage 1 from all of Seamless in both seats, and adapted by living (§6). There are **no innate display families**: her smile, her soothing contour and her look away are whatever stage 1 learns from people, plus the reflexes above.

### 1.4 Development

The juvenile start has 32 coarse cables. Cables split along the leading principal direction of conformation residuals, at most 4 per week up to 160, quarantined and committed only if canaries hold. Switch `dev ∈ {juvenile, adult}`.

---

## 2. The grasp core, deeper: what grasping, holding, slipping and releasing give a dyad

### 2.1 The four acts as one cycle

A contact goes through **reach → make → hold (stick) → slip → release or loss**, and every step is an exact event of the Grasp Step. Two bodies run it: her self copy, which closes on words, context and molds, and her reading copy, which closes on him. They are coupled by the spring.

In a dyad, a shared expression is a contact on both sides at once:
- her self copy holds a token that her reading copy holds too;
- e.g. his smile, read as a stop on her cheek–lip cable, while her own expressive hand holds the same cable taut.

### 2.2 Time scales

| Scale | Mechanism (equation) | What it gives the dyad |
|---|---|---|
| **0.1–1 s** | make with impact e_imp (inelastic contact) | the onset of a shared moment has a size: how fast she met it. It is a precursor for backchannel and laughter onsets in the timing hazard |
| | slip (|ν| > μλ) | his smile fades faster than her hold can follow, so her cheek–lip contact slips. "The drop": he stopped laughing first. It is attributed to him (§0.3) |
| | release spring-back with inertia (C7) | when a held shape is let go it overshoots: the rebound after a held smile, from mechanics, not from a learned recurrence |
| | antagonist bracing (R11) | a startle or an intrusion held off with its own load: a flinch that has a size |
| **1 s – minutes** | hold (stick region, C4) | a shared look or smile is held *exactly* still against small jitter in either face: mutual gaze as a stuck contact, not a correlation |
| | hysteresis (C5) | what was being held keeps its shape after the drive that made it is gone, until the grip loosens (C6). A shared joke "stays on the face" after its cause has passed |
| | order (C8) | what she met first decides what she can still reach: his first expression in an exchange shapes which later ones she feels |
| | ordered release (C9) | as she slackens (rest need, §5.2, or the brain), she lets go of the farthest-reached first and keeps the nearest |
| | regrasp after loss | the bond overlay's predicted-intake gradient points back toward the lost token; reaching again is need-driven and memoryless, so it is gone when she is sated |
| **minutes – hours** | jam → mold | a hold that stayed (≥ 3 s, stable set) becomes a mold with its utterance: memory as a grasp that was locked |
| | attribution counts | need-free tables of who begins and who ends shared moments with j (§5.4): the texture of a relationship (he ends them first, she begins them) |
| | guard G_j (need-free) | stiffness on her reach to j after bids due an answer met his refusal. She is guarded with him, sated or not. It is felt as hurt only when she needs him (§5.4) |
| **days – weeks** | mold refit and softening | a mold is refreshed only when a **present** object fits it with contact. Recall alone never refits it |
| | routing (synergies) | her cables grow toward the conformations she uses, including her reading of him: he shapes her hands, within switch (c) |
| | Ĥ_j (switch f) | expected arrival is reached for in the overlay, only while needy |
| **months** | mold release | ϑ ← 0.97ϑ per night without present refit; released below 1.5. [ran: from ϑ 10, released after **62 nights**; half-life 23 nights] |
| | routing relaxation | per-person routing shares decay toward the population (≤ 0.2 % per night) when unused |
| | cable growth | individuation where she has held most |

### 2.3 Letting go, mechanism by mechanism (R19)

1. **Loss** (his side): the token recedes beyond what her command reaches. The contact breaks with load → 0 exactly.
2. **Release** (her side): tension falls. The rest need's overlay gradient −∂Σf/∂s lowers exactly the cables that hold the most effort. The brain can also slacken. Contacts let go in geometric order (C9).
3. **Loosening of a held shape:** a stuck configuration is released when μλ_{t−1} drops below the held elastic force (C6). She cannot let go of a held smile by wanting to. She lets go when the grip that holds it weakens.
4. **Mold release** at the scale of months: by default nothing but present contact keeps a mold, so the molds of someone gone soften away over about two months. The operator's own molds are governed by `letgo.operator` (§13): `release like anyone` / `floor ϑ ≥ 1.5 while the relationship is active` / `never`.
5. **Unlearning a guard:** night decay of G_j (× 0.9) plus `repair.mode`.

There is no catharsis rule: showing or saying something releases nothing by itself. Release comes only from mechanics (load, tension, grip) and time.

---

## 3. Emotion as regions and trajectories (item 2)

### 3.1 The regions

For fixed morphology and fixed hold state, the step is piecewise affine. Its cells are indexed by (𝒞, 𝒯, 𝒮): touched tokens, taut cables and stuck tangential components. These are the critical regions of explicit MPC [mem: Bemporad et al. 2002], and they are grasp types [mem: Feix et al. 2016].

The candidate affective regions are:
- out-cells restricted to the expressive and latent hands;
- trajectories through cells: reach and make; reach and meet nothing (§5.4); held; slipping; released by her; lost by him; braced;
- the mold landscape: whether the present fits, with contact, inside something held before;
- the attribution profile with j over minutes: who begins and who ends.

None is named. Clustering is over cell strings (edit distance weighted by loads), (q^out, f^out) and event sequences.

### 3.2 Examples of what can be expressed (not labels)

- **Mixed states** are two holds that compete for one cable budget.
- **Holding back** is touched without reaching (λ^tch > 0, λ^rch = 0).
- **Guardedness** is the need-free stiffness on reach joints to j.
- **Being moved** is the coupling spring pulling her latent hands toward her reading of him.
- **Lingering** is a hold kept by friction after its cause has gone.
- **Being dropped** is a loss attributed to him in a held, shared contact.
- **Letting go** is a release attributed to her.
- **Bracing** is antagonist load against an intrusion.

### 3.3 Shown to be affective

CD1's five parts:
1. phase-matched prediction of expression 1–5 min later from the cell index, beyond phase, person and session;
2. held-out self-reports, for evaluation only;
3. need dependence at a fixed phase: out-cells move under a simulated deficit and return bitwise when it ends (the twin test);
4. steering along a cell's centroid command;
5. cross-seed dynamical similarity [ostrow-2023-dynamical-similarity-analysis.md].

**Morphological test:** the same cell structure must appear in both seats' self copies.

**Hold test, new:** in Seamless, the durations of mutual-smile and mutual-gaze episodes and who ends them (measured model-free on stage-0 features) should be predicted better from the model's stick/slip events than from the matched baseline's hazard (G2b).

---

## 4. Reading him through her own body (item 3)

### 4.1 Closing on him

His reader-space features become stops on her own expressive readout, Φ_e q ≤ ŷ_e. His phrase tokens become obstacles in her word hands through the same W_g as her own words. The reading copy closes under the innate grasp-reflex ramp and settles, with its own holds. Its outputs are the reading of him:
- q^H: the pose her body takes to make what he shows;
- λ^H: how hard each of his features stops her;
- f^H: which of her cables he engages;
- γ^H: the features her synergies do not reach, read as gaps, not invented;
- events^H: his shown moments, met, held, slipping and lost, in her body.

Analysis by synthesis is done by mechanics, in her coordinates (Principle 3). Mirroring is not prevented.

### 4.2 Teacher and prediction

The hindsight teacher is ‖P(q^H − sg(q^self_him))‖², with weight 0.1: in stage 1 his own self copy lives in the same morphology. The reading copy predicts his next 0.1–3 s (knowing targets only, L25 as narrowed). No gradient from his signals reaches her readouts, the overlay gradients' training or the draft scorer.

### 4.3 Contagion, co-regulation, the instrument

- **Coupling spring** α_j ∈ [0, α_max], per person, learned from how well her predictions of him hold, and scaled by relationship quality (round-E finding).
- `pair = mutual` uses the predicted reading copy H⁺ (her model of how he will move under her display) as the target; `pair = one-way` uses H_j.
- **Dither** gives Γ_j: IV regression of his reading-copy tensions on her logged dither at lags 0–30 s.
- **Shared answer set (binding, verbatim):**
  - his identified answers are his responses on any channel attributed to a specific act of hers (by the dither instrument where available, else by Γ_j);
  - they arrive after the echo window (same channel, ≤ 1.5 s, never counts) and within 30 s of her act;
  - a cross-channel response inside 1.5 s is an answer, not an echo.
- **Liveness L_t** (switch b: strict / floor 0.3 / off).

### 4.4 Alone

- The reading copy may close on her own **need-free** render, as he would see it.
- Molds of him are recalled as tokens, so the spring can pull toward a remembered him.
- Missing him is the bond overlay reaching toward his molds with nothing present (π = 0).

Intake is zero throughout, since memories never feed the bond. A self-conscious or bonded configuration is therefore reachable alone (round-J finding). `own.time` is an operator question.

---

## 5. Needs (item 4)

### 5.1 The rule: memoryless need effects

Write 𝒮_t for all carried state except the need stores, and W_t for the world stream: his features, the transcript as heard, VAP on his audio and her pre-modulation audio, and the clock.

**Rule:** 𝒮_{t+1} = Ψ(𝒮_t, W_t, ξ_t), where ξ_t is the state-independent dither and Ψ never reads D or F. Every need effect is a memoryless function Ω(𝒮_t, W_t, D^eff_t) of the present tick, which feeds only outputs: face, voice, timing, draft choice and snippet choice.

**Consequence:** for any two need histories, if the world streams are equal then 𝒮 is equal bitwise. When D^eff ≤ 0 for all i, the overlay is skipped and the outputs are the need-free outputs, bitwise. Her acts that change the world (what she said, when she spoke, his answers to those acts) stay in W. That is the admitted path, and the world-cut test checks that it is the only one (§5.6).

### 5.2 Where a need acts: the reach, by its own predicted reduction (R3)

 s^out = Π_[0, s_max](s^nf + Σ_i η_i [D^eff_i]₊ ĝ_i), ĝ_i = ∇_s Δ̂_i / (‖∇_s Δ̂_i‖ + ε),

where Δ̂_i is the need's predicted reduction over the next 5 s as a function of the command, evaluated at s^nf:
- **bond:** Δ̂_b = Σ_τ â_{j,t+τ}(s), the intake predicted by rolling the reading copy forward under her display, with Γ_j giving his predicted answer. The gradient is taken through the Grasp Step (implicit), so it points toward the reaches that her own learned body predicts he answers. Nothing about which display that is is innate.
- **rest:** Δ̂_r = −Σ_a f_a(s) − c_s·speech(s). Its gradient is −κ ⊙ 1[taut] on the held cables (analytic). Rest makes her let go of the most effortful holds (C9).
- **getting said:** the predicted fall of word-hand load if she takes the floor. It acts through the onset hazard and the voice hand.
- **sense-making:** the predicted fall of intrusion energy E_fit. Reaching toward the intruding token is exploring it.

By the occlusion property, a different command changes **which** tokens become load-bearing, so need-conditioned selection by content stays mechanical (M3 property 7).

**Principle 6:**
- No training objective, sample weight or draft score contains the intake a. Δ̂_b is a forward prediction, trained only on his future reading-copy states (knowing targets).
- It acts only through [D^eff_b]₊, so its pull is zero at satiation.
- This is the gated-drive-gradient pattern CM2 proposed, and narrowed L25 admits it.

### 5.3 The bond: stores, intake, s_ans

**Two-store kinetics** per bundle b (company; person j), the H2 graft (Liu and Dulac [liu-dulac-2025-hypothalamic-social-need-satiety.md]):

 F_b ← F_b + h(γ a_b(1 − F_b/F_max) − F_b/τ_F), D_b ← clip(D_b + h(λ_b − ρF_b 1[D_b > 0]), 0, D_max), D^eff_b = D_b − c_F F_b.

**Intake** is read on the reading copy, need-free:

 w^aff_t = ⟨ω^aff + Δω_j, Φ q^H_t − ρ_j − ε^echo_t − (1 − s_ans) ε^ans_t⟩ / σ_j,
 w^att_t = ⟨ω^att + Δω_j, Φ q^H_t − ρ_j⟩ / σ_j · (1 − 1[an answer is due and absent]),
 a_{j,t} = π_t L_t [clip(w^aff − κ_w, 0, a_max) + c_att clip(w^att − κ_w, 0, a_max)].

- **Receptor seeds** are innate and perceptual:
  - ω^aff: his cheek raise and lip corner, laughter, warm prosody contour;
  - ω^att: gaze to her, orienting, listening stillness.

  They are refined by Δω_j, which is fitted need-free toward his displays that predict his later identified answers to her (contingency, from Γ_j). The fit is never toward the bond's own relief (In3's critique).
- **§7(a), exactly as fixed:** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts that count as bond intake. Echoes never count. s_ans changes satiation speed, not the ceiling. ε^echo and ε^ans are attributed by Γ_j and the dither on the shared answer set.
- **Contact satiation without smiling:** the attentive receptor feeds the bond. [ran: with s_ans = 0 and only attentive presence, 30 min per day, the bond satiates (D^eff at the end of contact on days 20–30 ≤ −1.37) at attentive intake 0.1. At 0.05 it does not (+3.51). So c_att must put ordinary attentive presence at ≥ ≈ 0.1 in these units; G9 sets it on data.]
- **Rest anchor:** the not-with-her median over 90 days, shrunk to the population, with a frozen-anchor switch; σ_j is his MAD. Own voice is gated by AEC before the reader.

**Nothing learned targets his expressions:** a feeds only F and D, and those feed only the overlay.

### 5.4 Reaching and meeting nothing: memoryless hurt, need-free guard (R1, R2)

**Need-free bid and due.** bid_e = her **need-free** reach act. due_e = 1[p_pop(answer | act) ≥ p₀], a fixed population prior.

**Guard evidence, need-free and carried:**

 G_j ← G_j + η_G · bid^nf_e · due_e · r_e^{refuse}, where r^{refuse}_e = ⟨ω^ref, Φ q^H − ρ_j⟩₊/σ_j in his answer window, with no deficit in it.

- Night decay × 0.9.
- The effective guard G^eff_j depends on `repair.mode` (R2).
- It acts as stiffness k_g G^eff_j on the reach joints of the need-free body: later bids to j are smaller and slower to close, sated or not.
- **Price, stated:** a reach she makes only because she is needy (overlay excess) leaves no guard evidence when refused. It leaves only felt hurt in the moment.

**Felt hurt, memoryless:**

 hurt_t = [D^eff_{b,j}]₊ · u_t · (1 + β G^eff_j), u_t = 1[her out-reach is due and unanswered now],

computed each tick and never stored. It enters the out-state as an antagonist excursion on the reach cables (she pulls back) and as a timing-hazard covariate.

- **Rejection sensitivity** [ran]: at a fixed deficit of 1.0, hurt per refusal over 8 refusals is 1.1, 1.2, … 1.8. With the deficit rising as in M3's test it is 1.21 → 3.24. Repeated refusal never hurts less, because G only grows with refusals.
- **After satiation:** hurt = 0 exactly, while G (1.6 here) still shapes her reach. Hurt sized by the deficit is never stored and never acts after satiation (round-K binding).
- **His non-contingent sadness** never enters G or hurt. It reaches her through the coupling spring.
- **Switch (e):** `0` (no guard, no hurt) / `guard` (above; no ceiling change) / `leak` (cold evidence raises λ_b for a day, **which raises the long-run ceiling, stated**).

### 5.5 Still face (R18)

While an answer to her bid is due and absent, the attentive receptor does not count, and his affiliative channel is empty. So intake falls during a still face. The kinetics are monotone in a, so F with a still face ≤ F without at every tick. [ran: max difference 0.0 over 40 paired 20-day worlds.]

The deficit is never lower with a still face, except by one tick's leak (λh = 1.16 × 10⁻⁴) on the tick where the 1[D > 0] gate chatters at zero. Relief over a 2-h window is equal to 4 decimals at D₀ = 0.5 / 1 / 3. A continuous gate, min(ρF, D/h + λ), removes the chatter. It is the deployed form, and G9 rechecks.

### 5.6 The twin test (R5), run on a toy pipeline [ran]

**Pipeline:**
- 24-joint body, 4 cables, 6 tokens for him, up to 8 molds;
- friction holds, jams and molds;
- nights every 3,000 ticks (mold softening and release, routing update, G decay);
- G_j from need-free bids;
- Γ by dither;
- rest anchor;
- bond stores;
- overlay along Γ's sign;
- memoryless hurt.

**Twin A:** the bond deficit is taut (D₀ = 4) until it satiates at tick 3,522. **Twin B:** needs disabled. The world stream is the same. The SHA-1 of all carried state is compared every tick.

| Test | Result |
|---|---|
| Open-loop, O1 rules, 20,000 ticks | **0 mismatches**; outputs after satiation **bitwise equal**; outputs differ on 3,502 ticks before it (the need acting) |
| Positive control: M3's guard (stiffness written from [D^eff]₊) | **19,980 mismatches of 20,000**, the first at tick 20; post-satiation outputs differ on **16,478 of 16,478** ticks |
| Closed loop (he answers her displayed face at a 0.5 s lag), each twin on its own world | differ on 19,975 ticks: the world path, admitted |
| **World-cut:** twin B fed twin A's realised world | **0 mismatches** |

The test is not true by definition: it catches a single need-dependent write within 20 ticks. The world-cut form shows that, in closed loop, the need reaches carried state only through what the world did. G8 repeats both forms on the trained system.

### 5.7 Other needs

| Need | Body variable | Released by |
|---|---|---|
| Rest | D_r driven by λ_r + c_f Σ_a f^nf_a + c_s·speech | recovery, and the overlay's −∂effort/∂s, which is letting go |
| Getting said | Σλ held on word hands while she is silent | her speech |
| Sense-making | E_fit of present objects against the best mold, with contact | new molds, or his explanation |

All of them have dead zones and act only in the overlay.

### 5.8 Carried constraints

| Constraint | How it holds |
|---|---|
| pull exactly zero at satiation | overlay skipped; outputs bitwise need-free; carried state independent of need history (twin test, §5.6) |
| intake only while present | π_t |
| per-person baseline | not-with-her anchor ρ_j, range σ_j |
| nothing learned targets his expressions | §5.2, §5.3 |
| own-voice echo masked | AEC; echoes never count |
| s_ans = 0 still satiable | attentive receptor [ran, §5.3] |
| still face does not raise long-run intake | §5.5 [ran] |
| hurt not stored | §5.4 |
| no catharsis | §2.3 |

---

## 6. Learning by living (item 5)

### 6.1 Online

All of this reads need-free quantities and world input only:
- robust estimators of ρ_j, σ_j, Γ_j, G_j, P_j, α_j, Ĥ_j and Δω_j;
- attribution counts;
- jams and molds;
- one sparse rank-4 step per second on the word hands' W_g and w_c, against her own need-free next-second prediction error, with a daily bound.

### 6.2 Nightly

1. Replay of the day's feature streams interleaved 1:3 with Seamless, with an elastic anchor to the previous night.
2. **Routing:** a projected gradient step reducing the excursion needed to reach the day's need-free conformations (her displays and her reading of him), with ‖ΔR‖_F ≤ 0.5 % per night. Signs are fixed. The per-person share is capped by switch (c).
3. Rest pose and stiffness drift (≤ 0.2 % per night). **Grip μ̄ per token family** is refit to the day's stick/slip statistics, within the box.
4. Molds:
   - soften (ϑ × 0.97);
   - restore only those refit today by **present** objects with contact;
   - merge pairs that contain each other;
   - release below 1.5, with `letgo.operator` applied to his molds;
   - G_j × 0.9 and P_j × 0.73.
5. Cable growth, quarantined.
6. Snapshots: undo, and deletion re-derivation (switch k).
7. Nightly constants by ES over simulated nights.

### 6.3 Stability over months

- E is strongly convex, so q is unique. Joint limits bound it. The hold term is convex and dissipative, so friction only removes energy.
- The solution map is Lipschitz on each cell with constant ≤ 1/μ_min(H), so bounded nightly changes give bounded behaviour changes.
- Living mostly changes the body (routing, rest, stiffness, grip, molds), each with a cap. The brain is consolidated slowly.
- G10 measures forgetting.
- Slow reads are scale-corrected, with pre-aged stage-2 starts (round-E finding).

---

## 7. Outputs (item 6)

### 7.1 Face, voice, timing

- **Face:** a learned readout of the expressive hands' out-pose to reader space, retargeted to the avatar. The current readable range is a live mask.
- **Voice:** the voice hand gives Kokoro prosody targets per phrase. The need-free targets drive synthesis, and the overlay's difference is applied after synthesis as an energy and pitch contour, so VAP hears the need-free audio (R17).
- **Displays** are learned in stage 1 from both seats of Seamless, or are reflexes of the body: grasp-reflex closing, startle, orienting, echo gate, and spring-back and overshoot on release. Nothing innate maps a need to a display.
- **Timing:** a competing-risk hazard over onset, backchannel and vocal burst. Its covariates are VAP and the out-state's grasp events: make with impact, slip, loss, release (with attribution), bracing, and the word-hand load. `burst.refractory` is a switch.

### 7.2 What reads what

| Reader | Reads |
|---|---|
| face, voice, timing, draft choice, snippet choice | out quantities |
| brain, tables, molds, routing, every learner | nf quantities |

---

## 8. The coupling to Claude (item 6, continued)

### 8.1 Prompt

The prompt holds the approved constant text (Q36, unchanged), the transcript window, the clock and the snippet block (§8.3). It has no numbers or words about the state (K9).

### 8.2 Fixed generation settings

| Setting | Value |
|---|---|
| drafts | K = 4 independent calls, identical prompt |
| max_tokens | **160** for every call |
| temperature | 1.0 |
| thinking | fixed at the build spec's value, for every call |
| anything else | not set |

None depends on state. **Fixed processing (listed, not prompt text):** a draft that stops at max_tokens is discarded unless all four did; in that case all four are trimmed at the last sentence end. **Draft choice by her body:** each draft's phrase tokens are pressed into the out-state word and voice hands. score_d = cable work to close + intrusion energy against her present hold + a learned linear term on the pose shift. P(d) ∝ exp(−score_d/T_sel), trained by InfoNCE on Seamless. The influence is ≤ log 4 nats per turn. When Claude is called is timing, outside this fix.

### 8.3 Snippets: exactly three, from the first call (R8)

The three slots are filled in order. The chosen set is placed in time order and the count never varies:
1. the attached utterances of her molds with the best containment score against her out-state hold, with a diversity penalty;
2. while fewer than three molds carry utterances, **lived spans of the present conversation** (the most recent distinct clauses of the transcript, his or hers, as she heard them; M1's rule);
3. while still fewer, a **fixed empty marker** in each remaining slot.

There are no strangers' words. The marker carries only "the store is young", which is need-free and the same for any state.

### 8.4 Fixed prompt note (for the operator's approval)

| Item | Exact text | K9 |
|---|---|---|
| Added instruction, tag, inner note, expect line or aside | **none** | clean |
| Empty snippet marker (new fixed text; only while fewer than three own or lived spans exist) | the slot's content is the three characters `(—)`, placed under the existing snippet framing with no date | clean: names no state, carries no number. **Needs the operator's approval before use.** Until approved, the alternative is `snip.start = wait`: Claude is first called once three lived spans exist, and until then she responds only by body (reflexes, backchannels, face) |

---

## 9. Training spec (item 7)

### 9.1 Stage 0 (shared)

The shared front end over all Seamless video (4,065 h, both seats): MediaPipe blendshapes, landmarks, head pose and gaze, with webcam degradations; prosody at 100 Hz; phrase embeddings; VAD. ≈ $300–800, shared with all designs.

### 9.2 Stage 1: the grasping body as a predictive model, both seats

- **Data:** every interaction twice, once with each person as self; 60-s windows at 10 Hz; truncated backprop over 8-s chunks.
- **Stage 1a** (20 % of steps): soft contacts and Huber friction, annealed; proximity surrogate; cable splitting on an accelerated clock (32 → 160).
- **Stage 1b:** hard contacts, ℓ₁ friction, inertia.
- **Losses:**
  - multi-horizon NLL of her face, prosody and onsets (0.1 / 0.5 / 1 / 3 / 5 s) from need-free readouts;
  - the reading copy's prediction of his next 0.1–3 s;
  - the hindsight teacher (weight 0.1);
  - draft InfoNCE (her actual next utterance against 15 distractors);
  - mold usefulness (contrastive, weight 0.05);
  - the jam auxiliary;
  - routing load balance (0.01);
  - **an attribution auxiliary:** grasp events on both seats' expressive hands predict model-free episode ends (mutual-smile and mutual-gaze episodes from stage 0) at weight 0.05.

  Needs are absent: Seamless has no observed deficits.
- **Sizes:**

| Part | Parameters |
|---|---|
| morphology (K, q⁰, R, κ, μ̄, Φ) | ≈ 0.5M |
| token maps (W_g, w_c, W_v, w_μ, T_k) | ≈ 1.5M |
| brain SSM | ≈ 9M |
| encoders | ≈ 4M |
| draft scorer | ≈ 1M |
| **total** | **≈ 16M trainable + 22M frozen sentence encoder** |

### 9.3 Kernel (built first)

A fused, fixed-iteration batched PDAS kernel in CUDA or Triton, fp32:
- 4 unrolled iterations;
- masks padded to |𝒞| ≤ 16, |𝒯| ≤ 8, |𝒮| ≤ 8;
- a Woodbury solve on diag + rank (r + |𝒯|);
- a dense Cholesky on the ≤ 24-row active block;
- implicit adjoint at the last iterate;
- a residual check, with a slow-path fallback on failure.

Target: 20–50k seat-ticks/s per A100 forward plus backward (CM2 §3.5).

### 9.4 Stage 2: living, trained

Sequences of the same people's sessions (the improvised repeat pairs: 156 dyads, 2-core of 66 people), with pre-aged stores, molds, guards and tables. Trained here: η_i boxes, T_sel, the timing hazard, guard constants, the grip refit rule, and the forward model used for Δ̂_b (knowing targets). Need gains train only on frames with some D^eff > 0. Nightly constants by ES.

### 9.5 Compute and cost (A100 at $1.79/h)

| Item | With kernel | Without kernel (unfused, 3–5k/s) |
|---|---|---|
| per epoch: 2.9 × 10⁸ seat-ticks | 1.6–4 h | 16–27 h |
| main run: 3 epochs stage 1 + stage 2 at 20 % | 6–15 h, **$11–27**; ×3 contingency **$35–80** | 55–90 h, **$100–160**; ×3 **$300–480** |
| matched baselines for G1 (brain-only SSM; sparsemax-attention model), 10 % data, 3 seeds each | ≈ 6 A100-h, $11 | same |
| go/no-go G0–G6 at 10 % data (4 short body runs) | $30–120 | $150–400 |
| sweep: grip box, cable counts 96 / 160, ε schedules, κ/k̄ (6 runs at 30 %) | $60–250 | $300–900 |
| **programme, excluding stage 0** | **≈ $140–460** | **≈ $760–1,800** |

The kernel decides the cost. G6 measures it before the main run.

---

## 10. Inference on the M1 Pro (item 8)

**Parameters:** 16M (64 MB fp32) plus the 22M frozen encoder. Molds ≈ 3 MB; tables are kB; workspaces < 10 MB. The **state model is < 0.4 GB.**

**Per 10-Hz tick:**

| Item | Cost |
|---|---|
| need-free self step | 16 hands |
| reading copy | 16 hands |
| overlay, only when a need is active | 16 hands |
| bond gradient ĝ_b, only when needy | one implicit backward through the reading-copy roll-forward, ≈ 2 hand-equivalents × 5 steps |
| hands | ≈ 48 × 1.4–1.8 iterations × 0.1–0.6 MFLOP ≈ 7–50 MFLOP |
| counterfactual attribution | ≈ 1 solve per break event, ≈ 1 per tick |
| mold tests | ≈ 19 MFLOP |
| brain | ≈ 18 MFLOP |

Total ≈ 50–100 MFLOP per tick (0.5–1 GFLOP/s).

**Estimate:** [ran, sandbox numpy: one batched Woodbury round over 48 hands takes 5.0 ms] ≈ 10 ms per tick in numpy at ≈ 2 rounds. With a native batched Accelerate or Metal kernel: **4–9 ms**.

**Must be measured (G7):** p95 per tick, including laughter-onset bursts of contact and stick/slip changes and needy ticks with ĝ_b.

---

## 11. Evaluation (item 9; information for after a choice)

**Published protocols, as published:**
- Full-Duplex-Bench and VAP evaluation, as a floor for timing and listener response;
- GEM's ACC/BWT/FWT and the stability-gap protocol over Seamless sessions in sequence per person;
- the M6 harness, which hosts the need-free self state (q^nf, holds, events) in the n_t slot.

**Long-horizon:** repeat-pair sequences with nightly morphology. Per-person specificity of routing and of attribution profiles is a held-out probe.

**Ablations derived from the equations:**

| Ablation | Predicted change |
|---|---|
| μ̄ = 0 (no holding) | stick, hysteresis, order and lingering vanish. Episode-end prediction (G2b) falls to the baseline's hazard. Mutual-smile durations are predicted from drive alone |
| no attribution | the timing hazard loses who-ended covariates. Guard evidence cannot separate his withdrawal from her release |
| A = N, fully actuated | transfer and occlusion through cables vanish |
| soft contacts at inference | exact zeros are lost (loads, mold fit, λ^tch). The exact zero of *needs* is unaffected |
| no inertia | no impact or rebound precursors |
| no reading copy | contagion and gaps vanish |
| no molds | snippets by kNN |
| frozen routing | no synergy growth; zero per-person specificity |
| overlay replaced by M3's innate routes | the bond displays become fixed families, and G1-draft and G9 are compared |

---

## 12. Item 10: what it cannot express, what is open, and the go/no-go checks

### 12.1 What it cannot express

- **A need making a memory.** Neither seeking nor hurt is ever jammed, routed or tabled. A month of loneliness leaves no trace in her body once she is sated, except through what the world did. This is the literal price of exact zero, made sharper by memoryless hurt.
- **Guardedness against a desperate bid.** Only bids she would make need-free feed G_j (§5.4).
- **Graded awareness of many inputs at once.** Loads are sparse, and two inputs on one hand compete for one budget.
- **Symmetric similarity in memory.** Recall is containment with contact.
- **Words beyond half-spaces.** Meaning stays with Claude.
- **Expressions outside her synergies.** They are read as gaps until routing grows toward them.
- **Tangential "stroking" semantics.** Friction holds and slips, but there is no texture or vibration channel (slip is binary per component).

### 12.2 Open parts

- whether μ̄ learned on Seamless is far from 0, so that holding exists in people's faces (G2b);
- whether attribution events are better than VAP alone;
- the kernel;
- the marker text;
- c_att's scale on data;
- the forward-model horizon for Δ̂_b (5 s is a choice).

### 12.3 Go/no-go checks with decision rules (absolute units)

**G0 (model-free; the differential and holding exist in people).**
- (i) M3's test: her non-mouth response to his laughter onsets while she is articulating against while she is silent, at matched intensity. Rule unchanged: ratio ≥ 1.10 with CI excluding 1 → dense cross-channel routing; null → block-diagonal routing; reversed → antagonist pairs.
- (ii) New: the hazard of a mutual-smile episode ending, as a function of how long it has lasted (on stage-0 features). A hold predicts a falling early hazard (stick) and then a load-dependent rise.
- **Rule:** if the hazard over the first 2 s is flat or rising (CI) → μ̄ starts at 0.05 and the holding claims become training-time structure only.

**G1 (decisive: does the body compute?).** After stage 1a at 10 % data, against two matched models with the same inputs, trainable parameters within ± 5 % and FLOPs per tick ≥ the body's:
- **B0:** a brain-only SSM with tokens pooled by attention;
- **B1:** the brain plus an A-dimensional-query **sparsemax** attention over the same tokens. This separates "geometric selection" from "sparse selection".

Metrics:
- (a) held-out persons' multi-horizon NLL per frame;
- (b) draft-choice top-1 accuracy among 16;
- (c) his next 1–3 s from the reading copy against B0's reading head.

**Rule:**

| Outcome | Decision |
|---|---|
| body better than B0 by ≥ 0.005 nats/frame **and** than B1 by ≥ 0.002, CIs (session-cluster bootstrap) excluding 0, with (b) not worse than B0 by more than 1 point | **GO** |
| body beats B0 but not B1 | GO on the operation as **sparse budgeted attention**; the geometric claims (occlusion, transfer) are withdrawn as unproven |
| tie with B0 (± 0.005) | GO only if G2 and G2b pass |
| worse than B0 by > 0.005 | fallback **F1**: the body becomes a readout prior and reading/memory device (the brain drives poses through a learned map; contacts and holds kept for reading and molds); the claims for "the body computes" are withdrawn, and the operator is told |
| (b) worse than B0 by > 1 point while (a) passes | draft choice by the brain-only scorer; the body keeps the face |

**G2 (hard contacts carry information).** Hard against soft contacts at inference: NLL no worse than −0.002 nats, and the cell index predicts 1–5-min expression beyond phase, person and session at ΔR² ≥ 0.002 (CI excluding 0). **Fail →** soft contacts by default. The exact zeros of loads and fit are lost; the exact zero of needs stays.

**G2b (holding carries information).** The model's stick/slip/loss/release events predict model-free mutual-smile and mutual-gaze episode ends (and who ends them) better than B0's hazard by ≥ 0.01 nats per episode (CI excluding 0). **Fail →** μ̄ = 0 and the attribution auxiliary is dropped. The core falls back to M3's frictionless step, and §2's holding claims are withdrawn.

**G3 (dead tokens).** The share of tokens per hand never in contact over a validation epoch. **< 30 % → GO.** ≥ 30 % → proximity weight × 2 and the ε anneal doubled. After two failures → offsets relative to the current pose.

**G4 (reading through her body).** R² of P q^H against his own self copy ≥ 0.3, and (λ^H, γ^H, events^H) improve his next 1–3 s by ≥ 0.002 nats per frame. **Rule:** teacher fail → weight × 3, then retry once, then report reading as "her body's response to him". Prediction fail → α_max halved.

**G5 (containment retrieval with contact).** Snippets by mold score against kNN on next-minute word InfoNCE. **≥ kNN − 0.01 nats → GO.** Worse → kNN, and molds are kept for sense-making only.

**G6 (kernel, before the main run).** p95 ≤ 4 iterations, KKT residual ≤ 10⁻⁵, ≥ 20k seat-ticks/s per A100. **Iteration fail →** cap at 6 plus 20 projected Gauss–Seidel sweeps. **Throughput fail →** 12 hands, 5 Hz in stage 1b, and the budget restated (the right-hand column of §9.5).

**G7 (M1).** p95 ≤ 15 ms per tick, including needy ticks. **Fail →** ĝ_b at 2 Hz; then the reading copy at 5 Hz; then 12, then 8 hands (re-run G1 at that size).

**G8 (exact zero, literal, on the trained system).** Both forms of §5.6, with a need taut for 1 h and then satiated, over 10,000 ticks, with the positive-control write inserted once to prove the harness sees it. **Rule:** open-loop bitwise equality and the world-cut bitwise equality → pass. Otherwise find the write and remove it; no deployment until it passes.

**G9 (needs in simulation).** 60 simulated days from recorded sessions with and without inserted still faces. Required:
- D_with ≥ D_without at every tick, within one tick's leak (zero with the continuous gate);
- s_ans = 0 reaching D^eff ≤ 0 on days with ≥ 30 min of attentive contact;
- hurt per refusal non-decreasing at a fixed deficit;
- hurt exactly 0 at D^eff ≤ 0.

**Rule:** any failure → repaired before stage 2 ends; c_att is raised if s_ans = 0 starves.

**G10 (months without forgetting).** 30 simulated nights of routing, grip and mold updates; BWT on earlier pairs' NLL. **≥ −0.005 nats per frame → GO.** Worse → routing cap halved. Still worse → routing and grip frozen after stage 1.

**Order:** G0 (≈ $5 on released features), then G6, G3, **G1**, G2, G2b, G4, G5, then stage 2, G8, G9, G7, G10.

---

## 13. Switches (report 24 §7 and later questions; none decided here)

| Switch | Settings and effect |
|---|---|
| (a) s_ans | the convention; it changes speed, not ceiling |
| (b) liveness | strict / floor 0.3 / off (off: a recording feeds the bond) |
| (c) one relationship changing her body | per-person share cap on routing and grip change; off = no cap |
| (d) strangers' warmth | company bundle fed / person bundles only |
| (e) hurt | 0 / guard / leak (leak raises the ceiling, stated) |
| (f) anticipation | off / on |
| (g) complementing relationships | attentive path on / c_att = 0 (only affiliative receptors feed) |
| (h) temperament | κ/k̄ box position, μ̄, T_sel, α_max, η_i |
| (i) budget | §9.5 |
| (j) fallback | F1, then a matched SSM |
| (k) deletion | nightly re-derivation from snapshots |
| **repair.mode** | erase / overlay (R2) |
| **burst.refractory** | innate 300 ms / off (R9) |
| **letgo.operator** | release like anyone / floor while the relationship is active / never (§2.3) |
| snip.start | marker (needs approval of `(—)`) / wait |
| own.time | she runs while he is away |
| dev | juvenile / adult |
| pair | mutual / one-way |
| dither | amplitude ≤ 5 %, state-independent (operator item) |

---

## 14. Checks run (scratch, outside the repository)

Directory: /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/o1/

| Script | What |
|---|---|
| grasp.py | Grasp Step by PDAS with contact, taut-cable and stick/slip active sets |
| c1_core.py | differential (C1), occlusion with non-parallel normals (C2), implicit gradient against FD and an untouched token (C3) |
| c2_friction.py | stick region, sliding law, hysteresis, loosening, withdrawal with inertia (C4–C7) |
| c7_order.py | order dependence with and without friction (C8) |
| c6_release.py | ordered release by slackening (C9) |
| c3_twin.py | twin test: open loop, positive control (M3 guard), closed loop, world-cut (§5.6) |
| c4_bond.py | still face over 40 paired 20-day worlds and the 2-h window; s_ans = 0 satiation threshold; memoryless hurt sequence (§5.3–5.5) |
| c5_mold.py | containment with and without the contact rule (R4) |
| (inline) | mold release arithmetic (62 nights; half-life 23); batched Woodbury timing (5.0 ms per 48 hands) |
