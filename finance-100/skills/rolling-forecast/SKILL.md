---
name: rolling-forecast
description: "Creates and updates a rolling 12-month (or 18-month) forecast that re-forecasts forward periods each month from latest actuals and drivers. Use when someone mentions a rolling forecast, re-forecast, latest estimate (LE), outlook, 'forecast for the next 12 months', 3+9 / 6+6 forecasts, or wants to replace a static annual budget with continuous planning."
---

# 02 · Create rolling 12-month forecasts

*Category: FP&A · Financial planning. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Latest closed month actuals and the prior forecast
- Driver assumptions and any changes (pipeline, pricing, hiring plan, cost inflation)
- Forecast horizon and cadence (monthly 12-month rolling is the default)
- The budget, so forecast can be compared with it

## Workflow

1. Lock the actuals: replace the oldest forecast month with closed actuals and add a new month at the end of the horizon.
2. Review drivers with owners: what changed since last month (orders, churn, hiring, prices, FX)? Record each change with its reason.
3. Re-forecast at driver level, not by tweaking outputs; keep a log of manual overrides.
4. Compare the new forecast with the previous forecast and with budget; build a forecast-to-forecast bridge by driver.
5. Track forecast accuracy: for each closed month, record forecast error versus what was forecast 1, 3 and 6 months earlier.
6. Summarise the outlook: full-year landing (actual YTD + forecast), risks and opportunities with values and probability.

## Output

- Updated 12-month forecast table (month columns, actual months labelled 'A', forecast 'F')
- Full-year outlook: YTD actual + remaining forecast, versus budget and prior forecast
- Bridge: prior forecast → current forecast by driver
- Risks & opportunities register (description, value, probability, owner)
- Forecast accuracy table (MAPE or % error by line)

## Quality checks before handing over

- Actual months agree with the general ledger
- Horizon is still 12 months after the roll
- Every material change versus last forecast has a stated driver
- Full-year outlook arithmetic is correct (YTD actual + forecast remaining)

## Common pitfalls

- Anchoring on the budget and refusing to move the forecast when facts change
- Overwriting the previous forecast instead of keeping versions for accuracy tracking
- Forecasting at too much detail so the monthly update becomes a mini-budget

## Related skills

- `annual-budget-model` (01 · Build annual budget models from scratch)
- `scenario-sensitivity-analysis` (03 · Run multi-scenario sensitivity analysis)
- `cash-flow-forecast-13-week` (07 · Cash flow forecasting (13-week & annual))
- `budget-vs-actual-variance` (08 · Variance analysis — budget vs actuals)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
