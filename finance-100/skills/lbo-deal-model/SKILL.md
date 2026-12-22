---
name: lbo-deal-model
description: "Builds leveraged buyout and deal models: sources and uses, debt tranches and repayment, cash sweep, exit assumptions, IRR and MOIC, plus accretion/dilution for acquisitions. Use when someone asks about an LBO, private equity returns, deal structure, acquisition financing, or what IRR an investor would earn."
---

# 53 · LBO analysis and deal modeling

*Category: Strategic finance. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Entry price/multiple, fees
- Financing structure and terms
- Operating projections
- Exit year and multiple

## Workflow

1. Build sources and uses.
2. Project operating cash flows and debt schedule with mandatory amortisation and cash sweep.
3. Calculate exit enterprise value, net debt at exit, equity value.
4. Compute IRR and MOIC for sponsor (and management if relevant).
5. Sensitise entry/exit multiple, leverage and growth.
6. For strategic deals, compute EPS accretion/dilution and synergies needed to break even.

## Output

Sources & uses, debt schedule, returns summary, sensitivity tables, credit stats (leverage, coverage).

## Quality checks before handing over

- Sources equal uses
- Debt balances never negative
- IRR consistent with cash flows

## Common pitfalls

- Ignoring transaction fees and minimum cash
- Unrealistic exit multiple expansion

## Related skills

- `three-statement-model` (51 · Build integrated 3-statement financial models)
- `dcf-valuation` (52 · Run DCF valuation models)
- `due-diligence-checklist` (67 · Due diligence checklists & memos)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
