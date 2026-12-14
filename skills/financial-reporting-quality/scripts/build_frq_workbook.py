"""Build a financial reporting quality (FRQ) evaluation workbook in Excel.

Input: a CSV in long format - item,label,<year1>,<year2>,... (2 to 6 years, oldest first),
amounts in one currency, positive numbers for expenses (see references/workbook-spec.md).
Blank cells are allowed (e.g. no cash flow statement for the first year): every
metric that needs them shows "n/a" instead of a misleading number.

Output sheets (all figures are live formulas):
  Cover       - entity, period, status of the review gate
  Inputs      - the CSV figures (blue = input) with a completeness count
  Ratios      - accruals measures (balance-sheet, cash-flow, Sloan), quality ratios,
                Beneish M-score components
  Flags       - red-flag rules by area with editable thresholds, RED / ok / n/a by year
  Discretion  - accounting discretion and disclosure checklist (answered by a person)
  Conclusion  - flag counts by area, reviewer conclusion, sign-off and DRAFT gate

    python build_frq_workbook.py --input data.csv --out FRQ.xlsx --entity "X Co" --currency USD --tax-rate 0.20
"""
import argparse
import csv
import os

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
F = "Arial"
NUM = '#,##0;(#,##0);"-"'
PCT = '0.0%;(0.0%);"-"'
X2 = '0.00;(0.00);"-"'
DAYS = '0.0;(0.0);"-"'
BLUE, GREEN, GREY, NAVY, RED, WHITE = "0000FF", "008000", "808080", "1F3864", "C00000", "FFFFFF"
F_HDR = PatternFill("solid", fgColor=NAVY)
F_IN = PatternFill("solid", fgColor="FFFF99")
F_OK = PatternFill("solid", fgColor="C6EFCE")
F_BAD = PatternFill("solid", fgColor="FFC7CE")
F_AMB = PatternFill("solid", fgColor="FCE4D6")
F_SEC = PatternFill("solid", fgColor="DDEBF7")
TOP = Border(top=Side(style="thin", color="808080"))

REQUIRED = ["revenue", "cogs", "sga", "depreciation", "amortisation", "pbt", "tax", "net_income", "cfo", "cfi", "capex",
            "trade_receivables", "contract_assets", "inventory", "current_assets", "ppe_net", "lt_investments", "total_assets",
            "cash", "st_investments", "trade_payables", "current_liabilities", "lt_debt", "total_debt", "total_liabilities"]


def w(ws, ref, v, bold=False, color=None, size=10, fill=None, fmt=None, h=None, italic=False, wrap=False, border=None):
    c = ws[ref]
    c.value = v
    if color is None:
        color = GREEN if (isinstance(v, str) and v.startswith("=") and "!" in v) else "000000"
    c.font = Font(name=F, bold=bold, color=color, size=size, italic=italic)
    if fill:
        c.fill = fill
    if fmt:
        c.number_format = fmt
    if h or wrap:
        c.alignment = Alignment(horizontal=h, wrap_text=wrap, vertical="top" if wrap else "center")
    if border:
        c.border = border
    return c


def hdr(ws, row, labels, col0=1):
    for i, lab in enumerate(labels):
        c = ws.cell(row=row, column=col0 + i, value=lab)
        c.font = Font(name=F, bold=True, color=WHITE, size=9)
        c.fill = F_HDR
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    years = [int(y) for y in rows[0][2:]]
    data = {}
    for r in rows[1:]:
        if not r or not r[0].strip():
            continue
        vals = [float(x.replace(",", "")) if x.strip() not in ("", "n/a") else None for x in r[2:]]
        data[r[0].strip()] = (r[1].strip(), vals)
    missing = [k for k in REQUIRED if k not in data]
    if missing:
        raise SystemExit(f"Input CSV lacks required items: {', '.join(missing)} (leave values blank if unknown, but keep the rows)")
    if not 2 <= len(years) <= 6:
        raise SystemExit("Provide between 2 and 6 years, oldest first")
    return years, data


# ---------------------------------------------------------------- metric definitions
# Each metric: key, label, format, needs_prior, builder(v, p) -> excel expression (without '=')
#   v(item) = current-year Inputs cell; p(item) = prior-year Inputs cell; r(key) = current Ratios cell; rp(key) prior Ratios cell
def metrics():
    m = []

    def add(sec, key, label, fmt, prior, fn, note=""):
        m.append((sec, key, label, fmt, prior, fn, note))

    S1 = "A. Aggregate accruals (accrual component of earnings)"
    add(S1, "noa", "Net operating assets (NOA) = (total assets - cash - ST investments) - (total liabilities - total debt)", NUM, False,
        lambda v, p, r, rp: f"({v('total_assets')}-{v('cash')}-{v('st_investments')})-({v('total_liabilities')}-{v('total_debt')})",
        "Operating assets less operating liabilities")
    add(S1, "bs_accr", "Balance-sheet aggregate accruals = NOA - prior NOA", NUM, True, lambda v, p, r, rp: f"{r('noa')}-{rp('noa')}")
    add(S1, "bs_ratio", "Balance-sheet accruals ratio = accruals / average NOA", PCT, True,
        lambda v, p, r, rp: f"{r('bs_accr')}/AVERAGE({r('noa')},{rp('noa')})", "Higher = larger accrual component = lower persistence")
    add(S1, "cf_accr", "Cash-flow aggregate accruals = net income - (CFO + CFI)", NUM, False,
        lambda v, p, r, rp: f"{v('net_income')}-({v('cfo')}+{v('cfi')})")
    add(S1, "cf_ratio", "Cash-flow accruals ratio = accruals / average NOA", PCT, True,
        lambda v, p, r, rp: f"{r('cf_accr')}/AVERAGE({r('noa')},{rp('noa')})")
    add(S1, "sloan", "Sloan accruals = (net income - CFO) / average total assets", PCT, True,
        lambda v, p, r, rp: f"({v('net_income')}-{v('cfo')})/AVERAGE({v('total_assets')},{p('total_assets')})")
    add(S1, "cfo_ni", "Cash conversion = CFO / net income (x)", X2, False, lambda v, p, r, rp: f"{v('cfo')}/{v('net_income')}")

    S2 = "B. Revenue quality"
    add(S2, "rev_g", "Revenue growth", PCT, True, lambda v, p, r, rp: f"{v('revenue')}/{p('revenue')}-1")
    add(S2, "rec_g", "Trade receivables growth", PCT, True, lambda v, p, r, rp: f"{v('trade_receivables')}/{p('trade_receivables')}-1")
    add(S2, "rec_gap", "Receivables growth less revenue growth (percentage points)", PCT, True, lambda v, p, r, rp: f"{r('rec_g')}-{r('rev_g')}")
    add(S2, "dso", "Days sales outstanding = trade receivables / revenue x 365", DAYS, False, lambda v, p, r, rp: f"{v('trade_receivables')}/{v('revenue')}*365")
    add(S2, "dso_ch", "Change in DSO (%)", PCT, True, lambda v, p, r, rp: f"{r('dso')}/{rp('dso')}-1")
    add(S2, "ca_rev", "Contract assets / revenue", PCT, False, lambda v, p, r, rp: f"{v('contract_assets')}/{v('revenue')}")
    add(S2, "ca_ch", "Change in contract assets / revenue (pp)", PCT, True, lambda v, p, r, rp: f"{r('ca_rev')}-{rp('ca_rev')}")
    add(S2, "gm", "Gross margin", PCT, False, lambda v, p, r, rp: f"1-{v('cogs')}/{v('revenue')}")

    S3 = "C. Expense recognition"
    add(S3, "dep_rate", "Depreciation / opening PPE (net)", PCT, True, lambda v, p, r, rp: f"{v('depreciation')}/{p('ppe_net')}")
    add(S3, "dep_ch", "Change in depreciation rate (%)", PCT, True, lambda v, p, r, rp: f"{r('dep_rate')}/{rp('dep_rate')}-1")
    add(S3, "capex_dep", "Capital expenditure / depreciation (x)", X2, False, lambda v, p, r, rp: f"{v('capex')}/{v('depreciation')}")
    add(S3, "sga_rev", "SG&A / revenue", PCT, False, lambda v, p, r, rp: f"{v('sga')}/{v('revenue')}")
    add(S3, "sga_ch", "Change in SG&A / revenue (pp)", PCT, True, lambda v, p, r, rp: f"{r('sga_rev')}-{rp('sga_rev')}")
    add(S3, "etr", "Effective tax rate = tax / PBT", PCT, False, lambda v, p, r, rp: f"{v('tax')}/{v('pbt')}")
    add(S3, "etr_gap", "Effective rate less statutory rate (pp)", PCT, False, lambda v, p, r, rp: f"{r('etr')}-Cover!$C$9")

    S4 = "D. Balance sheet"
    add(S4, "dio", "Days inventory outstanding = inventory / cost of sales x 365", DAYS, False, lambda v, p, r, rp: f"{v('inventory')}/{v('cogs')}*365")
    add(S4, "dio_ch", "Change in DIO (%)", PCT, True, lambda v, p, r, rp: f"{r('dio')}/{rp('dio')}-1")
    add(S4, "soft", "Soft assets = (total assets - PPE - cash - ST investments) / total assets", PCT, False,
        lambda v, p, r, rp: f"({v('total_assets')}-{v('ppe_net')}-{v('cash')}-{v('st_investments')})/{v('total_assets')}")
    add(S4, "soft_ch", "Change in soft assets ratio (pp)", PCT, True, lambda v, p, r, rp: f"{r('soft')}-{rp('soft')}")
    add(S4, "lev", "Total debt / total assets", PCT, False, lambda v, p, r, rp: f"{v('total_debt')}/{v('total_assets')}")

    S5 = "E. Cash flow"
    add(S5, "dpo", "Days payables outstanding = trade payables / cost of sales x 365", DAYS, False, lambda v, p, r, rp: f"{v('trade_payables')}/{v('cogs')}*365")
    add(S5, "dpo_ch", "Change in DPO (%)", PCT, True, lambda v, p, r, rp: f"{r('dpo')}/{rp('dpo')}-1")
    add(S5, "ccc", "Cash conversion cycle = DSO + DIO - DPO (days)", DAYS, False, lambda v, p, r, rp: f"{r('dso')}+{r('dio')}-{r('dpo')}")
    add(S5, "fcf", "Free cash flow = CFO - capex", NUM, False, lambda v, p, r, rp: f"{v('cfo')}-{v('capex')}")

    S6 = "F. Beneish M-score (8-variable model; manipulation-likelihood screen, not proof)"
    add(S6, "dsri", "DSRI - days sales in receivables index", X2, True,
        lambda v, p, r, rp: f"({v('trade_receivables')}/{v('revenue')})/({p('trade_receivables')}/{p('revenue')})")
    add(S6, "gmi", "GMI - gross margin index (prior / current)", X2, True, lambda v, p, r, rp: f"{rp('gm')}/{r('gm')}")
    add(S6, "aqi", "AQI - asset quality index", X2, True,
        lambda v, p, r, rp: f"(1-({v('current_assets')}+{v('ppe_net')}+{v('lt_investments')})/{v('total_assets')})/(1-({p('current_assets')}+{p('ppe_net')}+{p('lt_investments')})/{p('total_assets')})")
    add(S6, "sgi", "SGI - sales growth index", X2, True, lambda v, p, r, rp: f"{v('revenue')}/{p('revenue')}")
    add(S6, "depi", "DEPI - depreciation index", X2, True,
        lambda v, p, r, rp: f"({p('depreciation')}/({p('depreciation')}+{p('ppe_net')}))/({v('depreciation')}/({v('depreciation')}+{v('ppe_net')}))")
    add(S6, "sgai", "SGAI - SG&A index", X2, True, lambda v, p, r, rp: f"({v('sga')}/{v('revenue')})/({p('sga')}/{p('revenue')})")
    add(S6, "lvgi", "LVGI - leverage index", X2, True,
        lambda v, p, r, rp: f"(({v('current_liabilities')}+{v('lt_debt')})/{v('total_assets')})/(({p('current_liabilities')}+{p('lt_debt')})/{p('total_assets')})")
    add(S6, "tata", "TATA - total accruals to total assets = (net income - CFO) / total assets", X2, False,
        lambda v, p, r, rp: f"({v('net_income')}-{v('cfo')})/{v('total_assets')}")
    add(S6, "mscore", "M-score = -4.84 + 0.920 DSRI + 0.528 GMI + 0.404 AQI + 0.892 SGI + 0.115 DEPI - 0.172 SGAI + 4.679 TATA - 0.327 LVGI", X2, True,
        lambda v, p, r, rp: f"-4.84+0.92*{r('dsri')}+0.528*{r('gmi')}+0.404*{r('aqi')}+0.892*{r('sgi')}+0.115*{r('depi')}-0.172*{r('sgai')}+4.679*{r('tata')}-0.327*{r('lvgi')}",
        "Beneish (1999). Above -1.78 = higher likelihood of manipulation in his sample")
    return m


# area, rule text, metric key, operator, default threshold, why it matters
FLAGS = [
    ("Revenue", "Receivables growing faster than revenue (gap above threshold)", "rec_gap", ">", 0.10, "Possible premature or fictitious revenue, weaker collection or channel stuffing"),
    ("Revenue", "DSO increased by more than threshold", "dso_ch", ">", 0.15, "Revenue recognised before cash is realisable; extended credit terms"),
    ("Revenue", "Contract assets / revenue rose by more than threshold", "ca_ch", ">", 0.01, "Aggressive progress measurement or unbilled revenue (Section 23 / IFRS 15)"),
    ("Revenue", "Beneish DSRI above threshold", "dsri", ">", 1.465, "Mean DSRI of manipulators in Beneish (1999)"),
    ("Expense", "Depreciation rate fell by more than threshold", "dep_ch", "<", -0.10, "Useful lives extended or residual values raised to cut expense"),
    ("Expense", "SG&A / revenue fell by more than threshold while revenue grew", "sga_ch", "<", -0.02, "Possible capitalisation or deferral of operating costs - check against revenue growth"),
    ("Expense", "Capex / depreciation above threshold", "capex_dep", ">", 2.0, "Heavy capitalisation - test whether repairs or operating costs are capitalised"),
    ("Expense", "Effective tax rate differs from statutory by more than threshold (absolute)", "etr_gap", "abs>", 0.05, "Unexplained tax items; deferred tax or uncertain tax treatments"),
    ("Balance sheet", "Balance-sheet accruals ratio above threshold", "bs_ratio", ">", 0.10, "Earnings driven by growth in operating assets rather than cash"),
    ("Balance sheet", "DIO increased by more than threshold", "dio_ch", ">", 0.15, "Obsolete stock not written down; overstated inventory or cost capitalised"),
    ("Balance sheet", "Soft-assets ratio increased by more than threshold", "soft_ch", ">", 0.05, "More assets dependent on management estimates"),
    ("Balance sheet", "Beneish AQI above threshold", "aqi", ">", 1.254, "Mean AQI of manipulators in Beneish (1999) - cost deferral"),
    ("Cash flow", "Cash conversion (CFO / net income) below threshold", "cfo_ni", "<", 0.80, "Profits not backed by operating cash"),
    ("Cash flow", "Cash-flow accruals ratio above threshold", "cf_ratio", ">", 0.10, "Large non-cash component of earnings"),
    ("Cash flow", "Sloan accruals above threshold", "sloan", ">", 0.10, "High accruals predict lower future earnings (Sloan 1996)"),
    ("Cash flow", "DPO increased by more than threshold", "dpo_ch", ">", 0.20, "CFO boosted by stretching payables or supplier finance - not sustainable"),
    ("Overall", "Beneish M-score above threshold", "mscore", ">", -1.78, "Screen only: false positives are common, e.g. for fast-growing entities"),
]

DISCRETION = [
    ("Concept", "Are the financial statements a faithful representation of operating performance and position (complete, neutral, free from error)?", "Section 2 / Conceptual Framework"),
    ("Concept", "Do management incentives exist (bonus on profit, covenants, IPO / financing, tax) that increase the risk of biased choices?", "ISA 240 fraud-risk factors"),
    ("Discretion", "Were accounting policies or estimates changed this year? Effect quantified and disclosed?", "Section 10 / IAS 8"),
    ("Discretion", "Are key estimates (useful lives, ECL / bad debts, inventory write-down, provisions, fair values) consistent with history and peers?", "Sections 8.7, 11, 13, 17, 21"),
    ("Revenue", "Is revenue recognised when control transfers (no bill-and-hold, side letters, unusual year-end sales, consignment)?", "Section 23 / IFRS 15"),
    ("Revenue", "Are variable consideration, rebates and returns estimated conservatively and constrained?", "Section 23.26-23.31"),
    ("Revenue", "Is principal-versus-agent presentation (gross vs net) supported?", "Section 23"),
    ("Expense", "Are costs capitalised (development, borrowing, PPE, contract costs) meeting the recognition criteria?", "Sections 17, 18, 23.68-23.76, 25"),
    ("Expense", "Are restructuring, impairment or 'one-off' charges genuinely non-recurring (no 'big bath')?", "Sections 21, 27"),
    ("Balance sheet", "Are impairment tests for receivables, inventory, goodwill and PPE performed with reasonable assumptions?", "Sections 11, 13, 27"),
    ("Balance sheet", "Are there off-balance-sheet obligations (guarantees, leases, special-purpose entities, supplier finance)?", "Sections 9, 20, 21, Section 7 disclosures"),
    ("Balance sheet", "Are related-party balances and transactions complete and at arm's length?", "Section 33"),
    ("Cash flow", "Are cash flows classified consistently (interest, dividends, tax; no operating items in investing or financing)?", "Section 7.14-7.17"),
    ("Cash flow", "Was CFO boosted by one-off working-capital actions (factoring, delayed payments, supplier finance)?", "Section 7"),
    ("Disclosure", "Are non-GAAP / management performance measures reconciled and not given more prominence than GAAP figures?", "IFRS 18 MPMs (full IFRS) / regulator guidance"),
    ("Disclosure", "Is the auditor's report unmodified, and were there auditor changes or late filings?", "ISA 700-705"),
]


def build(years, data, entity, currency, tax_rate, source):
    wb = Workbook()
    cv = wb.active
    cv.title = "Cover"
    ip, ra, fl, ds, co = (wb.create_sheet(n) for n in ("Inputs", "Ratios", "Flags", "Discretion", "Conclusion"))
    n = len(years)
    ycols = [get_column_letter(3 + i) for i in range(n)]       # C, D, ...
    for ws in wb.worksheets:
        ws.sheet_view.showGridLines = False

    # ---- Cover
    cv.column_dimensions["A"].width = 3
    cv.column_dimensions["B"].width = 34
    cv.column_dimensions["C"].width = 80
    w(cv, "B2", "Financial reporting quality evaluation", bold=True, size=15, color=NAVY)
    w(cv, "B3", "Accruals analysis, accounting discretion and red flags (revenue, expense, balance sheet, cash flow)", italic=True, color=GREY)
    for r, (k, v, inpt) in enumerate([("Entity", entity, True), ("Currency / units", currency, True),
                                       ("Years analysed", f"{years[0]} - {years[-1]}", False), ("Source of figures", source, True),
                                       ("Statutory income tax rate", tax_rate, True)], start=5):
        w(cv, f"B{r}", k, bold=True)
        c = w(cv, f"C{r}", v, color=BLUE if inpt else None, fill=F_IN if inpt else None, fmt=PCT if r == 9 else None, h="left")
    w(cv, "B11", "Red flags in latest year", bold=True, color=NAVY)
    w(cv, "C11", "=Conclusion!$C$12&\" of \"&Conclusion!$C$13&\" rules triggered (\"&Conclusion!$C$14&\" not assessable)\"", bold=True)
    w(cv, "B12", "REVIEW STATUS", bold=True, color=NAVY)
    w(cv, "C12", "=Conclusion!$C$4", bold=True)
    cv.conditional_formatting.add("C12", FormulaRule(formula=['LEFT(C12,5)="FINAL"'], fill=F_OK))
    cv.conditional_formatting.add("C12", FormulaRule(formula=['LEFT(C12,5)<>"FINAL"'], fill=F_BAD))
    for i, (nm, d) in enumerate([("Inputs", "Figures by year (blue). Blank = not available -> metrics show n/a."),
                                 ("Ratios", "Accruals (balance-sheet, cash-flow, Sloan), revenue / expense / balance-sheet / cash-flow ratios, Beneish M-score."),
                                 ("Flags", "17 red-flag rules with editable thresholds (yellow); RED / ok / n/a per year."),
                                 ("Discretion", "Judgement checklist on accounting discretion, answered by the reviewer with evidence."),
                                 ("Conclusion", "Flag counts by area, overall assessment by a person, sign-off gate.")]):
        c = w(cv, f"B{15 + i}", nm, bold=True)
        c.hyperlink = f"#'{nm}'!A1"
        c.font = Font(name=F, bold=True, color="0563C1", underline="single")
        w(cv, f"C{15 + i}", d, size=9)
    w(cv, "B21", "Ratios and red flags are screening tools: they point to where to look, they do not prove error or fraud. "
                 "The conclusion on quality is a professional judgement made by the reviewer, not by the model or the AI that built it.",
      italic=True, size=9, color=RED, wrap=True)
    cv.merge_cells("B21:C21")
    cv.row_dimensions[21].height = 30

    # ---- Inputs
    ip.column_dimensions["A"].width = 18
    ip.column_dimensions["B"].width = 62
    w(ip, "A1", "Inputs - figures by year", bold=True, size=13, color=NAVY)
    w(ip, "A2", "=\"Currency / units: \"&Cover!$C$6&\"  |  expenses as positive numbers; cash outflows (e.g. CFI) negative\"", italic=True, size=9, color=GREY)
    hdr(ip, 4, ["Item", "Description"] + years)
    row_of = {}
    for i, key in enumerate(REQUIRED + [k for k in data if k not in REQUIRED]):
        r = 5 + i
        row_of[key] = r
        label, vals = data[key]
        w(ip, f"A{r}", key, size=9)
        w(ip, f"B{r}", label, size=9)
        for j, col in enumerate(ycols):
            v = vals[j] if j < len(vals) else None
            w(ip, f"{col}{r}", v, color=BLUE, fill=F_IN, fmt=NUM)
    last_in = 5 + len(row_of) - 1
    w(ip, f"B{last_in + 2}", "Items provided (count of numbers per year)", bold=True, size=9)
    for col in ycols:
        w(ip, f"{col}{last_in + 2}", f"=COUNT({col}5:{col}{last_in})", fmt="0", bold=True)
    w(ip, f"B{last_in + 3}", "Balance check: total assets - total liabilities (= equity, must be positive unless insolvent)", size=9)
    for col in ycols:
        w(ip, f"{col}{last_in + 3}", f"={col}{row_of['total_assets']}-{col}{row_of['total_liabilities']}", fmt=NUM)
    ip.freeze_panes = "C5"

    # ---- Ratios
    ra.column_dimensions["A"].width = 10
    ra.column_dimensions["B"].width = 78
    for col in ycols:
        ra.column_dimensions[col].width = 13
    ra.column_dimensions[get_column_letter(3 + n)].width = 44
    w(ra, "A1", "Ratios - accruals, quality ratios and Beneish M-score", bold=True, size=13, color=NAVY)
    w(ra, "A2", "n/a = an input is blank or the first year has no prior year. All cells are formulas on Inputs.", italic=True, size=9, color=GREY)
    hdr(ra, 4, ["Key", "Metric"] + years + ["Interpretation"])
    rrow = {}
    r = 5
    mets = metrics()
    sec_prev = None
    plan = []
    for sec, key, label, fmt, prior, fn, note in mets:
        if sec != sec_prev:
            plan.append(("SEC", sec, r))
            r += 1
            sec_prev = sec
        rrow[key] = r
        plan.append(("MET", (key, label, fmt, prior, fn, note), r))
        r += 1
    for kind, payload, rr in plan:
        if kind == "SEC":
            w(ra, f"A{rr}", payload, bold=True, color=NAVY, fill=F_SEC)
            for col in ["B"] + ycols:
                ra[f"{col}{rr}"].fill = F_SEC
            continue
        key, label, fmt, prior, fn, note = payload
        w(ra, f"A{rr}", key, size=9)
        w(ra, f"B{rr}", label, size=9, wrap=len(label) > 90)
        for j, col in enumerate(ycols):
            pcol = ycols[j - 1] if j > 0 else None
            if prior and pcol is None:
                w(ra, f"{col}{rr}", "n/a", h="right", color=GREY, size=9)
                continue
            v = lambda k, c=col: f"Inputs!{c}{row_of[k]}"
            p = lambda k, c=pcol: f"Inputs!{c}{row_of[k]}"
            rc = lambda k, c=col: f"{c}{rrow[k]}"
            rp = lambda k, c=pcol: f"{c}{rrow[k]}"
            expr = fn(v, p, rc, rp)
            w(ra, f"{col}{rr}", f"=IFERROR({expr},\"n/a\")", fmt=fmt, h="right", color="000000")
        if note:
            w(ra, f"{get_column_letter(3 + n)}{rr}", note, size=8, color=GREY)
    # blanks must not be treated as zero: wrap with COUNT guard on the inputs used
    import re
    for kind, payload, rr in plan:
        if kind != "MET":
            continue
        for col in ycols:
            c = ra[f"{col}{rr}"]
            if not (isinstance(c.value, str) and c.value.startswith("=IFERROR(")):
                continue
            refs = sorted(set(re.findall(r"Inputs!([A-Z]+\d+)", c.value)))
            if refs:
                guard = "+".join(f"ISBLANK(Inputs!{x})" for x in refs)
                c.value = f"=IF({guard},\"n/a\",{c.value[1:]})"
    ra.freeze_panes = "C5"

    # ---- Flags
    fl.column_dimensions["A"].width = 6
    fl.column_dimensions["B"].width = 13
    fl.column_dimensions["C"].width = 58
    fl.column_dimensions["D"].width = 9
    fl.column_dimensions["E"].width = 10
    for col_i in range(n):
        fl.column_dimensions[get_column_letter(6 + col_i)].width = 10
    fl.column_dimensions[get_column_letter(6 + n)].width = 60
    w(fl, "A1", "Red flags - rules with editable thresholds", bold=True, size=13, color=NAVY)
    w(fl, "A2", "Thresholds (yellow) are rules of thumb: calibrate to the industry, the entity's history and peers. RED means 'investigate', not 'wrong'.",
      italic=True, size=9, color=RED)
    hdr(fl, 4, ["#", "Area", "Rule", "Test", "Threshold"] + years + ["Why it matters / where to look"])
    first = 5
    for i, (area, text, key, op, thr, why) in enumerate(FLAGS):
        rr = first + i
        w(fl, f"A{rr}", i + 1, h="center", size=9)
        w(fl, f"B{rr}", area, bold=True, size=9)
        w(fl, f"C{rr}", text, size=9, wrap=True)
        w(fl, f"D{rr}", op, h="center", size=9)
        fmt = X2 if key in ("dsri", "aqi", "mscore", "capex_dep", "cfo_ni") else PCT
        w(fl, f"E{rr}", thr, color=BLUE, fill=F_IN, fmt=fmt, h="right")
        for j, col in enumerate(ycols):
            fc = get_column_letter(6 + j)
            ref = f"Ratios!{col}{rrow[key]}"
            if op == ">":
                test = f"{ref}>$E{rr}"
            elif op == "<":
                test = f"{ref}<$E{rr}"
            else:
                test = f"ABS({ref})>$E{rr}"
            extra = ""
            if key == "sga_ch":   # only meaningful when revenue grew
                test = f"AND({test},N(Ratios!{col}{rrow['rev_g']})>0)"
            w(fl, f"{fc}{rr}", f"=IF(ISNUMBER({ref}),IF({test},\"RED\",\"ok\"),\"n/a\")", h="center", bold=True, size=9)
        w(fl, f"{get_column_letter(6 + n)}{rr}", why, size=8, color=GREY, wrap=True)
        fl.row_dimensions[rr].height = 26
    last = first + len(FLAGS) - 1
    rng = f"F{first}:{get_column_letter(5 + n)}{last}"
    fl.conditional_formatting.add(rng, FormulaRule(formula=[f'F{first}="RED"'], fill=F_BAD))
    fl.conditional_formatting.add(rng, FormulaRule(formula=[f'F{first}="ok"'], fill=F_OK))
    fl.conditional_formatting.add(rng, FormulaRule(formula=[f'F{first}="n/a"'], fill=F_AMB))
    w(fl, f"C{last + 1}", "Count of RED", bold=True)
    for j in range(n):
        fc = get_column_letter(6 + j)
        w(fl, f"{fc}{last + 1}", f'=COUNTIF({fc}{first}:{fc}{last},"RED")', bold=True, h="center", border=TOP)
    fl.freeze_panes = "F5"
    latest = get_column_letter(5 + n)

    # ---- Discretion
    for col, wd in (("A", 5), ("B", 13), ("C", 70), ("D", 26), ("E", 12), ("F", 50)):
        ds.column_dimensions[col].width = wd
    w(ds, "A1", "Accounting discretion and disclosure checklist (answered by the reviewer)", bold=True, size=13, color=NAVY)
    w(ds, "A2", "Answer each question with evidence. 'Concern' items feed the Conclusion. References are pointers - verify against the framework the entity applies.",
      italic=True, size=9, color=GREY)
    hdr(ds, 4, ["#", "Area", "Question", "Reference", "Answer", "Evidence / document reference"])
    dv = DataValidation(type="list", formula1='"No concern,Concern,N/A"', allow_blank=True)
    ds.add_data_validation(dv)
    d0 = 5
    for i, (area, q, ref) in enumerate(DISCRETION):
        rr = d0 + i
        w(ds, f"A{rr}", i + 1, h="center", size=9)
        w(ds, f"B{rr}", area, bold=True, size=9)
        w(ds, f"C{rr}", q, size=9, wrap=True)
        w(ds, f"D{rr}", ref, size=8, wrap=True)
        w(ds, f"E{rr}", None, color=BLUE, fill=F_IN, h="center")
        w(ds, f"F{rr}", None, color=BLUE, size=9)
        dv.add(f"E{rr}")
        ds.row_dimensions[rr].height = 28
    dl = d0 + len(DISCRETION) - 1
    ds.conditional_formatting.add(f"E{d0}:E{dl}", FormulaRule(formula=[f'E{d0}="Concern"'], fill=F_BAD))
    ds.conditional_formatting.add(f"E{d0}:E{dl}", FormulaRule(formula=[f'E{d0}="No concern"'], fill=F_OK))

    # ---- Conclusion
    for col, wd in (("A", 3), ("B", 40), ("C", 16), ("D", 16), ("E", 16), ("F", 40)):
        co.column_dimensions[col].width = wd
    w(co, "B2", "Conclusion on financial reporting quality", bold=True, size=13, color=NAVY)
    w(co, "B4", "REVIEW STATUS", bold=True)
    w(co, "B6", "Red flags by area - latest year", bold=True, color=NAVY)
    hdr(co, 7, ["", "Area", "RED", "ok", "n/a"])
    areas = ["Revenue", "Expense", "Balance sheet", "Cash flow", "Overall"]
    for i, a in enumerate(areas):
        rr = 8 + i
        w(co, f"B{rr}", a)
        for col, val in (("C", "RED"), ("D", "ok"), ("E", "n/a")):
            w(co, f"{col}{rr}", f'=COUNTIFS(Flags!$B${first}:$B${last},$B{rr},Flags!${latest}${first}:${latest}${last},"{val}")', h="center")
    # C12..C14 used by Cover - keep these exact addresses
    w(co, "B13", "Rules assessed in total")
    w(co, "C13", f"=COUNTA(Flags!$C${first}:$C${last})", h="center")
    w(co, "B14", "Rules not assessable (n/a)")
    w(co, "C14", f'=COUNTIF(Flags!${latest}${first}:${latest}${last},"n/a")', h="center")
    w(co, "B15", "Total RED (latest year)", bold=True)
    w(co, "C15", f'=COUNTIF(Flags!${latest}${first}:${latest}${last},"RED")', bold=True, h="center")
    # Cover reads C12 as 'RED count' -> point Cover at C15 instead
    cv["C11"].value = "=Conclusion!$C$15&\" of \"&Conclusion!$C$13&\" rules RED in the latest year (\"&Conclusion!$C$14&\" not assessable)\""
    w(co, "B16", "Discretion checklist - concerns / unanswered")
    w(co, "C16", f'=COUNTIF(Discretion!$E${d0}:$E${dl},"Concern")', h="center")
    w(co, "D16", f'=COUNTBLANK(Discretion!$E${d0}:$E${dl})', h="center")
    w(co, "B18", "Reviewer's overall assessment", bold=True, color=NAVY)
    dvq = DataValidation(type="list", formula1='"High quality,Acceptable with concerns,Low quality,Inconclusive - more evidence needed"', allow_blank=True)
    co.add_data_validation(dvq)
    w(co, "C18", None, color=BLUE, fill=F_IN)
    co.merge_cells("C18:E18")
    dvq.add("C18")
    w(co, "B19", "Basis for the assessment (key findings, evidence, follow-up)", bold=True)
    w(co, "C19", None, color=BLUE, fill=F_IN, wrap=True)
    co.merge_cells("C19:F21")
    for rr, lab in ((23, "Prepared by"), (24, "Reviewed by")):
        w(co, f"B{rr}", lab, bold=True)
        w(co, f"C{rr}", None, color=BLUE, fill=F_IN)
        w(co, f"D{rr}", None, color=BLUE, fill=F_IN, fmt="dd-mmm-yyyy")
    w(co, "E23", "Name", italic=True, size=8, color=GREY)
    w(co, "E24", "Date in column D", italic=True, size=8, color=GREY)
    gate = ('=IF(AND(C18<>"",C19<>"",D16=0,COUNTA(C23:C24)=2,COUNT(D23:D24)=2,C23<>C24),"FINAL - "&C18,'
            '"DRAFT - "&IF(C18="","overall assessment not made; ","")&IF(C19="","basis not documented; ","")'
            '&IF(D16>0,D16&" discretion questions unanswered; ","")&IF(AND(C23<>"",C23=C24),"reviewer not independent; ","")'
            '&IF(MIN(COUNTA(C23:C24),COUNT(D23:D24))<2,(2-MIN(COUNTA(C23:C24),COUNT(D23:D24)))&" sign-offs (name and date) missing",""))')
    w(co, "C4", gate, bold=True, wrap=True)
    co.merge_cells("C4:F4")
    co.row_dimensions[4].height = 30
    co.conditional_formatting.add("C4", FormulaRule(formula=['LEFT(C4,5)="FINAL"'], fill=F_OK))
    co.conditional_formatting.add("C4", FormulaRule(formula=['LEFT(C4,5)<>"FINAL"'], fill=F_BAD))
    co.conditional_formatting.add("C8:C12", FormulaRule(formula=["C8>0"], fill=F_BAD))
    w(co, "B26", "The AI that built this workbook computes and flags; it does not conclude on quality, error or fraud. A RED flag is a reason to obtain evidence.",
      italic=True, size=9, color=RED, wrap=True)
    co.merge_cells("B26:F26")
    co.row_dimensions[26].height = 26

    for ws in wb.worksheets:
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToHeight = 0
    return wb


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--input", default=os.path.join(HERE, "..", "assets", "example_input.csv"))
    p.add_argument("--out", required=True)
    p.add_argument("--entity", default="Example entity")
    p.add_argument("--currency", default="USD")
    p.add_argument("--tax-rate", type=float, default=0.20)
    p.add_argument("--source", default="Audited / draft financial statements (state which)")
    a = p.parse_args()
    years, data = load(a.input)
    wb = build(years, data, a.entity, a.currency, a.tax_rate, a.source)
    wb.save(a.out)
    print("saved", a.out, "| years", years)


if __name__ == "__main__":
    main()
