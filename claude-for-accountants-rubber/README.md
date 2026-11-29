# Claude for Accountants: Rubber Plantation Edition

A complete 31-lesson training course on using Claude in accounting work, applying **CIFRS for SMEs, Third Edition** (IFRS for SMEs Accounting Standard, February 2025). Every exercise uses a single **fictional** Cambodian case: **Tonle Latex Plantation Co., Ltd. (TLP)**, a rubber grower with a 100,000 ha Economic Land Concession granted in 2007 for 50 years.

## Course contents

| File | What it is |
|---|---|
| `00_Case_Study_TLP.md` | Company profile, framework map (SME Sections vs full CIFRS), land use, cohorts, ELC operating lease, financial statements |
| `01_Module1_Financial_Analysis.md` | 9 lessons: ratios, PVM, cost per tonne, Sections 17/34 bearer plants and produce, Section 20 ELC lease, NPV, scenarios |
| `02_Module2_Reports_Audit.md` | 7 lessons: management report, FS notes, board commentary, PBC, payroll testing, roll-forward, auditor queries |
| `03_Module3_Spreadsheets.md` | 6 lessons: formulas, data cleaning, pivots, depreciation with lease cap, lease schedule, reconciliations |
| `04_Module4_Client_Emails.md` | 5 lessons: Khmer/English emails, receivables, CEO explanations, GDT letters, board bad news |
| `05_Module5_Month_End.md` | 4 lessons: close checklist, accruals and cut-off, reconciliations, close automation, capstone |
| `07_Transition_SMEs_3E.md` | Transition workshop: Appendix A impact assessment, A49 deemed-cost exercise, Section 35 route, top-10 differences from full CIFRS |
| `06_Instructor_Guide.md` | Schedule, session plan, master answer key, common Claude errors, responsible-use rules |
| `materials/TLP_Practice_Workbook.xlsx` | 17 data sheets used in the exercises (planted errors for the audit and cleaning tasks) |
| `materials/TLP_Course_Manual.docx` | All of the above combined into one Word manual for printing |
| `tools/build_workbook.py` | Regenerates the workbook and computes the answer-key figures |

## Before teaching

* The Third Edition is effective for periods beginning on or after 1 January 2027. TLP early-applies it from 1 January 2025 (para A1). Section 20 Leases was **not** aligned with IFRS 16, so the ELC is an operating lease.
* Paragraph references are for orientation. Verify them against the official Standard before assessed use.

* All figures are illustrative. Tax rates, NSSF rates, GDT deadlines and legal limits marked **VERIFY** must be checked against current Cambodian sources before class.
* The Land Law 2001 caps a single ELC at 10,000 ha. The case simplifies this on purpose, which makes a good discussion point (see the case study, section 1).
