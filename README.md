# phatchen
## Contents

| File | What it is |
|---|---|
| `IFRS18_TB_to_Annual_FS_Model.xlsx` | IFRS 18 illustrative model: TB -> working TB -> statements, notes, checks (`tools/build_ifrs18_model.py`) |
| `IFRS_for_SMEs_3E_FS_Model.xlsx` | Example output of the `skills/ifrs-smes-3e-fs-excel` skill (packaged as `ifrs-smes-3e-fs-excel.skill`) |
| `Dual_Currency_USD_KHR_Cambodia_2026_SMEs3E_ACAR.xlsx` | Reviewed and rebuilt dual-currency (US$ functional / KHR presentation) Cambodian FS on the ACAR chart, IFRS for SMEs 3E; findings in its `Review_Log` sheet. Rebuild: `python3 tools/build_dual_currency_smes3e.py --out FILE.xlsx` (inputs in `tools/dual_currency_inputs.json`, extracted by `tools/extract_dual_currency_inputs.py`) |
| `FRQ_Evaluation_Angkor_Beverage_example.xlsx` | Example output of the `skills/financial-reporting-quality` skill (packaged as `financial-reporting-quality.skill`): aggregate accruals, red flags by area, Beneish M-score, discretion checklist and reviewer conclusion gate. Rebuild: `python3 skills/financial-reporting-quality/scripts/build_frq_workbook.py --input CSV --out FILE.xlsx` |

All workbooks are DRAFT teaching material: the Governance sheet must be completed by the preparer, reviewer and directors before any statement is issued.
