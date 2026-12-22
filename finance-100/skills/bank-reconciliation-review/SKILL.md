---
name: bank-reconciliation-review
description: "Prepares and reviews bank reconciliations: matching statement lines to the cash book, outstanding cheques, deposits in transit, bank errors and unrecorded charges, with commentary and adjusting entries. Use whenever someone shares a bank statement and cash book, asks to do a bank rec, explain differences between bank and book balance, or is teaching bank reconciliation."
---

# 33 · Bank reconciliation review & commentary

*Category: Treasury & cash. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Bank statement for the period
- Cash book/GL cash account
- Prior reconciliation

## Workflow

1. Match transactions by amount, date and reference; use fuzzy matching for near matches.
2. Classify unmatched: outstanding cheques/payments, deposits in transit, bank charges/interest not in books, errors.
3. Prepare reconciliation: balance per bank ± timing items = adjusted bank; balance per books ± unrecorded items = adjusted books; both should equal.
4. Draft journals for items to record in books (charges, interest, direct debits).
5. Flag stale items (old outstanding cheques), unusual transactions and potential fraud indicators.
6. Write a short commentary.

## Output

Two-sided reconciliation statement, list of outstanding items with dates, adjusting journals, commentary.

## Quality checks before handing over

- Adjusted bank = adjusted books
- Prior period outstanding items cleared or explained

## Common pitfalls

- Adjusting the books for timing differences
- Ignoring unusual round transfers

## Related skills

- `account-reconciliation-review` (23 · Review account reconciliations)
- `daily-cash-position` (31 · Daily cash position reporting)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
