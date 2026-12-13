"""Rebuild the dual-currency (US$ functional / KHR presentation) Cambodian financial
statements workbook on the ACAR chart of accounts, for IFRS for SMEs (Third Edition)
- CIFRS for SMEs - with live formulas, ACAR-coded mapping, checks and governance.

Inputs come from dual_currency_inputs.json (see extract_dual_currency_inputs.py).
Every figure in the statements and notes is an Excel formula.

    python3 build_dual_currency_smes3e.py --inputs dual_currency_inputs.json --out OUT.xlsx
"""
import argparse
import json
import os

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ style
F = "Arial"
NUM = '#,##0;(#,##0);"-"'
NUM2 = '#,##0.000;(#,##0.000);"-"'
PCT = '0.0%;(0.0%);"-"'
BLUE, GREEN, BLACK, GREY, WHITE, NAVY, RED = "0000FF", "008000", "000000", "808080", "FFFFFF", "1F3864", "C00000"
FILL_HDR = PatternFill("solid", fgColor=NAVY)
FILL_SUB = PatternFill("solid", fgColor="DDEBF7")
FILL_IN = PatternFill("solid", fgColor="FFFF99")
FILL_GAP = PatternFill("solid", fgColor="FCE4D6")
FILL_OK = PatternFill("solid", fgColor="C6EFCE")
FILL_BAD = PatternFill("solid", fgColor="FFC7CE")
thin = Side(style="thin", color="808080")
TOP = Border(top=thin)
TOPBOT = Border(top=thin, bottom=Side(style="double", color="000000"))


def w(ws, ref, v, bold=False, color=None, size=10, fill=None, fmt=None, h=None, italic=False, wrap=False,
      border=None, ind=0):
    c = ws[ref]
    c.value = v
    if color is None:
        color = GREEN if (isinstance(v, str) and v.startswith("=") and "!" in v) else BLACK
    c.font = Font(name=F, bold=bold, color=color, size=size, italic=italic)
    if fill:
        c.fill = fill
    if fmt:
        c.number_format = fmt
    if h or wrap or ind:
        c.alignment = Alignment(horizontal=h, wrap_text=wrap, indent=ind, vertical="top" if wrap else "center")
    if border:
        c.border = border
    return c


def inp(ws, ref, v, fmt=None, h=None):
    return w(ws, ref, v, color=BLUE, fill=FILL_IN, fmt=fmt, h=h)


def hdr(ws, row, labels, col0=1):
    for i, lab in enumerate(labels):
        c = ws.cell(row=row, column=col0 + i, value=lab)
        c.font = Font(name=F, bold=True, color=WHITE, size=9)
        c.fill = FILL_HDR
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def widths(ws, d):
    for k, v in d.items():
        ws.column_dimensions[k].width = v


def back(ws, ref="H1"):
    c = ws[ref]
    c.value = "<< Cover"
    c.hyperlink = "#'Cover'!A1"
    c.font = Font(name=F, color="0563C1", underline="single", size=9)


def title(ws, line2, line3=None):
    w(ws, "A1", "=Setup!$B$4", bold=True, size=13, color=NAVY)
    w(ws, "A2", line2, bold=True, size=11)
    w(ws, "A3", line3 or "Cambodia | functional currency US$ | presentation currency KHR '000 | IFRS for SMEs Accounting Standard (Third Edition) - CIFRS for SMEs - early application",
      italic=True, size=8, color=GREY)
    ws.sheet_view.showGridLines = False


GOV = "Governance!$C$4"
BANNER = f'=IF({GOV}="READY FOR ISSUE","","DRAFT - subject to review and approval (see Governance sheet)")'

# ------------------------------------------------------------------ ACAR mapping
# TB accounts re-coded to documented ACAR sub-codes (ACAR has no account for these items)
RECODE = {"BS-0025": "1090801", "BS-0125": "1091401", "BS-0950": "1020301", "BS-1350": "2220301", "BS-1815": "2340401"}
NEW_CODES = [  # code, English name, note
    ("1020301", "Contract assets", "ACAR gap: no contract-asset account. Sub-code of 1020300 (accrued income not yet billed). 3E 23.77-23.81: right to consideration conditional on something other than time."),
    ("1090801", "Other property, plant and equipment - computer equipment", "Sub-code of 1090800 so the computer-equipment class in note 9 is traceable to ACAR."),
    ("1091401", "Other property, plant and equipment - Accu Depreciation - computer equipment", "Sub-code of 1091400 (contra-asset)."),
    ("2220301", "Contract liabilities", "ACAR gap: no contract-liability account. Sub-code of 2220300 (deferred income). 3E 23.77-23.81: consideration received before transfer of goods."),
    ("2220402", "Accruals - short-term employee benefits (leave, bonuses)", "ACAR gap: no employee-benefit account. Recommended GL code for leave and bonus accruals now in 2230100 (Section 28.4-28.8, not Section 21 provisions)."),
    ("2340401", "Finance lease liabilities", "ACAR gap: no finance-lease liability account. Sub-code of 2340400 (other borrowings). Section 20 lessee finance lease."),
]
NOTES_BY_CODE = {
    "1090100": "TB 'Land & Buildings - Cost' is coded here but its accumulated depreciation is coded 1090900 (buildings). Land and buildings are separable assets (17.8): split cost between 1090100 and 1090200 - see Review_Log R-23.",
    "2230100": "Holds claims, leave and bonuses. Leave and bonuses are short-term employee benefits (Section 28) and are presented as 'Employee benefit accruals' via the FinInfo split; re-code them to 2220402 in the GL.",
    "2310100": "A debit balance is a deferred tax ASSET - the model presents the net position as DTA or DTL (29.37). Re-class debit balances to 1170100 in the GL.",
    "3410100": "Not posted in the US$ ledger: computed in the KHR presentation (30.18(c)) - see SOCE and Workings translation proof.",
    "7590100": "Not posted in the US$ ledger: OCI on translation to the presentation currency is computed.",
    "4430600": "Interest income is outside Section 23 revenue (unless a financing component, 23.37): presented in finance income.",
    "4430700": "Dividend income is outside Section 23 in 3E (Section 11): presented in finance income, not revenue.",
    "5520200": "All depreciation is posted here. Expenses are analysed by function (5.11): depreciation is allocated to administrative expenses - review the share relating to production (cost of sales).",
    "3370500": "Dividends declared: translated at the average rate as an approximation of the declaration-date rate.",
    "3360100": "Share capital is translated at the historical rate (Setup B21) - accounting policy, disclosed in note 2.",
    "5550100": "Exchange differences on KHR monetary items remeasured into US$ (30.10): profit or loss.",
}


def map_line(c):
    p = c.startswith
    if p("1010"): return "CASH"
    if p("102030") and c != "1020300": return "CA"
    if p("1020"): return "TR"
    if p("1030"): return "INV"
    if c in ("1040100", "1050100", "1060100", "1070100", "1080100"): return "OCA"
    if p("1090") or p("1091"): return "PPE"
    if p("1100"): return "INVPROP"
    if p("1110"): return "INTANG"
    if p("1120") or p("1130") or p("1150") or p("1190"): return "NCFA"
    if c in ("1170100", "2310100"): return "DT"
    if p("11"): return "OTHNCA"
    if p("12"): return "OTHNCA"
    if p("22203"): return "CL"
    if c == "2240500": return "TAXPAY"
    if p("2220") or p("2240") or c == "2280100": return "TP"
    if c == "2230100": return "PROV"
    if p("2250") or c == "2260100": return "BORR_C"
    if c == "2270100": return "OCFL"
    if c == "2290100": return "PROV_NC"
    if p("23404") and c != "2340400": return "LEASE_NC"
    if p("2340") or c == "2330100": return "BORR_NC"
    if p("23"): return "OTHNCL"
    if p("3360") or p("3380"): return "SC"
    if p("3370"): return "RE"
    if c == "3410100": return "RES_TR"
    if p("3"): return "OTHRES"
    if p("44306") or p("44307") or p("5560"): return "FININC"
    if p("443"): return "REV"
    if p("444"): return "OI"
    if p("5450"): return "COS"
    if p("5460"): return "DIST"
    if p("5470") or p("5520"): return "ADMIN"
    if p("5530"): return "OTHEXP"
    if p("5550"): return "OGL"
    if p("5570"): return "FINCOST"
    if p("6580"): return "TAX"
    if p("7590"): return "OCI"
    return ""


# code, caption, statement, sign, note
LINES = [
    ("PPE", "Property, plant and equipment", "SFP", 1, "9"),
    ("INVPROP", "Investment property", "SFP", 1, ""),
    ("INTANG", "Intangible assets including goodwill", "SFP", 1, "10"),
    ("NCFA", "Other financial assets", "SFP", 1, "11"),
    ("DTA", "Deferred tax assets", "SFP", 1, "19"),
    ("OTHNCA", "Other non-current assets", "SFP", 1, ""),
    ("INV", "Inventories", "SFP", 1, "12"),
    ("TR", "Trade and other receivables", "SFP", 1, "13"),
    ("CA", "Contract assets", "SFP", 1, "5"),
    ("OCA", "Other current assets", "SFP", 1, ""),
    ("CASH", "Cash and cash equivalents", "SFP", 1, "14"),
    ("SC", "Share capital", "SFP", -1, "15"),
    ("RES_TR", "Foreign currency translation reserve", "SFP", -1, "16"),
    ("OTHRES", "Other reserves", "SFP", -1, ""),
    ("RE", "Retained earnings", "SFP", -1, ""),
    ("BORR_NC", "Borrowings", "SFP", -1, "17"),
    ("LEASE_NC", "Finance lease liabilities", "SFP", -1, "18"),
    ("DTL", "Deferred tax liabilities", "SFP", -1, "19"),
    ("PROV_NC", "Provisions", "SFP", -1, "21"),
    ("OTHNCL", "Other non-current liabilities", "SFP", -1, ""),
    ("TP", "Trade and other payables", "SFP", -1, "20"),
    ("CL", "Contract liabilities", "SFP", -1, "5"),
    ("EMPBEN", "Employee benefit accruals", "SFP", -1, "21"),
    ("PROV", "Provisions", "SFP", -1, "21"),
    ("BORR_C", "Borrowings - current portion", "SFP", -1, "17"),
    ("LEASE_C", "Finance lease liabilities - current portion", "SFP", -1, "18"),
    ("TAXPAY", "Current tax liabilities", "SFP", -1, "8"),
    ("OCFL", "Dividends payable", "SFP", -1, ""),
    ("DT", "Deferred tax - net balance (helper: debit +)", "Helper", 1, ""),
    ("REV", "Revenue", "SCI", -1, "5"),
    ("COS", "Cost of sales", "SCI", -1, ""),
    ("OI", "Other income", "SCI", -1, ""),
    ("OGL", "Other gains and losses", "SCI", -1, ""),
    ("DIST", "Distribution costs", "SCI", -1, "6"),
    ("ADMIN", "Administrative expenses", "SCI", -1, "6"),
    ("OTHEXP", "Other expenses", "SCI", -1, "6"),
    ("FININC", "Finance income", "SCI", -1, "7"),
    ("FINCOST", "Finance costs", "SCI", -1, "7"),
    ("TAX", "Income tax expense", "SCI", -1, "8"),
]
LROW = {c[0]: 6 + i for i, c in enumerate(LINES)}

TB0, TBN = 5, 94          # TB data rows (90 rows as in the source)
FI0, FIN = 5, 120          # FinInfo rows


def tbs(pat, py=False):
    col = "P" if py else "O"
    return f'SUMIFS(TB!${col}${TB0}:${col}${TBN},TB!$B${TB0}:$B${TBN},"{pat}")'


def trs(pat, py=False):
    col = "K" if py else "H"
    return f'SUMIFS(Translate!${col}${TB0}:${col}${TBN},Translate!$B${TB0}:$B${TBN},"{pat}")'


def fin(code, py=False):
    col = "N" if py else "M"
    return f'SUMIFS(FinInfo!${col}${FI0}:${col}${FIN},FinInfo!$B${FI0}:$B${FIN},"{code}")'


def L(code, col):
    """Lines sheet reference. col: I usd cy, J usd py, K khr cy, L khr py."""
    return f"Lines!${col}${LROW[code]}"


# ------------------------------------------------------------------ review log (findings on the source file)
FINDINGS = [
    # id, severity, area, where in source, finding, requirement, action
    ("High", "SCI - income tax", "AFS!D106:G106", "2026 US$ column shows 1,072,562 (= 263,853 x 4.065, a KHR amount) and the 2026 KHR column shows 960,228 (the 2025 KHR amount). Profit 2026 shows US$ 159,853 against US$ 1,004,667 per the TB.", "5.5 (tax expense, profit); statements must agree to the books", "SCI rebuilt from ACAR lines (Lines sheet); check A9 ties profit to the TB."),
    ("High", "SCI - comparative", "AFS!G80, G103", "2025 'Operating expenses' subtotal is nil and profit before interest and tax excludes about US$ 1.0m of expenses; 2025 profit shows US$ 2,524,972 against US$ 608,918 per the TB.", "3.14 comparatives; 5.5", "Comparative SCI uses the same line formulas as the current year."),
    ("High", "Articulation", "AFS!E169 vs E107", "SOCE profit (US$ 608,918 / 1,004,667) differs from SCI profit (US$ 2,524,972 / 159,853): the statements do not articulate, yet all cross-cast checks passed.", "6.3 SOCE reconciles to SCI and SFP", "SOCE profit links to SCI; checks A9-A12 test articulation."),
    ("High", "SFP - US$ equity", "AFS!D139, F139", "A 'translation reserve' of US$ (1,252,667) / (1,664,671) appears in the functional-currency column. No translation difference exists in US$ - the figure is a plug that forces the US$ SFP to balance.", "30.18(c): translation differences arise only on translation to the presentation currency", "US$ columns carry no reserve; US$ SFP must balance on its own (check A7)."),
    ("High", "SFP - deferred tax", "AFS!D126, D145", "Signs swapped: TB 2026 is a credit of US$ 17,377 (liability) but shown as a deferred tax asset; TB 2025 is a debit of US$ 47,278 (asset) but shown as a liability.", "29.36-29.37 presentation of deferred tax", "Net DT balance (Dr +) drives DTA or DTL by MAX(); note 19 ties components to the TB."),
    ("High", "SFP - borrowings", "AFS!D143, D148", "Long-term loans show the TOTAL loans (US$ 1,967,685) while the current portion (US$ 701,693) is shown again in current liabilities - double counted. Finance lease non-current US$ 7,284 should be US$ 76,852.", "4.4-4.8 current / non-current split", "Current portions taken from FinInfo (F-1801G, F-1802G, F-2301G) and deducted from the non-current line."),
    ("High", "SFP - provisions", "AFS!D152:E152", "Provisions 875,166 shown identically in US$ and KHR (not translated) and not equal to the TB (US$ 214,870).", "30.18(a) closing rate for liabilities", "Provisions from TB 2230100, translated at closing rate; leave and bonuses split out (Section 28)."),
    ("High", "SCF", "AFS!D226:D242", "Dividends paid US$ 14,718,519 (= total KHR equity); KHR dividends paid nil; proceeds from PPE negative; PPE purchases not translated; closing cash US$ 14,345,556 against US$ 369,970. Check 16 compared only the KHR column.", "Section 7; 7.20 reconciliation to SFP cash", "SCF rebuilt from Workings (US$) and translated at average rate; FX effect proved independently (check A17)."),
    ("High", "SCF - classification", "AFS!D207:D208, D230:D231", "Interest and dividends received are added back in operating activities AND shown again in investing activities.", "7.14-7.16 consistent classification", "Single classification chosen by switch (Setup B46); finance income removed from operating once."),
    ("Medium", "SCF - comparatives", "AFS!A243", "Comparative statement of cash flows not presented.", "3.14 comparative information for all amounts", "Still OPEN: needs 31 December 2024 balances (data gap) - Checks B4."),
    ("Medium", "Checks", "Checks!E22", "Check 14 (OCI = translation reserve movement) FAILS for 2025 (difference 9,744,437): the whole opening reserve was treated as 2025 OCI because opening KHR equity at 1 January 2025 was never derived.", "6.3; 30.18(c)", "Opening KHR equity derived (Setup B53 override) and OCI proved by an independent translation proof (checks A12-A13)."),
    ("High", "Checks - dead controls", "Checks!C11:C12", "After conversion to ACAR, checks 3 and 4 count 'add!' and 'code' in COA columns F and C, which now hold 'Types' and English names - they can never fail.", "Model integrity", "COA status column rebuilt (mapped / MAP! / parent?) and checked (A2-A4)."),
    ("Medium", "FinInfo status", "FinInfo!A5:A120", "Status formula COUNTIF(...)<0 can never be true - always 'ok'.", "Model integrity", "Status now flags duplicates and unknown codes."),
    ("Medium", "Documentation", "Cover!C30, Instructions!B14:B23, AFS col A", "Cover claims 37 checks (34 exist); Instructions refer to a 'Classes' sheet and wildcard class codes (I-01*, B-09*); AFS column A still shows the retired class codes after the ACAR conversion.", "Consistency", "Cover, Instructions and statements reference ACAR codes and the sheets that exist."),
    ("Medium", "SCI - expense analysis", "AFS!A80:A102", "Nature items (depreciation, salaries) listed alongside function items under 'Operating expenses'; distribution and administrative expenses not presented.", "5.11 one analysis (nature or function); by function requires disclosure of depreciation, amortisation and employee benefits", "SCI by function (DIST, ADMIN, OTHEXP); note 6 discloses nature items."),
    ("Medium", "Citations", "Cover!C34, Rates!A18", "Translation method cited as 'IAS 21.39'. The entity applies CIFRS for SMEs - the requirement is IFRS for SMEs Section 30.18-30.19.", "Section 30", "References changed to Section 30."),
    ("Medium", "Directors' report", "AFS!A57:A61", "Revenue change compares US$ 2026 with KHR 2025 ('decreased by 75.4%'); literal text 'D224' instead of a figure; dividends linked to the wrong column.", "Consistency of narrative with statements", "Narrative in Notes rebuilt with same-currency comparisons."),
    ("Medium", "Revenue scope", "TB 4430700 / AFS row 79", "Dividend income sits in the ACAR revenue group 443; 'Other income' on the SCI (US$ 20,512) does not agree to any TB combination.", "3E Section 23 scope - dividends are dealt with in Section 11", "Dividends and interest presented as finance income."),
    ("Medium", "Income tax", "FinInfo!E78:F82", "FinInfo tax rate 28% and items such as 'assessed loss' are residues of another jurisdiction's template; Setup uses the Cambodian 20% rate. The tax reconciliation is unreliable.", "Section 29 disclosure of the relationship between tax expense and accounting profit", "Reconciliation rebuilt at Setup rate; unexplained difference shown and flagged (Checks B5, B7)."),
    ("Medium", "Employee benefits", "TB 2230100 / FinInfo F-1602G, F-1603G", "Leave and bonus accruals are inside 'Other provisions'.", "28.4-28.8 short-term employee benefits are not Section 21 provisions", "Presented as 'Employee benefit accruals'; ACAR sub-code 2220402 added for GL re-coding."),
    ("Medium", "ACAR coding", "TB col B", "Contract assets, contract liabilities, finance-lease liabilities and computer equipment were coded to the nearest ACAR control account without a documented sub-code (ACAR gaps).", "ACAR mapping; Sections 20 and 23", "Sub-codes 1020301, 2220301, 2340401, 1090801, 1091401 added and documented on COA."),
    ("Low", "COA attributes", "COA rows 142-174", "Sub-account attributes contradict their control accounts: 2220401, 2340201, 2340202 flagged 'dr'; expense sub-accounts flagged 'cr'/'instant'; revenue sub-accounts 'instant'.", "ACAR consistency", "Sub-account Dr/Cr, type and category now inherited from the control account by formula."),
    ("Low", "PPE coding", "TB BS-0005 / BS-0105", "'Land & Buildings - Cost' (US$ 2.5m) coded 1090100 Freehold land while its accumulated depreciation is coded 1090900 Building.", "17.8 land and buildings are separable assets", "Judgement J-05: split cost between land and buildings."),
    ("Low", "Exchange rate", "Rates!C9", "2026 closing rate 4,073 is the NBC rate published 11 December 2026, before the reporting date.", "30.18(a) closing rate at the reporting date", "Kept as provisional; Setup B52 must be set to 'Yes' once the 31 Dec 2026 NBC rate is entered (Checks B1)."),
    ("Low", "Approval date", "Setup!B23", "Formula gives 3 months after year-end; the comment says 2 months; the AFS states this date as fact.", "32.9 date of authorisation and who authorised", "Planned date only; Notes 26 reads the actual date from Governance sign-off."),
    ("Low", "Dividends rate", "AFS!D191", "KHR dividends 407,300 = US$ 100,000 x 4.073 (closing rate).", "Equity transactions at the rate at the transaction date (policy)", "Average rate used as approximation of declaration-date rates (judgement J-08)."),
    ("Info", "Future-year data", "TB!G5:G94, FinInfo!G100:G120", "The 2027 columns hold data dated after the reporting date; receivable ageing and loan / payable maturity data exist only for 2027, so 2026 notes have no ageing or maturity analysis.", "Section 11 disclosures (credit risk / maturity) - data completeness", "Data gaps flagged OPEN (Checks B2-B3); no figures invented."),
    ("Medium", "Transition", "AFS note 1", "No disclosure of early application of the Third Edition, the date of initial application or the revenue transition choice.", "Appendix A (A1, A2, A27-A36)", "Note 25 added; revenue transition choice is a Setup input left for management (Setup B51)."),
    ("Medium", "Financial assets", "TB 1190100 'Share Investment - XYZ'", "Equity investment of US$ 802,500 carried at cost with no measurement basis disclosed.", "Section 11: fair value through profit or loss if fair value can be measured reliably", "Judgement J-06."),
    ("Low", "Checks", "Checks!C41", "'Exchange rates present' check is hard-wired to Rates rows 8-9 and does not move with the reporting year.", "Model integrity", "Rates looked up with MATCH on RepYear."),
    ("Info", "Recalculation", "Checks!F42", "The description of check 34 quotes error codes as text, which automated error scanners report as error values.", "Model hygiene", "Reworded."),
]

# ------------------------------------------------------------------ governance content
CHECKLIST = [
    ("A1 / 3.3", "Explicit and unreserved statement of compliance; early application of the Third Edition disclosed", "Notes 1, 25", None),
    ("3.8-3.9", "Going concern assessed for at least 12 months from the reporting date", "Notes 4", None),
    ("3.14", "Comparative information for all amounts, including the statement of cash flows", "All statements", ("B4",)),
    ("3.17", "Complete set: SFP, SCI, SOCE, SCF and notes", "SFP, SCI, SOCE, SCF, Notes", ("A7", "A8")),
    ("3.18", "SIRE not used - OCI exists (translation differences)", "SCI", None),
    ("3.23", "Presentation currency and level of rounding (KHR '000) stated; functional currency disclosed", "Headings, Notes 2", None),
    ("4.2-4.8", "Line items and current / non-current classification", "SFP", ("A7", "A20", "A21")),
    ("4.12", "Share capital: number of shares, par value, reserves described", "Notes 15-16", None),
    ("5.5 / 5.11", "Minimum SCI items; expenses by function with nature disclosures", "SCI, Notes 6", ("A9", "A22")),
    ("6.3", "SOCE reconciles each component of equity", "SOCE", ("A10", "A11", "A14")),
    ("7.14-7.17", "Interest, dividends and tax classified consistently in the SCF", "Setup B45:B47, SCF", ("A15",)),
    ("Section 7", "Reconciliation of liabilities from financing activities; non-cash transactions", "Notes 17-18", ("A16",)),
    ("30.18-30.19", "Translation to KHR: closing rate (assets, liabilities), average rate (income, expenses), reserve in OCI", "Translate, SOCE, Workings", ("A12", "A13")),
    ("30.18(a)", "Closing rate is the NBC rate at the reporting date (not a provisional rate)", "Rates, Setup B52", ("B1",)),
    ("30.25-30.27", "Functional currency, presentation currency and reasons disclosed", "Notes 2", None),
    ("11 / 11.14", "Financial assets measured and disclosed (equity investment, receivables ageing, impairment)", "Notes 11, 13", ("B2",)),
    ("13", "Inventories at lower of cost and estimated selling price less costs to complete and sell", "Notes 12", None),
    ("17 / 18 / 19", "PPE and intangible roll-forwards; goodwill and useful lives", "Notes 9-10", ("A18", "A19")),
    ("20", "Finance leases (lessee) and operating lease commitments", "Notes 18, 22", ("A21",)),
    ("21 / 28", "Provisions vs short-term employee benefits presented and disclosed separately", "Notes 21", ("A23",)),
    ("23", "Revenue: disaggregation, contract balances, revenue from opening contract liabilities, transition choice", "Notes 5, 25, Setup B51", ("A24", "B6")),
    ("29", "Current and deferred tax; reconciliation of tax expense to accounting profit", "Notes 8, 19", ("A25", "B5")),
    ("32", "Events after the reporting period; date of authorisation and who authorised", "Notes 24, 26", None),
    ("33", "Related parties and key management personnel compensation", "Notes 23", None),
    ("ACAR", "Every TB account carries a valid ACAR code; gaps use documented sub-codes", "COA, TB", ("A2", "A3", "A4")),
    ("AI governance", "Every AI-drafted caption, policy text and Section citation verified against the official Standard", "All sheets", None),
    ("Data integrity", "TB agrees to the general ledger; all arithmetic checks OK; data gaps cleared", "TB, FinInfo, Checks", ("A1",)),
]
REGISTER = [
    ("Framework", "Entity applied CIFRS for SMEs (2015) before, so Appendix A (not Section 35) applies (Setup B49)", "A1-A2 / 35.1", "AI-proposed"),
    ("Translation", "Opening KHR retained earnings at the start of the comparative year taken at that date's closing rate (no prior KHR statements supplied) - replace with audited prior-year KHR figure (Setup B53)", "30.18", "AI-proposed"),
    ("Translation", "Average annual rate approximates transaction-date rates for income, expenses and cash flows", "30.19 / 7.11", "AI-proposed"),
    ("Translation", "Share capital kept at historical rate; the difference sits in the translation reserve", "30 (policy)", "AI-proposed"),
    ("PPE", "'Land & Buildings' cost of US$ 2.5m treated as land (depreciation rate 0%) - confirm split between land and buildings", "17.8 / 17.16", "AI-proposed"),
    ("Financial assets", "Share investment XYZ at cost: confirm whether fair value is reliably measurable (then FVTPL)", "11.14", "AI-proposed"),
    ("Presentation", "US$ figures shown as supplementary information alongside the KHR presentation currency - confirm regulator / ACAR acceptance", "30 / 3.23", "AI-proposed"),
    ("Translation", "Dividends translated at the average rate as an approximation of declaration-date rates", "30.19 (policy)", "AI-proposed"),
    ("Expenses", "All depreciation and salaries allocated to administrative expenses; production share not allocated to cost of sales", "5.11", "AI-proposed"),
    ("Cash flows", "No disposals of other financial assets; movement equals purchases. FX differences on KHR cash balances treated as realised (no SCF adjustment)", "7", "AI-proposed"),
    ("Revenue", "Sale of juice recognised at a point in time (delivery); contract assets and liabilities as recorded in the TB", "23.49-23.61", "AI-proposed"),
    ("Tax", "Minimum tax (1% of turnover) treated as not an income tax; no minimum tax recognised in the TB - confirm", "29.1", "AI-proposed"),
    ("Tax", "Tax expense difference against 20% x PBT unexplained - prepare tax computation reconciliation", "29", "AI-proposed"),
    ("Employee benefits", "Leave and bonus accruals are short-term employee benefits; no seniority-indemnity obligation beyond current accruals (confirm MoLVT Prakas)", "28.4-28.8 / 28.19", "AI-proposed"),
    ("Standard", "Third Edition paragraph references in this workbook were drafted with AI support - verify against the official text", "All", "AI-proposed"),
]
ROLES = [
    ("AI assistant", "Rebuilt formulas, mapping and checks; drafted captions, notes and this register; documented findings in Review_Log.",
     "Does not: claim compliance, tick checklist or register items, sign off, or invent missing data (ageing, maturity, 2024 balances)."),
    ("Preparer (accountant)", "Owns TB, FinInfo, ACAR codes and rates; supplies missing data; completes the Preparer column.", "Accountable for data completeness and accuracy."),
    ("Reviewer (finance manager)", "Challenges judgements; verifies 3E and ACAR requirements against source texts; clears register items.", "Independent of preparation."),
    ("Approver (directors)", "Responsible for the FS and the compliance statement (3.3); authorises for issue (32.9).", "Accountable for the financial statements."),
    ("Auditor (if any)", "Independent opinion under ISAs; does not prepare or approve.", "Informed, not responsible for preparation."),
]


# ================================================================== BUILD
def build(d):
    wb = Workbook()
    cv = wb.active
    cv.title = "Cover"
    names = ["Review_Log", "Instructions", "Setup", "Rates", "COA", "TB", "Translate", "FinInfo", "Lines",
             "SFP", "SCI", "SOCE", "SCF", "Workings", "Notes", "Checks", "Governance"]
    sh = {n: wb.create_sheet(n) for n in names}
    sh["Cover"] = cv
    years = d["years"]

    # ---------------------------------------------------------------- Setup
    s = sh["Setup"]
    title(s, "Set-up: entity, currencies, period, statutory rates, policy choices",
          "Yellow cells are inputs (blue text). Everything else reads from here.")
    widths(s, {"A": 52, "B": 30, "C": 62, "D": 10})
    rows = [(4, "Business name", "B4"), (5, "Registration number", "B5"), (6, "Country of incorporation", "B6"),
            (7, "Functional currency", "B7"), (8, "Presentation currency", "B8"), (9, "Presentation units", "B9"),
            (10, "Year-end month (1-12)", "B10"), (11, "Reporting year (current period)", "B11")]
    for r, lab, key in rows:
        w(s, f"A{r}", lab)
        inp(s, f"B{r}", d["setup"][key])
    for r, lab, f_, fmt in [(12, "Reporting date", "=DATE($B$11,$B$10+1,0)", "d mmmm yyyy"),
                            (13, "Reporting period start (= date of initial application of the Third Edition)", "=DATE($B$11-1,$B$10+1,1)", "d mmmm yyyy"),
                            (14, "Comparative year", "=$B$11-1", "0"),
                            (15, "Comparative period end", "=DATE($B$11-1,$B$10+1,0)", "d mmmm yyyy"),
                            (16, "Comparative period start", "=DATE($B$11-2,$B$10+1,1)", "d mmmm yyyy")]:
        w(s, f"A{r}", lab)
        w(s, f"B{r}", f_, fmt=fmt, h="left")
    w(s, "A17", "Statutory / measurement inputs", bold=True, color=NAVY)
    for r, lab, key, fmt, cmt in [
        (18, "Corporate income tax rate (Cambodia)", "B18", PCT, "Law on Taxation - confirm the rate in force for the entity (incentives, QIP)."),
        (19, "Minimum tax rate (of turnover)", "B19", PCT, "Judgement J-12: whether minimum tax is an income tax under 29.1."),
        (20, "VAT rate", "B20", PCT, "Confirm with the Law on Taxation in force."),
        (21, "Historical rate for share capital (KHR per US$)", "B21", "#,##0", "Rate at the date capital was contributed (policy, note 2)."),
        (22, "Total number of printed pages", "B22", "0", "Contents page")]:
        w(s, f"A{r}", lab)
        inp(s, f"B{r}", d["setup"][key], fmt=fmt, h="left")
        w(s, f"C{r}", cmt, size=8, color=GREY)
    w(s, "A23", "Planned date of authorisation (actual date comes from Governance sign-off, 32.9)")
    w(s, "B23", "=DATE($B$11,$B$10+4,0)", fmt="d mmmm yyyy", h="left")
    w(s, "C23", "Planning date only: three months after the reporting date.", size=8, color=GREY)
    w(s, "A25", "Year columns used on TB, FinInfo and Translate")
    w(s, "D25", "Year", bold=True)
    for i, y in enumerate(years):
        inp(s, f"D{26 + i}", y, fmt="0")
    w(s, "A35", "Exchange-rate factors (KHR '000 per US$) - derived from Rates", bold=True, color=NAVY)
    fx = [("B36", "FX_C", "Closing - current year", "=INDEX(Rates!$F$6:$F$15,MATCH(RepYear,Rates!$B$6:$B$15,0))"),
          ("B37", "FX_A", "Average - current year", "=INDEX(Rates!$G$6:$G$15,MATCH(RepYear,Rates!$B$6:$B$15,0))"),
          ("B38", "FX_PC", "Closing - comparative year", "=INDEX(Rates!$F$6:$F$15,MATCH(RepYear-1,Rates!$B$6:$B$15,0))"),
          ("B39", "FX_PA", "Average - comparative year", "=INDEX(Rates!$G$6:$G$15,MATCH(RepYear-1,Rates!$B$6:$B$15,0))"),
          ("B40", "FX_P2C", "Closing - year before comparative (opening of comparative year)", "=INDEX(Rates!$F$6:$F$15,MATCH(RepYear-2,Rates!$B$6:$B$15,0))"),
          ("B41", "FX_H", "Historical rate for share capital", "=$B$21/INDEX(Rates!$E$6:$E$15,MATCH(RepYear,Rates!$B$6:$B$15,0))")]
    for ref, nm, lab, f_ in fx:
        r = ref[1:]
        w(s, f"A{r}", f"{lab}  [name: {nm}]")
        w(s, ref, f_, fmt=NUM2, h="left")
        wb.defined_names[nm] = DefinedName(nm, attr_text=f"Setup!$B${r}")
    wb.defined_names["RepYear"] = DefinedName("RepYear", attr_text="Setup!$B$11")

    w(s, "A43", "Policy choices and transition (IFRS for SMEs Third Edition)", bold=True, color=NAVY)
    pol = [(44, "Analysis of expenses in profit or loss (5.11)", "By function", None, "Fixed in this model; nature items disclosed in note 6."),
           (45, "Interest paid - SCF classification (7.14)", "Operating", '"Operating,Financing"', "Apply consistently from period to period."),
           (46, "Interest and dividends received - SCF classification (7.14)", "Investing", '"Operating,Investing"', ""),
           (47, "Dividends paid - SCF classification (7.16)", "Financing", '"Financing,Operating"', ""),
           (48, "Date of initial application of the Third Edition (A2)", "=$B$13", None, "Beginning of the period in which the Third Edition is first applied (early application, A1)."),
           (49, "Framework applied in the previous financial statements", "CIFRS for SMEs (2015 edition)",
            '"CIFRS for SMEs (2015 edition),Full CIFRS,Tax basis or other"', "Judgement J-01 - drives the transition route below."),
           (50, "Transition route", '=IF($B$49="CIFRS for SMEs (2015 edition)","Appendix A (A1-A49)","Section 35 first-time adoption")', None, ""),
           (51, "Revenue transition choice for all contracts (A27-A36)", "To be decided",
            '"To be decided,Retrospective (A28 reliefs),Prospective"', "Management decision - not made by the model. Required before issue (Checks B6)."),
           (52, "Current-year closing rate confirmed as the NBC rate at the reporting date?", "No", '"Yes,No"', "Set to Yes only after replacing the provisional rate on Rates (30.18(a))."),
           (53, "Override: KHR '000 retained earnings at start of comparative year (from prior-year KHR statements)", None, None, "Leave blank to use RE x closing rate at that date (judgement J-02)."),
           (54, "Check tolerance (KHR '000 / US$)", 5, None, "Rounding tolerance used on Checks.")]
    for r, lab, v, lst, cmt in pol:
        w(s, f"A{r}", lab, wrap=True)
        if isinstance(v, str) and v.startswith("="):
            w(s, f"B{r}", v, fmt="d mmmm yyyy" if r == 48 else None, h="left")
        else:
            inp(s, f"B{r}", v, fmt=NUM if r == 53 else None, h="left")
        if lst:
            dv = DataValidation(type="list", formula1=lst, allow_blank=True)
            s.add_data_validation(dv)
            dv.add(f"B{r}")
        w(s, f"C{r}", cmt, size=8, color=GREY, wrap=True)
    back(s, "D1")

    # ---------------------------------------------------------------- Rates
    rt = sh["Rates"]
    title(rt, "Exchange rates - KHR per US$ (functional to presentation currency)")
    widths(rt, {"A": 6, "B": 8, "C": 14, "D": 14, "E": 10, "F": 14, "G": 14, "H": 62, "I": 14})
    hdr(rt, 5, ["No.", "Year", "Closing rate", "Average rate", "Divisor", "Closing factor (KHR '000 per US$)",
                "Average factor (KHR '000 per US$)", "Source / comment", "Used as"])
    for i, (yr, c_, a_, dv_, cmt) in enumerate(d["rates"]):
        r = 6 + i
        w(rt, f"A{r}", i + 1, h="center")
        inp(rt, f"B{r}", yr, fmt="0")
        inp(rt, f"C{r}", c_, fmt="#,##0")
        inp(rt, f"D{r}", a_, fmt="#,##0")
        inp(rt, f"E{r}", dv_, fmt="#,##0")
        w(rt, f"F{r}", f"=C{r}/E{r}", fmt=NUM2)
        w(rt, f"G{r}", f"=D{r}/E{r}", fmt=NUM2)
        if yr == 2026:
            cmt = "PROVISIONAL: NBC rate published 11 Dec 2026 (4,073). Replace with the NBC rate at 31 Dec 2026, then set Setup B52 = Yes (30.18(a))."
        w(rt, f"H{r}", cmt, size=8, color=RED if yr == 2026 else GREY)
        w(rt, f"I{r}", f'=IF(B{r}=RepYear,"Current year",IF(B{r}=RepYear-1,"Comparative",IF(B{r}=RepYear-2,"Opening comparative","")))', size=9)
    for r, t in [(17, "Method (IFRS for SMEs Section 30.18-30.19)"),
                 (18, "-  Assets and liabilities: closing rate at each reporting date (30.18(a))."),
                 (19, "-  Income and expenses: average rate for the year, an approximation of transaction-date rates when rates do not fluctuate significantly (30.18(b), 30.19)."),
                 (20, "-  All resulting exchange differences: other comprehensive income, accumulated in the translation reserve (30.18(c), 30.20)."),
                 (21, "-  Equity: share capital at historical rate (Setup B21); retained earnings rolled forward in KHR (opening + profit at average - dividends at average)."),
                 (22, "-  Do not overwrite historical years: comparatives depend on them. Divisor converts KHR to KHR '000.")]:
        w(rt, f"A{r}", t, bold=(r == 17), size=9 if r > 17 else 10)
    back(rt, "I1")

    # ---------------------------------------------------------------- COA
    co = sh["COA"]
    title(co, "ACAR chart of accounts (bilingual) with IFRS for SMEs 3E statement-line mapping")
    widths(co, {"A": 10, "B": 30, "C": 46, "D": 22, "E": 6, "F": 9, "G": 14, "H": 10, "I": 10, "J": 30, "K": 7, "L": 9, "M": 70})
    hdr(co, 5, ["ACAR code", "ឈ្មោះគណនី (Khmer)", "Account name (English)", "ជំពូកគណនី (Category)", "Dr/Cr", "Type",
                "Level", "Control account", "FS line", "FS line caption", "TB lines", "Status", "ACAR gap / IFRS for SMEs 3E note"])
    coa = {c[0]: c for c in d["coa"]}
    for code, eng, note in NEW_CODES:
        coa[code] = [code, "គណនីរង", eng, None, None, None, note]
    codes = sorted(coa)
    c0 = 6
    clast = c0 + len(codes) - 1
    new_set = {c[0] for c in NEW_CODES}
    for i, code in enumerate(codes):
        r = c0 + i
        row = coa[code]
        is_ctrl = code.endswith("00")
        inp(co, f"A{r}", code)
        w(co, f"B{r}", row[1], size=9)
        w(co, f"C{r}", row[2], size=9, color=BLUE if code in new_set else BLACK)
        if is_ctrl:
            w(co, f"D{r}", row[3], size=9)
            w(co, f"E{r}", row[4], size=9, h="center")
            w(co, f"F{r}", row[5], size=9, h="center")
        else:  # inherit from the control account so attributes stay consistent
            for col in "DEF":
                w(co, f"{col}{r}", f"=INDEX(${col}${c0}:${col}${clast},MATCH($H{r},$A${c0}:$A${clast},0))", size=9, h="center" if col != "D" else None)
        w(co, f"G{r}", "ACAR control" if is_ctrl else ("Sub-code (ACAR gap)" if code in new_set else "Sub-account"), size=9,
          fill=FILL_GAP if code in new_set else None)
        w(co, f"H{r}", f'=LEFT($A{r},5)&"00"', size=9, h="center")
        inp(co, f"I{r}", map_line(code))
        w(co, f"J{r}", f'=IFERROR(INDEX(Lines!$B$6:$B$60,MATCH($I{r},Lines!$A$6:$A$60,0)),"")', size=9)
        w(co, f"K{r}", f"=COUNTIF(TB!$B${TB0}:$B${TBN},$A{r})", h="center", size=9)
        w(co, f"L{r}", f'=IF($K{r}=0,"-",IF($I{r}="","MAP!",IF(COUNTIF($A${c0}:$A${clast},$H{r})=0,"parent?",IF(ISNA(MATCH($I{r},Lines!$A$6:$A$60,0)),"line?","mapped"))))', h="center", size=9)
        note = row[6] if code in new_set else NOTES_BY_CODE.get(code, "")
        w(co, f"M{r}", note, size=8, wrap=bool(note))
    co.conditional_formatting.add(f"L{c0}:L{clast}", FormulaRule(formula=[f'OR(L{c0}="MAP!",L{c0}="parent?",L{c0}="line?")'], fill=FILL_BAD))
    co.freeze_panes = "B6"
    co.auto_filter.ref = f"A5:M{clast}"
    w(co, f"A{clast + 2}", "Control account = first five digits + '00' (e.g. 5470116 rolls up to 5470100). Sub-codes marked 'ACAR gap' are documented substitutes where ACAR has no account (contract balances, finance leases, employee benefits).", size=8, italic=True)
    back(co, "M1")
    COA_RNG = (c0, clast)

    # ---------------------------------------------------------------- TB
    t = sh["TB"]
    title(t, "Trial balance - US$ (functional currency), coded to the ACAR chart of accounts")
    widths(t, {"A": 8, "B": 10, "C": 10, "D": 38, **{c: 12 for c in "EFGHIJKL"}, "M": 6, "N": 9, "O": 13, "P": 13})
    hdr(t, 4, ["Status", "ACAR code", "Acc No", "Account description"] + [None] * 8 + ["Rate", "FS line", "Current year", "Comparative"])
    for i in range(8):
        c = t.cell(row=4, column=5 + i, value=f"=Setup!$D${26 + i}")
        c.font = Font(name=F, bold=True, color=WHITE, size=9)
    t["O4"].value, t["P4"].value = "=RepYear", "=RepYear-1"
    for i, rowv in enumerate(d["tb"]):
        r = TB0 + i
        code, accno, desc = rowv[0], rowv[1], rowv[2]
        code = RECODE.get(accno, code)
        w(t, f"A{r}", f'=IF($B{r}="","",IF(COUNTIF(COA!$A${COA_RNG[0]}:$A${COA_RNG[1]},$B{r})=0,"code?",IF($N{r}="","map?","ok")))', size=9, h="center")
        inp(t, f"B{r}", code)
        if accno in RECODE:
            t[f"B{r}"].fill = FILL_GAP
        w(t, f"C{r}", accno, size=9)
        w(t, f"D{r}", desc, size=9)
        for j in range(8):
            col = "EFGHIJKL"[j]
            inp(t, f"{col}{r}", rowv[3 + j], fmt=NUM)
        w(t, f"M{r}", f'=IF($B{r}="","",IF(OR($B{r}="3370500",VALUE(LEFT($B{r},1))>=4),"A",IF(LEFT($B{r},1)="3","EQ","C")))', size=9, h="center")
        w(t, f"N{r}", f'=IFERROR(INDEX(COA!$I${COA_RNG[0]}:$I${COA_RNG[1]},MATCH($B{r},COA!$A${COA_RNG[0]}:$A${COA_RNG[1]},0)),"")', size=9, h="center")
        w(t, f"O{r}", f"=INDEX($E{r}:$L{r},MATCH(RepYear,$E$4:$L$4,0))", fmt=NUM)
        w(t, f"P{r}", f"=INDEX($E{r}:$L{r},MATCH(RepYear-1,$E$4:$L$4,0))", fmt=NUM)
    tot = TBN + 1
    w(t, f"D{tot}", "Total - all accounts (must be nil)", bold=True)
    for col in "EFGHIJKLOP":
        w(t, f"{col}{tot}", f"=ROUND(SUM({col}{TB0}:{col}{TBN}),0)", bold=True, fmt=NUM, border=TOPBOT)
    w(t, f"D{tot + 1}", "Profit for the year (= minus the sum of ACAR classes 4-7)", italic=True)
    for col in "EFGHIJKLOP":
        w(t, f"{col}{tot + 1}", "=-(" + "+".join(f'SUMIF($B${TB0}:$B${TBN},"{k}*",{col}{TB0}:{col}{TBN})' for k in "4567") + ")", fmt=NUM, italic=True)
    for k, txt in enumerate([
        "Conventions: US$ in units of one dollar; debits positive, credits negative.",
        "Column B is the ACAR code (COA sheet). Orange codes are documented ACAR-gap sub-codes applied in this update (see Review_Log R-21).",
        "Retained earnings (3370100) is the OPENING balance of each year; closing = opening + profit - dividends (SOCE).",
        "Rate: C = closing rate (assets, liabilities), A = average rate (income, expenses, dividends), EQ = equity handled in the SOCE (historical / roll-forward).",
        "Columns O:P pick the current and comparative year by RepYear (Setup B11) - statements roll forward automatically."]):
        w(t, f"D{tot + 3 + k}", txt, size=8, italic=True, color=GREY)
    t.conditional_formatting.add(f"A{TB0}:A{TBN}", FormulaRule(formula=[f'AND(A{TB0}<>"ok",A{TB0}<>"")'], fill=FILL_BAD))
    t.freeze_panes = "E5"
    back(t, "P1")

    # ---------------------------------------------------------------- Translate
    tr = sh["Translate"]
    title(tr, "Translated trial balance - KHR '000 (account by account)")
    widths(tr, {"A": 10, "B": 10, "C": 36, "D": 9, "E": 6, "F": 13, "G": 9, "H": 14, "I": 13, "J": 9, "K": 14})
    hdr(tr, 4, ["Acc No", "ACAR code", "Account description", "FS line", "Rate", "US$ current", "Factor", "KHR '000 current",
                "US$ comparative", "Factor", "KHR '000 comparative"])
    for i in range(len(d["tb"])):
        r = TB0 + i
        w(tr, f"A{r}", f"=TB!C{r}", size=9)
        w(tr, f"B{r}", f"=TB!B{r}", size=9)
        w(tr, f"C{r}", f"=TB!D{r}", size=9)
        w(tr, f"D{r}", f"=TB!N{r}", size=9, h="center")
        w(tr, f"E{r}", f"=TB!M{r}", size=9, h="center")
        w(tr, f"F{r}", f"=TB!O{r}", fmt=NUM)
        w(tr, f"G{r}", f'=IF($E{r}="C",FX_C,IF($E{r}="A",FX_A,0))', fmt=NUM2)
        w(tr, f"H{r}", f"=ROUND(F{r}*G{r},0)", fmt=NUM)
        w(tr, f"I{r}", f"=TB!P{r}", fmt=NUM)
        w(tr, f"J{r}", f'=IF($E{r}="C",FX_PC,IF($E{r}="A",FX_PA,0))', fmt=NUM2)
        w(tr, f"K{r}", f"=ROUND(I{r}*J{r},0)", fmt=NUM)
    w(tr, f"C{tot}", "Total (NOT nil: equity is translated in the SOCE and the difference is the translation reserve)", size=8, wrap=True)
    for col in "FHIK":
        w(tr, f"{col}{tot}", f"=SUM({col}{TB0}:{col}{TBN})", bold=True, fmt=NUM, border=TOPBOT)
    tr.freeze_panes = "D5"
    back(tr, "K1")

    # ---------------------------------------------------------------- FinInfo
    fi = sh["FinInfo"]
    title(fi, "Financial information not in the trial balance - US$ (functional currency)")
    widths(fi, {"A": 9, "B": 12, "C": 52, "D": 6, **{c: 11 for c in "EFGHIJKL"}, "M": 12, "N": 12})
    hdr(fi, 4, ["Status", "Code", "Description", "Rate"] + [None] * 8 + ["Current year", "Comparative"])
    for i in range(8):
        c = fi.cell(row=4, column=5 + i, value=f"=Setup!$D${26 + i}")
        c.font = Font(name=F, bold=True, color=WHITE, size=9)
    fi["M4"].value, fi["N4"].value = "=RepYear", "=RepYear-1"
    for i, rowv in enumerate(d["fin"]):
        r = FI0 + i
        code, desc, rate = rowv[0], rowv[1], rowv[2]
        section = desc is None
        if section:
            w(fi, f"B{r}", code, bold=True, color=NAVY, size=9)
            continue
        w(fi, f"A{r}", f'=IF($B{r}="","",IF(COUNTIF($B${FI0}:$B${FIN},$B{r})>1,"duplicate",IF(OR($D{r}="R",$D{r}="A",$D{r}="C"),"ok","rate?")))', size=9, h="center")
        w(fi, f"B{r}", code, size=9)
        w(fi, f"C{r}", desc, size=9)
        inp(fi, f"D{r}", rate, h="center")
        for j in range(8):
            v = rowv[3 + j]
            inp(fi, f"{'EFGHIJKL'[j]}{r}", v, fmt=NUM if (isinstance(v, (int, float)) and abs(v) >= 2) or rate != "R" else "0.0##")
        w(fi, f"M{r}", f"=INDEX($E{r}:$L{r},MATCH(RepYear,$E$4:$L$4,0))", fmt=NUM if rate != "R" else "0.0##")
        w(fi, f"N{r}", f"=INDEX($E{r}:$L{r},MATCH(RepYear-1,$E$4:$L$4,0))", fmt=NUM if rate != "R" else "0.0##")
    w(fi, f"C{FIN + 2}", "Rate: R = ratio / number (not translated); A = average rate; C = closing rate. Sign convention of the TB (debits +, credits -) for balances; movement items as described.", size=8, italic=True, color=GREY, wrap=True)
    w(fi, f"C{FIN + 3}", "Template residue: F-TAX% (28%) and F-TAXR01..04 come from another jurisdiction's template - not used; tax reconciliation is rebuilt at the Setup rate (Review_Log R-19).", size=8, italic=True, color=RED, wrap=True)
    fi.conditional_formatting.add(f"A{FI0}:A{FIN}", FormulaRule(formula=[f'AND(A{FI0}<>"ok",A{FI0}<>"")'], fill=FILL_BAD))
    fi.freeze_panes = "E5"
    back(fi, "N1")

    # ---------------------------------------------------------------- Lines
    ln = sh["Lines"]
    title(ln, "Financial statement lines - US$ from the TB by ACAR mapping, KHR from the translated TB")
    widths(ln, {"A": 10, "B": 42, "C": 8, "D": 5, "E": 13, "F": 13, "G": 12, "H": 12, "I": 14, "J": 14, "K": 15, "L": 15, "M": 50})
    hdr(ln, 5, ["Line", "Caption", "Statement", "Sign", "US$ per TB - CY", "US$ per TB - PY", "Reclass CY", "Reclass PY",
                "US$ presented CY", "US$ presented PY", "KHR '000 CY", "KHR '000 PY", "Basis"])
    cur_loans = (f'-({fin("F-1801G")}+{fin("F-1802G")})', f'-({fin("F-1801G", True)}+{fin("F-1802G", True)})')
    cur_lease = (f'-{fin("F-2301G")}', f'-{fin("F-2301G", True)}')
    empben = (f'-({fin("F-1602G")}+{fin("F-1603G")})', f'-({fin("F-1602G", True)}+{fin("F-1603G", True)})')
    reclass = {"BORR_NC": ("-", cur_loans), "BORR_C": ("", cur_loans), "LEASE_NC": ("-", cur_lease), "LEASE_C": ("", cur_lease),
               "PROV": ("-", empben), "EMPBEN": ("", empben)}
    basis = {"BORR_C": "TB 2250/2260 + current portion of 2340xxx loans (FinInfo F-1801G, F-1802G)",
             "LEASE_C": "Current portion of 2340401 (FinInfo F-2301G)", "EMPBEN": "Leave + bonuses carved out of 2230100 (FinInfo F-1602G, F-1603G) - Section 28",
             "DTA": "MAX(net DT, 0) - 29.37 net presentation", "DTL": "MAX(-net DT, 0)", "SC": "KHR at historical rate (FX_H)",
             "RES_TR": "Computed in SOCE (30.18(c))", "RE": "US$ and KHR roll-forward in SOCE", "DT": "1170100 + 2310100 (debit +)"}
    for code, cap, stmt, sign, note in LINES:
        r = LROW[code]
        w(ln, f"A{r}", code, bold=True, size=9)
        w(ln, f"B{r}", cap, size=9)
        w(ln, f"C{r}", stmt, size=9, h="center")
        w(ln, f"D{r}", sign, size=9, h="center")
        if code not in ("DTA", "DTL", "RES_TR"):
            w(ln, f"E{r}", f'=D{r}*SUMIFS(TB!$O${TB0}:$O${TBN},TB!$N${TB0}:$N${TBN},$A{r})', fmt=NUM)
            w(ln, f"F{r}", f'=D{r}*SUMIFS(TB!$P${TB0}:$P${TBN},TB!$N${TB0}:$N${TBN},$A{r})', fmt=NUM)
        if code in reclass:
            sg, (fc, fp) = reclass[code]
            w(ln, f"G{r}", f"={sg}({fc})", fmt=NUM)
            w(ln, f"H{r}", f"={sg}({fp})", fmt=NUM)
        if code == "DTA":
            w(ln, f"I{r}", f"=MAX(Lines!$E${LROW['DT']},0)", fmt=NUM)
            w(ln, f"J{r}", f"=MAX(Lines!$F${LROW['DT']},0)", fmt=NUM)
            w(ln, f"K{r}", f"=MAX(Lines!$K${LROW['DT']},0)", fmt=NUM)
            w(ln, f"L{r}", f"=MAX(Lines!$L${LROW['DT']},0)", fmt=NUM)
        elif code == "DTL":
            w(ln, f"I{r}", f"=MAX(-Lines!$E${LROW['DT']},0)", fmt=NUM)
            w(ln, f"J{r}", f"=MAX(-Lines!$F${LROW['DT']},0)", fmt=NUM)
            w(ln, f"K{r}", f"=MAX(-Lines!$K${LROW['DT']},0)", fmt=NUM)
            w(ln, f"L{r}", f"=MAX(-Lines!$L${LROW['DT']},0)", fmt=NUM)
        elif code == "RES_TR":
            w(ln, f"I{r}", 0, fmt=NUM)
            w(ln, f"J{r}", 0, fmt=NUM)
            w(ln, f"K{r}", "=SOCE!C17", fmt=NUM)
            w(ln, f"L{r}", "=SOCE!C11", fmt=NUM)
        elif code == "RE":
            w(ln, f"I{r}", "=SOCE!D29", fmt=NUM)
            w(ln, f"J{r}", "=SOCE!D23", fmt=NUM)
            w(ln, f"K{r}", "=SOCE!D17", fmt=NUM)
            w(ln, f"L{r}", "=SOCE!D11", fmt=NUM)
        elif code in ("SC", "OTHRES"):
            w(ln, f"I{r}", f"=E{r}+G{r}", fmt=NUM)
            w(ln, f"J{r}", f"=F{r}+H{r}", fmt=NUM)
            w(ln, f"K{r}", f"=ROUND(I{r}*FX_H,0)", fmt=NUM)
            w(ln, f"L{r}", f"=ROUND(J{r}*FX_H,0)", fmt=NUM)
        else:
            w(ln, f"I{r}", f"=E{r}+G{r}", fmt=NUM)
            w(ln, f"J{r}", f"=F{r}+H{r}", fmt=NUM)
            kc = f'=D{r}*SUMIFS(Translate!$H${TB0}:$H${TBN},Translate!$D${TB0}:$D${TBN},$A{r})'
            kp = f'=D{r}*SUMIFS(Translate!$K${TB0}:$K${TBN},Translate!$D${TB0}:$D${TBN},$A{r})'
            if code in reclass:
                kc += f"+ROUND(G{r}*FX_C,0)"
                kp += f"+ROUND(H{r}*FX_PC,0)"
            w(ln, f"K{r}", kc, fmt=NUM)
            w(ln, f"L{r}", kp, fmt=NUM)
        w(ln, f"M{r}", basis.get(code, "Sum of TB accounts mapped on COA column I" + ("" if stmt != "SCI" else " (average rate)")), size=8, color=GREY)
    lr = LROW[LINES[-1][0]] + 2
    w(ln, f"B{lr}", "Unused-line control: lines with no TB account must stay nil", italic=True, size=8)
    ln.freeze_panes = "C6"
    back(ln, "M1")

    # ---------------------------------------------------------------- statement helpers
    def stmt_header(ws, row, py=True, khr_only=False):
        widths(ws, {"A": 54, "B": 7, "C": 15, "D": 15, "E": 2, "F": 15, "G": 15, "H": 10})
        w(ws, f"B{row}", "Note", bold=True, size=9, h="center")
        w(ws, f"C{row}", "=RepYear", bold=True, h="right", fmt="0")
        w(ws, f"D{row}", "=RepYear-1" if py else "", bold=True, h="right", fmt="0")
        w(ws, f"F{row}", "=RepYear", bold=True, h="right", fmt="0")
        w(ws, f"G{row}", "=RepYear-1" if py else "", bold=True, h="right", fmt="0")
        w(ws, f"C{row + 1}", "KHR '000", bold=True, h="right", size=9)
        w(ws, f"D{row + 1}", "KHR '000" if py else "", bold=True, h="right", size=9)
        w(ws, f"F{row + 1}", "US$", bold=True, h="right", size=9, color=GREY)
        w(ws, f"G{row + 1}", "US$" if py else "", bold=True, h="right", size=9, color=GREY)
        w(ws, f"F{row - 1}", "Supplementary - functional currency", italic=True, size=8, color=GREY)
        for col in "CDFG":
            ws[f"{col}{row + 1}"].border = Border(bottom=thin)

    def line_row(ws, r, cap, code, note=None, bold=False, neg=False, ind=1):
        w(ws, f"A{r}", cap, bold=bold, ind=ind)
        if note:
            w(ws, f"B{r}", note, h="center", size=9)
        sg = "-" if neg else ""
        for col, lc in (("C", "K"), ("D", "L"), ("F", "I"), ("G", "J")):
            w(ws, f"{col}{r}", f"={sg}{L(code, lc)}", fmt=NUM, bold=bold, color=GREEN if col in "CD" else GREY)

    def sum_row(ws, r, cap, refs, bold=True, border=TOP, cols="CDFG"):
        w(ws, f"A{r}", cap, bold=bold)
        for col in cols:
            w(ws, f"{col}{r}", "=" + "+".join(f"{col}{x}" for x in refs), fmt=NUM, bold=bold, border=border)

    # ---------------------------------------------------------------- SCI
    sc = sh["SCI"]
    title(sc, "Statement of comprehensive income for the year ended", None)
    w(sc, "A2", '="Statement of comprehensive income for the year ended "&TEXT(Setup!$B$12,"d mmmm yyyy")', bold=True, size=11)
    w(sc, "A4", BANNER, bold=True, color=RED, size=9)
    w(sc, "A5", "Single statement; expenses analysed by function (Section 5.11(b)). Amounts in KHR '000 (presentation currency).", italic=True, size=8, color=GREY)
    stmt_header(sc, 7)
    r = 9
    rows_sci = {}
    for code, cap in [("REV", "Revenue"), ("COS", "Cost of sales")]:
        line_row(sc, r, cap, code, note=dict((l[0], l[4]) for l in LINES)[code])
        rows_sci[code] = r
        r += 1
    sum_row(sc, r, "Gross profit", [rows_sci["REV"], rows_sci["COS"]]); rows_sci["GP"] = r; r += 1
    for code, cap in [("OI", "Other income"), ("OGL", "Other gains and losses"), ("DIST", "Distribution costs"),
                      ("ADMIN", "Administrative expenses"), ("OTHEXP", "Other expenses")]:
        line_row(sc, r, cap, code, note=dict((l[0], l[4]) for l in LINES)[code])
        rows_sci[code] = r
        r += 1
    sum_row(sc, r, "Operating profit", [rows_sci["GP"]] + [rows_sci[k] for k in ("OI", "OGL", "DIST", "ADMIN", "OTHEXP")]); rows_sci["OP"] = r; r += 1
    for code, cap in [("FININC", "Finance income"), ("FINCOST", "Finance costs")]:
        line_row(sc, r, cap, code, note="7")
        rows_sci[code] = r
        r += 1
    sum_row(sc, r, "Profit before tax", [rows_sci["OP"], rows_sci["FININC"], rows_sci["FINCOST"]]); rows_sci["PBT"] = r; r += 1
    line_row(sc, r, "Income tax expense", "TAX", note="8"); rows_sci["TAX"] = r; r += 1
    sum_row(sc, r, "Profit for the year", [rows_sci["PBT"], rows_sci["TAX"]], border=TOPBOT); rows_sci["PROFIT"] = r; r += 2
    w(sc, f"A{r}", "Other comprehensive income", bold=True); r += 1
    w(sc, f"A{r}", "Item that will not be reclassified to profit or loss:", italic=True, size=9); r += 1
    w(sc, f"A{r}", "Exchange differences on translation from US$ (functional) to KHR (presentation currency)", ind=1, wrap=True)
    w(sc, f"B{r}", "16", h="center", size=9)
    w(sc, f"C{r}", "=SOCE!C15", fmt=NUM)
    w(sc, f"D{r}", "=SOCE!C9", fmt=NUM)
    w(sc, f"F{r}", 0, fmt=NUM, color=GREY)
    w(sc, f"G{r}", 0, fmt=NUM, color=GREY)
    rows_sci["OCI"] = r; r += 1
    sum_row(sc, r, "Total comprehensive income for the year", [rows_sci["PROFIT"], rows_sci["OCI"]], border=TOPBOT); rows_sci["TCI"] = r; r += 2
    w(sc, f"A{r}", "No tax effect arises on the translation difference: it does not affect taxable profit in US$.", italic=True, size=8, color=GREY)
    back(sc, "H1")

    # ---------------------------------------------------------------- SFP
    sp = sh["SFP"]
    title(sp, "Statement of financial position")
    w(sp, "A2", '="Statement of financial position as at "&TEXT(Setup!$B$12,"d mmmm yyyy")', bold=True, size=11)
    w(sp, "A4", BANNER, bold=True, color=RED, size=9)
    stmt_header(sp, 7)
    notes_of = dict((l[0], l[4]) for l in LINES)
    caps = dict((l[0], l[1]) for l in LINES)
    r = 9
    rows_sfp = {}

    def block(head, codes_, total_cap):
        nonlocal r
        w(sp, f"A{r}", head, bold=True); r += 1
        start = r
        for c_ in codes_:
            line_row(sp, r, caps[c_], c_, note=notes_of[c_] or None)
            rows_sfp[c_] = r
            r += 1
        sum_row(sp, r, total_cap, list(range(start, r)))
        res = r
        r += 2
        return res

    w(sp, f"A{r}", "ASSETS", bold=True, color=NAVY); r += 1
    rows_sfp["NCA"] = block("Non-current assets", ["PPE", "INVPROP", "INTANG", "NCFA", "DTA", "OTHNCA"], "Total non-current assets")
    rows_sfp["CA_T"] = block("Current assets", ["INV", "TR", "CA", "OCA", "CASH"], "Total current assets")
    sum_row(sp, r - 1, "Total assets", [rows_sfp["NCA"], rows_sfp["CA_T"]], border=TOPBOT); rows_sfp["TA"] = r - 1; r += 1
    w(sp, f"A{r}", "EQUITY AND LIABILITIES", bold=True, color=NAVY); r += 1
    rows_sfp["EQ"] = block("Equity", ["SC", "RES_TR", "OTHRES", "RE"], "Total equity")
    rows_sfp["NCL"] = block("Non-current liabilities", ["BORR_NC", "LEASE_NC", "DTL", "PROV_NC", "OTHNCL"], "Total non-current liabilities")
    rows_sfp["CL_T"] = block("Current liabilities", ["TP", "CL", "EMPBEN", "PROV", "BORR_C", "LEASE_C", "TAXPAY", "OCFL"], "Total current liabilities")
    sum_row(sp, r - 1, "Total liabilities", [rows_sfp["NCL"], rows_sfp["CL_T"]]); rows_sfp["TL"] = r - 1; r += 1
    sum_row(sp, r - 1, "Total equity and liabilities", [rows_sfp["EQ"], rows_sfp["TL"]], border=TOPBOT); rows_sfp["TEL"] = r - 1; r += 1
    w(sp, f"A{r}", "Balance check (total assets less total equity and liabilities)", italic=True, size=8, color=GREY)
    for col in "CDFG":
        w(sp, f"{col}{r}", f"={col}{rows_sfp['TA']}-{col}{rows_sfp['TEL']}", fmt=NUM, italic=True, size=8)
    rows_sfp["BAL"] = r
    back(sp, "H1")

    # ---------------------------------------------------------------- SOCE
    so = sh["SOCE"]
    title(so, "Statement of changes in equity")
    w(so, "A2", '="Statement of changes in equity for the year ended "&TEXT(Setup!$B$12,"d mmmm yyyy")', bold=True, size=11)
    w(so, "A4", BANNER, bold=True, color=RED, size=9)
    widths(so, {"A": 52, "B": 15, "C": 17, "D": 17, "E": 17, "F": 4, "G": 40})
    w(so, "A5", "KHR '000 (presentation currency)", bold=True, color=NAVY)
    hdr(so, 6, ["", "Share capital", "Translation reserve", "Retained earnings", "Total equity"])
    TA, TL = rows_sfp["TA"], rows_sfp["TL"]
    pr, pz = rows_sci["PROFIT"], None
    # rows 7..17 KHR
    w(so, "A7", '="Balance at "&TEXT(Setup!$B$16,"d mmmm yyyy")', bold=True)
    w(so, "B7", f"=ROUND(-{tbs('3360*', True)}*FX_H,0)", fmt=NUM)
    w(so, "D7", f'=IF(ISNUMBER(Setup!$B$53),Setup!$B$53,ROUND(-{tbs("3370100", True)}*FX_P2C,0))', fmt=NUM)
    w(so, "E7", f"=ROUND(-SUMIFS(TB!$P${TB0}:$P${TBN},TB!$M${TB0}:$M${TBN},\"EQ\")*FX_P2C,0)", fmt=NUM)
    w(so, "C7", "=E7-B7-D7", fmt=NUM)
    w(so, "G7", "Opening net assets x opening closing rate; reserve is the balance (J-02)", size=8, color=GREY)
    w(so, "A8", "Profit for the year", ind=1)
    w(so, "D8", f"=SCI!D{pr}", fmt=NUM)
    w(so, "A9", "Other comprehensive income - translation differences", ind=1)
    w(so, "C9", f"=(SFP!D{TA}-SFP!D{TL})-(E7+D8+D10)", fmt=NUM)
    w(so, "G9", "Derived: SFP net assets less (opening + profit - dividends); proved on Workings", size=8, color=GREY)
    w(so, "A10", "Dividends declared", ind=1)
    w(so, "D10", f"=-ROUND({tbs('3370500', True)}*FX_PA,0)", fmt=NUM)
    w(so, "A11", '="Balance at "&TEXT(Setup!$B$15,"d mmmm yyyy")', bold=True)
    for col in "BCD":
        w(so, f"{col}11", f"=SUM({col}7:{col}10)", fmt=NUM, bold=True, border=TOPBOT)
    w(so, "A13", '="Balance at "&TEXT(Setup!$B$13,"d mmmm yyyy")', bold=True)
    for col in "BCD":
        w(so, f"{col}13", f"={col}11", fmt=NUM)
    w(so, "B13", f"=ROUND(-{tbs('3360*')}*FX_H,0)", fmt=NUM)
    w(so, "G13", "Share capital at historical rate from the current-year TB", size=8, color=GREY)
    w(so, "A14", "Profit for the year", ind=1)
    w(so, "D14", f"=SCI!C{pr}", fmt=NUM)
    w(so, "A15", "Other comprehensive income - translation differences", ind=1)
    w(so, "C15", f"=(SFP!C{TA}-SFP!C{TL})-(E13+D14+D16)", fmt=NUM)
    w(so, "A16", "Dividends declared", ind=1)
    w(so, "D16", f"=-ROUND({tbs('3370500')}*FX_A,0)", fmt=NUM)
    w(so, "A17", '="Balance at "&TEXT(Setup!$B$12,"d mmmm yyyy")', bold=True)
    for col in "BCD":
        w(so, f"{col}17", f"=SUM({col}13:{col}16)", fmt=NUM, bold=True, border=TOPBOT)
    for rr in (8, 9, 10, 11, 13, 14, 15, 16, 17):
        w(so, f"E{rr}", f"=SUM(B{rr}:D{rr})", fmt=NUM, bold=rr in (11, 13, 17))
    # US$ block rows 19..29
    w(so, "A19", "US$ (functional currency) - supplementary", bold=True, color=GREY)
    hdr(so, 20, ["", "Share capital", "Translation reserve", "Retained earnings", "Total equity"])
    w(so, "A21", '="Balance at "&TEXT(Setup!$B$16,"d mmmm yyyy")', bold=True)
    w(so, "B21", f"=-{tbs('3360*', True)}", fmt=NUM)
    w(so, "C21", 0, fmt=NUM)
    w(so, "D21", f"=-{tbs('3370100', True)}", fmt=NUM)
    w(so, "A22", "Profit for the year", ind=1)
    w(so, "D22", f"=SCI!G{pr}", fmt=NUM)
    w(so, "A23", "Dividends declared", ind=1)
    w(so, "D23", f"=-{tbs('3370500', True)}", fmt=NUM)
    w(so, "A24", '="Balance at "&TEXT(Setup!$B$15,"d mmmm yyyy")', bold=True)
    for col in "BCD":
        w(so, f"{col}24", f"=SUM({col}21:{col}23)", fmt=NUM, bold=True, border=TOPBOT)
    w(so, "A26", "Profit for the year", ind=1)
    w(so, "D26", f"=SCI!F{pr}", fmt=NUM)
    w(so, "A27", "Dividends declared", ind=1)
    w(so, "D27", f"=-{tbs('3370500')}", fmt=NUM)
    w(so, "A28", "Share capital issued / (redeemed)", ind=1)
    w(so, "B28", f"=-{tbs('3360*')}-B24", fmt=NUM)
    w(so, "A29", '="Balance at "&TEXT(Setup!$B$12,"d mmmm yyyy")', bold=True)
    for col in "BCD":
        w(so, f"{col}29", f"={col}24+SUM({col}26:{col}28)", fmt=NUM, bold=True, border=TOPBOT)
    w(so, "C29", 0, fmt=NUM, bold=True, border=TOPBOT)
    for rr in (21, 22, 23, 24, 26, 27, 28, 29):
        w(so, f"E{rr}", f"=SUM(B{rr}:D{rr})", fmt=NUM, bold=rr in (24, 29))
    w(so, "A31", "No translation reserve exists in the functional currency; it arises only on translation to KHR (30.18(c)). SIRE (3.18) cannot be used because OCI exists.",
      italic=True, size=8, color=GREY, wrap=True)
    so.row_dimensions[31].height = 24
    back(so, "G1")
    # Lines RE US$ link rows: PY closing = D24, CY = D29
    ln[f"J{LROW['RE']}"].value = "=SOCE!D24"
    ln[f"I{LROW['RE']}"].value = "=SOCE!D29"

    # ---------------------------------------------------------------- Workings
    wk = sh["Workings"]
    title(wk, "Workings - PPE / intangibles roll-forward, cash-flow derivation (US$), translation proof")
    widths(wk, {"A": 44, **{c: 12 for c in "BCDEFGHIJKLMNOPQRSTUVWX"}})
    back(wk, "X1")
    # --- PPE classes
    ppe_classes = [("Land and buildings", ["1090100", "1090200", "1090300"], ["1090900"], 1),
                   ("Plant and equipment", ["1090400"], ["1091000"], 2),
                   ("Furniture and fittings", ["1090600"], ["1091200"], 3),
                   ("Office equipment", ["1090700"], ["1091300"], 4),
                   ("Computer equipment", ["1090800", "1090801"], ["1091400", "1091401"], 5),
                   ("Motor vehicles", ["1090500"], ["1091100"], 6)]
    int_classes = [("Goodwill", ["1110101"], ["1110201"], 1), ("Trademarks", ["1110102"], ["1110202"], 2),
                   ("Software", ["1110103"], ["1110203"], 3)]

    def roll_table(r0, name, classes, cost_fmt, ad_fmt):
        w(wk, f"A{r0}", name, bold=True, color=NAVY)
        hdr(wk, r0 + 1, ["Class", "Cost PY", "Cost CY", "Accum PY", "Accum CY", "Disposal cost", "Disposal accum",
                         "Impairment cost", "Impairment accum", "Additions", "NBV disposed", "Impairment", "Depreciation / amortisation",
                         "Opening NBV", "Closing NBV", "Check", "KHR opening", "KHR additions", "KHR disposals", "KHR impairment",
                         "KHR depn / amort", "KHR exchange diff", "KHR closing"])
        rws = []
        for i, (cls, cost, ad, n) in enumerate(classes):
            r = r0 + 2 + i
            rws.append(r)
            w(wk, f"A{r}", cls)
            w(wk, f"B{r}", "=" + "+".join(tbs(c, True) for c in cost), fmt=NUM)
            w(wk, f"C{r}", "=" + "+".join(tbs(c) for c in cost), fmt=NUM)
            w(wk, f"D{r}", "=" + "+".join(tbs(c, True) for c in ad), fmt=NUM)
            w(wk, f"E{r}", "=" + "+".join(tbs(c) for c in ad), fmt=NUM)
            w(wk, f"F{r}", "=" + fin(cost_fmt.format(n=n, t="D")), fmt=NUM)
            w(wk, f"G{r}", "=" + fin(ad_fmt.format(n=n, t="D")), fmt=NUM)
            w(wk, f"H{r}", "=" + fin(cost_fmt.format(n=n, t="I")), fmt=NUM)
            w(wk, f"I{r}", "=" + fin(ad_fmt.format(n=n, t="I")), fmt=NUM)
            w(wk, f"J{r}", f"=(C{r}-B{r})-F{r}-H{r}", fmt=NUM)
            w(wk, f"K{r}", f"=-F{r}+G{r}", fmt=NUM)
            w(wk, f"L{r}", f"=-H{r}+I{r}", fmt=NUM)
            w(wk, f"M{r}", f"=-(E{r}-D{r})-G{r}-I{r}", fmt=NUM)
            w(wk, f"N{r}", f"=B{r}+D{r}", fmt=NUM)
            w(wk, f"O{r}", f"=C{r}+E{r}", fmt=NUM)
            w(wk, f"P{r}", f"=N{r}+J{r}-K{r}-L{r}-M{r}-O{r}", fmt=NUM)
            w(wk, f"Q{r}", f"=ROUND(N{r}*FX_PC,0)", fmt=NUM)
            w(wk, f"R{r}", f"=ROUND(J{r}*FX_A,0)", fmt=NUM)
            w(wk, f"S{r}", f"=ROUND(K{r}*FX_A,0)", fmt=NUM)
            w(wk, f"T{r}", f"=ROUND(L{r}*FX_A,0)", fmt=NUM)
            w(wk, f"U{r}", f"=ROUND(M{r}*FX_A,0)", fmt=NUM)
            w(wk, f"W{r}", f"=ROUND(O{r}*FX_C,0)", fmt=NUM)
            w(wk, f"V{r}", f"=W{r}-(Q{r}+R{r}-S{r}-T{r}-U{r})", fmt=NUM)
        tr_ = rws[-1] + 1
        w(wk, f"A{tr_}", "Total", bold=True)
        for col in "BCDEFGHIJKLMNOPQRSTUVW":
            w(wk, f"{col}{tr_}", f"=SUM({col}{rws[0]}:{col}{rws[-1]})", fmt=NUM, bold=True, border=TOP)
        return rws, tr_

    ppe_rows, PPE_T = roll_table(4, "A. Property, plant and equipment - current-year roll-forward (US$ and KHR '000)", ppe_classes, "F-000{n}{t}", "F-010{n}{t}")
    int_rows, INT_T = roll_table(PPE_T + 3, "B. Intangible assets - current-year roll-forward (US$ and KHR '000)", int_classes, "F-020{n}{t}", "F-030{n}{t}")
    w(wk, f"A{INT_T + 1}", "FinInfo convention: disposal / impairment of cost is the signed change in cost; disposal / impairment of accumulated depreciation is entered negative and reverses accumulated depreciation.", size=8, italic=True, color=GREY)

    # --- Cash-flow workings (US$ CY)
    cf0 = INT_T + 4
    w(wk, f"A{cf0}", "C. Statement of cash flows - derivation in US$ (current year); KHR = US$ x average rate", bold=True, color=NAVY)
    hdr(wk, cf0 + 1, ["Item", "US$", "Formula logic"])
    W = {}
    inter = f"-{tbs('2220401')}"
    inter_py = f"-{tbs('2220401', True)}"
    items = [
        ("PBT", "Profit before tax", f"=SCI!F{rows_sci['PBT']}", "SCI"),
        ("DEP", "Depreciation", f"={tbs('5520*')}-{tbs('5520800')}", "TB 5520100-5520700"),
        ("AMORT", "Amortisation", f"={tbs('5520800')}", "TB 5520800"),
        ("IMP", "Impairment of property, plant and equipment", f"=L{PPE_T}", "Workings A"),
        ("DISPGL", "Loss / (gain) on disposal of property, plant and equipment", f"={tbs('5550200')}", "TB 5550200 (debit = loss)"),
        ("FININC", "Finance income", f"=-SCI!F{rows_sci['FININC']}", "Removed from operating; shown per 7.14 switch"),
        ("FINCOST", "Finance costs", f"=-SCI!F{rows_sci['FINCOST']}", "Added back; interest paid shown separately"),
        ("DPROV", "Increase / (decrease) in provisions and employee benefit accruals",
         f"=({L('PROV', 'I')}+{L('EMPBEN', 'I')}+{L('PROV_NC', 'I')})-({L('PROV', 'J')}+{L('EMPBEN', 'J')}+{L('PROV_NC', 'J')})", "SFP movement"),
        ("DINV", "(Increase) / decrease in inventories", f"=-({L('INV', 'I')}-{L('INV', 'J')})", "SFP movement"),
        ("DTR", "(Increase) / decrease in trade and other receivables", f"=-({L('TR', 'I')}-{L('TR', 'J')}+{L('OCA', 'I')}-{L('OCA', 'J')})", "SFP movement"),
        ("DCA", "(Increase) / decrease in contract assets", f"=-({L('CA', 'I')}-{L('CA', 'J')})", "SFP movement"),
        ("DTP", "Increase / (decrease) in trade and other payables (excluding interest payable)",
         f"=({L('TP', 'I')}-{L('TP', 'J')})-(({inter})-({inter_py}))", "SFP movement less 2220401"),
        ("DCL", "Increase / (decrease) in contract liabilities", f"=({L('CL', 'I')}-{L('CL', 'J')})", "SFP movement"),
        ("CGO", "Cash generated from operations", None, "Sum of the above"),
        ("INTPAID", "Interest paid", f"=-(B{{FINCOST}}-(({inter})-({inter_py})))", "Finance costs less increase in interest payable"),
        ("DTEXP", "Deferred tax expense / (income)", f"=-({L('DT', 'E')}-{L('DT', 'F')})", "Movement in net DT (no DT through OCI)"),
        ("CURTAX", "Current tax expense", f"=-SCI!F{rows_sci['TAX']}-B{{DTEXP}}", "Tax expense less deferred tax"),
        ("TAXPAID", "Income tax paid", f"=-(B{{CURTAX}}-({L('TAXPAY', 'I')}-{L('TAXPAY', 'J')}))", "Current tax less increase in tax payable"),
        ("INTREC", "Interest received", f"=-({tbs('5560*')}+{tbs('44306*')})", "Assumes no interest receivable"),
        ("DIVREC", "Dividends received", f"=-{tbs('44307*')}", "Assumes no dividend receivable"),
        ("NEWLEASE", "New finance leases (non-cash)", f"={fin('F-LEASENEW')}", "FinInfo F-LEASENEW"),
        ("PPEPUR", "Purchases of property, plant and equipment", f"=-(J{PPE_T}-B{{NEWLEASE}})", "Additions less assets acquired under finance leases"),
        ("PPEPRO", "Proceeds from disposal of property, plant and equipment", f"=K{PPE_T}-B{{DISPGL}}", "NBV disposed less loss on disposal"),
        ("INTPUR", "Purchases of intangible assets", f"=-J{INT_T}", "Workings B additions"),
        ("NCFAPUR", "Purchases of other financial assets", f"=-({L('NCFA', 'I')}-{L('NCFA', 'J')})", "Net movement (J-10: no disposals)"),
        ("LOANNEW", "Proceeds from borrowings", f"={fin('F-LOANNEW')}", "FinInfo F-LOANNEW"),
        ("LOANREP", "Repayment of borrowings",
         f"=-(B{{LOANNEW}}-(({L('BORR_NC', 'I')}+{L('BORR_C', 'I')})-({L('BORR_NC', 'J')}+{L('BORR_C', 'J')})))", "New loans less net increase"),
        ("LEASEPAY", "Payment of finance lease liabilities",
         f"=-(B{{NEWLEASE}}-(({L('LEASE_NC', 'I')}+{L('LEASE_C', 'I')})-({L('LEASE_NC', 'J')}+{L('LEASE_C', 'J')})))", "New leases less net increase"),
        ("DIVPAID", "Dividends paid", f"=-({tbs('3370500')}-({L('OCFL', 'I')}-{L('OCFL', 'J')}))", "Declared less increase in dividends payable"),
    ]
    r = cf0 + 2
    for key, cap, f_, logic in items:
        W[key] = r
        r += 1
    for key, cap, f_, logic in items:
        rr = W[key]
        w(wk, f"A{rr}", cap, bold=key == "CGO")
        if key == "CGO":
            f_ = "=" + "+".join(f"B{W[k]}" for k in ("PBT", "DEP", "AMORT", "IMP", "DISPGL", "FININC", "FINCOST", "DPROV", "DINV", "DTR", "DCA", "DTP", "DCL"))
        f_ = f_.replace("{FINCOST}", str(W["FINCOST"])).replace("{DTEXP}", str(W["DTEXP"])).replace("{CURTAX}", str(W["CURTAX"])) \
            .replace("{NEWLEASE}", str(W["NEWLEASE"])).replace("{DISPGL}", str(W["DISPGL"])).replace("{LOANNEW}", str(W["LOANNEW"]))
        w(wk, f"B{rr}", f_, fmt=NUM, bold=key == "CGO", border=TOP if key == "CGO" else None)
        w(wk, f"C{rr}", logic, size=8, color=GREY)
    # --- translation proof
    tp0 = r + 2
    w(wk, f"A{tp0}", "D. Translation proof - OCI recomputed independently of the SOCE (30.18(c))", bold=True, color=NAVY)
    hdr(wk, tp0 + 1, ["Component (KHR '000)", "Current year", "Comparative", "Logic"])
    TP = {}
    comp = [
        ("NAO", "Opening net assets (US$)", f"=SOCE!E24", f"=SOCE!E21", "US$ SOCE"),
        ("A", "(a) Opening net assets x (closing rate - opening rate)", "=ROUND(B{NAO}*(FX_C-FX_PC),0)", "=ROUND(C{NAO}*(FX_PC-FX_P2C),0)", "Retranslation of opening net assets"),
        ("B", "(b) Profit: US$ x closing rate - KHR at average", f"=ROUND(SCI!F{pr}*FX_C,0)-SCI!C{pr}", f"=ROUND(SCI!G{pr}*FX_PC,0)-SCI!D{pr}", "Income and expenses at average vs closing"),
        ("C", "(c) Dividends: KHR at average - US$ x closing rate", f"=-SOCE!D16-ROUND(-SOCE!D27*FX_C,0)", f"=-SOCE!D10-ROUND(-SOCE!D23*FX_PC,0)", "Dividends at average vs closing"),
        ("TOT", "Translation difference (a) + (b) + (c)", "=B{A}+B{B}+B{C}", "=C{A}+C{B}+C{C}", ""),
        ("OCI", "OCI per SOCE / SCI", "=SOCE!C15", "=SOCE!C9", ""),
        ("DIFF", "Difference (rounding only)", "=B{OCI}-B{TOT}", "=C{OCI}-C{TOT}", "Must be within tolerance"),
    ]
    r = tp0 + 2
    for key, *_ in comp:
        TP[key] = r
        r += 1
    for key, cap, fc, fp, logic in comp:
        rr = TP[key]
        rep = lambda s_: s_.replace("{NAO}", str(TP["NAO"])).replace("{A}", str(TP["A"])).replace("{B}", str(TP["B"])).replace("{C}", str(TP["C"])) \
            .replace("{OCI}", str(TP["OCI"])).replace("{TOT}", str(TP["TOT"]))
        w(wk, f"A{rr}", cap, bold=key in ("TOT", "DIFF"))
        w(wk, f"B{rr}", rep(fc), fmt=NUM)
        w(wk, f"C{rr}", rep(fp), fmt=NUM)
        w(wk, f"D{rr}", logic, size=8, color=GREY)
    w(wk, f"A{r + 1}", "Comparative opening rate = closing rate of the year before the comparative year (FX_P2C). Share capital at historical rate does not move.", size=8, italic=True, color=GREY)
    # --- financing liabilities reconciliation (US$)
    fl0 = r + 3
    w(wk, f"A{fl0}", "E. Liabilities from financing activities (US$)", bold=True, color=NAVY)
    hdr(wk, fl0 + 1, ["", "Borrowings", "Finance leases", "Dividends payable", "Total"])
    FL = {}
    flr = [("OPEN", "Opening balance", f"={L('BORR_NC', 'J')}+{L('BORR_C', 'J')}", f"={L('LEASE_NC', 'J')}+{L('LEASE_C', 'J')}", f"={L('OCFL', 'J')}"),
           ("CASHIN", "Cash inflows", f"=B{W['LOANNEW']}", "=0", "=0"),
           ("CASHOUT", "Cash outflows", f"=B{W['LOANREP']}", f"=B{W['LEASEPAY']}", f"=B{W['DIVPAID']}"),
           ("NONCASH", "Non-cash: new leases / dividends declared", "=0", f"=B{W['NEWLEASE']}", f"={tbs('3370500')}"),
           ("CLOSE", "Closing balance", None, None, None),
           ("SFP", "Per SFP", f"={L('BORR_NC', 'I')}+{L('BORR_C', 'I')}", f"={L('LEASE_NC', 'I')}+{L('LEASE_C', 'I')}", f"={L('OCFL', 'I')}"),
           ("DIFF", "Difference", None, None, None)]
    r = fl0 + 2
    for key, *_ in flr:
        FL[key] = r
        r += 1
    for key, cap, b_, c_, d_ in flr:
        rr = FL[key]
        w(wk, f"A{rr}", cap, bold=key in ("CLOSE", "DIFF"))
        for col, f_ in (("B", b_), ("C", c_), ("D", d_)):
            if key == "CLOSE":
                f_ = f"=SUM({col}{FL['OPEN']}:{col}{FL['NONCASH']})"
            if key == "DIFF":
                f_ = f"={col}{FL['CLOSE']}-{col}{FL['SFP']}"
            w(wk, f"{col}{rr}", f_, fmt=NUM, bold=key in ("CLOSE", "DIFF"))
        w(wk, f"E{rr}", f"=SUM(B{rr}:D{rr})", fmt=NUM, bold=key in ("CLOSE", "DIFF"))

    # ---------------------------------------------------------------- SCF
    cf = sh["SCF"]
    title(cf, "Statement of cash flows")
    w(cf, "A2", '="Statement of cash flows for the year ended "&TEXT(Setup!$B$12,"d mmmm yyyy")', bold=True, size=11)
    w(cf, "A4", BANNER, bold=True, color=RED, size=9)
    w(cf, "A5", "Indirect method (7.8). Classification of interest and dividends per Setup B45:B47 (7.14-7.16). KHR = US$ cash flows x average rate (30.19 / 7.11).", italic=True, size=8, color=GREY)
    stmt_header(cf, 7, py=False)
    w(cf, "D8", "n/a", h="right", size=9, color=RED)
    w(cf, "G8", "n/a", h="right", size=9, color=RED)
    r = 9
    CF = {}

    def cf_line(cap, usd, bold=False, ind=1, key=None):
        nonlocal r
        w(cf, f"A{r}", cap, bold=bold, ind=ind)
        w(cf, f"F{r}", usd, fmt=NUM, color=GREY, bold=bold)
        w(cf, f"C{r}", f"=ROUND(F{r}*FX_A,0)", fmt=NUM, bold=bold)
        if key:
            CF[key] = r
        r += 1

    def cf_sum(cap, keys, key, border=TOP):
        nonlocal r
        w(cf, f"A{r}", cap, bold=True)
        for col in "CF":
            w(cf, f"{col}{r}", "=" + "+".join(f"{col}{CF[k]}" for k in keys), fmt=NUM, bold=True, border=border)
        CF[key] = r
        r += 1

    wb_ = lambda k: f"=Workings!$B${W[k]}"
    w(cf, f"A{r}", "Cash flows from operating activities", bold=True, color=NAVY); r += 1
    for k, cap in [("PBT", "Profit before tax"), ("DEP", "Depreciation"), ("AMORT", "Amortisation"), ("IMP", "Impairment of property, plant and equipment"),
                   ("DISPGL", "Loss / (gain) on disposal of property, plant and equipment"), ("FININC", "Finance income"), ("FINCOST", "Finance costs"),
                   ("DPROV", "Increase / (decrease) in provisions and employee benefit accruals"), ("DINV", "(Increase) / decrease in inventories"),
                   ("DTR", "(Increase) / decrease in trade and other receivables"), ("DCA", "(Increase) / decrease in contract assets"),
                   ("DTP", "Increase / (decrease) in trade and other payables"), ("DCL", "Increase / (decrease) in contract liabilities")]:
        cf_line(cap, wb_(k), key=k)
    cf[f"C{CF['PBT']}"].value = f"=SCI!C{rows_sci['PBT']}"   # KHR profit before tax ties exactly to the SCI
    cf_sum("Cash generated from operations", ["PBT", "DEP", "AMORT", "IMP", "DISPGL", "FININC", "FINCOST", "DPROV", "DINV", "DTR", "DCA", "DTP", "DCL"], "CGO")
    cf_line("Interest paid", f'=IF(Setup!$B$45="Operating",Workings!$B${W["INTPAID"]},0)', key="INTPAID_O")
    cf_line("Interest received", f'=IF(Setup!$B$46="Operating",Workings!$B${W["INTREC"]},0)', key="INTREC_O")
    cf_line("Dividends received", f'=IF(Setup!$B$46="Operating",Workings!$B${W["DIVREC"]},0)', key="DIVREC_O")
    cf_line("Dividends paid", f'=IF(Setup!$B$47="Operating",Workings!$B${W["DIVPAID"]},0)', key="DIVPAID_O")
    cf_line("Income tax paid", wb_("TAXPAID"), key="TAXPAID")
    cf_sum("Net cash from operating activities", ["CGO", "INTPAID_O", "INTREC_O", "DIVREC_O", "DIVPAID_O", "TAXPAID"], "NOP")
    r += 1
    w(cf, f"A{r}", "Cash flows from investing activities", bold=True, color=NAVY); r += 1
    cf_line("Purchases of property, plant and equipment", wb_("PPEPUR"), key="PPEPUR")
    cf_line("Proceeds from disposal of property, plant and equipment", wb_("PPEPRO"), key="PPEPRO")
    cf_line("Purchases of intangible assets", wb_("INTPUR"), key="INTPUR")
    cf_line("Purchases of other financial assets", wb_("NCFAPUR"), key="NCFAPUR")
    cf_line("Interest received", f'=IF(Setup!$B$46="Investing",Workings!$B${W["INTREC"]},0)', key="INTREC_I")
    cf_line("Dividends received", f'=IF(Setup!$B$46="Investing",Workings!$B${W["DIVREC"]},0)', key="DIVREC_I")
    cf_sum("Net cash used in investing activities", ["PPEPUR", "PPEPRO", "INTPUR", "NCFAPUR", "INTREC_I", "DIVREC_I"], "NINV")
    r += 1
    w(cf, f"A{r}", "Cash flows from financing activities", bold=True, color=NAVY); r += 1
    cf_line("Proceeds from borrowings", wb_("LOANNEW"), key="LOANNEW")
    cf_line("Repayment of borrowings", wb_("LOANREP"), key="LOANREP")
    cf_line("Payment of finance lease liabilities", wb_("LEASEPAY"), key="LEASEPAY")
    cf_line("Interest paid", f'=IF(Setup!$B$45="Financing",Workings!$B${W["INTPAID"]},0)', key="INTPAID_F")
    cf_line("Dividends paid", f'=IF(Setup!$B$47="Financing",Workings!$B${W["DIVPAID"]},0)', key="DIVPAID_F")
    cf_sum("Net cash from / (used in) financing activities", ["LOANNEW", "LOANREP", "LEASEPAY", "INTPAID_F", "DIVPAID_F"], "NFIN")
    r += 1
    cf_sum("Net increase / (decrease) in cash and cash equivalents", ["NOP", "NINV", "NFIN"], "NET")
    w(cf, f"A{r}", "Cash and cash equivalents at beginning of year", ind=1)
    w(cf, f"C{r}", f"={L('CASH', 'L')}", fmt=NUM)
    w(cf, f"F{r}", f"={L('CASH', 'J')}", fmt=NUM, color=GREY)
    CF["OPEN"] = r; r += 1
    w(cf, f"A{r}", "Effect of exchange rate changes on cash and cash equivalents", ind=1)
    w(cf, f"C{r}", f"={L('CASH', 'K')}-C{CF['OPEN']}-C{CF['NET']}", fmt=NUM)
    w(cf, f"F{r}", 0, fmt=NUM, color=GREY)
    CF["FX"] = r; r += 1
    w(cf, f"A{r}", "Cash and cash equivalents at end of year", bold=True)
    w(cf, f"B{r}", "14", h="center", size=9)
    for col in "CF":
        w(cf, f"{col}{r}", f"=SUM({col}{CF['NET']}:{col}{CF['FX']})", fmt=NUM, bold=True, border=TOPBOT)
    CF["CLOSE"] = r; r += 2
    w(cf, f"A{r}", "FX effect proof: opening cash US$ x (closing - opening rate) + net cash flow US$ x (closing - average rate)", size=8, italic=True, color=GREY)
    w(cf, f"C{r}", f"=ROUND(F{CF['OPEN']}*(FX_C-FX_PC)+F{CF['NET']}*(FX_C-FX_A),0)", fmt=NUM, size=8, italic=True)
    CF["FXPROOF"] = r; r += 1
    w(cf, f"A{r}", "Comparative statement of cash flows NOT presented: balances at the end of the year before the comparative year (TB) were not provided. Section 3.14 requires comparatives - OPEN item (Checks B4).",
      size=8, color=RED, wrap=True, bold=True)
    cf.row_dimensions[r].height = 24
    r += 1
    w(cf, f"A{r}", "Non-cash transactions (7.18): assets acquired under finance leases are excluded from investing cash flows - see notes 9 and 18.", size=8, italic=True, color=GREY)
    back(cf, "H1")

    # ---------------------------------------------------------------- Notes
    nt = sh["Notes"]
    title(nt, "Notes to the financial statements")
    w(nt, "A2", '="Notes to the financial statements for the year ended "&TEXT(Setup!$B$12,"d mmmm yyyy")', bold=True, size=11)
    w(nt, "A4", BANNER, bold=True, color=RED, size=9)
    widths(nt, {"A": 46, "B": 14, "C": 14, "D": 14, "E": 14, "F": 14, "G": 14, "H": 14})
    back(nt, "I1")
    N = {}
    r = 6

    def head(no, text):
        nonlocal r
        r += 1
        w(nt, f"A{r}", f"{no}.  {text}", bold=True, color=NAVY, size=11)
        N[no] = r
        r += 1

    def para(text, color=BLACK, italic=False, h=30):
        nonlocal r
        c = w(nt, f"A{r}", text, wrap=True, color=color, italic=italic, size=9)
        nt.merge_cells(f"A{r}:H{r}")
        nt.row_dimensions[r].height = h
        r += 1
        return c

    def cols_hdr(py=True):
        nonlocal r
        w(nt, f"C{r}", "=RepYear", bold=True, fmt="0", h="right")
        w(nt, f"D{r}", "=RepYear-1" if py else "", bold=True, fmt="0", h="right")
        w(nt, f"F{r}", "=RepYear", bold=True, fmt="0", h="right", color=GREY)
        w(nt, f"G{r}", "=RepYear-1" if py else "", bold=True, fmt="0", h="right", color=GREY)
        r += 1
        for col, t_ in (("C", "KHR '000"), ("D", "KHR '000" if py else ""), ("F", "US$"), ("G", "US$" if py else "")):
            w(nt, f"{col}{r}", t_, bold=True, size=8, h="right", border=Border(bottom=thin))
        r += 1

    def row4(cap, usd_cy, usd_py, rate="C", khr_cy=None, khr_py=None, bold=False, border=None):
        """usd formulas without '='. KHR = explicit or ROUND(usd x rate)."""
        nonlocal r
        w(nt, f"A{r}", cap, bold=bold, ind=0 if bold else 1, size=9)
        fc, fp = ("FX_C", "FX_PC") if rate == "C" else ("FX_A", "FX_PA")
        w(nt, f"F{r}", f"={usd_cy}" if usd_cy is not None else None, fmt=NUM, color=GREY, bold=bold, border=border)
        w(nt, f"G{r}", f"={usd_py}" if usd_py is not None else None, fmt=NUM, color=GREY, bold=bold, border=border)
        w(nt, f"C{r}", f"={khr_cy}" if khr_cy else (f"=ROUND(F{r}*{fc},0)" if usd_cy is not None else None), fmt=NUM, bold=bold, border=border)
        w(nt, f"D{r}", f"={khr_py}" if khr_py else (f"=ROUND(G{r}*{fp},0)" if usd_py is not None else None), fmt=NUM, bold=bold, border=border)
        r += 1
        return r - 1

    def total4(cap, r1, r2, border=TOP):
        nonlocal r
        w(nt, f"A{r}", cap, bold=True, size=9)
        for col in "CDFG":
            w(nt, f"{col}{r}", f"=SUM({col}{r1}:{col}{r2})", fmt=NUM, bold=True, border=border)
        r += 1
        return r - 1

    def acct(sign, pat, cy=True):
        return f"{sign}{tbs(pat, not cy)}"

    def acct_khr(sign, pat, cy=True):
        return f"{sign}{trs(pat, not cy)}"

    head(1, "General information and statement of compliance")
    para('=Setup!$B$4&" is a private limited company incorporated in "&Setup!$B$6&" (registration "&Setup!$B$5&"). Its principal activity is the manufacture and sale of fruit and vegetable juices."', h=26)
    para('="These financial statements have been prepared in accordance with the IFRS for SMEs Accounting Standard (Third Edition, issued February 2025), adopted in Cambodia as CIFRS for SMEs. The Third Edition is effective for annual periods beginning on or after 1 January 2027; the company has applied it early, from "&TEXT(Setup!$B$48,"d mmmm yyyy")&" (A1). [Compliance statement to be confirmed by the directors - Governance]"', h=40)
    head(2, "Basis of preparation, functional and presentation currency")
    para('="Functional currency: "&Setup!$B$7&" - the currency of the primary economic environment (sales prices, costs and financing are mainly in US$; Section 30.2-30.5). Presentation currency: "&Setup!$B$8&", in "&Setup!$B$9&", as required for statutory filing in Cambodia. US$ figures are shown as supplementary information."', h=40)
    para("Translation to the presentation currency (Section 30.18-30.19): assets and liabilities at the closing rate at each reporting date; income, expenses and cash flows at the average rate for the year; share capital at the historical rate; dividends at the average rate. All resulting exchange differences are recognised in other comprehensive income and accumulated in the foreign currency translation reserve (note 16).", h=40)
    w(nt, f"A{r}", "Exchange rates used (KHR per US$)", bold=True, size=9)
    w(nt, f"C{r}", "=RepYear", bold=True, fmt="0", h="right"); w(nt, f"D{r}", "=RepYear-1", bold=True, fmt="0", h="right"); r += 1
    w(nt, f"A{r}", "Closing rate", ind=1, size=9)
    w(nt, f"C{r}", "=INDEX(Rates!$C$6:$C$15,MATCH(RepYear,Rates!$B$6:$B$15,0))", fmt="#,##0")
    w(nt, f"D{r}", "=INDEX(Rates!$C$6:$C$15,MATCH(RepYear-1,Rates!$B$6:$B$15,0))", fmt="#,##0"); r += 1
    w(nt, f"A{r}", "Average rate", ind=1, size=9)
    w(nt, f"C{r}", "=INDEX(Rates!$D$6:$D$15,MATCH(RepYear,Rates!$B$6:$B$15,0))", fmt="#,##0")
    w(nt, f"D{r}", "=INDEX(Rates!$D$6:$D$15,MATCH(RepYear-1,Rates!$B$6:$B$15,0))", fmt="#,##0"); r += 1
    para("The financial statements are prepared on the historical cost basis and on a going concern basis.", h=16)

    head(3, "Material accounting policy information")
    for txt in [
        "Revenue (Section 23): sales of juice are recognised at the point in time when control transfers on delivery, at the transaction price net of VAT and expected rebates. Contract assets arise when goods are delivered before an unconditional right to payment; contract liabilities when consideration is received in advance.",
        "Property, plant and equipment (Section 17): cost less accumulated depreciation and impairment, straight-line at the rates disclosed in FinInfo (land is not depreciated). Intangible assets (Sections 18-19): cost less amortisation; goodwill amortised over 10 years.",
        "Leases (Section 20): finance leases are recognised as assets and liabilities at the lower of fair value and present value of minimum lease payments; operating lease payments are expensed on a straight-line basis.",
        "Financial instruments (Section 11): receivables and loans at amortised cost less impairment; the equity investment measurement basis is subject to judgement J-06. Inventories (Section 13): lower of cost and estimated selling price less costs to complete and sell.",
        "Employee benefits (Section 28): short-term benefits (salaries, leave, bonuses) are recognised as employees render service. Income tax (Section 29): current tax at the enacted rate; deferred tax on timing differences, presented net where a legal right of offset exists."]:
        para(txt, h=38)
    head(4, "Critical judgements and key sources of estimation uncertainty (Sections 8.6-8.7)")
    para("Significant judgements and assumptions are listed in the Governance sheet, section C (register), and must be concluded by management before issue. They include the functional currency, the opening KHR equity, land / building split, measurement of the equity investment, allocation of expenses by function, minimum tax, and the revenue transition choice. Going concern: the directors' assessment covering at least 12 months from the reporting date is required (3.8-3.9) - [to be completed by the directors].", h=50)

    head(5, "Revenue from contracts with customers")
    cols_hdr()
    a = row4("Fruit juice", acct("-", "4430101"), acct("-", "4430101", False), "A", acct_khr("-", "4430101"), acct_khr("-", "4430101", False))
    row4("Vegetable juice", acct("-", "4430102"), acct("-", "4430102", False), "A", acct_khr("-", "4430102"), acct_khr("-", "4430102", False))
    row4("Other revenue (ACAR 4430100-4431000 other than interest and dividends)",
         f"-({tbs('443*')}-{tbs('4430101')}-{tbs('4430102')}-{tbs('44306*')}-{tbs('44307*')})",
         f"-({tbs('443*', True)}-{tbs('4430101', True)}-{tbs('4430102', True)}-{tbs('44306*', True)}-{tbs('44307*', True)})", "A",
         f"-({trs('443*')}-{trs('4430101')}-{trs('4430102')}-{trs('44306*')}-{trs('44307*')})",
         f"-({trs('443*', True)}-{trs('4430101', True)}-{trs('4430102', True)}-{trs('44306*', True)}-{trs('44307*', True)})")
    N["REV_T"] = total4("Total revenue (all recognised at a point in time)", a, r - 1)
    w(nt, f"A{r}", "Contract balances", bold=True, size=9); r += 1
    N["CA"] = row4("Contract assets", L("CA", "I"), L("CA", "J"), "C", L("CA", "K"), L("CA", "L"))
    N["CL"] = row4("Contract liabilities", L("CL", "I"), L("CL", "J"), "C", L("CL", "K"), L("CL", "L"))
    row4("Revenue recognised from opening contract liabilities", fin("F-CLREV"), fin("F-CLREV", True), "A")
    row4("Impairment losses recognised on contract assets", fin("F-CAIMP"), fin("F-CAIMP", True), "A")

    head(6, "Expenses by nature (Section 5.11(b)) and other expense information")
    cols_hdr()
    N["DEP"] = row4("Depreciation of property, plant and equipment", f"{tbs('5520*')}-{tbs('5520800')}", f"{tbs('5520*', True)}-{tbs('5520800', True)}", "A",
                    f"{trs('5520*')}-{trs('5520800')}", f"{trs('5520*', True)}-{trs('5520800', True)}")
    N["AMORT"] = row4("Amortisation of intangible assets", tbs("5520800"), tbs("5520800", True), "A", trs("5520800"), trs("5520800", True))
    N["EMP"] = row4("Employee benefits expense (salaries and wages)", tbs("5470116"), tbs("5470116", True), "A", trs("5470116"), trs("5470116", True))
    row4("Operating lease expense", fin("F-OLEASEXP"), fin("F-OLEASEXP", True), "A")
    para("Depreciation, amortisation and salaries are included in administrative expenses (judgement J-09: production share not yet allocated to cost of sales).", italic=True, h=16)

    head(7, "Finance income and finance costs")
    cols_hdr()
    a = row4("Interest income", f"-({tbs('5560*')}+{tbs('44306*')})", f"-({tbs('5560*', True)}+{tbs('44306*', True)})", "A",
             f"-({trs('5560*')}+{trs('44306*')})", f"-({trs('5560*', True)}+{trs('44306*', True)})")
    row4("Dividend income (Section 11 - not revenue)", f"-{tbs('44307*')}", f"-{tbs('44307*', True)}", "A", f"-{trs('44307*')}", f"-{trs('44307*', True)}")
    N["FININC"] = total4("Finance income", a, r - 1)
    a = row4("Interest on finance leases", fin("E-06G01G"), fin("E-06G01G", True), "A")
    row4("Interest on bank borrowings", f"{tbs('5570*')}-{fin('E-06G01G')}", f"{tbs('5570*', True)}-{fin('E-06G01G', True)}", "A",
         f"{trs('5570*')}-C{r - 1}", f"{trs('5570*', True)}-D{r - 1}")
    N["FINCOST"] = total4("Finance costs", a, r - 1)

    head(8, "Income tax")
    cols_hdr()
    a = row4("Current tax", f"Workings!B{W['CURTAX']}", None, "A")
    row4("Deferred tax", f"Workings!B{W['DTEXP']}", None, "A")
    N["TAX_T"] = total4("Income tax expense", a, r - 1)
    w(nt, f"G{N['TAX_T']}", f"=-SCI!G{rows_sci['TAX']}", fmt=NUM, bold=True, border=TOP, color=GREY)
    w(nt, f"D{N['TAX_T']}", f"=-SCI!D{rows_sci['TAX']}", fmt=NUM, bold=True, border=TOP)
    w(nt, f"D{a}", "n/a", h="right", size=8, color=RED)
    w(nt, f"A{r}", "Reconciliation of tax expense to accounting profit", bold=True, size=9); r += 1
    N["PBT"] = row4("Profit before tax", f"SCI!F{rows_sci['PBT']}", f"SCI!G{rows_sci['PBT']}", "A", f"SCI!C{rows_sci['PBT']}", f"SCI!D{rows_sci['PBT']}")
    N["EXP"] = row4('="Tax at the Cambodian rate of "&TEXT(Setup!$B$18,"0%")', f"ROUND(F{r - 1}*Setup!$B$18,0)", f"ROUND(G{r - 1}*Setup!$B$18,0)", "A",
                    f"ROUND(C{r - 1}*Setup!$B$18,0)", f"ROUND(D{r - 1}*Setup!$B$18,0)")
    nt[f"A{N['EXP']}"].value = '="Tax at the Cambodian rate of "&TEXT(Setup!$B$18,"0%")'
    N["UNEXP"] = row4("Non-deductible expenses, exempt income and other items - analysis required (J-13)",
                      f"-SCI!F{rows_sci['TAX']}-F{N['EXP']}", f"-SCI!G{rows_sci['TAX']}-G{N['EXP']}", "A",
                      f"-SCI!C{rows_sci['TAX']}-C{N['EXP']}", f"-SCI!D{rows_sci['TAX']}-D{N['EXP']}")
    total4("Income tax expense", N["EXP"], N["UNEXP"])
    row4("Effective tax rate", f"-SCI!F{rows_sci['TAX']}/SCI!F{rows_sci['PBT']}", f"-SCI!G{rows_sci['TAX']}/SCI!G{rows_sci['PBT']}", "A", "F" + str(r), "G" + str(r))
    for col in "CDFG":
        nt[f"{col}{r - 1}"].number_format = PCT
    N["TAXPAY"] = row4("Current tax liability at year end", L("TAXPAY", "I"), L("TAXPAY", "J"), "C", L("TAXPAY", "K"), L("TAXPAY", "L"))
    para("Current tax at the enacted rate; the current / deferred split of the comparative year needs the prior-year opening deferred tax balance (not provided). Minimum tax: judgement J-12.", italic=True, h=26)

    head(9, "Property, plant and equipment")
    for blk, cols_ in (("US$", "JKLMNO"), ("KHR '000", "QRSTUVW")):
        w(nt, f"A{r}", f"Current-year movement - {blk}", bold=True, size=9)
        for j, (cls, *_rest) in enumerate(ppe_classes):
            w(nt, f"{'BCDEFG'[j]}{r}", cls, bold=True, size=8, h="center", wrap=True)
        w(nt, f"H{r}", "Total", bold=True, size=8, h="center")
        nt.row_dimensions[r].height = 26
        r += 1
        if blk == "US$":
            rows_mv = [("Opening carrying amount", "N"), ("Additions", "J"), ("Disposals (carrying amount)", "K"), ("Impairment", "L"),
                       ("Depreciation", "M"), ("Closing carrying amount", "O")]
            sg = {"K": "-", "L": "-", "M": "-"}
        else:
            rows_mv = [("Opening carrying amount (opening rate)", "Q"), ("Additions (average rate)", "R"), ("Disposals (average rate)", "S"),
                       ("Impairment (average rate)", "T"), ("Depreciation (average rate)", "U"), ("Exchange differences", "V"), ("Closing carrying amount (closing rate)", "W")]
            sg = {"S": "-", "T": "-", "U": "-"}
        for cap, wc in rows_mv:
            w(nt, f"A{r}", cap, size=9, bold=cap.startswith("Closing"))
            for j, wr in enumerate(ppe_rows):
                w(nt, f"{'BCDEFG'[j]}{r}", f"={sg.get(wc, '')}Workings!{wc}{wr}", fmt=NUM, size=9, bold=cap.startswith("Closing"))
            w(nt, f"H{r}", f"=SUM(B{r}:G{r})", fmt=NUM, bold=True, size=9)
            if cap.startswith("Closing"):
                for col in "BCDEFGH":
                    nt[f"{col}{r}"].border = TOP
                N["PPE_" + ("USD" if blk == "US$" else "KHR")] = r
            r += 1
        r += 1
    N["PPE_LEASE"] = row4("Carrying amount of assets held under finance leases (included above)", fin("F-00L"), fin("F-00L", True), "C")
    para("Comparative-year movement not presented: needs balances at the start of the comparative year (Checks B4). Land and buildings: split pending (J-05).", italic=True, color=RED, h=24)

    head(10, "Intangible assets")
    for blk, wc_map in (("US$", [("Opening carrying amount", "N", ""), ("Additions", "J", ""), ("Amortisation", "M", "-"), ("Closing carrying amount", "O", "")]),
                        ("KHR '000", [("Opening (opening rate)", "Q", ""), ("Additions (average rate)", "R", ""), ("Amortisation (average rate)", "U", "-"),
                                      ("Exchange differences", "V", ""), ("Closing (closing rate)", "W", "")])):
        w(nt, f"A{r}", f"Current-year movement - {blk}", bold=True, size=9)
        for j, (cls, *_rest) in enumerate(int_classes):
            w(nt, f"{'BCD'[j]}{r}", cls, bold=True, size=8, h="center")
        w(nt, f"E{r}", "Total", bold=True, size=8, h="center")
        r += 1
        for cap, wc, sg_ in wc_map:
            w(nt, f"A{r}", cap, size=9, bold=cap.startswith("Closing"))
            for j, wr in enumerate(int_rows):
                w(nt, f"{'BCD'[j]}{r}", f"={sg_}Workings!{wc}{wr}", fmt=NUM, size=9)
            w(nt, f"E{r}", f"=SUM(B{r}:D{r})", fmt=NUM, bold=True, size=9)
            if cap.startswith("Closing"):
                N["INT_" + ("USD" if blk == "US$" else "KHR")] = r
            r += 1
        r += 1
    para("Goodwill is amortised over 10 years (Section 19.23 when the useful life cannot be estimated reliably) - useful lives are judgements.", italic=True, h=16)

    head(11, "Other financial assets")
    cols_hdr()
    a = row4("Equity investment - XYZ (measurement basis: judgement J-06)", tbs("1190100"), tbs("1190100", True), "C", trs("1190100"), trs("1190100", True))
    row4("Fixed deposit - Bank One (maturity over three months)", tbs("1190101"), tbs("1190101", True), "C", trs("1190101"), trs("1190101", True))
    row4("Other (ACAR 1120-1150)", f"{L('NCFA', 'I')}-{tbs('1190100')}-{tbs('1190101')}", f"{L('NCFA', 'J')}-{tbs('1190100', True)}-{tbs('1190101', True)}", "C",
         f"{L('NCFA', 'K')}-C{r - 2}-C{r - 1}", f"{L('NCFA', 'L')}-D{r - 2}-D{r - 1}")
    N["NCFA"] = total4("Total other financial assets", a, r - 1)

    head(12, "Inventories")
    cols_hdr()
    a = row4("Raw materials and consumables (1030300)", tbs("1030300"), tbs("1030300", True), "C", trs("1030300"), trs("1030300", True))
    row4("Work in progress (1030200)", tbs("1030200"), tbs("1030200", True), "C", trs("1030200"), trs("1030200", True))
    row4("Finished goods (1030100)", tbs("1030100"), tbs("1030100", True), "C", trs("1030100"), trs("1030100", True))
    N["INV"] = total4("Total inventories", a, r - 1)

    head(13, "Trade and other receivables")
    cols_hdr()
    a = row4("Trade receivables (1020200)", tbs("1020200"), tbs("1020200", True), "C", trs("1020200"), trs("1020200", True))
    row4("Loans and advances (1020201)", tbs("1020201"), tbs("1020201", True), "C", trs("1020201"), trs("1020201", True))
    row4("Other receivables (1020202)", tbs("1020202"), tbs("1020202", True), "C", trs("1020202"), trs("1020202", True))
    row4("Prepayments and advances (1020600)", tbs("1020600"), tbs("1020600", True), "C", trs("1020600"), trs("1020600", True))
    row4("Other (ACAR 1020100, 1020300-1020500, other current assets)", f"{L('TR', 'I')}+{L('OCA', 'I')}-SUM(F{a}:F{r - 1})", f"{L('TR', 'J')}+{L('OCA', 'J')}-SUM(G{a}:G{r - 1})", "C",
         f"{L('TR', 'K')}+{L('OCA', 'K')}-SUM(C{a}:C{r - 1})", f"{L('TR', 'L')}+{L('OCA', 'L')}-SUM(D{a}:D{r - 1})")
    N["TR"] = total4("Total trade and other receivables", a, r - 1)
    row4("Included above: amounts due by related parties", fin("F-08G"), fin("F-08G", True), "C")
    w(nt, f"A{r}", "Ageing of trade receivables (US$)", bold=True, size=9); r += 1
    ag0 = r
    for code_, cap in (("F-DB<301", "Less than 30 days"), ("F-DB<601", "30 to 60 days"), ("F-DB<901", "60 to 90 days"), ("F-DB90+1", "Over 90 days")):
        row4(cap, fin(code_), fin(code_, True), "C")
    N["AGE"] = total4("Total per ageing analysis (must equal trade receivables)", ag0, r - 1)
    para("Ageing for the current year is not in FinInfo (only the 2027 column is populated) - OPEN data gap (Checks B2). No figures have been estimated.", italic=True, color=RED, h=24)

    head(14, "Cash and cash equivalents")
    cols_hdr()
    a = row4("Cash on hand (1010100)", tbs("1010100"), tbs("1010100", True), "C", trs("1010100"), trs("1010100", True))
    row4("Balances with banks (1010200)", tbs("1010200"), tbs("1010200", True), "C", trs("1010200"), trs("1010200", True))
    row4("Other cash equivalents (1010300-1010600)", f"{L('CASH', 'I')}-F{a}-F{a + 1}", f"{L('CASH', 'J')}-G{a}-G{a + 1}", "C",
         f"{L('CASH', 'K')}-C{a}-C{a + 1}", f"{L('CASH', 'L')}-D{a}-D{a + 1}")
    N["CASH"] = total4("Total cash and cash equivalents", a, r - 1)

    head(15, "Share capital")
    cols_hdr()
    row4("Authorised shares (number)", fin("F-SCAUTH"), fin("F-SCAUTH", True), "C", fin("F-SCAUTH"), fin("F-SCAUTH", True))
    row4("Par value per share (US$)", fin("F-SCPAR"), fin("F-SCPAR", True), "C", fin("F-SCPAR"), fin("F-SCPAR", True))
    row4("Issued and fully paid shares (number)", f"{L('SC', 'I')}/F{r - 1}", f"{L('SC', 'J')}/G{r - 1}", "C", f"F{r}", f"G{r}")
    N["SC"] = row4("Share capital (KHR at historical rate)", L("SC", "I"), L("SC", "J"), "C", L("SC", "K"), L("SC", "L"))

    head(16, "Foreign currency translation reserve")
    cols_hdr()
    a = row4("At beginning of year", None, None, "C", "SOCE!C13", "SOCE!C7")
    row4("Exchange differences on translation to KHR (OCI)", None, None, "C", "SOCE!C15", "SOCE!C9")
    N["RES"] = total4("At end of year", a, r - 1)
    para(f"Analysis of the current-year difference: see Workings section D (opening net assets retranslated, profit and dividends at average vs closing rate). The reserve is not reclassified to profit or loss.", italic=True, h=24)

    head(17, "Borrowings")
    cols_hdr()
    a = row4("Bank One - secured (2340201)", f"-{tbs('2340201')}", f"-{tbs('2340201', True)}", "C", f"-{trs('2340201')}", f"-{trs('2340201', True)}")
    row4("Bank Two - secured (2340202)", f"-{tbs('2340202')}", f"-{tbs('2340202', True)}", "C", f"-{trs('2340202')}", f"-{trs('2340202', True)}")
    row4("Other borrowings and overdrafts", f"{L('BORR_NC', 'E')}+{L('BORR_C', 'E')}-F{a}-F{a + 1}", f"{L('BORR_NC', 'F')}+{L('BORR_C', 'F')}-G{a}-G{a + 1}", "C",
         f"{L('BORR_NC', 'K')}+{L('BORR_C', 'K')}-C{a}-C{a + 1}", f"{L('BORR_NC', 'L')}+{L('BORR_C', 'L')}-D{a}-D{a + 1}")
    N["BORR_T"] = total4("Total borrowings", a, r - 1)
    row4("of which current (FinInfo F-1801G, F-1802G)", L("BORR_C", "I"), L("BORR_C", "J"), "C", L("BORR_C", "K"), L("BORR_C", "L"))
    row4("of which non-current", L("BORR_NC", "I"), L("BORR_NC", "J"), "C", L("BORR_NC", "K"), L("BORR_NC", "L"))
    w(nt, f"A{r}", "Reconciliation of liabilities from financing activities - current year (US$)", bold=True, size=9); r += 1
    for k, cap in (("OPEN", "Opening"), ("CASHIN", "Proceeds (cash)"), ("CASHOUT", "Repayments (cash)"), ("NONCASH", "Non-cash: new finance leases / dividends declared"), ("CLOSE", "Closing")):
        w(nt, f"A{r}", cap, size=9, ind=1, bold=k == "CLOSE")
        for col, wc in (("B", "B"), ("C", "C"), ("D", "D"), ("E", "E")):
            w(nt, f"{col}{r}", f"=Workings!{wc}{FL[k]}", fmt=NUM, size=9, bold=k == "CLOSE")
        r += 1
    w(nt, f"B{r - 6}", "Borrowings", bold=True, size=8, h="center"); w(nt, f"C{r - 6}", "Leases", bold=True, size=8, h="center")
    w(nt, f"D{r - 6}", "Dividends", bold=True, size=8, h="center"); w(nt, f"E{r - 6}", "Total", bold=True, size=8, h="center")
    w(nt, f"A{r}", "Maturity of loans (contractual, US$)", bold=True, size=9); r += 1
    m0 = r
    for code_, cap in (("F-FI01Y2", "Within 1 year"), ("F-FI12Y2", "1 to 2 years"), ("F-FI25Y2", "2 to 5 years"), ("F-FI5+Y2", "Over 5 years")):
        row4(cap, fin(code_), fin(code_, True), "C")
    N["MAT"] = total4("Total contractual maturities", m0, r - 1)
    para("Loan maturity data for the current year is not in FinInfo - OPEN data gap (Checks B3).", italic=True, color=RED, h=16)

    head(18, "Finance lease liabilities (Section 20)")
    cols_hdr()
    a = row4("Current portion", L("LEASE_C", "I"), L("LEASE_C", "J"), "C", L("LEASE_C", "K"), L("LEASE_C", "L"))
    row4("Non-current portion", L("LEASE_NC", "I"), L("LEASE_NC", "J"), "C", L("LEASE_NC", "K"), L("LEASE_NC", "L"))
    N["LEASE_T"] = total4("Total finance lease liabilities (present value)", a, r - 1)
    a = row4("Minimum lease payments within 1 year", fin("F-FI01Y3"), fin("F-FI01Y3", True), "C")
    row4("Minimum lease payments 1 to 5 years", f"{fin('F-FI12Y3')}+{fin('F-FI25Y3')}", f"{fin('F-FI12Y3', True)}+{fin('F-FI25Y3', True)}", "C")
    row4("Minimum lease payments over 5 years", fin("F-FI5+Y3"), fin("F-FI5+Y3", True), "C")
    N["MLP"] = total4("Total minimum lease payments", a, r - 1)
    row4("Less: future finance charges", f"-(F{r - 1}-F{N['LEASE_T']})", f"-(G{r - 1}-G{N['LEASE_T']})", "C", f"-(C{r - 1}-C{N['LEASE_T']})", f"-(D{r - 1}-D{N['LEASE_T']})")

    head(19, "Deferred tax")
    cols_hdr()
    a = row4("Prepayments", fin("F-2201G"), fin("F-2201G", True), "C")
    row4("Provisions and accruals", fin("F-2202G"), fin("F-2202G", True), "C")
    row4("Finance leases", fin("F-2203G"), fin("F-2203G", True), "C")
    N["DT_T"] = total4("Net deferred tax liability / (asset)", a, r - 1)
    N["DT_SFP"] = row4("Per statement of financial position: DTL less DTA", f"{L('DTL', 'I')}-{L('DTA', 'I')}", f"{L('DTL', 'J')}-{L('DTA', 'J')}", "C",
                       f"{L('DTL', 'K')}-{L('DTA', 'K')}", f"{L('DTL', 'L')}-{L('DTA', 'L')}")
    para("Deferred tax is presented net (29.37) and as non-current (29.36). The ledger account 2310100 held a debit balance (asset) in the comparative year - re-class to 1170100.", italic=True, h=24)

    head(20, "Trade and other payables")
    cols_hdr()
    a = row4("Trade payables (2220100)", f"-{tbs('2220100')}", f"-{tbs('2220100', True)}", "C", f"-{trs('2220100')}", f"-{trs('2220100', True)}")
    row4("Accruals (2220400)", f"-{tbs('2220400')}", f"-{tbs('2220400', True)}", "C", f"-{trs('2220400')}", f"-{trs('2220400', True)}")
    row4("Interest payable (2220401)", f"-{tbs('2220401')}", f"-{tbs('2220401', True)}", "C", f"-{trs('2220401')}", f"-{trs('2220401', True)}")
    row4("VAT and other taxes payable (2240100-2240400, 2240600-2240700)", f"-({tbs('2240*')}-{tbs('2240500')})", f"-({tbs('2240*', True)}-{tbs('2240500', True)})", "C",
         f"-({trs('2240*')}-{trs('2240500')})", f"-({trs('2240*', True)}-{trs('2240500', True)})")
    row4("Other payables (2220200, 2220402, 2280100)", f"{L('TP', 'I')}-SUM(F{a}:F{r - 1})", f"{L('TP', 'J')}-SUM(G{a}:G{r - 1})", "C",
         f"{L('TP', 'K')}-SUM(C{a}:C{r - 1})", f"{L('TP', 'L')}-SUM(D{a}:D{r - 1})")
    N["TP"] = total4("Total trade and other payables", a, r - 1)
    row4("Included above: amounts due to related parties", f"-{fin('F-12G')}", f"-{fin('F-12G', True)}", "C")

    head(21, "Provisions (Section 21) and employee benefit accruals (Section 28) - current-year movement, US$")
    w(nt, f"B{r}", "Claims", bold=True, size=8, h="center"); w(nt, f"C{r}", "Leave", bold=True, size=8, h="center")
    w(nt, f"D{r}", "Bonuses", bold=True, size=8, h="center"); w(nt, f"E{r}", "Total", bold=True, size=8, h="center"); r += 1
    mv0 = r
    for cap, kind in (("Opening", "O"), ("Charged to profit or loss", "C"), ("Reversed unused", "R"), ("Utilised (derived)", "U"), ("Closing", "X")):
        w(nt, f"A{r}", cap, size=9, ind=1, bold=kind == "X")
        for j, n in enumerate(("1601", "1602", "1603")):
            col = "BCD"[j]
            if kind == "O":
                f_ = f"=-{fin(f'F-{n}G', True)}"
            elif kind == "C":
                f_ = f"={fin(f'F-{n}C')}"
            elif kind == "R":
                f_ = f"=-{fin(f'F-{n}R')}"
            elif kind == "X":
                f_ = f"=-{fin(f'F-{n}G')}"
            else:
                f_ = f"={col}{mv0 + 4}-{col}{mv0}-{col}{mv0 + 1}-{col}{mv0 + 2}"
            w(nt, f"{col}{r}", f_, fmt=NUM, size=9, bold=kind == "X")
        w(nt, f"E{r}", f"=SUM(B{r}:D{r})", fmt=NUM, size=9, bold=True)
        r += 1
    N["PROV_MV"] = r - 1
    cols_hdr()
    a = row4("Provisions - claims (Section 21)", L("PROV", "I"), L("PROV", "J"), "C", L("PROV", "K"), L("PROV", "L"))
    N["EMPBEN"] = row4("Employee benefit accruals - leave and bonuses (Section 28)", L("EMPBEN", "I"), L("EMPBEN", "J"), "C", L("EMPBEN", "K"), L("EMPBEN", "L"))
    N["PROV_T"] = total4("Total (TB 2230100)", a, r - 1)

    head(22, "Operating lease commitments (lessee)")
    cols_hdr()
    a = row4("Within one year", fin("F-OLEASEP1"), fin("F-OLEASEP1", True), "C")
    row4("Between one and five years", fin("F-OLEASEP5"), fin("F-OLEASEP5", True), "C")
    row4("Later than five years", fin("F-OLEASEP9"), fin("F-OLEASEP9", True), "C")
    total4("Total future minimum lease payments", a, r - 1)

    head(23, "Related parties (Section 33)")
    cols_hdr()
    row4("Key management personnel compensation", fin("F-REMUN"), fin("F-REMUN", True), "A")
    row4("Expenses paid by the shareholder on behalf of the company", fin("F-RPEXP"), fin("F-RPEXP", True), "A")
    row4("Cash advances made to the shareholder", fin("F-RPADV"), fin("F-RPADV", True), "A")
    row4("Amounts due by related parties at year end", fin("F-08G"), fin("F-08G", True), "C")
    row4("Amounts due to related parties at year end", f"-{fin('F-12G')}", f"-{fin('F-12G', True)}", "C")
    para("Names of related parties and the nature of relationships - [to be completed by the preparer].", italic=True, h=16)

    head(24, "Contingent liabilities and events after the reporting period (Section 32)")
    para(f'=IF({fin("F-CONT01")}=0,"No contingent liabilities were identified at the reporting date.","Contingent liabilities: US$ "&TEXT({fin("F-CONT01")},"#,##0")&" - nature to be described.")&" "&IF({fin("F-EVENT01")}=0,"No adjusting or non-adjusting events were identified up to the date of authorisation [to be confirmed at sign-off].","Event after the reporting period: US$ "&TEXT({fin("F-EVENT01")},"#,##0")&" - nature to be described.")', h=30)

    head(25, "Transition to the IFRS for SMEs Accounting Standard (Third Edition)")
    para('="Route: "&Setup!$B$50&". Date of initial application: "&TEXT(Setup!$B$48,"d mmmm yyyy")&". Amended sections are applied retrospectively under Section 10 except where Appendix A provides otherwise (A2); comparative amounts are not required for the 10.13(b) line-item effect in the current period (A3)."', h=38)
    para('="Revenue (Section 23): the company "&IF(Setup!$B$51="To be decided","[has not yet decided whether to apply the new revenue requirements retrospectively (A28 reliefs) or prospectively (A32-A36) - management decision required]","applies the revenue requirements "&LOWER(Setup!$B$51))&". Fair value measurement (Section 12) and changes to depreciation estimates are applied prospectively (A12-A14, A19). Deferred tax on unrealised losses (A43) and uncertain tax treatments (A44): no effect identified [to be confirmed]."', h=50)
    para("Effect on opening equity at the date of initial application: [to be quantified by the preparer - nil assumed in this draft].", italic=True, color=RED, h=16)

    head(26, "Authorisation of the financial statements (Section 32.9)")
    para('=IF(OR(Governance!$C$9="",Governance!$C$10<>"OK"),"[Not yet authorised for issue - see Governance sign-off.]","These financial statements were authorised for issue by "&Governance!$C$9&" on "&TEXT(Governance!$D$9,"d mmmm yyyy")&".")', h=20)

    r += 1
    w(nt, f"A{r}", "Review of the year (directors' report extract, same-currency comparisons)", bold=True, color=NAVY); r += 1
    para(f'="Revenue was KHR \'000 "&TEXT(SCI!C{rows_sci["REV"]},"#,##0")&" (comparative: "&TEXT(SCI!D{rows_sci["REV"]},"#,##0")&"), a change of "&TEXT(SCI!C{rows_sci["REV"]}/SCI!D{rows_sci["REV"]}-1,"0.0%")&"; in US$ the change was "&TEXT(SCI!F{rows_sci["REV"]}/SCI!G{rows_sci["REV"]}-1,"0.0%")&". Profit for the year was KHR \'000 "&TEXT(SCI!C{rows_sci["PROFIT"]},"#,##0")&" (US$ "&TEXT(SCI!F{rows_sci["PROFIT"]},"#,##0")&"). Cash generated from operations was KHR \'000 "&TEXT(SCF!C{CF["CGO"]},"#,##0")&". Dividends declared: KHR \'000 "&TEXT(-SOCE!D16,"#,##0")&"."', h=50)

    # ---------------------------------------------------------------- Checks
    ck = sh["Checks"]
    title(ck, "Control panel - arithmetic checks (A) and data / compliance items (B)")
    widths(ck, {"A": 6, "B": 64, "C": 15, "D": 15, "E": 10, "F": 60})
    w(ck, "B4", "Arithmetic checks status", bold=True)
    w(ck, "B5", "Data / compliance items open", bold=True)
    w(ck, "C6", "=Setup!$B$54", fmt=NUM)
    w(ck, "B6", "Tolerance (from Setup B54)", italic=True, size=9)
    hdr(ck, 8, ["ID", "Check", "Current year", "Comparative", "Status", "Basis"])
    tol = "$C$6"
    A = []
    sfpA = lambda key, col: f"SFP!{col}{rows_sfp[key]}"
    checks_a = [
        ("A1", "Trial balance nets to nil (US$)", f"=TB!O{tot}", f"=TB!P{tot}", "Debits = credits for each year"),
        ("A2", "TB accounts with an ACAR code not on COA (count)", f'=COUNTIF(TB!$A${TB0}:$A${TBN},"code?")', None, "TB column A"),
        ("A3", "TB accounts without a statement-line mapping (count)", f'=COUNTIF(TB!$A${TB0}:$A${TBN},"map?")', None, "COA column I"),
        ("A4", "COA codes used on the TB with status MAP! / parent? / line? (count)",
         f'=COUNTIF(COA!$L${COA_RNG[0]}:$L${COA_RNG[1]},"MAP!")+COUNTIF(COA!$L${COA_RNG[0]}:$L${COA_RNG[1]},"parent?")+COUNTIF(COA!$L${COA_RNG[0]}:$L${COA_RNG[1]},"line?")', None, "COA column L"),
        ("A5", "Every TB amount reaches a statement line (sum of unsigned line totals = TB total, US$)",
         f"=SUMPRODUCT(Lines!$D$6:$D${LROW['TAX']},Lines!$E$6:$E${LROW['TAX']})-TB!O{tot}",
         f"=SUMPRODUCT(Lines!$D$6:$D${LROW['TAX']},Lines!$F$6:$F${LROW['TAX']})-TB!P{tot}", "An account mapped to a line that is not on the Lines sheet drops out and shows here"),
        ("A6", "Other reserves (3390-3420 excl. 3410100) are nil - model assumes no other equity components", f"={L('OTHRES', 'I')}", f"={L('OTHRES', 'J')}", "If not nil, extend SOCE"),
        ("A7", "SFP balances - US$ (assets = equity + liabilities)", f"={sfpA('BAL', 'F')}", f"={sfpA('BAL', 'G')}", "US$ equity comes from the SOCE roll-forward, so this is a real test"),
        ("A8", "SFP balances - KHR '000", f"={sfpA('BAL', 'C')}", f"={sfpA('BAL', 'D')}", "By construction via OCI - see A12-A13 for the real test"),
        ("A9", "Profit per SCI (US$) = minus the sum of ACAR classes 4-7 in the TB", f"=SCI!F{pr}-TB!O{tot + 1}", f"=SCI!G{pr}-TB!P{tot + 1}", "Articulation SCI <-> TB"),
        ("A10", "SOCE profit (KHR) = SCI profit", f"=SOCE!D14-SCI!C{pr}", f"=SOCE!D8-SCI!D{pr}", "6.3"),
        ("A11", "SOCE closing equity = SFP equity (KHR)", f"=SOCE!E17-{sfpA('EQ', 'C')}", f"=SOCE!E11-{sfpA('EQ', 'D')}", "6.3"),
        ("A12", "OCI per SCI = translation reserve movement", f"=SCI!C{rows_sci['OCI']}-(SOCE!C17-SOCE!C13)", f"=SCI!D{rows_sci['OCI']}-(SOCE!C11-SOCE!C7)", "30.18(c)"),
        ("A13", "Translation proof: OCI = independent recomputation (Workings D)", f"=Workings!B{TP['DIFF']}", f"=Workings!C{TP['DIFF']}", "Rounding only"),
        ("A14", "US$ retained earnings: current-year opening per TB = comparative closing per SOCE", f"=-{tbs('3370100')}-SOCE!D24", None, "Roll-forward integrity"),
        ("A15", "SCF closing cash = SFP cash (US$ and KHR)", f"=SCF!C{CF['CLOSE']}-{sfpA('CASH', 'C')}", f"=SCF!F{CF['CLOSE']}-{sfpA('CASH', 'F')}", "7.20 (columns: KHR | US$)"),
        ("A16", "Financing liabilities reconciliation agrees to SFP (US$)", f"=Workings!E{FL['DIFF']}", None, "Section 7"),
        ("A17", "SCF exchange effect on cash = independent proof (KHR)", f"=SCF!C{CF['FX']}-SCF!C{CF['FXPROOF']}", None, "Rounding only"),
        ("A18", "PPE roll-forward closing = SFP; derived depreciation = P&L depreciation (US$)", f"=Notes!H{N['PPE_USD']}-{sfpA('PPE', 'F')}", f"=Workings!M{PPE_T}-Notes!F{N['DEP']}", "Columns: closing | depreciation"),
        ("A19", "Intangibles roll-forward closing = SFP; derived amortisation = P&L (US$)", f"=Notes!E{N['INT_USD']}-{sfpA('INTANG', 'F')}", f"=Workings!M{INT_T}-Notes!F{N['AMORT']}", "Columns: closing | amortisation"),
        ("A20", "Notes 11-14 totals = SFP (KHR): other financial assets, inventories, receivables, cash",
         f"=(Notes!C{N['NCFA']}-{sfpA('NCFA', 'C')})+(Notes!C{N['INV']}-{sfpA('INV', 'C')})+(Notes!C{N['TR']}-{sfpA('TR', 'C')}-{sfpA('OCA', 'C')})+(Notes!C{N['CASH']}-{sfpA('CASH', 'C')})",
         f"=(Notes!D{N['NCFA']}-{sfpA('NCFA', 'D')})+(Notes!D{N['INV']}-{sfpA('INV', 'D')})+(Notes!D{N['TR']}-{sfpA('TR', 'D')}-{sfpA('OCA', 'D')})+(Notes!D{N['CASH']}-{sfpA('CASH', 'D')})", "Sum of differences"),
        ("A21", "Notes 17, 18, 20 totals = SFP (KHR): borrowings, leases, payables",
         f"=(Notes!C{N['BORR_T']}-{sfpA('BORR_NC', 'C')}-{sfpA('BORR_C', 'C')})+(Notes!C{N['LEASE_T']}-{sfpA('LEASE_NC', 'C')}-{sfpA('LEASE_C', 'C')})+(Notes!C{N['TP']}-{sfpA('TP', 'C')})",
         f"=(Notes!D{N['BORR_T']}-{sfpA('BORR_NC', 'D')}-{sfpA('BORR_C', 'D')})+(Notes!D{N['LEASE_T']}-{sfpA('LEASE_NC', 'D')}-{sfpA('LEASE_C', 'D')})+(Notes!D{N['TP']}-{sfpA('TP', 'D')})", "Sum of differences"),
        ("A22", "Note 7 finance income and costs = SCI (KHR)", f"=(Notes!C{N['FININC']}-SCI!C{rows_sci['FININC']})+(Notes!C{N['FINCOST']}+SCI!C{rows_sci['FINCOST']})",
         f"=(Notes!D{N['FININC']}-SCI!D{rows_sci['FININC']})+(Notes!D{N['FINCOST']}+SCI!D{rows_sci['FINCOST']})", "Sum of differences"),
        ("A23", "Provision / employee-benefit components (FinInfo) = TB 2230100 (US$)", f"=Notes!E{N['PROV_MV']}+{tbs('2230100')}", f"=-({fin('F-1601G', True)}+{fin('F-1602G', True)}+{fin('F-1603G', True)})+{tbs('2230100', True)}", "Note 21"),
        ("A24", "Revenue note = SCI revenue; contract balances = SFP (KHR)", f"=(Notes!C{N['REV_T']}-SCI!C{rows_sci['REV']})+(Notes!C{N['CA']}-{sfpA('CA', 'C')})+(Notes!C{N['CL']}-{sfpA('CL', 'C')})",
         f"=(Notes!D{N['REV_T']}-SCI!D{rows_sci['REV']})+(Notes!D{N['CA']}-{sfpA('CA', 'D')})+(Notes!D{N['CL']}-{sfpA('CL', 'D')})", "Note 5"),
        ("A25", "Deferred tax components (FinInfo) = net deferred tax per SFP (US$)", f"=Notes!F{N['DT_T']}-Notes!F{N['DT_SFP']}", f"=Notes!G{N['DT_T']}-Notes!G{N['DT_SFP']}", "Note 19"),
        ("A26", "Exchange rates present for current, comparative and opening-comparative years", f"=IF(AND(ISNUMBER(FX_C),ISNUMBER(FX_A),ISNUMBER(FX_PC),ISNUMBER(FX_PA),ISNUMBER(FX_P2C)),0,1)", None, "Rates looked up by RepYear"),
        ("A27", "Current portion of loans does not exceed total loans (US$)", f"=MAX(0,{L('BORR_C', 'I')}-({L('BORR_NC', 'E')}+{L('BORR_C', 'E')}))", f"=MAX(0,{L('BORR_C', 'J')}-({L('BORR_NC', 'F')}+{L('BORR_C', 'F')}))", "Sanity"),
        ("A28", "No error values in statements and notes (count)", "=SUMPRODUCT(--ISERROR(SFP!A5:H80))+SUMPRODUCT(--ISERROR(SCI!A5:H60))+SUMPRODUCT(--ISERROR(SOCE!A5:G40))+SUMPRODUCT(--ISERROR(SCF!A5:H70))+SUMPRODUCT(--ISERROR(Notes!A5:I400))", None, "Error scan from row 5 (row 4 banners read the Governance gate - scanning them would be circular)"),
    ]
    r = 9
    CK = {}
    for cid, cap, fc, fp, basis_ in checks_a:
        CK[cid] = r
        w(ck, f"A{r}", cid, bold=True, size=9)
        w(ck, f"B{r}", cap, size=9, wrap=True)
        w(ck, f"C{r}", fc, fmt=NUM)
        if fp:
            w(ck, f"D{r}", fp, fmt=NUM)
        t_ = "0" if cid in ("A2", "A3", "A4", "A26", "A28") else tol
        w(ck, f"E{r}", f'=IF(AND(ABS(N(C{r}))<={t_},ABS(N(D{r}))<={t_}),"OK","CHECK")', bold=True, h="center")
        w(ck, f"F{r}", basis_, size=8, color=GREY, wrap=True)
        r += 1
    a_last = r - 1
    w(ck, "C4", f'=IF(COUNTIF(E9:E{a_last},"CHECK")=0,"ALL CHECKS OK","CHECKS FAILING")', bold=True)
    r += 1
    w(ck, f"A{r}", "B. Data completeness and compliance items (must be OK or N/A before issue; they do not affect the arithmetic)", bold=True, color=NAVY)
    r += 1
    hdr(ck, r, ["ID", "Item", "Value", "", "Status", "What is needed"])
    r += 1
    b0 = r
    checks_b = [
        ("B1", "Current-year closing rate confirmed as NBC rate at the reporting date (Setup B52)", "=Setup!$B$52", f'=IF(C{{r}}="Yes","OK","OPEN")', "Replace provisional 4,073 with NBC rate at 31 Dec; set Setup B52 = Yes."),
        ("B2", "Receivables ageing provided for the current year (total = trade receivables, US$)", f"=Notes!F{N['AGE']}-{tbs('1020200')}", f'=IF(ABS(C{{r}})<={tol},"OK","OPEN")', "Enter current-year ageing in FinInfo F-DB rows."),
        ("B3", "Loan maturity analysis provided for the current year (total = borrowings, US$)", f"=Notes!F{N['MAT']}-Notes!F{N['BORR_T']}", f'=IF(ABS(C{{r}})<={tol},"OK","OPEN")', "Enter contractual maturities in FinInfo F-FI..Y2 rows (undiscounted - may exceed carrying amount; then mark N/A in Governance)."),
        ("B4", "Comparative statement of cash flows and PPE / intangible movements (needs prior-prior year TB)", f'=IF(ISNA(MATCH(RepYear-2,TB!$E$4:$L$4,0)),"missing","available")', f'=IF(C{{r}}="available","OK","OPEN")', "Add a TB column for the year before the comparative year (3.14)."),
        ("B5", "FinInfo tax rate (F-TAX%) consistent with Setup CIT rate", f"={fin('F-TAX%')}/100-Setup!$B$18", f'=IF(ABS(C{{r}})<0.0001,"OK","OPEN")', "Template residue 28% - correct or delete F-TAX% and F-TAXR rows."),
        ("B6", "Revenue transition choice made by management (Setup B51)", "=Setup!$B$51", f'=IF(C{{r}}="To be decided","OPEN","OK")', "A27-A36 policy choice for all contracts."),
        ("B7", "Unexplained difference in tax reconciliation (US$) - INFO", f"=Notes!F{N['UNEXP']}", f'=IF(ABS(C{{r}})<={tol},"OK","INFO")', "Prepare tax computation reconciliation (J-13)."),
        ("B8", "Deferred tax ledger account in debit (asset) in a liability code (count of years)", f'=({tbs("2310100")}>0)+({tbs("2310100", True)}>0)', f'=IF(C{{r}}=0,"OK","INFO")', "Re-class to 1170100 in the GL."),
        ("B9", "Impairment input F-IMP agrees to PPE impairment by class (US$)", f"={fin('F-IMP')}-Workings!L{PPE_T}", f'=IF(ABS(C{{r}})<={tol},"OK","OPEN")', "FinInfo consistency."),
    ]
    for cid, cap, fv, st, need in checks_b:
        CK[cid] = r
        w(ck, f"A{r}", cid, bold=True, size=9)
        w(ck, f"B{r}", cap, size=9, wrap=True)
        w(ck, f"C{r}", fv, fmt=NUM)
        w(ck, f"E{r}", st.replace("{r}", str(r)), bold=True, h="center")
        w(ck, f"F{r}", need, size=8, color=GREY, wrap=True)
        r += 1
    b_last = r - 1
    w(ck, "C5", f'=COUNTIF(E{b0}:E{b_last},"OPEN")', bold=True)
    w(ck, "D5", f'=COUNTIF(E{b0}:E{b_last},"INFO")&" INFO"', size=9)
    for rng in (f"E9:E{a_last}", f"E{b0}:E{b_last}"):
        tl = rng.split(":")[0]
        ck.conditional_formatting.add(rng, FormulaRule(formula=[f'{tl}="OK"'], fill=FILL_OK))
        ck.conditional_formatting.add(rng, FormulaRule(formula=[f'OR({tl}="CHECK",{tl}="OPEN")'], fill=FILL_BAD))
        ck.conditional_formatting.add(rng, FormulaRule(formula=[f'{tl}="INFO"'], fill=FILL_GAP))
    ck.conditional_formatting.add("C4", FormulaRule(formula=['C4="ALL CHECKS OK"'], fill=FILL_OK))
    ck.conditional_formatting.add("C4", FormulaRule(formula=['C4<>"ALL CHECKS OK"'], fill=FILL_BAD))
    ck.freeze_panes = "A9"
    back(ck, "F1")

    def chk(*ids):
        conds = ",".join(f'Checks!$E${CK[i]}="OK"' for i in ids)
        return f'=IF(AND({conds}),"OK","CHECK")'

    # ---------------------------------------------------------------- Governance
    g = sh["Governance"]
    g.sheet_view.showGridLines = False
    widths(g, {"A": 5, "B": 24, "C": 60, "D": 24, "E": 12, "F": 12, "G": 12, "H": 30, "I": 10})
    w(g, "A1", "Governance - roles, IFRS for SMEs 3E / ACAR compliance review and sign-off", bold=True, size=13, color=NAVY)
    w(g, "A2", "AI rebuilt the model; people are responsible for it (Prompt -> Review -> Govern). Only the named people complete the yellow cells.", italic=True, size=9, color=RED)
    back(g, "H1")
    w(g, "B4", "ISSUE STATUS", bold=True, size=12)
    hdr(g, 6, ["", "Sign-off", "Name", "Date", "Responsibility"])
    for i, (role, resp) in enumerate([("Prepared by", "TB, FinInfo, ACAR codes, rates and data gaps complete"),
                                       ("Reviewed by", "Checklist and register reviewed; queries cleared"),
                                       ("Approved for issue by", "Directors: responsible for the FS (3.3); authorised for issue (32.9)")]):
        rr = 7 + i
        w(g, f"B{rr}", role, bold=True)
        inp(g, f"C{rr}", None)
        inp(g, f"D{rr}", None, fmt="dd-mmm-yyyy")
        w(g, f"E{rr}", resp, size=8)
    w(g, "B10", "Reviewer independent of preparer:", italic=True, size=9)
    w(g, "C10", '=IF(OR(C7="",C8=""),"pending",IF(C7=C8,"NOT INDEPENDENT","OK"))', size=9)
    w(g, "A12", "A. Roles and responsibilities", bold=True, color=NAVY)
    hdr(g, 13, ["", "Role", "Responsible for", "Boundary"])
    for i, (role, does, lim) in enumerate(ROLES):
        rr = 14 + i
        w(g, f"B{rr}", role, bold=True, size=9)
        w(g, f"C{rr}", does, size=9, wrap=True)
        w(g, f"D{rr}", lim, size=8, wrap=True)
        g.merge_cells(f"D{rr}:H{rr}")
        g.row_dimensions[rr].height = 30
    c0_ = 14 + len(ROLES) + 1
    w(g, f"A{c0_}", "B. IFRS for SMEs (Third Edition) and ACAR compliance checklist", bold=True, color=NAVY)
    hdr(g, c0_ + 1, ["#", "Section", "Requirement", "Where", "Auto evidence", "Preparer", "Reviewer", "Comment / evidence", "Complete?"])
    dvp = DataValidation(type="list", formula1='"Done,N/A,Open"', allow_blank=True)
    dvr = DataValidation(type="list", formula1='"Agreed,Query,N/A"', allow_blank=True)
    g.add_data_validation(dvp)
    g.add_data_validation(dvr)
    first = c0_ + 2
    for i, (sec, req, where, auto) in enumerate(CHECKLIST):
        rr = first + i
        w(g, f"A{rr}", i + 1, h="center", size=9)
        w(g, f"B{rr}", sec, bold=True, size=9)
        w(g, f"C{rr}", req, size=9, wrap=True)
        w(g, f"D{rr}", where, size=8, wrap=True)
        w(g, f"E{rr}", chk(*auto) if auto else "Manual", h="center", size=9)
        inp(g, f"F{rr}", None, h="center")
        inp(g, f"G{rr}", None, h="center")
        w(g, f"H{rr}", None, color=BLUE, size=9)
        w(g, f"I{rr}", f'=IF(AND(E{rr}<>"CHECK",OR(F{rr}="Done",F{rr}="N/A"),OR(G{rr}="Agreed",G{rr}="N/A")),"Yes","No")', h="center")
        dvp.add(f"F{rr}")
        dvr.add(f"G{rr}")
        g.row_dimensions[rr].height = 26
    last = first + len(CHECKLIST) - 1
    r0 = last + 2
    w(g, f"A{r0}", "C. Judgements and assumptions register (8.6-8.7) - each needs a human conclusion", bold=True, color=NAVY)
    hdr(g, r0 + 1, ["#", "Area", "Judgement / assumption", "Section", "Source", "Owner", "Conclusion", "Reviewer comment", "Cleared?"])
    dvc = DataValidation(type="list", formula1='"Accepted,Revise,Open"', allow_blank=True)
    g.add_data_validation(dvc)
    rf = r0 + 2
    n_reg = len(REGISTER) + 3
    for i in range(n_reg):
        rr = rf + i
        w(g, f"A{rr}", f"J-{i + 1:02d}", h="center", size=9)
        if i < len(REGISTER):
            area, txt, sec, src = REGISTER[i]
            w(g, f"B{rr}", area, bold=True, size=9)
            w(g, f"C{rr}", txt, size=9, wrap=True)
            w(g, f"D{rr}", sec, size=8)
            w(g, f"E{rr}", src, size=8, color=BLUE)
        inp(g, f"F{rr}", None)
        inp(g, f"G{rr}", None, h="center")
        w(g, f"H{rr}", None, color=BLUE, size=9)
        w(g, f"I{rr}", f'=IF(C{rr}="","",IF(AND(G{rr}="Accepted",F{rr}<>""),"Yes","No"))', h="center")
        dvc.add(f"G{rr}")
        g.row_dimensions[rr].height = 30
    rl = rf + n_reg - 1
    gate = (f'=IF(AND(Checks!$C$4="ALL CHECKS OK",Checks!$C$5=0,COUNTIF(I{first}:I{last},"No")=0,COUNTIF(I{rf}:I{rl},"No")=0,'
            f'COUNTA(C7:C9)=3,COUNT(D7:D9)=3,C10="OK"),"READY FOR ISSUE",'
            f'"DRAFT - "&IF(Checks!$C$4="ALL CHECKS OK","","arithmetic checks failing; ")&IF(Checks!$C$5>0,Checks!$C$5&" data / compliance items open; ","")'
            f'&IF(C10="NOT INDEPENDENT","reviewer not independent of preparer; ","")'
            f'&COUNTIF(I{first}:I{last},"No")&" checklist items open; "&COUNTIF(I{rf}:I{rl},"No")&" judgements not cleared; "'
            f'&(3-MIN(COUNTA(C7:C9),COUNT(D7:D9)))&" sign-offs missing")')
    w(g, "C4", gate, bold=True, wrap=True)
    g.merge_cells("C4:H4")
    g.row_dimensions[4].height = 30
    w(g, "B5", f'=COUNTIF(I{first}:I{last},"Yes")&" of {len(CHECKLIST)} checklist items complete"', italic=True, size=9, color=GREY)
    for rng in ("C4",):
        g.conditional_formatting.add(rng, FormulaRule(formula=['C4="READY FOR ISSUE"'], fill=FILL_OK))
        g.conditional_formatting.add(rng, FormulaRule(formula=['C4<>"READY FOR ISSUE"'], fill=FILL_BAD))
    for rng in (f"I{first}:I{last}", f"I{rf}:I{rl}"):
        tl = rng.split(":")[0]
        g.conditional_formatting.add(rng, FormulaRule(formula=[f'{tl}="Yes"'], fill=FILL_OK))
        g.conditional_formatting.add(rng, FormulaRule(formula=[f'{tl}="No"'], fill=FILL_BAD))
    g.freeze_panes = "A7"

    # ---------------------------------------------------------------- Review_Log
    rv = sh["Review_Log"]
    title(rv, "Review log - findings on the uploaded workbook and how this version resolves them")
    widths(rv, {"A": 7, "B": 9, "C": 20, "D": 24, "E": 62, "F": 34, "G": 46, "H": 10})
    hdr(rv, 5, ["ID", "Severity", "Area", "Where (source file)", "Finding", "Requirement", "Action in this version", "Status"])
    for i, (sev, area, where, finding, req, action) in enumerate(FINDINGS):
        rr = 6 + i
        w(rv, f"A{rr}", f"R-{i + 1:02d}", bold=True, size=9)
        w(rv, f"B{rr}", sev, size=9, h="center", fill=FILL_BAD if sev == "High" else (FILL_GAP if sev == "Medium" else None))
        w(rv, f"C{rr}", area, size=9, wrap=True)
        w(rv, f"D{rr}", where, size=8, wrap=True)
        w(rv, f"E{rr}", finding, size=9, wrap=True)
        w(rv, f"F{rr}", req, size=8, wrap=True)
        w(rv, f"G{rr}", action, size=9, wrap=True)
        st = "Open" if any(k in action.lower() for k in ("still open", "judgement", "flagged", "setup b52", "setup b51")) else "Resolved"
        w(rv, f"H{rr}", st, size=9, h="center", bold=True, fill=FILL_GAP if st == "Open" else FILL_OK)
        rv.row_dimensions[rr].height = 64
    rv.freeze_panes = "A6"
    w(rv, "A4", f"{len(FINDINGS)} findings: {sum(1 for f_ in FINDINGS if f_[0] == 'High')} high, {sum(1 for f_ in FINDINGS if f_[0] == 'Medium')} medium, "
                f"{sum(1 for f_ in FINDINGS if f_[0] == 'Low')} low, {sum(1 for f_ in FINDINGS if f_[0] == 'Info')} info. 'Open' items need data or a management decision - see Checks B and Governance.",
      italic=True, size=9)
    back(rv, "H1")

    # ---------------------------------------------------------------- Instructions
    ins = sh["Instructions"]
    title(ins, "How to use this workbook")
    widths(ins, {"A": 5, "B": 120})
    steps = [
        ("Set up the entity", "Setup: name, registration, currencies, year-end month, reporting year (RepYear), tax rates, historical share-capital rate and the policy choices in B44:B54. Every heading and date reads from Setup."),
        ("Update exchange rates", "Rates: NBC closing and average rates by year. Replace the provisional current-year closing rate with the NBC rate at the reporting date, then set Setup B52 = Yes (30.18(a))."),
        ("Maintain the ACAR chart", "COA: one row per ACAR code. Column I maps each code to a statement line (Lines sheet). Sub-accounts inherit Dr/Cr, type and category from their control account (first 5 digits + '00'). Use a documented sub-code where ACAR has no account (orange)."),
        ("Load the trial balance (US$)", "TB: ACAR code in column B, debits positive, credits negative, one column per year. Retained earnings 3370100 is the OPENING balance. Column A must read 'ok' on every row."),
        ("Enter non-TB information", "FinInfo: disposals, impairments, current portions of loans and leases, provision movements, deferred tax components, ageing, maturities, related parties. Rate column: R / A / C."),
        ("Nothing to do: translation", "Translate: account-level KHR at closing (C) or average (A) rates. Lines: statement lines in US$ and KHR with reclasses. SOCE derives OCI; Workings proves it independently."),
        ("Review statements and notes", "SFP, SCI, SOCE, SCF (KHR presentation, US$ supplementary) and Notes 1-26. Every number is a formula; red text marks open items."),
        ("Clear the control panel", "Checks: section A must read ALL CHECKS OK; section B lists data gaps and decisions that must be OK before issue."),
        ("Govern", "Governance: preparer and reviewer tick the 3E / ACAR checklist, conclude every judgement and sign off. The DRAFT banners disappear only when the gate reads READY FOR ISSUE."),
        ("Roll forward", "Change RepYear on Setup and add the next TB / FinInfo / Rates column. Review_Log documents what was changed from the uploaded file and why."),
    ]
    rr = 4
    for i, (h_, t_) in enumerate(steps):
        w(ins, f"A{rr}", i + 1, bold=True, color=NAVY, size=12)
        w(ins, f"B{rr}", h_, bold=True)
        w(ins, f"B{rr + 1}", t_, size=9, wrap=True)
        ins.row_dimensions[rr + 1].height = 28
        rr += 3
    w(ins, f"B{rr}", "Conventions: inputs are blue on yellow; black = formulas; green = links to other sheets. KHR '000 on statements; US$ in units on TB and FinInfo. Only Excel-2007 functions are used (SUMIFS, INDEX/MATCH, IFERROR, SUMPRODUCT).", size=9, italic=True, wrap=True)
    ins.row_dimensions[rr].height = 28
    back(ins, "B1")

    # ---------------------------------------------------------------- Cover
    cv.sheet_view.showGridLines = False
    widths(cv, {"A": 3, "B": 34, "C": 70, "D": 14})
    w(cv, "B2", "IFRS for SMEs Accounting Standard (Third Edition) - CIFRS for SMEs", bold=True, size=14, color=NAVY)
    w(cv, "B3", '="Financial statements for the year ended "&TEXT(Setup!$B$12,"d mmmm yyyy")&" - early application of the Third Edition"', bold=True, size=11)
    w(cv, "B4", "Functional currency US$ | Presentation currency KHR '000 | ACAR chart of accounts | Rebuilt with live formulas", italic=True, size=9, color=GREY)
    info = [("Entity", "=Setup!$B$4"), ("Registration number", "=Setup!$B$5"), ("Reporting period", '=TEXT(Setup!$B$13,"d mmmm yyyy")&" to "&TEXT(Setup!$B$12,"d mmmm yyyy")'),
            ("Transition route", "=Setup!$B$50"), ("Corporate income tax rate", '=TEXT(Setup!$B$18,"0%")')]
    for i, (k, v) in enumerate(info):
        w(cv, f"B{6 + i}", k, bold=True)
        w(cv, f"C{6 + i}", v)
    w(cv, "B12", "Arithmetic checks", bold=True, color=NAVY)
    c = w(cv, "C12", "=Checks!$C$4", bold=True); c.hyperlink = "#'Checks'!A1"
    w(cv, "B13", "Data / compliance items open", bold=True, color=NAVY)
    c = w(cv, "C13", '=Checks!$C$5&" open ("&Checks!$D$5&")"', bold=True); c.hyperlink = "#'Checks'!A1"
    w(cv, "B14", "ISSUE STATUS (Governance)", bold=True, color=NAVY)
    c = w(cv, "C14", f"={GOV}", bold=True, wrap=True); c.hyperlink = "#'Governance'!A1"
    cv.row_dimensions[14].height = 30
    for ref, okv in (("C12", "ALL CHECKS OK"), ("C14", "READY FOR ISSUE")):
        cv.conditional_formatting.add(ref, FormulaRule(formula=[f'{ref}="{okv}"'], fill=FILL_OK))
        cv.conditional_formatting.add(ref, FormulaRule(formula=[f'{ref}<>"{okv}"'], fill=FILL_BAD))
    w(cv, "B16", "Workbook map (click to open)", bold=True, color=NAVY)
    sheet_desc = [
        ("Review_Log", f"{len(FINDINGS)} findings on the uploaded file and how each was resolved (or why it is still open)."),
        ("Instructions", "Step-by-step use and conventions."),
        ("Setup", "Single input sheet: entity, period, rates factors (named), policy choices, transition route."),
        ("Rates", "NBC closing and average rates; Section 30.18-30.19 method."),
        ("COA", "ACAR chart (Khmer / English) with control-account roll-up, statement-line mapping, documented ACAR-gap sub-codes."),
        ("TB", "US$ trial balance coded to ACAR; status, rate type and line mapping by formula."),
        ("Translate", "Account-level KHR '000 translation (closing / average)."),
        ("FinInfo", "Non-TB data in US$ (movements, current portions, deferred tax components, disclosures)."),
        ("Lines", "Statement lines in US$ and KHR - the single source for the statements."),
        ("SFP / SCI / SOCE / SCF", "Primary statements - KHR '000 presentation, US$ supplementary."),
        ("Workings", "PPE and intangible roll-forwards, cash-flow derivation, translation proof, financing liabilities."),
        ("Notes", "Notes 1-26 with linked figures; red text = open items."),
        ("Checks", "28 arithmetic checks (A) and 9 data / compliance items (B)."),
        ("Governance", "Roles, 3E / ACAR checklist, judgements register, sign-off and issue gate.")]
    for i, (nm, desc) in enumerate(sheet_desc):
        rr = 17 + i
        c = w(cv, f"B{rr}", nm, bold=True)
        c.hyperlink = f"#'{nm.split(' ')[0]}'!A1"
        c.font = Font(name=F, bold=True, color="0563C1", underline="single")
        w(cv, f"C{rr}", desc, size=9)
    rr = 17 + len(sheet_desc) + 1
    w(cv, f"B{rr}", "Prepared with AI assistance - DRAFT until the Governance gate reads READY FOR ISSUE. The AI does not claim compliance; the directors do (3.3).",
      italic=True, size=9, color=RED)

    # print setup
    for ws in wb.worksheets:
        ws.page_setup.orientation = "portrait" if ws.title in ("SFP", "SCI", "SOCE", "SCF", "Notes") else "landscape"
        ws.page_setup.fitToWidth = 1
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToHeight = 0
    return wb


def verify(d):
    """Independent Python recomputation of key US$ figures for the current year."""
    yi = d["years"].index(int(d["setup"]["B11"]))
    tbv = {}
    for row in d["tb"]:
        code = RECODE.get(row[1], row[0])
        tbv[code] = tbv.get(code, 0) + row[3 + yi]
    profit = -sum(v for k, v in tbv.items() if k[0] in "4567")
    assets = sum(v for k, v in tbv.items() if k[0] == "1") + max(tbv.get("2310100", 0), 0)
    return {"profit_usd": profit, "total_assets_usd": round(assets), "cash_usd": tbv.get("1010100", 0) + tbv.get("1010200", 0)}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--inputs", default=os.path.join(HERE, "dual_currency_inputs.json"))
    p.add_argument("--out", required=True)
    a = p.parse_args()
    d = json.load(open(a.inputs, encoding="utf-8"))
    wb = build(d)
    wb.save(a.out)
    print("saved", a.out)
    print("python cross-check:", verify(d))


if __name__ == "__main__":
    main()
