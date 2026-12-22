---
name: python-finance-automation
description: "Writes Python (pandas, openpyxl) scripts for finance automation: consolidating spreadsheets, reconciliations, matching, report generation, schedules and data validation, with logging and tests. Use when someone wants to automate a finance task with Python, process Excel files, match transactions, or build a repeatable script."
---

# 95 · Build Python scripts for finance automation

*Category: Data & technology. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Input files and formats
- Desired outputs
- Rules and edge cases

## Workflow

1. Clarify inputs, outputs and rules with a sample.
2. Write modular script with clear functions, logging, and input validation.
3. Include reconciliation checks (control totals).
4. Test on sample data; handle edge cases.
5. Document usage.

## Output

Script, README, sample output, test results.

## Quality checks before handing over

- Control totals match
- Script reproducible

## Common pitfalls

- Hard-coded paths
- Silent failures

## Related skills

- `financial-data-cleaning` (91 · Clean and normalize financial datasets)
- `automation-opportunity-assessment` (84 · Identify RPA and automation opportunities)
- `bank-reconciliation-review` (33 · Bank reconciliation review & commentary)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
