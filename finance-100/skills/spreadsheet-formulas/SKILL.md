---
name: spreadsheet-formulas
description: "Writes and explains complex Excel and Google Sheets formulas for finance: XLOOKUP/INDEX-MATCH, SUMIFS, dynamic arrays, LET/LAMBDA, financial functions (NPV, XNPV, IRR, XIRR, PMT, IPMT, SLN, DB), date logic and error handling. Use when someone needs a formula, fixes a broken formula, or wants to build a spreadsheet calculation."
---

# 90 · Write complex Excel & Google Sheets formulas

*Category: Data & technology. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- What the formula must do
- Sheet layout (columns, ranges)
- Excel or Sheets version

## Workflow

1. Clarify inputs and expected result with an example.
2. Write the formula; prefer readable forms (LET, named ranges).
3. Explain each part.
4. Provide test cases and edge cases (blanks, errors).
5. Offer an alternative for older versions if needed.

## Output

Formula, explanation, test example.

## Quality checks before handing over

- Formula tested on example
- Absolute/relative references correct

## Common pitfalls

- Volatile functions in large models
- Hard-coded values

## Related skills

- `automated-report-templates` (87 · Design automated report templates)
- `financial-data-cleaning` (91 · Clean and normalize financial datasets)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
