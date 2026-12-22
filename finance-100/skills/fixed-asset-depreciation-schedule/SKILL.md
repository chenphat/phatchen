---
name: fixed-asset-depreciation-schedule
description: "Maintains the fixed asset register and depreciation schedules: additions, disposals, depreciation methods (straight-line, reducing balance, units), impairment and roll-forward reconciliation under IAS 16 / IAS 36, plus tax depreciation differences. Use when someone mentions fixed assets, PP&E, depreciation, asset register, disposals, gain or loss on sale, or capex capitalisation."
---

# 26 · Maintain fixed asset & depreciation schedules

*Category: Accounting & close. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Asset register: cost, date, class, useful life, residual value, method
- Additions and disposals for the period
- Tax depreciation rules (verify jurisdiction rates)

## Workflow

1. Validate additions against capitalisation policy and IAS 16 criteria; assign class and life.
2. Calculate depreciation per asset for the period (start from the month available for use).
3. Process disposals: remove cost and accumulated depreciation, compute gain/loss = proceeds − carrying amount.
4. Review for impairment indicators (IAS 36) and changes in useful life (prospective).
5. Prepare roll-forward: opening cost, additions, disposals, closing; opening accumulated depreciation, charge, disposals, closing; NBV.
6. Compare to tax depreciation to support deferred tax.

## Output

- Asset register extract and depreciation calculation
- PP&E roll-forward table (note-ready)
- Journals for depreciation and disposals
- Book vs tax difference schedule

## Quality checks before handing over

- Roll-forward agrees to GL
- No asset depreciated below residual
- Fully depreciated assets still in use reviewed

## Common pitfalls

- Expensing capital items or capitalising repairs
- Retrospective change of useful life (should be prospective)

## Related skills

- `capex-planning-justification` (06 · Capital expenditure planning & justification)
- `deferred-tax-schedule` (41 · Deferred tax asset/liability schedules)
- `lease-accounting-ifrs16` (29 · Lease accounting workpapers (IFRS 16))

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
