"""Builds the practice workbook for the course 'Claude for Accountants:
Rubber Plantation Edition'. All data is FICTIONAL training data for the
fictional company Tonle Latex Plantation Co., Ltd. (TLP)."""
import random, json, sys
from datetime import date, timedelta
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

random.seed(2007)
OUT = sys.argv[1]
wb = Workbook()
HDR = PatternFill("solid", fgColor="1F4E3D"); HF = Font(bold=True, color="FFFFFF")
keys = {}

def sheet(name, headers, rows, widths=None, note=None):
    ws = wb.create_sheet(name)
    r0 = 1
    if note:
        ws.cell(1, 1, note).font = Font(italic=True, color="7F7F7F"); r0 = 3
    for c, h in enumerate(headers, 1):
        cell = ws.cell(r0, c, h); cell.fill = HDR; cell.font = HF
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    for i, row in enumerate(rows, r0 + 1):
        for c, v in enumerate(row, 1):
            ws.cell(i, c, v)
    for c in range(1, len(headers) + 1):
        ws.column_dimensions[get_column_letter(c)].width = (widths or {}).get(c, 16)
    ws.freeze_panes = ws.cell(r0 + 1, 1)
    return ws, r0

# ---------------- 1. Case facts ----------------
facts = [
 ("Company (fictional)", "Tonle Latex Plantation Co., Ltd. (TLP)"),
 ("Activity", "Rubber cultivation, tapping and processing (SVR 10, SVR 20, SVR 3L, latex concentrate)"),
 ("Location", "North-eastern Cambodia (fictional site)"),
 ("Economic Land Concession (ELC) gross area", "100,000 ha"),
 ("ELC signed / start", "1 July 2007"),
 ("ELC term / expiry", "50 years / 30 June 2057"),
 ("Annual ELC land rental fee (assumption)", "USD 6 per ha per year on 100,000 ha = USD 600,000, paid 31 Dec in arrears; final half-year USD 300,000 on 30 Jun 2057"),
 ("Land use", "Planted rubber 62,000 ha; conservation & community 20,000 ha; roads/factory/housing 6,000 ha; unplanted 12,000 ha"),
 ("Planting phases", "2008-2014 (see Planting_Cohorts)"),
 ("Immature period", "Tapping opens 1 January of planting year + 7"),
 ("Productive life of bearer plants", "25 years from start of tapping, limited to ELC expiry unless renewal is reasonably certain"),
 ("Framework", "CIFRS for SMEs, Third Edition (IFRS for SMEs Accounting Standard, Feb 2025): Section 17 bearer plants, Section 34 produce, Section 20 leases, Section 23 revenue"),
 ("Eligibility", "Private company, no public accountability (Section 1) - VERIFY against current ACAR requirements on who must use full CIFRS"),
 ("Transition route", "Applied CIFRS for SMEs (2015 edition) to FY2024; early application of the third edition from 1 Jan 2025 (para A1, disclosed); comparatives 2024 restated under Appendix A"),
 ("Borrowing costs", "Expensed as incurred (Section 25) - none capitalised in bearer plants"),
 ("Functional / presentation currency", "USD; tax filings also in KHR (training rate KHR 4,100 = USD 1)"),
 ("Financial year", "1 January - 31 December"),
 ("Tax on Profit rate", "20% (verify incentives/QIP status with current GDT rules)"),
 ("ELC lease classification", "Operating lease (Section 20): title stays with the State, payments far below land fair value - judgement, see Lesson 1.7"),
 ("Comparison only: IBR if full CIFRS 16 applied", "8% per year"),
 ("Bank term loan", "Balance USD 60.0m at 31/12/2025; 7% interest; USD 6m repaid each year"),
 ("Tappers", "approx. 8,900 tappers; ~7 ha per tapper; piece rate USD 0.45 per kg DRC"),
 ("NSSF (employer, training assumption)", "Occupational risk 0.8%, health care 2.6%, pension 2.0% of insurable wage"),
]
sheet("Case_Facts", ["Item", "Value"], facts, {1: 42, 2: 110},
      "FICTIONAL training case. Figures are illustrative assumptions, not data of any real company.")

# ---------------- 2. Planting cohorts ----------------
cohorts = [(2008, 8000, 3200), (2009, 10000, 3300), (2010, 12000, 3400), (2011, 12000, 3500),
           (2012, 10000, 3600), (2013, 6000, 3700), (2014, 4000, 3800)]
rows = []; tot_cost = tot_dep = tot_nbv = 0
for y, ha, cph in cohorts:
    cost = ha * cph; mat = y + 7; end = mat + 25 - 1
    dep = cost / 25; yrs = 2025 - mat + 1; nbv = cost - dep * yrs
    rows.append([y, ha, cph, cost, mat, end, min(end, 2057), dep, yrs, nbv])
    tot_cost += cost; tot_dep += dep; tot_nbv += nbv
rows.append(["TOTAL", 62000, None, tot_cost, None, None, None, tot_dep, None, tot_nbv])
sheet("Planting_Cohorts", ["Planting year", "Hectares", "Capitalised cost per ha (USD)", "Total cost (USD)",
      "First tapping year", "Last year of 25-yr life", "Lease-capped last year", "Annual depreciation (USD)",
      "Years depreciated to 31/12/2025", "NBV 31/12/2025 (USD)"], rows)
keys["bearer_cost"] = tot_cost; keys["bearer_dep"] = tot_dep; keys["bearer_nbv_2025"] = tot_nbv

# ---------------- 3. IFRS 16 ELC lease ----------------
r = 0.08
pays = [(t, 600000.0) for t in range(2019, 2057)] + [(2057, 300000.0)]
pv = sum(p / (1 + r) ** (i + 1) for i, (t, p) in enumerate(pays[:-1])) + 300000 / (1 + r) ** 38.5
rou_life = 38.5; rou_dep = pv / rou_life
lease_rows = []; bal = pv
for t, p in pays:
    if t == 2057:
        interest = bal * ((1 + r) ** 0.5 - 1)
    else:
        interest = bal * r
    close = bal + interest - p
    lease_rows.append([t, round(bal, 2), round(interest, 2), p, round(close, 2)])
    if t in (2024, 2025, 2026): keys[f"lease_{t}"] = dict(open=bal, interest=interest, close=close)
    bal = close
sheet("Compare_CIFRS16_Lease", ["Year", "Opening liability", "Interest 8%", "Payment 31 Dec", "Closing liability"], lease_rows,
      note=f"COMPARISON ONLY - what full CIFRS 16 would give (not used under CIFRS for SMEs). Transition 1 Jan 2019 (modified retrospective, ROU = liability). Initial liability = {pv:,.2f}. ROU depreciation = {rou_dep:,.2f} per year over 38.5 years.")
op_rows = [[t, p, p, (sum(q for u, q in pays if u > t))] for t, p in pays if t >= 2019]
sheet("ELC_Operating_Lease", ["Year", "Payment 31 Dec (USD)", "Expense - straight line (USD)", "Remaining commitment after payment (USD)"], op_rows,
      note="CIFRS for SMEs Section 20: operating lease. Expense recognised on a straight-line basis (USD 50,000 per month); no asset or liability except accruals/prepayments.")
keys["lease_initial"] = pv; keys["rou_dep"] = rou_dep
keys["rou_nbv_2025"] = pv - rou_dep * 7; keys["rou_nbv_2024"] = pv - rou_dep * 6

# ---------------- 4. Revenue mix (PVM) ----------------
mix = {2024: [("SVR 10", 46750, 1530), ("SVR 20", 17000, 1480), ("SVR 3L", 12750, 1700), ("Latex concentrate (DRC eq.)", 8500, 1680)],
       2025: [("SVR 10", 44500, 1650), ("SVR 20", 22250, 1600), ("SVR 3L", 13350, 1850), ("Latex concentrate (DRC eq.)", 8900, 1800)]}
rows = []
for i in range(4):
    g = mix[2024][i][0]
    rows.append([g, mix[2024][i][1], mix[2024][i][2], mix[2024][i][1] * mix[2024][i][2],
                 mix[2025][i][1], mix[2025][i][2], mix[2025][i][1] * mix[2025][i][2]])
sheet("Revenue_Mix", ["Grade", "2024 tonnes", "2024 USD/t", "2024 revenue", "2025 tonnes", "2025 USD/t", "2025 revenue"], rows, {1: 30})
rev = {y: sum(q * p for _, q, p in mix[y]) for y in mix}; vol = {y: sum(q for _, q, _ in mix[y]) for y in mix}
# PVM
v24, v25 = vol[2024], vol[2025]
avgp24 = rev[2024] / v24
price_var = sum((p25 - p24) * q25 for (_, q24, p24), (_, q25, p25) in zip(mix[2024], mix[2025]))
volume_var = (v25 - v24) * avgp24
mix_var = sum(q25 * p24 for (_, q24, p24), (_, q25, _) in zip(mix[2024], mix[2025])) - v25 * avgp24
keys["pvm"] = dict(rev24=rev[2024], rev25=rev[2025], vol24=v24, vol25=v25, price=price_var, volume=volume_var, mix=mix_var)

# ---------------- 5. Cost per tonne ----------------
cpt = {2024: dict(tapping=400, upkeep=210, processing=112, field_oh=68, freight=44),
       2025: dict(tapping=410, upkeep=215, processing=115, field_oh=70, freight=45)}
rows = [["Tapping labour (incl. NSSF)", 400, 410, "variable"], ["Field upkeep & fertiliser", 210, 215, "semi-variable"],
        ["Processing (factory cash cost)", 112, 115, "variable"], ["Field overhead & security", 68, 70, "fixed"],
        ["Freight & port to FOB (selling)", 44, 45, "variable"]]
sheet("Cost_Per_Tonne", ["Cost element (USD per tonne sold)", "2024", "2025", "Behaviour"], rows, {1: 38})

# ---------------- 6. Financial statements ----------------
def fs(y):
    v = vol[y]; c = cpt[y]
    cash_cos = v * (c["tapping"] + c["upkeep"] + c["processing"] + c["field_oh"])
    dep_bp = tot_dep; dep_fac = 2_400_000; land_rent = 600_000
    cos = cash_cos + land_rent + dep_bp + dep_fac
    gp = rev[y] - cos
    selling = v * c["freight"]; admin = 6_200_000 if y == 2024 else 6_500_000
    loan_open = 72_000_000 if y == 2024 else 66_000_000
    loan_int = (loan_open - 3_000_000) * 0.07  # average balance
    pbt = gp - selling - admin - loan_int
    tax = pbt * 0.20
    return dict(revenue=rev[y], cash_cos=cash_cos, dep_bp=dep_bp, dep_fac=dep_fac, land_rent=land_rent, cos=cos, gp=gp,
                selling=selling, admin=admin, loan_int=loan_int, pbt=pbt, tax=tax, pat=pbt - tax)
F = {y: fs(y) for y in (2024, 2025)}
keys["fs"] = F
k = lambda x: round(x / 1000)
is_rows = [["Revenue", k(F[2024]["revenue"]), k(F[2025]["revenue"])],
           ["Cost of sales - cash production cost", -k(F[2024]["cash_cos"]), -k(F[2025]["cash_cos"])],
           ["Cost of sales - depreciation bearer plants", -k(F[2024]["dep_bp"]), -k(F[2025]["dep_bp"])],
           ["Cost of sales - depreciation factory & equipment", -k(F[2024]["dep_fac"]), -k(F[2025]["dep_fac"])],
           ["Cost of sales - ELC land rent (operating lease, Section 20)", -k(F[2024]["land_rent"]), -k(F[2025]["land_rent"])],
           ["Gross profit", k(F[2024]["gp"]), k(F[2025]["gp"])],
           ["Selling & freight expenses", -k(F[2024]["selling"]), -k(F[2025]["selling"])],
           ["Administrative expenses", -k(F[2024]["admin"]), -k(F[2025]["admin"])],
           ["Finance cost - bank loan", -k(F[2024]["loan_int"]), -k(F[2025]["loan_int"])],
           ["Profit before tax", k(F[2024]["pbt"]), k(F[2025]["pbt"])],
           ["Tax on profit (20%)", -k(F[2024]["tax"]), -k(F[2025]["tax"])],
           ["Profit for the year", k(F[2024]["pat"]), k(F[2025]["pat"])]]
# Balance sheet
bs = {}
for y in (2024, 2025):
    bp_nbv = tot_nbv + (tot_dep if y == 2024 else 0)
    fac = 31_000_000 if y == 2024 else 28_600_000 + 1_800_000  # capex 1.8m in 2025 partly
    inv = 9_800_000 if y == 2024 else 11_900_000
    ar = 14_200_000 if y == 2024 else 18_600_000
    loan = 66_000_000 if y == 2024 else 60_000_000
    ap = 7_400_000 if y == 2024 else 8_300_000
    taxp = 2_100_000 if y == 2024 else 3_000_000
    bs[y] = dict(bp=bp_nbv, fac=fac, inv=inv, ar=ar, loan=loan, ap=ap, taxp=taxp)
# equity: share capital 100m; retained earnings derived; cash derived as plug from retained earnings roll
share = 100_000_000
re24 = 50_000_000.0
re25 = re24 + F[2025]["pat"] - 25_000_000  # dividend 25m in 2025
for y, re_ in ((2024, re24), (2025, re25)):
    b = bs[y]
    liab_eq = share + re_ + b["loan"] + b["ap"] + b["taxp"]
    b["cash"] = liab_eq - (b["bp"] + b["fac"] + b["inv"] + b["ar"])
    b["re"] = re_; b["share"] = share
keys["bs"] = bs
bs_rows = [["Bearer plants (rubber trees) - Section 17", k(bs[2024]["bp"]), k(bs[2025]["bp"])],
           ["Factory, equipment & infrastructure", k(bs[2024]["fac"]), k(bs[2025]["fac"])],
           ["Inventories (rubber & stores)", k(bs[2024]["inv"]), k(bs[2025]["inv"])],
           ["Trade receivables", k(bs[2024]["ar"]), k(bs[2025]["ar"])],
           ["Cash and bank", k(bs[2024]["cash"]), k(bs[2025]["cash"])],
           ["TOTAL ASSETS", None, None],
           ["Share capital", k(share), k(share)],
           ["Retained earnings", k(re24), k(re25)],
           ["Bank term loan", k(bs[2024]["loan"]), k(bs[2025]["loan"])],
           ["Trade & other payables", k(bs[2024]["ap"]), k(bs[2025]["ap"])],
           ["Tax payable", k(bs[2024]["taxp"]), k(bs[2025]["taxp"])],
           ["TOTAL EQUITY & LIABILITIES", None, None]]
ws, r0 = sheet("Financial_Statements", ["Statement of profit or loss (USD '000)", "FY2024", "FY2025"], is_rows, {1: 48},
               "FICTIONAL. Rounded to USD '000; totals may differ by 1 due to rounding.")
start = r0 + len(is_rows) + 3
ws.cell(start, 1, "Statement of financial position (USD '000)").font = Font(bold=True)
ws.cell(start, 2, "31/12/2024").font = Font(bold=True); ws.cell(start, 3, "31/12/2025").font = Font(bold=True)
for i, row in enumerate(bs_rows, start + 1):
    for c, v in enumerate(row, 1): ws.cell(i, c, v)
ta = start + 6; te = start + 12
for col in "BC":
    ws[f"{col}{ta}"] = f"=SUM({col}{start+1}:{col}{start+5})"
    ws[f"{col}{te}"] = f"=SUM({col}{start+7}:{col}{start+11})"

# ---------------- 7. Block yield ----------------
clones = ["RRIM 600", "PB 260", "GT 1", "RRIC 121"]
cf = {"RRIM 600": 0.95, "PB 260": 1.10, "GT 1": 0.90, "RRIC 121": 1.05}
rows = []
for b in range(1, 61):
    py = random.choice([c[0] for c in cohorts]); clone = random.choice(clones)
    ha = random.choice([800, 900, 1000, 1100, 1200])
    age_tap = 2025 - (py + 7) + 1
    age_f = min(1.0, 0.65 + 0.07 * age_tap)
    yld = 1.45 * cf[clone] * age_f * random.uniform(0.9, 1.1)
    kg = round(ha * yld * 1000); tappers = round(ha / random.uniform(6.5, 7.5))
    rows.append([f"B{b:02d}", py, clone, ha, kg, tappers])
sheet("Block_Yield_2025", ["Block", "Planting year", "Clone", "Tapped ha", "Kg DRC 2025", "Tappers"], rows)

# ---------------- 8. Messy field records ----------------
rows = []
d0 = date(2026, 10, 1)
fmts = [lambda d: d.strftime("%d/%m/%Y"), lambda d: d.strftime("%Y-%m-%d"), lambda d: d.strftime("%d-%b-%y"), lambda d: d.strftime("%m/%d/%Y")]
blk = [lambda n: f"B{n:02d}", lambda n: f"b{n}", lambda n: f"Blk {n}", lambda n: f"B-{n}", lambda n: f" B{n:02d} "]
for i in range(120):
    d = d0 + timedelta(days=random.randint(0, 30)); n = random.randint(1, 12)
    wet = random.randint(2800, 4200); drc = round(random.uniform(0.30, 0.38), 3)
    wet_s = random.choice([wet, f"{wet:,}", f"{wet} kg", wet])
    drc_s = random.choice([drc, f"{drc*100:.1f}%", drc])
    rows.append([random.choice(fmts)(d), random.choice(blk)(n), wet_s, drc_s, random.choice(["Sophea", "SOPHEA K.", "Dara", "dara", "Vibol", "Chenda"])])
rows[10][2] = "n/a"; rows[25][2] = -3100; rows[40][3] = 3.4; rows[77][2] = 41000
rows.append(list(rows[5])); rows.append(list(rows[60]))
sheet("Field_Records_Messy", ["Date", "Block", "Wet latex kg", "DRC", "Field supervisor"], rows,
      note="Raw weighing-station data for October 2026, typed by 4 different clerks. Contains deliberate errors for Lesson 3.2.")

# ---------------- 9. Tapper master & payroll ----------------
first = ["Sok", "Chan", "Srey", "Vanna", "Dara", "Bopha", "Rithy", "Sophal", "Kanha", "Pisey", "Vuthy", "Leakhena", "Sambath", "Theary", "Kosal"]
last = ["Chea", "Kim", "Ly", "Meas", "Nhem", "Ouk", "Pich", "Rath", "Sim", "Tep", "Yim", "Heng"]
master = []
for i in range(1, 151):
    master.append([f"T{i:04d}", f"{random.choice(first)} {random.choice(last)}", f"B{random.randint(1,12):02d}", f"ABA-{random.randint(10**8, 10**9-1)}", "Active"])
sheet("Tapper_Master", ["Tapper ID", "Name", "Home block", "Bank account", "Status"], master, {2: 22, 4: 18})
pay = []
for t in master:
    kg = random.randint(700, 980); rate = 0.45; gross = round(kg * rate, 2)
    nssf_ee = round(gross * 0.02, 2)
    pay.append([t[0], t[1], t[2], kg, rate, gross, nssf_ee, round(gross - nssf_ee, 2), t[3]])
# planted anomalies
pay.append(list(pay[17]))                                   # duplicate payment
pay[42][3] = 2760; pay[42][5] = round(2760 * 0.45, 2); pay[42][7] = round(pay[42][5] * 0.98, 2)  # excessive kg
pay[88][4] = 0.54; pay[88][5] = round(pay[88][3] * 0.54, 2); pay[88][7] = round(pay[88][5] * 0.98, 2)  # wrong rate
pay.append(["T0187", "Sok Chea", "B07", 905, 0.45, 407.25, 8.15, 399.10, "ABA-552781904"])  # ghost
pay[120][8] = pay[33][8]                                    # shared bank account
pay[64][5] = round(pay[64][5] + 100, 2); pay[64][7] = round(pay[64][5] - pay[64][6], 2)  # gross != kg*rate
sheet("Tapping_Payroll_Oct26", ["Tapper ID", "Name", "Block", "Kg DRC", "Rate USD/kg", "Gross USD", "NSSF pension 2% (employee)", "Net pay USD", "Bank account"],
      pay, {2: 22, 9: 18}, note="October 2026 tapping payroll extract (one estate, 150 tappers). Six control exceptions are planted for Lesson 2.5.")
keys["payroll_lines"] = len(pay); keys["payroll_gross"] = round(sum(p[5] for p in pay), 2)

# ---------------- 10. Replanting NPV ----------------
price, cash_cost, rate = 1650, 900, 0.10
A = []; B = []
for i, yr in enumerate(range(2036, 2058)):
    yA = 1.10 * (0.95 ** i) if yr <= 2045 else 0
    cfA = yA * (price - cash_cost) + (1200 if yr == 2046 else 0)
    if yr == 2036: cfB = 1500 - 800
    elif yr <= 2041: cfB = -500
    else:
        ramp = [0.8, 1.2, 1.6, 1.8]; yB = ramp[yr - 2042] if yr - 2042 < 4 else 1.8
        if yr == 2057: yB *= 0.5
        cfB = yB * (price - cash_cost)
    A.append([yr, round(yA, 3), round(cfA, 2)]); B.append(round(cfB, 2))
npvA = sum(r_[2] / (1 + rate) ** i for i, r_ in enumerate(A))
npvB = sum(c / (1 + rate) ** i for i, c in enumerate(B))
rows = [[a[0], a[1], a[2], b] for a, b in zip(A, B)]
sheet("Replanting_NPV", ["Year", "Option A yield t/ha", "Option A cash flow USD/ha", "Option B cash flow USD/ha"], rows,
      note="Per-hectare cash flows for the 2008 cohort. Price USD 1,650/t, cash cost USD 900/t, discount 10%, discounted to 1 Jan 2036 (year 2036 = t0). No value after ELC expiry 30/6/2057.")
keys["npv"] = dict(A=npvA, B=npvB)

# ---------------- 11. Reconciliation weighbridge ----------------
rows = []; stock = 4200
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct"]
season = [1.05, 0.55, 0.25, 0.35, 0.85, 1.05, 1.10, 1.15, 1.20, 1.25]
for m, s in zip(months, season):
    field = round(7500 * s); intake = field if m != "Jul" else field - 180
    if m == "Apr": intake = field + 4
    prod = round(intake * 0.995); sold = round(min(stock + prod, prod * random.uniform(0.9, 1.1)))
    close = stock + prod - sold
    rows.append([m + "-26", field, intake, prod, sold, stock, close]); stock = close
sheet("Rubber_Flow_2026", ["Month", "Field collection t DRC", "Factory intake t DRC", "Production t", "Sales shipped t", "Opening stock t", "Closing stock t (book)"], rows,
      note="Expected processing loss approx 0.5%. Wintering (leaf fall) Feb-Apr reduces output. One month has an unexplained difference.")

# ---------------- 12. AR ageing ----------------
rows = [["Strait Polymer Trading Pte (SG) - fictional", "INV-2609-014", "2026-09-12", 30, 1_240_000, "Shipment SVR 10, 750 t"],
        ["Hanoi Tyre Components JSC - fictional", "INV-2608-031", "2026-08-20", 45, 865_500, "SVR 20; buyer claims 2% moisture deduction"],
        ["Qingdao Elastomer Import Co - fictional", "INV-2610-002", "2026-10-03", 60, 2_310_000, "SVR 3L, LC at sight - docs discrepancy"],
        ["Phnom Penh Glove Factory - fictional", "INV-2607-055", "2026-07-28", 30, 148_200, "Latex concentrate, domestic"],
        ["Strait Polymer Trading Pte (SG) - fictional", "INV-2610-021", "2026-10-25", 30, 1_310_000, "Shipment SVR 10, 780 t"]]
sheet("AR_Ageing_Nov26", ["Customer", "Invoice", "Invoice date", "Credit days", "Amount USD", "Comment"], rows, {1: 44, 6: 44},
      note="Ageing at 29 Nov 2026 for Lesson 4.2. Calculate days overdue = 29/11/2026 - (invoice date + credit days).")

# ---------------- 13. TB Nov 2026 ----------------
tb = [("1100", "Cash - ABA USD", 34_004_700, 0), ("1120", "Fixed deposit - 6 months", 30_000_000, 0), ("1110", "Cash - Canadia KHR (USD eq.)", 310_000, 0),
      ("1200", "Trade receivables", 5_873_700, 0), ("1300", "Inventory - processed rubber", 9_150_000, 0),
      ("1310", "Inventory - fertiliser & stores", 1_960_000, 0), ("1400", "Prepaid Tax on Profit (1% monthly)", 1_520_000, 0),
      ("1500", "Bearer plants - cost", 214_800_000, 0), ("1510", "Bearer plants - accumulated depreciation", 0, 78_200_000),
      ("1600", "Factory & equipment - cost", 52_000_000, 0), ("1610", "Factory - accumulated depreciation", 0, 25_400_000),
      
      ("2100", "Trade payables", 0, 4_980_000), ("2200", "Accrued tapping wages", 0, 0), ("2210", "NSSF payable", 0, 212_000),
      ("2300", "Bank term loan", 0, 54_000_000), ("2220", "Accrued ELC land rent", 0, 500_000),
      ("3100", "Share capital", 0, 100_000_000), ("3300", "Dividends paid 2026", 25_000_000, 0), ("4100", "Revenue - rubber sales", 0, 131_400_000),
      ("5100", "Tapping labour", 33_600_000, 0), ("5200", "Field upkeep & fertiliser", 17_400_000, 0),
      ("5300", "Processing costs", 9_300_000, 0), ("5400", "Depreciation (all, Jan-Oct posted)", 9_160_000, 0), ("5500", "ELC land rent - operating lease (Jan-Oct)", 500_000, 0),
      ("6100", "Selling & freight", 3_650_000, 0), ("6200", "Administrative expenses", 5_480_000, 0), ("7100", "Finance costs", 6_900_000, 0)]
dr = sum(t[2] for t in tb); cr = sum(t[3] for t in tb)
tb.append(("3200", "Retained earnings b/f (balancing)", 0, dr - cr) if dr > cr else ("3200", "Retained earnings b/f (balancing)", cr - dr, 0))
sheet("Trial_Balance_Nov26", ["Account", "Description", "Debit USD", "Credit USD"], [list(t) for t in tb], {2: 44},
      note="Unadjusted TB at 30 Nov 2026 (pre-close): November depreciation, ELC rent accrual and tapping-wage accrual NOT yet posted. Used in Modules 2 and 5.")

# ---------------- 14. Month-end checklist template ----------------
chk = [["WD-2", "Cut-off memo to estates & factory", "Chief Accountant", "", ""],
       ["WD-1", "Weighbridge & field collection lock for the month", "Estate clerks", "", ""],
       ["WD1", "Tapping payroll closed; accrue unpaid tapping days", "Payroll", "", ""],
       ["WD1", "Bank reconciliations (USD & KHR accounts)", "AP/Treasury", "", ""],
       ["WD2", "Rubber stock count & rubber flow reconciliation", "Factory accountant", "", ""],
       ["WD2", "Shipments in transit / Incoterms cut-off (FOB vs CIF)", "Sales accountant", "", ""],
       ["WD3", "Depreciation: bearer plants by cohort (Section 17), factory", "GL accountant", "", ""],
       ["WD3", "Seniority indemnity accrual & NSSF (Section 28) - VERIFY current Prakas", "Payroll", "", ""],
       ["WD3", "ELC land rent accrual USD 50,000 (Section 20 operating lease)", "GL accountant", "", ""],
       ["WD3", "Accruals: fertiliser received not invoiced, utilities, fuel", "AP", "", ""],
       ["WD4", "Tax: 1% Prepayment of ToP, salary tax, WHT, NSSF, VAT return", "Tax accountant", "", ""],
       ["WD5", "Management report & variance commentary", "Finance Manager", "", ""],
       ["WD5", "Review & sign-off", "CFO", "", ""]]
sheet("Month_End_Checklist", ["Day", "Task", "Owner", "Done (Y/N)", "Evidence / file ref"], chk, {2: 60, 5: 30})

# ---------------- 15. A49 bearer plant deemed cost exercise ----------------
fv_total = 175_000_000  # illustrative Level 3 fair value at 1 Jan 2024
ca_total = sum(c[1]*c[2] - c[1]*c[2]/25*(2023-(c[0]+7)+1) for c in cohorts)
rows = []; dep_new = 0
for y, ha, cph in cohorts:
    cost = ha*cph; ca = cost - cost/25*(2023-(y+7)+1); rem = 25 - (2023-(y+7)+1)
    deemed = fv_total * ca / ca_total; d = deemed/rem; dep_new += d
    rows.append([y, ha, round(ca), rem, round(deemed), round(d)])
rows.append(["TOTAL", 62000, round(ca_total), None, fv_total, round(dep_new)])
sheet("A49_Deemed_Cost", ["Planting year", "Ha", "Carrying amount 1/1/2024 (cost model)", "Remaining life (yrs)", "Deemed cost = fair value 1/1/2024 (allocated)", "Restated annual depreciation"], rows,
      note="Exercise only (TLP base case does NOT elect A49). Illustrative fair value USD 175m (Level 3, income approach) at the beginning of the earliest period presented.")
keys["a49"] = dict(ca=ca_total, fv=fv_total, diff=fv_total-ca_total, dtl=(fv_total-ca_total)*0.2, re=(fv_total-ca_total)*0.8, dep_new=dep_new)
keys["sec35_lease"] = dict(liab_2024_open=keys["lease_2024"]["open"], rou_2024_open=pv - rou_dep*5)
del wb["Sheet"]
wb.save(OUT)
json.dump(keys, open(OUT.replace(".xlsx", "_keys.json"), "w"), indent=1, default=float)
print(json.dumps(keys, indent=1, default=float))
