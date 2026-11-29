# Module 1 — Claude for Financial Analysis (9 lessons)

**Module outcome:** Participants use Claude to analyse a rubber plantation's performance and accounting judgements. Every output is checked against the source data and CIFRS before anyone relies on it.

**Standard prompt frame used throughout the course (R-C-T-F-C):**

| | Meaning | TLP example |
|---|---|---|
| **R**ole | Who Claude should act as | "Act as a senior IFRS reporting accountant in Cambodia" |
| **C**ontext | Facts, data, standards | Case facts, workbook sheet, CIFRS |
| **T**ask | One clear job | "Calculate and explain the price/volume/mix variance" |
| **F**ormat | Shape of the answer | Table + 5 bullet commentary, USD '000 |
| **C**heck | How Claude should self-verify | "Show workings, reconcile to total revenue, list assumptions" |

---

## Lesson 1.1 — Working safely and effectively with Claude

**Outcome:** Write a structured prompt and apply TLP's data-handling rules.

**Key points**
1. Claude is a drafting and analysis assistant. It is not the preparer of record. The accountant signs and is responsible.
2. **Confidentiality:** before uploading, remove personal data such as tapper names, bank accounts and ID numbers. Replace them with codes (T0001). Follow company policy and the Law on Personal Data Protection when it applies.
3. Claude can be wrong on **local rules**: tax rates, GDT deadlines, NSSF ceilings, Prakas numbers. Always confirm with the primary source.
4. Ask Claude to **show workings** so you can check its arithmetic.

**Prompt to try**
```text
Act as a senior financial accountant for a Cambodian rubber plantation reporting under CIFRS.
Context: I will paste case facts for Tonle Latex Plantation (TLP), a fictional 100,000 ha ELC
signed 1 July 2007 for 50 years.
Task: Summarise in 8 bullets the main accounting areas an auditor would focus on for this business.
Format: bullet list, each bullet = area + relevant standard + why it is risky.
Check: flag anything you are unsure applies in Cambodia so I can verify it.
```

**What good output looks like:** bearer plants (CIAS 16), agricultural produce (CIAS 41), ELC lease (CIFRS 16), impairment (CIAS 36) when rubber prices fall, revenue and Incoterms cut-off (CIFRS 15), inventory and processing loss (CIAS 2), borrowing costs during the immature phase (CIAS 23), taxes and NSSF, and land rights and community and environmental obligations (CIAS 37).

**Practice task:** Rewrite this weak prompt using R-C-T-F-C: *"tell me about rubber accounting"*. Compare the two outputs.

---

## Lesson 1.2 — Building a reusable company context ("Project knowledge")

**Outcome:** Create a one-page TLP context brief and load it into a Claude Project, so you don't have to retype the facts in every chat.

**Steps**
1. Open a Claude **Project** called "TLP Finance".
2. Upload: Case_Facts, Planting_Cohorts, the accounting policies (draft them in Lesson 2.2), and the chart of accounts from Trial_Balance_Nov26.
3. Add **custom instructions**:

```text
You support the finance team of Tonle Latex Plantation Co., Ltd. (fictional).
- Framework: CIFRS. Currency USD; KHR 4,100 = USD 1 for tax illustrations.
- Bearer plants at cost less depreciation, 25 years from first tapping, capped at ELC expiry 30/6/2057.
- ELC accounted for as a lease under CIFRS 16, IBR 8%.
- Always show workings, state assumptions, and mark Cambodian tax/legal points "VERIFY".
- Write in clear English; give a Khmer summary when asked.
```

**Practice task:** Ask the Project *"What is the depreciation charge for bearer plants in FY2026 and why?"* Expected answer: **USD 8,592,000**. All seven cohorts are in their productive life and none passes 2057.

---

## Lesson 1.3 — Ratio analysis of FY2024 vs FY2025

**Data:** `Financial_Statements`

**Prompt to try**
```text
Using the attached TLP statements (USD '000), calculate for 2024 and 2025:
gross margin, net margin, ROE (average equity), debt-to-equity (loan + lease liability),
current ratio (treat USD 6,000k of loan as current), receivable days (365),
interest cover (EBIT / total finance cost), revenue per planted hectare (62,000 ha).
Present a table, then 6 bullets of commentary for the Board. Show the formula used for each ratio.
```

**Answer key (check Claude against this)**

| Ratio | 2024 | 2025 |
|---|---|---|
| Gross margin | 40.9% | 44.4% |
| Net margin | 23.5% | 27.3% |
| ROE (avg equity 2025: 157,904) | n/a | 25.8% |
| Debt / equity | 72,886 / 150,000 = 0.49 | 66,836 / 165,808 = 0.40 |
| Current ratio | ≈2.8× | ≈3.7× |
| Receivable days | 39 | 45 |
| Interest cover | (38,991+5,384)/5,384 = 8.2× | (51,010+4,961)/4,961 = 11.3× |
| Revenue per planted ha | USD 2,139 | USD 2,415 |

**Discussion:** Margins improved mainly because of price (see 1.4). Receivable days rose by 6 days, which links to the overdue export invoices in Lesson 4.2. Cash grew strongly even after a USD 25m dividend.

**Check before you trust it:** Claude sometimes uses closing rather than average equity, or leaves out the lease liability from debt. Make it state its definitions.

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
* Price variance **+11,080,500** (all grades priced higher; SVR 3L +150/t).
* Volume variance **+6,242,000** (+4,000 t × average 2024 price 1,560.5).
* Mix variance **−222,500** (shift from SVR 10 towards lower-priced SVR 20).
* Check: 11,080,500 + 6,242,000 − 222,500 = 17,100,000 ✔

**Practice task:** Ask Claude to redo the analysis using the 2025 mix as the base and explain why the split changes even though the total doesn't.

---

## Lesson 1.5 — Cost per tonne and breakeven price (cost accounting)

**Data:** `Cost_Per_Tonne`, `Financial_Statements`

**Prompt to try**
```text
For TLP 2025 (89,000 t sold), build a cost-per-tonne statement split into
(a) variable cash cost, (b) fixed cash cost, (c) non-cash depreciation, (d) admin and finance cost.
Calculate: cash breakeven price, full-cost breakeven price, average selling price,
contribution per tonne and margin of safety. Classify tapping labour, fertiliser,
processing, field overhead and freight by cost behaviour and justify each.
```

**Answer key (USD per tonne, 2025)**

| Element | USD/t |
|---|---|
| Tapping labour 410 + processing 115 + freight 45 (variable) | 570 |
| Field upkeep & fertiliser (semi-variable) | 215 |
| Field overhead (fixed) | 70 |
| **Cash cost of production + freight** | **855** |
| Depreciation (8,592 + 2,400 + 185 = 11,177k ÷ 89,000) | 126 |
| Admin (6,500k ÷ 89,000) | 73 |
| Finance cost (4,961k ÷ 89,000) | 56 |
| **Full cost per tonne** | **≈1,109** |
| Average price (149,742,500 ÷ 89,000) | 1,682.5 |
| Margin of safety vs full cost | (1,682.5 − 1,109) ÷ 1,682.5 = **34%** |

**Teaching point:** Most of a plantation's costs are committed for the year. Tappers must be retained and fields maintained even when prices drop. Ask Claude why "variable" tapping labour behaves as a step-fixed cost in practice.

---

## Lesson 1.6 — Bearer plants vs produce: writing an accounting judgement memo

**Prompt to try**
```text
Draft a 1-page technical memo for TLP's audit file:
Issue: How should rubber trees and the latex on them be accounted for under CIFRS?
Cover: definition of bearer plant (CIAS 41.5 / CIAS 16), why rubber trees qualify,
treatment during the immature period (capitalise like self-constructed PPE),
when depreciation starts, latex as agricultural produce (fair value less costs to sell at the
point of harvest, then CIAS 2), rubberwood at end of life, and the 'remote likelihood of sale
as produce' test. Conclude, and list references to paragraphs I must verify.
```

**What good output looks like**
* Rubber trees are **bearer plants**: living plants used to produce latex over more than one period, with only a remote chance of being sold as produce. Rubberwood sold at the end of life is an incidental scrap sale. → CIAS 16 at cost (or revaluation).
* Immature costs (clearing, planting, 6 years of upkeep, qualifying borrowing costs) are capitalised as **bearer plants under construction**. Depreciation starts when the trees are capable of commercial tapping (year 7).
* Latex is **agricultural produce**. It is measured at fair value less costs to sell **at the point of harvest** (CIAS 41.13), and that value becomes the CIAS 2 cost. Latex hanging in cups at the reporting date is usually immaterial because collection happens daily, but say so in the memo.
* Factory processing into SVR is an ordinary CIAS 2 conversion cost.

**Practice task:** Ask Claude to argue the opposite view, that trees should sit under CIAS 41 at fair value. Then ask it to rebut its own argument. This is a good exercise in critical reading.

---

## Lesson 1.7 — The ELC as a lease and the depreciation cap

**Data:** `Lease_IFRS16`, `Planting_Cohorts`

**Prompt to try**
```text
TLP holds a 50-year ELC (1/7/2007 to 30/6/2057) with an annual fee of USD 600,000 paid
31 December in arrears (final USD 300,000 on 30/6/2057). CIFRS 16 adopted 1/1/2019 using the
modified retrospective approach (ROU = liability). IBR 8%.
1. Is the ELC a lease under CIFRS 16? Discuss identified asset, right to control, substantive
   rights of the State.
2. Calculate the lease liability at 1/1/2019 and the 2026 interest, payment and closing balance.
3. TLP plans to replant the 2008 cohort in 2036. First tapping would be 2043. Over what period
   should those new trees be depreciated, and why?
```

**Answer key**
1. Yes. The land is specified (an identified asset). TLP gets substantially all the economic benefits and directs its use. The State's protective rights (environmental compliance, the right to cancel for breach) don't remove control.
2. Liability at 1/1/2019 **USD 7,112,821**. 2026: opening 6,836,442, interest **546,915**, payment 600,000, closing **6,783,358**.
3. 25 years would run to 2067, but the ELC ends 30/6/2057. Unless renewal is **reasonably certain**, depreciate over **14.5 years** (2043 to 30/6/2057). That raises the annual charge by about 72% compared with a 25-year life, a key input to Lesson 1.8.

**Discussion:** Variable fees, such as any linked to revenue, would be left out of the liability. Ask Claude what would change if the fee were indexed to CPI.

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
```

**Answer key (base case):** NPV A ≈ **USD 5,116/ha**; NPV B ≈ **USD 4,547/ha**. Within the remaining ELC term, keeping the old trees adds about **USD 569/ha**, or about **USD 4.6m** across 8,000 ha. **Teaching point:** a renewal reasonably expected around 2050 reverses the decision. Tenure security is a value driver, and the board should open renewal talks before committing to replanting.

---

## Lesson 1.9 — Scenarios and management commentary

**Prompt to try**
```text
Build three FY2027 scenarios for TLP using 2025 as the base (89,000 t, average price 1,682.5,
cash cost 855/t incl. freight, fixed admin 6,500k, depreciation 11,177k, finance cost 4,961k):
Downside: price -20%, volume -5% (disease: Pestalotiopsis leaf fall), wage +8%.
Base: price -5%, volume flat, wage +4%.
Upside: price +10%, volume +3%.
Tapping labour = 410/t of the cash cost. Output PBT, PBT margin and cash cost per tonne.
Then write 150 words of management commentary on key risks and mitigations.
```

**Answer key (PBT, USD m, check Claude's arithmetic)**
* Downside: revenue 89,000 × 0.95 × 1,346 = 113.80; cash cost per tonne 855 + 32.8 = 887.8 → 75.06; PBT ≈ 113.80 − 75.06 − 22.64 ≈ **16.1** (margin ≈14%).
* Base: revenue 142.26; cash cost 871.4/t → 77.55; PBT ≈ **42.1**.
* Upside: revenue 91,670 t × 1,850.75 = 169.66; cash cost 855/t → 78.38; PBT ≈ **68.6**.

Fixed costs = 6,500 + 11,177 + 4,961 = 22,638k. Students should point out that fixed costs in absolute terms don't fall when volume does. That is operating leverage.

**Practice task:** Ask Claude for the rubber price at which PBT = 0 at 89,000 t. Answer: (855 × 89,000 + 22,638k) ÷ 89,000 ≈ **USD 1,109/t**. It matches Lesson 1.5.
