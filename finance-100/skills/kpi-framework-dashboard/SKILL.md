---
name: kpi-framework-dashboard
description: "Designs finance KPI frameworks and dashboards: choosing metrics tied to strategy, defining formulas and owners, setting targets and thresholds, and laying out the dashboard. Use when someone asks for KPIs, metrics, a scorecard, balanced scorecard, finance dashboard, CFO dashboard, or wants to know what to measure."
---

# 09 · Design KPI frameworks and dashboards

*Category: FP&A · Financial planning. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Strategy and objectives of the business or unit
- Audience (board, management, operations) and decisions they make
- Available data sources and refresh frequency
- Existing KPIs and pain points

## Workflow

1. Start from objectives: for each objective list the decision it informs and 1-3 KPIs that move with it (mix leading and lagging indicators).
2. Write a KPI dictionary: name, formula, data source, frequency, owner, target, thresholds (red/amber/green), and caveats.
3. Limit to 8-12 headline KPIs per audience; push the rest to drill-downs.
4. Design the layout: headline tiles with trend and target, then trends, then drill-down tables; consistent periods and units.
5. Specify data refresh, validation rules and who certifies the numbers.
6. Pilot with users and remove metrics nobody uses.

## Output

- KPI dictionary table
- Dashboard wireframe or built dashboard (use dataviz skill or an artifact page)
- Data lineage notes and refresh schedule

## Quality checks before handing over

- Each KPI has one clear formula and owner
- KPIs cover financial and operational drivers
- Targets are consistent with the budget

## Common pitfalls

- Dashboards with 40 metrics and no story
- Vanity metrics that do not drive decisions
- Different teams calculating the same KPI differently

## Related skills

- `dataviz-framework` (92 · Design data visualization frameworks)
- `monthly-management-report` (11 · Write monthly management reports)
- `unit-economics-analysis` (55 · Unit economics analysis (CAC, LTV, payback))

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
