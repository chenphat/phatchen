---
name: automated-report-templates
description: "Designs automated, refreshable report templates: data input tabs, mappings, formula-driven outputs, pivot or Power Query refresh, and checks, so monthly reports update with minimal manual work. Use when someone wants a reusable report template, to stop rebuilding reports monthly, or to automate Excel/Sheets reporting."
---

# 87 · Design automated report templates

*Category: Process & automation. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Current report and its data sources
- Refresh frequency
- Tools available

## Workflow

1. Separate layers: raw data → mapping → calculations → presentation.
2. Use mapping tables instead of hard-coded references.
3. Build checks (totals vs TB).
4. Document refresh steps.
5. Test with two periods of data.

## Output

Template file and refresh guide.

## Quality checks before handing over

- Refresh produces correct numbers for test periods
- Checks pass

## Common pitfalls

- Manual overrides inside formulas
- Templates that break when a new account or cost centre is added; use mapping tables with a check for unmapped items

## Related skills

- `spreadsheet-formulas` (90 · Write complex Excel & Google Sheets formulas)
- `python-finance-automation` (95 · Build Python scripts for finance automation)
- `monthly-management-report` (11 · Write monthly management reports)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
