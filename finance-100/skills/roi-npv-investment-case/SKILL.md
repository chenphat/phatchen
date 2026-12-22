---
name: roi-npv-investment-case
description: "Evaluates investments with ROI, NPV, IRR, MIRR, payback, discounted payback and profitability index, including tax and working capital effects. Use when someone asks whether an investment, project, machine, software or expansion is worth it, or wants NPV/IRR calculations or capital budgeting help."
---

# 57 · ROI & NPV analysis for investment cases

*Category: Strategic finance. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Initial investment and timing
- Incremental cash inflows/outflows by year
- Discount rate, tax rate, depreciation for tax
- Residual value and working capital

## Workflow

1. Build incremental after-tax cash flows by year including tax shield on depreciation and working capital recovery.
2. Compute NPV = Σ CF_t / (1 + r)^t; IRR; MIRR; payback; PI = PV inflows / initial investment.
3. Explain conflicts between NPV and IRR (scale, timing, non-conventional flows) and prefer NPV for decisions.
4. Run sensitivity on key drivers and discount rate.
5. Summarise recommendation with qualitative factors.

## Output

Cash flow table, metrics table, sensitivity, recommendation.

## Quality checks before handing over

- Timing convention stated (year-end vs mid-year)
- Only incremental cash flows
- Discount rate consistent with risk

## Common pitfalls

- Including allocated overheads or sunk costs
- Using accounting profit instead of cash flow

## Related skills

- `capex-planning-justification` (06 · Capital expenditure planning & justification)
- `business-case-writeup` (69 · Business case development & write-up)
- `dcf-valuation` (52 · Run DCF valuation models)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
