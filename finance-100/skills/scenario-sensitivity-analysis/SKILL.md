---
name: scenario-sensitivity-analysis
description: "Runs base, upside and downside scenarios and sensitivity tables (one-way, two-way, tornado) on a model's key drivers to show how profit, cash or valuation respond. Use when someone asks 'what if', wants best/worst case, stress tests, sensitivity or data tables, tornado charts, or needs to know which assumptions matter most, including CVP 'what-if' questions in cost accounting."
---

# 03 · Run multi-scenario sensitivity analysis

*Category: FP&A · Financial planning. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- The model or the calculation to flex (P&L, cash, NPV, unit cost)
- List of candidate drivers and their plausible ranges
- Output metrics of interest (EBITDA, net income, cash low point, NPV, covenant headroom)
- Any correlations between drivers (e.g. volume falls when price rises)

## Workflow

1. Identify the 5-8 drivers that plausibly matter; agree ranges based on history or evidence, not arbitrary ±10%.
2. Run one-way sensitivities: flex each driver low/high holding others at base, record the change in the output metric.
3. Rank results in a tornado chart to show which drivers dominate.
4. Build two-way tables for the top two interacting drivers (e.g. price × volume, WACC × terminal growth).
5. Define coherent scenarios (base, upside, downside, severe) as combinations of driver values with a narrative for each, keeping correlated drivers consistent.
6. Where uncertainty is wide, optionally run a simple Monte Carlo (in Python) and report percentiles rather than a single number.
7. Report break-points: the value of a driver at which the decision or covenant flips.

## Output

- Scenario table: drivers (rows) × scenarios (columns), with the narrative for each
- Output comparison: metrics by scenario and difference from base
- Tornado chart and two-way sensitivity grid
- Break-even / tipping-point values and recommended actions or triggers

## Quality checks before handing over

- Base case reproduces the original model output exactly
- Scenario inputs are internally consistent
- Sign and size of each sensitivity is intuitive; investigate surprises
- Ranges are justified with evidence

## Common pitfalls

- Flexing everything by the same percentage, which hides the fact that some drivers are far more volatile
- Presenting a 'downside' that is still optimistic
- Ignoring correlations, creating impossible combinations

## Related skills

- `rolling-forecast` (02 · Create rolling 12-month forecasts)
- `breakeven-contribution-margin` (56 · Break-even & contribution margin analysis)
- `dcf-valuation` (52 · Run DCF valuation models)
- `roi-npv-investment-case` (57 · ROI & NPV analysis for investment cases)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
