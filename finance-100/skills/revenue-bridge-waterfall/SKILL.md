---
name: revenue-bridge-waterfall
description: "Builds bridges and waterfall charts that explain the movement between two figures (prior year to current, budget to actual, EBITDA walk) by price, volume, mix, FX, new/lost customers and other drivers. Use when someone asks for a bridge, walk, waterfall chart, or to explain what drove the change in revenue, margin or profit."
---

# 18 · Revenue bridge & waterfall analysis

*Category: Reporting & presentations. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Start and end values with underlying detail (by product/customer/region)
- Volume and price data
- FX rates if multi-currency

## Workflow

1. Decide the bridge order (e.g. volume, then price, then mix, then FX) and keep it consistent.
2. Compute each effect: volume = (Q1 − Q0) × P0; price = (P1 − P0) × Q1; mix from product shares; FX = current at actual rate − current at prior rate.
3. Check the effects sum exactly to the total change; show any residual explicitly.
4. Build the waterfall chart with increases and decreases clearly coloured.
5. Write one-line explanations for each bar.

## Output

- Bridge table with each effect and total check
- Waterfall chart
- Commentary per driver

## Quality checks before handing over

- Bars sum to the end value
- Method and order stated
- Sign conventions correct

## Common pitfalls

- A large unexplained 'other' bar
- Changing the order of effects between periods

## Related skills

- `budget-vs-actual-variance` (08 · Variance analysis — budget vs actuals)
- `dataviz-framework` (92 · Design data visualization frameworks)
- `pricing-margin-model` (54 · Pricing strategy and margin models)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
