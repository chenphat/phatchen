# Module 1 — Claude for Financial Analysis (9 lessons)

**Framework:** CIFRS for SMEs, Third Edition (IFRS for SMEs Accounting Standard, February 2025). Section references are to the Standard. Verify every paragraph number against the official text before using it in an assessed answer or a deliverable.

**Module outcome:** Participants use Claude to analyse a rubber plantation's performance and accounting judgements. Every output is checked against the source data and CIFRS for SMEs 3E before anyone relies on it.

**Standard prompt frame used throughout the course (R-C-T-F-C):**

| | Meaning | TLP example |
|---|---|---|
| **R**ole | Who Claude should act as | "Act as a senior accountant in Cambodia applying CIFRS for SMEs, Third Edition" |
| **C**ontext | Facts, data, standards | Case facts, workbook sheet, the relevant Section |
| **T**ask | One clear job | "Calculate and explain the price/volume/mix variance" |
| **F**ormat | Shape of the answer | Table + 5 bullet commentary, USD '000 |
| **C**heck | How Claude should self-verify | "Show workings, reconcile to total revenue, cite Sections, list assumptions" |

> **Framework tip for every prompt:** say "CIFRS for SMEs, **Third Edition** (2025)". Otherwise Claude may answer from the 2015 edition (for example, bearer plants in Section 34, or the old Section 23) or from full IFRS (for example, IFRS 16 leases or IFRS 9 expected credit losses).

---

## Lesson 1.1 — Working safely and effectively with Claude

**Outcome:** Write a structured prompt and apply TLP's data-handling rules.

**Key points**
1. Claude is a drafting and analysis assistant. It is not the preparer of record. The accountant signs and is responsible.
2. **Confidentiality:** before uploading, remove personal data such as tapper names, bank accounts and ID numbers. Replace them with codes (T0001). Follow company policy and the Law on Personal Data Protection when it applies.
3. Claude can be wrong on **local rules**: tax rates, GDT deadlines, NSSF ceilings, Prakas numbers. It can also mix up the **2015 and 2025 editions** of the SME Standard. Always confirm with the primary source.
4. Ask Claude to **show workings** so you can check its arithmetic.

**Prompt to try**
```text
Act as a senior accountant for a Cambodian rubber plantation reporting under CIFRS for SMEs,
Third Edition (2025).
Context: I will paste case facts for Tonle Latex Plantation (TLP), a fictional 100,000 ha ELC
signed 1 July 2007 for 50 years.
Task: Summarise in 8 bullets the main accounting areas an auditor would focus on.
Format: bullet list, each bullet = area + relevant Section of the SME Standard + why it is risky.
Check: flag anything that differs between the 2015 and 2025 editions, and anything you are unsure
applies in Cambodia, so I can verify it.
```

**What good output looks like:**
- Bearer plants (Section 17, new in 3E)
- Latex produce at harvest (Section 34)
- ELC as an operating lease and commitments disclosure (Section 20)
- Impairment when rubber prices fall (Section 27)
- Revenue, Incoterms cut-off and moisture claims as variable consideration (Section 23)
- Inventory and processing loss (Section 13)
- Borrowing costs expensed (Section 25)
- Receivables impairment on the incurred-loss model (Section 11)
- Taxes, NSSF and seniority indemnity (Sections 28–29)
- Land rights and community and environmental obligations (Section 21)

**Practice task:** Rewrite this weak prompt using R-C-T-F-C: *"tell me about rubber accounting"*. Compare the two outputs. Then run the strong prompt again without "Third Edition" and spot the differences.

---

## Lesson 1.2 — Building a reusable company context ("Project knowledge")

**Outcome:** Create a one-page TLP context brief and load it into a Claude Project, so you don't have to retype the facts in every chat.

**Steps**
1. Open a Claude **Project** called "TLP Finance".
2. Upload: Case_Facts, Planting_Cohorts, the accounting policies (draft them in Lesson 2.2), and the chart of accounts from Trial_Balance_Nov26.
3. Add **custom instructions**:

```text
You support the finance team of Tonle Latex Plantation Co., Ltd. (fictional).
- Framework: CIFRS for SMEs, Third Edition (2025), early-applied from 1 Jan 2025.
  Never apply full IFRS (IFRS 16, IFRS 9 ECL, IAS 23 capitalisation) unless I ask for a comparison.
- Currency USD; KHR 4,100 = USD 1 for tax illustrations.
- Bearer plants: Section 17, cost model, 25 years from first tapping, limited by ELC expiry 30/6/2057.
- Latex: Section 34, fair value less costs to sell at harvest, then Section 13.
- ELC: Section 20 operating lease, USD 600,000 a year straight line.
- Borrowing costs expensed (Section 25). Receivables impairment: Section 11 incurred loss.
- Always show workings, cite Sections, state assumptions, and mark Cambodian tax/legal points "VERIFY".
- Write in clear English; give a Khmer summary when asked.
```

**Practice task:** Ask the Project *"What is the depreciation charge for bearer plants in FY2026 and why?"* Expected answer: **USD 8,592,000**. All seven cohorts are in their productive life and none passes 2057 (Section 17.18–17.21).

---

## Lesson 1.3 — Ratio analysis of FY2024 vs FY2025

**Data:** `Financial_Statements` (CIFRS for SMEs 3E, 2024 restated)

**Prompt to try**
```text
Using the attached TLP statements (USD '000), calculate for 2024 and 2025:
gross margin, net margin, ROE (average equity), debt-to-equity (bank loan),
current ratio (treat USD 6,000k of loan as current), receivable days (365),
interest cover (EBIT / finance cost), revenue per planted hectare (62,000 ha).
Present a table, then 6 bullets of commentary for the Board. Show the formula used for each ratio.
Then explain how the ratios would differ if TLP applied full CIFRS 16 to the ELC.
```

**Answer key**

| Ratio | 2024 | 2025 |
|---|---|---|
| Gross margin | 40.6% | 44.1% |
| Net margin | 23.6% | 27.3% |
| ROE (avg equity 2025: 157,958) | n/a | 25.9% |
| Debt / equity | 66,000 / 150,000 = 0.44 | 60,000 / 165,916 = 0.36 |
| Current ratio | 42,148 / 15,500 = 2.7× | 63,056 / 17,300 = 3.6× |
| Receivable days | 39 | 45 |
| Interest cover | (39,131+4,830)/4,830 = 9.1× | (51,146+4,410)/4,410 = 12.6× |
| Revenue per planted ha | USD 2,139 | USD 2,415 |

**Framework comparison:** under full CIFRS 16 the ELC adds about USD 6.8m of lease liability to debt. Rent is replaced by depreciation plus interest, so EBITDA rises and interest cover falls. Under the SME Section 20 operating-lease model, the commitment sits only in the notes (USD 18.9m undiscounted). Analysts should adjust for it when comparing TLP with a full-CIFRS peer.

**Check before you trust it:** Claude sometimes uses closing rather than average equity. Make it state its definitions.

---

## Lesson 1.4 — Revenue variance: price, volume and mix

**Data:** `Revenue_Mix` (4 grades)

**Prompt to try**
```text
Calculate a price / volume / mix analysis of TLP revenue 2025 vs 2024 by grade.
Definitions: Price variance = sum((P25 - P24) x Q25). Volume variance = (total Q25 - total Q24) x
average P24. Mix variance = sum(Q25 x P24) - total Q25 x average P24.
Prove the three variances add to the total revenue change. Then explain the result in plain
English for a non-finance director.
```

**Answer key (USD)**
* Revenue 2024: 132,642,500; 2025: 149,742,500. Change **+17,100,000**.
* Price variance **+11,080,500**; volume variance **+6,242,000**; mix variance **−222,500**.
* Check: 11,080,500 + 6,242,000 − 222,500 = 17,100,000 ✔

**SME link:** Revenue is recognised under Section 23. The Third Edition rewrote it on the five-step model, using the word "promise" for what IFRS 15 calls a performance obligation. For TLP each shipment is a single promise satisfied at a point in time when control passes under the Incoterm (23.57–23.59). The PVM analysis is not affected, because recognised amounts didn't change on transition (see file 07).

**Practice task:** Ask Claude to redo the analysis using the 2025 mix as the base and explain why the split changes even though the total doesn't.

---

## Lesson 1.5 — Cost per tonne and breakeven price (cost accounting)

**Data:** `Cost_Per_Tonne`, `Financial_Statements`

**Prompt to try**
```text
For TLP 2025 (89,000 t sold), build a cost-per-tonne statement split into
(a) variable cash cost, (b) fixed cash cost incl. ELC land rent USD 600k, (c) non-cash depreciation,
(d) admin and finance cost. Calculate: cash breakeven price, full-cost breakeven price,
average selling price, contribution per tonne and margin of safety. Classify each cost by behaviour.
Note how Section 13 (inventory cost) and Section 34 (produce at harvest) affect the cost of
rubber held in stock.
```

**Answer key (USD per tonne, 2025)**

| Element | USD/t |
|---|---|
| Tapping 410 + processing 115 + freight 45 (variable) | 570 |
| Field upkeep & fertiliser (semi-variable) | 215 |
| Field overhead (fixed) | 70 |
| ELC land rent (fixed, 600k ÷ 89,000) | 7 |
| **Cash cost incl. freight** | **≈862** |
| Depreciation (8,592 + 2,400 = 10,992k ÷ 89,000) | 124 |
| Admin (6,500k ÷ 89,000) | 73 |
| Finance cost (4,410k ÷ 89,000) | 50 |
| **Full cost per tonne** | **≈1,108** |
| Average price (149,742,500 ÷ 89,000) | 1,682.5 |
| Margin of safety vs full cost | (1,682.5 − 1,108) ÷ 1,682.5 = **34%** |

**Teaching points**
* Under Section 34, latex enters inventory at **fair value less costs to sell at harvest**, not at field cost. Factory conversion costs are then added under Section 13. If the field-latex market price is well above field cost, a harvest gain appears in profit or loss. The management cost-per-tonne report and the statutory inventory value then differ. Ask Claude to reconcile the two.
* Under Section 25, interest on the bank loan is never part of inventory or tree cost.

---

## Lesson 1.6 — Bearer plants vs produce: writing an accounting judgement memo

**Prompt to try**
```text
Draft a 1-page technical memo for TLP's audit file under CIFRS for SMEs, Third Edition:
Issue: How should rubber trees and the latex on them be accounted for?
Cover: the 3E change moving bearer plants from Section 34 into Section 17 (17.3(a), 34.2-34.2B);
the "separately measurable without undue cost or effort" condition; why rubber trees qualify
(remote likelihood of sale as produce, rubberwood only incidental scrap); immature period
(accumulate cost, no depreciation until capable of commercial tapping, 17.20); borrowing costs
expensed under Section 25; latex as produce under Section 34 (fair value model if readily
determinable without undue cost or effort, otherwise cost model; produce at harvest at fair value
less costs to sell either way); and the A49 transition option. Conclude, and list paragraphs
I must verify.
```

**What good output looks like**
* Rubber trees are **bearer plants**. They produce latex over more than one period and the chance of selling them as produce is remote; rubberwood at the end of life is incidental scrap. Since the Third Edition they are **PPE under Section 17**, at cost (or the revaluation model by class).
* The immature plantation accumulates clearing, planting and upkeep costs. **Borrowing costs are expensed** (Section 25), which differs from full CIFRS and CIAS 23. Depreciation starts when the trees can be tapped commercially (year 7).
* Latex is agricultural produce under **Section 34**. At harvest it is measured at fair value less costs to sell, and that amount becomes its Section 13 cost (34.5 / 34.9). Latex in cups at the reporting date is usually immaterial.
* **Transition:** an entity coming from the 2015 edition may use the fair value of bearer plants at the start of the earliest period presented as **deemed cost**, with the difference taken to opening retained earnings (A49). TLP chose not to. See the exercise in file 07.

**Practice task:** Ask Claude to compare this treatment with the 2015 edition, where trees were biological assets in Section 34, and with full CIFRS (CIAS 16/41). Ask it to identify the one difference that changes TLP's figures: borrowing costs.

---

## Lesson 1.7 — The ELC under Section 20 and the depreciation cap

**Data:** `ELC_Operating_Lease`, `Compare_CIFRS16_Lease`, `Planting_Cohorts`

> **Important 3E point:** The IASB did **not** align Section 20 with IFRS 16 in the Third Edition. It deferred that to the next comprehensive review. SMEs still classify leases as **finance or operating**, and operating lessees recognise no right-of-use asset.

**Prompt to try**
```text
TLP holds a 50-year ELC (1/7/2007 to 30/6/2057) over State land, with an annual fee of
USD 600,000 paid 31 December in arrears (final USD 300,000 on 30/6/2057). TLP applies
CIFRS for SMEs, Third Edition.
1. Classify the ELC as a finance or operating lease under Section 20. Discuss each indicator
   (transfer of ownership, purchase option, lease term vs economic life of land, PV of payments
   vs fair value, specialised nature) and conclude.
2. Show the 2026 accounting (annual and monthly) and the 31/12/2025 commitments disclosure.
3. Compare with full CIFRS 16 (liability at 1/1/2019 USD 7,112,821, IBR 8%) - what would change
   in the 2026 statement of financial position and profit or loss?
4. TLP plans to replant the 2008 cohort in 2036 (first tapping 2043). Over what period should
   those trees be depreciated under Section 17, and why?
```

**Answer key**
1. **Operating lease.** Ownership never transfers and there is no purchase option. Land has an indefinite economic life against a 50-year term. The PV of fees (about USD 7m) is tiny compared with the fair value of 100,000 ha. The asset is not specialised. Substantially all the risks and rewards of ownership stay with the State. This is a **judgement**, so disclose it.
2. **Accounting:** expense USD 600,000 a year on a straight-line basis (USD 50,000 a month: Dr ELC land rent / Cr Accrued ELC rent). On 31 December: Dr Accrued ELC rent 600,000 / Cr Bank 600,000. **Commitments at 31/12/2025:** ≤1 year 600k; 1–5 years 2,400k; >5 years 15,900k; total **18,900k**.
3. **Full CIFRS 16 comparison for 2026:** ROU depreciation 184,749 and interest 546,915 (total 731,664) replace rent of 600,000. The SoFP would show an ROU asset of about 5.63m and a liability of 6.78m. Profit under CIFRS 16 is lower in the early years, because interest is front-loaded.
4. The trees' useful life is 25 years (to 2067), but Section 17.21 requires the entity to consider legal limits on use, such as **the expiry of the related lease**. Unless renewal is reasonably certain, depreciate over **14.5 years** (2043 to 30/6/2057). The annual charge rises by about 72%.

---

## Lesson 1.8 — Replanting investment appraisal (NPV within the concession term)

**Data:** `Replanting_NPV` (per hectare, 2008 cohort, discounted to 1/1/2036 at 10%)

* **Option A (keep tapping):** yield 1.10 t/ha in 2036, falling 5% a year until 2045. Rubberwood sold in 2046 for USD 1,200/ha.
* **Option B (replant 2036):** rubberwood USD 1,500/ha less replanting USD 800/ha in 2036, upkeep USD 500/ha a year 2037–2041, tapping 2042–2057 ramping 0.8 → 1.8 t/ha, half year in 2057.
* Price USD 1,650/t, cash cost USD 900/t. **No value after ELC expiry.**

**Prompt to try**
```text
Using the attached cash flows, calculate the NPV per hectare of Options A and B at 10%
(2036 = t0, undiscounted). Recommend an option for the 8,000 ha 2008 cohort.
Then run sensitivities: (1) rubber price USD 1,400 and 1,900; (2) ELC renewed for 20 years
so Option B continues at 1.8 t/ha to 2077. Present a decision table and a short board paragraph.
Finally, explain the accounting under CIFRS for SMEs 3E if Option B is chosen: derecognition of
old trees (17.27-17.30), rubberwood sale proceeds, new immature plantation cost (Section 17),
replanting interest expensed (Section 25).
```

**Answer key (base case):** NPV A ≈ **USD 5,116/ha**; NPV B ≈ **USD 4,547/ha**. Keeping the old trees adds about **USD 569/ha**, or about **USD 4.6m** across 8,000 ha. A renewal reasonably expected around 2050 reverses the decision.

---

## Lesson 1.9 — Scenarios and management commentary

**Prompt to try**
```text
Build three FY2027 scenarios for TLP using 2025 as the base (89,000 t, average price 1,682.5,
cash cost 855/t incl. freight, fixed costs: admin 6,500k, depreciation 10,992k, finance cost
4,410k, ELC rent 600k): Downside: price -20%, volume -5% (Pestalotiopsis leaf fall), wage +8%.
Base: price -5%, volume flat, wage +4%. Upside: price +10%, volume +3%.
Tapping labour = 410/t of the cash cost. Output PBT, PBT margin and cash cost per tonne.
Then write 150 words of management commentary, including whether the downside is an impairment
indicator under Section 27 (27.9) for the plantation cash-generating unit.
```

**Answer key (PBT, USD m)**: fixed costs = 6,500 + 10,992 + 4,410 + 600 = 22,502k.
* Downside: revenue 113.80; cash cost 887.8/t → 75.06; PBT ≈ **16.2** (≈14%).
* Base: revenue 142.26; cash cost 871.4/t → 77.55; PBT ≈ **42.2**.
* Upside: revenue 169.66; cash cost 78.38; PBT ≈ **68.8**.

**Section 27 point:** a sustained fall in the market price of output is an external indicator. If it is present, estimate the recoverable amount: the higher of fair value less costs to sell and value in use, with cash flows limited to the ELC term. A 2027 downside still yields positive PBT. Students should argue whether that is enough without a formal test.

**Practice task:** Ask Claude for the breakeven price at 89,000 t. Answer: (855 × 89,000 + 22,502k) ÷ 89,000 ≈ **USD 1,108/t**. It matches Lesson 1.5.
