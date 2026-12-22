---
name: annual-budget-model
description: "Builds a complete annual operating budget from a blank sheet: revenue, COGS, opex by department, headcount, capex and a budgeted P&L, balance sheet and cash flow. Use whenever someone asks to create, set up or restructure a budget, an annual operating plan (AOP), a departmental budget or a budget template, or says they are starting budget season, even if they only mention 'next year's numbers' or a spreadsheet for planning."
---

# 01 · Build annual budget models from scratch

*Category: FP&A · Financial planning. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Entity, currency, fiscal year and the reporting framework
- Prior-year actuals (P&L by month, ideally by cost centre) and the current year forecast
- Strategic targets from management: growth, margin, headcount, cash floor
- Known drivers: price, volume, salary increments, inflation, FX, new products or sites
- Approval structure: who owns each line and who signs off

## Workflow

1. Agree the budget architecture: tabs for Assumptions, Revenue, COGS, Payroll, Opex by cost centre, Capex, Financial statements and Checks. Keep inputs on one sheet and colour-code inputs vs formulas.
2. Set the base: normalise prior-year actuals for one-offs (restructuring, windfalls, reclassifications) so the budget starts from a clean run-rate.
3. Build revenue bottom-up from drivers (units × price, customers × ARPU, capacity × utilisation) and reconcile it top-down to management's growth target. Show the gap explicitly.
4. Build COGS from standard costs or margin assumptions per product line; separate variable from fixed costs so the model flexes with volume.
5. Build payroll from a headcount roster (role, start month, salary, on-costs, increments) rather than a single lump; add vacancy factor.
6. Budget opex by cost centre using the right method per line: zero-based for discretionary spend, incremental for stable costs, contract-based for leases and licences.
7. Add capex and depreciation, then derive the budgeted balance sheet (working capital days, debt, equity) and an indirect cash flow so the three statements balance.
8. Phase every line by month using seasonality from history, not a flat /12, and list the key assumptions and risks on a summary page for approvers.

## Output

Deliver a workbook (use the xlsx skill if available) or a structured table set containing:
- **Assumptions** sheet with every driver, its source and owner
- **Monthly budget P&L**, balance sheet and cash flow, with full-year totals
- **Summary dashboard**: revenue, gross margin %, EBITDA, headcount, closing cash vs prior year and target
- **Bridge** from prior-year actual to budget (volume, price, cost inflation, new initiatives)
- **Checks** tab showing balance sheet balances, cash ties, monthly sums equal annual

## Quality checks before handing over

- Balance sheet balances in every month and cash flow closing cash equals balance sheet cash
- Monthly phasing sums exactly to annual figures
- No hard-coded numbers inside formulas; every input traceable to the assumptions sheet
- Budget vs prior year movements are explainable by a named driver
- Headcount cost per FTE is plausible compared with prior year

## Common pitfalls

- Spreading annual numbers evenly across months, which wrecks variance analysis later
- Building only a P&L so the cash consequences of the plan are invisible
- Mixing budget versions without version control; label each version and date it
- Letting sandbagged or 'hockey-stick' targets in without challenging the drivers

## Related skills

- `rolling-forecast` (02 · Create rolling 12-month forecasts)
- `driver-based-revenue-model` (04 · Build driver-based revenue models)
- `headcount-capacity-planning` (05 · Headcount and capacity planning)
- `budget-vs-actual-variance` (08 · Variance analysis — budget vs actuals)
- `zero-based-budgeting` (59 · Zero-based budgeting frameworks)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
