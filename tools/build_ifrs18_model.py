"""Build IFRS 18 TB -> Annual Financial Statements model (illustrative)."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.comments import Comment
import sys

OUT = sys.argv[1]
F = "Arial"
NUM = '#,##0;(#,##0);"-"'
PCT = '0.0%;(0.0%);"-"'
BLUE, GREEN, BLACK, GREY, WHITE = "0000FF", "008000", "000000", "808080", "FFFFFF"
NAVY = "1F3864"
FILL_HDR = PatternFill("solid", fgColor=NAVY)
FILL_SUB = PatternFill("solid", fgColor="DDEBF7")
FILL_KEY = PatternFill("solid", fgColor="E2EFDA")
FILL_IN = PatternFill("solid", fgColor="FFFF00")
FILL_SEC = {"Operating": "D9E1F2", "Investing": "E2EFDA", "Financing": "FCE4D6", "Income taxes": "EDEDED"}
thin = Side(style="thin", color="808080")
TOP = Border(top=thin)
TOPBOT = Border(top=thin, bottom=Side(style="double", color="000000"))

wb = Workbook()


def w(ws, ref, v, bold=False, color=BLACK, size=10, fill=None, fmt=None, h=None,
      italic=False, wrap=False, border=None, ind=0):
    c = ws[ref]
    c.value = v
    c.font = Font(name=F, bold=bold, color=color, size=size, italic=italic)
    if fill:
        c.fill = fill if isinstance(fill, PatternFill) else PatternFill("solid", fgColor=fill)
    if fmt:
        c.number_format = fmt
    if h or wrap or ind:
        c.alignment = Alignment(horizontal=h, wrap_text=wrap, indent=ind, vertical="center")
    if border:
        c.border = border
    return c


def title(ws, t, sub=None, width_cols="H"):
    w(ws, "A1", t, bold=True, size=14, color=NAVY)
    if sub:
        w(ws, "A2", sub, italic=True, color=GREY, size=9)
    ws.sheet_view.showGridLines = False


def hdr(ws, row, labels, start_col=1):
    for i, l in enumerate(labels):
        c = ws.cell(row=row, column=start_col + i)
        c.value = l
        c.font = Font(name=F, bold=True, color=WHITE, size=10)
        c.fill = FILL_HDR
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def widths(ws, d):
    for k, v in d.items():
        ws.column_dimensions[k].width = v


def back_link(ws, cell="H1"):
    c = w(ws, cell, "<< Cover / Process map", color="0563C1", size=9)
    c.hyperlink = "#'Cover'!A1"
    c.font = Font(name=F, color="0563C1", underline="single", size=9)


# ---------------------------------------------------------------------------
# DATA (illustrative, fictional). Balances signed Dr(+)/Cr(-)
# (acc, name, line, nature, b2025, b2026, b2027_adjusted)
# ---------------------------------------------------------------------------
A = [
    (1100, "Cash at bank - current accounts", "CASH", "", None, None, None),
    (1110, "Short-term deposits (<= 3 months)", "CASH", "", 6000, 6000, 5000),
    (1200, "Trade receivables - gross", "TR", "", 18000, 19500, 21800),
    (1210, "Allowance for expected credit losses", "TR", "", -1500, -2150, -2950),
    (1250, "Prepayments and other receivables", "OREC", "", 2500, 2700, 3000),
    (1300, "Inventories - finished goods", "INV", "", 9000, 9800, 10900),
    (1310, "Inventories - raw materials", "INV", "", 5000, 5400, 5900),
    (1500, "Property, plant & equipment - cost", "PPE", "", 60000, 67000, 76000),
    (1510, "PPE - accumulated depreciation", "PPE", "", -20000, -25600, -31700),
    (1550, "Right-of-use assets - cost", "ROU", "", 9000, 10200, 12200),
    (1560, "Right-of-use assets - accumulated depreciation", "ROU", "", -3000, -4450, -5950),
    (1600, "Investment property - land (cost model)", "INVPROP", "", 8000, 8000, 8000),
    (1700, "Investment in associates & JVs (equity method)", "ASSOC", "", 10000, 10550, 11250),
    (1750, "Equity investments at FVOCI", "FVOCI", "", 4000, 4180, 4430),
    (2100, "Trade payables", "TP", "", -9000, -9800, -10900),
    (2150, "Accruals and other payables", "OPAY", "", -3500, -3700, -4100),
    (2200, "Zakat and income tax payable", "TAXPAY", "", -850, -930, -1050),
    (2300, "Bank borrowings - current portion", "BORR_C", "", -4000, -4000, -4000),
    (2310, "Bank borrowings - non-current", "BORR_NC", "", -26000, -23150, -19350),
    (2400, "Lease liabilities - current", "LEASE_C", "", -1500, -1600, -1700),
    (2410, "Lease liabilities - non-current", "LEASE_NC", "", -5500, -4900, -4900),
    (2500, "End-of-service benefits obligation", "EOSB", "", -6000, -6410, -7030),
    (3100, "Share capital", "SC", "", -40000, -40000, -40000),
    (3200, "Statutory reserve", "SR", "", -4000, -4915, -6205),
    (3300, "FVOCI reserve - opening balance", "OCIRES", "", -500, -500, -680),
    (3400, "Retained earnings - opening balance", "RE_OPEN", "", -8150, -8150, -12445),
    (3450, "Transfer to statutory reserve", "TRSR", "", 0, 915, 1290),
    (3500, "Dividends declared", "DIVD", "", 0, 4000, 5000),
    (4000, "Revenue - sale of goods", "REV", "", 0, -91000, -100000),
    (4010, "Revenue - services", "REV", "", 0, -17000, -20000),
    (5000, "COS - raw materials & consumables", "COS", "Raw materials and consumables used", 0, 47800, 52000),
    (5010, "COS - direct labour", "COS", "Employee benefits", 0, 16500, 18000),
    (5020, "COS - depreciation of PPE", "COS", "Depreciation", 0, 4600, 5000),
    (5030, "COS - factory overheads", "COS", "Other expenses", 0, 7800, 9000),
    (6000, "Selling - salaries & commissions", "SDE", "Employee benefits", 0, 3900, 4200),
    (6010, "Selling - marketing & advertising", "SDE", "Other expenses", 0, 2600, 2800),
    (6020, "Selling - freight & distribution", "SDE", "Other expenses", 0, 2300, 2500),
    (7000, "G&A - salaries", "GAE", "Employee benefits", 0, 4700, 5000),
    (7010, "G&A - EOSB current service cost", "GAE", "Employee benefits", 0, 550, 600),
    (7020, "G&A - short-term rent & utilities", "GAE", "Other expenses", 0, 1150, 1200),
    (7030, "G&A - depreciation of PPE", "GAE", "Depreciation", 0, 1000, 1100),
    (7040, "G&A - depreciation of right-of-use assets", "GAE", "Depreciation", 0, 1450, 1500),
    (7050, "G&A - professional & audit fees", "GAE", "Other expenses", 0, 1750, 1800),
    (7100, "Impairment loss on trade receivables (ECL)", "ECL", "Impairment losses (IFRS 9)", 0, 650, 800),
    (7200, "Other operating income", "OOI", "", 0, -450, -600),
    (7300, "FX differences - trade balances", "FXOP", "", 0, 200, 300),
    (8000, "Share of profit of associates & JVs", "ASSOCP", "", 0, -950, -1200),
    (8010, "Dividend income - equity investments", "DIV", "", 0, -250, -300),
    (8020, "Rental income - investment property", "RENT", "", 0, -480, -500),
    (8030, "Interest income - cash & deposits", "INTINC", "", 0, -320, -400),
    (9000, "Interest expense - bank borrowings", "INTBOR", "", 0, 2300, 2100),
    (9010, "Interest expense - lease liabilities", "INTLEASE", "", 0, 650, 600),
    (9020, "Interest cost - end-of-service benefits", "INTEOSB", "", 0, 320, 350),
    (9030, "FX differences - borrowings", "FXFIN", "", 0, 150, 200),
    (9500, "Zakat expense", "ZAKAT", "", 0, 800, 900),
    (9510, "Income tax expense", "ITAX", "", 0, 130, 150),
    (9800, "OCI - fair value gain on FVOCI investments", "OCI_FV", "", 0, -180, -250),
    (9810, "OCI - remeasurement of EOSB (actuarial)", "OCI_EOSB", "", 0, -60, 120),
]
IS_PL = lambda acc: acc >= 4000
# cash plug so each TB balances (2025 is a post-closing balance sheet TB)
for idx in (4, 5, 6):
    s = sum((a[idx] or 0) for a in A if not (idx == 4 and IS_PL(a[0])))
    lst = list(A[0]); lst[idx] = -s; A[0] = tuple(lst)
bal = {a[0]: a for a in A}
assert -sum(a[6] for a in A if IS_PL(a[0]) and a[0] < 9800) == 12900
assert -sum(a[5] for a in A if IS_PL(a[0]) and a[0] < 9800) == 9150
print("Cash 1100:", A[0][4:7])

# Year-end adjusting entries 2027 (JE, acc, dr, cr, description)
AJE = [
    ("AJE-01", 7100, 200, 0, "ECL top-up per IFRS 9 provision matrix"),
    ("AJE-01", 1210, 0, 200, "ECL top-up per IFRS 9 provision matrix"),
    ("AJE-02", 7050, 150, 0, "Accrue statutory audit fee FY2027"),
    ("AJE-02", 2150, 0, 150, "Accrue statutory audit fee FY2027"),
    ("AJE-03", 9500, 900, 0, "Zakat provision per zakat computation"),
    ("AJE-03", 9510, 150, 0, "Income tax provision (foreign shareholding)"),
    ("AJE-03", 2200, 0, 1050, "Zakat & income tax provision"),
    ("AJE-04", 7200, 400, 0, "IFRS 18: interest on deposits booked in other income -> Investing"),
    ("AJE-04", 8030, 0, 400, "IFRS 18: interest on deposits booked in other income -> Investing"),
    ("AJE-05", 9030, 200, 0, "IFRS 18: FX on borrowings booked in trade FX -> Financing"),
    ("AJE-05", 7300, 0, 200, "IFRS 18: FX on borrowings booked in trade FX -> Financing"),
    ("AJE-06", 5020, 420, 0, "December depreciation not run in fixed-asset register"),
    ("AJE-06", 7030, 90, 0, "December depreciation not run in fixed-asset register"),
    ("AJE-06", 1510, 0, 510, "December depreciation not run in fixed-asset register"),
    ("AJE-07", 3450, 1290, 0, "Transfer 10% of profit (12,900) to statutory reserve"),
    ("AJE-07", 3200, 0, 1290, "Transfer 10% of profit (12,900) to statutory reserve"),
]
adj = {}
for je, acc, dr, cr, _ in AJE:
    adj[acc] = adj.get(acc, 0) + dr - cr
unadj27 = {a[0]: a[6] - adj.get(a[0], 0) for a in A}

# ---------------------------------------------------------------------------
# FS lines master: code, description, statement, IFRS18 category, IAS1 caption, sign
# ---------------------------------------------------------------------------
L = [
    ("PPE", "Property, plant and equipment", "SFP", "Non-current assets", "", 1),
    ("ROU", "Right-of-use assets", "SFP", "Non-current assets", "", 1),
    ("INVPROP", "Investment property", "SFP", "Non-current assets", "", 1),
    ("ASSOC", "Investments in associates and joint ventures", "SFP", "Non-current assets", "", 1),
    ("FVOCI", "Equity investments at FVOCI", "SFP", "Non-current assets", "", 1),
    ("INV", "Inventories", "SFP", "Current assets", "", 1),
    ("TR", "Trade receivables", "SFP", "Current assets", "", 1),
    ("OREC", "Prepayments and other receivables", "SFP", "Current assets", "", 1),
    ("CASH", "Cash and cash equivalents", "SFP", "Current assets", "", 1),
    ("SC", "Share capital", "EQ", "Equity", "", -1),
    ("SR", "Statutory reserve (closing per TB)", "EQ", "Equity", "", -1),
    ("OCIRES", "FVOCI reserve (opening per TB)", "EQ", "Equity", "", -1),
    ("RE_OPEN", "Retained earnings (opening per TB)", "EQ", "Equity", "", -1),
    ("TRSR", "Transfer to statutory reserve", "EQ", "Equity", "", -1),
    ("DIVD", "Dividends declared", "EQ", "Equity", "", -1),
    ("BORR_NC", "Borrowings - non-current", "SFP", "Non-current liabilities", "", -1),
    ("LEASE_NC", "Lease liabilities - non-current", "SFP", "Non-current liabilities", "", -1),
    ("EOSB", "Employees' end-of-service benefits", "SFP", "Non-current liabilities", "", -1),
    ("TP", "Trade payables", "SFP", "Current liabilities", "", -1),
    ("OPAY", "Accruals and other payables", "SFP", "Current liabilities", "", -1),
    ("BORR_C", "Borrowings - current portion", "SFP", "Current liabilities", "", -1),
    ("LEASE_C", "Lease liabilities - current", "SFP", "Current liabilities", "", -1),
    ("TAXPAY", "Zakat and income tax payable", "SFP", "Current liabilities", "", -1),
    ("REV", "Revenue", "PL", "Operating", "Revenue", -1),
    ("COS", "Cost of sales", "PL", "Operating", "Cost of sales", -1),
    ("SDE", "Selling and distribution expenses", "PL", "Operating", "Selling and distribution expenses", -1),
    ("GAE", "General and administrative expenses", "PL", "Operating", "General and administrative expenses", -1),
    ("ECL", "Impairment of trade receivables (ECL)", "PL", "Operating", "Other expenses", -1),
    ("OOI", "Other operating income", "PL", "Operating", "Other income", -1),
    ("FXOP", "FX differences on trade balances", "PL", "Operating", "Other expenses", -1),
    ("ASSOCP", "Share of profit of associates and JVs", "PL", "Investing", "Share of profit of associates and JVs", -1),
    ("DIV", "Dividends from equity investments", "PL", "Investing", "Other income", -1),
    ("RENT", "Rental income, investment property", "PL", "Investing", "Other income", -1),
    ("INTINC", "Income from cash and deposits", "PL", "Investing", "Finance income", -1),
    ("INTBOR", "Interest on borrowings", "PL", "Financing", "Finance costs", -1),
    ("INTLEASE", "Interest on lease liabilities", "PL", "Financing", "Finance costs", -1),
    ("INTEOSB", "Interest cost, end-of-service benefits", "PL", "Financing", "Finance costs", -1),
    ("FXFIN", "FX differences on borrowings", "PL", "Financing", "Finance costs", -1),
    ("ZAKAT", "Zakat", "PL", "Income taxes", "Zakat and income tax", -1),
    ("ITAX", "Income tax", "PL", "Income taxes", "Zakat and income tax", -1),
    ("OCI_FV", "Fair value gain on equity investments at FVOCI", "OCI", "OCI - not reclassified", "OCI", -1),
    ("OCI_EOSB", "Remeasurement of end-of-service benefits", "OCI", "OCI - not reclassified", "OCI", -1),
]

NA = len(A)
COA0 = 5            # first data row COA_Map
WTB0 = 7            # first data row WTB
WTB1 = WTB0 + NA - 1
FSL0 = 5
FSL1 = FSL0 + len(L) - 1
R = "$7:$"  # helper not used

# ======================= COVER ===========================================
cv = wb.active
cv.title = "Cover"
title(cv, "From Trial Balance to IFRS Annual Financial Statements - Automated (IFRS 18)",
      "One Excel model: TB export in -> mapping -> adjustments -> working TB -> FS lines -> statements, notes & checks out. All figures are fictional / illustrative.")
widths(cv, {"A": 3, "B": 30, "C": 26, "D": 4, "E": 22, "F": 4, "G": 22, "H": 4, "I": 22, "J": 4, "K": 22, "L": 30})
w(cv, "B4", "MODEL INPUTS (edit yellow cells only)", bold=True, color=NAVY)
inputs = [
    ("Entity name", "Illustrative Trading Co. (fictional)"),
    ("Presentation currency / unit", "SAR '000"),
    ("Reporting date (day & month)", "31 December"),
    ("Current year (CY)", "2027"),
    ("Prior year (PY, restated)", "2026"),
    ("Opening SFP date", '="1 January "&C9'),
    ("Statutory reserve rate", 0.10),
    ("Weighted avg. ordinary shares ('000)", 4000),
    ("Rounding tolerance for checks", 0.5),
]
for i, (k, v) in enumerate(inputs):
    r = 5 + i
    w(cv, f"B{r}", k)
    is_f = isinstance(v, str) and v.startswith("=")
    c = w(cv, f"C{r}", v, color=BLACK if is_f else BLUE, fill=None if is_f else FILL_IN,
          fmt=PCT if k.startswith("Statutory") else (NUM if isinstance(v, (int, float)) else None))
cv["C11"].number_format = "0%"
cv["C13"].number_format = "0.0"
w(cv, "B15", "OVERALL MODEL STATUS", bold=True, color=NAVY)
w(cv, "C15", "=Checks!D4", bold=True, h="center")
w(cv, "B16", "Profit for the year (CY)")
w(cv, "C16", "=SOPL!D40", fmt=NUM, color=GREEN)
w(cv, "B17", "Total assets (CY)")
w(cv, "C17", "=SFP!D19", fmt=NUM, color=GREEN)

w(cv, "B19", "PROCESS FLOW (click a box to jump to the sheet)", bold=True, color=NAVY)
flow = [
    ("1  TB export", "TB_2027", "Paste ledger TB (Acc, Name, Dr, Cr). Also TB_2026 & TB_2025."),
    ("2  Map accounts", "COA_Map", "Each account -> FS line, IFRS 18 category, nature of expense."),
    ("3  Year-end AJEs", "AJE_2027", "Adjusting & IFRS 18 reclass entries (balanced)."),
    ("4  Working TB", "WTB", "SUMIFS pulls TB + AJEs per account: unadjusted -> adjusted."),
    ("5  FS lines", "FS_Lines", "SUMIFS aggregates WTB by FS line code, 3 periods."),
]
flow2 = [
    ("6  Statements", "SOPL", "SOPL & OCI (IFRS 18), SFP, SOCE, SCF."),
    ("7  Workings", "CF_Workings", "Roll-forwards drive the cash-flow statement."),
    ("8  Notes", "Notes", "Expenses by nature, MPM, PPE, ECL, debt, tax, EPS."),
    ("9  IFRS 18 restate", "IFRS18_Restate", "2026 IAS 1 -> IFRS 18 transition bridge."),
    ("10 Checks", "Checks", "All tie-outs must read OK before issue."),
]
cols = ["C", "E", "G", "I", "K"]
for row0, fl in ((20, flow), (24, flow2)):
    for i, (lab, sh, desc) in enumerate(fl):
        col = cols[i]
        c = w(cv, f"{col}{row0}", lab, bold=True, color=WHITE, fill=FILL_HDR, h="center")
        c.hyperlink = f"#'{sh}'!A1"
        w(cv, f"{col}{row0+1}", desc, size=8, wrap=True, color=GREY)
        cv.row_dimensions[row0 + 1].height = 36
        if i < 4:
            w(cv, f"{chr(ord(col)+1)}{row0}", "->", bold=True, h="center", color=NAVY)
w(cv, "B20", "Input & mapping", italic=True, color=GREY)
w(cv, "B24", "Output & control", italic=True, color=GREY)

w(cv, "B28", "OTHER SHEETS", bold=True, color=NAVY)
others = [("TB_Monthly_2027", "Monthly ledger movements (P&L) - management reporting source"),
          ("Mgmt_Report", "Monthly management report with month selector (YTD, trend, chart)"),
          ("SFP", "Statement of financial position (3 dates)"),
          ("SOCE", "Statement of changes in equity"),
          ("SCF", "Statement of cash flows (indirect; IFRS 18 amendments to IAS 7)")]
for i, (sh, d) in enumerate(others):
    c = w(cv, f"B{29+i}", sh, color="0563C1")
    c.hyperlink = f"#'{sh}'!A1"
    c.font = Font(name=F, color="0563C1", underline="single")
    w(cv, f"C{29+i}", d)

w(cv, "B35", "COLOUR LEGEND", bold=True, color=NAVY)
leg = [("Blue text / yellow fill", "Hard-coded input (TB exports, mapping, AJEs, model inputs)", BLUE, FILL_IN),
       ("Black text", "Formula / calculation", BLACK, None),
       ("Green text", "Link pulled from another sheet", GREEN, None),
       ("Grey code (col A)", "Map code that drives SUMIFS - do not delete", GREY, None)]
for i, (a, b, col, fl) in enumerate(leg):
    w(cv, f"B{36+i}", a, color=col, fill=fl)
    w(cv, f"C{36+i}", b)

w(cv, "B41", "HOW TO RUN NEXT YEAR (15-minute close)", bold=True, color=NAVY)
steps = [
    "1. Change CY / PY on this sheet (headings update everywhere).",
    "2. Move TB_2027 -> TB_2026 and TB_2026 -> TB_2025 (paste values); paste the new ledger TB into TB_2027.",
    "3. Any 'NOT MAPPED' flag in column E of a TB sheet? Add the account to COA_Map (pick an FS line code).",
    "4. Clear AJE_2027 and post this year's adjusting entries (Dr = Cr). Paste monthly movements into TB_Monthly_2027.",
    "5. Review Checks: every line must read OK. Statements, notes and SCF recalculate automatically.",
    "Key formulas: SUMIFS (TB -> WTB -> FS_Lines -> statements), INDEX/MATCH (mapping), SUMPRODUCT (YTD), COUNTIF (completeness).",
]
for i, s in enumerate(steps):
    w(cv, f"B{42+i}", s)
w(cv, "B49", "IFRS 18 'Presentation and Disclosure in Financial Statements' is effective for annual periods beginning on or after 1 January 2027 and is applied retrospectively, so the 2026 comparatives are restated.",
  italic=True, color=GREY, size=9)

# ======================= COA_Map =========================================
cm = wb.create_sheet("COA_Map")
title(cm, "Chart of accounts mapping (master data)",
      "Each ledger account is mapped once to an FS line code. Categories and captions flow from FS_Lines via INDEX/MATCH.")
back_link(cm)
widths(cm, {"A": 9, "B": 44, "C": 12, "D": 40, "E": 9, "F": 22, "G": 32})
hdr(cm, 4, ["Acc No", "Account name", "FS line code", "FS line (lookup)", "Statement", "IFRS 18 category", "Nature of expense (IFRS 18 para 83)"])
for i, a in enumerate(A):
    r = COA0 + i
    w(cm, f"A{r}", a[0], color=BLUE)
    w(cm, f"B{r}", a[1], color=BLUE)
    w(cm, f"C{r}", a[2], color=BLUE, h="center")
    w(cm, f"D{r}", f'=IFERROR(INDEX(FS_Lines!$B${FSL0}:$B${FSL1},MATCH(C{r},FS_Lines!$A${FSL0}:$A${FSL1},0)),"INVALID CODE")')
    w(cm, f"E{r}", f'=IFERROR(INDEX(FS_Lines!$C${FSL0}:$C${FSL1},MATCH(C{r},FS_Lines!$A${FSL0}:$A${FSL1},0)),"")', h="center")
    w(cm, f"F{r}", f'=IFERROR(INDEX(FS_Lines!$D${FSL0}:$D${FSL1},MATCH(C{r},FS_Lines!$A${FSL0}:$A${FSL1},0)),"")')
    w(cm, f"G{r}", a[3], color=BLUE)
cm.freeze_panes = "A5"
dv = DataValidation(type="list", formula1=f"=FS_Lines!$A${FSL0}:$A${FSL1}", allow_blank=False)
cm.add_data_validation(dv)
dv.add(f"C{COA0}:C{COA0+NA+20}")

# ======================= FS_Lines ========================================
fl = wb.create_sheet("FS_Lines")
title(fl, "FS line summary - aggregation of the adjusted working TB",
      "Value = Sign x SUMIFS(WTB balance, WTB FS line code, code). Sign +1 = debit-natured asset line; -1 = credit lines and P&L (income +, expense -).")
back_link(fl, "K1")
widths(fl, {"A": 11, "B": 44, "C": 9, "D": 22, "E": 34, "F": 6, "G": 13, "H": 13, "I": 13, "J": 10})
hdr(fl, 4, ["Code", "FS line", "Statement", "IFRS 18 category / SFP class", "IAS 1 caption (as previously reported)", "Sign", None, None, None, "# accts"])
w(fl, "G4", '="CY "&Cover!$C$8', bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(fl, "H4", '="PY "&Cover!$C$9', bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(fl, "I4", '="Open "&(Cover!$C$9-1)', bold=True, color=WHITE, fill=FILL_HDR, h="center")
WR = f"WTB!$C${WTB0}:$C${WTB1}"
for i, l in enumerate(L):
    r = FSL0 + i
    for j, v in enumerate(l):
        w(fl, f"{'ABCDEF'[j]}{r}", v, color=BLUE, h="center" if j in (2, 5) else None)
    w(fl, f"G{r}", f"=$F{r}*SUMIFS(WTB!$K${WTB0}:$K${WTB1},{WR},$A{r})", fmt=NUM)
    w(fl, f"H{r}", f"=$F{r}*SUMIFS(WTB!$G${WTB0}:$G${WTB1},{WR},$A{r})", fmt=NUM)
    w(fl, f"I{r}", f"=$F{r}*SUMIFS(WTB!$F${WTB0}:$F${WTB1},{WR},$A{r})", fmt=NUM)
    w(fl, f"J{r}", f"=COUNTIF(COA_Map!$C${COA0}:$C${COA0+NA+20},A{r})", h="center")
fl.freeze_panes = "C5"
FSLI = {l[0]: FSL0 + i for i, l in enumerate(L)}


def FS(code, per):  # per: 'G' CY, 'H' PY, 'I' opening
    return f"SUMIFS(FS_Lines!${per}${FSL0}:${per}${FSL1},FS_Lines!$A${FSL0}:$A${FSL1},\"{code}\")"


# ======================= TB sheets =======================================
def tb_sheet(name, ttl, rows):
    ws = wb.create_sheet(name)
    title(ws, ttl, "PASTE AREA: raw ledger export (Acc No, Name, Debit, Credit). Column E flags any account missing from COA_Map.")
    back_link(ws, "G1")
    widths(ws, {"A": 10, "B": 46, "C": 14, "D": 14, "E": 14})
    hdr(ws, 5, ["Acc No", "Account name", "Debit", "Credit", "Mapped?"])
    r = 6
    for acc, nm, v in rows:
        if v == 0:
            continue
        w(ws, f"A{r}", acc, color=BLUE)
        w(ws, f"B{r}", nm, color=BLUE)
        w(ws, f"C{r}", v if v > 0 else None, color=BLUE, fmt=NUM)
        w(ws, f"D{r}", -v if v < 0 else None, color=BLUE, fmt=NUM)
        w(ws, f"E{r}", f'=IF(A{r}="","",IF(COUNTIF(COA_Map!$A${COA0}:$A${COA0+NA+20},A{r})=0,"NOT MAPPED","OK"))', h="center")
        r += 1
    last = 300
    w(ws, "B3", "Totals", bold=True)
    w(ws, "C3", f"=SUM(C6:C{last})", bold=True, fmt=NUM, border=TOP)
    w(ws, "D3", f"=SUM(D6:D{last})", bold=True, fmt=NUM, border=TOP)
    w(ws, "E3", f'=IF(ABS(C3-D3)<Cover!$C$13,"Balanced","OUT OF BALANCE")', bold=True, h="center")
    ws.freeze_panes = "A6"
    ws.conditional_formatting.add("E6:E300", CellIsRule(operator="equal", formula=['"NOT MAPPED"'], fill=PatternFill("solid", fgColor="FFC7CE")))
    return ws


tb_sheet("TB_2027", "Trial balance export - FY2027 (unadjusted, pre-closing)", [(a[0], a[1], unadj27[a[0]]) for a in A])
tb_sheet("TB_2026", "Trial balance export - FY2026 (final, audited; accounts re-mapped for IFRS 18)", [(a[0], a[1], a[5]) for a in A])
tb_sheet("TB_2025", "Trial balance export - 31 Dec 2025 (post-closing; opening SFP for 1 Jan 2026)", [(a[0], a[1], a[4]) for a in A if not IS_PL(a[0])])


def tbsum(sheet, accref):
    return (f"SUMIFS({sheet}!$C$6:$C$300,{sheet}!$A$6:$A$300,{accref})"
            f"-SUMIFS({sheet}!$D$6:$D$300,{sheet}!$A$6:$A$300,{accref})")


# ======================= AJE =============================================
aj = wb.create_sheet("AJE_2027")
title(aj, "Year-end adjusting & IFRS 18 reclassification entries - FY2027",
      "Post entries here (Dr = Cr per JE). WTB picks them up by account with SUMIFS. Supporting computations referenced in descriptions.")
back_link(aj, "H1")
widths(aj, {"A": 9, "B": 9, "C": 40, "D": 12, "E": 12, "F": 62, "G": 12})
hdr(aj, 5, ["JE No", "Acc No", "Account name (lookup)", "Debit", "Credit", "Description / support", "FS line"])
for i, (je, acc, dr, cr, d) in enumerate(AJE):
    r = 6 + i
    w(aj, f"A{r}", je, color=BLUE)
    w(aj, f"B{r}", acc, color=BLUE)
    w(aj, f"C{r}", f'=IFERROR(INDEX(COA_Map!$B${COA0}:$B${COA0+NA+20},MATCH(B{r},COA_Map!$A${COA0}:$A${COA0+NA+20},0)),"NOT MAPPED")')
    w(aj, f"D{r}", dr or None, color=BLUE, fmt=NUM)
    w(aj, f"E{r}", cr or None, color=BLUE, fmt=NUM)
    w(aj, f"F{r}", d, color=BLUE)
    w(aj, f"G{r}", f'=IFERROR(INDEX(COA_Map!$C${COA0}:$C${COA0+NA+20},MATCH(B{r},COA_Map!$A${COA0}:$A${COA0+NA+20},0)),"")', h="center")
w(aj, "C3", "Totals", bold=True)
w(aj, "D3", "=SUM(D6:D200)", bold=True, fmt=NUM, border=TOP)
w(aj, "E3", "=SUM(E6:E200)", bold=True, fmt=NUM, border=TOP)
w(aj, "F3", '=IF(ABS(D3-E3)<Cover!$C$13,"Balanced","OUT OF BALANCE")', bold=True)
aj["D3"].comment = Comment("AJE-07 statutory reserve transfer is hard-coded (10% x profit) to avoid a circular reference; Checks sheet re-tests it against the formula.", "Model")
aj.freeze_panes = "A6"

# ======================= WTB =============================================
wt = wb.create_sheet("WTB")
title(wt, "Working trial balance (account level)",
      "Balances signed Dr(+) / Cr(-). Unadjusted = SUMIFS on TB export; Adjusted = Unadjusted + AJE Dr - AJE Cr.")
back_link(wt, "M1")
widths(wt, {"A": 9, "B": 42, "C": 11, "D": 8, "E": 20, "F": 13, "G": 13, "H": 13, "I": 11, "J": 11, "K": 13, "L": 30})
hdr(wt, 6, ["Acc No", "Account name", "FS line", "Stmt", "IFRS 18 category", None, None, None, "AJE Dr", "AJE Cr", None, "Nature of expense"])
w(wt, "F6", '="31 Dec "&(Cover!$C$9-1)', bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(wt, "G6", '=Cover!$C$9&" final"', bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(wt, "H6", '=Cover!$C$8&" unadjusted"', bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(wt, "K6", '=Cover!$C$8&" adjusted"', bold=True, color=WHITE, fill=FILL_HDR, h="center")
for i in range(NA):
    r = WTB0 + i
    cr = COA0 + i
    w(wt, f"A{r}", f"=COA_Map!A{cr}", color=GREEN)
    w(wt, f"B{r}", f"=COA_Map!B{cr}", color=GREEN)
    w(wt, f"C{r}", f"=COA_Map!C{cr}", color=GREEN, h="center")
    w(wt, f"D{r}", f"=COA_Map!E{cr}", color=GREEN, h="center")
    w(wt, f"E{r}", f"=COA_Map!F{cr}", color=GREEN)
    w(wt, f"F{r}", "=" + tbsum("TB_2025", f"$A{r}"), fmt=NUM)
    w(wt, f"G{r}", "=" + tbsum("TB_2026", f"$A{r}"), fmt=NUM)
    w(wt, f"H{r}", "=" + tbsum("TB_2027", f"$A{r}"), fmt=NUM)
    w(wt, f"I{r}", f"=SUMIFS(AJE_2027!$D$6:$D$200,AJE_2027!$B$6:$B$200,$A{r})", fmt=NUM)
    w(wt, f"J{r}", f"=SUMIFS(AJE_2027!$E$6:$E$200,AJE_2027!$B$6:$B$200,$A{r})", fmt=NUM)
    w(wt, f"K{r}", f"=H{r}+I{r}-J{r}", fmt=NUM, bold=True)
    w(wt, f"L{r}", f'=IF(COA_Map!G{cr}=0,"",COA_Map!G{cr})', color=GREEN)
w(wt, "B4", "Net total (must be zero)", bold=True)
for col in "FGHIJK":
    w(wt, f"{col}4", f"=SUM({col}{WTB0}:{col}{WTB1})", bold=True, fmt=NUM, border=TOP)
wt.freeze_panes = "C7"


def WB(acc, col):
    return f"SUMIFS(WTB!${col}${WTB0}:${col}${WTB1},WTB!$A${WTB0}:$A${WTB1},{acc})"


# ======================= Monthly TB ======================================
import math
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
wts = [0.070, 0.072, 0.080, 0.083, 0.085, 0.078, 0.075, 0.082, 0.088, 0.092, 0.095, 0.100]
wts = [x / sum(wts) for x in wts]
tm = wb.create_sheet("TB_Monthly_2027")
title(tm, "Monthly ledger movements FY2027 - P&L accounts (before year-end AJEs)",
      "PASTE AREA: monthly movement per account, signed Dr(+)/Cr(-). Column R reconciles the 12 months to the annual unadjusted TB.")
back_link(tm, "T1")
widths(tm, {"A": 9, "B": 40, "C": 10})
hdr(tm, 5, ["Acc No", "Account name", "FS line"] + MONTHS + ["Total", "Annual TB", "Diff"])
pl_accts = [a for a in A if IS_PL(a[0])]
for i, a in enumerate(pl_accts):
    r = 6 + i
    tot = unadj27[a[0]]
    vals = []
    run = 0
    for m in range(11):
        f = 1.0 if a[0] in (9800, 9810) else 1.0
        v = round(tot * wts[m] * (1 + 0.04 * math.sin(m + a[0] % 7)))
        vals.append(v); run += v
    vals.append(tot - run)
    w(tm, f"A{r}", a[0], color=BLUE)
    w(tm, f"B{r}", f'=IFERROR(INDEX(COA_Map!$B${COA0}:$B${COA0+NA+20},MATCH(A{r},COA_Map!$A${COA0}:$A${COA0+NA+20},0)),"NOT MAPPED")')
    w(tm, f"C{r}", f'=IFERROR(INDEX(COA_Map!$C${COA0}:$C${COA0+NA+20},MATCH(A{r},COA_Map!$A${COA0}:$A${COA0+NA+20},0)),"")', h="center")
    for m, v in enumerate(vals):
        col = chr(ord("D") + m)
        w(tm, f"{col}{r}", v, color=BLUE, fmt=NUM)
    w(tm, f"P{r}", f"=SUM(D{r}:O{r})", fmt=NUM, bold=True)
    w(tm, f"Q{r}", f"={WB(f'$A{r}', 'H')}", fmt=NUM, color=GREEN)
    w(tm, f"R{r}", f"=P{r}-Q{r}", fmt=NUM)
TM1 = 6 + len(pl_accts) - 1
for col in [chr(c) for c in range(ord("D"), ord("S"))]:
    tm.column_dimensions[col].width = 10
tm.freeze_panes = "D6"
w(tm, "B3", "Total reconciling difference", bold=True)
w(tm, "R3", f"=SUMPRODUCT(ABS(R6:R{TM1}))", bold=True, fmt=NUM)

# ======================= Mgmt_Report =====================================
mr = wb.create_sheet("Mgmt_Report")
title(mr, "Monthly management report - IFRS 18 structure (from monthly ledger)",
      "Select the month in C4. Month, YTD and trend columns are built with SUMIFS / INDEX / SUMPRODUCT on TB_Monthly_2027. Ledger basis: before year-end AJEs.")
back_link(mr, "H1")
widths(mr, {"A": 9, "B": 40, "C": 13, "D": 13, "E": 13, "F": 10, "G": 2})
w(mr, "B4", "Select month >>", bold=True)
w(mr, "C4", "Sep", color=BLUE, fill=FILL_IN, bold=True, h="center")
dvm = DataValidation(type="list", formula1='"' + ",".join(MONTHS) + '"', allow_blank=False)
mr.add_data_validation(dvm); dvm.add("C4")
w(mr, "B5", "Month number")
w(mr, "C5", "=MATCH(C4,TB_Monthly_2027!$D$5:$O$5,0)", h="center")
hdr(mr, 7, ["Code", "Line item", None, None, "Full year", "YTD % FY"])
w(mr, "C7", '=C4&"-"&Cover!$C$8', bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(mr, "D7", '="YTD "&C4', bold=True, color=WHITE, fill=FILL_HDR, h="center")
for m in range(12):
    c = mr.cell(row=7, column=8 + m)
    c.value = MONTHS[m]; c.font = Font(name=F, bold=True, color=WHITE); c.fill = FILL_HDR
    c.alignment = Alignment(horizontal="center")
    mr.column_dimensions[c.column_letter].width = 10
TMC = f"TB_Monthly_2027!$C$6:$C${TM1}"
TMV = f"TB_Monthly_2027!$D$6:$O${TM1}"
mrows = [("REV", "Revenue"), ("COS", "Cost of sales"), ("=GP", "Gross profit"), ("SDE", "Selling & distribution"),
         ("GAE", "General & administrative"), ("ECL", "Impairment (ECL)"), ("OOI", "Other operating income"),
         ("FXOP", "FX on trade balances"), ("=OP", "Operating profit"), ("ASSOCP", "Share of associates & JVs"),
         ("DIV", "Dividends"), ("RENT", "Rental income"), ("INTINC", "Income from cash & deposits"),
         ("=PBFIT", "Profit before financing and income taxes"), ("INTBOR", "Interest on borrowings"),
         ("INTLEASE", "Interest on leases"), ("INTEOSB", "Interest cost, EOSB"), ("FXFIN", "FX on borrowings"),
         ("=PBT", "Profit before zakat & income tax"), ("ZAKAT", "Zakat"), ("ITAX", "Income tax"), ("=NP", "Profit for the period")]
r = 8
pos = {}
cols_val = ["C", "D", "E"] + [chr(ord("H") + m) for m in range(12)]
for code, lab in mrows:
    pos[code] = r
    if code.startswith("="):
        w(mr, f"B{r}", lab, bold=True)
        rng = {"=GP": ("REV", "COS"), "=OP": ("=GP", "FXOP"), "=PBFIT": ("=OP", "INTINC"),
               "=PBT": ("=PBFIT", "FXFIN"), "=NP": ("=PBT", "ITAX")}[code]
        a0 = pos[rng[0]]; a1 = pos[rng[1]]
        for col in cols_val:
            w(mr, f"{col}{r}", f"=SUM({col}{a0}:{col}{a1})" if code == "=GP" else f"={col}{a0}+SUM({col}{a0+1}:{col}{a1})",
              fmt=NUM, bold=True, fill=FILL_SUB, border=TOP)
        mr[f"B{r}"].fill = FILL_SUB
    else:
        w(mr, f"A{r}", code, color=GREY, size=8)
        w(mr, f"B{r}", lab, ind=1)
        w(mr, f"C{r}", f"=-SUMIFS(INDEX({TMV},0,$C$5),{TMC},$A{r})", fmt=NUM)
        w(mr, f"D{r}", f"=-SUMPRODUCT(({TMC}=$A{r})*(COLUMN(TB_Monthly_2027!$D$5:$O$5)-COLUMN(TB_Monthly_2027!$D$5)+1<=$C$5)*{TMV})", fmt=NUM)
        w(mr, f"E{r}", f"=-SUMIFS(TB_Monthly_2027!$P$6:$P${TM1},{TMC},$A{r})", fmt=NUM)
        for m in range(12):
            mc = chr(ord("D") + m)
            w(mr, f"{chr(ord('H')+m)}{r}", f"=-SUMIFS(TB_Monthly_2027!${mc}$6:${mc}${TM1},{TMC},$A{r})", fmt=NUM)
    w(mr, f"F{r}", f"=IF(E{r}=0,0,D{r}/E{r})", fmt=PCT)
    r += 1
r += 1
w(mr, f"B{r}", "KPIs", bold=True, color=NAVY); r += 1
for lab, num in (("Gross margin %", "=GP"), ("Operating margin %", "=OP"), ("Net margin %", "=NP")):
    w(mr, f"B{r}", lab)
    for col in cols_val:
        w(mr, f"{col}{r}", f"=IF({col}{pos['REV']}=0,0,{col}{pos[num]}/{col}{pos['REV']})", fmt=PCT)
    r += 1
w(mr, f"B{r+1}", "Note: monthly ledger excludes year-end AJEs (zakat/tax provision, IFRS 18 reclasses, December depreciation, ECL top-up, audit accrual). Full-year column agrees to the unadjusted TB (see Checks).",
  italic=True, color=GREY, size=8)
ch = BarChart(); ch.type = "col"; ch.title = "Monthly revenue vs operating profit"
ch.add_data(Reference(mr, min_col=8, max_col=19, min_row=pos["REV"]), from_rows=True, titles_from_data=False)
ln = LineChart()
ln.add_data(Reference(mr, min_col=8, max_col=19, min_row=pos["=OP"]), from_rows=True, titles_from_data=False)
ch.set_categories(Reference(mr, min_col=8, max_col=19, min_row=7))
ch.series[0].tx = None
from openpyxl.chart.series import SeriesLabel
ch.series[0].tx = SeriesLabel(v="Revenue")
ln.series[0].tx = SeriesLabel(v="Operating profit")
ln.y_axis.axId = 200; ln.y_axis.title = "Operating profit"; ln.y_axis.crosses = "max"
ch.y_axis.title = "Revenue"
ch += ln
ch.roundedCorners = False
ch.legend.overlay = False
ch.title.overlay = False
ch.x_axis.delete = False; ch.y_axis.delete = False; ln.y_axis.delete = False
ch.height = 8; ch.width = 22
mr.add_chart(ch, f"H{r+3}")
mr.freeze_panes = "C8"

# ======================= SOPL ============================================
sp = wb.create_sheet("SOPL")
title(sp, None)
w(sp, "A1", '=Cover!$C$5', bold=True, size=14, color=NAVY)
w(sp, "A2", '="Statement of profit or loss and other comprehensive income for the year ended "&Cover!$C$7&" "&Cover!$C$8', bold=True, size=11)
w(sp, "A3", '="IFRS 18 presentation - "&Cover!$C$6&" - every line sits in a category; two mandatory subtotals"', italic=True, color=GREY, size=9)
back_link(sp, "G1")
widths(sp, {"A": 9, "B": 52, "C": 7, "D": 14, "E": 14, "F": 3, "G": 30})
hdr(sp, 5, ["Map code", "", "Note", None, None])
w(sp, "D5", "=Cover!$C$8", bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(sp, "E5", '=Cover!$C$9&" restated"', bold=True, color=WHITE, fill=FILL_HDR, h="center")


def plrow(ws, r, code, label, note="", indent=1):
    w(ws, f"A{r}", code, color=GREY, size=8)
    w(ws, f"B{r}", label, ind=indent)
    w(ws, f"C{r}", note, h="center", size=9)
    w(ws, f"D{r}", f"=SUMIFS(FS_Lines!$G${FSL0}:$G${FSL1},FS_Lines!$A${FSL0}:$A${FSL1},$A{r})", fmt=NUM, color=GREEN)
    w(ws, f"E{r}", f"=SUMIFS(FS_Lines!$H${FSL0}:$H${FSL1},FS_Lines!$A${FSL0}:$A${FSL1},$A{r})", fmt=NUM, color=GREEN)


def sub(ws, r, label, fd, fe, fill=FILL_SUB, tag=None, dbl=False):
    w(ws, f"B{r}", label, bold=True, fill=fill)
    w(ws, f"D{r}", fd, bold=True, fmt=NUM, fill=fill, border=TOPBOT if dbl else TOP)
    w(ws, f"E{r}", fe, bold=True, fmt=NUM, fill=fill, border=TOPBOT if dbl else TOP)
    if tag:
        w(ws, f"C{r}", tag, bold=True, size=7, color=WHITE, fill=NAVY, h="center")


def sec(ws, r, label, key):
    w(ws, f"B{r}", label, bold=True, color=NAVY, fill=FILL_SEC[key])


sec(sp, 6, "OPERATING", "Operating")
plrow(sp, 7, "REV", "Revenue", "3")
plrow(sp, 8, "COS", "Cost of sales", "4")
sub(sp, 9, "Gross profit", "=D7+D8", "=E7+E8")
plrow(sp, 10, "SDE", "Selling & distribution expenses", "4")
plrow(sp, 11, "GAE", "General & administrative expenses", "4")
plrow(sp, 12, "ECL", "Impairment of trade receivables (ECL)", "6")
plrow(sp, 13, "OOI", "Other operating income")
plrow(sp, 14, "FXOP", "FX differences on trade balances")
sub(sp, 15, "Operating profit", "=D9+SUM(D10:D14)", "=E9+SUM(E10:E14)", tag="NEW - req.")
sec(sp, 16, "INVESTING", "Investing")
plrow(sp, 17, "ASSOCP", "Share of profit of associates & JVs")
plrow(sp, 18, "DIV", "Dividends from equity investments")
plrow(sp, 19, "RENT", "Rental income, investment property")
plrow(sp, 20, "INTINC", "Income from cash & deposits")
sub(sp, 21, "Profit before financing and income taxes", "=D15+SUM(D17:D20)", "=E15+SUM(E17:E20)", fill=FILL_KEY, tag="NEW - req.")
sec(sp, 22, "FINANCING", "Financing")
plrow(sp, 23, "INTBOR", "Interest on borrowings", "7")
plrow(sp, 24, "INTLEASE", "Interest on lease liabilities", "7")
plrow(sp, 25, "INTEOSB", "Interest cost, end-of-service benefits")
plrow(sp, 26, "FXFIN", "FX differences on borrowings")
sub(sp, 27, "Profit before zakat and income tax", "=D21+SUM(D23:D26)", "=E21+SUM(E23:E26)")
sec(sp, 28, "INCOME TAXES", "Income taxes")
plrow(sp, 29, "ZAKAT", "Zakat", "8")
plrow(sp, 30, "ITAX", "Income tax", "8")
# rows 31-39 OCI;  profit at 40 for stable references
sub(sp, 31, "Profit for the year", "=D27+D29+D30", "=E27+E29+E30", dbl=True)
w(sp, "B33", "OTHER COMPREHENSIVE INCOME", bold=True, color=NAVY)
w(sp, "B34", "Items that will not be reclassified to profit or loss:", italic=True)
plrow(sp, 35, "OCI_FV", "Fair value gain on equity investments at FVOCI")
plrow(sp, 36, "OCI_EOSB", "Remeasurement of end-of-service benefits")
sub(sp, 37, "Other comprehensive income for the year", "=SUM(D35:D36)", "=SUM(E35:E36)")
sub(sp, 38, "Total comprehensive income for the year", "=D31+D37", "=E31+E37", dbl=True)
w(sp, "B40", "Profit for the year (link cell used by other sheets)", italic=True, color=GREY)
w(sp, "D40", "=D31", fmt=NUM); w(sp, "E40", "=E31", fmt=NUM)
w(sp, "B42", "Earnings per share (basic & diluted, SAR per share)", bold=True)
w(sp, "C42", "10", h="center", size=9)
w(sp, "D42", "=IF(Cover!$C$12=0,0,D31/Cover!$C$12)", fmt="0.00", bold=True)
w(sp, "E42", "=IF(Cover!$C$12=0,0,E31/Cover!$C$12)", fmt="0.00", bold=True)
w(sp, "B44", "Interest income on cash goes to Investing; interest on borrowings and leases to Financing. FX follows the item that created it. Expenses presented by function; specified expenses by nature disclosed in Note 4 (IFRS 18 para 83). MPM in Note 9.",
  italic=True, color=GREY, size=8, wrap=True)
sp.merge_cells("B44:E46")
for rr in (6, 16, 22, 28):
    for col in "CDE":
        sp[f"{col}{rr}"].fill = PatternFill("solid", fgColor=FILL_SEC[{6: "Operating", 16: "Investing", 22: "Financing", 28: "Income taxes"}[rr]])
sp.freeze_panes = "A6"

# ======================= SOCE (built before SFP references) ==============
se = wb.create_sheet("SOCE")
w(se, "A1", '=Cover!$C$5', bold=True, size=14, color=NAVY)
w(se, "A2", '="Statement of changes in equity for the year ended "&Cover!$C$7&" "&Cover!$C$8', bold=True, size=11)
w(se, "A3", '=Cover!$C$6', italic=True, color=GREY, size=9)
se.sheet_view.showGridLines = False
back_link(se, "I1")
widths(se, {"A": 3, "B": 44, "C": 13, "D": 13, "E": 13, "F": 13, "G": 13})
hdr(se, 5, ["", "", "Share capital", "Statutory reserve", "FVOCI reserve", "Retained earnings", "Total equity"])


def soce_block(r, yr_col, pl_col, open_ref):
    # r: first row; yr_col FS_Lines col for the year's TB; pl_col SOPL column
    lab_open = '="Balance at 1 January "&' + ("(Cover!$C$9)" if yr_col == "H" else "Cover!$C$8")
    w(se, f"B{r}", lab_open, bold=True)
    if open_ref is None:
        w(se, f"C{r}", f"={FS('SC','I')}", fmt=NUM, color=GREEN)
        w(se, f"D{r}", f"={FS('SR','I')}", fmt=NUM, color=GREEN)
        w(se, f"E{r}", f"={FS('OCIRES','I')}", fmt=NUM, color=GREEN)
        w(se, f"F{r}", f"={FS('RE_OPEN','I')}", fmt=NUM, color=GREEN)
    else:
        for col in "CDEF":
            w(se, f"{col}{r}", f"={col}{open_ref}", fmt=NUM)
    w(se, f"B{r+1}", "Profit for the year", ind=1)
    w(se, f"F{r+1}", f"=SOPL!{pl_col}31", fmt=NUM, color=GREEN)
    w(se, f"B{r+2}", "Other comprehensive income", ind=1)
    w(se, f"E{r+2}", f"=SOPL!{pl_col}35", fmt=NUM, color=GREEN)
    w(se, f"F{r+2}", f"=SOPL!{pl_col}36", fmt=NUM, color=GREEN)
    w(se, f"B{r+3}", "Total comprehensive income", bold=True, ind=1)
    for col in "CDEF":
        w(se, f"{col}{r+3}", f"=SUM({col}{r+1}:{col}{r+2})", fmt=NUM, bold=True, border=TOP)
    w(se, f"B{r+4}", "Transfer to statutory reserve", ind=1)
    w(se, f"D{r+4}", f"=-{FS('TRSR', yr_col)}", fmt=NUM, color=GREEN)
    w(se, f"F{r+4}", f"={FS('TRSR', yr_col)}", fmt=NUM, color=GREEN)
    w(se, f"B{r+5}", "Dividends declared and paid", ind=1)
    w(se, f"F{r+5}", f"={FS('DIVD', yr_col)}", fmt=NUM, color=GREEN)
    lab_close = '="Balance at 31 December "&' + ("Cover!$C$9" if yr_col == "H" else "Cover!$C$8")
    w(se, f"B{r+6}", lab_close, bold=True, fill=FILL_SUB)
    for col in "CDEF":
        w(se, f"{col}{r+6}", f"={col}{r}+{col}{r+3}+SUM({col}{r+4}:{col}{r+5})", fmt=NUM, bold=True, fill=FILL_SUB, border=TOPBOT)
    for rr in range(r, r + 7):
        w(se, f"G{rr}", f"=SUM(C{rr}:F{rr})", fmt=NUM, bold=rr in (r, r + 3, r + 6),
          fill=FILL_SUB if rr == r + 6 else None, border=TOPBOT if rr == r + 6 else (TOP if rr == r + 3 else None))
    return r + 6


c26 = soce_block(6, "H", "E", None)       # rows 6..12
c27 = soce_block(14, "G", "D", c26)       # rows 14..20
w(se, "B22", "Tie-out to TB (difference should be nil)", bold=True, color=NAVY)
w(se, "B23", "Statutory reserve 31 Dec CY vs TB account 3200", ind=1)
w(se, "D23", f"=D20-{FS('SR','G')}", fmt=NUM)
w(se, "B24", "Statutory reserve 31 Dec PY vs PY TB account 3200", ind=1)
w(se, "D24", f"=D12-{FS('SR','H')}", fmt=NUM)
w(se, "B25", "FVOCI reserve 1 Jan CY vs CY TB opening (3300)", ind=1)
w(se, "E25", f"=E14-{FS('OCIRES','G')}", fmt=NUM)
w(se, "B26", "Retained earnings 1 Jan CY vs CY TB opening (3400)", ind=1)
w(se, "F26", f"=F14-{FS('RE_OPEN','G')}", fmt=NUM)
w(se, "B28", "EOSB remeasurements are recognised in OCI and taken directly to retained earnings (IAS 19). Statutory reserve: 10% of profit until it reaches 30% of share capital.",
  italic=True, color=GREY, size=8)

# ======================= SFP =============================================
sf = wb.create_sheet("SFP")
w(sf, "A1", '=Cover!$C$5', bold=True, size=14, color=NAVY)
w(sf, "A2", '="Statement of financial position as at "&Cover!$C$7&" "&Cover!$C$8', bold=True, size=11)
w(sf, "A3", '=Cover!$C$6', italic=True, color=GREY, size=9)
sf.sheet_view.showGridLines = False
back_link(sf, "H1")
widths(sf, {"A": 9, "B": 46, "C": 7, "D": 14, "E": 14, "F": 14})
hdr(sf, 5, ["Map code", "", "Note", None, None, None])
w(sf, "D5", '="31 Dec "&Cover!$C$8', bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(sf, "E5", '="31 Dec "&Cover!$C$9', bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(sf, "F5", "=Cover!$C$10", bold=True, color=WHITE, fill=FILL_HDR, h="center")


def sfrow(r, code, label, note=""):
    w(sf, f"A{r}", code, color=GREY, size=8)
    w(sf, f"B{r}", label, ind=1)
    w(sf, f"C{r}", note, h="center", size=9)
    for col, per in (("D", "G"), ("E", "H"), ("F", "I")):
        w(sf, f"{col}{r}", f"=SUMIFS(FS_Lines!${per}${FSL0}:${per}${FSL1},FS_Lines!$A${FSL0}:$A${FSL1},$A{r})", fmt=NUM, color=GREEN)


def sfsub(r, label, f, dbl=False, fill=FILL_SUB):
    w(sf, f"B{r}", label, bold=True, fill=fill)
    for col in "DEF":
        w(sf, f"{col}{r}", "=" + f.replace("#", col), bold=True, fmt=NUM, fill=fill, border=TOPBOT if dbl else TOP)


w(sf, "B6", "ASSETS", bold=True, color=NAVY)
w(sf, "B7", "Non-current assets", bold=True)
sfrow(8, "PPE", "Property, plant and equipment", "5")
sfrow(9, "ROU", "Right-of-use assets", "7")
sfrow(10, "INVPROP", "Investment property")
sfrow(11, "ASSOC", "Investments in associates and joint ventures")
sfrow(12, "FVOCI", "Equity investments at FVOCI")
sfsub(13, "Total non-current assets", "SUM(#8:#12)")
w(sf, "B14", "Current assets", bold=True)
sfrow(15, "INV", "Inventories")
sfrow(16, "TR", "Trade receivables", "6")
sfrow(17, "OREC", "Prepayments and other receivables")
sfrow(18, "CASH", "Cash and cash equivalents")
sfsub(19, "TOTAL ASSETS", "#13+SUM(#15:#18)", dbl=True, fill=FILL_KEY)
# fix row 19: total current assets omitted for compactness -> insert explicit
w(sf, "B21", "EQUITY AND LIABILITIES", bold=True, color=NAVY)
w(sf, "B22", "Equity", bold=True)
eq = [(23, "Share capital", "C"), (24, "Statutory reserve", "D"), (25, "FVOCI reserve", "E"), (26, "Retained earnings", "F")]
for r_, lab, scol in eq:
    w(sf, f"A{r_}", "SOCE", color=GREY, size=8)
    w(sf, f"B{r_}", lab, ind=1)
    w(sf, f"D{r_}", f"=SOCE!{scol}{c27}", fmt=NUM, color=GREEN)
    w(sf, f"E{r_}", f"=SOCE!{scol}{c26}", fmt=NUM, color=GREEN)
    w(sf, f"F{r_}", f"=SOCE!{scol}6", fmt=NUM, color=GREEN)
sfsub(27, "Total equity", "SUM(#23:#26)")
w(sf, "B28", "Non-current liabilities", bold=True)
sfrow(29, "BORR_NC", "Borrowings", "7")
sfrow(30, "LEASE_NC", "Lease liabilities", "7")
sfrow(31, "EOSB", "Employees' end-of-service benefits")
sfsub(32, "Total non-current liabilities", "SUM(#29:#31)")
w(sf, "B33", "Current liabilities", bold=True)
sfrow(34, "TP", "Trade payables")
sfrow(35, "OPAY", "Accruals and other payables")
sfrow(36, "BORR_C", "Borrowings - current portion", "7")
sfrow(37, "LEASE_C", "Lease liabilities - current", "7")
sfrow(38, "TAXPAY", "Zakat and income tax payable", "8")
sfsub(39, "Total current liabilities", "SUM(#34:#38)")
sfsub(40, "Total liabilities", "#32+#39")
sfsub(41, "TOTAL EQUITY AND LIABILITIES", "#27+#40", dbl=True, fill=FILL_KEY)
w(sf, "B43", "Balance check (Assets - Equity - Liabilities)", italic=True)
for col in "DEF":
    w(sf, f"{col}43", f"={col}19-{col}41", fmt=NUM, italic=True)
w(sf, "B44", "Total current assets (memo)", italic=True, color=GREY)
for col in "DEF":
    w(sf, f"{col}44", f"=SUM({col}15:{col}18)", fmt=NUM, italic=True, color=GREY)
sf.freeze_panes = "A6"

# ======================= CF_Workings =====================================
cw = wb.create_sheet("CF_Workings")
title(cw, "Cash-flow workings - balance roll-forwards (derive cash flows from TB movements)",
      "Opening & closing from WTB; non-cash movements from P&L accounts; the cash flow is the balancing figure. Positive = asset/liability balance.")
back_link(cw, "G1")
widths(cw, {"A": 3, "B": 54, "C": 14, "D": 14, "E": 40})
hdr(cw, 4, ["", "Item", None, None, "Source / logic"])
w(cw, "C4", "=Cover!$C$8", bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(cw, "D4", "=Cover!$C$9", bold=True, color=WHITE, fill=FILL_HDR, h="center")
PER = {"C": ("K", "G", "K"), "D": ("G", "F", "G")}   # close, open, pl
CW = {}
rr = [5]


def cwrow(key, label, fn, src="", bold=False, sign_neg=False, fill=None):
    r = rr[0]
    CW[key] = r
    w(cw, f"B{r}", label, bold=bold, ind=0 if bold else 1, fill=fill)
    for col in "CD":
        cl, op, pl = PER[col]
        w(cw, f"{col}{r}", "=" + fn(col, cl, op, pl), fmt=NUM, bold=bold, fill=fill)
    w(cw, f"E{r}", src, size=8, color=GREY)
    rr[0] += 1


def head(t):
    r = rr[0]
    w(cw, f"B{r}", t, bold=True, color=NAVY)
    rr[0] += 1


def gap():
    rr[0] += 1


def ref(key):
    return lambda col, cl, op, pl: f"{col}{CW[key]}"


head("A. Property, plant and equipment")
cwrow("ppe_c_o", "Cost - opening", lambda c, cl, op, pl: WB(1500, op), "WTB 1500 opening")
cwrow("ppe_c_c", "Cost - closing", lambda c, cl, op, pl: WB(1500, cl), "WTB 1500 closing")
cwrow("capex", "Additions (cash capex; no disposals)", lambda c, cl, op, pl: f"{c}{CW['ppe_c_c']}-{c}{CW['ppe_c_o']}", "closing - opening", bold=True)
cwrow("ad_o", "Accumulated depreciation - opening", lambda c, cl, op, pl: f"-{WB(1510, op)}", "WTB 1510")
cwrow("dep", "Depreciation charge (COS + G&A)", lambda c, cl, op, pl: f"{WB(5020, pl)}+{WB(7030, pl)}", "WTB 5020 + 7030", bold=True)
cwrow("ad_c", "Accumulated depreciation - closing", lambda c, cl, op, pl: f"-{WB(1510, cl)}", "WTB 1510")
cwrow("ad_chk", "Check: opening + charge - closing", lambda c, cl, op, pl: f"{c}{CW['ad_o']}+{c}{CW['dep']}-{c}{CW['ad_c']}", "must be nil")
gap(); head("B. Right-of-use assets and lease liabilities (IFRS 16)")
cwrow("rou_o", "ROU cost - opening", lambda c, cl, op, pl: WB(1550, op), "WTB 1550")
cwrow("rou_c", "ROU cost - closing", lambda c, cl, op, pl: WB(1550, cl), "WTB 1550")
cwrow("rou_add", "New leases (non-cash ROU additions)", lambda c, cl, op, pl: f"{c}{CW['rou_c']}-{c}{CW['rou_o']}", "closing - opening", bold=True)
cwrow("rou_dep", "ROU depreciation", lambda c, cl, op, pl: WB(7040, pl), "WTB 7040", bold=True)
cwrow("rou_chk", "Check: ROU acc. dep. movement - charge", lambda c, cl, op, pl: f"-({WB(1560, cl)}-{WB(1560, op)})-{c}{CW['rou_dep']}", "must be nil")
cwrow("ll_o", "Lease liabilities - opening", lambda c, cl, op, pl: f"-({WB(2400, op)}+{WB(2410, op)})", "WTB 2400 + 2410")
cwrow("ll_add", "Add: new leases", ref("rou_add"), "equals ROU additions")
cwrow("ll_int", "Add: interest on lease liabilities", lambda c, cl, op, pl: WB(9010, pl), "WTB 9010")
cwrow("ll_c", "Lease liabilities - closing", lambda c, cl, op, pl: f"-({WB(2400, cl)}+{WB(2410, cl)})", "WTB 2400 + 2410")
cwrow("ll_pay", "Total lease payments (cash)", lambda c, cl, op, pl: f"{c}{CW['ll_o']}+{c}{CW['ll_add']}+{c}{CW['ll_int']}-{c}{CW['ll_c']}", "balancing figure", bold=True)
cwrow("ll_prin", "  of which principal", lambda c, cl, op, pl: f"{c}{CW['ll_pay']}-{c}{CW['ll_int']}", "payments - interest")
gap(); head("C. Bank borrowings")
cwrow("b_o", "Borrowings - opening", lambda c, cl, op, pl: f"-({WB(2300, op)}+{WB(2310, op)})", "WTB 2300 + 2310")
cwrow("b_fx", "FX loss on borrowings (non-cash)", lambda c, cl, op, pl: WB(9030, pl), "WTB 9030")
cwrow("b_c", "Borrowings - closing", lambda c, cl, op, pl: f"-({WB(2300, cl)}+{WB(2310, cl)})", "WTB 2300 + 2310")
cwrow("b_net", "Net proceeds / (repayment) of borrowings", lambda c, cl, op, pl: f"{c}{CW['b_c']}-{c}{CW['b_o']}-{c}{CW['b_fx']}", "balancing figure", bold=True)
cwrow("b_int", "Interest paid on borrowings (assumed = expense)", lambda c, cl, op, pl: WB(9000, pl), "WTB 9000", bold=True)
gap(); head("D. End-of-service benefits (IAS 19)")
cwrow("e_o", "Obligation - opening", lambda c, cl, op, pl: f"-{WB(2500, op)}", "WTB 2500")
cwrow("e_svc", "Current service cost (in G&A)", lambda c, cl, op, pl: WB(7010, pl), "WTB 7010")
cwrow("e_int", "Interest cost (Financing)", lambda c, cl, op, pl: WB(9020, pl), "WTB 9020")
cwrow("e_rem", "Remeasurement loss / (gain) in OCI", lambda c, cl, op, pl: WB(9810, pl), "WTB 9810")
cwrow("e_c", "Obligation - closing", lambda c, cl, op, pl: f"-{WB(2500, cl)}", "WTB 2500")
cwrow("e_paid", "Benefits paid (cash)", lambda c, cl, op, pl: f"{c}{CW['e_o']}+{c}{CW['e_svc']}+{c}{CW['e_int']}+{c}{CW['e_rem']}-{c}{CW['e_c']}", "balancing figure", bold=True)
gap(); head("E. Zakat and income tax")
cwrow("t_o", "Payable - opening", lambda c, cl, op, pl: f"-{WB(2200, op)}", "WTB 2200")
cwrow("t_chg", "Charge for the year", lambda c, cl, op, pl: f"{WB(9500, pl)}+{WB(9510, pl)}", "WTB 9500 + 9510")
cwrow("t_c", "Payable - closing", lambda c, cl, op, pl: f"-{WB(2200, cl)}", "WTB 2200")
cwrow("t_paid", "Zakat and income tax paid", lambda c, cl, op, pl: f"{c}{CW['t_o']}+{c}{CW['t_chg']}-{c}{CW['t_c']}", "balancing figure", bold=True)
gap(); head("F. Associates and other investing income")
cwrow("a_o", "Investment in associates - opening", lambda c, cl, op, pl: WB(1700, op), "WTB 1700")
cwrow("a_sh", "Share of profit", lambda c, cl, op, pl: f"-{WB(8000, pl)}", "WTB 8000")
cwrow("a_c", "Investment in associates - closing", lambda c, cl, op, pl: WB(1700, cl), "WTB 1700")
cwrow("a_div", "Dividends received from associates", lambda c, cl, op, pl: f"{c}{CW['a_o']}+{c}{CW['a_sh']}-{c}{CW['a_c']}", "balancing figure", bold=True)
cwrow("div", "Dividends received - equity investments", lambda c, cl, op, pl: f"-{WB(8010, pl)}", "WTB 8010 (assumed received)", bold=True)
cwrow("rent", "Rental income received - investment property", lambda c, cl, op, pl: f"-{WB(8020, pl)}", "WTB 8020 (assumed received)", bold=True)
cwrow("intr", "Interest received", lambda c, cl, op, pl: f"-{WB(8030, pl)}", "WTB 8030 (assumed received)", bold=True)
cwrow("fvoci_chk", "Check: FVOCI movement - OCI gain", lambda c, cl, op, pl: f"({WB(1750, cl)}-{WB(1750, op)})+{WB(9800, pl)}", "no purchases/sales; must be nil")
gap(); head("G. Working capital (decrease / (increase) in assets; increase / (decrease) in liabilities)")
cwrow("wc_tr", "Trade receivables (net of ECL)", lambda c, cl, op, pl: f"({WB(1200, op)}+{WB(1210, op)})-({WB(1200, cl)}+{WB(1210, cl)})", "WTB 1200 + 1210")
cwrow("wc_or", "Prepayments and other receivables", lambda c, cl, op, pl: f"{WB(1250, op)}-{WB(1250, cl)}", "WTB 1250")
cwrow("wc_inv", "Inventories", lambda c, cl, op, pl: f"({WB(1300, op)}+{WB(1310, op)})-({WB(1300, cl)}+{WB(1310, cl)})", "WTB 1300 + 1310")
cwrow("wc_tp", "Trade payables", lambda c, cl, op, pl: f"-{WB(2100, cl)}+{WB(2100, op)}", "WTB 2100")
cwrow("wc_op", "Accruals and other payables", lambda c, cl, op, pl: f"-{WB(2150, cl)}+{WB(2150, op)}", "WTB 2150")
gap(); head("H. Equity and cash")
cwrow("divp", "Dividends paid (declared = paid)", lambda c, cl, op, pl: WB(3500, pl), "WTB 3500")
cwrow("cash_o", "Cash and cash equivalents - opening", lambda c, cl, op, pl: f"{WB(1100, op)}+{WB(1110, op)}", "WTB 1100 + 1110")
cwrow("cash_c", "Cash and cash equivalents - closing", lambda c, cl, op, pl: f"{WB(1100, cl)}+{WB(1110, cl)}", "WTB 1100 + 1110")
cw.freeze_panes = "C5"

# ======================= SCF =============================================
sc = wb.create_sheet("SCF")
w(sc, "A1", '=Cover!$C$5', bold=True, size=14, color=NAVY)
w(sc, "A2", '="Statement of cash flows for the year ended "&Cover!$C$7&" "&Cover!$C$8', bold=True, size=11)
w(sc, "A3", '="Indirect method starting from operating profit (IAS 7 as amended by IFRS 18) - "&Cover!$C$6', italic=True, color=GREY, size=9)
sc.sheet_view.showGridLines = False
back_link(sc, "G1")
widths(sc, {"A": 3, "B": 56, "C": 7, "D": 14, "E": 14})
hdr(sc, 5, ["", "", "Note", None, None])
w(sc, "D5", "=Cover!$C$8", bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(sc, "E5", '=Cover!$C$9&" restated"', bold=True, color=WHITE, fill=FILL_HDR, h="center")
srow = [6]
SC = {}


def scl(key, label, fd, sign="", bold=False, fill=None, border=None, note=""):
    r = srow[0]; SC[key] = r
    w(sc, f"B{r}", label, bold=bold, ind=0 if bold else 1, fill=fill)
    w(sc, f"C{r}", note, h="center", size=9)
    for col, wc in (("D", "C"), ("E", "D")):
        f = fd(col, wc)
        w(sc, f"{col}{r}", f, fmt=NUM, bold=bold, fill=fill, border=border,
          color=GREEN if ("CF_Workings" in f or "SOPL" in f or "SFP" in f) else BLACK)
    srow[0] += 1


def sh(t, key):
    r = srow[0]
    w(sc, f"B{r}", t, bold=True, color=NAVY, fill=FILL_SEC[key])
    for col in "CDE":
        sc[f"{col}{r}"].fill = PatternFill("solid", fgColor=FILL_SEC[key])
    srow[0] += 1


def L_(k, neg=False):
    return lambda col, wc: f"={'-' if neg else ''}CF_Workings!{wc}{CW[k]}"


sh("CASH FLOWS FROM OPERATING ACTIVITIES", "Operating")
scl("op", "Operating profit", lambda col, wc: f"=SOPL!{col}15")
w(sc, f"B{srow[0]}", "Adjustments for non-cash items:", italic=True); srow[0] += 1
scl("a1", "Depreciation of property, plant and equipment", L_("dep"), note="5")
scl("a2", "Depreciation of right-of-use assets", L_("rou_dep"), note="7")
scl("a3", "End-of-service benefits - current service cost", L_("e_svc"))
w(sc, f"B{srow[0]}", "Working capital changes:", italic=True); srow[0] += 1
scl("w1", "Trade receivables (net of ECL allowance)", L_("wc_tr"))
scl("w2", "Prepayments and other receivables", L_("wc_or"))
scl("w3", "Inventories", L_("wc_inv"))
scl("w4", "Trade payables", L_("wc_tp"))
scl("w5", "Accruals and other payables", L_("wc_op"))
scl("cgo", "Cash generated from operations", lambda col, wc: f"=SUM({col}{SC['op']}:{col}{SC['w5']})", bold=True, border=TOP)
scl("eosbp", "End-of-service benefits paid", L_("e_paid", True))
scl("taxp", "Zakat and income tax paid", L_("t_paid", True), note="8")
scl("ncfo", "Net cash from operating activities", lambda col, wc: f"=SUM({col}{SC['cgo']}:{col}{SC['taxp']})", bold=True, fill=FILL_SUB, border=TOP)
srow[0] += 1
sh("CASH FLOWS FROM INVESTING ACTIVITIES", "Investing")
scl("i1", "Purchase of property, plant and equipment", L_("capex", True), note="5")
scl("i2", "Dividends received from associates and JVs", L_("a_div"))
scl("i3", "Dividends received from equity investments", L_("div"))
scl("i4", "Rental income received from investment property", L_("rent"))
scl("i5", "Interest received", L_("intr"))
scl("ncfi", "Net cash used in investing activities", lambda col, wc: f"=SUM({col}{SC['i1']}:{col}{SC['i5']})", bold=True, fill=FILL_SUB, border=TOP)
srow[0] += 1
sh("CASH FLOWS FROM FINANCING ACTIVITIES", "Financing")
scl("f1", "Net repayment of borrowings", L_("b_net"), note="7")
scl("f2", "Interest paid on borrowings", L_("b_int", True), note="7")
scl("f3", "Payment of lease liabilities - principal", L_("ll_prin", True), note="7")
scl("f4", "Interest paid on lease liabilities", L_("ll_int", True), note="7")
scl("f5", "Dividends paid", L_("divp", True))
scl("ncff", "Net cash used in financing activities", lambda col, wc: f"=SUM({col}{SC['f1']}:{col}{SC['f5']})", bold=True, fill=FILL_SUB, border=TOP)
srow[0] += 1
scl("net", "Net change in cash and cash equivalents", lambda col, wc: f"={col}{SC['ncfo']}+{col}{SC['ncfi']}+{col}{SC['ncff']}", bold=True)
scl("copen", "Cash and cash equivalents at 1 January", L_("cash_o"))
scl("cclose", "Cash and cash equivalents at 31 December", lambda col, wc: f"={col}{SC['net']}+{col}{SC['copen']}", bold=True, fill=FILL_KEY, border=TOPBOT)
scl("csfp", "Per statement of financial position", lambda col, wc: f"=SFP!{col}18")
scl("cchk", "Difference (must be nil)", lambda col, wc: f"={col}{SC['cclose']}-{col}{SC['csfp']}")
srow[0] += 1
scl("nc1", "Non-cash: right-of-use assets acquired under new leases", L_("rou_add"))
w(sc, f"B{srow[0]+1}", "IFRS 18 amendments to IAS 7: start point is operating profit; interest & dividends received -> investing; interest & dividends paid -> financing (entity without a specified main business activity). Rental receipts from investment property follow the Investing P&L category.",
  italic=True, color=GREY, size=8, wrap=True)
sc.merge_cells(f"B{srow[0]+1}:E{srow[0]+3}")
sc.freeze_panes = "A6"

# ======================= Notes ===========================================
nt = wb.create_sheet("Notes")
w(nt, "A1", '=Cover!$C$5', bold=True, size=14, color=NAVY)
w(nt, "A2", '="Notes to the financial statements for the year ended "&Cover!$C$7&" "&Cover!$C$8&" ("&Cover!$C$6&")"', bold=True, size=11)
nt.sheet_view.showGridLines = False
back_link(nt, "I1")
widths(nt, {"A": 3, "B": 50, "C": 13, "D": 13, "E": 13, "F": 13, "G": 13, "H": 13})
nr = [4]


def nh(t):
    r = nr[0]
    w(nt, f"B{r}", t, bold=True, color=WHITE, fill=FILL_HDR)
    for col in "CDEFGH":
        nt[f"{col}{r}"].fill = FILL_HDR
    nr[0] += 1


def ntext(t):
    r = nr[0]
    w(nt, f"B{r}", t, wrap=True, size=9)
    nt.merge_cells(f"B{r}:H{r}")
    nt.row_dimensions[r].height = 15 * max(1, len(t) // 120 + 1)
    nr[0] += 1


def ncols(labels):
    r = nr[0]
    for i, l in enumerate(labels):
        c = nt.cell(row=r, column=3 + i)
        c.value = l
        c.font = Font(name=F, bold=True)
        c.alignment = Alignment(horizontal="center", wrap_text=True)
        c.border = Border(bottom=thin)
    nr[0] += 1


def nline(label, fcs, bold=False, border=None, fmt=NUM, ind=1):
    r = nr[0]
    w(nt, f"B{r}", label, bold=bold, ind=0 if bold else ind)
    for i, f in enumerate(fcs):
        if f is None:
            continue
        col = chr(ord("C") + i)
        f2 = f.replace("@", str(r))
        w(nt, f"{col}{r}", f2, fmt=fmt, bold=bold, border=border,
          color=GREEN if any(s in f2 for s in ("WTB!", "CF_Workings!", "SOPL!", "SFP!", "FS_Lines!")) else BLACK)
    nr[0] += 1
    return r


CYH, PYH = "=Cover!$C$8", "=Cover!$C$9"
nh("1. General information and basis of preparation")
ntext("The financial statements are prepared in accordance with IFRS Accounting Standards. The entity applies IFRS 18 'Presentation and Disclosure in Financial Statements' for the first time for the year beginning 1 January 2027, retrospectively; comparative information for 2026 has been restated (see sheet IFRS18_Restate). IFRS 18 changes presentation only - recognition and measurement and the reported profit are unchanged.")
nr[0] += 1
nh("2. Material accounting policy - classification in the statement of profit or loss (IFRS 18)")
for t in ["Operating: all income and expenses not classified elsewhere, incl. ECL, other operating income and FX on trade balances (default category).",
          "Investing: share of profit of associates & JVs (equity method), income/expenses from assets generating returns individually and largely independently (investment property, equity investments) and income from cash & cash equivalents.",
          "Financing: interest on borrowings and lease liabilities, interest cost on the end-of-service obligation (interest on liabilities not from financing-only transactions), FX on borrowings.",
          "Income taxes: zakat and income tax within the scope of IAS 12 (zakat presented here by accounting-policy choice).",
          "Expenses are presented by function; specified expenses by nature are disclosed in Note 4."]:
    ntext("- " + t)
nr[0] += 1

nh("3. Revenue (IFRS 15 disaggregation)")
ncols([CYH, PYH])
r1 = nline("Sale of goods - recognised at a point in time", [f"=-{WB(4000,'K')}", f"=-{WB(4000,'G')}"])
r2 = nline("Services - recognised over time", [f"=-{WB(4010,'K')}", f"=-{WB(4010,'G')}"])
nline("Total revenue (agrees to SOPL)", [f"=SUM(C{r1}:C{r2})", f"=SUM(D{r1}:D{r2})"], bold=True, border=TOP)
nr[0] += 1

nh("4. Expenses by nature and function (IFRS 18 paras 78-83)")
ncols(["Cost of sales", "Selling & distribution", "G&A", "Impairment (ECL)", None, None])
w(nt, f"G{nr[0]-1}", '="Total "&Cover!$C$8', bold=True, h="center")
w(nt, f"H{nr[0]-1}", '="Total "&Cover!$C$9', bold=True, h="center")
nat = ["Raw materials and consumables used", "Employee benefits", "Depreciation", "Impairment losses (IFRS 9)", "Other expenses"]
fns = ["COS", "SDE", "GAE", "ECL"]
nfirst = nr[0]
for n in nat:
    fc = [f'=SUMIFS(WTB!$K${WTB0}:$K${WTB1},WTB!$L${WTB0}:$L${WTB1},$B@,WTB!$C${WTB0}:$C${WTB1},"{fn}")' for fn in fns]
    fc.append("=SUM(C@:F@)")
    fc.append(f"=SUMIFS(WTB!$G${WTB0}:$G${WTB1},WTB!$L${WTB0}:$L${WTB1},$B@)")
    nline(n, fc, ind=0)
nlast = nr[0] - 1
for i in range(nfirst, nlast + 1):
    nt[f"B{i}"].alignment = Alignment(indent=1)
nline("Total operating expenses by function", [f"=SUM({c}{nfirst}:{c}{nlast})" for c in "CDEFGH"], bold=True, border=TOP)
rr4 = nline("Per SOPL (check)", [f"=-SOPL!D8", f"=-SOPL!D10", f"=-SOPL!D11", f"=-SOPL!D12", "=SUM(C@:F@)", "=-SUM(SOPL!E8,SOPL!E10:E12)"])
nline("Difference (must be nil)", [f"={c}{rr4-1}-{c}{rr4}" for c in "CDEFGH"])
NOTE4_DIFF = nr[0] - 1
nr[0] += 1

nh("5. Property, plant and equipment")
ncols([CYH, PYH])
cwl = lambda k: [f"=CF_Workings!C{CW[k]}", f"=CF_Workings!D{CW[k]}"]
nline("Cost at 1 January", cwl("ppe_c_o"))
nline("Additions", cwl("capex"))
p1 = nline("Cost at 31 December", cwl("ppe_c_c"), bold=True, border=TOP)
nline("Accumulated depreciation at 1 January", [f"=-CF_Workings!C{CW['ad_o']}", f"=-CF_Workings!D{CW['ad_o']}"])
nline("Charge for the year", [f"=-CF_Workings!C{CW['dep']}", f"=-CF_Workings!D{CW['dep']}"])
p2 = nline("Accumulated depreciation at 31 December", [f"=-CF_Workings!C{CW['ad_c']}", f"=-CF_Workings!D{CW['ad_c']}"], bold=True, border=TOP)
nline("Net book value at 31 December", [f"=C{p1}+C{p2}", f"=D{p1}+D{p2}"], bold=True, border=TOPBOT)
nr[0] += 1

nh("6. Trade receivables and expected credit losses (IFRS 9)")
ncols([CYH, PYH])
g = nline("Trade receivables - gross", [f"={WB(1200,'K')}", f"={WB(1200,'G')}"])
al = nline("Less: allowance for ECL", [f"={WB(1210,'K')}", f"={WB(1210,'G')}"])
nline("Trade receivables - net", [f"=C{g}+C{al}", f"=D{g}+D{al}"], bold=True, border=TOP)
w(nt, f"B{nr[0]}", "Movement in ECL allowance:", italic=True); nr[0] += 1
e0 = nline("At 1 January", [f"=-{WB(1210,'G')}", f"=-{WB(1210,'F')}"])
e1 = nline("Charge for the year (SOPL)", [f"={WB(7100,'K')}", f"={WB(7100,'G')}"])
e2 = nline("Written off (balancing)", [f"=C{e1+2}-C{e0}-C{e1}", f"=D{e1+2}-D{e0}-D{e1}"])
nline("At 31 December", [f"=-{WB(1210,'K')}", f"=-{WB(1210,'G')}"], bold=True, border=TOP)
nr[0] += 1

nh("7. Liabilities arising from financing activities (IAS 7 para 44A)")
ncols(["Borrowings", "Lease liabilities", "Total", None])
for col, key, lab in (("C", None, None),):
    pass
yrs = [("C", CYH), ("D", PYH)]
for wc, yl in (("C", "CY"), ("D", "PY")):
    w(nt, f"B{nr[0]}", f'="Year "&Cover!$C${8 if wc=="C" else 9}', bold=True, italic=True); nr[0] += 1
    o = nline("At 1 January", [f"=CF_Workings!{wc}{CW['b_o']}", f"=CF_Workings!{wc}{CW['ll_o']}", "=C@+D@"])
    nline("Financing cash flows - principal", [f"=CF_Workings!{wc}{CW['b_net']}", f"=-CF_Workings!{wc}{CW['ll_prin']}", "=C@+D@"])
    nline("Financing cash flows - interest paid", [f"=-CF_Workings!{wc}{CW['b_int']}", f"=-CF_Workings!{wc}{CW['ll_int']}", "=C@+D@"])
    nline("Non-cash: interest expense", [f"=CF_Workings!{wc}{CW['b_int']}", f"=CF_Workings!{wc}{CW['ll_int']}", "=C@+D@"])
    nline("Non-cash: new leases", [None, f"=CF_Workings!{wc}{CW['ll_add']}", "=C@+D@"])
    nline("Non-cash: foreign exchange", [f"=CF_Workings!{wc}{CW['b_fx']}", None, "=C@+D@"])
    c_ = nline("At 31 December", [f"=SUM(C{o}:C@)".replace("@", str(nr[0] - 1)), f"=SUM(D{o}:D{nr[0]-1})", "=C@+D@"], bold=True, border=TOP)
    nt[f"C{c_}"].value = f"=SUM(C{o}:C{c_-1})"
    nline("Check vs SFP (must be nil)", [f"=C{c_}-CF_Workings!{wc}{CW['b_c']}", f"=D{c_}-CF_Workings!{wc}{CW['ll_c']}", "=C@+D@"])
nr[0] += 1

nh("8. Zakat and income tax")
ncols([CYH, PYH])
z1 = nline("Zakat charge", [f"={WB(9500,'K')}", f"={WB(9500,'G')}"])
z2 = nline("Income tax charge", [f"={WB(9510,'K')}", f"={WB(9510,'G')}"])
nline("Total charge (SOPL Income taxes category)", [f"=C{z1}+C{z2}", f"=D{z1}+D{z2}"], bold=True, border=TOP)
w(nt, f"B{nr[0]}", "Movement in payable:", italic=True); nr[0] += 1
for lab, k, s in (("At 1 January", "t_o", ""), ("Charge", "t_chg", ""), ("Paid", "t_paid", "-"), ("At 31 December", "t_c", "")):
    nline(lab, [f"={s}CF_Workings!C{CW[k]}", f"={s}CF_Workings!D{CW[k]}"], bold=lab.startswith("At 31"))
ETR_ROW = nr[0]
nline("Effective zakat & tax rate on profit before zakat and tax", [f"=IF(SOPL!D27=0,0,(C{z1}+C{z2})/SOPL!D27)", f"=IF(SOPL!E27=0,0,(D{z1}+D{z2})/SOPL!E27)"], fmt=PCT)
nr[0] += 1

nh("9. Management-defined performance measure (IFRS 18 paras 117-125): Adjusted EBITDA")
ntext("Adjusted EBITDA is used by management to assess operating cash-generating performance. It is not defined by IFRS and may not be comparable with similarly titled measures of other entities. Reconciliation to the most directly comparable IFRS 18 subtotal (operating profit), with tax and NCI effect of each reconciling item:")
ncols([CYH, PYH, '="Tax effect "&Cover!$C$8', '="Tax effect "&Cover!$C$9', "NCI effect"])
m0 = nline("Operating profit (IFRS 18 subtotal)", ["=SOPL!D15", "=SOPL!E15", None, None, None], bold=True)
m1 = nline("Add: depreciation of PPE", [f"=CF_Workings!C{CW['dep']}", f"=CF_Workings!D{CW['dep']}", f"=-C@*$C${ETR_ROW}", f"=-D@*$D${ETR_ROW}", "=0"])
m2 = nline("Add: depreciation of right-of-use assets", [f"=CF_Workings!C{CW['rou_dep']}", f"=CF_Workings!D{CW['rou_dep']}", f"=-C@*$C${ETR_ROW}", f"=-D@*$D${ETR_ROW}", "=0"])
nline("Adjusted EBITDA (MPM)", [f"=SUM(C{m0}:C{m2})", f"=SUM(D{m0}:D{m2})", f"=SUM(E{m1}:E{m2})", f"=SUM(F{m1}:F{m2})", f"=SUM(G{m1}:G{m2})"], bold=True, border=TOPBOT)
nline("Adjusted EBITDA margin", [f"=IF(SOPL!D7=0,0,C{nr[0]-1}/SOPL!D7)", f"=IF(SOPL!E7=0,0,D{nr[0]-1}/SOPL!E7)"], fmt=PCT)
ntext("Tax effect determined at the entity's effective zakat & tax rate (Note 8) - a reasonable pro-rata method permitted by IFRS 18 para B141. No non-controlling interests.")
nr[0] += 1

nh("10. Earnings per share (IAS 33)")
ncols([CYH, PYH])
nline("Profit attributable to ordinary shareholders", ["=SOPL!D31", "=SOPL!E31"])
nline("Weighted average number of ordinary shares ('000)", ["=Cover!$C$12", "=Cover!$C$12"])
nline("Basic and diluted EPS (SAR)", ["=SOPL!D42", "=SOPL!E42"], bold=True, fmt="0.00")

# ======================= IFRS18_Restate ==================================
rs = wb.create_sheet("IFRS18_Restate")
title(rs, "IFRS 18 transition - restatement of the 2026 statement of profit or loss",
      "Same FS lines, two presentations: IAS 1 captions (as previously reported) vs IFRS 18 categories. Profit is unchanged; subtotals and classification move.")
back_link(rs, "H1")
widths(rs, {"A": 3, "B": 46, "C": 14, "D": 3, "E": 46, "F": 14})
w(rs, "B4", '="A. "&Cover!$C$9&" as previously reported (IAS 1)"', bold=True, color=WHITE, fill=FILL_HDR)
w(rs, "C4", "Amount", bold=True, color=WHITE, fill=FILL_HDR, h="center")
w(rs, "E4", '="B. "&Cover!$C$9&" restated (IFRS 18)"', bold=True, color=WHITE, fill=FILL_HDR)
w(rs, "F4", "Amount", bold=True, color=WHITE, fill=FILL_HDR, h="center")
cap = ["Revenue", "Cost of sales", "=Gross profit", "Selling and distribution expenses", "General and administrative expenses",
       "Other income", "Other expenses", "=Operating profit (entity-defined under IAS 1)", "Finance income", "Finance costs",
       "Share of profit of associates and JVs", "=Profit before zakat and income tax", "Zakat and income tax", "=Profit for the year"]
r = 5; capr = {}
for c_ in cap:
    capr[c_] = r
    if c_.startswith("="):
        lab = c_[1:]
        w(rs, f"B{r}", lab, bold=True, fill=FILL_SUB)
        if lab == "Gross profit":
            f = f"=C{r-2}+C{r-1}"
        elif lab.startswith("Operating"):
            f = f"=C{capr['=Gross profit']}+SUM(C{capr['=Gross profit']+1}:C{r-1})"
        elif lab.startswith("Profit before"):
            f = f"=C{capr['=Operating profit (entity-defined under IAS 1)']}+SUM(C{capr['=Operating profit (entity-defined under IAS 1)']+1}:C{r-1})"
        else:
            f = f"=C{r-2}+C{r-1}"
        w(rs, f"C{r}", f, bold=True, fmt=NUM, fill=FILL_SUB, border=TOP)
    else:
        w(rs, f"B{r}", c_, ind=1)
        w(rs, f"C{r}", f'=SUMIFS(FS_Lines!$H${FSL0}:$H${FSL1},FS_Lines!$E${FSL0}:$E${FSL1},$B{r})', fmt=NUM, color=GREEN)
    r += 1
ifr = [("Revenue", "SOPL!E7"), ("Cost of sales", "SOPL!E8"), ("Gross profit", "SOPL!E9"), ("Selling & distribution", "SOPL!E10"),
       ("General & administrative", "SOPL!E11"), ("Impairment (ECL)", "SOPL!E12"), ("Other operating income", "SOPL!E13"),
       ("FX on trade balances", "SOPL!E14"), ("Operating profit", "SOPL!E15"), ("Investing category (4 lines)", "SUM(SOPL!E17:E20)"),
       ("Profit before financing and income taxes", "SOPL!E21"), ("Financing category (4 lines)", "SUM(SOPL!E23:E26)"),
       ("Profit before zakat and income tax", "SOPL!E27"), ("Income taxes category", "SOPL!E29+SOPL!E30"), ("Profit for the year", "SOPL!E31")]
for i, (lab, f) in enumerate(ifr):
    rr_ = 5 + i
    b = lab in ("Gross profit", "Operating profit", "Profit before financing and income taxes", "Profit before zakat and income tax", "Profit for the year")
    w(rs, f"E{rr_}", lab, bold=b, ind=0 if b else 1, fill=FILL_SUB if b else None)
    w(rs, f"F{rr_}", "=" + f, fmt=NUM, color=GREEN, bold=b, fill=FILL_SUB if b else None)
w(rs, "B22", "C. Bridge: operating profit IAS 1 -> IFRS 18", bold=True, color=WHITE, fill=FILL_HDR)
rs["C22"].fill = FILL_HDR
OPR = capr["=Operating profit (entity-defined under IAS 1)"]
w(rs, "B23", "Operating profit as previously reported (IAS 1)", ind=1)
w(rs, "C23", f"=C{OPR}", fmt=NUM)
w(rs, "B24", "Less: 'Other income' now in Investing (dividends, rental)", ind=1)
w(rs, "C24", f'=-SUMIFS(FS_Lines!$H${FSL0}:$H${FSL1},FS_Lines!$E${FSL0}:$E${FSL1},"Other income",FS_Lines!$D${FSL0}:$D${FSL1},"Investing")', fmt=NUM, color=GREEN)
w(rs, "B25", "Less: 'Other expenses' now in Financing", ind=1)
w(rs, "C25", f'=-SUMIFS(FS_Lines!$H${FSL0}:$H${FSL1},FS_Lines!$E${FSL0}:$E${FSL1},"Other expenses",FS_Lines!$D${FSL0}:$D${FSL1},"Financing")', fmt=NUM, color=GREEN)
w(rs, "B26", "Operating profit restated (IFRS 18)", bold=True, fill=FILL_SUB)
w(rs, "C26", "=SUM(C23:C25)", bold=True, fmt=NUM, fill=FILL_SUB, border=TOP)
w(rs, "B27", "Per restated SOPL", ind=1)
w(rs, "C27", "=SOPL!E15", fmt=NUM, color=GREEN)
w(rs, "B28", "Difference (must be nil)", ind=1)
w(rs, "C28", "=C26-C27", fmt=NUM)
w(rs, "B30", "Profit for the year - IAS 1 vs IFRS 18 (must be nil)", bold=True)
w(rs, "C30", f"=C{capr['=Profit for the year']}-F19", fmt=NUM)
w(rs, "B32", "Key IFRS 18 changes illustrated: (1) two new mandatory subtotals; (2) 'Finance income' on cash moves to Investing, finance costs split to Financing; (3) share of associates moves into Investing (no longer between finance costs and PBT); (4) MPM disclosure; (5) expenses-by-nature note when presenting by function; (6) IAS 7 start point = operating profit.",
  italic=True, color=GREY, size=8, wrap=True)
rs.merge_cells("B32:F35")

# ======================= Checks ==========================================
ck = wb.create_sheet("Checks")
title(ck, "Control checks - every line must read OK before the financial statements are issued")
back_link(ck, "H1")
widths(ck, {"A": 4, "B": 64, "C": 14, "D": 14, "E": 12})
w(ck, "B4", "OVERALL STATUS", bold=True, size=12)
hdr(ck, 6, ["#", "Check", "Difference", "Status", ""])
checks = [
    ("TB_2027 export balances (Dr = Cr)", "=TB_2027!C3-TB_2027!D3"),
    ("TB_2026 export balances (Dr = Cr)", "=TB_2026!C3-TB_2026!D3"),
    ("TB_2025 export balances (Dr = Cr)", "=TB_2025!C3-TB_2025!D3"),
    ("AJE_2027 balances (Dr = Cr)", "=AJE_2027!D3-AJE_2027!E3"),
    ("All TB & AJE accounts are mapped (count of NOT MAPPED)", '=COUNTIF(TB_2027!E6:E300,"NOT MAPPED")+COUNTIF(TB_2026!E6:E300,"NOT MAPPED")+COUNTIF(TB_2025!E6:E300,"NOT MAPPED")+COUNTIF(AJE_2027!C6:C200,"NOT MAPPED")'),
    ("All COA codes valid (count of INVALID CODE)", f'=COUNTIF(COA_Map!D{COA0}:D{COA0+NA+20},"INVALID CODE")'),
    ("Every TB balance captured in WTB (TB debits CY vs WTB debit balances, unadjusted)", f"=TB_2027!C3-SUMIF(WTB!H{WTB0}:H{WTB1},\">0\")"),
    ("Adjusted WTB nets to zero", "=WTB!K4"),
    ("SFP balances - 31 Dec CY", "=SFP!D43"),
    ("SFP balances - 31 Dec PY", "=SFP!E43"),
    ("SFP balances - opening 1 Jan PY", "=SFP!F43"),
    ("SCF closing cash = SFP cash - CY", f"=SCF!D{SC['cchk']}"),
    ("SCF closing cash = SFP cash - PY", f"=SCF!E{SC['cchk']}"),
    ("SOCE statutory reserve = TB (CY and PY)", "=ABS(SOCE!D23)+ABS(SOCE!D24)"),
    ("SOCE opening reserves CY = CY TB opening balances", "=ABS(SOCE!E25)+ABS(SOCE!F26)"),
    ("SOPL profit = sum of P&L accounts in WTB (CY)", f'=SOPL!D31+SUMIFS(WTB!K{WTB0}:K{WTB1},WTB!D{WTB0}:D{WTB1},"PL")'),
    ("SOPL profit = sum of P&L accounts in WTB (PY)", f'=SOPL!E31+SUMIFS(WTB!G{WTB0}:G{WTB1},WTB!D{WTB0}:D{WTB1},"PL")'),
    ("Statutory reserve transfer = rate x profit (CY)", f"={FS('TRSR','G')}*-1-ROUND(Cover!C11*SOPL!D31,0)"),
    ("PPE accumulated depreciation roll-forward (CY + PY)", f"=ABS(CF_Workings!C{CW['ad_chk']})+ABS(CF_Workings!D{CW['ad_chk']})"),
    ("ROU accumulated depreciation roll-forward (CY + PY)", f"=ABS(CF_Workings!C{CW['rou_chk']})+ABS(CF_Workings!D{CW['rou_chk']})"),
    ("FVOCI investment movement = OCI gain (CY + PY)", f"=ABS(CF_Workings!C{CW['fvoci_chk']})+ABS(CF_Workings!D{CW['fvoci_chk']})"),
    ("Note 4 expenses by nature = SOPL functional lines", f"=SUMPRODUCT(ABS(Notes!C{NOTE4_DIFF}:H{NOTE4_DIFF}))"),
    ("Monthly ledger (12 months) = annual unadjusted TB", "=TB_Monthly_2027!R3"),
    ("IFRS 18 restatement: operating profit bridge", "=IFRS18_Restate!C28"),
    ("IFRS 18 restatement: profit unchanged", "=IFRS18_Restate!C30"),
]
for i, (lab, f) in enumerate(checks):
    r = 7 + i
    w(ck, f"A{r}", i + 1, h="center")
    w(ck, f"B{r}", lab)
    w(ck, f"C{r}", f, fmt=NUM, color=GREEN)
    w(ck, f"D{r}", f'=IF(ABS(C{r})<Cover!$C$13,"OK","ERROR")', bold=True, h="center")
CK1 = 7 + len(checks) - 1
w(ck, "D4", f'=IF(COUNTIF(D7:D{CK1},"OK")={len(checks)},"ALL CHECKS OK","ERRORS - REVIEW")', bold=True, h="center", size=11)
w(ck, "B5", f'=COUNTIF(D7:D{CK1},"OK")&" of {len(checks)} checks passed"', italic=True, color=GREY)
green = PatternFill("solid", fgColor="C6EFCE"); red = PatternFill("solid", fgColor="FFC7CE")
for ws_, rng in ((ck, f"D7:D{CK1}"), (ck, "D4"), (cv, "C15")):
    ws_.conditional_formatting.add(rng, FormulaRule(formula=[f'ISNUMBER(SEARCH("OK",{rng.split(":")[0]}))'], fill=green))
    ws_.conditional_formatting.add(rng, FormulaRule(formula=[f'NOT(ISNUMBER(SEARCH("OK",{rng.split(":")[0]})))'], fill=red))

# tab colours
for nm, col in [("Cover", NAVY), ("TB_2027", "0000FF"), ("TB_2026", "0000FF"), ("TB_2025", "0000FF"), ("COA_Map", "0000FF"),
                ("AJE_2027", "0000FF"), ("TB_Monthly_2027", "0000FF"), ("WTB", "808080"), ("FS_Lines", "808080"),
                ("CF_Workings", "808080"), ("SOPL", "00B050"), ("SFP", "00B050"), ("SOCE", "00B050"), ("SCF", "00B050"),
                ("Notes", "00B050"), ("IFRS18_Restate", "FFC000"), ("Mgmt_Report", "FFC000"), ("Checks", "C00000")]:
    wb[nm].sheet_properties.tabColor = col

order = ["Cover", "TB_2027", "TB_2026", "TB_2025", "COA_Map", "AJE_2027", "WTB", "FS_Lines", "SOPL", "SFP", "SOCE", "SCF",
         "CF_Workings", "Notes", "IFRS18_Restate", "TB_Monthly_2027", "Mgmt_Report", "Checks"]
wb._sheets = [wb[n] for n in order]
for ws in wb.worksheets:
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
wb.save(OUT)
print("saved", OUT)
