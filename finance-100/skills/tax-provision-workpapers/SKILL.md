---
name: tax-provision-workpapers
description: "Prepares income tax provision workpapers (IAS 12 / ASC 740): current tax from accounting profit with permanent and temporary adjustments, deferred tax, effective tax rate reconciliation and journals. Use when someone needs a tax provision, income tax expense calculation, ETR reconciliation, tax computation for year end or quarter, or Cambodian Tax on Profit estimates."
---

# 39 · Tax provision calculations & workpapers

*Category: Tax. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Profit before tax and trial balance
- List of non-deductible expenses and non-taxable income
- Temporary differences (depreciation, provisions, etc.)
- Statutory rate(s) and prepayments (verify current law)

## Workflow

1. Start from accounting profit before tax.
2. Add back non-deductible items; deduct non-taxable income (permanent differences).
3. Adjust for temporary differences to get taxable profit; apply loss carry-forwards per rules.
4. Compute current tax at the statutory rate; deduct prepayments/withholding credits to get payable.
5. Compute deferred tax movement from the deferred tax schedule.
6. Prepare ETR reconciliation: PBT × statutory rate → each reconciling item → tax expense.
7. Draft journals and disclosure notes.

## Output

- Tax computation schedule
- Current and deferred tax summary
- ETR reconciliation
- Journals and disclosure draft
- List of items needing tax adviser confirmation

## Quality checks before handing over

- Tax expense = current + deferred
- ETR reconciliation closes to tax expense
- Rates verified for the year

## Common pitfalls

- Using outdated rates
- Treating permanent differences as temporary

## Related skills

- `deferred-tax-schedule` (41 · Deferred tax asset/liability schedules)
- `tax-calendar-deadlines` (44 · Tax calendar & deadline management)
- `fixed-asset-depreciation-schedule` (26 · Maintain fixed asset & depreciation schedules)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
