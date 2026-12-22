---
name: finance-sql-queries
description: "Writes and explains SQL for finance data: trial balances, GL detail, AR/AP ageing, revenue by customer, period comparisons, reconciliations and anomaly detection queries, with correct date logic and sign handling. Use when someone needs SQL against an accounting database, ERP tables, data warehouse or BigQuery/Snowflake for finance reporting."
---

# 89 · Generate SQL queries for finance data

*Category: Data & technology. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Database type and table schema
- Desired output
- Period definitions

## Workflow

1. Confirm schema and key relationships (GL lines, accounts, periods, entities).
2. Write the query with clear CTEs, explicit joins and date filters.
3. Handle debit/credit signs and currency.
4. Add validation query (totals vs TB).
5. Explain the query and performance considerations.

## Output

SQL with comments, sample output description, validation query.

## Quality checks before handing over

- Totals reconcile to known figures
- No accidental duplication from joins

## Common pitfalls

- Joins that duplicate lines
- Off-by-one date filters

## Related skills

- `financial-data-cleaning` (91 · Clean and normalize financial datasets)
- `python-finance-automation` (95 · Build Python scripts for finance automation)
- `mcp-data-connectors` (94 · Connect data sources via MCP connectors)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
