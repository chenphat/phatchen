#!/usr/bin/env python3
"""
Build a fully formula-driven IFRS 9 ECL workbook in Excel, with the PD model
estimated by LOGISTIC REGRESSION inside the workbook itself (Newton-Raphson /
IRLS written as ordinary Excel formulas, plus a Solver route for teaching).

Usage
-----
  # synthetic teaching data
  python build_ecl_workbook.py --out IFRS9_ECL_Logit.xlsx

  # your own data
  python build_ecl_workbook.py --dev dev.csv --portfolio book.csv \
      --macro GDP --scenarios scen.json --out MyBank_ECL.xlsx

dev.csv      : ID, Segment, Default (0/1), <predictor columns ...>
portfolio.csv: ID, Segment, Drawn, Limit, Collateral, EIR, TermYears, DPD,
               OrigPD12, Watchlist (Y/N), <same predictors EXCEPT the macro one>
scen.json    : {"years": 5, "scenarios": [{"name": "Base", "weight": 0.5,
                 "path": [2.0, 2.3, 2.5, 2.5, 2.5]}, ...]}

Every number the auditor sees is an Excel formula that traces back to inputs.
Blue font on light-yellow = input. Black = formula.
"""
import argparse
import csv
import json
import math
import random

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as CL
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

# ----------------------------------------------------------------- styles
INPUT_FONT = Font(color="0000FF")
INPUT_FILL = PatternFill("solid", fgColor="FFF9DB")
HDR_FILL = PatternFill("solid", fgColor="1F3864")
HDR_FONT = Font(color="FFFFFF", bold=True)
SUB_FILL = PatternFill("solid", fgColor="D9E1F2")
TITLE_FONT = Font(bold=True, size=14, color="1F3864")
BOLD = Font(bold=True)
THIN = Side(style="thin", color="BFBFBF")
BOX = Border(top=THIN, bottom=THIN, left=THIN, right=THIN)

PCT = "0.00%"
PCT4 = "0.0000%"
NUM = "#,##0"
NUM2 = "#,##0.00"
COEF = "0.000000"


def hdr(ws, row, col, values, fill=HDR_FILL, font=HDR_FONT):
    for i, v in enumerate(values):
        c = ws.cell(row=row, column=col + i, value=v)
        c.fill, c.font = fill, font
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BOX


def inp(cell, value, fmt=None):
    cell.value = value
    cell.font, cell.fill, cell.border = INPUT_FONT, INPUT_FILL, BOX
    if fmt:
        cell.number_format = fmt


def title(ws, text, sub=None):
    ws["A1"] = text
    ws["A1"].font = TITLE_FONT
    if sub:
        ws["A2"] = sub
        ws["A2"].font = Font(italic=True, color="595959")


def widths(ws, mapping):
    for col, w in mapping.items():
        ws.column_dimensions[col].width = w


def name(wb, nm, ref):
    wb.defined_names[nm] = DefinedName(nm, attr_text=ref)


# ----------------------------------------------------------------- data
def synth(seed):
    rnd = random.Random(seed)
    cohorts = [2.5, 1.0, -1.5, 3.0, 2.0]  # GDP growth % at observation date
    true = dict(b0=-6.2, LTV=1.8, DTI=2.5, Util=1.2, Delinq=1.3, GDP=-0.25)
    preds = ["LTV", "DTI", "Util", "Delinq", "GDP"]

    def draw_x(seg):
        ltv = rnd.uniform(0.3, 1.1) if seg != "Corporate" else rnd.uniform(0.2, 0.8)
        dti = rnd.uniform(0.1, 0.6)
        util = min(1.0, max(0.0, rnd.betavariate(2, 3)))
        dq = 1 if rnd.random() < (0.15 if seg == "Retail" else 0.10) else 0
        return ltv, dti, util, dq

    dev = []
    for i in range(3000):
        seg = rnd.choices(["Retail", "SME", "Corporate"], [0.6, 0.3, 0.1])[0]
        ltv, dti, util, dq = draw_x(seg)
        gdp = rnd.choice(cohorts)
        eta = (true["b0"] + true["LTV"] * ltv + true["DTI"] * dti + true["Util"] * util
               + true["Delinq"] * dq + true["GDP"] * gdp)
        y = 1 if rnd.random() < 1 / (1 + math.exp(-eta)) else 0
        dev.append(dict(ID=f"D{i+1:05d}", Segment=seg, Default=y, LTV=round(ltv, 4),
                        DTI=round(dti, 4), Util=round(util, 4), Delinq=dq, GDP=gdp))

    book = []
    for i in range(250):
        seg = rnd.choices(["Retail", "SME", "Corporate"], [0.55, 0.33, 0.12])[0]
        ltv, dti, util, dq = draw_x(seg)
        size = {"Retail": 40_000, "SME": 400_000, "Corporate": 3_000_000}[seg]
        limit = round(size * rnd.uniform(0.4, 1.6), -2)
        drawn = round(limit * util, 2)
        r = rnd.random()
        dpd = 0 if r < 0.82 else (rnd.choice([10, 20]) if r < 0.88 else
                                  (rnd.choice([35, 45, 60, 75]) if r < 0.96 else rnd.choice([95, 120, 180])))
        if dpd >= 30:
            dq = 1
        # origination PD: same risk drivers at origination (no delinquency, benign macro),
        # deteriorated names (current delinquency) originated at a much better grade
        eta_o = (true["b0"] + true["LTV"] * ltv + true["DTI"] * dti + true["Util"] * util
                 + true["GDP"] * 1.0 + rnd.gauss(0, 0.25))
        orig_pd = 1 / (1 + math.exp(-eta_o))
        if dq or rnd.random() < 0.06:
            orig_pd *= rnd.uniform(0.25, 0.45)
        orig_pd = round(orig_pd, 5)
        coll = round(limit * ltv * rnd.uniform(0.0, 1.3), -2) if seg != "Retail" or rnd.random() < 0.5 else 0
        book.append(dict(ID=f"F{i+1:04d}", Segment=seg, Drawn=drawn, Limit=limit, Collateral=coll,
                         EIR=round(rnd.uniform(0.08, 0.22), 4), TermYears=round(rnd.uniform(0.5, 7), 1),
                         DPD=dpd, OrigPD12=orig_pd, Watchlist="Y" if rnd.random() < 0.04 else "N",
                         LTV=round(ltv, 4), DTI=round(dti, 4), Util=round(util, 4), Delinq=dq))
    scen = {"years": 5, "scenarios": [
        {"name": "Base", "weight": 0.5, "path": [2.0, 2.3, 2.5, 2.5, 2.5]},
        {"name": "Upside", "weight": 0.2, "path": [3.2, 3.4, 3.0, 2.8, 2.7]},
        {"name": "Downside", "weight": 0.3, "path": [-1.5, -0.5, 0.8, 1.5, 2.0]}]}
    return dev, book, preds, "GDP", scen


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        d = {}
        for k, v in r.items():
            k = k.strip()
            try:
                d[k] = float(v) if k not in ("ID", "Segment", "Watchlist") else v.strip()
            except (TypeError, ValueError):
                d[k] = v
        out.append(d)
    return out


# ----------------------------------------------------------------- build
def build(dev, book, preds, macro, scen, out, iters=10):
    if macro not in preds:
        raise SystemExit(f"macro variable '{macro}' must be one of the predictors {preds}")
    wb = Workbook()
    n = len(dev)
    k = len(preds)
    p = k + 1                                   # parameters incl. intercept
    names = ["Intercept"] + preds
    nonmacro = [v for v in preds if v != macro]
    S = len(scen["scenarios"])
    T = int(scen["years"])
    m = len(book)

    # ======================================================== Cover
    ws = wb.active
    ws.title = "Cover"
    title(ws, "IFRS 9 Expected Credit Loss model - logistic-regression PD",
          "Formula-driven teaching & working model. Blue = input, black = formula.")
    layers = [
        ("1 Data", "Readiness, DevData, Portfolio", "Complete, traceable data reconciled to the ledger"),
        ("2 Segmentation", "DevData / Portfolio 'Segment'; Validation seg. table", "Groups with different credit-risk behaviour, enough defaults each"),
        ("3 Models - PD", "LogitFit, LogitCalc, Validation", "Logistic regression fitted by Newton-Raphson (IRLS) in-cell; Solver cross-check"),
        ("4 Models - LGD/EAD", "ECL (cols EAD, LGD)", "EAD = Drawn + CCF x Undrawn; LGD from collateral PV discounted at EIR"),
        ("5 Scenarios", "Scenarios, PD_Term", "Macro paths -> point-in-time PD term structure per scenario"),
        ("6 Staging", "ECL (Stage col), Assumptions", "Stage 3 = default; Stage 2 = SICR (DPD, PD multiple, watchlist)"),
        ("7 Calculation", "ECL", "Sum_t S(t-1) x PD_t x LGD x EAD x DF_t, probability-weighted"),
        ("8 Judgement", "Overlays", "Rationale, evidence, approval and exit path for every overlay"),
        ("9 Controls", "Controls", "Tie-outs, convergence, definition consistency, approval checks"),
        ("10 Reporting", "Summary", "Stage / segment tables, scenario sensitivity, journal entry"),
    ]
    hdr(ws, 4, 1, ["Operating-model layer", "Where in this workbook", "What it does"])
    for i, (a, b, c) in enumerate(layers):
        for j, v in enumerate((a, b, c)):
            ws.cell(row=5 + i, column=1 + j, value=v).border = BOX
    r0 = 5 + len(layers) + 1
    ws.cell(row=r0, column=1, value="Model status").font = BOLD
    ws.cell(row=r0, column=2, value="=Controls!C3")
    ws.cell(row=r0 + 1, column=1, value="Final loss allowance").font = BOLD
    ws.cell(row=r0 + 1, column=2, value="=Summary!C30").number_format = NUM
    ws.cell(row=r0 + 3, column=1, value="Framework adapted from: IFRS 9 operating-model layers (Data -> Reporting) "
            "and six pre-build data-readiness questions. The calculation is one layer; the operating model "
            "determines the quality of the result.").alignment = Alignment(wrap_text=True)
    ws.merge_cells(start_row=r0 + 3, start_column=1, end_row=r0 + 3, end_column=3)
    ws.row_dimensions[r0 + 3].height = 45
    widths(ws, {"A": 24, "B": 42, "C": 70})

    # ======================================================== Assumptions
    wa = wb.create_sheet("Assumptions")
    title(wa, "Assumptions & policy parameters")
    hdr(wa, 3, 1, ["Parameter", "Name", "Value", "Note"])
    total_drawn = round(sum(float(b["Drawn"]) for b in book), 0)
    params = [
        ("Reporting date", "RepDate", "2026-12-31", "", None),
        ("Default definition - DPD threshold (MODEL)", "DefaultDPD", 90, "Stage 3 trigger used by this model", "0"),
        ("Default definition - DPD threshold (POLICY)", "PolicyDPD", 90, "Per credit policy", "0"),
        ("Default definition - DPD threshold (DATA flag)", "DataDPD", 90, "Used to build the Default flag in DevData", "0"),
        ("SICR backstop - DPD", "SICR_DPD", 30, "IFRS 9 5.5.11 rebuttable presumption", "0"),
        ("SICR - PD multiple vs origination", "SICR_Mult", 2.0, "Relative 12m PD increase", "0.00"),
        ("Credit conversion factor (undrawn)", "CCF", 0.5, "Off-balance-sheet exposure", PCT),
        ("Collateral haircut", "Haircut", 0.30, "Forced-sale discount", PCT),
        ("Recovery / legal cost", "RecCost", 0.05, "% of realised value", PCT),
        ("Time to recovery (years)", "TTR", 1.5, "Recovery cash flows discounted at EIR", "0.0"),
        ("Recovery rate on unsecured portion", "UnsecRR", 0.30, "From workout history, discounted", PCT),
        ("LGD floor", "LGDFloor", 0.10, "", PCT),
        ("GL gross carrying amount (drawn)", "GL_Balance", total_drawn, "From trial balance", NUM),
        ("Tie-out tolerance", "Tol", 1000, "Absolute", NUM),
        ("Minimum defaults per segment", "MinDefaults", 20, "Readiness Q1 threshold", "0"),
        ("Newton-Raphson convergence tolerance", "ConvTol", 1e-6, "Max |change in beta|", "0.0E+00"),
        ("Opening loss allowance", "OpenAllow", 0, "Prior-period closing allowance", NUM),
        ("Write-offs in period", "WriteOffs", 0, "Utilised against allowance", NUM),
    ]
    for i, (lbl, nm, val, note, fmt) in enumerate(params):
        r = 4 + i
        wa.cell(row=r, column=1, value=lbl)
        wa.cell(row=r, column=2, value=nm)
        inp(wa.cell(row=r, column=3), val, fmt)
        wa.cell(row=r, column=4, value=note)
        name(wb, nm, f"Assumptions!$C${r}")
    widths(wa, {"A": 46, "B": 14, "C": 16, "D": 44})

    # ======================================================== Scenarios
    wsc = wb.create_sheet("Scenarios")
    title(wsc, f"Forward-looking macro scenarios - {macro}",
          "Approved source & named owner required (Readiness Q6). Weights must sum to 100%.")
    hdr(wsc, 4, 1, ["Scenario", "Weight"] + [f"{t}" for t in range(1, T + 1)])
    for t in range(1, T + 1):
        wsc.cell(row=4, column=2 + t, value=t)          # numeric year header (used in formulas)
    for s, sc in enumerate(scen["scenarios"]):
        r = 5 + s
        wsc.cell(row=r, column=1, value=sc["name"]).font = BOLD
        inp(wsc.cell(row=r, column=2), sc["weight"], PCT)
        for t in range(T):
            inp(wsc.cell(row=r, column=3 + t), sc["path"][t], "0.00")
    wsc.cell(row=5 + S, column=1, value="Total weight").font = BOLD
    wsc.cell(row=5 + S, column=2, value=f"=SUM(B5:B{4+S})").number_format = PCT
    wsc.cell(row=3, column=3, value="Year ->").font = BOLD
    wsc.cell(row=7 + S, column=1, value="Scenario owner")
    inp(wsc.cell(row=7 + S, column=2), "Chief Economist")
    wsc.cell(row=8 + S, column=1, value="Source")
    inp(wsc.cell(row=8 + S, column=2), "Approved macro forecast pack")
    YEARS = f"Scenarios!$C$4:${CL(2+T)}$4"
    widths(wsc, {"A": 16, "B": 22})

    # ======================================================== Readiness
    wr = wb.create_sheet("Readiness")
    title(wr, "Pre-build data-readiness gate - six questions",
          "If you cannot answer one of these, start there, not with the model.")
    hdr(wr, 4, 1, ["#", "Question", "Status (Yes/Partial/No)", "Model evidence (auto)", "Evidence / comment", "Owner"])
    qs = [
        ("Default history", "How much default history do you have, by segment?",
         '="Min defaults in a segment: "&TEXT(MIN(Validation!C24:C40),"0")&" (threshold "&MinDefaults&")"'),
        ("Default definition", "Is default defined the same way in the data, the policy and the model?",
         '=IF(AND(DefaultDPD=PolicyDPD,PolicyDPD=DataDPD),"Consistent: "&DefaultDPD&" DPD","INCONSISTENT")'),
        ("Ledger reconciliation", "Can you reconcile the exposure data to the ledger?",
         '="Tape - GL = "&TEXT(SUM(Portfolio!C:C)-GL_Balance,"#,##0")'),
        ("Off-balance-sheet limits", "Are commitments and limits captured in the exposure data?",
         '="Undrawn captured: "&TEXT(SUM(ECL!D:D),"#,##0")'),
        ("Collateral & recoveries", "Do you have collateral and recovery data, with dates?",
         '="Facilities with collateral: "&COUNTIF(Portfolio!E:E,">0")&"; TTR = "&TTR&" yrs"'),
        ("Macro data & ownership", "Do you have the macro data your scenarios need, and who owns it?",
         f'="Owner: "&Scenarios!B{7+S}&"; weights = "&TEXT(Scenarios!B{5+S},"0%")'),
    ]
    dv = DataValidation(type="list", formula1='"Yes,Partial,No"', allow_blank=False)
    wr.add_data_validation(dv)
    for i, (short, q, ev) in enumerate(qs):
        r = 5 + i
        wr.cell(row=r, column=1, value=i + 1)
        wr.cell(row=r, column=2, value=f"{short}: {q}").alignment = Alignment(wrap_text=True)
        inp(wr.cell(row=r, column=3), "Yes")
        dv.add(wr.cell(row=r, column=3))
        wr.cell(row=r, column=4, value=ev)
        inp(wr.cell(row=r, column=5), "")
        inp(wr.cell(row=r, column=6), "")
    wr.cell(row=12, column=2, value="Gate result").font = BOLD
    wr.cell(row=12, column=3, value='=IF(COUNTIF(C5:C10,"No")=0,IF(COUNTIF(C5:C10,"Partial")=0,"PASS","PASS WITH ACTIONS"),"FAIL")')
    widths(wr, {"A": 4, "B": 60, "C": 18, "D": 44, "E": 36, "F": 16})

    # ======================================================== DevData
    wd = wb.create_sheet("DevData")
    cols = ["ID", "Segment", "Default"] + preds
    hdr(wd, 1, 1, cols)
    for i, row in enumerate(dev):
        for j, c in enumerate(cols):
            wd.cell(row=2 + i, column=1 + j, value=row[c])
    last = n + 1
    Y = f"DevData!$C$2:$C${last}"
    XR = {v: f"DevData!${CL(4+j)}$2:${CL(4+j)}${last}" for j, v in enumerate(preds)}
    SEG = f"DevData!$B$2:$B${last}"
    wd.freeze_panes = "A2"

    # ======================================================== LogitFit layout
    wf = wb.create_sheet("LogitFit")
    wc = wb.create_sheet("LogitCalc")
    title(wf, "PD model: logistic regression fitted in Excel (Newton-Raphson / IRLS)",
          "beta(new) = beta + H^-1 g,  g = X'(y-p),  H = X'WX,  W = diag(p(1-p)).  No add-ins, no macros.")
    wf["A3"], wf["B3"] = "Observations (n)", f"=COUNT({Y})"
    wf["A4"], wf["B4"] = "Defaults", f"=SUM({Y})"
    wf["A5"], wf["B5"] = "Observed default rate", "=B4/B3"
    wf["B5"].number_format = PCT
    blk = p + 6
    start = 8
    bcol = 3                                   # coefficient columns start at C

    def brow(it):                              # row of "beta in" in block it
        return start + it * blk + 1

    def pcol(it):                              # LogitCalc column for p_it
        return 2 + it

    def beta_ref(it, j, absolute=True):
        c = CL(bcol + j)
        return f"LogitFit!${c}${brow(it)}"

    def eta(it_or_cells, r):
        """linear predictor for DevData row r; it_or_cells = list of beta refs"""
        terms = [it_or_cells[0]]
        for j, v in enumerate(preds):
            terms.append(f"{it_or_cells[j+1]}*DevData!{CL(4+j)}{r}")
        return "+".join(terms)

    # LogitCalc columns
    wc["A1"] = "ID"
    for it in range(iters + 1):
        wc.cell(row=1, column=pcol(it), value=f"p_{it}")
    c_solver = pcol(iters) + 1
    c_rank, c_dec = c_solver + 1, c_solver + 2
    wc.cell(row=1, column=c_solver, value="p_solver")
    wc.cell(row=1, column=c_rank, value="rank(p_final)")
    wc.cell(row=1, column=c_dec, value="decile")
    hdr(wc, 1, 1, [wc.cell(row=1, column=c).value for c in range(1, c_dec + 1)])
    PR = {it: f"LogitCalc!${CL(pcol(it))}$2:${CL(pcol(it))}${last}" for it in range(iters + 1)}
    PFIN = PR[iters]
    RANKR = f"LogitCalc!${CL(c_rank)}$2:${CL(c_rank)}${last}"
    DECR = f"LogitCalc!${CL(c_dec)}$2:${CL(c_dec)}${last}"
    PSOL = f"LogitCalc!${CL(c_solver)}$2:${CL(c_solver)}${last}"

    # Solver box location (on LogitFit, to the right of iteration blocks)
    sol_row = 8
    sol_col = bcol + p + 3

    for r in range(2, last + 1):
        wc.cell(row=r, column=1, value=f"=DevData!A{r}")
        for it in range(iters + 1):
            refs = [beta_ref(it, j) for j in range(p)]
            wc.cell(row=r, column=pcol(it), value=f"=1/(1+EXP(-({eta(refs, r)})))")
        srefs = [f"LogitFit!${CL(sol_col+1)}${sol_row+2+j}" for j in range(p)]
        wc.cell(row=r, column=c_solver, value=f"=1/(1+EXP(-({eta(srefs, r)})))")
        pf = f"{CL(pcol(iters))}{r}"
        wc.cell(row=r, column=c_rank, value=f"=_xlfn.RANK.AVG({pf},{PFIN},1)")
        wc.cell(row=r, column=c_dec, value=f"=MIN(10,INT(({CL(c_rank)}{r}-1)/LogitFit!$B$3*10)+1)")
    wc.freeze_panes = "B2"

    # iteration blocks
    for it in range(iters + 1):
        s0 = start + it * blk
        hdr(wf, s0, 2, [f"Iteration {it}"] + names, fill=SUB_FILL, font=BOLD)
        b, g, h0 = s0 + 1, s0 + 2, s0 + 3
        out_r, step_r = s0 + 3 + p, s0 + 4 + p
        wf.cell(row=b, column=2, value="beta (in)")
        wf.cell(row=g, column=2, value="gradient g = X'(y-p)")
        for j in range(p):
            wf.cell(row=h0 + j, column=2, value=f"H row: {names[j]}")
        wf.cell(row=out_r, column=2, value="beta (out) = beta + g.H^-1")
        wf.cell(row=step_r, column=2, value="|change|")
        P = PR[it]
        Hrng = f"${CL(bcol)}${h0}:${CL(bcol+p-1)}${h0+p-1}"
        Grng = f"${CL(bcol)}${g}:${CL(bcol+p-1)}${g}"
        for j in range(p):
            col = CL(bcol + j)
            if it == 0:
                v = "=LN(B5/(1-B5))" if j == 0 else 0
                wf.cell(row=b, column=bcol + j, value=v)
            else:
                wf.cell(row=b, column=bcol + j, value=f"={col}{start + (it-1)*blk + 3 + p}")
            xj = None if j == 0 else XR[preds[j - 1]]
            wf.cell(row=g, column=bcol + j,
                    value=f"=SUMPRODUCT({Y}-{P})" if xj is None else f"=SUMPRODUCT({xj},{Y}-{P})")
            for kk in range(p):
                xk = None if kk == 0 else XR[preds[kk - 1]]
                arrs = [a for a in (xj, xk) if a] + [P, f"1-{P}"]
                wf.cell(row=h0 + j, column=bcol + kk, value=f"=SUMPRODUCT({','.join(arrs)})")
            wf.cell(row=out_r, column=bcol + j,
                    value=f"={col}{b}+INDEX(MMULT({Grng},MINVERSE({Hrng})),1,{j+1})")
            wf.cell(row=step_r, column=bcol + j, value=f"=ABS({col}{out_r}-{col}{b})")
            for rr in (b, out_r):
                wf.cell(row=rr, column=bcol + j).number_format = COEF
            wf.cell(row=step_r, column=bcol + j).number_format = "0.0E+00"
        mc = bcol + p
        wf.cell(row=step_r, column=mc, value=f"=MAX({CL(bcol)}{step_r}:{CL(bcol+p-1)}{step_r})").number_format = "0.0E+00"
        wf.cell(row=s0, column=mc, value="max |change|").font = BOLD

    fin = iters                                     # final block index
    fb, fh0 = brow(fin), brow(fin) + 2
    Hfin = f"${CL(bcol)}${fh0}:${CL(bcol+p-1)}${fh0+p-1}"
    last_step = start + (iters - 1) * blk + 4 + p
    res = start + (iters + 1) * blk + 1

    wf.cell(row=6, column=1, value="Converged?").font = BOLD
    wf.cell(row=6, column=2, value=f'=IF({CL(bcol+p)}{last_step}<ConvTol,"YES","NO")')

    # results table
    wf.cell(row=res - 1, column=2, value="FINAL COEFFICIENTS & INFERENCE").font = TITLE_FONT
    hdr(wf, res, 2, ["Variable", "beta", "Std error", "z", "p-value", "Odds ratio", "Signif."])
    for j in range(p):
        r = res + 1 + j
        wf.cell(row=r, column=2, value=names[j])
        wf.cell(row=r, column=3, value=f"={CL(bcol+j)}{fb}").number_format = COEF
        wf.cell(row=r, column=4, value=f"=SQRT(INDEX(MINVERSE({Hfin}),{j+1},{j+1}))").number_format = COEF
        wf.cell(row=r, column=5, value=f"=C{r}/D{r}").number_format = "0.00"
        wf.cell(row=r, column=6, value=f"=2*(1-_xlfn.NORM.S.DIST(ABS(E{r}),TRUE))").number_format = "0.0000"
        wf.cell(row=r, column=7, value=f"=EXP(C{r})").number_format = "0.0000"
        wf.cell(row=r, column=8, value=f'=IF(F{r}<0.01,"***",IF(F{r}<0.05,"**",IF(F{r}<0.1,"*","")))')
        name(wb, f"b_{names[j]}", f"LogitFit!$C${r}")
    fs = res + p + 3
    wf.cell(row=fs - 1, column=2, value="Goodness of fit").font = BOLD
    stats = [
        ("Log-likelihood (model)", f"=SUMPRODUCT({Y},LN({PFIN}))+SUMPRODUCT(1-{Y},LN(1-{PFIN}))", NUM2),
        ("Log-likelihood (null)", "=B3*(B5*LN(B5)+(1-B5)*LN(1-B5))", NUM2),
        ("McFadden pseudo R2", f"=1-C{fs}/C{fs+1}", "0.0000"),
        ("LR chi-square", f"=2*(C{fs}-C{fs+1})", NUM2),
        ("Degrees of freedom", k, "0"),
        ("LR p-value", f"=_xlfn.CHISQ.DIST.RT(C{fs+3},C{fs+4})", "0.0000"),
        ("AIC", f"=-2*C{fs}+2*{p}", NUM2),
    ]
    for i, (lbl, f, fmt) in enumerate(stats):
        wf.cell(row=fs + i, column=2, value=lbl)
        wf.cell(row=fs + i, column=3, value=f).number_format = fmt

    # Solver box
    hdr(wf, sol_row, sol_col, ["SOLVER ROUTE (teaching cross-check)", ""], fill=SUB_FILL, font=BOLD)
    wf.cell(row=sol_row + 1, column=sol_col,
            value="Data > Solver: Max LL cell, By changing the blue cells, GRG Nonlinear, unconstrained.")
    for j in range(p):
        wf.cell(row=sol_row + 2 + j, column=sol_col, value=names[j])
        inp(wf.cell(row=sol_row + 2 + j, column=sol_col + 1), 0, COEF)
    lr = sol_row + 2 + p
    wf.cell(row=lr, column=sol_col, value="LL (objective)").font = BOLD
    wf.cell(row=lr, column=sol_col + 1,
            value=f"=SUMPRODUCT({Y},LN({PSOL}))+SUMPRODUCT(1-{Y},LN(1-{PSOL}))").number_format = NUM2
    wf.cell(row=lr + 1, column=sol_col, value="Gap to Newton LL")
    wf.cell(row=lr + 1, column=sol_col + 1, value=f"={CL(sol_col+1)}{lr}-C{fs}").number_format = NUM2
    widths(wf, {"A": 22, "B": 30, CL(sol_col): 34, CL(sol_col + 1): 16})
    for j in range(p + 1):
        wf.column_dimensions[CL(bcol + j)].width = 14

    # ======================================================== Validation
    wv = wb.create_sheet("Validation")
    title(wv, "PD model validation - discrimination, calibration, segment depth")
    wv["A3"], wv["B3"] = "AUC (Mann-Whitney)", (
        f"=(SUMIF({Y},1,{RANKR})-LogitFit!B4*(LogitFit!B4+1)/2)/(LogitFit!B4*(LogitFit!B3-LogitFit!B4))")
    wv["A4"], wv["B4"] = "Gini = 2*AUC - 1", "=2*B3-1"
    wv["A5"], wv["B5"] = "Hosmer-Lemeshow chi2", "=SUM(H9:H18)"
    wv["A6"], wv["B6"] = "HL p-value (df = 8)", "=_xlfn.CHISQ.DIST.RT(B5,8)"
    for c in ("B3", "B4", "B6"):
        wv[c].number_format = "0.0000"
    wv["B5"].number_format = "0.00"
    hdr(wv, 8, 1, ["Decile", "N", "Observed defaults", "Expected defaults", "Avg PD", "Observed DR", "O - E", "HL term"])
    for d in range(1, 11):
        r = 8 + d
        wv.cell(row=r, column=1, value=d)
        wv.cell(row=r, column=2, value=f"=COUNTIF({DECR},A{r})")
        wv.cell(row=r, column=3, value=f"=SUMIF({DECR},A{r},{Y})")
        wv.cell(row=r, column=4, value=f"=SUMIF({DECR},A{r},{PFIN})").number_format = NUM2
        wv.cell(row=r, column=5, value=f"=D{r}/B{r}").number_format = PCT
        wv.cell(row=r, column=6, value=f"=C{r}/B{r}").number_format = PCT
        wv.cell(row=r, column=7, value=f"=C{r}-D{r}").number_format = NUM2
        wv.cell(row=r, column=8, value=f"=(C{r}-D{r})^2/(D{r}*(1-D{r}/B{r}))").number_format = "0.000"
    wv.cell(row=22, column=1, value="Default depth by segment (Readiness Q1)").font = BOLD
    hdr(wv, 23, 1, ["Segment", "Obs", "Defaults", "Default rate", "Avg PD", "Enough defaults?"])
    segs = sorted({d["Segment"] for d in dev} | {b["Segment"] for b in book})
    for i, sg in enumerate(segs):
        r = 24 + i
        wv.cell(row=r, column=1, value=sg)
        wv.cell(row=r, column=2, value=f'=COUNTIF({SEG},A{r})')
        wv.cell(row=r, column=3, value=f'=SUMIF({SEG},A{r},{Y})')
        wv.cell(row=r, column=4, value=f"=IF(B{r}=0,0,C{r}/B{r})").number_format = PCT
        wv.cell(row=r, column=5, value=f'=IF(B{r}=0,0,SUMIF({SEG},A{r},{PFIN})/B{r})').number_format = PCT
        wv.cell(row=r, column=6, value=f'=IF(C{r}>=MinDefaults,"Yes","THIN - consider pooling / overlay")')
    widths(wv, {"A": 22, "B": 12, "C": 18, "D": 18, "E": 12, "F": 34, "G": 10, "H": 10})

    # ======================================================== Portfolio
    wp = wb.create_sheet("Portfolio")
    pcols = ["ID", "Segment", "Drawn", "Limit", "Collateral", "EIR", "TermYears", "DPD",
             "OrigPD12", "Watchlist"] + nonmacro
    hdr(wp, 1, 1, pcols)
    fmts = {"Drawn": NUM2, "Limit": NUM, "Collateral": NUM, "EIR": PCT, "OrigPD12": PCT4}
    for i, row in enumerate(book):
        for j, c in enumerate(pcols):
            cell = wp.cell(row=2 + i, column=1 + j, value=row[c])
            if c in fmts:
                cell.number_format = fmts[c]
    wp.freeze_panes = "C2"
    plast = m + 1
    pc = {c: CL(1 + j) for j, c in enumerate(pcols)}

    # ======================================================== PD_Term
    wt = wb.create_sheet("PD_Term")
    title_cols = ["ID", "Score ex-macro"]
    pd_start = 3
    q_start = pd_start + S * T
    heads = title_cols + [f"PD {sc['name']} Y{t}" for sc in scen["scenarios"] for t in range(1, T + 1)] \
        + [f"q {sc['name']} Y{t}" for sc in scen["scenarios"] for t in range(1, T + 1)] + ["PD12 weighted"]
    hdr(wt, 1, 1, heads)
    pdw_col = q_start + S * T
    for i in range(m):
        r = 2 + i
        wt.cell(row=r, column=1, value=f"=Portfolio!A{r}")
        score = "b_Intercept" + "".join(f"+b_{v}*Portfolio!{pc[v]}{r}" for v in nonmacro)
        wt.cell(row=r, column=2, value=f"={score}")
        for s in range(S):
            for t in range(T):
                c = pd_start + s * T + t
                mref = f"Scenarios!${CL(3+t)}${5+s}"
                wt.cell(row=r, column=c, value=f"=1/(1+EXP(-($B{r}+b_{macro}*{mref})))").number_format = PCT4
                qc = q_start + s * T + t
                surv = "".join(f"*(1-{CL(pd_start + s*T + u)}{r})" for u in range(t))
                wt.cell(row=r, column=qc, value=f"={CL(c)}{r}{surv}").number_format = PCT4
        wt.cell(row=r, column=pdw_col,
                value="=" + "+".join(f"Scenarios!$B${5+s}*{CL(pd_start + s*T)}{r}" for s in range(S))).number_format = PCT4
    wt.freeze_panes = "C2"

    # ======================================================== ECL
    we = wb.create_sheet("ECL")
    eh = ["ID", "Segment", "Drawn", "Undrawn", "EAD", "Collateral PV", "LGD", "PD12 wtd", "Orig PD12",
          "PD multiple", "Stage", "Horizon (yrs)"] + [f"ECL {sc['name']}" for sc in scen["scenarios"]] \
        + ["ECL weighted", "Coverage"]
    hdr(we, 1, 1, eh)
    e_ecl0 = 13
    for i in range(m):
        r = 2 + i
        P_ = lambda c: f"Portfolio!{pc[c]}{r}"
        we.cell(row=r, column=1, value=f"={P_('ID')}")
        we.cell(row=r, column=2, value=f"={P_('Segment')}")
        we.cell(row=r, column=3, value=f"={P_('Drawn')}").number_format = NUM
        we.cell(row=r, column=4, value=f"=MAX(0,{P_('Limit')}-{P_('Drawn')})").number_format = NUM
        we.cell(row=r, column=5, value=f"=C{r}+CCF*D{r}").number_format = NUM
        we.cell(row=r, column=6, value=f"={P_('Collateral')}*(1-Haircut)*(1-RecCost)/(1+{P_('EIR')})^TTR").number_format = NUM
        we.cell(row=r, column=7, value=f"=IF(E{r}=0,0,MIN(1,MAX(LGDFloor,(1-UnsecRR)*MAX(0,1-F{r}/E{r}))))").number_format = PCT
        we.cell(row=r, column=8, value=f"=PD_Term!{CL(pdw_col)}{r}").number_format = PCT4
        we.cell(row=r, column=9, value=f"={P_('OrigPD12')}").number_format = PCT4
        we.cell(row=r, column=10, value=f"=IF(I{r}=0,0,H{r}/I{r})").number_format = "0.00x"
        we.cell(row=r, column=11, value=(f"=IF({P_('DPD')}>=DefaultDPD,3,IF(OR({P_('DPD')}>=SICR_DPD,"
                                         f"J{r}>=SICR_Mult,{P_('Watchlist')}=\"Y\"),2,1))"))
        we.cell(row=r, column=12, value=f"=IF(K{r}=1,1,MIN({T},MAX(1,ROUNDUP({P_('TermYears')},0))))")
        for s in range(S):
            q0 = CL(q_start + s * T)
            q1 = CL(q_start + s * T + T - 1)
            f = (f"=IF(K{r}=3,G{r}*E{r},G{r}*E{r}*SUMPRODUCT(PD_Term!{q0}{r}:{q1}{r},"
                 f"(1+{P_('EIR')})^-({YEARS}-0.5),--({YEARS}<=L{r})))")
            we.cell(row=r, column=e_ecl0 + s, value=f).number_format = NUM
        wcol = e_ecl0 + S
        we.cell(row=r, column=wcol,
                value="=" + "+".join(f"Scenarios!$B${5+s}*{CL(e_ecl0+s)}{r}" for s in range(S))).number_format = NUM
        we.cell(row=r, column=wcol + 1, value=f"=IF(E{r}=0,0,{CL(wcol)}{r}/E{r})").number_format = PCT
    we.freeze_panes = "C2"
    ECLW = f"ECL!${CL(e_ecl0+S)}$2:${CL(e_ecl0+S)}${plast}"
    STG = f"ECL!$K$2:$K${plast}"
    EAD = f"ECL!$E$2:$E${plast}"
    ESEG = f"ECL!$B$2:$B${plast}"

    # ======================================================== Overlays
    wo = wb.create_sheet("Overlays")
    title(wo, "Post-model adjustments (management overlays)",
          "Judgement should complement the model - not become an invisible second model.")
    hdr(wo, 4, 1, ["#", "Description", "Segment", "Amount", "Rationale", "Evidence", "Approved by", "Approval date", "Exit trigger"])
    thin = [s for s in segs]
    # Illustrative overlay: 10% uplift on the first segment flagged thin (formula kept editable).
    seg_row = {sg: 10 + i for i, sg in enumerate(segs)}          # Summary segment-table rows
    tgt = thin[0] if thin else ""
    ex = [("Thin default history - model PD extrapolated for low-default segment", tgt,
           f'=IF(COUNTIFS(Validation!A24:A40,C5,Validation!F24:F40,"THIN*")>0,ROUND(0.1*Summary!D{seg_row.get(tgt, 10)},-3),0)',
           "Segment below MinDefaults: 10% uplift on modelled ECL pending pooled/external PD benchmark",
           "Validation seg. table; external default study", "Credit Risk Committee", "2026-12-15",
           "Segment reaches MinDefaults or benchmark PD adopted")]
    for i in range(5):
        r = 5 + i
        wo.cell(row=r, column=1, value=i + 1)
        vals = ex[i] if i < len(ex) else ("", "", 0, "", "", "", "", "")
        for j, v in enumerate(vals):
            inp(wo.cell(row=r, column=2 + j), v, NUM if j == 2 else None)
    wo.cell(row=11, column=3, value="Total overlays").font = BOLD
    wo.cell(row=11, column=4, value="=SUM(D5:D9)").number_format = NUM
    wo.cell(row=12, column=3, value="Unapproved overlays")
    wo.cell(row=12, column=4, value='=SUMPRODUCT((D5:D9<>0)*(G5:G9=""))')
    widths(wo, {"A": 4, "B": 40, "C": 12, "D": 14, "E": 40, "F": 22, "G": 16, "H": 14, "I": 28})

    # ======================================================== Summary
    wsu = wb.create_sheet("Summary")
    title(wsu, "ECL summary, disclosure tables & journal entry")
    hdr(wsu, 3, 1, ["Stage", "Facilities", "EAD", "ECL", "Coverage"])
    for i, st in enumerate([1, 2, 3]):
        r = 4 + i
        wsu.cell(row=r, column=1, value=st)
        wsu.cell(row=r, column=2, value=f"=COUNTIF({STG},A{r})")
        wsu.cell(row=r, column=3, value=f"=SUMIF({STG},A{r},{EAD})").number_format = NUM
        wsu.cell(row=r, column=4, value=f"=SUMIF({STG},A{r},{ECLW})").number_format = NUM
        wsu.cell(row=r, column=5, value=f"=IF(C{r}=0,0,D{r}/C{r})").number_format = PCT
    wsu.cell(row=7, column=1, value="Total").font = BOLD
    for c in "BCD":
        wsu[f"{c}7"] = f"=SUM({c}4:{c}6)"
        wsu[f"{c}7"].number_format = NUM
        wsu[f"{c}7"].font = BOLD
    wsu["E7"] = "=IF(C7=0,0,D7/C7)"
    wsu["E7"].number_format = PCT

    hdr(wsu, 9, 1, ["Segment", "Facilities", "EAD", "ECL", "Coverage"])
    for i, sg in enumerate(segs):
        r = 10 + i
        wsu.cell(row=r, column=1, value=sg)
        wsu.cell(row=r, column=2, value=f"=COUNTIF({ESEG},A{r})")
        wsu.cell(row=r, column=3, value=f"=SUMIF({ESEG},A{r},{EAD})").number_format = NUM
        wsu.cell(row=r, column=4, value=f"=SUMIF({ESEG},A{r},{ECLW})").number_format = NUM
        wsu.cell(row=r, column=5, value=f"=IF(C{r}=0,0,D{r}/C{r})").number_format = PCT

    hdr(wsu, 17, 1, ["Scenario", "Weight", "ECL if 100%", "Weighted contribution"])
    for s, sc in enumerate(scen["scenarios"]):
        r = 18 + s
        col = CL(e_ecl0 + s)
        wsu.cell(row=r, column=1, value=sc["name"])
        wsu.cell(row=r, column=2, value=f"=Scenarios!B{5+s}").number_format = PCT
        wsu.cell(row=r, column=3, value=f"=SUM(ECL!{col}2:{col}{plast})").number_format = NUM
        wsu.cell(row=r, column=4, value=f"=B{r}*C{r}").number_format = NUM
    # (non-linearity: weighted ECL > base-only ECL when downside is convex)

    wsu["A27"] = "Allowance build-up"
    wsu["A27"].font = BOLD
    rows = [("Modelled ECL (probability-weighted)", "=D7"),
            ("Management overlays", "=Overlays!D11"),
            ("Closing loss allowance", "=C28+C29")]
    for i, (a, f) in enumerate(rows):
        wsu.cell(row=28 + i, column=1, value=a)
        wsu.cell(row=28 + i, column=3, value=f).number_format = NUM
    wsu["A30"].font = wsu["C30"].font = BOLD
    wsu["A32"], wsu["C32"] = "Opening loss allowance", "=OpenAllow"
    wsu["A33"], wsu["C33"] = "Write-offs utilised", "=WriteOffs"
    wsu["A34"], wsu["C34"] = "Impairment charge / (release) for the period", "=C30-C32+C33"
    for c in ("C32", "C33", "C34"):
        wsu[c].number_format = NUM
    wsu["A34"].font = BOLD

    wsu["A36"] = "Journal entry"
    wsu["A36"].font = BOLD
    hdr(wsu, 37, 1, ["Account", "", "Debit", "Credit"])
    wsu["A38"] = '=IF(C34>=0,"Impairment loss on financial assets (P&L)","Loss allowance (contra-asset, SFP)")'
    wsu["C38"] = "=ABS(C34)"
    wsu["A39"] = '=IF(C34>=0,"   Loss allowance (contra-asset, SFP)","   Impairment gain / reversal (P&L)")'
    wsu["D39"] = "=ABS(C34)"
    wsu["A40"] = "Being IFRS 9 ECL remeasurement for the period (IFRS 9 5.5.8)."
    wsu["A40"].font = Font(italic=True)
    for c in ("C38", "D39"):
        wsu[c].number_format = NUM
    widths(wsu, {"A": 46, "B": 12, "C": 16, "D": 16, "E": 12})

    # ======================================================== Controls
    wk = wb.create_sheet("Controls")
    title(wk, "Controls & governance checks")
    wk["A3"], wk["C3"] = "OVERALL", '=IF(COUNTIF(C6:C30,"FAIL")=0,"ALL CONTROLS PASS","CONTROL FAILURES - REVIEW")'
    wk["A3"].font = wk["C3"].font = BOLD
    hdr(wk, 5, 1, ["Control", "Value", "Result", "Layer"])
    checks = [
        ("Exposure tape ties to GL (|diff| <= Tol)", "=SUM(Portfolio!C:C)-GL_Balance",
         '=IF(ABS(B{r})<=Tol,"PASS","FAIL")', "Data"),
        ("Default definition: data = policy = model", '=DataDPD&" / "&PolicyDPD&" / "&DefaultDPD',
         '=IF(AND(DefaultDPD=PolicyDPD,PolicyDPD=DataDPD),"PASS","FAIL")', "Data"),
        ("Off-balance-sheet limits captured", "=SUM(ECL!D:D)", '=IF(B{r}>0,"PASS","FAIL")', "Data"),
        ("Readiness gate", "=Readiness!C12", '=IF(B{r}="FAIL","FAIL","PASS")', "Data"),
        ("Segments with thin default history", '=COUNTIF(Validation!F24:F40,"THIN*")',
         '=IF(B{r}=0,"PASS",IF(Overlays!D11<>0,"PASS","FAIL"))', "Segmentation"),
        ("Newton-Raphson converged", "=LogitFit!B6", '=IF(B{r}="YES","PASS","FAIL")', "Models"),
        ("Model significant (LR p-value < 5%)", f"=LogitFit!C{fs+5}", '=IF(B{r}<0.05,"PASS","FAIL")', "Models"),
        ("Discrimination acceptable (Gini >= 30%)", "=Validation!B4", '=IF(B{r}>=0.3,"PASS","FAIL")', "Models"),
        ("Calibration (HL p-value >= 5%)", "=Validation!B6", '=IF(B{r}>=0.05,"PASS","FAIL")', "Models"),
        ("Scenario weights sum to 100%", f"=Scenarios!B{5+S}", '=IF(ABS(B{r}-1)<0.000001,"PASS","FAIL")', "Scenarios"),
        ("All PDs strictly between 0 and 1", f"=MIN(ECL!H2:H{plast})", f'=IF(AND(B{{r}}>0,MAX(ECL!H2:H{plast})<1),"PASS","FAIL")', "Models"),
        ("Every non-zero overlay approved", "=Overlays!D12", '=IF(B{r}=0,"PASS","FAIL")', "Judgement"),
        ("Stage totals reconcile to facility ECL", f"=Summary!D7-SUM({ECLW})", '=IF(ABS(B{r})<1,"PASS","FAIL")', "Reporting"),
    ]
    for i, (lbl, v, res_f, layer) in enumerate(checks):
        r = 6 + i
        wk.cell(row=r, column=1, value=lbl)
        wk.cell(row=r, column=2, value=v)
        wk.cell(row=r, column=3, value=res_f.format(r=r))
        wk.cell(row=r, column=4, value=layer)
    widths(wk, {"A": 46, "B": 18, "C": 22, "D": 14})

    order = ["Cover", "Readiness", "Assumptions", "Scenarios", "DevData", "LogitFit", "LogitCalc",
             "Validation", "Portfolio", "PD_Term", "ECL", "Overlays", "Summary", "Controls"]
    wb._sheets = [wb[s] for s in order]
    wb.save(out)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dev")
    ap.add_argument("--portfolio")
    ap.add_argument("--macro", default="GDP")
    ap.add_argument("--predictors", help="comma list; default = all dev columns except ID,Segment,Default")
    ap.add_argument("--scenarios")
    ap.add_argument("--iters", type=int, default=10)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--out", default="IFRS9_ECL_Logit.xlsx")
    a = ap.parse_args()
    if a.dev:
        dev = read_csv(a.dev)
        book = read_csv(a.portfolio)
        preds = a.predictors.split(",") if a.predictors else \
            [c for c in dev[0] if c not in ("ID", "Segment", "Default")]
        scen = json.load(open(a.scenarios)) if a.scenarios else synth(a.seed)[4]
        macro = a.macro
    else:
        dev, book, preds, macro, scen = synth(a.seed)
    print("written:", build(dev, book, preds, macro, scen, a.out, a.iters))


if __name__ == "__main__":
    main()
