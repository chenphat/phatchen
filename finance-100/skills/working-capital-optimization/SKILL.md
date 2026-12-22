---
name: working-capital-optimization
description: "Models and improves working capital: DSO, DIO, DPO, cash conversion cycle, the cash released by improving each, and the action plan. Use when someone asks about working capital, cash conversion cycle, receivable or inventory days, payment terms, freeing up cash, or net working capital targets."
---

# 10 · Working capital optimization models

*Category: FP&A · Financial planning. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Revenue, COGS and purchases for the period
- AR, inventory and AP balances (monthly if possible) and ageing
- Payment terms by customer and supplier
- Benchmarks or targets

## Workflow

1. Calculate DSO = AR / revenue × days, DIO = inventory / COGS × days, DPO = AP / COGS (or purchases) × days, and CCC = DSO + DIO − DPO, using averages and consistent days.
2. Trend each metric monthly and compare to terms and benchmarks.
3. Quantify the cash impact of each day of improvement: e.g. one day of DSO = annual revenue / 365.
4. Diagnose drivers: overdue customers, disputes, billing delays; slow-moving stock, safety stock policy; early payments to suppliers.
5. Build an action plan with owner, target days, cash release and timeline; note trade-offs (supplier relationships, stock-outs, discounts).
6. Build the model so targets flow into the cash forecast.

## Output

- Working capital metrics table and trend chart
- Cash release by lever (bar chart or table)
- Action plan table with owners and dates

## Quality checks before handing over

- Days calculations use consistent bases and averages
- Seasonality considered
- Cash release figures reconcile to balance changes

## Common pitfalls

- Stretching suppliers in a way that harms supply or breaches terms
- Using period-end balances distorted by one-off events

## Related skills

- `cash-flow-forecast-13-week` (07 · Cash flow forecasting (13-week & annual))
- `short-term-liquidity-forecast` (32 · Short-term liquidity forecasting)
- `product-sku-margin` (64 · Product & SKU margin analysis)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
