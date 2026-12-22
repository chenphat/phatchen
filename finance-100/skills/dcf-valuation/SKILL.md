---
name: dcf-valuation
description: "Runs discounted cash flow valuations: free cash flow forecast, WACC (CAPM, country risk premium), terminal value (Gordon growth or exit multiple), enterprise to equity bridge and sensitivity tables. Use when someone asks what a business or project is worth, intrinsic value, DCF, WACC calculation, or valuation for investment, impairment or transactions."
---

# 52 · Run DCF valuation models

*Category: Strategic finance. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Forecast financials or a three-statement model
- Capital structure, beta, risk-free rate, market risk premium, country risk
- Net debt and other claims

## Workflow

1. Compute unlevered FCF = EBIT × (1 − t) + D&A − capex − ΔNWC.
2. Estimate WACC: cost of equity = Rf + β × MRP (+ country/size premium); after-tax cost of debt; target weights.
3. Calculate terminal value; cross-check exit multiple vs growth method.
4. Discount (mid-year convention if appropriate) and sum to enterprise value.
5. Bridge to equity value: EV − net debt − minorities − other claims + non-operating assets.
6. Sensitise WACC × g and key operating drivers; compare with multiples.

## Output

- FCF table, WACC build-up, TV, EV-to-equity bridge
- Sensitivity grids
- Valuation summary with range

## Quality checks before handing over

- Terminal value share of EV reasonable and disclosed
- g < long-run nominal growth
- Currency of cash flows matches discount rate

## Common pitfalls

- Inconsistent inflation between cash flows and discount rate
- Double-counting risk in cash flows and rate

## Related skills

- `three-statement-model` (51 · Build integrated 3-statement financial models)
- `scenario-sensitivity-analysis` (03 · Run multi-scenario sensitivity analysis)
- `lbo-deal-model` (53 · LBO analysis and deal modeling)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
