---
name: accrual-prepayment-schedules
description: "Prepares accrual, provision and prepayment schedules with amortisation, journal entries and support, applying matching and IAS 37 where relevant. Use when someone needs accruals for month end, a prepaid expenses schedule, amortisation of insurance or rent, unbilled cost estimates, or asks how to accrue an expense."
---

# 25 · Prepare accrual and prepayment schedules

*Category: Accounting & close. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Invoices/contracts and service periods
- Goods received not invoiced (GRNI) data
- Prior month schedule
- Materiality threshold

## Workflow

1. For prepayments: list each item with start date, end date, total, monthly amortisation, balance; generate monthly journal.
2. For accruals: identify services received but not invoiced (utilities, professional fees, bonuses, interest); estimate using contracts, POs or run rates.
3. Distinguish accruals from provisions (uncertain timing/amount; IAS 37 criteria).
4. Reverse prior month accruals or true up when invoices arrive.
5. Reconcile schedule closing balance to GL.

## Output

Prepayment schedule: Vendor | Description | Start | End | Total | Monthly | Opening | Additions | Amortised | Closing.
Accrual schedule: Description | Basis of estimate | Amount | Reversal | Support.
Journals for the month.

## Quality checks before handing over

- Schedule balances agree to GL
- Amortisation periods match service periods
- Estimates documented

## Common pitfalls

- Accruing without basis
- Not reversing accruals, causing double counting

## Related skills

- `journal-entry-documentation` (22 · Document journal entries & rationale)
- `month-end-close-checklist` (21 · Build month-end close checklists)
- `deferred-revenue-schedule` (30 · Manage deferred revenue schedules)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
