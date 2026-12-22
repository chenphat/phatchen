---
name: daily-cash-position
description: "Produces the daily cash position report: balances by bank, account and currency, cleared vs available funds, expected flows today, and headroom versus minimum cash. Use when someone asks for today's cash, a daily cash report, bank balance summary, treasury dashboard or cash visibility across accounts."
---

# 31 · Daily cash position reporting

*Category: Treasury & cash. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Bank balances (statements or bank portal exports) by account and currency
- Expected receipts and payments today/this week
- FX rates
- Minimum balance requirements

## Workflow

1. Collect prior-day closing and intraday balances for every account.
2. Convert to reporting currency at the day's rate while keeping original currency columns.
3. Add known flows due today: payments run, payroll, loan payments, large receipts.
4. Calculate projected closing position and compare to minimum and facility headroom.
5. Flag accounts below minimum or idle surplus that could be swept or invested.
6. Compare with yesterday and explain big movements.

## Output

Table: Bank | Account | Currency | Balance (LCY) | Rate | Balance (reporting) | Today in | Today out | Projected close. Summary: total cash, headroom, actions.

## Quality checks before handing over

- Balances agree to bank data
- FX rates dated
- No account omitted

## Common pitfalls

- Counting uncleared cheques as available
- Ignoring restricted cash

## Related skills

- `cash-flow-forecast-13-week` (07 · Cash flow forecasting (13-week & annual))
- `short-term-liquidity-forecast` (32 · Short-term liquidity forecasting)
- `bank-reconciliation-review` (33 · Bank reconciliation review & commentary)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
