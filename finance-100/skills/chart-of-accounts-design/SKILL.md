---
name: chart-of-accounts-design
description: "Designs or rationalises a chart of accounts: numbering, hierarchy, segments (entity, department, project), mapping to financial statements and statutory/tax reporting. Use when someone is setting up books, implementing an ERP, has too many accounts, needs a COA for a Cambodian company, or wants mapping from local COA to IFRS/group reporting."
---

# 24 · Optimize chart of accounts structure

*Category: Accounting & close. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Current COA and account usage (balances, transaction counts)
- Reporting needs: management, statutory, tax, group
- ERP segment capabilities

## Workflow

1. Define the numbering scheme (e.g. 1 assets, 2 liabilities, 3 equity, 4 revenue, 5 COGS, 6 opex, 7 other income/expense, 8 tax).
2. Move analysis that belongs in dimensions (department, location, product, project) out of natural accounts.
3. Identify unused, duplicate and catch-all accounts; propose merges.
4. Map each account to financial statement lines, disclosure notes and tax forms.
5. Write account descriptions and usage rules.
6. Plan migration: old-to-new mapping table and opening balances.

## Output

- Proposed COA table: code, name, type, normal balance, FS line, description
- Old-to-new mapping
- Segment/dimension design

## Quality checks before handing over

- Every old account maps to a new one
- Mapping produces the same TB totals
- Statutory reporting requirements covered

## Common pitfalls

- Thousands of accounts used as a substitute for dimensions
- No owner for COA changes

## Related skills

- `erp-implementation-plan` (82 · Plan ERP implementation & migration)
- `finance-process-mapping` (83 · Map and document finance processes)
- `automated-report-templates` (87 · Design automated report templates)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
