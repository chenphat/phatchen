# Module 3 — Spreadsheets & Data with Claude (6 lessons)

**Module outcome:** Participants use Claude to write and debug Excel formulas, clean field data, analyse yields and build depreciation and lease schedules. They test every formula on a few rows they can check by hand.

> **Tip:** Paste only the column headers and 5–10 sample rows into Claude, not the whole confidential file. Ask for formulas, then apply them in Excel yourself.

---

## Lesson 3.1 — Writing Excel formulas with Claude

**Data:** `Block_Yield_2025` (columns A Block, B Planting year, C Clone, D Tapped ha, E Kg DRC, F Tappers)

**Prompt to try**
```text
My Excel sheet has headers in row 1: Block | Planting year | Clone | Tapped ha | Kg DRC 2025 | Tappers.
Data in rows 2-61. Write formulas for new columns:
G Yield t/ha; H Years in tapping in 2025 (first tapping = planting year + 7);
I Ha per tapper; J Revenue at USD 1,682.5/t; K Flag "LOW" if yield < 85% of the clone average,
otherwise "OK". Use XLOOKUP/AVERAGEIFS. Explain each formula in one line.
```

**Expected formulas (row 2)**
* G2 `=E2/1000/D2`
* H2 `=2025-(B2+7)+1`
* I2 `=D2/F2`
* J2 `=E2/1000*1682.5`
* K2 `=IF(G2<0.85*AVERAGEIFS($G$2:$G$61,$C$2:$C$61,C2),"LOW","OK")`

**Practice task:** Break a formula on purpose, for example by deleting the `$` signs. Ask Claude to debug it from the error description.

---

## Lesson 3.2 — Cleaning messy field-weighing data

**Data:** `Field_Records_Messy` (122 rows typed by four clerks)

**Prompt to try**
```text
Here are 20 sample rows of weighing-station data. Identify every data-quality problem.
Then give me a step-by-step cleaning method in Excel Power Query (or formulas) to:
standardise dates (DD/MM/YYYY, Cambodian convention), block codes to 'B01'..'B12',
wet kg to a number, DRC to a decimal, supervisor names to proper case,
remove exact duplicates, and flag (not delete) outliers. Finally compute DRC kg = wet kg x DRC.
```

**Answer key: problems planted**
* Four date formats, including the ambiguous `mm/dd/yyyy`. Rows like 10/03/2026 must be resolved with the clerk because they could be 10 March or 3 October. The data is October only, so a day value above 12 that doesn't fit "October" points to the format.
* Block codes in five styles (`B03`, `b3`, `Blk 3`, `B-3`, `" B03 "`).
* Wet kg stored as text (`"3,412"`, `"3412 kg"`), plus `n/a`, a negative (−3,100) and an outlier of 41,000 that is probably 4,100.
* DRC written as a percentage (`"34.2%"`) and one value of 3.4 that is probably 0.34.
* Supervisor names in mixed case and spelling (`SOPHEA K.`, `Sophea`).
* Two exact duplicate rows.

**Teaching point:** Claude proposes fixes, but **the accountant decides** the corrections and writes them down. Keep a cleaning log, because auditors will ask for it.

---

## Lesson 3.3 — Yield analysis with PivotTables

**Prompt to try**
```text
Using the cleaned Block_Yield_2025 table, tell me how to build PivotTables showing:
(1) average yield t/ha by clone; (2) yield by planting year; (3) ha per tapper by block.
Then interpret the sample summary I paste (clone averages) for the plantation manager in 5 bullets:
which clone to prefer for replanting and what other factors to check (soil, slope, tapping system,
disease, tapper skill).
```

**Answer key (from the generated data, area-weighted):** PB 260 ≈ **1.60 t/ha**, RRIC 121 ≈ 1.52, RRIM 600 ≈ 1.36, GT 1 ≈ **1.34 t/ha**. PB 260 looks best. Students must still say the data isn't controlled for age or soil, and Claude should say the same. A correlation is not a recommendation.

---

## Lesson 3.4 — Depreciation schedule for cohorts with a lease cap

**Prompt to try**
```text
Build an Excel depreciation schedule for TLP bearer plants, cohorts 2008-2014 in rows,
years 2015-2057 in columns. Inputs per row: cost, first tapping year, useful life 25 years,
ELC expiry year 2057 (half year). Formula must: start depreciation in the first tapping year,
stop at the earlier of life end and ELC expiry, use straight line over the CAPPED life.
Add a replanted 2036 cohort (8,000 ha x USD 4,000) to prove the cap works.
Framework: CIFRS for SMEs 3E Section 17 (useful life considers legal limits such as lease expiry;
revenue-based depreciation is not permitted, 17.22).
Give me the single formula for cell F5 that can be copied across and down.
```

**Answer key:** All 2008–2014 cohorts depreciate at cost ÷ 25. The 2036 replant (cost USD 32m) first taps in 2043. Its capped life is 14.5 years, so the charge is **USD 2,206,897 a year** for 2043–2056 and half that in 2057. One working formula pattern:
`=IF(AND(F$4>=$C5,F$4<=MIN($C5+24,$E5)),$B5/MIN(25,$E5-$C5+0.5)*IF(F$4=$E5,0.5,1),0)`
where B = cost, C = first tapping year, E = 2057.

**Check:** the row total must equal cost. Ask Claude to add a check column.

**3E point:** Section 17.22 says a depreciation method based on revenue is **not appropriate**. A *units-of-production* method based on kg of latex tapped is still allowed, because it measures physical use, not revenue. Ask Claude to explain the difference and when TLP might prefer it.

---

## Lesson 3.5 — Building the ELC operating-lease schedule (Section 20)

**Prompt to try**
```text
TLP applies CIFRS for SMEs, Third Edition, and classifies its ELC as an operating lease (Section 20).
Payments: USD 600,000 each 31 December 2019-2056, final USD 300,000 on 30/6/2057.
Build in Excel: (1) a yearly schedule - payment, straight-line expense, accrual/prepayment at
year end, remaining commitment; (2) the commitments table at any chosen reporting date with
formulas for <=1 year, 1-5 years, >5 years (SUMIFS on the payment-year column);
(3) the monthly journal and the 31 December payment journal for 2026.
Extension: in a separate sheet, build the full CIFRS 16 schedule for comparison
(PV at 8%, interest, payment, closing; final-period interest uses (1.08^0.5 - 1)) and show
the difference in 2026 profit before tax.
```

**Answer key**
* Monthly: Dr 5500 ELC land rent 50,000 / Cr 2220 Accrued ELC rent 50,000.
* 31 December 2026: Dr 2220 Accrued ELC rent 600,000 / Cr Bank 600,000. The year-end accrual balance is nil.
* Commitments at 31/12/2026: ≤1 year 600k; 1–5 years 2,400k; >5 years 15,300k; total **18,300k**.
* Commitment formula example: `=SUMIFS(Payments,Year,">"&RptYear,Year,"<="&RptYear+1)` for the 1-year bucket, and so on for the others.
* **Comparison (CIFRS 16):** initial liability 7,112,821. 2026 interest 546,915 + ROU depreciation 184,749 = 731,664, compared with 600,000 rent under Section 20. **PBT is 131,664 lower under CIFRS 16 in 2026.** Over the full term the two models give the same total expense.

## Lesson 3.6 — Reconciliation checks: field → factory → sales

**Data:** `Rubber_Flow_2026`

**Prompt to try**
```text
Analyse the attached monthly rubber flow (tonnes DRC). For each month compute:
field-to-factory difference, processing loss % (production / intake), stock roll-forward check
(opening + production - sales = closing). Flag any month where the field-to-factory difference
exceeds 0.5% or the processing loss is outside 0.3%-0.7%. Suggest causes and the audit
evidence to collect. Value any shortfall at USD 1,650/t.
```

**Answer key**
* **July 2026:** field 8,250 t, intake 8,070 t → **180 t missing** (2.2%) ≈ **USD 297,000**. Possible causes: theft in transit, weighbridge error, wrong DRC testing, or a timing difference in truck receipts. Evidence to collect: truck delivery notes, GPS logs, weighbridge calibration certificates, DRC lab sheets.
* April: intake exceeds field by 4 t (0.15%). That is within tolerance and probably moisture or rounding.
* Processing loss is about 0.5% every month, and the stock roll-forward balances.

**Practice task:** Ask Claude to write the formula that flags exceptions automatically. Add it to the month-end checklist (Module 5).
