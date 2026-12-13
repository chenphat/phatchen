"""Extract the INPUT cells (only) from the dual-currency USD/KHR workbook into JSON.

Only hard-coded inputs are taken: Setup values, exchange rates, the ACAR chart of
accounts, the US$ trial balance and the FinInfo (non-TB) data.  Every formula of the
source workbook is discarded - build_dual_currency_smes3e.py rebuilds them.

Usage:  python3 -I extract_dual_currency_inputs.py SOURCE.xlsx OUT.json
"""
import json
import sys

import openpyxl


def val(x):
    if isinstance(x, str) and x.startswith("="):
        return None
    return x


def main(src, out):
    wb = openpyxl.load_workbook(src)  # formulas, so we can drop them
    s = wb["Setup"]
    setup = {k: val(s[k].value) for k in ("B4", "B5", "B6", "B7", "B8", "B9", "B10", "B11", "B18", "B19", "B20", "B21", "B22")}
    years = [s[f"D{r}"].value for r in range(26, 34)]

    r_ = wb["Rates"]
    rates = []
    for r in range(6, 16):
        rates.append([r_.cell(r, c).value for c in (2, 3, 4, 5, 8)])  # year, closing, average, divisor, comment

    c_ = wb["COA"]
    coa = []
    for r in range(6, c_.max_row + 1):
        code = c_.cell(r, 1).value
        if code is None or not str(code).strip().isdigit():
            continue
        coa.append([str(code).strip()] + [c_.cell(r, c).value for c in range(2, 7)])

    t = wb["TB"]
    tb = []
    for r in range(5, 95):
        code = t.cell(r, 2).value
        if code is None:
            continue
        tb.append([str(code).strip(), t.cell(r, 3).value, t.cell(r, 4).value] + [val(t.cell(r, c).value) or 0 for c in range(5, 13)])

    f = wb["FinInfo"]
    fin = []
    for r in range(5, 121):
        code = f.cell(r, 2).value
        if code is None:
            continue
        fin.append([code, f.cell(r, 3).value, f.cell(r, 4).value] + [val(f.cell(r, c).value) or 0 for c in range(5, 13)])

    json.dump({"setup": setup, "years": years, "rates": rates, "coa": coa, "tb": tb, "fin": fin},
              open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    print(f"setup {len(setup)}  rates {len(rates)}  coa {len(coa)}  tb {len(tb)}  fin {len(fin)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
