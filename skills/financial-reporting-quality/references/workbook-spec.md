# Workbook specification

## Input CSV
Header: `item,label,<year1>,...,<yearN>` (2–6 years, oldest first). All 25 items below must be present as rows; values may be blank (metric → n/a). Extra rows are copied to Inputs but not used.

| item | Meaning | Sign |
|---|---|---|
| revenue | Revenue from contracts with customers | + |
| cogs | Cost of sales | + |
| sga | Selling, general and admin expenses, excluding D&A | + |
| depreciation | Depreciation of PPE (and right-of-use assets if in PPE) | + |
| amortisation | Amortisation of intangibles | + |
| pbt | Profit before tax | as reported |
| tax | Income tax expense | + |
| net_income | Profit for the year | as reported |
| cfo | Net cash from operating activities | as reported |
| cfi | Net cash from investing activities | usually − |
| capex | Purchases of PPE (and intangibles if material) | + |
| trade_receivables | Trade receivables, net | + |
| contract_assets | Contract assets (0 if none) | + |
| inventory | Inventories | + |
| current_assets | Total current assets | + |
| ppe_net | PPE, net (include right-of-use assets if presented there) | + |
| lt_investments | Long-term investments and other non-current financial assets | + |
| total_assets | Total assets | + |
| cash | Cash and cash equivalents | + |
| st_investments | Short-term investments / deposits | + |
| trade_payables | Trade payables | + |
| current_liabilities | Total current liabilities | + |
| lt_debt | Non-current borrowings and lease liabilities | + |
| total_debt | All borrowings and lease liabilities (current + non-current) | + |
| total_liabilities | Total liabilities | + |

Mapping from a trial balance or ACAR chart: map by statement line, not by account name; state the mapping used in the memo.

## Sheets
- **Cover** — entity, currency, years, source, statutory tax rate (yellow inputs), red-flag summary and review status linked to Conclusion, sheet index, limitation statement.
- **Inputs** — CSV values (blue on yellow), count of numbers per year, TA − TL check.
- **Ratios** — sections A–F (accruals, revenue, expense, balance sheet, cash flow, Beneish). Each cell: `=IF(ISBLANK(input)+..., "n/a", IFERROR(formula, "n/a"))`. First-year change metrics are "n/a".
- **Flags** — 17 rules: area, rule, operator (`>`, `<`, `abs>`), threshold (yellow input), result per year `=IF(ISNUMBER(ratio), IF(test,"RED","ok"), "n/a")`. Conditional colours. Count of RED per year.
- **Discretion** — 16 questions with reference, answer list (No concern / Concern / N/A), evidence column.
- **Conclusion** — COUNTIFS of RED / ok / n/a by area for the latest year; concerns and unanswered questions; reviewer assessment (list), basis, prepared-by / reviewed-by with dates.

## Gate (Conclusion!C4)
FINAL only when: assessment selected, basis entered, no unanswered discretion questions, two names and two dates, and reviewer ≠ preparer. Otherwise "DRAFT – " followed by the reasons. Cover!C12 shows the same status.

## Conventions
Arial; inputs blue on yellow; formulas black; cross-sheet links green; numbers `#,##0;(#,##0);"-"`; percentages `0.0%`. Only Excel 2007 functions (IF, IFERROR, ISBLANK, ISNUMBER, COUNTIF(S), AVERAGE, ABS, N). No macros, no circular references.

## Extending
Add a metric: append to `metrics()` in the script (section, key, label, format, needs-prior, formula builder). Add a flag: append to `FLAGS` with a metric key. Add a discretion question: append to `DISCRETION`. Rebuild and recalculate.
