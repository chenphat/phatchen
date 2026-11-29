# Module 2 — Faster Reports & Audit Prep (7 lessons)

**Framework:** CIFRS for SMEs, Third Edition (2025).

**Module outcome:** Participants use Claude to draft management reports and financial statement notes, prepare for the statutory audit and test controls. The source documents stay the evidence; Claude only speeds up the drafting.

---

## Lesson 2.1 — Drafting the monthly management report from a trial balance

**Data:** `Trial_Balance_Nov26` (unadjusted, 11 months)

**Prompt to try**
```text
Act as TLP's finance manager. From the attached unadjusted TB at 30 Nov 2026 (11 months):
1. Map each account to a management P&L and balance sheet (USD '000).
2. Note which month-end entries are NOT yet posted (see TB note) and estimate their effect.
3. Draft a 1-page management report: headline KPIs, P&L, balance sheet, cash, 5 key messages.
Do not invent numbers that are not in the TB; label estimates clearly.
```

**What good output looks like**
* YTD revenue USD 131.4m. Expenses posted: tapping 33.6m, upkeep 17.4m, processing 9.3m, depreciation (Jan–Oct) 9.16m, ELC land rent (Jan–Oct, Section 20 operating lease) 0.5m, selling 3.65m, admin 5.48m, finance 6.9m. **Unadjusted PBT ≈ USD 45.41m.**
* Still to post for November (see 5.2): bearer-plant depreciation 716k, factory 200k, ELC rent accrual 50k and the tapping-wage accrual (759k). Together these cut PBT by roughly USD 1.7m.
* The balance sheet should flag AR of USD 5.87m, which ties exactly to the AR ageing (Lesson 4.2), and a fixed deposit of USD 30m.

**Practice task:** Ask Claude to add a "questions for the estates" section, for example why finance cost of USD 6.9m is above the expected run-rate. Expected loan interest for 2026 is about USD 3.99m (about 3.66m for 11 months). Under Section 20 there is no lease interest. Students should investigate, for example whether the USD 30m fixed-deposit interest was netted wrongly or the loan fee was expensed instead of amortised through the effective interest rate (Section 11). Claude should not guess.

---

## Lesson 2.2 — Writing notes to the financial statements (CIFRS for SMEs 3E)

**Prompt to try**
```text
Draft notes for TLP's FY2025 financial statements under CIFRS for SMEs, Third Edition
(early-applied from 1 Jan 2025):
(a) Statement of compliance, including early application of the third edition (A1);
(b) Material accounting policy information - bearer plants (Section 17), agricultural produce
    (Section 34), inventories (Section 13), revenue (Section 23), leases (Section 20),
    borrowing costs (Section 25);
(c) Note - bearer plants reconciliation by class (17.31): cost, accumulated depreciation,
    opening/closing, depreciation method and useful life, with the cohort table;
(d) Note - operating lease commitments (Section 20 lessee disclosures): future minimum lease
    payments within 1 year, 1-5 years, after 5 years; lease expense recognised;
(e) Judgements (8.6) - ELC classified as an operating lease; useful life limited by ELC expiry -
    kept separate from estimation uncertainty (8.7) - useful lives, impairment indicators;
(f) Transition note - effect of applying the third edition (Appendix A).
Use the attached schedules. Flag disclosures you could not complete from the data.
```

**Answer key extracts**
* Bearer plants 31/12/2025: cost 214,800k; accumulated depreciation 71,040k; **NBV 143,760k**; charge for the year 8,592k; straight line over 25 years from first tapping, limited to ELC expiry.
* Operating lease commitments at 31/12/2025: within 1 year 600k; 1–5 years 2,400k; after 5 years: 2031–2056 is 26 × 600k = 15,600k plus 300k in 2057 = **15,900k**. Total **18,900k**. Lease expense recognised: 600k.
* Transition note: there is no quantitative effect on recognised amounts. TLP did not elect A49, revenue amounts are unchanged, and Section 12 applies prospectively. Describe the policy changes, especially that bearer plants are now presented within PPE (Section 17) rather than as biological assets.

**Check:** Claude often writes IFRS 16 wording such as "right-of-use asset". Under Section 20 that is wrong for an operating lessee, so delete it. Also check that the policies are entity-specific "material accounting policy information" rather than copied text from the Standard.

## Lesson 2.3 — Board pack variance commentary

**Prompt to try**
```text
Write variance commentary for TLP's FY2025 board pack comparing actual to prior year.
Rules: lead with the number, explain the driver, quantify, state action.
Max 3 sentences per line item. Items: revenue, cash production cost, gross margin,
admin, finance cost, receivables. Use the PVM result: price +11.08m, volume +6.24m, mix -0.22m.
```

**Model line (revenue):** "Revenue rose USD 17.1m (+12.9%) to USD 149.7m. Higher prices across all grades added USD 11.1m and 4,000 t of extra volume added USD 6.2m, partly offset by a USD 0.2m shift towards SVR 20. Sales will push more 3L contracts in 2026 to restore the mix."

**Practice task:** Paste a deliberately vague commentary ("costs went up due to various factors"). Ask Claude to critique it against the rules.

---

## Lesson 2.4 — Preparing the PBC (Prepared-by-Client) list for the statutory audit

**Prompt to try**
```text
Generate a PBC list for TLP's FY2026 statutory audit by a KICPAA-registered firm.
Organise by FS area. For each item: document, period, owner, due date (audit fieldwork 15 Feb 2027),
and the audit assertion it supports. Framework: CIFRS for SMEs, Third Edition (first year of
early application - include transition workings). Include plantation-specific items: ELC contract and
amendments, land-fee receipts, cohort cost ledgers, hectare surveys/GIS maps, yield and
weighbridge reports, stock-count sheets, rubber-flow reconciliation, export documents and
Incoterms, NSSF and GDT filings, environmental and community commitments.
```

**What good output looks like:** a table of 35–50 items. Each item links to an assertion. For example: **existence** of bearer plants (GIS survey and field inspection), **completeness** of operating lease commitments disclosed (ELC contract and fee schedule), **cut-off** of revenue (bills of lading around 31 Dec), **valuation** of inventory (net realisable value against December SVR prices), and **rights and obligations** (ELC title and any mortgage over the concession).

**Practice task:** Turn the list into a tracker in the workbook with columns Status / Date sent / Auditor comment.

---

## Lesson 2.5 — Testing the tapping payroll with Claude (data analytics)

**Data:** `Tapper_Master`, `Tapping_Payroll_Oct26` (152 lines, 6 exceptions planted)

**Prompt to try**
```text
You are an internal auditor. Compare the October 2026 tapping payroll to the tapper master file.
Perform these tests and list every exception with tapper ID and USD impact:
1. Duplicate payments (same ID paid more than once)
2. Payee not in master (ghost employee)
3. Two or more tappers sharing a bank account
4. Gross pay not equal to kg x rate (tolerance USD 0.05)
5. Rate different from USD 0.45/kg
6. Kg outside a reasonable range (flag > 2x the median)
Then summarise the control weaknesses and recommend controls.
```

**Answer key: the six exceptions**

| # | Test | Tapper | Finding |
|---|---|---|---|
| 1 | Duplicate | T0018 | Paid twice (second line is an exact copy) |
| 2 | Ghost | T0187 | Not in master; paid USD 407.25 |
| 3 | Shared bank account | T0121 & T0034 | Same ABA account number |
| 4 | Gross ≠ kg × rate | T0065 | Gross overstated by USD 100 |
| 5 | Wrong rate | T0089 | Paid USD 0.54/kg instead of 0.45 |
| 6 | Excessive kg | T0043 | 2,760 kg, about 3× the median (~840 kg) |

**Data privacy point:** In real life, pseudonymise names and bank numbers before uploading. Claude can still run every test above on codes.

**Recommended controls:** a payroll system that blocks duplicate IDs, monthly master-file review by HR, unique bank-account validation, a locked piece-rate table, and reconciling total kg paid to weighbridge DRC for each block.

---

## Lesson 2.6 — Bearer plants roll-forward and the fixed-asset register

**Prompt to try**
```text
Under CIFRS for SMEs 3E Section 17, prepare a bearer plants roll-forward for FY2026 by cohort: opening cost, additions,
disposals, closing cost, opening accumulated depreciation, charge, closing accumulated depreciation,
closing NBV. Assume no additions. Also test: does any cohort's useful life end after the ELC
expiry 30/6/2057? Present as a table and the Excel formulas for one row.
```

**Answer key:** FY2026 charge 8,592k; closing accumulated depreciation 79,632k; **NBV 31/12/2026 = 135,168k**. No cohort passes 2057, because the last life ends in 2045.

**Extension:** If 1,500 ha of the 2010 cohort were destroyed by storm in 2026, ask Claude to calculate the derecognition loss: 1,500 × 3,400 × (1 − 10/25) = **USD 3.06m**, assuming the loss falls at year-end after 10 years of depreciation. Ask for the journal entry too: Dr Loss on derecognition / Cr Bearer plants (cost 5.1m less accumulated depreciation 2.04m), under Section 17.27–17.30. Any insurance compensation is recognised in profit or loss only when it becomes receivable (17.25).

---

## Lesson 2.7 — Answering auditor queries and the management letter

**Scenario:** The auditor raises three points:
1. "Bearer plants: provide evidence that the planted area of 62,000 ha exists and is productive."
2. "The rubber price fell 15% after year-end. Have you considered impairment?"
3. "The July 2026 rubber flow shows 180 t not received at the factory."

**Prompt to try**
```text
Draft TLP management's response to each auditor point. For each: (a) facts and evidence
we will provide, (b) our accounting position with CIFRS reference, (c) agreed action and owner.
Tone: cooperative, factual, no admissions beyond the facts. For point 2, outline a Section 27
impairment test (recoverable amount = higher of fair value less costs to sell and value in use)
for the plantation cash-generating unit, limited to the remaining ELC term.
```

**What good output looks like**
* **Point 1:** a GIS or drone survey, block-level tapping registers and the yield by block (Block_Yield_2025).
* **Point 2:** a post-year-end price fall is a non-adjusting event (Section 32) and also an indicator to consider at the next reporting date (Section 27). Run value in use over the cash flows to 2057 for the CGU (bearer plants + factory). Under Section 20 the ELC has no ROU asset in the CGU, but the rent payments are part of the cash outflows. With a 34% margin of safety (Lesson 1.5) impairment is unlikely, but document the test.
* **Point 3:** the investigation is in progress (Lesson 3.6). Quantify about USD 297k at USD 1,650/t, report to the audit committee and tighten the weighbridge controls.
