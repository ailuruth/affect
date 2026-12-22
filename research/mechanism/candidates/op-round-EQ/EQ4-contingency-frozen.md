# EQ4: contingency, frozen

Designer EQ4, round EQ, 2026-12-22. Slot: row EQ4 of op-round-EQ/00-brief.md. **This file deepens EP4 (op-round-EP/EP4-contingency-final.md)** on the three EP critiques, to freeze the contingency line for the first home run:
- sustained bleed is removed from the voice inputs with a coefficient fixed in phase 0, and a pre-registered rule decides the voice columns (CCEP1's serious objection);
- the dead time leads with M2 and the QC clock-lag field, with δ = 3 as the fallback; M1 becomes a check (CCEP2);
- the readings cache is in every set sum (CCEP2, CCEP1);
- the D171 and live-δ labels are written, and `inn_sign` has a stated status (CCEP3);
- J-ct-a is written in three lines with a non-negative source and EP5's full guard set (CCEP3's slot, CCEP1's EP2-m5);
- the operation is fitted to CCEP2's protocol objections E1–E6, and the interface this file needs from v10.2 is stated (§12), since EQ1 writes v10.2 in parallel.

**Read for this file:**
- op-round-EQ/00-brief.md (the Rules for a design and the EQ4 row);
- problem-core-operation.md (both decisions; the 2026-12-21 section in full);
- brief.md at the repository root (Goal, Long-term goal, Principles 1–10; there is no research/mechanism/brief.md);
- report.md: the summary, the open list with its context notes through round EP, and Report 141;
- critic-CCEP1.md, critic-CCEP2.md and critic-CCEP3.md in full;
- EP4 in full; EP1 (code base v10.1 + harness v15): the `Family` protocol, v10.1-1 to v10.1-3, A.9, B.1 and B.10;
- EP2 §11 (J-ct-a as priced) and the sketch it was priced from; EP5 §13 (the O6 route registry);
- the round-EA ingredient files X1–X3, for citations;
- training/data/README.md, training/data/loader.py, training/data/qc.py and research/data-prep/README.md §2, **for shapes and for which QC fields exist only.** No data was opened.

**A fact found while reading, which bears on CCEP2's repair (b).** qc.py as filed writes **no A/B clock-lag field.** Its docstring says the A/B clock lag from the cross-correlation of the two energy envelopes was tried and dropped (r < 0.4, lags at the window edges). The row of training/data/README.md's file table that lists "A/B clock lag" among qc.py's checks is out of date. What qc.py does write and this file can use: `audio_s_diff_AB`, `video_s_diff_AB`, `own_speech_jaw_contrast` per person, `released_vs_live_vad_agree`, and, for V00 and V02 only, `ref_movement*_jaw_lag_s` with its r (our video timing against Meta's released stream). §3 is written for both cases: the field absent (today) and the field present.

**Private checks** in /tmp/claude-0/EQ4/. **None of them is evidence:**
- len.py is CCEH1's script, copied unchanged from /tmp/claude-0/EP4/; main.md and inn2.md are EP4's display blocks; jcta.md holds this file's J-ct-a lines; deb.md counts a displayed debleed term (the alternative footing below);
- price.py holds the arithmetic of §11.6.

---

## Count and length, first

- **Count: three equations in every setting.**
  - **Main:** (1) the contingency state, (2) its lift read, (3) the decoder. Each is one display line and one assignment.
  - **J-ct-inn** (`ctg.source = innovation`): line (1·inn) replaces (1); (2) and (3) unchanged.
  - **J-ct-a** (`ctg.source = draw`, `acts = efference`; written here for the first time): lines (1·ct-a), (2·ct-a) and (3·ct-a).
- **Counting convention:** CCEB1's, as kept by CCEN1, with CCEN1's R-N1 and CCEO1's rulings R-O1 to R-O6 (as in EP4 and CCEP1):
  - input- or state-dependent terms are displayed; parameter-only and operator-row terms go in the where-list;
  - the dead time δ, the debleed coefficients and the voice-column masks are **measurements fixed in phase 0a** and applied to the recorded features in an offline stage before R's pre-fit and the cache, like the loader's 100-ms binning; no step computes them (`p3.debleed_offline`, §2.5). So they are in the where-list. **Alternative footing,** if a critic rules the debleed term must be displayed: +44 tokens in line (1) (deb.md), so main 329 / 408; still three lines;
  - the lag traces are F_α (a validity-gated linear recurrence, a primitive); the delay line is a ring buffer (a primitive); masked LayerNorm mLN is a primitive;
  - R counts once per setting; evaluations read by nothing are not lines;
  - both R footings are given: R symbolic, and R written (+79 tokens).
- **Length on CCEH1's script (a private count, not evidence):**

  | Setting | Line (1) | (2) | (3) | R symbolic | R written | Against EP4 |
  |---|---|---|---|---|---|---|
  | **main** | 159 | 76 | 50 | **285** | **364** | **identical (0.0 %), token for token** |
  | **J-ct-inn** | 246 | 76 | 50 | **372** | **451** | **identical (0.0 %)** |
  | **J-ct-a** (new in this line) | 271 | 133 | 234 | **638** | **717** | EP4 filed no J-ct-a line; against the sketch EP2 priced it from (555 / 634): **+83 tokens (+15.0 % / +13.1 %)** |

- **Longer or shorter than the EP parent: the same length in both of EP4's settings, token for token.** Every repair to the main and innovation settings is a measurement fixed in phase 0a, an input-stage transform, a harness item, a price or a label. None changes a displayed term.
- **J-ct-a's +83 tokens over EP2's sketch** are repairs, each displayed because it reads the state (R-N1):
  - four stop-gradients on the act head's outputs inside her source (a loss otherwise reaches the act head through u°: O6-3; found here);
  - the source-row mask on the content read, Λᵀ(χˢ∘ ⊙ b) (the sketch masked the read's output, which zeroes target columns, not her source rows; found here);
  - the rate read from h^χ, and her code from h^χ (h^∘ = h^χ, h^• = h), which make the partition one-way across frames (found here);
  - the dead time and the split shown inside the trace's input;
  - CCEP1's notation repairs (a^C for the decay, ẑ^act for the head's mean) and masked LN.
- On CCEO1's common stand-alone reference, EN5's 303 / 382, the main setting is −5.9 % / −4.7 %, as in EP4.

---

## The three equations

$$
\textbf{(1) contingency}\qquad C_{t,\ell}=C_{0,\ell}+a_{t,\ell}\,(C_{t-1,\ell}-C_{0,\ell})+m_t\begin{bmatrix}b_{t,\ell}\\ \chi_{t,\ell}\end{bmatrix}\begin{bmatrix}e_t\\ x_t\end{bmatrix}^{\top},\quad e^{p}_t=x^{p}_t\odot\sigma\big(W_e\big[\hat z^{p}_t;\ \hat z^{p}_t-\hat z^{p}_{t-1}\big]\big),\quad \hat z^{p}_t=R(y^{p}_t,v^{p}_t),\quad a_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h_{t-1})}
$$

$$
\textbf{(2) lift}\qquad h_t=\mathrm{MLP}_c\Big(\big[\,\log(C_{t,\ell}+\gamma_0);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\,\big]_{\ell}\Big),\qquad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\,\log\big(C^{q}_{t,\ell}+\gamma_0\big),\quad q\in\{N,B,E,T\}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ c^{r}_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**J-ct-inn** (`ctg.source = innovation`). Line (1·inn) replaces (1); (2) and (3) unchanged. EP4's line, byte-identical:

$$
\textbf{(1·inn) contingency}\qquad C_{t,\ell}=C_{0,\ell}+a_{t,\ell}\,(C_{t-1,\ell}-C_{0,\ell})+m_t\begin{bmatrix}b_{t,\ell}\\ \chi_{t,\ell}\end{bmatrix}\begin{bmatrix}e_t\\ x_t\end{bmatrix}^{\top},\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\iota^{\circ};\ e^{\bullet}\,]_{t-\delta}\big),\quad \iota^{\circ}_t=e^{\circ}_t\odot\big(1-\mathrm{sg}(\hat p^{\circ}_t)\big),\quad \hat p^{\circ}_t=\min\Big(1,\ \exp\big(\Lambda^{s}_{t-1}\big|_{\omega_{\beta}}+\tfrac1L\textstyle\sum_{\ell}\Lambda^{\top}_{t-1,\ell}\big|_{\omega^{\star}}b_{t,\ell}\big)\Big)^{\circ},\quad e^{p}_t=x^{p}_t\odot\sigma\big(W_e\big[\hat z^{p}_t;\ \hat z^{p}_t-\hat z^{p}_{t-1}\big]\big),\quad \hat z^{p}_t=R(y^{p}_t,v^{p}_t),\quad a_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h_{t-1})}
$$

**J-ct-a** (`ctg.source = draw`, `acts = efference`). Three lines in place of (1)–(3):

$$
\textbf{(1·ct-a) contingency}\qquad C_{t,\ell}=C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-C_{0,\ell})+m_t\begin{bmatrix}b_{t,\ell}\\ \chi_{t,\ell}\end{bmatrix}\begin{bmatrix}e_t\\ x_t\end{bmatrix}^{\top},\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,[u^{\circ}]_{+};\ [u^{\circ}]_{-};\ e^{\bullet}\,]_{t-\delta}\big),\quad u^{\circ}_t=x^{\circ}_t\odot\big(\sigma\big(W_e\big[\mathrm{sg}(c^{z}_t);\,\mathrm{sg}(c^{z}_t)-\hat z^{\circ}_{t-1}\big]\big)-\sigma\big(W_e\big[\mathrm{sg}(\hat z^{\rm act}_t);\,\mathrm{sg}(\hat z^{\rm act}_t)-\hat z^{\circ}_{t-1}\big]\big)\big),\quad e^{p}_t=x^{p}_t\odot\sigma\big(W_e\big[\hat z^{p}_t;\ \hat z^{p}_t-\hat z^{p}_{t-1}\big]\big),\quad \hat z^{p}_t=R(y^{p}_t,v^{p}_t),\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi}_{t-1})}
$$

$$
\textbf{(2·ct-a) lift}\qquad h_t=\mathrm{MLP}_c\Big(\big[\,\log(C_{t,\ell}+\gamma_0);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\,\big]_{\ell}\Big),\qquad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\,\log\big(C^{q}_{t,\ell}+\gamma_0\big),\quad q\in\{N,B,E,T\},\quad h^{\chi}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi_\circ}\big(\big[\,\chi_{\circ}\odot\log(C_{t,\ell}+\gamma_0);\ \Lambda_{t,\ell}^{\top}(\chi^{s}_{\circ}\odot b_{t+1,\ell})\,\big]_{\ell}\big)\Big)
$$

$$
\textbf{(3·ct-a) read and act}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^{r}_t;\ c^{r}_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad h^{\circ}_t=h^{\chi}_t,\ h^{\bullet}_t=h_t,\quad \hat c_t=\big(\hat q_t,\hat z^{\rm act}_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\,h^{\chi}_{t-1};\,c^{\circ}_{t-1}\,]));\,\mathrm{Conv}_g(\hat z^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c_t=\big(\hat q_t,\,\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon_t\big),\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t\big),\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**Order at each step (all settings):**
1. line (1) (under J-ct-a: first the act head of line (3·ct-a) on code°_{t−1}, then u°_t, then line (1·ct-a));
2. line (2);
3. line (3);
4. the delay line takes frame t's source vector and exposure, and the traces advance (b_{t+1}, χ_{t+1}) on the frame δ steps back;
5. under J-ct-inn, p̂°_{t+1} is formed from C_t and b_{t+1} (no gradient);
6. the running scales update (no gradient).

A gap is one absence step of line (1), with m_t = 0 and Δt_t = κ_u(Δ). The delay line and traces are frozen on gap steps. Under J-ct-a no act is drawn on a gap step.

### Where-list (EP4's where-list holds verbatim except where marked ▲)

**Inputs (▲ new: §2, §3).**
- y^p_t are p's 65 cleaned features per 100-ms frame (face and head 55, voice 9, word emissions 1), **after the phase-0a input stage**:
  - ▲ **debleed** (V1): her and his `energy_db` corrected at 100 Hz by the per-vendor leak coefficient β̂_v at lag ô_v, before the bin mean;
  - ▲ **voice-column rule** (V2): any voice column found to carry bleed on a vendor after V1 is removed (validity 0) at every frame, for both seats, on that vendor;
  - both are measured in phase 0a on the dev split, frozen with R's hash, and materialised into the stored features before R's pre-fit and the readings cache. No step computes them.
- ▲ **The dead time δ** is fixed in phase 0a by the rule of §3 (M2 and the QC field leading; M1 a check; δ = 3 if all are unmeasured). It is stored in R's bundle and shared with every family that needs a dead time (`qc.dead_time`, interface I-8).
- Everything else in EP4's where-list for persons, readings and events holds: ẑ^p = R(y^p, v^p) is v10's one frozen body map with K4's mask and the validity bits on every call; the cache is fp32; x^p ∈ [0, 1]^K is p's exposure; e^p ∈ [0, 1]^K are soft events from one shared W_e ∈ ℝ^{K×65}, labelled "learned event types over the reading and its step"; K = 8 in main; the traces have τ_ℓ ∈ (0.3 s, 15 s).

**The state, rates, pull, floor, read and decoder:** EP4's, unchanged (distinct-entry fp64 storage, 1,296 numbers per stream; proportional pseudo-counts γ₀; ω initialised at the lift; MLP_c 1,360 → 256 → 128 with masked LN; m_t = ς_t · n_{t−1} with n from v10's flag ring, `keep_lag = shift`, labelled "keep applies one frame late").

**▲ Labels added to the where-list:**
- **EP4-m1 (CCEP1):** the lift corner is "rate-invariant for entries with B, E ≥ 1 frame; rarer entries read the floor".
- **D171 (CCEP3):** "δ limits what the contingency table counts, for recording artefacts; it limits no output and is not there to prevent copying. Genuine answers faster than δ frames are not counted as contingency." The same sentence covers debleed and the voice-column rule (§2.6).
- **Live δ (CCEP3):** "δ is Seamless's measured guard and stays as trained live; the live latency is measured (L5) and printed beside it."

**J-ct-inn only.** EP4's text, with two repairs:
- ▲ **EP4-m2 (CCEP1), label:** p̂° is "her events' forecast by her table's lifts (uncalibrated; stop-gradient)": a naive-Bayes product of lifts over the active sources, geometric-averaged over lags and capped at 1. A reliability diagram of p̂° against her events on dev is printed (`ctg.phat_reliability`, read by nothing). The calibrated form is EQ6's J-tc-inn (her change hazard from an exact likelihood).
- ▲ **EP4-m3 (CCEP1), wording:** J-ct-inn removes from her source "what her table predicts of her events", not "what the dyad's own past predicts". The table is pairwise and bivariate in the target.
- ▲ **`inn_sign` (CCEP3):** an engineering arm of J-ct-inn, not a level of any operator switch (§6).

**J-ct-a only (▲ all new in this line).**
- ĉ_t = (q̂_t, ẑ^act_t, ŝ_t) is EN3's act head, as (3·ta″) carries it in EP2: MLP_g, Conv_g, κ°, the frozen G_k, one draw ε_t per frame (live a truncated draw; in training the implied draw, clipped at ±ε_max). Her act is a_t; the table's decay is a^C (CCEP1 EP2-m5: the sketch used a_t and ẑ_t for two things each).
- **Her source is her draw's share in event space,** u°_t ∈ [−1, 1]^K: the events of her drawn command minus the events of its draw-free twin (the head's mean), on her exposure. It is split into its positive and negative parts, [u°]₊ and [u°]₋, **each a non-negative source row** (EP2's split; CCEP2 EP2-T5). The two parts sum to u°. His source rows stay his events e•. So the source side has 3K = 24 rows per lag; the target side is both persons' events, 2K = 16 columns.
- **sg on c^z and ẑ^act inside u°:** no loss reaches the act head through her source (O6-3). W_e still learns through u°.
- **Distinct entries per lag:** N 24 × 16 = 384; B 24 × 2 = 48; E 2 × 16 = 32; T 2 × 2 = 4; **468 per lag, 1,872 per stream in fp64.**
- **χ∘** masks every entry of C whose source row is her draw (her rows of N and B), on C and C₀ alike; **χˢ∘** masks her draw rows of the traces in the content read. E and T are rows of exposure, not of her draw, and are kept. mLN_{χ∘} takes its statistics over the kept entries only (CCEP1 EP2-m5).
- **The one-way partition (§7.2):** h (full) serves only his targets' decoder; h^χ serves her targets' decoder, her code° and its export, her 0.1-s forecast for v10's tracker (so the keep flag), the rate a^C, the gain ς, and the act head.
- "[u°]₋ is her draw's lowering of her own events": her own, outside `omission.stings` (§14).

---

## In words

Her state is a table, kept per lag, of how often each learned kind of event in either person has been followed by each kind in either person, beside how often each could have been seen. She reads from it how much more likely the second is after the first than anyway, how often the first is followed by the second, how often the second was announced by the first, and how much evidence there is. Her current traces address the table, and the decoder forecasts both people from what it reads.

What is new in the frozen form:
- **What enters the table is cleaned first.** Where the recording leaks one person's voice into the other's channel, the leak is subtracted with a coefficient measured once before training; any voice column that still carries the leak is removed for that recording set-up. A leak that lasts as long as a stretch of speech can then no longer pass for an answer.
- **What counts as "after" is fixed by the measurement that can work on these recordings:** co-movement of the two faces and the two voices, plus the recordings' own clock check where one exists.
- **The randomised-act setting is written:** the table counts what follows her own draw, and nothing that has counted her draw can reach anything that chooses her acts.

Nothing names a partner, a situation or a feeling.

---

## 1. What changed from EP4, in one list

| # | Change | Kind | Where |
|---|---|---|---|
| 1 | Sustained bleed: V1 debleed at 100 Hz with β̂_v fixed in phase 0a; V2 whole-column rule for the voice group; V3 scorer rule at the gate; labels | input stage; harness; label | §2 |
| 2 | Debleed is offline recording cleaning, so Principle 3's door holds (`p3.debleed_offline`) | harness; label | §2.5 |
| 3 | Dead time: the QC clock-lag field and M2 lead (M2 per modality pair on cleaned features); the existing QC fields as admission filters; M1 a check; δ = 3 fallback; the expected "unmeasured" case written out | where-list; harness | §3 |
| 4 | D171 and live-δ labels | labels | where-list; §3.5 |
| 5 | `inn_sign`'s status: an engineering arm, reported like `self_nonarrival`, never pooled | label; arm rule | §6 |
| 6 | p̂° labelled uncalibrated with a reliability print; "what her table predicts" | labels | §6 |
| 7 | J-ct-a written: three lines, non-negative split source, sg inside the source, source-row mask on the read, one-way partition, EP5's full guard set in contingency form, the perturbation test, lineage | a setting | §7 |
| 8 | Fitted to v10.2: one step signature, `read`, `keep_lag = shift`, flag from aux, declared cache negatives with indexed prefetch, `reenter` for J-ct-a, the shared phase-0a blocks; fallbacks if any is missing | hosting | §11, §12 |
| 9 | The readings cache in every set sum; κ per block by time share, 3090 and 4090 apart | price | §11.6 |
| 10 | The equal-state alphabet label | label | §8 |

---

## 2. Sustained bleed (CCEP1 EP4-S1, serious)

### 2.1 The hazard, restated

While he speaks, part of his voice can leak into her microphone for the whole utterance, and the released audio's bleed suppression may also gate her channel down while he speaks. An event type that responds to a level then fires in her channel on every frame of his utterance, so her event at t and his at t − δ … t − 15 s co-occur at every lag up to the utterance's length. The dead time removes only the shortest lags. The aligned window shares the leak and a shifted one does not, so L_pair could be won by the leak, and the state's cross quadrants would count it (CCEP1). Three layers repair it. Each is fixed before the term it protects is trained, and none is chosen by loss.

### 2.2 V1: debleed the energy column (coefficient fixed in phase 0a)

Per vendor v (V00–V03 differ in set-up), on the dev split, from the loader's native 100-Hz arrays (`energy_db`) and the 100-ms speech labels (VAD ∪ timed words):
1. **Spans S:** at least 1 s; the speaker's speech label on; no timed word of the listener within ±0.5 s; both faces present; the interaction admitted by the QC filters of §3.2. Both directions (A listening to B, B to A) are pooled per vendor.
2. **Powers:** p = 10^{E/10} at 100 Hz. The listener's floor φ_L is her 5th-percentile power over that interaction's frames where neither speech label is on.
3. **Fit:** for each lag o ∈ [−300, +300] ms in 10-ms steps, β(o) = Σ_S (p_L(t) − φ_L) p_S(t − o) / Σ_S p_S(t − o)², clipped at 0. The pair (β̂_v, ô_v) is the lag with the smallest residual sum of squares. An interaction bootstrap (1,000 draws) gives its interval.
4. **Measured** if the interval's lower bound exceeds 0 and ô_v is not at the window edge. Otherwise β̂_v = 0, printed "bleed below detection" (CCEP2 expects this on bleed-suppressed audio; then V1 changes nothing and V2 carries the guard).
5. **Applied** to both seats, at 100 Hz, before the 100-ms bin mean:

   Ẽ_L(t) = 10 log₁₀ max(p_L(t) − β̂_v p_S(t − ô_v), φ_L).

   Only `energy_db` can be corrected by subtraction. The other eight voice columns (f0, voiced share, live VAD share, BU, r, q, BRE, a_on) are nonlinear functions of the audio and go to V2.

### 2.3 V2: the pre-registered rule for the voice columns

After V1, per vendor v and voice column c (all nine), on the 100-ms features in the spans S of §2.2 and in the spans S₀ where neither speech label is on:
- **co-modulation** r̂_{v,c}: the within-span-demeaned Pearson correlation of the listener's column with the speaker's same column at lag ô_v rounded to frames (0 if V1 was unmeasured). Demeaning within each span removes level differences between spans, so what remains is moment-to-moment co-variation inside his speech, which a listener with no timed words should not show.
- **level shift** d̂_{v,c}: (mean of the listener's column in S − mean in S₀) ÷ the column's dev standard deviation. A leak raises it; a suppression gate lowers it.
- Both with interaction-bootstrap 95 % intervals.

**Rule (pre-registered; thresholds fixed here as engineering, never chosen by loss):** column c is **bleed-carrying on vendor v** if the interval of r̂ lies wholly outside [−0.05, 0.05], or the interval of d̂ lies wholly outside [−0.1, 0.1]. A bleed-carrying column is **removed on that vendor: validity 0 at every frame, for both seats.** The table of kept columns per vendor is printed beside every voice-type result.

**Why a whole column, not the frames inside his speech.** A per-frame mask inside his speech would make the validity of her voice columns switch on and off at his speech boundaries. Validity enters the step-valid bit and so her exposure x°. Her exposure would then carry his speech timing, the T and E blocks would count it as cross-person structure, and L_pair could be won by the mask itself. A whole-column removal has no time structure, so it cannot create contingency. (Found while repairing; not in CCEP1's text.)

**Cost (labelled):** on a vendor where a column carries bleed, both persons' voices reach the state through fewer columns, and a listener's own voiced sound without timed words inside his speech is not seen in that column.

### 2.4 V3: the scorer rule at the gate (CCEP1's repair 2)

At the gate, on the main cell, the face-only and voice-only L_pair accuracies on dev (EP4's diagnostic 2) are compared. **If voice-only exceeds face-only by more than the bootstrap interval of their difference, and on any vendor β̂_v > 0 or a voice column was removed,** then from freeze 2 on the L_pair windows read **voice-masked readings** (both persons' voice groups zeroed before R; a second fp32 cache, +0.75 data-centre GPU-h and +36 GB of disk, built only if the rule fires). The state is unchanged; only the scorer's input changes. "V3 fired" prints beside every cross-quadrant result.
- The rule reads a pre-registered diagnostic, not L_pred or Rule A. It is decided once, before freeze 2.
- If V1 and V2 changed nothing on any vendor, V3 cannot fire. A voice contingency stronger than the face's is then taken at face value, which is CCEP1's conjunction.

### 2.5 Principle 3: debleed is recording cleaning, done offline

Debleeding her energy column uses his recorded energy, and V2's statistics use both persons' columns. If this ran at step time, her state would depend on his raw voice, and the pinned door `p3.ctg_state` (perturb his raw body channels; her state bit-identical) would fail.
- **Repair:** V1 and V2 run once in phase 0a and are materialised into the stored cleaned features before R's pre-fit and the cache. `ctg_step` has no input from which a debleed could be computed. The door runs on the materialised features.
- **Test `p3.debleed_offline`:** no function reachable from `Family.step` reads the native voice arrays or the debleed coefficients; perturbing his raw channels at step time leaves her state, code° and the flag bit-identical.
- **Label:** "debleed is recording cleaning. It removes his leaked energy from her recorded channel and hers from his. It moves no reading of his into her state; it removes one. Any residual (β − β̂)·p_S, of either sign, is his raw energy left in her channel; with β̂ = 0 it is the original leak, and V2 removes the column where it still co-modulates."
- **Live (labelled; nothing chosen):** live, her seat's channels are her own commands, so no leak of his reaches them. His microphone can pick up her rendered voice, which is her own output. Whether a subtraction of her own rendered energy runs on his channel, the platform's echo cancellation handles it, or neither, is a live-build engineering item measured at L5. β̂_v is Seamless's per-vendor coefficient and is not carried live.

### 2.6 Labels beside the guard (CCEP1's repair 3, extended)

- "δ guards a clock offset and instantaneous bleed. Sustained bleed is removed at the input: V1 subtracts the measured leak (β̂ printed per vendor), V2 removes any voice column in which it survives, and V3 masks voice from the scorer if voice still wins it. Co-movement that lasts longer than δ and is not a recording leak is not separated from contingency."
- **D171:** "debleed and the voice-column rule clean recording artefacts from the inputs. They bound no output and are not there to prevent copying."
- **Step events across bins (CCEP1's second mechanism):** a genuine co-movement whose onset spans several 100-ms bins can still land at lag δ. EP4's near-aligned negatives diagnostic is extended from ±1, ±2 frames to ±1 … ±(δ + 2) frames; if any is rejected above chance, "short-lag alignment may reflect onset spread" prints beside the lag profile.

---

## 3. The dead time: the QC clock-lag field and M2 leading, δ = 3 fallback (CCEP2 EP4-T1)

### 3.1 Why M1 cannot lead

M1 cross-correlates the speaker's energy with the silent listener's. On bleed-suppressed audio there is little left to correlate, so M1 will likely return "unmeasured" (CCEP2), and the data-prep's own envelope measure failed for that reason. M1 is kept only as a check.

### 3.2 The inputs, in order

1. **Q, the QC A/B clock-lag field.** Where the sample's QC record carries an A/B clock lag with a validity flag that its own QC marks valid, |ô_Q| and its spread ŝ_Q enter the rule. **As filed, qc.py writes no such field** (see the fact at the top), so Q reads "absent" today. The interface asked for is a field `ab_clock_lag_s` with `ab_clock_lag_valid` in the QC record (I-8); this file changes no data code.
2. **Q′, the QC fields that exist, as admission filters** (not measurements). An interaction enters the samples of V1, V2 and M2 only if |`audio_s_diff_AB`| ≤ 0.05 s, |`video_s_diff_AB`| ≤ 0.05 s, and `own_speech_jaw_contrast` > 0 for both persons (a negative value flags a face that may not belong to its voice). The excluded counts are printed per vendor. For V00 and V02, the median |`ref_movement*_jaw_lag_s`| over files with r ≥ 0.6 is printed as the check on our video timing (the data-prep measured one video frame, 33 ms, below one 100-ms bin).
3. **M2, co-movement in the cleaned features (the measurement that leads today).**
   - Fixed, untrained events: per person and column, |Δy_c| above the column's dev 90th percentile, per vendor, after V1 and V2. Face and head columns (55) and the kept voice columns are taken separately; the word column is not used.
   - For each **modality pair** (face → face, voice → voice, face → voice, voice → face; source in one person, target in the other, both directions pooled), the cross-person lift profile at signed lags −5 … +5 frames, pooled over columns.
   - Its peak centre by a parabolic fit over the five frames around the peak, with an interaction-bootstrap spread.
   - **Measured** if the bootstrap interval of the peak lift excludes 1 and the peak is not at ±5 frames.
   - ô_r = the largest |centre| over measured pairs; ŝ_r = the largest spread.
   - **Why per modality pair:** face → face reads the A/B video offset; voice → voice the A/B audio offset (and any leak V1 and V2 left); the mixed pairs add each person's audio–video lag, the lip-sync caveat CCEP2 raised. Taking the largest covers all four, and any genuine short answer only lengthens δ, which errs toward the guard.
   - M2 runs on features, not on R's readings, so it needs no R and runs before R's pre-fit, beside V1 and V2.
4. **M1, the check.** EP4's M1 on the debleed spans. If it is measured and |ô_v| + 2ŝ_v exceeds the term from Q and M2, its term is taken too and "M1 disagrees" prints. That can only lengthen δ.

### 3.3 The rule (pre-registered)

δ = 2 + ⌈( max(|ô_Q|, ô_r) + 2 · max(ŝ_Q, ŝ_r) ) / 0.1 s⌉ frames, over the measured inputs, then the maximum over vendors.

- With no offset and no spread, δ = 2, which excludes the bin-split frame.
- **Fallback:** if Q is absent and M2 is unmeasured on every pair, **δ = 3**, labelled "offset unmeasured".
- δ is stored in R's bundle with the V1 and V2 results, frozen with R's hash, printed, and never changed after freeze 1. It is never an arm, never chosen by loss or Rule A.

### 3.4 The expected cases, written out

| Q | M2 | M1 | δ | Label |
|---|---|---|---|---|
| absent (today) | measured | unmeasured (expected) | from M2 | "offset from co-movement; clock field absent; M1 unmeasured" |
| absent | measured | measured, agrees | from M2 | "offset from co-movement; M1 agrees" |
| absent | measured | measured, longer | from M1's term | "M1 disagrees (longer)" |
| absent | unmeasured | unmeasured | **3** | "offset unmeasured; guard by assumption" |
| present and valid | either | either | from the larger of Q's and M2's terms | "offset from the QC clock field (and co-movement)" |

**The case CCEP2 expects (Q absent, M1 unmeasured, M2 measured):** M2 has many events per vendor, so its centre is usually measurable. Its bias is toward a longer δ, which only drops the shortest lags from what the table counts. A long δ cannot create contingency.

### 3.5 Labels (CCEP3)

- **D171:** "δ limits what the contingency table counts, for recording artefacts; it limits no output and is not there to prevent copying. Genuine answers faster than δ frames are not counted as contingency."
- **Live δ:** "δ is Seamless's measured guard and stays as trained live; the live latency is measured (L5) and printed beside it." Changing δ live would change what the table counts without a retrain, so it is not changed.
- **Shared:** EP5's τ_off and EP6's traces need the same dead time (CCEP1 EP1-m4). δ is one phase-0a output, `qc.dead_time`, read by every family that needs it (I-8).

**Diagnostics that check the guard (read by nothing; each prints a label if it fires):** EP4's four, with the near-aligned negatives extended to ±1 … ±(δ + 2) frames (§2.6), plus `ctg.debleed_residual` (V2's statistics recomputed on train after the input stage; any column outside the bands prints "residual bleed").

---

## 4. Training data and objective

- **Data:** the Seamless Interaction train split: both people's 65 cleaned features and validity per 100-ms window (training/data/README.md; loader.py through v10's iterator; shapes only), **after phase 0a's input stage (V1, V2)**.
  - Lives are chained by v10's iterator. Gaps follow **the synthetic gap law (labelled):** "shape in Δt set by construction; only the carry is scored", with one gap-blind definition per family.
  - **Each seat is "her" in turn** (labelled: on Seamless her events are a recorded person's, not the engine's; under J-ct-a her "draw" is the implied draw of a recorded person, a proxy).
  - Phase 0a's V1, V2 and M2 read the loader's native 100-Hz voice arrays, the speech labels and the QC record on the dev split, once.
- **Objective (main and J-ct-inn):** L = L_pred + λ_pair·L_pair + β·L_VIB.
  - **L_pred:** v10's masked Gaussian NLL of both people's observed features at the 2–30 s horizons on line (3).
  - **L_pair:** EP4's lift-corner InfoNCE: window-own counts from zero at a ≡ 1, m ≡ 1; the shrunk lift log((NT/(B̃Ẽ) + g)/(1 + g)) at g = 0.1; cross quadrants at lags ℓ ≥ 2; M = 7 shifts within the same interaction, s_min = 60 s, at least 10 s apart; the same pair's other interaction where the interaction is short (flagged); other-session partners only in a diagnostic. **Its negatives are declared cache negatives, prefetched with the batch** (I-5; CCEP2 E4, EP4-T2). Under V3, its windows read voice-masked readings.
  - **L_VIB:** v10's.
- **Objective (J-ct-a):** the same three terms for the host, plus EN3's act-head loss **L_self** (her own recorded command's likelihood under the head, the implied draw), which reaches only the act head. ε is under sg, the act head's input is under sg, and her source reads the head's outputs under sg (O6-3). No other term reaches the act head.
- **Gradients:** W_e, θ, W_r, C₀, γ̄, ω, MLP_c, MLP_s, Π, VIB and D_θ learn; **R never learns**; events are never targets; EP4's alive band (usage of each type in [0.5 %, 60 %]) and clipping log hold.
- **Why this objective gives her state what the Principles ask:**
  - L_pred makes the state keep whatever in the lived past predicts each person's next half-minute, across turns and, through the slow lags and the pull, across days (the Goal).
  - L_pair makes the dyadic part of the state be **contingency** beyond what each person does anyway, between moments of the same recording. After this round its only lever is the lift of cleaned inputs past a measured dead time, so neither base rates, nor a recording's identity, nor a voice leak can satisfy it. This is the coupling of two agents' models the brief lists as open.
  - Under J-ct-a, the her → him rows count what follows her own randomised draw. Live, that is the engine's own estimate of what S5 measures on the human, identified by her draw (an ITT). It is held as state and never rewarded, scored or used to choose an act.
  - Both seats are read in her body's coordinates (Principle 3). No label enters (Principle 1). Nothing is named, and every region of the state is learned (Principle 2).
- **No term rewards, scores or selects his expressions.** L_pair rewards detecting alignment between two recorded streams; it scores no act of hers. L_self is her own command's likelihood. Watson's "contingency maximising" stays out (Principle 6).
- **Batching:** chunks of 600 frames at B = 64; state carried and detached between chunks; C checkpointed every 50 frames (CCEP2 §1.4); one L_pair window set per stream per chunk through the `score` hook. Every state resets at a life's birth, and only there.

---

## 5. Principle 3, D19 and the readings cache

EP4 §5 holds: his raw values never reach this state; his part enters only as R at his recorded frames, through events and exposure. The keep statistic is v10's (EN2's `hers_reading`, D19 by persistence), read through the flag ring one frame late. The cache is fp32 (`cache.bit_equal`, `keep.flag_fp32_source`). `strong` is live and `complete` booked beside it, labelled broader; "`complete` = `strong` for the state" only. The D19-e entry `contingency_R` with facts (a)–(c) stays an evaluation read by nothing.

Changes:
- **▲ The cache is built after the input stage,** from the debled, column-ruled features (§2.5). Its hash bundle holds R's hash, δ, β̂_v, ô_v and the kept-column table.
- **▲ The pinned door** runs on the materialised features (`p3.debleed_offline`).
- **▲ Under J-ct-a** the door `p3.ctg_a_state` also forces a draw and a flagged moment, and requires her code°, her act and the flag bit-identical under the perturbation of his raw channels. The one-way test of §7.4 runs beside it.
- **▲ The cache's set accounting:** 0.75 data-centre GPU-h, booked once in every set that holds a reading-cached slot, and now in every sum of this file (§11.6).

---

## 6. J-ct-inn (lines unchanged; labels and `inn_sign`)

EP4 §6 holds: her source rows count ι° = e° ⊙ (1 − sg(p̂°)), the non-negative unpredicted part of her events. CCEP1 checked that with `inn_sign = both` the two parts sum exactly to the signed innovation: e(1 − p̂) − (1 − e)p̂ = e − p̂. Label "proxy: sequential ignorability", never causal. Route O5-5. Ablation prediction unchanged.

**Repairs:**
- **p̂° (CCEP1 EP4-m2):** labelled "her events' forecast by her table's lifts (uncalibrated; stop-gradient)", with the reliability print `ctg.phat_reliability` (read by nothing). It is not replaced here: a calibrated forecast would need a target on events, which this operation does not have. EQ6's J-tc-inn holds the calibrated form, and the equal-state comparison with it is EQ6's.
- **Wording (EP4-m3):** "what her table predicts of her events".
- **`inn_sign` (CCEP3 ruling 8):**
  - an **engineering arm of J-ct-inn**, values {`pos`, `both`}, **not a level of `omission.stings` or of any operator switch**;
  - J-ct-inn's booked cell is `pos`; `both` is a reported arm, as `self_nonarrival` is reported;
  - cells are split by it and **never pooled**;
  - its results are **never reported against `omission.stings`**: `both` writes *her own* expected-but-absent events, which the record keeps outside that switch;
  - it is **not adopted by Rule A** unless it ties or wins in every gate cell in which J-ct-inn runs (CCEP3's condition; this state has no drawn non-arrival row, so "every cell" is the whole J-ct-inn gate).

---

## 7. J-ct-a, written

### 7.1 What it is

EP4's contingency state with EN3's act head inside line (3), and her source rows replaced by **her draw's share in event space**, split into non-negative parts. Live, her source is the engine's own randomised draw, so the her → him rows count what follows a randomised input: an intention-to-treat estimate of her draw on his following, through every path, Claude's words included. On Seamless the draw is implied from a recorded person, so it is a proxy (EO6's labels). CCEO3 proposed the join, EP2 priced it from a sketch, and CCEP1 asked that it be filed by its owner with the sketch's notation repaired. It is filed here.

**What it shares with J-ta″ (EP2) and EP5, and how it differs:**

| | J-ta″ (EP2) | EP5 / J-iv-a | **J-ct-a (this file)** |
|---|---|---|---|
| state | a network per conversation | decayed key moments, ridge solve | decayed contingency counts |
| her source | none (the twin is an evaluation) | her key (draw under J-iv-a) | [u°]₊, [u°]₋ (draw share, split) |
| act head reads | code° of the memory | code° of the her-source-free key | code° from **h^χ**, the her-source-free lift |
| partialling | none | ridge over her and his keys (FWL) | **none: every count is formed alone** |
| what masking removes | — | her columns, not her influence on his columns (CCEP1 EP5-S1) | **every cross-moment of her draw with his data** (§7.3) |

### 7.2 The one-way partition, and why it holds across frames

Let 𝓗 be the her-draw part of the state: her rows of N and B in C and in C₀, and her draw rows of the traces. **Claim:** every quantity that the act head reads, or that writes what the act head reads, is a function of the inputs and of the state outside 𝓗 only.
- h^χ reads C through χ∘ and the traces through χˢ∘, so it reads nothing in 𝓗.
- code°_t = VIB(Π[h^χ_t; c°_t]) and her targets' decoder read h^χ. So her 0.1-s forecast, and with it v10's tracker and the keep flag n, read nothing in 𝓗.
- The rate a^C and the gain ς read h^χ_{t−1}. So the decay of every entry, and the write weight m_t = ς_t n_{t−1}, read nothing in 𝓗.
- The rows outside 𝓗 (his rows of N and B; E; T; his traces; the exposure traces) are written from his events, both persons' exposures and both persons' target events, with m_t and a^C. None of these reads 𝓗.
- The act head reads sg(code°_{t−1}), its own ring of her readings and κ°. Her source u° reads the head's outputs and her readings. So 𝓗 is written from outside 𝓗, never the reverse.
- h (full) reads 𝓗 and serves only his targets' decoder. His forecast is read by L_pred and by the D19-e evaluation, and by nothing else.

By induction over frames, perturbing 𝓗 at any frame leaves every later value of h^χ, code°, her forecast, n, ς, a^C, the act and the rows outside 𝓗 bit-identical. **This is the contingency form of EP5's guard, and it holds by construction.** Three things that EP2's sketch did not have are needed for it, and each was found while writing the lines:
1. the rate and the gain read h^χ, not h (otherwise her draw rows set the decay of his rows one frame later);
2. her code and her forecast read h^χ (otherwise her draw rows reach the keep flag, which weights his rows' writes);
3. the content read masks her source rows before the sum, Λᵀ(χˢ∘ ⊙ b) (the sketch masked the read's output, which zeroes her target columns and keeps her draw rows in the sum).

**What it is one-way in, and what not (label):** "one-way in the state, not in the parameters. MLP_c, W_e, C₀ and D_θ are population quantities trained on recorded pairs in which h read 𝓗. They hold no estimate formed in this life. Checkpoint lineage is governed by O6-18 (§7.3)."

### 7.3 EP5's full guard set, in contingency form

Every O6 route of EP5's registry (O6-1 to O6-18), CCEP1's two new ones (O6-19, O6-20), and this line's own (O5-7 to O5-9). Each carries the label "encodes no act path; broader than off; not the record's direct-effect form" unless it is closed by construction.

| Route | What it would be here | Repair or guard | Test |
|---|---|---|---|
| O6-1 | the table or the lift evaluated at a candidate or substituted act | C and Λ are applied only to realised traces; no function takes an act argument; D is not computed on C | `guard.ctga_realised_only` |
| O6-2 | the act head reads an estimate of her draw's effect | the act head reads sg(code°_{t−1}), code° from h^χ only | `guard.o6_no_act_reader` (instance `ctga`) |
| O6-3 | a loss reaches the act head through ε, u° or C | ε under sg; the head's input under sg; **sg on c^z and ẑ^act inside u°**; L_self only | `guard.el3_grad_split` extended; `ctga.u_sg` |
| O6-4 | several draws, one kept by the table | one draw per frame | `guard.o6_one_draw` |
| O6-5 | a value, score, Rule-A metric, loss or reward from 𝓗 or from h's her-source part | none exists; L_pair scores alignment, not her draw's effect | `guard.o6_no_value`; `slot.conform.objective` |
| O6-6 | a probing term raising ŝ to sharpen the estimate | ŝ trained only by L_self; no excitation added | `guard.o6_no_probe` |
| O6-7 | the composition of her → him and him → her lifts (her draw's effect on her later self) | not computed; her draw → her rows are in 𝓗, masked | χ∘; `p3.decode_doors` |
| O6-8 | a direct-effect form under acts becoming "on" | D is not computed in this line | `acts.d_separable_form`; `guard.e1` |
| O6-9 | D19-e `contingency_R` read live | evaluation module only | `guard.d19e_unread` |
| O6-10 | his events formed at a forecast instead of his recorded frame | e• from R at his recorded frames only | `guard.keep_his_recorded` |
| O6-11 | an operator row reads 𝓗 | `u_map` gives "no place" for each | `rows.no_place` |
| O6-12 | her own-target forecast carries her-source influence | **closed:** her targets' decoder reads h^χ (h^∘ = h^χ); h serves his targets only, read by no act and exported nowhere | `dec.her_from_hchi` |
| O6-13 | an export of 𝓗 or h to another module or to Claude | the export is r° from code° only | `slot.conform.read`; `guard.no_prompt` |
| O6-14 | lag 0 read causally against a window ending at its own frame | the dead time δ ≥ 2: no source–target pair closer than δ frames is counted | `ctg.dead_time_applied` |
| O6-15 | his source formed against a forecast that includes her influence | **closed by construction:** his source rows are his events; no forecast enters them | `ctga.his_rows_raw_events` |
| O6-16 | a leverage or normaliser mixing her-source moments | **closed by construction:** no leverage; mLN's statistics over kept entries only | `ctga.mln_kept_only` |
| O6-17 | the live offline ITT evaluation read by the engine | evaluation module only, run offline on logs; shown to the operator beside `seek.forecast` as context at most; never to Claude, an act head, an operator row, a loss or a default | `guard.o6_eval_unread` |
| O6-18 | an act head trained or run on a checkpoint where an act reader saw 𝓗 | **lineage:** no act head is trained or run on a checkpoint whose lineage contains an act head that read h (unmasked) or a stage A started from one; this line books no such evaluation price | `guard.ctga_lineage_no_unmasked` |
| O6-19 (CCEP1) | her draw's effect entering through a cross-moment that a masked read still holds (EP5's B in ν°) | **closed by construction:** every count of C is formed alone; the only cross-moments of her draw with his data are her rows of N and B, all in 𝓗 | the one-way test (§7.4) |
| O6-20 (CCEP1) | her effect leaking into his coefficients through partialling (EP5's ridge) | **closed by construction:** no ridge and no Schur complement; masking her rows moves nothing into his | the one-way test (§7.4) |
| **O5-7** (new) | h reads 𝓗 for his targets' forecast | registered; h serves his targets only; read by no act | `guard.ctga_h_him_only` |
| **O5-8** (new) | the her → him draw lift itself, the engine's ITT estimate | registered; read by no act, no row, no loss, no default; shown at most as context beside `seek.forecast` | `guard.ctga_no_act_on_itt` |
| **O5-9** (new) | his self-rows and his marginals hold his *realised* response to her draws (her draw drives two of his events, raising his self-lift) | registered and labelled "his realised response, no cross-moment with her draw and no estimate of it" (CCEP3's ruling on EP5's residual); its size printed by `ctga.his_self_sensitivity` (read by nothing) | `ctga.his_self_sensitivity` |

### 7.4 The perturbation test, stated (`guard.ctga_one_way`; phase 0b, synthetic tensors)

1. Run 64 frames with a forced draw on every frame, a forced flagged moment and a forced gap step.
2. At frame t₀, add arbitrary perturbations to every entry of 𝓗: her rows of N and B in C and C₀, and her draw rows of the traces.
3. **Requirement:** for every t ≥ t₀ in the window, h^χ, code°, her (μ, σ²), her 0.1-s forecast, the flag ring, ς, a^C, ĉ, c, a_t, and every entry of C outside 𝓗 are **bit-identical** (TF32 off, fp64 table).
4. **Power check:** h and his (μ, σ²) must move.
5. **Structural form** (`guard.act_reader_formed_with`, made structural as CCEP1 EP1-m2 asked): the autograd graph from 𝓗 to the act head's input is empty, checked on a traced step.
6. **Sensitivity print** (read by nothing, not a gate): on a synthetic generator in which his events follow her draws with coupling β ∈ {0, 0.5, 1}, ‖Δh^χ‖ is printed (O5-9's size). It shows how much his realised response moves what she reads; it is not required to be zero.

This is the contingency analogue of the test EQ5 states for the influence state. It is exact here because no row of C is formed from another.

### 7.5 Stages, lineage and the lean set

- **Stage A:** the act head trained by L_self on the frozen EQ4 main checkpoint (her source rows hold her events; the act head reads h^χ of that host). EQ4 main has no act head, so its lineage is clean.
- **Stage B (needed in the lean set, CCEP2 EP2-T3):** her source switched to the draw share, joint for 0.3 of a run.
- **Closed loop** through the host; **two reflex forms** (context-only and ring-only heads); **D's two `dir_form` rows** as evaluations; `twin_draw = independent`.
- Not before an EQ4 main checkpoint exists (v15 B.3's second wave).

### 7.6 Labels

- "Instrument only live, for her draw; on Seamless the implied draw is a proxy."
- "The her → him draw lift is the engine's own ITT estimate of her draw on his following. S5 is judged by the accepted instrument, never by this estimate."
- "[u°]₋ is her draw's lowering of her own events; it is her own, outside `omission.stings`."
- "One-way in the state, not in the parameters" (§7.2).
- `seek.forecast`: "on" is not representable; the record's direct-effect "off" is not written here; nothing is decided (§14).

### 7.7 Price (data-centre, low–high (central); EP2's items, re-priced for the second MLP_c pass)

The second MLP_c pass (h and h^χ every frame) adds ≈ 0.53 M MAC per frame, about +15 % on the host-running stages.

| Item | Adder |
|---|---|
| phase 0b additions (the O6 instances, `ctga_one_way`, `ctg.nonneg_counts`, `p3.ctg_a_state`) | 0.45–0.8 (0.65) |
| stage A on the frozen EQ4 main checkpoint | 1.6–2.75 (2.2) |
| stage B (in the lean) | 0.9–1.85 (1.4) |
| two reflex forms (1.4 if shared with J-ta″'s) | 2.0–3.6 (2.8) |
| closed loop through the host | 0.35–0.7 (0.5) |
| D, two `dir_form` rows | 0.55–1.15 (0.85) |
| `twin_draw = independent` | 0.1–0.3 (0.2) |
| **J-ct-a adder** | **5.95–11.15 (8.6); 7.95 net of phase 0b** |

Against EP2's figure for the sketch (7.85; 7.3 net): +0.75, +0.65 net.

**Memory:** EQ4 stand-alone keeps ≥ 13 GiB headroom at B = 64. The act head with its EMA copy adds ≈ 0.7 GiB and the second MLP_c pass ≈ 0.15 GiB, so **≥ 12 GiB** (my arithmetic; `mem.reserved` replaces it).

---

## 8. Equal-state comparison with J-a strong and EK2

EP4 §7 holds: J-a-eq (5,330) against ctg L = 16 (5,184, −2.7 %); EK2-eq (8,450) against ctg L = 26 (8,424, −0.3 %); the same R, decoder, targets, validity rule, chunking, iterator and harness; four gate cells; the predictions and the decisive negative ("if J-a-eq wins everywhere at equal state, the contingency read adds nothing over a coupling of the same size") as written there. CCEP1 re-derived the sizes.

**▲ Label (CCEP1 EP4-m4):** J-a-eq's marks are this operation's frozen W_e, trained under ctg's objective, which favours ctg's alphabet. "Alphabet from ctg's run" prints beside each pair, and `alphabet = H*` stays booked as the neutral corner. The equal-state comparison with EP6 at the same alphabet size is EQ6's.

**▲ Both sides read the same cleaned inputs** (V1, V2) and the same δ, so the comparison is not moved by the input stage.

---

## 9. Comparison with existing operations

EP4 §8 holds; in brief:
- **Attention** normalises over keys only and returns E[value | query]. Line (2)'s Λᵀb addresses rows by the current traces as attention does, but the rows hold contrasts normalised by both marginals and the total. Attention cannot say "this answer of his follows my act no more often than it occurs anyway"; the lift can.
- **Linear attention and fast weights:** C is decayed linear attention with Katharopoulos's denominator at four decay rates (RetNet-like heads), read through logs (CCEO1, CCEP1). Linear attention's read is Watson's sufficiency; the necessity and lift points need the value-side marginal and the total, which linear attention does not keep, and no delta-rule fast weight keeps them either. J-ct-inn is a source-side delta rule that keeps the counts (CCEP1: new as an operation as far as it can be placed).
- **SSMs (S4, Mamba):** the traces are a diagonal SSM with a dead-time input; the state above them is second order and input-selected. Neither S4 nor Mamba holds a joint of two streams against their marginals.
- **Gated cells:** a GRU could approximate the counts, without exact pairwise exposure under masks, an exact long-gap step or an identifiable necessity index. The GRU is the first baseline.
- **Memory networks:** the DNC's temporal link matrix is a precedence count over its own writes; C is a precedence count over learned event types of two people, at several lags, with exposure-matched marginals.
- **Kalman fast weights and the coupling line (EK2, J-a):** at J-a's corner C is a strict sub-statistic of J-a (`nest.ja_corner`); §8 books the equal-state contest.
- **Hawkes processes, Granger causality, transfer entropy:** as EP4 §8. PMI and negative sampling: L_pair at the lift corner is negative sampling aimed at the PMI table Λ|_{ω⋆} holds (Levy and Goldberg, from memory).

**▲ What J-ct-a adds to the comparison:**
- **Against EP5's influence state** (decayed key moments with a ridge solve, an online local projection): EP5 partials her keys and his jointly, and CCEP1 showed that masking her columns does not remove her influence from what a masked read sees, because partialling moves it into the key cross-moment and, under the ridge, into his coefficients. J-ct-a partials nothing: every count is a separate decayed sum. So masking her draw rows removes every cross-moment of her draw with his data, and the one-way property is exact (§7.2). What it gives up is EP5's partial effect: J-ct-a's her → him lift is bivariate in the target (no conditioning on his own past), so his persistence after a draw is counted with the draw's effect. Under a randomised draw that is still unbiased for the ITT on his events at each lag, since the draw is independent of his past.
- **Against J-ta″ (EP2):** J-ta″ asks what living with this partner put into her act (a twin at the population network, an evaluation). J-ct-a asks what in him follows her randomised act, keyed on the randomised input itself. Neither is ranked.
- **Against causal-effect learners that choose treatments** (from memory: CRN, causal transformers, DeepIV): those learn an effect in order to choose. J-ct-a learns one and chooses nothing with it (O6-1 to O6-8, O5-8).

---

## 10. Parameters, state, inputs, outputs, cost

| Object | Shape | Count |
|---|---|---|
| W_e (shared alphabet) | 8 × 65 | 520 |
| θ (trace constants, bounded) | 4 | 4 |
| W_r | 4 × 128 (+ 4) | 516 |
| C₀ (distinct) | 4 × 324 (J-ct-a 4 × 468) | 1,296 (1,872) |
| γ̄; ω | 1; 4 × 4 | 17 |
| MLP_c | 1,360 → 256 → 128 (J-ct-a 1,936 → 256 → 128) | ≈ 381 k (≈ 529 k) |
| MLP_s (L_pair; training only) | 384 → 64 → 1 | ≈ 25 k |
| Π, VIB, D_θ, heads | v10's | ≈ 0.7 M |
| act head (J-ct-a: Conv_g, MLP_g; EP2's count) | as EN3 | ≈ 0.66 M |
| R, G_k | frozen, v10's | not counted |
| **Total learned** | | **≈ 1.11 M main; ≈ 1.92 M J-ct-a** |

- **Phase-0a outputs (measured, not learned):** δ (1); per vendor β̂_v, ô_v (2 × 4); the kept-column table (9 × 4 bits); stored in R's bundle.
- **State per stream:** C 1,296 fp64 (J-ct-a 1,872); the delay line δ × 2 × (2K + 2) fp32 (J-ct-a δ × (3K + 2K + 2)); traces 4 × (2K + 2) per kind; h_{t−1} 128 (J-ct-a also h^χ_{t−1} and code°_{t−1}); ẑ_{t−1} 2 × 32; p̂° (J-ct-inn) K. About 12 KB (J-ct-a ≈ 17 KB plus the act head's ring).
- **Inputs:** both persons' 65 cleaned features (after V1, V2) and validity per 100-ms window; `face_present`, the gap flag, Δt, the operator rows u ∈ ℝ⁴⁰; the cached fp32 readings; n from v10's flag ring; prefetched negative windows (training only).
- **Outputs:** (μ, σ²) of both persons' features at 2–30 s; her 0.1-s forecast for v10's tracker; h_t; under J-ct-a her act a_t and its draw.
- **Cost per frame, both seats, forward:** R ≈ 0 in training (cached; ≤ 0.3 M live); events 1 k; write 1.3 k fp64; logs 1.3 k; Λ and the read 4 k; MLP_c 0.38 M (J-ct-a 2 × 0.53 M); D_θ 1–2 M; **≈ 1.8–2.8 M (J-ct-a ≈ 2.7–3.7 M plus the act head ≈ 0.7 M).** The live 10-Hz budget on the Mac is met with a large margin.
- **L_pair:** ≈ 20 k MAC per main frame forward (≈ 2 % of a step); prefetch of the negatives 64 × 8 × 300 × 2 × 32 fp32 ≈ 39 MB per step from the cache, with the batch, not inside the time loop (CCEP2 EP4-T2).
- **Memory in training (B = 64, 600-frame chunks; my arithmetic, which `mem.reserved` replaces):** MLP_c activations ≈ 0.13 GB; per-frame logs ≈ 0.2 GB (C checkpointed every 50 frames, ≈ 8 MB); L_pair windows ≈ 0.1 GB; D_θ as v10's. **Peak ≈ 5–8 GiB, ≥ 13 GiB headroom** on the 24-GiB card with a display; J-ct-a ≥ 12 GiB; the widest equal-state cell ≈ 7–10 GiB. The 1.8-GiB rule holds without a named condition.

---

## 11. Implementable directly

### 11.1 Phase 0a: the input stage and the dead time (harness; shared blocks `inputs.debleed` and `qc.dead_time`; no learned parameter)

```python
def phase0a_input_stage(dev, qc, rng):                                    # shared blocks inputs.debleed and qc.dead_time (I-8); CPU; no learned parameter
    adm = [i for i in dev if abs(qc[i].audio_s_diff_AB) <= .05 and abs(qc[i].video_s_diff_AB) <= .05 and min(qc[i].jaw_contrast) > 0]
    out = {}
    for v in VENDORS:
        I = [i for i in adm if i.vendor == v]
        S, S0 = spans_listener_quiet(I, min_s=1.0, word_pad=0.5), spans_neither(I)   # speech labels only; both faces present
        fit = lambda J: min((sse_pos(J, S, o), o) for o in range(-30, 31))         # beta(o) >= 0 in power, floor = listener's p5 in S0
        (beta, o), ci = fit(I), boot(I, fit, n=1000, rng=rng)
        if ci.beta_lo <= 0 or abs(o) == 30: beta, o = 0.0, 0                       # "bleed below detection"
        I = [debleed_energy(i, beta, o) for i in I]                               # V1, at 100 Hz, before the bin mean
        kept = {c: not (outside(boot_r(I, S, c, o), .05) or outside(boot_d(I, S, S0, c), .10)) for c in VOICE_COLS}   # V2
        prof = {pair: lift_profile(I, pair, lags=range(-5, 6), q=.90) for pair in ('ff', 'vv', 'fv', 'vf')}       # M2 on cleaned features
        m2 = [(abs(p.centre), p.spread) for p in prof.values() if p.measured]
        q = [(abs(qc[i].ab_clock_lag_s), qc[i].ab_clock_lag_sd) for i in I if qc[i].get('ab_clock_lag_valid')]  # Q: absent as filed
        m1 = m1_check(I, S)                                                       # EP4's M1: a check only
        terms = [t for t in (agg(q), max(m2, default=None), m1 if m1 and m1.longer else None) if t]
        out[v] = dict(beta=beta, o=o, kept=kept, delta=(2 + ceil((max(t[0] for t in terms) + 2 * max(t[1] for t in terms)) / .1)) if terms else 3)
    delta = max(out[v]['delta'] for v in VENDORS)                                 # one delta; 3 if every vendor unmeasured
    return R_bundle_add(delta=delta, debleed={v: (out[v]['beta'], out[v]['o']) for v in VENDORS}, kept={v: out[v]['kept'] for v in VENDORS})
```

- Runs on CPU over the dev split (stratified by vendor), before R's pre-fit. Its outputs go into R's bundle with R's hash. The stored cleaned features (V1 applied, V2's removed columns at validity 0) are then materialised, R is pre-fit on them, and the fp32 readings cache is built from them.
- `spans_listener_quiet`: the speaker's speech label on, no timed word of the listener within ±0.5 s, at least 1 s, both faces present. `spans_neither`: neither speech label on.
- `sse_pos(J, S, o)`: the residual sum of squares of the listener's power above her floor against β · the speaker's power at lag o (10-ms steps), β ≥ 0 in closed form.
- Every threshold (1 s, ±0.5 s, ±300 ms, 0.05, 0.10, the 90th percentile, ±5 frames) is fixed here, engineering, pre-registered; none is chosen by loss.

### 11.2 Forward pass, main and J-ct-inn (`Family.step` in v10.2's one signature; 27 lines from `def` to `return`, both included)

```python
def ctg_step(inp, sch, st, W, cfg):                                       # v10.2 Family.step: returns ((cd_her, mu, var, aux), st); TF32 off
    st = tree_where(inp.reset, W.init_state(), st)                        # life's birth only: C<-C0, ring 0, traces 0, h0, zprev, phat 0
    C, ring, b, chi, h, zp, ph = st                                       # C [B,L,1296] fp64; ring [B,delta,2(2K+2)]; b,chi [B,L,2K],[B,L,2]
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)                 # features already debled and column-ruled (phase 0a, offline)
    z = inp.rd if cfg.cached else reading.R(f, v * W.k4mask(inp.u), fp32=True)   # fp32 cache built after the input stage; K4-masked frames re-read
    sv = W.step_valid(v, inp.v_prev, inp.gap, inp.first)                  # [B,2]: same pattern, no gap, not a life's first frame (D19 rule)
    x = (sv * W.expo_factor(inp.u, v)).repeat_interleave(K, -1)           # [B,2K]: self_write her, k4 eta him, words at factor 1
    e = x * sigmoid(cat([z, z - zp, ones], -1) @ W.We.T).flatten(-2)      # [B,2K] event types of the reading and its step; one alphabet
    src_e = cat([e[:, :K] * (1 - ph), e[:, K:]], -1) if cfg.source == 'innovation' else e   # J-ct-inn: iota (her rows); ph carries no grad
    dt = cfg.step_time(inp.dt, inp.gap, inp.u, W.dt_blind)                # kappa_u(Delta) on absence steps
    rate = maximum(softplus(h @ W.Wr.T), W.rmin(inp.u)) if cfg.pull_on(inp.u) else W.rmin(inp.u).expand(-1, L)
    om = -expm1(-dt[:, None] * rate).double()                             # 1 - a, increment form, fp64
    C0 = W.C0() if cfg.pull_on(inp.u) else 0.0
    m = (~inp.gap) * W.sing(h, inp.u) * inp.flag_ring[:, -1]              # flag of moment t-0.1 from flag_from_aux (keep_lag = 'shift')
    C = C - om[..., None] * (C - C0) + (m[:, None, None] * W.outer_distinct(b, chi, e, x)).double()   # line (1) on distinct entries
    lC = log(C + W.g0_prop()).float()                                     # proportional pseudo-counts
    Lam = einsum('lq,blqij->blij', W.omega, stack(W.blocks(lC), 2))      # learned contrast per lag, 2K x 2K views
    ring, old = W.ring_push(ring, src_e, x, inp.gap)                      # dead time delta = qc.dead_time (R's bundle); frozen on gaps
    b1 = where(inp.gap[:, None, None], b, W.al * b + (1 - W.al) * old.e[:, None])   # traces after the advance; tau in (0.3 s, 15 s)
    chi1 = where(inp.gap[:, None, None], chi, W.al * chi + (1 - W.al) * old.x[:, None])
    xi = einsum('blij,bli->blj', Lam, b1)                                 # content-addressed read [B,L,2K]
    with autocast(bf16): h = W.mlpc(mLN(cat([lC.flatten(1), xi.flatten(1)], -1), None))   # [B,128]
    ph = W.phat_her(lC, b1).detach() if cfg.source == 'innovation' else ph  # uncalibrated product of lifts (label); sg
    cd = W.p3.mask_him(W.Pi(cat([h, W.ctx_her_rows(f, v, inp)], -1)), cfg)  # code° = code• here (for the state)
    mu, var = W.Dtheta(W.vib(cd[0]), W.kappa(inp, cfg), inp.tau_emb)     # fp32 decoder; her 0.1-s forecast inside
    aux = (z, W.mu01_her(mu))                                             # to flag_from_aux: fp32 readings (D19) and her 0.1-s forecast
    return (cd[0], mu, var, aux), (C, ring, b1, chi1, h, where(sv[..., None] > 0, z, zp), ph)
```

The only changes from EP4's 27 lines: the signature and the return tuple follow v10.2's one form (CCEP2 E1), and the comments name where the flag and the dead time come from (E3, I-8). The keep flag is v10's `keep_flag`, run by the harness on `aux` through `flag_from_aux` (E3); the slot builds no keep statistic.

### 11.3 Forward pass, J-ct-a (29 lines from `def` to `return`, both included)

```python
def ctga_step(inp, sch, st, W, cfg):                                      # J-ct-a: source = draw, acts = efference; one-way partition (7.2)
    st = tree_where(inp.reset, W.init_state(), st)                        # life's birth only
    C, ring, b, chi, h, hx, zp, cdp = st                                  # C [B,L,1872] fp64 (468 distinct per lag); hx = h^chi; cdp = code°_{t-1}
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)                 # debled offline (phase 0a)
    z = inp.rd if cfg.cached else reading.R(f, v * W.k4mask(inp.u), fp32=True)
    sv = W.step_valid(v, inp.v_prev, inp.gap, inp.first)
    x = (sv * W.expo_factor(inp.u, v)).repeat_interleave(K, -1)           # [B,2K]
    e = x * sigmoid(cat([z, z - zp, ones], -1) @ W.We.T).flatten(-2)      # [B,2K] target events of both persons
    cz, zact, act = W.act_head(sg(cdp), W.ring_her(z), inp, cfg)          # EN3's head on sg(code°_{t-1}); train: implied draw, clipped; no act on gaps
    u = x[:, :K] * (sigmoid(W.ev_in(sg(cz), zp[:, 0])) - sigmoid(W.ev_in(sg(zact), zp[:, 0])))   # draw share in event space; no grad to the head
    src = cat([relu(u), relu(-u), e[:, K:]], -1)                          # [B,3K]: [u]+, [u]-, his events; all >= 0 (ctg.nonneg_counts)
    dt = cfg.step_time(inp.dt, inp.gap, inp.u, W.dt_blind)
    rate = maximum(softplus(hx @ W.Wr.T), W.rmin(inp.u)) if cfg.pull_on(inp.u) else W.rmin(inp.u).expand(-1, L)   # from h^chi
    om, C0 = -expm1(-dt[:, None] * rate).double(), (W.C0() if cfg.pull_on(inp.u) else 0.0)
    m = (~inp.gap) * W.sing(hx, inp.u) * inp.flag_ring[:, -1]             # gain from h^chi; flag from code° (h^chi)
    C = C - om[..., None] * (C - C0) + (m[:, None, None] * W.outer_distinct(b, chi, e, x)).double()   # line (1·ct-a)
    lC = log(C + W.g0_prop()).float()
    Lam = einsum('lq,blqij->blij', W.omega, stack(W.blocks(lC), 2))      # [B,L,3K,2K]
    ring, old = W.ring_push(ring, src, x, inp.gap)                        # dead time delta
    b1 = where(inp.gap[:, None, None], b, W.al * b + (1 - W.al) * old.e[:, None])
    chi1 = where(inp.gap[:, None, None], chi, W.al * chi + (1 - W.al) * old.x[:, None])
    xi, xix = einsum('blij,bli->blj', Lam, b1), einsum('blij,bli->blj', Lam, W.chis * b1)   # full read; her draw rows masked before the sum
    with autocast(bf16):
        h = W.mlpc(mLN(cat([lC.flatten(1), xi.flatten(1)], -1), None))                   # full: his targets only (O5-7)
        hx = W.mlpc(mLN(cat([W.chic * lC.flatten(1), xix.flatten(1)], -1), W.kept))     # h^chi: mLN over kept entries
    cd_her = W.vib(W.Pi(cat([hx, W.ctx_her_rows(f, v, inp)], -1)))       # code° from h^chi (O6-12 closed)
    cd_him = W.vib(W.p3.mask_him(W.Pi(cat([h, W.ctx_her_rows(f, v, inp)], -1)), cfg)[1])
    mu, var = W.Dtheta_per_target((cd_her, cd_him), W.kappa(inp, cfg), inp.tau_emb)
    return (cd_her, mu, var, (z, W.mu01_her(mu), act)), (C, ring, b1, chi1, h, hx, where(sv[..., None] > 0, z, zp), cd_her)
```

- `W.chis` is χˢ∘ (zero on her draw rows of the traces), `W.chic` is χ∘ (zero on her draw rows of C), `W.kept` is the mLN mask.
- Her act re-enters her inputs through v10.2's `reenter` (E5), as in map_step: live, her next frame is the reading of her own rendered command; in training, her recorded frame (implied draw).
- `act_head` returns c^z, ẑ^act and a_t; L_self is taken on its outputs in `score`'s act term, reaching only the head.

### 11.4 The chunk-level `score` hook with declared cache negatives (`Family.score`; training only)

```python
def ctg_neg_index(meta, rng, W):                                          # v10.2 I-5: called by the iterator at batch build; reads no frame
    w0 = W.pair_start(meta, rng)                                          # 300-frame window inside the chunk, no gap inside
    shifts, src = W.draw_shifts(w0, meta.n_int, M=7, smin=600, Wn=300, sep=100, rng=rng)   # within the interaction; else the pair's other one (flagged)
    return [(src[m], w0 + s, 300) for m, s in enumerate([0] + shifts)]   # (interaction, first frame, length): fp32 readings prefetched

def ctg_score(aux_seq, chunk, carry, W, cfg):                             # negatives_source = 'cache'; chunk.neg [B,8,300,2,32]
    vm = cfg.v3_fired                                                     # V3: voice-masked readings cache, decided once at the gate
    her = W.events_window(chunk.neg[:, 0, :, 0], voice_mask=vm)           # her window once, shared by every candidate
    S = []
    for m in range(8):
        him = W.events_window(chunk.neg[:, m, :, 1], voice_mask=vm)       # same alphabet, dead time and traces
        N, Bk, E, T = W.window_counts(her, him)                           # line (1) at a = 1, m = 1, from zero; no C0
        lam = log((N * T / (clamp(Bk, 1) * clamp(E, 1)) + 0.1) / 1.1)     # shrunk lift at the fixed corner; omega, C0, gamma not read
        S.append(W.mlps(lam[:, cross, 1:].flatten(1)))                   # cross quadrants, lags >= 2
    W.log.pair_composition(chunk.neg_src)                                 # in-interaction, cross-interaction and skipped shares
    return {'pair': (cfg.lam_pair, cross_entropy(stack(S, -1), zeros_long()))}   # aligned partner is index 0
```

`slot.conform.score_chunk_local` as amended in v10.2 (E4): no state and no L_pred term depends on a frame beyond the chunk; the declared negatives may. The test shuffles the next chunk's frames that are not declared negatives and requires this chunk's loss to be bit-identical.

### 11.5 Run order, tests, arms, baselines, ablation predictions

**Run order:**
1. **Phase 0a:** the input stage (`inputs.debleed`, V2, `qc.dead_time` with M2, Q, M1) → the cleaned features materialised → R's pre-fit and `R.pre_hash` (v10) → the fp32 readings cache; `perf.card_timing` on both card classes.
2. **Phase 0b (the `ctg` group):** EP4's list (`p3.ctg_state`, `p3.ctg_inn_state`, `p3.ctg_d19e`, `cache.bit_equal`, `keep.flag_fp32_source`, `ctg.pairwise_exposure`, `ctg.pair_invariance`, `ctg.dead_time_applied`, `ctg.order_free`, `ctg.R_isolated`, `ctg.saved_bytes`, `ctg.gap_step`, `ctg.watson_corners`, `nest.ja_corner`, `sing.bite_flagged`, `mem.pair_conditions`, `data.nan_free`, `slot.conform.*`), plus:
   - **`p3.debleed_offline`** (§2.5);
   - **`inputs.debleed_applied`**: on 10⁴ sampled frames the stored `energy_db` equals the V1 formula from the native arrays to 10⁻⁶ dB; removed columns have validity 0 at every frame of their vendor;
   - **`ctg.no_mask_timing`**: no validity bit of her voice columns changes inside an interaction because of V2 (whole-column removal only);
   - **`ctg.debleed_residual`** (§3.5) and **`ctg.phat_reliability`** (§6), both read by nothing;
   - for J-ct-a (when booked): `guard.ctga_one_way`, `p3.ctg_a_state`, `ctg.nonneg_counts`, and every test of §7.3.
3. **Gate** (20 % of a full run), the cells below; V3 decided on the main cell.
4. **Freeze 2;** the full run and two seeds; in the full set, the long run.

**Optimiser and numerics:** AdamW at v10's settings; C and the rate in fp64; logs in fp32 outside autocast; MLP_c in bf16; D_θ in fp32; TF32 off.

**Gate cells (each one seed at 20 %):**
- **main**;
- **Rule-A arms** (engineering; chosen on held-out L_pred; ties keep the first-listed; every choice reported with and without the K4 flip check): K ∈ {8, 16}; `ct_own` ∈ {reading, raw}; the rate form (three further cells of the 2 × 2); λ_pair ∈ {0.1, 0}; `pair_ref` ∈ {none, longest};
- **corners that test the mechanism:** ω fixed at sufficiency; ω fixed at the lift; no ξ; `alphabet = split`; `alphabet = H*`;
- **J-ct-inn** at `inn_sign = pos` (a setting, not a Rule-A arm); `both` reported beside it (§6);
- **▲ `debleed = off`** (a diagnostic cell, read by nothing, never an arm: the same run on features without V1 and V2; skipped if V1 and V2 changed nothing on any vendor);
- **equal state:** ctg L = 16; J-a-eq; ctg L = 26; EK2-eq.

**Baselines** (the harness's; not re-booked): v10's GRU, Mamba-2, GDN, linear attention; persistence and the per-stream mean; the gap-blind 2 × 2; J-a strong and EK2's lean coupling as filed, where the set holds them. All read the same cleaned features.

**Ablation predictions** (Principle 5, written before anything is built; each a prediction, not a result). EP4's seven hold (surrogate collapse; necessity matters; content alignment; delay probe; dead time; across gaps, labelled as testing the construction only; J-ct-inn and equal state). Added:
8. **Debleed.** In the `debleed = off` cell, voice-only L_pair accuracy is higher than in main by an amount that rises with β̂_v across vendors, and face-only accuracy is unchanged within its interval. The cross-quadrant voice-type lift in the state is flat across lags up to several seconds in `off` (a leak), and falls with lag in main.
9. **J-ct-a's one-way partition.** `guard.ctga_one_way` holds bit for bit; the sensitivity print rises with the synthetic coupling β; with the draw off (ε ≡ 0), u° ≡ 0 and the her → him draw rows stay at C₀'s.
10. **J-ct-a against J-ct-inn, if both ever run live:** the her → him lift on her draw share is smaller than on her unpredicted events where her following of him is strong (her following inflates the latter, not the former).

### 11.6 GPU-hours (arithmetic, not measured; κ̂ from phase 0a replaces every home figure)

| Block | Data-centre GPU-h, low–high (central) |
|---|---|
| readings cache, fp32 (once; shared with any reading-based entrant; 36 GB disk) | 0.5–1.0 (0.75) |
| phase 0a: input stage and `qc.dead_time` (mostly CPU) | 0.1–0.3 (0.2) |
| phase 0b `ctg` group (with the new tests) | 0.25–0.45 (0.35) |
| gate: 14 family cells (main, 7 arm cells, 5 corners, J-ct-inn) | 5.6–11.2 (8.4) |
| gate: `debleed = off` diagnostic cell | 0.4–0.8 (0.6) |
| gate: 2 wide equal-state cells (ctg L = 16, L = 26) | 1.0–2.0 (1.5) |
| gate: 2 comparator cells (J-a-eq, EK2-eq) | 1.2–2.0 (1.6) |
| full run, main (L_pair at +5 %) | 2.1–4.2 (3.15) |
| two seeds | 4.2–8.4 (6.3) |
| evaluation passes and diagnostics | 0.25–0.55 (0.35) |
| **lean set** | **15.6–30.9 (23.2)** |
| lean without the equal-state block | 13.4–26.9 (20.1) |
| **lean, net of phase 0 and of the cache (for set sums)** | **(21.9)** |
| if V3 fires: the voice-masked cache | +0.5–1.0 (+0.75) |
| if v10.2 does not share the input stage (`debleed = ctg_only`): ctg's own cleaned cache | +0.5–1.0 (+0.75), +36 GB disk |
| full set adds: J-ct-inn full run; the two strongest corners as full runs; the long run (2×); J-ct1 on a v10.2 C host | +13.5–27.0 (+20.25) |
| **full set** | **29.1–57.9 (43.45)** |
| **J-ct-a adder** (§7.7) | **5.95–11.15 (8.6); 7.95 net** |

- **Against EP4:** lean 22.4 → 23.2 (+0.8: the input stage +0.1, phase-0b tests +0.05, the `debleed = off` cell +0.6, diagnostics +0.05); net 21.25 → 21.9.
- **Home card at the planning κ 1.3 / 1.6 / 2.0:** lean 30.2 / 37.1 / 46.4 hours (1.26 / 1.55 / 1.93 days).
- **κ per block by time share, 3090 and 4090 apart (CCEP2 K1; my estimate, which phase 0a's `perf.card_timing` replaces):**

  | Block type in a `ctg` step | Time share (A100, estimate) | κ on a 4090 | κ on a 3090 |
  |---|---|---|---|
  | launch-bound per-frame loop (small kernels, fp64 write, traces) | ≈ 0.6 | ≈ 0.9 | ≈ 1.0 |
  | bf16 MLP (MLP_c) | ≈ 0.15 | ≈ 1.6 | ≈ 2.5 |
  | fp32 non-tensor decode (D_θ, TF32 off) | ≈ 0.15 | ≈ 0.5 | ≈ 0.8 |
  | bandwidth-bound (prefetched windows, cache reads) | ≈ 0.1 | ≈ 2.0 | ≈ 2.1 |
  | **κ̂_ctg by time share** | | **≈ 1.05** | **≈ 1.3** |

  So the lean set is about **24 home hours on a 4090 and 30 on a 3090** at these estimates, against 37 at the planning κ 1.6. The planning κ stays in the set sums below, because the anchor dominates them and has its own κ̂.
- **Sums for the operator's table** (none ranked; v15's footing: R once, H\*_gate once, phase 0 net, tests 0.3, **the readings cache 0.75 booked once and included**):

  | Set (not a ranking) | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 |
  |---|---|---|
  | CCEP2's H3 repaired: anchor 146.9 + EN2 lean 20.75 + EQ4 lean net 21.9 + cache 0.75 | **190.3** | 10.31 / 12.69 / 15.86 |
  | CCEP1's "A + EP4" repaired: A 201.0 + EQ4 lean net 21.9 + cache 0.75 | **223.65** | 12.11 / 14.91 / 18.64 |
  | CCEP3's "EP4 in place of J-tc" repaired: anchor + EN2 + EQ4 + cache + g3 3.9 | **194.2** | 10.52 / 12.95 / 16.18 |
  | H3 repaired + J-ct-a adder net 7.95 | **198.25** | 10.74 / 13.22 / 16.52 |

  EP4's filed sums (220.55, 192.8) omitted the cache; CCEP2's corrections (221.3, 193.55) are on EP4's lean; these are on this file's.

---

## 12. The interface this file needs from v10.2 (EQ1 writes it in parallel)

None of these changes a v10 line. Each has the fallback this file takes if v10.2 does not provide it.

| # | Item (CCEP2's code where it has one) | What `ctg` needs | Fallback if absent |
|---|---|---|---|
| I-1 | one step signature (E1) | `step(inp, sch, st, W, cfg) -> ((cd_her, mu, var, aux), st)`; `ctg` returns cd_her = code° (main: code° = code• for the state; J-ct-a: code° from h^χ) | a thin adapter in `slot.conform.signature`, tested on synthetic tensors |
| I-2 | `read` an optional protocol member (E1) | the decoder per target person; under J-ct-a her targets from h^χ, his from h | default `read` (decoder on Π of the family's code) is correct for main; J-ct-a needs its own |
| I-3 | the keep-lag Literal with aliases (E1) | `keep_lag = 'shift'` ("1, next_write" is its alias), labelled "keep applies one frame late"; the buffer form +10 tokens, not taken | — |
| I-4 | the keep flag in the family loop (E3) | per frame, `kf, trk = W.keep.flag_from_aux(aux_t, trk)`, with aux_t = (fp32 readings, her 0.1-s forecast); the flag enters the next step's `inp.flag_ring` | without it the family cannot write with n; it runs at ς ≡ 1 and n ≡ 1, labelled "keep not run", and is not comparable with the map family's keep rows |
| I-5 | declared cache negatives with indexed prefetch (E4) | `negatives_source = 'cache'`; `Family.neg_index(meta, rng)` called by the iterator at batch build; prefetched fp32 readings in `chunk.neg [B, 8, 300, 2, 32]` and `chunk.neg_src`; `score_chunk_local` amended | λ_pair = 0 (the Rule-A arm cell becomes the setting), labelled "L_pair not run: no cache negatives" |
| I-6 | `run_chunk` and `prepass` (E2) | the default per-frame loop; no prepass | — |
| I-7 | `reenter` (E5) | J-ct-a only: her act back into her inputs as in map_step | J-ct-a not booked |
| I-8 | shared phase-0a blocks (CCEP1 EP1-m4) | `inputs.debleed` (V1, V2) and `qc.dead_time` (Q, M2, M1) as one phase-0a output in R's bundle, applied in `inputs.clean`'s offline stage before R's pre-fit and the cache, read by every family (EP5's τ_off and EP6's traces use the same δ); the QC record's `ab_clock_lag_s` with `ab_clock_lag_valid` read where present | `debleed = ctg_only`: `ctg` builds its own cleaned cache (+0.75 GPU-h, +36 GB), R stays pre-fit on uncleaned features (labelled), and the other families keep their own dead times |
| I-9 | κ per block by time share, 3090 and 4090 apart (K1) | `kappa_types`: launch-bound loop, bf16 MLP, fp32 decode, bandwidth; `perf.card_timing` on both | the planning κ 1.6 |
| I-10 | `guard.act_reader_formed_with` structural (CCEP1 EP1-m2) | the traced-graph check of §7.4 step 5 | the bit-identity test of §7.4 alone |
| I-11 | route registry | prefix O5-: O5-1 to O5-6 (EP4) and O5-7 to O5-9 (J-ct-a); the O6 instances of §7.3 under `ctga` | — |
| I-12 | the [P-EQ4] cells | counts 285 / 364, 372 / 451, 638 / 717; lean 23.2 (net 21.9), full 43.45, J-ct-a adder 8.6 (7.95 net); cache 0.75 booked once; κ̂ estimates 1.05 / 1.3 | — |
| I-13 | B.10 rows | §14 | — |
| I-14 | phase-0b tests | §11.5's list | — |
| I-15 | memory and checkpointing | C every 50 frames; ≥ 13 GiB headroom (J-ct-a ≥ 12) at B = 64; `mem.reserved` replaces the arithmetic | — |

E6 (EP6's held code in aux) does not concern this file.

---

## 13. Every objection the EP critics raised against EP4, with the repair and where it sits

| # | Objection (critic) | Repair | Where |
|---|---|---|---|
| 1 | **EP4-S1: the dead time guards an offset and instantaneous bleed, not sustained bleed; L_pair can still be won by a leak** (CCEP1, serious) | V1 debleed of `energy_db` at 100 Hz with β̂_v, ô_v fixed in phase 0a per vendor; V2 pre-registered whole-column rule for all nine voice columns (co-modulation and level-shift tests); V3 scorer rule at the gate; CCEP1's label, extended; the near-aligned diagnostic extended to ±(δ + 2) frames | §2; §11.1; where-list |
| 2 | (found while repairing 1) a per-frame voice mask inside his speech would put his speech timing into her exposure and create contingency | whole-column removal only; `ctg.no_mask_timing` | §2.3; §11.5 |
| 3 | (found while repairing 1) a step-time debleed would make her state depend on his raw voice, failing Principle 3's door | debleed and V2 materialised offline before R's pre-fit and the cache; `p3.debleed_offline`; label; live placement labelled, nothing chosen | §2.5 |
| 4 | EP4-m1: rate invariance breaks below one frame of mass (CCEP1) | label "rate-invariant for entries with B, E ≥ 1 frame; rarer entries read the floor" | where-list |
| 5 | EP4-m2: p̂° is an uncalibrated capped product of lifts (CCEP1) | label "her events' forecast by her table's lifts (uncalibrated; stop-gradient)"; reliability print; the calibrated form is EQ6's J-tc-inn | where-list; §6 |
| 6 | EP4-m3: "removes what the dyad's past predicts" should be "what her table predicts" (CCEP1) | wording | where-list; §6 |
| 7 | EP4-m4: the equal-state alphabet favours ctg (CCEP1) | "alphabet from ctg's run" printed beside each pair; `alphabet = H*` kept as the neutral corner | §8 |
| 8 | EP4-m5 / EP1-m4: set sums omit the readings cache (CCEP1, CCEP2 EP4-T4) | 0.75 booked once and included in every sum: 190.3, 223.65, 194.2, 198.25 | §11.6 |
| 9 | EP1-m4: EP5's τ_off and EP6's traces need the same dead time; one shared `qc.dead_time` and `inputs.debleed` (CCEP1) | both as shared phase-0a blocks in R's bundle (I-8), with a stated fallback | §3.5; §12 |
| 10 | **EP4-T1: M1 will likely return "unmeasured" on bleed-suppressed audio** (CCEP2) | M2 leads (per modality pair, on cleaned features); the QC clock-lag field leads where present (absent in qc.py as filed: fact recorded); the QC fields that exist as admission filters; M1 a check that can only lengthen δ; δ = 3 fallback; every case written out | §3 |
| 11 | EP4-T2 / E4: L_pair reads frames beyond the chunk (CCEP2) | declared cache negatives drawn at batch build and prefetched with the batch (≈ 39 MB per step); `score_chunk_local` amended | §11.4; §12 I-5 |
| 12 | EP4-T3 / E3: the family loop runs no keep flag (CCEP2) | `flag_from_aux` per frame on ctg's aux; fallback labelled | §11.2; §12 I-4 |
| 13 | E1: four step signatures, no `read` (CCEP2) | v10.2's one signature; `read` given; `keep_lag = 'shift'` | §11.2; §12 I-1 to I-3 |
| 14 | E2: no chunk-level step (CCEP2) | the default per-frame loop; no prepass | §12 I-6 |
| 15 | E5: no acts re-entry on the family path (CCEP2) | `reenter` for J-ct-a | §11.3; §12 I-7 |
| 16 | K1: κ by dominant type; 3090 and 4090 not apart (CCEP2) | κ̂ by time share per block type, both cards (≈ 1.05 / 1.3, estimates); `perf.card_timing` replaces | §11.6 |
| 17 | §1.4: per-frame loops save activations unless checkpointed (CCEP2) | C every 50 frames, stated; MLP_c activations counted | §10 |
| 18 | **D171 label owed** (CCEP3) | "δ limits what the contingency table counts, for recording artefacts; it limits no output and is not there to prevent copying…"; the same for debleed and V2 | where-list; §2.6; §3.5 |
| 19 | **Live-δ label owed** (CCEP3) | "δ is Seamless's measured guard and stays as trained live; the live latency is measured (L5) and printed beside it" | where-list; §3.5 |
| 20 | **`inn_sign`'s status unstated** (CCEP3) | an engineering arm of J-ct-inn, not a level of any switch; `pos` booked, `both` reported like `self_nonarrival`; split, never pooled, never reported against `omission.stings`; Rule A only on a tie or win in every J-ct-inn gate cell | §6 |
| 21 | J-ct-a to be written with a non-negative source and EP5's full guard set (CCEP3 slot) | three lines, 638 / 717; [u°]₊, [u°]₋; O6-1 to O6-20 in contingency form; O5-7 to O5-9; the one-way perturbation test; lineage | §7 |
| 22 | EP2-m5: J-ct-a priced from a sketch not in a file; a_t and ẑ_t used for two things; the masked lift needs masked LN (CCEP1) | filed here with a^C and ẑ^act; mLN over kept entries | §7; J-ct-a lines |
| 23 | EP2-T5: J-ct-a's signed source (CCEP2) | the split, each part non-negative; `ctg.nonneg_counts` | §7; where-list |
| 24 | EP2-T3: J-ct-a's stage B needed in the lean (CCEP2) | priced inside the adder | §7.5; §7.7 |
| 25 | (found while writing 21) a loss reaches the act head through u° (O6-3) | sg on c^z and ẑ^act inside u° | line (1·ct-a); §7.3 |
| 26 | (found while writing 21) the sketch's mask zeroes target columns of Λᵀb, not her source rows | Λᵀ(χˢ∘ ⊙ b) | line (2·ct-a); §7.2 |
| 27 | (found while writing 21) her draw rows reach what the act head reads one frame later, through the rate, the gain and the keep flag | rate and gain from h^χ; her code and forecast from h^χ; one-way by construction | lines (1·ct-a), (3·ct-a); §7.2 |
| 28 | O6-18's lineage (CCEP3, for EP5; applied here) | `guard.ctga_lineage_no_unmasked` | §7.3 |

**Serious objections against the parent: one (row 1), repaired.** No repair adds a line or a token to the main or innovation settings.

---

## 14. Settings rows: every switch on the open list, as this operation stands (nothing decided, no default)

- **Principle 3.** `strong` is live with D19 in EN2's form; `complete` is booked beside it, labelled broader. `complete` = `strong` **for the state**; `complete`'s target space is not represented stand-alone. Weak has no form here. Debleed is recording cleaning done offline and moves no reading of his into her state (§2.5). Under J-ct-a, her code reads h^χ; his targets read h.
- **K4.** The shares (0.4, 0.2, 0.4) are the harness's draws; the word clause at factor 1; his covered groups zeroed before R (fp32 re-read), η̄• scaling his exposure; (iii)'s two labelled forms are the host's. V2's removed columns are removed before K4's draw, so K4 acts on the kept columns. K4b: no place.
- **The singular evening and `keep_singular`.** `off` (ς ≡ 1) and `learned` are representable; the dilute levels are not separable from "off" and raise (labelled, not chosen). The "off" label: "a moment's write is bounded by its frames' mass by construction (events in [0, 1]); size does not change persistence; the dilute levels are not separable and raise." Keep through n from v10's flag ring, one frame late (labelled). Under J-ct-a, ς and n read h^χ and code°. G5 line: a moment's share of any count is at most its frames' mass × n, fading at the same learned rate as every other moment.
- **The keep criterion.** EN2's labels verbatim. `contingency_R` is a D19-e evaluation with facts (a)–(c); nothing is adopted.
- **`omission.stings`.** His non-arrival after a source event raises B without N, so lowered sufficiency is **written by construction**; "unwritten" is not separable. The D19-e reference would count an expected event of his that does not come; never live. Under J-ct-inn's `inn_sign = both` and under J-ct-a's [u°]₋, *her own* expected-but-absent events become sources: her own non-arrival, outside this switch, never reported against it. His non-arrival between sessions is not representable (synthetic gaps). Labelled; decided nowhere.
- **`own.time`.** κ_u(Δ) on absence steps reaches the pull. Absence flow {moves; only fades}: **"only fades" by construction**; "moves" is not representable and raises. The delay line and traces freeze across gaps; no act is drawn on a gap step. `gap_grad`: no place.
- **`mourn.drains`, `drain_scope`, `partner_maps`.** A drain returns C to C₀ whatever the pull (J-ct-a: her draw rows too). `drain_scope` {whole state; his quadrants only} both representable, live only, no default. `partner_maps` drawn only if `iter.partner_changes` > 0, with EP4's scope labels.
- **Erasing or overlaying.** Erase only, by decay; overlay not representable (labelled). `write_depth`: no place.
- **The permanence floor.** r_min clamps the rate (levels none, 1 per week, 1 per day, 1 per hour); none chosen.
- **The prior pull on means.** The pull toward C₀; its "off" is trainable. Every cell of the joint (pull, floor) row is definable; (off, floor > 0) fades to lift 1, "holding nothing". Birth is at C₀ at either pull; "pull off" must not be read as "no prior". None chosen. L_pair's windows run at the (pull off, floor none) cell internally: a training computation, not a setting of the row.
- **`seek.forecast`.** No act path in main or J-ct-inn. Routes O5-1 to O5-6 as in EP4, each guarded and labelled "encodes no act path; broader than off; not the record's direct-effect form". **Under J-ct-a:** an act head exists and reads only code° from h^χ, which holds no cross-moment of her draw with his data (§7.2); the her → him draw lift (the engine's ITT estimate) is read by no act, row, loss or default (O5-8); O6-1 to O6-20 and O5-7 to O5-9 guarded (§7.3). **"On" is not representable; the record's "off" (the direct effect) is not written here; nothing is decided.** The live offline ITT may be shown to the operator beside this switch as context only (O6-17).
- **L27.** No place (no row reads C's her-source part).
- **ϑ_N.** No site (no body variables; under J-ct-a, an act head with no need term).
- **`lived_share`.** No place.
- **No place in this operation** (the record's no-place list kept; none mapped to any setting here): `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25/L27, `protest.valued`, `ache.ages`, `attn.feeds` (his attention enters only as reading-space events, which feed no need variable), K9/Q36, `send_snippets`, habit exponents, `disclose.valued`, guests' templates.
- **`cause_birth`.** No place in this file.
- **Not switches (labelled so):** δ, β̂_v, ô_v and the kept-column table are measurements fixed in phase 0a; the V1–V3 thresholds, `pair_lag_min`, g, s_min and the near-aligned range are engineering constants; `inn_sign` is an engineering arm. None is an operator question, and none is chosen by loss.
- **Labels (context only):** the lift and log T are "how contingent and how surely", not a stability of coordination; "predictive, not causal" beside every her → him quantity in main and J-ct-inn ("proxy: sequential ignorability" for J-ct-inn; "instrument only live, for her draw; on Seamless a proxy" for J-ct-a); S5: the her → him quadrant is the engine's own estimate, and S5 is judged by the accepted instrument; the types are "learned event types over the reading and its step", and a probe's reading of a type is never a category.

---

## 15. Ingredients, cited, and what was left out

**Ingredients** (round EA's files, op-round-EA/X1–X3, and through them their reports; the field sources through their research/ notes):
- **Contrast against a mismatched or shifted partner** (X3 D2, from R57, R59, R61, R62; X2 I31, the time-shifted matched null, from Reports 42, 43, 45, 46): L_pair with within-recording shifts.
- **Multi-horizon prediction of both people** (X3 D1; X2 I32): L_pred.
- **Predictive-sufficiency pressure** (X3 D3): the VIB.
- **Reading him through her own body** (X1 R1; X2 I2; X3 A9): R on both seats.
- **A spectrum of timescales; elapsed-time-aware steps** (X2 I4; X1 S5; X3 B7): the traces and the clocked pull.
- **Population prior with per-person adaptation** (X3 D4): C₀ as the birth and pull point.
- **Write by innovation** (X3 B1) and **the act residual as the regressor for what she caused** (X2 I28, from Report 36's L4 and Report 35's Kx3): J-ct-inn's ι° and J-ct-a's draw share u°.
- **Own acts as known inputs; the efference copy** (X3 B3; X2 I24; X1 K1): J-ct-a's draw-free twin.
- **Why randomisation must come from her own acts live** (X2's left-out list: Seamless has no randomised acts, so identification waits for the live draw): J-ct-a's "instrument only live" label.
- Watson's two indices with explicit time base and base rates (research/watson-1997-contingency-two-indices.md); perfect against imperfect contingency (bahrick-watson-1985-…; gergely-watson-1996-…); self- and interactive contingency together (beebe-2016-…); the closed-loop confound and sequential exchangeability (contingency-causal-synthesis.md); bounded within-recording shifts and the shared-prompt warning (moulder-2018-synchrony-surrogates.md); transfer entropy (schreiber-2000-transfer-entropy.md); InfoNCE (vandenoord-2018-contrastive-predictive-coding.md).
- The data-prep's alignment findings (research/data-prep/README.md §2; training/data/qc.py's docstring and fields): the hazard V1–V3 and δ guard, and the QC fields used as filters.
- From memory, marked: Hebbian fast weights (Ba et al. 2016), linear attention's denominator (Katharopoulos et al. 2020), RetNet's multi-decay heads, the DNC's link matrix (Graves et al. 2016), PMI and negative sampling (Levy and Goldberg 2014), power-domain leak subtraction as in spectral subtraction (Boll 1979).
- **The record's ingredients through their owners:** R and Principle 3's door (EJ4 → EN2); F_α and the increment-form pull (EJ2/EK2); the absence clock and floor (EK1–EN1); D19 and its flag ring (EN2; v10-1); the `Family` kind and slot contract (EO1, EP1; CCEO2, CCEP2); EN3's act head and the implied draw (EN3, EP2); EP5's route registry O6-1 to O6-18 and CCEP1's O6-19, O6-20; J-a and EK2's lines for the equal-state comparators; EP4's three lines, unchanged.

**Left out:**
- partialling on his own past (kept in J-a-eq as the comparator); in J-ct-a, partialling her draw against anything (it would reopen O6-19 and O6-20);
- a signed source in any setting (it breaks the log read);
- a step-time debleed (Principle 3's door); a per-frame voice mask inside his speech (mask-induced contingency); debleed of the eight nonlinear voice columns by subtraction (not defined at the feature level);
- a quadrant-specific dead time (two source vectors); a per-vendor δ (one δ, the maximum, errs long);
- a calibrated p̂° (it needs a target on events; EQ6 holds the calibrated form);
- a circular shift; other-session negatives in the trained term;
- an exact posterior; a point-process likelihood;
- fixed delays chosen by hand, "self" thresholds, contingency maximising and logical implication;
- body variables; every named paradigm; any value, score or choice made from her draw's estimated effect.

---

## 16. What could reach Claude

Nothing. No count, contrast, code, residual, dead time, debleed coefficient, kept-column table, probe, score, draw or estimate produces text or enters a prompt, and **no fixed text for Claude is proposed.**

## 17. Open (named, not settled here)

- **Whether M2 measures the offset on Seamless.** If no modality pair's peak is measurable and the QC record never carries a clock field, δ = 3 is a guard by assumption, labelled. A true lip-sync check (data-prep open question 6) would sharpen it.
- **Whether V2 removes most voice columns on some vendor.** Then the voice reaches the state through few columns there; the kept-column table and the face-only and voice-only diagnostics show it. Nothing is chosen from it.
- Whether v10.2 shares the input stage across families (I-8), which decides whether R is pre-fit on cleaned features for every family.
- Whether chained lives change partner (`iter.partner_changes`), which decides whether `partner_maps` can be contrasted in training.
- v10.2's exact interface names (EQ1).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
