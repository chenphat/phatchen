---
name: payment-run-workflow
description: "Designs and automates supplier payment runs: invoice selection by due date and terms, approval workflow, duplicate checks, bank file preparation and controls. Use when someone wants to streamline AP payments, build a payment proposal, set up approval rules, prevent duplicate or fraudulent payments, or automate weekly payment runs."
---

# 37 · Automate payment run workflows

*Category: Treasury & cash. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- AP open items with due dates and terms
- Cash available
- Approval matrix
- Bank file format or portal process

## Workflow

1. Select invoices due within the run window; prioritise critical suppliers and early-payment discounts worth taking.
2. Run checks: duplicate invoice numbers/amounts, vendor bank detail changes, blocked vendors, invoice not matched to PO/GRN.
3. Prepare payment proposal with totals by supplier and currency for approval.
4. Apply approval workflow per matrix; segregate preparer, approver, releaser.
5. Generate bank file / upload list; reconcile to approved proposal.
6. Post payments and confirm bank execution.

## Output

- Payment proposal table and summary
- Exceptions list from checks
- Workflow diagram and control matrix
- Script or template for selection (optional)

## Quality checks before handing over

- Bank file total equals approved total
- Vendor bank changes independently verified

## Common pitfalls

- Accepting bank detail changes by email without call-back
- Same person preparing and releasing payments

## Related skills

- `internal-controls-documentation` (72 · Document internal controls (SOX / ICFR))
- `python-finance-automation` (95 · Build Python scripts for finance automation)
- `cash-flow-forecast-13-week` (07 · Cash flow forecasting (13-week & annual))

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
