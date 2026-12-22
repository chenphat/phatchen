---
name: three-statement-model
description: "Builds integrated three-statement models where the income statement, balance sheet and cash flow statement link and balance, with supporting schedules (revenue, working capital, PP&E, debt, equity, tax). Use when someone needs a financial model, projections, a 3-statement model, a model for a business plan or loan application, or a forecast that must balance."
---

# 51 · Build integrated 3-statement financial models

*Category: Strategic finance. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Historical financial statements (2-3 years)
- Projection assumptions
- Projection period and frequency

## Workflow

1. Lay out tabs: Assumptions, Historicals, IS, BS, CF, schedules, Checks.
2. Project revenue and costs from drivers.
3. Build schedules: working capital (days), PP&E (capex, depreciation), debt (drawdowns, repayments, interest), equity and dividends, tax.
4. Link: net income → retained earnings and CF; D&A → CF; working capital changes → CF; closing cash → BS.
5. Handle circularity (interest on average debt) with a switch or iterative calc.
6. Add balance check, cash check and ratio analysis.

## Output

Workbook with linked statements, schedules, checks, and summary outputs (ratios, charts).

## Quality checks before handing over

- Balance sheet balances every period
- CF closing cash equals BS cash
- Retained earnings roll-forward correct

## Common pitfalls

- Plugging cash to force balance
- Hard-coded numbers in projection formulas

## Related skills

- `dcf-valuation` (52 · Run DCF valuation models)
- `lbo-deal-model` (53 · LBO analysis and deal modeling)
- `annual-budget-model` (01 · Build annual budget models from scratch)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
