---
name: financial-data-cleaning
description: "Cleans and normalises financial data: duplicates, inconsistent vendor or customer names, date and number formats, currencies, sign conventions, account mapping and missing values, with an audit trail of changes. Use when someone has messy exports, bank or ERP data that needs cleaning, mapping or standardising before analysis."
---

# 91 · Clean and normalize financial datasets

*Category: Data & technology. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- The dataset
- Target format
- Mapping tables

## Workflow

1. Profile data: types, blanks, duplicates, outliers.
2. Standardise formats (dates, numbers, currency).
3. Normalise names; map to master data.
4. Fix signs and categories.
5. Log every change; reconcile totals before vs after.

## Output

Clean dataset, change log, reconciliation of totals, script if repeatable.

## Quality checks before handing over

- Control totals unchanged unless documented
- Original file preserved

## Common pitfalls

- Silently dropping rows
- Cleaning the same file manually every month instead of fixing the source or scripting the steps

## Related skills

- `python-finance-automation` (95 · Build Python scripts for finance automation)
- `finance-sql-queries` (89 · Generate SQL queries for finance data)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
