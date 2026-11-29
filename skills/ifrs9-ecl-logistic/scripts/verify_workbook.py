#!/usr/bin/env python3
"""
Recalculate an IFRS 9 ECL workbook with LibreOffice (headless) and check it:
  * no Excel errors (#VALUE!, #DIV/0!, #NAME?, #REF!, #NUM!, #N/A) anywhere
  * the in-Excel Newton-Raphson coefficients match an independent numpy IRLS fit
  * reports the Controls sheet and headline numbers

Usage: python verify_workbook.py IFRS9_ECL_Logit.xlsx
Needs: openpyxl, numpy, LibreOffice (soffice) on PATH.
"""
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from openpyxl import load_workbook

ERRORS = ("#VALUE!", "#DIV/0!", "#NAME?", "#REF!", "#NUM!", "#N/A", "#NULL!", "Err:")


def recalc(path):
    tmp = tempfile.mkdtemp()
    src = os.path.join(tmp, "in_" + os.path.basename(path))
    shutil.copy(path, src)
    subprocess.run(["soffice", "--headless", "--calc", "--convert-to", "xlsx", "--outdir",
                    os.path.join(tmp, "out"), src], check=True, capture_output=True, timeout=600)
    return os.path.join(tmp, "out", os.path.basename(src))


def irls(X, y, iters=50):
    b = np.zeros(X.shape[1])
    b[0] = np.log(y.mean() / (1 - y.mean()))
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ b))
        H = X.T @ (X * (p * (1 - p))[:, None])
        step = np.linalg.solve(H, X.T @ (y - p))
        b += step
        if np.max(np.abs(step)) < 1e-12:
            break
    return b


def main(path):
    calc = recalc(path)
    wb = load_workbook(calc, data_only=True)
    bad = []
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith(ERRORS):
                    bad.append(f"{ws.title}!{c.coordinate}={c.value}")
    print(f"Formula errors: {len(bad)}")
    for b in bad[:20]:
        print("  ", b)

    d = wb["DevData"]
    hdrs = [c.value for c in d[1]]
    rows = [r for r in d.iter_rows(min_row=2, values_only=True) if r[0] is not None]
    y = np.array([r[2] for r in rows], float)
    X = np.column_stack([np.ones(len(rows))] + [[r[j] for r in rows] for j in range(3, len(hdrs))]).astype(float)
    b_np = irls(X, y)

    f = wb["LogitFit"]
    res = None
    for r in range(1, f.max_row + 1):
        if f.cell(row=r, column=2).value == "Variable" and f.cell(row=r, column=3).value == "beta":
            res = r
            break
    names = ["Intercept"] + hdrs[3:]
    b_xl = np.array([f.cell(row=res + 1 + j, column=3).value for j in range(len(names))], float)
    print("\nCoefficient check (Excel Newton vs numpy IRLS):")
    for nm, a, b in zip(names, b_xl, b_np):
        print(f"  {nm:<10} excel={a: .6f}  numpy={b: .6f}  diff={abs(a-b):.2e}")
    ok = np.allclose(b_xl, b_np, atol=1e-6)
    print("  MATCH" if ok else "  MISMATCH")

    k = wb["Controls"]
    print("\nControls:", k["C3"].value)
    for r in range(6, k.max_row + 1):
        if k.cell(row=r, column=1).value:
            print(f"  [{k.cell(row=r, column=3).value}] {k.cell(row=r, column=1).value}: {k.cell(row=r, column=2).value}")
    s = wb["Summary"]
    print("\nStage table:")
    for r in range(4, 8):
        print("  ", [s.cell(row=r, column=c).value for c in range(1, 6)])
    print("Closing allowance:", s["C30"].value, " Charge:", s["C34"].value)
    v = wb["Validation"]
    print("AUC:", v["B3"].value, " Gini:", v["B4"].value, " HL p:", v["B6"].value)
    return 0 if (ok and not bad) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
