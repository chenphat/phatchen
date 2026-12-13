# Excel build patterns for TB → financial statements

How the generated workbook works, how to extend it, and which formula patterns to reuse when you hand-build or modify a model.

## Contents
1. Data flow and why each layer exists
2. Sign convention
3. Core formula patterns
4. Line codes
5. Policy switches
6. Cash flow workings
7. Checks
8. Extending the model
9. Pitfalls

## 1. Data flow and why each layer exists
```
TB_CY / TB_PY / TB_OPEN  (raw paste, never edited)
      │ SUMIFS by account
COA_Map ──► WTB (account level: open, PY, CY unadj, AJE Dr/Cr, CY adj)
      │ SUMIFS by line code (× sign)
   FS_Lines (one row per caption, 3 dates)
      │ SUMIFS by code in column A
SFP · SCI · SOCE · SIRE · SCF(+CF_Workings) · Notes · Four_Statements
      │
   Checks ──► Cover status
```
- **The raw paste stays raw**, so next year's export drops straight in, and auditors can tie the paste to the ledger.
- **Mapping lives in one place** (COA_Map). A remapping decision changes every statement at once.
- **The WTB stays at account level**, so adjustments are visible before aggregation (the audit trail).
- **FS_Lines is the single aggregation layer.** Statements never point at accounts, so the layout is independent of the chart of accounts.

## 2. Sign convention
- TB and WTB balances are signed **Dr (+) / Cr (−)**.
- `FS_Lines` multiplies by a **sign**: +1 for asset lines, −1 for liabilities, equity, income and expenses.
- In the statements, assets, liabilities and equity show as positive, income as positive and expenses as negative. Subtotals are therefore plain `SUM`s.
- Expense-by-nature formulas read the WTB directly, so they need a leading minus: `=-SUMIFS(WTB!K,WTB!M,"Employee benefits")`.

## 3. Core formula patterns
| Purpose | Pattern |
|---|---|
| Net balance from a Dr/Cr paste | `=SUMIFS(TB!$C:$C,TB!$A:$A,$A7)-SUMIFS(TB!$D:$D,TB!$A:$A,$A7)` (use bounded ranges, e.g. `$C$6:$C$399`) |
| Adjusted balance | `=H7+I7-J7` (unadjusted + AJE Dr − AJE Cr) |
| Aggregate by caption | `=$E5*SUMIFS(WTB!$K$7:$K$70,WTB!$C$7:$C$70,$A5)` |
| Statement line from code in col A | `=SUMIFS(FS_Lines!$G$5:$G$35,FS_Lines!$A$5:$A$35,$A7)` |
| Two-criteria note (line + sub) | `=-SUMIFS(WTB!$K:$K,WTB!$C:$C,"REV",WTB!$N:$N,$B12)` |
| Lookup of a caption | `=IFERROR(INDEX(FS_Lines!$B:$B,MATCH(C6,FS_Lines!$A:$A,0)),"INVALID CODE")` |
| Completeness flag | `=IF(COUNTIF(COA_Map!$A:$A,A6)=0,"NOT MAPPED","OK")` |
| Policy-driven caption | `=IF(Cover!$C$12="Function","Cost of sales","Raw materials and consumables used")` |
| Policy-driven amount | `=IF(Cover!$C$14="Operating",-CF_Workings!C12,0)` (and the mirror formula in financing) |
| Dynamic heading | `="Statement of financial position as at "&Cover!$C$7&" "&Cover!$C$8` |
| Balancing-figure cash flow | `=Opening + charge − Closing` (e.g. tax paid) |
| Check | `=IF(ABS(C7)<Cover!$C$19,"OK","ERROR")` |
| Overall status | `=IF(COUNTIF(D7:D34,"OK")=28,"ALL CHECKS OK","ERRORS - REVIEW")` |

## 4. Line codes
| Code | Caption | Stmt | Notes |
|---|---|---|---|
| PPE, INVPROP, INTANG, DTA | Non-current assets | SFP | DTA is always non-current |
| INV, TR, CASH | Current assets | SFP | TR includes the allowance (sub "Allowance for impairment") |
| SC, REVAL, RE_OPEN, DIVD | Equity | EQ | REVAL and RE_OPEN hold **opening** balances in a pre-closing TB |
| BORR_NC, EMPBEN, DTL | Non-current liabilities | SFP | |
| TP, CLIAB, BORR_C, TAXPAY, PROV | Current liabilities | SFP | CLIAB = Section 23 contract liabilities |
| REV, COS, DIST, ADMIN | Revenue and expenses by function | PL | Expense accounts also need a **nature** |
| OOI, FVIP, FININC, FINCOST | Other income, FV gain, finance | PL | |
| TAX_CUR, TAX_DEF | Income tax | PL | |
| OCI_REVAL, OCI_REVAL_TAX | OCI items not reclassified | OCI | Temporary accounts closed to the revaluation surplus |

Natures: Raw materials and consumables used · Employee benefits · Depreciation · Amortisation · Impairment of receivables · Other expenses. Depreciation and Amortisation drive the SCF add-backs, so tag them accurately.

## 5. Policy switches (Cover)
| Cell | Choice | Effect |
|---|---|---|
| C12 | Function / Nature | SCI expense block re-captions and re-sums. Gross profit appears only under Function |
| C13 | Single / Two statements | SCI headings change; a second statement starting from profit appears |
| C14 | Interest paid: Operating / Financing | Moves the line between SCF sections |
| C15 | Interest received: Operating / Investing | Same |
| C16 | Dividends paid: Operating / Financing | Same |
Each switch uses data validation lists, so the formulas only ever compare against known values.

## 6. Cash flow workings (indirect method)
Cash flows are derived as balancing figures from SFP movements, which keeps the SCF honest: if a movement isn't explained, the cash check fails.
- PPE purchases = ΔNBV + depreciation − revaluation gain (assumes no disposals)
- Intangible purchases = ΔNBV + amortisation
- Tax paid = opening payable + current tax − closing payable
- Borrowings = Δ total borrowings; interest paid = finance cost (assumes no accrued interest)
- Dividends paid = dividends declared; shares issued = Δ share capital
- Working capital: Δ receivables (net), inventories, payables, contract liabilities; Δ provisions and employee benefit obligations as non-cash adjustments
- Checks: deferred tax roll-forward (P&L + OCI), investment property movement = fair value gain

## 7. Checks (28 in the generator)
- TB and AJE balance.
- Mapping completeness: every TB account is mapped; every expense account has a nature.
- The WTB nets to zero.
- The SFP balances at three dates.
- SCF cash agrees to SFP cash for both years.
- SOCE opening agrees to TB opening.
- SCI profit equals the net P&L accounts.
- Expenses by function equal expenses by nature.
- Note reconciliations agree: sub-classifications, expenses, PPE, borrowings.
- Deferred tax and investment property roll-forwards.
- SIRE agrees to SOCE.
- The four-statement formulas and the articulation links hold.

## 8. Extending the model
When the entity has items outside the default codes:
1. Add a row to `LINES` in `scripts/build_smes_fs.py` (code, caption, statement, class, sign).
2. Add the statement row: a `sfr(...)` / `pl(...)` call with the code in column A.
3. If it moves cash, add a CF_Workings row and an SCF line, and add a roll-forward check.
4. Typical additions:
   - **Associates:** line ASSOC plus P&L share of profit (minimum line item, 5.5). Cash flow = dividends received = opening + share − closing.
   - **PPE disposals:** add proceeds input and gain/loss accounts. Capex = ΔNBV + depreciation + NBV of disposals − revaluation.
   - **Foreign operations:** OCI_FX and a translation reserve column in the SOCE. This makes the entity SIRE-ineligible.
   - **Finance leases (lessee):** a finance lease liability with the principal in financing and the asset additions disclosed as a non-cash transaction (7.18).
   - **Bank overdraft** as part of cash (7.2): map it to CASH with a sub "Bank overdraft".
   - **Discontinued operations:** a single P&L line after tax.

## 9. Pitfalls
- **Pre-closing vs post-closing TBs.** The TB_OPEN paste is post-closing (no P&L accounts). TB_PY and TB_CY are pre-closing, so retained earnings hold the *opening* balance. Mixing these up double-counts profit, and the SOCE tie-out check catches it.
- **Revaluation surplus** in a pre-closing TB excludes the current year's OCI. The model adds OCI through the SOCE.
- **Circularity.** Never let an AJE amount reference profit. SUMIFS over the AJE column would make a circular reference.
- **Whole-column references** slow LibreOffice down and can include header text. Use bounded ranges.
- **Formulas written with openpyxl have no cached values** until recalculated. Never report numbers before recalculating.
- **Dynamic-array functions** (`XLOOKUP`, `FILTER`, `UNIQUE`) don't evaluate in LibreOffice and older Excel. Build unique lists in Python instead (as Note 4 does).
