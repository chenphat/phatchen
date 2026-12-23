---
name: ia-cyber-risk
description: Cyber risk for IT and internal auditors (CISA skill 05). Use when auditing cybersecurity governance, assessing cyber risk, reviewing identity and access, vulnerability and patch management, incident response, backup and ransomware resilience, third-party/cloud security, or mapping controls to NIST CSF 2.0, ISO/IEC 27001:2022 or CIS Controls v8; or when applying the IIA Cybersecurity Topical Requirement. Works in Khmer or English.
---

# 05 Cyber Risk (CISA)

Cyber risk is the risk of loss from attacks on, or failures of, information systems. Auditors assess whether the organisation governs, protects, detects, responds and recovers effectively.

## Frameworks
- **NIST Cybersecurity Framework 2.0 (2024):** six functions: Govern, Identify, Protect, Detect, Respond, Recover
- **ISO/IEC 27001:2022 / 27002:2022:** ISMS and 93 controls in 4 themes (organisational, people, physical, technological)
- **CIS Critical Security Controls v8:** prioritised safeguards (IG1 = basic hygiene)
- **IIA Cybersecurity Topical Requirement:** minimum expectations when cyber is in scope of an engagement; check the IIA's current text and effective date
- **Local:** check sector rules (e.g. National Bank of Cambodia technology risk guidelines for banks) and personal-data laws in force

## Audit programme by NIST CSF 2.0 function
| Function | What to test | Evidence |
|---|---|---|
| Govern | Cyber strategy, roles, board reporting, risk appetite, policy approval, supply-chain risk | Board/committee minutes, policies, risk register |
| Identify | Asset inventory (hardware, software, data, cloud), data classification, risk assessments | CMDB, scan results vs inventory |
| Protect | MFA, privileged access, least privilege, patching SLAs, encryption, secure configuration, awareness training | Access lists, PAM logs, patch reports, training records |
| Detect | Logging and SIEM coverage, alert triage, threat intelligence | SIEM use cases, alert tickets, log retention |
| Respond | Incident response plan, roles, tabletop exercises, regulator/customer notification | IR plan, exercise reports, incident log |
| Recover | Backups (offline/immutable), restore tests, RTO/RPO, BCP/DR tests | Restore test evidence, DR reports |

## Top 10 cyber tests (start here)
1. MFA on email, remote access and all admin accounts
2. Privileged accounts: count, owners, review frequency, shared accounts
3. Leavers' access removed within the policy period (match HR leavers to active accounts)
4. Critical patches applied within the SLA
5. Vulnerability scan coverage and overdue critical findings
6. Backups: offline/immutable copy and a successful restore test in the last 12 months
7. Endpoint protection (EDR) coverage vs asset inventory
8. Phishing simulation results and training completion
9. Incident response plan tested in the last 12 months
10. Third parties with system access: due diligence and contract security clauses

## Cyber risk rating
Likelihood (threat × vulnerability) × Impact (confidentiality, integrity, availability; financial, regulatory, reputational). Express material risks in business terms, e.g. "a ransomware outage of the core system for 3 days".

## Quality checks
- [ ] Scope states which systems, sites and third parties are covered
- [ ] Evidence is system-generated where possible (not screenshots alone)
- [ ] Technical findings translated to business impact for the board
- [ ] Specialist (e.g. penetration tester) used where expertise is lacking, as GIAS competency requires

## Learning path
CISA Domain 5 (Protection of Information Assets). Pair with `ia-it-controls` (ITGCs) and `ia-data-analytics` (access analytics).
