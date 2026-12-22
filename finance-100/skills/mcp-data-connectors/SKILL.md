---
name: mcp-data-connectors
description: "Plans and uses MCP connectors to bring finance data (ERP, accounting software, spreadsheets, data warehouses, CRM) into Claude workflows, including access scoping, data minimisation and validation. Use when someone wants Claude to read data from QuickBooks, Xero, Google Sheets, Snowflake, BigQuery or another system, or asks how to connect finance tools to Claude."
---

# 94 · Connect data sources via MCP connectors

*Category: Data & technology. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Systems and data needed
- Available connectors
- Access and security requirements

## Workflow

1. Identify systems and the specific data required.
2. Check available connectors; propose read-only access where possible.
3. Define queries/extracts and validation against known totals.
4. Document data handling and confidentiality.
5. Build the workflow and test.

## Output

Connector plan, access scope, workflow steps, validation checks.

## Quality checks before handing over

- Least-privilege access
- Totals validated

## Common pitfalls

- Granting write access unnecessarily
- Pulling full datasets with personal data when only aggregates are needed

## Related skills

- `finance-sql-queries` (89 · Generate SQL queries for finance data)
- `python-finance-automation` (95 · Build Python scripts for finance automation)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
