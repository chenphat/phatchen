---
name: erp-implementation-plan
description: "Plans finance ERP or accounting system implementations and migrations: requirements, design, data migration (COA, open items, balances), testing, cutover, training and hypercare. Use when someone is moving to a new ERP or accounting system (e.g. from spreadsheets or a small package), planning data migration or a go-live."
---

# 82 · Plan ERP implementation & migration

*Category: Process & automation. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Current systems and pain points
- Target system
- Timeline and resources

## Workflow

1. Define requirements and fit-gap.
2. Design COA, dimensions, workflows and reports.
3. Plan data migration: what to migrate, cleansing, mapping, validation (TB tie-out).
4. Plan testing (unit, integration, UAT) and parallel run.
5. Cutover plan, training and hypercare.

## Output

Project plan with phases, migration mapping and validation checklist, cutover runbook.

## Quality checks before handing over

- Migrated balances tie out
- UAT sign-off

## Common pitfalls

- Migrating dirty data
- Underestimating training

## Related skills

- `chart-of-accounts-design` (24 · Optimize chart of accounts structure)
- `finance-tech-stack-evaluation` (85 · Finance tech stack evaluation & selection)
- `finance-transformation-roadmap` (86 · Build finance transformation roadmaps)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
