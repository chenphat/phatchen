---
name: debt-covenant-tracking
description: "Tracks financial covenants (leverage, interest cover, DSCR, minimum net worth, current ratio) against loan agreement definitions, forecasts headroom and prepares compliance certificates. Use when someone has bank loans with covenants, asks about covenant headroom, breach risk, compliance certificates or lender reporting."
---

# 35 · Debt covenant compliance tracking

*Category: Treasury & cash. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Loan agreements and covenant definitions
- Actual and forecast financials
- Test dates and reporting deadlines

## Workflow

1. Extract each covenant's exact definition (e.g. EBITDA adjustments, debt definition) from the agreement.
2. Calculate covenants on actuals using agreement definitions, not management definitions.
3. Forecast covenants for upcoming test dates under base and downside scenarios.
4. Calculate headroom (% and absolute EBITDA cushion).
5. Draft compliance certificate and early-warning note if headroom is thin.
6. Track reporting obligations calendar.

## Output

- Covenant tracker: covenant | definition | threshold | actual | headroom | forecast next 4 tests
- Compliance certificate draft
- Risk note and mitigation options

## Quality checks before handing over

- Definitions match the agreement
- Calculations reproducible
- Forecast uses consistent scenarios

## Common pitfalls

- Using reported EBITDA instead of covenant EBITDA
- Missing reporting deadlines (also a default)

## Related skills

- `credit-facility-analysis` (38 · Credit facility analysis & reporting)
- `short-term-liquidity-forecast` (32 · Short-term liquidity forecasting)
- `scenario-sensitivity-analysis` (03 · Run multi-scenario sensitivity analysis)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
