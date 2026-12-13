# The "four main financial statements" — review and Excel proof

Many teaching infographics summarise the statements as a grid: purpose, main items, formula, example and the question each one answers. A typical example uses ₦ figures:

| Basis | Position | Profit / loss | Cash flows | Equity |
|---|---|---|---|---|
| Purpose | Financial position | Financial performance | Cash movement | Equity movement |
| Main items | Assets, liabilities, equity | Revenue and expenses | Operating, investing, financing flows | Capital, profit, dividends, OCI |
| Formula | Assets − liabilities = equity | Income − expenses = profit | Opening cash + net cash flow = closing cash | Opening equity + changes = closing equity |
| Example | 900,000 − 300,000 = 600,000 | 500,000 − 350,000 = 150,000 | 100,000 + 80,000 = 180,000 | 500,000 + 150,000 − 50,000 = 600,000 |
| Answers | What does the business own and owe? | Is it profitable? | Where did cash come from and go? | Why did owners' equity change? |

## What it gets right
- **The example articulates.** Closing equity of 600,000 is the same in the SFP and the SOCE. The 150,000 profit is the "change" that flows into the SOCE, less 50,000 of dividends. This is the single most important idea to teach: the statements are one system, not four separate reports.
- **Point in time vs period.** The SFP is "at a specific date"; the other three cover "a period".
- **Profit ≠ cash.** Profit is 150,000 but cash rose by only 80,000. The gap is explained by accruals, working capital and investing/financing flows, which is exactly what the indirect SCF reconciles.

## What to add under IFRS for SMEs (Third Edition)
1. **Notes are a component of the complete set (Section 3.17)**, not an extra. So is comparative information (3.14). The footnote "notes and other comprehensive income also form part of IFRS reporting" understates this.
2. **"Profit or loss" sits inside the statement of comprehensive income.** Income − expenses = profit, then profit + OCI = **total comprehensive income**, and TCI is what moves equity. The SOCE formula is really: opening equity + TCI + share issues − dividends ± policy/error restatements = closing equity.
3. **SMEs have a fifth presentation option:** the statement of income and retained earnings (3.18) can replace the SCI and SOCE when there is no OCI and no other equity movements. The infographic's example (only profit and dividends) would qualify.
4. **Equity is a residual (Section 2):** it is measured by assets − liabilities, not independently. That is why the SOCE must agree to the SFP.
5. **Cash flow classification has choices for SMEs** (interest and dividends, 7.14–7.16). The same entity can show different operating cash flow totals depending on policy, but the net change in cash never changes.
6. **The SFP has structure:** a current/non-current split (4.4) and minimum line items (4.2). The simple formula hides the classification decisions that matter to lenders (liquidity).

## Proving it in Excel (Four_Statements sheet)
- **Block A** recreates the example with inputs (blue/yellow) and the four result formulas:
  - `=C13-C14` (position)
  - `=D13-D14` (profit)
  - `=E13+E14` (cash)
  - `=F13+F14-F15` (equity)
  An articulation row confirms SFP equity = SOCE equity and profit → SOCE.
- **Block B** applies the same four formulas to the live model:
  - Position: `=SFP!D18` total assets, `=SFP!D37` total liabilities
  - Profit: income = revenue + other income + FV gain + finance income; expenses = income − profit
  - Cash: `SCF` opening + net change
  - Equity: `SOCE` opening + TCI + share issues − dividends
  Each result is compared with the statement it should equal ("Difference" row = 0).
- **Block C** lists the articulation links, each with a difference column feeding Checks:
  - profit → retained earnings
  - OCI → revaluation surplus
  - SOCE closing equity → SFP equity
  - SCF closing cash → SFP cash
  - PBT → start of the SCF

## Classroom prompts
- Change Cover C16 (dividends paid) from Financing to Operating. Which totals change, and which don't?
- Post an AJE that increases receivables by 10,000 against revenue. Trace the change through SCI → SOCE → SFP and see the working capital line absorb it in the SCF.
- Delete the revaluation and OCI accounts from the TB. Watch the SIRE flag turn "ELIGIBLE" and discuss Section 3.18.
