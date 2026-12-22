---
name: pl-commentary-automation
description: "Generates consistent P&L and variance commentary from data, and builds a repeatable template or script so commentary can be produced every month. Use when someone wants automated commentary, flux explanations at scale, line-by-line variance notes, or to speed up writing month-end commentary from a trial balance export."
---

# 15 · Automate P&L commentary writing

*Category: Reporting & presentations. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- P&L actuals vs comparatives in a structured file
- Materiality thresholds
- Driver data or notes from budget holders
- House style example

## Workflow

1. Define rules: which lines need commentary (thresholds), sign conventions, wording style.
2. Compute variances and rank by absolute impact.
3. For each material line, combine numbers with driver notes into a sentence pattern: 'X was $A (B%) above budget, mainly due to C; expected to [recur/reverse].'
4. Flag lines where no explanation is available instead of inventing one.
5. Package as a reusable prompt template or Python script that reads the export and writes commentary.
6. Have budget holders review; record accepted wording for next month.

## Output

- Commentary table by line
- Reusable template/script and instructions
- List of variances awaiting explanation

## Quality checks before handing over

- No invented causes; unknown reasons flagged
- Numbers in text match data
- Consistent style

## Common pitfalls

- Plausible-sounding but fabricated explanations
- Commentary for immaterial lines

## Related skills

- `budget-vs-actual-variance` (08 · Variance analysis — budget vs actuals)
- `automated-insight-narratives` (93 · Generate automated insight narratives from data)
- `python-finance-automation` (95 · Build Python scripts for finance automation)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
