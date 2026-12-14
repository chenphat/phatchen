---
name: financial-reporting-quality
description: 'Evaluate financial reporting (earnings) quality of a set of financial statements: aggregate accruals analysis (balance-sheet, cash-flow and Sloan accruals ratios), accounting discretion and management incentives, red flags in revenue recognition, expense recognition, balance sheet and cash flow, Beneish M-score, then a reviewer-signed conclusion. Builds an Excel workbook with live formulas, editable thresholds and a DRAFT/FINAL gate, plus a short findings memo. Use this skill whenever someone asks whether earnings are "high quality", "sustainable" or "manipulated", wants to analyse accruals, CFO vs net income, DSO/DIO/DPO trends, aggressive or conservative accounting, earnings management, window dressing, forensic or red-flag analysis of IFRS / IFRS for SMEs / CIFRS statements, or is preparing teaching material, case studies or CPD on financial reporting quality - even if they do not say "quality".'
---

# Financial reporting quality (FRQ) evaluation

Financial reporting quality is the accuracy with which the reported financial statements reflect the entity's underlying operating performance and financial position, and how useful they are for predicting future cash flows. High-quality reporting is both **compliant** (follows the framework) and **decision-useful** (earnings are persistent and backed by cash). Low quality runs from aggressive-but-legal choices through biased estimates to fraud.

This skill gives a structured, evidence-based screen. It does not prove misstatement: ratios point to *where to look*. The conclusion is a professional judgement made and signed by a person.

## Workflow

1. **Gather inputs** — at least three years of statements (two gives one year of change metrics; three or more shows trend), plus the notes on policies, estimates and judgements, the auditor's report, and any MD&A. Ask for what is missing rather than inventing numbers. Record the source (audited / draft) and the currency.
2. **Put the figures in the input CSV** — copy `assets/example_input.csv`; keep every item row (leave a value blank if unknown: the metric shows n/a, never a misleading zero). Expenses as positive numbers; CFI as reported (usually negative). Definitions are in `references/workbook-spec.md`.
3. **Build the workbook**:
   ```bash
   python scripts/build_frq_workbook.py --input data.csv --out FRQ_<entity>.xlsx \
       --entity "<name>" --currency "US$" --tax-rate 0.20 --source "Audited FS 2023-2025"
   ```
   Then recalculate (e.g. LibreOffice / the xlsx skill's `recalc.py`) and confirm there are no formula errors. Check that the Inputs balance check (total assets − total liabilities) agrees with reported equity.
4. **Aggregate accruals first** — read `references/accruals-analysis.md`. The accrual component is the part of earnings that is least persistent and most open to discretion, so it frames everything else. Compare the balance-sheet and cash-flow measures and explain any gap (acquisitions, FX, reclassifications).
5. **Red flags by area** — read `references/red-flags.md`. For every RED flag, write down the most plausible *business* explanation and the *accounting* explanation, then what evidence would tell them apart (notes, contracts, aging, auditor's report). Adjust thresholds on the Flags sheet for the industry and say so.
6. **Accounting discretion** — read `references/frq-concepts.md`. Work through the Discretion sheet: policy and estimate changes, incentives, revenue, capitalisation, impairment, off-balance-sheet items, cash-flow classification, non-GAAP measures. Every answer needs evidence.
7. **Conclusion and memo** — the reviewer selects the assessment (High quality / Acceptable with concerns / Low quality / Inconclusive) and documents the basis. The status stays **DRAFT** until the assessment, basis, all discretion answers and two different sign-offs exist. Write a short memo (template below).

## Roles and limits

- **Preparer** (analyst, or Claude) gathers data, builds the workbook, explains each flag, proposes questions. Claude does not select the overall assessment, does not sign, and never states that an entity committed fraud or manipulated earnings — it says a measure is "consistent with", "warrants enquiry", "not explained by the information provided".
- **Reviewer** (qualified accountant / lecturer / audit senior) challenges explanations, decides the assessment and signs. Reviewer ≠ preparer, or the gate stays DRAFT.
- Thresholds are rules of thumb from the literature and practice, not standards. Industry, size, growth and business model change what "normal" looks like (a growing company has positive accruals honestly; a cash business has tiny DSO). Always compare with the entity's own history and peers.
- Beneish M-score was estimated on US listed manufacturers (1982–1992). Use it as one screen, never alone, and be careful with SMEs, banks, insurers and fast-growing entities.
- Framework references (IFRS for SMEs 3rd edition sections, IFRS 15, IAS 8, ISA 240) are pointers; verify paragraph numbers against the standard before quoting them in a deliverable.

## Memo template

```
# Financial reporting quality – <entity>, <years>
Status: DRAFT (pending reviewer) | Source: <audited/draft FS> | Currency: <>

## 1. Summary
Two or three sentences: what the accruals and flags show; the main areas that need evidence.

## 2. Aggregate accruals
Table: BS accruals ratio, CF accruals ratio, Sloan, CFO/NI by year. Interpretation, with the drivers of NOA growth.

## 3. Red flags by area (latest year, with trend)
Revenue / Expense / Balance sheet / Cash flow / Overall: flag, value vs threshold, likely explanations, evidence needed.

## 4. Accounting discretion
Policy and estimate changes, incentives, judgements, disclosures - from the Discretion sheet.

## 5. Questions for management / auditor
Numbered, specific, each linked to a flag.

## 6. Reviewer conclusion
[left blank for the reviewer] Assessment: ____  Basis: ____  Reviewer / date: ____
```

## Teaching use

For lectures and CPD, the example data (`assets/example_input.csv`, a Cambodian beverage company, the 2027 column illustrative) produces a realistic mix: high balance-sheet and cash-flow accruals in 2026 caused by growth in long-term investments (a classification question — are they operating assets?), rising DIO and soft assets, an effective tax rate well away from the statutory rate, but strong CFO/NI and a low M-score. Students can change thresholds or inputs (e.g. hold revenue flat while receivables grow 40%) and watch the flags, the M-score and the conclusion gate respond.

## Files

- `scripts/build_frq_workbook.py` — builds the workbook (Cover, Inputs, Ratios, Flags, Discretion, Conclusion)
- `references/frq-concepts.md` — definition, quality spectrum, discretion, incentives, conservative vs aggressive
- `references/accruals-analysis.md` — formulas, interpretation, worked example
- `references/red-flags.md` — indicators by area with where to look and framework pointers
- `references/workbook-spec.md` — input items, sheet layout, formulas, gate logic
- `assets/example_input.csv`, `assets/example_output.xlsx` — worked example
