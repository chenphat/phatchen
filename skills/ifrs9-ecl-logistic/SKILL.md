---
name: ifrs9-ecl-logistic
description: Build an IFRS 9 Expected Credit Loss (ECL) model in Excel with the probability of default estimated by logistic regression inside the workbook (Newton-Raphson/IRLS as live formulas, plus a Solver cross-check). Covers data-readiness gate, segmentation, PD fitting and validation (AUC/Gini, Hosmer-Lemeshow), forward-looking macro scenarios, PD term structure, staging (SICR / default), EAD with CCF, LGD from discounted collateral, probability-weighted 12-month and lifetime ECL, management overlays, controls and the impairment journal entry. Use this whenever the user mentions IFRS 9, ECL, expected credit loss, loan-loss provisioning, impairment of loans/receivables, PD/LGD/EAD, staging or SICR, logit/logistic PD models, credit-risk models in Excel, or wants a teaching/lecture workbook on credit impairment — even if they don't say "logistic regression" or "skill".
---

# IFRS 9 ECL model with logistic-regression PD (Excel)

The goal is an Excel workbook where **every reported number is a formula traceable back to inputs** — the PD regression itself included. That is what makes an ECL "explainable, repeatable and auditable", and it is also what makes it teachable: a student (or auditor) can click any cell and follow the chain.

The guiding idea, from IFRS 9 operating-model practice: *the calculation is one layer; the operating model determines the quality of the result.* So the workbook is organised by layer, not just by maths:

| Layer | Sheet(s) | Purpose |
|---|---|---|
| Data | Readiness, DevData, Portfolio | Six pre-build questions; development sample; reporting-date book |
| Segmentation | `Segment` column, Validation segment table | Groups with different risk behaviour and *enough defaults each* |
| Models – PD | LogitFit, LogitCalc, Validation | Logistic regression fitted in-cell; inference; discrimination & calibration |
| Models – LGD/EAD | ECL | EAD = Drawn + CCF×Undrawn; LGD from collateral PV discounted at EIR |
| Scenarios | Scenarios, PD_Term | Macro paths → point-in-time PD term structure per scenario |
| Staging | ECL (Stage), Assumptions | Stage 3 = default; Stage 2 = SICR (DPD backstop, PD multiple, watchlist) |
| Calculation | ECL | Σₜ S(t−1)·PDₜ·LGD·EAD·DFₜ, probability-weighted across scenarios |
| Judgement | Overlays | Rationale, evidence, approval and exit trigger for every overlay |
| Controls | Controls | Ledger tie-out, convergence, definition consistency, approvals |
| Reporting | Summary | Stage/segment tables, scenario sensitivity, allowance roll, journal |

## Workflow

### 1. Run the readiness gate first (don't skip — it's where ECL projects actually fail)
Before modelling, ask the user (or check their data) for the six answers below. If any is "No", say so plainly and recommend fixing it before trusting the output; the workbook records the answers on **Readiness** and the Controls sheet will flag a FAIL.

1. **Default history by segment** – enough observed defaults *inside each segment*, not just at portfolio level (default threshold: 20; `MinDefaults`).
2. **Default definition** – the same in data, policy and model (e.g. 90 DPD everywhere). A model calibrated on write-offs against a 90-DPD policy will never reconcile.
3. **Ledger reconciliation** – exposure tape ties to the GL gross carrying amount (`GL_Balance`, `Tol`).
4. **Off-balance-sheet limits** – undrawn commitments captured and linked to the borrower (drives EAD via CCF).
5. **Collateral & recoveries with dates** – recovery amounts without dates cannot be discounted at the EIR, so LGD is indefensible.
6. **Macro data & ownership** – historical series aligned to the default window, approved forward scenarios, and a named owner.

### 2. Get the data into the expected shape
- **Development sample** (`dev.csv`): `ID, Segment, Default, <predictors…>`. `Default` is 0/1 over a 12-month outcome window using the policy default definition. One predictor must be the macro driver used in scenarios (default name `GDP`).
- **Reporting-date portfolio** (`portfolio.csv`): `ID, Segment, Drawn, Limit, Collateral, EIR, TermYears, DPD, OrigPD12, Watchlist(Y/N), <same predictors except the macro one>`.
- **Scenarios** (`scen.json`, optional): `{"years": 5, "scenarios": [{"name":"Base","weight":0.5,"path":[...]}, ...]}`.

If the user has no data (typical for teaching), build with the synthetic generator — it produces a realistic 3,000-loan development sample and a 250-facility book with a deliberately thin Corporate segment so the overlay and control logic has something to show.

If the user's data is in another layout, reshape it with a short pandas/csv step first rather than editing the builder; keep predictors numeric (encode categories as 0/1 dummies — remember to drop one level to avoid perfect collinearity, which makes the Hessian singular and MINVERSE fail).

### 3. Build the workbook
```bash
python <skill>/scripts/build_ecl_workbook.py --out IFRS9_ECL_Logit.xlsx                # synthetic
python <skill>/scripts/build_ecl_workbook.py --dev dev.csv --portfolio book.csv \
       --macro GDP [--predictors LTV,DTI,GDP] [--scenarios scen.json] [--iters 10] --out Bank_ECL.xlsx
```
The builder writes formulas only (no cached values); Excel computes on open.

### 4. Verify before handing over (always)
```bash
python <skill>/scripts/verify_workbook.py IFRS9_ECL_Logit.xlsx
```
This recalculates with headless LibreOffice and checks: zero formula errors, Excel Newton-Raphson coefficients match an independent numpy IRLS fit (to 1e-6), and prints Controls, stage table, AUC/Gini/HL. If anything fails, fix it before delivering — a workbook that opens with `#NAME?` destroys trust instantly. (If you add new Excel functions post-2010, write them with the `_xlfn.` prefix, e.g. `_xlfn.NORM.S.DIST`, or openpyxl files show `#NAME?`.)

### 5. Report back
Give the user: headline allowance, stage table with coverage ratios, the fitted coefficients with sign/significance commentary, AUC/Gini and HL result, scenario sensitivity (base-only vs weighted — the gap is the non-linearity IFRS 9 5.5.17 requires you to capture), which controls passed/failed, and any readiness gaps. Keep judgement visible: if an overlay drives a material part of the result, say so.

## How the logistic regression is done in Excel (explain this when teaching)

Model: `PD = 1 / (1 + e^-(β₀ + β₁x₁ + … + βₖxₖ))`, estimated by maximum likelihood.

**Newton-Raphson / IRLS, as plain formulas** (LogitFit + LogitCalc):
- LogitCalc holds one column `p_it` per iteration: the fitted PD of every loan given that iteration's β.
- Each iteration block on LogitFit computes
  - gradient `g_j = SUMPRODUCT(x_j, y − p)`
  - Hessian `H_jk = SUMPRODUCT(x_j, x_k, p, 1 − p)`
  - update `β_new = β + INDEX(MMULT(g, MINVERSE(H)), 1, j)` (H is symmetric, so g·H⁻¹ = (H⁻¹g)ᵀ — avoids TRANSPOSE/CSE).
- Start: intercept = logit(observed default rate), slopes = 0. Converges in ~6–8 iterations; `Converged?` checks max|Δβ| < `ConvTol`.
- Inference from the final Hessian: `SE_j = SQRT(INDEX(MINVERSE(H), j, j))`, Wald z, p-value, odds ratio `EXP(β)`.
- Fit: log-likelihood, null LL, McFadden R², LR χ², AIC.

**Solver route** (box on the right of LogitFit): blue β cells start at 0, objective = log-likelihood. Data → Solver → Max, GRG Nonlinear. Students see that Solver lands on the same β as Newton ("Gap to Newton LL" ≈ 0). Good exercise: ask why Newton needs no add-in and converges faster.

## Key formulas downstream (ECL sheet)
- `EAD = Drawn + CCF × max(0, Limit − Drawn)`
- `Collateral PV = Collateral × (1 − Haircut) × (1 − RecCost) / (1 + EIR)^TTR`
- `LGD = min(1, max(LGDFloor, (1 − UnsecRR) × max(0, 1 − CollPV/EAD)))`
- `PD_{s,t} = logistic(score_ex_macro + β_macro × Macro_{s,t})` — forward-looking per scenario and year
- Marginal default probability `q_{s,t} = PD_{s,t} × Π_{u<t}(1 − PD_{s,u})`
- `Stage = 3 if DPD ≥ DefaultDPD; 2 if DPD ≥ SICR_DPD or PD12_wtd / OrigPD12 ≥ SICR_Mult or watchlist; else 1`
- Horizon: 1 year for Stage 1; remaining term (capped at scenario years) for Stage 2; Stage 3 = LGD × EAD.
- `ECL_s = LGD × EAD × Σ_{t ≤ horizon} q_{s,t} × (1 + EIR)^−(t − 0.5)`; `ECL = Σ_s w_s × ECL_s`.

Simplifications to state honestly when presenting: constant EAD over the horizon (no amortisation schedule), mid-year default timing, one macro driver, horizon capped at the scenario length, 12-month PD from a single logit applied year by year. `references/methodology.md` lists these with the more advanced alternatives.

## Adapting
- More macro drivers or segment-specific models: build one workbook per segment (filter the CSVs), or add segment dummies as predictors.
- Different SICR rules (absolute PD change, rating notches): edit the Stage formula on the ECL sheet and the parameters on Assumptions — keep thresholds as named inputs, never hard-coded in formulas.
- Larger books (> ~20k dev rows): the in-cell Newton still works but recalc slows; reduce `--iters` to 8 or fit on a stratified sample and say so.

## Reference
- `references/methodology.md` — IFRS 9 paragraph mapping, the maths behind IRLS, validation thresholds, limitations, and a ready-made lecture plan with student exercises. Read it when the user is teaching, writing documentation, or asks "why" questions about the method.
