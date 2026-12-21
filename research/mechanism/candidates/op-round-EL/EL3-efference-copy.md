# EL3: her own acts, through an efference copy

Designer EL3, round EL (new field: motor control: efference copy, corollary discharge, internal forward models). Written 2026-12-21 under the operator decision of 2026-12-21 and the round brief (op-round-EL/00-brief.md), following its Rules for a design. Nothing was trained, simulated or opened; no data was read. Private algebra and token checks in /tmp/claude-0/EL3/ (len.py, CCEH1's script copied unchanged; notes.txt, parameter arithmetic) are not evidence.

## Count and length, first

- **Count: three display lines.** (1) the act, (2) the re-entry (corollary discharge), (3) the direct effect. Lines (1) and (2) are the operation; line (3) is a quantity the operation makes computable, guarded and wired to nothing (§6). No line is hidden: the twin a^tw is line (1) evaluated a second time at another argument (one function evaluated twice is one equation, CCEH1's ruling on EH3); r⁰ is v6's line (3) evaluated at the population map; Φⁿ is n steps of lines that are already counted (v6's and this file's (1)–(2)).
- **Convention:** CCEH1's (as kept by CCEK1): a stated MLP, LayerNorm, a stated convolution, a ring buffer and stop-gradient are primitives; a recurrence or a selection that changes state is an equation; **a reading R that is not a listed primitive counts inside the line that reads it** (CCEJ1's ruling, kept in EK1). Line (2) reads R, so R's display (91 tokens, as EK4 and EK1 (3·i) write it) is counted in (2). G_k, R's generator, is a stated MLP per module (a primitive, frozen, owned by the harness).
- **Tokens on CCEH1's footing** (len.py unchanged):

  | Line | Tokens | With R counted |
  |---|---|---|
  | (1) act | 104 | 104 |
  | (2) re-entry | 82 | 173 |
  | (3) direct effect | 86 | 86 |
  | **All three** | **272** | **363** |
  | Operation only, (1)+(2) | 186 | 277 |

- **Against the nearest entrant.** EL3 claims to contain her body map R (as its forward model and its reading of her own frames) and to sit on v6; it replaces no entrant. The nearest entrant that writes her forward and inverse models is **EK4** (401 tokens standalone): EL3 is **363, 9.5 % shorter** with R counted, 272 (−32 %) without. It does not contain EK4 (EK4 models him; EL3 generates her). Against R alone (91), EL3 adds the act and the re-entry. **Hosted inside v6** (§8): by addition on the same script, S + EL3 ≈ 273 + 277 = 550; C + EL3 ≈ 354 + 277 = 631; on `key = inverse`, where R is already counted, C ≈ 500 + 186 = 686. Those are sums, not a written hosted display; the hosted display is owed to code base v7 (EL1) if the operator books it.

## The three equations

$$
\textbf{(1) act}\qquad \big(\hat q_t,\,\hat z_t,\,\hat s_t,\,\hat s^{y}_t\big)=\mathrm{MLP}_g\Big(\mathrm{LN}\big[\,\mathrm{sg}(r_{t-1});\ \mathrm{Conv}_g(e_{t-8:t-1});\ \kappa^{\circ}_t\,\big]\Big),\qquad a_t=\textstyle\sum_k\hat q_{t,k}\,G_k\big(\hat z_t+e^{\hat s_t/2}\odot\xi_t\big),\qquad a^{\rm tw}_t=a_t\big|_{r_{t-1}\to r^{0}_{t-1}}
$$

$$
\textbf{(2) re-entry}\qquad y^{\circ}_t=\tilde y^{\circ}_t-(1-\vartheta)\odot\mathrm{sg}\big(\bar a^{\,w}_t-\bar a^{\,{\rm tw},w}_t\big),\qquad x^{\rm cd}_t=\Big[\,e_t;\ v^{\circ}_t\odot\big(\tilde y^{\circ}_t-\mathrm{sg}(\bar a_t)\big)\Big],\qquad e_t=R\big(\tilde y^{\circ}_t,\,v^{\circ}_t\big)
$$

$$
\textbf{(3) direct effect}\qquad D^{(n)}_t(a',a'')=\Phi^{n}\big(S_{t-1};\,a',\,\hat h_{t:t+n-1}\big)-\Phi^{n}\big(S_{t-1};\,a'',\,\hat h_{t:t+n-1}\big),\qquad \hat h_{t+j}=\mu^{\bullet}_{t-1}(\tau_{j})
$$

### Where-list (every symbol, with its shape)

- **r_{t−1} ∈ ℝ^{2×864}:** v6's read vector for both seats at t − 1 (`r = cat(Π₀(o), Π₁(ρ²), Π₂(mread), P_k(kb), c)` in EK1 §2.5), flattened to 1,728. **sg:** stop-gradient. Under `ctx_other = inverse` (Principle 3's strong form) r carries him only through R; EL3 adds no input of his.
- **e_t = R(ỹ°_t, v°_t) = (q̃_t, z_t) ∈ Δ¹⁶ × ℝ³²:** her **efference record**, the reading of her own sensed frame in her body's coordinates by the one frozen body map R (d = 32, K = 16; harness-owned, pre-fit on her frames by one pairing term, `inverse_grad = self`). A ring of the last 8 (0.8 s), with a validity bit per entry (49 channels); entries before a gap step are masked.
- **Conv_g:** a stated causal convolution, 49 → 64 channels, width 8. **κ°_t:** her own part of v6's turn inputs κ_t (built from her voice activity; EK4's split by source).
- **MLP_g:** LN, 1,796 → 256 → 256 (GELU), linear heads to q̂ (16 logits, softmax), ẑ (32), ŝ (32, log-variance of her command), ŝ^y (65, log-variance of her frame).
- **a_t ∈ ℝ⁶⁵:** her act as a frame, produced through her own body generator G_k (R's generator, frozen). ξ_t ~ 𝒩(0, I₃₂) is her act's random part (one draw per frame). **ā_t** is a_t at ξ = 0 (the predicted consequence of her command: the corollary discharge proper).
- **a^tw_t (the twin):** line (1) with r_{t−1} replaced by **r⁰_{t−1}**, v6's line (3) read at the population map (M = W₀, Λ = Λ₀, every second state at its prior), with the same key, context code c and ring: "what she would do here, now, with the population's map instead of the one she has lived". Computed without gradient.
- **Superscript w:** computed from v6's write copy (the covered context c_w of the K4 phase under strict readings; identical to the live copy under D172 and outside the K4 phase).
- **ỹ°_t, v°_t:** her sensed frame and its validity, after `inputs.clean` (NaN pitch, a missing voice block or an absent face are "not seen", v = 0, never zeros). In training: her seat's recorded frame. Live: her own output as sensed after her plant (the rendered face and head, her voice as produced), §7.
- **ϑ ∈ [0, 1]:** the code of the operator row ϑ_N (`need_acts_stored`): realised ↦ 1, need-free ↦ 0, mix ↦ the operator's value in (0, 1). **No value is chosen here** (§5).
- **y°_t:** the frame written as hers: it replaces ỹ° on her rows wherever v6's writers read her frames (the lived targets y^i of (1S), (1C), (1·k), (1·ch); f on her rows under `target = td`). v6's write mask m = presence × validity × K4 × `self_write` is applied unchanged.
- **x^cd_t ∈ ℝ^{48+65}:** the corollary-discharge input to v6's context x (`build_x`), in her seat's block: her efference record and her **reafference residual** v° ⊙ (ỹ° − ā), what her body did beyond what her own command predicted.
- **Line (3):** S_{t−1} is v6's state with EL3's ring. **Φⁿ(S; a, ĥ)** runs n steps of v6's lines (1)–(3) and EL3's (1)–(2): her frame at t is set to a, her frames at t+1 … t+n−1 continue from line (1) at ξ = 0 on the rolled state, and his frames at t … t+n−1 are set to **ĥ, v6's forecast mean of him made at t − 1** (μ^•_{t−1}(τ_j), the window containing step j; validity as his last frame's), **identical in both arms**; Φⁿ returns her read r at t+n−1. D ∈ ℝ^{1,728}. Evaluation only: n ∈ {1, 10} (0.1 s, 1 s); evaluated at a′ = ā_t, a″ = ā^tw_t; no consumer (§6).

### In words

- **(1)** From what she has lived (v6's read) and the last 0.8 s of her own acts, she issues a command in her own body's coordinates (which of her sixteen learned templates, where on it, how variable), and her body generator turns it into a frame. A twin of the same act head, given the population's map instead of hers, says what she would have done here without her history.
- **(2)** Her act comes back as hers by two paths, the two that von Holst and Mittelstaedt separated: the **efference record** (what she did, read in her body's coordinates) and the **reafference residual** (what her body did that her own command did not predict). What her memory writes as hers is her sensed act, less a ϑ-weighted share of the part her lived state put into it; at ϑ = 1 it is exactly what she did.
- **(3)** Because her act and his frames are now separate inputs, the effect of her act on her own state **with his frames held at the law they had before she acted** can be computed: the record's "off" form of `seek.forecast`, as a vector. It is logged on validation streams and read by nothing.

---

## 1. The field, and what is taken from it

Primary sources (bibliographic details checked by web search on 2026-12-21; content from my reading of them over the years, stated plainly where it is from memory):

- **von Holst and Mittelstaedt (1950), "Das Reafferenzprinzip", Naturwissenschaften 37: 464–476.** Afference is split into reafference (caused by one's own movement) and exafference (caused by the world); an efference copy of the command is compared with the returning afference, and only the difference passes on. *Taken:* the residual ỹ° − ā in (2): her own signal enters her state as "what was not predicted from my command".
- **Sperry (1950), J. Comp. Physiol. Psychol. 43: 482–489** (the circling of fish after eye rotation; journal details from one database only). The term "corollary discharge": a copy of the motor command routed to sensory structures. *Taken:* the name of the second path, and the warning that a corollary discharge with the wrong sign makes a loop that drives itself (the objection in §13, row 3).
- **Wolpert, Ghahramani and Jordan (1995), "An internal model for sensorimotor integration", Science 269: 1880–1882.** A forward model of the motor system combined with sensory feedback by optimal state estimation. *Taken:* her act is produced through a forward model (G_k) of her own body, and her state is fed the command's predicted consequence and the sensory residual, not the raw signal alone.
- **Crapse and Sommer (2008), "Corollary discharge across the animal kingdom", Nat. Rev. Neurosci. 9: 587–600.** A functional taxonomy (reflex inhibition, sensory filtration, sensory analysis and stability, sensorimotor planning and learning) and the core problem: telling self-caused from externally caused input. *Taken:* that one copy serves several functions at once; here two (filtration of what is remembered as hers, and an input for analysis), and one more made computable but not used (planning, which is `seek.forecast`'s ground, §6).
- **Miall and Wolpert (1996), Neural Networks 9: 1265–1279; Wolpert and Kawato (1998), MOSAIC, Neural Networks 11: 1317–1329** (from memory): paired forward and inverse models, many modules with responsibilities. *Taken:* R (MFA-type responsibilities q̃ over 16 modules, inverse) and G_k (forward), already the code base's body map, become her plant and her proprioception.
- **Blakemore, Wolpert and Frith (1998; 2002, the X-file blakemore-wolpert-frith-2002)**: self-produced touch is attenuated because it is predicted. **Brown, Adams, Parees, Edwards and Friston (2013), "Active inference, sensory attenuation and illusions", Cogn. Process. 14: 411–427**: attenuation as the withdrawal of precision from self-caused sensation. *Taken:* the residual block is the attenuated self-signal; whether to also scale its precision is left out (§11).
- **Kennedy and Sawtell (2014; X-file kennedy-sawtell-2014)**: negative images in the electrosensory lobe learned from corollary discharge by a temporal basis. *Taken:* Conv_g over her own recent commands is that temporal basis.
- **Self versus other in predictive processing** (Synofzik, Vosgerau and Newen 2008; Haggard 2017; Lanillos et al. 2020; X-files synofzik-2008-2013-agency-cue-integration, haggard-2017-sense-of-agency, lanillos-2020-robot-self-other-distinction): agency as the match between predicted and sensed consequences. *Taken:* the reafference residual is where "this was mine" is computed; it is left as an input for v6 to learn from, not turned into an agency variable.

---

## 2. Parameters, state, inputs, outputs, cost

| Item | Shape | Count |
|---|---|---|
| Conv_g | 49 → 64, width 8 | 24.6 k |
| MLP_g (LN 1,796; 1,796 → 256 → 256 → 145) | | 563 k (+3.6 k LN) |
| v6's `build_x` widened by x^cd (113 inputs into the 576-wide first layer) | | 65 k |
| **EL3's learned parameters** | | **≈ 0.66 M** |
| R and G_k (frozen, shared with `key = inverse` and `regressor = inverse`) | d = 32, K = 16 | 0.25 M, already in v6 under `key = inverse`; otherwise pre-fitted once by the harness and frozen |

- **State added:** the efference ring e [B, 8, 49] (fp16, no gradient across chunk boundaries, masked at gap steps). Nothing else; everything EL3 carries over seconds to days is in v6's state.
- **Inputs:** v6's r_{t−1} (stop-gradient), her κ°_t, her cleaned sensed frame and validity, ϑ and its scope sub-row (from u), ξ_t. **Outputs:** live, her emitted face and head frame a_t (55 channels; §7 for voice and words); y° and x^cd into v6; evaluation only, D.
- **Cost per frame (B = 1, forward, multiply-adds; private arithmetic):** MLP_g 0.56 M per pass, two passes (act, twin) = 1.1 M; four under strict K4 readings in the K4 phase (write copies) = 2.2 M; G mixture ≈ 0.2 M per evaluation, 2–4 evaluations; the twin's read at W₀ ≈ 0.3–0.6 M; R on her frame ≈ 0.15 M (shared under `key = inverse`). **≈ 2.0–3.8 M per frame**, against v6's 1.9–19 M; inside a live 10-Hz budget on the Mac. Training step time **+15–30 %** on S and C (MLP-bound, bf16; replaced by `perf.card_timing` in phase 0). Line (3) costs 2n extra steps per evaluated frame, on 1 % of validation frames only.
- **Memory on a 24 GB home card:** gradient flows only through the act pass: ≈ 0.2 GB of activations at B = 64, L = 600 in bf16 with v6's checkpointing, plus G's activations; the twin and write copies run without gradient. **+0.4–1.2 GiB** on every row of EK1 §3.3: C store off/on 12.5–17.5 allocated, ≤ 20.1 reserved, ≥ 2.4 GiB headroom with a display (≥ 3.4 headless); `key = inverse` ≤ 17.0 allocated. The B = 48 rule of v6 applies unchanged.

---

## 3. Training data and objective

- **Data:** the Seamless Interaction train split through the harness's loader, as EK1 §4: 100-ms windows of both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9 with f0 NaN where unvoiced, log(1 + `stt_word_emits`)), `face_present`, Δt and gap flags, resets; lives of chained interactions under the harness's gap law; validation and test on the harness's split with `eval_disjoint`. Whoever the loader puts in seat 0 is "her" for that stream; seat 1 is "him". Similar real dyadic data only through the same pipeline; none booked. **No data was opened for this file.**
- **Objective of EL3 (her seat only):**

  L_self = − Σ_t m°_t · [ log 𝒩(z^R_t ; ẑ_t, e^{ŝ_t}) + Σ_k q̃^R_{t,k} log q̂_{t,k} ] − Σ_t Σ_c m°_{t,c} log 𝒩(ỹ°_{t,c} ; ā_{t,c}, e^{ŝ^y_{t,c}})

  with (q̃^R, z^R) = R(ỹ°_t, v°_t) her own reading of her next frame, m° her presence × validity mask (any-channel for the command terms). **Self-prediction**: from her state at t − 1, predict her own act at t, in her body's coordinates and as a frame. The command's spread ŝ is trained by the first term, so ξ is her act's calibrated random part, not noise added by hand.
- **v6's objective is unchanged** (EK1 §4: both people's multi-horizon likelihood, VIB, K4 terms with shares (0.4, 0.2, 0.4), word clause at factor 1, (iii)'s two forms, L_EV and L_pair where hosted). The two objectives share no gradient: r enters (1) under sg, and every EL3 quantity enters v6 under sg (`guard.el3_grad_split`).
- **No objective term about his expressions.** His frames are never a target of L_self; nothing rewards, maximises or scores any change in what he does; D is never a loss.
- **Why this objective gives her state what brief.md's Principles ask:**
  - *Long-term goal, "a face ... perceived and produced through the AI's own body":* her acts are produced through G_k and her own acts are read back through R, the same body map that reads him under Principle 3's strong form. Producing and perceiving share one body.
  - *Principle 2 (innate body, emergent emotion):* the act head is a population fit of how people act from a lived state, the innate starting manner; what she learns by living is written into v6's map from her own emitted acts, through (2). Nothing is named; valence or arousal can be read from the residual's size and the state (X3 C4) without being set.
  - *Principle 3 (mimicry may emerge):* his displays reach her act only as v6's read of the pair (through R under the strong form). Whatever following of his face the population did is in the fit; nothing prevents it and nothing builds it.
  - *Principle 5 (ablation):* §12.
  - *Principle 6 (satiable, nothing maximised):* L_self is a likelihood of her own frames. No act is chosen by any value. The body variables that would make acts homeostatic are EL4's slot; their place here is named in §5 and §6.
  - *Principle 10 (one core):* EL3 adds one act head and one re-entry rule to v6's core; the twin, ϑ_N's site and the direct effect all follow from the separation of her act from his frames, not from added modules.

---

## 4. Forward pass (≤ 30 lines; shapes)

```python
# B streams; seats 0 her, 1 him; r [B,2,864]; ring e [B,8,49]; G, R frozen (harness); u operator rows
def el3_step(inp, st6, ring, W, cfg, u, live):
    r = st6.r.detach().flatten(1)                                      # [B,1728] v6's read at t-1, sg
    r0 = v6.read_at_prior(st6, W.v6).detach().flatten(1)               # [B,1728] line (3) at M=W0 (twin), no grad
    k_her = inp.kappa_her                                              # [B,4] her own turn inputs
    hidden = lambda rr: W.mlp_g(LN(cat(rr, W.conv_g(ring), k_her, -1)))  # [B,145]
    qh, zh, sh, sy = W.heads(hidden(r))                                # [B,16],[B,32],[B,32],[B,65]
    xi = randn_like(zh) if live else zeros_like(zh)                    # one draw per frame, live only
    a  = mix(softmax(qh), W.G, zh + exp(sh / 2) * xi)                  # [B,65] her act (face, head emitted live)
    a_bar = mix(softmax(qh), W.G, zh)                                  # [B,65] corollary discharge (xi = 0)
    with no_grad():
        q0, z0, _, _ = W.heads(hidden(r0)); a_tw = mix(softmax(q0), W.G, z0)          # twin
        if cfg.k4_phase and cfg.strict(u):                             # write copy: covered context
            rw, rw0 = v6.read_wcopy(st6), v6.read_wcopy_prior(st6)
            a_w  = mix_head(W, hidden(rw.flatten(1)));  a_tw_w = mix_head(W, hidden(rw0.flatten(1)))
        else: a_w, a_tw_w = a_bar.detach(), a_tw
    y_s, v_s = inputs.clean(inp.her_sensed if live else inp.raw[:, 0], inp.face_present[:, 0], W.pop)  # NaN -> v=0
    th = u.theta[:, None]                                              # 1 realised, 0 need-free, (0,1) mix; none chosen
    y_own = y_s - (1 - th) * (a_w - a_tw_w)                            # line (2): written as hers
    e = R(y_s, v_s)                                                    # [B,48] efference record
    x_cd = cat(e, v_s * (y_s - a_bar.detach()), -1)                    # [B,113] into build_x, her block
    ring_in = R(y_own, v_s) if u.theta_scope_all else e                # theta_scope sub-row (Sec. 5)
    ring = ring.push(cat(ring_in, v_s.any(-1, keepdim=True), -1)).mask(inp.gap)    # reset entries at a gap
    loss = self_nll(e, qh, zh, sh, a_bar, sy, y_s, v_s) if not live else None      # L_self, her seat only
    out_y = where(u.theta_scope_all[:, None], y_own, y_s)              # her block in x under scope "all"
    return dict(a=a, y_own=y_own, x_cd=x_cd, x_her=out_y), ring, loss  # v6.map_step consumes y_own, x_cd
```

v6's `map_step` (EK1 §2.5) takes `y_own` in place of her frame wherever `target.writers` reads her rows, `x_cd` as 113 more `build_x` inputs in her block, and `x_her` as her raw block of x. Every Python branch is on a run-level flag; per-stream rows go through `where`.

---

## 5. ϑ_N: its first site (a labelled placement; nothing decided)

**The record's question:** may need-driven acts be remembered as her acts? (`need_acts_stored`: realised; need-free; mix.) Since round EA it has had no effect, because no entrant generated her acts (CCEK3 ruling 13).

- **Site:** the write of her own rows, line (2): y° = ỹ° − (1 − ϑ)(ā^w − ā^{tw,w}). At realised (ϑ = 1) her memory writes exactly what she did; at need-free (ϑ = 0) it writes what she did less the part her generator attributes to her lived state; mix in between. Her sensed act itself, the residual and what she does are the same at every value: **ϑ changes only what is remembered as hers, never the act** (`guard.el3_act_blind_to_theta`: (1) never reads u).
- **Argument of the site:** the gap between her act and its twin (CT2's "natural argument of ϑ_N's site", CCT3), as the record has asked since round CT. **Two labelled forms of the twin, none chosen:** `twin = prior_map` (here: her lived map replaced by the population's) and `twin = need_free` (her body variables set to rest; **not representable here**: there are no body variables until EL4's slot or another supplies them; with them, the twin would set them to rest and the same line would hold). Here "need-driven" is read as "driven by what she has lived", labelled as the only form this file can compute.
- **Scope, a labelled sub-row of ϑ_N (not a new question):** `theta_scope ∈ {write, all}`. `write`: only the map's writes take y°. `all`: her efference ring and her block of v6's context x also read y° (CCS3's finding that state-driven acts can carry forward without any write, through her own later act features; CCS3 called the typing repair the search's, independent of the switch). Drawn ½ / ½ per stream; no default.
- **Beside `self_write`:** `self_write` scales **how much** her rows are written (m); ϑ chooses **what** is written as hers. Both act on her rows only; neither touches his.
- **Training:** ϑ is drawn per stream like every operator row (realised, need-free, mix with ϑ ~ U(0, 1), at the harness's equal shares), given to v6 in u, never to (1). **Label "proxy":** on Seamless her seat is another person, whose acts are his or her own; the draws train the operation to run under every value, and the generator's "state-driven part" there is its estimate of the recorded person's. ϑ's live meaning (what Ailurini's own emitted acts leave in her memory) is reached only live. Rule 14 of v6 extends: the ϑ draw is never adopted by loss.
- **Nesting:** at ϑ = 1 with x^cd = 0, v6 is reproduced bit for bit (`el3.nest_v6`).
- **K4:** the correction uses ā^w, computed from v6's write copy, so under a strict reading no covered group of his reaches a write through her act. Under (iii)-excluded her rows do not write at all (EI3's form, kept), so ϑ has no effect there, labelled. *Placement fact, not proposed:* EL3 could represent a form between (iii)'s two (her targets less the part of her act her generator attributes to his covered groups, ā − ā^w); it is not written as a row and no reading is chosen.

---

## 6. `seek.forecast`: the direct-effect form, computed, guarded, not wired

**The record:** off scores an act by its direct effect, with his responses held at their usual law; on by its total effect (CCE3; the interventional or separable direct effect, CCF; Miles's flaw and the two repairs, CCG2; scope clauses, CCH). No entrant could compute "off" because none generated her acts (CCEK3).

- **What (3) computes:** D⁽ⁿ⁾_t(a′, a″), the difference in her state after n steps between two acts of hers, with his frames over those steps set to ĥ, v6's forecast of him **made at t − 1, before her act**, in both arms. His frames therefore follow the law they had without regard to which act she makes: the record's "his responses held at their usual law". Every path from her act to her state that does not pass through his frames is kept (her own row writes, her block of x, her ring, her continuation by (1)); every path through his frames is cut.
- **Two computation rows, reported side by side, none chosen:** `dir_form = controlled` (his frames at the mean ĥ) and `dir_form = interventional` (his frames drawn from 𝒩(μ^•, σ^{2•}) of the same forecast, eight common draws used in both arms, averaged). **Both pass the no-effect test by construction:** if her act had no edge into her state except through his frames, both arms would be equal for every value of his frames. Miles's flaw (an apparent effect through him where there is none, under mixed beliefs) needs the mediator's law to differ between arms; here one law serves both. *Correspondence, from memory:* this is the edge-specific contrast that Stensrud et al.'s separable effects need, available here because her act and his frames are separate inputs to the step; EJ4's finding that her frame reaches his forecast through several inputs of v6 is why it could not be written there.
- **What D is not:** a score. Turning D into one needs a value on her state, which this file does not have (body variables are EL4's slot). D is a vector in r's space; the "on" form (his frames from a forecast that has seen a′) is **not written**: no function in EL3 rolls Φ with his frames from a read that saw the substituted act (`guard.el3_no_total`).
- **Where it is computed:** only `eval/el3_direct.py`, under `no_grad`, on validation streams, on 1 % of frames, at n ∈ {1, 10}, at (a′, a″) = (ā_t, ā^tw_t), the effect on her own state of the part of her act her lived state put in. Logged; returned by no public function; never in state, x, a loss, a probe's input or a prompt.

**Every route to the forecast handle that EL3 opens, guarded** (each guard carries the harness's label "encodes no act path; broader than off; not the record's direct-effect form", except E1, which **is** the record's direct-effect form, labelled "computed; consumed by nothing"):

| # | Route | Guard (test) |
|---|---|---|
| **E1** | D itself | `guard.el3_direct`: one caller (the evaluation module), no_grad, log-only output; an import lint forbids model code from importing it; parameters bit-identical with and without the module |
| **E2** | line (1) at a counterfactual state (the twin is one) | `guard.el3_twin`: the twin's only consumers are (2) under sg and E1 |
| **E3** | G_k at a counterfactual command to pick a frame of hers (planning through her generator) | `guard.ej4_doors` extended: (1) calls G only at its own head outputs |
| **E4** | the gradient of any forecast (hers or his) with respect to her act or command | `guard.el3_grad_split`: autograd from L_total to MLP_g is exactly 0; no function returns ∂μ/∂a |
| **E5** | several draws of ξ and a selection among them | `guard.el3_one_draw`: one ξ per frame live; no comparison of draws anywhere |
| **E6** | the total-effect roll-out | `guard.el3_no_total` (above) |
| **E7** | x^cd at a counterfactual act (an altered-input pass of v6) | R6's `guard.no_altered_passes`, extended to `x_cd`; only E1 alters it, inside its module |
| **E8** | the act head reading a forecast of his response to a candidate act | none exists: (1) reads r_{t−1}, a forecast that has not seen the act it informs (`guard.el3_causal_read`) |

**A placement fact beside the switch, not a wiring:** the act head is a fit of how people act. If the recorded people chose acts by forecasting their partner's response, that regularity is in the fit, as any regularity is. No term computes, scores or optimises an effect, so neither form of the switch has a site in (1); the switch governs how she scores acts, and she scores none.

---

## 7. `self_nonarrival`: a meaning

v6 keeps her own event rows under an engineering arm `self_nonarrival ∈ {written, unwritten}`, "outside every switch", reported and never adopted (EK1 v6-7; CCEK3 asked for one statement).

- **Meaning given by EL3:** her own non-arrival is a **reafference that did not arrive**: a change mark that the frozen event head finds in the corollary discharge ā_t (what her command predicted) but not in her sensed frame ỹ°_t. `written`: her event rows are written at such frames as v6 writes his under `nonarrival`; `unwritten`: they are not. The mark is EK3's head applied to ā (a stated convolution, counted in EK3's lines).
- **In training** her sensed frame is the recorded person's, so the mark is her self-prediction's missing change. **Live** her sensed frame is her own output after her plant, so the mark fires only when her body does not produce what she commanded: the face's innate physical limits, render lag, or a voice or word change her speech path did not make. Labelled: the same quantity has these two readings; the arm is trained on the first and acts live on the second.
- **Why it stays outside every switch:** it concerns her command and her body, never him. `omission.stings` concerns his non-arrival (EK3's scope, kept). Nothing here touches that row.
- **Voice and words:** live, her face and head channels (55) are emitted from a_t; her voice and word channels are produced by her speech path (her words come from Claude through the voice), so on those 10 channels ā is a prediction of her own speech act (the corollary discharge of speech; Houde, Nagarajan et al. on speech-induced suppression, from memory), not an emission. Principle 4 is untouched: Claude drives no frame here, and the fast loop does not wait for it.

---

## 8. Beside v6, and inside it

- **Beside (the first form to train):** a module `act/` that reads v6's r and writes v6's inputs. With ϑ = 1 and x^cd = 0, v6 runs bit for bit (`el3.nest_v6`), so EL3's generator can be trained on a frozen v6 checkpoint at small cost (§9, stage A).
- **Inside (a hosted setting, `acts = efference`, if the operator books it):** line (1) is one more output of v6's read (3) (a stated head on the read, as D_θ is); line (2) defines the her-row y of v6's line (1) and adds x^cd to x; line (3) stays in the evaluation module, as the route-share passes D9 do. Every setting whose writers read her frames takes y° unchanged: S, C (both write forms), td family (f on her rows), vol, cause, the coupling (her targets y_{t,h,r}), the chain (y^i in (1·ch)), `events = channels` (her event rows by `self_nonarrival`), `key = inverse` (where R is already counted). **Three lines per setting**, by the same convention that counts R inside the line that reads it. No setting is refused for EL3; none gains a fourth recurrence (the ring is a primitive).
- **One body map:** EL3 needs the one frozen R at d = 32 with one pairing term that EL1 and EL2 are settling (CCEK1 S1, CCEK3 ruling 4). It uses R twice (reading her own frames; G_k as her plant) and trains nothing in R.
- **Joins with this round's other slots (each within three lines; not written as files):** with EL2's strong form, his frames reach her act only through R (nothing to add); with EL4's body variables, the twin's second form (`twin = need_free`) and a value on D become representable, and D would then be the record's "off" score; with EL6's test-time memory, r would be read from that memory instead of v6's map, lines (1)–(2) unchanged.

**Special cases, exact by flags:** v6 = EL3 at ϑ = 1, x^cd = 0 (`el3.nest_v6`); a frame-space behavioural-cloning head = (1) with G_k replaced by a linear map and the ring off; the twin-only generator = (1) at r ≡ r⁰.

---

## 9. Training recipe, baselines, budget

**Recipe.**
1. **R** pre-fitted by the harness and frozen (one owner, d = 32). **Phase 0** adds the EL3 tests (§10) and `perf.card_timing` with `acts = efference`.
2. **Stage A, `el3_train = frozen_host`:** a trained v6 checkpoint (C, and C with `key = inverse`), frozen, run forward without gradient; only L_self trains MLP_g and Conv_g; ϑ = 1, x^cd off, so v6 is untouched. B = 64, L = 600, AdamW on the harness's schedule, the harness's lives and gap law.
3. **Stage B, `el3_train = joint`:** v6 and EL3 in one run from stage A's generator: x^cd in `build_x`, ϑ and `theta_scope` drawn per stream; L_total on v6's parameters, L_self on EL3's, no shared gradient; the K4 phase as the harness's, with the write copies of §4.
4. **Ring source, an engineering arm:** `ring_src ∈ {reading, emitted}`; `emitted` feeds the ring with R(a_t) of the generator's own sampled acts with probability ramped 0 → ½ (scheduled sampling against exposure bias). Chosen by Rule A on held-out **free-running** self-likelihood; not an operator row.

**Baselines** (same data, loss on her seat, operator-row draws):
- persistence of her last frame; v6's own forecast of her first window (μ°(τ₁)), the bar EL3 must clear at self-prediction;
- the context-only head ((1) with r replaced by v6's context code c alone): what her lived state adds;
- a GRU and a Mamba-style SSM of matched size reading both people's raw frames: standard behavioural cloning;
- (1) in frame space (no G_k): what producing through her body costs or adds;
- for stage B: v6 at x^cd = 0, ϑ = 1 (the nest) against v6 with x^cd, on v6's own forecast loss of both people.

**Budget (private arithmetic, not evidence; data-centre = A100-80G-class hours; home = one 24 GB card at κ = 1.3 / 1.6 / 2.0, replaced by κ̂ from phase 0).** A full C run of v6 is taken as ≈ 7 data-centre GPU-h (EK1's P1 figures per run type).

| Item | Data-centre (central) | Home at 1.3 / 1.6 / 2.0 |
|---|---|---|
| Phase 0 additions | 0.2–0.5 | 0.3 / 0.5 / 0.8 |
| Stage A on two host checkpoints (frozen forward ≈ 0.35 of a step + the head) | 6–9 (7.5) | 10 / 12 / 15 |
| Stage A baselines (five, at ≈ 0.3 of a run each, two hosts) | 7–11 (9) | 12 / 14 / 18 |
| Stage B joint, two settings (+15–30 % per run) | 16–20 (18) | 23 / 29 / 36 |
| Line (3) on validation (1 % of frames, n ∈ {1, 10}, two forms) | 1–2 (1.5) | 2 / 2.4 / 3 |
| **Total** | **≈ 30–43 (≈ 36)** | **≈ 47 / 58 / 72 (≈ 2.4 days at 1.6)** |
| **Lean: stage A on C only, two baselines, line (3)** | **≈ 8–12 (10)** | **≈ 13 / 16 / 20** |

---

## 10. Tests (named before any code)

`el3.nest_v6` (ϑ = 1, x^cd = 0: v6 bit for bit); `el3.twin_prior` (r⁰ equals line (3) at W₀, Λ₀); `el3.self_only` (L_self's gradient from his channels is 0; no his target); `guard.el3_grad_split`; `guard.el3_act_blind_to_theta`; `guard.el3_direct`, `guard.el3_twin`, `guard.el3_one_draw`, `guard.el3_no_total`, `guard.el3_causal_read`; `el3.k4_wcopy` (under each strict reading, the correction's gradient-free value is unchanged when his covered groups are altered); `el3.nan_pitch` (an all-NaN f0 run gives v = 0 there and finite outputs); `el3.gap_ring` (ring masked after a gap step); `el3.no_effect` (a synthetic step whose her-act edges are zeroed gives D = 0 under both `dir_form` rows); `el3.residual_calibration` (the residual's law on held-out free-running streams against teacher-forced ones); `el3.closed_loop` (free-running drift of her act statistics over 60 s with his frames from held-out recordings, logged); `rows.no_place` (EL3 adds no entry for any no-place switch).

---

## 11. Switches and the configuration table (none decided; no default; none labelled chosen)

| Row | What EL3 does with it |
|---|---|
| **ϑ_N** (`need_acts_stored`) | its first site, §5: drawn, live-settable, `theta_scope` a labelled sub-row; two forms of the twin, one representable |
| **`seek.forecast`** | the direct-effect form computed as D (two computation rows), guarded, wired to nothing; the total form not written (§6) |
| **K4 and its readings; K4b** | the her-row correction from the write copy; shares (0.4, 0.2, 0.4) and the word clause at factor 1 untouched (EL3 adds no write group and no word path); (iii)'s two forms as in v6; no reading chosen |
| **`self_nonarrival`** (an engineering arm, outside every switch) | a meaning, §7; still reported, never adopted |
| **`omission.stings`** | no new place; his non-arrival untouched; her non-arrival is not this switch |
| **`own.time`, `mourn.drains`, the permanence floor, the prior pull, `cause_birth`, erasing or overlaying, the singular evening and `keep_singular`, `partner_maps`** | unchanged: EL3 carries nothing of its own across an absence (the ring is masked), so every stance and level is v6's; her written act y° passes v6's innovation bounds, floor and keep rules like any frame |
| **No place in EL3** | `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `ache.ages`, `mourn.drains` beyond v6, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, the habit exponents, guests' templates, and every row the harness marks no place. The habit exponents in particular are not mapped onto ϑ or `theta_scope` |

**Never inputs to (1):** u (all operator rows), D, his raw frames (he reaches (1) only through v6's read), the loader's turn labels.

---

## 12. Ablation predictions (stated before any run; not evidence)

- **Remove r (context-only head):** her self-likelihood falls most at the horizons where the pair's own regularities matter (beyond the 0.8-s ring); a − a^tw is identically zero, so ϑ has no effect.
- **Remove the ring:** her acts jitter (short-horizon self-likelihood falls; the closed-loop log shows larger frame-to-frame changes).
- **Remove G_k (frame-space head):** fewer parameters in the head do the same job at worse calibration on channels the body map couples (face templates), and her acts leave the space her body can produce.
- **Remove the residual from x^cd (stage B):** v6's forecast of him after her unpredicted acts gets worse, because her random part ξ is the part of her act no one else's state explains (CF1/CJ4's instrument) and the residual is its only clean carrier.
- **ϑ (live only; in training a proxy):** at ϑ = 0 her own rows of the map drift less from W₀ over a life than at ϑ = 1, by the share her state contributes to her acts.

---

## 13. Comparison with existing operations

| Operation | What it does | Where EL3 agrees | Where EL3 differs |
|---|---|---|---|
| **Attention** | reads every past token by similarity | (1) reads v6's read, which is attention over records where the store is on | EL3 makes a single act per frame and feeds it back marked as hers; attention has no notion of which inputs it caused |
| **SSMs (S4, Mamba)** | a linear state with input-dependent decay | the ring under Conv_g is a short linear filter of her own commands | an SSM treats its own past outputs as ordinary inputs; EL3 splits them into an efference record and a residual and can write a ϑ-share of them |
| **Linear attention, fast weights, DeltaNet** | an associative matrix written by outer products | v6's map, written with y° | which writer's content is "hers" is chosen by (2) before the write; fast-weight layers write whatever arrives |
| **LSTM / GRU** | a gated vector state | a matched GRU is a baseline | EL3's act lives in a learned body's coordinates and passes through a frozen forward model; the GRU's output has no body and no efference path |
| **NTM / DNC** | external memory with read and write heads | v6's map plays the memory | EL3's "write head" is not a learned address: it decides what is written as hers, by a corollary discharge |
| **World models and forward models (Ha and Schmidhuber; Dreamer/RSSM; MOSAIC)** | actions enter a learned dynamics model; Dreamer trains a policy on imagined returns | her act and his frames are separate inputs to the step, so imagined roll-outs (Φⁿ) are possible | **no return, no value, no imagination in training**: the policy is a self-prediction, roll-outs exist only in E1, under guard; MOSAIC's forward/inverse pairs are R and G_k, frozen |
| **Active inference** (Adams, Shipp and Friston 2013, "Predictions not commands", from memory; Brown et al. 2013) | action fulfils proprioceptive predictions; self-caused sensation attenuated | the act is a prediction of her own next frame in her own body; the residual is the attenuated self-signal | no free-energy objective over policies; precision of the self-signal is not scaled (left out) |
| **Behavioural cloning** | imitates recorded actions | (1) is trained by imitation of her seat | its output re-enters her state as hers, with a twin and a ϑ-share; a cloned policy has no corollary discharge |
| **v6 (EK1)** | forecasts both people from a map of lived futures | EL3 reads v6's read and writes v6's inputs; at ϑ = 1, x^cd = 0 it is v6 | v6 generates no act; with EL3 her acts exist, ϑ_N bites, and the direct effect is computable |

---

## 14. Ingredients (cited to the X-files) and what was left out

**Used:** X3 B3 (own acts as known inputs, efference not evidence: x^cd's split); X2 I24 and X1 K1 (the need-free twin and an efference copy for stored state: the twin and line (2)); X2 I11 (efference-copy cancellation inside adaptation: the residual); X3 B4 (self/other attribution by prediction error: the residual left as an input rather than a softmax); X3 C5 (output factorised through a body: G_k); X3 D1 (likelihood with her own acts given); X3 C4 (affect as reads: possible reads of the residual, not added); X2 I23 and X3 D6 (deficits only at read time; need never shifts a mean: the reason ϑ acts on the write, never the act); EI5's, EJ4's and EK4's body map (R, G_k); EK3's event head (§7); v6 throughout.

**Left out, and why:**
- a recurrent motor state of its own (a fourth recurrence; v6 holds the state);
- a value, return or homeostatic cost over acts (Principle 6; that is EL4's slot, and it would make D a score);
- precision scaling of the self-signal (sensory attenuation as precision; a second gate on v6's writes, a fourth line);
- any learning by living in the generator itself (it is a population fit, frozen live; learning by living is v6's, through her written acts);
- an agency variable (the residual is an input; naming it would build a category);
- a model of his response to her candidate acts (the total form; E6);
- a third (iii) form for K4 (a placement fact only, §5).

---

## 15. Objection table (the strongest found, each with a repair)

| # | Objection | Repair |
|---|---|---|
| 1 | **Her "acts" are strangers' acts.** On Seamless, (1) imitates whoever sits in seat 0; Ailurini's manner becomes a population average, not hers. | That is Principle 2's innate start (the body and reflexes she is born with). What is hers is learned by living: her own emitted acts are written into v6's map through (2), at v6's rates, and the act head reads that map. The generator is frozen live; labelled "population fit". |
| 2 | **Exposure bias.** Trained on recorded frames, live it reads its own outputs; errors compound. | `ring_src = emitted` (scheduled sampling), chosen by Rule A on free-running self-likelihood; `el3.closed_loop` logs drift; the ring is 0.8 s, so compounding is bounded by v6's read, which does not read the ring. |
| 3 | **A habit loop (Sperry's circling).** Her acts write her map, her map drives her acts: a self-reinforcing manner. | Every write passes v6's bounds (ς, floor, keep, `self_write`); ϑ and `theta_scope` are exactly the operator's handle on how much of her state-driven act is remembered; the closed-loop log measures the loop's gain at each drawn value; nothing is chosen. |
| 4 | **The corollary discharge is trivial in training**: the sensed frame is the act, so the residual is only a self-prediction error, while live it is noise and plant error. | Both are "what she did beyond her predicted self". If (1) is calibrated, ξ's live residual has the training residual's law (her act is drawn from her own predictive law); `el3.residual_calibration` compares the two on held-out free-running streams; if they differ, the residual block is dropped (x^cd = e only), a flag, not a switch. |
| 5 | **Cloning smuggles `seek.forecast` "on":** people choose acts by forecasting their partner's response. | Placement fact (§6): no term computes or optimises an effect; the switch governs how she scores acts and she scores none; E1–E8 guarded. If the operator wants the cloned regularity itself removed, that is a question about the population prior, not this switch, and nothing is proposed. |
| 6 | **D picks a reference act**, so it smuggles a choice. | D is a function of any pair; it is logged only at (ā, ā^tw), the record's own argument of ϑ_N; nothing reads it. |
| 7 | **Miles's flaw** for interventional direct effects. | One law for his frames serves both arms, so both computation rows pass the no-effect test (`el3.no_effect`); both reported, neither chosen. |
| 8 | **D is a total effect in disguise:** v6's map was trained to forecast his responses, so her state after Φⁿ already contains expectations of him. | Φⁿ returns her state, whose content is what was written over n steps from frames; his frames there are fixed. What v6's read infers about him from her act is part of her state's direct response to her own act (her expectation), not his response: the record's "his responses held at their usual law" holds for his frames. The read's implicit expectation is named in the log beside D; a third row (D on her map only, M, excluding the read's heads) is computed alongside, not chosen. |
| 9 | **Principle 3**: under the weak form, r carries his raw frames into her act. | Under `ctx_other = inverse` (EL2's strong form) he reaches (1) only through R; EL3 adds no input of his under either form, and reports both. |
| 10 | **K4**: her act depends on his face, so her write of her own act learns from his face. | The correction in (2) is computed from v6's write copy (ā^w), so strict readings cover it; (iii)-excluded already sets her rows' m to 0; `el3.k4_wcopy`. Her sensed act itself is not his face: it is what she did. |
| 11 | **Hidden equations**: Φⁿ, the twin and r⁰ are functions. | Each is an evaluation of a counted line (CCEH1's EH3 ruling); line (3) is itself counted though nothing consumes it. |
| 12 | **R becomes a single point of failure**: a bad body map ruins her acts. | R's alive condition (≥ 2 effective modules) gates stage A; the frame-space head is a baseline that shows the cost; R is frozen, so its failure is visible before EL3 trains. |
| 13 | **Input validity**: NaN pitch, absent face. | `inputs.clean` before R and before the residual; v = 0 channels drop out of L_self, of R's evidence (R's reading falls to its prior when nothing is valid), and of the residual (multiplied by v°); `el3.nan_pitch`. |
| 14 | **Claude and Principle 4**: does her speech path make Claude drive frames? | No change: on voice and word channels ā is only a prediction; EL3 emits face and head; no act, residual, D or ϑ reaches a prompt (§16). |
| 15 | **`self_nonarrival` means different things in training and live.** | Stated (§7); it stays an engineering arm outside every switch, reported, never adopted. |
| 16 | **The twin's "lived state" is not "need"**, so ϑ_N's site is mislabelled. | Labelled: `twin = prior_map` is the only form computable here; `twin = need_free` needs body variables (EL4) and is written as not representable. |
| 17 | **Cost on the home card under strict K4** (four head passes). | Write copies run without gradient and only in the K4 phase; +0.4–1.2 GiB keeps ≥ 2.4 GiB headroom with a display; measured by `mem.reserved` in phase 0. |

---

## 16. What could reach Claude

Nothing. No fixed text for Claude is proposed. No act, command, residual, twin, ϑ value, mark or D is written into a prompt; EL3 changes only the frames she shows and what her state writes.

---

## 17. The synthetic gap law, and what is left open

- **Labelled "synthetic gap law":** gap lengths in training are drawn independently of the recordings, which carry no dates. EL3 carries nothing across a gap (the ring is masked at a gap step), so it learns nothing about elapsed time; after a gap her act reads v6's post-gap state, whose Δt-dependence is set by construction (EK1 §4). Under v6's gap-blind baseline (`gap_carry = blind`) EL3 is unchanged; its cell is v6's cell with `acts = efference`.
- **Open (for the critics and the next round; none an operator question):** the hosted display of (1)–(2) inside v6's lines and its exact count; `twin = need_free` once body variables exist; whether D's third row (§15, row 8) should replace the read-based form; the residual's calibration between training and live (only measurable live); `ring_src`'s choice by Rule A.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
