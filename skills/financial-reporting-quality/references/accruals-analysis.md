# Aggregate accruals analysis

## Why accruals
Net income = cash flow from operations + accruals. Accruals carry most of the discretion and are less persistent than cash flows: entities with high accruals tend to have lower future earnings (Sloan 1996). So the size of the accrual component is a first measure of earnings quality.

## Measures (all in the workbook's Ratios sheet, section A)

**Net operating assets (NOA)**
NOA = (Total assets − cash − short-term investments) − (Total liabilities − total debt)
Operating assets less operating liabilities. Debt and cash are financing items and are excluded.

**Balance-sheet aggregate accruals**
Accruals_BS = NOA_t − NOA_t−1
Ratio_BS = Accruals_BS / ((NOA_t + NOA_t−1) / 2)

**Cash-flow aggregate accruals**
Accruals_CF = NI − (CFO + CFI)
Ratio_CF = Accruals_CF / average NOA

**Sloan accruals** (alternative scaling)
(NI − CFO) / average total assets. Excludes investing flows, so capex does not affect it.

**Cash conversion**
CFO / NI. Below ~0.8 over several years is a warning; above 1 is usual for capital-intensive businesses (depreciation is added back).

## Interpretation
- Scaling matters: always compare ratios, not amounts.
- Positive accruals are normal for a growing entity (receivables, inventory and PPE grow). Ask whether accrual growth is in line with revenue growth.
- **Balance-sheet vs cash-flow measures** should be similar. Large differences come from acquisitions (non-cash NOA), FX translation, revaluations, or items classified outside CFO/CFI. Explain the difference before concluding.
- **Classification choices** affect NOA: long-term investments, related-party loans and leases are operating assets under the formula. If they are really financing/treasury items, recompute with them excluded and show both — this is a judgement for the reviewer.
- Look at the *drivers* of NOA change: which balance sheet lines moved? Receivables and inventory (working capital accruals) are higher-discretion than PPE (investment).
- Trend over at least three years; one high year can be a single investment.

## Worked example (assets/example_input.csv, US$)

| | 2025 | 2026 | 2027 |
|---|---|---|---|
| NOA | 5,003,088 | 5,984,940 | 6,584,017 |
| BS accruals | – | 981,852 | 599,077 |
| BS accruals ratio | – | 17.9% | 9.5% |
| NI − (CFO + CFI) | – | 1,006,852 | 349,077 |
| CF accruals ratio | – | 18.3% | 5.6% |
| Sloan | – | (9.2%) | (8.4%) |
| CFO / NI | – | 1.60 | 1.57 |

Reading: Sloan accruals are negative and CFO/NI is about 1.6, so operating earnings are well backed by cash. The high 2026 BS and CF ratios come from a US$1.38m increase in long-term investments and other financial assets (paid in CFI). Whether those are operating assets is a classification judgement; excluding them, 2026 accruals would be well below 10%. The 2026 measures agree with each other (17.9% vs 18.3%), so there is no unexplained non-cash movement.

## Common pitfalls
- Using total liabilities without removing debt (mixes financing into accruals).
- Leaving lease liabilities in operating liabilities in one year and in debt in another.
- First-year data: change measures need a prior year — show n/a, not zero.
- Treating a blank (not available) as zero.
