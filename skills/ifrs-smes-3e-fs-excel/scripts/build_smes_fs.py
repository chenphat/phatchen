#!/usr/bin/env python3
"""Build an IFRS for SMEs (Third Edition, 2025) financial-statements workbook
from a mapped trial balance, with live Excel formulas and links throughout.

Usage
  python build_smes_fs.py --out FS.xlsx                       # built-in example
  python build_smes_fs.py --tb my_tb.csv --aje my_aje.csv --out FS.xlsx \
      --entity "ABC Co., Ltd" --currency "USD" --cy 2027 --framework "CIFRS for SMEs"

TB CSV columns (header required):
  acc, name, line, nature, sub, open, py, cy_unadjusted
  - balances signed Dr(+) / Cr(-)
  - open = closing balance of the year before PY (balance-sheet accounts only)
  - line = FS line code (see LINES below); nature = expense nature (expense accounts);
    sub  = sub-classification label used in the Section 4.11 note
AJE CSV columns: je, acc, debit, credit, description   (current-year adjustments)

The workbook flows:
  Cover -> TB_CY/TB_PY/TB_OPEN (paste) -> COA_Map -> AJE -> WTB -> FS_Lines ->
  SFP, SCI, SOCE, SIRE, SCF (+ CF_Workings) -> Notes -> Four_Statements -> Checks
Recalculate afterwards (Excel, or LibreOffice headless) - openpyxl stores formulas only.
"""
import argparse
import csv
import os
import sys

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.formatting.rule import FormulaRule, CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")

# ------------------------------------------------------------------ line master
# code, caption, statement, class, sign  (sign: +1 debit-natured asset lines, -1 others;
# P&L/OCI presented income +, expense -)
LINES = [
    ("PPE", "Property, plant and equipment", "SFP", "Non-current assets", 1),
    ("INVPROP", "Investment property", "SFP", "Non-current assets", 1),
    ("INTANG", "Intangible assets", "SFP", "Non-current assets", 1),
    ("DTA", "Deferred tax assets", "SFP", "Non-current assets", 1),
    ("INV", "Inventories", "SFP", "Current assets", 1),
    ("TR", "Trade and other receivables", "SFP", "Current assets", 1),
    ("CASH", "Cash and cash equivalents", "SFP", "Current assets", 1),
    ("SC", "Share capital", "EQ", "Equity", -1),
    ("REVAL", "Revaluation surplus (opening per TB)", "EQ", "Equity", -1),
    ("RE_OPEN", "Retained earnings (opening per TB)", "EQ", "Equity", -1),
    ("DIVD", "Dividends declared", "EQ", "Equity", -1),
    ("BORR_NC", "Borrowings", "SFP", "Non-current liabilities", -1),
    ("EMPBEN", "Employee benefit obligations", "SFP", "Non-current liabilities", -1),
    ("DTL", "Deferred tax liabilities", "SFP", "Non-current liabilities", -1),
    ("TP", "Trade and other payables", "SFP", "Current liabilities", -1),
    ("CLIAB", "Contract liabilities", "SFP", "Current liabilities", -1),
    ("BORR_C", "Borrowings - current portion", "SFP", "Current liabilities", -1),
    ("TAXPAY", "Current tax liabilities", "SFP", "Current liabilities", -1),
    ("PROV", "Provisions", "SFP", "Current liabilities", -1),
    ("REV", "Revenue", "PL", "Revenue", -1),
    ("COS", "Cost of sales", "PL", "Expenses by function", -1),
    ("DIST", "Distribution costs", "PL", "Expenses by function", -1),
    ("ADMIN", "Administrative expenses", "PL", "Expenses by function", -1),
    ("OOI", "Other income", "PL", "Other income", -1),
    ("FVIP", "Fair value gain on investment property", "PL", "Other income", -1),
    ("FININC", "Finance income", "PL", "Finance", -1),
    ("FINCOST", "Finance costs", "PL", "Finance", -1),
    ("TAX_CUR", "Current tax", "PL", "Income tax", -1),
    ("TAX_DEF", "Deferred tax", "PL", "Income tax", -1),
    ("OCI_REVAL", "Gain on revaluation of property, plant and equipment", "OCI", "OCI - not reclassified", -1),
    ("OCI_REVAL_TAX", "Income tax relating to items not reclassified", "OCI", "OCI - not reclassified", -1),
]
NATURES = ["Raw materials and consumables used", "Employee benefits", "Depreciation", "Amortisation",
           "Impairment of receivables", "Other expenses"]
FUNCTIONS = [("COS", "Cost of sales"), ("DIST", "Distribution costs"), ("ADMIN", "Administrative expenses")]

# ------------------------------------------------------------------ styling
F = "Arial"
NUM = '#,##0;(#,##0);"-"'
PCT = '0.0%;(0.0%);"-"'
BLUE, GREEN, BLACK, GREY, WHITE, NAVY, MAROON = "0000FF", "008000", "000000", "808080", "FFFFFF", "1F3864", "8B1E3F"
FILL_HDR = PatternFill("solid", fgColor=NAVY)
FILL_HDR2 = PatternFill("solid", fgColor=MAROON)
FILL_SUB = PatternFill("solid", fgColor="DDEBF7")
FILL_KEY = PatternFill("solid", fgColor="E2EFDA")
FILL_IN = PatternFill("solid", fgColor="FFFF00")
FILL_PINK = PatternFill("solid", fgColor="FBE9EE")
thin = Side(style="thin", color="808080")
TOP = Border(top=thin)
TOPBOT = Border(top=thin, bottom=Side(style="double", color="000000"))
BOX = Border(top=thin, bottom=thin, left=thin, right=thin)


def w(ws, ref, v, bold=False, color=BLACK, size=10, fill=None, fmt=None, h=None, italic=False,
      wrap=False, border=None, ind=0):
    c = ws[ref]
    c.value = v
    if isinstance(v, str) and v.startswith("=") and color == BLACK and "!" in v:
        color = GREEN  # cross-sheet link convention
    c.font = Font(name=F, bold=bold, color=color, size=size, italic=italic)
    if fill:
        c.fill = fill
    if fmt:
        c.number_format = fmt
    if h or wrap or ind:
        c.alignment = Alignment(horizontal=h, wrap_text=wrap, indent=ind, vertical="center")
    if border:
        c.border = border
    return c


def hdr(ws, row, labels, col0=1, fill=FILL_HDR):
    for i, lab in enumerate(labels):
        c = ws.cell(row=row, column=col0 + i, value=lab)
        c.font = Font(name=F, bold=True, color=WHITE)
        c.fill = fill
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def widths(ws, d):
    for k, v in d.items():
        ws.column_dimensions[k].width = v


def back(ws, ref):
    c = ws[ref]
    c.value = "<< Cover"
    c.hyperlink = "#'Cover'!A1"
    c.font = Font(name=F, color="0563C1", underline="single", size=9)


def heading(ws, line2, line3=None):
    w(ws, "A1", "=Cover!$C$5", bold=True, size=14, color=NAVY)
    w(ws, "A2", line2, bold=True, size=11, color=BLACK)
    if line3:
        w(ws, "A3", line3, italic=True, size=9, color=GREY)
    ws.sheet_view.showGridLines = False


# ------------------------------------------------------------------ data
def num(x):
    x = (x or "").strip()
    return float(x) if x else 0.0


def load(tb_path, aje_path):
    tb = []
    with open(tb_path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            tb.append(dict(acc=int(r["acc"]), name=r["name"].strip(), line=r["line"].strip(),
                           nature=(r.get("nature") or "").strip(), sub=(r.get("sub") or "").strip(),
                           open=num(r.get("open")), py=num(r.get("py")), cy=num(r.get("cy_unadjusted"))))
    aje = []
    if aje_path and os.path.exists(aje_path):
        with open(aje_path, newline="", encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                aje.append(dict(je=r["je"], acc=int(r["acc"]), dr=num(r.get("debit")), cr=num(r.get("credit")),
                                d=(r.get("description") or "").strip()))
    codes = {l[0] for l in LINES}
    bad = [t for t in tb if t["line"] not in codes]
    badn = [t for t in tb if t["nature"] and t["nature"] not in NATURES]
    if bad or badn:
        for t in bad:
            print(f"ERROR unknown line code {t['line']!r} on account {t['acc']}", file=sys.stderr)
        for t in badn:
            print(f"ERROR unknown nature {t['nature']!r} on account {t['acc']}", file=sys.stderr)
        sys.exit(2)
    return tb, aje


def verify(tb, aje):
    """Pure-python recomputation so the agent can compare with recalculated Excel values."""
    adj = {}
    for a in aje:
        adj[a["acc"]] = adj.get(a["acc"], 0) + a["dr"] - a["cr"]
    sign = {l[0]: l[4] for l in LINES}
    out = {}
    for per in ("open", "py", "cy"):
        bal = {t["acc"]: t[per] + (adj.get(t["acc"], 0) if per == "cy" else 0) for t in tb}
        out[per + "_tb_net"] = round(sum(bal.values()), 2)
        if per != "open":
            pl = [t for t in tb if dict((l[0], l[2]) for l in LINES)[t["line"]] == "PL"]
            out[per + "_profit"] = round(-sum(bal[t["acc"]] for t in pl), 2)
        assets = sum(bal[t["acc"]] for t in tb if dict((l[0], l[2]) for l in LINES)[t["line"]] == "SFP"
                     and sign[t["line"]] == 1)
        out[per + "_total_assets"] = round(assets, 2)
    out["aje_dr_minus_cr"] = round(sum(a["dr"] - a["cr"] for a in aje), 2)
    return out


# ------------------------------------------------------------------ build
def build(tb, aje, a):
    wb = Workbook()
    NA = len(tb)
    COA0, WTB0 = 6, 7
    COA1 = COA0 + NA + 30   # spare rows for new accounts
    WTB1 = WTB0 + NA - 1
    FSL0 = 5
    FSL1 = FSL0 + len(LINES) - 1

    def FS(code, per):  # per G=CY H=PY I=Opening
        return f'SUMIFS(FS_Lines!${per}${FSL0}:${per}${FSL1},FS_Lines!$A${FSL0}:$A${FSL1},"{code}")'

    def NAT(nature, col):  # col K=CY adjusted, G=PY
        return f'SUMIFS(WTB!${col}${WTB0}:${col}${WTB1},WTB!$M${WTB0}:$M${WTB1},"{nature}")'

    # ======================================================== Cover
    cv = wb.active
    cv.title = "Cover"
    cv.sheet_view.showGridLines = False
    widths(cv, {"A": 3, "B": 44, "C": 40, "D": 3, "E": 22, "F": 3, "G": 22, "H": 3, "I": 22, "J": 3, "K": 22})
    w(cv, "B1", "IFRS for SMEs (Third Edition) - Trial balance to financial statements", bold=True, size=15, color=NAVY)
    w(cv, "B2", "One linked workbook: paste TB -> map -> adjust -> working TB -> FS lines -> 5 components of a complete set (Section 3.17) -> checks.",
      italic=True, color=GREY, size=9)
    w(cv, "B4", "MODEL INPUTS (edit yellow cells only)", bold=True, color=NAVY)
    inputs = [
        (5, "Entity name", a.entity, None),
        (6, "Presentation currency", a.currency, None),
        (7, "Reporting date (day and month)", "31 December", None),
        (8, "Current year (CY)", str(a.cy), None),
        (9, "Prior year (PY - comparative, Section 3.14)", str(a.cy - 1), None),
        (10, "Date of opening SFP", '="1 January "&C9', None),
        (11, "Financial reporting framework", a.framework, None),
        (12, "Analysis of expenses (Section 5.11)", "Function", ["Function", "Nature"]),
        (13, "Comprehensive income presented in (Section 5.2)", "Single statement", ["Single statement", "Two statements"]),
        (14, "Interest paid classified as (Section 7.14)", "Operating", ["Operating", "Financing"]),
        (15, "Interest received classified as (Section 7.14)", "Operating", ["Operating", "Investing"]),
        (16, "Dividends paid classified as (Section 7.16)", "Financing", ["Operating", "Financing"]),
        (17, "Statutory income tax rate", a.tax_rate, None),
        (18, "Ordinary shares in issue (number)", a.shares, None),
        (19, "Rounding tolerance for checks", 0.5, None),
    ]
    for r, k, v, lst in inputs:
        w(cv, f"B{r}", k)
        formula = isinstance(v, str) and v.startswith("=")
        c = w(cv, f"C{r}", v, color=BLACK if formula else BLUE, fill=None if formula else FILL_IN)
        if lst:
            dv = DataValidation(type="list", formula1='"' + ",".join(lst) + '"', allow_blank=False)
            cv.add_data_validation(dv)
            dv.add(f"C{r}")
    cv["C17"].number_format = "0.0%"
    cv["C18"].number_format = "#,##0"
    w(cv, "B21", "OVERALL MODEL STATUS", bold=True, color=NAVY)
    w(cv, "C21", "=Checks!C4", bold=True, h="center")
    w(cv, "B22", "Profit for the year (CY)")
    w(cv, "C22", "=SCI!D22", fmt=NUM)
    w(cv, "B23", "Total assets (CY)")
    w(cv, "C23", "=SFP!D18", fmt=NUM)
    w(cv, "B24", "Statement of income and retained earnings allowed? (Section 3.18)")
    w(cv, "C24", "=SIRE!B4")

    w(cv, "B26", "PROCESS FLOW (click a box)", bold=True, color=NAVY)
    rows = [
        [("1 Paste TB", "TB_CY"), ("2 Map accounts", "COA_Map"), ("3 Adjust (AJE)", "AJE"), ("4 Working TB", "WTB"), ("5 FS lines", "FS_Lines")],
        [("6 Position (SFP)", "SFP"), ("7 Profit/OCI (SCI)", "SCI"), ("8 Equity (SOCE)", "SOCE"), ("9 Cash flows (SCF)", "SCF"), ("10 Notes", "Notes")],
        [("11 Four statements", "Four_Statements"), ("12 SIRE option", "SIRE"), ("13 CF workings", "CF_Workings"), ("14 Checks", "Checks"), ("15 Governance", "Governance")],
    ]
    for i, row in enumerate(rows):
        rr = 27 + i * 2
        for j, (lab, sh) in enumerate(row):
            col = "CEGIK"[j]
            c = w(cv, f"{col}{rr}", lab, bold=True, color=WHITE, fill=FILL_HDR if (i + j) % 2 == 0 else FILL_HDR2, h="center")
            c.hyperlink = f"#'{sh}'!A1"
            if j < 4:
                w(cv, f"{'DFHJ'[j]}{rr}", "->", bold=True, h="center", color=NAVY)
    w(cv, "B27", "Input and mapping", italic=True, color=GREY)
    w(cv, "B29", "The complete set (Section 3.17)", italic=True, color=GREY)
    w(cv, "B31", "Teaching, control and sign-off", italic=True, color=GREY)
    w(cv, "B34", "COLOUR LEGEND", bold=True, color=NAVY)
    for i, (k, d, col, fl) in enumerate([
        ("Blue text / yellow fill", "Input: TB exports, mapping, AJEs, policy choices", BLUE, FILL_IN),
        ("Black text", "Formula on the same sheet", BLACK, None),
        ("Green text", "Link to another sheet", GREEN, None),
        ("Grey code in column A", "Line code that drives SUMIFS - do not delete", GREY, None)]):
        w(cv, f"B{35+i}", k, color=col, fill=fl)
        w(cv, f"C{35+i}", d)
    w(cv, "B40", "YEAR-END ROUTINE", bold=True, color=NAVY)
    for i, s in enumerate([
        "1. Update C8 (CY). Move TB_CY -> TB_PY and TB_PY -> TB_OPEN (paste values); paste the new ledger TB into TB_CY.",
        "2. Any 'NOT MAPPED' in a TB sheet? Add the account to COA_Map (line code drop-down, nature for expenses, sub-classification).",
        "3. Clear AJE and post this year's adjusting entries (Dr = Cr per JE).",
        "4. Choose presentation policies in C12:C16 - statements re-format themselves.",
        "5. Checks must read ALL CHECKS OK; then complete the text notes marked [complete].",
        "6. Governance: preparer and reviewer tick the 3E checklist and clear the judgements register; approver signs. Statements show DRAFT until then.",
    ]):
        w(cv, f"B{41+i}", s)

    # ======================================================== COA_Map
    cm = wb.create_sheet("COA_Map")
    cm.sheet_view.showGridLines = False
    w(cm, "A1", "Chart of accounts mapping", bold=True, size=14, color=NAVY)
    w(cm, "A2", "One row per ledger account. Line code (drop-down) drives every statement; nature drives the by-nature analysis; sub-classification drives the Section 4.11 note.",
      italic=True, color=GREY, size=9)
    back(cm, "I1")
    widths(cm, {"A": 9, "B": 44, "C": 14, "D": 40, "E": 9, "F": 22, "G": 32, "H": 40})
    hdr(cm, 5, ["Acc No", "Account name", "Line code", "FS line (lookup)", "Stmt", "Class", "Nature of expense", "Sub-classification (note)"])
    for i, t in enumerate(tb):
        r = COA0 + i
        w(cm, f"A{r}", t["acc"], color=BLUE)
        w(cm, f"B{r}", t["name"], color=BLUE)
        w(cm, f"C{r}", t["line"], color=BLUE, h="center")
        w(cm, f"G{r}", t["nature"] or None, color=BLUE)
        w(cm, f"H{r}", t["sub"] or None, color=BLUE)
    for r in range(COA0, COA1 + 1):
        w(cm, f"D{r}", f'=IF(C{r}="","",IFERROR(INDEX(FS_Lines!$B${FSL0}:$B${FSL1},MATCH(C{r},FS_Lines!$A${FSL0}:$A${FSL1},0)),"INVALID CODE"))')
        w(cm, f"E{r}", f'=IF(C{r}="","",IFERROR(INDEX(FS_Lines!$C${FSL0}:$C${FSL1},MATCH(C{r},FS_Lines!$A${FSL0}:$A${FSL1},0)),""))', h="center")
        w(cm, f"F{r}", f'=IF(C{r}="","",IFERROR(INDEX(FS_Lines!$D${FSL0}:$D${FSL1},MATCH(C{r},FS_Lines!$A${FSL0}:$A${FSL1},0)),""))')
    dv = DataValidation(type="list", formula1=f"=FS_Lines!$A${FSL0}:$A${FSL1}")
    cm.add_data_validation(dv)
    dv.add(f"C{COA0}:C{COA1}")
    dvn = DataValidation(type="list", formula1='"' + ",".join(NATURES) + '"', allow_blank=True)
    cm.add_data_validation(dvn)
    dvn.add(f"G{COA0}:G{COA1}")
    w(cm, "B4", "Expense accounts need a nature; others leave it blank.", italic=True, size=8, color=GREY)
    cm.freeze_panes = "A6"

    # ======================================================== FS_Lines
    fl = wb.create_sheet("FS_Lines")
    fl.sheet_view.showGridLines = False
    w(fl, "A1", "FS line summary (aggregates the adjusted working TB)", bold=True, size=14, color=NAVY)
    w(fl, "A2", "Value = Sign x SUMIFS(WTB balance, WTB line code, code). Sign +1 for asset lines; -1 for liabilities, equity, income and expenses (income +, expense -).",
      italic=True, color=GREY, size=9)
    back(fl, "K1")
    widths(fl, {"A": 15, "B": 46, "C": 8, "D": 24, "E": 6, "F": 3, "G": 14, "H": 14, "I": 14, "J": 9})
    hdr(fl, 4, ["Code", "Caption", "Stmt", "Class", "Sign", "", "", "", "", "# accts"])
    w(fl, "G4", '="CY "&Cover!$C$8', bold=True, color=WHITE, fill=FILL_HDR, h="center")
    w(fl, "H4", '="PY "&Cover!$C$9', bold=True, color=WHITE, fill=FILL_HDR, h="center")
    w(fl, "I4", '="Open "&Cover!$C$10', bold=True, color=WHITE, fill=FILL_HDR, h="center")
    WR = f"WTB!$C${WTB0}:$C${WTB1}"
    for i, l in enumerate(LINES):
        r = FSL0 + i
        for j, v in enumerate(l):
            w(fl, f"{'ABCDE'[j]}{r}", v, color=BLUE, h="center" if j in (2, 4) else None)
        w(fl, f"G{r}", f"=$E{r}*SUMIFS(WTB!$K${WTB0}:$K${WTB1},{WR},$A{r})", fmt=NUM)
        w(fl, f"H{r}", f"=$E{r}*SUMIFS(WTB!$G${WTB0}:$G${WTB1},{WR},$A{r})", fmt=NUM)
        w(fl, f"I{r}", f"=$E{r}*SUMIFS(WTB!$F${WTB0}:$F${WTB1},{WR},$A{r})", fmt=NUM)
        w(fl, f"J{r}", f"=COUNTIF(COA_Map!$C${COA0}:$C${COA1},$A{r})", h="center")
    fl.freeze_panes = "C5"

    # ======================================================== TB sheets
    def tb_sheet(name, ttl, key, only_sfp=False):
        ws = wb.create_sheet(name)
        ws.sheet_view.showGridLines = False
        w(ws, "A1", ttl, bold=True, size=13, color=NAVY)
        w(ws, "A2", "PASTE AREA from the ledger: Acc No | Account name | Debit | Credit. Column E flags accounts missing from COA_Map.",
          italic=True, color=GREY, size=9)
        back(ws, "G1")
        widths(ws, {"A": 10, "B": 46, "C": 15, "D": 15, "E": 14})
        hdr(ws, 5, ["Acc No", "Account name", "Debit", "Credit", "Mapped?"])
        r = 6
        for t in tb:
            if only_sfp and dict((l[0], l[2]) for l in LINES)[t["line"]] in ("PL", "OCI"):
                continue
            v = t[key]
            if abs(v) < 1e-9:
                continue
            w(ws, f"A{r}", t["acc"], color=BLUE)
            w(ws, f"B{r}", t["name"], color=BLUE)
            w(ws, f"C{r}", v if v > 0 else None, color=BLUE, fmt=NUM)
            w(ws, f"D{r}", -v if v < 0 else None, color=BLUE, fmt=NUM)
            r += 1
        for rr in range(6, 400):
            w(ws, f"E{rr}", f'=IF(A{rr}="","",IF(COUNTIF(COA_Map!$A${COA0}:$A${COA1},A{rr})=0,"NOT MAPPED","OK"))', h="center")
        w(ws, "B3", "Totals", bold=True)
        w(ws, "C3", "=SUM(C6:C399)", bold=True, fmt=NUM, border=TOP)
        w(ws, "D3", "=SUM(D6:D399)", bold=True, fmt=NUM, border=TOP)
        w(ws, "E3", '=IF(ABS(C3-D3)<Cover!$C$19,"Balanced","OUT OF BALANCE")', bold=True, h="center")
        ws.conditional_formatting.add("E3:E399", CellIsRule(operator="equal", formula=['"NOT MAPPED"'], fill=PatternFill("solid", fgColor="FFC7CE")))
        ws.freeze_panes = "A6"

    tb_sheet("TB_CY", f"Trial balance - CY (unadjusted, pre-closing)", "cy")
    tb_sheet("TB_PY", f"Trial balance - PY (final, pre-closing)", "py")
    tb_sheet("TB_OPEN", f"Trial balance - closing balances of the year before PY (opening SFP)", "open", only_sfp=True)

    def tbsum(sheet, ref):
        return (f"SUMIFS({sheet}!$C$6:$C$399,{sheet}!$A$6:$A$399,{ref})"
                f"-SUMIFS({sheet}!$D$6:$D$399,{sheet}!$A$6:$A$399,{ref})")

    # ======================================================== AJE
    aj = wb.create_sheet("AJE")
    aj.sheet_view.showGridLines = False
    w(aj, "A1", "Current-year adjusting journal entries", bold=True, size=13, color=NAVY)
    w(aj, "A2", "Post year-end adjustments here (Dr = Cr per JE). WTB picks them up with SUMIFS by account.", italic=True, color=GREY, size=9)
    back(aj, "H1")
    widths(aj, {"A": 9, "B": 9, "C": 42, "D": 13, "E": 13, "F": 60, "G": 12})
    hdr(aj, 5, ["JE No", "Acc No", "Account (lookup)", "Debit", "Credit", "Description / support", "Line code"])
    for i, j in enumerate(aje):
        r = 6 + i
        w(aj, f"A{r}", j["je"], color=BLUE)
        w(aj, f"B{r}", j["acc"], color=BLUE)
        w(aj, f"D{r}", j["dr"] or None, color=BLUE, fmt=NUM)
        w(aj, f"E{r}", j["cr"] or None, color=BLUE, fmt=NUM)
        w(aj, f"F{r}", j["d"], color=BLUE)
    for r in range(6, 200):
        w(aj, f"C{r}", f'=IF(B{r}="","",IFERROR(INDEX(COA_Map!$B${COA0}:$B${COA1},MATCH(B{r},COA_Map!$A${COA0}:$A${COA1},0)),"NOT MAPPED"))')
        w(aj, f"G{r}", f'=IF(B{r}="","",IFERROR(INDEX(COA_Map!$C${COA0}:$C${COA1},MATCH(B{r},COA_Map!$A${COA0}:$A${COA1},0)),""))', h="center")
    w(aj, "C3", "Totals", bold=True)
    w(aj, "D3", "=SUM(D6:D199)", bold=True, fmt=NUM, border=TOP)
    w(aj, "E3", "=SUM(E6:E199)", bold=True, fmt=NUM, border=TOP)
    w(aj, "F3", '=IF(ABS(D3-E3)<Cover!$C$19,"Balanced","OUT OF BALANCE")', bold=True)
    aj.freeze_panes = "A6"

    # ======================================================== WTB
    wt = wb.create_sheet("WTB")
    wt.sheet_view.showGridLines = False
    w(wt, "A1", "Working trial balance (account level)", bold=True, size=13, color=NAVY)
    w(wt, "A2", "Dr(+)/Cr(-). Each column = SUMIFS(TB debit) - SUMIFS(TB credit) for the account; Adjusted = Unadjusted + AJE Dr - AJE Cr.",
      italic=True, color=GREY, size=9)
    back(wt, "O1")
    widths(wt, {"A": 9, "B": 40, "C": 13, "D": 7, "E": 20, "F": 13, "G": 13, "H": 13, "I": 11, "J": 11, "K": 13, "L": 3, "M": 30, "N": 34})
    hdr(wt, 6, ["Acc No", "Account", "Line code", "Stmt", "Class", "", "", "", "AJE Dr", "AJE Cr", "", "", "Nature", "Sub-classification"])
    w(wt, "F6", '="Open "&Cover!$C$10', bold=True, color=WHITE, fill=FILL_HDR, h="center")
    w(wt, "G6", '="PY "&Cover!$C$9', bold=True, color=WHITE, fill=FILL_HDR, h="center")
    w(wt, "H6", '="CY "&Cover!$C$8&" unadj."', bold=True, color=WHITE, fill=FILL_HDR, h="center")
    w(wt, "K6", '="CY "&Cover!$C$8&" adjusted"', bold=True, color=WHITE, fill=FILL_HDR, h="center")
    for i in range(NA):
        r, c = WTB0 + i, COA0 + i
        w(wt, f"A{r}", f"=COA_Map!A{c}")
        w(wt, f"B{r}", f"=COA_Map!B{c}")
        w(wt, f"C{r}", f"=COA_Map!C{c}", h="center")
        w(wt, f"D{r}", f"=COA_Map!E{c}", h="center")
        w(wt, f"E{r}", f"=COA_Map!F{c}")
        w(wt, f"F{r}", "=" + tbsum("TB_OPEN", f"$A{r}"), fmt=NUM)
        w(wt, f"G{r}", "=" + tbsum("TB_PY", f"$A{r}"), fmt=NUM)
        w(wt, f"H{r}", "=" + tbsum("TB_CY", f"$A{r}"), fmt=NUM)
        w(wt, f"I{r}", f"=SUMIFS(AJE!$D$6:$D$199,AJE!$B$6:$B$199,$A{r})", fmt=NUM)
        w(wt, f"J{r}", f"=SUMIFS(AJE!$E$6:$E$199,AJE!$B$6:$B$199,$A{r})", fmt=NUM)
        w(wt, f"K{r}", f"=H{r}+I{r}-J{r}", fmt=NUM, bold=True)
        w(wt, f"M{r}", f'=IF(COA_Map!G{c}="","",COA_Map!G{c})')
        w(wt, f"N{r}", f'=IF(COA_Map!H{c}="","",COA_Map!H{c})')
    w(wt, "B4", "Net total (must be zero)", bold=True)
    for col in "FGHIJK":
        w(wt, f"{col}4", f"=SUM({col}{WTB0}:{col}{WTB1})", bold=True, fmt=NUM, border=TOP)
    wt.freeze_panes = "C7"
    wt["B5"].value = "Note: if you add accounts to COA_Map, extend this table (copy the last row down)."
    wt["B5"].font = Font(name=F, italic=True, size=8, color=GREY)

    # ======================================================== SCI
    sci = wb.create_sheet("SCI")
    FUNC = 'Cover!$C$12="Function"'
    TWO = 'Cover!$C$13="Two statements"'
    heading(sci, '=IF(' + TWO + ',"Statement of profit or loss","Statement of comprehensive income")&" for the year ended "&Cover!$C$7&" "&Cover!$C$8',
            '="Section 5 - expenses analysed by "&LOWER(Cover!$C$12)&" (Section 5.11) - "&Cover!$C$6')
    back(sci, "G1")
    widths(sci, {"A": 9, "B": 52, "C": 7, "D": 15, "E": 15})
    hdr(sci, 5, ["Code", "", "Note", "", ""])
    w(sci, "D5", "=Cover!$C$8", bold=True, color=WHITE, fill=FILL_HDR, h="center")
    w(sci, "E5", "=Cover!$C$9", bold=True, color=WHITE, fill=FILL_HDR, h="center")

    def pl(r, code, label, note=""):
        w(sci, f"A{r}", code, color=GREY, size=8)
        w(sci, f"B{r}", label, ind=1)
        w(sci, f"C{r}", note, h="center", size=9)
        w(sci, f"D{r}", f"=SUMIFS(FS_Lines!$G${FSL0}:$G${FSL1},FS_Lines!$A${FSL0}:$A${FSL1},$A{r})", fmt=NUM)
        w(sci, f"E{r}", f"=SUMIFS(FS_Lines!$H${FSL0}:$H${FSL1},FS_Lines!$A${FSL0}:$A${FSL1},$A{r})", fmt=NUM)

    def sub(r, label, fd, fe, fill=FILL_SUB, dbl=False, lab_formula=False):
        w(sci, f"B{r}", label, bold=True, fill=fill)
        w(sci, f"D{r}", fd, bold=True, fmt=NUM, fill=fill, border=TOPBOT if dbl else TOP)
        w(sci, f"E{r}", fe, bold=True, fmt=NUM, fill=fill, border=TOPBOT if dbl else TOP)

    pl(7, "REV", "Revenue", "5")
    # flexible expense block rows 8,10-14 (row 9 = gross profit under function method)
    exp_rows = [8, 10, 11, 12, 13, 14]
    for k, r in enumerate(exp_rows):
        fcode, flab = FUNCTIONS[k] if k < 3 else ("", "")
        nat = NATURES[k]
        w(sci, f"A{r}", f'=IF({FUNC},"{fcode}","nature")', color=GREY, size=8)
        w(sci, f"B{r}", f'=IF({FUNC},"{flab}","{nat}")', ind=1)
        w(sci, f"C{r}", "6", h="center", size=9)
        for col, per, wcol in (("D", "G", "K"), ("E", "H", "G")):
            fpart = FS(fcode, per) if fcode else '""'
            w(sci, f"{col}{r}", f"=IF({FUNC},{fpart},-{NAT(nat, wcol)})", fmt=NUM)
    w(sci, "B9", f'=IF({FUNC},"Gross profit","")', bold=True)
    w(sci, "D9", f'=IF({FUNC},D7+D8,"")', bold=True, fmt=NUM, border=TOP)
    w(sci, "E9", f'=IF({FUNC},E7+E8,"")', bold=True, fmt=NUM, border=TOP)
    pl(15, "OOI", "Other income")
    pl(16, "FVIP", "Fair value gain on investment property", "9")
    sub(17, "Operating profit", "=D7+SUM(D8,D10:D14)+D15+D16", "=E7+SUM(E8,E10:E14)+E15+E16")
    pl(18, "FININC", "Finance income")
    pl(19, "FINCOST", "Finance costs", "11")
    sub(20, "Profit before tax", "=D17+D18+D19", "=E17+E18+E19")
    w(sci, "B21", "Income tax expense", ind=1)
    w(sci, "C21", "14", h="center", size=9)
    w(sci, "D21", f"={FS('TAX_CUR', 'G')}+{FS('TAX_DEF', 'G')}", fmt=NUM)
    w(sci, "E21", f"={FS('TAX_CUR', 'H')}+{FS('TAX_DEF', 'H')}", fmt=NUM)
    sub(22, "Profit for the year", "=D20+D21", "=E20+E21", fill=FILL_KEY, dbl=True)
    w(sci, "B24", f'=IF({TWO},"Statement of comprehensive income (second statement)","Other comprehensive income")', bold=True, color=NAVY)
    w(sci, "B25", f'=IF({TWO},"Profit for the year","")', ind=1)
    w(sci, "D25", f'=IF({TWO},D22,"")', fmt=NUM)
    w(sci, "E25", f'=IF({TWO},E22,"")', fmt=NUM)
    w(sci, "B26", "Items that will not be reclassified to profit or loss:", italic=True)
    pl(27, "OCI_REVAL", "Gain on revaluation of property, plant and equipment", "7")
    pl(28, "OCI_REVAL_TAX", "Income tax relating to these items", "14")
    sub(29, "Other comprehensive income, net of tax", "=SUM(D27:D28)", "=SUM(E27:E28)")
    sub(30, "Total comprehensive income for the year", "=D22+D29", "=E22+E29", fill=FILL_KEY, dbl=True)
    w(sci, "B32", "Earnings per share (voluntary for SMEs)", italic=True)
    w(sci, "D32", "=IF(Cover!$C$18=0,0,D22/Cover!$C$18)", fmt="0.000")
    w(sci, "E32", "=IF(Cover!$C$18=0,0,E22/Cover!$C$18)", fmt="0.000")
    w(sci, "B34", "Check: total expenses by function = by nature (must be nil)", italic=True, color=GREY)
    funcs = "+".join(FS(c, 'G') for c, _ in FUNCTIONS)
    nats = "+".join(NAT(n, 'K') for n in NATURES)
    funcs_py = "+".join(FS(c, 'H') for c, _ in FUNCTIONS)
    nats_py = "+".join(NAT(n, 'G') for n in NATURES)
    w(sci, "D34", f"=({funcs})+({nats})", fmt=NUM, italic=True, color=GREY)
    w(sci, "E34", f"=({funcs_py})+({nats_py})", fmt=NUM, italic=True, color=GREY)
    w(sci, "B36", "Change Cover!C12 (Function/Nature) or C13 (Single/Two statements): captions and amounts re-present automatically. No 'extraordinary items' (Section 5.10).",
      italic=True, color=GREY, size=8)
    sci.freeze_panes = "A6"

    # ======================================================== SOCE
    se = wb.create_sheet("SOCE")
    heading(se, '="Statement of changes in equity for the year ended "&Cover!$C$7&" "&Cover!$C$8', "=Cover!$C$6&\" - Section 6\"")
    back(se, "H1")
    widths(se, {"A": 3, "B": 44, "C": 15, "D": 15, "E": 15, "F": 15})
    hdr(se, 5, ["", "", "Share capital", "Revaluation surplus", "Retained earnings", "Total equity"])

    def soce_block(r, per_close, per_open, pl_col, open_row):
        w(se, f"B{r}", '="Balance at 1 January "&' + ("Cover!$C$9" if pl_col == "E" else "Cover!$C$8"), bold=True)
        if open_row is None:
            w(se, f"C{r}", f"={FS('SC', per_open)}", fmt=NUM)
            w(se, f"D{r}", f"={FS('REVAL', per_open)}", fmt=NUM)
            w(se, f"E{r}", f"={FS('RE_OPEN', per_open)}", fmt=NUM)
        else:
            for col in "CDE":
                w(se, f"{col}{r}", f"={col}{open_row}", fmt=NUM)
        w(se, f"B{r+1}", "Profit for the year", ind=1)
        w(se, f"E{r+1}", f"=SCI!{pl_col}22", fmt=NUM)
        w(se, f"B{r+2}", "Other comprehensive income", ind=1)
        w(se, f"D{r+2}", f"=SCI!{pl_col}29", fmt=NUM)
        w(se, f"B{r+3}", "Total comprehensive income", bold=True, ind=1)
        for col in "CDE":
            w(se, f"{col}{r+3}", f"=SUM({col}{r+1}:{col}{r+2})", fmt=NUM, bold=True, border=TOP)
        w(se, f"B{r+4}", "Issue of share capital", ind=1)
        w(se, f"C{r+4}", f"={FS('SC', per_close)}-{FS('SC', per_open)}", fmt=NUM)
        w(se, f"B{r+5}", "Dividends", ind=1)
        w(se, f"E{r+5}", f"={FS('DIVD', per_close)}", fmt=NUM)
        w(se, f"B{r+6}", '="Balance at 31 December "&' + ("Cover!$C$9" if pl_col == "E" else "Cover!$C$8"), bold=True, fill=FILL_SUB)
        for col in "CDE":
            w(se, f"{col}{r+6}", f"={col}{r}+{col}{r+3}+{col}{r+4}+{col}{r+5}", fmt=NUM, bold=True, fill=FILL_SUB, border=TOPBOT)
        for rr in range(r, r + 7):
            w(se, f"F{rr}", f"=SUM(C{rr}:E{rr})", fmt=NUM, bold=rr in (r, r + 3, r + 6),
              fill=FILL_SUB if rr == r + 6 else None, border=TOPBOT if rr == r + 6 else None)
        return r + 6

    py_close = soce_block(6, "H", "I", "E", None)     # rows 6-12
    cy_close = soce_block(14, "G", "H", "D", py_close)  # rows 14-20
    w(se, "B22", "Tie-out: CY opening per SOCE vs CY TB opening balances (must be nil)", bold=True, color=NAVY)
    w(se, "B23", "Revaluation surplus (TB opening account)", ind=1)
    w(se, "D23", f"=D14-{FS('REVAL', 'G')}", fmt=NUM)
    w(se, "B24", "Retained earnings (TB opening account)", ind=1)
    w(se, "E24", f"=E14-{FS('RE_OPEN', 'G')}", fmt=NUM)

    # ======================================================== SIRE (Section 3.18 / 6.4 option)
    si = wb.create_sheet("SIRE")
    si.sheet_view.showGridLines = False
    w(si, "A1", "=Cover!$C$5", bold=True, size=14, color=NAVY)
    w(si, "A2", '="Statement of income and retained earnings for the year ended "&Cover!$C$7&" "&Cover!$C$8', bold=True, size=11)
    w(si, "A3", "Optional single statement replacing the SCI and SOCE (Sections 3.18 and 6.4): allowed only if the only changes in equity are profit or loss, dividends, error corrections and policy changes.",
      italic=True, color=GREY, size=9)
    back(si, "G1")
    widths(si, {"A": 3, "B": 52, "C": 3, "D": 15, "E": 15})
    elig = (f'=IF(AND(ABS(SCI!D29)<Cover!$C$19,ABS(SCI!E29)<Cover!$C$19,ABS(SOCE!C18)<Cover!$C$19,ABS(SOCE!C10)<Cover!$C$19),'
            '"ELIGIBLE - SIRE may replace SCI + SOCE","NOT ELIGIBLE - OCI or share issues exist: present SCI and SOCE")')
    w(si, "B4", elig, bold=True)
    hdr(si, 6, ["", "", "", "", ""])
    w(si, "D6", "=Cover!$C$8", bold=True, color=WHITE, fill=FILL_HDR, h="center")
    w(si, "E6", "=Cover!$C$9", bold=True, color=WHITE, fill=FILL_HDR, h="center")
    for i, (lab, rr) in enumerate([("Revenue", 7), ("Operating expenses and other income (net)", None), ("Operating profit", 17),
                                   ("Finance income", 18), ("Finance costs", 19), ("Profit before tax", 20),
                                   ("Income tax expense", 21), ("Profit for the year", 22)]):
        r = 7 + i
        w(si, f"B{r}", lab, bold=lab.startswith(("Operating profit", "Profit")), ind=0 if lab.startswith(("Operating profit", "Profit")) else 1)
        for col in "DE":
            f = f"=SCI!{col}17-SCI!{col}7" if rr is None else f"=SCI!{col}{rr}"
            w(si, f"{col}{r}", f, fmt=NUM, bold=lab.startswith(("Operating profit", "Profit")))
    w(si, "B16", "Retained earnings at 1 January", ind=1)
    w(si, "D16", "=SOCE!E14", fmt=NUM)
    w(si, "E16", "=SOCE!E6", fmt=NUM)
    w(si, "B17", "Dividends", ind=1)
    w(si, "D17", "=SOCE!E19", fmt=NUM)
    w(si, "E17", "=SOCE!E11", fmt=NUM)
    w(si, "B18", "Retained earnings at 31 December", bold=True, fill=FILL_SUB)
    w(si, "D18", "=D14+D16+D17", bold=True, fmt=NUM, fill=FILL_SUB, border=TOPBOT)
    w(si, "E18", "=E14+E16+E17", bold=True, fmt=NUM, fill=FILL_SUB, border=TOPBOT)
    w(si, "B19", "Check vs SOCE retained earnings (must be nil)", italic=True, color=GREY)
    w(si, "D19", "=D18-SOCE!E20", fmt=NUM, italic=True)
    w(si, "E19", "=E18-SOCE!E12", fmt=NUM, italic=True)

    # ======================================================== SFP
    sf = wb.create_sheet("SFP")
    heading(sf, '="Statement of financial position as at "&Cover!$C$7&" "&Cover!$C$8',
            '=Cover!$C$6&" - Section 4 (current / non-current classification)"')
    back(sf, "H1")
    widths(sf, {"A": 9, "B": 46, "C": 7, "D": 15, "E": 15, "F": 15})
    hdr(sf, 5, ["Code", "", "Note", "", "", ""])
    w(sf, "D5", '="31 Dec "&Cover!$C$8', bold=True, color=WHITE, fill=FILL_HDR, h="center")
    w(sf, "E5", '="31 Dec "&Cover!$C$9', bold=True, color=WHITE, fill=FILL_HDR, h="center")
    w(sf, "F5", "=Cover!$C$10", bold=True, color=WHITE, fill=FILL_HDR, h="center")

    def sfr(r, code, label, note=""):
        w(sf, f"A{r}", code, color=GREY, size=8)
        w(sf, f"B{r}", label, ind=1)
        w(sf, f"C{r}", note, h="center", size=9)
        for col, per in (("D", "G"), ("E", "H"), ("F", "I")):
            w(sf, f"{col}{r}", f"=SUMIFS(FS_Lines!${per}${FSL0}:${per}${FSL1},FS_Lines!$A${FSL0}:$A${FSL1},$A{r})", fmt=NUM)

    def sfs(r, label, f, fill=FILL_SUB, dbl=False):
        w(sf, f"B{r}", label, bold=True, fill=fill)
        for col in "DEF":
            w(sf, f"{col}{r}", "=" + f.replace("#", col), bold=True, fmt=NUM, fill=fill, border=TOPBOT if dbl else TOP)

    w(sf, "B6", "ASSETS", bold=True, color=NAVY)
    sfr(7, "PPE", "Property, plant and equipment", "7")
    sfr(8, "INVPROP", "Investment property", "9")
    sfr(9, "INTANG", "Intangible assets", "8")
    sfr(10, "DTA", "Deferred tax assets", "14")
    sfs(11, "Total non-current assets", "SUM(#7:#10)")
    sfr(13, "INV", "Inventories")
    sfr(14, "TR", "Trade and other receivables", "10")
    sfr(15, "CASH", "Cash and cash equivalents")
    w(sf, "B12", "Current assets", bold=True)
    sfs(16, "Total current assets", "SUM(#13:#15)")
    sfs(18, "TOTAL ASSETS", "#11+#16", fill=FILL_KEY, dbl=True)
    w(sf, "B20", "EQUITY AND LIABILITIES", bold=True, color=NAVY)
    for r, lab, col in ((21, "Share capital", "C"), (22, "Revaluation surplus", "D"), (23, "Retained earnings", "E")):
        w(sf, f"A{r}", "SOCE", color=GREY, size=8)
        w(sf, f"B{r}", lab, ind=1)
        w(sf, f"C{r}", "15" if r == 21 else "", h="center", size=9)
        w(sf, f"D{r}", f"=SOCE!{col}{cy_close}", fmt=NUM)
        w(sf, f"E{r}", f"=SOCE!{col}{py_close}", fmt=NUM)
        w(sf, f"F{r}", f"=SOCE!{col}6", fmt=NUM)
    sfs(24, "Total equity", "SUM(#21:#23)")
    w(sf, "B25", "Non-current liabilities", bold=True)
    sfr(26, "BORR_NC", "Borrowings", "11")
    sfr(27, "EMPBEN", "Employee benefit obligations", "13")
    sfr(28, "DTL", "Deferred tax liabilities", "14")
    sfs(29, "Total non-current liabilities", "SUM(#26:#28)")
    w(sf, "B30", "Current liabilities", bold=True)
    sfr(31, "TP", "Trade and other payables", "4")
    sfr(32, "CLIAB", "Contract liabilities", "5")
    sfr(33, "BORR_C", "Borrowings - current portion", "11")
    sfr(34, "TAXPAY", "Current tax liabilities", "14")
    sfr(35, "PROV", "Provisions", "12")
    sfs(36, "Total current liabilities", "SUM(#31:#35)")
    sfs(37, "Total liabilities", "#29+#36")
    sfs(38, "TOTAL EQUITY AND LIABILITIES", "#24+#37", fill=FILL_KEY, dbl=True)
    w(sf, "B40", "Balance check: assets - equity - liabilities (must be nil)", italic=True)
    for col in "DEF":
        w(sf, f"{col}40", f"={col}18-{col}38", fmt=NUM, italic=True)
    sf.freeze_panes = "A6"

    # ======================================================== CF_Workings
    cw = wb.create_sheet("CF_Workings")
    cw.sheet_view.showGridLines = False
    w(cw, "A1", "Cash-flow workings (driven by line codes and expense natures - no account numbers)", bold=True, size=13, color=NAVY)
    w(cw, "A2", "Movements in SFP lines + non-cash P&L items; each cash flow is the balancing figure. Amounts are positive balances / inflows.",
      italic=True, color=GREY, size=9)
    back(cw, "G1")
    widths(cw, {"A": 3, "B": 58, "C": 15, "D": 15, "E": 52})
    hdr(cw, 4, ["", "Item", "", "", "Logic"])
    w(cw, "C4", "=Cover!$C$8", bold=True, color=WHITE, fill=FILL_HDR, h="center")
    w(cw, "D4", "=Cover!$C$9", bold=True, color=WHITE, fill=FILL_HDR, h="center")
    PER = {"C": ("G", "H", "K"), "D": ("H", "I", "G")}  # FS close, FS open, WTB pl col
    CW = {}
    row = [5]

    def cr(key, label, fn, logic="", bold=False):
        r = row[0]
        CW[key] = r
        w(cw, f"B{r}", label, bold=bold, ind=0 if bold else 1)
        for col in "CD":
            cl, op, wc = PER[col]
            w(cw, f"{col}{r}", "=" + fn(col, cl, op, wc), fmt=NUM, bold=bold)
        w(cw, f"E{r}", logic, size=8, color=GREY)
        row[0] += 1

    def ch(t):
        w(cw, f"B{row[0]}", t, bold=True, color=NAVY)
        row[0] += 1

    D = lambda code: (lambda c, cl, op, wc: f"{FS(code, cl)}-{FS(code, op)}")
    ref = lambda k: f"{{c}}{CW[k]}"
    ch("A. Non-cash items in profit")
    cr("dep", "Depreciation", lambda c, cl, op, wc: NAT("Depreciation", wc), "SUMIFS WTB by nature 'Depreciation'")
    cr("amort", "Amortisation", lambda c, cl, op, wc: NAT("Amortisation", wc), "SUMIFS WTB by nature 'Amortisation'")
    cr("fvip", "Fair value gain on investment property", lambda c, cl, op, wc: FS("FVIP", cl), "FS line FVIP")
    cr("fincost", "Finance costs", lambda c, cl, op, wc: f"-{FS('FINCOST', cl)}", "FS line FINCOST")
    cr("fininc", "Finance income", lambda c, cl, op, wc: FS("FININC", cl), "FS line FININC")
    cr("prov", "Increase in provisions", D("PROV"), "closing - opening")
    cr("emp", "Increase in employee benefit obligations", D("EMPBEN"), "closing - opening")
    ch("B. Working capital: (increase)/decrease in assets, increase/(decrease) in liabilities")
    cr("wc_tr", "Trade and other receivables", lambda c, cl, op, wc: f"{FS('TR', op)}-{FS('TR', cl)}", "opening - closing (net of allowance)")
    cr("wc_inv", "Inventories", lambda c, cl, op, wc: f"{FS('INV', op)}-{FS('INV', cl)}", "opening - closing")
    cr("wc_tp", "Trade and other payables", D("TP"), "closing - opening")
    cr("wc_cl", "Contract liabilities", D("CLIAB"), "closing - opening")
    ch("C. Tax")
    cr("tax_o", "Current tax liability - opening", lambda c, cl, op, wc: FS("TAXPAY", op))
    cr("tax_c", "Current tax expense", lambda c, cl, op, wc: f"-{FS('TAX_CUR', cl)}")
    cr("tax_cl", "Current tax liability - closing", lambda c, cl, op, wc: FS("TAXPAY", cl))
    cr("tax_paid", "Income tax paid", lambda c, cl, op, wc: f"{c}{CW['tax_o']}+{c}{CW['tax_c']}-{c}{CW['tax_cl']}", "balancing figure", bold=True)
    cr("dt_chk", "Check: deferred tax movement = P&L + OCI deferred tax", lambda c, cl, op, wc:
       f"({FS('DTL', cl)}-{FS('DTA', cl)})-({FS('DTL', op)}-{FS('DTA', op)})+{FS('TAX_DEF', cl)}+{FS('OCI_REVAL_TAX', cl)}", "must be nil")
    ch("D. Investing")
    cr("ppe_capex", "Purchase of PPE (no disposals assumed)", lambda c, cl, op, wc:
       f"{FS('PPE', cl)}-{FS('PPE', op)}+{c}{CW['dep']}-{FS('OCI_REVAL', cl)}", "change in NBV + depreciation - revaluation gain", bold=True)
    cr("int_capex", "Purchase of intangible assets", lambda c, cl, op, wc: f"{FS('INTANG', cl)}-{FS('INTANG', op)}+{c}{CW['amort']}", "change in NBV + amortisation", bold=True)
    cr("ip_chk", "Check: investment property movement = fair value gain", lambda c, cl, op, wc:
       f"{FS('INVPROP', cl)}-{FS('INVPROP', op)}-{c}{CW['fvip']}", "no purchases/sales; must be nil")
    ch("E. Financing and equity")
    cr("borr", "Net proceeds / (repayment) of borrowings", lambda c, cl, op, wc:
       f"({FS('BORR_C', cl)}+{FS('BORR_NC', cl)})-({FS('BORR_C', op)}+{FS('BORR_NC', op)})", "change in total borrowings", bold=True)
    cr("borr_o", "Borrowings - opening", lambda c, cl, op, wc: f"{FS('BORR_C', op)}+{FS('BORR_NC', op)}")
    cr("borr_c", "Borrowings - closing", lambda c, cl, op, wc: f"{FS('BORR_C', cl)}+{FS('BORR_NC', cl)}")
    cr("shares", "Proceeds from issue of shares", D("SC"), "change in share capital", bold=True)
    cr("div", "Dividends paid (declared = paid)", lambda c, cl, op, wc: f"-{FS('DIVD', cl)}", "FS line DIVD", bold=True)
    cr("cash_o", "Cash and cash equivalents - opening", lambda c, cl, op, wc: FS("CASH", op))
    cr("cash_c", "Cash and cash equivalents - closing", lambda c, cl, op, wc: FS("CASH", cl))
    cw.freeze_panes = "C5"

    # ======================================================== SCF
    sc = wb.create_sheet("SCF")
    heading(sc, '="Statement of cash flows for the year ended "&Cover!$C$7&" "&Cover!$C$8',
            '="Section 7 - indirect method; interest paid: "&Cover!$C$14&", interest received: "&Cover!$C$15&", dividends paid: "&Cover!$C$16')
    back(sc, "G1")
    widths(sc, {"A": 3, "B": 56, "C": 7, "D": 15, "E": 15})
    hdr(sc, 5, ["", "", "Note", "", ""])
    w(sc, "D5", "=Cover!$C$8", bold=True, color=WHITE, fill=FILL_HDR, h="center")
    w(sc, "E5", "=Cover!$C$9", bold=True, color=WHITE, fill=FILL_HDR, h="center")
    S = {}
    srow = [6]

    def sl(key, label, fn, bold=False, fill=None, border=None):
        r = srow[0]
        S[key] = r
        w(sc, f"B{r}", label, bold=bold, ind=0 if bold else 1, fill=fill)
        for col, wcol in (("D", "C"), ("E", "D")):
            w(sc, f"{col}{r}", fn(col, wcol), fmt=NUM, bold=bold, fill=fill, border=border)
        srow[0] += 1

    def ssec(t):
        w(sc, f"B{srow[0]}", t, bold=True, color=WHITE, fill=FILL_HDR2)
        for col in "CDE":
            sc[f"{col}{srow[0]}"].fill = FILL_HDR2
        srow[0] += 1

    L = lambda k, neg=False: (lambda col, wc: f"={'-' if neg else ''}CF_Workings!{wc}{CW[k]}")
    pol = lambda cell, val, k, neg: (lambda col, wc: f'=IF(Cover!$C${cell}="{val}",{"-" if neg else ""}CF_Workings!{wc}{CW[k]},0)')
    ssec("Cash flows from operating activities")
    sl("pbt", "Profit before tax", lambda col, wc: f"=SCI!{col}20")
    w(sc, f"B{srow[0]}", "Adjustments for:", italic=True); srow[0] += 1
    sl("a1", "Depreciation", L("dep"))
    sl("a2", "Amortisation", L("amort"))
    sl("a3", "Fair value gain on investment property", L("fvip", True))
    sl("a4", "Finance costs", L("fincost"))
    sl("a5", "Finance income", L("fininc", True))
    sl("a6", "Increase in provisions", L("prov"))
    sl("a7", "Increase in employee benefit obligations", L("emp"))
    w(sc, f"B{srow[0]}", "Working capital changes:", italic=True); srow[0] += 1
    sl("w1", "Trade and other receivables", L("wc_tr"))
    sl("w2", "Inventories", L("wc_inv"))
    sl("w3", "Trade and other payables", L("wc_tp"))
    sl("w4", "Contract liabilities", L("wc_cl"))
    sl("cgo", "Cash generated from operations", lambda col, wc: f"=SUM({col}{S['pbt']}:{col}{S['w4']})", bold=True, border=TOP)
    sl("o1", "Interest paid", pol(14, "Operating", "fincost", True))
    sl("o2", "Interest received", pol(15, "Operating", "fininc", False))
    sl("o3", "Income tax paid (Section 7.17)", L("tax_paid", True))
    sl("o4", "Dividends paid", pol(16, "Operating", "div", True))
    sl("ncfo", "Net cash from operating activities", lambda col, wc: f"=SUM({col}{S['cgo']}:{col}{S['o4']})", bold=True, fill=FILL_SUB, border=TOP)
    srow[0] += 1
    ssec("Cash flows from investing activities")
    sl("i1", "Purchase of property, plant and equipment", L("ppe_capex", True))
    sl("i2", "Purchase of intangible assets", L("int_capex", True))
    sl("i3", "Interest received", pol(15, "Investing", "fininc", False))
    sl("ncfi", "Net cash used in investing activities", lambda col, wc: f"=SUM({col}{S['i1']}:{col}{S['i3']})", bold=True, fill=FILL_SUB, border=TOP)
    srow[0] += 1
    ssec("Cash flows from financing activities")
    sl("f1", "Proceeds from issue of shares", L("shares"))
    sl("f2", "Net repayment of borrowings", L("borr"))
    sl("f3", "Interest paid", pol(14, "Financing", "fincost", True))
    sl("f4", "Dividends paid", pol(16, "Financing", "div", True))
    sl("ncff", "Net cash used in financing activities", lambda col, wc: f"=SUM({col}{S['f1']}:{col}{S['f4']})", bold=True, fill=FILL_SUB, border=TOP)
    srow[0] += 1
    sl("net", "Net increase / (decrease) in cash and cash equivalents", lambda col, wc: f"={col}{S['ncfo']}+{col}{S['ncfi']}+{col}{S['ncff']}", bold=True)
    sl("open", "Cash and cash equivalents at 1 January", L("cash_o"))
    sl("close", "Cash and cash equivalents at 31 December", lambda col, wc: f"={col}{S['net']}+{col}{S['open']}", bold=True, fill=FILL_KEY, border=TOPBOT)
    sl("sfp", "Per statement of financial position", lambda col, wc: f"=SFP!{col}15")
    sl("diff", "Difference (must be nil)", lambda col, wc: f"={col}{S['close']}-{col}{S['sfp']}")
    w(sc, f"B{srow[0]+1}", "Interest and dividends: classify consistently from period to period (Sections 7.14-7.16). Income tax paid is operating unless specifically identified with investing or financing (7.17).",
      italic=True, color=GREY, size=8, wrap=True)
    sc.merge_cells(f"B{srow[0]+1}:E{srow[0]+2}")
    sc.freeze_panes = "A6"

    # ======================================================== Notes
    nt = wb.create_sheet("Notes")
    heading(nt, '="Notes to the financial statements for the year ended "&Cover!$C$7&" "&Cover!$C$8', '="Section 8 - "&Cover!$C$6')
    back(nt, "H1")
    widths(nt, {"A": 3, "B": 52, "C": 15, "D": 15, "E": 15, "F": 15, "G": 15})
    nr = [5]

    def nh(t):
        w(nt, f"B{nr[0]}", t, bold=True, color=WHITE, fill=FILL_HDR)
        for col in "CDEFG":
            nt[f"{col}{nr[0]}"].fill = FILL_HDR
        nr[0] += 1

    def ntext(t, color=BLACK):
        r = nr[0]
        w(nt, f"B{r}", t, wrap=True, size=9, color=color)
        nt.merge_cells(f"B{r}:G{r}")
        nt.row_dimensions[r].height = 14 * max(1, len(t) // 115 + 1)
        nr[0] += 1

    def ncols(labels):
        for i, lab in enumerate(labels):
            c = nt.cell(row=nr[0], column=3 + i, value=lab)
            c.font = Font(name=F, bold=True)
            c.alignment = Alignment(horizontal="center", wrap_text=True)
            c.border = Border(bottom=thin)
        nr[0] += 1

    def nl(label, fs, bold=False, border=None, fmt=NUM, ind=1):
        r = nr[0]
        w(nt, f"B{r}", label, bold=bold, ind=0 if bold else ind)
        for i, f in enumerate(fs):
            if f is not None:
                w(nt, f"{chr(67+i)}{r}", f.replace("@", str(r)) if isinstance(f, str) else f, fmt=fmt, bold=bold, border=border)
        nr[0] += 1
        return r

    YR = ["=Cover!$C$8", "=Cover!$C$9"]
    nh("1. General information and statement of compliance (Sections 3.3, 3.24)")
    ntext('[complete] Legal form, domicile, registered office and principal activities.')
    w(nt, f"B{nr[0]}", '="These financial statements have been prepared in accordance with the "&Cover!$C$11&". Amounts are in "&Cover!$C$6&"."', size=9, wrap=True)
    nt.merge_cells(f"B{nr[0]}:G{nr[0]}"); nr[0] += 1
    nh("2. Basis of preparation and going concern (Sections 3.8-3.9)")
    ntext("Prepared on a going concern basis under the historical cost convention, except land (revaluation model, Section 17) and investment property (fair value through profit or loss, Section 16). Fair values follow Section 12.")
    nh("3. Material accounting policy information (Section 8.5) and judgements (8.6-8.7)")
    for t in ["Revenue (Section 23): five-step model - goods at a point in time on delivery; services over time by stage of completion; advances are contract liabilities.",
              "Inventories (Section 13): lower of cost and estimated selling price less costs to complete and sell.",
              "PPE (Section 17): plant at cost less accumulated depreciation (straight-line); land at revalued amount, revaluation gains to OCI.",
              "Intangible assets (Section 18): software amortised straight-line; internally generated development costs are expensed.",
              "Leases (Section 20): operating lease payments recognised as an expense on a straight-line basis.",
              "Borrowing costs (Section 25): expensed as incurred. Financial instruments (Section 11): basic instruments at amortised cost less impairment.",
              "Income tax (Section 29): current tax plus deferred tax on timing differences. Employee benefits (Section 28): seniority indemnity accrued as earned.",
              "[complete] Key judgements and sources of estimation uncertainty (receivables impairment, valuation of land and investment property, provisions)."]:
        ntext("- " + t, color=GREY if t.startswith("[") else BLACK)
    nr[0] += 1

    # Note 4 sub-classifications built from the subs present in the data (Section 4.11)
    nh("4. Sub-classification of line items (Section 4.11)")
    ncols(YR)
    subs, n4 = [], []
    for code, cap, st, cls, sg in LINES:
        lst = []
        for t in tb:
            if t["line"] == code and t["sub"] and t["sub"] not in lst:
                lst.append(t["sub"])
        if st in ("SFP",) and len(lst) > 1:
            subs.append((code, cap, sg, lst))
    for code, cap, sg, lst in subs:
        w(nt, f"B{nr[0]}", cap, bold=True, italic=True); nr[0] += 1
        first = nr[0]
        for s_ in lst:
            nl(s_, [f'={sg}*SUMIFS(WTB!$K${WTB0}:$K${WTB1},WTB!$C${WTB0}:$C${WTB1},"{code}",WTB!$N${WTB0}:$N${WTB1},$B@)',
                    f'={sg}*SUMIFS(WTB!$G${WTB0}:$G${WTB1},WTB!$C${WTB0}:$C${WTB1},"{code}",WTB!$N${WTB0}:$N${WTB1},$B@)'])
        last = nr[0] - 1
        t_ = nl("Total", [f"=SUM(C{first}:C{last})", f"=SUM(D{first}:D{last})"], bold=True, border=TOP)
        n4.append(nl("Check vs SFP (must be nil)", [f"=C{t_}-{FS(code, 'G')}", f"=D{t_}-{FS(code, 'H')}"], ind=2))
    nr[0] += 1

    nh("5. Revenue (Section 23) - disaggregation by timing")
    ncols(YR)
    rsubs = []
    for t in tb:
        if t["line"] == "REV" and t["sub"] and t["sub"] not in rsubs:
            rsubs.append(t["sub"])
    first = nr[0]
    for s_ in rsubs:
        nl(s_, [f'=-SUMIFS(WTB!$K${WTB0}:$K${WTB1},WTB!$C${WTB0}:$C${WTB1},"REV",WTB!$N${WTB0}:$N${WTB1},$B@)',
                f'=-SUMIFS(WTB!$G${WTB0}:$G${WTB1},WTB!$C${WTB0}:$C${WTB1},"REV",WTB!$N${WTB0}:$N${WTB1},$B@)'])
    nl("Total revenue (agrees to SCI)", [f"=SUM(C{first}:C{nr[0]-1})", f"=SUM(D{first}:D{nr[0]-1})"], bold=True, border=TOP)
    nl("Contract liabilities at 31 December", [f"={FS('CLIAB', 'G')}", f"={FS('CLIAB', 'H')}"])
    nr[0] += 1

    nh("6. Expenses by nature and by function (Section 5.11)")
    ncols(["Cost of sales", "Distribution", "Administrative", "Total CY", "Total PY"])
    first = nr[0]
    for n in NATURES:
        fs = [f'=SUMIFS(WTB!$K${WTB0}:$K${WTB1},WTB!$M${WTB0}:$M${WTB1},$B@,WTB!$C${WTB0}:$C${WTB1},"{c}")' for c, _ in FUNCTIONS]
        fs += ["=SUM(C@:E@)", f"=SUMIFS(WTB!$G${WTB0}:$G${WTB1},WTB!$M${WTB0}:$M${WTB1},$B@)"]
        nl(n, fs)
    last = nr[0] - 1
    tot = nl("Total", [f"=SUM({c}{first}:{c}{last})" for c in "CDEFG"], bold=True, border=TOP)
    per = nl("Per SCI (function lines)", [f"=-{FS('COS', 'G')}", f"=-{FS('DIST', 'G')}", f"=-{FS('ADMIN', 'G')}", "=SUM(C@:E@)",
                                          "=-(" + "+".join(FS(c, 'H') for c, _ in FUNCTIONS) + ")"])
    NOTE6_DIFF = nl("Difference (must be nil)", [f"={c}{tot}-{c}{per}" for c in "CDEFG"])
    nr[0] += 1

    def cwl(k, neg=False):
        return [f"={'-' if neg else ''}CF_Workings!C{CW[k]}", f"={'-' if neg else ''}CF_Workings!D{CW[k]}"]

    nh("7. Property, plant and equipment (Section 17) - carrying amount reconciliation")
    ncols(YR)
    o = nl("Carrying amount at 1 January", [f"={FS('PPE', 'H')}", f"={FS('PPE', 'I')}"])
    nl("Additions", cwl("ppe_capex"))
    nl("Revaluation gain (OCI)", [f"={FS('OCI_REVAL', 'G')}", f"={FS('OCI_REVAL', 'H')}"])
    nl("Depreciation", cwl("dep", True))
    c_ = nl("Carrying amount at 31 December", [f"=SUM(C{o}:C@)".replace("@", str(nr[0] - 1)), f"=SUM(D{o}:D{nr[0]-1})"], bold=True, border=TOPBOT)
    nl("Check vs SFP (must be nil)", [f"=C{c_}-{FS('PPE', 'G')}", f"=D{c_}-{FS('PPE', 'H')}"], ind=2)
    NOTE7_CHK = nr[0] - 1
    nr[0] += 1
    nh("8. Intangible assets (Section 18)")
    ncols(YR)
    o = nl("Carrying amount at 1 January", [f"={FS('INTANG', 'H')}", f"={FS('INTANG', 'I')}"])
    nl("Additions", cwl("int_capex"))
    nl("Amortisation", cwl("amort", True))
    nl("Carrying amount at 31 December", [f"=SUM(C{o}:C{nr[0]-1})", f"=SUM(D{o}:D{nr[0]-1})"], bold=True, border=TOPBOT)
    nr[0] += 1
    nh("9. Investment property (Section 16) - fair value model")
    ncols(YR)
    o = nl("At 1 January", [f"={FS('INVPROP', 'H')}", f"={FS('INVPROP', 'I')}"])
    nl("Fair value gain (profit or loss)", cwl("fvip"))
    nl("At 31 December", [f"=C{o}+C{o+1}", f"=D{o}+D{o+1}"], bold=True, border=TOPBOT)
    nr[0] += 1

    nh("10. Trade and other receivables - impairment allowance (Section 11)")
    ncols(YR)
    AL = "Allowance for impairment"
    alw = lambda col: f'-SUMIFS(WTB!${col}${WTB0}:${col}${WTB1},WTB!$N${WTB0}:$N${WTB1},"{AL}")'
    a0 = nl("Allowance at 1 January", [f"={alw('G')}", f"={alw('F')}"])
    a1 = nl("Impairment loss recognised", [f"={NAT('Impairment of receivables', 'K')}", f"={NAT('Impairment of receivables', 'G')}"])
    a2 = nl("Amounts written off (balancing)", [f"=C{a1+2}-C{a0}-C{a1}", f"=D{a1+2}-D{a0}-D{a1}"])
    nl("Allowance at 31 December", [f"={alw('K')}", f"={alw('G')}"], bold=True, border=TOP)
    ntext(f"Accounts must carry the sub-classification '{AL}' for this table to populate.", color=GREY)
    nr[0] += 1

    nh("11. Borrowings - reconciliation of liabilities arising from financing activities (Section 7)")
    ncols(YR)
    o = nl("At 1 January", cwl("borr_o"))
    nl("Financing cash flows - principal", cwl("borr"))
    nl("Interest expense", cwl("fincost"))
    nl("Interest paid", cwl("fincost", True))
    c_ = nl("At 31 December", [f"=SUM(C{o}:C{nr[0]-1})", f"=SUM(D{o}:D{nr[0]-1})"], bold=True, border=TOPBOT)
    nl("Check vs SFP (must be nil)", [f"=C{c_}-CF_Workings!C{CW['borr_c']}", f"=D{c_}-CF_Workings!D{CW['borr_c']}"], ind=2)
    NOTE11_CHK = nr[0] - 1
    nl("of which current", [f"={FS('BORR_C', 'G')}", f"={FS('BORR_C', 'H')}"], ind=2)
    nl("of which non-current", [f"={FS('BORR_NC', 'G')}", f"={FS('BORR_NC', 'H')}"], ind=2)
    nr[0] += 1

    nh("12. Provisions (Section 21)")
    ncols(YR)
    nl("At 1 January", [f"={FS('PROV', 'H')}", f"={FS('PROV', 'I')}"])
    nl("Net movement (charged less utilised)", cwl("prov"))
    nl("At 31 December", [f"={FS('PROV', 'G')}", f"={FS('PROV', 'H')}"], bold=True, border=TOP)
    nr[0] += 1
    nh("13. Employee benefit obligations (Section 28)")
    ncols(YR)
    nl("At 1 January", [f"={FS('EMPBEN', 'H')}", f"={FS('EMPBEN', 'I')}"])
    nl("Net movement (expense less payments)", cwl("emp"))
    nl("At 31 December", [f"={FS('EMPBEN', 'G')}", f"={FS('EMPBEN', 'H')}"], bold=True, border=TOP)
    nr[0] += 1

    nh("14. Income tax (Section 29)")
    ncols(YR)
    t1 = nl("Current tax", [f"=-{FS('TAX_CUR', 'G')}", f"=-{FS('TAX_CUR', 'H')}"])
    t2 = nl("Deferred tax", [f"=-{FS('TAX_DEF', 'G')}", f"=-{FS('TAX_DEF', 'H')}"])
    tt = nl("Income tax expense", [f"=C{t1}+C{t2}", f"=D{t1}+D{t2}"], bold=True, border=TOP)
    w(nt, f"B{nr[0]}", "Reconciliation of tax expense to accounting profit:", italic=True); nr[0] += 1
    p = nl("Profit before tax", ["=SCI!D20", "=SCI!E20"])
    x = nl('="Tax at statutory rate of "&TEXT(Cover!$C$17,"0%")', [f"=C{p}*Cover!$C$17", f"=D{p}*Cover!$C$17"])
    nt[f"B{x}"].value = '="Tax at statutory rate of "&TEXT(Cover!$C$17,"0%")'
    y = nl("Non-deductible expenses and other items (balancing)", [f"=C{tt}-C{x}", f"=D{tt}-D{x}"])
    nl("Income tax expense", [f"=C{x}+C{y}", f"=D{x}+D{y}"], bold=True, border=TOP)
    nl("Effective tax rate", [f"=IF(C{p}=0,0,C{tt}/C{p})", f"=IF(D{p}=0,0,D{tt}/D{p})"], fmt=PCT)
    nl("Deferred tax recognised in OCI", [f"=-{FS('OCI_REVAL_TAX', 'G')}", f"=-{FS('OCI_REVAL_TAX', 'H')}"])
    nr[0] += 1

    nh("15. Share capital and dividends (Section 4.12)")
    ncols(YR)
    nl("Share capital", [f"={FS('SC', 'G')}", f"={FS('SC', 'H')}"])
    nl("Number of shares in issue", ["=Cover!$C$18", "=Cover!$C$18"], fmt="#,##0")
    dv_ = nl("Dividends declared", [f"=-{FS('DIVD', 'G')}", f"=-{FS('DIVD', 'H')}"])
    nl("Dividend per share", [f"=IF(Cover!$C$18=0,0,C{dv_}/Cover!$C$18)", f"=IF(Cover!$C$18=0,0,D{dv_}/Cover!$C$18)"], fmt="0.000")
    nr[0] += 1
    nh("16. Operating lease commitments (Section 20.16) - input")
    ncols(YR)
    l0 = nl("Not later than one year", [26000, 24000])
    nl("Later than one year and not later than five years", [80000, 72000])
    nl("Later than five years", [0, 0])
    for rr in range(l0, l0 + 3):
        for col in "CD":
            nt[f"{col}{rr}"].font = Font(name=F, color=BLUE)
            nt[f"{col}{rr}"].fill = FILL_IN
    nl("Total future minimum lease payments", [f"=SUM(C{l0}:C{l0+2})", f"=SUM(D{l0}:D{l0+2})"], bold=True, border=TOP)
    nr[0] += 1
    nh("17. Related parties (Section 33) and events after the reporting period (Section 32)")
    ntext("[complete] Key management personnel compensation in total; related-party transactions and balances.", color=GREY)
    w(nt, f"B{nr[0]}", '=IF(OR(Governance!$C$9="",Governance!$D$9=""),"[pending] Date of authorisation for issue and who authorised it (Section 32.9) - completed from the Governance sign-off.","These financial statements were authorised for issue by "&Governance!$C$9&" on "&TEXT(Governance!$D$9,"d mmmm yyyy")&".")', size=9, wrap=True)
    nt.merge_cells(f"B{nr[0]}:G{nr[0]}")
    nr[0] += 1

    # ======================================================== Four_Statements (infographic linkage)
    fs4 = wb.create_sheet("Four_Statements")
    fs4.sheet_view.showGridLines = False
    widths(fs4, {"A": 3, "B": 22, "C": 30, "D": 30, "E": 30, "F": 30})
    w(fs4, "B1", "The four main financial statements - how they answer different questions and how they link", bold=True, size=14, color=NAVY)
    w(fs4, "B2", "Teaching sheet: the 'Formula' row is proved twice - with the infographic's example and live with this entity's figures. Notes and OCI complete the IFRS for SMEs set (Section 3.17).",
      italic=True, color=MAROON, size=9)
    back(fs4, "G1")
    hdr(fs4, 4, ["Basis", "POSITION (SFP)", "PROFIT / LOSS (SCI)", "CASH FLOWS (SCF)", "EQUITY (SOCE)"], col0=2)
    for c_, f_ in zip("CDEF", [FILL_HDR2, FILL_HDR, FILL_HDR2, FILL_HDR]):
        fs4[f"{c_}4"].fill = f_
    grid = [
        ("Purpose", ["Financial position at a date", "Financial performance for a period", "Cash movement for a period", "Equity movement for a period"]),
        ("Main items", ["Assets, liabilities, equity", "Revenue, expenses, OCI", "Operating, investing, financing flows", "Capital, profit, OCI, dividends"]),
        ("Formula", ["Assets - liabilities = equity", "Income - expenses = profit", "Opening cash + net cash flow = closing cash", "Opening equity + changes = closing equity"]),
        ("Answers", ["What does the business own and owe?", "Is the business profitable?", "Where did cash come from and go?", "Why did owners' equity change?"]),
        ("IFRS for SMEs", ["Section 4", "Section 5 (or Section 3.18 SIRE)", "Section 7", "Section 6"]),
    ]
    r = 5
    for lab, vals in grid:
        w(fs4, f"B{r}", lab, bold=True, color=WHITE, fill=FILL_HDR)
        for i, v in enumerate(vals):
            w(fs4, f"{'CDEF'[i]}{r}", v, wrap=True, fill=PatternFill("solid", fgColor="EAF1FB") if i % 2 else FILL_PINK, border=BOX)
        fs4.row_dimensions[r].height = 30
        r += 1
    # infographic example (inputs) - row 11 onwards
    w(fs4, "B11", "A. Infographic example (inputs, NGN)", bold=True, color=NAVY)
    hdr(fs4, 12, ["Item", "Position", "Profit / loss", "Cash flows", "Equity"], col0=2)
    ex = [("First amount", [900000, 500000, 100000, 500000], ["Assets", "Income", "Opening cash", "Opening equity"]),
          ("Second amount", [300000, 350000, 80000, 150000], ["Liabilities", "Expenses", "Net cash flow", "Profit"]),
          ("Third amount", [None, None, None, 50000], ["", "", "", "Dividends"])]
    for i, (lab, vals, labs) in enumerate(ex):
        rr = 13 + i
        w(fs4, f"B{rr}", lab, bold=True)
        for j, v in enumerate(vals):
            col = "CDEF"[j]
            if v is not None:
                w(fs4, f"{col}{rr}", v, color=BLUE, fill=FILL_IN, fmt='#,##0')
                fs4[f"{col}{rr}"].comment = Comment(labs[j] + " - from the infographic (user-supplied image)", "Model")
    w(fs4, "B16", "Result (formula)", bold=True, fill=FILL_SUB)
    for col, f in zip("CDEF", ["=C13-C14", "=D13-D14", "=E13+E14", "=F13+F14-F15"]):
        w(fs4, f"{col}16", f, bold=True, fmt='#,##0', fill=FILL_SUB, border=TOPBOT)
    w(fs4, "B17", "Articulation", bold=True)
    w(fs4, "C17", '=IF(C16=F16,"SFP equity = SOCE closing equity","MISMATCH")', size=9)
    w(fs4, "D17", '=IF(D16=F14,"Profit flows into SOCE","MISMATCH")', size=9)
    w(fs4, "E17", '="Cash "&TEXT(E16,"#,##0")&" sits inside assets "&TEXT(C13,"#,##0")', size=9)
    w(fs4, "F17", '="Profit "&TEXT(F14,"#,##0")&" vs cash +"&TEXT(E14,"#,##0")&": profit is not cash"', size=9)

    w(fs4, "B19", '="B. Same formulas, live from this model - "&Cover!$C$8&" ("&Cover!$C$6&")"', bold=True, color=NAVY)
    hdr(fs4, 20, ["Item", "Position", "Profit / loss", "Cash flows", "Equity"], col0=2)
    live = [
        ("First amount", ["=SFP!D18", "=SCI!D7+SCI!D15+SCI!D16+SCI!D18", f"=SCF!D{S['open']}", "=SOCE!F14"],
         ["Total assets", "Revenue + other income + FV gain + finance income", "Opening cash", "Opening equity"]),
        ("Second amount", ["=SFP!D37", "=C21-SCI!D22", f"=SCF!D{S['net']}", "=SOCE!F17+SOCE!F18"],
         ["Total liabilities", "Total expenses incl. tax (income - profit)", "Net cash flow", "Total comprehensive income + share issues"]),
        ("Third amount", [None, None, None, "=-SOCE!F19"], ["", "", "", "Dividends"]),
    ]
    for i, (lab, fs_, labs) in enumerate(live):
        rr = 21 + i
        w(fs4, f"B{rr}", lab, bold=True)
        for j, f in enumerate(fs_):
            col = "CDEF"[j]
            if f:
                if j == 1 and i == 1:
                    f = "=D21-SCI!D22"
                w(fs4, f"{col}{rr}", f, fmt=NUM)
                fs4[f"{col}{rr}"].comment = Comment(labs[j], "Model")
    w(fs4, "B24", "Result (formula)", bold=True, fill=FILL_SUB)
    for col, f in zip("CDEF", ["=C21-C22", "=D21-D22", "=E21+E22", "=F21+F22-F23"]):
        w(fs4, f"{col}24", f, bold=True, fmt=NUM, fill=FILL_SUB, border=TOPBOT)
    w(fs4, "B25", "Agrees to statement", bold=True)
    w(fs4, "C25", "=SFP!D24", fmt=NUM)
    w(fs4, "D25", "=SCI!D22", fmt=NUM)
    w(fs4, "E25", "=SFP!D15", fmt=NUM)
    w(fs4, "F25", "=SOCE!F20", fmt=NUM)
    w(fs4, "B26", "Difference", bold=True)
    for col in "CDEF":
        w(fs4, f"{col}26", f"={col}24-{col}25", fmt=NUM)
    w(fs4, "B28", "C. How the statements link (articulation)", bold=True, color=NAVY)
    arts = [("Profit for the year (SCI) -> retained earnings (SOCE)", "=SCI!D22", "=SOCE!E15"),
            ("OCI (SCI) -> revaluation surplus (SOCE)", "=SCI!D29", "=SOCE!D16"),
            ("Closing equity (SOCE) -> total equity (SFP)", "=SOCE!F20", "=SFP!D24"),
            ("Closing cash (SCF) -> cash (SFP)", f"=SCF!D{S['close']}", "=SFP!D15"),
            ("Profit before tax (SCI) -> start of SCF", "=SCI!D20", f"=SCF!D{S['pbt']}")]
    hdr(fs4, 29, ["Link", "From", "To", "Difference", ""], col0=3)
    for i, (lab, a_, b_) in enumerate(arts):
        rr = 30 + i
        w(fs4, f"C{rr}", lab, size=9)
        w(fs4, f"D{rr}", a_, fmt=NUM)
        w(fs4, f"E{rr}", b_, fmt=NUM)
        w(fs4, f"F{rr}", f"=D{rr}-E{rr}", fmt=NUM)
    w(fs4, "B36", "IN SIMPLE WORDS", bold=True, color=MAROON)
    w(fs4, "B37", "Position shows what you have. Profit or loss shows what you earned. Cash flows show cash movement. Changes in equity show how ownership interest changed. Notes explain all four.",
      wrap=True)
    fs4.merge_cells("B37:F38")

    # ======================================================== Checks
    ck = wb.create_sheet("Checks")
    ck.sheet_view.showGridLines = False
    w(ck, "B1", "Control checks - all must read OK before issue", bold=True, size=14, color=NAVY)
    back(ck, "F1")
    widths(ck, {"A": 4, "B": 66, "C": 22, "D": 12})
    w(ck, "B4", "OVERALL STATUS", bold=True, size=12)
    hdr(ck, 6, ["#", "Check", "Difference", "Status"])
    checks = [
        ("TB_CY balances (Dr = Cr)", "=TB_CY!C3-TB_CY!D3"),
        ("TB_PY balances (Dr = Cr)", "=TB_PY!C3-TB_PY!D3"),
        ("TB_OPEN balances (Dr = Cr)", "=TB_OPEN!C3-TB_OPEN!D3"),
        ("AJE balance (Dr = Cr)", "=AJE!D3-AJE!E3"),
        ("Accounts not mapped (count)", '=COUNTIF(TB_CY!E6:E399,"NOT MAPPED")+COUNTIF(TB_PY!E6:E399,"NOT MAPPED")+COUNTIF(TB_OPEN!E6:E399,"NOT MAPPED")+COUNTIF(AJE!C6:C199,"NOT MAPPED")'),
        ("Invalid line codes in COA_Map (count)", f'=COUNTIF(COA_Map!D{COA0}:D{COA1},"INVALID CODE")'),
        ("Expense accounts without a nature (count)", f'=COUNTIFS(WTB!D{WTB0}:D{WTB1},"PL",WTB!C{WTB0}:C{WTB1},"COS",WTB!M{WTB0}:M{WTB1},"")+COUNTIFS(WTB!C{WTB0}:C{WTB1},"DIST",WTB!M{WTB0}:M{WTB1},"")+COUNTIFS(WTB!C{WTB0}:C{WTB1},"ADMIN",WTB!M{WTB0}:M{WTB1},"")'),
        ("All CY TB debits captured in WTB", f'=TB_CY!C3-SUMIF(WTB!H{WTB0}:H{WTB1},">0")'),
        ("Adjusted WTB nets to zero", "=WTB!K4"),
        ("SFP balances - CY", "=SFP!D40"),
        ("SFP balances - PY", "=SFP!E40"),
        ("SFP balances - opening", "=SFP!F40"),
        ("SCF closing cash = SFP cash (CY)", f"=SCF!D{S['diff']}"),
        ("SCF closing cash = SFP cash (PY)", f"=SCF!E{S['diff']}"),
        ("SOCE CY opening = TB opening balances", "=ABS(SOCE!D23)+ABS(SOCE!E24)"),
        ("Profit per SCI = net P&L accounts in WTB (CY)", f'=SCI!D22+SUMIFS(WTB!K{WTB0}:K{WTB1},WTB!D{WTB0}:D{WTB1},"PL")'),
        ("Profit per SCI = net P&L accounts in WTB (PY)", f'=SCI!E22+SUMIFS(WTB!G{WTB0}:G{WTB1},WTB!D{WTB0}:D{WTB1},"PL")'),
        ("Expenses by function = by nature (CY + PY)", "=ABS(SCI!D34)+ABS(SCI!E34)"),
        ("Note 4 sub-classifications agree to SFP", ("=" + ("+".join(f"ABS(Notes!C{r})+ABS(Notes!D{r})" for r in n4) or "0"))),
        ("Note 6 expense analysis agrees to SCI", f"=SUMPRODUCT(ABS(Notes!C{NOTE6_DIFF}:G{NOTE6_DIFF}))"),
        ("Note 7 PPE reconciliation agrees to SFP", f"=ABS(Notes!C{NOTE7_CHK})+ABS(Notes!D{NOTE7_CHK})"),
        ("Note 11 borrowings reconciliation agrees", f"=ABS(Notes!C{NOTE11_CHK})+ABS(Notes!D{NOTE11_CHK})"),
        ("Deferred tax roll-forward (CY + PY)", f"=ABS(CF_Workings!C{CW['dt_chk']})+ABS(CF_Workings!D{CW['dt_chk']})"),
        ("Investment property roll-forward (CY + PY)", f"=ABS(CF_Workings!C{CW['ip_chk']})+ABS(CF_Workings!D{CW['ip_chk']})"),
        ("SIRE retained earnings = SOCE", "=ABS(SIRE!D19)+ABS(SIRE!E19)"),
        ("Four-statement formulas agree to statements", "=SUMPRODUCT(ABS(Four_Statements!C26:F26))"),
        ("Infographic example articulates (SFP equity = SOCE equity)", "=Four_Statements!C16-Four_Statements!F16"),
        ("Statement links (SCI->SOCE->SFP, SCF->SFP)", "=SUMPRODUCT(ABS(Four_Statements!F30:F34))"),
    ]
    for i, (lab, f) in enumerate(checks):
        r = 7 + i
        w(ck, f"A{r}", i + 1, h="center")
        w(ck, f"B{r}", lab)
        w(ck, f"C{r}", f, fmt=NUM)
        w(ck, f"D{r}", f'=IF(ABS(C{r})<Cover!$C$19,"OK","ERROR")', bold=True, h="center")
    last = 7 + len(checks) - 1
    w(ck, "C4", f'=IF(COUNTIF(D7:D{last},"OK")={len(checks)},"ALL CHECKS OK","ERRORS - REVIEW")', bold=True, h="center")
    w(ck, "B5", f'=COUNTIF(D7:D{last},"OK")&" of {len(checks)} checks passed"', italic=True, color=GREY)
    green, red = PatternFill("solid", fgColor="C6EFCE"), PatternFill("solid", fgColor="FFC7CE")
    for ws_, rng in ((ck, f"D7:D{last}"), (ck, "C4"), (cv, "C21")):
        tl = rng.split(":")[0]
        ws_.conditional_formatting.add(rng, FormulaRule(formula=[f'ISNUMBER(SEARCH("OK",{tl}))'], fill=green))
        ws_.conditional_formatting.add(rng, FormulaRule(formula=[f'NOT(ISNUMBER(SEARCH("OK",{tl})))'], fill=red))

    # ======================================================== Governance (roles, 3E checklist, register, sign-off)
    crow = {lab: 7 + i for i, (lab, _) in enumerate(checks)}

    def chk(*labels):  # auto-evidence from Checks rows
        parts = ",".join(f'Checks!D{crow[l]}="OK"' for l in labels)
        return f'=IF(AND({parts}),"OK","CHECK")'

    build_governance(wb, cv, chk)

    # ======================================================== order, tabs, print
    order = ["Cover", "TB_CY", "TB_PY", "TB_OPEN", "COA_Map", "AJE", "WTB", "FS_Lines", "SFP", "SCI", "SOCE", "SIRE",
             "SCF", "CF_Workings", "Notes", "Four_Statements", "Checks", "Governance"]
    tabs = {"Cover": NAVY, "TB_CY": BLUE, "TB_PY": BLUE, "TB_OPEN": BLUE, "COA_Map": BLUE, "AJE": BLUE, "WTB": GREY,
            "FS_Lines": GREY, "CF_Workings": GREY, "SFP": "00B050", "SCI": "00B050", "SOCE": "00B050", "SIRE": "92D050",
            "SCF": "00B050", "Notes": "00B050", "Four_Statements": MAROON, "Checks": "C00000", "Governance": "7030A0"}
    wb._sheets = [wb[n] for n in order]
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = tabs[ws.title]
        ws.page_setup.orientation = "portrait" if ws.title in ("SFP", "SCI", "SOCE", "SCF", "Notes", "SIRE") else "landscape"
        ws.page_setup.fitToWidth = 1
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToHeight = 0
    return wb


GOV_STATUS = "Governance!$C$4"   # fixed address used by DRAFT banners and the Cover
GOV_APPROVER, GOV_APPROVE_DATE = "Governance!$C$9", "Governance!$D$9"

# (section, requirement, where in workbook, auto-evidence check labels or None)
CHECKLIST = [
    ("3.2-3.3", "Explicit and unreserved statement of compliance with the Standard in the notes", "Notes 1", None),
    ("3.8-3.9", "Going concern assessed for at least 12 months; material uncertainties disclosed", "Notes 2", None),
    ("3.14", "Comparative information for all amounts (and narrative where relevant)", "All statements",
     ("SFP balances - PY", "SCF closing cash = SFP cash (PY)")),
    ("3.17", "Complete set: SFP, SCI (or IS + SCI), SOCE, SCF, notes", "SFP, SCI, SOCE, SCF, Notes",
     ("SFP balances - CY", "Profit per SCI = net P&L accounts in WTB (CY)")),
    ("3.18 / 6.4", "SIRE presented only if eligible (no OCI or other equity movements)", "SIRE!B4", None),
    ("3.20-3.24", "Identification: entity, period, currency, rounding level", "Cover C5:C8, headings", None),
    ("4.2-4.3", "Minimum SFP line items present where material; additional lines where relevant", "SFP", None),
    ("4.4-4.8", "Current / non-current classification correct (deferred tax non-current)", "SFP", None),
    ("4.11", "Sub-classifications presented", "Notes 4", ("Note 4 sub-classifications agree to SFP",)),
    ("4.12", "Share capital: number, par value, reconciliation of shares, reserves described", "Notes 15", None),
    ("5.2 / 5.4", "OCI items correctly identified; tax on OCI presented", "SCI rows 24-30", ("Deferred tax roll-forward (CY + PY)",)),
    ("5.5", "Minimum SCI line items: revenue, finance costs, tax, profit, each OCI item, TCI", "SCI", None),
    ("5.10", "No items presented as extraordinary", "SCI", None),
    ("5.11", "Expenses analysed by nature or function, applied consistently", "Cover C12, SCI, Notes 6",
     ("Expenses by function = by nature (CY + PY)", "Note 6 expense analysis agrees to SCI")),
    ("6.3", "SOCE reconciles each component; agrees to SCI and SFP", "SOCE",
     ("SOCE CY opening = TB opening balances", "Statement links (SCI->SOCE->SFP, SCF->SFP)")),
    ("7.14-7.16", "Interest and dividend classification consistent with prior period", "Cover C14:C16", None),
    ("7.17", "Income tax paid in operating unless specifically identified", "SCF", None),
    ("7.18", "Non-cash investing and financing transactions excluded and disclosed", "SCF, Notes", None),
    ("7.20-7.21", "Cash components reconciled to SFP; restricted cash disclosed", "SCF",
     ("SCF closing cash = SFP cash (CY)",)),
    ("Section 7 (3E)", "Supplier finance arrangements / financing liabilities disclosures considered", "Notes 11",
     ("Note 11 borrowings reconciliation agrees",)),
    ("8.5-8.7", "Material accounting policy information, judgements and estimation uncertainty", "Notes 3", None),
    ("11", "Financial instruments: classification and impairment of receivables supported", "Notes 10", None),
    ("12 / 16 / 17", "Fair values (investment property, revalued land) supported by valuation evidence", "Notes 7, 9",
     ("Investment property roll-forward (CY + PY)", "Note 7 PPE reconciliation agrees to SFP")),
    ("20", "Lease classification; operating lease commitments disclosed", "Notes 16", None),
    ("23", "Revenue: five-step model applied; disaggregation; contract balances", "Notes 5", None),
    ("29", "Current and deferred tax; tax reconciliation; tax on OCI", "Notes 14", ("Deferred tax roll-forward (CY + PY)",)),
    ("32", "Events after the reporting period; date of authorisation and who authorised", "Notes 17", None),
    ("33", "Related parties and key management personnel compensation", "Notes 17", None),
    ("35 / transition", "First application of the Third Edition: transition provisions applied and disclosed", "Notes 1-3", None),
    ("AI governance", "Every AI-drafted caption, policy text and Section citation verified against the official Standard",
     "All sheets", None),
    ("Data integrity", "TB agrees to the general ledger; all model checks OK", "TB sheets, Checks",
     ("TB_CY balances (Dr = Cr)", "Accounts not mapped (count)", "Adjusted WTB nets to zero")),
]

# (area, judgement/assumption, section, source)
REGISTER = [
    ("Mapping", "Each ledger account mapped to an FS line, nature and sub-classification by substance", "4.11 / 5.11", "AI-proposed"),
    ("Cash flows", "No disposals of PPE or intangibles in either year (capex derived from NBV movement)", "7.10", "AI-proposed"),
    ("Cash flows", "Interest paid equals finance cost (no accrued interest); interest received equals finance income", "7.14", "AI-proposed"),
    ("Cash flows", "Dividends declared were paid in the same year", "7.16", "AI-proposed"),
    ("Presentation", "Classification policies on Cover C12:C16 are the entity's chosen, consistently applied policies", "5.11 / 7.14-7.16", "AI-proposed"),
    ("Measurement", "Investment property fair value is reliably measurable without undue cost or effort", "16", "AI-proposed"),
    ("Measurement", "Land carried under the revaluation model; whole class revalued; valuer independent", "17", "AI-proposed"),
    ("Measurement", "Impairment allowance on receivables adequate per aged review", "11", "AI-proposed"),
    ("Revenue", "Goods recognised at a point in time; services over time; advance billings are contract liabilities", "23", "AI-proposed"),
    ("Tax", "Current tax per tax computation; deferred tax at statutory rate on timing differences", "29", "AI-proposed"),
    ("Standard", "Third Edition requirements cited in the workbook were drafted by AI and need checking against the official text", "All", "AI-proposed"),
]

ROLES = [
    ("AI assistant (e.g. Claude)", "Drafts the workbook, formulas, mapping proposals, AJE support and note text; runs the checks; lists every judgement it made in the register.",
     "Does not: claim compliance, tick checklist or register items, enter names or dates in sign-off, or invent missing facts."),
    ("Preparer (accountant)", "Owns the TB, mapping and AJEs; completes [complete] notes; ticks the Preparer column of the checklist with evidence.",
     "Accountable for data completeness and accuracy."),
    ("Reviewer (finance manager / senior)", "Challenges judgements and assumptions; verifies IFRS for SMEs 3E requirements against the Standard; clears queries.",
     "Accountable for technical compliance review; independent of preparation."),
    ("Approver (directors / management)", "Takes responsibility for the financial statements and the compliance statement (3.3); authorises them for issue (32.9).",
     "Accountable for the financial statements."),
    ("External auditor (if any)", "Independent opinion under ISAs; not part of the entity's governance and does not prepare or approve.",
     "Independent - informed, not responsible for preparation."),
]


def build_governance(wb, cv, chk):
    """Roles & responsibilities, 3E compliance checklist, judgements register, sign-off and issue gate."""
    g = wb.create_sheet("Governance")
    g.sheet_view.showGridLines = False
    widths(g, {"A": 5, "B": 30, "C": 58, "D": 26, "E": 14, "F": 13, "G": 13, "H": 34, "I": 10})
    w(g, "A1", "Governance - roles, IFRS for SMEs 3E compliance review and sign-off", bold=True, size=14, color=NAVY)
    w(g, "A2", "AI builds the model; people are responsible for getting it right (Prompt -> Review -> Govern). Only the named humans may complete the yellow status and sign-off cells.",
      italic=True, color=MAROON, size=9)
    back(g, "H1")
    w(g, "B4", "ISSUE STATUS", bold=True, size=12)
    # C4 status formula written after the tables (needs ranges)
    hdr(g, 6, ["", "Sign-off", "Name", "Date", "Responsibility confirmed"], col0=1)
    signs = [("Prepared by", "Preparer: TB, mapping, AJEs and notes complete and supported"),
             ("Reviewed by", "Reviewer: checklist and register reviewed; queries cleared"),
             ("Approved for issue by", "Approver: responsible for the FS and compliance statement (3.3); authorised for issue (32.9)")]
    for i, (role, resp) in enumerate(signs):
        r = 7 + i
        w(g, f"B{r}", role, bold=True)
        w(g, f"C{r}", None, color=BLUE, fill=FILL_IN)
        w(g, f"D{r}", None, color=BLUE, fill=FILL_IN, fmt="dd-mmm-yyyy")
        w(g, f"E{r}", resp, size=8, wrap=True)
        g.merge_cells(f"E{r}:H{r}")
        g.row_dimensions[r].height = 24
    w(g, "B10", "Reviewer must differ from preparer:", italic=True, size=9)
    w(g, "C10", '=IF(OR(C7="",C8=""),"pending",IF(C7=C8,"NOT INDEPENDENT","OK"))', size=9)

    # Roles
    w(g, "A12", "A. Roles and responsibilities (RACI)", bold=True, color=NAVY)
    hdr(g, 13, ["", "Role", "Responsible for", "Boundary / accountability"], col0=1)
    for i, (role, does, limit) in enumerate(ROLES):
        r = 14 + i
        w(g, f"B{r}", role, bold=True, wrap=True)
        w(g, f"C{r}", does, size=9, wrap=True)
        w(g, f"D{r}", limit, size=9, wrap=True)
        g.merge_cells(f"D{r}:H{r}")
        g.row_dimensions[r].height = 38

    # Checklist
    c0 = 14 + len(ROLES) + 2
    w(g, f"A{c0}", "B. IFRS for SMEs (Third Edition) presentation compliance checklist", bold=True, color=NAVY)
    w(g, f"C{c0}", "Auto evidence comes from Checks; a person must still tick Preparer (Done/N/A) and Reviewer (Agreed/N/A).",
      italic=True, size=8, color=GREY)
    hdr(g, c0 + 1, ["#", "Section", "Requirement", "Where in workbook", "Auto evidence", "Preparer", "Reviewer", "Comment / evidence ref", "Complete?"])
    dvp = DataValidation(type="list", formula1='"Done,N/A,Open"', allow_blank=True)
    dvr = DataValidation(type="list", formula1='"Agreed,Query,N/A"', allow_blank=True)
    g.add_data_validation(dvp)
    g.add_data_validation(dvr)
    first = c0 + 2
    for i, (sec, req, where, auto) in enumerate(CHECKLIST):
        r = first + i
        w(g, f"A{r}", i + 1, h="center")
        w(g, f"B{r}", sec, bold=True)
        w(g, f"C{r}", req, size=9, wrap=True)
        w(g, f"D{r}", where, size=9, wrap=True)
        w(g, f"E{r}", chk(*auto) if auto else "Manual", h="center", size=9)
        w(g, f"F{r}", None, color=BLUE, fill=FILL_IN, h="center")
        w(g, f"G{r}", None, color=BLUE, fill=FILL_IN, h="center")
        w(g, f"H{r}", None, color=BLUE, size=9)
        w(g, f"I{r}", f'=IF(AND(E{r}<>"CHECK",OR(F{r}="Done",F{r}="N/A"),OR(G{r}="Agreed",G{r}="N/A")),"Yes","No")', h="center")
        dvp.add(f"F{r}")
        dvr.add(f"G{r}")
        g.row_dimensions[r].height = 26
    last = first + len(CHECKLIST) - 1

    # Register
    r0 = last + 3
    w(g, f"A{r0}", "C. Judgements and assumptions register (Sections 8.6-8.7) - AI-proposed items need a human conclusion", bold=True, color=NAVY)
    hdr(g, r0 + 1, ["#", "Area", "Judgement / assumption", "Section", "Source", "Owner", "Conclusion", "Reviewer comment", "Cleared?"])
    dvc = DataValidation(type="list", formula1='"Accepted,Revise,Open"', allow_blank=True)
    dvs = DataValidation(type="list", formula1='"AI-proposed,Preparer,Management"', allow_blank=True)
    g.add_data_validation(dvc)
    g.add_data_validation(dvs)
    rf = r0 + 2
    n_reg = len(REGISTER) + 4  # spare rows for new judgements
    for i in range(n_reg):
        r = rf + i
        w(g, f"A{r}", i + 1, h="center")
        if i < len(REGISTER):
            area, txt, sec, src = REGISTER[i]
            w(g, f"B{r}", area, bold=True)
            w(g, f"C{r}", txt, size=9, wrap=True)
            w(g, f"D{r}", sec, size=9)
            w(g, f"E{r}", src, size=9, color=BLUE)
        else:
            for col in "BCDE":
                w(g, f"{col}{r}", None, color=BLUE, size=9)
        w(g, f"F{r}", None, color=BLUE, fill=FILL_IN, size=9)
        w(g, f"G{r}", None, color=BLUE, fill=FILL_IN, h="center")
        w(g, f"H{r}", None, color=BLUE, size=9)
        w(g, f"I{r}", f'=IF(C{r}="","",IF(AND(G{r}="Accepted",F{r}<>""),"Yes","No"))', h="center")
        dvc.add(f"G{r}")
        dvs.add(f"E{r}")
        g.row_dimensions[r].height = 26
    rl = rf + n_reg - 1

    # Gate
    gate = (f'=IF(AND(Checks!$C$4="ALL CHECKS OK",COUNTIF(I{first}:I{last},"No")=0,COUNTIF(I{rf}:I{rl},"No")=0,'
            f'COUNTA(C7:C9)=3,COUNT(D7:D9)=3,C10="OK"),"READY FOR ISSUE",'
            f'"DRAFT - "&IF(Checks!$C$4="ALL CHECKS OK","","model checks failing; ")&IF(C10="NOT INDEPENDENT","reviewer not independent of preparer; ","")'
            f'&COUNTIF(I{first}:I{last},"No")&" checklist items open; "&COUNTIF(I{rf}:I{rl},"No")&" judgements not cleared; "'
            f'&(3-MIN(COUNTA(C7:C9),COUNT(D7:D9)))&" sign-offs missing")')
    w(g, "C4", gate, bold=True)
    g.merge_cells("C4:H4")
    w(g, "B5", f'=COUNTIF(I{first}:I{last},"Yes")&" of {len(CHECKLIST)} checklist items complete"', italic=True, size=9, color=GREY)
    green, red = PatternFill("solid", fgColor="C6EFCE"), PatternFill("solid", fgColor="FFC7CE")
    for ws_, rng in ((g, "C4"), (cv, "C25")):
        tl = rng.split(":")[0]
        ws_.conditional_formatting.add(rng, FormulaRule(formula=[f'{tl}="READY FOR ISSUE"'], fill=green))
        ws_.conditional_formatting.add(rng, FormulaRule(formula=[f'{tl}<>"READY FOR ISSUE"'], fill=red))
    for rng in (f"I{first}:I{last}", f"I{rf}:I{rl}"):
        tl = rng.split(":")[0]
        g.conditional_formatting.add(rng, FormulaRule(formula=[f'{tl}="Yes"'], fill=green))
        g.conditional_formatting.add(rng, FormulaRule(formula=[f'{tl}="No"'], fill=red))
    for rng in (f"E{first}:E{last}",):
        g.conditional_formatting.add(rng, FormulaRule(formula=[f'E{first}="CHECK"'], fill=red))
    g.freeze_panes = "A7"

    # Cover + DRAFT banners on every presented statement
    w(cv, "B25", "ISSUE STATUS (Governance sheet)", bold=True, color=NAVY)
    c = w(cv, "C25", f"={GOV_STATUS}", bold=True)
    c.hyperlink = "#'Governance'!A1"
    banner = f'=IF({GOV_STATUS}="READY FOR ISSUE","","DRAFT - subject to review and approval (see Governance)")'
    for sh, ref in (("SFP", "A4"), ("SCI", "A4"), ("SOCE", "A4"), ("SCF", "A4"), ("Notes", "A4"), ("SIRE", "A5")):
        w(wb[sh], ref, banner, bold=True, color="C00000", size=9)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tb", default=os.path.join(ASSETS, "example_tb.csv"))
    p.add_argument("--aje", default=os.path.join(ASSETS, "example_aje.csv"))
    p.add_argument("--out", required=True)
    p.add_argument("--entity", default="Illustrative SME Co., Ltd (fictional)")
    p.add_argument("--currency", default="USD")
    p.add_argument("--cy", type=int, default=2027)
    p.add_argument("--framework", default="IFRS for SMEs Accounting Standard (Third Edition, 2025)")
    p.add_argument("--tax-rate", type=float, default=0.20)
    p.add_argument("--shares", type=int, default=500000)
    a = p.parse_args()
    tb, aje = load(a.tb, a.aje if a.aje.lower() != "none" else None)
    wb = build(tb, aje, a)
    wb.save(a.out)
    print("saved", a.out)
    print("python cross-check:", verify(tb, aje))


if __name__ == "__main__":
    main()
