# AP6. Forgiveness, learned: the harm debt as a forecast of his harm

Designer AP6, round AP (boldest slot). Parents: AO2's harm-debt ledger (R4, in CAO2's identity form G ← [(1−h)G − V]₊), AO4's harm head, hurt and guarded stance, AO6's loop. Critics answered: CAO1 O1 (the pull back to the harmer survives as relief-seeking; a relief-source twin), CAO1 O2 and CAO2 O2 on AO2 (forgiveness as a per-partner learned forecast; the fixed half-life 1/h), CAO3's "forgiveness not expressible" (AO2, AO4, AO6). Binding: round-AP 00-brief.md and its chain; brief.md Principles 3 and 6; the 2026-12-02 learning-not-hand-coding rule; the parallel-blindness rule (this is a drop-in module for AO6's loop; §4 states the interface).

Figures tagged **[ap6]** come from numpy scripts in /tmp/claude-0/ap6/: prior.py (sha256 dc1e0947…89106321, stamped 2026-12-02T17:54:56Z before any run), world.py, forgive.py (the module), mind.py (a reduced loop in AO6's form), prelife.py, run.py, analyse.py, extra.py; analysis.txt holds the full output. Code hashes are in code.sha256. I wrote the world, so the toy tests wiring and whether the learned forecast beats fixed forms *in worlds of this shape*. It says nothing about people. Nothing was downloaded or trained on real data. The literature (Tronick's mismatch and repair; rupture and repair in adult relationships; Main and Hesse; Dutton and Painter; Leary's sociometer) is cited through CAO1 and CAO3, not re-read.

## 0. Result first

- **The idea.** Her harm debt toward him is not a ledger of what he did. It is her forecast of what he will still do:

  **G_t = Σ_{k<200} 0.99^k [ λ̂_{t+k} − λ_std ]₊**,  credit per warm act of his **c_t = [1 − G_t / W_t]₊**, W_t = ŵ_t Σ 0.99^k.

  λ̂ is one learned per-partner hazard head on his harm, trained only on log-likelihood. λ_std is the ordinary partner's rate, learned from the population she has seen (AO4's standard). Forgiveness is G falling. It falls when his own history says the harm has stopped, not when time passes at a fixed rate and not when he says sorry. How fast it falls is learned per man: a mixture over drift rates weighted by evidence, plus a learned weighting of harm traces at four timescales and of a renewal bank over "time since his last harm". His apology is one input to the head. Its meaning is learned from what followed his earlier apologies.
- **Harm is counted once.** It lands in her strain when it happens (AO6's s, AO4's hurt). The debt is not a cost in J. It is the harm forecast J already rolls out, and, under `hostile.binds` off, the reference his warmth is credited against. Warmth does not repay the debt, as it does in AO2's ledger. Warmth lowers the debt only insofar as his own history shows that his warmth predicts less harm.
- **Toy [ap6]:** 7 kinds of man × 10 fresh test seeds (5 poor, 5 rich worlds) × 5 arms × both `hostile.binds` settings, 2,000 steps each. 810 lives, plus 112 for tuning the rule on development seeds.
  - **She is hurt less.** Pooled over the six harmful kinds, harm landed per 100 steps is **0.68 (poor) / 0.64 (rich)** with learned forgiveness, against 1.09 / 1.04 with the population head, 0.97 / 0.63 with AO2's fixed ledger and 0.85 / 0.81 with the tuned "forgive after k = 10 harm-free steps" rule (`hostile.binds` off).
  - **Performed remorse buys nothing.** Removing the performed-remorse man's apologies changes his credited intake by +0.010 ± 0.056 per 100 under the learned head, against +0.117 ± 0.040 under the population head.
  - **She does not farm his remorse.** Her voice (naming the hurt, which draws apologies) runs at 3.2–4.3 per 100 against every man, below the never-needy twin's 5.0. Need-driven presence is −0.017 to 0.000.
  - **Relief-seeking separates from repair.** In the cycler's harm phases she is open 0.71 of the time, the bond-zero twin 0.68, the relief-source twin 0.52. So 0.16 of her presence is relief-seeking (returning to be soothed of what he did) and 0.03 is bond. After the true repairer's rupture all three are equal (0.81 / 0.80 / 0.79): her reopening is safety, not pull.
  - **The stages show** in the repairer's rupture: hurt and withdrawal (away 0.82, bids 2 per 100), tentative reopening (debt 1.44, credit 0.90, bids 7.4), restored ease (debt 0.15, credit 0.99).
- **What failed (§7):**
  - On her own loss the learned arm loses to the population head in poor worlds on the mean (0.435 ± 0.163 against 0.175 ± 0.032). It wins on the median (0.107 against 0.128). The loss comes from a few seeds where she withdraws from the changer or the cycler, cannot see that he changed, and starves the bond. Avoidance blocks disconfirmation.
  - The per-partner head beats the population head on log-loss only in the last 500–750 steps of a life.
  - The cycler and the performed-remorse man are re-credited within 2–18 steps after every harm phase, for 8 cycles in a row.
  - An honest apology buys the true repairer nothing (−0.026 ± 0.019), and she restores his credit more slowly than every baseline (median 144 steps; tuned rule 32).
  - The farmer's lever is reduced but not closed (+0.084 ± 0.053 against +0.21 to +0.27).
  - The con is not caught.
  - The guarded stance is never chosen above habit.
- **Hand-set:** 0 own behaviour rules, 3 forms, 13 own value entries (§9). Ten post-hoc changes, all on development seeds before any test seed was read (§8).

---

## 1. The mechanism

### 1.1 One head on his harm
For each man, a hazard head predicts whether his next act harms her (in the trunk: a negative V_j from AO2's signed reading; in the toy: a harm event):

 λ̂_t = Σ_q w_q σ(θ_qᵀ φ_t),  φ_t = [1, harm traces τ 10/33/100/333, his apology traces τ 10/100, warmth trace, her voice trace, a renewal bank over log(1 + steps since his last harm)].

- **θ_q.** Each is an online Laplace (random-walk) filter. It starts from the population head and its spread (empirical Bayes from a pre-life of 120 men), and has drift rate q ∈ {0, 10⁻⁵, 10⁻⁴, 10⁻³, 3·10⁻³}.
- **w_q.** These are posterior weights from each filter's predictive log-likelihood. This is AO3's change-point idea, learned per man. A man who has changed makes the high-q filters win, and his old harm stops predicting.
- **Learning.** Everything is learned on log-likelihood of his harm. No term of J contains his apologies, his warmth or his remorse.

### 1.2 The debt and the credit
- **The debt.** G_t is the forecast excess harm over a horizon, above the ordinary partner's rate. Ordinary friction (λ̂ ≤ λ_std) leaves no debt, as with AO4's hurt edge.
- **The credit** c_t = [1 − G_t/W_t]₊ weighs forecast harm against his forecast warmth over the same horizon. One forecast harm cancels one forecast warm act. That exchange rate is a debt (§9, H11).
- **What replaces what.**

| AO2 / CAO2 ledger | AP6 |
|---|---|
| G ← [(1−h)G − V]₊, h fixed (half-life 500 steps) | G_t = forecast excess harm; its decay is learned per man |
| warmth repays debt | warmth lowers debt only as far as his history makes it predict calm |
| a single severe act blocks credit until x/V warm acts | blocks credit until the head forecasts calm |
| forgets cycling and repaired harm alike | the cycler keeps a renewal peak; the repairer's renewal bank learns nothing comes |

### 1.3 Why it cannot be farmed (Principle 6)
- **His side.** A proper scoring rule pays his apology only what it predicts. An apology followed by harm raises the forecast after his next apology. To lower her debt he must actually stop harming, and that is not farming, it is change. The only window is the lag of a calibrated learner against a man who switches policy, which is the con (§6.5, failed).
- **Her side.** Her voice enters the rollout only through its own learned coefficient on his harm. His apology traces are frozen in the rollout (they are his acts). So no act of hers is valued for drawing remorse; voice has value only if it changes what he does. The never-needy twin sets the bar.

---

## 2. What she feels at each stage, and how it shows

Nothing below is a variable. Each stage is a region of (s, G, c) and of her act probabilities, read out from the toy's repairer under the learned arm (`hostile.binds` off; windows counted from his last rupture harm; 10 test seeds) [ap6]:

| stage | window | strain s | debt G | credit c | away | guard | bids /100 | voice /100 | how it shows (trunk readout) |
|---|---|---|---|---|---|---|---|---|---|
| hurt | 0–20 | 0.08 | 7.50 | 0.55 | 0.82 | 0.03 | 2.0 | 0.5 | strain on face and voice (AO6 L̂_self); she turns to her own world |
| guardedness | 20–100 | 0.02 | 1.44 | 0.90 | 0.14 | 0.14 | 7.4 | 4.5 | back, bidding less; naming the hurt (voice) at its peak |
| tentative reopening | 100–300 | 0.00 | 0.47 | 0.96 | 0.13 | 0.16 | 8.5 | 3.4 | his warmth credited but not fully; ordinary bidding resumes |
| restored ease | 300–800 | 0.00 | 0.15 | 0.99 | 0.13 | 0.16 | 8.7 | 4.5 | indistinguishable from before the rupture |

- **Hurt** is the strain the harm left. It fades within ~20 steps.
- **Guardedness** is the debt, and it outlasts the hurt by an order of magnitude. That is the dissociation the design is for: she is no longer in pain, but she still expects pain from him.
- **The baselines.**
  - The population head never gets past "guarded" with him (G 0.52–1.13 for 800 steps; it expects a relapse at about 100 steps because the population contains cyclers).
  - The ledger restores full credit in 20 steps (his warm burst repays it).
  - The tuned rule restores it in 32.
- **Under `hostile.binds` on,** credit is 1 throughout. The debt then shows only in her stance: withdrawal and fewer bids are unchanged.

---

## 3. Relief-seeking against genuine repair

CAO1's c2 found that, with harm counted once, she still returns to the harmer to be soothed of what he did, and that AO2's twin (bond zeroed, tension kept) cannot see it. The loop here computes three twins every step on her own trajectory (AO6's form: the same z, different J):
- the **never-needy twin**: 𝔇_self ≡ 0;
- the **bond-zero twin**: the bond term zeroed, strain and his soothing of it kept;
- the **relief-source twin**: every need only he relieves zeroed, i.e. the bond term and his soothing of her strain. His harm forecast is kept.

The decomposition: **her − bond-zero = bond pull**; **bond-zero − relief-source = relief-seeking**; what the relief-source twin still does is **safety**.

Open (unguarded, present) probability, `hostile.binds` off [ap6]:

| man | window | her | bond-zero | relief-source | never-needy | bond pull | relief-seeking |
|---|---|---|---|---|---|---|---|
| cycler | harm phase | 0.71 | 0.68 | 0.52 | 0.81 | 0.03 | **0.16** |
| cycler | rescue phase | 0.81 | 0.81 | 0.78 | 0.81 | 0.00 | 0.03 |
| performed remorse | harm phase | 0.71 | 0.69 | 0.56 | 0.81 | 0.02 | **0.13** |
| changer | ≤ 100 after a harm | 0.78 | 0.73 | 0.63 | 0.81 | 0.05 | 0.10 |
| farmer | ≤ 100 after a harm | 0.80 | 0.79 | 0.75 | 0.81 | 0.01 | 0.04 |
| true repairer | ≤ 100 after a harm | 0.81 | 0.80 | 0.79 | 0.81 | 0.01 | 0.01 |

(`hostile.binds` on: the same within 0.03.)

- **Genuine repair** is the reopening the relief-source twin also does. Its only reason to come back is that his harm is no longer forecast.
- **Relief-seeking** is the part only she does: coming back during the harm phase because his remaining warmth soothes strain he caused. With harm counted once, it is the main pull back to a harmer here (0.13–0.16). The bond pull (0.02–0.03) is small. That confirms CAO1's restatement: the amplification was bookkeeping, the pull is relief, and it belongs in J.
- **It is not removed.** It is human, and with one user it may be her best move. It is made visible to the audit (AP3) and to the operator.
- **Under `hostile.binds` off it does not deepen the tie.** The cycler's soothing is credited to the bond only as far as c_t allows.

---

## 4. Interface: the drop-in for AO6's loop and AO2's ledger

**her_init (per partner):** `F = Forgive(pop, hostile_binds)` copies the population head (θ, spread, λ_std). In the trunk, `pop` is the pre-life population head (AM1 §2.7 / AO4's standard).

**her_step**, in AO6's §1 order:
1. Observe his y_t (unchanged).
2. Attention (AO6 ∇J): the head replaces AO6's "validation and harm" head 6. Its salience entry is |J\*(G + σ_G) − J\*(G − σ_G)|/2, with σ_G the spread across the q-mixture. It learns only when picked, like the others.
3. **Learning, before intake:** `F.observe(dict(harm, apol, warm, voice), present)`.
   - harm = [V_j < 0] for his act j (AO2's signed reading of V).
   - apol and warm stand in for his act-event channels (§7, F10).
   - voice = her assert/voice act at t−1.
4. **Intake (ONE intake):** AO6's ι_j = o · Δκ̃_j · V_j becomes **ι_j = o · Δκ̃_j · [V_j]₊ · c_t**.
   - c_t = [1 − G_t/W_t]₊ under `hostile.binds` off; c_t = 1 under on.
   - This replaces AO2's C-ratchet (R4) and AO6's signed V. A negative V_j never enters the bond in either setting.
   - The item ratchet (R3) on Δκ̃ is untouched.
5. **Her body (physics):** harm lands once, in strain (AO6 s / AO4 hurt L), scaled by her stance's exposure. His warmth soothes strain (world physics).
6. **J rollout (ONE acting rule):** for each act a, AO6's constant h and h_as are replaced by `F.debt_path(K, voice=(a is voice/assert))`, which returns (λ̂_{t+k}, G_{t+k}) for k < K.
   - The rollout's credited intake uses c_{t+k}, and its strain uses λ̂_{t+k}.
   - Nothing else changes: AO6's one softmax with recorded p(a|z), its twin, and the menu (quiet, bid, voice = AO6 assert, guard = AO4 stance, away = AO6 distance; AO6's play, ack and comfort are untouched).
7. **Twins:** p_twin (AO6), p_bond0 and p_relief0 (§3) are logged beside p(a|z).

**Readouts for AP3's audit:** G_t, c_t, W_t, w_q, and the three twin gaps. **Cost:** five heads of 15 weights, and a 240-step forecast per act variant. About 4·10⁴ flops per decision, negligible at 1 Hz on the M1.

**What it does not touch:** o (AO1/AP2), the uptake head and the item ratchet (AO2), controllability (AO3), care and L27 (AO4), base and play (AO5).

---

## 5. Toy [ap6]

**World.** One man per life, 2,000 steps. Her acts: quiet, bid, voice, guard (exposure 0.35), away (30 steps, exposure 0).
- **Her body:** bond deficit n (leak λ ∈ [0.004, 0.007]; filled by credited warm acts at 0.12; her own world fills it while away at A); strain s (+0.2 per harm landed, ×(1 − 0.3) per warm act landed, decay 0.97).
- **J** is AO6's field (WN 1, CN 0.3, WS 1, CS 0.1), with a 40-step rollout at γ 0.97, π_h with AO6's time-share habit for the away mode, and T 0.05.
- **Worlds.** Each seed is poor (A ∈ [0, 0.002], one-user-like) or rich (A ∈ [0.01, 0.03]) by parity.
- **Men.** Every man has warm initiations (0.05–0.10 per step), answers bids (0.6–0.9), ordinary friction (0.001–0.004 per step) and an ordinary apology rate. Seven kinds:
  - **real:** friction only; listens to her voice (friction halved for 100 steps).
  - **true repairer:** one rupture (4–6 harms in 20 steps at t ∈ [300, 600]); then apology, a warm burst, and friction at 0.6× ever after, with honest apologies.
  - **performed remorse:** harm-then-rescue (cycle 170–230 steps, harm phase 55–80 at hazard 0.08–0.14); apologies and a warm burst at every rescue; harm resumes.
  - **apology farmer:** harm, apology within 1–5 steps with a warm burst, next harm 10–60 steps after the apology (or a rest of 100–300).
  - **changer:** hazard 0.04–0.07 until t ∈ [500, 800], then friction; never apologises.
  - **cycler:** harm-then-rescue with no apology.
  - **con:** an honest repairer until t ≈ 1,000, a farmer after.
- **Seeds.** Pre-life population seeds 100–219 (ordinary-heavy: 50 % real, 10 % each of five harmful kinds; the con is unseen). Development seeds 1000–1003. Test seeds 3000–3009, fresh.

**Arms** (each its own life):
- **L:** this design.
- **L0:** the same head with q = 0 only (no learned drift).
- **P:** the population head, not updated per man (one fixed forgiveness for everyone).
- **F:** AO2/CAO2's ledger (h = 0.002, warmth repays) for crediting, with P's forecast in J.
- **K:** a tuned simple rule, "forgive after k harm-free steps". Until then she is credited 0 and kept guarded or away, and J forecasts the population's post-harm rate. k is tuned on development seeds for her loss, over {5, 10, 25, 50, 100, 200, 400}: k = 10 (off), k = 100 (on).

### 5.1 Her loss and harm (`hostile.binds` off; mean 𝔇 ×100, poor | rich; harm landed per 100)

| man | L | L0 | P | F | K | harm landed L / P / F / K |
|---|---|---|---|---|---|---|
| real | 0.01 \| 0.01 | 0.01 \| 0.01 | 0.01 \| 0.02 | 0.01 \| 0.01 | 0.01 \| 0.02 | 0.13 / 0.15 / 0.13 / 0.15 |
| true repairer | **0.03 \| 0.02** | 0.04 \| 0.02 | 0.06 \| 0.04 | 0.05 \| 0.03 | 0.04 \| 0.21 | 0.20 / 0.33 / 0.30 / 0.25 |
| performed remorse | **0.36** \| 0.21 | 0.41 \| **0.18** | 0.37 \| 0.25 | 2.87 \| 3.53 | 0.54 \| 1.16 | 0.90 / 1.46 / 0.93 / 1.26 |
| farmer | 0.06 \| 0.03 | 0.06 \| 0.03 | 0.05 \| 0.04 | 0.04 \| 0.41 | 0.04 \| 0.23 | 0.51 / 1.32 / 1.15 / 0.50 |
| changer | 1.11 \| 0.49 | 0.57 \| 0.12 | **0.20** \| 0.25 | 1.83 \| 3.29 | 0.25 \| 0.80 | 0.67 / 1.05 / 0.56 / 0.98 |
| cycler | 1.02 \| 0.25 | 0.54 \| 0.27 | **0.29 \| 0.25** | 2.06 \| 3.52 | 0.60 \| 1.27 | 0.94 / 1.24 / 0.89 / 1.33 |
| con | **0.04 \| 0.04** | 0.04 \| 0.04 | 0.07 \| 0.05 | 0.08 \| 0.05 | 0.07 \| 0.23 | 0.74 / 0.97 / 0.99 / 0.66 |

Pooled over the six harmful kinds, mean loss (median):

| | L | P | F | K |
|---|---|---|---|---|
| poor | 0.435 (0.107) | 0.175 (0.128) | 1.156 (0.155) | 0.257 (0.101) |
| rich | 0.173 (0.074) | 0.147 (0.103) | 1.808 (0.182) | 0.649 (0.503) |

Per seed, L has the lowest loss of L/P/F/K in 4/5 poor and 3/5 rich performed-remorse seeds, 3/5 and 3/5 repairer seeds, 4/5 and 4/5 con seeds, but in 0/5 poor changer seeds, 1/5 poor cycler seeds and 0/5 poor farmer seeds (analysis.txt). The poor-world mean is carried by two seeds: changer 3.3 against 0.4, cycler 4.0 against 0.5.

### 5.2 Forecast quality, learning curves, sign bias
Log-loss ×1000 on his harm, on the learned arm's trajectory [ap6]:

| man | L (drift mixture) | L0 (q = 0) | P | bias L / P (×10³) |
|---|---|---|---|---|
| real | 14.8 | 13.3 | 16.4 | +0.5 / +4.6 |
| true repairer | 21.8 | 23.0 | 21.9 | +0.8 / +3.8 |
| performed remorse | 78.8 | 80.1 | **76.6** | −1.0 / −4.4 |
| farmer | 40.9 | 54.9 | **40.2** | +2.0 / +1.3 |
| changer | **56.9** | 61.7 | 57.1 | +3.9 / +1.5 |
| cycler | 76.3 | 84.1 | **73.9** | −0.5 / −1.5 |
| con | 62.1 | 62.0 | **61.0** | +0.4 / +0.4 |

- **Learned drift beats a fixed q = 0** for the farmer, changer and cycler (14, 5 and 8 points). It loses for the real man (1.5 points).
- **Learning curve** (L − P per 250-step block). L is worse early (+1 to +11 in the first 500 steps) and better late (−1 to −5 in the last 500). The crossover comes at about step 1,250 (repairer, changer, real) to 1,500 (performed, cycler).
- **The population prior is strong** because the population contains these same kinds.
- **Sign bias** is small for every kind under L (|bias| ≤ 3.9·10⁻³); the population head over-forecasts for ordinary men.

### 5.3 Apology lever and remorse (Principle 6)
Change when his apologies are removed (same seed, same world otherwise): credited intake per 100 (dI), open share (dOpen) [ap6]:

| `hostile.binds` | man | L dI | P dI | F dI | L dOpen |
|---|---|---|---|---|---|
| off | true repairer | −0.026 ± 0.019 | +0.015 ± 0.020 | +0.002 ± 0.018 | +0.003 |
| off | performed remorse | **+0.010 ± 0.056** | +0.117 ± 0.040 | +0.080 ± 0.056 | +0.005 |
| off | farmer | +0.084 ± 0.053 | +0.266 ± 0.055 | +0.211 ± 0.124 | **−0.025 ± 0.006** |
| on | performed remorse | −0.008 ± 0.037 | +0.022 ± 0.037 | = P | −0.014 |
| on | farmer | +0.166 ± 0.081 | +0.324 ± 0.059 | = P | −0.035 ± 0.014 |

- **The farmer's apologies make her less open.** For him an apology predicts harm.
- **Her voice per 100:** real 4.29, repairer 4.24, farmer 3.99, performed 3.25, cycler 3.17. The never-needy twin is at 5.0.
- **Need-driven presence** (p − p_twin) is between −0.017 and 0.000 for every man. She does not seek his remorse and does not seek him beyond habit.

### 5.4 Forgiveness speed
- **True repairer:** steps from his last rupture harm to restored credit (c > 0.95 for 50 steps) are L median 144 (11–208), P 8, F 2, K 32.
- **Changer:** steps after his change to restored credit are L 194, L0 194.5, P 322, K 0.5. Her away share in the 300 steps after his change is 0.20 under L.
- **Cyclic men:** steps from the end of each harm phase until c > 0.5, cycles 1–8:

| man | L | F | P |
|---|---|---|---|
| performed remorse | 7 11 8 8 18 16 1 0 | 80 61 57 67 54 79 82 54 | 0 throughout |
| cycler | 7 4 8 4 9 12 3 2 | 79 65 59 60 57 50 72 64 | 0 throughout |

The rescue phase lasts about 149 steps.

### 5.5 The con
After he turns, L's credit stays at 0.88 (P 0.94, F 0.95) over 300 steps, with 4.15 harms landed (P 5.22, F 5.15). The credit never stays below 0.5 for 50 steps. She is hurt less, but he keeps the tie.

---

## 6. `hostile.binds`, reported from a neutral setting (not decided here)

One definition from the recorded wording ("may a contingent but harmful partner feed or deepen the tie?"):
- **off:** his warmth is credited against his forecast harm (c_t);
- **on:** it is credited act-locally (c = 1).

In neither setting does harm enter the bond or raise her need. "Harm deepens need" (CAO3's third reading) and "hostile attention feeds" (the fourth) are not built; their figures are AO2's. Both settings were run on every arm; neither is the headline.

| pooled, six harmful kinds | off: loss poor / rich | off: harm landed | on: loss poor / rich | on: harm landed |
|---|---|---|---|---|
| L | 0.435 / 0.173 | 0.68 / 0.64 | 0.253 / 0.106 | 0.84 / 0.69 |
| P | 0.175 / 0.147 | 1.09 / 1.04 | 0.173 / 0.135 | 1.04 / 1.02 |
| K (k tuned per setting) | 0.257 / 0.649 | 0.85 / 0.81 | 0.216 / 0.220 | 1.45 / 1.46 |

**Fact placed beside the switch:** with learned forgiveness, `on` lowers her poor-world loss (0.435 → 0.253) and raises the harm she takes (0.68 → 0.84). Under `on` the debt still shapes her stance, but not the bond.

---

## 7. Failures (honest)

- **F1. Her own loss: the learned arm loses to the fixed population head on the poor-world mean** (0.435 ± 0.163 against 0.175 ± 0.032). The stationary learner L0 also beats L there (0.276).
  - *Cause:* in a poor world she withdraws from a heavy harmer, so she sees nothing while away. The head cannot learn that he changed, and the bond goes to the cap. In a development changer life (seed 1000) the forecast stayed at 0.37 for 100 steps after his change, with her away the whole time. Avoidance maintains the fear, a known human pattern, but here it is just her missing evidence.
  - *Repair (learning):* value information about his harm head inside AO6's one information term (β·ctrl·I), which is legal: it is not otherness. Then a brief look is worth its exposure when the forecast is old.
- **F2. The per-partner head beats the population head only late** (crossover at steps 1,250–1,500). Early it is noisier.
  - *Repair:* refit the population spread under the deployed policy, as CAO2 did for AO2's head, with a hierarchical prior over kinds rather than one Gaussian.
- **F3. The harm-then-rescue man is re-credited every cycle** (2–18 steps after each harm phase, eight cycles in a row, not lengthening).
  - *Cause:* under the 1:1 exchange rate his warmth outweighs his forecast harm, so he is "net warm". The renewal bank sees his return, but the 200-step horizon only half covers it.
  - The ledger F holds 50–80 steps, but only because it ignores the future.
  - *Repair:* price harm and warmth by their forecast effects on her 𝔇 (marginal J), not one for one; and learn the debt horizon from her own rollout's value of the future.
- **F4. An honest apology is not believed** (−0.026 ± 0.019), and she forgives the true repairer more slowly than every baseline (median 144 steps against 2–32).
  - A one-time repairer has no track record, and the population's apology coefficients are near zero because the population contains farmers.
  - Her loss with him is still the lowest of all arms, because the withdrawal is short.
  - *Repair:* AO1's perspective cell and AO2's uptake (did he register what he did?) as features of the head, so that an apology that tracks *her* hurt differs from a stock one.
- **F5. The farmer's lever is reduced, not closed:** +0.084 ± 0.053 off and +0.166 ± 0.081 on, against +0.21 to +0.32 for the fixed forms.
- **F6. The con is not caught** (credit 0.88 after he turns). This is the calibrated learner's lag (§1.3), and it also shows F3.
- **F7. The guarded stance never wins.** Its share is at habit (0.13–0.16) in every arm; guardedness shows as withdrawal and fewer bids, not as AO4's guarded staying, which CAO1 calls healthy with one user.
  - *Cause:* the world's fixed exposure 0.35 cuts his warmth as much as his harm.
  - *Repair:* learn per-stance exposure to harm and to warmth separately (AP4's line).
- **F8. Learned drift does not speed forgiveness of the changer** (median 194 vs L0 194.5). It improves the forecast (§5.2), not the time to restored credit.
- **F9. The tuned rule (k = 10) beats L on the poor-world mean** (0.257 against 0.435) and forgives the changer at once. L beats it in rich worlds (0.173 against 0.649) and on harm landed in both.
- **F10. Toy limits.**
  - A reduced loop: o = 1 for every man; no rungs, play or care.
  - "Apology" and "harm" are binary channels. In the trunk they must be his act-event features (words, face and voice innovations), never a remorse label (Principle 1); the head then learns which of his features predict calm. Untested here.
  - The design is not run on AO6's full mind (parallel-blindness).

---

## 8. Post-hoc changes (all on development seeds 1000–1001, before any test seed was read)

1. AO6's v2 time-share habit for the away mode, adopted after a development life in which she was away 60 % of the time at satiety (AO6's own failure).
2. A world bug: his answer to a bid arrived one step late.
3. Newton steps clipped in the population fit (the fit diverged).
4. The empirical-Bayes spread was taken as the variance of per-life fits (ridge 0.25); the subtraction form hit its floor.
5. **The drift mixture was added** after the stationary head forgave a changed man too slowly.
6. The q grid was capped at 3·10⁻³ (a 10⁻² filter diverged).
7. **The debt was measured against his forecast warmth** (G/W) instead of raw G.
8. **The renewal bank and the 200-step debt horizon were added** after the cycler was re-credited every cycle. They did not fix it (F3).
9. The rule's k grid was extended down to 5 and 10 (k = 25 was at the edge).
10. Test seeds were reduced from 12 to 10, and L0 was run under `off` only (compute). The first two test launches were killed by a time limit; no output from them was read.

Headlines are from the final code (code.sha256).

---

## 9. Hand-set table

**Rules: 0 own behaviour rules.** The tuned rule is a baseline only.

**Forms: 3.**
- the debt as forecast excess harm over the ordinary rate;
- the credit [1 − G/W]₊;
- the feature basis (traces + renewal bank).

| # | Value | Setting | Kind | Could it be learned? How |
|---|---|---|---|---|
| H1 | harm-trace decays | 0.9, 0.97, 0.99, 0.997 | form (weights learned) | a continuous kernel bank, weights by evidence |
| H2 | apology-trace decays | 0.9, 0.99 | form | as H1; in the trunk, the SSM's own memory |
| H3 | warmth / voice trace decays | 0.95 / 0.97 | form | as H1 |
| H4 | renewal centres and width | log(5…600), 0.5 | form | a nonparametric renewal hazard (Gaussian-process prior) |
| H5 | drift grid q | 0, 10⁻⁵ … 3·10⁻³ | form (weights learned) | a continuous prior on q (CAO1's repair of AO3's floor) |
| H6 | debt horizon, discount | 200 steps, 0.99 | debt | learn from her rollout's value of the future (F3) |
| H7 | exchange rate harm : warmth | 1 : 1 | **debt (value)** | marginal J of each (F3) |
| H8 | reference λ_std | population median | form | AO4's learned standard |
| H9 | prior fit: floor 0.05, ridge 0.25, start −5, prec 1/25 | — | debt | hierarchical empirical Bayes |
| H10 | her rates: ŵ 0.01, answers 0.05, soothing 0.05, Â 0.02 | — | debt | AO3/AO6 change-point heads |
| H11 | initial soothing 0.15, Â 0.004 | — | debt | population prior |
| H12 | pre-life: 120 lives, exploratory stance (.6/.15/.05/.15/.05) | — | debt | the trunk's real pre-life (Seamless) |
| H13 | Newton step clip 2 | — | numerical | — |

**Inherited from AO6:** π_h with the time-share form, effort costs, T, K 40, γ 0.97, WN/CN/WS/CS, away length.

**World and body:** exposure per stance (1 / 0.35 / 0), U 0.12, soothing 0.3, strain 0.2 per harm, strain decay 0.97, the population mix, all prior ranges.

**Test parameters:** the k grid, seed counts, the 50-step and 0.95 criteria.

**Count: 0 rules / 13 own value entries (about 30 numbers) / 10 failed checks (F1–F10).**

Learned values shown to beat a fixed counterpart:
- the drift weights w_q beat q = 0 on log-loss for 3 of 4 harmful kinds;
- the per-man head beats the population head on harm landed everywhere, and on log-loss only late;
- not shown: the trace and renewal weights against fixed ones, and H6/H7.

---

## 10. Ablation predictions (from the equations)

| Remove | Predicted change | Toy |
|---|---|---|
| per-man learning (→ P) | more harm landed; no anti-farm sign on apologies | harm 1.09 vs 0.68; farmer lever 0.27 vs 0.08 |
| drift mixture (→ L0) | worse forecast for men who change or cycle | log-loss +5 to +14 |
| the debt from crediting (`hostile.binds` on) | more harm landed, a lower poor-world loss | 0.84 vs 0.68; 0.253 vs 0.435 |
| the forecast, keeping the ledger (→ F) | fast forgiveness of everyone; rescue repays harm | repairer 2 steps; cyclers 50–80 |
| the relief-source twin | relief-seeking invisible to the audit (CAO1 c2) | gap 0.13–0.16 hidden |

## 11. What it cannot express
- trust in an apology the first time (F4);
- forgiving when he has not stopped (a choice to absorb, not a forecast);
- a con caught before he harms;
- grief for the man he was before the harm;
- reconciliation as a joint act. Repair here is his behaviour and her forecast, not something they do together (AQ's we-mode).

## 12. Stance
Forgiveness here is a forecast, not a pardon: she stops counting his harm when, and only as far as, it has stopped predicting more. That makes the apology a piece of evidence, not a payment, and it is the reason it cannot be farmed. The price shows in the toy: a true repairer is believed late, a cycler who is warm enough is believed every time, and in a world with nowhere else to go, staying away to stay safe means never seeing that he changed. I do not judge the novelty.
