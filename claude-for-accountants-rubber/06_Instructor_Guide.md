# Instructor Guide

## Course at a glance

| Module | Lessons | Contact hours | Main CIFRS / cost topics |
|---|---|---|---|
| 1. Claude for financial analysis | 9 | 9 | Ratios, PVM variance, cost per tonne, CIAS 16/41, CIFRS 16, NPV, scenarios |
| 2. Faster reports & audit prep | 7 | 7 | Management reporting, FS notes, PBC, payroll analytics, CIAS 36 |
| 3. Spreadsheets & data | 6 | 6 | Excel formulas, data cleaning, pivots, depreciation and lease schedules, reconciliations |
| 4. Client emails | 5 | 4 | Receivables, CIFRS 9 ECL, tax correspondence, board communication |
| 5. Month-end checklists | 4 | 4 + capstone | Accruals, cut-off (CIFRS 15), reconciliations, close automation |
| **Total** | **31** | **≈30 h** | |

Suggested formats: (a) a 10-week module at 3 h/week for final-year Accounting students, or (b) a 4-day executive workshop for practising accountants.

## Session plan for each lesson (60 min)

| Min | Activity |
|---|---|
| 0–10 | Concept refresher (the accounting, not the AI) |
| 10–20 | Live demo: the instructor runs the lesson prompt and the class critiques the output |
| 20–45 | Pairs run the practice task with the workbook and compare against the answer key |
| 45–55 | "Where was Claude wrong?" debrief |
| 55–60 | Exit question |

## Master answer key (quick reference)

| Lesson | Key figure |
|---|---|
| 1.2 | Bearer-plant depreciation FY2026 = USD 8,592,000 |
| 1.3 | GM 40.9% → 44.4%; ROE 25.8%; D/E 0.49 → 0.40; receivable days 39 → 45; interest cover 8.2× → 11.3× |
| 1.4 | Δ revenue +17.10m = price +11.08m + volume +6.24m + mix −0.22m |
| 1.5 | Cash cost 855/t; full cost ≈1,109/t; average price 1,682.5/t; margin of safety 34% |
| 1.7 | Lease liability 1/1/2019 = 7,112,821; 2026 interest 546,915; closing 6,783,358; replant life capped to 14.5 years |
| 1.8 | NPV A 5,116/ha vs B 4,547/ha → defer replanting unless ELC renewal is reasonably certain |
| 1.9 | PBT downside ≈16.1m, base ≈42.1m, upside ≈68.6m; breakeven price ≈1,109/t |
| 2.1 | Unadjusted 11-month PBT 45.756m |
| 2.2 | Bearer plants NBV 143,760k; undiscounted lease payments 18,900k (0.6 / 2.4 / 15.9) |
| 2.5 | Exceptions: T0018 duplicate, T0187 ghost, T0121/T0034 shared bank, T0065 +100, T0089 rate 0.54, T0043 2,760 kg |
| 2.6 | NBV 31/12/2026 = 135,168k; storm derecognition 3.06m |
| 3.3 | Best clone PB 260 ≈1.60 t/ha; lowest GT 1 ≈1.34 t/ha |
| 3.4 | Replant 2036 charge 2,206,897/yr (14.5-year capped life) |
| 3.6 | July shortfall 180 t ≈ USD 297,000 |
| 4.2 | Overdue: 94 / 56 / 48 / 5 days; undisputed Hanoi amount 848,190; total AR 5,873,700 |
| 4.5 | Audit adjustments 3,505,200 pre-tax (≈2.80m after tax) |
| 5.2 | Tapping accrual 758,880; GRNI 218,400; FOB revenue 1,275,000; depreciation 716,000 + 200,000 + 15,396; lease interest 45,576 |

To regenerate the workbook and the full answer data: `python3 tools/build_workbook.py materials/TLP_Practice_Workbook.xlsx` (writes `TLP_Practice_Workbook_keys.json`).

## Common Claude errors to point out in class

1. Uses closing instead of average balances in ratios unless told otherwise.
2. Leaves out the final half-year ELC payment, or discounts it at a full year.
3. Applies CIAS 41 fair value to the trees themselves (pre-2016 thinking).
4. Gives confident but outdated Cambodian tax rates and deadlines. **Always verify with GDT and NSSF publications.**
5. Forgets the cost-of-sales entry when recognising revenue cut-off.
6. "Fixes" messy data silently. Insist on a written cleaning log.

## Responsible-use rules for participants

* Use only company-approved Claude accounts for real client or company data.
* Pseudonymise personal data (names, bank accounts, ID numbers) before uploading.
* Claude drafts; a qualified person reviews, approves and is accountable.
* Keep a prompt and verification log for anything that goes into financial statements or tax filings.
* Cite primary sources (CIFRS, Law on Taxation, Prakas, ELC contract), never "Claude said".

## Extension topics for advanced classes

* Consolidating a real multi-ELC group (each ELC ≤ 10,000 ha) under CIFRS 10, with intercompany sales of latex to a central factory.
* Rubber price hedging and CIFRS 9 hedge accounting (SICOM/SGX TSR20 futures).
* Sustainability reporting: EUDR deforestation-free due diligence for EU-bound rubber, and IFRS S1/S2 climate disclosures.
* Smallholder outgrower schemes: buying latex from communities, pricing, and the related controls.
