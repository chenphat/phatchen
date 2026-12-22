---
name: budget-vs-actual-variance
description: "Performs budget-vs-actual and forecast-vs-actual variance analysis, including flexible budgets and standard-cost variances (price, quantity/usage, efficiency, volume, mix, spending), and writes the commentary. Use whenever someone shares actuals and budget, asks why results differ from plan, needs BvA, flux or variance commentary, or studies material, labour and overhead variances in cost accounting."
---

# 08 · Variance analysis — budget vs actuals

*Category: FP&A · Financial planning. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Actuals and budget (and forecast/prior year) at the same granularity
- Volumes and standard costs/prices if decomposing variances
- Materiality thresholds (e.g. ±10% and ±$X)
- Business context: events, price changes, timing issues

## Workflow

1. Align data: same chart of accounts, period and sign convention (favourable/adverse clearly defined).
2. Calculate absolute and % variances; filter by materiality thresholds so commentary focuses on what matters.
3. Flex the budget to actual volume to separate the volume effect from price/efficiency effects.
4. Decompose: sales price, volume and mix variances; material price and usage; labour rate and efficiency; variable overhead spending and efficiency; fixed overhead spending and volume.
5. Classify each variance as timing, permanent, one-off, or error/misclassification.
6. Write commentary for each material variance: what happened, why, impact, whether it will recur, and the action.

## Output

- Variance table: Actual | Budget | Variance | % | F/A | Comment
- Variance decomposition schedule (with formulas shown) where volumes are available
- Executive summary of the top 3-5 drivers
- Forecast implications (what changes for the full year)

## Quality checks before handing over

- Variances sum to total difference (decomposition reconciles)
- F/A labels are correct for revenue vs cost lines
- Commentary explains cause, not just restating numbers
- Formulas: e.g. Material price variance = (AP − SP) × AQ; usage = (AQ − SQ) × SP

## Common pitfalls

- Commentary that says 'costs were higher than budget' without a reason
- Comparing actuals to a static budget when volume changed materially
- Ignoring offsetting variances that net to zero but hide problems

## Related skills

- `pl-commentary-automation` (15 · Automate P&L commentary writing)
- `monthly-management-report` (11 · Write monthly management reports)
- `revenue-bridge-waterfall` (18 · Revenue bridge & waterfall analysis)
- `rolling-forecast` (02 · Create rolling 12-month forecasts)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
