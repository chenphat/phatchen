# Module 5 — Month-End Checklists on Autopilot (4 lessons)

**Module outcome:** Participants design a plantation month-end close, use Claude to compute accruals and run reconciliations, and turn the whole close into reusable prompts with a close calendar. A human reviewer signs off at the end.

---

## Lesson 5.1 — Designing the plantation month-end close checklist

**Data:** `Month_End_Checklist` (starter template), `Trial_Balance_Nov26`

**Prompt to try**
```text
Act as a financial controller. Design a 5-working-day month-end close checklist for TLP
(3 estates + 1 factory + head office in Phnom Penh). For each task give: day (WD-2 to WD5),
task, owner, input documents, output/evidence, control objective, and the risk if missed.
Include plantation-specific tasks: weighbridge lock, tapping-day accrual, rubber stock count and
flow reconciliation, shipments in transit by Incoterm, cohort depreciation, ELC lease interest,
fertiliser GRNI, NSSF, monthly tax returns (ToP prepayment 1%, salary tax, WHT, VAT - VERIFY
current GDT due dates). Output as a table I can paste into Excel.
```

**What good output looks like:** 25–35 tasks, grouped by **pre-close → close → reporting → review**. Each task has an evidence column, because the close file is audit evidence.

**Practice task:** Ask Claude to find tasks with no clear owner or evidence, then fix them.

---

## Lesson 5.2 — Accruals and cut-off for November 2026

**Facts for November**
* Tappers are paid on the 25th for work up to the 25th, so **26–30 November (5 days)** is unpaid at month-end.
* Estimated November DRC collection: **9,600 t**. Piece rate USD 0.45/kg. Employer NSSF 5.4%.
* Fertiliser received 28 Nov, invoice not yet received: 420 t NPK at USD 520/t.
* Shipment of 750 t SVR 10 loaded **FOB Sihanoukville 29 Nov**, invoice issued 2 Dec at USD 1,700/t.
* November depreciation and lease interest are not yet posted (see TB note).

**Prompt to try**
```text
Calculate and draft journal entries (Dr/Cr, account codes from the attached TB) for TLP's
November 2026 month-end: tapping-wage accrual for 5 unpaid days incl. employer NSSF 5.4%;
fertiliser GRNI; revenue cut-off for the FOB shipment loaded 29 Nov; monthly depreciation
(bearer plants 8,592,000/12, factory 2,400,000/12); ELC land rent accrual (Section 20 operating lease,
600,000/12). Show workings and cite the CIFRS for SMEs, Third Edition Section for each.
```

**Answer key**

| Entry | Workings | Dr | Cr | USD |
|---|---|---|---|---|
| Tapping accrual | 9,600,000 kg × 5/30 × 0.45 = 720,000 + NSSF 5.4% 38,880 | 5100 Tapping labour | 2200 Accrued wages / 2210 NSSF | **758,880** |
| Fertiliser GRNI | 420 × 520 | 1310 Stores | 2100 Payables (GRNI) | **218,400** |
| FOB revenue cut-off | Single promise satisfied at a point in time; control passes on loading under FOB (Section 23.57–23.59) → 750 × 1,700 | 1200 Receivables | 4100 Revenue | **1,275,000** |
| Depreciation – bearer plants | 8,592,000 ÷ 12 | 5400 | 1510 | **716,000** |
| Depreciation – factory | 2,400,000 ÷ 12 | 5400 | 1610 | **200,000** |
| ELC land rent (operating lease, Section 20) | 600,000 ÷ 12 | 5500 | 2220 | **50,000** |

Also relieve the cost of the 750 t from inventory (1300) to cost of sales. Students should notice that Claude may forget this and prompt for it.

**Check:** the TB already holds Jan–Oct rent (500,000) in 2220, so November brings it to 550,000. Make sure Claude doesn't book a lease liability or ROU asset (IFRS 16 habit) or double-count earlier months.

**Extension (Section 28):** seniority indemnity under the Labour Law (current-year portion paid in instalments) is a short-term employee benefit, so accrue it monthly. NSSF contributions are defined contribution (28.13). **VERIFY** current Prakas rates before computing.

---

## Lesson 5.3 — Running the reconciliations workflow

**Reconciliations every month:**
1. **Bank:** ABA USD, Canadia KHR (revalue at month-end rate), fixed deposit (accrue interest).
2. **Receivables:** sub-ledger to TB 1200 (USD 5,873,700 ties ✔) and the AR ageing.
3. **Rubber inventory:** physical count against book stock from `Rubber_Flow_2026`, valued at the lower of cost and estimated selling price less costs to complete and sell (Section 13). Cost starts from the Section 34 harvest value of latex.
4. **Rubber flow:** field → factory → production → sales (Lesson 3.6).
5. **Payroll:** kg paid against weighbridge DRC per block (Lesson 2.5).
6. **Tax and NSSF:** GL balances against filed returns and payments.
7. **ELC rent:** accrued rent (2220) = USD 50,000 × months elapsed; agree to the operating-lease schedule and the commitments note.

**Prompt to try**
```text
Here is our bank statement summary and GL cash book for ABA USD for November (pasted, account
numbers masked). Prepare a bank reconciliation: balance per bank, deposits in transit,
outstanding cheques/transfers, bank charges and interest not yet booked, balance per GL.
List the adjusting entries and items older than 30 days needing follow-up.
```

**Practice task:** Use Claude to write a one-page **reconciliation policy**: frequency, preparer and reviewer, tolerance (e.g. USD 500), ageing of reconciling items, and evidence to retain.

---

## Lesson 5.4 — Putting the close on autopilot (and the capstone)

**Build the reusable close kit in a Claude Project:**
1. **Saved prompts library:** one prompt per checklist task (accruals, depreciation, lease, reconciliations, variance commentary, management report).
2. **Standard inputs:** the TB export, rubber flow, payroll summary and AR ageing in the same layout every month. Keeping the layout fixed makes prompts repeatable.
3. **Close calendar:** ask Claude to turn the checklist into a dated calendar for December 2026 (WD1 = 4 Jan 2027), skipping Cambodian public holidays. **VERIFY** the holiday list for the year.
4. **Review gates:** Claude prepares and drafts; a named person reviews, posts and signs. No journal is posted straight from Claude output.

**Prompt to try**
```text
Using the TLP close checklist, create (1) a dated close calendar for the December 2026 / year-end
close starting WD1 = 4 Jan 2027, (2) a RACI table, (3) a list of 10 reusable prompts, each with
the input file it needs and the output it produces, and (4) the year-end extras: stock count,
impairment indicator review, ELC fee payment, audit PBC tracker.
```

### Capstone assignment (individual, 3 hours)

Using the workbook and Claude, prepare TLP's **November 2026 close pack**:
1. Adjusted TB after the Lesson 5.2 entries. Check: unadjusted PBT 45.41m + revenue 1.275m − tapping accrual 0.759m − depreciation 0.916m − ELC rent 0.05m = **≈ USD 44.96m**, *before* cost of sales on the 750 t shipment. Students must estimate that cost from the inventory cost per tonne and state their assumption.
2. Management report (Lesson 2.1 format) with variance commentary.
3. Reconciliation summary, including the July rubber-flow exception.
4. AR collection emails for the two oldest debts.
5. A **"Claude use log"**: the prompts used, what Claude got wrong, and how you verified it. *This is 30% of the mark.*

**Marking rubric**

| Criterion | Weight |
|---|---|
| Technical accuracy (CIFRS for SMEs 3E, journals, calculations) | 35% |
| Verification and professional scepticism (use log) | 30% |
| Quality of communication (report, emails) | 20% |
| Data protection and ethical use | 15% |
