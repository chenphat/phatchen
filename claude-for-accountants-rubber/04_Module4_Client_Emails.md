# Module 4 — Client & Stakeholder Emails in Half the Time (5 lessons)

**Module outcome:** Participants use Claude to draft clear, correct and suitably toned emails in English and Khmer to buyers, executives, tax authorities and investors. They check every fact, figure and commitment before sending.

**The email prompt formula:** *Audience + Purpose + Key facts + Tone + Length + Call to action + Language.*

---

## Lesson 4.1 — Structure, tone and bilingual emails

**Prompt to try**
```text
Rewrite the email below for a Cambodian estate manager who prefers Khmer.
Purpose: ask for the October block-level weighbridge reports by Friday 4 Dec.
Tone: respectful (use appropriate Khmer honorifics), clear, not bossy. Max 120 words.
Provide: (1) Khmer version, (2) English back-translation so I can check meaning.
---
"Send me the weighbridge stuff for October asap, we need it for closing."
```

**Teaching points**
* Always ask for an **English back-translation** of Khmer drafts and check specialist terms: DRC, weighbridge, accrual.
* Put one request in each email, with a clear deadline and the reason.
* Claude's Khmer is usually fluent, but formal register and accounting terms still need a native-speaker review.

**Practice task:** Write the same request for (a) the CFO and (b) a junior clerk. Compare the tone.

---

## Lesson 4.2 — Chasing overdue export receivables

**Data:** `AR_Ageing_Nov26` (ageing date 29 Nov 2026)

**Step 1: let Claude age the debts**
```text
Calculate days overdue at 29/11/2026 for each invoice (due date = invoice date + credit days).
Classify: not due / 1-30 / 31-60 / 61-90 / >90. Recommend the collection action for each.
```

**Answer key**

| Invoice | Customer | USD | Due | Days overdue | Action |
|---|---|---|---|---|---|
| INV-2607-055 | Phnom Penh Glove Factory | 148,200 | 27 Aug | **94** | Final reminder, stop supply; 94 days past due is objective evidence of impairment → assess individually under Section 11 (incurred-loss model, 11.21–11.26) |
| INV-2608-031 | Hanoi Tyre Components | 865,500 | 4 Oct | **56** | Resolve the 2% moisture claim (≈USD 17,310) and ask for the undisputed 98% now |
| INV-2609-014 | Strait Polymer (SG) | 1,240,000 | 12 Oct | **48** | Firm reminder plus statement of account |
| INV-2610-021 | Strait Polymer (SG) | 1,310,000 | 24 Nov | **5** | Courtesy reminder |
| INV-2610-002 | Qingdao Elastomer | 2,310,000 | 2 Dec | not due | Fix the LC document discrepancy **urgently** with the bank before LC expiry |
| **Total** | | **5,873,700** | | | Ties to TB a/c 1200 ✔ |

**Step 2: draft the email**
```text
Draft an email to Hanoi Tyre Components about INV-2608-031 (USD 865,500, 56 days overdue).
They claim a 2% moisture deduction. (Accounting note: under Section 23.26–23.31 a likely price
concession is variable consideration - revenue is included only to the extent it is highly probable
TLP will be entitled to it.) Our lab certificate shows moisture 0.6% (SVR 20 limit 0.8%).
Purpose: propose a joint survey of retained samples, and request immediate payment of the
undisputed amount (USD 848,190). Tone: firm but relationship-preserving. Max 180 words.
```

**Check:** the undisputed amount is 865,500 × 98% = **848,190**. Check the moisture limits in the contract and the grade specification. Don't trust Claude's memory of standards.

**Accounting follow-up (Section 23):** if TLP expects to concede part of the claim, reduce revenue (variable consideration and a refund liability), not bad-debt expense. If the debtor can't pay, that is an impairment under Section 11. Ask Claude to explain the difference and draft the journal for a 1% concession: Dr Revenue 8,655 / Cr Receivable 8,655.

---

## Lesson 4.3 — Explaining a technical matter to the CEO

**Prompt to try**
```text
The CEO (non-accountant) asks: "Why does our profit include USD 8.6 million of 'depreciation'
on trees, and why did the auditor say replanting trees in 2036 would have higher depreciation?"
Explain in under 200 words with one simple analogy. Use: bearer plant cost 214.8m over 25
productive years; replanted trees limited to the ELC ending 2057 (14.5 years).
End with one decision the CEO should consider (ELC renewal discussions).
```

**What good output looks like:** an analogy such as "the trees are like a factory machine we built over 7 years; we spread its cost over the years it produces latex". It explains that new trees in 2036 have only 14.5 years left on the land right, so the same cost is spread over fewer years and the yearly charge is higher. It recommends opening ELC renewal discussions early.

**Practice task:** Ask for a version for the NSSF question: *"Why do we pay 5.4% on top of tappers' wages?"* (occupational risk 0.8% + health 2.6% + pension 2% employer). Mark rates as **VERIFY**, because NSSF rates and ceilings change.

---

## Lesson 4.4 — Responding to a tax-authority (GDT) information request

**Scenario:** A GDT letter asks TLP to provide, within 15 days, the FY2025 export sales listing, monthly Prepayment of Tax on Profit returns and the rubberwood sales records.

**Prompt to try**
```text
Draft a formal cover letter from TLP's CFO to the General Department of Taxation responding to
letter No. [ref] dated [date]. Enclose: export sales listing FY2025, monthly ToP prepayment returns
Jan-Dec 2025, rubberwood sales records. State the contact person. Tone: formal, respectful,
concise. Provide Khmer and English versions. Do NOT add any explanation or admission about
tax positions beyond listing the documents.
```

**Teaching points (important)**
* For tax-authority correspondence, Claude **drafts only**. The tax manager and adviser approve every word.
* Never paste the GDT letter's taxpayer ID, or a staff member's personal details, into an unapproved tool.
* Reconcile before sending: export sales listing total = revenue in the FS = sum of customs declarations. Investigate any difference first.

**Practice task:** Ask Claude for a 10-point internal checklist to complete before the package goes out.

---

## Lesson 4.5 — Communicating difficult news to the board and investors

**Scenario:** After year-end the auditor proposes adjustments: (1) write off the 180 t July shortfall (USD 297k); (2) an impairment of the Phnom Penh Glove Factory receivable (USD 148.2k; Section 11 incurred loss: the debtor is insolvent and has stopped paying); (3) a USD 3.06m derecognition loss for storm-damaged trees in the 2010 cohort.

**Prompt to try**
```text
Draft an email from the CFO to the Board Chair summarising three proposed audit adjustments
(total USD 3.505m pre-tax, about USD 2.8m after 20% tax). Structure: headline, what happened,
financial impact table, root cause, actions taken, decision needed. Tone: transparent,
accountable, no blame on individuals, no minimising. Max 250 words.
```

**Answer key (impact):** 297,000 + 148,200 + 3,060,000 = **USD 3,505,200** pre-tax. After tax at 20% that is **≈ USD 2.80m**. The tax effect depends on deductibility, so mark it VERIFY with the tax adviser.

**Discussion:** What should *never* go into a Claude prompt here? Board-confidential price-sensitive information, if the company is listed on the CSX, unless the tool is company-approved. Unconfirmed allegations against named staff.
