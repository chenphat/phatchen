---
name: automated-insight-narratives
description: "Generates narrative insights from financial datasets: detects trends, anomalies and drivers and writes plain-language explanations, flagging where causes are unknown. Use when someone wants insights from data, 'what does this data tell us', automated commentary, or anomaly explanations."
---

# 93 · Generate automated insight narratives from data

*Category: Data & technology. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Dataset and context
- Thresholds and comparison bases

## Workflow

1. Compute changes, trends and outliers.
2. Rank insights by materiality.
3. Write narratives with numbers and likely drivers; separate fact from hypothesis.
4. Recommend follow-up questions.

## Output

Insight list with narrative, supporting numbers and confidence level.

## Quality checks before handing over

- Every insight backed by numbers
- Hypotheses labelled as such

## Common pitfalls

- Inventing causes
- Reporting statistically trivial changes as insights

## Related skills

- `pl-commentary-automation` (15 · Automate P&L commentary writing)
- `executive-narrative-summary` (14 · Write executive narrative summaries)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
