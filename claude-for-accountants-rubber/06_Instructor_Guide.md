# Instructor Guide

**Framework for the whole course:** CIFRS for SMEs, Third Edition (IFRS for SMEs Accounting Standard, February 2025). TLP early-applies it from 1 January 2025. Full-CIFRS figures appear only as comparisons.

## Course at a glance

| Module | Lessons | Contact hours | Main SME sections / cost topics |
|---|---|---|---|
| 0. Transition workshop (file 07) | 1 workshop | 3 | Appendix A, Section 35, A49 |
| 1. Claude for financial analysis | 9 | 9 | Ratios, PVM variance, cost per tonne, Sections 17/34/20/23/25/27, NPV, scenarios |
| 2. Faster reports & audit prep | 7 | 7 | Management reporting, notes (8.6/8.7), PBC, payroll analytics, Section 17 roll-forward, Section 27 |
| 3. Spreadsheets & data | 6 | 6 | Excel formulas, data cleaning, pivots, depreciation with lease cap, Section 20 schedule, reconciliations |
| 4. Client emails | 5 | 4 | Receivables (Section 11 incurred loss; Section 23 variable consideration), tax correspondence, board communication |
| 5. Month-end checklists | 4 | 4 + capstone | Accruals, cut-off (Section 23), Section 28 benefits, reconciliations, close automation |
| **Total** | **31 + workshop** | **≈33 h** | |

Suggested formats: (a) a 10-week module at 3 h/week for final-year Accounting students, or (b) a 4-day executive workshop for practising accountants.

## Session plan for each lesson (60 min)

| Min | Activity |
|---|---|
| 0–10 | Concept refresher (the Section, not the AI) |
| 10–20 | Live demo: the instructor runs the lesson prompt and the class critiques the output |
| 20–45 | Pairs run the practice task with the workbook and compare against the answer key |
| 45–55 | "Where was Claude wrong?" debrief, especially full-IFRS or 2015-edition answers |
| 55–60 | Exit question |

## Master answer key (CIFRS for SMEs 3E)

| Lesson | Key figure |
|---|---|
| 1.2 | Bearer-plant depreciation FY2026 = USD 8,592,000 |
| 1.3 | GM 40.6% → 44.1%; NM 23.6% → 27.3%; ROE 25.9%; D/E 0.44 → 0.36; current 2.7× → 3.6×; receivable days 39 → 45; interest cover 9.1× → 12.6× |
| 1.4 | Δ revenue +17.10m = price +11.08m + volume +6.24m + mix −0.22m |
| 1.5 | Cash cost ≈862/t (incl. ELC rent 7/t); full cost ≈1,108/t; average price 1,682.5/t; margin of safety 34% |
| 1.7 | ELC = operating lease; expense 600k/yr (50k/month); commitments 31/12/2025: 600 / 2,400 / 15,900 = 18,900k; replant life capped to 14.5 yrs |
| 1.8 | NPV A 5,116/ha vs B 4,547/ha → defer replanting unless ELC renewal is reasonably certain |
| 1.9 | Fixed costs 22,502k; PBT downside ≈16.2m, base ≈42.2m, upside ≈68.8m; breakeven ≈1,108/t |
| 2.1 | Unadjusted 11-month PBT 45.41m; pending November entries ≈1.72m |
| 2.2 | Bearer plants NBV 143,760k; operating lease commitments 18,900k |
| 2.5 | Exceptions: T0018 duplicate, T0187 ghost, T0121/T0034 shared bank, T0065 +100, T0089 rate 0.54, T0043 2,760 kg |
| 2.6 | NBV 31/12/2026 = 135,168k; storm derecognition 3.06m |
| 3.3 | Best clone PB 260 ≈1.60 t/ha; lowest GT 1 ≈1.34 t/ha |
| 3.4 | Replant 2036 charge 2,206,897/yr (14.5-year capped life) |
| 3.5 | Commitments 31/12/2026 = 18,300k; CIFRS 16 comparison: PBT 131,664 lower in 2026 |
| 3.6 | July shortfall 180 t ≈ USD 297,000 |
| 4.2 | Overdue: 94 / 56 / 48 / 5 days; undisputed Hanoi amount 848,190; total AR 5,873,700 |
| 4.5 | Audit adjustments 3,505,200 pre-tax (≈2.80m after tax) |
| 5.2 | Tapping accrual 758,880; GRNI 218,400; FOB revenue 1,275,000; depreciation 716,000 + 200,000; ELC rent 50,000 |
| Capstone | Adjusted 11-month PBT ≈ 44.96m before cost of sales on the shipment |
| File 07 A | A49: Dr bearer plants 14,056k / Cr DTL 2,811.2k / Cr RE 11,244.8k; extra depreciation 750k/yr; equity 31/12/2025 +10.04m |
| File 07 B | Section 35: Dr lease liability 6,931,106 / Cr ROU 6,189,078 / Cr RE 742,029; 2024 PBT +139,238 |

To regenerate the workbook and the full answer data: `python3 tools/build_workbook.py materials/TLP_Practice_Workbook.xlsx` (writes `TLP_Practice_Workbook_keys.json`).

## Common Claude errors to point out in class

1. **Applies full IFRS by default:** books a right-of-use asset for the ELC (IFRS 16), expected credit losses (IFRS 9) or capitalised borrowing costs (IAS 23). Always say "CIFRS for SMEs, **Third Edition**".
2. **Answers from the 2015 edition:** puts bearer plants in Section 34, or uses the old risks-and-rewards Section 23.
3. Says the Third Edition adopted IFRS 16. It did not; the IASB deferred that to the next comprehensive review.
4. Invents paragraph numbers. Make it quote the Section and check the number against the Standard.
5. Uses closing instead of average balances in ratios unless told otherwise.
6. Gives confident but outdated Cambodian tax rates and deadlines. **Always verify with GDT, NSSF and MoLVT publications.**
7. Forgets the cost-of-sales entry when recognising revenue cut-off, or treats a quality claim as bad debt instead of variable consideration.
8. "Fixes" messy data silently. Insist on a written cleaning log.

## Responsible-use rules for participants

* Use only company-approved Claude accounts for real client or company data.
* Pseudonymise personal data (names, bank accounts, ID numbers) before uploading.
* Claude drafts; a qualified person reviews, approves and is accountable.
* Keep a prompt and verification log for anything that goes into financial statements or tax filings.
* Cite primary sources (the Standard, the IFRS Foundation educational modules, Law on Taxation, Prakas, the ELC contract), never "Claude said". Paraphrase the educational modules; never copy their text or examples.

## Extension topics for advanced classes

* Consolidating a real multi-ELC group (each ELC ≤ 10,000 ha) under Section 9's third-edition control model, with intercompany latex sales to a central factory.
* Deferred tax (Section 29) on bearer plants where tax depreciation differs from book, and uncertain tax treatments (29.34A–D).
* KHR presentation currency for statutory filing: translation under Section 30, with the translation reserve in OCI.
* Sustainability: EUDR deforestation-free due diligence for EU-bound rubber.
* Smallholder outgrower schemes: buying latex from communities, pricing, controls, and Section 23 principal-vs-agent questions.
