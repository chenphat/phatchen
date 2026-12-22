---
name: consolidated-group-reporting
description: "Prepares consolidated group financial reports: combining subsidiaries, FX translation, intercompany eliminations, non-controlling interests and consolidation journals under IFRS 10 / IAS 21. Use when someone has multiple entities, a parent and subsidiaries, needs group accounts, consolidation workpapers, or asks about eliminations, NCI or translation reserves."
---

# 16 · Build consolidated group reports

*Category: Reporting & presentations. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Trial balances for each entity, ownership percentages, acquisition dates
- Intercompany balances and transactions
- Functional currencies and FX rates (closing, average, historical)
- Goodwill and fair value adjustments from acquisitions

## Workflow

1. Map each entity's accounts to the group chart of accounts.
2. Translate foreign subsidiaries: assets/liabilities at closing rate, income/expenses at average (or transaction) rate, equity at historical, difference to translation reserve (OCI).
3. Eliminate intercompany balances, sales/purchases, dividends and unrealised profit in inventory.
4. Eliminate investment against subsidiary equity at acquisition; recognise goodwill and NCI.
5. Allocate profit and OCI to NCI.
6. Produce consolidated statements with a consolidation worksheet showing each adjustment.

## Output

- Consolidation worksheet: entities | adjustments | eliminations | group
- Consolidation journals with explanations
- Group financial statements and NCI schedule

## Quality checks before handing over

- Intercompany eliminations net to zero
- Group balance sheet balances
- Translation reserve movement reconciles
- NCI share calculated on correct ownership

## Common pitfalls

- Mismatched intercompany balances left unreconciled
- Using average rate for balance sheet
- Forgetting unrealised profit elimination

## Related skills

- `intercompany-reconciliation` (27 · Reconcile intercompany transactions)
- `fx-exposure-hedging-memo` (34 · FX exposure analysis & hedging memos)
- `segment-cost-center-reporting` (17 · Segment and cost center reporting)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
