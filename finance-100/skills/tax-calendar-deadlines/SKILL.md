---
name: tax-calendar-deadlines
description: "Builds tax compliance calendars covering monthly, quarterly and annual filings and payments (VAT, withholding, salary tax, profit tax, prepayments, annual returns), with owners and reminders. Use when someone wants a tax calendar, filing deadline tracker, compliance schedule, or asks what tax returns are due and when."
---

# 44 · Tax calendar & deadline management

*Category: Tax. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Jurisdictions and taxes the entity is registered for
- Fiscal year end
- Owners and advisers

## Workflow

1. List each tax obligation with frequency, filing deadline, payment deadline and authority; mark items to verify against the current tax authority guidance.
2. Generate the calendar for the year with working-day adjustments.
3. Assign preparer, reviewer and lead time.
4. Add reminders and a status tracker.
5. Record evidence of filing and payment.

## Output

Calendar table: Tax | Period | Filing due | Payment due | Owner | Reviewer | Status | Evidence. Optional .ics or calendar entries.

## Quality checks before handing over

- Every registered tax covered
- Dates verified for the current year

## Common pitfalls

- Assuming deadlines from memory
- No backup owner

## Related skills

- `vat-gst-reconciliation` (40 · VAT / GST reconciliation & filing prep)
- `tax-provision-workpapers` (39 · Tax provision calculations & workpapers)
- `regulatory-filing-prep` (74 · Prepare regulatory filings)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
