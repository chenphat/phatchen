---
name: ia-data-analytics
description: Data analytics for internal and IT auditors (skill 02, CIA and CISA). Use when the user wants to analyse full populations of transactions, test controls with data, find anomalies, duplicates or gaps, run Benford's law, build audit analytics scripts in Excel, Python or SQL, set up continuous auditing, or turn an audit question into a data test. Works in Khmer or English.
---

# 02 Data Analytics (BOTH: CIA + CISA)

Analytics lets the auditor test 100% of a population instead of a sample, and points testing at the riskiest items.

## Workflow: from audit question to evidence
1. **Question.** State the risk and the assertion or control objective (e.g. "Are payments made only to approved vendors?").
2. **Data.** Identify the source tables and fields, the period, and the owner. Request extracts directly from the system or with IT; record the extraction query.
3. **Completeness and integrity.** Reconcile record counts and totals to the general ledger or a system report *before* analysing. Document it. (Without this the test is not reliable evidence.)
4. **Test.** Run the analytic (library below). Keep the script or formula so it is re-performable.
5. **Exceptions.** Filter results, remove false positives with a documented rule, then investigate the true exceptions with source documents.
6. **Conclusion.** Number of exceptions, value, root cause, and whether the control works.

## Test library
| Area | Test | Logic |
|---|---|---|
| Payments | Duplicate payments | Same vendor + amount + invoice no. (or similar) within N days |
| Payments | Vendor not in master / inactive vendor | Payment vendor ID not in the approved master file |
| Vendor master | Vendor–employee match | Match bank account, phone, address, tax ID between vendor and HR files |
| Purchasing | Split purchases | Several POs to one vendor just under an approval limit in a short window |
| Journals | Unusual entries | Weekend/holiday postings, round amounts, posted by unusual users, manual entries to revenue/cash near period end |
| Sales | Cut-off | Invoices dated around period end vs delivery dates |
| Payroll | Ghost employees | Paid staff not in HR active list; duplicate bank accounts |
| Access | Segregation of duties | Users holding conflicting roles (create vendor + approve payment) |
| Any amounts | Benford's law | First-digit distribution vs expected; investigate digits with large deviations (only for suitable, large, naturally occurring populations) |
| Any | Gaps and sequence | Missing or duplicate document numbers |

## Tools
- **Excel:** Power Query for loading, PivotTables, COUNTIFS for duplicates, XLOOKUP/INDEX-MATCH for joins, conditional formatting.
- **Python (pandas):** `df.duplicated(subset=[...])`, `merge(..., indicator=True)` for "not in master", `groupby` for splits.
- **SQL:** `GROUP BY ... HAVING COUNT(*) > 1`, `LEFT JOIN ... WHERE master.id IS NULL`.
- **Audit tools:** IDEA, ACL/Diligent HighBond, Power BI for dashboards.
When writing code, include the completeness check, comment each step, and output an exceptions file.

## Continuous auditing / monitoring
Turn repeatable tests into scheduled scripts (weekly or monthly), with thresholds, an owner for exceptions, and a log of follow-up. Agree with management which tests are monitoring (theirs) and which are auditing (yours).

## Visualising results
Show trend lines, top-N exceptions by value, and heat maps by business unit. One chart per message; label the units.

## Quality checks
- [ ] Data reconciled to source (count and value) and documented
- [ ] Script or formula saved and re-performable by a reviewer
- [ ] False-positive rules written down
- [ ] Exceptions investigated with documents, not just listed
- [ ] Personal data minimised and stored securely (data protection)

## Learning path
CIA: analytics and sampling in Part 2. CISA: Domain 1 (audit process) and Domain 4 (IS operations and business resilience, including data management). Practise with a sample AP file: duplicates, vendor–employee match, Benford.
