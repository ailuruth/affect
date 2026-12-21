# EJ1: the map code base v5, frozen

## Count and length, first

- **Count: three display lines and three assignments in every supported setting, write form and flag.** Same as EI1, EH1 and EG1. No setting gains a line. Eleven settings are supported, each its own three lines and none added to another: S, C (two write forms, store off or on), cause, vol, td-spread, td-C in two write forms, vol × td, cause × td, and, new in v5, **`second = coupling`** (EI3, with certainty per write group) and **`second = chain`** (EI6, with its momentum line repaired). The chain's primary form is two lines; with its momentum arm it is three.
  - **Convention:** CCEB1's, as kept by CCEC1–CCEI1: a linear map followed by one named primitive is a projection; a stated MLP, a convolution, a cumulative sum, a histogram count, a ring buffer, a stated linear recurrence, a matrix exponential (the zero-order-hold step) and a no-gradient ratio of decayed linear sums are primitives; a recurrence, or a selection that changes state, is an equation; one rule on a stacked state counts once; a per-setting table of closed forms counts with its line; c_ℓ counts with the line that uses it.
  - **Two primitives are new by name in v5** and stay primitives on that convention: `expm_fixed`, a fixed-cost matrix exponential (EI6's, asked for as a core primitive), and `inputs.clean`, the zero-fill with a validity mask that runs before any filter. Neither carries state; the running centre c̃ of the chain's momentum is one more no-gradient ratio of decayed sums, counted as CCEI1 counted EI1's three normalisers.
- **Longer or shorter than EI1.** Tokens on CCEH1's footing: CCEH1's len.py, copied unchanged to /tmp/claude-0/EJ1/len.py, run over EI1's, EI3's, EI6's and this file's display blocks (the only comparable quantity is a ratio on one script).

  | Line set | Parent as written | EJ1 | Change |
  |---|---|---|---|
  | S: (1S), (2S), (3) | EI1 273 | 273 | **identical** |
  | C: (1C), (2C), (3) | EI1 354 | 354 | **identical** |
  | cause, vol, td-spread, td-C | EI1 298, 278, 257, 193 | 298, 278, 257, 193 | **identical** |
  | vol × td: (1·tA)–(3·tA) | EI1 303 | **297** | **−2.0 %** (the φ^TD clock leaves line (2·tA): CCEI1 EI1-S1; back to EH1's 297 exactly) |
  | cause × td: (1·x)–(3·x) | EI1 316 | 315 | **−0.3 %** (L moved inside the between-cause term: CCEI1 EI1-m2) |
  | **coupling (new)**: (1·k)–(3·k) | EI3 307 | 343 raw, 337 with labels normalised | **+12 % raw, +10 % label-normalised** against EI3 (the price of certainty per write group, CCEI1 EI3-S1); **−3 %** against EH1-C (354) |
  | **chain (new)**: (1·ch), (3), and (2·ch) | EI6 245 primary, 307 with momentum | 248 / 318 raw; 245 / 313 label-normalised | primary **identical**; with momentum **+2 %** (the mask and the running centre, CCEI1 EI6-S1) |
  | **All display blocks** | EI1 2,116; EI1 with EI3's and EI6's lines 2,574 | 2,614 | **+1.6 %** against EI1 with the two hosted files' lines; −0.3 % on the blocks EI1 itself displayed |

- **In short: no setting got longer where this file owns the lines; two hosted settings got shorter (each by one critic's repair); the two newly hosted settings are their files' lines plus one briefed repair each.** Everything else v5 changes is engineering (numerics of the long-gap step, a fixed-cost exponential, memory slicing, a reserved-memory rule, determinism, input validity, card timing, encodings) or the restored configuration table.

---

## The three equations

**One code base, one step.** A setting chooses:
- the second state: `second = size | cert | cause | vol | spread | coupling | chain`;
- the target: `target = lived | td`;
- the rows: `rows = bins | discounts`;
- for size and cert, the write form: `write_form = delta | slot`;
- the key: `key = encoder | posterior | regressor`.

**Writers** (per row; J per bin and step): store off, the two seats' pooled closing moments (J = 2); store on, plus 2R replayed records (J = 10); under `target = td`, each seat's previous moment t − 1 (J = 2, no ring); under `second = coupling`, one pooled dyadic writer per bin (rank 1).

### Setting S: size decides (EF1's lines, unchanged)

$$
\textbf{(1S) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{i}\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[\,y^i_t-(\bar M_t\odot A^i_t)\,\mathbf 1_K\big]\Big)\,\hat A^i_t}_{U_t}
$$

$$
\textbf{(2S) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

### Setting C: certainty decides (EG1's lines, unchanged)

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_{t,j} \;=\; \bar\Lambda_{t,j}\;+\;\check{\mathbf a}_{t,j}^{\top}\,\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma^{(-j)}_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t\,\check{\mathbf a}_{t,j}\qquad\text{(row by row; } \bar\Sigma^{(-j)}=\bar\Sigma \text{ with entry } j \text{ set to } 0\text{)}
$$

With `write_form = slot`, EF1's per-slot forms: Λ_t = Λ̄_t + Σ_i diag(π^i) Ǎ^i; M_t = M̄_t + Λ_t^{⊙−1} ⊙ Σ_i (diag(π^i) Ǎ^i) ⊙ (y^i 𝟏ᵀ − M̄_t).

### Line (3), the read (shared by S, C, chain, both write forms and both store settings)

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

Item 0 is the second state's read at the seat's present key; items in 𝓡 are stored records (store on). With the store off the line is EE1's line (3) exactly. Under `second = chain`, M_t = W₀ + ωᵀU_t and ϱ = (ϖᵀU_t)k (EI6's reading).

### Hosted settings (each its own three lines)

**`second = cause`** (EH2's lines as written):

$$
\textbf{(1·c) cause}\qquad \lambda^r_{i,h}\;=\;\log\operatorname{softmax}_j\!\Big(\lambda^r_{i,h-1,j}\;-\;\tfrac12\textstyle\sum_{p}O^r_{i,h,p}\big[\tilde\Lambda_{pj}\,(y^r_{i,h,p}-M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big),\qquad \lambda^r_{i,-1,j}=\log\!\big(\tilde n_j+\tfrac{\alpha_i}{K}\big)
$$

$$
\textbf{(2·c) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r}\sum_{h}\sum_{i\in\mathcal C^r_{t,h}}\big(\pi^r_{i,h}\odot(\mathbf 1,\;y^r_{i,h})\big)\otimes e^{\lambda^r_{i,h}}
$$

$$
\textbf{(3·c) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L G_\tau M_tq^r_t,\;(LG_\tau)^{\odot2}\big[(\tilde\Lambda_t^{\odot-1}+M_t^{\odot2})\,q^r_t-(M_tq^r_t)^{\odot2}\big]\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\tilde\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=e^{\lambda^r_{t,0}}\big|_{O=O_{\rm ctx}}
$$

**`second = vol`** (EG4's lines with the centre c_ℓ; EH5's module):

$$
\textbf{(1·v) content}\qquad M_t=\underbrace{W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot\big(M_{t-1}-W_0\big)}_{\bar M_t}\;+\;\sum_r \mathcal N_r\Big[\varsigma^r_t\odot\kappa\big(\underbrace{e^{\bar A_t+u^r_{i}}\odot\tau^r_{i}\odot\pi^r_t\odot K^r_t}_{X^r_t}\big)\Big]\odot\big(Y^r_t\mathbf 1^\top-\bar M_t\big)
$$

$$
\textbf{(2·v) changeability}\qquad A_t=\operatorname{floor}_{\mathcal A}\Big(\underbrace{A_0+e^{-\Delta t_t\,r_A}\odot(A_{t-1}-A_0)}_{\bar A_t}\;+\;\sum_r \mu^r_{i}\odot\kappa\big(X^r_t\big)^{\odot 2}\odot\Big[\big(\varsigma^r_t\odot Z^r_t\big)^{\odot2}-c_\ell\Big]\Big)
$$

$$
\textbf{(3·v) read}\qquad \big(\mu^r_t(\tau),\ \sigma^{2\,r}_t(\tau)\big)=\Big(L\,G_\tau\,M_tk^r_t,\ (L\,G_\tau)^{\odot2}\,(P^+_t+V_t)\,k^r_t\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ P^+_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`target = td`, `rows = discounts`, `second = spread`** (EF6's lines; EH4's module):

$$
\textbf{(1·t) map}\qquad M_t=W_0+\rho_t\odot(M_{t-1}-W_0)+\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2·t) spread}\qquad V_t=V_0+\rho_t\odot(V_{t-1}-V_0)+\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[\,\delta^r_t\odot\delta^r_t+\gamma_t\odot\gamma_t\odot\bar V_tk^r_t\,\big]\mathbf 1_K^{\top}-\bar V_t\Big),\qquad \delta^r_t=y^r_t-\bar M_tk^r_{t-1}
$$

$$
\textbf{(3·t) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,V_tk^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`target = td`, `rows = discounts`, `second = cert`, `write_form = slot`** (td-C):

$$
\textbf{(1·tC)}\qquad M_t=\bar M_t+\Lambda_t^{\odot-1}\odot\textstyle\sum_{r}\big(\pi^r_t\,\check k^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
\qquad\qquad
\textbf{(2·tC)}\qquad \Lambda_t=\bar\Lambda_t+\textstyle\sum_{r}\pi^r_t\,\check k^{r\top}_{t-1}
$$

$$
\textbf{(3·tC)}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,\Lambda_t^{\odot-1}(k^r_t\odot k^r_t)\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ \Lambda_t^{\odot-1}(k^r_t\odot k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**td-C/delta** is (1C), (2C) and (3·tC) with the TD target, `td_evidence`'s π and the two seats' moments t − 1 as writers (EI1, unchanged; no block).

**`target = td`, `rows = discounts`, `second = vol`** (vol × td, one module; **line (2·tA) repaired: the gain is clocked and the bracket is not**, CCEI1 EI1-S1):

$$
\textbf{(1·tA)}\qquad M_t=\underbrace{W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot(M_{t-1}-W_0)}_{\bar M_t}+\textstyle\sum_{r}\mathcal N_r\big[\hat e^r_{t-1}\odot\varsigma^r_t\,\kappa\big(e^{\bar A_t+u^r_{t-1}}\Delta t_t\,\pi^r_t\big)\big]\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2·tA)}\qquad A_t=\operatorname{floor}_{\mathcal A}\Big(A_0+e^{-\Delta t_t r_A}\odot(A_{t-1}-A_0)+\textstyle\sum_r\mu^r_{t-1}\odot\kappa^{r\,\odot2}_t\odot\big(m^r_t\,\hat e^{r\top}_{t-1}\big)\odot\big[(\tilde\varsigma^r_t\odot Z^r_t)^{\odot2}-c_\ell\big]\Big)
$$

$$
\textbf{(3·tA)}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,(V_t+P_t)(k^r_t\odot k^r_t)\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ (V_t+P_t)(k^r_t\odot k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`second = cause`, `target = td`, `rows = discounts`, `key = posterior`** (cause × td = EH3; **line (3·x) repaired: L inside the between-cause term**, CCEI1 EI1-m2):

$$
\textbf{(1·x) cause}\qquad a\big(y,O;\varpi\big)\;=\;\operatorname{softmax}_j\!\Big(\log\varpi_j\;-\;\tfrac12\textstyle\sum_{p}O_p\big[\tilde\Lambda_{pj}\,(y_p-\bar M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big)
$$

$$
\textbf{(2·x) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r}\big(\pi^r_t\odot(\mathbf 1,\;y^r_t)\big)\otimes a\big(y^r_t,\,O^r_t;\,\tilde n+\alpha^r_{t-1}/K\big),\qquad y^r_t=\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_t\,\bar q^r_t\,;\ \tilde x^r_{t-1}\big]
$$

$$
\textbf{(3·x) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L\,A(\tau)\,M_tq^r_t,\;(L\odot L)\,B(\tau)\,\tilde\Lambda_t^{\odot-1}q^r_t+\textstyle\sum_j q^r_{t,j}\big(L\,A(\tau)(M_{t,j}-M_tq^r_t)\big)^{\odot2}\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\tilde\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=a\big(\hat x^r_t,O_{\rm ctx};\tilde n+\alpha^r_t/K\big)
$$

**`second = coupling`, `key = regressor`, `target = lived`, `rows = bins`** (**new in v5**: EI3's lines hosted, with **certainty per write group** g; EJ2 owns the mechanism):

$$
\textbf{(1·k) coupling}\qquad \Gamma_{t,h}\;=\;\underbrace{\Gamma_{0,h}+a_{t,h}\,(\Gamma_{t-1,h}-\Gamma_{0,h})}_{\bar\Gamma_{t,h}}\;+\;\frac{H_\ell\big(y_{t,h}-\bar\Gamma_{t,h}\,\tilde x_{t,h}\big)}{(m_{t,h}\,\pi_{t,h})^{\odot-1}+\tilde x_{t,h}^{\top}\bar\Sigma_{t,h,g}\,\tilde x_{t,h}}\;\tilde x_{t,h}^{\top}\,\bar\Sigma_{t,h,g}
$$

$$
\textbf{(2·k) certainty}\qquad \Sigma_{t,h,g}\;=\;\underbrace{\Sigma_{0}+a_{t,h}^{2}\,(\Sigma_{t-1,h,g}-\Sigma_{0})}_{\bar\Sigma_{t,h,g}}\;-\;\frac{\bar\Sigma_{t,h,g}\,\tilde x_{t,h}\,\tilde x_{t,h}^{\top}\,\bar\Sigma_{t,h,g}}{(\bar m_{t,h,g}\,\pi_{t,h})^{-1}+\tilde x_{t,h}^{\top}\bar\Sigma_{t,h,g}\,\tilde x_{t,h}}
$$

$$
\textbf{(3·k) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\Big(L\,G_\tau\,P_r\Gamma_t x_t,\ (L\,G_\tau)^{\odot2}\,P_r\big[\omega\odot(1+x_t^{\top}\Sigma_{t,g}\,x_t)\big]\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,P_r\Gamma_t x_t;\ P_r\Gamma^{\circ}_t x^{\circ}_t;\ P_r\Gamma^{\bullet}_t x^{\bullet}_t;\ x^{\circ\top}_t\Sigma^{\circ\circ}_{t,g} x^{\circ}_t;\ x^{\bullet\top}_t\Sigma^{\bullet\bullet}_{t,g} x^{\bullet}_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`second = chain`, `target = lived`, `rows = bins`** (**new in v5**: EI6's lines hosted; line (2·ch), the momentum arm, **masked and centred on a running mean**; the read is line (3); EJ5 owns the mechanism):

$$
\textbf{(1·ch) chain}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_t}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

$$
\textbf{(2·ch) momentum}\qquad h_t=e^{-\Delta t_t\lambda_h}\odot h_{t-1}+\big(\mathbf 1-e^{-\Delta t_t\lambda_h}\big)\odot\Big(N_s\,\bar z_t+N_u\big[\bar m_t\odot\big(\log(\mathbf 1+\bar z_t^{\odot2})-\tilde c_t\big)\big]\Big)
$$

**Refused, as before** (each would be four assignments): cause × vol; cause × td × vol; cause or vol with the store; td with V and Λ together; coupling with the store, × td, × cause, × vol; chain × cert, × cause, × vol; coupling × chain (a chain under every coupling coefficient). **Reserved, interface only:** chain × td (EJ5 writes and counts it, or refuses it with the count); `regressor = inverse` inside coupling (EJ2) and `key = inverse` inside the map (EJ4).

### The where-list: what v5 changes (EI1's v4-1 to v4-12 and EH1's items hold unless amended here)

**v5-1. A stable closed form for S's two-rate step over any gap** (CCEI1 EI1-S2; confirms EI6's report). EF1 formed σ = γe^{−Δtρ} and χ = γ r_ζ Δt φ₁(ρΔt) with ρ = r_λ + r_ζ − r_γ. When the plastic rate exceeds the elastic (ρ < 0), e^{−Δtρ} overflows while γ = e^{−Δt r_γ} underflows, and inf · 0 = NaN in fp32 once Δt|ρ| > 88.7. v5 computes, with a = r_λ + r_ζ and d = r_γ:
- σ = e^{−Δt·a} directly;
- χ = r_ζ · Δt · e^{−Δt·min(a, d)} · φ₁(|a − d| · Δt), with φ₁(x) = −expm1(−x)/x (series below 10⁻⁴) evaluated only on non-negative arguments, where it lies in (0, 1];
- γ = e^{−Δt·d}; α = σ + χ (unchanged).
- This equals r_ζ(e^{−Δt d} − e^{−Δt a})/(a − d) for either sign of a − d (identity 22). No product of an overflowing and an underflowing factor remains; every factor is in [0, 1] except r_ζΔt, which is finite.
- **Test `s.long_gap`:** fp32, Δt ∈ {0.1 s, 1 h, 1 day, 30 days}, (a − d) of both signs and at a = d, against a 50-digit mpmath reference for values (relative 10⁻⁶ where the reference exceeds 10⁻³⁰, else absolute 10⁻³⁸) and for gradients by finite differences in fp64. Private check (checks.py (a), **not evidence**): at r_γ = 10⁻² s⁻¹, r_λ = r_ζ = 10⁻³ s⁻¹ and Δt = 1 day the old fp32 form gives NaN; the new one gives 0 in fp32 (correct underflow of 1.1·10⁻⁷⁶) and 1.124·10⁻⁷⁶ in fp64; at a = d the finite-difference gradients in a and d both equal the closed form −½ r_ζ Δt² e^{−Δt d}.
- **Audit of every other gap closed form in the code base** (from the where-lists of EH1–EI1 and the hosted files): C, cause, td and coupling decay by single exponentials e^{−Δt r}; vol and vol × td by e^{−Δt e^A/2S₀}; the chain uses `expm_fixed` (v5-6). S's χ was the only closed form with a difference of two rates in an exponent. `s.long_gap` is extended to every `forget` at Δt = 30 days (no NaN, no infinity, retention in [0, 1]).

**v5-2. vol × td: gain from the clocked evidence; the floor on the predictive variance; the bracket clock as an arm** (CCEI1 EI1-S1, which partly revises CCEH1's EH1-m3 advice that v4 had followed).
- **gain:** X = e^{Ā + u} Δt π^A with π^A = `td_evidence`(m, γ, ς, (1 − γ²)ω), i.e. **with φ^TD** (EH4-A's form). The Riccati fixed point κ(X) balances process noise against accumulated information and assumes independent noise per step; successive TD targets on a slow row share their bootstrap, so the information must carry the evidence clock, as it does in every C setting.
- **standardisation:** Z = (y − M̄_j) / √max(ŝ^A ⊘ (1 − κ_j), d̄²_g), with ŝ^A = (1 − γ²)ω + γ²Ŝ^A(k_t) the model noise (the bootstrap read's uncertainty included, EH4) and d̄²_g the row group's no-gradient running mean of δ² (v4-9's baseline, kept). **The floor now acts on the predictive variance, not on the noise inside (1 − κ).** Where the floor binds, E[Z²] = E[δ²]/d̄²_g ≈ 1, so the bracket's mean is 0 and A moves only when δ² departs from the row's own baseline (identity 23). Private check (checks.py (d), not evidence): with a calibrated model, v4's E[Z²] was 0.90, 0.50, 0.10 at κ = 0.1, 0.5, 0.9 and v5's is 1.000 at each.
- **level-3 clock:** line (2·tA) has **no φ^TD factor** in the main arm. With clocked X ≪ 1 on slow rows, κ(X) ≈ √X, so κ² ≈ X ∝ φ^TD already scales the bracket step by the evidence clock (the HGF scales its level-3 step by the level-2 gain). **`clock = bracket`** (φ^TD also on the bracket, v4's form) is a labelled arm under Rule A. v4's mis-standardised form is the test-only flag `za_floor = v4` (never trained).
- ς (content write) reads z_f; ς̃ (bracket) reads Z; one level code bounds both, each on its own innovation; c_ℓ = `vol_centre(level, sg(ν), form)` (v4-9, unchanged).
- **Tests:** `voltd.floor_unbiased` (a stationary row with the floor binding, κ ∈ {0.1, 0.5, 0.9}: mean bracket 0 ± 0.02 c_ℓ); `td.vol.bracket` in the switching-key case at γ ∈ {0.9, 0.999}, under `clock` both values; `td.vol.riccati` with clocked π.

**v5-3. The leave-one-out guard, sliced and built without rebuilding** (CCEI1 EI1-m1; CCEI2 EI1 minor 1).
- **The true buffer:** v4's stacked candidate matrices [n_bucket, J, J, J] fp64 at J = 10 and n_bucket = 910 × 64 are 466 MB, not the 47 MB v4 printed (CCEI2), and the LU factors double that inside the backward recompute.
- **Construction (no subtraction, no rebuild from inputs):** per packed row, sort the top-J slots by s_j; form R = Σ_{s ∉ top} Σ̄_s a_s a_sᵀ once (Σ̄ masked to 0 on the top slots; K·J² multiply-adds), and prefix and suffix sums P_{<j}, S_{>j} over the J top terms Σ̄_i a_i a_iᵀ (2J³). Then **B^{(−j)} = R + P_{<j} + S_{>j}**, a sum of positive semi-definite terms only (identity 24). Cost ≈ KJ² + 2J³ + J·J³/3 ≈ 1.8·10⁴ multiply-adds per packed row at J = 10, K = 128, against ≈ 1.3·10⁵ for J rebuilds (checks.py (c)).
- **Slicing:** the packed rows are processed in **8 row slices in sequence, each under its own activation checkpoint inside the step.** The transient is ≈ 0.23 GB fp64 per slice (stacked candidates, prefix and suffix, LU), in the forward and in the recompute, instead of ≈ 0.93 GB. The slices are the same arithmetic in a different order of rows, so values and gradients equal the unsliced guard bit for bit under deterministic algorithms (`num.loo_slices`).
- The selection, the safe denominator and the device minimum are v4-1's and v4-5's, unchanged; identity 15 (at most J flags per row) still fixes the shape.
- **Tests:** `num.loo_prefix` (prefix construction against rebuild-from-inputs and against a 50-digit reference, T26‴'s cases, tolerance as T26‴); `num.loo_slices`.

**v5-4. The read of cause × td through L** (CCEI1 EI1-m2). The between-cause deviations are fully correlated across channels within a cause, so Var_j(LA(τ)(M_j − Mq)) = Σ_j q_j(LA(τ)(M_j − Mq))^{⊙2}, which line (3·x) now displays. **Implementation:** L applied inside for the top 8 causes by q (≈ 8 × 4.5 k ≈ 36 k multiply-adds per horizon and seat, ≈ 80 k with A(τ)); the remaining causes' term by (L ⊙ L) on the per-channel squares, **labelled "diagonal through L on the remainder"**, with the remainder's q-mass logged (`causetd.read_tau_L`: equal to brute force when the remainder's mass is 0; the error bound printed otherwise). Identity 18 is restated as identity 18′.

**v5-5. Input validity: NaN-free channels before any filter, convolution, normaliser, tracker or target** (CCEI2 K3; the EJ brief's data fact).
- The loader gives f0 = NaN in unvoiced frames, the whole `voice` block NaN where the voice stream is missing or a frame has no voice hop, and `face_bs` zeros where no face is present (training/data/loader.py, read for shapes only).
- **`inputs.clean(raw, pop) → (f, v)`**, one function for every entrant (harness-owned; this file states the code base's contract): v = per-channel validity in [0, 1] (face channels: `face_present` share; f0: finite; other voice channels: finite; words: 1); f = where(v > 0, (raw − μ_pop)/s_pop, 0). It uses **where, never multiplication**, because NaN · 0 = NaN.
- **Every consumer reads (f, v), never raw:** `build_x`, the coupling's lag filters (EI3; validity-weighted form EJ2's), the event head's convolution (EI4, if hosted later), `lived` (bin means as validity-weighted means, m = presence × validity × K4 × `self_write`), the z_f normaliser's sums, the outlook, the trackers, the chain's z̄ and the momentum's mask m̄.
- **Tests:** `data.nan_free` (a synthetic stream with NaN f0, a missing voice block and no face: every state tensor and every gradient finite over 1,200 steps with gaps); `data.invalid_invariant` (replacing every invalid entry with an arbitrary finite value changes no output and no gradient bit for bit).

**v5-6. `expm_fixed`: a fixed-cost matrix exponential as a core primitive** (CCEI2 EI6-S1, asked of v5 by CCEI2 §6; CCEI1 EI6-m2).
- **For whom:** the chain's generator L (tridiagonal, Metzler, m × m per row group and slot), and any later setting whose gap step is a small matrix exponential. It is the reference for S's 2 × 2 lower-triangular step in `s.long_gap`.
- **Bounds (engineering, labelled like ν ≥ 1):** g·a_k, g·b̃_k, ℓ_k ≤ r_max = 20 s⁻¹ by a scaled sigmoid on the heads, so every column of L has absolute sum ≤ 5 r_max.
- **Form: uniformised Taylor with fixed squarings.** With s_i = max(0, ⌈log₂(5 r_max Δt_i)⌉), X = (Δt_i/2^{s_i}) L, c = max(−diag X) and N = X + cI ≥ 0: E₀ = e^{−c} Σ_{k ≤ d} N^k/k!, then s_i squarings. **Every term is non-negative, so nothing is subtracted** (identity 26): E stays entrywise non-negative and sub-stochastic at every stage.
- **Fixed cost and shape, no host sync:** s_i comes from Δt_i, which the host schedule knows. Ordinary frames (Δt = 0.1 s: s = 4) run the **fp32 path** (degree 8); any step whose batch contains a gap (s up to 24 at one day in training, 26 at a week, 32 at a year live) runs the **fp64 path** (degree 12, s_max = 24 in training) with `where(step < s_i, E @ E, E)` per stream, and casts to fp32 after. Two compiled variants, chosen per step by a host integer.
- **Why fp64 on gap steps:** squaring amplifies E₀'s relative rounding by up to 2^s. Private check (expm_check3.py, a Benna–Fusi ladder with ρ = 2√2 and a 3-day leak; **not evidence**): entrywise relative error against a 50-digit reference, fp32 path 1.9·10⁻⁶ at 0.1 s, 1.0·10⁻³ at 1 min, 5.7·10⁻² at 1 h and 0.42 at 1 day; fp64 path 4.9·10⁻¹⁵, 2.9·10⁻¹², 7.9·10⁻¹¹ and 1.4·10⁻⁹. No negative entry in any case.
- **Cost:** fp32 path (8 + 4) × m³ ≈ 2.6 k multiply-adds per matrix at m = 6, ≈ 4.6 M per frame for the chain's 1,792 matrices (EI6 booked 3.1 M for Padé); fp64 path ≈ 36 × 216 ≈ 7.8 k per matrix on gap steps only (≈ 3 % of steps carry a gap somewhere in a B = 64 batch). On a consumer card at 1/64 fp64 rate that is ≈ 0.6 GFLOP per gap step, under a millisecond; its backward saves the s intermediates (≈ 0.8 GB fp64 at B = 64, transient inside the per-step checkpoint).
- **Tests:** `expm.fixed` (against mpmath at Δt ∈ {0.1 s, 1 min, 1 h, 1 day}: fp32 path ≤ 10⁻⁵ at s ≤ 4, fp64 path ≤ 10⁻⁸ everywhere, entrywise on entries above 10⁻²⁰; non-negative; compiled shape fixed, no device-to-host copy); `expm.grad` (finite differences at 1 day, fp64); `expm.semigroup` (two half steps equal one step within 10⁻¹⁰ in fp64).

**v5-7. Certainty per write group in `second = coupling`** (CCEI1 EI3-S1; CCEI2 EI3 minor 1; EI3's own objection 1).
- **The defect it removes:** EI3's one Σ per bin, shared by 130 rows and downdated at full evidence while m multiplied only the innovation, gave rows written at m < 1 a shrunk, non-Bayesian gain and left rows at m = 0 overconfident (CCEI1: after 50 writes the unwritten row's factor 1 + xᵀΣx was 1.007 against the true 2.42).
- **Groups:** `cov_per = person` (two groups: her rows, his rows; the lean main arm for both critics) or `cov_per = group` (five: her rows; his rows × K4 group face, head, voice, words; exact for every K4 and `self_write` draw). Rule A chooses between them; EJ2 owns the choice of main arm.
- **Per-row gain, group downdate:** row r in group g uses the Bayesian scalar 1/((m_r π)⁻¹ + x̃ᵀΣ̄_g x̃), computed as m_rπ/(1 + m_rπ·lev_g) so that m_r = 0 gives exactly 0; Σ_g is downdated once at the group's evidence m̄_g π (m̄_g the group's mean write weight; no downdate at m̄_g = 0). Within a group whose rows share m, the lines are exactly per-row Kalman (identity 25). **Residual:** rows whose validity differs inside a group (f0 inside voice) still see Σ_g shrink at the group's evidence; `coupling.masked_coverage` logs the read's calibration on rows with m_r < m̄_g.
- **Reset only at a life's birth** (CCEI3 EI3 serious): `tree_where(inp.reset, …)` alone; a new partner never resets (Γ, Σ). New partners go through the `partner_maps` row, not drawn on Seamless and with no default (one state carried across partners, or per-partner states stored and restored by tag).
- **Numerics:** Σ in fp64 outside autocast, Γ in fp32 outside autocast, only the MLP in bf16 (CCEI2 EI3 minor 3; the boundary is in the forward pass, line 18).
- **Tests:** `coupling.group_kalman` (each group equals per-row Kalman with evidence m_gπ in fp64 to 10⁻¹²); `coupling.masked_coverage`; `coupling.ei3` (at `cov_per = bin` and binary m, EI3 as written bit for bit); `coupling.slot` (EI3's TE2: one-hot x̃, diagonal Σ, `pull_form = information` equals EH1-C/slot at J = 1); `coupling.reset_birth_only`; EI3's TE3–TE10 by name.

**v5-8. The chain hosted, with its momentum line masked and centred** (CCEI1 EI6-S1, EI6-m1; CCEI2 EI6-S1 and minors; CCEI3 EI6 minors).
- **Momentum input:** N_u[m̄ ⊙ (log(1 + z̄²) − c̃)], with m̄ the row's write mask (presence × validity × K4 × `self_write`; 0 on a gap step) and **c̃ a no-gradient running mean of log(1 + z̄²) over present rows per row group** (the decayed-sum primitive), not the Gaussian c_ℓ. On a gap step the input is exactly 0 and h decays by e^{−Δtλ_h} (identity 27). The level's cap still acts on z̄ through ς; c̃ is level-free (every present frame enters it, as v4-7's normaliser).
- **z̄** reads EI1's running normaliser ŝ (one object; CCEI2's join note), never a second copy.
- **Floor nesting:** the chain's uniform leak adds r_min to every level, stricter on level 1 than S's floor on r_γ alone; `chain.s_nest` is exact at floor none and reports the difference at each floor level (CCEI1 EI6-m1).
- **Exponential:** `expm_fixed` (v5-6), with the couplings bounded.
- **Labels:** `write_depth` ∈ {top, all, learned} is **a labelled sub-row of erasing or overlaying**, carried in v8's `cause_birth` one-hot for this entrant (erase ↔ all, overlay ↔ top with the overlay value unused, learned ↔ learned); "`top` approximates overlay (blend and return, not kept apart)". `drain_depth` ∈ {all, top} is **a labelled sub-row of `mourn.drains`**, live only, no slot, no default. Neither is a new operator question. The probes v and a are **"probes, not a valence"**, detached, logs only, and the only parameters trained by a non-harness loss (listed in the guard registry).
- **Tests:** EI6's TE1–TE14 by name, with `chain.gap_decays` (h after a one-day gap equals e^{−Δtλ_h}h bit for bit), `chain.s_nest` (EH1-S at m = 2, `readout = sum`, floor none: within 10⁻⁶ relative in fp32, since S now uses v5-1's closed form and the chain uses `expm_fixed`), `chain.mass` (mass conserved at pull off, floor none), and the gap-chunk gradient log (v5-12).

**v5-9. Memory: a reserved-memory rule with a B = 48 fallback** (CCEI2 K2 and EI1 minor 1).
- `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`;
- phase 0 logs `torch.cuda.max_memory_reserved` beside allocated, for every run type, on the actual card, after **pre-warming every shape** that varies: the four fp64 bucket sizes × the segment lengths in use, both `expm_fixed` paths, and the guard's slice size;
- **two-level checkpointing whenever single-level reserved exceeds 20 GiB; B = 48 whenever two-level reserved exceeds 21.5 GiB;** every L = 1,200 run is two-level regardless;
- the segment sizes are parameters of the checkpoint driver: `run_chunk(step, L, outer, inner)`, defaults 25 (single), 100/25 and 100/10 (two-level), and the chain's 50/7.
- This replaces v4's "20 GB allocated" line (the files' GB were 10⁹ bytes; the rule is in GiB of reserved memory). It changes no number in any line (identity 21).

**v5-10. Determinism of the bit-for-bit tests** (CCEI2 EI1 minor 3). `ring.segments`, `ckpt.two_level`, `compiled.eager`, `num.loo_slices` and `s.long_gap` run under `torch.use_deterministic_algorithms(True)` with `CUBLAS_WORKSPACE_CONFIG=:4096:8`, and the closing pool's scatter uses a sorted segment sum in those tests. Training runs with the fast kernels and a **drift check**: every 10,000 steps one 25-step segment of 4 streams is recomputed and compared with its forward at 10⁻⁶ relative; the result is logged per run type.

**v5-11. Identities 19 and 21 stated as tests** (CCEI1 EI1-m3): `ring.records_detached` (no ring record requires gradient; a record is data, read by heads recomputed at closing) and `ring.one_pass_per_chunk` (the backward of a stream's chunk completes before that stream's next chunk's forward: the generation counter is checked monotone between backward calls; no gradient accumulation across a stream's chunks).

**v5-12. Card timing in phase 0, and the budget in both hardware classes** (CCEI2 K1, EI1 minor 2). For every run type, phase 0 times one 1,000-step segment at the run's (B, L) on the home card after compile and warm-up, and records **κ_type = measured hours per epoch-equivalent ÷ the table's data-centre-class figure** (`perf.card`). Every budget in §5.4 is given in both columns; the cut trigger compares measured time against κ_type × the table (the trigger itself is the harness's). Gap-chunk gradient log: per slow head (rates, chain couplings and clock, coupling's pull a), the share of its gradient norm from chunks that contain a gap step (CCEI2 K4).

**v5-13. Encodings, signatures and names reconciled with harness v8** (CCEI2 EI1 minor 6; CCEI3 EI1 minors 3 and 4).
- **Sub-rows:** v5 proposes **{½, 1}**, so that 0 always means "not implemented" and `rows.u` can test it (CCEI2's proposal); v8 prints {0, 1}. Until harness v9 fixes one, `rows.u` maps v8's {0, 1} to v5's {½, 1} by row name and tests the round trip. [P-EJ6]
- **The overlay value** is v8's v = 0.5 + (log₁₀A_rel + 4)/8 ∈ [0.5, 1] (identical to v4's ½ + ½ z_A at A_min = 10⁻⁴), **plus v8's diagnostic cell, A_rel = 10⁻⁶ at v = 0.25**, reported beside the row, never a level (`cb.diag_equals_overlay_at_floor`).
- **`zf`:** v5 adopts v8's four-argument signature zf(f_raw, rp_fast, s2_epi_fast, w_alea); the running aleatoric part is `nrm.alea(scale)`, computed outside it; `zf_scale` ∈ {running, tracker, model} stays a calibration decision (v4-7).
- **vol × td:** the code path is the code base's (`second/voltd.py`); its lineage is EH4-A and EH1's (·tA), merged. v8's "EH4 owns" is reconciled as "the code base owns the code; EH4-A is its nesting arm".
- **Test names:** v8's registry names everywhere (§2.7 maps every v4 name).
- **`hold_stat`:** decided by fidelity (v4-11); **a level-dependent result keeps both values drawn, as EI2 §11.2 says**; a null keeps both drawn ½ / ½ too, labelled, rather than v4's engineering tie-break to `deviation` (CCEI3 EI1 minor 3).

**Standard primitives used by name:** EI1's list (sparsemax, softmax, log-softmax, LayerNorm, the stated MLP 566 → 576 → 512, fp64 LU, Cholesky, the per-step and two-level activation checkpoints, the padded row bucket, the `Pct` histogram, the segmented append-only buffer, the generation-stamped circular buffer, the no-gradient ratio of two decayed sums), plus `expm_fixed`, `inputs.clean`, prefix and suffix sums, and the coupling's lag filters (a stated linear recurrence).

### Identities behind the lines (each pinned by a named test)

EH1's identities 1–14 and EI1's 9′ and 15–21 hold; 18 is restated.

18′. **The read of cause × td at horizon τ** is the law of total variance: Σ_j q_j Var_j(LA(τ)y) + Σ_j q_j (LA(τ)(M_j − Mq))^{⊙2}. The within-cause term is (L ⊙ L)B(τ)Λ̃⁻¹q under channel-independent within-cause noise; the between-cause term is exact through A(τ) and L for the top 8 causes, and diagonal through L on the remainder (labelled; its mass logged).

22. **The stable two-rate step equals EF1's.** For a ≥ d: r_ζΔt e^{−Δtd}φ₁((a − d)Δt) = r_ζ(e^{−Δtd} − e^{−Δta})/(a − d) = γ r_ζ Δt φ₁(ρΔt). For a < d: r_ζΔt e^{−Δta}φ₁((d − a)Δt) = r_ζ(e^{−Δta} − e^{−Δtd})/(d − a), the same function. At a = d both one-sided derivatives equal −½ r_ζΔt²e^{−Δtd}, so any subgradient convention of min and |·| returns the true derivative (checks.py (a)).

23. **The floored predictive variance is unbiased where it binds.** With Z = δ/√max(ŝ/(1 − κ), d̄²) and d̄² a running mean of δ²: where the floor binds, E[Z²] = E[δ²]/d̄² → 1 at stationarity; where it does not and the model is calibrated, E[Z²] = 1. The bracket's mean (ς̃²E[Z²]-weighted) − c_ℓ is then 0 at every level by c_ℓ's definition. **The clock:** κ(X) = 2√X/(√X + √(X + 4)) = √X − X/2 + O(X^{3/2}), so κ² = X + O(X^{3/2}); with π^A carrying φ^TD, the bracket's step per frame is ∝ φ^TD on slow rows, ≈ one bracket per discount-length lived.

24. **B^{(−j)} = R + P_{<j} + S_{>j}** equals B with Σ̄_j set to 0, because B = Σ_s Σ̄_s a_s a_sᵀ over slots and the three sums partition the slots other than j. Each is a sum of positive semi-definite terms, so no cancellation occurs and the forward error of each entry is ≈ Kε relative; the solve's error is ε·cond(I + ΠB^{(−j)}), as for v4's rebuild.

25. **Per-group coupling equals per-row Kalman within a group.** For rows sharing m_g, the posterior MN(Γ_g, diag ω_g, Σ_g) with evidence m_gπ gives the gain Σ̄_g x̃/((m_gπ)⁻¹ + x̃ᵀΣ̄_g x̃) and the downdate of (2·k); ω cancels from the gain (EI3's identity 1). For a row with m_r ≠ m̄_g the mean step is the exact Kalman step given Σ̄_g; only Σ_g's downdate is at the group's evidence.

26. **`expm_fixed` is non-negative and sub-stochastic at every stage.** N = X + cI has non-negative entries (L is Metzler), so every Taylor term is non-negative; e^{−c}Σ_{k≤d}N^k/k! ≤ e^{−c}e^{N} = e^{X} entrywise, whose column sums are ≤ 1. Products of non-negative sub-stochastic matrices stay so. The truncation error is ≤ e^{−c}‖N‖^{d+1}/(d + 1)! ‖e^N‖ per scaled step with ‖N‖ ≤ 2 at the chosen s, and squaring amplifies relative rounding by ≤ 2^s, which is why gap steps take the fp64 path.

27. **The masked momentum decays exactly over a gap.** On a gap step m̄ = 0 and z̄ = 0, so the input is N_s·0 + N_u[0 ⊙ ·] = 0 and h_t = e^{−Δtλ_h}h_{t−1}. On present rows at stationarity, E[log(1 + z̄²) − c̃] = 0 by c̃'s definition, so absence and masking no longer move h by themselves.

28. **Validity makes every output independent of invalid raw values.** f = where(v > 0, ·, 0) and every consumer multiplies by v or a mask built from it after the where, so no arithmetic touches a raw invalid value (`data.invalid_invariant`).

### Nestings, exact by flags

EI1's table holds (EH1 v3 by `nest.eh1`; td-C/slot in td-C/delta; EH4-A; EH3 as written; the square of four corners). Added or changed:

| Arm | Flags | What it is | Test |
|---|---|---|---|
| **EI1 v4** | `za_floor = v4`, `clock = bracket`, `read_between = outer` (L ⊙ L on all causes), `guard_slices = 1`, `two_rate = ef1` (test only; NaN beyond its threshold) | EI1 v4 bit for bit wherever v4 was defined and finite | `nest.ei1` |
| **EI3 as written** | `second = coupling`, `cov_per = bin`, m ∈ {0, 1} | EI3's lines | `coupling.ei3` |
| **EH1-C/slot, J = 1** | coupling at one-hot x̃ (`key = simplex` at a vertex), `cov = diagonal`, `pull_form = information` | EH1-C/slot with one writer | `coupling.slot` |
| **EH1-S** | `second = chain`, m = 2, `readout = sum`, floor none, momentum off | EH1-S, within 10⁻⁶ in fp32 | `chain.s_nest` |
| **EI6 primary** | `second = chain`, momentum off | EI6's (1) and (3) | `chain.primary` |
| **the chain's v4-era momentum** | `mom_input = ei6` (unmasked, c_ℓ) | EI6's (2) as written; test only | `chain.ei6_momentum` |

---

## In words

- She keeps one map from "the lived context now" to "what each of us does over each of seven windows of the next minute", corrected as each window is lived; in the certainty setting she also knows how sure each entry is. This is EF1, EG1, EH1 and EI1, unchanged.
- **v5 changes what training can run safely, and adds two hosted states:**
  - **A day away no longer breaks the size setting.** The step that carries the elastic part across a gap is written so that no factor overflows, whichever of its two rates is faster.
  - **Changeability of outlooks now moves only when the outlook's surprises depart from that row's own usual size.** Before, a floor placed in the wrong spot drove every slow row's changeability to its minimum.
  - **Inputs are cleaned before anything integrates them:** a missing pitch or a missing voice stream is "not seen", never a number.
  - **Two new kinds of state run on the same code base:** who moves whom (slopes of each person's next moves on both people's recent movement, with their certainty kept per group of rows that are written together), and a chain under every association (content that sinks into slower levels and can return), each behind the same interface, tests and operator rows.
  - **It fits a 24 GB home card with stated headroom,** and every budget is given for that card as well as for a data-centre card.
- Nothing names a slot, a cause, a delay, a level, a timescale that matters, a situation or a feeling. Keys, causes, slopes, depths, discounts, gains, noise and retention are learned.

---

Designer EJ1, round EJ, 2026-12-21. Slot (op-round-EJ/00-brief.md, EJ1 row): **code base v5, frozen**, deepening EI1. Every item of the row is done: CCEI1 S1 (v5-2, identity 23) and S2 (v5-1, identity 22, `s.long_gap` at one day in fp32); CCEI1 m1–m3 (v5-3, v5-4, v5-11); CCEI2's minors 1–6 (v5-3, v5-9, v5-10, v5-12, §2.6, v5-13); EI6's fixed-cost exponential as a core primitive (v5-6); CCEI3's no-place list restored and the G labels corrected (§7, §8); input validity (v5-5); `second = coupling` with certainty per write group (v5-7) and `second = chain` (v5-8) behind the interface with tests and segment sizes as parameters (§2.6, v5-9); the budget in both hardware classes (§5.4). §13 answers every objection the three EI critics raised against EI1, with where each repair sits.

**Read:** the EJ brief (its Rules for a design followed as written); problem-core-operation.md (the 2026-12-21 decision); brief.md (Goal, Principles); report.md (the summary, the open list with its context notes through round EI, Report 134); critic-CCEI1, CCEI2 and CCEI3 in full; EI1 in full; EI3 (equations, where-list, shapes, forward pass, hosting, budget); EI6 (equations, where-list, memory, checklist, hosting, forward pass, tests); EI2 (§3.3, §6.4, §6.9–§6.11, §7, §9.1, §12 headings); EH1 §7.1 and §8.1; CCEF3's G1–G5 and CCEG3's H1–H3. training/data/README.md and training/data/loader.py were read for shapes and missing-value conventions only. **No data was opened. Nothing was trained, simulated or run on data.**

**Private checks** in /tmp/claude-0/EJ1/ (numpy, scipy, mpmath; **not evidence**; the text derives what each confirms): len.py (CCEH1's token script, unchanged) over the display blocks; checks.py ((a) the two-rate step at one hour and one day, fp32 and fp64, against a 60-digit reference, and its gradient at a = d; (c) the guard's buffer sizes and multiply-adds; (d) E[Z²] in vol × td under v4's and v5's floors); expm_check.py and expm_check3.py (`expm_fixed` against scipy and a 50-digit reference); arith.py (peaks, reserved estimates and headroom; budgets in both classes; squarings per gap).

---

## 1. Layout and memory structure

EF1 §1, EG1 §1, EH1 §1 and EI1 §1 are kept: rows, channels, groups, bins and widths; K = 128 and sparsemax keys; the pooled closing rule with C_max = 4 and the precomputed closing schedule; `lived` with (Y_clip, Y_raw, m, f); G_τ and the H1 path; ring records with the birth context, fp16, recomputed at closing; the segmented append-only block; `xr` in place with a generation counter; population-until-warm trackers; the running normalisers.

### 1.1 What v5 changes in storage

| Object | EI1 v4 | v5 | Why |
|---|---|---|---|
| input frame | raw features, NaN possible in `voice` | (f, v): clean channels and validity, [B, 2, 65] each | v5-5 |
| leave-one-out candidates | stacked [n_bucket, J, J, J] fp64 (466 MB at B = 64; printed as 47 MB) | 8 row slices, each checkpointed; ≈ 0.23 GB transient | v5-3 |
| coupling state (new) | — | Γ [B, 7, 130, 129] fp32; Σ [B, 7, n_g, 129, 129] fp64, n_g ∈ {1, 2, 5}; lag filters [B, 2, 16, 4]; ring field x at birth [B, L_seg, 129] | v5-7 |
| chain state (new) | — | U [B, m, 910, 128] fp32; h, h_w [B, 8]; c̃ [B, 14] no grad | v5-8 |
| `expm_fixed` buffers (chain) | — | fp32 path in place; fp64 path's s intermediates on gap steps, transient inside the per-step checkpoint | v5-6 |
| drift-check buffers | — | one 25-step segment of 4 streams, every 10,000 steps | v5-10 |

**Under `target = td` there is no ring.** Under `second = coupling` the ring carries one more field (x at birth); under `second = chain` none.

---

## 2. Code base structure

### 2.1 Modules (EI1's tree; changed files marked)

```
mapfamily/
  layout.py        Layout (EF1); Rows: bins | discounts
  inputs.py        clean(raw, pop) -> (f, v): z-scored, zero-filled by where, validity per channel        [new]
  ring.py          segmented block; birth contexts (fp16 before heads); x-at-birth field (coupling); xr in place
  schedule.py      Scheduler; host-side fp64 bucket and expm squarings per step; live twin                    [changed]
  lived.py         Lived: validity-weighted bin means; m = presence x validity x K4 x self_write             [changed]
  keys.py          sparsemax, softmax; Key: encoder | posterior | regressor (coupling's lag filters)          [changed]
  context.py       build_x(f, v, ...), build_xw; LN + MLP 566 -> 576 -> 512; heads
  singular.py      keep first | off | learned | dilute(l)
  levels.py        Pct: own once warm, population before; +inf sentinel
  norms.py         running ratio-of-sums normalisers; chain's c~; vol x td's d^2                              [changed]
  harness/td.py    td_evidence, err_var(per_hypothesis), zf (v8 signature), outlook                         [changed]
  expm.py          expm_fixed: uniformised Taylor + host-fixed squarings; fp32 | fp64 paths                    [new]
  writers.py       Target: lived | td
  hold.py, fidelity.py
  second/size.py   forget_S with the stable two-rate step (v5-1)                                             [changed]
  second/cert.py   kalman2 + cert_inc2; kalman_joint (fp64) + loo_guard (prefix construction, 8 slices)       [changed]
  second/cause.py  EH2's module + td path; read through L for the top 8 causes                                [changed]
  second/vol.py, second/spread.py
  second/voltd.py  clocked X; floor on the predictive variance; clock = bracket arm                           [changed]
  second/coupling.py   EI3's lines, Sigma per write group, fp64 outside autocast; reset at birth only        [new]
  second/chain.py      EI6's lines; expm_fixed; momentum masked and centred; probes detached                 [new]
  store/
  ckpt.py          run_chunk(step, L, outer, inner); single | two-level; reserved-memory rule; B=48 fallback  [changed]
  core.py          MapCore: map_step (pure)
  config.py        Flags; OperatorRows (harness v8, u in R^40); supported table; rows.no_place lint            [changed]
  recipe.py        draws, curriculum, K4 phase, pop snapshots, gate checks, phase 0 (card timing, memory)    [changed]
  tests/
```

### 2.2 Flags: arms the comparison chooses (one value per run)

EI1 §2.2's table is kept, except:

| Flag | Values (first is the code's starting value) | Chosen by |
|---|---|---|
| `clock` (vol × td) | none \| bracket | Rule A |
| `za_floor` (vol × td) | predictive \| model \| v4 | `predictive` against `model` by Rule A; `v4` **not an arm** (`nest.ei1` only) |
| `read_between` (cause × td) | top8 \| outer \| B | **not arms**: `outer` and `B` exist for `nest.ei1` and `causetd.eh3` |
| `two_rate` (S) | stable \| ef1 | **not an arm**: `ef1` for `nest.ei1` only |
| `guard_slices` | 8 \| 4 \| 1 | **memory, never loss** (identical numbers) |
| `cov_per` (coupling) | person \| group \| bin | Rule A between `person` and `group`; `bin` for `coupling.ei3` only |
| `cov`, `key`, `lag_basis`, `pull_form`, `aux_coupling` (coupling) | EI3's | Rule A, EI3's tie-breaks; `aux_coupling` reported, never adopted by loss (CCEI3 EI3 m3: one statement) |
| `m`, `readout`, `coupling_form`, `mom`, `mom_bias` (chain) | EI6's | Rule A, EI6's simplicity order |
| `mom_input` (chain) | masked \| ei6 | **not an arm**: `ei6` for `chain.ei6_momentum` only |
| `expm_path` | auto (fp32 at s ≤ 4, fp64 above) \| fp64 | engineering; `fp64` is the reference in tests |

**Not flags** (operator rows, drawn per stream): as EI1 §2.2, plus `write_depth` (a labelled sub-row of erasing or overlaying, in the `cause_birth` one-hot for the chain). **Not flags and not operator rows:** `hold_stat` (fidelity), `zf_scale` (calibration), the checkpoint structure, `guard_slices` and B (memory), `expm_path` (numerics).

### 2.3 Operator rows: harness v8's u ∈ ℝ⁴⁰

`OperatorRows` is imported from the harness; v5 keeps only its map from codes to parameters, tested by `rows.u`. **No code has a value chosen here.**

| Slot | v5's map |
|---|---|
| sub-row 1 | {½, 1} (v5-13): **C:** `hold_stat` {deviation ½, certainty 1} (implementation sub-row, by fidelity); **cause:** EH2's one statistic (0); **td family and vol × td:** own form {frame ½, outlook 1}; **cause × td:** {b̃, frame, outlook} at {⅓, ⅔, 1}, pending the cause slot's agreement; **S, vol, store, coupling, chain:** 0 |
| sub-row 2 | td-spread `keep_second`; vol and vol × td `keep_changeability` {lower ½, unchanged 1}; others 0 |
| `cause_birth` one-hot with value | cause, cause × td: learned / erase / overlay with v = 0.5 + (log₁₀A_rel + 4)/8, diagnostic cell v = 0.25; **chain: `write_depth`** learned ↔ learned, all ↔ erase, top ↔ overlay (value unused, set 0.5), labelled a sub-row of erasing or overlaying; coupling: 0 (not representable, labelled) |
| floor and pull | floor-on bit; log-rate code {0, 0.380, 1}; `keep_vs_floor` bit; pull-off bit (1 only with floor-on 0); every setting maps the pull-off bit through `pull_means` (coupling: a ≡ 1 on Γ; chain: π_pull = 0); pull off with floor > 0 raises |
| keep, K4, singular evening, store | as v8 |

**Coupling's map** (EI3 §7 item 2, kept): implements `self_write`, `k4_write` ×4, `k4_words_input`, the K4 one-hot, `k4_scope`, 1/ℓ and the learned bit, keep on / level / budget / criterion, `keep.decay` (ages only), the floor bit and code, `keep_vs_floor` (reaches only), the pull bit; **not implemented (zeros, reported):** hold, both sub-rows, `cause_birth`, the store slots. **Chain's map** (EI6): every slot S implements, plus `write_depth` as above; hold implemented.

**Never inputs:** `absence_clock` (acts through Δt); `partner_drain`, `drain_depth` and `partner_maps` (not drawn; live only); ϑ_N (no effect); the loader's pair-level turn labels (`who`, `floor`, `silence_kind`, `bc_a`, `bc_b`), which name situations (`rows.no_named_inputs`).

### 2.4 Tensors (EI1 §2.4, with these changes)

- inputs: f, v [B, 2, 65] fp32 (validity in [0, 1]);
- C at J_eff > 2: the guard per slice: [n_bucket/8, J, J, J] fp64 for the candidates, prefix and suffix, ≈ 58 MB each at J = 10, B = 64;
- coupling: Γ [B, 7, 130, 129] fp32 (30 MB at B = 64); Σ [B, 7, n_g, 129, 129] fp64 (60, 119 or 298 MB for n_g = 1, 2, 5); φ [B, 2, 16, 4]; ring x [B, L_seg, 129];
- chain: U [B, m, 910, 128] fp32 (179 MB at m = 6, B = 64); e^{ΔtL} [B, 14, 128, m, m] per step, not stored; h, h_w [B, 8]; c̃ [B, 14].

### 2.5 Forward pass (30 lines; every setting and flag)

```python
# B streams; seats 0 her, 1 him; rows (o,h,c) 2x7x65 (bins or discounts); K=128; J writers; sch: host schedule slice
def map_step(inp, sch, st, W, cfg):                                   # pure: (inputs, schedule, state) -> (reads, state)
    st = tree_where(inp.reset, W.init_state(), st)                    # a life's birth only; never a new partner (coupling incl.)
    Z2, ring, xr, kp, kw, E, rt, kb, wp, trk, nrm, aux = st           # aux: coupling filters | chain h, h_w, c~ ; None otherwise
    f, v = inputs.clean(inp.raw, W.pop)                               # [B,2,65] each; where-based; nothing below sees a NaN
    u = inp.u; lv = cfg.level(u); Tg = cfg.absence_clock(inp.dt, inp.gap, u)
    kap = trk.levels(lv, u, W.pop)                                    # own percentile once warm, population before, +inf if none
    H = W.hold(Z2, kap.h, cfg, u)                                     # hold bit; hold_stat in C; None where not implemented
    Zb = W.second.forget(Z2, Tg, rt, inp.gap, H, E * lv.learned, aux, sch.s_expm, cfg, u)  # S: stable two-rate; chain: expm_fixed
    rec = ring.gather(sch.pos) if cfg.target == 'lived' else None     # by (segment, offset)
    hr = W.closing_heads(rec, cfg, u) if rec is not None else None    # weights from the fp16 birth context (G1)
    x = W.build_x(f, v, inp, Zb, hr, sch, kp, kb, aux, u)             # [B,2,566(+8 chain h)]
    with autocast(bf16): hd = W.heads(W.mlp(LN(x)))                   # the only bf16 region; state arithmetic stays fp32/fp64
    hw = tree_where(cfg.strict(u), W.heads(W.mlp(LN(W.build_xw(f, v, inp, Zb, hr, sch, kw, aux, u)))), hd) if cfg.k4_phase else hd
    wr = W.target.writers(hr, sch, Zb, hd, hw, wp, ring, Tg, f, v, cfg, u)  # m = presence x validity x K4 x self_write
    zs = td.zf(f, W.second.fast_ref(Zb, wp), W.second.fast_epi(Zb, wp), nrm.alea(cfg.zf_scale)) if cfg.target == 'td' else wr.z_raw
    zo = td.outlook(Zb, wp, hd, nrm) if cfg.target == 'td' else None  # keep side only
    wr = W.sing.apply(wr, zs, zo, kap, lv, cfg, u)                    # keep test first; else off | learned | dilute
    Z1, E = W.second.write(Zb, wr, H, cfg, u, sch.bucket)             # cert: sliced guard; voltd: clocked X; coupling: Sigma_g (fp64)
    aux = W.second.aux_step(aux, f, v, wr, Tg, nrm, lv, cfg, u)       # coupling: lag filters; chain: masked, centred momentum (2·ch)
    k, q = W.key.read_key(hd, Z1, aux, cfg, u)                        # encoder | posterior | regressor (private: guard)
    o, va, rho2, kb = W.read(Z1, k, ring, hd, inp, cfg, u)            # line (3) of the setting
    r = cat(W.Pi[0](o), W.Pi[1](rho2), W.Pi[2](W.second.mread(Z1, q)), W.Pk(kb), hd.c, -1)
    if cfg.target == 'lived':
        ring = W.second.update_fields(ring.append(sch.head, ctx=(hd.c16, hw.c16), x=W.key.x_birth(aux), tag=u.partner), sch, wr, cfg)
    xr = xr.write_inplace(hd.k, inp.step, Tg) if cfg.key_ring else xr # generation-stamped; no grad
    trk, nrm = trk.update(W.second.stats(Z2, wr, H, zs, zo, cfg), u), nrm.update(zs, zo, wr, aux, Tg)   # no grad, after the write
    st1 = (Z1, ring, xr, k, sparsemax(hw.l / W.T), E, W.rates(hd, cfg, u), kb, hw.wlog, trk, nrm, aux)
    mu, var = W.rows.h1(o, va, inp.tau_emb)                           # G_tau on bins; A(tau), B(tau) on discounts
    return (r, mu, var), st1
```

**The helpers that changed** (shapes asserted in `shapes.all`):

```python
def two_rate(rl, rz, rg, dt):                                         # v5-1: S's gap step, no overflow for either sign
    a, d = rl + rz, rg
    return exp(-dt * a), rz * dt * exp(-dt * minimum(a, d)) * phi1(abs(a - d) * dt), exp(-dt * d)   # sigma, chi, gamma

def expm_fixed(L, dt, s, path):                                       # v5-6: s from the host schedule; L Metzler, bounded
    X = (dt / 2.0 ** s)[..., None, None] * L.to(path.dtype); c = (-X.diagonal(dim1=-2, dim2=-1)).amax(-1).clamp_min(0)
    N = X + c[..., None, None] * eye_like(X); T = eye_like(X); P = eye_like(X)
    for k in range(1, path.degree + 1): P = P @ N / k; T = T + P       # non-negative terms only
    Ex = exp(-c)[..., None, None] * T
    for i in range(path.s_max): Ex = where((i < s)[..., None, None], Ex @ Ex, Ex)   # fixed count; per-stream mask
    return Ex.float()

def loo_guard(S, A64, p, top, slices=8):                              # v5-3: B^(-j) = R + P_<j + S_>j, in row slices
    out = []
    for sl in row_slices(S.shape[0], slices):
        out.append(checkpoint(lambda S_, A_, p_, t_: loo_slice(S_, A_, p_, t_), S[sl], A64[sl], p[sl], top[sl]))
    return cat(out, 0)                                                # loo_slice: R once; prefix/suffix over top-J; J LU solves

def coupling_write(Gb, Sb, xt, e, m, pi, grp):                        # (1·k), (2·k): per-row gain, per-group downdate; fp64 Sigma
    Sx = einsum('bhgij,bhj->bhgi', Sb, xt.double()); lev = (xt.double()[:, :, None] * Sx).sum(-1)   # [B,7,n_g]
    mp = (m * pi[..., None]).double(); lev_r = lev.gather(2, grp.expand_as(mp))                       # row r -> its group g
    gain = mp / (1 + mp * lev_r)                                                                       # exactly 0 at m_r = 0
    Gam = Gb + (gain * e.double())[..., None].float() * Sx.gather(2, grp_idx(grp, Sx)).float()
    pg = (group_mean(m, grp) * pi[..., None]).double()                                                 # m_bar_g * pi
    Sig = sym(Sb - pg[..., None, None] * Sx[..., :, None] * Sx[..., None, :] / (1 + pg * lev)[..., None, None])
    return Gam, Sig

def momentum(h, zbar, mbar, ctil, Tg, W):                             # (2·ch): zero input on gap steps and masked rows
    d = exp(-Tg[:, None] * W.lam_h)
    return d * h + (1 - d) * (zbar @ W.Ns.T + (mbar * (log1p(zbar * zbar) - ctil)) @ W.Nu.T)
```

**Notes on the pass.**
- Every Python branch is on a run-level flag or a host integer (`sch.bucket`, `sch.s_expm`); per-stream choices go through `tree_where` or masks (H4).
- **Compiled variants captured in phase 0:** the four fp64 bucket sizes × each segment length in use, the two `expm_fixed` paths, and the guard's slice size (CCEI2 EI1 minor 5).
- `nrm.update` adds every present frame at every level (v4-7); the chain's c̃ is updated there, after the read, from present rows only.
- **The autocast boundary** is one line (line 12): Γ, Σ, U, M, Λ and every closed form run outside it.

### 2.6 The hosted settings' interface, and the supported combinations

EI1 §2.6's protocols are kept (`Second`, `Target`, `Rows`, `Key`, `stats`, `centre`, `table_dtype`, `fast_ref`, `fast_epi`, `pull_means`). Added to `Second`: `aux_step(aux, f, v, wr, Tg, nrm, lv, cfg, u)` (a module's own small recurrent state outside the map: the coupling's filters, the chain's momentum), `ckpt_sizes()` (the module's preferred (outer, inner); the driver takes them as parameters) and `u_map()` (its `rows.u` map). Added to `Key`: `regressor` and `x_birth`.

| Setting | `second` | `target` | `rows` | `write_form` | `key` | Lines | Store | Hold | Checkpoint (B = 64, L = 600) |
|---|---|---|---|---|---|---|---|---|---|
| EF1-S, S/slot | size | lived | bins | delta, slot | encoder | (1S), (2S), (3) | off, on | deviation | single 25 |
| EF1-C, C/slot | cert | lived | bins | delta, slot | encoder | (1C), (2C), (3) | off, on | deviation or certainty | single 25; A0 two-level 100/25 |
| EH2 | cause | lived | bins | (slot) | posterior | (1·c)–(3·c) | off | implemented | two-level 100/25 |
| EH5-V | vol | lived | bins | (slot) | encoder | (1·v)–(3·v) | off | implemented | single 25 |
| EH4-V | spread | td | discounts | (slot) | encoder | (1·t)–(3·t) | — | implemented | single 25 |
| EH4-C (td-C/slot) | cert | td | discounts | slot | encoder | (1·tC)–(3·tC) | — | implemented | single 25 |
| td-C/delta | cert | td | discounts | delta | encoder | (1C), (2C), (3·tC) | — | deviation | single 25 |
| vol × td | vol | td | discounts | (slot) | encoder | (1·tA)–(3·tA) | — | not implemented (maps to 0) | single 25 |
| cause × td (EH3) | cause | td | discounts | (natural) | posterior | (1·x)–(3·x) | — | implemented | single 25 |
| **coupling (EI3)** (new) | coupling | lived | bins | (rank 1) | regressor (or simplex, the nesting) | (1·k)–(3·k) | refused | not implemented (maps to 0) | single 25 at `cov_per` ∈ {bin, person}; two-level 100/25 at `group` |
| **chain (EI6)** (new) | chain | lived | bins | (delta) | encoder | (1·ch), (2·ch), (3) | off; on as an arm (replays write like late writers, S's A8 form) | implemented | **two-level 50/7** (m = 6, 8) |
| N1 nestings | spread or cert | lived | bins | slot | encoder | as EH4 | — | as above | single 25 |

Every L = 1,200 run is two-level (100/10; chain 100/7). The reserved-memory rule (v5-9) overrides any row.

### 2.7 The test-name table (v8's registry names; v4 names mapped)

| v5 / v8 name | Content | Was (EI1 v4) |
|---|---|---|
| `td.rate`, `td.same_object`, `td.errvar.calib`, `td.zf.switching`, `td.zf.ar1`, `td.zf.scale`, `td.zf.rowlocal`, `td.nest.n1c`, `td.vol.riccati`, `td.keyroute`, `td.compiled_eq_eager` | as v8 §9.1 | `td.rate`, `td.same_object`, `td.errvar` + `td.errvar_hyp`, `zf.switch`, `zf.ar1`, `zf.iid`, `zf.rowlocal`, `tdC.nest_slot`, `voltd.offline`, `keyroute.jvp`, `compiled.eager` |
| `td.vol.bracket` | mean (ς̃Z)² − c_ℓ = 0 at every level; switching key at γ ∈ {0.9, 0.999}; under `clock` none and bracket | `voltd.bracket` |
| **`voltd.floor_unbiased`** (new) | a stationary row with the floor binding, κ ∈ {0.1, 0.5, 0.9}: mean bracket 0 ± 0.02 c_ℓ | — |
| **`s.long_gap`** (new) | v5-1's cases in fp32 against mpmath, values and gradients; every `forget` finite at 30 days | — |
| `num.T26‴`, **`num.loo_prefix`**, **`num.loo_slices`** (new) | T26‴ as v4; prefix construction against rebuild and 50 digits; sliced = unsliced bit for bit (deterministic) | `cert.loo_guard` |
| `num.*` others | T26″, T26′, T27′, T28″, T56, C26, C8′/TX10 | `cert.fp64_B`, `cert.j2_fp32`, `cert.store_rows`, `cert.tiny_writers`, `cert.buckets` |
| `perf.no_sync`, **`perf.card`** (new) | no device-to-host copy in a compiled store-on or gap segment; κ_type per run type | `cert.no_sync` |
| `centre.quadrature`, `centre.mean_zero` | as v8 | `vol.centre` |
| `guard.no_external_input`, `guard.consumers`, `guard.probe_grad_zero`, `guard.no_counterfactual_key`, `guard.no_counterfactual_code`, `guard.no_altered_passes` (R1–R6), **`guard.coupling`, `guard.chain`** (new routes, §8.3) | as v8 §6.9, extended | `guard.doors` |
| `g1.*` | T40′, `g1.regrad_bitwise`, `g1.lr_dependence`; **coupling's TE5; chain's TE9** | `g1.recompute`, `ring.birth_ctx` |
| `ring.segments`, `ckpt.two_level` (deterministic), **`ring.records_detached`, `ring.one_pass_per_chunk`** (new) | identities 19, 21 and their conditions | `ring.segments`, `ckpt.two_level` |
| `mem.long_run`, **`mem.reserved`** (new) | one L = 1,200 chunk per run type in the K4 phase; reserved and allocated peaks after pre-warming; the rule of v5-9 | `mem.phase0` |
| `xr.generation`, `trk.*`, `hold.*`, `hold.fidelity`, `floor.*`, `pull.*`, `rows.*`, `cb.*`, `k4.*`, `carry.reset_pass` | as v8 | as v4 |
| **`rows.no_place`** (new) | a lint: no switch on the no-place list (§8.2) has a config entry, a slot, a flag or a code path in the code base | — |
| **`data.nan_free`, `data.invalid_invariant`** (new) | v5-5 | — |
| **`expm.fixed`, `expm.grad`, `expm.semigroup`** (new) | v5-6 | — |
| **`coupling.*`** (new): `group_kalman`, `masked_coverage`, `ei3`, `slot`, `reset_birth_only`, TE3–TE10 by EI3's names | v5-7 | — |
| **`chain.*`** (new): `s_nest`, `primary`, `gap_decays`, `mass`, `ei6_momentum`, TE2–TE14 by EI6's names | v5-8 | — |
| **`det.drift`** (new) | the training-time drift check of v5-10 | — |
| `causetd.*`, **`causetd.read_tau_L`** | TX1–TX27; the read through L (v5-4) | `causetd.read_tau` |
| `outlook.keymotion`, `zf.level_free`, `tdC.delta`, `nest.ei1`, `voltd.eh4`, `causetd.eh3`, `causetd.corner_*` | as v4; `nest.ei1` replaces `nest.eh1` (which it contains) | as v4 |

### 2.8 Unit tests

**Nothing trains until every test of §2.7 passes**, on the home card, in phase 0. Code tests on synthetic tensors, not experiments.

---

## 3. Shapes, parameters, cost and memory

### 3.1 Parameters

| Setting | Learned parameters | Change against EI1 v4 |
|---|---|---|
| S (store off) | 0.97 M | none |
| C (store off or on) | 1.02 M | none |
| td-spread, td-C/slot, td-C/delta | 0.95–1.0 M | none |
| vol, vol × td | 1.0–1.05 M | none (the clock arm and the floor have no parameter) |
| cause; cause × td | 1.06 M; 1.07 M | none |
| **coupling (EI3 hosted)** | **≈ 0.70 M** at EH1's MLP width; ≈ 1.02 M at the equal-parameter width (EI3's counts: P 16 × 65, Γ₀ swap-tied ≈ 58.7 k, Σ₀ ≈ 1.2 k, ω 910, rate and evidence heads ≈ 7.2 k, Π ≈ 6.3 k, L 4.6 k, the MLP); Σ per group adds no parameter | new |
| **chain (EI6 hosted)** | **≈ 1.26 M** (m = 6), ≈ 1.28 M with momentum (+19.6 k); m = 4 / 8: 1.16 / 1.40 M | new; r_max bounds add none |

Every normaliser, tracker, population table, c̃ and provenance sum is a no-gradient buffer.

### 3.2 Compute per frame (both seats, B = 1, forward; multiply-adds)

- S and C: EI1's 3.8–5.9 M. **The guard's real cost** (CCEI1 EI1-m1): with the prefix construction ≈ 1.8·10⁴ per packed row instead of ≈ 1.3·10⁵ for J rebuilds; at the typical packed share (≤ 0.4 of rows at closing frames, 0 elsewhere) ≈ 0.4 M fp64 per closing frame on the store-on runs, ≈ 0.15 M averaged.
- cause × td's read: ≈ 0.25 M per horizon (EI1) plus ≈ 80 k per horizon and seat for the top 8 causes through L.
- vol × td: unchanged (the clock moves from line (2·tA) into π).
- **coupling:** ≈ 1.9–2.2 M (EI3); Σ per person doubles the fp64 pull and downdate (+≈ 0.35 M), per group ×5 (+≈ 1.4 M).
- **chain:** EI6's 13–15.5 M, with `expm_fixed`'s fp32 path at ≈ 4.6 M in place of 3.1 M: **≈ 15–17 M**, ≈ 0.34 GFLOP/s at 10 Hz live; gap steps add the fp64 path (≈ 14 M fp64 at m = 6, once per gap).
- Range across settings: **1.9–17 M per frame**; every setting is far inside a live 10-Hz budget on the Mac.

### 3.3 Memory: peaks and headroom on a 24 GB home card

**Per stream and per boundary** (EI1's figures kept; private arithmetic, **not evidence**): map state and tables 0.93 MB per stream; the guard's slice ≈ 0.23 GB transient; coupling Σ 60 / 119 / 298 MB per boundary at B = 64 for n_g = 1 / 2 / 5, Γ 30 MB; chain U 179 MB per boundary at m = 6.

**The card:** a 24 GB card holds 24 GiB; the CUDA context and a display leave ≈ 22.5 GiB (display attached) to 23.5 GiB (headless) to the allocator. The files' peaks are in GB (10⁹ bytes); below they are in GiB. **Reserved** is estimated as allocated × 1.05–1.15 (fragmentation with `expandable_segments` and pre-warmed shapes; an assumption, replaced in phase 0 by `mem.reserved`).

| Run (B, L; structure) | Allocated, v5 (GiB) | Reserved, est. (GiB) | Headroom on the card (GiB) |
|---|---|---|---|
| S (64, 600; single) | 10.2 | 10.8–11.8 | 10.7–12.7 |
| C, store off / on (64, 600; single) | 11.4–15.6 | 11.9–17.9 | 4.6–11.6 |
| C in the K4 phase | 11.6–15.7 | 12.1–18.1 | 4.4–11.4 |
| td family, vol × td (single) | 8.9–12.1 | 9.4–13.9 | 8.6–14.1 |
| **A0 (64, 600; two-level 100/25)** | **16.0–18.3** | **16.8–21.1** | **1.4–6.7** |
| A0 in the K4 phase (48; two-level) | 14.0–17.7 | 14.7–20.4 | 2.1–8.8 |
| A0 long (48, 1,208; two-level 100/10) | 15.5–16.9 | 16.2–19.4 | 3.1–7.3 |
| S / EB1 long (64, 1,200; two-level) | 11.2–13.0 | 11.7–15.0 | 7.5–11.8 |
| cause (EH2; two-level) | 13.7–15.6 | 14.4–17.9 | 4.6–9.1 |
| cause × td (single) | 10.8–13.6 | 11.3–15.6 | 6.9–12.2 |
| vol (`xr` in place; single) | 11.5–16.2 | 12.1–18.6 | 3.9–11.4 |
| **coupling, `cov_per = person` (64, 600; single)** | 9.8–13.0 | 10.3–15.0 | 7.5–13.2 |
| coupling, `cov_per = group` (two-level 100/25) | 10.7–14.0 | 11.2–16.1 | 6.4–12.3 |
| **chain m = 6 (64, 600; two-level 50/7)** | 11.2–13.0 | 11.7–15.0 | 7.5–11.8 |
| chain m = 8 (two-level 50/7) | 13.0–15.8 | 13.7–18.2 | 4.3–9.8 |
| **maximum** | **A0 at 18.3** | **21.1** | **≥ 1.4 with a display; ≥ 2.4 headless** |

- **The sliced guard returns ≈ 0.65 GiB on every store-on run** (v4's true transient ≈ 0.93 GB, against ≈ 0.25 GB sliced); the table above includes it.
- **The rule (v5-9) acts at A0:** if `mem.reserved` reports two-level reserved above 21.5 GiB, A0 runs at B = 48, whose reserved estimate is 14.7–20.4 GiB (headroom ≥ 2.1 GiB). No other run type comes within 3.9 GiB of the card's limit at its upper estimate.
- **The peak transient of a gap step in the chain** (the fp64 path's intermediates, ≈ 0.8 GB) sits inside the per-step checkpoint of a 7-step inner segment and is included in the chain's upper figure.
- 40 GB and 80 GB cards hold every run at B = 64 with single-level checkpointing except the L = 1,200 runs, which stay two-level by rule.

---

## 4. Training data and objective

- **Data:** the Seamless Interaction train split, 100-ms windows of both people, as harness v8's loader provides them: per window both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`)), `face_present`, the window's Δt and gap flags, the reset at a life's start; lives of 4–40 chained interactions with gaps from the harness's law (0 with p = 0.1, else log-uniform on 10 s – 1 day); validation and test on the harness's split with `eval_disjoint`. Similar real dyadic data could enter only through the same feature pipeline; none is booked. **No data was opened for this file.**
- **Input validity (v5-5):** every channel is cleaned before any filter, convolution, normaliser or target; invalid frames are "not seen" (m = 0 on that channel), never zero-valued observations.
- **Objective:** harness v8's L_total, unchanged, on every setting: the per-horizon Gaussian negative log-likelihood of both people's future features over the seven windows (μ, σ² from line (3) of the setting), the VIB term, the K4 terms with shares (0.4, 0.2, 0.4) and the word clause at factor 1, (iii)'s two labelled forms, and nothing else.
  - **No objective term rewards his expressions.** His future features are forecast targets with her own; no term rewards any change in what he expresses; no coupling strength, depth, momentum or certainty is a loss target.
  - TD settings learn their discount rows from the same loss through A(τ), B(τ); the TD target is a write-side quantity under stop-gradient.
  - The chain's probes v and a are trained only by their own probe losses on stop-gradient h; they reach no module and no objective term (`guard.probe_grad_zero`).
- **Why this objective makes the state carry what brief.md's Principles ask** (EI1's argument, extended to the two new states): the only path from a pair's earlier history to a forecast now, beyond the context MLP's recent window, is the second state. A likelihood over 0.1–60-s horizons, after gaps of up to a day and across chained interactions, pays the map for holding this pair's own regularities where the population's W₀ predicts worse (Principle 2: structure learned, nothing named); pays certainty for being calibrated (the read's variance); pays the coupling for slopes of one person's next moves on the other's recent movement where they predict (the brief's open problem of two models coupled as one dyadic system; Principle 3's weak form: both people in one learned projection); pays the chain for content that outlasts its cause where old regularities return (multiple timescales, from reflex to temperament). Principle 6 holds because nothing is maximised: every quantity is a forecast of both people, scored symmetrically.
- **What is learned across gaps, and how** (the EJ brief's data fact; CCEI2 K4). State is carried and detached across 60-s chunks (L = 600); a gap is one step inside a chunk.
  - **Forgetting rates at a gap step** receive gradient from all content carried into the chunk: the carried values are detached, but the decay applied to them at the gap step is a differentiable function of the rates (∂ℓ/∂r = ∂ℓ/∂M_t · ∂M_t/∂r with M_{t−1} a constant). So retention over a gap is learned from everything she holds when the gap comes, not only from the chunk's own writes.
  - **The write side** (keys, gains, evidence, depth, the chain's clock) is credited for what survives a gap only through writes made in the same chunk before the gap: ≤ 60 s of material (≈ 30 s on average; ≤ 120 s in the L = 1,200 long runs). About one chunk in four contains a gap step.
  - **Consequences stated:** what is written for the long run is learned from what was written in the last minute before an absence; slow rates beyond a day (the chain's deepest levels, the floor's 1-per-week level) are "initialisation, plus floor row, plus ≤ 120 s of pre-gap credit", labelled so; the L = 1,200 run is the decisive run for any claim about content older than one minute; the gap-chunk gradient share is logged per slow head (v5-12).

---

## 5. Recipe, gate, budget and rules

### 5.1 Recipe (EI1 §5.1 kept; changes)

1. **Phase 0 (≈ 0.6–1.2 GPU-hours on the home card):** every test of §2.7 on the actual card; `mem.reserved` per run type after pre-warming every varying shape; `perf.card` (κ_type per run type from a 1,000-step segment); the fp64 LU and `expm_fixed` timing; the deterministic bit-for-bit tests.
2. **Curriculum (first 15 %):** operator rows drawn without keep codes; trackers fill; the first population snapshot at 10 %.
3. **Main phase:** keep codes and every operator row drawn per stream (v8's draws); `hold_stat` ½ / ½ where hold is on; the coupling's `cov_per` and the chain's `write_depth` as their files and v8 draw them.
4. **The K4 phase:** as v8.
5. **Optimiser and precision:** AdamW, the harness's schedule; bf16 only inside the MLP (line 12 of the pass); fp32 state; fp64 where the where-list says so (C's packed rows, the coupling's Σ, `expm_fixed`'s gap path); clipping at the harness's norm; B = 64 (48 by the memory rule), L = 600 (long runs 1,200).

### 5.2 The gate (20 % of a full run, every supported setting)

As EI1 §5.2, with:
- **alive:** no NaN or infinity anywhere, **including over the gap steps** (S at one day is the case v4 would fail); the device denominator minimum > 0; ν ≥ 1; τ₁ ≤ 0.3 s; the chain's couplings within r_max (the share at the bound logged);
- **vol × td:** the bracket's mean per row group under `clock` none and bracket; `za_floor` predictive against model under Rule A;
- **coupling:** `coupling.masked_coverage` on the held-out stream (mean z² on rows with m_r < m̄_g); `cov_per` person against group under Rule A;
- **chain:** the gap-decay check on held-out gaps; the momentum's mean input per row group ≈ 0 (c̃ working);
- the measured reserved peak against §3.3, and κ_type against §5.4.

### 5.3 Baselines

The harness's: A0, A4 / A4′, A1 / A1′, A8, EB1's no-map reader, GRU and LSTM of matched size, S4D-style and Mamba-style SSMs of matched size, linear attention and DeltaNet / gated delta (the GDN nesting, exact by flags), the persistence and per-stream mean forecasters. **For the coupling:** EH1-C at equal parameters (its booked C runs), the 0.70 M arm, the static population local projection (gain 0). **For the chain:** EH1-S (its nesting), EH1-S at matched parameters, the Foster-positive diagonal map at the same m. Every entrant and baseline sees the same data, loss and operator-row draws.

### 5.4 Budget in both hardware classes (GPU-hours; private arithmetic, not evidence)

**Data-centre class** = A100-80G-class hours, as every earlier file. **Home card** = one 24 GB consumer card (RTX 3090/4090 class): **× 1.3–2.0** (CCEI2's estimate from memory bandwidth, ≈ 0.94–1.0 TB/s against ≈ 2.0 TB/s; these entrants are state-traffic- and launch-bound), replaced per run type by the measured κ_type after phase 0. Store-on run types may exceed × 2.0 on cards with fp64 at 1/64 of fp32; `perf.card` measures it.

| Item | Data-centre class: range (central) | Home card: central × 1.3–2.0 | Home card: full span |
|---|---|---|---|
| **P1, this code base's own runs (v4's 38.0–69.5, central 54)** | | | |
| + phase-0 card timing, memory pre-warm, deterministic tests | +0.3–0.6 | | |
| + sliced guard on store-on runs (8 sequential slices; +2–4 % of their step) | +0.3–0.8 | | |
| + vol × td's `clock` arm at the gate | +0.2–0.4 | | |
| + long-gap, `expm_fixed` and data tests | +0.1–0.2 | | |
| **P1 v5 total** | **38.9–71.5 (55)** | **72–110** | **51–143** |
| **coupling hosted (EI3's full set; +4 % for Σ per person)** | 23.9–43.7 (33) | 43–67 | 31–87 |
| coupling lean set | 16.6–28.1 (22) | 28–44 | 22–56 |
| **chain hosted (EI6 re-priced by CCEI2 with the exponential's contingency)** | 40–80 (59) | 77–118 | 52–160 |
| chain lean set | 23–46 (33) | 43–66 | 30–92 |
| **first wave (CCEI2's set: harness, evaluation, P1, EH2, EH4's C pair, EH3, the new-field gates), with P1 v5** | **≈ 119–222 (≈ 170)** | **≈ 222–341 (≈ 9–14 days)** | 155–444 |
| store tier, if its gate fires | +22.5–41.0 (32) | +41–64 | +29–82 |

- **This file's own runs take ≈ 3–4.6 days on the home card at the centre** (≈ 2.3 days on a data-centre card).
- The coupling's and the chain's budgets are their owners' (EJ2's and EJ5's) to re-price; the figures above are EI3's and CCEI2's, with v5's changes (Σ per person; the fixed-cost exponential's fp64 path, inside CCEI2's 10–20 % contingency) noted.
- Which sets are run and which are cut is the harness's (EJ6's) and the operator's; nothing here chooses.

### 5.5 Rules

EI1 §5.5's rules 1–11 are kept, with three changes:
- **Rule 4 (z_f by calibration)** and **rule 5 (checkpoint structure by memory)** extend to `guard_slices`, B (the reserved-memory rule) and `expm_path` (numerics): never chosen by loss.
- **Rule 11 (`hold_stat` by fidelity):** a level-dependent winner or a null keeps both values drawn ½ / ½, labelled (EI2 §11.2); v4's engineering tie-break is withdrawn.
- **New rule 12:** nothing trains on the home card until `mem.reserved` and `perf.card` have run there; every budget quoted after phase 0 is in measured κ_type × the data-centre table.

### 5.6 Logs (added to EI1's)

The flagged-slot count and the device minimum per slice; the reserved and allocated peaks per run type; κ_type; the drift check; the gap-chunk gradient share per slow head; the bracket mean per row group under each `clock`; `coupling.masked_coverage`; the share of the chain's couplings at r_max; the `expm_fixed` path counts; the momentum's mean input per row group; **the rate-response log (H1) at every singular-evening level in every setting, the coupling and the chain included** (CCEI3 EI3 m2, EI6 m5), with `rate_input = masked` reported per level; **the chain's h-to-later-plasticity coupling beside H1** (CCEI3 EI6 m4); the remainder q-mass in cause × td's read.

---

## 6. Comparison with existing operations

| Operation | What it keeps | Where this code base agrees | Where it differs |
|---|---|---|---|
| **Attention** | every past token, read by similarity | the store's read is attention over stored records | the map, the coupling and the chain are fixed-size states written online; past moments are forgotten unless kept; reads carry a variance; cost per frame is constant |
| **SSMs (S4, S4D, Mamba)** | a linear state with learned, input-dependent decay | every forgetting is an exact-in-Δt learned decay; the chain for fixed couplings is a positive diagonal SSM in Cauer form, and `expm_fixed` is its zero-order hold | the state is a key-addressed table written by error correction; certainty, causes, changeability, a joint covariance of slopes and a time-varying transfer between levels are second states an SSM does not carry |
| **Linear attention, fast weights, DeltaNet, gated delta, Longhorn** | an associative matrix written by outer products | (1S) is a gated delta rule (GDN nestings exact by flags); (1C) its Kalman generalisation with joint writers; (1·k) a recursive-least-squares fast weight (the "mesa layer" family, from memory) with a learned population prior | per-entry precision (C), per-group joint covariance (coupling), filing by cause, changeability, TD over discounts, depth (chain); keep, hold and the floor are operator rows on the write |
| **LSTM / GRU** | a gated vector state | gates on retention and write play that role | the state is addressed by a learned sparse key or a learned regressor, so what is written for one context does not move another's entries; every rate is exact over gaps |
| **NTM / DNC** | external memory with content and location addressing | content-addressed slots; the store is an append-only external memory | no location heads or link matrix; writes are statistical updates, so each entry means something (a mean with a precision, a slope with its covariance, a depth profile) |
| **Kalman and Bayesian fast weights** | a posterior over weights | C is the exact J-writer joint step with the leave-one-out marginal (EH1-C); the coupling is the J = 1 shared-covariance projection of the same per-row, full-covariance recursive least squares, whose block downdate needs no leave-one-out (CCEI1's lattice) | certainty per write group makes the shared form exact under masks; neither is inside the other except at the corner `coupling.slot` |
| **Volatility models (HGF)** | a changeability level above the content | vol and vol × td are HGF levels 2–3 on a key-addressed table | v5's vol × td clocks the gain by the evidence clock and floors the predictive variance, so changeability moves relative to each row's own baseline |
| **Benna–Fusi chains, multi-timescale synapses** | a ladder of coupled variables per synapse | the chain is that ladder under every association, trainable, exact over gaps, written by the delta rule at a learned depth | time-varying transfer between levels, the yield, and per-level access for operator rows |

The nearest single operation is still a gated delta network whose write is a Kalman step with joint writers and whose slots carry precision; v5 adds two hosted states that the other families lack together: a signed, partialled slope of one person on the other with its certainty (no other entrant holds it), and persistence carried by structure rather than by a rate.

---

## 7. G1–G5 and H1–H3, as the record defines them (corrected labels)

v4's §7 relabelled G2–G5 (CCEI3 EI1 minor 2). The labels below are **CCEF3's G1–G5 and CCEG3's H1–H3, cited as written**; v4's three bounds keep their content under their own names (B-floor, B-dilute, B-hold).

| Item (definition, source) | S | C | cause | vol | td family | vol × td | cause × td | coupling | chain |
|---|---|---|---|---|---|---|---|---|---|
| **G1** "off" means no learned per-moment weight reads the written moment's own size (CCEF3) | met: weights from the stored birth context; live exact, training O(lr/B) (T40′) | as S | as S | met (ω, μ, u at t − 1) | met (writes at t − 1) | met; ς̃ = 1 at off | as S | met: π from birth contexts (TE5) | met: β, b, G_βh_{t−1} before the moment (TE9) |
| **G2** a content-selecting gate's neutral value at "off" is an ordinary moment's gate, not 1 (CCEF3) | no such gate | none | none | none | none | none | none | none | none (the clock is a rate) |
| **G3** no "keep never with dilute": the joint rule (CCEF3) | joint rule | as S | as S | as S | as S | as S | as S | joint rule (EI3 §7 item 6) | joint rule |
| **G4** one keep code, one meaning of level; `keep.decay` and hold their own bits (CCEF3) | percentile levels from the trackers | as S | as S | as S | as S | as S | as S | as S (per bin group) | as S |
| **G5** the size-and-persistence column (CCEF3) | §7.1 | §7.1 | §7.1 | §7.1 | §7.1 | §7.1 | §7.1 | §7.1 | §7.1 |
| **H1** forgetting-rate heads see the present innovation at "off": logged, not removed (CCEG3) | logged at every level | as S | as S | none read the present | logged | as vol | logged | a decided at t − 1 from c_{t−1}: logged at every level | coupling, leak and clock heads read c_t: logged at every level |
| **H2** the floor's levels span the gap law (CCEG3) | {none, 1/week, 1/day, 1/hour} with live columns | as S | as S | as S | as S | as S | as S | as S | as S |
| **H3** hold has one meaning, its own bit (CCEG3) | own bit, deviation | own bit; `hold_stat` by fidelity | own bit | own bit | own bit | not implemented (0) | own bit | not implemented (0) | own bit; frozen at every level |

**Bounds under their own names (v4's content, kept):** B-floor, retention ≥ r_min at each floor level (exact everywhere; chain by I3); B-dilute, the level bounds one moment's write (exact on z_f, ς̃ on Z, H_ℓ in the coupling, ς in the chain); B-hold, held entries frozen (where implemented).

### 7.1 Size against persistence, per setting and level (EH1 §7.1 restored as the G5 column, with v5's columns)

EH1 §7.1's table holds for S, C, the store, cause, vol, td and td-C, and vol × td ("as vol, on the TD error; plus td's backward travel"). **Rates are not per-moment weights,** so they are outside G1's test (CCEE3's ruling); in every column a rate head can see the present (H1) unless stated. Added and changed rows:

| Setting | off | learned | dilute at ℓ | keep (n) | keep with hold |
|---|---|---|---|---|---|
| **vol × td (v5)** | a surprise moves A with learned sign, **measured against the row's own running baseline δ² where the floor binds**; the step is clocked by κ² ∝ φ^TD | as off, Student-t evidence, centred | (ς̃Z)² ≤ ℓ²; centred at c_ℓ, so a cap does not stiffen by itself | as vol | not implemented |
| **coupling** | a larger innovation moves Γ proportionally and lasts as long as anything written then (a decided at t − 1); Σ shrinks by the same amount whatever its size; **an unusual stretch of the regressor** (either person's past, not the moment's target) is high-leverage: it moves Γ more and shrinks Σ more in its direction. That is the regression's law, not a learned weight | extreme moments count less (π × ς) | H_ℓ caps each row's influence at ℓ predictive SDs | n·π with the raw target, ageing at a (`keep.decay` exempt not implemented) | not implemented |
| **chain** | the full increment lands at depth b; past τ the excess yields into level 2 and lasts longer: **larger lasts longer**, as in S; through h (arm), size moves later plasticity, never the moment's own weight | = off | influence capped at ℓ; the yield's excess capped; h's input capped | gain 1 − (1 − β)^n at the drawn depth; kept content fades on the chain's kernel (power-law-like), so at equal n it lasts longer at long lags than in S | held entries frozen at every level |

None of this decides the switch. Each entry is the operation's law, chosen by the comparison.

---

## 8. Configuration table (operator rows; none decided here)

Every row is drawn per stream in training where v8 draws it, and set by the operator live. **No row has a default here; none is chosen; none is labelled as chosen.** This file is a code base: it lists **the rows the code base implements** (§8.1), and **restores the no-place list** (§8.2). v4's §8 mapped switches that the record gives no place onto existing rows; that mapping is **withdrawn**, not moved to an appendix (CCEI3 EI1 serious 1).

### 8.1 Rows the code base implements

| Row (the record's name) | Levels (as recorded; none chosen) | Code path in v5 |
|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` at ℓ (labelled, not drawn) | ς, ς̃, H_ℓ (coupling), ς (chain); the centre where squared |
| **`keep_singular`** and the keep criterion | unset; level × budget; criterion common / own; `keep.decay` ages / exempt; hold; sub-rows 1 and 2 (§2.3) | `singular.py`, `hold.py`, `levels.py`, the store |
| `keep_vs_drain` | exempt; reaches | live only |
| **Permanence floor** | none; 1 per week; 1 per day; 1 per hour | r_min on every rate (S: r_γ; C, cause, td: r; vol: A ≥ log(2S₀r_min); coupling: a ≤ e^{−r_minΔt}; chain: the uniform leak) |
| `keep_vs_floor` | exempt; reaches | `forget`, `hold.py` |
| **The prior pull on means** (v8 §5.9's joint (pull, floor) row) | on; off; drawn as v8 draws its cells | `pull_means` in every setting (coupling a ≡ 1 on Γ; chain π_pull = 0); pull off with floor > 0 raises; if a cell is not drawn: "off is outside every trained entrant; choosing it live needs a training run; its cost is unscored" |
| **Erasing or overlaying** | erase; overlay; per entrant through hold, store, keep, `cause_birth`; **`write_depth` {top, all, learned} in the chain, a labelled sub-row** ("`top` approximates overlay: blend and return, not kept apart") | in place everywhere; overlay through held entries, store records, cause births, the chain's depth; **not representable in the coupling** (labelled) |
| **`cause_birth`** | learned; erase (a construction); overlay at A_rel (scored at 10⁻³, 1/16, 1/4, 1); the diagnostic cell A_rel = 10⁻⁶, reported beside, never a level | `second/cause.py` |
| **K4 and its readings; K4b** | D172; (i); (ii-a); (ii-b); (iii)-kept; (iii)-excluded; the broader modifiers; `k4_write` per group {0, ½, 1} at **(0.4, 0.2, 0.4)**; K4b coincides with `k4_write` at 0 with his groups still conditioning c | c_w recomputed at closing; coupling: x_w and c_w (EI3 §7 item 12); chain: h_w (EI6 §8.1) |
| K4's word clause | w-L; w-V, both met at `k4_write[words]` = 1, because nothing credits an act; 0 is the broader third reading, labelled | as v8 |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed`; `gap_replay` budget {0, ¼, ½, 1} | Δt in every `forget`; the chain's consolidation runs on that clock across an absence; the coupling's filters restart after a long gap |
| **`mourn.drains`** | `partner_drain` none / rate / full; `partner_maps` one / per partner; scope sub-rows per entrant (`drain_changeability`, `drain_precision`; **coupling's scope {whole state; his rows and his regressor block}; chain's `drain_depth` {all, top}, a labelled sub-row**) | live only, not drawn; no default; the coupling never resets at a new partner (v5-7) |
| ϑ_N (`need_acts_stored`) | realised; need-free; mix | **no effect** in every setting (no generator of her own acts) |
| **`seek.forecast`** | off (the direct effect); on (the total effect) | **no place; every route to the forecast handle guarded** (§8.3) |

### 8.2 Switches with no place in any setting here (restored)

EH1 §8.1, verbatim: "**Switches with no place in any setting here:** `ache.ages` (beyond `keep.decay`), `detach`, `letgo.*`, `hostile.binds`, `protest.valued`, `bond.any`, L25, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates and the prior pull on means. They are listed so that nobody assumes they are wired."

- **Source of truth:** harness v8 §6.11, which lists every switch on the operator's open list with its levels and "no place" where no entrant has a quantity the switch could act on. Two updates since EH1, both from the record and neither a choice here: **the prior pull on means now has a row** (v8 §5.9, the joint (pull, floor) row; §8.1 above), and **L27** is listed by v8 as no place, with handle rows only.
- **No place in v5, with the two hosted settings:** `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages` (beyond `keep.decay`), `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates, and v8 §6.11's further rows (`depth.zero_sum`, `depth.falls`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`, G.reference, G.clock, visible flush, holding-primes, the not-harm test's strictness, AB4's return window, the 2 % lever bar, the closing certainty, and the rest v8 marks no place). **`rows.no_place`** checks that none of them has a config entry, a slot, a flag or a code path.
- **Corrections of v4's withdrawn text:** v4 said the K4 word clause's factor was "bound at 1 by the brief". The brief binds no such thing: the factor 1 meets both recorded readings of the word clause because nothing here credits an act (CCEI3). `protest.valued` has no place.
- **Placement facts recorded by the hosted files, not places:** EI3 notes that `detach`'s recorded reading "his answers" would find a nearby quantity in the coupling's her → him block (identity 5, logged only); EI6 notes that a slow integrator of error history sits near `ache.ages`. The open list's context notes record these; v5 wires nothing to either, and both switches stay on the list above.

### 8.3 `seek.forecast`: every route to the forecast handle, guarded

No setting scores, ranks or chooses an act. Every route is private to its module, and every guard carries one label: **"encodes no act path; broader than off; not the record's direct-effect form."**

| Route | Where in v5 | Test |
|---|---|---|
| R1 external input method | every setting; cause's and cause × td's line (1) as a function | `guard.no_external_input` |
| R2 state consumers | every setting (M, Λ, V, A, Γ, Σ, U, h, the cause table) | `guard.consumers` |
| R3 gradient from an act path | every setting; the chain's probes are the only parameters trained by a non-harness loss, detached | `guard.probe_grad_zero` |
| R4 counterfactual key | td family, cause × td; **the chain's line (3) and its hidden levels ϖᵀU at a counterfactual key** | `guard.no_counterfactual_key`, `guard.chain` |
| R5 counterfactual code in a posterior | cause, cause × td | `guard.no_counterfactual_code` |
| R6 altered-input passes | every setting | `guard.no_altered_passes` |
| **R7 (coupling)** | the read at a substituted her-block of the regressor (her → him coefficients at a hypothetical change of hers), **and the logged direction quantity** | `guard.coupling` |
| **Chain's new routes** | **the depth head at a counterfactual context; h and the probes at counterfactual inputs** | `guard.chain` |

---

## 9. Hosted settings: what each file owns

| Setting | Owner of the mechanism | Owner of the code path in v5 | What v5 changed in it |
|---|---|---|---|
| cause | EH2 | `second/cause.py` | none |
| vol | EH5 | `second/vol.py` | none |
| td-spread, td-C/slot | EH4 | `second/spread.py`, `second/cert.py` | `zf` on v8's signature |
| td-C/delta | the code base | `second/cert.py` | the sliced guard (store never on here) |
| vol × td | the code base (lineage EH4-A, EH1) | `second/voltd.py` | clocked X; floor on the predictive variance; `clock = bracket` arm |
| cause × td | EH3 | `second/cause.py` (td path) | the read through L for the top 8 causes |
| **coupling** | **EI3, deepened by EJ2** | `second/coupling.py`, `keys.py` (regressor) | hosted; Σ per write group; reset at birth only; autocast boundary; clean inputs |
| **chain** | **EI6, deepened by EJ5** | `second/chain.py`, `expm.py` | hosted; `expm_fixed`; masked, centred momentum; bounded couplings |

Each owner's later file may change its lines; the interface (§2.6), the shared functions and the primitives (`expm_fixed`, `inputs.clean`) do not change without a v6. **If EJ2 or EJ5 settle a different main arm or form, the module behind the interface changes and its tests move with it; v5's lines for coupling and chain are the briefed repairs, written so they can be coded now.**

---

## 10. Ablation predictions (stated before any run; not evidence)

1. `two_rate = ef1` against stable: identical wherever ef1 is finite; ef1 returns NaN on gap steps where the plastic rate exceeds the elastic and Δt|ρ| > 88.7, which the alive gate catches within the first life with a one-day gap.
2. `za_floor = v4` against predictive (test only, or a gate diagnostic): under v4, A sits at floor_𝒜 on slow rows whatever the row's changeability; under v5, A's distribution over slow rows has spread and tracks the row's δ² baseline.
3. `clock = bracket` against none: on slow rows, the bracket's step is about φ^TD times smaller under `bracket` (double clocking), so A moves almost not at all there; the loss difference is in the 30–60-s horizons.
4. `cov_per = bin` against person: under `bin`, the read is overconfident on masked-heavy frames (mean z² above 1.25 on rows with m_r < m̄_g); under `person` and `group` it is within the band.
5. `mom_input = ei6` against masked: under `ei6`, h after a long absence sits at a fixed offset independent of what preceded it; under `masked`, h after a gap is e^{−Δtλ_h} times its value before.
6. `read_between = outer` against top8: differences only at horizons where A(τ) mixes discounts with signed weights and the top causes' deviations differ across channels; the mean loss moves little, the calibration of σ² at 15–60 s moves.

---

## 11. Ingredients, and what was left out

**Used** (cited to the X-files, as EI1, EI3 and EI6 cite them): A7 (stored records re-encoded at use); B2 (the map family); B7 (a gap is one step: every closed form, `expm_fixed`); B10 (divisive normalisation by a pooled lived scale: z_f's normaliser, c̃); B11 (the bounded-influence weight); X3 A1 (memory that carries its precision); X3 A2 (a stable multi-timescale generator by sign structure: L's Metzler form); X3 B5 (learned forgetting hazards, power law by mixing: the chain's leaks); X3 D1 and X2 I32 (multi-horizon likelihood of both people); X1 S1 (a joint dyad state: the coupling); X1 U4 and X2 I3 (influence in both directions, signed: actor and partner blocks); X2 I4 (a spectrum of learned timescales: the lag filters, the chain's ladder); X2 I5 (population slow weights plus a per-person fast state: Γ₀, Σ₀, W₀); X1 S5 (a Benna–Fusi chain); X1 U2 (the yield); X2 I19 (consolidation gated by context: the chain's clock); X3 C4 (affect as reads of the operation: the chain's probes, labelled probes); D1, D6, A6, A8/A9 as EI1.

**Primary sources for the new numerics, from memory and said so:** Moler and Van Loan (2003), "Nineteen dubious ways to compute the exponential of a matrix, twenty-five years later" (scaling and squaring; why rounding is amplified by squaring); Higham (2005) on scaling and squaring; Jensen's uniformisation for Markov generators (a shift by the largest diagonal makes every Taylor term non-negative). The PyTorch allocator's `expandable_segments` and `use_deterministic_algorithms` are named as documented by PyTorch, from memory. Nothing in the lines rests on these beyond the stated identities, which are derived here.

**Left out:**
- a learned normaliser, or a learned centre c̃ (either would make calibration a loss question);
- an upper clip on A in training (unchanged);
- the eigendecomposition route for the chain's exponential (CCEI1 EI6-m2's alternative): exact and cheap, but its backward is singular at repeated eigenvalues, which the reciprocal ladder's initialisation sits near; `expm_fixed` is the core primitive, and EJ5 may book the eigen route as an arm;
- Padé with data-dependent degree (host sync inside compiled segments);
- per-row covariance in the coupling (n_g = 130 per bin: ≈ 7.8 GB per boundary at B = 64);
- coupling × chain, coupling × td, coupling with the store, chain × cert / cause / vol (each a fourth assignment);
- any mapping of a no-place switch onto an existing row (§8.2).

---

## 12. What could reach Claude

Nothing from this file. No fixed text for Claude is proposed. No number, slope, depth, momentum, probe or label from any state is written into a prompt; the forecast handle has no public door in any setting (§8.3).

---

## 13. Objection table: every EI critic objection against EI1, with where each repair sits

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEI1 EI1-S1** | vol × td: the noise floor sits inside the (1 − κ) standardisation and the gain is unclocked, so E[Z²] ≈ 1 − κ with κ ≈ 1 on slow rows and A falls to its floor | X from `td_evidence`'s clocked π; Z standardised by max(ŝ^A/(1 − κ), d̄²_g), the floor on the predictive variance; φ^TD off the bracket in the main arm, `clock = bracket` a Rule-A arm; `voltd.floor_unbiased` and the switching bracket at γ ∈ {0.9, 0.999} | v5-2; identity 23; line (2·tA); §2.7 |
| **CCEI1 EI1-S2** | S's two-rate step returns NaN in fp32 on a one-day gap when the plastic rate exceeds the elastic | σ = e^{−Δta}; χ = r_ζΔt e^{−Δt min(a,d)} φ₁(\|a − d\|Δt); every gap closed form audited; `s.long_gap` in fp32 at one day and 30 days, values and gradients | v5-1; identity 22; `two_rate` helper |
| **CCEI1 EI1-m1** | the guard's real cost is rebuilding B^{(−j)} (≈ J³K), unbooked | masked rest R plus prefix and suffix sums over the top J, additions of PSD terms only (≈ 1.8·10⁴ per packed row); cost restated | v5-3; identity 24; §3.2; `num.loo_prefix` |
| **CCEI1 EI1-m2** | identity 18 is exact through A(τ) but not through L | L inside the between-cause term for the top 8 causes; remainder diagonal, labelled, its mass logged; line (3·x) and identity 18′ restated | v5-4; (3·x); `causetd.read_tau_L` |
| **CCEI1 EI1-m3** | identities 19 and 21 need their conditions as tests | `ring.records_detached`; `ring.one_pass_per_chunk` | v5-11 |
| CCEI1 EI2-m2 (rows owed by EI1) | [P-EI1] rows for EI1-S1 and S2 | the tests exist by name for the harness to carry | §2.7 |
| **CCEI2 EI1 minor 1** | the guard's buffer is ≈ 466 MB, not 47 MB; A0's ≈ 19.5 GB leaves 1.5–3 GiB | 8 checkpointed row slices (≈ 0.23 GB); reserved-memory rule; B = 48 fallback above 21.5 GiB reserved; headroom table | v5-3; v5-9; §3.3 |
| **CCEI2 EI1 minor 2 (K1)** | every budget is data-centre class | both columns; κ_type measured in phase 0; the cut trigger compares against κ_type × table | v5-12; §5.4 |
| **CCEI2 EI1 minor 3** | bit-for-bit claims need determinism | deterministic algorithms in the bit-for-bit tests; a training-time drift check at 10⁻⁶ | v5-10; `det.drift` |
| **CCEI2 EI1 minor 4** | coupling and chain not in the interface; segment sizes fixed | both settings in §2.6 with their lines, u maps and tests; `run_chunk(step, L, outer, inner)`; the chain's 50/7 | §2.6; v5-7; v5-8; v5-9 |
| **CCEI2 EI1 minor 5** | the fp64 bucket recompiles per shape | every varying shape captured in phase 0 (buckets × segment lengths, both exponential paths, the slice) | v5-9; §2.5 notes |
| **CCEI2 EI1 minor 6** | encodings and signatures differ from v8 | sub-rows {½, 1} with a v8 map until v9; v8's `zf` signature; vol × td's ownership reconciled; v8's test names | v5-13; §2.3; §2.7 |
| CCEI2 K2 | the memory rule should read reserved memory | `max_memory_reserved`; `expandable_segments`; pre-warming | v5-9; `mem.reserved` |
| CCEI2 K3 | NaN inputs before any recurrence or convolution | `inputs.clean` with validity, by where; every consumer reads (f, v); `data.nan_free`, `data.invalid_invariant` | v5-5 |
| CCEI2 K4 | persistence beyond a chunk is learned only from same-chunk material | stated precisely (rates from all carried content; the write side from ≤ 60–120 s before a gap); gap-chunk gradient log; L = 1,200 decisive; labels on slow rates | §4; v5-12 |
| CCEI2 K5 | `write_depth` needs a place in u | the chain's `write_depth` in the `cause_birth` one-hot, labelled a sub-row; `drain_depth` live only, no slot | v5-8; §2.3 |
| CCEI2 K6 | the new fields open more doors than v8's placeholders | R7 and the chain's routes named, each with a test | §8.3 |
| **CCEI3 EI1 serious 1** | §8 maps switches the record gives no place onto existing rows, quietly answering them | the mapping withdrawn; EH1 §8.1's no-place list restored verbatim; v8 §6.11 the source of truth; `rows.no_place` lint; the "bound at 1 by the brief" misattribution corrected | §8.1; §8.2 |
| **CCEI3 EI1 minor 2** | §7 relabels G1–G5 and reads H1 as "his rate" | CCEF3's G1–G5 and CCEG3's H1–H3 as written; v4's bounds under their own names; EH1 §7.1 restored as the G5 column | §7; §7.1 |
| **CCEI3 EI1 minor 3** | the `hold_stat` tie-break | a level-dependent result or a null keeps both values drawn, per EI2 §11.2 | v5-13; §5.5 rule 11 |
| **CCEI3 EI1 minor 4** | the overlay diagnostic cell missing | A_rel = 10⁻⁶ at v = 0.25, reported beside the row, never a level | v5-13; §2.3; §8.1 |
| CCEI3 checklist (H1 at every level) | H1 logged at "off" only in EI3 and EI6 | the rate-response log at every level in every setting, coupling and chain included; the chain's h coupling beside it | §5.6 |
| CCEI1 EI3-S1; CCEI2 EI3 minors 1–4; CCEI3 EI3 serious (as they bind the hosting) | shared Σ wrong under masks; NaN in the filters; autocast boundary; not in the interface; reset at a new partner | Σ per write group with per-row gains; clean inputs before the filters; the autocast boundary in the pass; hosted; reset at birth only, `partner_maps` live | v5-5; v5-7; §2.5 |
| CCEI1 EI6-S1, m1, m2; CCEI2 EI6-S1, minors 1, 3, 4; CCEI3 EI6 minors 1–5 (as they bind the hosting) | momentum offset on gaps and masks; floor nesting; the exponential's cost and shape; gap credit; `write_depth`, `drain_depth`; H1 at every level | masked input with running centre; `chain.s_nest` at floor none, difference reported; `expm_fixed` with bounded couplings; the gap-chunk log; labelled sub-rows; H1 everywhere | v5-6; v5-8; §2.3; §5.6 |

## 14. Own objections (EJ1 against v5)

1. **`cov_per = person` leaves a residual inside a group.** Rows whose validity differs within a person's group (f0 inside voice) see Σ shrink at the group's evidence. *Repair:* `group` is the exact arm for K4 and `self_write`; validity differences are logged by `coupling.masked_coverage`; a per-channel-validity group would be a sixth group (+60 MB per boundary), reserved.
2. **The reserved-memory factor 1.05–1.15 is an assumption.** *Repair:* `mem.reserved` replaces it on the card before any full run; the B = 48 rule is stated in reserved GiB, so a worse factor changes B, not a line.
3. **`expm_fixed`'s fp32 path on ordinary frames carries ≈ 2·10⁻⁶ relative error per step.** Over a 600-step chunk the state's rounding is of the order every fp32 recurrence carries. *Repair:* `expm_path = fp64` is available as the reference and costs about one extra GPU-hour per chain epoch on a consumer card, measured by `perf.card`.
4. **The coupling and chain lines here may differ from EJ2's and EJ5's.** *Repair:* hosting means the module behind the interface; v5's lines are the briefed repairs so that the code base can be coded now; if an owner's file changes them, its module replaces v5's and its count is the owner's.
5. **Withdrawing v4's mapping removes engineering notes that someone might later need.** *Repair:* none proposed; placements are the hosted files' and the harness's to record as context, not the code base's to wire.

## 15. Joins and open items

- **Joins written into the code base (each three lines):** `second = coupling` (EI3, J1) and `second = chain` (EI6, J4), above. **Reserved at the interface, counted by their owners:** `key = inverse` (EI5's inverse as the map's key; EJ4), `regressor = inverse` (EI5's inverse reading as the coupling's regressor; EJ2), EI4's learned events as channels of the map's `lived` scored at its bins (EJ3; it adds 16 channels per person and one loss term, no line), chain × td (EJ5).
- **[P-EJ6]** the sub-row encoding ({½, 1} proposed); the final test-name registry; κ_type's use in the cut trigger; the budget sets; whether the (pull off, floor none) cell is drawn for coupling and chain.
- **[P-EJ2] / [P-EJ5]** the main arms of the hosted settings (`cov_per`; the chain's form and the momentum's centre), and their budgets.
- **Open, decided by measurement, not by loss:** the reserved peaks and κ_type on the actual card; whether A0 needs B = 48; `zf_scale`; τ₁'s box; `hold_stat` by fidelity.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
