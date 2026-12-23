---
name: ia-it-controls
description: IT controls for IT and internal auditors (CISA skill 11). Use when auditing IT general controls (access to programs and data, program change, program development, computer operations), application controls (input, processing, output, interfaces), segregation of duties in ERP systems, system implementations, service organisations (SOC 1/SOC 2 reports), or mapping to COBIT 2019 and the ISACA ITAF. Works in Khmer or English.
---

# 11 IT Controls (CISA)

IT controls make system data and automated processes reliable. If IT general controls (ITGCs) fail, the auditor cannot rely on automated controls or system reports.

## Frameworks
- **COBIT 2019 (ISACA):** governance and management objectives for enterprise IT
- **ISACA ITAF (IT Assurance Framework):** standards for IT audit and assurance
- **COSO 2013 Principle 11:** selects and develops general controls over technology
- **SOC reports (AICPA SSAE 18 / ISAE 3402):** service organisation controls; SOC 1 for financial reporting, SOC 2 for security and availability

## ITGC domains and key tests
| Domain | Key controls | Tests |
|---|---|---|
| Access to programs and data | User provisioning approved; timely removal of leavers; periodic access reviews; privileged access restricted and logged; password/MFA settings | Sample new users → approval; HR leavers vs active users; evidence of review and actions; list of admins vs job roles; inspect configuration |
| Program change | Changes requested, tested, approved, migrated by someone other than the developer; emergency changes reviewed | Sample changes from the system change log (not the ticket list) → test and approval evidence; developer access to production |
| Program development / implementation | Project governance, user acceptance testing, data migration reconciliation, go-live approval | Inspect UAT sign-off, migration reconciliation |
| Computer operations | Batch jobs monitored, failures resolved; backups and restore tests; incident and problem management | Job logs, failure tickets, restore evidence |

## Application controls
| Type | Examples |
|---|---|
| Input | Mandatory fields, validation (format, range), duplicate checks, approval limits |
| Processing | Automated calculations (interest, depreciation, pricing), 3-way match (PO–GRN–invoice) |
| Output | Report completeness and accuracy, distribution restricted |
| Interfaces | Record counts and control totals reconciled between systems |

**Test of one:** if ITGCs are effective, an automated control can often be tested with one example per variation (plus a check that it has not changed). Confirm the approach with your methodology.

## Segregation of duties (SoD)
Build a conflict matrix (e.g. create vendor + approve invoice + release payment). Extract user–role assignments and run the conflicts (`ia-data-analytics`); review mitigating controls for accepted conflicts.

## Using SOC reports
Check the report type (Type II covers operating effectiveness over a period), the period covered, the scope of systems, exceptions noted, and the **complementary user entity controls** the organisation must operate itself. Bridge any gap between the report period and the year end.

## Evidence rules
- Get populations from the system itself (with the query/screenshot of parameters), and test completeness.
- Prefer system-generated evidence and configuration inspection over inquiry.
- Record dates, user IDs, and the tool used.

## Quality checks
- [ ] Systems in scope linked to the key financial or operational processes
- [ ] Populations complete and from the system
- [ ] Deficiencies evaluated for impact on reliance (which automated controls and reports are affected)
- [ ] Findings explained in business terms

## Learning path
CISA Domains 1 (audit process), 2 (governance and management of IT), 3 (acquisition, development and implementation), 4 (operations and business resilience). Pair with `ia-cyber-risk`.
