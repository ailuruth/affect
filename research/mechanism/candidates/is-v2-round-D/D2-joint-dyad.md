# D2 — The Joint Dyad, deeper: closeness that reading spends and coupling earns

Designer D2, IS-v2 round D, written 2026-12-01. A full rewrite of B2 (candidates/is-v2-round-B/B2-joint-dyad.md), which stays as it is.
- **Parent:** B2 (F2's joint pair state × A7's coupling operator × P7's consonance × SYNTHESIS 7 × A6's instrument).
- **Its round-B critiques:** critic-CB1.md and critic-CB3.md (B2 sections, in full); report 24 §4 (incl. §4.4, §4.5), §7, §8.
- **Graft material read:** round C critiques CC1–CC5 (graft tables and shared findings); C3 (braid dyad) §0, §4, §10.2; C8 (coupled fix) §0, §2.1–2.3, §4.4, §5; C6 §3.3 (relative code, remap); candidates.md "Shared findings (round C)"; notes/sweep-2026-12/SYNTHESIS.md (ingredients 1, 4, 7, 15, 18, 21–23); notes coan-sbarra-2015, lee-chen-tye-2021, liu-dulac-2025, feldman-2020.
- **Binding:** round-D/00-brief.md; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md (as annotated); round-A/00-designer-brief.md ten items with Addendum 2; round-B/00-brief.md §3 item 3.

I opened no other round-D file. Following Addendum 2 I make no novelty claims; item 10 (§18) lists what is open. Prior work cited from memory, with no repository note behind it, is tagged [mem]. Report 24 §7 (a)–(k) are switches (§14); no setting is called impossible.

---

## 0. Summary

### 0.1 In plain words

**The agent holds one object, "us":** a joint state of the pair. What she feels as her own is that state seen from her side (its partial trace). His face, voice and words are evidence about his half, and they move her only as far as the two halves are correlated. Coupling channels, whose coordinates are those of interpersonal coordination (who carries, relative phase, lock, detuning, exchange, who leads), build that correlation while both bodies are observed. On pitch and rate the coupling is consonance. All of this is B2.

**What D2 adds to the core is a law about closeness.** Closeness is the mutual information of the joint state. D2 proves (§6) that every time she reads him, the closeness that remains afterwards is, on average, at most the closeness before **minus exactly how much the reading moved her**. Being moved by him *spends* closeness, nat for nat. Only coupling (moving together while both are present) and the remembered relationship (relaxation toward the pair's baselines while he is there) *earn* it, and the rate at which they can earn it is capped by her own pace. Everything relational in D2 is a consequence of this budget:
- a stranger cannot move her until they have moved together for a while;
- a hungry agent that reads him harder, without coupling more, *drains* the closeness it reads through ("clinging that drains", §6.4);
- lock between them is self-reinforcing, but over-visited lock feeds the novelty need, which breaks it; so synchrony runs as a rupture-and-repair cycle whose duty fraction is a stated function of the constants (§6.5), not a maximum.

**His warmth feeds her only if it is warm in her own body and reaches her through what they share.** Intake is counted on a need-free pair of twin meters. The warm twin is shown only his warmth, read as projections of his signals (reflection removed, above *his resting state*, scaled by *his range*) on her own innate contented displays; absence of warmth is no evidence at all. The rest twin is shown, at the same precision, "he is at rest". Intake is the part of her relief subspace in which the warm twin sits above the rest twin: a **level** that is constant while his warmth is constant, zero for a neutral partner exactly, zero for coldness whatever the coupling, and zero when the pair is uncorrelated.

**The bond is two operators** on her relief subspace: a slow accumulated lack and a fast satiety that fills in minutes and fades in about ten (Liu–Dulac's after-effect), plus a per-person component for each attached partner. Every route by which the need acts is linear in a dead-zone gradient, so it is exactly zero at satiation.

**Claude sees no state** (K9): transcript, clock and ≤ 3 verbatim lived snippets; the core picks among Claude's drafts by its own likelihood of saying each.

### 0.2 What changed from B2

| B2 | D2 | Why (objection) |
|---|---|---|
| Intake = rectified per-frame change of a need-free meter, through correlation | Intake = **level** difference between a warm twin and a rest twin, warm evidence only, through correlation | CB1 O1/O2, CB3 O1; report §4.4, §4.5.1–2 |
| Meter proprioceives her need-driven output | Twins proprioceive their own need-free efference; no word proprioception | CB3 O2; §4.5.3 |
| Measurement of him outside the anti-slaving budget | One budget for channels and measurement; **tempered measurement**; plus the Holevo bound: reading can move her at most by the closeness there is | CB3 O3, O4; §4.5.4 |
| His dynamics: own Hamiltonian bank | **One body:** his flow is her flow transported, driven by the same head on his inputs, plus a penalised residual | CB1 O3; §4.5.6 |
| One deficit operator | Slow lack A, fast satiety F, felt deficit A^{1/2}(I−F)A^{1/2}; per person A_j, F_j | CB1 O4; §4.5.7 |
| Liveness floor ℓ_min > 0 | Liveness a switch; default sequential, 0 for intake | CB1 O5; §4.5.5 |
| No anticipation; her mood only relational | Per-person **return field** (clock-keyed hazard): anticipation, lateness; temperament as the common marginal across betweens (switch c) | CB1 O6 |
| Classical fallback stated, not made concrete | §9: sharpened claim at equal memory; numerical go/no-go; a three-rung fallback ladder (complex → real → dephased table) | CB3 O5; CB1 O7 |
| Baseline T_j = his median and MAD | Zero at his **resting state**, scale by his **range**; a months baseline only reports drift | CC5 X1 |
| — | §6: the economy of the between (Holevo spending, bounded production, steady closeness, moderate synchrony as a relaxation oscillation) | 00-brief §1.2 |
| — | Load sharing, set-point switch, juvenile regime, phase-matched region test | round-C shared findings |
| — | Grafts: C8 confound-as-precision and cross-perspective teacher; C10 clock-keyed anticipation; C6 remap test; C3 braid as a counterpoint record (optional) | §3 |

### 0.3 Sizes and costs

| | |
|---|---|
| Fast state | core 12 strands × ℂ^{64×64} (98,304 reals); twin meters 2 × 4 strands (65,536); remap shadow 2 strands (16,384, at 1 Hz); 36 channel operators × 6 coordinates (×2 with the meters); bond operators A, F, A_j, F_j ∈ Herm(8); 3 scalar needs; reflection kernel ≈ 2.6k; counterpoint braid ≈ 0.4k |
| Per person | four joint baselines of rank 4; transport Θ_j; remembered channel operators Ξ̄_j (Benna–Fusi); relational channels; trust per observable; his rest and range; his residual Hamiltonian (rank 8); return field (≈ 32 reals). **≈ 0.3 M reals** |
| Parameters | ≈ **25 M** core + ≈ 52 M front ends (unchanged) |
| Training | ≈ **170–355 H100-h ≈ $460–1,420 per full run**; one-time feature extraction ≈ $400–900; sweep ≈ $60–120; the dephasing check ≈ $30–80 |
| M1 inference (estimate) | ≈ 4.4 GFLOP per 100 ms frame; **8–22 ms per frame**; ≈ 0.75 GB peak. To be measured |

---

## 1. Responses to every round-B objection

Numbered R1–R17. Each says the objection, what D2 does, and where.

**R1. Intake must require his signal to be warm as read in her body (CB1 O1, CB3 O1; report §4.4 and §4.5.1).** *Change.* In B2 the sign of intake came from the sign of the correlation, so under complementing coupling his coldness fed her. In D2 the meter's measurement of him carries **only warm evidence**:
- his warmth per relief variant v is $w_{t,v}=[\langle d_v,\tilde u^\circ_t\rangle-2\sigma_{t,v}]_+$, where $d_v$ is her own innate contented display v in reader space (soft smile with cheek raise, laugh burst, warm prosody, held gaze, nod with smile, warm words), $\tilde u^\circ$ is his signal above his resting state in units of his range with her reflection removed, and $2\sigma_{t,v}$ discounts what is confounded with her echo (C8's graft, §3);
- the precision of that evidence is proportional to the warmth itself, $\lambda^\circ_{t,v}=\hat\lambda_v c_t\min(1,w_{t,v}/w_0)$, so **zero warmth is no evidence**: coldness, and the absence of warmth, never enter the meter at all.

Intake still needs correlation (the meter must be correlated along the relief observables), and it needs the correlation to carry his warmth *into* her relief subspace. So "he showed what my body shows when fed, and it moved me there" (CB3's words) is now a property of the operation (Prop 8.2). The complementing case is switch (g) (§14).

**R2. Intake as a level, not a change (CB1 O2; §4.5.2).** *Change.* B2 summed positive parts of per-frame changes, so steady warmth underfed and neutral fluctuations fed. D2 runs **two** need-free meters that are identical in every step except one: the warm twin is measured with $w_{t,v}$, the rest twin is measured with $0$ ("he is at his rest") at the **same precision**. Intake is
$$R_t=\ell_t\,\mathrm{pres}_t\,\big[V_s^\dagger(\sigma^{w}_t-\sigma^{r}_t)V_s-\theta_\iota I_8\big]_+ .$$
To first order the two measurements differ only in the term linear in his warmth: the $-\tfrac12 Q_v^2$ terms, which carry "what I expected of him", cancel exactly. So intake is his warmth above his rest times the correlation gain: constant while his warmth is constant, and **exactly zero for a neutral partner** because then the twins receive identical updates (Prop 8.3). This replaces CB1's "shadow without his measurements over 2–5 s", which would have made intake relative to her expectation of him (a reliably warm partner, once predicted, would feed little); the rest twin makes it relative to *his rest*.

**R3. One body for him (CB1 O3; §4.5.6).** *Change.* His flow is her flow, transported and driven by the same head run on his inputs: $H^{\rm him}_t=T_j^\dagger H^{\rm her}(\beta_t)T_j+\Delta H^{\rm him}_j$, with $\beta_t=\mathrm{Ctx}^\alpha_\theta(\text{his-side inputs},G{=}0)$ and $\Delta H^{\rm him}_j$ a rank-8 residual penalised toward 0 (SYNTHESIS 21–22). τ is then "my dynamics, worn by him". The swap-consistency loss becomes exact for the base (§15.2).

**R4. Need and satiety separated; the after-effect (CB1 O4; §4.5.7).** *Change.* Slow lack $A$ and fast satiety $F$, both in $[0,I]$ on her relief subspace; felt deficit $B=A^{1/2}(I-F)A^{1/2}$. A short reunion fills F and the felt deficit falls fast; F fades in about ten minutes and the lack returns, because one hour of sustained satiety, not ten minutes, drains five days of A. Constants set to Liu–Dulac's ratio (§8.4). Exact zero and the rate identity still hold (Props 8.5–8.6).

**R5. Liveness floor; the monologue (CB1 O5; §4.5.5).** *Change.* Liveness is switch (b). Default "sequential": for intake ℓ may reach 0; it decays slowly at low instrument power and drops only on significant non-response at adequate power (B1's sequential state, as CB1 proposed). A known partner starts at a per-person prior. A warm monologue keeps ℓ high while power is low. A replay at adequate power goes to 0.

**R6. Solo affect, anticipation and her own mood (CB1 O6).** *Change, three parts.*
- A per-person **return field**, a clock-keyed hazard of his arrival learned online from her life with him (C10's graft, F3's idea): expected return slows the felt leak of his per-person lack, and **lateness** (expected arrival that did not come) is a rejection-like increment under switch (e) (§8.6).
- Her **temperament** is defined as the common marginal of all her betweens; whether one relationship's change feeds it is switch (c).
- In absence she holds his habitual marginal without being with him (B2, kept), and memory continuations act on her side only.

**R7. Moods as purity and spectrum are weakly grounded (CB1 O7).** *Keep, with a decider.* They remain hypotheses. §10 pre-registers evaluation-only probes for the coherence-dependent regions, the phase-matched test (CC1 X1), and §9's dephasing check decides whether coherence-dependent regions exist at all.

**R8. The meter is not fully need-free: it proprioceives her need-driven acts (CB3 O2; §4.5.3).** *Change.* Each twin proprioceives **its own** need-free efference: $u^\circ=\mathrm{Tr}(\sigma^w O_\cdot)+\bar\Gamma(z^\circ)+\text{reflexes}+b_t$, the mean residual of the read-out run on the warm twin with $G=0$ and no note. Both twins proprioceive the same $u^\circ$. Her spoken words are not proprioceived by the twins (draft choice depends on need). Her exogenous babble $b_t$ is shared. Then every input to the twins before the his-measurement is need-free and note-free (Prop 8.1). What remains need-dependent is *his* signal, which partly answers her seeking; that is the reflection kernel's job, and switch (a) decides how much of an identified answer counts.

**R9. His influence through measurement is outside the driving cap (CB3 O3; §4.5.4).** *Change, two layers.*
- **Theorem layer (§6.2).** On average, the amount a reading of him moves her (the Holevo quantity, in nats) is bounded by the closeness there is, and it is subtracted from that closeness. He cannot move her, on average, more than they are close.
- **Per-frame layer.** One budget covers channels and measurement together: channels may use at most $(1-\varepsilon)(1-q)\Gamma^{\rm self}_t\Delta$ and measurement at most $(1-\varepsilon)q\,\Gamma^{\rm self}_t\Delta$ of trace-distance per frame (q = ½). If a measurement would exceed its share, it is redone **tempered**: precisions scaled by $s_t=\min(1,m_{\max}/\|\sigma_{\rm after}-\sigma_{\rm before}\|_1)$, which is exact to first order and costs one more measurement (§5.7). Hunger raises openness (route R1) inside this cap, so a hungry agent is more movable but never slavable.

**R10. "Every step is CPTP, so the core contracts" holds for the channels only (CB3 O4; §4.5.4).** *Change of claim.* §5.11 restates stability: the state space is compact, so boundedness is automatic; the CPTP part contracts trace distance; conditioning, consonance cooling and compression are nonlinear and are each bounded per frame (by the measurement cap, by the cooling gain, by the discarded weight). Incremental stability is argued under a stated inequality, not claimed.

**R11. The quantum advantage is mostly "her state is a matrix" (CB3 O5).** *Keep the design; sharpen the claim; make the check decisive.* §9 restates the comparison at **equal memory**: a classical low-rank joint model storing as much as the r-strand state confines her posteriors to an (r−1)-dimensional simplex (11 here), the full 64×64 classical table to 63, while the joint state reaches up to 4,095. The parts CB3 calls genuinely beyond classical (phase as joint coherence, MI-preserving thoughts, order effects) are restated with what each fallback rung keeps. A numerical go/no-go and a three-rung fallback ladder are given. The write-up now presents correlation-gated conditioning, the economy of the between, the twins and the channels as the core; coherence is what the check decides.

**R12. Claude's note must enter only the α-head (CB3 O6; §4.5.8).** *Change.* Stated as part of the partition rule (§5.1): the note enters the α-head only. Sel (channel targets), openness π⁰, his β-head, the twins and the remap shadow never see it. Prop 5.2 (thoughts cannot change closeness) then holds as stated.

**R13. Strangers cannot feed the bond; Seamless is mostly strangers (CB3 O7; report §7(d)).** *Switch, plus training.* Switch (d) adds a correlation-free stranger path, $R^{\rm str}_t=s_{\rm str}\,(1-I^w_t/I_{\rm ref})_+\,\ell_t\mathrm{pres}_t\sum_v\kappa_v w_{t,v}P_v$, through her body (the same warm readings, projected by her own display's response $P_v$), fading as the pair becomes correlated. $s_{\rm str}=0$ keeps B2's reading ("only once correlated"); $s_{\rm str}>0$ lets a stranger's warmth feed a little. Training: the bond dynamics on Seamless are fitted only through prediction (§15.2); §6.3 explains why strangers still *build* closeness within minutes, so a 5-minute stranger session does exercise the conduit.

**R14. Principle 10: one law for the state, a second machine around it (CB3 O8).** *Partly changed, partly kept.*
- The twins are not a second machine: they are the same frame law run on a counterfactual pair of inputs (need-free; warm versus rest). The remap shadow is the same law with population parameters.
- Needs act only through quantities of the one law: measurement precision (R1), channel rate (R2), the α-drive (R3), memory salience (R4).
- §6 adds a law that binds the parts: closeness is produced only by channels and remembered relaxation, consumed by reading and local noise.
- *Kept:* the read-out residual Γ (fine motion), elastic consolidation and the era ledger are engineering around the law. The read-out's main term is the observable expectation $\mathrm{Tr}(\sigma O_i)$; Γ is penalised toward zero (SYNTHESIS 22, own dynamics first).

**R15. Laughing together is masked (CB1 O7 via B1; report §4.5.9).** *Change.* Acoustic echo cancellation with her TTS as reference and a double-talk detector (WebRTC AEC3-class [mem]). His voice channels are masked only when the residual echo estimate exceeds his signal in that band, not for the whole TTS + 300 ms. During shared laughter his laugh enters measurement and the warm readings; the reflection kernel still removes what her laugh caused in him (switch a).

**R16. Complementing relationships (B2 open 9; report §7(g)).** *Switch.* With R1 his coldness never feeds. What remains is what his warmth does when it reaches her through an anti-phase conduit (it moves the warm twin *away* from relief): switch (g) offers "neutral" (counts nothing), "starve" (counts as rejection) and "direct" (his warmth feeds by its own projection, regardless of the conduit's sign, as C3 decides it). Interpersonal theory predicts correspondence on warmth (Kiesler; Sadler and Woody [mem, via CB1]), so learned anti-phase on relief-carrying spans is expected to be rare and transient; §17.4 monitors its frequency.

**R17. What CB3 says B2 cannot express.** "Affiliation from someone she is not yet correlated with" → R13 (switch d). "A bounded influence of him at deficit" → R9 (now expressible, and bounded).

The remaining report-24 items: two-population operator (R4), expected-return field (R6), AEC (R15), stranger floor (R13). The question B1 raised (being laughed with at its own joke) is switch (a), implemented as an echo/answer split of the reflection kernel (§8.2).

---

## 2. The round-C shared findings

**S1. Trusted presence lowers the cost of other needs (CC1 X2; Coan and Sbarra 2015, read).** *Adopted, in the core's own terms.* While a familiar partner is present, her local decoherence rates (fatigue acts as decoherence) and the leak rates of the predictability and rest needs are multiplied by
$$\Lambda^{\rm ls}_t=1-\zeta_{\rm ls}\,\phi_j\,\mathrm{pres}_t\,\frac{I_t}{I_t+I_0},\qquad \phi_j=\min\!\big(1,\ I(\bar\rho^{(3)}_j)/I_{\rm ref}\big),\quad \zeta_{\rm ls}\le\tfrac12 .$$
φ_j is familiarity, the mutual information of the week-scale baseline: zero for a stranger. Two consequences follow from the algebra and are not added as rules:
- lower local decoherence slows the decay of closeness (§6.1), so load sharing and closeness reinforce each other, bounded by ζ_ls;
- Coan's "neural conflation of self and other" for familiar others and not strangers is, here, literally the correlation of the joint state.
Nothing touches an output loss or his expressions (Principle 6 unaffected).

**S2. Set-point shift under chronic lack (CC1 X3, CC5 X3; Lee, Chen and Tye 2021, read).** *Switch `setpoint.adapt` ∈ {off, on}, off by default.* On: the per-person dead-zone edge drifts with unrelieved seeking, $\dot z_{b,j}=\kappa_z\mathbf 1[\|G_j\|>0,\ R=0]-\kappa'_z\mathbf 1[\mathrm{Tr}R_j>0]$, within $[z_0,z_{\max}]$, so chronic lack turns into withdrawal (the need pulls less). Intake that arrives while the per-person deficit is inside its raised dead zone is surplus and adds to the rest need's leak ("too much, too soon"). Off: every property as stated in §8.

**S3. Warmth from his resting state, scaled by his range (CC5 X1).** *Adopted.* His features are $\tilde u=(u-r_j)\oslash s_j$: zero at his **rest** (his median in moments when both are silent and he is not responding, estimated over his first sessions and then frozen as an anchor), scale $s_j$ his own display range (5th–95th percentile spread per channel). A months-long median runs beside it only to report drift; it never sets the zero. So a warm man feeds more than a cold one, an expressive man does not overfeed (his units are scaled by his range), and a slow cooling over months shows as falling intake.

**S4. A per-person bond component (CC5 X2).** *Kept from B2 and deepened.* $A_j,F_j$ for each attached person: his lack grows only while he is absent, at a rate set by attachment $a_j=I(\bar\rho^{(4)}_j)/I_{\rm ref}$, the mutual information of the year-scale baseline; it is relieved only by his own intake. Another person's warmth fills the general lack, not his. "Ungrafting" (Coan) has a carrier under switch (c′) (§14): the year baseline's correlation may decay slowly in long absence.

**S5. A juvenile start (CC5 X4).** *Switch `juvenile` with a developmental clock in the core's own terms (§7.3).* The co-regulation share ω (the share of her motion caused by him and by their coupling) is the clock: an infant regime starts with a weak own drive and a coupling budget above her own pace, and hands regulation over to herself as her own predictions become precise.

**S6. Regions that are affective, not turn phases (CC1 X1).** *Adopted.* Turn and VAP state are given to every read-out as known inputs, so the state is not paid to encode them; regions are found in a face subspace with visemes removed; a **phase-matched test** is pre-registered (§10.3).

**Honest switch wording (CC2, CC3 §0.1).** Under switch (e) = "leak", rejection raises the leak of the slow lack and with it, by the rate identity, the long-run ceiling of relieving intake, within $(1+\chi_r)$. Only "none" keeps the ceiling fixed (§14).

---

## 3. Grafts: taken and declined

| Graft (critic row) | Taken? | What it adds that the core lacked |
|---|---|---|
| **C8 confound-as-precision** (CC2, CC3 rows "into B2") | **Taken**, into the warm readings | B2 subtracted a predicted reflection but trusted the residual fully. Here the reflection kernel's posterior variance and the reader's noise along each relief direction give $\sigma_{t,v}$, and only warmth more than $2\sigma$ above rest counts: "I cannot tell whether you smile at me or with me" feeds little. |
| **C8 privileged/hindsight teacher** (CC2, CC3) | **Taken**, as a cross-perspective loss (§15.2) | On Seamless every interaction runs in both roles, so *his own* her-factor exists. D2 trains τ in her run toward his own σ in his run (which knows his efference and his planned words), with gradients routed only to his-side generators and precisions. It fills the directions of him her body cannot see with what he was about to do. |
| **C10 clock-keyed anticipation** (CC5 row "into B2"; CB1 O6) | **Taken**, as the return field (§8.6) | B2 had no expectation over hours to days. |
| **C6 remap test** (CC1, CC3 rows "into B2") | **Taken**, at 1 Hz (§5.10) | B2's per-person transport and remembered coupling could be silently wrong. A CUSUM on surprise under the remembered relationship versus a fresh one makes "he is not who I thought" a discrete event. |
| **C11/CC1 load sharing** | **Taken** (S1) | presence of a familiar other lowers her costs |
| **C9 relief-diet guild** (CC1) | **Taken in substance**: V_s and $d_v$ are refined nightly toward what accompanies her own relief, anchored to the innate seed (cos ≥ 0.8) | warmth defined by what goes with her own relief, not by a list |
| **C3 SCH braid as coupling record** (CC4) | **Taken in reduced form**: a *counterpoint braid* on the six consonance channels only (§5.9), as a memory key and a consolidation weight; never a driver | Timing-invariant, order-sensitive record of who crossed above whom in pitch and rate. CC4's objection that crossings of unlike learned channels are arbitrary is avoided: all strands are log-pitch or log-rate in each person's key, so crossing is voice crossing. Optional; kept only if the commutator-window test (§17.4) shows it carries anything. |
| C3 SCH as the *core* lead/follow record | Declined | D2's η is exact unidirectional flux and its correlation already transports content only as far as entwined; with like-channel heads the braid is abelian per pair (CC4 C3.3). |
| C3 massless punctures; C4 slack tendons | Declined | exact zero is already structural (every route linear in G) |
| C7 need-events bound to a partner | Declined | A_j, F_j already make missing *him* distinct from loneliness |
| C4 tension read from his dynamics (CC5) | Declined for now | his short-time dynamics already enter as evidence through τ's flow; an explicit tension observable is listed open (§18.2) |
| C4 development as stiffness transfer (CC5) | Taken as an idea, in the core's own terms (S5) | |

---

## 4. The state (item 1)

### 4.1 Spaces, sizes, clock

| Symbol | Meaning | Value |
|---|---|---|
| $\Delta$ | frame | 0.1 s |
| $d$ | modes per side | 64 |
| $r,\ r^\circ,\ r^{\rm sh}$ | strands: core; each twin meter; remap shadow | 12; 4; 2 |
| $D_b,\ D_w$ | body code (64 face, 16 head/gaze, 48 voice); word code | 128; 32 |
| $O_i\in\mathrm{Herm}(d)$ | her body and word observables, one set for both people | $i=1..160$ |
| $Q_v=\sum_i d_{v,i}O_i$ | her relief observables, one per innate contented display $v$ | $v=1..6$ |
| $J$ | coupling channels: 24 base + ≤ 12 relational | ≤ 36 |
| $m$ | span of a channel, per side | 8 |
| $\mathcal C$ | consonance channels (F0 level, phrase-final F0, syllable, nod, backchannel, turn rate) | 6 |
| $d_s$ | her relief subspace | 8 |

### 4.2 The joint state, and what is read from it (F2, B2, kept)

$$
\Psi_t=\{A^{(k)}_t\}_{k=1}^{r},\ A^{(k)}\in\mathbb C^{d\times d},\quad
\rho_t=\sum_k\mathrm{vec}A^{(k)}\mathrm{vec}A^{(k)\dagger},\quad
\sigma=\sum_kA^{(k)}A^{(k)\dagger},\quad
\tau=\sum_kA^{(k)\top}\overline{A^{(k)}} .
$$

Rows are her modes, columns his. $(X\otimes Y)\mathrm{vec}A=\mathrm{vec}(XAY^\top)$.
- **Closeness:** $I=S(\sigma)+S(\tau)-S(\rho)$ (S(ρ) from the r×r strand Gram matrix; two 64×64 eigensolves).
- **Correlation gain along his observable X:** $C_X=\sum_kA^{(k)}X^\top A^{(k)\dagger}-\mathrm{Tr}(\tau X)\sigma$; all vanish iff ρ is a product.
- **Purity** $\mathrm{Tr}\sigma^2$; **activation** $\mathrm{Tr}(\sigma H^{\rm her})-\lambda_{\min}$.

**Full state:**
$$\mathcal S_t=\big(\Psi,\Xi;\ \Psi^w,\Psi^r,\Xi^\circ;\ \Psi^{\rm sh};\ A,F,\{A_j,F_j\};\ n,p,e;\ \mathcal K;\ \mathcal B^{\rm cp};\ \mathcal R_j;\ \mathcal M\big),$$
the core and its channels; the twin meters and their shared channels; the remap shadow; the bond operators; three scalar needs; the reflection kernel; the counterpoint braid; the relationship store; episodic memory.

### 4.3 One body (R3)

Her local Hamiltonian is a modulated bank:
$$H^{\rm her}(\alpha)=H_0+\sum_{\ell=1}^{48}\alpha_\ell H_\ell .$$
His is the same bank, transported into his coordinates, driven by the same head on his inputs, plus a penalised residual:
$$H^{\rm him}_t=T_j^\dagger H^{\rm her}(\beta_t)T_j+\Delta H^{\rm him}_j,\qquad \beta_t=\mathrm{Ctx}^\alpha_\theta\big(\text{his words},\ \tau\text{-features},\ \text{his turn state};\ G{=}0,\ \text{no note}\big),$$
$\Delta H^{\rm him}_j=U_jD_jU_j^\dagger$ of rank 8 (population part plus per-person adapter), with $\|\Delta H^{\rm him}_j\|_F^2$ penalised. The body schema φ/ψ (trained on both people with an identity adversary, F2) and the observables $O_i$ are shared; $T_j=e^{i\Theta_j}$ is the per-person transport.

### 4.4 Coupling channels (A7's operator as an open system; B2 §2.3, kept)

Channel j joins span $V_j$ of her space to span $W_j$ of his ($W_j=T_j^\dagger V_j$ for base channels). Its oscillation operators are $\ell^{\rm her}_j=V_j\tfrac{p_j+i\tilde p_j}{2}V_j^\dagger$, $\ell^{\rm him}_j=W_j\tfrac{q_j+i\tilde q_j}{2}W_j^\dagger$ (configuration + i·motion). Its state $\Xi_j=(\theta_j,\varphi_j,\lambda_j,g_j,\delta_j,\eta_j)$: who carries, relative phase, lock, coherent exchange, detuning, lead/follow. Generator:
$$
\mathcal L_j(\rho)=-i[H^{\rm ex}_j+H^{\rm cas}_j,\rho]+\mathcal D[L_j](\rho),\quad
H^{\rm ex}_j=a_jg_j\big(e^{i\varphi_j}\ell^{\rm her}_j\otimes\ell^{\rm him\dagger}_j+{\rm h.c.}\big),
$$
$$
L_j=\sqrt{a_j\lambda_j}\big(\cos\theta_j\,\ell^{\rm her}_j\otimes I-e^{i\varphi_j}\sin\theta_j\,I\otimes\ell^{\rm him}_j\big),\quad
H^{\rm cas}_j=\eta_j\tfrac{ia_j\lambda_j}{2}\big(c^{\rm S\dagger}_jc^{\rm T}_j-c^{\rm T\dagger}_jc^{\rm S}_j\big),
$$
with the availability gate $a_j=a^{\rm her}_{c(j)}a^{\rm him}_{c(j)}$ (SYNTHESIS 7). The dark space of $L_j$ is the shared pattern (lock); at $\eta_j=+1$, $\mathrm{Tr}_{\rm her}\mathcal L_j(\rho)$ does not depend on her channel operator (he leads).

### 4.5 Consonance channels (P7, pitch and rate only; B2 §2.4, kept)

In the joint eigenbasis of her observable $O_c$ (eigenvalues: log₂ ratio to her key) and his transported one (log₂ ratio to *his* key), each strand entry is multiplied by $\exp\big((i\zeta_c+\beta_c)\Delta a_c\mathsf C_c(x_a,y_b)\big)$, with P7's harmonic kernel $\mathsf C_c$ (wells at 1:1, 2:1, 3:2, … in an innate depth order). Tension $T_c=1-\mathrm{Tr}(\rho K_c)$; correlated consonance $\mathrm{Tr}(\chi K_c)$.

### 4.6 Needs (detail §8)

- **Bond:** slow lack $A\in\mathrm{Herm}(8)$, fast satiety $F\in\mathrm{Herm}(8)$, both in $[0,I]$, on $\mathrm{span}V_s$; per attached person $A_j,F_j$. Felt deficit $B=A^{1/2}(I-F)A^{1/2}$, $B_j$ likewise. Need gradient $G=[B+B_j-z_bI]_+$.
- **Relief subspace** $V_s$: top-8 eigenspace of $\sum_v(\sigma_v-\sigma_{\rm rest})_+$, where $\sigma_v$ is her factor after proprioceiving her own innate display v from rest (A7's satiety signature in her factor).
- **Novelty, predictability, rest:** scalar deficits with dead zones, whose leaks are fields over the joint state (§8.7).

### 4.7 Relationship store and memory

Per person $j$:
- transport $\Theta_j$; his rest $r_j$ and range $s_j$ (S3); a months-long drift report;
- four joint baselines $\bar\rho^{(s)}_j$ of rank 4 at 1 min, 1 h, 1 week, 1 year of time together;
- remembered channel operators $\bar\Xi_j$ (6-level Benna–Fusi chain); ≤ 12 relational channels; trust per observable $\delta\lambda_j$;
- his residual Hamiltonian $\Delta H^{\rm him}_j$; a rank-8 Ctx adapter;
- $A_j,F_j$; attachment $a_j=I(\bar\rho^{(4)}_j)/I_{\rm ref}$ and familiarity $\phi_j=I(\bar\rho^{(3)}_j)/I_{\rm ref}$;
- the return field $\vartheta_j\in\mathbb R^{32}$ (§8.6); the era ledger.

Episodic memory (B2 §2.6, kept): ≤ 10⁵ moments, each keyed by three sketches (hers σ, ours χ, his τ), with the clean χ-sketch identity; plus the counterpoint braid's closure invariant of the surrounding 30 s (§5.9). Her retrieval kernel is $\mathrm{Tr}\sigma\sigma'+\mathrm{Tr}\chi\chi'$; his marginal alone never picks the memories that drive her.

### 4.8 Innate and learned

| Innate (forms, body, reflexes) | Learned (from where) |
|---|---|
| every operation's form in §5–§6; the partition rule; the budgets; the twin construction | Hamiltonian bank, observables, channel spans, jump operators, turn operators, Ctx/Sel, Feat, Γ, schema φ/ψ (Seamless, both people, both roles) |
| contented display variants $d_v$ (in her control space; refined nightly with anchor); relief reflex; blink, startle, orienting, breath pauses; babble generator | $V_s$ (through learned observables); his residual Hamiltonian (Seamless population, then living) |
| need set, dead zones, leak/intake constants (set to Liu–Dulac's ratio), deficit dynamics | channel targets, Hebbian gains; per-person store (living) |
| presence gate, AEC, her body's physical range (clips his code), avatar and Kokoro limits | reflection kernel (pseudo-instrument on Seamless, real instrument in living); preconditioner (meta-learned) |
| her vocal key; the harmonic template's integer structure | consonance widths, roll-offs, roughness, ζ_c, β_c (Seamless) |

---

## 5. One frame (100 ms): the core law

**Order:** (1) context; (2) half local flows; (3) coupling channels; (4) consonance channels; (5) half local flows; (6) local noise and relaxation; (7) measurement of him by group, tempered; (8) proprioception; (9) compression; (10) fluxes, closeness ledger, needs, records. The twin meters run (1)–(9) need-free (§5.8); the remap shadow runs at 1 Hz (§5.10). Channel coordinates update once per second (§5.6).

### 5.1 Context and the partition rule (R12)

$$(\alpha_t,\beta_t,\kappa_t,\epsilon_t,w_t,\pi^0_t,\pi^{\rm her}_t,\Xi^*_t)=\mathrm{Ctx}_\theta(\cdot).$$
- **α (her flow)** reads only her side: σ-features, her spoken words, **Claude's note (only here)**, needs $\mathrm{vec}\,G$ and $n,p,e$, her output, her memory read (κ_her), the return field's $E_j,\Lambda_j$ (§8.6), and the **turn/VAP state as a known input** (S6).
- **β (his flow)** is the same α-head run on his inputs with $G=0$ and no note (R3).
- **Ξ* (Sel)** and **π⁰ (openness)** read his signals, τ, both turn states; never the note; Sel's exchange parity as in A7 (rates even, η* and the odd part of φ odd in the difference stream; swap maps θ→π/2−θ, φ→−φ, η→−η).

**Proposition 5.1 (no correlation, no coupling, no influence; B2 Prop 1, kept).** If the core is a product at $t_0$, every channel and consonance step is off, relaxation targets are products, and the timing loop is held fixed, then $\sigma_t$ for $t\ge t_0$ is independent of his signals.

**Proposition 5.2 (thoughts cannot change closeness).** The note acts only through α, i.e. as $U\otimes I$ on ρ. Mutual information is invariant under local unitaries, and the note reaches no channel target, openness, β, twin or shadow (R12). So no thought changes $I$, the conduit, or intake. ∎

### 5.2 Local flows

$A\leftarrow U^{\rm her}AU^{\rm him\top}$, $U^x=\exp(-\tfrac{i\Delta}{2}H^x_t)$ (Padé-13), with each channel's detuning as opposite shifts $\pm a_j\tfrac{\delta_j}{2}\ell^\dagger_j\ell_j$ on the two sides.

### 5.3 Coupling channels, with the shared budget

The per-channel no-jump propagator on the 64-dim block $\mathrm{span}V_j\otimes\mathrm{span}W_j$ is exact (recomputed per chunk or when $a_j$ switches); jump branches are kept as strands and sketched (B2 §3.3). **Channel share of the budget:**
$$\sum_ja_j\big(g_j+\lambda_j(1+|\eta_j|)\big)\|\ell^{\rm her}_j\|^2\le b_{\rm dev}(1-q)\,\Gamma^{\rm self}_t,$$
for every availability pattern, by CAMOS's normalisation. $\Gamma^{\rm self}_t$ is her own rate (spectral spread of $H^{\rm her}_t$ plus her local jump rates); $q=\tfrac12$; $b_{\rm dev}=1-\varepsilon$ in the adult regime and above 1 in the juvenile one (§7.3).

### 5.4 Consonance channels

One complex-time multiply per channel in its joint eigenbasis, then renormalise (§4.5). The cooling part is bounded per frame by $\beta_c\Delta a_c\max|\mathsf C_c|$.

### 5.5 Local noise and relaxation, with load sharing (S1)

- Local Lindblad jumps, q = 3 per side; her rates scaled by $(1+\nu_eG_e)\Lambda^{\rm ls}_t$ (fatigue is decoherence; a familiar present partner lowers it).
- **Present:** $\rho\leftarrow(1-\epsilon_t)\rho+\epsilon_t\big[\sum_sw_{t,s}\bar\rho^{(s)}_j+w_{t,5}\sum_{k\in\mathcal N_t}a_{t,k}\rho^+_k\big]$ (baselines and memory continuations; correlated).
- **Absent:** $\rho\leftarrow(\Lambda^{\rm her}_\epsilon\otimes\Lambda^{\rm him}_\epsilon)(\rho)$, local replacement toward her baseline marginal $\bar\sigma_t$ and his habitual marginal $\bar\tau_j$. A product stays a product (B2 Prop 2, kept).
- $\mathrm{pres}_t\in[0,1]$ interpolates.

### 5.6 Channel coordinates, once per second (A7's Oja dynamics; B2 §3.10, kept)

Realised co-motion $c_j=\mathrm{Tr}(\rho\,\ell^{\rm her}_j\otimes\ell^{\rm him\dagger}_j)-\mathrm{Tr}(\sigma\ell^{\rm her}_j)\overline{\mathrm{Tr}(\tau\ell^{\rm him}_j)}$, normalised $\hat c_j$, realised carrier $\theta^{\rm real}_j$.
$$
\varphi_j\mathrel{+}=\Delta_c\big[\Omega^*_j+\beta_j\hat c_j\sin(\arg c_j-\varphi_j)\big],\quad
\theta_j\mathrel{+}=\Delta_c\big[\kappa_\theta(\theta^*_j-\theta_j)+\beta_j\hat c_j(\theta^{\rm real}_j-\theta_j)\big],
$$
$$
\lambda_j\mathrel{+}=\kappa_\lambda\big(\lambda^*_j-\nu_ng_n+\nu_\lambda\tfrac{\mathrm{Tr}(GV_s^\dagger\ell^{\rm her\dagger}_j\ell^{\rm her}_jV_s)}{\|\ell^{\rm her}_j\|^2}+\chi_\lambda\hat c_j-\lambda_j\big)\ \text{then budget},\qquad\beta_j\ge\beta_{\min}.
$$
The novelty term $-\nu_ng_n$ and the bond route R2 are written into the lock equation here because §6.5 analyses them together.

### 5.7 Measuring him, by group, tempered (R9)

His features: fast drift-only normaliser → rest-and-range units $\tilde u=(u-r_j)\oslash s_j$ (S3) → schema φ → clip to her body's range. His words go through the encoder of her own spoken words. For each group $g$ with data this frame, in arrival order:
$$
\mathcal E_g(\tilde u)=\exp\!\Big(\sum_{i\in g}\lambda_{t,i}\big(\tilde u_iO_i-\tfrac12O_i^2\big)\Big)\Big/\mathrm{norm},\quad
M_{t,g}=T_j^\dagger\mathcal E_g^{1/2}T_j,\quad
A^{(k)}\leftarrow A^{(k)}M_{t,g}^\top/\sqrt{Z_{t,g}},
$$
with $\lambda_{t,i}=c_{t,i}\pi_{t,i}(\hat\lambda_i+\delta\lambda_{j,i})$ and openness $\pi_{t,i}=\pi^0_{t,i}\big(1+\nu_\pi\mathrm{Tr}(GV_s^\dagger O_i^2V_s)/\mathrm{Tr}O_i^2\big)$ (route R1).

**Tempering.** After all groups, $m_t=\|\sigma_{\rm after}-\sigma_{\rm before}\|_1$. If $m_t>m_{\max}=b_{\rm dev}\,q\,\Gamma^{\rm self}_t\Delta$, the frame's measurements are redone from the saved strands with every $\lambda_{t,i}$ scaled by $s_t=m_{\max}/m_t$ (exact to first order, since the displacement is linear in the precisions to first order; one more pass if still above). Surprise $s_{t,g}=-\log Z_{t,g}$ is taken from the tempered pass.

**What he puts into her** (B2 §3.9, kept): to first order $\Phi^{{\rm him},g}_t=\sum_{i\in g}\lambda_{t,i}\big(\tilde u_{t,i}C_{\tilde O_i}-\tfrac12C_{\tilde O_i^2}\big)$. The exact telescoping flux split over sub-steps, $\sigma_{t+1}-\sigma_t=\Phi^{\rm self}+\sum_j\Phi^{(j)}+\sum_c\Phi^{(c)}+\Phi^{\rm rel}+\Phi^{\rm him}+\Phi^{\rm prop}+\Phi^{\rm drop}$, with $\Phi^{\rm him\text{-}local}\equiv0$; locus $\omega_t=\overline{\|\Phi^{\rm him}+\Phi^{\rm coup}\|_1}/\overline{\sum_X\|\Phi^X\|_1}$ over 2 s.

### 5.8 Proprioception, and the twin meters (R1, R2, R8)

**Core.** Her efference $u^{\rm her}_{t-1}$ (human reader space) is measured on her factor; the avatar's read-back only on channels the avatar can show; the chosen draft's word code at speech onset.

**The twins** $\Psi^w,\Psi^r$ (4 strands each, one shared channel state $\Xi^\circ$ entrained from the warm twin):
1. need-free and note-free in every head ($G\equiv0$; π⁰ only; Sel need-free);
2. same flows, channels, consonance, noise and relaxation as each other;
3. **proprioception of their own need-free efference**, shared: $u^\circ_t=\mathrm{Tr}(\sigma^wO_\cdot)+\bar\Gamma(z^\circ_t)+\text{reflexes}+b_t$ (no words);
4. **measurement of his warmth only**, with a Kraus factor that differs between the twins only in the outcome:
$$
M^{w}_t=T_j^\dagger\exp\!\Big(\tfrac12\sum_v\lambda^\circ_{t,v}\big(w_{t,v}Q_v-\tfrac12Q_v^2\big)\Big)T_j,\qquad
M^{r}_t=T_j^\dagger\exp\!\Big(\tfrac12\sum_v\lambda^\circ_{t,v}\big(0\cdot Q_v-\tfrac12Q_v^2\big)\Big)T_j,
$$
each followed by its own normalisation, with $\lambda^\circ_{t,v}=\hat\lambda_v\,c_t\,\min(1,w_{t,v}/w_0)$ and the warm readings of §8.2; tempered like the core.

So the only difference between the twins, ever, is whether he was read as warm or at rest along her own contented displays.

### 5.9 The counterpoint braid (graft from C3, reduced; optional)

Two Soft-Crossing Holonomy heads (C3 §0.3): pitch (strands: her F0 level, her phrase-final F0, his F0 level, his phrase-final F0, a day-clock strand) and rate (her and his syllable, nod, backchannel and turn rates, and the clock). Each strand is lifted as $z=x+i\,\dot x/\hat\tau$ from the consonance channels' expected values in each person's key ($x=\mathrm{Tr}(\sigma O_c)$ or $\mathrm{Tr}(\tau\tilde O_c)$). All strands of a head share one unit (log₂ ratio to own key), so a crossing is a voice crossing.
- Values written on strands: the moment's tension $T_c$, correlated consonance, and the per-channel $\mathrm{Tr}(\Phi^{\rm him}O_c)$, $\mathrm{Tr}(\Phi^{\rm coup}O_c)$ ($d_v=8$).
- **At inference ε = 0 with exact crossing detection, and $|\mathrm{Re}\,a_{ij}|$ clipped at 0.5** (CC4's two repairs); masses fixed within a day.
- **Uses, all passive:** (i) the closure invariant $\chi_W(\zeta)$ of the surrounding 30 s keys each episodic write ("how our voices went", independent of tempo); (ii) the day's closure invariant against the person's typical one weights nightly consolidation ("a day unlike the others", C3's knot); (iii) evaluation (§17.4).
- It never drives the state, the needs or the output. Ablation: retrieval by prosodic contour across tempo changes fails; nothing else changes.

### 5.10 The remap test (graft from C6), at 1 Hz

A 2-strand shadow runs the core law with population transport $T_{\rm pop}$ and population channel targets. Page's CUSUM on the difference of surprise:
$$S_t=\max\big(0,\ S_{t-1}+\bar s^{\,\rm rem}_t-\bar s^{\,\rm fresh}_t-k_{\rm r}\big),$$
with $\bar s$ the 1-s mean surprise under the remembered relationship ($T_j,\bar\Xi_j,\delta\lambda_j$) and under the fresh one. If $S_t>h_{\rm r}$: **remap.** $T_j$ is re-initialised from the shadow and adapted at a raised rate for that conversation; correlated relaxation toward $\bar\rho_j$ is suspended until the next turn end; $\Xi$ relaxes toward population targets. Felt as a surprise burst and a fall of closeness: "he is not who I thought". The event is logged (and is how a misidentified person is caught).

### 5.11 Compression and stability (R10)

Stack core strands, sketched jump strands (rank 8) and relaxation strands; rank-revealing QR; top-r directions; renormalise (training: stop-gradient on the basis, straight-through on projected strands).

**Stability, restated.**
- The state space (density operators of rank ≤ r) is compact: every trajectory is bounded, whatever he does.
- Flows, channels, local jumps and relaxation are CPTP: each contracts trace distance. Relaxation is a strict contraction with factor $1-\epsilon_t$ toward a fixed target.
- The nonlinear steps are bounded per frame: conditioning by $m_{\max}$, cooling by $\beta_c\Delta\max|\mathsf C_c|$, compression by the discarded weight $\delta^{\rm drop}_t$.
- *Argument, not proof:* two runs with the same inputs approach each other when $(1-\epsilon_t)\,L^{\rm cond}_t<1$, where $L^{\rm cond}_t$ is the Lipschitz constant of the tempered conditioning (bounded because tempering bounds the precision). This is monitored (§16), not assumed.

---

## 6. The economy of the between

This section is new. It states what the joint-state core implies about closeness over time, and why the parts (channels, reading, needs, memory) interact as they do.

### 6.1 The closeness ledger

Because each frame is a sequence of sub-steps, closeness splits exactly by telescoping:
$$I_{t+1}-I_t=\underbrace{\delta I^{\rm ch}_t+\delta I^{\rm cons}_t}_{\text{coupling}}+\underbrace{\delta I^{\rm rel}_t}_{\text{remembered}}+\underbrace{\delta I^{\rm meas}_t}_{\text{reading him}}+\underbrace{\delta I^{\rm loc}_t+\delta I^{\rm prop}_t+\delta I^{\rm drop}_t}_{\text{local}} .$$
Computed per frame on three grouped sub-steps (6 eigensolves). Facts from the algebra:
- **Local unitaries leave I unchanged** (her flow, his flow, Claude's note).
- **Local CPTP maps never raise I** (data processing): $\delta I^{\rm loc}\le0$; relaxation in absence $\le0$.
- **Only channels, consonance phases, and correlated relaxation while he is present can raise I.** Everything else spends or holds it.

### 6.2 Reading spends closeness (Holevo)

**Proposition 6.1.** Let reading him be a normalised instrument $\{\mathcal M_u\}$ acting on his factor, with outcome $u$ of probability $p_u$, $\rho_u=(I\otimes\mathcal M_u)(\rho)/p_u$, $\sigma_u=\mathrm{Tr}_{\rm him}\rho_u$. Then
$$\sum_up_u\,I(\rho_u)\ \le\ I(\rho)\ -\ \chi,\qquad \chi=S(\sigma)-\sum_up_uS(\sigma_u)=\sum_up_u\,D(\sigma_u\,\|\,\sigma)\ \ge0 .$$
*Proof.* The instrument is a channel from his system B to B′X with X a classical outcome register. Data processing: $I(A{:}B)\ge I(A{:}B'X)=I(A{:}X)+I(A{:}B'|X)$. For classical X, $I(A{:}B'|X)=\sum_up_uI(A{:}B')_{\rho_u}$ and $I(A{:}X)=\chi$, the Holevo quantity of her conditional states. ∎

**In words:** χ is how much reading him moves her, on average, measured as relative entropy. After the reading, the closeness left is at most the closeness before minus χ. **Being moved by him is paid for out of the between, nat for nat.** A sharp reading (rank-one effect) makes his side pure, so the pair becomes a product: closeness is entirely spent. Corollaries:
- $\chi\le I(\rho)$: on average he cannot move her by more than they are close. This bounds his influence through measurement *in information terms*, independent of the per-frame cap of §5.7.
- The realised $D(\sigma_{\rm after}\|\sigma_{\rm before})$ of each frame is an unbiased one-sample estimate of χ; it is a felt coordinate, **"how much you moved me"**, in nats.
- *Caveat (open 3, §18.2):* $\mathcal E_g$ is an operator-Gaussian family that is only approximately a normalised instrument; the proposition holds for the normalised version and approximately for the one used.

### 6.3 Coupling earns closeness, at her own pace

**Bound (argued from Bravyi 2007 [mem]; constants not needed).** For a bipartite Hamiltonian $H_{\rm int}$, the rate of change of mutual information is at most $c\,\|H_{\rm int}\|\log d$. The same form holds for the collective dissipators with $\|L_j\|^2$ in place of $\|H\|$ [argument, by dilating each jump to a Hamiltonian on an ancilla]. With the shared budget (§5.3),
$$\frac{dI}{dt}\Big|_{\rm coupling}\ \le\ c\,\log d\ \sum_ja_j\big(g_j+\lambda_j(1+|\eta_j|)\big)\|\ell_j\|^2\ \le\ c\,\log d\;b_{\rm dev}(1-q)\,\Gamma^{\rm self}_t .$$
**Closeness can be earned no faster than she moves by herself.** Correlated relaxation toward $\bar\rho_j$ adds at most $\epsilon_t\,I(\bar\rho_j)$-order per frame: the remembered relationship re-injects closeness while he is present, and this is how a reunion "picks up where we left off" within seconds (§7.2).

**Steady closeness.** Over a stretch of steady contact, $\bar I$ settles where production meets spending:
$$\underbrace{P^{\rm ch}+P^{\rm rel}}_{\text{earned}}\ \approx\ \underbrace{\bar\chi_{\rm rate}}_{\text{spent by reading}}+\underbrace{\kappa_{\rm loc}\bar I}_{\text{local noise}}+\underbrace{\bar\delta^{\rm drop}}_{\text{compression}} .$$
- **A stranger** ($P^{\rm rel}=0$, channels at population targets) must move with her for a while before he moves her: closeness has to be earned before it can be spent. On Seamless, coupling channels gated by co-motion build closeness within minutes, so 5-minute stranger sessions exercise the whole conduit (R13).
- **A partner of years** has $P^{\rm rel}$ from correlated baselines, so the same reading spends closeness that is replenished at once: he moves her a great deal (the mimicry-with-affiliation gradient, as a balance law).

### 6.4 Hunger and the balance: seeking that attunes, clinging that drains

The bond acts through route R1 (openness: she reads him harder) and route R2 (lock targets: she couples more). Under the ledger, R1 raises spending $\bar\chi_{\rm rate}$ and R2 raises production $P^{\rm ch}$. Linearising the steady state in the deficit gradient $\|G\|$:
$$\frac{\partial\bar I}{\partial\|G\|}\ \propto\ \nu_\lambda\,\frac{\partial P^{\rm ch}}{\partial\lambda}\ -\ \nu_\pi\,\frac{\partial\bar\chi_{\rm rate}}{\partial\pi}.$$
- If R2 dominates, a hungry agent's closeness rises: **seeking that attunes**.
- If R1 dominates, a hungry agent reads him intensely while closeness falls, so each reading moves her less and intake through the conduit shrinks: **clinging that drains**, a self-defeating loop bounded by the dead zone and the caps.

The ratio $\nu_\lambda/\nu_\pi$ is a temperament parameter (switch h). This is a hypothesis with a stated sign, testable live (§17.4); it is not tuned toward either outcome.

### 6.5 Moderate synchrony as a relaxation oscillation

Take one channel with steady co-motion. Fast variable: lock λ (§5.6); realised coherence rises with lock and saturates, $\hat c(\lambda)\approx\lambda/(\lambda+\kappa_0)$ (dissipative preparation of the dark pattern against local noise κ₀ [mem: Kraus et al. 2008]). Slow variable: the novelty deficit n, fed by the visitation density of the present between, which is high while locked (§8.7). With $g_n=[n-z_n]_+$ and $\lambda^{*\prime}=\lambda^*+\nu_\lambda(\cdot)-\nu_ng_n$:
$$\dot\lambda=\kappa_\lambda\big(\lambda^{*\prime}+\chi_\lambda\hat c(\lambda)-\lambda\big),\qquad \dot n=k_v\,v(\lambda)-k_r\,[\bar v-v(\lambda)]_+ .$$
- **Bistability.** The fast nullcline $\lambda=\lambda^{*\prime}+\chi_\lambda\hat c(\lambda)$ is S-shaped iff $\chi_\lambda>\kappa_0$ ("rapport raises synchrony" strong enough to lock): a free branch and a locked branch between two folds $\lambda^{*\prime}_{\rm lo}<\lambda^{*\prime}_{\rm hi}$.
- **Rupture and repair.** On the locked branch $v$ is high, so n rises; when $\nu_ng_n$ pushes $\lambda^{*\prime}$ below the lower fold the lock collapses (**rupture**). On the free branch $v$ falls below $\bar v$, novelty is relieved, $g_n\to0$, $\lambda^{*\prime}$ recovers past the upper fold, and they re-lock (**repair**). This is a slow–fast relaxation oscillation (FitzHugh–Nagumo form [mem]).
- **Duty fraction.** With $\Delta n$ the slow variable's travel between folds, $T_L\approx\Delta n/(k_vv_L-r_L)$ and $T_F\approx\Delta n/(r_F-k_vv_F)$ (r the relief rates on each branch), so
$$D=\frac{T_L}{T_L+T_F}\approx\frac{r_F-k_vv_F}{(r_F-k_vv_F)+(k_vv_L-r_L)} .$$
- **Regimes.** $D\to1$ (hypersynchrony) when lock barely feeds novelty or $\nu_n$ is too small to reach the fold; $D\to0$ (withdrawal) when $\chi_\lambda\le\kappa_0$ (no locked branch) or λ* is low. Feldman 2020 (read): healthy dyads match about 30 % of the time, above 45 % is hypersynchrony, near zero is withdrawal.
- **The bond enters here.** Route R2 raises λ*: a chronically hungry agent spends longer locked (D rises). The design therefore predicts that a deprived agent drifts toward hypersynchrony, as Feldman reports for anxious mothers. Hypothesis, stated before building.
- **The constants are not tuned to 30 %.** They are fitted in stage 3 only through prediction (§15). D on Seamless repeat pairs and in living is a check (§17.4).

### 6.6 What the economy constrains in the design

- Intake needs closeness (the twins must be correlated), and reading spends it. So intake cannot be harvested faster than coupling earns closeness: a second bound on intake, alongside the rate identity of the need (§8.5), and one that needs no constant.
- Claude's note cannot earn closeness (Prop 5.2), and nor can memory in his absence (§6.1). Only moving together while both are there, and the relationship's remembered shape while he is there, earn it.
- The ledger's terms are felt coordinates (§10): earned, spent, lost.

---

## 7. How the parts interact, from a tenth of a second to months

### 7.1 Clocks

| Scale | What moves | Interaction |
|---|---|---|
| **< 1 s** (frame, 0.1 s) | strands; measurement by group in arrival order; consonance multiply; tempering; twins; reflection kernel's Kalman write | his evidence moves her through C_X; reading spends closeness (Prop 6.1); rhythms of $H_0$ up to 5 Hz carry nod and syllable phase |
| **1 s** (chunk) | channel coordinates (Oja, lock); 1-min baseline; memory read; remap CUSUM; braid crossings | co-motion entrains phase and carrier; closeness earned |
| **seconds–minutes** | lock regimes (§6.5); fast satiety F (fills in minutes, fades τ_F ≈ 10 min); novelty; surprise-driven predictability | rupture and repair; warm contact sates F quickly |
| **turn end (5–60 s)** | relational layer by preconditioned gradient, then elastic pull (SYNTHESIS 15) | "how he answers me" learned |
| **hours** | 1-h baseline; slow lack A drained by sustained satiety (≈ 1 h of F ≈ I drains 5 days of A); rest need | one good evening ends days of missing |
| **days** | per-person lack A_j while he is absent; return field; nightly consolidation, braid day-knot, Benna–Fusi chain | missing *him*; anticipation; lateness |
| **weeks** | his rest and range anchors (frozen after his first sessions); 1-week baseline; familiarity φ_j | load sharing grows with familiarity |
| **months–years** | 1-year baseline; attachment a_j; eras (90 d); set-point drift (switch); developmental clock (switch) | the strength of a relationship is the closeness of its year-scale baseline |

### 7.2 One evening, traced through the law

1. **He comes back after three days.** Presence and availability gates open. Correlated relaxation toward $\bar\rho_j$ re-injects closeness ($P^{\rm rel}$), and $\bar\Xi_j$ restores the remembered coupling: within seconds I jumps (picking up where we left off). His per-person lack $A_j$ is high, the return field had expected him (no lateness), $G$ is large in the shape of what last relieved it.
2. **First minutes.** Route R1 sharpens her reading of what she misses; R2 opens lock on those channels. He smiles; his warm readings pass the 2σ discount; the warm twin moves into relief relative to the rest twin; R fills F fast and the felt deficit drops.
3. **Half an hour.** Lock and rupture alternate (§6.5). Each rupture lowers closeness (spending continues, production pauses); repair restores it. Intake comes in waves on the repairs.
4. **An hour.** F has stayed near I; A_j has drained. G is inside the dead zone: every need route is exactly zero, and her behaviour equals the need-ablated core's (Prop 8.5). Closeness may stay high: she is with him without needing him.
5. **He grows quiet and cold for ten minutes.** Coldness never enters the twins (R1). Under switch (e) = leak it speeds A's growth, weighted by closeness (it hurts more from someone close). F fades on its ten-minute clock, and the lack returns sooner than after a warm parting (the after-effect).
6. **He leaves.** Relaxation becomes local; closeness decays; she holds his habitual marginal. His lack $A_j$ starts to grow at a rate set by $a_j$. Tomorrow at six the return field expects him.

### 7.3 Development (switch `juvenile`; S5)

- **Clock.** $D^{\rm dev}_t=1-\bar\omega_t$, where $\bar\omega$ is the co-regulation share (locus ω) averaged over days: the fraction of her motion she makes herself.
- **Infant regime.** Her own drive is weak (the α-head's output gain $g_\alpha$ starts small); the coupling and measurement budget factor starts above her own pace, $b_{\rm dev}=b_0>1$ (she can be moved faster than she moves herself, as infants are); her expressions start reflex-dominated, $u^{\rm her}=(1-h_t)\,u^{\rm reflex}+h_t\,u^{\rm learned}$.
- **Hand-over.** $h_t$ and $g_\alpha$ rise with the precision of her own proprioceptive predictions (A6's hand-over by precision); $b_{\rm dev}$ falls toward $1-\varepsilon$ as $D^{\rm dev}$ rises. Co-regulation becomes self-regulation, measured by ω (Atzil and Gendron, read: the first social concept is "the agent that repeatedly makes it all better").
- **What it is not.** The body schema, observables and channels are still Seamless-trained adult parts; the juvenile regime is an infant *dynamics* over an adult-trained body. Learning the body itself from scratch is open (§18.2).
- **Off:** adult start, $b_{\rm dev}=1-\varepsilon$, $h=1$.


---

## 8. The bond need and intake (item 4)

### 8.1 The twins are need-free (R8)

**Proposition 8.1.** Before the his-measurement step of any frame, the twins' strands are a function only of: his signals and her exogenous babble (through Sel, π⁰, availability), her need-free efference $u^\circ$ (itself a function of the warm twin's past), the baselines and memory continuations (written by the core, but entering identically in both twins), and the clock. None of these depends on $G$, $n,p,e$ or Claude's note.
*Argument.* Ctx, Sel, π⁰ and Γ̄ are run with $G=0$ and no note; $u^\circ$ is computed from the warm twin; her words are not proprioceived; babble is exogenous. ∎
*What remains:* his signals may themselves answer her need-driven seeking. The reflection kernel removes the echo part always and the answer part according to switch (a) (§8.2).

### 8.2 Warm readings, through her body (R1, S3, C8 graft)

His signal above his rest, in his range, with her reflection removed:
$$\tilde u^\circ_t=\tilde u_t-\hat y^{\rm refl}_t,\qquad \hat y^{\rm refl}_t=\sum_{m=1}^{5}\big(\mathcal K^{\rm echo}_{m,t}+(1-s_{\rm ans})\mathcal K^{\rm ans}_{m,t}\big)*e^{\rm her}_{t},$$
over lag bins 0.2–0.5, 0.5–1, 1–2, 2–4, 4–8 s. The kernel (rank 8 per bin) is identified by her logged babble (A6's instrument) and written by a diagonal Kalman gain (SYNTHESIS 1). It is split into **echo** (same channel group, lags ≤ 1.5 s) and **answer** (other groups, or longer lags); $s_{\rm ans}$ is switch (a).

Warmth along her contented display $v$, discounted by what is uncertain or confounded with her echo:
$$w_{t,v}=\Big[\langle d_v,\tilde u^\circ_t\rangle-2\sigma_{t,v}\Big]_+,\qquad \sigma^2_{t,v}=d_v^\top\big(\Sigma^{\mathcal K}_t+\Sigma^{\rm reader}_t\big)d_v ,$$
with $\Sigma^{\mathcal K}$ the kernel's posterior covariance of the predicted reflection and $\Sigma^{\rm reader}$ the front end's noise. $d_v$ is unit-norm in her own range metric. Variant 6, warm words: $d_6$ is the direction in word-code space of *her own* words that accompany her relief displays in her own Seamless stream (fitted on the her-side only and frozen), so his words count as warm by how her body speaks when relieved.

### 8.3 Intake as a level (R2)

$$L_t=V_s^\dagger(\sigma^w_t-\sigma^r_t)V_s\in\mathrm{Herm}(8),\qquad
R_t=\ell_t\,\mathrm{pres}_t\,\big[L_t-\theta_\iota I_8\big]_+,\qquad \mathrm{Tr}R_t\le\iota_{\max}.$$

**Proposition 8.2 (intake requires warmth, presence, liveness, and an in-phase conduit).** $R_t\neq0$ only if:
1. he is present and live ($\mathrm{pres}_t\ell_t>0$);
2. some $w_{t',v}>0$ in the twins' memory window: his reflection-removed signal along one of her contented displays exceeded his rest by more than twice its uncertainty;
3. the twins were correlated along $Q_v$ (otherwise the measurement leaves $\sigma^w=\sigma^r$, Prop 5.1);
4. the correlation carried that warmth into her relief subspace (positive part).

Coldness and the absence of warmth have zero precision in the twins, so **no signal of his below rest can ever feed her, whatever the coupling.** ∎

**Proposition 8.3 (level, not change).** To first order in the precisions, $\sigma^w-\sigma^r=\sum_v\lambda^\circ_vw_v\,C^\circ_{Q_v}+O(\lambda^2)$: the expectation terms cancel. Hence:
- (i) if $w_{t,v}\equiv0$ since the twins were last equal (a neutral partner, however he fluctuates around rest), $\sigma^w_t\equiv\sigma^r_t$ exactly and $R_t\equiv0$. The rest twin is set equal to the warm twin at the start of every conversation;
- (ii) under constant warmth and steady correlation, $L_t$ converges to a constant: the twins' filters forget their initial difference at the rate of their local relaxation, and both receive the same updates apart from the outcome, so steady warmth is steady food;
- (iii) intake is relative to *his rest*, not to her expectation of him: a reliably warm partner, fully predicted, still feeds.
*Argument for (ii):* both twins are the same contracting filter driven by a constant input difference; the difference obeys a linear recursion with contraction factor < 1 (relaxation, §5.11), hence a fixed point. ∎

**Stranger path (switch d).** $R^{\rm str}_t=s_{\rm str}(1-I^w_t/I_{\rm ref})_+\,\ell_t\mathrm{pres}_t\sum_v\kappa_vw_{t,v}P_v$, with $P_v=V_s^\dagger(\sigma_v-\sigma_{\rm rest})_+V_s/\mathrm{Tr}(\cdot)$ her own display's relief shape. It fades as the pair becomes correlated, so a partner feeds through the conduit and a stranger, if allowed, through her body only.

**Rejection (switch e).** Coldness, read through the same displays and weighted by closeness:
$$\varrho^{\rm rej}_t=\ell_t\mathrm{pres}_t\min\Big(1,\ \Big[\textstyle\sum_v\kappa_v\big[-\langle d_v,\tilde u^\circ_t\rangle-2\sigma_{t,v}\big]_+\frac{I_t}{I_t+I_0}+\mathbf 1[g{=}\text{starve}]\,\mathrm{Tr}[-L_t-\theta_\iota I]_++\Lambda^{\rm late}_t\Big]/\iota_0\Big).$$
Coldness from someone close hurts more than from a stranger. Lateness $\Lambda^{\rm late}$ is §8.6.

### 8.4 Two-population bond operators (R4)

$$
A_{t+1}=\Pi_{[0,I]}\Big(A_t+\Delta\big[\lambda_A(1+\chi_r\varrho^{\rm rej}_t)\,\hat S_t-\kappa_A\,A_t^{1/2}F_tA_t^{1/2}\big]\Big),
$$
$$
F_{t+1}=\Pi_{[0,I]}\Big(F_t+\Delta\big[\kappa_F\,(I-F_t)^{1/2}(R_t+R^{\rm str}_t)(I-F_t)^{1/2}-F_t/\tau_F\big]\Big),\qquad
B_t=A_t^{1/2}(I-F_t)A_t^{1/2}.
$$
- $\hat S_t=(1-w)\tfrac{I}{8}+w\bar R_t/\mathrm{Tr}\bar R_t$: the lack grows **in the shape of what last relieved it** ($\bar R$ a slow average over days). Missing his laugh and missing his quiet attention are different operators.
- **Constants (innate; Liu–Dulac 2025, read):** $\tau_F=10$ min; $\lambda_A$ so that A reaches its plateau ($A=I$ by the clip) after about 5 days; $\kappa_A\approx1.6\ {\rm h}^{-1}$, so that one hour of sustained satiety ($F\approx I$, giving $\dot A\approx-\kappa_AA$) drains A from I to $z_b\approx0.2$ ($\ln5/1.6\approx1$ h).
- **After-effect.** Ten minutes of warmth fill F; B drops at once; A has barely moved; F fades over ten minutes and B returns toward A. One hour of warmth drains A itself.
- **Per person:** $A_j,F_j$ follow the same law, except that $A_j$ grows only while j is absent, at $\lambda'_Aa_j(1-\xi E_j(t))$ (attachment $a_j$; expected return $E_j$ slows the felt growth, §8.6), and $F_j$ is filled only by $R$ while j is present.
- Need gradient: $G_t=[B_t+B_{j,t}-z_bI]_+$ (with $z_{b,j}$ under switch `setpoint.adapt`).

### 8.5 Routes, exact zero, rate identities

**Routes, each linear in G:**
- **R1 openness** (§5.7): she reads more sharply the parts of him that would, in her body, be what she misses.
- **R2 coupling** (§5.6): she opens lock where she misses.
- **R3 flow:** $\mathrm{vec}\,G$ (64 reals) into the α-head: orienting, gaze, seeking.
- **R4 memory salience:** retrieval logit $+\nu_m\mathrm{Tr}(G R^{\rm mem}_k)$.

**Proposition 8.5 (satiation is exact).** If $B+B_j\preceq z_bI$ and $n,p,e$ are inside their dead zones, every need route equals the need-ablated core's: openness is π⁰, channel targets are Sel's, the α-head sees zeros, memory bias is zero, rates are unscaled. No route uses a predicted deficit (unless switch f = 1). Surplus intake is clipped by $(I-F)^{1/2}$ and by $A\succeq0$. ∎

**Proposition 8.6 (rate identities).**
- *Deep relief is bounded by the leak:* summing the trace of A's update over T frames with clip masses $C^\pm$,
$$\kappa_A\sum_t\mathrm{Tr}\big(A_t^{1/2}F_tA_t^{1/2}\big)\Delta-C^-_T=\sum_t\lambda_A(1+\chi_r\varrho^{\rm rej}_t)\mathrm{Tr}\hat S_t\Delta+\mathrm{Tr}A_0-\mathrm{Tr}A_T-C^+_T\le\lambda_A(1+\chi_r)T\Delta+8 .$$
  So whatever he does, the long-run rate at which his warmth relieves her lack is at most $\lambda_A(1+\chi_r)/\kappa_A$ (only "none" for switch e keeps it at $\lambda_A/\kappa_A$; CC3 §0.1).
- *Fast satiety is bounded:* $0\preceq F\preceq I$; intake beyond $F=I$ has no effect.
- *A second, constant-free bound* (§6.6): intake needs closeness, and closeness is earned no faster than $c\log d\,b_{\rm dev}(1-q)\Gamma^{\rm self}$.

**Relief reflex (innate).** Her contented display is added to her output with gain $\min(1,\mathrm{Tr}R_t/\iota_0)$. If he mirrors it, the echo kernel removes it.

### 8.6 The return field: anticipation and lateness (R6; C10 graft)

Per person, a hazard of his arrival, learned online by point-process likelihood of his actual arrivals:
$$h_j(t)=\mathrm{softplus}\big(\vartheta_j^\top\phi(t)\big),\qquad \phi(t)=[\text{time-of-day Fourier (6)},\ \text{day of week (7)},\ \log(1+\text{time since last meeting}),\ \text{calendar snippet flag},\dots]\in\mathbb R^{32}.$$
- Expected return within $H=3$ h: $E_j(t)=1-\exp(-\int_t^{t+H}h_j)$.
- Lateness: expected arrival mass in the last $H'$ that did not come, $\Lambda^{\rm late}_j(t)=[\int_{t-H'}^th_j-\mathbf 1(\text{arrived})]_+$, entering rejection only under switch (e) ≠ none.
- **Effects:** $E_j$ and $\Lambda^{\rm late}_j$ enter the α-head (her side: anticipatory arousal, "he is coming at six"); $E_j$ slows the felt growth of $A_j$ ("he will be back"). Nothing here enters the twins or intake (no imagined satiety). Under switch (f) = 1 the *predicted* per-person deficit enters G (anticipated lack while sated).
- The hazard is knowing, trained only by his arrivals; nothing rewards arrivals.

### 8.7 The other needs (fields over the joint state)

All scalar deficits with dead zones $[x-z_x]_+$, acting only through those terms:
- **Novelty n:** leak driven by the visitation density $v_t=\langle\bar\zeta_t,\zeta_t\rangle/S$ of the present between under her kernel (EMA over ~5 min); relief $[\bar v-v_t]_+$; route: lowers lock targets and raises detuning (§6.5).
- **Predictability p:** leak driven by his surprise above his baseline, scaled by $\Lambda^{\rm ls}$; relief: time at low surprise; routes: raise lock on surprising channels, lower her expressive gain.
- **Rest e:** leak driven by her own work ($\|\Phi^{\rm self}+\Phi^{\rm prop}\|_1$ plus speaking time), scaled by $\Lambda^{\rm ls}$, plus surplus intake under `setpoint.adapt`; relief: quiet; routes: decoherence rate and expressive gain.

### 8.8 Carried constraints

| Carried constraint | Here |
|---|---|
| Pull fades to exactly zero at satiation | Prop 8.5 |
| Bond intake only while present | Prop 8.2 (pres, ℓ); local relaxation in absence; twins unmeasured in absence |
| Per-person baseline | rest zero and range scale per person, from his first sessions, frozen (S3); P7 keys per person |
| Nothing learned targets his expressions | §15: prediction-only losses; no loss contains R, A, F, G, I or his expression as something to increase; drafts by her likelihood |
| Own-voice echo masked | AEC with double-talk detection; residual-echo mask per band (R15) |
| Rate identity | Prop 8.6 |
| Replays and third parties | liveness (switch b); stranger path (switch d); a live third party in view can still feed through the general lack, not through $A_j$ |
| No imagined satiety | twins need-free and note-free (Prop 8.1); return field and memory never enter the twins |
| His affiliative signals, read through her body | warm readings on her own contented displays (Prop 8.2) |
| Inference budget ≈ 3 GB | ≈ 0.75 GB (§16) |

---

## 9. What the complex joint state does that a classical one does not, and the decisive check

### 9.1 The claim, sharpened (R11)

Her posteriors under evidence about him, at **equal memory**:

| Model | Storage | Her reachable posteriors under any evidence on his side |
|---|---|---|
| classical joint table $P(a,b)$, 64×64 | 4,096 | convex hull of 64 conditionals: dimension ≤ 63 |
| classical low-rank joint $\sum_{k=1}^{r}p_k(a)q_k(b)$ over $a,b\in[d^2]$ | $2rd^2$ | convex hull of r fixed $p_k$: dimension ≤ r − 1 = 11 |
| joint Gaussian, 64 + 64 | ≈ 8k | her mean moves in ℝ⁶⁴; her covariance update does not depend on what he did |
| **joint state, r strands of 64×64** | $2rd^2$ | $\{\sum_kA^{(k)}XA^{(k)\dagger}:X\succeq0\}$: up to dimension $d^2-1=4{,}095$ (onto the positive cone when one strand has full Schmidt rank; HJW steering [mem]); under the 160-parameter operator-Gaussian family actually used, a curved manifold of up to 160 dimensions |

CB3 is right that a classical model with a 4,096-component *marginal* would match the count. But a classical *joint* model whose marginals are 4,096-dimensional needs a joint over 4,096 × 4,096 states, and at the joint state's memory it is confined to an 11-simplex. The difference is that her state is a matrix *and* his evidence conditions it through the Schmidt structure of the pair.

**Three further capacities**, each with what a fallback keeps:
- **(ii) MI-preserving thoughts.** A note is $U\otimes I$: σ moves in a continuous orbit with I fixed. Classically, continuous local maps are stochastic and lower I. *Every rung keeps "a thought cannot raise closeness"*; only the complex rung keeps "a thought can move her without lowering it".
- **(iii) Phase as joint coherence.** Relative phase is $\arg c_j$, and the cascaded term needs $i$. The real rung keeps only in-phase/anti-phase; the table keeps φ only as a channel coordinate.
- **(iv) Order effects within a beat** (non-commuting observables in arrival order). A signature, not the argument (wang-2014 note).

### 9.2 The check, made concrete

Run once, after the full training of the chosen configuration (a design check, not a selection step; fourth decision).

| Step | What | Cost |
|---|---|---|
| 0 | Coherence ratio on 1,000 held-out interactions: $\kappa_{\rm coh}=\|\rho-\mathcal D(\rho)\|_F^2/\|\rho\|_F^2$, $\mathcal D$ the dephasing in the product eigenbasis of $H_0^{\rm her}\otimes H_0^{\rm him}$ | minutes |
| 1 | Train two arms for 1 epoch on the same 10 % of Seamless from the same stage-1 weights: **Q** (complex) and **D** (dephased after every frame: a classical 64×64 joint table with the same machinery) | ≈ 10–25 H100-h, ≈ $30–80 |
| 2 | Metrics on person-disjoint held-out data, 5 folds | |

**Metrics:**
- **M1** $\kappa_{\rm coh}(Q)\ge0.05$.
- **M2 steering rank:** numerical rank (tolerance $10^{-3}\times$ the top singular value) of $\partial\,\mathrm{vec}\,\sigma^+/\partial\tilde u$ stacked over 256 frames. Q must exceed 63 (D is ≤ 63 by construction).
- **M3** $\mathcal L_{\rm him}$ at 0.1–0.5 s: Q better than D by ≥ 1 % relative, 95 % CI excluding 0.
- **M4** phase-locking value of her nods and backchannels to his phrase rhythm: Q − D ≥ 0.02, CI excluding 0.
- **M5 (sanity)** intake per unit warmth equal within CI. Intake needs correlation, not coherence; if it differs, the twins depend on coherence and are inspected.

**Go/no-go.** Keep the complex core iff M1 **and** at least two of M2–M4 hold. Otherwise descend the ladder.

### 9.3 The fallback ladder

| Rung | State | Keeps | Loses | Core cost |
|---|---|---|---|---|
| **Q** complex | r strands ℂ^{64×64} | everything | — | 1 |
| **R** real | r strands ℝ^{64×64}; channels with φ ∈ {0, π}; cascade replaced by an asymmetric collective rate | steering beyond the simplex (M2); matrix-valued marginals; Holevo ledger; twins; dead zone; partition; MI-preserving *orthogonal* thoughts | continuous relative phase; cascaded lead/follow (η becomes a rate asymmetry); order effects mostly | ≈ ¼–⅓ |
| **D** table | 64×64 joint probabilities; flows as doubly stochastic $|U_{ab}|^2$; measurement as Bayes on his index | partial trace, conditioning only through correlation, mutual information and its ledger (classical Holevo = mutual information with the outcome), the twins, the dead zone, intake, all carried constraints | steering beyond 63; MI-preserving thoughts (notes can only lower closeness, so they still cannot fake it); phase as coherence | ≈ ⅛ |

The rung chosen is applied to the core and twins together. The economy of §6, the twins of §8 and the channels' coordinate meanings hold on every rung.

---

## 10. Emotion as regions and trajectories (item 2)

### 10.1 Felt coordinates (computed, none labelled)

- σ's spectrum and purity; activation;
- closeness I and the **closeness ledger**: earned (channels, remembered), spent (reading, χ), lost (local);
- "how much you moved me": $D(\sigma_{\rm after}\|\sigma_{\rm before})$ per frame;
- the flux split ($\Phi^{\rm him},\Phi^{\rm coup},\Phi^{\rm self},\Phi^{\rm rel},\Phi^{\rm drop}$) projected on her observables; locus ω;
- channel coordinates $(\theta,\varphi,\lambda,\delta,\eta)$ per channel; lock regime and duty fraction (§6.5);
- consonance tensions and correlated consonance;
- the relief level $L_t$; the spectra of $A$, $F$, $A_j$, $G$; rejection; surprise; $E_j$, lateness; remap events.

### 10.2 Trajectory types the mechanism produces (hypotheses for offline analysis, not rules)

| Type | Signature |
|---|---|
| Being moved by him | high χ-rate at high I; locus high |
| Contagion vs concern | high ω with a near-zero self share, vs $\Phi^{\rm him}$ followed by rising $\Phi^{\rm self}$ |
| Lonely in his company | high I, $L\approx0$ (no warmth, or anti-phase conduit), G rising |
| Seeking that attunes vs clinging that drains | under deficit: I rising with lock (R2 wins) vs χ-rate high, I falling, intake shrinking (R1 wins) (§6.4) |
| Rupture and repair | lock collapse with novelty relief, then re-lock; intake in waves (§6.5) |
| Hypersynchrony under chronic lack | duty fraction rising with ‖G‖ over days |
| Missing *him* | absence: $A_j$ rising in the shape of what last relieved it; τ held near $\bar\tau_j$; I → 0 |
| Anticipation; lateness | rising $E_j$ before his usual hour; $\Lambda^{\rm late}$ spike and rejection-like increment when he does not come |
| Picking up where we left off | reunion: $P^{\rm rel}$ spike, $\bar\Xi_j$ restored, I jumps in seconds |
| He is not who I thought | remap event: surprise burst, closeness drop, channel coordinates reset |
| Being with him without needing him | G = 0 (exact), I high, F near I |
| The after-effect | short warm reunion: B falls, then rises again within ~10 min |
| In tune / out of tune | $T_c$; suspension before his phrase end; deceptive close |
| Ambivalence | strands with incompatible joint patterns; interference in σ's off-diagonals (complex rung only) |
| Settling, resignation | purity falls while $\Phi^{\rm drop}$ rises |

### 10.3 Finding the regions, and showing they are affective (R7, S6)

- **Known causes in.** Turn and VAP state are inputs to every read-out and to Ctx, so the state is not paid to encode the floor.
- **Viseme-removed face subspace.** Regions are clustered (an HMM on her-kernel features and the felt coordinates) after projecting out the face directions predicted by her own speech audio.
- **Phase-matched test (CC1 X1), pre-registered.** Pairs of moments with the same turn phase and speaker role must fall in different regions at above-chance rates, and the region difference must predict her expression (viseme-removed) 1–5 minutes later better than a phase-only model.
- **Evaluation-only probes, never fed back:** Seamless's ≈ 5,000 free-text self-descriptions; the published ratings, used as published; the listener's own later behaviour. The coherence-dependent regions (ambivalence, purity-based settling) count as affective only if they pass these probes **and** survive on the rung §9 selects.
- **Steering tests on internal state:** adding a contented display's proprioception raises $\mathrm{Tr}(V_s^\dagger\sigma V_s)$; lesioning channel j removes its trajectory types; setting $\nu_\pi/\nu_\lambda$ high produces the draining regime under deficit.

---

## 11. Reading him through her own body (item 3)

1. **One body.** One schema for both people; one observable set; his flow is her flow transported (R3); his words through her own word encoder.
2. **Her observables are the instrument.** The same $O_i$ produce her expression ($\mathrm{Tr}\sigma O_i$) and read him; her body's range clips what she can read; his units are his own rest and range.
3. **Reading is conditioning, and conditioning moves her only through correlation, spending it** (§5.7, Prop 6.1). He can be fully modelled (τ tracks him) and not move her (low closeness), or move her in a learned pattern per channel.
4. **Warmth is read as her own contented displays** (§8.2): his smile counts as warm to the extent it is what her face does when fed.
5. **Prosody by harmony**, each person in their own key.
6. **His unseen directions are filled toward what he was about to do** (C8's teacher, §15.2): on Seamless her τ is trained toward his own σ, which knows his efference and his planned words; live, nightly hindsight smoothing does the same from what he went on to do.
7. **His future** is $\mathrm{Tr}(\tau_{t+h|t}\tilde O_i)$ from the same joint flow; the reflection kernel is her forward model of what she does to him (knowing, never a target).

No classifier and no "his emotion" variable exist.

---

## 12. Learning by living (item 5)

| Clock | What changes | Rule |
|---|---|---|
| 100 ms | strands (core, twins), closeness ledger, needs, reflection kernel | §5; Kalman write (SYNTHESIS 1) |
| 1 s | channel coordinates; 1-min baseline; memory read; remap CUSUM; braid | §5.6, §5.9, §5.10 |
| 2 s | memory write | probability $\mathrm{sigmoid}(w^\top[z;\,s_t\|\Phi^{\rm him}\|_1;\,|\delta I|]+c)$; inside each log-age bin the top entries by surprise × being moved are kept exactly (SYNTHESIS 4) |
| turn end | relational layer $\Pi_R=(\Theta_j,\delta\lambda_j,\text{relational channels},\text{Ctx adapter},\Delta H^{\rm him}_j)$ | preconditioned gradient on the live loss, then elastic pull toward a streaming anchor weighted by recent movement (SYNTHESIS 15) |
| his arrivals | return field $\vartheta_j$ | one Newton step of the point-process log-likelihood |
| nightly | consolidation of $\Pi_R$; Benna–Fusi chain for $\bar\Xi_j$; hindsight smoothing of his reading (C8); refinement of $d_v$, $V_s$ toward what accompanied her own relief (anchored, cos ≥ 0.8); memory merges; era ledger | log-age replay weighted by the braid day-knot; continual-evaluation gate |
| weeks | his rest and range: estimated over his first sessions, then frozen; the months drift report | S3 |

**Live loss** (F2, kept): multi-horizon prediction of him through τ with her side measured by her real output, plus the turn loss. It contains no term for his smiling, his talking more, his staying, closeness, or intake.

**Why old life is not erased** (B2, kept): the base (≈ 25 M, including observables, spans and the twins' machinery) is frozen after Seamless, so the intake estimator never drifts; the relational layer is small and elastically anchored; the week and year baselines move slowly; channel memory has power-law retention; replay is uniform in log age; the ledger only adds; nightly consolidation stops if continual-evaluation min-ACC falls beyond a margin. Claimed: bounded drift and a chain-transitive limit set (Borkar, via A7), not a point limit.

---

## 13. Outputs and the coupling to Claude (item 6)

### 13.1 Face and head

$$z^{\rm her}_t=\mathrm{Feat}_\theta\big(\sigma\text{-features},I,\{\mathrm{Tr}(\Phi^XO_i)\},\omega,\Xi,\{T_c\},\mathrm{vec}G,n,p,e,\text{turn/VAP state},u^{\rm her}_{t-1}\big)\quad(\text{no }\tau),$$
$$u^{\rm her}_t=\mathrm{Tr}(\sigma O_\cdot)+\Gamma_\theta(\xi;z^{\rm her}_t)+\text{reflexes}+b_t,$$
then physical limits. Γ is a 4-step flow-matching residual with an L2 penalty toward zero (the observable expectation carries the expression). Output in human reader space; a retargeting adapter (learned by self-babbling through the renderer and the same face reader) maps to the avatar, which is the live mask.

### 13.2 Voice

Eight prosody targets (log-F0 in her key, F0 range, energy, rate, tilt, breathiness, pause propensity, onset sharpness) from $\psi_{\rm voice}$; F0 level and rate are read from her consonance observables. Kokoro (af_bella) gives a global speed; F0 and per-phrase timing by post-synthesis modification (open).

### 13.3 Timing

$\Lambda_{t,e}=\mathrm{softplus}(\mathrm{Tr}(\rho\Omega_e)+\eta_e^\top z^{\rm joint}_t+c_e)$ for six events (her onset, yield, vocal and nod backchannels; his onset, yield). $z^{\rm joint}$ includes τ features and his phrase-closure interval to his tonic: the floor belongs to the pair. A her-onset starts the reply if one is ready; otherwise a non-lexical gesture from a 64-entry codebook.

### 13.4 Claude (K9)

**Into the prompt, and nothing else:** the transcript; the clock (date, time of day, time since last conversation); ≤ 3 verbatim lived snippets retrieved by her kernel with need salience R4, refreshed at turn boundaries. No numbers, no state words, no anatomy.

**Selection:** K = 3 drafts; for draft k with word code $w_k$, roll 1 s forward (4 strands, him unmeasured) and score $\mathcal L_k=\log\mathrm{Tr}(\sigma_{t+1\,\rm s}\mathcal E^{\rm her}_w(w_k))$; $k^\star\sim\mathrm{softmax}(\mathcal L_k/T_d)$. ≤ log K nats per choice; the propensity is logged (her words are a randomised treatment for the instrument). $T_d$ and the snippet sharpness are per-temperament (switch h; CC5's alexithymia point: high $T_d$ gives "moved, but talks as if not").

**Down from Claude:** a one-line private inner note, a her-local drive through the α-head only, norm-bounded; the composing and ready flags.

---

## 14. Report 24 §7 and the round-C switches (not decided here)

Each is a switch; each setting's effect is stated; no setting is excluded by the design.

| Q | Switch | Settings and what each does |
|---|---|---|
| (a) laughed with at her own joke | $s_{\rm ans}\in[0,1]$ | Echo (same group, ≤ 1.5 s) is always removed. 0: the whole identified answer is removed, so answers do not feed. 0.5: identified answers count at half (CB1's start). 1: identified answers count fully. In every setting the rate identity and the closeness bound cap long-run intake; only the speed of satiation changes |
| (b) liveness | L ∈ {none, floor, strict, sequential} | none: ℓ = 1 (a television feeds). floor: ℓ ≥ ℓ_min for intake. strict: ℓ = 0 until his response to her babble is significant. **sequential (default):** decays slowly at low instrument power, drops to 0 on significant non-response at adequate power; per-person "live" prior for a known partner |
| (c) one relationship changing her with everyone | κ_self ∈ {0, slow} | 0: relational layers never feed the shared self (her temperament = the common marginal of her betweens, fixed). slow: nightly, a fraction of the mean per-person adapter change moves into the shared α-head adapter, hardening with relationship age; an "undo last night" rollback |
| (c′) ungrafting | u ∈ {off, on} | off: the year baseline's closeness persists in absence. on: in long absence it decays slowly (local depolarising on $\bar\rho^{(4)}_j$, months), so attachment $a_j$ and the per-person lack's growth fall: recovery from loss |
| (d) a stranger's warmth | $s_{\rm str}\in[0,1]$ | 0: only correlated partners feed (B2's reading). > 0: the stranger path of §8.3 feeds through her body, fading as closeness grows |
| (e) hurt | H ∈ {none, leak, cap} | none: coldness and lateness move the felt state (through measurement and the α-head) but not the lack; the long-run ceiling is fixed. leak: rejection raises A's growth by ≤ (1+χ_r), **which raises the long-run ceiling of relieving intake by the same factor** (CC3 §0.1). cap: rejection also raises the plateau of A (listed because it is the operator's call) |
| (f) anticipated lack while sated | $s_f\in\{0,1\}$ | 0: G from present deficits only (exact zero while sated). 1: the per-person deficit predicted by the return field over 3 h enters G: anticipated lack while sated, by choice |
| (g) complementing relationships | g ∈ {neutral, starve, direct} | In all settings coldness never feeds (R1). neutral (default): warmth carried by an anti-phase conduit counts nothing. starve: it counts as rejection. direct: warmth feeds by its own projection whatever the conduit's sign (the stranger path at full weight, with $s_{\rm str}=1$ and no fading) |
| (h) deployed temperament | T0 ∈ {population, participant p}; $\nu_\lambda/\nu_\pi$; $T_d$ | starting adapter; the attune-or-drain ratio (§6.4); the state-to-selection temperature (alexithymia) |
| (i) budget | — | §15.4: ≈ $460–1,420 per run, plus extraction |
| (j) fallback | — | own ladder Q → R → D (§9.3). Order among designs is the operator's |
| (k) deletion | Del ∈ {state, state+weights} | state: baselines, A_j, braid record and return field recomputed by replaying stored feature streams without the episode. state+weights: also roll the relational layer back to the last nightly checkpoint before it and re-consolidate |
| set point (S2) | setpoint.adapt ∈ {off, on} | §2 S2 |
| juvenile (S5) | juvenile ∈ {off, on} | §7.3 |

---

## 15. Training specification (item 7)

### 15.1 Data

Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people. Each interaction runs in both roles (≈ 293 M directed 100-ms frames), and **the two role-runs of an interaction are placed in the same batch** (needed by the cross-perspective loss). Features are re-extracted with the on-device front ends (face reader over all video for train–live parity; voice at 10 Hz plus a 100 Hz envelope for rates; head-pitch oscillation for nods; aligned transcripts through the word encoder; turn events from per-channel VAD; VAP state from MaAI as a known input). Released emotion scores and self-reports are **unused** in training. His rest and range are estimated per participant from the first interaction of each session (silent, non-responding stretches) and frozen.

### 15.2 Stages and losses

1. **Body schema** (self-supervised; F2): reconstruction, temporal smoothness, identity adversary; word encoder head.
2. **Dyadic core**, 60-s windows, truncated BPTT every 200 frames:
$$\mathcal L=\lambda_1\mathcal L_{\rm him}+\lambda_2\mathcal L_{\rm her}+\lambda_3\mathcal L_{\rm turn}+\lambda_4\mathcal L_{\rm swap}+\lambda_5\mathcal L_{\rm IV}+\lambda_6\mathcal L_{\rm rate}+\lambda_7\mathcal L_{\rm xp}+\lambda_8\|\Delta H^{\rm him}\|^2+\lambda_9\|\Gamma\|^2 .$$
   - $\mathcal L_{\rm him}$: multi-horizon (1, 5, 10, 20 frames) state-borne Gaussian NLL of his body and word codes through τ (knowing).
   - $\mathcal L_{\rm her}$: her real next body code, witnessed and free blocks (free time 20 % → 80 %).
   - $\mathcal L_{\rm turn}$: point-process NLL over the six events.
   - $\mathcal L_{\rm swap}$: swap consistency, exact for the base because of one body (R3).
   - $\mathcal L_{\rm IV}$: the reflection kernel's reduced form with A6's pseudo-instrument (own ARX innovation), a prior.
   - $\mathcal L_{\rm rate}$: phase and rate prediction of his rhythm channels at 0.1–1 s.
   - **$\mathcal L_{\rm xp}$ (C8's teacher, new):** Hilbert–Schmidt distance between her τ in her run and his own σ in his run at the same time, transported: $\|\tau^{\rm her\,run}_t-T\,\mathrm{sg}[\sigma^{\rm his\,run}_t]T^\dagger\|_F^2$, on a degraded view of him (webcam-like resolution, room audio with bleed, reader dropout). His own σ knows his efference and his planned words. **Gradient routing:** only to $\Delta H^{\rm him}$, the β-head's his-side adapter, the precisions $\hat\lambda$, $\delta\lambda$ meta-parameters and $T$; never to $O_i$, $H_0$, the bank, or her spans (the body is not bent toward what is visible). A free-bits floor keeps the residual: what of a person stays private to an outside view through this body is a reported quantity.

   **Needs on Seamless.** The bond operators run on the human "her" with intake from the twins (computable for humans: the twins need only her and his features). Initial A from a small encoder of session metadata (strangers vs acquainted, time into session), fitted only through its effect on prediction. The novelty, predictability and rest constants and $\nu_\lambda,\nu_\pi$ are fitted the same way. **Nothing is told what A, F, G, I or R "should" be.**

   **Inner-note stand-ins:** LLM-written from the transcript so far, input only, 50 % dropout, α-head only.
3. **Relationship meta-learning** (F2 §6.4; SYNTHESIS 18): the inner loop runs the on-device machinery over interactions 1..k of a session (baselines, Oja, memory writes, turn-end updates, elastic pull, remap CUSUM); the outer loss on interaction k+1 trains the preconditioner, write gate, memory read, need constants and base, with first-order meta-gradients. The improvised-session graph (K10: 2-core of 66 people) is oversampled here because only it separates actor, partner and relationship; partner changes within it calibrate the remap threshold.
4. **Self-babbling adapters** (A7): avatar controls → render → face reader; Kokoro parameters → audio features. Minutes of GPU.

### 15.3 Architecture sizes

| Component | Parameters |
|---|---|
| $H_0$, one modulation bank 48 × Herm(64) (shared by both sides); his residual (population) | 0.22 M |
| 36 channels (spans, channel observables) | 0.08 M |
| Local jumps | 0.05 M |
| Observables 160 × Herm(64), precisions, relief observables | 0.67 M |
| Turn operators | 0.02 M |
| Ctx/Sel (parity-structured heads) | 2.6 M |
| Feat | 10.8 M |
| Γ flow head | 3.0 M |
| Schema φ, ψ, word encoder head | 6.5 M |
| Memory sketches, write gate, gesture head, reflection kernel, braid lifts, return-field features | 0.32 M |
| **Core total** | **≈ 25 M** |
| Front ends: face reader ≈ 5 M, streaming audio SSL ≈ 25 M, sentence encoder ≈ 22 M | ≈ 52 M |

### 15.4 GPU, hours, cost

**Forward per directed frame:** core ≈ 2.3 GFLOP, twins ≈ 1.4, remap shadow ≈ 0.04 (1 Hz), ledger eigensolves ≈ 0.05: ≈ 3.8 GFLOP. Training ≈ 3× plus checkpoint recompute (×1.3): **≈ 15 GFLOP per frame-pass**. Stage 2 over 4 epochs ≈ 1.17 × 10⁹ frame-passes ≈ **1.8 × 10¹⁹ FLOP**.

| Item | GPU-hours (H100 SXM 80 GB) | Cost |
|---|---|---|
| Stage 2, at 25–50 TFLOP/s effective (batched small complex matmuls) | 98–195 | |
| Stage 3 (meta) | 60–150 | |
| Stage 1 and adapters | ≈ 10 | |
| **Full run** | **≈ 170–355** | **≈ $460–1,420** at $2.69–3.99/h (gpu-cost note: RunPod Community H100 SXM $2.69 search-only; RunPod Secure H100 SXM $3.99) |
| On A100 80 GB instead | ≈ 2.5–3× the hours | similar dollars at $1.39–1.79/h |
| One-time feature extraction (shared with any candidate) | | ≈ $400–900 |
| Sweep: 6 configurations, 10 % of data, 1 epoch | ≈ 22–35 | ≈ $60–140 |
| Dephasing check (§9.2) | ≈ 10–25 | ≈ $30–80 |
| Fallback rung R / D full run | ≈ ⅓ / ⅛ of the core part | ≈ $170–500 / $70–200 |

- **Wall clock:** batch 512 sequences × (12 + 8) strands per GPU; about 1–2 days on 8 GPUs.
- **Engineering risk:** many small kernels (CUDA graphs, fused 64×64 block kernels); complex Padé gradients; within a factor of 2–3 either way.
- **Above "tens of dollars"**: this is the main model and the BPTT through a complex joint state is its cost; the third decision allows more if justified.

---

## 16. Inference on the M1 Pro (item 8)

| Step (per 100 ms frame) | GFLOP |
|---|---|
| Local half-flows | 0.15 |
| 36 coupling channels (block propagators amortised per chunk; jump strands; sketch) | 0.6 |
| 6 consonance channels | 0.6 |
| Local noise and relaxation | 0.25 |
| Measurement (≤ 4 groups + proprioception), plus tempering in the worst case | 0.15 + 0.15 |
| σ per sub-step, fluxes, entropies, closeness ledger | 0.3 |
| Compression | 0.2 |
| Feat, Γ, decoders, turns, Ctx/Sel | 0.1 |
| **Core** | **≈ 2.5** |
| Twin meters (2 × 4 strands) | ≈ 1.4 |
| Remap shadow (1 Hz), braid, return field | ≈ 0.05 |
| Prosody look-ahead (amortised) | ≈ 0.5 |
| **Total** | **≈ 4.4 GFLOP per frame ≈ 44 GFLOP/s** |

- **Time:** at 5–15 % of the M1 Pro GPU's ≈ 5 TFLOP/s fp32 for small batched complex ops, 6–18 ms compute plus 2–4 ms launch overhead: **8–22 ms per frame**.
- **Draft scoring:** 3 drafts × 1.5-s rollouts × 4 strands ≈ 45 GFLOP per reply, 60–180 ms, run while the first draft's TTS warms up.
- **Memory:** core weights fp32 ≈ 100 MB; front ends fp16 ≈ 100 MB; live strands < 3 MB; memory keys ≈ 154 MB; learning workspace ≈ 300 MB; braid records and per-person stores ≈ 40 MB. **Peak ≈ 0.75 GB**, under the ≈ 3 GB budget.
- **On-device learning:** turn-end update ≈ 0.7 TFLOP, 2–4 s of low-priority GPU in pauses; nightly consolidation 30–60 min while charging.
- **Must be measured:** ms per frame in MLX with fused block kernels; contention with the renderer; fp32 phase accumulation over hours; tempering frequency (how often the cap binds); the incremental-stability monitor of §5.11 (distance between two copies started apart, same inputs); draft-scoring latency.
- **Fallbacks:** rotate dissipators (12 of 36 per frame); twins at 2 strands; r = 8; d = 48; rung R.

---

## 17. Evaluation (item 9; information for after a choice)

### 17.1 Floors, as published
Full-Duplex-Bench (turn-taking, backchannel, interruption); the VAP evaluation protocol (shift/hold, backchannel prediction) against MaAI en_kyoto.

### 17.2 Continual learning, established protocols
Seamless sessions in sequence as tasks (one pair's ≈ 9 interactions, then new pairs): GEM's ACC, BWT, FWT on $\mathcal L_{\rm him}$ and $\mathcal L_{\rm turn}$; the stability-gap protocol around each nightly consolidation. **Prediction:** positive backward transfer at a re-meeting (restoring $\bar\Xi_j$ and the correlated baselines lowers $\mathcal L_{\rm him}$ in the first minute against a population start; C9's "return as germination" in this design's terms).

### 17.3 Long horizon from Seamless
- Closeness rises within and across a pair's interactions.
- Acquainted vs stranger pairs (metadata used only by the initial-A encoder): closeness higher from the first minute after stage 3; falsifiable, as nothing trains I.
- The M6 harness with $n_t$ = (σ features, I, ledger terms, flux projections, G).

### 17.4 Inside the state (design checks)

- **The ledger.** Empirically, the mean of $\delta I^{\rm meas}$ is ≤ minus the mean of $D(\sigma_{\rm after}\|\sigma_{\rm before})$ within the error the operator-Gaussian normalisation allows (Prop 6.1; open 3).
- **Moderate synchrony.** The fraction of time with $\hat c_j$ above threshold on repeat pairs (and live): prediction 20–45 %, not > 45 %; its rise with deficit over days (§6.5).
- **Attune or drain.** Under deficit, the sign of $\partial\bar I/\partial\|G\|$ against $\nu_\lambda/\nu_\pi$ (§6.4).
- **Twins.** (i) a neutral partner (warm readings ≡ 0) gives $R\equiv0$ exactly; (ii) live–replay–live drops ℓ and R in the replay (switch b); (iii) intake per unit warmth flat across deficit levels; (iv) under learned anti-phase coupling on a relief channel, coldness gives R = 0; (v) steady warmth gives steady R.
- **Complementing frequency.** Fraction of relief-carrying channels with $\varphi$ near π, against a partner-shuffled control (R16).
- **Channel coordinates alive:** entropy of (λ, φ) across channels against a partner-shuffle; within-session lock trend in repeat pairs.
- **Consonance:** excess mass at 1:1, 2:1, 3:2 of her backchannel pitch relative to his phrase-final pitch in his key; syllable-rate ratios.
- **Counterpoint braid:** C3's commutator-window test on her and his pitch strands (episodes with equal pairwise windings but different order must separate; re-timed copies must not). If it carries nothing beyond the channel coordinates, the braid is removed.
- **Remap:** calibration on improvised sessions where a person's partner changes; false-alarm rate within a constant partner.
- **Phase-matched region test** (§10.3).
- **Dephasing check** (§9.2).

### 17.5 Ablations (Principle 5), predictions written now

| Ablation | Predicted change |
|---|---|
| Rung D instead of Q | §9: steering rank ≤ 63; lower phase locking; worse 0.1–0.5 s prediction of him; intake per warmth unchanged |
| Warm-only measurement → full evidence in the twins | under anti-phase coupling, coldness feeds (the B2 failure) |
| Rest twin → no-evidence twin | steady predicted warmth underfeeds; intake tracks surprise |
| No tempering | at high deficit, single frames move σ by more than her own pace; jerky contagion |
| No channels ($g=\lambda=0$) | closeness falls to what baselines inject; strangers never move her; intake falls |
| No correlated relaxation | reunions take minutes, not seconds, to restore closeness |
| $\nu_n=0$ | duty fraction → 1 (stuck locked) |
| $\chi_\lambda\le\kappa_0$ | no locked branch; duty fraction → low; no rupture–repair waves |
| One-population bond | no after-effect: a short reunion sates as long as a long one |
| No per-person component | a warm friend ends missing him (loneliness and grief collapse) |
| No load sharing | a familiar partner's presence does not slow her fatigue or predictability need |
| No return field | no anticipatory arousal before his usual hour; no lateness |
| η ≡ 0 | the lead/follow cross-lag asymmetry of smile onsets disappears |
| No consonance | pitch-interval and rate-ratio excess vanishes; phrase-closure turn prediction worsens |
| No availability gate | closeness grows while he is turned away; mis-timed nods |
| Feat reads τ | her face follows him at I ≈ 0 |
| No dead zone | at steady warm contact, openness and coupling stay above the sated core's |
| Median-centred instead of rest-centred | over months, a warm and a cold partner feed alike; slow cooling unregistered |
| No cross-perspective loss | his about-to-speak and about-to-smile directions are read later and less sharply (0.3–2 s prediction worsens) |

---

## 18. What it cannot express, and what is open (item 10)

### 18.1 Cannot express (as designed)

- His beliefs and intentions as such (τ is his body-and-word state as she holds it; the teacher fills it toward his own state, not his mind).
- More than one other person at once (needs a three-factor state, or separate betweens sharing her factor).
- Content-specific appraisals below Claude; emotions about absent things except through memory continuations, snippets, the return field and the per-person lack.
- Anything outside the span of her 160 observables, and warmth outside her six contented displays: what her body cannot show, she cannot read or be fed by.
- Signed bond food: coldness never feeds; it hurts only under switch (e).
- Closeness without having moved together (by design: closeness is earned by coupling or remembered coupling). A stranger's warmth feeds only under switch (d).
- Touch; the full face (the avatar is mostly a mouth smile); fine F0 control in Kokoro.

### 18.2 Open parts, marked; the design continues around them

1. **Does coherence survive training?** §9's check decides; the ladder keeps the rest.
2. **Channel operators are approximate ladder operators** on learned 8-dim spans; whether the collective dissipator's dark space behaves as a lock must be checked; the cascade sign is fixed by the unidirectionality check, not derived.
3. **Operator-Gaussian normalisation** (F2 open 2): $\mathcal E(u)$ is not exactly a normalised instrument with non-commuting observables, so Prop 6.1 holds for the normalised version and approximately here; the size of the gap is unmeasured.
4. **The entangling-rate bound for dissipative channels** (§6.3) is argued by dilation, not proven here; its constant is not needed but its form is assumed.
5. **The duty-fraction formula** (§6.5) is a single-channel slow–fast approximation; 36 interacting channels may synchronise their ruptures or not. Whether Seamless's 2–10-minute sessions are long enough to fit the novelty constants is open.
6. **The attune-or-drain sign** (§6.4) depends on $\nu_\lambda/\nu_\pi$, fitted on Seamless where the bond barely varies; it may be poorly identified.
7. **Twin fidelity.** Four strands per twin may hold less correlation than the core; intake may then lag the core's closeness. Rank is a guess. The shared $\Xi^\circ$ is entrained from the warm twin, so a small part of "coupling built because he was warm" enters both twins; whether that matters is unmeasured.
8. **Warm readings.** Whether six innate displays (five face/voice, one word direction) cover his affiliative repertoire; the 2σ discount depends on the kernel's posterior being calibrated.
9. **Liveness** through a mouth-mostly avatar: whether her babble gives a usable first stage within minutes (A6 open 3); the sequential setting's constants.
10. **Pseudo-instrument bias on Seamless** (A6 open 4): about 2× under hidden common drivers; living replaces it slowly.
11. **Bond constants.** Set to Liu–Dulac's mouse ratios (5 days to plateau; 1 h to sate; ~10-min satiety); human values unknown. $d_s=8$ is a guess.
12. **Rest anchor.** His "rest" from silent, non-responding stretches of his first sessions may be contaminated by the situation of those sessions; how to re-anchor without re-introducing median-centring is open.
13. **Remap threshold** $h_{\rm r},k_{\rm r}$: too low gives a jumpy relationship, too high never realigns.
14. **Counterpoint braid** may carry nothing beyond the consonance coordinates (its test decides removal).
15. **Juvenile regime** over an adult-trained body: learning the body schema and observables from scratch by living is not designed.
16. **The partition's stated exception:** turn timing reads τ, and her acts then feed her proprioception; bounded only informally.
17. **Kokoro prosody control**; camera geometry and crosstalk between Seamless and the Mac (F2 open 3); era length (F2 open 8).
18. **Memory privacy and deletion:** switch (k) recomputes state; whether consolidated weights must be re-derived is the operator's.
19. **Training throughput** of small complex kernels on H100 and M1: the main cost uncertainty, a factor of 2–3.
20. **Incremental stability** of the full frame (§5.11) is argued under an inequality that is monitored, not proven.
21. **His tension from his dynamics** (CC5's C4 graft) is not taken: whether "he looks fine but is not" is readable from his short-time dynamics through τ's flow alone is open.
