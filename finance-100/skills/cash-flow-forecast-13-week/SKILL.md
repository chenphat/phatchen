---
name: cash-flow-forecast-13-week
description: "Builds direct-method 13-week cash flow forecasts and indirect annual cash forecasts, including receipts, payments, payroll, tax, debt service and minimum cash buffers. Use whenever someone asks about cash forecasting, liquidity runway, a 13-week cash flow, TWCF, 'will we run out of cash', weekly cash planning, or lender cash reporting."
---

# 07 · Cash flow forecasting (13-week & annual)

*Category: FP&A · Financial planning. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Opening bank balances by account and currency
- AR ageing and customer payment patterns; AP ageing and payment terms
- Payroll dates, tax payment dates, rent, loan repayments, capex
- Committed facilities and minimum cash requirement

## Workflow

1. Choose method: direct (receipts/payments by week) for 13 weeks; indirect (from forecast P&L and balance sheet) for 12-month or annual.
2. Forecast receipts customer by customer for large accounts, and by collection curves (e.g. % collected in week 1, 2, 3 after due date) for the rest.
3. Forecast payments: payroll calendar, supplier runs per terms, taxes per calendar, debt service per schedule, and one-offs.
4. Calculate weekly net flow, closing cash and headroom versus minimum cash and undrawn facilities.
5. Each week, roll forward and compare actual vs forecast by line (variance ≥ threshold explained).
6. Identify levers if headroom is thin: collections push, payment timing, facility draw, capex deferral.

## Output

- 13-week table: opening cash, receipts by category, payments by category, net flow, closing cash, facility headroom
- Chart of closing cash vs minimum cash line
- Variance report: last week's forecast vs actual
- Action list for the lowest-cash weeks

## Quality checks before handing over

- Opening cash agrees to bank statements
- Closing cash of week n equals opening of week n+1
- Receipts are not more optimistic than historical collection patterns
- Non-cash items (depreciation, accruals) excluded from the direct forecast

## Common pitfalls

- Forecasting receipts from invoices due rather than when customers really pay
- Forgetting quarterly or annual items (tax, insurance, bonuses)
- Mixing currencies without conversion

## Related skills

- `daily-cash-position` (31 · Daily cash position reporting)
- `short-term-liquidity-forecast` (32 · Short-term liquidity forecasting)
- `working-capital-optimization` (10 · Working capital optimization models)
- `debt-covenant-tracking` (35 · Debt covenant compliance tracking)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
