---
name: breakeven-contribution-margin
description: "Performs cost-volume-profit (CVP) analysis: contribution margin, break-even units and revenue, target profit volume, margin of safety, operating leverage and multi-product break-even with sales mix. Use when someone asks about break-even, contribution margin, CVP, fixed vs variable costs, how many units to sell, or margin of safety, including cost accounting coursework."
---

# 56 · Break-even & contribution margin analysis

*Category: Strategic finance. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Selling price per unit
- Variable cost per unit
- Fixed costs per period
- Sales mix for multiple products; target profit; tax rate if after-tax target

## Workflow

1. Classify costs into variable and fixed (use high-low or regression for mixed costs, showing working).
2. Contribution margin per unit = price − variable cost; CM ratio = CM / price.
3. Break-even units = fixed costs / CM per unit; break-even revenue = fixed costs / CM ratio.
4. Target profit units = (fixed costs + target profit) / CM per unit; after tax, target pre-tax = target after-tax / (1 − t).
5. Margin of safety = actual (or budget) sales − break-even sales; MOS % = MOS / sales. Degree of operating leverage = CM / operating profit.
6. For multiple products compute weighted average CM using sales mix and split break-even by product.
7. Show a CVP chart and sensitivity of break-even to price and cost changes; state CVP assumptions (linearity, constant mix, relevant range).

## Output

- CVP calculation table with formulas shown
- Break-even chart (revenue, total cost, fixed cost lines)
- Sensitivity table
- Interpretation and assumptions

## Quality checks before handing over

- Units vs revenue break-even consistent
- Sales mix weights sum to 100%
- Results reproduce: at break-even, profit = 0

## Common pitfalls

- Including allocated fixed costs in variable cost
- Applying CVP outside the relevant range

## Related skills

- `pricing-margin-model` (54 · Pricing strategy and margin models)
- `scenario-sensitivity-analysis` (03 · Run multi-scenario sensitivity analysis)
- `make-vs-buy-decision` (65 · Make vs. buy decision frameworks)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
