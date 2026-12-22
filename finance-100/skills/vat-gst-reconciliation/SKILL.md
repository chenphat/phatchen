---
name: vat-gst-reconciliation
description: "Reconciles VAT/GST output and input tax to the ledger and returns, checks invoice validity, and prepares the filing working papers. Use when someone prepares a VAT return, GST return, reconciles VAT accounts, has input VAT that does not match, or asks about monthly VAT filing (for example to Cambodia's GDT)."
---

# 40 · VAT / GST reconciliation & filing prep

*Category: Tax. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Sales and purchase listings with VAT amounts
- VAT GL accounts
- Prior returns
- Local VAT rules (rate, invoice requirements, deadlines; verify current)

## Workflow

1. Reconcile output VAT per sales listing to GL and to the return.
2. Reconcile input VAT per purchase listing to GL; exclude non-claimable input (non-business, missing valid tax invoice, blocked items).
3. Check invoice validity requirements (supplier VAT number, format, e-invoicing if applicable).
4. Compute net payable/refundable and carry-forward credit.
5. Investigate differences (timing, credit notes, imports, reverse charge).
6. Prepare the filing pack and payment schedule.

## Output

- VAT reconciliation: per listing | per GL | per return | difference
- Exceptions list (invalid invoices, missing VAT numbers)
- Draft return figures and payment due

## Quality checks before handing over

- Listings agree to GL
- Return equals reconciled figures
- Deadline noted

## Common pitfalls

- Claiming input VAT on invalid invoices
- Missing reverse-charge on imported services

## Related skills

- `tax-calendar-deadlines` (44 · Tax calendar & deadline management)
- `account-reconciliation-review` (23 · Review account reconciliations)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
