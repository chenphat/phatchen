# Methodology & teaching notes — IFRS 9 ECL with logistic-regression PD

## Contents
1. IFRS 9 requirements mapped to the workbook
2. Logistic regression: the maths behind the in-Excel fit
3. Validation thresholds and interpretation
4. From 12-month PD to lifetime, forward-looking ECL
5. LGD and EAD
6. Overlays, controls, reporting
7. Limitations and more advanced alternatives
8. Lecture plan (3 × 90 min) and student exercises

---

## 1. IFRS 9 requirements mapped to the workbook

| IFRS 9 | Requirement | Where |
|---|---|---|
| 5.5.3 / 5.5.5 | Lifetime ECL if SICR; else 12-month ECL | ECL!Stage, Horizon |
| 5.5.9 | SICR assessed vs risk at initial recognition | PD multiple = PD12_wtd / OrigPD12 |
| 5.5.11 | Rebuttable 30-DPD presumption | `SICR_DPD` |
| B5.5.37 | Default definition consistent with credit risk management; rebuttable 90 DPD | `DefaultDPD = PolicyDPD = DataDPD` |
| 5.5.17(a) | Unbiased, probability-weighted amount over a range of outcomes | Scenarios weights; ECL weighted |
| 5.5.17(b) | Time value of money | Discount at EIR, mid-period |
| 5.5.17(c) | Reasonable and supportable forward-looking information | Macro paths in PD_Term |
| B5.5.31 | Undrawn commitments: expected drawdown | CCF on undrawn |
| B5.5.55 | Collateral cash flows in LGD | Collateral PV with haircut, cost, time to recovery |
| 5.5.8 | Remeasurement recognised in P&L as impairment gain/loss | Summary journal |
| IFRS 7.35H–35M | Loss allowance by stage, reconciliation, credit-risk exposure | Summary tables |

## 2. Logistic regression: the maths

Model for borrower *i*: `p_i = P(default within 12m | x_i) = 1 / (1 + exp(−x_iᵀβ))`.

Log-likelihood: `ℓ(β) = Σ [ y_i ln p_i + (1 − y_i) ln(1 − p_i) ]`.

- Gradient: `∂ℓ/∂β = Xᵀ(y − p)`
- Hessian (negative): `−∂²ℓ/∂β∂βᵀ = XᵀWX`, `W = diag(p_i(1 − p_i))`
- Newton step: `β ← β + (XᵀWX)⁻¹ Xᵀ(y − p)` — identical to iteratively re-weighted least squares (IRLS).

ℓ is concave, so Newton converges to the unique MLE when it exists, usually in under 10 steps. In Excel:

| Quantity | Excel |
|---|---|
| p_i | `=1/(1+EXP(-(b0+b1*x1+...)))` per row |
| g_j | `=SUMPRODUCT(Xj, Y-P)` |
| H_jk | `=SUMPRODUCT(Xj, Xk, P, 1-P)` |
| Δβ | `=INDEX(MMULT(g_row, MINVERSE(H)), 1, j)` |
| SE_j | `=SQRT(INDEX(MINVERSE(H_final), j, j))` |

Failure modes worth teaching:
- **Perfect separation** (a predictor perfectly splits defaulters): β diverges and |Δβ| never shrinks. Fix: drop/bucket the variable, or pool.
- **Collinearity / dummy trap**: H singular → `#NUM!` from MINVERSE. Drop a dummy level or a redundant variable.
- **Scale**: very large raw values (e.g. income in units) make H ill-conditioned; scale to thousands or use ratios.

Interpretation: `exp(β_j)` is the odds ratio for a one-unit increase in x_j. Expected signs here: LTV, DTI, utilisation, delinquency positive; GDP growth negative. A "wrong" sign is a validation finding even if significant.

## 3. Validation thresholds (rules of thumb, not regulation)

| Test | Workbook | Typical acceptance |
|---|---|---|
| Convergence | LogitFit!B6 | max|Δβ| < 1e-6 |
| Overall significance | LR p-value | < 5% |
| Discrimination | AUC / Gini | Gini ≥ 30% retail is acceptable, ≥ 50% good |
| Calibration | Hosmer-Lemeshow (10 deciles, df 8) | p ≥ 5% |
| Segment depth | defaults per segment | ≥ 20 (house threshold; many banks use 30–50) |

AUC is computed with the Mann-Whitney rank formula: `AUC = (Σ ranks of defaulters − n₁(n₁+1)/2) / (n₁ n₀)`.
Out-of-time / out-of-sample testing and population stability (PSI) are the next steps for a production model.

## 4. From 12-month PD to lifetime, forward-looking ECL

- Score without macro: `s_i = β₀ + Σ_{non-macro} β_j x_ij`.
- For scenario *s* and year *t*: `PD_{s,t} = logistic(s_i + β_macro × M_{s,t})` — a point-in-time conditional 12-month hazard.
- Survival: `S_{s,t} = Π_{u≤t} (1 − PD_{s,u})`; marginal default `q_{s,t} = S_{s,t−1} × PD_{s,t}`.
- `ECL_s = LGD × EAD × Σ_{t≤H} q_{s,t} × DF_t`, `DF_t = (1 + EIR)^−(t−0.5)`.
- `ECL = Σ_s w_s ECL_s`. Because PD is convex in the macro variable, the weighted ECL exceeds base-only ECL: this "non-linearity uplift" is why IFRS 9 requires multiple scenarios rather than the single most-likely one. Show it with Summary rows 18–20.

## 5. LGD and EAD

- EAD: drawn balance plus `CCF × undrawn`. A CCF of 50% is a placeholder; estimate from observed drawdowns in the 12 months before default.
- LGD: `1 − PV(recoveries)/EAD`. Secured part from collateral net of haircut and costs, discounted at EIR over time-to-recovery; unsecured part recovers `UnsecRR`. Floor keeps LGD from reaching 0 for over-collateralised loans (cure risk, valuation uncertainty).

## 6. Overlays, controls, reporting

Overlays address risks the model cannot see (thin data, emerging risks, scenario gaps). Each needs rationale, evidence, approver, date and an exit trigger, so judgement complements the model instead of becoming an invisible second model. The Controls sheet fails if a non-zero overlay is unapproved or if a thin segment has no overlay.

Journal (charge = closing − opening + write-offs):
- Increase: Dr Impairment loss on financial assets (P&L) / Cr Loss allowance (contra-asset)
- Decrease: Dr Loss allowance / Cr Impairment gain (P&L)

## 7. Limitations and advanced alternatives

| Simplification here | Production alternative |
|---|---|
| Constant EAD over horizon | Amortisation / prepayment schedule per facility |
| One macro driver, linear in logit | Multiple drivers, lags, satellite (Vasicek / Z-score) models |
| Single logit applied year by year | Survival / hazard models, transition matrices, vintage curves |
| Horizon capped at scenario years | Mean reversion to long-run macro beyond forecast period |
| Simple PD-multiple SICR | Rating-notch rules, absolute PD thresholds, qualitative triggers |
| Collateral haircut constant | Collateral-type haircuts, house-price index scenarios |
| Through-the-cycle sample | Point-in-time calibration to current default rate |

## 8. Lecture plan (3 × 90 minutes)

**Session 1 — Framework & data (Readiness, Assumptions, DevData)**
- IFRS 9 three-stage model; 12-month vs lifetime ECL; operating-model layers.
- The six readiness questions; why ledger tie-out comes before any regression.
- Exercise 1: change `PolicyDPD` to 60 — which control fails and why does it matter?
- Exercise 2: reduce `GL_Balance` by 50,000 — explain the audit finding.

**Session 2 — PD by logistic regression (LogitFit, LogitCalc, Validation)**
- From linear probability model to logit; MLE; Newton-Raphson by hand for one iteration.
- Walk through iteration 0 → 1 on LogitFit; watch |Δβ| fall.
- Exercise 3: run Solver from β = 0 and compare with Newton.
- Exercise 4: interpret odds ratios; which variable has the largest economic effect for a one-SD change?
- Exercise 5: AUC/Gini and the calibration table — is the model better at ranking or at level?

**Session 3 — ECL, scenarios, judgement & reporting (Scenarios, PD_Term, ECL, Overlays, Summary)**
- Term structure, survival, discounting; staging rules.
- Exercise 6: set Downside weight to 100% — by how much does ECL rise? Explain non-linearity.
- Exercise 7: change `SICR_Mult` from 2.0 to 3.0 — count facilities moving stage and the ECL "cliff effect".
- Exercise 8: set the overlay approver blank — what happens on Controls? Draft the governance memo.
- Exercise 9: post the journal entry; draft the IFRS 7 stage table disclosure from Summary.
